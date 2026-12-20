# Day 18 – MCP Client: Building an AI Assistant with Multiple MCP Servers

> 30-Day Agentic AI Placement Sprint

## Overview

Built an AI-powered MCP Client using Python and Streamlit that connects multiple Model Context Protocol (MCP) servers through a single conversational interface.

The assistant uses Groq LLMs to understand natural-language requests, select appropriate MCP tools, execute operations and generate responses based on the retrieved information.

The project integrates two MCP servers:

- **GitHub MCP Server:** Interacts with GitHub to retrieve profile information, search repositories and access repository files.
- **Productivity MCP Server:** Connects to the custom MCP server developed on Day 17 to manage tasks and retrieve productivity information.

The goal is to demonstrate how an AI assistant can interact with external applications and services using MCP rather than relying only on text generation.

## Architecture

```text
                  User
                   |
                   v
             Streamlit UI
                   |
                   v
              MCP Client
                   |
                   v
              MCP Agent
                   |
             Groq LLM
                   |
          Tool Selection (JSON)
                   |
          +--------+--------+
          |                 |
          v                 v
   Productivity MCP     GitHub MCP
       Server             Server
          |                 |
          v                 v
    SQLite Database     GitHub API
          |                 |
          +--------+--------+
                   |
                   v
             Tool Results
                   |
                   v
             Groq LLM
                   |
                   v
           Final AI Response
                   |
                   v
              Streamlit UI
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web interface |
| Groq API | LLM inference |
| GPT-OSS-120B / GPT-OSS-20B | Language models used for experimentation |
| Model Context Protocol (MCP) | Communication between the client and MCP servers |
| FastMCP | Custom Productivity MCP Server |
| SQLite | Productivity task storage |
| GitHub MCP Server | GitHub integration |
| Docker | Running the GitHub MCP Server |
| python-dotenv | Environment variable management |
| asyncio | Asynchronous MCP operations |

## Project Structure

```text
day-18-mcp-client/
│
├── src/
│   ├── agent/
│   │   └── llm_agent.py
│   │
│   └── client/
│       └── tool_executor.py
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Implemented Features

### 1. Multiple MCP Server Integration

Connected two independent MCP servers through a single MCP client.

**Productivity MCP Server**

- Connects to the custom FastMCP server developed on Day 17.
- Executes productivity-related tools.
- Interacts with the SQLite-backed task management application.

**GitHub MCP Server**

- Runs through Docker.
- Uses a GitHub Personal Access Token for authentication.
- Provides access to GitHub-related tools.

### 2. Dynamic Tool Discovery

The MCP client discovers available tools from connected servers during initialization.

The implementation uses:

- `ClientSession`
- `StdioServerParameters`
- `stdio_client`
- `list_tools()`
- `call_tool()`

A total of 55 tools were discovered during testing:

- 8 Productivity MCP tools.
- 47 GitHub MCP tools.

A selected set of tools is exposed to the LLM for controlled execution.

### 3. LLM-Based Tool Selection

The Groq LLM interprets user requests and selects the appropriate MCP tool.

The agent uses a JSON-based tool-selection workflow:

1. Receives a natural-language request.
2. Provides the available tool descriptions to the LLM.
3. Receives the selected tool and arguments.
4. Validates the tool selection.
5. Executes the MCP tool.
6. Processes the returned information.
7. Generates a natural-language response.

### 4. Productivity Operations

The assistant supports operations such as:

- Greeting the user.
- Creating tasks.
- Retrieving all tasks.
- Retrieving pending tasks.
- Searching tasks.
- Calculating productivity statistics.

### 5. GitHub Integration

The assistant supports GitHub-related operations such as:

- Retrieving GitHub profile information.
- Searching repositories.
- Retrieving repository files.
- Accessing README documentation.

GitHub access is restricted to the configured repository in the current agent implementation.

### 6. MCP Response Handling

MCP tools can return different response types.

The client handles:

- Normal text responses.
- Embedded resources.
- Text-based file contents.
- Base64-encoded file content.

This allows the agent to process file contents returned through MCP EmbeddedResource responses.

### 7. Conversation Memory

The agent maintains conversation history to provide context across multiple interactions.

The conversation history is managed using a configurable maximum history size.

### 8. Streamlit Interface

The Streamlit application provides a conversational interface where users can:

- Enter natural-language questions.
- Interact with the connected MCP servers.
- View AI-generated responses.
- Perform productivity and GitHub operations.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
```

Navigate to the project:

```bash
cd agentic-ai-sprint/day-18-mcp-client
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key

GITHUB_PERSONAL_ACCESS_TOKEN=your_github_token
```

Never commit your `.env` file or expose your API keys publicly.

### 5. Configure Docker

Make sure Docker Desktop is installed and running because the GitHub MCP Server is launched through Docker.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## Example Interactions

### Productivity MCP

**User:**
```text
Add a task called Complete Day 18 Agentic AI project with high priority.
```

**Assistant:**
Creates the task through the Productivity MCP Server.

**User:**
```text
Show me all my pending tasks.
```

**Assistant:**
Retrieves and displays pending tasks from the productivity database.

### GitHub MCP

**User:**
```text
Show my GitHub profile information.
```

**Assistant:**
Retrieves GitHub profile information through the GitHub MCP Server.

**User:**
```text
Show my repositories with their names, descriptions and programming languages.
```

**Assistant:**
Retrieves repository information through GitHub MCP tools.

## Key Learnings

- Understanding the MCP client-server architecture.
- Connecting multiple MCP servers to one AI assistant.
- Implementing MCP tool discovery and execution.
- Integrating Groq LLMs with MCP.
- Building LLM-based tool-selection workflows.
- Handling different MCP response formats.
- Retrieving repository files through GitHub MCP.
- Managing asynchronous MCP communication.
- Implementing conversation memory.
- Building an interactive AI assistant using Streamlit.
- Understanding the importance of API rate limits and model compatibility.

## Outcome

Successfully developed an MCP-powered AI assistant that connects a custom Productivity MCP Server and GitHub MCP Server through a unified conversational interface.

The project demonstrates how MCP enables language models to interact with external applications, access information and perform practical operations using tools.

**Day 18 completed as part of the 30-Day Agentic AI Placement Sprint.**

---

*Learning by building, integrating and experimenting with real-world agentic AI applications.*