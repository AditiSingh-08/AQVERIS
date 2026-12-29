
import re
from urllib.parse import urljoin, urlparse



def extract_emails(html: str) -> list[str]:
    """Extract unique, valid email addresses from HTML."""

    import re
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(" ", strip=True)

    email_pattern = (
        r"\b[A-Za-z0-9._%+-]+@"
        r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )

    emails = re.findall(email_pattern, text)

    return sorted(set(email.lower() for email in emails))


def extract_links(html: str, base_url: str) -> list[dict]:
    """Extract useful links from a webpage."""

    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")

    base_domain = urlparse(base_url).netloc.replace("www.", "")

    useful_keywords = [
        "about",
        "company",
        "team",
        "leadership",
        "contact",
        "pricing"
    ]

    links = []

    for anchor in soup.find_all("a", href=True):

        href = anchor["href"].strip()
        text = anchor.get_text(" ", strip=True)

        if not href or href.startswith(("mailto:", "tel:", "javascript:")):
            continue

        absolute_url = urljoin(base_url, href)
        parsed_url = urlparse(absolute_url)

        link_domain = parsed_url.netloc.replace("www.", "")

        
        if link_domain != base_domain:
            continue

        combined_text = f"{text} {parsed_url.path}".lower()

        
        if any(keyword in combined_text for keyword in useful_keywords):

            links.append({
                "text": text,
                "url": absolute_url
            })

    
    unique_links = {}
    for link in links:
        unique_links[link["url"]] = link

    return list(unique_links.values())
