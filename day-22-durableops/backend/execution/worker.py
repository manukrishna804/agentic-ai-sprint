import sys

from backend.execution.agent_runner import (
    run_agent,
    resume_agent
)


def main():

    if len(sys.argv) < 3:
        print(
            "Usage: python -m backend.execution.worker "
            "<start|resume> <execution_id> [request]"
        )
        sys.exit(1)

    mode = sys.argv[1].lower()
    execution_id = sys.argv[2]

    print(f"\nWorker started: {execution_id}")
    print(f"Mode: {mode}")

    try:

        if mode == "start":

            if len(sys.argv) < 4:
                raise ValueError("Workflow request is required.")

            user_request = sys.argv[3]

            run_agent(
                user_request,
                execution_id=execution_id
            )

        elif mode == "resume":

            resume_agent(execution_id)

        else:
            raise ValueError("Invalid worker mode.")

    except Exception as error:
        print(f"Worker failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()