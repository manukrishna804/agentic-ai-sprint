import time

from app.retrieval.hybrid_search import hybrid_search
from app.retrieval.query_rewriter import rewrite_query
from app.generation.answer_generator import generate_answer


def answer_question(
    question: str,
    document_id: str,
    chat_history: list = None,
    k: int = 4
):
    """
    Advanced RAG pipeline:

    1. Query Rewriting
    2. Vector Search + BM25
    3. Reciprocal Rank Fusion
    4. Cross-Encoder Reranking
    5. Context Construction
    6. Groq Answer Generation
    """

    start_time = time.perf_counter()

    # 1. Rewrite the question using conversation history

    retrieval_start = time.perf_counter()

    rewritten_query = rewrite_query(
        question=question,
        chat_history=chat_history
    )

    # 2. Hybrid Search + RRF + Cross-Encoder Reranking

    retrieved_chunks = hybrid_search(
        question=rewritten_query,
        document_id=document_id,
        k=k
    )

    retrieval_latency = (
        time.perf_counter() - retrieval_start
    ) * 1000

    if not retrieved_chunks:

        return {
            "question": question,
            "rewritten_query": rewritten_query,
            "answer": "I couldn't find relevant information in this document.",
            "sources": [],
            "metrics": {}
        }

    # 3. Construct context

    context_parts = []
    sources = []
    seen_pages = set()

    for chunk in retrieved_chunks:

        metadata = chunk["metadata"]
        page_number = metadata["page_number"]

        context_parts.append(
            f"[Page {page_number}]\n{chunk['content']}"
        )

        if page_number not in seen_pages:

            sources.append({
                "filename": metadata["filename"],
                "page_number": page_number
            })

            seen_pages.add(page_number)

    context = "\n\n".join(context_parts)

    # 4. Generate answer using the original question

    generation_start = time.perf_counter()

    result = generate_answer(
        question,
        context
    )

    generation_latency = (
        time.perf_counter() - generation_start
    ) * 1000

    total_latency = (
        time.perf_counter() - start_time
    ) * 1000

    # 5. Return response

    return {
        "question": question,
        "rewritten_query": rewritten_query,
        "answer": result["answer"],
        "sources": sources,
        "metrics": {
            "retrieval_latency_ms": round(
                retrieval_latency, 2
            ),
            "generation_latency_ms": round(
                generation_latency, 2
            ),
            "total_latency_ms": round(
                total_latency, 2
            ),
            **result["usage"]
        }
    }