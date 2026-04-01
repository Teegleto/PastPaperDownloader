from urllib.parse import urljoin
from scrapers.base import BaseScraper


class AQAScraper(BaseScraper):
    """Scraper for AQA past papers.

    AQA assessment resource pages list PDFs hosted on filestore.aqa.org.uk.
    Filenames follow patterns like:
        AQA-83001H-QP-JUN23.PDF  (Question Paper)
        AQA-83001H-MS-JUN23.PDF  (Mark Scheme)
    """

    def find_papers(self, subject_config):
        url = subject_config["url"]
        papers = []
        seen_urls = set()

        try:
            soup = self.fetch_page(url)
        except Exception:
            return papers

        # Find all links to PDFs on the AQA filestore
        for link in soup.find_all("a", href=True):
            href = link["href"]
            full_url = urljoin(url, href)

            # Only interested in PDF files
            if not full_url.lower().endswith(".pdf"):
                continue

            # Skip duplicates
            if full_url in seen_urls:
                continue
            seen_urls.add(full_url)

            link_text = link.get_text(strip=True)
            paper_type = self.categorise_link(full_url, link_text)

            # Only include question papers and mark schemes
            if paper_type is None:
                continue

            filename = self.make_filename(full_url, link_text)
            papers.append({
                "name": filename,
                "url": full_url,
                "type": paper_type,
            })

        return papers
