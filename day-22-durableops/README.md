# 🌐 DurableOps – Prompt-to-Live-Website AI Platform

**Day 22 | 30-Day Agentic AI Placement Sprint**

DurableOps is an AI-powered website generation platform that transforms natural-language descriptions into functional websites.

Instead of manually writing frontend code, users describe what they want to build. DurableOps uses an LLM-powered workflow to generate HTML, CSS and JavaScript, validate the generated files, launch a local web server and make the website available for preview.

The platform combines **LLM-based code generation, LangGraph orchestration, durable execution and automated website hosting**.

---

## 🚀 Project Overview

What if you could create and launch a website just by describing it?

DurableOps makes this possible through an automated workflow.

**User Prompt → AI Code Generation → Validation → Local Hosting → Live Website**

Users can enter a description such as:

> Create a simple calculator website with number buttons and basic arithmetic operations.

DurableOps generates the website and makes it accessible through a local browser URL.

---

## ✨ Key Features

- **Prompt-to-Website Generation:** Converts natural-language descriptions into HTML, CSS and JavaScript.
- **AI-Powered Code Generation:** Uses Groq-hosted LLMs to generate website code.
- **Automated Code Validation:** Checks generated files and verifies HTML references to CSS and JavaScript.
- **Local Website Hosting:** Automatically launches generated websites using Python's HTTP server.
- **Browser Launching:** Opens the generated website in the default browser.
- **Durable Workflow Execution:** Uses LangGraph with SQLite checkpointing to preserve workflow state.
- **Stop and Resume:** Supports cooperative workflow interruption and checkpoint-based continuation.
- **Live Execution Monitoring:** Displays workflow progress and execution status through Streamlit.
- **Persistent Server Registry:** Stores website server information in SQLite to reuse existing servers.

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
          WORKFLOW PLANNER
                   |
                   v
             LANGGRAPH
                   |
        +----------+----------+
        |                     |
        v                     v
   SQLite Checkpoints    Workflow Executor
                              |
                 +------------+------------+
                 |            |            |
                 v            v            v
             GENERATE      VALIDATE      START SERVER
              WEBSITE       WEBSITE          |
                 |            |              |
                 v            v              v
             Groq LLM     HTML/CSS/JS    Python HTTP
                           Validation      Server
                                                |
                                                v
                                          BROWSER LAUNCH
                                                |
                                                v
                                         GENERATED WEBSITE
```

---

## 🔄 Workflow Execution

DurableOps executes four main operations.

### 1. Generate Website

- Receives the user's website description.
- Sends the prompt to the Groq LLM.
- Generates HTML, CSS and JavaScript.
- Saves the generated files inside the execution-specific workspace.

### 2. Validate Website

Checks:

- Whether `index.html` exists.
- Whether `style.css` exists.
- Whether `script.js` exists.
- Whether HTML correctly references the CSS file.
- Whether HTML correctly references the JavaScript file.

### 3. Start Website Server

- Finds an available local port.
- Starts a Python HTTP server.
- Stores execution ID, port, process ID and URL in SQLite.
- Reuses an existing server when available.

### 4. Open Website

- Validates the generated website URL.
- Opens the local website in the default browser.
- Returns the website URL and execution result.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Groq API | LLM-based website generation |
| GPT-OSS models | AI-powered generation and planning |
| LangGraph | Workflow orchestration |
| SQLite | Workflow checkpoints and server registry |
| FastAPI | Backend API |
| Streamlit | Interactive frontend |
| HTML | Website structure |
| CSS | Website styling |
| JavaScript | Website functionality |
| Python HTTP Server | Local website hosting |
| Requests | Frontend-backend communication |

---

## 📁 Project Structure

```text
day-22-durableops/
│
├── backend/
│   ├── agent/
│   │   ├── planner.py
│   │   ├── state.py
│   │   └── durable_graph.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   ├── execution/
│   │   ├── agent_runner.py
│   │   ├── workflow_executor.py
│   │   ├── worker.py
│   │   └── control_store.py
│   │
│   ├── tools/
│   │   ├── website_generator.py
│   │   ├── website_validator.py
│   │   ├── website_host.py
│   │   └── browser_launcher.py
│   │
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── workspace/
│   ├── generated_websites/
│   ├── logs/
│   ├── outputs/
│   └── user_project/
│
├── .env
├── requirements.txt
├── durableops_checkpoints.db
└── website_servers.db
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
```

Navigate to the project:

```bash
cd agentic-ai-sprint/day-22-durableops
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Do not commit `.env` to GitHub.

### 5. Start FastAPI Backend

```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

### 6. Start Streamlit Frontend

Open another terminal and activate the same virtual environment.

```bash
streamlit run frontend/streamlit_app.py
```

Open the Streamlit application at:

```text
http://localhost:8501
```

---

## 🎯 How to Use

1. Open the DurableOps Streamlit application.
2. Enter a natural-language description of the website.
3. Click **Generate Website**.
4. Monitor the workflow stages through the execution dashboard.
5. Wait for generation, validation and hosting to complete.
6. Open the generated website using the provided URL.

---

## 🧠 Durable Execution and Recovery

DurableOps uses LangGraph and SQLite checkpointing to preserve workflow execution state.

The workflow maintains information such as:

- Execution ID
- User request
- Workflow steps
- Current execution step
- Completed operations
- Execution status
- Generated website path
- Website URL
- Error information

### Stop and Resume

The application supports cooperative stopping and resuming.

**Stop:**
- Submits a stop request.
- The workflow checks for the request after an operation.
- Execution pauses at a workflow boundary.

**Resume:**
- Retrieves the saved workflow checkpoint.
- Launches a background worker.
- Continues execution from the saved workflow state.

This allows workflows to continue without restarting all previously completed operations.

---

## 🔮 Future Improvements

- Support multiple frontend frameworks such as React and Vue.
- Add generated website editing through natural-language instructions.
- Introduce automated website testing.
- Add code quality and security analysis.
- Support deployment to cloud hosting platforms.
- Add website version management.
- Improve server lifecycle management and cleanup.
- Add execution logs and detailed error tracing.

---

## 👨‍💻 Author

**Manu Krishna**

B.Tech Information Technology | Government Engineering College Palakkad

30-Day Agentic AI Placement Sprint

GitHub: [@manukrishna804](https://github.com/manukrishna804)

---

**DurableOps – Describe it. Generate it. Launch it.**