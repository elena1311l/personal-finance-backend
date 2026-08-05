from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from app.db.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    raw_text = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, default="Uncategorized")
    date = Column(DateTime, default=datetime.utcnow)
    is_categorized = Column(Boolean, default=False)