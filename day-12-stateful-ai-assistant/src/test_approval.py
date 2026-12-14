from langgraph.types import Command
from human_approval.approval_graph import approval_graph


config = {
    "configurable": {
        "thread_id": "approval_test_001"
    }
}

print("\n--- HUMAN APPROVAL TEST ---")

result = approval_graph.invoke(
    {
        "action": "Send an important email",
        "decision": "",
        "result": ""
    },
    config=config
)

if "__interrupt__" in result:

    interrupt_data = result["__interrupt__"][0].value

    print("\nAPPROVAL REQUIRED")
    print(interrupt_data["message"])
    print("Action:", interrupt_data["action"])
    print("Question:", interrupt_data["question"])

    user_input = input("\nApprove this action? (yes/no): ").strip().lower()

    if user_input not in ["yes", "no"]:
        print("Invalid input. Enter yes or no.")
        raise SystemExit(1)

    approved = user_input == "yes"

    result = approval_graph.invoke(
        Command(resume=approved),
        config=config
    )

    print("\n--- WORKFLOW COMPLETED ---")
    print("Decision:", result["decision"])
    print("Result:", result["result"])

else:
    print("Workflow was not interrupted.")
    print(result)