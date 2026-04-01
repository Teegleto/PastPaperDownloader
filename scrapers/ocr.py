from urllib.parse import urljoin
from scrapers.base import BaseScraper


class OCRScraper(BaseScraper):
    """Scraper for OCR past papers.

    OCR hosts past papers on ocr.org.uk under qualification-specific
    assessment pages. The pages list downloadable PDFs for question
    papers and mark schemes.
    """

    def find_papers(self, subject_config):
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

            # Check parent context for type clues
            parent_text = ""
            parent = link.find_parent(["div", "li", "tr", "section"])
            if parent:
                parent_text = parent.get_text(strip=True)

            paper_type = self.categorise_link(full_url, link_text)
            if paper_type is None:
                paper_type = self.categorise_link(full_url, parent_text)

            if paper_type is None:
                continue

            filename = self.make_filename(full_url, link_text)
            papers.append({
                "name": filename,
                "url": full_url,
                "type": paper_type,
            })

        return papers
