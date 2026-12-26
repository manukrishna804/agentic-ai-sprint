import sys

from backend.execution.control_store import (
    request_stop,
    clear_stop_request
)

from backend.execution.agent_runner import resume_agent


def main():

    if len(sys.argv) < 3:
        print("Usage:")
        print("python workflow_control.py stop <execution_id>")
        print("python workflow_control.py resume <execution_id>")
        return

    command = sys.argv[1].lower()
    execution_id = sys.argv[2]

    if command == "stop":

        request_stop(execution_id)

        print("\nStop request submitted successfully.")
        print("The worker will pause after its current operation.")

    elif command == "resume":

        clear_stop_request(execution_id)

        resume_agent(execution_id)

    else:
        print("Invalid command.")


if __name__ == "__main__":
    main()