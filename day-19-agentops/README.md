# 🚀 AgentOps – AI Agent Monitoring & Optimization Platform

AgentOps is an AI agent monitoring and optimization platform built using Python. It focuses on improving LLM application performance through prompt optimization, intelligent model routing, response caching, evaluation and execution monitoring.

The platform combines Langfuse observability with a Streamlit dashboard to monitor agent executions, analyze performance and visualize optimization results.

## 🎯 Project Objectives

- Monitor LLM and AI agent executions.
- Track token consumption and execution latency.
- Evaluate response quality using LLM-as-a-Judge.
- Optimize prompts to reduce token consumption.
- Implement response caching to avoid unnecessary LLM calls.
- Route queries to different models based on complexity.
- Visualize execution metrics through interactive dashboards.

## ⚙️ Key Features

### 1. LLM Observability
- Integrated Langfuse for execution tracing.
- Tracks agent execution metadata.
- Records model information, latency and cache status.

### 2. LLM Evaluation
- Implemented an LLM-as-a-Judge evaluation system.
- Evaluates responses based on:
  - Correctness
  - Relevance
  - Completeness
- Generates evaluation results for analysis.

### 3. Prompt Optimization
- Developed baseline and optimized prompt comparisons.
- Measures input tokens, output tokens and execution latency.
- Generates benchmark reports for performance analysis.

### 4. Response Caching
- Implemented SQLite-based response caching.
- Uses SHA-256 hashing to generate cache keys.
- Avoids repeated LLM calls for previously processed questions.
- Tracks cache HIT and MISS operations.

### 5. Intelligent Model Routing
- Implemented a keyword-based query complexity classifier.
- Routes simple and complex questions to different Groq models.
- Compares model performance through benchmarking.

### 6. AgentOps Execution Engine
- Combines model routing and response caching.
- Checks the cache before calling an LLM.
- Executes the selected model when no cached response exists.
- Records execution details in SQLite.
- Sends execution traces to Langfuse.

### 7. Interactive Streamlit Dashboard

Two dashboard interfaces are available.

**Benchmark Dashboard (`app.py`)**
- Prompt optimization comparison.
- Token consumption analysis.
- Latency comparison.
- Answer quality evaluation.
- Cache performance.
- Model performance.
- Optimization summary.

**AI Playground (`playground.py`)**
- Interactive question submission.
- Dynamic model selection.
- Cache HIT/MISS information.
- Token and latency metrics.
- Execution history.
- Interactive analytics and filters.
- Visualizations using Plotly.

## 🏗️ Project Architecture

```text
day-19-agentops/
│
├── outputs/
│   ├── agent_cache.db
│   ├── optimization_benchmark.csv
│   ├── cache_benchmark.csv
│   ├── model_benchmark.csv
│   ├── quality_benchmark.csv
│   └── final_optimization_report.csv
│
├── src/
│   │
│   ├── dashboard/
│   │   ├── app.py
│   │   └── playground.py
│   │
│   ├── evaluation/
│   │   ├── dataset.py
│   │   ├── evaluator.py
│   │   └── llm_judge.py
│   │
│   ├── observability/
│   │   ├── first_trace.py
│   │   ├── langfuse_client.py
│   │   └── llm_tracker.py
│   │
│   └── optimization/
│       ├── agentops_engine.py
│       ├── benchmark.py
│       ├── cache_benchmark.py
│       ├── cache_manager.py
│       ├── cache_test.py
│       ├── execution_tracker.py
│       ├── list_models.py
│       ├── model_benchmark.py
│       ├── model_router.py
│       ├── prompt_optimizer.py
│       ├── quality_benchmark.py
│       └── results_analyzer.py
│
├── .env
├── .env.example
├── .gitignore
├── notes.md
├── README.md
└── requirements.txt
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Provider | Groq |
| LLM Models | GPT-OSS-20B, GPT-OSS-120B |
| Observability | Langfuse |
| Database | SQLite |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| Visualization | Plotly |
| Environment Management | python-dotenv |

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
```

Navigate to the Day 19 directory:

```bash
cd agentic-ai-sprint/day-19-agentops
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_HOST=your_langfuse_host
```

Never commit your actual API keys or credentials.

### 5. Run the Benchmark Dashboard

```bash
streamlit run src/dashboard/app.py
```

### 6. Run the Interactive AI Playground

```bash
streamlit run src/dashboard/playground.py
```

## 📊 Benchmark Results

The initial experiments produced the following observations:

| Optimization | Observed Result |
|---|---|
| Prompt Optimization | 53.12% average token reduction in the two matched quality-benchmark questions |
| Response Caching | Approximately 92.57% average cache latency reduction in the initial cache benchmark |
| Model Benchmarking | GPT-OSS-20B was faster than GPT-OSS-120B in the initial small benchmark |
| Response Caching Test | A repeated request was served without another LLM call |

These are experimental results from small benchmark samples, not universal performance guarantees.

## 🔄 AgentOps Execution Workflow

```text
             User Question
                   |
                   v
             AgentOps Engine
                   |
                   v
              Cache Check
               /      \
             HIT      MISS
              |         |
              |         v
              |    Model Router
              |         |
              |         v
              |     Groq LLM
              |         |
              |         v
              |    Generate Answer
              |         |
              |         v
              |    Save Response
              |         |
              |         |
              v         v
            Return Response
                   |
                   v
          Execution Tracking
                   |
             +-----+-----+
             |           |
             v           v
          SQLite      Langfuse
             |
             v
       Streamlit Analytics
```

## 🧠 Key Learnings

Through this project, I explored:

- LLM observability and execution tracing.
- LLM-as-a-Judge evaluation.
- Prompt optimization and benchmarking.
- Application-level response caching.
- Query complexity classification.
- Dynamic model routing.
- SQLite-based execution tracking.
- Interactive AI monitoring dashboards.
- Performance analysis and visualization.

## ⚠️ Current Limitations

- Model routing currently uses keyword-based complexity classification.
- Cache keys are based on normalized questions and do not yet account for model or prompt versions.
- Quality evaluation uses a small dataset and requires broader validation.
- Benchmark results can vary depending on model availability, API limits and execution conditions.
- Cost estimation is not yet based on verified provider pricing.

## 👨‍💻 Author

**Manu Krishna**

B.Tech Information Technology | Government Engineering College Palakkad

GitHub: [manukrishna804](https://github.com/manukrishna804)

Portfolio: https://manu-s-dev-portfolio-97ov.vercel.app/

---

*Part of my 30-Day Agentic AI Placement Sprint.*