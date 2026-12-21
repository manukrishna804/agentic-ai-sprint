# Day 19 – AgentOps Development Notes

## Project Name
AgentOps – AI Agent Monitoring & Optimization Platform

## Objective

Build a platform to monitor, evaluate and optimize LLM-powered applications.

The main focus is to understand how AI agent executions can be monitored and improved using observability, evaluation, caching, prompt optimization and model routing.

---

## 1. Environment Setup

### Technologies Installed

- Python 3.11
- Groq
- Langfuse
- Streamlit
- Pandas
- Plotly
- SQLite
- python-dotenv

### Environment Variables

Configured the following variables in `.env`:

- GROQ_API_KEY
- GROQ_MODEL
- LANGFUSE_PUBLIC_KEY
- LANGFUSE_SECRET_KEY
- LANGFUSE_HOST

Credentials are excluded from Git using `.gitignore`.

---

## 2. Langfuse Observability

### Implementation

Created:

- `src/observability/langfuse_client.py`
- `src/observability/first_trace.py`
- `src/observability/llm_tracker.py`

### Concepts Learned

- Langfuse client initialization.
- Trace and span creation.
- Execution input and output tracking.
- Metadata recording.
- LLM execution monitoring.
- Trace submission using `flush()`.

### Result

Successfully connected the application to Langfuse and verified that execution traces appeared in the dashboard.

---

## 3. LLM Evaluation

### Files

- `src/evaluation/dataset.py`
- `src/evaluation/llm_judge.py`
- `src/evaluation/evaluator.py`

### Implementation

Created a small question-answer evaluation dataset.

Implemented an LLM-as-a-Judge approach to evaluate generated answers using:

1. Correctness
2. Relevance
3. Completeness

The evaluation results are stored in:

`outputs/evaluation_results.json`

### Learning

Understood how an LLM can evaluate another LLM's generated response using predefined evaluation criteria.

---

## 4. Prompt Optimization

### Files

- `src/optimization/prompt_optimizer.py`
- `src/optimization/benchmark.py`

### Implementation

Compared baseline prompts with optimized prompts.

Measured:

- Input tokens.
- Output tokens.
- Total tokens.
- Execution latency.
- Token reduction percentage.
- Latency reduction percentage.

### Benchmark Output

`outputs/optimization_benchmark.csv`

### Initial Observation

The matched quality-benchmark subset showed:

- 53.12% average token reduction.
- 41.08% average latency reduction.

These figures are based on two matched questions, not the entire benchmark dataset.

---

## 5. Quality Benchmarking

### File

`src/optimization/quality_benchmark.py`

### Implementation

Compared baseline and optimized responses using the LLM-as-a-Judge evaluator.

Stored results in:

`outputs/quality_benchmark.csv`

### Observation

The initial experiment showed different quality scores between baseline and optimized prompts.

However, one baseline response was empty, and the evaluation used only two questions.

Therefore, the quality results are preliminary and require more testing.

---

## 6. Results Analysis

### File

`src/optimization/results_analyzer.py`

### Implementation

Combined optimization benchmark results with quality benchmark results.

Compared:

- Token reduction.
- Latency reduction.
- Baseline quality.
- Optimized quality.
- Quality difference.

### Output

`outputs/final_optimization_report.csv`

---

## 7. SQLite Response Caching

### Files

- `src/optimization/cache_manager.py`
- `src/optimization/cache_test.py`
- `src/optimization/cache_benchmark.py`

### Implementation

Developed an application-level response cache using SQLite.

Created a cache key using SHA-256 hashing of the normalized question.

### Workflow

1. Receive a question.
2. Generate its cache key.
3. Search SQLite for an existing response.
4. Return the stored response if available.
5. Otherwise, call the LLM.
6. Store the generated response in SQLite.

### Cache Status

**HIT:** A previously stored response is available.

**MISS:** No stored response exists, so the LLM must generate an answer.

### Benchmark Output

`outputs/cache_benchmark.csv`

### Initial Observation

A repeated request was served significantly faster than the original LLM request.

One individual test showed approximately 99.81% latency reduction.

The initial five-question cache benchmark showed approximately 92.57% average latency reduction. One question was already cached before the benchmark, so this is not a pure MISS-to-HIT measurement.

---

## 8. Intelligent Model Routing

### Files

- `src/optimization/model_router.py`
- `src/optimization/list_models.py`
- `src/optimization/model_benchmark.py`

### Implementation

