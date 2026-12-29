
import asyncio

from app.fetcher import fetch_page


async def main():
    result = await fetch_page("https://www.postman.com/")

    print("URL:", result["url"])
    print("Status:", result["status"])
    print("HTML length:", len(result["html"]))
    print("Error:", result["error"])


if __name__ == "__main__":
    asyncio.run(main())
