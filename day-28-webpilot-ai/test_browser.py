import asyncio
from browser_agent.browser import run_browser


async def main():

    result = await run_browser(
        "https://example.com"
    )

    print("\n========== RESULTS ==========")

    print("URL:", result["url"])
    print("Title:", result["title"])
    print("Content:", result["content"][:300])


if __name__ == "__main__":
    asyncio.run(main())