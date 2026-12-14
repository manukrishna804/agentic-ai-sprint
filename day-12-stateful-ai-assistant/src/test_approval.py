import uuid
from pathlib import Path

from langgraph.types import Command
from human_approval.approval_graph import approval_graph, DEMO_DIR


def create_demo_files():
    """Create sample files for the demonstration."""

    DEMO_DIR.mkdir(parents=True, exist_ok=True)

    samples = {
        "report.txt": "This is a sample project report.",
        "notes.txt": "These are sample project notes.",
        "sample.py": "print('Hello from the demo file')"
    }

    for filename, content in samples.items():
        file_path = DEMO_DIR / filename

        if not file_path.exists():
            file_path.write_text(content, encoding="utf-8")


def run_approval_workflow():

    create_demo_files()

    print("\n====================================")
    print("     HUMAN APPROVAL FILE SYSTEM")
    print("====================================")

    while True:

        print("\nAvailable files:")

        files = list(DEMO_DIR.iterdir())

        if not files:
            print("No files available.")
        else:
            for file in files:
                if file.is_file():
                    print(" -", file.name)

        filename = input(
            "\nEnter filename to delete (or 'exit'): "
        ).strip()

        if filename.lower() == "exit":
            print("\nExiting file management system.")
            break

        if not filename:
            print("Please enter a filename.")
            continue

        action = f"Delete file: {filename}"

        config = {
            "configurable": {
                "thread_id": str(uuid.uuid4())
            }
        }

        try:

            result = approval_graph.invoke(
                {
                    "action": action,
                    "target_file": filename,
                    "decision": "",
                    "result": ""
                },
                config=config
            )

            if "__interrupt__" in result:

                interrupt_data = result["__interrupt__"][0].value

                print("\n--- HUMAN APPROVAL REQUIRED ---")
                print("Action:", interrupt_data["action"])

                decision = input(
                    "Do you approve this deletion? (yes/no): "
                ).strip().lower()

                if decision not in ["yes", "no"]:
                    print("Invalid decision. Enter yes or no.")
                    decision = "no"

                approved = decision == "yes"

                result = approval_graph.invoke(
                    Command(resume=approved),
                    config=config
                )

                print("\n--- WORKFLOW RESULT ---")
                print("Decision:", result["decision"])
                print("Result:", result["result"])

        except Exception as error:
            print("\nError:", error)

        print("\n------------------------------------")


if __name__ == "__main__":
    run_approval_workflow()