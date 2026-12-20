# Day 18 – MCP Client: Learning Notes

## 1. Objective

The objective of Day 18 was to understand how an AI application can connect to multiple MCP servers and use their tools through a single interface.

Instead of creating another standalone chatbot, I built an MCP client that communicates with:

1. A custom Productivity MCP Server.
2. A GitHub MCP Server.

The Groq LLM acts as the reasoning component that interprets user requests and determines which tools should be executed.

---

## 2. What is an MCP Client?

An MCP client is a component that connects an AI application to an MCP server.

It establishes communication with the server and allows the application to discover and execute available tools.

In this project, the MCP client connects to multiple servers using the Python MCP SDK.

### Main responsibilities

- Establish connections with MCP servers.
- Initialize MCP sessions.
- Discover available tools.
- Retrieve tool descriptions and input schemas.
- Execute tools with appropriate arguments.
- Process the returned results.

---

## 3. Understanding the Architecture

The application contains the following components.

### A. Streamlit UI

Provides the user-facing conversational interface.

Users enter natural-language requests, and the application displays the generated responses.

### B. MCP Agent

The agent coordinates the complete workflow.

Responsibilities:

- Manages conversation history.
- Retrieves available MCP tools.
- Communicates with Groq.
- Selects tools.
- Executes tools through the MCP client.
- Generates final responses.

Main file:

`src/agent/llm_agent.py`

### C. MCP Tool Executor

Responsible for connecting to MCP servers and executing tools.

Main file:

`src/client/tool_executor.py`

It maintains the server configurations and discovered tool registry.

### D. Groq LLM

Used for understanding natural-language requests and selecting appropriate tools.

The application experimented with:

- `openai/gpt-oss-120b`
- `openai/gpt-oss-20b`

### E. MCP Servers

Two servers are integrated:

**Productivity MCP Server**

The custom server developed on Day 17.

It connects to an SQLite database and provides task-management functionality.

**GitHub MCP Server**

A GitHub-provided MCP server launched using Docker.

It enables interaction with GitHub through available MCP tools.

---

## 4. Important MCP Concepts

### ClientSession

`ClientSession` manages communication between the MCP client and server.

It provides methods to initialize sessions, discover tools and execute operations.

### StdioServerParameters

Defines how an MCP server process should be started.

It includes parameters such as:

- Command.
- Arguments.
- Working directory.
- Environment variables.

### stdio_client

Creates the communication channels between the client and the MCP server using standard input and output.

### initialize()

Initializes the MCP session before performing operations.

### list_tools()

Retrieves the tools registered by an MCP server.

### call_tool()

Executes a selected MCP tool with the supplied arguments.

---

## 5. Dynamic Tool Discovery

Instead of manually defining every available MCP tool, the client discovers tools dynamically.

The workflow:

1. Connect to the Productivity MCP Server.
2. Initialize the session.
3. Call `list_tools()`.
4. Store the discovered tool information.
5. Repeat the process for the GitHub MCP Server.

The discovered tools are stored in:

`self.tool_registry`

During testing:

| MCP Server | Discovered Tools |
|---|---:|
| Productivity MCP | 8 |
| GitHub MCP | 47 |
| Total | 55 |

The agent exposes only selected tools to the LLM using an allowlist.

---

## 6. Tool Selection Workflow

The LLM does not directly execute the MCP tools.

Instead, the application uses a JSON-based tool-selection mechanism.

Example:

User request:

```text
Show me all my pending tasks.
```

Expected LLM selection:

```json
{
    "tool": "get_pending_tasks",
    "arguments": {}
}
```

The agent then:

1. Parses the JSON response.
2. Extracts the tool name.
3. Validates the tool.
4. Passes the arguments to the MCP executor.
5. Receives the result.
6. Sends the result to the LLM for response generation.

This separates LLM reasoning from actual tool execution.

---

## 7. Productivity MCP Integration

The Productivity MCP Server was developed on Day 17.

It provides access to a SQLite-backed task management application.

Selected tools used by the Day 18 client:

| Tool | Function |
|---|---|
| `greet_user` | Greets the user |
| `add_task` | Creates a task |
| `get_all_tasks` | Retrieves all tasks |
| `get_pending_tasks` | Retrieves pending tasks |
| `search_tasks` | Searches tasks |
| `get_productivity_stats` | Retrieves productivity statistics |

Example:

```text
User: Give me my pending tasks.
```

The agent selects `get_pending_tasks`, executes it through the Productivity MCP Server and generates a response from the returned data.

---

## 8. GitHub MCP Integration

