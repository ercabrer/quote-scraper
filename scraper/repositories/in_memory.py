from typing import Optional
from scraper.repositories.quote_repository import QuoteRepository
from scraper.model.db_models.quotes_db import Quote


class InMemoryRepository(QuoteRepository):
    def __init__(self) -> None:
        self.quotes: list[Quote] = []
        self.next_id = 1

    def add(self, quote: Quote) -> None:
        quote.id = self.next_id
        self.quotes.append(quote)
        self.next_id += 1

    def get_by_id(self, quote_id: int) -> Optional[Quote]:
        return next((quote for quote in self.quotes if quote.id == quote_id), None)

    def list_all(self) -> list[Quote]:
        return self.quotes
