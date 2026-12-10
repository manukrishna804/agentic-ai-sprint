import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# --------------------------------------------------
# 1. Load benchmark results
# --------------------------------------------------

project_dir = Path(__file__).resolve().parent.parent

csv_file = project_dir / "results.csv"

output_dir = project_dir / "outputs"
output_dir.mkdir(exist_ok=True)

df = pd.read_csv(csv_file)

print("Benchmark results loaded successfully!")
print(df)


# --------------------------------------------------
# 2. Recall@5 Comparison
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    df["Model"],
    df["Recall_at_5"]
)

plt.title("Recall@5 Comparison")
plt.xlabel("Embedding Models")
plt.ylabel("Recall@5")

plt.ylim(0, 1.1)

plt.tight_layout()

plt.savefig(output_dir / "recall_comparison.png")

plt.show()


# --------------------------------------------------
# 3. Search Latency Comparison
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    df["Model"],
    df["Search_Latency_ms"]
)

plt.title("Average Search Latency Comparison")
plt.xlabel("Embedding Models")
plt.ylabel("Search Latency (ms)")

plt.tight_layout()

plt.savefig(output_dir / "latency_comparison.png")

plt.show()


# --------------------------------------------------
# 4. FAISS Index Size Comparison
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    df["Model"],
    df["Index_Size_KB"]
)

plt.title("FAISS Index Size Comparison")
plt.xlabel("Embedding Models")
plt.ylabel("Index Size (KB)")

plt.tight_layout()

plt.savefig(output_dir / "index_size_comparison.png")

plt.show()


# --------------------------------------------------
# 5. Completion Message
# --------------------------------------------------

print("\nAll benchmark charts generated successfully!")

print("Saved charts inside:", output_dir)