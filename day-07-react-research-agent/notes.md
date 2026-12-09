# Day 7 – Notes

## ReAct Agent

ReAct stands for **Reasoning + Acting**. It combines LLM reasoning with external tool execution.

### Working Process

1. Receive the user query.
2. LLM generates a thought.
3. Select an appropriate action.
4. Execute the tool.
5. Observe the result.
6. Repeat until a final answer is generated.

### Available Tools

- Calculator – Mathematical calculations.
- Web Search – Wikipedia information retrieval.
- DateTime – Current date and time.

### ReAct vs From-Scratch Agent

- ReAct follows an explicit Thought–Action–Observation cycle.
- It can use external tools to gather information.
- Its next action depends on previous observations.

### Limitations

- May make unnecessary tool calls.
- Can generate incorrect reasoning.
- Depends on the quality of tool results.
- Can fail when the maximum step limit is reached.
- LLM API latency and token usage can increase.

### Self-Check: Where Does ReAct Fail?

ReAct can fail when the LLM selects an incorrect tool, misunderstands observations, repeats unnecessary actions or cannot find sufficient information. It also depends on reliable tool execution.

### Key Learning

Built a ReAct agent using Groq API, implemented tool execution, added Rich terminal panels and recorded execution metrics in CSV.