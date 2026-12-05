import json
import csv
from pathlib import Path

from src.extractor import extract_candidate
# Groq GPT-OSS 20B pricing (USD per 1 million tokens)
INPUT_PRICE = 0.17
OUTPUT_PRICE = 0.36

TOKENS_PER_MILLION = 1_000_000


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "sample_inputs.json"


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

    print("\n========== EXTRACTION EVALUATION ==========\n")
    results = []
    for sample in samples:

        sample_id = sample["id"]
        input_text = sample["input_text"]
        expected = sample["expected"]

        print(f"\nEvaluating Sample {sample_id}...")

        try:
            candidate, metadata = extract_candidate(
                input_text,
                return_metadata=True
            )

            extracted = candidate.model_dump(mode="json")

            successful_extractions += 1

            total_retries += metadata["retries"]
            total_prompt_tokens += metadata["prompt_tokens"]
            total_completion_tokens += metadata["completion_tokens"]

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

            print(f"Sample Accuracy: {accuracy:.2f}%")
            print(f"Retries: {metadata['retries']}")
            print(f"Tokens Used: {metadata['total_tokens']}")

        except Exception as error:

            print(f"Sample {sample_id} failed: {error}")
            total_fields += len(fields)
            results.append({
                "sample_id": sample_id,
                "accuracy": 0,
                "retries": None,
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "total_tokens": 0,
                "cost_usd": 0,
                "status": "failed"
        })

    field_accuracy = (
        total_correct / total_fields * 100
        if total_fields else 0
    )

    valid_output_rate = (
        successful_extractions / len(samples) * 100
        if samples else 0
    )
    document_cost = (
        metadata["prompt_tokens"] * INPUT_PRICE
        + metadata["completion_tokens"] * OUTPUT_PRICE
    ) / TOKENS_PER_MILLION

    total_cost += document_cost

    total_tokens = total_prompt_tokens + total_completion_tokens

    print("\n========== FINAL RESULTS ==========")

    print(f"Total Samples: {len(samples)}")
    print(f"Successful Extractions: {successful_extractions}")
    print(f"Valid Output Rate: {valid_output_rate:.2f}%")
    print(f"Field Accuracy: {field_accuracy:.2f}%")

    print(f"Total Retries: {total_retries}")
    print(f"Total Prompt Tokens: {total_prompt_tokens}")
    print(f"Total Completion Tokens: {total_completion_tokens}")
    print(f"Total Tokens: {total_tokens}")
    print(f"Document Cost: ${document_cost:.8f}")
    average_cost = (
    total_cost / successful_extractions
    if successful_extractions else 0
    )

    print(f"Average Cost Per Document: ${average_cost:.8f}")
    results.append({
        "sample_id": sample_id,
        "accuracy": round(accuracy, 2),
        "retries": metadata["retries"],
        "prompt_tokens": metadata["prompt_tokens"],
        "completion_tokens": metadata["completion_tokens"],
        "total_tokens": metadata["total_tokens"],
        "cost_usd": round(document_cost, 10),
        "status": "success"
    })
    RESULTS_FILE = PROJECT_ROOT / "results.csv"

    with open(RESULTS_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "sample_id",
                "accuracy",
                "retries",
                "prompt_tokens",
                "completion_tokens",
                "total_tokens",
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