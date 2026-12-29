
import asyncio

from app.fetcher import fetch_page
from app.extractor import extract_emails, extract_links


async def main():

    urls = [
        "https://www.postman.com/",
        "https://www.postman.com/company/contact-us/",
        "https://www.postman.com/company/about-postman/"
    ]

    for url in urls:

        print(f"\n{'=' * 60}")
        print("Testing:", url)

        result = await fetch_page(url)

        if result["error"]:
            print("Fetch failed:", result["error"])
            continue

        emails = extract_emails(result["html"])

        print("\nEmails found:", emails)

        links = extract_links(result["html"], result["url"])

        print("Useful links found:", len(links))


if __name__ == "__main__":
    asyncio.run(main())
