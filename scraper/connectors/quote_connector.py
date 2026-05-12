from abc import ABC, abstractmethod
from scraper.model.db_models.quotes_db import Quote


class QuoteConnector(ABC):
    @abstractmethod
    def collect(self) -> list[Quote]:
        pass
