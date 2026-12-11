import time

from app.retrieval.vector_store import search_documents
from app.generation.answer_generator import generate_answer


def answer_question(question: str, k: int = 4):

    start_time = time.perf_counter()

    # Step 1: Retrieve relevant chunks

    retrieval_start = time.perf_counter()

    retrieved_chunks = search_documents(
        question,
        k=k
    )

    retrieval_latency = (
        time.perf_counter() - retrieval_start
    ) * 1000

    if not retrieved_chunks:

        return {
            "answer": "No relevant information found in the document.",
            "sources": [],
            "metrics": {}
        }

    # Step 2: Construct context

    context_parts = []

    sources = []

    for chunk in retrieved_chunks:

        page_number = chunk["metadata"]["page_number"]

        content = chunk["content"]

        context_parts.append(
            f"[Page {page_number}]\n{content}"
        )

        sources.append({
            "page_number": page_number,
            "filename": chunk["metadata"]["filename"],
            "content": content
        })

    context = "\n\n".join(context_parts)

    # Step 3: Generate answer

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

    # Step 4: Return response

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

            "prompt_tokens": result["usage"]["prompt_tokens"],

            "completion_tokens": result["usage"]["completion_tokens"],

            "total_tokens": result["usage"]["total_tokens"]

        }

    }