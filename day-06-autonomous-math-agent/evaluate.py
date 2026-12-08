from src.agent import run_agent
from src.evaluation_tasks import EVALUATION_TASKS

def evaluate_agent():

    total_tasks = len(EVALUATION_TASKS)
    successful_tasks = 0

    print("\n========== 10-TASK EVALUATION ==========\n")

    for task in EVALUATION_TASKS:

        print(f"\nTask {task['id']}: {task['query']}")

        try:
            state = run_agent(task["query"])

            expected = task["expected"]
            actual = state.final_answer

            if (
                state.finished
                and actual is not None
                and abs(float(actual) - float(expected)) < 1e-6
            ):
                print("Evaluation: PASS")
                successful_tasks += 1

            else:
                print(f"Evaluation: FAIL | Expected: {expected}, Actual: {actual}")

        except Exception as error:
            print(f"Evaluation: ERROR | {error}")

    success_rate = (successful_tasks / total_tasks) * 100

    print("\n========== FINAL EVALUATION ==========")
    print(f"Total Tasks: {total_tasks}")
    print(f"Successful Tasks: {successful_tasks}")
    print(f"Failed Tasks: {total_tasks - successful_tasks}")
    print(f"Success Rate: {success_rate:.2f}%")


if __name__ == "__main__":
    evaluate_agent()