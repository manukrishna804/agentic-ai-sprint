import matplotlib.pyplot as plt
import os

labels = ["Original Conversation", "Summarized Memory"]
tokens = [100, 69]

plt.figure(figsize=(8, 5))

bars = plt.bar(labels, tokens)

plt.title("Day 12 - Conversation Token Reduction")
plt.ylabel("Number of Tokens")
plt.xlabel("Memory Representation")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        str(int(height)),
        ha="center",
        va="bottom"
    )

plt.figtext(
    0.5, 0.01,
    "Token reduction: 31%",
    ha="center",
    fontsize=11
)

plt.tight_layout()

output_dir = os.path.join("..", "outputs")
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "token_savings_chart.png")

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print("Chart saved successfully at:", output_path)