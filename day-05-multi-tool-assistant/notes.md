# Day 5 – Multi-Tool AI Assistant

## 1. Concepts Learned

### Tool Calling
Tool calling allows an LLM to request the execution of external functions based on a user's query.

The LLM selects the appropriate function, but the actual function is executed by our Python application.

### Tool Selection
The assistant selects tools based on the user's intent.

Implemented tools:

- `get_weather()` – Retrieves current weather information.
- `get_datetime()` – Handles date and time queries.
- `web_search()` – Searches the internet for information.

### Tool Execution Flow

1. User submits a query.
2. Groq LLM understands the query.
3. LLM selects an appropriate tool.
4. Python executes the selected function.
5. Tool output is returned to the LLM.
6. LLM generates the final response.

## 2. Error Handling

Tool execution may fail because of:
- Invalid input.
- Missing API keys.
- API connection problems.
- External service errors.

The application detects errors and asks the LLM to generate an appropriate response instead of repeatedly calling a failed tool.

## 3. Performance Monitoring

The assistant automatically records:

- Input tokens
- Output tokens
- Total tokens
- Number of tool calls
- Selected tools
- Execution latency
- Tool errors
- Error recovery status

All results are stored in `results.csv`.

## 4. Evaluation

Five test queries were used to evaluate tool selection.

| Metric | Result |
|---|---:|
| Total test queries | 5 |
| Correct tool selections | 5 |
| Incorrect selections | 0 |
| Tool-selection accuracy | 100% |

Formula:

Accuracy = (Correct Selections / Total Queries) × 100

## 5. Failure Testing

An invalid weather location was tested.

**Input:** What is the current weather in xyznotarealcity123?

**Observation:**
- Correctly selected the weather tool.
- Detected the invalid location.
- Avoided repeated tool calls.
- Generated a meaningful error response.

## 6. Self-Check Question

**Q: Why do vague tool descriptions cause wrong tool calls?**

Tool descriptions help an LLM understand when and how to use a particular function.

If descriptions are vague or unclear, multiple tools may appear suitable for the same query. This can cause the LLM to select an incorrect tool or provide incorrect arguments.

Clear descriptions, well-defined parameters and appropriate examples improve tool-selection accuracy.

## 7. Key Learning

This challenge helped me understand how LLMs interact with external tools through function calling, how Python executes those functions, and how to monitor and evaluate a multi-tool AI assistant.