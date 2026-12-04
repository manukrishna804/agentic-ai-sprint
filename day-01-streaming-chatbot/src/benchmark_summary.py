import csv
from pathlib import Path
from statistics import mean

RESULTS_FILE = Path(__file__).resolve().parent.parent / "results.csv"

models = {}

with open(RESULTS_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        model = row["model"]
        models.setdefault(model, []).append(row)

print("\n" + "=" * 75)
print("             DAY 1 - LLM BENCHMARK SUMMARY")
print("=" * 75)

for model, records in models.items():
    records = records[:5]
    valid_ttft = [
        float(r["ttft"]) for r in records
        if float(r["ttft"]) > 0
    ]

    avg_latency = mean(float(r["total_latency"]) for r in records)
    avg_cost = mean(float(r["estimated_cost"]) for r in records)

    print(f"\nModel: {model}")
    print("-" * 55)
    print(f"Number of tests       : {len(records)}")
    print(f"Average TTFT          : {mean(valid_ttft):.4f} seconds")
    print(f"Average Total Latency : {avg_latency:.4f} seconds")
    print(f"Average Estimated Cost: ${avg_cost:.8f}")

print("\n" + "=" * 75)
print("Benchmark completed successfully!")
print("=" * 75)