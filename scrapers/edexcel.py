from urllib.parse import urljoin
from scrapers.base import BaseScraper


class EdexcelScraper(BaseScraper):
    """Scraper for Edexcel (Pearson) past papers.

    Pearson hosts past papers on qualifications.pearson.com.
    The course materials pages list downloadable resources including
    question papers and mark schemes as PDF links.
    """

    def find_papers(self, subject_config):
        url = subject_config["url"]
        # Strip the fragment since it's a client-side filter
        base_url = url.split("#")[0]
        papers = []
        seen_urls = set()

        try:
            soup = self.fetch_page(base_url)
        except Exception:
            return papers

        for link in soup.find_all("a", href=True):
            href = link["href"]
            full_url = urljoin(base_url, href)

            if not full_url.lower().endswith(".pdf"):
                continue

            if full_url in seen_urls:
                continue
            seen_urls.add(full_url)

            link_text = link.get_text(strip=True)

            # Also check parent elements for context text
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
            papers.append({
                "name": filename,
                "url": full_url,
                "type": paper_type,
            })

        return papers
