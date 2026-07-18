from pydantic import BaseModel
from datetime import datetime


class HistoryResponse(BaseModel):
    id: int
    product_id: int
    action: str
    description: str
    created_at: datetime

    class Config:
        from_attributes = True