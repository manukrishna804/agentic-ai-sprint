import csv
from pathlib import Path


def save_results(results):

    project_dir = Path(__file__).resolve().parent.parent
    csv_file = project_dir / "results.csv"

    fieldnames = [
        "Model",
        "Embedding_Dimensions",
        "Index_Size_KB",
        "Indexing_Time_Seconds",
        "Search_Latency_ms",
        "Recall_at_5"
    ]

    with open(
        csv_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nBenchmark results saved successfully!")
    print("File location:", csv_file)