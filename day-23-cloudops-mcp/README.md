# 🚀 CloudOps MCP

**Docker Infrastructure Monitoring Through the Model Context Protocol
(MCP)**

CloudOps MCP is a Python-based MCP server that exposes read-only Docker
monitoring capabilities to AI assistants. It connects to the Docker
Engine through a Docker socket proxy and makes container information,
logs, resource statistics, and health metadata available as callable MCP
tools.

The project was built as **Day 23 of the 30-Day Practical Agentic AI
Challenge**.

## ✨ Features

-   **Container discovery** --- list Docker containers and their current
    states.
-   **Container inspection** --- retrieve image, creation time, restart
    count, and network mode.
-   **Log retrieval** --- read the latest log lines from a selected
    container.
-   **Resource monitoring** --- retrieve CPU and memory usage
    statistics.
-   **Health inspection** --- inspect Docker health-check status
    separately from running state.
-   **Token authentication** --- protect the MCP endpoint using bearer
    tokens.
-   **Role-based tool access** --- expose different tool permissions for
    admin and viewer tokens.
-   **Dynamic advanced-tool loading** --- load advanced monitoring tools
    during an MCP session.
-   **Claude Desktop integration** --- connect the remote Streamable
    HTTP MCP server through `mcp-remote`.
-   **Containerized deployment** --- run the MCP server and Docker
    socket proxy with Docker Compose.

## 🧰 Tech Stack

  Component                Technology
  ------------------------ ---------------------------------
  Language                 Python
  MCP framework            FastMCP
  Docker integration       Docker SDK for Python
  MCP transport            Streamable HTTP
  Authentication           FastMCP `StaticTokenVerifier`
  Container runtime        Docker
  Docker API access        `tecnativa/docker-socket-proxy`
  Deployment               Docker Compose
  Desktop client           Claude Desktop
  Remote-to-local bridge   `mcp-remote`

## 🏗️ Architecture

``` text
                  Claude Desktop
                        |
                        | MCP client (stdio)
                        v
                    mcp-remote
                        |
                        | Streamable HTTP
                        v
             CloudOps MCP Server
             127.0.0.1:8001 (host)
             0.0.0.0:8000 (container)
                        |
              +---------+---------+
              |                   |
        Authentication       MCP tools
        Bearer tokens        - list containers
        Admin / Viewer       - inspect container
                             - get logs
                             - get stats
                             - get health
              |
              v
          Docker SDK
              |
              | Docker API
              v
       Docker Socket Proxy
              |
              v
          Docker Engine
```

The CloudOps server communicates with Docker through the socket proxy
rather than directly mounting the Docker socket into the application
container. The Compose deployment binds the MCP server to host loopback
on port `8001`; the application listens on port `8000` inside its
container.

## 🛠️ MCP Tools

### Base tools

  -----------------------------------------------------------------------
  Tool                                Purpose
  ----------------------------------- -----------------------------------
  `docker_list_containers`            List Docker containers and their
                                      states.

  `docker_inspect_container`          Inspect a selected container's
                                      metadata.
  -----------------------------------------------------------------------

### Advanced tools

The advanced monitoring tools are loaded through
`unlock_advanced_monitoring`.

  -------------------------------------------------------------------------------
  Tool                            Input                   Purpose
  ------------------------------- ----------------------- -----------------------
  `docker_get_container_logs`     `container_name`,       Retrieve recent
                                  optional `tail`         container logs.

  `docker_get_container_stats`    `container_name`        Retrieve CPU and memory
                                                          statistics.

  `docker_get_container_health`   `container_name`        Retrieve Docker
                                                          health-check status and
                                                          running state.
  -------------------------------------------------------------------------------

## 🔐 Authentication and Access

The server uses bearer-token authentication with FastMCP's
`StaticTokenVerifier`.

Configure the following environment variables in `.env`:

``` env
MCP_ADMIN_TOKEN=replace_with_admin_token
MCP_VIEWER_TOKEN=replace_with_viewer_token
MCP_HOST=0.0.0.0
MCP_PORT=8000
```

-   **Admin token:** grants `containers:read`, `logs:read`,
    `stats:read`, and `health:read`.
-   **Viewer token:** grants `containers:read`.

The viewer role is intended for basic container visibility, while
advanced monitoring operations require the relevant scopes.

> `StaticTokenVerifier` is suitable for development and controlled
> demonstrations. It should not be treated as a complete production
> identity and access-management system. Keep tokens private and rotate
> any token that has been exposed.

## 🚀 Run Locally

### 1. Clone the repository

``` bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
cd agentic-ai-sprint/day-23-cloudops-mcp
```

### 2. Create and activate a virtual environment

``` bash
python -m venv .venv
```

Windows PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using the variables shown in the authentication
section. Generate strong, unique tokens and do not commit `.env`.

For local execution, set `MCP_HOST=127.0.0.1` and choose an available
`MCP_PORT`.

### 5. Start the MCP server

``` bash
python -m src.server
```

The server exposes the MCP endpoint at:

``` text
http://127.0.0.1:<MCP_PORT>/mcp
```

## 🐳 Docker Compose Deployment

The deployment files are located in `deployment/`.

Build and start the CloudOps stack:

``` bash
docker compose -f deployment/docker-compose.yml up -d --build
```

In the demonstrated setup, the MCP server is published only on host
loopback:

``` text
http://127.0.0.1:8001/mcp
```

The container listens internally on port `8000`. The host port `8001`
was selected because port `8000` was already occupied by another local
service.

