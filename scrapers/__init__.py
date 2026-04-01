from scrapers.aqa import AQAScraper
from scrapers.edexcel import EdexcelScraper
from scrapers.ocr import OCRScraper


def get_scraper(board_name):
    """Return the appropriate scraper instance for the given board."""
    scrapers = {
        "AQA": AQAScraper,
        "Edexcel": EdexcelScraper,
        "OCR": OCRScraper,
    }
    scraper_class = scrapers.get(board_name)
    if scraper_class is None:
        raise ValueError(f"Unknown exam board: {board_name}")
    return scraper_class()
