# Day 7 – ReAct Research Agent

A ReAct (Reasoning + Acting) agent built using Python and Groq API. It follows the **Thought → Action → Observation** cycle to solve user queries using external tools.

## Features

- ReAct reasoning loop.
- LLM integration using Groq (`qwen/qwen3.8-27b`).
- Calculator, Wikipedia Search and DateTime tools.
- Rich terminal interface with coloured panels.
- Execution metrics stored in CSV.

## Tech Stack

Python | Groq API | Rich | Requests

## Project Structure

```text
day-07-react-research-agent/
├── src/
│   ├── main.py
│   ├── agent.py
│   ├── react_engine.py
│   ├── tools.py
│   └── llm.py
├── outputs/
│   └── react_metrics.csv
├── notes.md
├── README.md
└── requirements.txt
```

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure `.env`:

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=qwen/qwen3.8-27b
```

3. Run the agent:

```bash
python src/main.py
```

## ReAct Workflow

1. **Thought:** LLM decides what to do.
2. **Action:** Selects an available tool.
3. **Observation:** Receives the tool result.
4. **Final Answer:** Generates the response.

## Metrics

Each execution is recorded in `outputs/react_metrics.csv`, including:

- Query and final answer
- Success status
- Total reasoning steps
- Tool calls
- Token usage
- LLM latency
- Total execution time

## Terminal Interface

Rich panels display the query, reasoning steps, tool actions, observations and final answer.

## Learning Outcome

Implemented a ReAct agent, integrated external tools, understood the reasoning-action-observation cycle and recorded execution metrics.