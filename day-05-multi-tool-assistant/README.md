# Day 5 – Smart Multi-Tool AI Assistant

## Overview

A Python-based multi-tool AI assistant powered by Groq function calling. It understands user queries, selects appropriate tools and executes them to provide responses.

## Features

The assistant integrates three tools:

1. **Weather Tool** – Retrieves current weather information using OpenWeatherMap API.
2. **Date/Time Tool** – Handles current date, day-of-week and days-until queries.
3. **Web Search Tool** – Retrieves current information using Tavily Search API.

### Performance Monitoring

Automatically tracks:
- Input and output tokens
- Total token usage
- Number of tool calls
- Selected tools
- Execution latency
- Tool errors and error recovery status

Performance metrics are stored in `results.csv`.

## Tech Stack

- Python
- Groq API
- OpenWeatherMap API
- Tavily Search API
- Requests
- Python-dotenv

## Project Structure

```text
day-05-multi-tool-assistant/
│
├── outputs/
│
├── src/
│   ├── __pycache__/
│   ├── evaluate.py
│   ├── main.py
│   ├── tools.py
│   ├── test_datetime.py
│   ├── test_tavily_api.py
│   ├── test_tools.py
│   ├── test_weather_api.py
│   └── test_web_search.py
│
├── .env
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── notes.md
├── requirements.txt
└── results.csv
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd day-05-multi-tool-assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file using `.env.example` as a reference.

```env
GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 5. Run the assistant

```bash
python -m src.main
```

### 6. Evaluate tool-selection accuracy

```bash
python -m src.evaluate
```

## Evaluation Results

Five unique test queries were used to evaluate tool selection.

| Metric | Result |
|---|---:|
| Test queries | 5 |
| Correct tool selections | 5 |
| Incorrect selections | 0 |
| Tool-selection accuracy | 100% |

Additional performance metrics are automatically recorded in `results.csv`.

## Key Learnings

- Understanding LLM function calling.
- Implementing multi-tool selection and execution.
- Integrating external APIs.
- Handling tool execution errors.
- Tracking token usage and latency.
- Evaluating tool-selection accuracy.

## Conclusion

This project demonstrates how an LLM can interact with multiple external tools through function calling, execute tasks dynamically and monitor its performance.