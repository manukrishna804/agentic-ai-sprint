# Day 23 --- CloudOps MCP: Implementation Notes

## 1. Objective

Build an MCP-based Docker infrastructure monitoring service that allows
an AI assistant to inspect Docker containers and retrieve operational
information through structured tool calls.

The implementation focuses on: - Docker container discovery and
inspection. - Container log retrieval. - CPU and memory statistics. -
Docker health-check metadata. - Token-based authentication and scoped
access. - Dynamic loading of advanced monitoring tools. - Containerized
deployment and Claude Desktop integration.

## 2. Architecture and Request Flow

``` text
Claude Desktop
    |
    | stdio
    v
mcp-remote
    |
    | Streamable HTTP
    v
CloudOps MCP (FastMCP)
    |
    +--> Authentication / scope verification
    |
    +--> Docker monitoring tools
              |
              v
          Docker SDK
              |
              v
       Docker socket proxy
              |
              v
          Docker Engine
```

In the tested deployment: - Host MCP endpoint:
`http://127.0.0.1:8001/mcp` - Container MCP port: `8000` - The host
mapping uses loopback and port `8001` because host port `8000` was
already occupied. - Docker API access is routed through
`tecnativa/docker-socket-proxy`.

## 3. Implemented Tools

### Base tools

  -----------------------------------------------------------------------
  Tool                                Responsibility
  ----------------------------------- -----------------------------------
  `docker_list_containers`            Lists Docker containers and their
                                      states.

  `docker_inspect_container`          Returns metadata for a selected
                                      container.
  -----------------------------------------------------------------------

### Advanced tools

Loaded using `unlock_advanced_monitoring`.

  -------------------------------------------------------------------------------
  Tool                            Parameters              Responsibility
  ------------------------------- ----------------------- -----------------------
  `docker_get_container_logs`     `container_name`,       Retrieves recent logs.
                                  optional `tail`         

  `docker_get_container_stats`    `container_name`        Retrieves CPU and
                                                          memory usage.

  `docker_get_container_health`   `container_name`        Returns Docker
                                                          health-check state and
                                                          container running
                                                          state.
  -------------------------------------------------------------------------------

## 4. Authentication and Authorization

FastMCP `StaticTokenVerifier` is used for bearer-token authentication.

Environment variables: - `MCP_ADMIN_TOKEN` - `MCP_VIEWER_TOKEN`

Configured scopes: - Admin: `containers:read`, `logs:read`,
`stats:read`, `health:read` - Viewer: `containers:read`

The viewer role is restricted to basic container visibility. Advanced
monitoring tools require the relevant scopes.

**Security caveat:** Static token verification is appropriate for a
controlled learning project, not a complete production IAM solution.
Never commit tokens. Rotate exposed tokens. Do not assume the Docker
socket proxy is fully read-only merely because `POST=0` is configured or
the socket mount uses `:ro`.

## 5. Dynamic Tool Loading

The project includes an `unlock_advanced_monitoring` mechanism to load
advanced monitoring tools during the MCP session.

The test flow was: 1. Connect Claude Desktop to CloudOps MCP. 2. Start a
new Claude chat when the tool list did not refresh in the previous
session. 3. Invoke `unlock_advanced_monitoring`. 4. Confirm that the
server reported the advanced tools as loaded. 5. Invoke the advanced
tools against a test container.

Observed behavior: the new chat could discover the advanced tool names
after the unlock. In one session, Claude reported that the tools were
already visible in its loadable tool list before unlocking. This should
be documented as observed client/tool-discovery behavior, not proof that
dynamic registration always hides tools until unlock.

## 6. Deployment Notes

Files: - `deployment/Dockerfile` - `deployment/docker-compose.yml`

Important port detail: - Internal server port: `8000` - Host published
port: `8001` - Endpoint: `http://127.0.0.1:8001/mcp`

