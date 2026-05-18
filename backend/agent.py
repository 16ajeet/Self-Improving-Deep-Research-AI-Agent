import json
import time

from typing import TypedDict, List

from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from langgraph.graph import (
    StateGraph,
    END
)

from tavily import TavilyClient

from backend.config import (
    GROQ_API_KEY,
    TAVILY_API_KEY,
    LLM_MODEL,
    TEMPERATURE,
    MAX_ITER,
    TOP_K_DOCS
)

from backend.rag_pipeline import rag

from backend.prompts import (
    RESEARCHER_PROMPT,
    CRITIC_PROMPT,
    REFINER_PROMPT
)

# =========================================================
# INITIALIZE
# =========================================================

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=LLM_MODEL,
    temperature=TEMPERATURE
)

tavily = TavilyClient(
    api_key=TAVILY_API_KEY
)

# =========================================================
# STATE
# =========================================================

class AgentState(TypedDict):

    query: str

    rag_context: str

    draft_response: str

    critique: str

    final_answer: str

    confidence_score: float

    iteration: int

    should_continue: bool

    sources: List[str]


# =========================================================
# QUERY CLASSIFIER
# =========================================================

def is_technical_query(query: str):

    technical_keywords = [

        "rag",
        "llm",
        "langgraph",
        "faiss",
        "embedding",
        "transformer",
        "vector",
        "retrieval",
        "neural",
        "machine learning",
        "deep learning",
        "ai",
        "agent",
        "database",
        "python",
        "api",
        "model"
    ]

    query_lower = query.lower()

    return any(

        keyword in query_lower

        for keyword in technical_keywords
    )


# =========================================================
# WEB SEARCH
# =========================================================

def web_search(query: str):

    try:

        response = tavily.search(
            query=query,
            max_results=3
        )

        return response.get(
            "results",
            []
        )

    except Exception:

        return []


# =========================================================
# RESEARCHER
# =========================================================

def researcher_node(state: AgentState):

    query = state["query"]

    technical_mode = is_technical_query(query)

    retrieved_docs = []

    search_results = []

    if technical_mode:

        retrieved_docs = rag.retrieve(
            query,
            top_k=TOP_K_DOCS
        )

        search_results = web_search(query)

    rag_context = "\n\n".join([

        doc["text"][:500]

        for doc in retrieved_docs
    ])

    web_context = "\n\n".join([

        r.get("content", "")[:300]

        for r in search_results
    ])

    combined_context = f"""
RAG Context:
{rag_context}

Web Context:
{web_context}
"""

    messages = [

        SystemMessage(
            content=RESEARCHER_PROMPT
        ),

        HumanMessage(
            content=f"""
User Query:
{query}

Context:
{combined_context}

Generate the best possible answer.
"""
        )
    ]

    response = llm.invoke(messages)

    return {

        "rag_context": rag_context,

        "draft_response": response.content,

        "sources": [

            r.get("url", "")

            for r in search_results
        ]
    }


# =========================================================
# CRITIC
# =========================================================

def critic_node(state: AgentState):

    technical_mode = is_technical_query(
        state["query"]
    )

    if not technical_mode:

        return {

            "critique": "",

            "confidence_score": 0.90,

            "should_continue": False
        }

    messages = [

        SystemMessage(
            content=CRITIC_PROMPT
        ),

        HumanMessage(
            content=f"""
Query:
{state['query']}

Generated Answer:
{state['draft_response']}
"""
        )
    ]

    response = llm.invoke(messages)

    raw_content = response.content.strip()

    try:

        critique_data = json.loads(
            raw_content
        )

    except Exception:

        critique_data = {

            "verdict": "FAIL",

            "confidence": 0.5,

            "issues": [
                "Critic parsing failed"
            ]
        }

    verdict = critique_data.get(
        "verdict",
        "FAIL"
    )

    confidence = float(
        critique_data.get(
            "confidence",
            0.5
        )
    )

    # =====================================================
    # UNCERTAINTY PENALTY
    # =====================================================

    uncertainty_terms = [

        "no information available",
        "not enough information",
        "unclear",
        "unknown",
        "possibly",
        "might",
        "may",
        "could",
        "appears",
        "seems",
        "hypothetical",
        "no evidence",
        "not verified"
    ]

    answer_lower = state[
        "draft_response"
    ].lower()

    uncertainty_hits = sum(

        term in answer_lower

        for term in uncertainty_terms
    )

    confidence -= uncertainty_hits * 0.08

    confidence = max(
        0.2,
        min(confidence, 1.0)
    )

    should_continue = (

        state["iteration"] < MAX_ITER

        and (

            confidence < 0.75

            or verdict == "FAIL"
        )
    )

    return {

        "critique": "\n".join(
            critique_data.get(
                "issues",
                []
            )
        ),

        "confidence_score": confidence,

        "should_continue": should_continue
    }


# =========================================================
# REFINER
# =========================================================

def refiner_node(state: AgentState):

    messages = [

        SystemMessage(
            content=REFINER_PROMPT
        ),

        HumanMessage(
            content=f"""
Original Query:
{state['query']}

Current Answer:
{state['draft_response']}

Critique:
{state['critique']}

Improve the answer.
"""
        )
    ]

    response = llm.invoke(messages)

    return {

        "draft_response": response.content,

        "iteration": state["iteration"] + 1
    }


# =========================================================
# FINALIZER
# =========================================================

def finalizer_node(state: AgentState):

    final_text = f"""
{state['draft_response']}

---
Confidence Score: {int(state['confidence_score'] * 100)}%
Iterations Used: {state['iteration']}
Sources Used: {len(state['sources'])}
"""

    return {

        "final_answer": final_text
    }


# =========================================================
# ROUTER
# =========================================================

def should_refine(state: AgentState):

    if state["should_continue"]:

        return "refiner"

    return "finalizer"


# =========================================================
# BUILD GRAPH
# =========================================================

workflow = StateGraph(
    AgentState
)

workflow.add_node(
    "researcher",
    researcher_node
)

workflow.add_node(
    "critic",
    critic_node
)

workflow.add_node(
    "refiner",
    refiner_node
)

workflow.add_node(
    "finalizer",
    finalizer_node
)

workflow.set_entry_point(
    "researcher"
)

workflow.add_edge(
    "researcher",
    "critic"
)

workflow.add_conditional_edges(

    "critic",

    should_refine,

    {

        "refiner": "refiner",

        "finalizer": "finalizer"
    }
)

workflow.add_edge(
    "refiner",
    "critic"
)

workflow.add_edge(
    "finalizer",
    END
)

agent = workflow.compile()


# =========================================================
# RUN
# =========================================================

def run_agent(query: str):

    initial_state = {

        "query": query,

        "rag_context": "",

        "draft_response": "",

        "critique": "",

        "final_answer": "",

        "confidence_score": 0.0,

        "iteration": 0,

        "should_continue": True,

        "sources": []
    }

    return agent.invoke(
        initial_state
    )