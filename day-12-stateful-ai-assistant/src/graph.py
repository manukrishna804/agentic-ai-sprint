from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
from langchain_core.messages import RemoveMessage
from state import AgentState
from llm import llm
from memory.summarizer import summarize_messages

MAX_MESSAGES = 5


def chatbot(state: AgentState):

    messages = state["messages"]
    summary = state.get("summary", "")

    # Include summary in the LLM context
    if summary:
        prompt_messages = [
            ("system", f"Previous conversation summary:\n{summary}")
        ] + messages
    else:
        prompt_messages = messages

    response = llm.invoke(prompt_messages)

    return {"messages": [response]}


def manage_memory(state: AgentState):

    messages = state["messages"]
    summary = state.get("summary", "")

    if len(messages) > MAX_MESSAGES:

        old_messages = messages[:-MAX_MESSAGES]
        recent_messages = messages[-MAX_MESSAGES:]

        combined_summary = summarize_messages(
        old_messages,
        previous_summary=summary
        )

        return {
            "messages": [
            RemoveMessage(id=message.id)
            for message in messages
            if message.id is not None
            ] + recent_messages,
            "summary": combined_summary
        }

    return {}


builder = StateGraph(AgentState)

builder.add_node("chatbot", chatbot)
builder.add_node("manage_memory", manage_memory)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", "manage_memory")
builder.add_edge("manage_memory", END)

conn = sqlite3.connect(
    "checkpoints.db",
    check_same_thread=False
)

memory = SqliteSaver(conn)

memory.setup()

graph = builder.compile(checkpointer=memory)