# Day 6 – Autonomous Math Agent 🤖

An autonomous multi-step mathematical problem-solving agent built using **Python and Groq API**, without using any agent framework.

Part of my **30-Day Agentic AI Placement Sprint**.

## 🚀 Features

- Natural-language mathematical problem solving.
- LLM-based action planning using Groq.
- Autonomous plan → execute → observe loop.
- Python-based mathematical tools.
- JSON action validation.
- Execution history and state management.
- Maximum step limit and repeated-action detection.
- Token usage, latency and estimated cost tracking.
- Automated evaluation using 10 tasks.
- Cost-per-task visualization.

## 🛠️ Tech Stack

- Python 3.11
- Groq API – GPT-OSS 20B
- python-dotenv
- Rich
- Matplotlib
- Pytest

## 📂 Project Structure

```text
day-06-autonomous-math-agent/
├── src/
│   ├── agent.py
│   ├── planner.py
│   ├── tools.py
│   ├── executor.py
│   ├── state.py
│   ├── tool_schemas.py
│   ├── validator.py
│   ├── metrics.py
│   ├── logger.py
│   ├── evaluation_tasks.py
│   └── visualizer.py
├── tests/
├── outputs/
├── main.py
├── evaluate.py
├── test_planner.py
├── results.csv
├── requirements.txt
└── README.md
```

## ⚙️ Setup

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git

cd agentic-ai-sprint/day-06-autonomous-math-agent

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

## ▶️ Run the Agent

```bash
python main.py
```

## 📊 Evaluation

Run 10 predefined mathematical tasks:

```bash
python evaluate.py
```

Generate the cost visualization:

```bash
python -m src.visualizer
```

Results are stored in `results.csv`, and the chart is saved in `outputs/cost_per_task.png`.

## 🧠 Agentic AI Concepts

- Agent loop
- Planning and action selection
- Tool execution
- Observations and feedback
- Agent state management
- Stopping conditions
- Token and cost monitoring

## 👨‍💻 Author

**Manu Krishna**  
B.Tech Information Technology | Government Engineering College Palakkad

- [GitHub](https://github.com/manukrishna804)
- [Portfolio](https://manu-s-dev-portfolio-97ov.vercel.app/)

*Built as part of the 30-Day Agentic AI Placement Sprint.*