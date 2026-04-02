from urllib.parse import urljoin
from scrapers.base import BaseScraper


class PMTScraper(BaseScraper):
    """Scraper for Physics and Maths Tutor (PMT) past papers.

    PMT aggregates papers from all major exam boards in a clean,
    scrapeable format with direct PDF download links hosted on
    pmt.physicsandmathstutor.com.
    """

    def find_papers(self, subject_config):
        pmt_pages = subject_config.get("pmt_pages", [])
        if not pmt_pages:
            return []

        papers = []
        seen_urls = set()

        for page_url in pmt_pages:
            try:
                soup = self.fetch_page(page_url)
            except Exception:
                continue

            for link in soup.find_all("a", href=True):
                href = link["href"]
                full_url = urljoin(page_url, href)

                # PMT PDFs are on pmt.physicsandmathstutor.com/download/
                if not full_url.lower().endswith(".pdf"):
                    continue
                if full_url in seen_urls:
                    continue
                seen_urls.add(full_url)

                link_text = link.get_text(strip=True)

                # Check parent elements for context
                parent_text = ""
                parent = link.find_parent(["div", "li", "tr", "td"])
                if parent:
                    parent_text = parent.get_text(strip=True)

                paper_type = self._categorise_pmt(full_url, link_text, parent_text)
                if paper_type is None:
                    continue

                filename = self.make_filename(full_url, link_text)
                papers.append({
                    "name": filename,
                    "url": full_url,
                    "type": paper_type,
                })

        return papers

    def _categorise_pmt(self, url, link_text, parent_text):
        """Categorise a PMT link as question paper or mark scheme.

        PMT uses patterns like:
          - "QP" or "Question Paper" for question papers
          - "MS" or "MA" or "Mark Scheme" for mark schemes
        """
        # First try the standard categorisation
        result = self.categorise_link(url, link_text)
        if result:
            return result

        # PMT-specific patterns
        url_lower = url.lower()
        combined = (link_text + " " + parent_text).lower()

        # PMT uses /QP/ and /MS/ or /MA/ in URL paths
        if "/qp/" in url_lower or "/qp-" in url_lower:
            return "qp"
        if "/ms/" in url_lower or "/ma/" in url_lower:
            return "ms"

        # Check text content
        if "mark scheme" in combined or "marking" in combined:
            return "ms"
        if "question paper" in combined:
            return "qp"

        # PMT filenames often end with " QP.pdf" or " MS.pdf"
        if " qp.pdf" in url_lower or "-qp.pdf" in url_lower:
            return "qp"
        if " ms.pdf" in url_lower or "-ms.pdf" in url_lower or " ma.pdf" in url_lower:
            return "ms"

        return None
