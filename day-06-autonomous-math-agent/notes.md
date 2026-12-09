# Day 6 – Autonomous Math Agent

## 1. What is an AI Agent?
An AI agent is a system that observes its environment, makes decisions, performs actions and works towards a goal autonomously.

## 2. Agent Loop
The basic agent loop consists of:

1. **Planning** – Decide the next action.
2. **Action** – Execute the selected tool.
3. **Observation** – Receive the execution result.
4. **Feedback** – Use the observation to decide the next action.
5. **Termination** – Stop when the goal is achieved.

## 3. Planning
The LLM analyzes the user query and selects the appropriate mathematical tool.

## 4. Tool Execution
Python functions perform calculations such as addition, multiplication, percentage, power and square root.

## 5. Observations
Observations are the results returned by executed tools. They help the agent decide what to do next.

## 6. Agent State
Stores:
- User query
- Execution history
- Observations
- Current step
- Final answer
- Completion status

## 7. Stopping Conditions
An agent can stop when:
- The task is completed.
- Maximum step limit is reached.
- A repeated action is detected.
- An execution error occurs.

**Self-check: What stops an agent from looping forever?**

Maximum step limits, repeated-action detection and completion conditions.

## 8. Performance Metrics
- Steps per task
- Input and output tokens
- Total token usage
- LLM latency
- Estimated API cost
- Success rate

## 9. Day 6 Architecture

```text
User Query
    ↓
LLM Planner
    ↓
Action Selection
    ↓
Python Tool Execution
    ↓
Observation
    ↓
Update Agent State
    ↓
Continue or Finish
```

## 10. Key Learning

Built an autonomous mathematical agent from scratch using plain Python and Groq API, demonstrating planning, tool execution, observations, state management and stopping conditions.