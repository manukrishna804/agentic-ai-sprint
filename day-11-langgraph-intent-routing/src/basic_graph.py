from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# Define shared state
class AgentState(TypedDict):
    user_query: str
    intent: str
    response: str


# Node 1: Receive user query
def input_node(state: AgentState):

    print("\n[Input Node]")
    print("Received:", state["user_query"])

    return {
        "intent": "general"
    }


# Node 2: Process query
def processing_node(state: AgentState):

    print("\n[Processing Node]")
    print("Intent:", state["intent"])

    return {
        "response": "Your query was processed successfully!"
    }


# Node 3: Final response
def output_node(state: AgentState):

    print("\n[Output Node]")

    return {
        "response": state["response"] + " Have a nice day!"
    }


# Build graph
builder = StateGraph(AgentState)

builder.add_node("input", input_node)
builder.add_node("processing", processing_node)
builder.add_node("output", output_node)

builder.add_edge(START, "input")
builder.add_edge("input", "processing")
builder.add_edge("processing", "output")
builder.add_edge("output", END)

app = builder.compile()


# Execute
result = app.invoke({
    "user_query": "Explain Agentic AI",
    "intent": "",
    "response": ""
})

print("\nFinal State:")
print(result)