# Day 17 – Custom MCP Server: Learning Notes

## 1. What is MCP?

Model Context Protocol (MCP) is an open protocol that allows AI applications to communicate with external tools, data sources and services.

It provides a standardized way for AI assistants to interact with external systems.

Instead of building a separate integration for every AI application, MCP provides a common communication interface.

## 2. MCP Architecture

Main components:

- **MCP Host:** The AI application, such as Claude Desktop.
- **MCP Client:** Manages communication with an MCP server.
- **MCP Server:** Exposes tools, resources and prompts.
- **External Systems:** Databases, APIs, files and applications.

In this project:

- Host: Claude Desktop.
- Server: Personal Productivity MCP Server.
- Framework: FastMCP.
- Database: SQLite.

## 3. Three Core MCP Capabilities

### Tools

Tools allow AI assistants to perform actions.

Examples from this project:

- Add a task.
- Complete a task.
- Delete a task.
- Search tasks.
- Calculate productivity statistics.

### Resources

Resources expose information that AI applications can retrieve.

Implemented resources:

- `tasks://all`
- `tasks://pending`
- `tasks://completed`

### Prompts

Prompts provide reusable templates that help guide AI interactions.

Implemented prompts:

- `daily_planner`
- `productivity_review`
- `task_prioritizer`

## 4. Understanding FastMCP

FastMCP is a Python framework for building MCP servers.

Basic implementation:

```python
from fastmcp import FastMCP

mcp = FastMCP("Personal Productivity Server")
```

### Registering a Tool

```python
@mcp.tool()
def greet_user(name: str):
    return f"Hello, {name}!"
```

### Registering a Resource

```python
@mcp.resource("tasks://all")
def get_tasks():
    return "All tasks"
```

### Registering a Prompt

```python
@mcp.prompt()
def daily_planner():
    return "Help me organize my daily tasks."
```

## 5. SQLite Integration

SQLite is a lightweight relational database that stores data locally.

The project uses a `tasks` table with the following fields:

| Column | Purpose |
|---|---|
| id | Unique task identifier |
| title | Task title |
| description | Task details |
| priority | Task priority |
| status | Pending or Completed |
| created_at | Creation timestamp |

The database operations are implemented in `database.py` and accessed by the MCP tools in `server.py`.

## 6. MCP Inspector

MCP Inspector is a development tool used to inspect and test MCP servers.

Used it to verify:

- Tool registration.
- Tool execution.
- Resource retrieval.
- Prompt retrieval.
- Server communication.

## 7. Claude Desktop Integration

Connected the local FastMCP server to Claude Desktop.

This allowed Claude to interact with the SQLite database through natural-language requests.

Example:

User:

"Add a task to prepare for my technical interview."

Claude can use the `add_task` tool to create the task in the database.

The important concept is that Claude does not directly implement the database operation. It invokes the functionality exposed by the MCP server.

## 8. Testing Performed

| Test | Result |
|---|---|
| Add a task | Passed |
| Retrieve all tasks | Passed |
| Retrieve pending tasks | Passed |
| Search tasks | Passed |
| Complete a task | Passed |
| Delete a task | Passed |
| Productivity statistics | Passed |
| MCP resource retrieval | Passed |
| MCP prompt retrieval | Passed |
| Claude Desktop connection | Passed |

## 9. Important Concepts Learned

1. MCP provides a standardized interface between AI applications and external systems.
2. Tools are used for actions.
3. Resources are used to expose contextual data.
4. Prompts provide reusable interaction templates.
5. FastMCP simplifies MCP server development in Python.
6. MCP servers can connect AI assistants to databases and applications.
7. Claude Desktop can use locally configured MCP servers.

## 10. Final Understanding

Before this implementation, I mainly interacted with AI assistants through prompts and responses.

With MCP, I learned how an AI assistant can interact with an external application through standardized interfaces.

The key takeaway:

**MCP connects AI assistants with real-world tools, data and applications, enabling them to do more than simply generate text.**