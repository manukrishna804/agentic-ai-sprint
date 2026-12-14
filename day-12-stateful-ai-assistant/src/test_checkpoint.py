import sys

from graph import graph
from langchain_core.messages import HumanMessage

THREAD_ID = "checkpoint_test_001"

config = {
    "configurable": {
        "thread_id": THREAD_ID
    }
}

if len(sys.argv) != 2:
    print("Usage: python test_checkpoint.py write/read")
    sys.exit(1)

mode = sys.argv[1]

if mode == "write":

    print("\n--- SAVING CONVERSATION ---")

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content="My name is Manu. I am a B.Tech IT student.")
            ],
            "user_id": "manu"
        },
        config=config
    )

    print("AI:", result["messages"][-1].content)
    print("Checkpoint saved successfully!")

elif mode == "read":

    print("\n--- RESTORING CONVERSATION ---")

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content="What is my name and educational background?")
            ],
            "user_id": "manu"
        },
        config=config
    )

    print("AI:", result["messages"][-1].content)
    print("Checkpoint restored successfully!")

else:
    print("Invalid mode. Use write or read.")