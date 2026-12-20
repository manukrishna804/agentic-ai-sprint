import asyncio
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


async def main():

    if not GITHUB_TOKEN:
        raise ValueError("GitHub token not found in .env")

    servers = {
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

    tool_registry = {}

    for server_name, server_params in servers.items():

        print(f"\nConnecting to {server_name}...")

        async with stdio_client(server_params) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                response = await session.list_tools()

                for tool in response.tools:

                    tool_registry[tool.name] = {
                        "server": server_name,
                        "description": tool.description,
                        "input_schema": tool.input_schema
                    }

    print("\n========== UNIFIED TOOL REGISTRY ==========")

    print("Total tools:", len(tool_registry))

    for tool_name, details in tool_registry.items():

        print(f"\nTool: {tool_name}")
        print(f"Server: {details['server']}")
        print(f"Description: {details['description']}")


if __name__ == "__main__":
    asyncio.run(main())