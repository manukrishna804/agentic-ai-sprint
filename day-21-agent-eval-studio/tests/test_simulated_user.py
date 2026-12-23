import sys
import json

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))

from agent.target_agent import TargetAgent
from simulator.simulated_user import SimulatedUser


def main():

    print("\n===================================")
    print("     AGENTEVAL - SIMULATED USER")
    print("===================================")

    # Initialize target agent
    agent = TargetAgent()

    # Initialize simulator
    simulator = SimulatedUser(agent)

    # Load test scenarios
    dataset_path = PROJECT_ROOT / "datasets" / "test_scenarios.json"

    with open(dataset_path, "r", encoding="utf-8") as file:
        scenarios = json.load(file)

    all_results = []

    # Execute scenarios
    for scenario in scenarios:

        result = simulator.run_scenario(scenario)

        all_results.append(result)

    # Save results
    simulator.save_results(all_results)

    print("\n===================================")
    print("   SIMULATION COMPLETED")
    print("===================================")

    print(f"Total scenarios: {len(all_results)}")

    total_turns = sum(
        result["total_turns"]
        for result in all_results
    )

    print(f"Total conversation turns: {total_turns}")


if __name__ == "__main__":
    main()