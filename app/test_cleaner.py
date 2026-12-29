import asyncio

from app.fetcher import fetch_page
from app.cleaner import clean_html


async def main():
    result = await fetch_page("https://www.postman.com/")

    if result["error"]:
        print("Fetch failed:", result["error"])
        return

    cleaned_text = clean_html(result["html"])

    print("Original HTML length:", len(result["html"]))
    print("Cleaned text length:", len(cleaned_text))

    print("\n--- CLEANED CONTENT PREVIEW ---\n")
    print(cleaned_text[:3000])


if __name__ == "__main__":
    asyncio.run(main())