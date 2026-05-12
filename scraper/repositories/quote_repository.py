from abc import ABC, abstractmethod
from typing import Optional

from scraper.model.db_models.quotes_db import Quote


class QuoteRepository(ABC):
    @abstractmethod
    def add(self, quote: Quote) -> None:
        pass

    @abstractmethod
    def get_by_id(self, quote_id: int) -> Optional[Quote]:
        pass

    @abstractmethod
    def list_all(self) -> list[Quote]:
        pass
