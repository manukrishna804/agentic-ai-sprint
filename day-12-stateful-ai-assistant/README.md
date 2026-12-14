# Day 12 – Stateful AI Assistant

A stateful AI assistant built using **LangGraph, Groq API, and SQLite**, demonstrating conversation memory, automatic summarization, persistent checkpointing, and Human-in-the-Loop approval.

## Objectives

- Implement short-term conversation memory.
- Summarize older conversation history to reduce context size.
- Persist conversation state using SQLite checkpointing.
- Resume interrupted workflows.
- Implement human approval before executing sensitive actions.
- Measure token reduction and summarization overhead.

## Tech Stack

- Python
- LangGraph
- LangChain
- Groq API
- SQLite
- tiktoken
- Matplotlib

## Project Structure

```text
day-12-stateful-ai-assistant/
│
├── src/
│   ├── memory/
│   │   ├── __init__.py
│   │   └── summarizer.py
│   │
│   ├── human_approval/
│   │   ├── __init__.py
│   │   ├── approval.py
│   │   ├── approval_graph.py
│   │   └── approval_state.py
│   │
│   ├── graph.py
│   ├── main.py
│   ├── test_checkpoint.py
│   ├── test_approval.py
│   └── measure_token_savings.py
│
├── outputs/
├── results.csv
├── requirements.txt
├── .env.example
└── README.md
```

## Key Features

### 1. Conversation Memory
Maintains conversation history using LangGraph state and message management.

### 2. Automatic Summarization
Compresses older conversation messages into a structured summary while retaining important information.

### 3. SQLite Checkpointing
Uses LangGraph's `SqliteSaver` to persist workflow state and restore conversations after restarting the Python process.

### 4. Human-in-the-Loop Approval
Uses LangGraph's `interrupt()` and `Command(resume=...)` to pause execution until a human approves or rejects an action.

## Experimental Results

### Token Compression

| Metric | Result |
|---|---:|
| Original conversation tokens | 129 |
| Summarized memory tokens | 79 |
| Tokens saved | 50 |
| Token reduction | 38.76% |

### Summarization API Usage

| Metric | Result |
|---|---:|
| Input tokens | 298 |
| Output tokens | 302 |
| Total tokens | 600 |

### Workflow Tests

| Test | Result |
|---|---|
| Human approval | Passed |
| Human rejection | Passed |
| SQLite checkpoint recovery | Passed |

**Observation:** Summarization reduces stored conversation context, but generating summaries introduces additional LLM token overhead. Its efficiency depends on conversation length and how often the summary is reused.

## How to Run

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your Groq API key in `.env`.
5. Run the assistant:

```bash
cd src
python main.py
```

Run the approval test:

```bash
python test_approval.py
```

Run the checkpoint test:

```bash
python test_checkpoint.py write
python test_checkpoint.py read
```

Run token measurement:

```bash
python measure_token_savings.py
```

## Learning Outcomes

- Stateful AI workflow design with LangGraph.
- Short-term conversation memory.
- LLM-based memory summarization.
- Persistent workflow checkpointing.
- Human-in-the-Loop control.
- Token usage measurement and efficiency analysis.

## Day 12 Status

Core implementation and initial experiments completed.