The port was changed because host port `8000` was already in use. The
existing unrelated Docker projects were not intentionally changed during
CloudOps deployment or testing.

The Docker socket proxy is configured to allow selected Docker API
capabilities. Its policy needs careful review: `POST=0` alone does not
guarantee that all mutating API methods are blocked. A read-only socket
mount also does not turn the Docker API into a read-only API.

## 7. Claude Desktop Integration and Troubleshooting

The Claude Desktop configuration file used was:

``` text
%APPDATA%\Claude\claude_desktop_config.json
```

The `cloudops-mcp` server was added inside the existing `mcpServers`
object while preserving `personal-productivity` and other top-level
settings.

The entry used: - `command`: `npx` - package: `mcp-remote` - endpoint:
`http://127.0.0.1:8001/mcp` - HTTP transport flags: `--allow-http`,
`--no-oauth` - Authorization header passed through `AUTH_HEADER`

### Troubleshooting sequence

1.  Validated the JSON with PowerShell `ConvertFrom-Json`.
2.  Confirmed both `personal-productivity` and `cloudops-mcp` were
    present in `mcpServers`.
3.  Checked `npx` availability and version.
4.  Ran `mcp-remote` directly with the configured endpoint and
    authorization header.
5.  Confirmed the bridge connected using
    `StreamableHTTPClientTransport`.
6.  Discovered Claude Desktop had remained running after the
    configuration edit.
7.  Completely quit Claude Desktop, confirmed its processes had stopped,
    and reopened it.
8.  `cloudops-mcp` then appeared under the active MCP servers alongside
    `personal-productivity`.

**Key lesson:** After changing `claude_desktop_config.json`, fully quit
and relaunch Claude Desktop so it reloads the MCP configuration. Closing
only the settings window is not sufficient.

## 8. Test Results

### Test 1 --- List containers

**Tool:** `docker_list_containers`

Claude returned five running containers:

  ----------------------------------------------------------------------------------------------
  Container                     Status                  Image
  ----------------------------- ----------------------- ----------------------------------------
  `cloudops-mcp`                running                 `deployment-cloudops-mcp:latest`

  `deployment-docker-proxy-1`   running                 `tecnativa/docker-socket-proxy:latest`

  `geneguard-backend`           running                 `geneguard-ai-backend:latest`

  `geneguard-postgres`          running                 `postgres:16`

  `geneguard-pgadmin`           running                 `dpage/pgadmin4:latest`
  ----------------------------------------------------------------------------------------------

It also reported five exited containers: - `shieldai-frontend` -
`shieldai-backend` - `shieldai-redis` - `documind-backend` -
`distracted_diffie`

These were observations at test time. An exited state is not
automatically an error; it may be expected for a stopped project.

**Result:** Passed.

### Test 2 --- Inspect container

**Tool:** `docker_inspect_container`\
**Target:** `geneguard-backend`

  Field           Returned value
  --------------- ----------------------------------
  Status          `running`
  Image           `geneguard-ai-backend`
  Created         `2026-12-22T01:32:38.381361467Z`
  Restart count   `0`
  Network mode    `geneguard-ai_geneguard-network`

**Result:** Passed.

### Test 3 --- Retrieve logs

**Tool:** `docker_get_container_logs`\
**Target:** `geneguard-backend`\
**Tail:** `20`

The tool returned 20 log lines. The repeated pattern was:

``` text
INFO:     ... - "GET /health HTTP/1.1" 404 Not Found
```

Observations: - The application returned `404 Not Found` for the
`/health` path. - Earlier entries appeared at roughly 30-second
intervals. - There was a gap in the returned sample, followed by later
requests. - The log sample does not identify the caller or establish why
the gap occurred. - The container was not modified.

**Result:** Passed.

### Test 4 --- Resource statistics

**Tool:** `docker_get_container_stats`\
**Target:** `geneguard-backend`

  Metric                      Returned value
  ------------------------- ----------------
  CPU usage                            0.23%
  Memory usage                     235.11 MB
  Memory limit                    7653.16 MB
  Memory usage percentage              3.07%

