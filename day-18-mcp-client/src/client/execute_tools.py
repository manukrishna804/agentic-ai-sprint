import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.server"],
        cwd=r"C:\Users\manukrishna\OneDrive\Desktop\Agentic-AI sprint\agentic-ai-sprint\day-17-custom-mcp-server"
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\nConnected to MCP Server!")

            # Discover available tools
            tools = await session.list_tools()

            print("\nAvailable Tools:")

            for tool in tools.tools:
                print(f"- {tool.name}")

            # Execute greet_user
            print("\n--- Executing greet_user ---")

            result = await session.call_tool(
                "greet_user",
                arguments={
                    "name": "Manu"
                }
            )

            print(result)

            # Execute get_all_tasks
            print("\n--- Executing get_all_tasks ---")

            result = await session.call_tool(
                "get_all_tasks",
                arguments={}
            )

            print(result)

            # Execute get_productivity_stats
            print("\n--- Executing get_productivity_stats ---")

            result = await session.call_tool(
                "get_productivity_stats",
                arguments={}
            )

            print(result)


if __name__ == "__main__":
    asyncio.run(main())