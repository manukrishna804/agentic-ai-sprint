import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.llm_judge import LLMJudge


def main():

    print("\n===================================")
    print("       LLM JUDGE CALIBRATION")
    print("===================================")

    dataset_path = (
        PROJECT_ROOT / "datasets" / "judge_calibration.json"
    )

    output_path = (
        PROJECT_ROOT / "outputs" / "judge_results.json"
    )

    with open(dataset_path, encoding="utf-8") as file:
        samples = json.load(file)

    output_path.parent.mkdir(exist_ok=True)

    # Load previously completed evaluations
    if output_path.exists():

        with open(output_path, encoding="utf-8") as file:
            results = json.load(file)

    else:
        results = []

    completed_ids = {
        result["sample_id"] for result in results
    }

    judge = LLMJudge()

    print(f"\nTotal samples: {len(samples)}")
    print(f"Already evaluated: {len(completed_ids)}")

    for sample in samples:

        if sample["sample_id"] in completed_ids:
            continue

        print(f"\nEvaluating {sample['sample_id']}...")

        try:

            result = judge.evaluate(sample)
            results.append(result)

            # Save immediately after each successful evaluation
            with open(output_path, "w", encoding="utf-8") as file:
                json.dump(results, file, indent=4)

            print(f"Human: {result['human_label']}")
            print(f"Judge: {result['judge_label']}")
            print(f"Reason: {result['reason']}")

        except Exception as error:

            print(f"\nEvaluation stopped: {error}")
            print("Completed results have been saved.")
            break

    # Calculate agreement using completed samples
    if not results:
        print("\nNo evaluations completed.")
        return

    agreement_count = sum(
        result["human_label"] == result["judge_label"]
        for result in results
    )

    agreement = agreement_count / len(results) * 100

    print("\n===================================")
    print("       CALIBRATION RESULTS")
    print("===================================")

    print(f"Total completed: {len(results)}")
    print(f"Agreements: {agreement_count}")
    print(f"Disagreements: {len(results) - agreement_count}")
    print(f"Judge-Human Agreement: {agreement:.2f}%")

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()