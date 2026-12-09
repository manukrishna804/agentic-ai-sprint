from agent import ReActAgent
import csv
import time

from pathlib import Path
from datetime import datetime
def save_metrics(result, query, execution_time):

    output_dir = Path(__file__).resolve().parent.parent / "outputs"

    output_dir.mkdir(exist_ok=True)

    csv_file = output_dir / "react_metrics.csv"

    tool_calls = sum(
        1 for step in result["steps"]
        if step["action"] != "final_answer"
    )

    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "query": query,
        "final_answer": result["final_answer"],
        "success": result["success"],
        "total_steps": result["total_steps"],
        "tool_calls": tool_calls,
        "total_tokens": result["total_tokens"],
        "llm_latency": result["total_latency"],
        "execution_time": execution_time
    }

    file_exists = csv_file.exists()

    with open(csv_file, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=row.keys()
        )

        if not file_exists or csv_file.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(row)

    print(f"\nMetrics saved to: {csv_file}")
def main():

    print("\n" + "=" * 55)
    print("          REACT RESEARCH ASSISTANT")
    print("=" * 55)

    print("\nAvailable tools:")
    print("1. Wikipedia Search")
    print("2. Calculator")
    print("3. Date and Time")

    print("\nType 'exit' to quit.")

    # Initialize agent
    agent = ReActAgent(max_steps=8)

    while True:

        print("\n" + "-" * 55)

        query = input("\nEnter your question: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("\nThank you for using ReAct Research Assistant!")
            break

        if not query:
            print("Please enter a valid question.")
            continue

        try:

            start_time = time.perf_counter()

            result = agent.run(query)

            execution_time = round(
                time.perf_counter() - start_time, 3
    )

            save_metrics(result, query, execution_time)

            print("\n" + "=" * 55)
            print("                 FINAL SUMMARY")
            print("=" * 55)

            print("\nAnswer:")
            print(result["final_answer"])

            print("\nExecution Metrics:")
            print("Success:", result["success"])
            print("Total Steps:", result["total_steps"])
            print("Total Tokens:", result["total_tokens"])
            print("Total Latency:", result["total_latency"], "seconds")

        except Exception as e:

            print("\nAgent execution failed:")
            print(e)


if __name__ == "__main__":
    main()