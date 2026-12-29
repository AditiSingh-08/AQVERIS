
from bs4 import BeautifulSoup
from markdownify import markdownify as md


def clean_html(html: str) -> str:
    """
    Remove unnecessary HTML elements and convert
    the remaining webpage into clean Markdown.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Remove elements 
    unwanted_tags = [
        "script",
        "style",
        "noscript",
        "svg",
        "iframe",
        "nav",
        "footer",
        "header"
    ]

    for tag in soup.find_all(unwanted_tags):
        tag.decompose()

    
    clean_text = md(
        str(soup),
        heading_style="ATX"
    )

    
    lines = [line.strip() for line in clean_text.splitlines()]

    cleaned_lines = [
        line for line in lines if line
    ]

    return "\n".join(cleaned_lines)
