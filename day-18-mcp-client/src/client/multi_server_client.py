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


async def connect_server(name, server_params):

    print(f"\nConnecting to {name}...")

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print(f"\n{name} connected successfully!")
            print(f"Available tools: {len(tools.tools)}")

            for tool in tools.tools:
                print(f"  - {tool.name}")


async def main():

    if not GITHUB_TOKEN:
        raise ValueError("GitHub token not found in .env")

    # Day 17 Productivity MCP Server
    productivity_server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.server"],
        cwd=DAY17_PATH
    )

    # GitHub MCP Server
    github_server = StdioServerParameters(
        command="docker",
        args=[
            "run",
            "-i",
            "--rm",
            "-e",
            "GITHUB_PERSONAL_ACCESS_TOKEN",
            "ghcr.io/github/github-mcp-server"
        ],
        env={
            **os.environ,
            "GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN
        }
    )

    # Connect to both servers
    await connect_server("Productivity MCP Server", productivity_server)

    await connect_server("GitHub MCP Server", github_server)


if __name__ == "__main__":
    asyncio.run(main())