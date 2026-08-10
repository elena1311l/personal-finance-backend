from pydantic import BaseModel
from typing import List


class CategoryBreakdownItem(BaseModel):
    category: str
    amount: float
    percentage: float
    transactions_count: int


class AnalyticsSummaryResponse(BaseModel):
    total_expenses: float
    categories: List[CategoryBreakdownItem]