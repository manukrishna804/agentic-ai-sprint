import os
import time
import sqlite3

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver

from backend.agent.state import WorkflowState
from backend.execution.workflow_executor import WorkflowExecutor

from backend.execution.control_store import (
    is_stop_requested,
    clear_stop_request
)


def execute_current_step(state: WorkflowState):

    execution_id = state["execution_id"]

    current_index = state["current_step"]
    steps = state["workflow_steps"]

    if current_index >= len(steps):
        return {
            "execution_status": "completed"
        }

    step = steps[current_index]

    action = step["action"]
    step_name = step["name"]

    print(f"\nExecuting: {step_name}")

    # Optional pacing for interactive demonstrations
    step_delay = int(os.getenv("DURABLEOPS_STEP_DELAY", "0"))

    if step_delay > 0:
        print(f"Starting operation in {step_delay} seconds...")
        time.sleep(step_delay)

    # Initialize executor using the user's prompt.
    executor = WorkflowExecutor(
        user_request=state.get("user_request", "")
    )

    # Execute the requested operation.
    result = executor.execute_action(
        action,
        state.get("step_results", {}),
        execution_id=execution_id
    )

    if not result.get("success"):

        return {
            "execution_status": "failed",
            "error_message": str(result)
        }

    completed = state.get("completed_steps", [])
    results = state.get("step_results", {})

    next_step = current_index + 1

    # Record completed operation.
    updates = {
        "completed_steps": completed + [action],

        "step_results": {
            **results,
            action: result
        },

        "current_step": next_step,
        "execution_status": "running"
    }

    # Save website information in workflow state.
    if "website_path" in result:
        updates["website_path"] = result["website_path"]

    if "url" in result:
        updates["website_url"] = result["url"]

    if "files_created" in result:
        updates["generated_files"] = result["files_created"]

    # Check whether the user requested a stop.
    if is_stop_requested(execution_id):

        clear_stop_request(execution_id)

        print("\nSTOP REQUEST RECEIVED")
        print("Workflow paused safely.")

        updates["execution_status"] = "paused"

        return updates

    if next_step >= len(steps):
        updates["execution_status"] = "completed"

    return updates


def route_execution(state: WorkflowState):

    status = state["execution_status"]

    if status in ["failed", "paused", "completed"]:
        return "end"

    return "continue"


def build_durable_graph():

    graph = StateGraph(WorkflowState)

    graph.add_node(
        "execute_step",
        execute_current_step
    )

    graph.add_edge(
        START,
        "execute_step"
    )

    graph.add_conditional_edges(
        "execute_step",
        route_execution,
        {
            "continue": "execute_step",
            "end": END
        }
    )

    connection = sqlite3.connect(
        "durableops_checkpoints.db",
        check_same_thread=False
    )

    checkpointer = SqliteSaver(connection)

    app = graph.compile(
        checkpointer=checkpointer
    )

    return app