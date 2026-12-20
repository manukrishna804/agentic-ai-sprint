import asyncio
import os
import json

from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# Load environment variables
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")

if not GITHUB_TOKEN:
    raise ValueError("GitHub token not found. Check your .env file.")


async def main():

    # Configure GitHub MCP Server
    server_params = StdioServerParameters(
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

    # Connect to MCP Server
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\nConnected to GitHub MCP!")

            # ---------------------------------
            # 1. Get authenticated GitHub user
            # ---------------------------------

            print("\n--- GitHub User Details ---")

            result = await session.call_tool(
                "get_me",
                arguments={}
            )

            if result.content and hasattr(result.content[0], "text"):
                user_data = result.content[0].text

                try:
                    user_data = json.loads(user_data)
                except json.JSONDecodeError:
                    pass

                print(user_data)
            else:
                print(result.structured_content)

            # ---------------------------------
            # 2. Search GitHub repository
            # ---------------------------------

            print("\n--- Searching Repository ---")

            result = await session.call_tool(
                "search_repositories",
                arguments={
                    "query": "agentic-ai-sprint user:manukrishna804"
                }
            )

            if result.content and hasattr(result.content[0], "text"):

                response_text = result.content[0].text

                try:
                    repo_data = json.loads(response_text)

                    print(
                        "\nTotal repositories found:",
                        repo_data["total_count"]
                    )

                    for repo in repo_data["items"]:

                        print("\nRepository:", repo["full_name"])
                        print("Description:", repo["description"])
                        print("Language:", repo["language"])
                        print("Stars:", repo["stargazers_count"])
                        print("Forks:", repo["forks_count"])
                        print("URL:", repo["html_url"])

                except (json.JSONDecodeError, KeyError) as error:
                    print("Could not parse repository response:", error)
                    print(response_text)

            else:
                print("No repository response received.")

            # ---------------------------------
            # 3. Read repository README
            # ---------------------------------

            print("\n--- Reading README ---")

            result = await session.call_tool(
                "get_file_contents",
                arguments={
                    "owner": "manukrishna804",
                    "repo": "agentic-ai-sprint",
                    "path": "README.md"
                }
            )

            for item in result.content:

                if hasattr(item, "resource"):
                    print(item.resource.text)

                elif hasattr(item, "text"):
                    print(item.text)


if __name__ == "__main__":
    asyncio.run(main())