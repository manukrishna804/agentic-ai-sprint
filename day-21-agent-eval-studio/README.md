# 🧪 AgentEval Studio

**AgentEval Studio** is an agent evaluation framework built to test the performance, reliability, and consistency of an existing AI agent.

For this project, I integrated my Day-12 Stateful AI Assistant and developed an evaluation pipeline to measure its responses across different scenarios.

## 🚀 Key Features

- **Agent Integration:** Connects the existing LangGraph-based assistant.
- **Simulated User Testing:** Runs predefined conversations automatically.
- **Outcome Evaluation:** Checks whether responses satisfy expected results.
- **Trajectory Evaluation:** Measures response completion across conversation turns.
- **Reliability Testing:** Evaluates consistency using repeated runs.
- **LLM-as-a-Judge:** Uses an LLM to assess response quality against human-labelled examples.
- **Regression Gate:** Checks performance against a minimum accuracy threshold.
- **CI Automation:** Runs regression evaluation through GitHub Actions.

## 🛠️ Tech Stack

- Python
- LangGraph
- Groq LLM
- Streamlit
- JSON
- GitHub Actions

## 📂 Project Structure

```text
day-21-agent-eval-studio/
├── .github/workflows/
│   └── regression.yml
├── agent/
│   ├── __init__.py
│   └── target_agent.py
├── datasets/
│   ├── judge_calibration.json
│   └── test_scenarios.json
├── evaluation/
│   ├── llm_judge.py
│   ├── outcome_evaluator.py
│   ├── regression_gate.py
│   ├── reliability_evaluator.py
│   └── trajectory_evaluator.py
├── outputs/
│   ├── judge_results.json
│   ├── reliability_runs.json
│   └── simulation_results.json
├── simulator/
│   └── simulated_user.py
├── tests/
├── app.py
├── requirements.txt
└── README.md
```

## ▶️ Run Evaluation

Activate the virtual environment and run the evaluation scripts:

```bash
python tests/test_outcome_evaluation.py
python tests/test_trajectory_evaluation.py
python tests/test_reliability_evaluation.py
python tests/test_regression_gate.py
```

## 🎯 Goal

To move beyond simply building AI agents and understand how to systematically evaluate their correctness, reliability, consistency, and performance.

**Day 21 of my 30-Day Agentic AI Placement Sprint.**