from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class Quote(BaseModel):
  id: Optional[int] = None
  quote: str
  author: str 
  tags: list[str]
  collected_at: datetime

