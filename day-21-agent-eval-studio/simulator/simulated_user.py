import json
import time
from pathlib import Path

from agent.target_agent import TargetAgent


class SimulatedUser:

    def __init__(self, agent):

        self.agent = agent

    def run_scenario(self, scenario, run_id="default"):

        scenario_id = scenario["scenario_id"]
        user_id = f"simulation_{scenario_id}_{run_id}"

        print(f"\nStarting Scenario: {scenario['name']}")

        conversation = []

        start_time = time.perf_counter()

        for index, message in enumerate(
            scenario["messages"], start=1
        ):

            print(f"\nTurn {index}")
            print(f"User: {message}")

            response = self.agent.chat(
                message,
                user_id=user_id
            )

            print(f"Agent: {response}")

            conversation.append({
                "turn": index,
                "user": message,
                "agent": response
            })

        latency = time.perf_counter() - start_time

        result = {
            "scenario_id": scenario_id,
            "scenario_name": scenario["name"],
            "total_turns": len(conversation),
            "latency_seconds": round(latency, 2),
            "conversation": conversation
        }

        return result

    def save_results(self, results):

        output_dir = Path("outputs")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / "simulation_results.json"

        with open(output_file, "w", encoding="utf-8") as file:

            json.dump(
                results,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"\nResults saved to: {output_file}")