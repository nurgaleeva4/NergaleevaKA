from fastapi import FastAPI
from app.routers import users_router, items_router
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    description="Лабораторная работа №4: SQLAlchemy и Alembic",
    version="1.0.0"
)

app.include_router(users_router)
app.include_router(items_router)

@app.get("/")
def root():
    return {"message": "Hello, DB!"}