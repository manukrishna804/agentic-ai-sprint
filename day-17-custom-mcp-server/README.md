# Day 17 – Building a Custom MCP Server

> 30-Day Agentic AI Placement Sprint

## Overview

Built a custom **Model Context Protocol (MCP) server** using Python and FastMCP that allows AI assistants such as Claude Desktop to interact with a personal productivity application.

The server connects Claude to an SQLite database and enables it to perform real task-management operations through MCP tools, resources and prompts.

## Architecture

```text
             Claude Desktop
                   |
                   |
             MCP Protocol
                   |
                   v
        Personal Productivity
              MCP Server
             (FastMCP)
                   |
          +--------+--------+
          |                 |
       MCP Tools        MCP Resources
          |                 |
          +--------+--------+
                   |
                   v
             SQLite Database
                   |
                   v
             Task Management
```

## Tech Stack

- Python
- FastMCP
- Model Context Protocol (MCP)
- SQLite
- MCP Inspector
- Claude Desktop

## Project Structure

```text
day-17-custom-mcp-server/
│
├── src/
│   ├── __init__.py
│   ├── server.py
│   └── database.py
│
├── tests/
│
├── outputs/
│
├── productivity.db
├── README.md
├── notes.md
└── requirements.txt
```

## Implemented Features

### 1. MCP Tools

Implemented eight tools:

| Tool | Description |
|---|---|
| `greet_user` | Greets the user |
| `add_task` | Creates a new task |
| `get_all_tasks` | Retrieves all tasks |
| `complete_task` | Marks a task as completed |
| `delete_task` | Deletes a task |
| `get_pending_tasks` | Retrieves pending tasks |
| `search_tasks` | Searches tasks using keywords |
| `get_productivity_stats` | Calculates productivity statistics |

### 2. MCP Resources

Implemented three resources:

| Resource | Description |
|---|---|
| `tasks://all` | Provides all tasks |
| `tasks://pending` | Provides pending tasks |
| `tasks://completed` | Provides completed tasks |

### 3. MCP Prompts

Implemented three reusable prompts:

| Prompt | Description |
|---|---|
| `daily_planner` | Helps organize pending tasks |
| `productivity_review` | Reviews productivity and task progress |
| `task_prioritizer` | Helps prioritize pending tasks |

## Testing and Integration

### MCP Inspector

Used MCP Inspector to test the server and verify:

- Tool registration and execution.
- Resource availability and retrieval.
- Prompt registration and retrieval.
- SQLite database operations.

### Claude Desktop Integration

Connected the custom MCP server to Claude Desktop using its local MCP server configuration.

Successfully demonstrated natural-language interactions with the productivity database.

Examples:

- Creating tasks through Claude.
- Retrieving all tasks.
- Searching tasks by keywords.
- Updating task status.
- Deleting tasks.
- Retrieving productivity statistics.

### Verified Operations

The following operations were successfully tested through Claude Desktop:

| Operation | Result |
|---|---|
| Create a task | Successful |
| Retrieve all tasks | Successful |
| Search tasks | Successful |
| Complete a task | Successful |
| Retrieve productivity statistics | Successful |

## Key Learnings

- Understanding the Model Context Protocol architecture.
- Building custom MCP servers using FastMCP.
- Implementing MCP tools, resources and prompts.
- Connecting AI assistants to external applications.
- Integrating Python applications with SQLite.
- Testing MCP servers using MCP Inspector.
- Integrating local MCP servers with Claude Desktop.

## How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd day-17-custom-mcp-server
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the MCP server

```bash
python -m src.server
```

The server initializes the SQLite database and starts using the configured MCP transport.

## Outcome

Successfully developed and tested a custom MCP server that connects Claude Desktop to a real SQLite-backed productivity application.

**Day 17 completed as part of the 30-Day Agentic AI Placement Sprint.**

---

*Learning by building, testing and integrating real-world AI applications.*