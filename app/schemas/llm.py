from pydantic import BaseModel, Field
from typing import List


class CategorizedItem(BaseModel):
    merchant_raw: str = Field(description="Оригінальна назва мерчанта з транзакції")
    category: str = Field(description="Категорія витрати (наприклад: Продукти, Транспорт, Кафе, Комуналка, Розваги, Інше)")


class BatchCategorizationResponse(BaseModel):
    items: List[CategorizedItem]