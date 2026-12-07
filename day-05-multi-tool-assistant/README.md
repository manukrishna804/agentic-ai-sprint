# Day 5 – Smart Multi-Tool AI Assistant

## Overview
A Python-based AI assistant that uses Groq function calling to select and execute tools based on user queries.

## Features
- **Weather Tool:** Retrieves current weather information using OpenWeatherMap API.
- **Date/Time Tool:** Provides current date, day of a given date, and days remaining until a target date.
- **Web Search Tool:** Retrieves current information using Tavily Search API.
- **Performance Tracking:** Records token usage, tool calls, latency, and errors automatically in CSV.

## Tech Stack
- Python
- Groq API
- OpenWeatherMap API
- Tavily API
- Requests
- Python-dotenv

## Project Structure
```text
day-05-multi-tool-assistant/
├── src/
│   ├── main.py
│   ├── tools.py
│   ├── evaluate.py
│   └── test_*.py
├── outputs/
├── results.csv
├── requirements.txt
├── .env.example
├── .gitignore
├── notes.md
└── README.md
```

## Setup

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure API keys in `.env`:

```env
GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
TAVILY_API_KEY=your_tavily_api_key
```

4. Run the assistant:

```bash
python -m src.main
```

5. Evaluate tool-selection accuracy:

```bash
python -m src.evaluate
```

## Evaluation Results

- Test queries: 5
- Correct tool selections: 5
- Tool-selection accuracy: 100%

Performance metrics are automatically stored in `results.csv`.

## Learning Outcomes
- Understanding LLM function calling.
- Implementing multi-tool selection and execution.
- Handling tool errors.
- Tracking token usage and latency.
- Evaluating tool-selection accuracy.