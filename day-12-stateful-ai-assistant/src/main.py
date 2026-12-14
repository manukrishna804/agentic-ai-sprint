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
            "messages": [
                HumanMessage(content=message)
            ],
            "user_id": user_id,
            "summary": ""
        },
        config=config
    )

    return result


if __name__ == "__main__":

    thread_id = "conversation_002"

    print("\n--- MESSAGE 1 ---")

    response1 = chat(
        user_id="manu",
        message="Hi! My name is Manu. I am learning Agentic AI.",
        thread_id=thread_id
    )

    print("AI:", response1["messages"][-1].content)


    print("\n--- MESSAGE 2 ---")

    response2 = chat(
        user_id="manu",
        message="What is my name and what am I learning?",
        thread_id=thread_id
    )

    print("AI:", response2["messages"][-1].content)


    print("\n--- CONVERSATION HISTORY ---")

    for message in response2["messages"]:

        print(
            message.type,
            ":",
            message.content
        )