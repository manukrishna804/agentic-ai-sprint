# Day 12 – Stateful AI Assistant

A stateful AI assistant built using **LangGraph, LangChain, Groq API and SQLite**, demonstrating conversation memory management, persistent checkpointing and Human-in-the-Loop (HITL) approval.

This project is part of my 30-Day Agentic AI Placement Sprint.

## Objectives

The goal of Day 12 is to understand how AI agents maintain context, preserve state across sessions and request human authorization before executing sensitive actions.

The project demonstrates three core functionalities:

1. Memory Management
2. Checkpointing
3. Human-in-the-Loop

It also measures conversation token reduction through summarization.

## Technology Stack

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
├── demo_files/
│   └── sample.py
│
├── outputs/
│   ├── approval_test.txt
│   ├── token_savings.txt
│   └── token_savings_chart.png
│
├── src/
│   ├── memory/
│   │   ├── __init__.py
│   │   └── summarizer.py
│   │
│   ├── human_approval/
│   │   ├── __init__.py
│   │   ├── approval.py
│   │   ├── approval_state.py
│   │   └── approval_graph.py
│   │
│   ├── main.py
│   ├── graph.py
│   ├── state.py
│   ├── llm.py
│   ├── test_approval.py
│   ├── test_checkpoint.py
│   ├── measure_token_savings.py
│   ├── plot_token_savings.py
│   └── checkpoints.db
│
├── .env.example
├── .gitignore
├── README.md
├── notes.md
├── requirements.txt
└── results.csv
```

## 1. Memory Management

Implemented conversation memory using LangGraph.

### Features

- Maintains conversation history using message state.
- Uses conversation summarization to compress older messages.
- Preserves important user information in summarized memory.
- Retains recent messages for ongoing conversations.
- Uses conversation thread IDs to maintain separate sessions.

### Implementation

The memory management workflow uses:

- `state.py` – Defines the agent state.
- `graph.py` – Defines the LangGraph workflow.
- `summarizer.py` – Generates conversation summaries.
- `main.py` – Provides an interactive terminal interface.

### Demonstration

Run:

```bash
python main.py
```

Enter a user ID and conversation ID.

Provide information about yourself and ask questions about previously shared details.

Use the same conversation ID after restarting the program to retrieve the previous conversation.

## 2. Checkpointing

Implemented persistent state management using SQLite checkpointing.

LangGraph's SQLite checkpointer stores conversation state, allowing the assistant to resume a conversation after the Python process terminates.

### Demonstration

Run:

```bash
python test_checkpoint.py write
```

This saves a conversation checkpoint.

Next, start a separate Python process:

```bash
python test_checkpoint.py read
```

The assistant retrieves the saved conversation and answers a question using the restored state.

### Result

Successfully demonstrated conversation recovery across separate Python process executions.

## 3. Human-in-the-Loop

Implemented an interactive file deletion workflow using LangGraph interrupts.

Instead of directly executing a sensitive action, the workflow pauses and requests human approval.

### Workflow

1. User enters a filename.
2. The agent requests approval.
3. The workflow pauses using LangGraph's interrupt mechanism.
4. User provides approval or rejection.
5. If approved, the file is deleted.
6. If rejected, the file remains unchanged.

### Demonstration

Run:

```bash
python test_approval.py
```

Example:

**Approval:**

```text
Enter filename to delete: report.txt

--- HUMAN APPROVAL REQUIRED ---

Do you approve this deletion? (yes/no): yes

--- WORKFLOW RESULT ---

Decision: approved
Result: Successfully deleted file: report.txt
```

**Rejection:**

```text
Enter filename to delete: notes.txt

--- HUMAN APPROVAL REQUIRED ---

Do you approve this deletion? (yes/no): no

--- WORKFLOW RESULT ---

Decision: rejected
Result: Deletion rejected. File preserved: notes.txt
```

**Safety:** File deletion is restricted to the project's dedicated `demo_files` directory. The workflow is designed to prevent deletion outside that directory.

## 4. Token Measurement and Results

Measured the reduction in conversation representation size through summarization.

### Experimental Results

| Metric | Result |
|---|---:|
| Original conversation tokens | 100 |
| Summarized memory tokens | 69 |
| Tokens saved | 31 |
| Token reduction | 31% |
| Summarization API input tokens | 270 |
| Summarization API output tokens | 181 |
| Total summarization API tokens | 451 |

### Observation

Conversation summarization reduced the stored conversation representation from 100 tokens to 69 tokens.

This represents a 31% reduction.

However, generating the summary required an additional 451 API tokens. Therefore, the experiment measures context-size reduction, not proven net API cost savings.

The local token comparison uses the `cl100k_base` tokenizer. It is an estimate and may differ from the Groq model's tokenizer.

### Visualization

The token reduction chart is available at:

```text
outputs/token_savings_chart.png
```

## How to Run

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd day-12-stateful-ai-assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_groq_model
```

Never upload your actual API key to GitHub.

### 5. Run the demonstrations

From the `src` directory:

**Memory Management**

```bash
python main.py
```

**Checkpointing**

```bash
python test_checkpoint.py write
python test_checkpoint.py read
```

**Human-in-the-Loop**

```bash
python test_approval.py
```

**Token Measurement**

```bash
python measure_token_savings.py
```

**Token Reduction Chart**

```bash
python plot_token_savings.py
```

## Key Learnings

Through this implementation, I explored:

- Short-term conversation memory.
- Conversation summarization.
- LangGraph state management.
- SQLite-based persistent checkpointing.
- Human-in-the-Loop interrupts.
- Conditional workflow execution.
- Token measurement and context optimization.

## Day 12 Outcome

Successfully implemented a stateful AI assistant with conversation memory, persistent checkpoints and human-approved file deletion.

The project demonstrates how an AI agent can preserve context, recover its state and request human authorization before performing sensitive operations.

---

**30-Day Agentic AI Placement Sprint – Day 12**