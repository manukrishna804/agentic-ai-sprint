import pandas as pd
import matplotlib.pyplot as plt
import os

CSV_FILE = "results.csv"

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(CSV_FILE)

# Keep only successful tasks
df = df[df["status"] == "Success"].reset_index(drop=True)

# Generate cost chart
plt.figure(figsize=(12, 6))

plt.bar(
    [ f"Task {i+1}" for i in range(len(df)) ],
    df["cost"]
)

plt.title("Estimated API Cost per Task")
plt.xlabel("Task")
plt.ylabel("Estimated Cost (USD)")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "cost_per_task.png"),
    dpi=300
)

plt.show()

print("Cost chart saved successfully!")