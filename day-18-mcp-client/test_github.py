import asyncio
from src.client.tool_executor import MCPToolExecutor


async def main():

    executor = MCPToolExecutor()

    try:

        await executor.discover_tools()

        print("\nGET_FILE_CONTENTS SCHEMA:")
        print(
            executor.tool_registry["get_file_contents"]["input_schema"]
        )

        print("\nRetrieving Day 17 README...")

        result = await executor.execute_tool(
            "get_file_contents",
            {
                "owner": "manukrishna804",
                "repo": "agentic-ai-sprint",
                "path": "day-17-custom-mcp-server/README.md"
            }
        )

        print("\n========== COMPLETE MCP RESPONSE ==========")

        print("\nResult object:")
        print(repr(result))

        print("\nStructured content:")
        print(getattr(result, "structuredContent", None))

        print("\nContent items:")

        for index, item in enumerate(result.content):

            print(f"\nItem {index}")
            print("Type:", type(item))
            print("Value:", repr(item))

            if hasattr(item, "text"):
                print("TEXT:", item.text)

            if hasattr(item, "resource"):
                print("RESOURCE:", repr(item.resource))

        print("\n========== END ==========")

    except Exception as error:

        print("ERROR:", error)


if __name__ == "__main__":
    asyncio.run(main())