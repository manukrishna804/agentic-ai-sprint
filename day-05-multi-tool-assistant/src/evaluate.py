import csv
import os

# Path to results.csv
RESULTS_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "results.csv"
)

# Test queries and their expected tools
TEST_CASES = {
    "What is the current weather in Kochi?": "get_weather",

    "What is the weather in Bengaluru?": "get_weather",

    "What day of the week is Christmas 2026?": "get_datetime",

    "How many days are left until New Year 2027?": "get_datetime",

    "Search for the latest developments in Agentic AI.": "web_search"
}


def evaluate_tool_accuracy():

    if not os.path.exists(RESULTS_FILE):
        print("results.csv not found!")
        return

    latest_results = {}

    # Read CSV and retain the latest result for each query
    with open(RESULTS_FILE, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            query = row["query"].strip()

            if query in TEST_CASES:
                latest_results[query] = row

    correct = 0
    total = 0

    print("\n========== TOOL SELECTION EVALUATION ==========\n")

    for query, expected_tool in TEST_CASES.items():

        if query not in latest_results:
            print("NOT TESTED:", query)
            continue

        actual_tool = latest_results[query]["selected_tools"].strip()

        is_correct = actual_tool == expected_tool

        total += 1

        if is_correct:
            correct += 1

        print("Query:", query)
        print("Expected Tool:", expected_tool)
        print("Actual Tool:", actual_tool or "None")
        print("Result:", "PASS" if is_correct else "FAIL")
        print("------------------------------------------")

    if total > 0:

        accuracy = (correct / total) * 100

        print("\n========== FINAL RESULTS ==========")
        print("Total Evaluated:", total)
        print("Correct Selections:", correct)
        print("Incorrect Selections:", total - correct)
        print(f"Tool Selection Accuracy: {accuracy:.2f}%")
        print("===================================")

    else:
        print("No matching test queries found.")

if __name__ == "__main__":
    evaluate_tool_accuracy()