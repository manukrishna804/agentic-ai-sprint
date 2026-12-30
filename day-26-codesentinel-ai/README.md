# 🛡️ CodeSentinel AI
### Multi-Agent AI-Powered Code Review & Security Analysis Platform

CodeSentinel AI is an intelligent multi-agent code review system that uses specialized AI agents to identify bugs, security vulnerabilities, and code quality issues in source code.

Instead of relying on a single AI model, CodeSentinel AI orchestrates multiple specialized agents using **LangGraph**, executes their analysis in parallel, combines their findings, removes duplicate issues, and generates a consolidated code review report.

Built as part of my **30-Day Agentic AI Sprint – Day 26**.

---

## 🚀 Key Features

- **Multi-Agent Code Analysis:** Three specialized AI agents independently analyze source code.
- **Parallel Execution:** Bug, Security, and Code Quality agents execute concurrently using LangGraph.
- **Bug Detection:** Identifies logical errors, runtime issues, and incorrect program behaviour.
- **Security Analysis:** Detects SQL injection, hardcoded credentials, unsafe functions, and other vulnerabilities.
- **Code Quality Analysis:** Identifies inefficient coding practices, maintainability problems, and unnecessary complexity.
- **Semantic Deduplication:** Uses Sentence Transformers and cosine similarity to identify overlapping findings.
- **Severity Ranking:** Organizes findings into CRITICAL, HIGH, MEDIUM, and LOW categories.
- **Automatic Retry Mechanism:** Failed agent executions can be retried to improve workflow reliability.
- **Agent Monitoring:** Tracks execution status, processing time, and retry attempts.
- **Consolidated Reports:** Generates a final report containing findings and recommendations.
- **Interactive Dashboard:** Streamlit interface for submitting code and exploring analysis results.

---

## 🏗️ System Architecture

```text
                 USER
                   |
                   v
          STREAMLIT FRONTEND
                   |
                   v
             FASTAPI BACKEND
                   |
                   v
          LANGGRAPH SUPERVISOR
                   |
          Parallel Execution
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   BUG AGENT   SECURITY AGENT  QUALITY AGENT
       |           |           |
       v           v           v
   Bug Findings Security      Quality
                 Findings     Findings
       |           |           |
       +-----------+-----------+
                   |
                   v
           FINDINGS MERGER
                   |
                   v
        SEMANTIC DEDUPLICATION
                   |
                   v
           SEVERITY RANKING
                   |
                   v
          REPORT GENERATION
                   |
                   v
          FINAL REVIEW REPORT
                   |
                   v
           STREAMLIT DASHBOARD
```

---

## 🧠 Specialized AI Agents

### 🐛 1. Bug Detection Agent
Analyzes source code to identify:
- Logical errors
- Runtime exceptions
- Incorrect return values
- Potential program failures

### 🔒 2. Security Analysis Agent
Performs security-focused code analysis to detect:
- SQL Injection
- Hardcoded API keys and credentials
- Unsafe function usage
- Potential security vulnerabilities

### ⚙️ 3. Code Quality Agent
Evaluates source code for:
- Unnecessary loops and operations
- Inefficient coding practices
- Unused variables
- Maintainability and readability issues

---

## ⚡ Agentic Workflow

The system uses LangGraph to coordinate the complete review process.

1. Receive source code through the frontend.
2. Send the code to the FastAPI backend.
3. Trigger all three specialized agents in parallel.
4. Collect individual agent findings.
5. Merge findings from all agents.
6. Apply semantic similarity-based deduplication.
7. Rank findings based on severity.
8. Generate a consolidated review report.
9. Return results to the Streamlit dashboard.

### Reliability and Monitoring

The workflow also includes:
- Automatic retry handling for failed agent executions.
- Individual agent execution-time tracking.
- Agent status monitoring.
- Retry-attempt tracking.
- Error collection.
- Overall workflow execution-time measurement.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Agent Orchestration | LangGraph |
| LLM | Groq |
| Backend | FastAPI |
| Frontend | Streamlit |
| Data Validation | Pydantic |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Similarity Calculation | Scikit-learn |
| API Communication | REST API |

---

## 📂 Project Structure

```text
day-26-codesentinel-ai/
│
├── backend/
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── bug_agent.py
│   │   ├── security_agent.py
│   │   ├── quality_agent.py
│   │   └── schemas.py
│   │
│   ├── graph/
│   │   ├── __init__.py
│   │   ├── state.py
│   │   ├── supervisor.py
│   │   ├── nodes.py
│   │   └── processor.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── llm.py
│   │
│   ├── main.py
│   ├── requirements.txt
│   ├── .env
│   └── .env.example
│
├── frontend/
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── editor.py
│   │   ├── sidebar.py
│   │   ├── agent_monitor.py
│   │   ├── findings.py
│   │   └── analytics.py
│   │
│   └── app.py
│
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git

cd agentic-ai-sprint/day-26-codesentinel-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```powershell
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

Ensure the frontend dependencies are installed:

```bash
pip install streamlit requests pandas plotly
```

### 4. Configure Environment Variables

Create a `.env` file inside the `backend` directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

Never commit your actual API key to GitHub.

### 5. Start the Backend

Open the first terminal:

```powershell
cd backend

uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend API:

```text
http://localhost:8000
```

Swagger Documentation:

```text
http://localhost:8000/docs
```

### 6. Start the Frontend

Open another terminal from the project root:

```powershell
cd frontend

streamlit run app.py
```

Open the application:

```text
http://localhost:8501
```

---

## 📊 Example Analysis

The following sample contains multiple potential code issues:

```python
import os

API_KEY = "sk_test_123456"

def get_user(user_id):

    query = "SELECT * FROM users WHERE id = " + user_id

    result = []

    for i in range(len(query)):
        result.append(query[i])

    return eval("1 + 2")


def calculate_total(prices):

    total = 0

    for i in range(len(prices)):
        total = total + prices[i]

    return total
```

CodeSentinel AI can identify issues such as:

- Hardcoded credentials.
- SQL injection risks.
- Unsafe use of `eval()`.
- Unnecessary index-based iteration.
- Unused variables.
- Potential runtime and logical errors.

The final output includes issue descriptions, severity levels, recommendations, and agent attribution.

---

## 🎯 What I Explored

Through this project, I explored practical implementation of:

- Multi-agent system design.
- Parallel agent execution using LangGraph.
- Structured LLM outputs with Pydantic.
- Semantic similarity-based finding deduplication.
- Retry mechanisms and failure handling.
- Agent execution monitoring.
- REST API integration using FastAPI.
- Interactive AI application development using Streamlit.

---

## 👨‍💻 Developer

**Manu Krishna**  
B.Tech Information Technology | 2023–2027

- GitHub: https://github.com/manukrishna804
- Portfolio: https://manu-s-dev-portfolio-97ov.vercel.app/
- LinkedIn: https://www.linkedin.com/

---

## 🚀 30-Day Agentic AI Sprint

This project is part of my journey to explore and build practical Agentic AI systems through a 30-day hands-on challenge.

**Day 26 — CodeSentinel AI: Multi-Agent Code Review System**

Building, experimenting, and learning one agentic system at a time.