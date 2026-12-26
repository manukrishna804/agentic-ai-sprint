from backend.agent.durable_graph import build_durable_graph

execution_id = "29053e9d-594e-4d4f-894c-00243984fc2d"

app = build_durable_graph()

config = {
    "configurable": {
        "thread_id": execution_id
    }
}

checkpoint = app.get_state(config)

if checkpoint.values:

    state = checkpoint.values

    print("\nCHECKPOINT FOUND!")
    print("Execution ID:", state["execution_id"])
    print("Status:", state["execution_status"])
    print("Current Step:", state["current_step"])
    print("Completed Steps:", state["completed_steps"])

else:
    print("No checkpoint found!")