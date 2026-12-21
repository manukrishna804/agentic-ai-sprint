import time

from src.optimization.cache_manager import (
    initialize_cache,
    get_cached_response,
    save_response
)

from src.optimization.prompt_optimizer import generate_response


def cached_llm_call(question):

    start = time.perf_counter()

    cached_result = get_cached_response(question)

    if cached_result is not None:

        latency = time.perf_counter() - start

        return {
            "answer": cached_result,
            "cache_status": "HIT",
            "latency": round(latency, 6)
        }

    result = generate_response(question, "optimized")

    save_response(question, result["answer"])

    latency = time.perf_counter() - start

    return {
        "answer": result["answer"],
        "cache_status": "MISS",
        "latency": round(latency, 6)
    }


if __name__ == "__main__":

    initialize_cache()

    question = "Explain how an AI agent works."

    print("\n========== FIRST REQUEST ==========")

    first = cached_llm_call(question)

    print("Cache:", first["cache_status"])
    print("Latency:", first["latency"], "seconds")

    print("\n========== SECOND REQUEST ==========")

    second = cached_llm_call(question)

    print("Cache:", second["cache_status"])
    print("Latency:", second["latency"], "seconds")

    print("\n========== CACHE TEST ==========")

    print("First request:", first["cache_status"])
    print("Second request:", second["cache_status"])