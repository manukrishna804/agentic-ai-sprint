# Day 11 – LangGraph: Nodes, Edges, State and Conditional Routing

## 1. What is LangGraph?

LangGraph is a framework for building stateful, graph-based applications involving LLMs and agents.

Instead of executing every operation in a fixed sequence, LangGraph allows us to define workflows using nodes and edges.

It is useful for applications requiring:
- Conditional execution
- Multiple processing paths
- Shared state
- Loops and decision-making
- Human approval and checkpointing

## 2. Core Concepts

### Nodes

Nodes represent individual processing units in a graph.

A node can perform:
- LLM calls
- Data retrieval
- Mathematical calculations
- API calls
- Data processing

In SmartRoute AI, the classifier, chat, RAG and tools are separate nodes.

### Edges

Edges define connections between nodes.

They determine which node executes after another node.

Example:

```text
Classifier → Chat Node
```

### State

State is shared information passed between nodes.

In SmartRoute AI, the state contains:

```python
class AgentState(TypedDict):
    query: str
    intent: str
    confidence: float
    reason: str
    response: str
```

The classifier updates the intent, confidence and reason. The selected processing node generates the response.

### Conditional Routing

Conditional routing determines the next node based on the current state.

Example:

```python
def route_query(state):

    if state["intent"] == "chat":
        return "chat"

    elif state["intent"] == "rag":
        return "rag"

    elif state["intent"] == "tools":
        return "tools"
```

This allows different queries to follow different execution paths.

## 3. SmartRoute AI Workflow

1. User submits a query.
2. Classifier analyzes the query using the Groq LLM.
3. The classifier identifies one of three intents: chat, RAG or tools.
4. LangGraph evaluates the conditional routing function.
5. The selected node processes the query.
6. The node generates the final response.
7. Token usage is recorded for API calls.

## 4. Understanding the Three Paths

### Chat Path

Used for general conversation and knowledge questions.

Example:

"What is artificial intelligence?"

The chat node sends the query to the LLM and returns its response.

### RAG Path

Used when the user explicitly requests information from the application's knowledge base or documents.

Workflow:

1. Convert knowledge-base content into embeddings.
2. Store embeddings in a FAISS index.
3. Convert the user query into an embedding.
4. Retrieve semantically similar documents.
5. Pass retrieved context to the LLM.
6. Generate a grounded response.

### Tools Path

Used for mathematical calculations and executable operations.

Workflow:

1. Classifier identifies a tools query.
2. LLM extracts the mathematical expression.
3. Python AST-based calculator evaluates the expression safely.
4. The result is returned to the user.

## 5. Why Use Conditional Routing?

Without routing, every query might pass through the same processing pipeline.

For example:
- A greeting does not require document retrieval.
- A mathematical calculation does not require RAG.
- A knowledge-base question requires retrieval.

Conditional routing avoids unnecessary processing and makes the workflow modular.

## 6. Cost and Token Tracking

Token usage is tracked separately for:

- Classifier
- Chat
- RAG
- Tools

The token tracker records:
- API calls
- Input tokens
- Output tokens
- Total tokens

The recorded usage is exported to CSV.

This helps understand which components consume the most API tokens.

The cost analysis compares actual SmartRoute API usage against a hypothetical baseline.

## 7. LangGraph vs Plain Python Loop

| Plain Python Loop | LangGraph |
|---|---|
| Sequential control flow | Graph-based workflow |
| Manual state management | Shared graph state |
| Manual conditional branching | Conditional edges |
| Difficult to manage complex workflows | Supports modular workflows |
| Requires custom orchestration | Provides graph orchestration |

A plain loop is suitable for simple sequential tasks. LangGraph is more useful when workflows contain multiple paths, shared state, checkpoints, loops or approval steps.

## 8. Challenges Faced

### Structured Output Parsing

The LLM sometimes returned uppercase intent values or omitted the reason field.

Solution:
- Added lowercase normalization.
- Added fallback JSON parsing.
- Used Pydantic validation.
- Added default values for missing optional information.

### Module Import Errors

Running scripts directly from the `src` directory caused import-path issues.

Solution:

Used imports consistent with the execution command:

```python
from utils.token_tracker import record_usage
```

### Token Tracking

Token usage initially existed only in memory.

Solution:

Implemented CSV export to preserve token statistics after the application exits.

## 9. Day 11 Results

- Routing test queries: 20
- Correct predictions: 20
- Incorrect predictions: 0
- Overall routing accuracy: 100%
- Chat accuracy: 100%
- RAG accuracy: 100%
- Tools accuracy: 100%
- Estimated API cost savings: 38.70%

The savings figure is based on a hypothetical baseline and a three-query measured SmartRoute run.

## 10. Self-Check Question

### When is a graph better than a plain loop?

A graph is better than a plain loop when an application requires multiple execution paths, conditional routing, shared state, loops, checkpoints or complex workflow orchestration.

In a plain loop, the developer manually manages the execution sequence and state transitions.

In LangGraph, nodes represent individual tasks, edges define transitions, and conditional edges decide the next execution path based on the current state.

For example, in SmartRoute AI, a user query is classified as chat, RAG or tools. Based on the intent, LangGraph routes it to the corresponding node.

A greeting directly goes to the chat node, a knowledge-base question goes to the RAG node, and a mathematical query goes to the tools node.

This avoids unnecessary processing and makes the application modular, maintainable and easier to extend.

**Conclusion:** Graph-based orchestration is particularly useful when an agent needs dynamic decision-making rather than a fixed sequence of operations.