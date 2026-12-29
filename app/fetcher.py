
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError


async def fetch_page(url: str) -> dict:
    """
    Fetch a webpage using Playwright.

    Returns:
        A dictionary containing URL, status, HTML and error information.
    """

    async with async_playwright() as playwright:

        browser = await playwright.chromium.launch(headless=True)

        try:
            page = await browser.new_page()

            response = await page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=30000
            )

            
            if response is None:
                return {
                    "url": url,
                    "status": None,
                    "html": "",
                    "error": "network"
                }

            status_code = response.status

            
            if status_code == 404:
                return {
                    "url": page.url,
                    "status": status_code,
                    "html": "",
                    "error": "not_found"
                }

            
            if status_code in (403, 429):
                return {
                    "url": page.url,
                    "status": status_code,
                    "html": "",
                    "error": "blocked"
                }

            
            if status_code >= 500:
                return {
                    "url": page.url,
                    "status": status_code,
                    "html": "",
                    "error": "network"
                }

            
            html = await page.content()

            
            if not html.strip() or not await page.locator("body").inner_text():
                return {
                    "url": page.url,
                    "status": status_code,
                    "html": "",
                    "error": "empty"
                }

            
            return {
                "url": page.url,
                "status": status_code,
                "html": html,
                "error": None
            }

        except PlaywrightTimeoutError:
            return {
                "url": url,
                "status": None,
                "html": "",
                "error": "timeout"
            }

        except Exception as error:
            return {
                "url": url,
                "status": None,
                "html": "",
                "error": f"network: {str(error)}"
            }

        finally:
            await browser.close()
