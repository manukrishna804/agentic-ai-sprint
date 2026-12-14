from typing import Literal
from langgraph.types import interrupt


def request_approval(action: str) -> Literal["approved", "rejected"]:

    decision = interrupt({
        "message": "Human approval required!",
        "action": action,
        "question": f"Do you approve this action: {action}?"
    })

    if decision:
        return "approved"

    return "rejected"