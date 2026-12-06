# Day 04 – Function Calling: Calculator Assistant

## Overview
Implemented an LLM-powered calculator assistant using Groq function calling. Compared direct LLM calculations with multi-step function calling using external Python functions.

## Tech Stack
- Python
- Groq API
- `openai/gpt-oss-20b`
- JSON
- CSV

## Project Structure

```text
day-04-function-calling/
├── evaluation/
│   └── results.csv
├── outputs/
│   └── Animation.gif
├── src/
│   ├── calculator.py
│   ├── evaluate_with_tools.py
│   ├── evaluate_without_tools.py
│   ├── evaluation_prompt.py
│   ├── main.py
│   └── tools.py
├── .env
├── .env.example
├── notes.md
├── README.md
└── requirements.txt
```

## Features
- Six calculator functions: addition, subtraction, multiplication, division, power and modulus.
- Groq API integration.
- Multi-step function calling.
- Multiline terminal prompt input.
- Evaluation with and without function calling.
- Automatic token and performance logging to CSV.

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

## Run

Navigate to the `src` directory.

**Without Function Calling:**
```bash
python evaluate_without_tools.py
```

**With Multi-step Function Calling:**
```bash
python evaluate_with_tools.py
```

Enter your prompt and type `END` to submit it.

## Experimental Results

| Metric | Without Tools | With Tools |
|---|---:|---:|
| API Calls | 1 | 10 |
| Tool Executions | 0 | 9 |
| Latency | 2.305 s | 5.1327 s |
| Input Tokens | 155 | 7,618 |
| Output Tokens | 1,539 | 965 |
| Total Tokens | 1,694 | 8,583 |

Both approaches produced the same financial results in the latest experiment.

## Conclusion

Function calling enables LLMs to interact with external Python functions and perform multi-step operations. Although it requires additional API calls and tokens, it provides explicit, traceable execution of external tools.

**Key Learning:** The LLM selects the function and generates arguments, but the Python application executes the function.