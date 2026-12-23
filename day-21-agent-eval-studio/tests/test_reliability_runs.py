import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from agent.target_agent import TargetAgent
from simulator.simulated_user import SimulatedUser


def main():

    print("\n===================================")
    print("    AGENT RELIABILITY EXPERIMENT")
    print("===================================")

    with open(
        PROJECT_ROOT / "datasets" / "test_scenarios.json",
        encoding="utf-8"
    ) as file:
        scenarios = json.load(file)

    agent = TargetAgent()
    simulator = SimulatedUser(agent)

    total_runs = 2
    all_results = []

    for run_number in range(1, total_runs + 1):

        print(f"\n========== RUN {run_number} ==========")

        for scenario in scenarios:

            result = simulator.run_scenario(
                scenario,
                run_id=f"run_{run_number}"
            )

            result["run_number"] = run_number

            all_results.append(result)

    output_file = (
        PROJECT_ROOT
        / "outputs"
        / "reliability_runs.json"
    )

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4, ensure_ascii=False)

    print("\n===================================")
    print("      EXPERIMENT COMPLETED")
    print("===================================")

    print(f"Total runs: {total_runs}")
    print(f"Scenarios per run: {len(scenarios)}")
    print(f"Total simulations: {len(all_results)}")

    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":
    main()