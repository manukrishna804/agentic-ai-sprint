from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Locate knowledge base
BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_FILE = BASE_DIR / "data" / "knowledge.txt"


def load_documents():
    """Load paragraphs from knowledge.txt."""

    text = KNOWLEDGE_FILE.read_text(encoding="utf-8")

    documents = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    return documents


def create_vector_index(documents):
    """Convert documents into embeddings and create FAISS index."""

    embeddings = model.encode(
        documents,
        convert_to_numpy=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    # Normalize embeddings for cosine similarity
    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    return index


def retrieve_documents(query, index, documents, top_k=3):
    """Retrieve the most relevant documents."""

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1:
            results.append({
                "document": documents[idx],
                "score": float(score)
            })

    return results


if __name__ == "__main__":

    documents = load_documents()

    index = create_vector_index(documents)

    query = "What is Retrieval Augmented Generation?"

    results = retrieve_documents(query, index, documents)

    print("\nQuery:", query)
    print("\nRetrieved Documents:")

    for result in results:
        print("\nSimilarity:", round(result["score"], 4))
        print(result["document"])