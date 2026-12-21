import os
import pandas as pd

from src.evaluation.dataset import evaluation_dataset
from src.optimization.prompt_optimizer import generate_response


def run_benchmark():

    results = []

    for index, item in enumerate(evaluation_dataset, start=1):

        question = item["question"]

        print(f"\nRunning benchmark {index}/5: {question}")

        baseline = generate_response(question, "baseline")
        optimized = generate_response(question, "optimized")

        token_reduction = (
            (baseline["total_tokens"] - optimized["total_tokens"])
            / baseline["total_tokens"]
        ) * 100

        latency_reduction = (
            (baseline["latency"] - optimized["latency"])
            / baseline["latency"]
        ) * 100

        results.append({
            "question": question,
            "baseline_input_tokens": baseline["input_tokens"],
            "optimized_input_tokens": optimized["input_tokens"],
            "baseline_output_tokens": baseline["output_tokens"],
            "optimized_output_tokens": optimized["output_tokens"],
            "baseline_total_tokens": baseline["total_tokens"],
            "optimized_total_tokens": optimized["total_tokens"],
            "baseline_latency": baseline["latency"],
            "optimized_latency": optimized["latency"],
            "token_reduction_percent": round(token_reduction, 2),
            "latency_reduction_percent": round(latency_reduction, 2)
        })

    df = pd.DataFrame(results)

    os.makedirs("outputs", exist_ok=True)

    df.to_csv("outputs/optimization_benchmark.csv", index=False)

    print("\n========== BENCHMARK RESULTS ==========")
    print(df.to_string(index=False))

    print("\n========== AVERAGE IMPROVEMENTS ==========")
    print(
        "Average token reduction:",
        round(df["token_reduction_percent"].mean(), 2), "%"
    )
    print(
        "Average latency reduction:",
        round(df["latency_reduction_percent"].mean(), 2), "%"
    )

    print("\nResults saved to outputs/optimization_benchmark.csv")


if __name__ == "__main__":
    run_benchmark()