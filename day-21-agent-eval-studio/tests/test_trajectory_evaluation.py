import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.trajectory_evaluator import TrajectoryEvaluator


def main():

    print("\n===================================")
    print("      TRAJECTORY EVALUATION")
    print("===================================")

    with open(
        PROJECT_ROOT / "outputs" / "simulation_results.json",
        encoding="utf-8"
    ) as file:
        simulation_results = json.load(file)

    evaluator = TrajectoryEvaluator()

    total_turns = 0
    total_valid = 0
    total_empty = 0

    for simulation in simulation_results:

        result = evaluator.evaluate(simulation)

        print(f"\nScenario: {simulation['scenario_name']}")

        for detail in result["details"]:

            print(f"\nTurn: {detail['turn']}")
            print(f"User: {detail['user_message']}")
            print(f"Agent: {detail['agent_response'][:120]}")
            print(f"Status: {detail['status']}")

        print(f"\nCompletion Rate: {result['completion_rate']}%")

        total_turns += result["total_turns"]
        total_valid += result["valid_responses"]
        total_empty += result["empty_responses"]

    overall_rate = (
        total_valid / total_turns * 100
        if total_turns else 0
    )

    print("\n===================================")
    print("       TRAJECTORY RESULTS")
    print("===================================")

    print(f"Total turns: {total_turns}")
    print(f"Valid responses: {total_valid}")
    print(f"Empty responses: {total_empty}")
    print(f"Overall completion rate: {overall_rate:.2f}%")

    print("\nTrajectory evaluation completed!")


if __name__ == "__main__":
    main()