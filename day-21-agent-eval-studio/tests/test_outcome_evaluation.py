import sys
import json

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))
from evaluation.regression_gate import RegressionGate

from evaluation.outcome_evaluator import OutcomeEvaluator


def main():

    print("\n===================================")
    print("     OUTCOME EVALUATION ENGINE")
    print("===================================")

    # Load scenarios
    with open(
        PROJECT_ROOT / "datasets" / "test_scenarios.json",
        encoding="utf-8"
    ) as file:

        scenarios = json.load(file)

    # Load simulation results
    with open(
        PROJECT_ROOT / "outputs" / "simulation_results.json",
        encoding="utf-8"
    ) as file:

        simulation_results = json.load(file)

    evaluator = OutcomeEvaluator()

    total_tests = 0
    total_passed = 0

    for scenario, simulation in zip(
        scenarios, simulation_results
    ):

        result = evaluator.evaluate(
            simulation,
            scenario
        )

        print(f"\nScenario: {scenario['name']}")

        for detail in result["details"]:

            print(f"\nTurn: {detail['turn']}")
            print(f"Expected: {detail['expected']}")
            print(f"Actual: {detail['actual'][:150]}")
            print(f"Status: {detail['status']}")

        print(f"\nAccuracy: {result['accuracy']}%")

        total_tests += result["total_tests"]
        total_passed += result["passed"]

    overall_accuracy = (
        total_passed / total_tests * 100
        if total_tests else 0
    )

    print("\n===================================")
    print("         FINAL RESULTS")
    print("===================================")

    print(f"Total tests: {total_tests}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_tests - total_passed}")
    print(f"Overall accuracy: {overall_accuracy:.2f}%")
     # Regression Gate
    print("\n===================================")
    print("       REGRESSION GATE")
    print("===================================")

    gate = RegressionGate(minimum_accuracy=80)

    gate_result = gate.evaluate(overall_accuracy)

    print(f"Actual Accuracy: {gate_result['accuracy']}%")
    print(f"Required Accuracy: {gate_result['minimum_accuracy']}%")
    print(f"Regression Status: {gate_result['status']}")
    print(gate_result["message"])
    print("\nEvaluation completed!")
    if gate_result["status"] == "FAIL":
        sys.exit(1)


if __name__ == "__main__":
    main()