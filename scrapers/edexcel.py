from urllib.parse import urljoin
from scrapers.base import BaseScraper


class EdexcelScraper(BaseScraper):
    """Scraper for Edexcel (Pearson) past papers.

    Tries the official Pearson page first, then falls back to
    Physics & Maths Tutor which aggregates Edexcel papers.
    """

    def find_papers(self, subject_config):
        # Try official site first
        papers = self._scrape_official(subject_config)

        # Fall back to PMT
        if not papers:
            papers = self._scrape_pmt(subject_config)

        return papers

    def _scrape_official(self, subject_config):
        url = subject_config["url"]
        papers = []
        seen_urls = set()

        try:
            soup = self.fetch_page(url)
        except Exception:
            return papers

        for link in soup.find_all("a", href=True):
            href = link["href"]
            full_url = urljoin(url, href)

            if not full_url.lower().endswith(".pdf"):
                continue
            if full_url in seen_urls:
                continue
            seen_urls.add(full_url)

            link_text = link.get_text(strip=True)
            parent_text = ""
            parent = link.find_parent(["div", "li", "tr"])
            if parent:
                parent_text = parent.get_text(strip=True)

            paper_type = self.categorise_link(full_url, link_text)
            if paper_type is None:
                paper_type = self.categorise_link(full_url, parent_text)
            if paper_type is None:
                continue

            filename = self.make_filename(full_url, link_text)
            papers.append({"name": filename, "url": full_url, "type": paper_type})

        return papers

    def _scrape_pmt(self, subject_config):
        from scrapers.pmt import PMTScraper
        pmt = PMTScraper()
        pmt.session = self.session
        return pmt.find_papers(subject_config)
