from typing_extensions import TypedDict


class ApprovalState(TypedDict):
    action: str
    decision: str
    result: str