import asyncio
import os
import time
import json
import csv
import statistics

from pathlib import Path
from dotenv import load_dotenv
from fastmcp import Client


# Load environment variables
load_dotenv()

ADMIN_TOKEN = os.getenv("MCP_ADMIN_TOKEN")

if not ADMIN_TOKEN:
    raise RuntimeError("MCP_ADMIN_TOKEN not found in .env")


MCP_URL = "http://127.0.0.1:8000/mcp"

TOTAL_CALLS = 100


async def benchmark():

    latencies = []
    successful_calls = 0
    failed_calls = 0

    print("\n===== CLOUDOPS MCP BENCHMARK =====")
    print(f"Target calls: {TOTAL_CALLS}")
    print("Tool: docker_list_containers\n")

    client = Client(
        MCP_URL,
        auth=ADMIN_TOKEN
    )

    start_total = time.perf_counter()

    async with client:

        tools = await client.list_tools()

        available_tools = [
            tool.name for tool in tools
        ]

        if "docker_list_containers" not in available_tools:
            raise RuntimeError(
                "docker_list_containers is not available. "
                "Check your admin token and server configuration."
            )

        print("MCP connection established.")
        print("Starting benchmark...\n")

        for i in range(TOTAL_CALLS):

            start = time.perf_counter()

            try:

                result = await client.call_tool(
                    "docker_list_containers",
                    {}
                )

                latency = (
                    time.perf_counter() - start
                ) * 1000

                latencies.append(latency)

                if result.is_error:
                    failed_calls += 1
                    status = "FAILED"
                else:
                    successful_calls += 1
                    status = "SUCCESS"

                print(
                    f"Call {i + 1:03d}: "
                    f"{latency:.2f} ms | {status}"
                )

            except Exception as e:

                latency = (
                    time.perf_counter() - start
                ) * 1000

                latencies.append(latency)
                failed_calls += 1

                print(
                    f"Call {i + 1:03d}: "
                    f"{latency:.2f} ms | ERROR: {e}"
                )

    total_time = time.perf_counter() - start_total

    if not latencies:
        raise RuntimeError("No benchmark calls were completed.")

    success_rate = (
        successful_calls / TOTAL_CALLS
    ) * 100

    summary = {
        "total_calls": TOTAL_CALLS,
        "successful_calls": successful_calls,
        "failed_calls": failed_calls,
        "success_rate_percent": round(success_rate, 2),
        "average_latency_ms": round(
            statistics.mean(latencies), 2
        ),
        "minimum_latency_ms": round(
            min(latencies), 2
        ),
        "maximum_latency_ms": round(
            max(latencies), 2
        ),
        "p50_latency_ms": round(
            statistics.median(latencies), 2
        ),
        "p95_latency_ms": round(
            sorted(latencies)[int(0.95 * len(latencies)) - 1], 2
        ),
        "total_execution_time_seconds": round(
            total_time, 2
        )
    }

    print("\n===== BENCHMARK RESULTS =====")

    for key, value in summary.items():
        print(f"{key}: {value}")

    # Save results
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    with open(
        output_dir / "benchmark_results.json",
        "w"
    ) as file:
        json.dump(summary, file, indent=4)

    with open(
        output_dir / "benchmark_latency.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "call_number",
            "latency_ms"
        ])

        for index, latency in enumerate(latencies, 1):
            writer.writerow([index, round(latency, 2)])

    print("\nResults saved:")
    print("outputs/benchmark_results.json")
    print("outputs/benchmark_latency.csv")


if __name__ == "__main__":
    asyncio.run(benchmark())