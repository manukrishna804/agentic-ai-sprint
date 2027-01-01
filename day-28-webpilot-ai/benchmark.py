import asyncio
import csv
import os
import time

from browser_agent.planner import create_task_plan
from browser_agent.browser import execute_browser_task
from browser_agent.extractor import extract_structured_data


URL = "https://www.python.org"
INSTRUCTION = (
    "Search for Python and extract important page titles "
    "and descriptions."
)


def run_benchmark():
    timings = {}

    total_start = time.perf_counter()

    # 1. Measure AI planning
    start = time.perf_counter()
    plan = create_task_plan(INSTRUCTION)
    timings["planning_seconds"] = round(
        time.perf_counter() - start, 2
    )

    # 2. Measure browser execution
    start = time.perf_counter()
    browser_result = asyncio.run(
        execute_browser_task(URL, plan)
    )
    timings["browser_seconds"] = round(
        time.perf_counter() - start, 2
    )

    # 3. Measure structured extraction
    start = time.perf_counter()
    extracted_data = extract_structured_data(
        browser_result["content"],
        plan["output_fields"]
    )
    timings["extraction_seconds"] = round(
        time.perf_counter() - start, 2
    )

    timings["total_seconds"] = round(
        time.perf_counter() - total_start, 2
    )

    timings["extracted_items"] = len(
        extracted_data.items
    )

    # Save benchmark results
    os.makedirs("outputs/results", exist_ok=True)

    file_path = "outputs/results/benchmark.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=timings.keys()
        )
        writer.writeheader()
        writer.writerow(timings)

    print("\n========== WEBPILOT AI BENCHMARK ==========")

    for metric, value in timings.items():
        print(f"{metric}: {value}")

    print(f"\nBenchmark saved to: {file_path}")


if __name__ == "__main__":
    run_benchmark()