Created a keyword-based complexity classifier.

Questions are classified into:

- Simple
- Complex

Configured model routing:

| Complexity | Model |
|---|---|
| Simple | openai/gpt-oss-20b |
| Complex | openai/gpt-oss-120b |

### Benchmark

Compared the two models using a small set of questions.

### Initial Observation

GPT-OSS-20B showed lower average generation latency in the initial benchmark.

The benchmark used a small sample and capped output tokens, so the result should not be treated as a general model-performance conclusion.

### Output

`outputs/model_benchmark.csv`

---

## 9. Combined AgentOps Engine

### File

`src/optimization/agentops_engine.py`

### Implementation

Combined:

- SQLite response caching.
- Complexity classification.
- Dynamic model selection.
- Groq API integration.
- Execution latency measurement.
- Token usage tracking.
- Langfuse observability.

### Execution Workflow

```text
User Question
     |
     v
Cache Check
     |
  +--+--+
  |     |
 HIT   MISS
  |     |
  |     v
  |  Model Selection
  |     |
  |     v
  |  Groq API Call
  |     |
  |     v
  |  Save Response
  |     |
  +-----+
     |
     v
Return Result
     |
     v
Record Execution
     |
  +--+--+
  |     |
SQLite Langfuse
```

### Test Results

For a new question:

| Metric | First Request | Second Request |
|---|---:|---:|
| Cache Status | MISS | HIT |
| Input Tokens | 83 | 0 |
| Output Tokens | 300 | 0 |
| Latency | 1.1781s | 0.0023s |

The second request retrieved the stored response without another LLM call.

---

## 10. Execution History Tracking

### File

`src/optimization/execution_tracker.py`

### Implementation

Created an `execution_history` table in the existing SQLite database.

Recorded:

- Execution ID.
- User question.
- Selected model.
- Complexity.
- Cache status.
- Input tokens.
- Output tokens.
- Execution latency.
- Execution timestamp.

### Purpose

To maintain execution records and use them for dynamic dashboard analytics.

---

## 11. Streamlit Benchmark Dashboard

### File

`src/dashboard/app.py`

### Features

- Token reduction KPI.
- Latency reduction KPI.
- Baseline and optimized quality comparison.
- Token usage charts.
- Latency comparison charts.
- Quality comparison charts.
- Cache benchmark visualization.
- Model performance comparison.
- Optimization summary.

---

## 12. Interactive AI Playground

### File

`src/dashboard/playground.py`

### Features

- User question input.
- Agent execution.
- Dynamic model selection.
- Cache HIT/MISS display.
- Generated answer display.
- Input and output token metrics.
- Execution latency.
- Complexity information.

### Live Execution Analytics

Implemented visualizations using actual SQLite execution history:

1. Execution latency over time.
2. Cache HIT/MISS distribution.
3. Model usage distribution.
4. Token consumption per execution.
5. Execution history table.

### Interactive Filters

Added filters for:

- Cache status.
- Selected model.
- Query complexity.

The KPI cards and charts update based on the selected filters.

---

## 13. Important Commands

### Run the benchmark dashboard

```powershell
streamlit run src/dashboard/app.py
```

### Run the interactive playground

```powershell
streamlit run src/dashboard/playground.py
```

### Run the AgentOps engine

```powershell
python -m src.optimization.agentops_engine
```

### Initialize execution history

```powershell
python -m src.optimization.execution_tracker
```

---

## 14. Key Concepts Learned

- LLM observability.
- Langfuse tracing.
- LLM-as-a-Judge.
- Prompt optimization.
- Token and latency benchmarking.
- SQLite response caching.
- SHA-256 cache keys.
- Model routing.
- Query complexity classification.
- Execution tracking.
- Streamlit dashboard development.
- Plotly visualizations.
- Interactive analytics.

---

## 15. Future Improvements

- Replace keyword-based complexity classification with a more robust classifier.
- Include model and prompt version information in cache keys.
- Improve evaluation using larger and more diverse datasets.
- Add more comprehensive error and failure tracking.
- Track LLM cost using verified model pricing.
- Add model selection controls to the Playground.
- Improve dashboard filtering and time-based analytics.
- Add automated evaluation and regression testing.

---

## Final Outcome

Built an AgentOps prototype that combines LLM observability, evaluation, prompt optimization, response caching, model routing and interactive execution analytics.

The project demonstrates how monitoring and optimization techniques can be integrated into an LLM-powered application.