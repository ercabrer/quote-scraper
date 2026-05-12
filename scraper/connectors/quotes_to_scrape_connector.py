from datetime import datetime

import requests
from bs4 import BeautifulSoup

from scraper.connectors.quote_connector import QuoteConnector
from scraper.model.db_models.quotes_db import Quote


class QuotesToScrapeConnector(QuoteConnector):
    def __init__(self, url: str = "https://quotes.toscrape.com"):
        self.url = url

    def collect(self) -> list[Quote]:
        response = requests.get(self.url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        quote_blocks = soup.select(".quote")

        quotes: list[Quote] = []

        for block in quote_blocks:
            quote_text = block.select_one(".text").get_text(strip=True)
            author = block.select_one(".author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in block.select(".tag")]

            quotes.append(
                Quote(
                    quote=quote_text,
                    author=author,
                    tags=tags,
                    collected_at=datetime.now(),
                )
            )

        return quotes
