import json
import csv
import time
from pathlib import Path

from src.extractor import extract_candidate


# Groq GPT-OSS 20B pricing (USD per 1 million tokens)
INPUT_PRICE = 0.17
OUTPUT_PRICE = 0.36

TOKENS_PER_MILLION = 1_000_000


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "sample_inputs.json"
RESULTS_FILE = PROJECT_ROOT / "results.csv"


def evaluate():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        samples = json.load(file)

    fields = [
        "name",
        "age",
        "degree",
        "college",
        "skills",
        "job_role"
    ]

    total_correct = 0
    total_fields = 0
    successful_extractions = 0

    total_retries = 0
    total_prompt_tokens = 0
    total_completion_tokens = 0
    total_cost = 0.0
    total_latency = 0.0

    results = []

    print("\n========== EXTRACTION EVALUATION ==========\n")

    for sample in samples:

        sample_id = sample["id"]
        input_text = sample["input_text"]
        expected = sample["expected"]

        print(f"\nEvaluating Sample {sample_id}...")

        start_time = time.perf_counter()

        try:

            # Extract candidate information
            candidate, metadata = extract_candidate(
                input_text,
                return_metadata=True
            )

            # Convert Pydantic model into a Python dictionary
            extracted = candidate.model_dump(mode="json")

            # Convert extracted dictionary into JSON string
            output_json = json.dumps(
                extracted,
                ensure_ascii=False
            )

            # Get execution time
            latency_seconds = metadata.get(
                "latency_seconds",
                time.perf_counter() - start_time
            )

            successful_extractions += 1

            # Track token usage and retries
            total_retries += metadata["retries"]

            total_prompt_tokens += metadata["prompt_tokens"]

            total_completion_tokens += metadata["completion_tokens"]

            total_latency += latency_seconds

            # Calculate field accuracy
            correct_fields = 0

            for field in fields:

                expected_value = expected.get(field)
                extracted_value = extracted.get(field)

                is_correct = expected_value == extracted_value

                if is_correct:
                    correct_fields += 1
                    print(f"{field}: CORRECT")

                else:
                    print(f"{field}: INCORRECT")
                    print(f"    Expected: {expected_value}")
                    print(f"    Extracted: {extracted_value}")

            total_correct += correct_fields
            total_fields += len(fields)

            accuracy = correct_fields / len(fields) * 100

            # Calculate cost for this document
            document_cost = (
                metadata["prompt_tokens"] * INPUT_PRICE
                + metadata["completion_tokens"] * OUTPUT_PRICE
            ) / TOKENS_PER_MILLION

            total_cost += document_cost

            print(f"\nSample Accuracy: {accuracy:.2f}%")
            print(f"Retries: {metadata['retries']}")
            print(f"Tokens Used: {metadata['total_tokens']}")
            print(f"Execution Time: {latency_seconds:.3f} seconds")
            print(f"Document Cost: ${document_cost:.8f}")

            # Store this sample's results
            results.append({
                "sample_id": sample_id,
                "input_prompt": input_text,
                "output_json": output_json,
                "accuracy": round(accuracy, 2),
                "retries": metadata["retries"],
                "prompt_tokens": metadata["prompt_tokens"],
                "completion_tokens": metadata["completion_tokens"],
                "total_tokens": metadata["total_tokens"],
                "latency_seconds": round(latency_seconds, 3),
                "cost_usd": round(document_cost, 10),
                "status": "success"
            })

        except Exception as error:

            latency_seconds = time.perf_counter() - start_time

            print(f"Sample {sample_id} failed: {error}")

            total_fields += len(fields)
            total_latency += latency_seconds

            # Store failed sample as well
            results.append({
                "sample_id": sample_id,
                "input_prompt": input_text,
                "output_json": "",
                "accuracy": 0,
                "retries": None,
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "total_tokens": 0,
                "latency_seconds": round(latency_seconds, 3),
                "cost_usd": 0,
                "status": "failed"
            })

    # Calculate overall metrics
    field_accuracy = (
        total_correct / total_fields * 100
        if total_fields else 0
    )

    valid_output_rate = (
        successful_extractions / len(samples) * 100
        if samples else 0
    )

    total_tokens = total_prompt_tokens + total_completion_tokens

    average_cost = (
        total_cost / successful_extractions
        if successful_extractions else 0
    )

    average_latency = (
        total_latency / len(samples)
        if samples else 0
    )

    # Display final results
    print("\n========== FINAL RESULTS ==========")

    print(f"Total Samples: {len(samples)}")
    print(f"Successful Extractions: {successful_extractions}")

    print(f"Valid Output Rate: {valid_output_rate:.2f}%")
    print(f"Field Accuracy: {field_accuracy:.2f}%")

    print(f"\nTotal Retries: {total_retries}")

    print(f"Total Prompt Tokens: {total_prompt_tokens}")
    print(f"Total Completion Tokens: {total_completion_tokens}")
    print(f"Total Tokens: {total_tokens}")

    print(f"\nTotal Estimated Cost: ${total_cost:.8f}")
    print(f"Average Cost Per Document: ${average_cost:.8f}")

    print(f"Total Execution Time: {total_latency:.3f} seconds")
    print(f"Average Execution Time: {average_latency:.3f} seconds")

    # Save results to CSV
    with open(RESULTS_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "sample_id",
                "input_prompt",
                "output_json",
                "accuracy",
                "retries",
                "prompt_tokens",
                "completion_tokens",
                "total_tokens",
                "latency_seconds",
                "cost_usd",
                "status"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to: {RESULTS_FILE}")

    print("\n===================================")


if __name__ == "__main__":
    evaluate()