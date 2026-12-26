from backend.execution.agent_runner import run_agent


if __name__ == "__main__":

    request = (
        "Prepare my Python project for deployment. "
        "Inspect all project files. "
        "Validate the project configuration. "
        "Install the required dependencies. "
        "Run the automated tests. "
        "Generate a deployment report. "
        "Package the project into a ZIP file."
    )

    final_state = run_agent(request)

    print("\nFINAL EXECUTION SUMMARY")

    print("Status:", final_state["execution_status"])

    print("Completed steps:")

    for step in final_state["completed_steps"]:
        print(f"  [SUCCESS] {step}")

    print("\nExecution ID:", final_state["execution_id"])
    