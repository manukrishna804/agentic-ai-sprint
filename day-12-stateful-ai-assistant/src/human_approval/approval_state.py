from typing_extensions import TypedDict


class ApprovalState(TypedDict):
    action: str
    target_file: str
    decision: str
    result: str