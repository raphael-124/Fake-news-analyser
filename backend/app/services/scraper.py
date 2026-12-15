import requests
from bs4 import BeautifulSoup
from fastapi import HTTPException
from urllib.parse import urljoin, urlparse
import ipaddress
import socket

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}
MAX_REDIRECTS = 5


def _validate_public_url(url: str) -> None:
    """Reject non-HTTP(S) URLs and hosts that resolve to private addresses (SSRF protection)."""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise HTTPException(status_code=400, detail="Only http(s) URLs are supported.")

    try:
        addresses = {info[4][0] for info in socket.getaddrinfo(parsed.hostname, None)}
    except socket.gaierror:
        raise HTTPException(status_code=400, detail="Could not resolve the URL's hostname.")

    for address in addresses:
        ip = ipaddress.ip_address(address)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            raise HTTPException(
                status_code=400,
                detail="This URL points to a private or reserved address and cannot be analyzed.",
            )


def _fetch(url: str) -> requests.Response:
    """GET a URL, validating every redirect hop against private addresses."""
    for _ in range(MAX_REDIRECTS + 1):
        _validate_public_url(url)
        response = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=False)
        if response.is_redirect and "Location" in response.headers:
            url = urljoin(url, response.headers["Location"])
            continue
        return response
    raise HTTPException(status_code=400, detail="Too many redirects.")


def scrape_url(url: str) -> str:
    """Extract article text from a given URL."""
    try:
        response = _fetch(url)
        response.raise_for_status()

        # Check content type to avoid trying to parse images/pdfs
        content_type = response.headers.get('Content-Type', '').lower()
        if 'text/html' not in content_type:
            raise HTTPException(status_code=400, detail=f"Unsupported content type: {content_type}. Only HTML pages can be analyzed.")

        soup = BeautifulSoup(response.content, "html.parser")

        # Remove script and style elements
        for script_or_style in soup(["script", "style"]):
            script_or_style.decompose()

        # Try to find the main article content (common tags)
        paragraphs = soup.find_all("p")
        article_text = " ".join([p.get_text() for p in paragraphs])

        # Clean up whitespace
        article_text = " ".join(article_text.split())

        if len(article_text) < 100:
             # Try a broader search if paragraphs are empty
             article_text = soup.get_text(separator=" ")
             article_text = " ".join(article_text.split())

        if len(article_text) < 50:
             raise HTTPException(status_code=400, detail="Could not extract sufficient text from the URL. The page might be protected or too short.")

        return article_text

    except requests.Timeout:
        raise HTTPException(status_code=408, detail="Request to URL timed out.")
    except requests.RequestException as e:
        raise HTTPException(status_code=400, detail=f"Failed to fetch URL: {str(e)}")
    except Exception as e:
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=f"Error during URL processing: {str(e)}")
