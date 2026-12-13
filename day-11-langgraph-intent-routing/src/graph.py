from langgraph.graph import StateGraph, START, END

from state import AgentState
from classifier_node import classifier_node

from router import route_query

from nodes.chat_node import chat_node
from nodes.rag_node import rag_node
from nodes.tools_node import tools_node


# Create graph
builder = StateGraph(AgentState)


# Add nodes
builder.add_node("classifier", classifier_node)

builder.add_node("chat", chat_node)

builder.add_node("rag", rag_node)

builder.add_node("tools", tools_node)


# Initial connection
builder.add_edge(START, "classifier")


# Conditional routing
builder.add_conditional_edges(
    "classifier",
    route_query,
    {
        "chat": "chat",
        "rag": "rag",
        "tools": "tools"
    }
)


# Connect processing nodes to END
builder.add_edge("chat", END)

builder.add_edge("rag", END)

builder.add_edge("tools", END)


# Compile graph
app = builder.compile()