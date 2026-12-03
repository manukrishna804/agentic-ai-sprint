import csv
from pathlib import Path

RESULTS_FILE = Path(__file__).resolve().parent.parent / "results.csv"

def log_metrics(model, input_tokens, output_tokens, ttft, total_latency, estimated_cost=0.0):
    file_exists = RESULTS_FILE.exists() and RESULTS_FILE.stat().st_size > 0

    with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "model", "input_tokens", "output_tokens",
            "ttft", "total_latency", "estimated_cost"
        ])

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "ttft": ttft,
            "total_latency": total_latency,
            "estimated_cost": estimated_cost
        })