Check the deployment:

``` bash
docker compose -f deployment/docker-compose.yml ps
```

View CloudOps server logs:

``` bash
docker compose -f deployment/docker-compose.yml logs -f cloudops-mcp
```

Stop only this Compose project:

``` bash
docker compose -f deployment/docker-compose.yml down
```

> The Compose project includes a Docker socket proxy. Its allowlist must
> be reviewed carefully. A read-only socket mount by itself does not
> make Docker API access read-only, and setting `POST=0` alone does not
> prove that every mutating HTTP method is blocked. Do not expose the
> Docker socket or this monitoring endpoint publicly. Review and harden
> the proxy for any deployment beyond a local demonstration.

## 🖥️ Claude Desktop Integration

Claude Desktop can connect to the Streamable HTTP endpoint using
`mcp-remote`.

Add a `cloudops-mcp` entry inside the existing `mcpServers` object in
`claude_desktop_config.json`. Preserve other MCP server entries and the
rest of the configuration.

Example structure:

``` json
{
  "mcpServers": {
    "cloudops-mcp": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "http://127.0.0.1:8001/mcp",
        "--allow-http",
        "--no-oauth",
        "--header",
        "Authorization:${AUTH_HEADER}"
      ],
      "env": {
        "AUTH_HEADER": "Bearer REPLACE_WITH_ADMIN_TOKEN"
      }
    }
  }
}
```

After editing the configuration, completely quit Claude Desktop and
reopen it so the MCP configuration is reloaded. Confirm that
`cloudops-mcp` appears in the active MCP server list.

Keep the `AUTH_HEADER` value synchronized with `MCP_ADMIN_TOKEN` in
`.env`. Do not paste tokens into source control, screenshots, issue
reports, or public posts.

## 🧪 Verification

The following tools were exercised through Claude Desktop against the
running Docker environment:

  -----------------------------------------------------------------------
  Tool                                Verification
  ----------------------------------- -----------------------------------
  `docker_list_containers`            Returned running and exited
                                      container information.

  `docker_inspect_container`          Retrieved metadata for
                                      `geneguard-backend`.

  `docker_get_container_logs`         Retrieved the latest 20 log lines.

  `docker_get_container_stats`        Retrieved CPU and memory
                                      statistics.

  `docker_get_container_health`       Returned `not_configured` and
                                      `running`.
  -----------------------------------------------------------------------

### Example observations from the test environment

**Container inspection --- `geneguard-backend`**

-   Status: `running`
-   Image: `geneguard-ai-backend`
-   Restart count: `0`
-   Network mode: `geneguard-ai_geneguard-network`

**Resource snapshot**

-   CPU usage: `0.23%`
-   Memory usage: `235.11 MB`
-   Memory limit: `7653.16 MB`
-   Memory usage: `3.07%`

These are point-in-time observations from the test session, not
permanent performance characteristics.

**Health status**

-   Docker health: `not_configured`
-   Container status: `running`

`not_configured` means no Docker `HEALTHCHECK` is configured for that
container. It is not equivalent to `healthy`. A running state only
confirms that the container process is running; it does not establish
application-level health.

**Log observation**

The retrieved logs contained repeated `GET /health` requests returning
`404 Not Found`. This indicates that the requested path was not served
by the application at the time of the test. The log entries alone do not
identify the caller or establish the cause.

## 📁 Project Structure

``` text
day-23-cloudops-mcp/
├── src/
│   ├── server.py
│   └── docker/
│       ├── docker_client.py
│       └── monitoring.py
├── deployment/
│   ├── Dockerfile
│   └── docker-compose.yml
├── benchmarks/
├── requirements.txt
├── .env                  # local secrets; do not commit
├── .dockerignore
├── README.md
└── notes.md
```

The exact contents may evolve as the project is extended.

## ⚠️ Security Notes

-   Never commit `.env` or real bearer tokens.
-   Rotate credentials if they are exposed.
-   Bind the MCP endpoint to loopback for local-only use.
-   Do not expose the Docker socket or Docker API publicly.
-   Review the socket proxy's permitted endpoints and HTTP methods; do
    not assume that `POST=0` alone guarantees read-only access.
-   Treat the monitoring tools as read-only at the application layer,
    and verify that the proxy independently enforces the intended
    restrictions.
-   Use a stronger authentication and authorization design before
    production deployment.

## 🎯 Learning Outcomes

-   Built an MCP server that exposes Docker monitoring operations as
    tools.
-   Integrated the Docker SDK with FastMCP.
-   Implemented bearer-token authentication and scope-based access.
-   Explored dynamic loading of advanced MCP tools.
-   Used a Docker socket proxy to mediate Docker API access.
-   Deployed the MCP service using Docker Compose.
-   Connected a remote Streamable HTTP MCP server to Claude Desktop
    using `mcp-remote`.
-   Validated container metadata, logs, resource usage, and health-check
    state through natural-language tool calls.

## 🔮 Possible Improvements

-   Add time-series collection for CPU and memory metrics.
-   Add alert thresholds and anomaly detection.
-   Add structured log filtering and search.
-   Add application-level health probes where supported.
-   Add audit logging for tool calls and authorization decisions.
-   Strengthen authentication, secret management, and proxy policy for
    production use.
-   Add automated integration tests for each MCP tool and role.

------------------------------------------------------------------------

**Day 23 --- CloudOps MCP \| 30-Day Practical Agentic AI Challenge**
