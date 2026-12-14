from graph import graph
from langchain_core.messages import HumanMessage


def chat(user_id, message, thread_id):
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = graph.invoke(
        {
            "messages": [HumanMessage(content=message)],
            "user_id": user_id
        },
        config=config
    )

    return result["messages"][-1].content


if __name__ == "__main__":

    print("\n====================================")
    print("     STATEFUL AI ASSISTANT")
    print("====================================")
    print("Type 'exit' to quit.")
    print("Type 'new' to start a new conversation.")
    print("------------------------------------")

    user_id = input("Enter your user ID: ").strip()

    thread_id = input("Enter conversation ID: ").strip()

    if not user_id:
        user_id = "default_user"

    if not thread_id:
        thread_id = "conversation_001"

    print("\nAssistant is ready!\n")

    while True:

        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("\nAssistant: Goodbye!")
            break

        if user_input.lower() == "new":
            thread_id = input("Enter new conversation ID: ").strip()

            if not thread_id:
                print("Conversation ID cannot be empty.")
                continue

            print("\nStarted a new conversation!\n")
            continue

        try:
            response = chat(
                user_id,
                user_input,
                thread_id
            )

            print("\nAssistant:", response, "\n")

        except Exception as error:
            print("\nError:", error, "\n")