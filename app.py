import time
import streamlit as st

from backend.agent import run_agent

from backend.config import (
    PAGE_TITLE,
    PAGE_ICON,
    LAYOUT,
    MAX_ITER,
    TOP_K_DOCS
)

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(

    page_title=PAGE_TITLE,

    page_icon=PAGE_ICON,

    layout=LAYOUT
)

# =========================================================
# LOAD CSS
# =========================================================

def load_css():

    with open(
        "frontend/styles.css"
    ) as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True
        )

load_css()

# =========================================================
# SESSION STATE
# =========================================================

if "chat_history" not in st.session_state:

    st.session_state.chat_history = []

if "show_popup" not in st.session_state:

    st.session_state.show_popup = False

if "selected_chat" not in st.session_state:

    st.session_state.selected_chat = None

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🧠 Research Agent")

    st.markdown("---")

    with st.expander(
        "⚙️ Agent Controls",
        expanded=False
    ):

        st.slider(
            "Max Iterations",
            1,
            5,
            MAX_ITER
        )

        st.slider(
            "Top-K Retrieval",
            1,
            5,
            TOP_K_DOCS
        )

    st.markdown("---")

    st.subheader("💬 Chat History")

    if st.session_state.chat_history:

        for idx, item in enumerate(

            reversed(
                st.session_state.chat_history
            )
        ):

            short_query = item[
                "query"
            ][:35]

            if st.button(

                short_query,

                use_container_width=True,

                key=f"history_{idx}"
            ):

                st.session_state.show_popup = True

                st.session_state.selected_chat = item

    else:

        st.info(
            "No history yet"
        )

# =========================================================
# POPUP DIALOG
# =========================================================

if (

    st.session_state.show_popup

    and

    st.session_state.selected_chat
):

    chat = st.session_state.selected_chat

    @st.dialog("Conversation")
    def show_conversation():

        st.markdown(
            f"## {chat['query']}"
        )

        st.caption(
            f"""
Confidence: {chat['confidence']}%
|
Iterations: {chat['iterations']}
"""
        )

        st.markdown("---")

        st.markdown(
            chat["answer"]
        )

        if st.button(
            "❌ Close"
        ):

            st.session_state.show_popup = False

            st.rerun()

    show_conversation()

# =========================================================
# MAIN HEADER
# =========================================================

st.title(
    "🧠 Self-Improving Deep Research AI Agent"
)

st.markdown("""
### LangGraph • RAG • FAISS • Tavily • Self-Critique
""")

st.markdown("---")

# =========================================================
# CHAT INPUT
# =========================================================

query = st.chat_input(
    "Ask a technical research question..."
)

# =========================================================
# PROCESS QUERY
# =========================================================

if query:

    with st.chat_message("user"):

        st.markdown(query)

    with st.chat_message("assistant"):

        status = st.status(
            "Running research workflow...",
            expanded=True
        )

        status.write(
            "Retrieving RAG context..."
        )

        time.sleep(0.4)

        status.write(
            "Running web search..."
        )

        time.sleep(0.4)

        status.write(
            "Generating response..."
        )

        result = run_agent(query)

        status.update(
            label="Research Complete",
            state="complete"
        )

        tab1, tab2, tab3, tab4 = st.tabs([

            "Final Answer",

            "Sources",

            "Metrics",

            "Retrieved Context"
        ])

        # =================================================
        # FINAL ANSWER
        # =================================================

        with tab1:

            placeholder = st.empty()

            full_text = ""

            for word in result[
                "final_answer"
            ].split():

                full_text += word + " "

                placeholder.markdown(
                    full_text
                )

                time.sleep(0.01)

        # =================================================
        # SOURCES
        # =================================================

        with tab2:

            if result["sources"]:

                for source in result[
                    "sources"
                ]:

                    st.markdown(
                        f"- {source}"
                    )

            else:

                st.info(
                    "No sources available."
                )

        # =================================================
        # METRICS
        # =================================================

        with tab3:

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Confidence",
                    f"{int(result['confidence_score'] * 100)}%"
                )

            with col2:

                st.metric(
                    "Iterations",
                    result["iteration"]
                )

            st.progress(
                float(
                    result[
                        "confidence_score"
                    ]
                )
            )

        # =================================================
        # CONTEXT
        # =================================================

        with tab4:

            st.text_area(

                "Retrieved Context",

                result["rag_context"],

                height=400
            )

    # =====================================================
    # SAVE HISTORY
    # =====================================================

    st.session_state.chat_history.append({

        "query": query,

        "answer": result[
            "final_answer"
        ],

        "confidence": int(

            result[
                "confidence_score"
            ] * 100
        ),

        "iterations": result[
            "iteration"
        ]
    })