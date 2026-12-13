from typing import TypedDict


class AgentState(TypedDict):

    query: str

    intent: str

    confidence: float

    reason: str

    response: str