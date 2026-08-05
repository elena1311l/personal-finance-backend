import io
import pandas as pd
from typing import List
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Transaction
from app.schemas.transaction import TransactionResponse
from app.services.categorizer import categorize_by_rules

router = APIRouter()

@router.post("/upload-expenses", response_model=List[TransactionResponse])
async def upload_expenses(
    file: UploadFile = File(...), 
    db: Session = Depends(get_db)
):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Файл повинен бути у форматі .csv")

    content = await file.read()
    try:
        # Автовизначення роздільника (кома або крапка з комою)
        df = pd.read_csv(io.BytesIO(content), sep=None, engine='python')
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Помилка читання CSV файлу: {str(e)}")

    # Нормалізуємо назви колонок до нижнього регістру
    df.columns = df.columns.str.strip().str.lower()

    if "raw_text" not in df.columns or "amount" not in df.columns:
        raise HTTPException(
            status_code=400, 
            detail="CSV файл повинен містити колонки 'raw_text' та 'amount'"
        )

    created_transactions = []
    for _, row in df.iterrows():
        raw_text = str(row["raw_text"]).strip()
        try:
            amount = float(row["amount"])
        except ValueError:
            continue  # Пропускаємо коректніші рядки з помилковими сумами

        category = categorize_by_rules(raw_text)
        is_cat = category != "Uncategorized"

        db_item = Transaction(
            raw_text=raw_text,
            amount=amount,
            category=category,
            is_categorized=is_cat
        )
        db.add(db_item)
        created_transactions.append(db_item)

    db.commit()
    for item in created_transactions:
        db.refresh(item)

    return created_transactions

@router.get("/expenses", response_model=List[TransactionResponse])
def get_expenses(db: Session = Depends(get_db)):
    return db.query(Transaction).all()