# Day 22 – DurableOps: Technical Notes

## 1. Project Objective

Build an AI-powered platform that generates functional websites from natural-language prompts and automatically makes them available through a local web server.

The main objective was to combine LLM-based code generation with durable agentic workflow execution.

---

## 2. Core Concepts Learned

### A. LLM-Based Code Generation

Used the Groq API to generate website source code from user descriptions.

The model generates three separate files:

- `index.html` – Website structure.
- `style.css` – Website styling.
- `script.js` – Website functionality.

The generated response is processed and saved into an execution-specific directory.

**Important implementation considerations:**

- Structured JSON output.
- Response parsing and normalization.
- Required-field validation.
- File creation.
- Handling escaped characters in generated code.

### B. Workflow Orchestration with LangGraph

LangGraph manages the sequence of operations.

The workflow consists of:

```text
START
  |
  v
Generate Website
  |
  v
Validate Website
  |
  v
Start Website Server
  |
  v
Open Website
  |
  v
END
```

Each operation updates the shared workflow state.

### C. Durable Execution

Durable execution allows workflow state to be preserved using SQLite checkpoints.

Important state fields:

| Field | Purpose |
|---|---|
| execution_id | Unique workflow identifier |
| user_request | Original website prompt |
| workflow_steps | Planned operations |
| current_step | Current workflow position |
| completed_steps | Completed operations |
| step_results | Results of executed operations |
| execution_status | Current execution status |
| website_path | Generated website directory |
| website_url | Hosted website URL |
| generated_files | Generated source files |
| error_message | Execution error details |

### D. SQLite Checkpointing

SQLite stores workflow checkpoints so that execution state can be retrieved later.

The checkpoint is associated with a unique thread ID.

This is useful for:

- Tracking workflow progress.
- Recovering saved execution state.
- Supporting workflow continuation.
- Maintaining execution information across worker processes.

### E. Cooperative Stop and Resume

Implemented a cooperative stop mechanism.

The workflow checks for a stop request after completing an operation.

If a stop request is received:

1. The current operation finishes.
2. The workflow detects the stop request.
3. Execution status changes to paused.
4. The checkpoint preserves the workflow state.

When resumed:

1. The saved checkpoint is retrieved.
2. A background worker is launched.
3. The workflow continues from the next pending operation.

**Learning:** Cooperative stopping does not interrupt an LLM request or an operation that is already executing.

---

## 3. Website Generation Pipeline

### Step 1: Prompt Processing

The user submits a website description through Streamlit.

The frontend sends the prompt to:

```text
POST /workflow/start
```

### Step 2: Workflow Planning

The planner generates the required sequence of operations.

Expected operations:

```python
[
    "generate_website",
    "validate_website",
    "start_website",
    "open_website"
]
```

### Step 3: Website Generation

The generator sends the prompt to the Groq model and extracts the generated website code.

Generated files:

```text
workspace/
└── generated_websites/
    └── execution_id/
        ├── index.html
        ├── style.css
        └── script.js
```

### Step 4: Website Validation

The validator checks:

- File existence.
- Non-empty file content.
- CSS reference inside HTML.
- JavaScript reference inside HTML.

An HTML parser is used to inspect the HTML references.

### Step 5: Local Hosting

The website host:

1. Checks whether the website already has a registered server.
2. Finds an available port when a new server is required.
3. Launches Python's HTTP server.
4. Checks whether the server is responding.
5. Stores server information in SQLite.

The generated website becomes accessible through a local URL.

Example:

```text
http://127.0.0.1:54718
```

### Step 6: Browser Launch

The browser launcher validates the URL and uses Python's `webbrowser` module to open the generated website.

---

## 4. API Endpoints

The FastAPI backend exposes the following endpoints.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workflow/start` | Start website generation |
| GET | `/workflow/{execution_id}` | Retrieve workflow status |
| POST | `/workflow/{execution_id}/stop` | Request workflow stop |
| POST | `/workflow/{execution_id}/resume` | Resume paused workflow |

### Start Workflow

Example request:

```json
{
    "user_request": "Create a simple calculator website"
}
```

### Workflow Status

Returns information including:

```json
{
    "execution_id": "execution-id",
    "status": "running",
    "current_step": 2,
    "completed_steps": [
        "generate_website",
        "validate_website"
    ],
    "total_steps": 4,
    "website_path": "",
    "website_url": "",
    "generated_files": [],
    "error": ""
}
```

The actual values change as the workflow executes.

---

## 5. Streamlit Frontend

The Streamlit frontend provides the user interface.

Implemented features:

- Website prompt input.
- Website generation button.
- Execution status dashboard.
- Workflow progress bar.
- Individual workflow stage indicators.
- Automatic status polling.
- Stop and Resume controls.
- Generated website URL.
- Generated file information.

### Automatic Refresh

Used Streamlit fragments:

```python
@st.fragment(run_every="2s")
def live_monitor():
    render_workflow_monitor()
```

This periodically refreshes the workflow monitoring section without requiring the user to refresh the entire page.

---

## 6. Important Technical Challenges

### Challenge 1: LLM Response Parsing

The generated JSON contained escaped characters.

**Solution:**

Implemented response normalization for newline, tab, carriage return and escaped quotation characters before writing the files.

### Challenge 2: Website Validation

The generated HTML sometimes used relative paths for CSS and JavaScript.

**Solution:**

Used URL parsing and filename extraction to validate the referenced files.

### Challenge 3: Persistent Website Server Information

An in-memory dictionary could not share server information between separate Python processes.

**Solution:**

Implemented an SQLite-based server registry to store:

- Execution ID.
- Port.
- Process ID.
- Website URL.
- Server status.

### Challenge 4: FastAPI Entry Point

The initial Uvicorn command referenced a module that did not exist.

**Solution:**

Connected the existing FastAPI application in `backend/api/routes.py` through `backend/main.py`.

The application is started using:

```bash
uvicorn backend.main:app --reload
```

### Challenge 5: Workflow Monitoring

The initial frontend required manual refresh to retrieve workflow progress.

**Solution:**

Implemented Streamlit fragments with periodic execution to retrieve and display updated workflow status.

---

## 7. Key Learnings

1. How to generate frontend source code using an LLM.
2. How to process structured LLM responses.
3. How to validate generated HTML, CSS and JavaScript files.
4. How to orchestrate multiple operations using LangGraph.
5. How to maintain workflow state using SQLite checkpoints.
6. How to implement cooperative stop and resume functionality.
7. How to launch and manage local HTTP server processes.
8. How to share execution information between Python processes using SQLite.
9. How to connect Streamlit and FastAPI.
10. How to implement automatic workflow status monitoring.

---

## 8. Future Scope

- Automated browser-based website testing.
- Website editing through follow-up prompts.
- React and other framework generation.
- AI-based code quality evaluation.
- Automatic deployment to cloud platforms.
- Better process monitoring and server cleanup.
- More robust recovery and concurrent execution handling.

---

## 9. Final Outcome

Built DurableOps, an AI-powered prompt-to-website platform that integrates LLM-based code generation, automated validation, local hosting and durable workflow orchestration.

The project demonstrates how multiple AI and backend components can work together as an automated system rather than functioning as an isolated chatbot.

**Day 22 – 30-Day Agentic AI Placement Sprint**