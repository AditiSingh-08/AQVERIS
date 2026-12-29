
from urllib.parse import urlparse

from app.extractor import extract_links


# Pages that are useful for company research
PAGE_KEYWORDS = {
    "about": 10,
    "company": 8,
    "leadership": 10,
    "team": 10,
    "contact": 9,
    "pricing": 5,
}


def score_link(link: dict) -> int:
    """
    Give a relevance score to a link
    based on its text and URL path.
    """

    combined_text = (
        link["text"] + " " + urlparse(link["url"]).path
    ).lower()

    score = 0

    for keyword, points in PAGE_KEYWORDS.items():
        if keyword in combined_text:
            score += points

    return score


def discover_pages(html: str, base_url: str, limit: int = 6) -> list[dict]:
    """
    Find and rank useful company pages.
    Return at most six unique pages.
    """

    links = extract_links(html, base_url)

    # Remove the homepage itself
    homepage = base_url.rstrip("/")

    candidates = []

    for link in links:

        if link["url"].rstrip("/") == homepage:
            continue

        relevance = score_link(link)

        if relevance > 0:
            candidates.append({
                "text": link["text"],
                "url": link["url"],
                "score": relevance
            })

    # Highest relevance first
    candidates.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Remove duplicate URLs
    unique_pages = {}

    for page in candidates:
        unique_pages[page["url"]] = page

    return list(unique_pages.values())[:limit]
