import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.regression_gate import RegressionGate


def main():

    print("\n===================================")
    print("       REGRESSION GATE TEST")
    print("===================================")

    gate = RegressionGate(minimum_accuracy=80)

    test_cases = [
        100,
        90,
        83.33,
        75,
        60
    ]

    for accuracy in test_cases:

        result = gate.evaluate(accuracy)

        print(f"\nAgent Accuracy: {result['accuracy']}%")
        print(f"Required Accuracy: {result['minimum_accuracy']}%")
        print(f"Status: {result['status']}")
        print(f"Message: {result['message']}")

    print("\nRegression gate testing completed.")


if __name__ == "__main__":
    main()