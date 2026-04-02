import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from scrapers.base import BaseScraper

# AQA filestore URL pattern:
# https://filestore.aqa.org.uk/sample-papers-and-mark-schemes/{year}/{month_lower}/AQA-{code}-{type}-{MONTH_UPPER}{YY}.PDF
FILESTORE_BASE = "https://filestore.aqa.org.uk/sample-papers-and-mark-schemes"

# GCSE exams are primarily in June. November resits exist but are less common.
SESSIONS = [
    ("june", "JUN"),
    ("november", "NOV"),
]

# New spec GCSEs: first exams June 2018, most recent June 2025
YEARS = list(range(2018, 2026))


class AQAScraper(BaseScraper):
    """Scraper for AQA past papers using filestore URL brute-force.

    AQA hosts PDFs at predictable URLs on filestore.aqa.org.uk.
    We generate all possible URLs from known paper codes and check
    which ones exist, using parallel HEAD requests for speed.
    """

    def find_papers(self, subject_config):
        paper_codes = subject_config.get("paper_codes", [])
        if not paper_codes:
            return self._scrape_page(subject_config)

        # Build all candidate URLs
        candidates = []
        for year in YEARS:
            yy = str(year)[2:]
            for month_lower, month_upper in SESSIONS:
                for code in paper_codes:
                    for doc_type, doc_label in [("QP", "qp"), ("MS", "ms")]:
                        filename = f"AQA-{code}-{doc_type}-{month_upper}{yy}.PDF"
                        url = f"{FILESTORE_BASE}/{year}/{month_lower}/{filename}"
                        candidates.append((filename, url, doc_label))

        # Check URLs in parallel for speed (up to 10 at a time)
        papers = []
        total = len(candidates)
        checked = 0

        with ThreadPoolExecutor(max_workers=10) as pool:
            future_to_info = {
                pool.submit(self._url_exists, url): (filename, url, doc_label)
                for filename, url, doc_label in candidates
            }
            for future in as_completed(future_to_info):
                checked += 1
                if checked % 20 == 0 or checked == total:
                    print(f"\r  Checking URLs... {checked}/{total}", end="", flush=True)
                filename, url, doc_label = future_to_info[future]
                if future.result():
                    papers.append({
                        "name": filename,
                        "url": url,
                        "type": doc_label,
                    })

        if checked > 0:
            print()  # Newline after progress

        # Sort by filename for consistent ordering
        papers.sort(key=lambda p: p["name"])

        # If brute-force found nothing, try PMT as fallback
        if not papers:
            papers = self._scrape_pmt(subject_config)

        return papers

    def _url_exists(self, url):
        """Check if a URL exists using a HEAD request."""
        try:
            resp = self.session.head(url, timeout=10, allow_redirects=True)
            return resp.status_code == 200
        except Exception:
            return False

    def _scrape_pmt(self, subject_config):
        """Fall back to scraping Physics & Maths Tutor pages."""
        from scrapers.pmt import PMTScraper
        pmt = PMTScraper()
        pmt.session = self.session
        return pmt.find_papers(subject_config)

    def _scrape_page(self, subject_config):
        """Fall back to scraping the AQA assessment resources page."""
        from urllib.parse import urljoin

        url = subject_config["url"]
        papers = []
        seen_urls = set()

        try:
            soup = self.fetch_page(url)
        except Exception:
            return self._scrape_pmt(subject_config)

        for link in soup.find_all("a", href=True):
            href = link["href"]
            full_url = urljoin(url, href)

            if not full_url.lower().endswith(".pdf"):
                continue
            if full_url in seen_urls:
                continue
            seen_urls.add(full_url)

            link_text = link.get_text(strip=True)
            paper_type = self.categorise_link(full_url, link_text)
            if paper_type is None:
                continue

            filename = self.make_filename(full_url, link_text)
            papers.append({"name": filename, "url": full_url, "type": paper_type})

        if not papers:
            return self._scrape_pmt(subject_config)

        return papers