The GitHub MCP Server is launched using Docker.

It uses a GitHub Personal Access Token for authentication.

Selected tools:

| Tool | Function |
|---|---|
| `get_me` | Retrieves authenticated GitHub user information |
| `search_repositories` | Searches repositories |
| `get_file_contents` | Retrieves repository file contents |

The current implementation restricts repository operations to:

- Owner: `manukrishna804`
- Repository: `agentic-ai-sprint`

### Nested File Retrieval

Example request:

```text
Retrieve the README from day-17-custom-mcp-server.
```

Expected tool arguments:

```json
{
    "owner": "manukrishna804",
    "repo": "agentic-ai-sprint",
    "path": "day-17-custom-mcp-server/README.md"
}
```

The GitHub MCP response can contain an EmbeddedResource.

The actual text content is accessible through:

```python
item.resource.text
```

This is important because the normal TextContent response may contain only a success message rather than the actual file contents.

---

## 9. MCP Response Handling

MCP tool responses are not always simple strings.

The application handles different response types.

### Normal TextContent

```python
item.text
```

Contains ordinary text returned by the tool.

### EmbeddedResource

```python
item.resource.text
```

Contains embedded text resources, such as retrieved GitHub file contents.

### Base64-Encoded Content

Some file responses may contain encoded content.

The application uses Python's `base64` module to decode it.

Example:

```python
decoded = base64.b64decode(
    content
).decode(
    "utf-8",
    errors="replace"
)
```

Understanding these response types was important when debugging nested GitHub README retrieval.

---

## 10. Conversation Memory

The agent stores previous user and assistant messages in:

```python
self.conversation_history
```

The history is passed into subsequent LLM requests to provide conversational context.

A maximum history size is configured:

```python
self.max_history = 20
```

Older messages are removed when the history exceeds the configured limit.

---

## 11. Model Selection and API Rate Limits

Two Groq models were experimented with:

### GPT-OSS-120B

Advantages:

- Strong reasoning capabilities.
- Worked with the original JSON-based tool-selection workflow.

Limitation encountered:

- Groq daily request limit was reached.

### GPT-OSS-20B

Advantages:

- Smaller model.
- Suitable for experimenting with tool selection and response generation.

Issue encountered:

- Generated native tool calls even though the application expected JSON-based tool-selection text.

This demonstrated that model compatibility matters when implementing custom tool orchestration.

### Important Learning

Changing API keys does not necessarily provide additional quota.

Groq rate limits can apply at the organization and service-tier level.

Always check the model's current limits before planning demonstrations.

---

## 12. Challenges and Debugging

### Challenge 1: MCP Tool Discovery

Initially, the agent used an incorrect executor method.

Resolution:

Used the actual `discover_tools()` method implemented in `MCPToolExecutor`.

### Challenge 2: Tool Registry Access

The agent initially expected a `tools` attribute.

Resolution:

Used the actual `tool_registry` dictionary to access discovered tools.

### Challenge 3: GitHub README Retrieval

The GitHub MCP tool returned a success message in normal text but stored the actual README content inside an EmbeddedResource.

Resolution:

Updated `extract_tool_result()` to extract:

```python
item.resource.text
```

### Challenge 4: Groq Rate Limits

The GPT-OSS-120B model reached its daily request limit.

Resolution:

Investigated alternative model usage and API quota availability.

### Challenge 5: Native Tool Calling

GPT-OSS-20B generated native tool calls instead of the expected JSON response.

This caused compatibility issues with the custom tool-selection workflow.

Learning:

The LLM response format and tool orchestration strategy must be compatible.

---

## 13. Important Commands

### Activate virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

### Start Streamlit

```powershell
streamlit run app.py
```

### Stop Streamlit

```powershell
Ctrl + C
```

---

## 14. Key Takeaways

1. Understood how MCP clients communicate with MCP servers.
2. Integrated multiple independent MCP servers.
3. Implemented dynamic tool discovery.
4. Connected Groq LLMs with MCP tools.
5. Implemented JSON-based tool selection.
6. Understood asynchronous MCP communication.
7. Handled text and embedded resource responses.
8. Integrated GitHub functionality through Docker.
9. Connected an existing SQLite-backed productivity application.
10. Learned about model compatibility and API rate limits.

---

## 15. Day 18 Outcome

Built a conversational AI assistant that connects multiple MCP servers and allows users to interact with external applications through natural language.

The project provided practical experience with MCP architecture, tool discovery, tool execution, LLM orchestration and integration of external services.

**Day 18 – Completed.**

30-Day Agentic AI Placement Sprint.