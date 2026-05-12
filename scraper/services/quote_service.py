from scraper.model.db_models.quotes_db import Quote
from scraper.connectors.quote_connector import QuoteConnector
from scraper.repositories.quote_repository import QuoteRepository


class QuoteService:
    def __init__(self, connector: QuoteConnector, repository: QuoteRepository) -> None:
        self.connector = connector
        self.repository = repository

    def collect_quotes(self) -> list[Quote]:
        quotes = self.connector.collect()

        for quote in quotes:
            self.repository.add(quote)

        return quotes

    def list_quotes(self) -> list[Quote]:
        return self.repository.list_all()

    def get_quote(self, quote_id: int) -> Quote | None:
        return self.repository.get_by_id(quote_id)
