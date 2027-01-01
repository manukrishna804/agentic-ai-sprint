import asyncio
from playwright.async_api import async_playwright


async def execute_browser_task(url: str, plan: dict):

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=True
        )

        page = await browser.new_page()

        try:
            print("\n[Browser] Navigating to website...")

            await page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=30000
            )

            results = {
                "url": url,
                "title": await page.title(),
                "content": "",
                "screenshot": None
            }

            for action in plan["actions"]:

                if action == "navigate":
                    print("[Action] Navigation completed")

                elif action == "search":

                    print("[Action] Searching:", plan["keyword"])

                    # Try to identify a search field
                    search_box = page.locator(
                        "input[type='search'], "
                        "input[name='q'], "
                        "input[placeholder*='Search' i]"
                    ).first

                    if await search_box.count() > 0:

                        await search_box.fill(plan["keyword"])
                        await search_box.press("Enter")

                        await page.wait_for_load_state(
                            "domcontentloaded"
                        )

                        print("[Action] Search completed")

                    else:
                        print("[Action] Search field not found")

                elif action == "extract":

                    print("[Action] Extracting page content")

                    results["content"] = (
                        await page.locator("body").inner_text()
                    )[:5000]

                elif action == "screenshot":

                    await page.screenshot(
                        path="outputs/screenshots/result.png",
                        full_page=True
                    )

                    results["screenshot"] = (
                        "outputs/screenshots/result.png"
                    )

                    print("[Action] Screenshot captured")

            return results

        finally:
            await browser.close()