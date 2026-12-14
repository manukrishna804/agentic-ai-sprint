from langchain_core.messages import HumanMessage, AIMessage
from memory.summarizer import summarize_messages

messages = [
    HumanMessage(content="Hi, my name is Manu."),
    AIMessage(content="Hello Manu! Nice to meet you."),
    HumanMessage(content="I am a 4th-year B.Tech Information Technology student."),
    AIMessage(content="That's great!"),
    HumanMessage(content="I am learning Agentic AI using Python and LangGraph."),
    AIMessage(content="Excellent. LangGraph is useful for building stateful AI agents."),
    HumanMessage(content="My goal is to build projects for software placements."),
    AIMessage(content="Let's work towards that goal.")
]

summary = summarize_messages(messages)

print("\n--- GENERATED CONVERSATION SUMMARY ---")
print(summary)