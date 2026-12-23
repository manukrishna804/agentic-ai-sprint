import sys
from pathlib import Path

from langchain_core.messages import HumanMessage


# Find the main repository directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate Day-12 source directory
DAY12_SRC = (
    PROJECT_ROOT
    / "day-12-stateful-ai-assistant"
    / "src"
)

# Validate directory
if not DAY12_SRC.exists():
    raise FileNotFoundError(
        f"Day-12 source directory not found: {DAY12_SRC}"
    )

# Add Day-12 source to Python path
sys.path.insert(0, str(DAY12_SRC))

# Import existing LangGraph
from graph import graph


class TargetAgent:

    def __init__(self):
        self.graph = graph

    def chat(self, message, user_id="eval_user"):

        config = {
            "configurable": {
                "thread_id": user_id
            }
        }

        state = {
            "messages": [
                HumanMessage(content=message)
            ],
            "summary": ""
        }

        result = self.graph.invoke(
            state,
            config=config
        )

        return result["messages"][-1].content