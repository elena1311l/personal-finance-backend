from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.services.forecaster import ForecasterService

from app.db.database import get_db
from app.db.models import Transaction
from app.schemas.analytics import AnalyticsSummaryResponse  # Імпортуємо схему

router = APIRouter(prefix="/analytics", tags=["Analytics"])

from app.services.forecaster import ForecasterService

@router.get("/forecast")
def get_expense_forecast(db: Session = Depends(get_db)):
    """
    Повертає прогноз витрат на наступний місяць (Phase 3).
    """
    return ForecasterService.predict_next_month(db)

@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_spending_summary(db: Session = Depends(get_db)):
    """
    Повертає загальну суму витрат та розподіл по категоріях.
    """
    # 1. Загальна сума витрат
    total_amount = db.query(func.sum(Transaction.amount)).scalar() or 0.0

    # 2. Сума та кількість по кожній категорії
    categories_query = (
        db.query(
            Transaction.category,
            func.sum(Transaction.amount).label("total_amount"),
            func.count(Transaction.id).label("count")
        )
        .group_by(Transaction.category)
        .order_by(func.sum(Transaction.amount).desc())
        .all()
    )

    categories_breakdown = []
    for row in categories_query:
        cat_amount = float(row.total_amount or 0.0)
        percentage = round((cat_amount / total_amount * 100), 2) if total_amount > 0 else 0.0
        
        categories_breakdown.append({
            "category": row.category or "Uncategorized",
            "amount": round(cat_amount, 2),
            "percentage": percentage,
            "transactions_count": row.count
        })

    return {
        "total_expenses": round(float(total_amount), 2),
        "categories": categories_breakdown
    }

@router.get("/forecast")
def get_expense_forecast(db: Session = Depends(get_db)):
    """
    Повертає прогноз витрат на наступний місяць (Phase 3).
    """
    return ForecasterService.predict_next_month(db)