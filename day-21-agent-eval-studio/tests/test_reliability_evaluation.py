import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.reliability_evaluator import ReliabilityEvaluator


def main():

    print("\n===================================")
    print("   RELIABILITY EVALUATION")
    print("===================================")

    with open(
        PROJECT_ROOT / "datasets" / "test_scenarios.json",
        encoding="utf-8"
    ) as file:
        scenarios = json.load(file)

    with open(
        PROJECT_ROOT / "outputs" / "reliability_runs.json",
        encoding="utf-8"
    ) as file:
        results = json.load(file)

    evaluator = ReliabilityEvaluator()

    evaluation = evaluator.evaluate(results, scenarios)

    print("\nScenario-wise Results")

    for scenario_id, status in evaluation["scenario_results"].items():

        print(f"\nScenario: {scenario_id}")

        for index, passed in enumerate(status, start=1):
            print(
                f"Run {index}: "
                f"{'PASS' if passed else 'FAIL'}"
            )

    print("\n===================================")
    print("       FINAL RELIABILITY")
    print("===================================")

    print(
        f"Total executions: "
        f"{evaluation['total_executions']}"
    )

    print(
        f"Successful executions: "
        f"{evaluation['successful_executions']}"
    )

    print(
        f"Pass@1: "
        f"{evaluation['pass_at_1']}%"
    )

    print(
        f"Pass@k: "
        f"{evaluation['pass_at_k']}%"
    )

    print(
        f"Pass^k: "
        f"{evaluation['pass_k']}%"
    )

    print("\nReliability evaluation completed!")


if __name__ == "__main__":
    main()