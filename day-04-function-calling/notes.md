# Day 04 – Function Calling

## 1. Objective
Understand how LLMs use external Python functions to perform calculations through function calling.

## 2. Key Concepts
- **Function Calling:** Allows an LLM to request the execution of external functions.
- **Tool Schema:** Defines function names, descriptions, and required arguments.
- **Tool Execution:** The Python application executes the selected function.
- **Multi-step Function Calling:** The LLM uses previous tool results to perform subsequent operations.

## 3. Calculator Functions
Implemented six Python functions:

- `add(a, b)`
- `subtract(a, b)`
- `multiply(a, b)`
- `divide(a, b)`
- `power(a, b)`
- `modulus(a, b)`

## 4. Implementation
- Integrated Groq API using `openai/gpt-oss-20b`.
- Created calculator functions and tool schemas.
- Implemented multi-step function calling.
- Added multiline terminal prompt input using `END`.
- Created separate evaluation scripts with and without function calling.
- Automatically stored performance metrics in `evaluation/results.csv`.

## 5. Evaluation Metrics
Measured:
- API calls
- Tool executions
- Execution latency
- Input tokens
- Output tokens
- Total tokens
- Execution status

## 6. Experimental Results

| Metric | Without Tools | With Tools |
|---|---:|---:|
| API Calls | 1 | 10 |
| Tool Executions | 0 | 9 |
| Latency | 2.305 s | 5.1327 s |
| Input Tokens | 155 | 7,618 |
| Output Tokens | 1,539 | 965 |
| Total Tokens | 1,694 | 8,583 |
| Task Status | Success | Success |

Both approaches produced the same financial results in the latest experiment.

## 7. Key Observations
**Without Function Calling:**
- LLM performs calculations directly.
- Requires fewer API calls.
- Lower latency and token consumption in this experiment.

**With Function Calling:**
- LLM selects appropriate tools.
- Python executes mathematical operations.
- Supports multi-step calculations using previous tool results.
- Provides traceable and independently verifiable calculations.

## 8. Conclusion
Function calling enables LLMs to interact with external tools and execute multi-step workflows. Although it required more API calls and tokens in this experiment, it provides explicit execution and greater control over mathematical operations.

## 9. Important Learning
**Who executes the function?**

The Python application executes the function, not the LLM. The LLM only selects the function and generates its arguments.