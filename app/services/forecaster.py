from typing import List, Dict
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.models import Transaction

class ForecasterService:
    @staticmethod
    def predict_next_month(db: Session) -> Dict[str, float]:
        """
        Прогнозує витрати на наступний місяць на основі історичних даних у БД.
        Повертає загальну прогнозовану суму та розбивку по категоріях.
        """
        # Отримуємо суму витрат по кожній категорії
        results = db.query(
            Transaction.category,
            func.sum(Transaction.amount).label("total")
        ).group_by(Transaction.category).all()

        if not results:
            return {"total_forecast": 0.0, "by_category": {}}

        # Базовий розрахунок прогнозу (наприклад, +5% заправка/інфляція або середній тренд)
        by_category = {}
        total_forecast = 0.0

        for category, total in results:
            cat_name = category or "Інше"
            # Припускаємо базовий прогноз з невеликим трендовим коефіцієнтом
            predicted_val = round(float(total) * 1.05, 2)
            by_category[cat_name] = predicted_val
            total_forecast += predicted_val

        return {
            "total_forecast": round(total_forecast, 2),
            "by_category": by_category
        }