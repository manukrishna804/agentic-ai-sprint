import os

from dotenv import load_dotenv
from fastmcp import FastMCP
from fastmcp.server.context import Context
from fastmcp.server.auth import require_scopes
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier

from src.docker.monitoring import (
    list_containers,
    inspect_container,
    get_container_logs,
    get_container_stats,
    get_container_health
)


# Load environment variables
load_dotenv()

admin_token = os.getenv("MCP_ADMIN_TOKEN")
viewer_token = os.getenv("MCP_VIEWER_TOKEN")

if not admin_token or not viewer_token:
    raise RuntimeError("MCP authentication tokens are missing")


# Authentication configuration
auth = StaticTokenVerifier(
    tokens={
        admin_token: {
            "client_id": "cloudops-admin",
            "scopes": [
                "containers:read",
                "logs:read",
                "stats:read",
                "health:read"
            ]
        },
        viewer_token: {
            "client_id": "cloudops-viewer",
            "scopes": [
                "containers:read"
            ]
        }
    }
)


# Initialize MCP server
mcp = FastMCP(
    name="CloudOps MCP",
    instructions="""
    CloudOps MCP provides authenticated Docker monitoring.

    Basic tools are available immediately.
    Advanced monitoring tools can be loaded on demand.
    """
    ,
    auth=auth
)


# --------------------------------
# BASIC TOOLS
# --------------------------------

@mcp.tool(auth=require_scopes("containers:read"))
def docker_list_containers():
    """List all Docker containers."""
    return list_containers()


@mcp.tool(auth=require_scopes("containers:read"))
def docker_inspect_container(container_name: str):
    """Inspect a Docker container."""
    return inspect_container(container_name)


# --------------------------------
# DYNAMIC TOOL LOADING
# --------------------------------

@mcp.tool(auth=require_scopes("containers:read"))
async def unlock_advanced_monitoring(ctx: Context):
    """
    Dynamically load advanced Docker monitoring tools
    for the current MCP session.
    """

    await ctx.enable_components(
        tags={"advanced-monitoring"}
    )

    return {
        "status": "success",
        "message": "Advanced monitoring tools loaded.",
        "available_tools": [
            "docker_get_container_logs",
            "docker_get_container_stats",
            "docker_get_container_health"
        ]
    }


# --------------------------------
# ADVANCED TOOLS
# --------------------------------

@mcp.tool(
    tags={"advanced-monitoring"},
    auth=require_scopes("logs:read")
)
def docker_get_container_logs(
    container_name: str,
    tail: int = 50
):
    """Retrieve recent Docker container logs."""
    return get_container_logs(container_name, tail)


@mcp.tool(
    tags={"advanced-monitoring"},
    auth=require_scopes("stats:read")
)
def docker_get_container_stats(container_name: str):
    """Retrieve CPU and memory statistics."""
    return get_container_stats(container_name)


@mcp.tool(
    tags={"advanced-monitoring"},
    auth=require_scopes("health:read")
)
def docker_get_container_health(container_name: str):
    """Check Docker container health."""
    return get_container_health(container_name)


# Hide advanced tools initially
mcp.disable(
    tags={"advanced-monitoring"}
)


if __name__ == "__main__":

    host = os.getenv("MCP_HOST", "127.0.0.1")
    port = int(os.getenv("MCP_PORT", "8000"))

    print("Starting CloudOps MCP Server...")
    print(f"Host: {host}")
    print(f"Port: {port}")

    mcp.run(
        transport="http",
        host=host,
        port=port
    )