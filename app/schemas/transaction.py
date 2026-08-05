from datetime import datetime
from pydantic import BaseModel

class TransactionBase(BaseModel):
    raw_text: str
    amount: float

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int
    category: str
    date: datetime
    is_categorized: bool

    class Config:
        from_attributes = True