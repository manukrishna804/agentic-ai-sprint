import csv
from pathlib import Path

RESULTS_FILE = Path(__file__).resolve().parent.parent / "results.csv"
# Paid-tier pricing per 1 million tokens (USD)
MODEL_PRICING = {
    "openai/gpt-oss-20b": {
        "input": 0.075,
        "output": 0.30
    },
    "gemini-3.1-flash-lite": {
        "input": 0.25,
        "output": 1.50
    }
}


def calculate_cost(model, input_tokens, output_tokens):
    pricing = MODEL_PRICING[model]

    input_cost = (input_tokens / 1_000_000) * pricing["input"]
    output_cost = (output_tokens / 1_000_000) * pricing["output"]

    return round(input_cost + output_cost, 8)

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