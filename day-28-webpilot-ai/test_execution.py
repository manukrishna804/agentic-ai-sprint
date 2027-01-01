import asyncio

from browser_agent.planner import create_task_plan
from browser_agent.browser import execute_browser_task


async def main():

    url = "https://www.python.org"

    instruction = """
    Open the website and search for Python.
    Extract the page title and available page content.
    """

    print("\n[AI] Creating execution plan...")

    plan = create_task_plan(instruction)

    print("\n[AI] Generated Plan:")
    print(plan)

    print("\n[Agent] Starting browser execution...")

    result = await execute_browser_task(
        url,
        plan
    )

    print("\n========== FINAL RESULT ==========")

    print("Website:", result["url"])
    print("Title:", result["title"])

    print("\nContent Preview:")
    print(result["content"][:500])


if __name__ == "__main__":
    asyncio.run(main())