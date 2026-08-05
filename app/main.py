from fastapi import FastAPI
from app.db.database import engine, Base
from app.api.endpoints import router as api_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Personal Finance Backend")

app.include_router(api_router)

@app.get("/")
def root():
    return {"status": "ok", "message": "Backend initialized successfully"}