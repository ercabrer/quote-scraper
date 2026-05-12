# from datetime import datetime

# from scraper.connectors.quote_connector import QuoteConnector
# from scraper.model.db_models.quotes_db import Quote
# from scraper.repositories.in_memory import InMemoryRepository
# from scraper.services.quote_service import QuoteService

# class FakeQuoteConnector(QuoteConnector):
#     def collect(self) -> list[Quote]:
#         return [
#             Quote(
#                 quote="The important thing is not to stop questioning.",
#                 author="Albert Einstein",
#                 tags=["thinking", "curiosity"],
#                 collected_at=datetime.now(),
#             )
#         ]


# repository = InMemoryRepository()
# connector = FakeQuoteConnector()

# service = QuoteService(connector=connector, repository=repository)

# service.collect_quotes()

# print(service.list_quotes())

from scraper.connectors.quotes_to_scrape_connector import QuotesToScrapeConnector
from scraper.repositories.in_memory import InMemoryRepository
from scraper.services.quote_service import QuoteService

connector = QuotesToScrapeConnector()
repository = InMemoryRepository()

service = QuoteService(
    connector=connector,
    repository=repository,
)

service.collect_quotes()

for quote in service.list_quotes():
    print(quote)
