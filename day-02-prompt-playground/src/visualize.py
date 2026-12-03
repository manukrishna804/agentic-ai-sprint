import csv
import os
import matplotlib.pyplot as plt


def load_comparison():

    with open("comparison.csv", "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def create_quality_cost_graph():

    data = load_comparison()

    techniques = [item["technique"] for item in data]

    quality = [
        float(item["average_quality"])
        for item in data
    ]

    cost = [
        float(item["total_cost"])
        for item in data
    ]

    plt.figure(figsize=(10, 6))

    plt.scatter(cost, quality, s=120)

    for i, technique in enumerate(techniques):
        plt.annotate(
            technique,
            (cost[i], quality[i]),
            xytext=(7, 7),
            textcoords="offset points"
        )

    plt.xlabel("Total API Cost (USD)")
    plt.ylabel("Average Quality Score (1-5)")

    plt.title("Prompting Techniques: Quality vs Cost")

    plt.grid(True)

    plt.tight_layout()

    os.makedirs("outputs", exist_ok=True)

    plt.savefig(
        "outputs/quality_vs_cost.png",
        dpi=300
    )

    plt.show()

    print("Graph saved successfully!")


if __name__ == "__main__":
    create_quality_cost_graph()