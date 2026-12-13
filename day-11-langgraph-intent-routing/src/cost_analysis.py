import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

CONFIG_PATH = BASE_DIR / "data" / "cost_config.json"
USAGE_PATH = BASE_DIR / "outputs" / "token_usage.csv"


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_token_usage():
    usage = {}

    with open(USAGE_PATH, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            usage[row["Component"]] = {
                "calls": int(row["API Calls"]),
                "input": int(row["Input Tokens"]),
                "output": int(row["Output Tokens"]),
                "total": int(row["Total Tokens"])
            }

    return usage


def calculate_cost(input_tokens, output_tokens, config):
    input_cost = (
        input_tokens / 1_000_000
    ) * config["input_cost_per_1m_tokens"]

    output_cost = (
        output_tokens / 1_000_000
    ) * config["output_cost_per_1m_tokens"]

    return input_cost + output_cost


def analyze_cost():

    config = load_json(CONFIG_PATH)
    usage = load_token_usage()

    # Actual SmartRoute token usage
    total_input = sum(item["input"] for item in usage.values())
    total_output = sum(item["output"] for item in usage.values())

    total_queries = usage["classifier"]["calls"]

    smartroute_cost = calculate_cost(
        total_input,
        total_output,
        config
    )

    # Hypothetical baseline: every query uses a full RAG-style call
    baseline_input = (
        total_queries * config["average_baseline_input_tokens"]
    )

    baseline_output = (
        total_queries * config["average_baseline_output_tokens"]
    )

    baseline_cost = calculate_cost(
        baseline_input,
        baseline_output,
        config
    )

    savings = baseline_cost - smartroute_cost

    savings_percentage = (
        (savings / baseline_cost) * 100
        if baseline_cost > 0 else 0
    )

    print("\n========== SMARTROUTE AI COST ANALYSIS ==========")

    print(f"Model: {config['model']}")
    print(f"Queries Tested: {total_queries}")

    print("\nActual Token Usage:")

    for component, stats in usage.items():
        print(
            f"{component.capitalize():12} | "
            f"Calls: {stats['calls']} | "
            f"Input: {stats['input']} | "
            f"Output: {stats['output']}"
        )

    print(f"\nTotal Input Tokens : {total_input}")
    print(f"Total Output Tokens: {total_output}")

    print("\nCost Comparison:")

    print(f"Baseline Estimated Cost : ${baseline_cost:.8f}")
    print(f"SmartRoute Actual Cost  : ${smartroute_cost:.8f}")

    print("\n========== COST SAVINGS ==========")

    print(f"Estimated Savings: ${savings:.8f}")
    print(f"Estimated Savings Percentage: {savings_percentage:.2f}%")

    print("\nNote: Baseline uses assumed token counts.")
    print("SmartRoute uses measured API token usage.")
    print("Local embedding and FAISS computation costs are excluded.")

    print("\n=================================================")


if __name__ == "__main__":
    analyze_cost()