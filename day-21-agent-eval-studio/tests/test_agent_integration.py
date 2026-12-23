import sys
from pathlib import Path

# Add Day-21 project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from agent.target_agent import TargetAgent


def main():

    print("\n================================")
    print("       AGENTEVAL STUDIO")
    print("================================")

    agent = TargetAgent()

    print("\nConnecting to Day-12 Stateful AI Agent...")

    response = agent.chat(
        "Hello! Introduce yourself.",
        user_id="integration_test"
    )

    print("\nAgent Response:")
    print(response)

    print("\n================================")
    print("   AGENT INTEGRATION SUCCESSFUL")
    print("================================")


if __name__ == "__main__":
    main()