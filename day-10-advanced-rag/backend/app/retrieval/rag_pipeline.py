import time

from app.retrieval.vector_store import search_documents

from app.generation.answer_generator import generate_answer


def answer_question(
    question: str,
    document_id: str,
    k: int = 4
):

    start_time = time.perf_counter()

    # 1. Retrieve relevant chunks

    retrieval_start = time.perf_counter()

    retrieved_chunks = search_documents(
        question=question,
        document_id=document_id,
        k=k
    )

    retrieval_latency = (
        time.perf_counter() - retrieval_start
    ) * 1000

    if not retrieved_chunks:

        return {
            "answer": "I couldn't find relevant information in this document.",
            "sources": [],
            "metrics": {}
        }

    # 2. Construct context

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

    # 3. Generate answer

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

    # 4. Return response

    return {

        "question": question,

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