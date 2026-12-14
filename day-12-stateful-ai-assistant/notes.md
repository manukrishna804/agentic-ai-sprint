# Day 12 – Learning Notes
## Topic: Memory, Checkpointing and Human-in-the-Loop in LangGraph

### 1. Short-Term Memory

Short-term memory allows an AI assistant to remember previous messages within a conversation.

In LangGraph, conversation state can be maintained using:

- `TypedDict` to define the agent state.
- `add_messages` to manage conversation messages.
- `thread_id` to identify individual conversations.
- Checkpointers to preserve conversation state.

**Implementation:** Used `AgentState` to maintain messages, user ID and conversation summary.

### 2. Conversation Summarization

As conversations grow, sending the entire conversation history to an LLM increases token consumption.

Summarization solves this problem by compressing older messages into a shorter representation.

Our implementation:
1. Maintains recent conversation messages.
2. Identifies older messages.
3. Sends older messages and the previous summary to the LLM.
4. Generates an updated summary.
5. Removes summarized messages from active conversation history.
6. Retains recent messages.

**Implementation:** Created `memory/summarizer.py` and integrated it into the LangGraph workflow.

### 3. Checkpointing

Checkpointing saves the state of a workflow so that execution can continue later.

LangGraph provides different checkpointer implementations.

- `InMemorySaver`: Stores checkpoints in memory during the running process.
- `SqliteSaver`: Stores checkpoints persistently in an SQLite database.

**Implementation:** Used `SqliteSaver` with `checkpoints.db`.

**Experiment:** Started a conversation using one Python process, terminated it, and started another process. The assistant successfully recovered the previous conversation.

### 4. Human-in-the-Loop (HITL)

Human-in-the-Loop allows an AI agent to pause and request human approval before performing sensitive actions.

Important LangGraph components:

- `interrupt()`: Pauses workflow execution.
- `Command(resume=...)`: Resumes the interrupted workflow with the human's decision.
- Conditional edges: Route execution based on the decision.

**Implementation:**

Created an approval workflow with three nodes:

1. Approval node – Requests human approval.
2. Execute node – Executes the action if approved.
3. Reject node – Blocks the action if rejected.

**Experiment results:**

| Human decision | Workflow result |
|---|---|
| Yes | Action approved and executed |
| No | Action rejected and blocked |

Both test cases passed.

### 5. Token Measurement

Token measurement helps evaluate the efficiency of conversation summarization.

Our experiment:

| Metric | Result |
|---|---:|
| Original conversation tokens | 129 |
| Summarized memory tokens | 79 |
| Tokens saved | 50 |
| Token reduction | 38.76% |
| Summarization API input tokens | 298 |
| Summarization API output tokens | 302 |
| Total API tokens | 600 |

**Observation:**

Summarization reduced the stored conversation context by 38.76%.

However, generating the summary required an additional 600 API tokens.

Therefore, summarization introduces an upfront cost. Its benefits depend on conversation length and how frequently the summary is reused.

### 6. Important Concepts Learned

| Concept | Purpose |
|---|---|
| AgentState | Maintains workflow state |
| add_messages | Manages conversation messages |
| thread_id | Identifies a conversation |
| Summarization | Compresses older conversation history |
| SqliteSaver | Persists workflow checkpoints |
| interrupt() | Pauses workflow for human input |
| Command(resume) | Resumes interrupted execution |
| Conditional routing | Selects the next workflow node |

### 7. Self-Check Question

**Question: What goes wrong when memory grows unchecked?**

**Answer:**

When conversation memory grows without limits:

1. More tokens are sent to the LLM for every request.
2. API costs increase.
3. Response latency can increase.
4. The context window may eventually become full.
5. Important information can become harder to manage among irrelevant conversation history.

Conversation summarization and memory management help control these problems while retaining important information.

### 8. Key Learning Outcome

Through this implementation, I learned how to build a stateful AI assistant using LangGraph with conversation memory, automatic summarization, persistent SQLite checkpointing and human approval.

I also learned that reducing context size does not automatically mean reducing total API cost. Both summarization overhead and future token savings must be considered.