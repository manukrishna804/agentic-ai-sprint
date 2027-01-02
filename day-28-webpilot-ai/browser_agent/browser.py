
import os
import logging

from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError


# Configure browser logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("WebPilot-Browser")


async def execute_browser_task(url: str, plan: dict):

    browser = None

    results = {
        "url": url,
        "final_url": url,
        "title": "",
        "content": "",
        "screenshot": None,
        "logs": [],
        "errors": []
    }

    def log_action(message):

        print(f"[Browser] {message}")

        results["logs"].append(message)

        logger.info(message)

    try:

        async with async_playwright() as p:

            # Step 1: Launch browser
            log_action("Launching Chromium browser...")

            browser = await p.chromium.launch(
                headless=True
            )

            page = await browser.new_page()

            page.set_default_timeout(15000)

            # Step 2: Navigate
            log_action(f"Navigating to {url}")

            try:

                await page.goto(
                    url,
                    wait_until="domcontentloaded",
                    timeout=30000
                )

                results["final_url"] = page.url
                results["title"] = await page.title()

                log_action("Navigation completed successfully")

            except PlaywrightTimeoutError:

                log_action(
                    "Navigation timeout. Checking page availability..."
                )

                if not page.url:
                    raise RuntimeError(
                        "Website navigation failed."
                    )

                results["final_url"] = page.url
                results["title"] = await page.title()

            # Step 3: Execute planned actions
            for action in plan.get("actions", []):

                # NAVIGATE
                if action == "navigate":

                    log_action("Navigation action completed")

                # SEARCH
                elif action == "search":

                    keyword = plan.get("keyword", "").strip()

                    if not keyword:

                        log_action(
                            "Search skipped: no keyword provided"
                        )

                        continue

                    log_action(f"Searching for: {keyword}")

                    try:

                        search_box = page.locator(
                            "input[type='search'], "
                            "input[name='q'], "
                            "input[placeholder*='Search' i]"
                        ).first

                        if await search_box.count() > 0:

                            await search_box.fill(keyword)

                            await search_box.press("Enter")

                            await page.wait_for_load_state(
                                "domcontentloaded",
                                timeout=15000
                            )

                            results["final_url"] = page.url

                            log_action("Search completed")

                        else:

                            log_action(
                                "Search field not found on website"
                            )

                            results["errors"].append(
                                "Search field not found"
                            )

                    except PlaywrightTimeoutError:

                        log_action("Search operation timed out")

                        results["errors"].append(
                            "Search operation timed out"
                        )

                # EXTRACT
                elif action == "extract":

                    log_action("Extracting webpage information...")

                    try:

                        # Specialized extraction for Books to Scrape
                        if "books.toscrape.com" in page.url:

                            books = await page.locator(
                                "article.product_pod"
                            ).evaluate_all("""
                                elements => elements.map(book => {

                                    const titleLink =
                                        book.querySelector("h3 a");

                                    const price =
                                        book.querySelector(".price_color");

                                    const availability =
                                        book.querySelector(".availability");

                                    return {
                                        title:
                                            titleLink?.getAttribute("title")
                                            || titleLink?.textContent.trim()
                                            || "",

                                        price:
                                            price?.textContent.trim() || "",

                                        availability:
                                            availability?.textContent.trim()
                                            || "",

                                        url:
                                            titleLink?.href || ""
                                    };

                                })
                            """)

                            import json

                            results["content"] = json.dumps(
                                books,
                                ensure_ascii=False
                            )

                            log_action(
                                f"Extracted {len(books)} books"
                            )

                        else:

                            # Generic extraction for other websites
                            body = page.locator("body")

                            results["content"] = (
                                await body.inner_text()
                            )[:15000]

                            log_action(
                                "Generic webpage content extracted"
                            )

                    except Exception as extraction_error:

                        error_message = (
                            f"Extraction failed: {str(extraction_error)}"
                        )

                        results["errors"].append(error_message)

                        log_action(error_message)

                # SCREENSHOT
                elif action == "screenshot":

                    log_action("Capturing webpage screenshot...")

                    try:

                        os.makedirs(
                            "outputs/screenshots",
                            exist_ok=True
                        )

                        screenshot_path = (
                            "outputs/screenshots/result.png"
                        )

                        await page.screenshot(
                            path=screenshot_path,
                            full_page=True
                        )

                        results["screenshot"] = screenshot_path

                        log_action("Screenshot captured successfully")

                    except Exception as screenshot_error:

                        error_message = (
                            f"Screenshot failed: {str(screenshot_error)}"
                        )

                        results["errors"].append(error_message)

                        log_action(error_message)

            return results

    except Exception as e:

        error_message = f"Browser execution failed: {str(e)}"

        results["errors"].append(error_message)

        log_action(error_message)

        raise

    finally:

        if browser:

            await browser.close()

            log_action("Browser closed")
