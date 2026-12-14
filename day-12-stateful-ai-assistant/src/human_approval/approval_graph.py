import sqlite3
from pathlib import Path

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver

from human_approval.approval_state import ApprovalState
from human_approval.approval import request_approval


# Only files inside this directory can be deleted
DEMO_DIR = Path(__file__).resolve().parents[2] / "demo_files"


def approval_node(state: ApprovalState):
    decision = request_approval(state["action"])
    return {"decision": decision}


def execute_action(state: ApprovalState):

    filename = state["target_file"]

    # Resolve and validate the target path
    target = (DEMO_DIR / filename).resolve()

    if target.parent != DEMO_DIR.resolve():
        return {"result": "Deletion blocked: invalid file path."}

    if not target.is_file():
        return {"result": "File not found. Nothing was deleted."}

    target.unlink()

    return {
        "result": f"Successfully deleted file: {filename}"
    }


def reject_action(state: ApprovalState):

    return {
        "result": f"Deletion rejected. File preserved: {state['target_file']}"
    }


def route_after_approval(state: ApprovalState):

    if state["decision"] == "approved":
        return "execute"

    return "reject"


builder = StateGraph(ApprovalState)

builder.add_node("approval", approval_node)
builder.add_node("execute", execute_action)
builder.add_node("reject", reject_action)

builder.add_edge(START, "approval")

builder.add_conditional_edges(
    "approval",
    route_after_approval,
    {
        "execute": "execute",
        "reject": "reject"
    }
)

builder.add_edge("execute", END)
builder.add_edge("reject", END)


conn = sqlite3.connect("checkpoints.db", check_same_thread=False)

checkpointer = SqliteSaver(conn)
checkpointer.setup()

approval_graph = builder.compile(checkpointer=checkpointer)