import pandas as pd
import os

from src.optimization.cache_test import cached_llm_call
from src.optimization.cache_manager import initialize_cache


def run_cache_benchmark():

    initialize_cache()

    questions = [
        "Explain how an AI agent works.",
        "Explain how RAG works.",
        "What is LangGraph?",
        "What is Model Context Protocol?",
        "What is prompt caching?"
    ]

    results = []

    for question in questions:

        print(f"\nTesting: {question}")

        first = cached_llm_call(question)
        second = cached_llm_call(question)

        results.append({
            "question": question,
            "first_request_status": first["cache_status"],
            "second_request_status": second["cache_status"],
            "first_latency": first["latency"],
            "second_latency": second["latency"],
            "latency_reduction_percent": round(
                (
                    (first["latency"] - second["latency"])
                    / first["latency"]
                ) * 100,
                2
            )
        })

    df = pd.DataFrame(results)

    os.makedirs("outputs", exist_ok=True)

    df.to_csv(
        "outputs/cache_benchmark.csv",
        index=False
    )

    print("\n========== CACHE BENCHMARK ==========")
    print(df.to_string(index=False))

    print("\nAverage latency reduction:",
          round(df["latency_reduction_percent"].mean(), 2), "%")

    print("\nSaved to outputs/cache_benchmark.csv")


if __name__ == "__main__":
    run_cache_benchmark()