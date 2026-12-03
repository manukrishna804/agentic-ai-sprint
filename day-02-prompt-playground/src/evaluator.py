import csv
from collections import defaultdict


def load_csv(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def evaluate_techniques():
    results = load_csv("results.csv")
    evaluations = load_csv("evaluations.csv")

    scores = {}

    for item in evaluations:
        key = (item["question_id"], item["technique"])
        scores[key] = float(item["quality_score"])

    summary = defaultdict(lambda: {
        "total_tokens": 0,
        "total_cost": 0.0,
        "total_latency": 0.0,
        "quality_scores": [],
        "count": 0
    })

    for item in results:
        technique = item["technique"]

        summary[technique]["total_tokens"] += int(item["total_tokens"])
        summary[technique]["total_cost"] += float(item["total_cost"])
        summary[technique]["total_latency"] += float(item["latency"])
        summary[technique]["count"] += 1

        key = (item["question_id"], technique)

        if key in scores:
            summary[technique]["quality_scores"].append(scores[key])

    output = []

    print("\n" + "=" * 85)
    print("QUALITY VS COST COMPARISON")
    print("=" * 85)

    print(
        f"{'Technique':<15}"
        f"{'Avg Quality':<15}"
        f"{'Total Tokens':<15}"
        f"{'Avg Latency':<15}"
        f"{'Total Cost ($)':<15}"
    )

    for technique, data in summary.items():

        count = data["count"]

        avg_quality = (
            sum(data["quality_scores"]) / len(data["quality_scores"])
            if data["quality_scores"] else 0
        )

        avg_latency = data["total_latency"] / count

        row = {
            "technique": technique,
            "average_quality": round(avg_quality, 2),
            "total_tokens": data["total_tokens"],
            "average_latency": round(avg_latency, 4),
            "total_cost": round(data["total_cost"], 8)
        }

        output.append(row)

        print(
            f"{technique:<15}"
            f"{avg_quality:<15.2f}"
            f"{data['total_tokens']:<15}"
            f"{avg_latency:<15.4f}"
            f"${data['total_cost']:.8f}"
        )

    with open("comparison.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "technique",
                "average_quality",
                "total_tokens",
                "average_latency",
                "total_cost"
            ]
        )

        writer.writeheader()
        writer.writerows(output)

    print("\nComparison saved to comparison.csv")


if __name__ == "__main__":
    evaluate_techniques()