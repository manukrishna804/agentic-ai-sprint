from graph import graph
from langchain_core.messages import HumanMessage

config = {
    "configurable": {
        "thread_id": "memory_test_001"
    }
}

user_id = "manu"

questions = [
    "My name is Manu.",
    "I am a 4th-year B.Tech IT student.",
    "I am learning Python and Agentic AI.",
    "My main interest is building AI applications.",
    "My career goal is to become a software engineer.",
]

# Conversation test
for i, question in enumerate(questions, start=1):

    result = graph.invoke(
        {
            "messages": [HumanMessage(content=question)],
            "user_id": user_id
        },
        config=config
    )

    print(f"\n--- INTERACTION {i} ---")
    print("User:", question)
    print("AI:", result["messages"][-1].content)
    print("Messages in memory:", len(result["messages"]))
    print("Summary:", result.get("summary", "No summary yet"))


# Final memory status
print("\n--- FINAL MEMORY STATUS ---")
print("Total messages:", len(result["messages"]))
print("Summary generated:", bool(result.get("summary")))


# Memory retention test
print("\n--- MEMORY RETENTION TEST ---")

result = graph.invoke(
    {
        "messages": [
            HumanMessage(
                content="What is my name, educational background, technical interests, and career goal?"
            )
        ],
        "user_id": user_id
    },
    config=config
)

print("AI:", result["messages"][-1].content)
print("Messages in memory:", len(result["messages"]))
print("Stored summary:", result.get("summary", ""))