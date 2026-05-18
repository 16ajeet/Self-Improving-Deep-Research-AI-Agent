import pickle
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from backend.config import (
    EMBED_MODEL,
    FAISS_INDEX_PATH,
    RAG_META_PATH,
    TOP_K_DOCS
)


class RAGPipeline:

    def __init__(self):

        print("Loading embedding model...")

        self.encoder = SentenceTransformer(
            EMBED_MODEL
        )

        print("Loading FAISS index...")

        self.index = faiss.read_index(
            FAISS_INDEX_PATH
        )

        print("Loading metadata...")

        with open(RAG_META_PATH, "rb") as f:

            data = pickle.load(f)

        self.docs = data["docs"]

        self.metadata = data["metadata"]

        print(
            f"Loaded {self.index.ntotal} vectors"
        )

    # =====================================================
    # RETRIEVE RELEVANT DOCUMENTS
    # =====================================================

    def retrieve(
        self,
        query: str,
        top_k: int = TOP_K_DOCS
    ):

        # Encode query
        query_embedding = self.encoder.encode(
            [query],
            normalize_embeddings=True
        )

        # FAISS search
        scores, indices = self.index.search(
            np.array(query_embedding, dtype="float32"),
            top_k
        )

        results = []

        for j, i in enumerate(indices[0]):

            if i >= len(self.docs):
                continue

            results.append({

                "text": self.docs[i],

                "score": float(scores[0][j]),

                "meta": self.metadata[i]
            })

        return results


# =========================================================
# GLOBAL RAG INSTANCE
# =========================================================

rag = RAGPipeline()