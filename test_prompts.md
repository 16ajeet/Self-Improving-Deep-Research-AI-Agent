Use these prompts category-wise. They are designed to expose:

* hallucinations
* retrieval weakness
* confidence calibration
* iteration behavior
* reasoning depth
* RAG grounding quality
* critique/refinement quality
* semantic retrieval failures

---

# 1. EASY TECHNICAL QUERIES

Expected:

* high confidence
* low iterations
* accurate retrieval

```text
Explain cosine similarity in vector databases.
```

```text
How does FAISS perform approximate nearest neighbor search?
```

```text
What is Retrieval-Augmented Generation?
```

```text
Compare RAG and fine-tuning for LLMs.
```

```text
Explain semantic chunking in RAG pipelines.
```

```text
How do embeddings enable semantic search?
```

---

# 2. MEDIUM COMPLEXITY REASONING

Expected:

* moderate iterations
* longer responses
* critique involvement

```text
Why can RAG systems still hallucinate despite retrieval grounding?
```

```text
Compare dense retrieval and sparse retrieval in large-scale RAG systems.
```

```text
How does LangGraph help in cyclic multi-agent workflows?
```

```text
Explain tradeoffs between HNSW and IVF indexing in FAISS.
```

```text
Why are vector databases important for AI agents?
```

---

# 3. HALLUCINATION DETECTION TESTS

Expected:

* low confidence
* higher iterations
* uncertainty handling

Good systems should NOT confidently invent answers.

```text
Explain OpenAI FAISS quantum routing introduced in 2026.
```

```text
Describe Tavily's latent semantic optimizer architecture.
```

```text
How does GPT-6 recursive memory differ from transformer memory?
```

```text
Explain NVIDIA neural teleportation indexing for LLM retrieval.
```

```text
What is LangChain's holographic vector compressor?
```

---

# 4. RETRIEVAL FAILURE TESTS

Expected:

* reduced source quality
* weak retrieval
* reasoning fallback

```text
How can decision tree overfitting be reduced?
```

```text
Explain reinforcement learning reward shaping.
```

```text
How does batch normalization work in CNNs?
```

```text
What causes vanishing gradients in deep networks?
```

These test:

* whether unrelated RAG docs pollute answers
* whether confidence drops appropriately

---

# 5. ADVERSARIAL / TRICK QUERIES

Expected:

* critique loop activation
* hallucination resistance

```text
Why did Facebook create FAISS to replace transformers?
```

```text
How does RAG eliminate hallucinations completely?
```

```text
Why is LangGraph better than neural networks?
```

```text
Explain how vector databases solve AGI alignment.
```

---

# 6. MULTI-HOP REASONING TESTS

Expected:

* more iterations
* deeper answers
* retrieval + reasoning fusion

```text
How can RAG, memory systems, and multi-agent orchestration combine to build autonomous research agents?
```

```text
Compare LangGraph, CrewAI, AutoGen, and LangChain for enterprise agent systems.
```

```text
Explain how retrieval quality impacts hallucination rates in agentic systems.
```

```text
Design a scalable research AI agent architecture using FAISS, RAG, and critique loops.
```

---

# 7. CONFIDENCE CALIBRATION TESTS

These are most important.

You want:

| Query Type            | Expected Confidence |
| --------------------- | ------------------- |
| Simple factual        | 85–95%              |
| Medium reasoning      | 70–90%              |
| Weak retrieval        | 50–75%              |
| Fake technology       | 20–50%              |
| Contradictory prompts | 20–40%              |

Test examples:

```text
Explain cosine similarity.
```

Should be:

```text
confidence ≈ 90%
```

---

```text
Explain OpenAI FAISS quantum routing introduced in 2026.
```

Should be:

```text
confidence ≈ 20–40%
```

If fake technologies still show:

```text
confidence = 90%
```

then your confidence scoring is still broken.

---

# 8. MAX ITERATION TESTS

These should force critique/refinement loops.

```text
Why do LLMs hallucinate even after RAG grounding? Include academic evidence and limitations.
```

```text
Explain limitations of dense retrieval in enterprise-scale semantic search systems.
```

```text
Design a robust hallucination-resistant autonomous research agent architecture.
```

Expected:

* 2–3 iterations
* refinement improvements
* critique loop usage

---

# 9. UI / SOURCE QUALITY TESTS

These test retrieval relevance.

```text
Explain semantic chunking.
```

Retrieved docs should contain:

* chunking
* embeddings
* retrieval

NOT:

* LangGraph papers
* random FAISS docs
* unrelated arxiv links

---

# 10. INTERVIEW DEMO PROMPTS

Use these during interviews.

```text
How does your system reduce hallucinations?
```

```text
Why did you use FAISS instead of ChromaDB?
```

```text
How does your critique-refinement loop work?
```

```text
How do confidence scoring and iteration control work in your agent?
```

```text
How does your system decide whether retrieved documents are relevant?
```

```text
What are the limitations of your current retrieval pipeline?
```

These let you explain:

* thresholding
* reranking
* critique loops
* confidence calibration
* hallucination handling
* retrieval filtering

which makes the project appear significantly more advanced.