This is one point-in-time sample. It does not show historical trends,
peaks, or resource behavior over time.

**Result:** Passed.

### Test 5 --- Health status

**Tool:** `docker_get_container_health`\
**Target:** `geneguard-backend`

  Field            Returned value
  ---------------- ---------------------
  Container name   `geneguard-backend`
  Health status    `not_configured`
  Running status   `running`

Interpretation: - `not_configured` means no Docker `HEALTHCHECK` is
configured for this container. - It does not mean `healthy` or
`unhealthy`. - `running` indicates the container is running, not
necessarily that the application is functioning correctly. - The
`/health` 404 entries are application request logs and do not establish
that Docker's health-check mechanism generated those requests.

**Result:** Passed.

## 9. Overall Verification

  Area                               Status
  ---------------------------------- ----------------------------
  FastMCP server                     Verified
  Docker SDK integration             Verified
  Docker socket proxy connectivity   Verified
  Streamable HTTP endpoint           Verified
  Bearer-token authentication        Verified in the test setup
  Claude Desktop integration         Verified
  Container listing                  Passed
  Container inspection               Passed
  Log retrieval                      Passed
  CPU and memory statistics          Passed
  Health metadata retrieval          Passed

All five monitoring tools were successfully exercised through Claude
Desktop.

## 10. Benchmark Notes

Earlier local benchmark runs were recorded before the Docker Compose
integration.

### Baseline run

-   Calls: 100
-   Successes: 100
-   Failures: 0
-   Average latency: 785.08 ms
-   Minimum latency: 631.72 ms
-   Maximum latency: 1503.63 ms
-   P50: 778.53 ms
-   P95: 912.47 ms
-   Total time: 78.99 seconds

### Cached Docker client run

-   Calls: 100
-   Successes: 100
-   Failures: 0
-   Average latency: 694.97 ms
-   Minimum latency: 491.46 ms
-   Maximum latency: 948.32 ms
-   P50: 692.79 ms
-   P95: 835.23 ms
-   Total time: 69.86 seconds

### Observed difference

  Metric                Baseline   Cached client
  ----------------- ------------ ---------------
  Average latency      785.08 ms       694.97 ms
  P50                  778.53 ms       692.79 ms
  P95                  912.47 ms       835.23 ms
  Maximum             1503.63 ms       948.32 ms
  Total time             78.99 s         69.86 s

The cached run showed lower latency in this experiment. The difference
is an observation from two runs, not a controlled performance guarantee.
Repeat tests under consistent conditions before drawing a strong
conclusion.

## 11. Lessons Learned

-   MCP tools provide a consistent interface for exposing infrastructure
    operations to AI assistants.
-   Streamable HTTP allows a remote MCP server to connect through a
    local stdio bridge.
-   Authentication and scopes should be enforced by the server, not just
    described in prompts.
-   Dynamic tool loading and client-side tool discovery can behave
    differently across sessions.
-   A container's running state and its Docker health state are
    different signals.
-   Logs and resource snapshots provide complementary operational
    context.
-   Docker socket access is highly privileged and requires careful
    isolation and API allowlisting.
-   Desktop applications may need a complete restart to reload local MCP
    configuration changes.

## 12. Future Improvements

-   Collect resource metrics over time and display trends.
-   Add alert thresholds for CPU and memory.
-   Add structured log filtering by level, keyword, and time range.
-   Add application-level health checks using valid application routes.
-   Add integration tests for admin and viewer permissions.
-   Add audit trails for tool calls.
-   Improve production-grade authentication and secret rotation.
-   Review and tighten Docker socket proxy method and endpoint
    restrictions.
-   Add clear error handling for unavailable containers and denied
    Docker API operations.

------------------------------------------------------------------------

**Day 23 --- CloudOps MCP \| Agentic AI Sprint**
