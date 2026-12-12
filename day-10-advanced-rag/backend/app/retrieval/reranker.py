from functools import lru_cache
from sentence_transformers import CrossEncoder


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"


@lru_cache(maxsize=1)
def get_reranker():
    """
    Load the Cross-Encoder model once and reuse it.
    """

    print("Loading Cross-Encoder model...")

    model = CrossEncoder(MODEL_NAME)

    print("Cross-Encoder model loaded successfully.")

    return model


def rerank_documents(
    question: str,
    retrieved_chunks: list,
    top_k: int = 4
):
    """
    Rerank retrieved chunks using Cross-Encoder relevance scores.
    """

    if not retrieved_chunks:
        return []

    model = get_reranker()

    # Prepare question-document pairs
    pairs = [
        (question, chunk["content"])
        for chunk in retrieved_chunks
    ]

    # Calculate relevance scores
    scores = model.predict(pairs)

    # Attach scores to chunks
    for chunk, score in zip(retrieved_chunks, scores):
        chunk["rerank_score"] = float(score)

    # Sort by relevance score
    reranked_chunks = sorted(
        retrieved_chunks,
        key=lambda chunk: chunk["rerank_score"],
        reverse=True
    )

    return reranked_chunks[:top_k]