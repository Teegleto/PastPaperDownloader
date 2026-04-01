import os
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# Browser-like headers to avoid 403 blocks
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-GB,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
}


class BaseScraper:
    """Base class for exam board scrapers."""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def fetch_page(self, url, max_retries=3):
        """Fetch a page with retry logic. Returns BeautifulSoup object."""
        for attempt in range(max_retries):
            try:
                resp = self.session.get(url, timeout=30)
                resp.raise_for_status()
                return BeautifulSoup(resp.text, "lxml")
            except requests.RequestException:
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                else:
                    raise

    def download_paper(self, url, dest_path):
        """Download a PDF file to the given path."""
        try:
            resp = self.session.get(url, timeout=60, stream=True)
            resp.raise_for_status()
            with open(dest_path, "wb") as f:
                for chunk in resp.iter_content(chunk_size=8192):
                    f.write(chunk)
            return True
        except requests.RequestException:
            # Clean up partial download
            if os.path.exists(dest_path):
                os.remove(dest_path)
            return False

    def categorise_link(self, url, text=""):
        """Determine if a link is a question paper or mark scheme.
        Returns 'qp', 'ms', or None if unknown.
        """
        url_lower = url.lower()
        text_lower = text.lower()

        # Check for mark scheme indicators
        ms_indicators = ["-ms-", "_ms_", "/ms-", "mark-scheme", "mark scheme",
                         "markscheme", "-ms.", "_ms."]
        for indicator in ms_indicators:
            if indicator in url_lower or indicator in text_lower:
                return "ms"

        # Check for question paper indicators
        qp_indicators = ["-qp-", "_qp_", "/qp-", "question-paper", "question paper",
                         "questionpaper", "-qp.", "_qp."]
        for indicator in qp_indicators:
            if indicator in url_lower or indicator in text_lower:
                return "qp"

        return None

    def make_filename(self, url, text=""):
        """Create a clean filename from the URL or link text."""
        # Use the filename from the URL path
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)
        if filename and filename.lower().endswith(".pdf"):
            return filename
        # Fallback: sanitise the link text
        if text:
            safe = "".join(c if c.isalnum() or c in " -_()" else "_" for c in text)
            return safe.strip() + ".pdf"
        return "paper.pdf"

    def find_papers(self, subject_config):
        """Find all papers for a given subject. Returns list of dicts:
        [{"name": str, "url": str, "type": "qp"|"ms"}, ...]

        Subclasses must implement this.
        """
        raise NotImplementedError
