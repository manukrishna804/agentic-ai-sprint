import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import sys
async def main():

    # Configure MCP server
    server_params = StdioServerParameters(
    command=sys.executable,
    args=[
        "-m",
        "src.server"
    ],
    cwd=r"C:\Users\manukrishna\OneDrive\Desktop\Agentic-AI sprint\agentic-ai-sprint\day-17-custom-mcp-server"
)

    # Establish connection
    async with stdio_client(server_params) as (read, write):

        # Create MCP session
        async with ClientSession(read, write) as session:

            # Initialize connection
            await session.initialize()

            print("\nConnected to MCP Server!")

            # Discover available tools
            tools = await session.list_tools()

            print("\nAvailable Tools:")

            for tool in tools.tools:
                print(f"\nTool Name: {tool.name}")
                print(f"Description: {tool.description}")


if __name__ == "__main__":
    asyncio.run(main())