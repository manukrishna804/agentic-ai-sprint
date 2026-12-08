import csv
import os

CSV_FILE = "results.csv"


def save_result(result):
    file_exists = os.path.isfile(CSV_FILE) and os.path.getsize(CSV_FILE) > 0

    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "task",
                "status",
                "steps",
                "llm_calls",
                "tool_calls",
                "input_tokens",
                "output_tokens",
                "total_tokens",
                "latency",
                "cost",
                "final_answer"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(result)