
import os
import sys

from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")

DAY17_PATH = (
    r"C:\Users\manukrishna\OneDrive\Desktop"
    r"\Agentic-AI sprint\agentic-ai-sprint"
    r"\day-17-custom-mcp-server"
)


class MCPToolExecutor:

    def __init__(self):

        self.servers = {
            "productivity": StdioServerParameters(
                command=sys.executable,
                args=["-m", "src.server"],
                cwd=DAY17_PATH
            ),

            "github": StdioServerParameters(
                command="docker",
                args=[
                    "run", "-i", "--rm",
                    "-e", "GITHUB_PERSONAL_ACCESS_TOKEN",
                    "ghcr.io/github/github-mcp-server"
                ],
                env={
                    **os.environ,
                    "GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN
                }
            )
        }

        self.tool_registry = {}

    async def discover_tools(self):

        self.tool_registry.clear()

        for server_name, server_params in self.servers.items():

            async with stdio_client(server_params) as (read, write):

                async with ClientSession(read, write) as session:

                    await session.initialize()

                    response = await session.list_tools()

                    for tool in response.tools:

                        self.tool_registry[tool.name] = {
                            "server": server_name,
                            "description": tool.description,
                            "input_schema": tool.input_schema
                        }

        print(
            f"Discovered {len(self.tool_registry)} MCP tools."
        )

    async def execute_tool(self, tool_name, arguments):

        if tool_name not in self.tool_registry:

            raise ValueError(
                f"Tool '{tool_name}' not found."
            )

        server_name = self.tool_registry[tool_name]["server"]

        server_params = self.servers[server_name]

        print(f"\nExecuting: {tool_name}")
        print(f"Using server: {server_name}")

        async with stdio_client(server_params) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                result = await session.call_tool(
                    tool_name,
                    arguments=arguments
                )

                return result
