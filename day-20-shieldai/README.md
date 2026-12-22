# 🛡️ ShieldAI – LLM Security & Evaluation Platform

ShieldAI is an interactive platform designed to identify prompt injection attacks, evaluate LLM security, and monitor AI application performance.

It combines rule-based security detection, output filtering, model routing, caching, and automated attack simulation.

## 🚀 Features

- **Prompt Injection Detection:** Detects direct and indirect prompt injection, jailbreaks, role manipulation, and instruction overrides.
- **Output Guard:** Identifies potential API key, password, private key, and sensitive information exposure.
- **Attack Simulation:** Simulates different prompt injection attack scenarios.
- **Security Benchmarking:** Evaluates detection performance using confusion matrix, precision, recall, F1-score, and attack success rate.
- **LLM Integration:** Generates responses using Groq models.
- **Intelligent Model Routing:** Selects models based on prompt complexity.
- **Redis Caching:** Reduces repeated LLM requests through response caching.
- **Interactive Dashboard:** Provides security testing, attack simulation, benchmarking, and performance analytics.
- **Load Testing:** Uses Locust to evaluate API performance under concurrent requests.
- **Docker Deployment:** Runs backend, frontend, and Redis using Docker Compose.

## 🏗️ Architecture

```text
                 User
                  |
                  v
          Streamlit Frontend
                  |
                  v
             FastAPI Backend
                  |
          +-------+-------+
          |               |
          v               v
    Security Engine   Model Router
          |               |
          v               v
     Input Filtering   Redis Cache
                          |
                    Cache Miss
                          |
                          v
                       Groq LLM
                          |
                          v
                     Output Guard
                          |
                          v
                   Final Response

       Attack Simulator + Benchmark Engine
                  |
                  v
             Evaluation
```

## 🛠️ Tech Stack

- Python
- FastAPI
- Streamlit
- Groq API
- Redis
- Docker & Docker Compose
- Locust
- Pytest

## 📂 Project Structure

```text
day-20-shieldai/
├── backend/
│   ├── security/
│   │   ├── attack_simulator.py
│   │   ├── detector.py
│   │   └── output_guard.py
│   ├── services/
│   │   ├── cache_service.py
│   │   ├── llm_service.py
│   │   └── model_router.py
│   └── main.py
├── benchmark/
│   └── benchmark_runner.py
├── frontend/
│   └── app.py
├── results/
├── tests/
│   └── test_output_guard.py
├── Dockerfile
├── docker-compose.yml
├── locustfile.py
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── notes.md
```

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
cd agentic-ai-sprint/day-20-shieldai
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

Activate it and install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file using `.env.example`.

Add your Groq API key and model configuration.

### 4. Run with Docker Compose

```bash
docker compose up --build
```

### 5. Access the application

| Component | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8001 |
| API Documentation | http://localhost:8001/docs |

## 📊 Load Testing

Tested using Locust with 10 concurrent users.

| Metric | Result |
|---|---:|
| Total Requests | 2,989 |
| Failed Requests | 0 |
| Average Latency | 6.62 ms |
| p95 Latency | 10 ms |
| p99 Latency | 15 ms |
| Throughput | 16 RPS |

These measurements cover the local security and benchmark API endpoints, not end-to-end LLM generation.

## 🧪 Testing

Run automated tests:

```bash
python -m pytest -v
```

**Current test result:** 5 passed.

## ⚠️ Limitations

- The rule-based detector may miss novel or obfuscated attacks.
- The benchmark uses a small demonstration dataset and is not a comprehensive security evaluation.
- Attack success rate measures whether an attack passes the input security gate, not whether the LLM was successfully compromised.
- Load-testing results represent the tested local environment.

## 🎯 Objective

To explore practical LLM security engineering through prompt injection detection, output validation, attack simulation, model optimization, caching, and performance evaluation.