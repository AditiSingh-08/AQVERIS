
import asyncio

from app.fetcher import fetch_page
from app.discovery import discover_pages


async def main():

    result = await fetch_page("https://www.postman.com/")

    if result["error"]:
        print("Fetch failed:", result["error"])
        return

    pages = discover_pages(
        result["html"],
        result["url"]
    )

    print("\n--- DISCOVERED COMPANY PAGES ---")

    for page in pages:
        print(
            f"\nPage: {page['text']}"
            f"\nURL: {page['url']}"
            f"\nRelevance Score: {page['score']}"
        )


if __name__ == "__main__":
    asyncio.run(main())
