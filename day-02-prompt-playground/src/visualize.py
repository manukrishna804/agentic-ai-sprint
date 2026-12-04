
import csv
import os
import matplotlib.pyplot as plt


def load_comparison():
    with open("comparison.csv", "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def create_quality_cost_graph():
    data = load_comparison()

    techniques = [item["technique"] for item in data]
    quality = [float(item["average_quality"]) for item in data]
    cost = [float(item["total_cost"]) for item in data]

    # Different colours for each prompting technique
    colors = {
        "zero_shot": "royalblue",
        "few_shot": "darkorange",
        "role": "seagreen",
        "reasoning": "crimson"
    }

    # Label positions
    label_offsets = {
        "zero_shot": (12, 10),
        "few_shot": (12, 12),
        "role": (18, -30),
        "reasoning": (18, 18)
    }

    plt.figure(figsize=(11, 7))

    # Plot each technique separately
    for i, technique in enumerate(techniques):
        plt.scatter(
            cost[i],
            quality[i],
            s=160,
            color=colors.get(technique, "gray"),
            label=technique.replace("_", " ").title(),
            edgecolors="black",
            linewidths=0.5,
            zorder=3
        )

        plt.annotate(
            technique.replace("_", " ").title(),
            (cost[i], quality[i]),
            xytext=label_offsets.get(technique, (8, 8)),
            textcoords="offset points",
            fontsize=10,
            fontweight="medium"
        )

    # Titles and labels
    plt.xlabel("Total API Cost (USD)", fontsize=12)
    plt.ylabel("Average Response Quality (1–5)", fontsize=12)

    plt.title(
        "Prompt Engineering: Quality vs. Cost",
        fontsize=15,
        fontweight="bold",
        pad=15
    )

    # Styling
    plt.grid(True, linestyle="--", alpha=0.5, zorder=0)
    plt.xticks(fontsize=10)
    plt.yticks(fontsize=10)

    plt.legend(title="Prompting Techniques", loc="lower right")

    plt.tight_layout()

    # Save graph
    os.makedirs("outputs", exist_ok=True)

    plt.savefig(
        "outputs/quality_vs_cost.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    print("Graph saved successfully at outputs/quality_vs_cost.png")


if __name__ == "__main__":
    create_quality_cost_graph()
