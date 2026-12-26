from uuid import uuid4

from backend.execution.control_store import clear_stop_request
from backend.agent.planner import generate_workflow
from backend.agent.durable_graph import build_durable_graph


def run_agent(user_request: str, execution_id: str = None):

    print("\nGenerating website workflow plan...")

    if execution_id is None:
        execution_id = str(uuid4())

    workflow = generate_workflow(user_request)

    print(f"\nWorkflow: {workflow['workflow_name']}")

    app = build_durable_graph()

    initial_state = {
        "execution_id": execution_id,
        "user_request": user_request,

        "workflow_steps": workflow["steps"],

        "current_step": 0,
        "completed_steps": [],

        "step_results": {},

        "execution_status": "running",
        "error_message": "",

        "website_path": "",
        "website_url": "",
        "generated_files": []
    }

    config = {
        "configurable": {
            "thread_id": execution_id
        }
    }

    clear_stop_request(execution_id)

    print("\n" + "=" * 50)
    print("DURABLEOPS - WEBSITE GENERATION STARTED")
    print("=" * 50)

    print(f"Execution ID: {execution_id}")
    print(f"User Prompt: {user_request}")
    print("Status: running")

    print("\nStarting durable workflow...\n")

    final_state = app.invoke(
        initial_state,
        config=config
    )

    print("\nFINAL EXECUTION SUMMARY")

    print(f"Execution ID: {execution_id}")
    print(f"Status: {final_state['execution_status']}")
    print(f"Completed steps: {final_state['completed_steps']}")

    if final_state.get("website_url"):
        print(f"Website URL: {final_state['website_url']}")

    if final_state.get("error_message"):
        print(f"Error: {final_state['error_message']}")

    return final_state


def resume_agent(execution_id: str):

    print(f"\nResuming workflow: {execution_id}")

    app = build_durable_graph()

    config = {
        "configurable": {
            "thread_id": execution_id
        }
    }

    # Retrieve saved checkpoint.
    checkpoint = app.get_state(config)

    if not checkpoint.values:

        print("No saved workflow found.")
        return None

    state = checkpoint.values

    print("\nPreviously completed steps:")

    for step in state.get("completed_steps", []):
        print(f"  [COMPLETED] {step}")

    if state["execution_status"] == "completed":

        print("\nWorkflow already completed.")
        return state

    if state["execution_status"] == "failed":

        print("\nWorkflow failed.")
        return state

    if state["execution_status"] != "paused":

        print("\nWorkflow is not paused.")
        return state

    # Clear previous stop request.
    clear_stop_request(execution_id)

    print("\nResuming from saved checkpoint...")

    # Continue from the existing LangGraph checkpoint.
    final_state = app.invoke(
        {
            "execution_status": "running",
            "error_message": ""
        },
        config=config
    )

    print("\nRESUME SUMMARY")

    print("Status:", final_state["execution_status"])
    print("Completed steps:", final_state["completed_steps"])

    if final_state.get("website_url"):
        print("Website URL:", final_state["website_url"])

    return final_state