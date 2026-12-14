import sqlite3

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver

from human_approval.approval_state import ApprovalState
from human_approval.approval import request_approval


def approval_node(state: ApprovalState):
    decision = request_approval(state["action"])
    return {"decision": decision}


def execute_action(state: ApprovalState):
    action = state["action"]
    return {"result": f"Successfully executed: {action}"}


def reject_action(state: ApprovalState):
    return {
        "result": f"Action rejected by human: {state['action']}"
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