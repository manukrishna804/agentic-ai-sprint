
import json
import csv
from pathlib import Path
from collections import defaultdict

from classifier import classify_intent


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = BASE_DIR / "data" / "evaluation_queries.json"
OUTPUT_PATH = BASE_DIR / "outputs" / "routing_results.csv"


def load_dataset():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def evaluate_routing():

    dataset = load_dataset()

    results = []
    correct = 0

    class_results = defaultdict(lambda: {
        "total": 0,
        "correct": 0
    })

    print("\n========== ROUTING EVALUATION ==========\n")

    for index, item in enumerate(dataset, start=1):

        query = item["query"]
        expected = item["expected_intent"]

        prediction = classify_intent(query)

        predicted = prediction.intent
        confidence = prediction.confidence

        is_correct = expected == predicted

        if is_correct:
            correct += 1

        class_results[expected]["total"] += 1

        if is_correct:
            class_results[expected]["correct"] += 1

        status = "PASS" if is_correct else "FAIL"

        print(f"{index}. Query: {query}")
        print(f"   Expected: {expected}")
        print(f"   Predicted: {predicted}")
        print(f"   Confidence: {confidence:.2f}")
        print(f"   Status: {status}")
        print("-" * 50)

        results.append({
            "query": query,
            "expected_intent": expected,
            "predicted_intent": predicted,
            "confidence": confidence,
            "correct": is_correct
        })

    # Overall accuracy
    accuracy = (correct / len(dataset)) * 100

    print("\n========== EVALUATION SUMMARY ==========")

    print(f"Total Queries: {len(dataset)}")
    print(f"Correct Predictions: {correct}")
    print(f"Incorrect Predictions: {len(dataset) - correct}")
    print(f"Overall Accuracy: {accuracy:.2f}%")

    # Per-class accuracy
    print("\n========== CLASS-WISE ACCURACY ==========")

    for intent, values in class_results.items():

        class_accuracy = (
            values["correct"] / values["total"]
        ) * 100

        print(
            f"{intent.upper()}: "
            f"{values['correct']}/{values['total']} "
            f"({class_accuracy:.2f}%)"
        )

    # Save CSV results
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "query",
                "expected_intent",
                "predicted_intent",
                "confidence",
                "correct"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    evaluate_routing()
