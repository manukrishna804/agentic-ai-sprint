import csv
import json
from datetime import datetime
from pathlib import Path
from time import perf_counter

from src.extractor import extract_candidate


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_FILE = PROJECT_ROOT / "app_runs.csv"


def save_result(input_text, output_json, metadata, latency, status, error=""):

    file_exists = RESULTS_FILE.exists() and RESULTS_FILE.stat().st_size > 0

    fieldnames = [
        "timestamp",
        "input_prompt",
        "output_json",
        "attempts",
        "retries",
        "prompt_tokens",
        "completion_tokens",
        "total_tokens",
        "latency_seconds",
        "status",
        "error"
    ]

    row = {
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "input_prompt": input_text,
        "output_json": output_json,
        "attempts": metadata.get("attempts", "") if metadata else "",
        "retries": metadata.get("retries", "") if metadata else "",
        "prompt_tokens": metadata.get("prompt_tokens", "") if metadata else "",
        "completion_tokens": metadata.get("completion_tokens", "") if metadata else "",
        "total_tokens": metadata.get("total_tokens", "") if metadata else "",
        "latency_seconds": round(latency, 3),
        "status": status,
        "error": error
    }

    with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow(row)

    print(f"\nApplication result saved to: {RESULTS_FILE}")


def main():

    print("====================================")
    print("     CANDIDATE INFORMATION EXTRACTOR")
    print("====================================")

    print("\nEnter candidate information.")
    print("Type END on a separate line when finished.\n")

    lines = []

    # Collect multiline input
    while True:

        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    # Convert collected lines into one text string
    text = "\n".join(lines)

    # Check whether user entered anything
    if not text.strip():

        print("No input provided.")
        return

    # Start measuring execution time
    start_time = perf_counter()

    metadata = None

    # Send input to the extractor
    try:

        candidate, metadata = extract_candidate(
            text,
            return_metadata=True
        )

        # Convert Pydantic model into JSON
        output_json = candidate.model_dump_json(indent=4)

        print("\n========== EXTRACTED INFORMATION ==========")

        print(output_json)

        print("\n========== EXECUTION METRICS ==========")

        print("Attempts:", metadata["attempts"])
        print("Retries:", metadata["retries"])
        print("Prompt Tokens:", metadata["prompt_tokens"])
        print("Completion Tokens:", metadata["completion_tokens"])
        print("Total Tokens:", metadata["total_tokens"])
        print("Execution Time:", metadata["latency_seconds"], "seconds")

        # Save successful extraction
        save_result(
            input_text=text,
            output_json=output_json,
            metadata=metadata,
            latency=metadata["latency_seconds"],
            status="success"
        )

    except Exception as error:

        latency = perf_counter() - start_time

        print("\nExtraction failed:", error)

        # Save failed extraction as well
        save_result(
            input_text=text,
            output_json="",
            metadata=metadata,
            latency=latency,
            status="failed",
            error=str(error)
        )


if __name__ == "__main__":
    main()