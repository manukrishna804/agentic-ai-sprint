import pandas as pd
import os


def analyze_results():

    performance = pd.read_csv(
        "outputs/optimization_benchmark.csv"
    )

    quality = pd.read_csv(
        "outputs/quality_benchmark.csv"
    )

    combined = performance.merge(
        quality,
        on="question"
    )

    combined["quality_difference"] = (
        combined["optimized_quality"]
        - combined["baseline_quality"]
    )

    os.makedirs("outputs", exist_ok=True)

    combined.to_csv(
        "outputs/final_optimization_report.csv",
        index=False
    )

    print("\n========== FINAL OPTIMIZATION REPORT ==========")

    print(
        combined[
            [
                "question",
                "token_reduction_percent",
                "latency_reduction_percent",
                "baseline_quality",
                "optimized_quality",
                "quality_difference"
            ]
        ].to_string(index=False)
    )

    print("\n========== OVERALL SUMMARY ==========")

    print(
        "Average Token Reduction:",
        round(combined["token_reduction_percent"].mean(), 2),
        "%"
    )

    print(
        "Average Latency Reduction:",
        round(combined["latency_reduction_percent"].mean(), 2),
        "%"
    )

    print(
        "Baseline Quality:",
        round(combined["baseline_quality"].mean(), 2),
        "/5"
    )

    print(
        "Optimized Quality:",
        round(combined["optimized_quality"].mean(), 2),
        "/5"
    )

    print("\nReport saved: outputs/final_optimization_report.csv")


if __name__ == "__main__":
    analyze_results()