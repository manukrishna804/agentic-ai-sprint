from collections import defaultdict
import csv
import os
token_usage = defaultdict(
    lambda: {
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "calls": 0
    }
)


def record_usage(component, usage):

    if not usage:
        return

    stats = token_usage[component]

    stats["input_tokens"] += usage.get("input_tokens", 0)
    stats["output_tokens"] += usage.get("output_tokens", 0)
    stats["total_tokens"] += usage.get("total_tokens", 0)
    stats["calls"] += 1
def save_usage_to_csv():
    os.makedirs("outputs", exist_ok=True)

    file_path = "outputs/token_usage.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Component",
            "API Calls",
            "Input Tokens",
            "Output Tokens",
            "Total Tokens"
        ])

        for component, stats in token_usage.items():
            writer.writerow([
                component,
                stats["calls"],
                stats["input_tokens"],
                stats["output_tokens"],
                stats["total_tokens"]
            ])

    print(f"\nToken usage saved to {file_path}")

def display_usage():

    print("\n========== TOKEN USAGE ==========")

    for component, stats in token_usage.items():

        print(f"\nComponent: {component}")
        print(f"API Calls: {stats['calls']}")
        print(f"Input Tokens: {stats['input_tokens']}")
        print(f"Output Tokens: {stats['output_tokens']}")
        print(f"Total Tokens: {stats['total_tokens']}")

    print("\n=================================")