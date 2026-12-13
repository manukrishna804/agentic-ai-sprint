# Day 11 – SmartRoute AI: Intelligent Query Routing with LangGraph

## Overview

SmartRoute AI is an intelligent query-routing system built using LangGraph and Groq LLMs.

It identifies the intent of incoming user queries and conditionally routes them to one of three specialized processing paths:

- **Chat:** General conversations and knowledge-based questions.
- **RAG:** Questions requiring information retrieval from a local knowledge base.
- **Tools:** Mathematical calculations and executable operations.

The primary objective is to understand LangGraph's state, nodes, edges and conditional routing while measuring routing accuracy and estimated API cost savings.

## Objectives

- Understand LangGraph's graph-based workflow architecture.
- Implement shared state between processing nodes.
- Build an LLM-based intent classifier.
- Implement conditional routing for chat, RAG and tools.
- Integrate semantic retrieval using SentenceTransformers and FAISS.
- Implement safe mathematical expression execution.
- Measure token consumption and estimate API costs.
- Evaluate routing accuracy using 20 test queries.

## Architecture

```text
                  USER QUERY
                      |
                      v
               CLASSIFIER NODE
                      |
                      v
                 INTENT ROUTER
                      |
              Conditional Edges
               /      |      \
              /       |       \
             v        v        v
         CHAT NODE  RAG NODE  TOOLS NODE
             |        |         |
             v        v         v
          GROQ LLM  RETRIEVER  EXPRESSION
                     + LLM     EXTRACTION
             |        |         |
             v        v         v
                FINAL RESPONSE
```

### Processing Nodes

| Node | Responsibility |
|---|---|
| Classifier | Identifies the user's intent |
| Router | Selects the appropriate processing path |
| Chat Node | Generates general conversational responses |
| RAG Node | Retrieves relevant knowledge and generates grounded answers |
| Tools Node | Extracts mathematical expressions and executes calculations |

### Technology Stack

- Python
- LangGraph
- LangChain
- Groq API
- GPT-OSS-20B
- Pydantic
- SentenceTransformers
- FAISS
- Python AST

## Project Structure

```text
day-11-langgraph-intent-routing/
│
├── src/
│   ├── nodes/
│   │   ├── chat_node.py
│   │   ├── rag_node.py
│   │   └── tools_node.py
│   │
│   ├── utils/
│   │   ├── retriever.py
│   │   ├── calculator.py
│   │   └── token_tracker.py
│   │
│   ├── basic_graph.py
│   ├── state.py
│   ├── classifier.py
│   ├── classifier_node.py
│   ├── router.py
│   ├── graph.py
│   ├── main.py
│   ├── evaluate.py
│   └── cost_analysis.py
│
├── data/
│   ├── knowledge.txt
│   ├── evaluation_queries.json
│   └── cost_config.json
│
├── outputs/
│   ├── architecture.md
│   ├── routing_results.csv
│   └── token_usage.csv
│
├── notes.md
├── README.md
├── requirements.txt
└── .env.example
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd agentic-ai-sprint/day-11-langgraph-intent-routing
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
..\.venv\Scripts\Activate.ps1
```

Alternatively, create a new environment if necessary:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Never commit your actual API key.

## Running the Application

Start SmartRoute AI:

```bash
python src/main.py
```

Example queries:

**Chat:**
```text
Hello, how are you?
```

**RAG:**
```text
What does our knowledge base say about RAG?
```

**Tools:**
```text
Calculate 500 * 25
```

Type `exit` to terminate the application and display token usage.

## Routing Evaluation

The classifier was evaluated using 20 test queries.

| Intent | Correct Predictions | Total Queries | Accuracy |
|---|---:|---:|---:|
| Chat | 7 | 7 | 100% |
| RAG | 6 | 6 | 100% |
| Tools | 7 | 7 | 100% |
| **Overall** | **20** | **20** | **100%** |

Run the evaluation:

```bash
python src/evaluate.py
```

Evaluation output is saved to:

```text
outputs/routing_results.csv
```

Note: The result represents accuracy on the 20-query test dataset, not a guarantee of generalization to unseen queries.

## Token Usage Analysis

A three-query CLI test was performed using one query for each intent.

| Component | API Calls | Input Tokens | Output Tokens | Total |
|---|---:|---:|---:|---:|
| Classifier | 3 | 800 | 289 | 1089 |
| Chat | 1 | 77 | 46 | 123 |
| RAG | 1 | 242 | 163 | 405 |
| Tools | 1 | 174 | 51 | 225 |
| **Total** | **6** | **1293** | **549** | **1842** |

Run the cost analysis:

```bash
python src/cost_analysis.py
```

### Estimated API Cost Comparison

Model: `openai/gpt-oss-20b`

| Metric | Cost |
|---|---:|
| Baseline estimated cost | $0.00068100 |
| SmartRoute measured API cost | $0.00041745 |
| Estimated savings | $0.00026355 |
| Estimated savings percentage | 38.70% |

**Important assumptions:**

- SmartRoute cost uses actual API token usage from the recorded three-query test.
- Baseline assumes every query uses 700 input tokens and 300 output tokens.
- The baseline is hypothetical, not an executed comparison.
- The same configured token rates are applied to both calculations.
- Local SentenceTransformer embeddings and FAISS computation costs are excluded.
- The implementation uses the same configured Groq model across the paths; it does not yet implement a separate smaller-model routing strategy.

Therefore, 38.70% is an estimated saving against the defined baseline, not a measured production saving.

## Key Learnings

1. Understanding LangGraph StateGraph.
2. Creating nodes and connecting edges.
3. Managing shared state using TypedDict.
4. Implementing conditional routing.
5. Integrating Groq LLMs with LangGraph.
6. Building a semantic retrieval pipeline using FAISS.
7. Implementing safe arithmetic execution using Python AST.
8. Tracking input and output tokens.
9. Measuring routing accuracy and estimating API costs.

## Conclusion

Successfully implemented SmartRoute AI, a graph-based intelligent query-routing system using LangGraph.

The system achieved 100% routing accuracy on a 20-query evaluation dataset and demonstrated three independent execution paths for chat, RAG and tools.

The project provided practical experience in graph-based orchestration, conditional execution, retrieval integration, tool execution and LLM cost measurement.