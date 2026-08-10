from fastapi import FastAPI
from app.api.endpoints import router as api_router
from app.api.analytics import router as analytics_router

# Створюємо екземпляр FastAPI
app = FastAPI(title="Personal Finance Backend")

# Підключаємо роутери
app.include_router(api_router)
app.include_router(analytics_router)


@app.get("/")
def root():
    return {"status": "ok", "message": "Backend initialized successfully"}