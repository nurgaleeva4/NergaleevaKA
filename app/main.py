from fastapi import FastAPI, Request
from app.routers import users_router, items_router
from app.config import settings
from app.logger import logger
import time

app = FastAPI(
    title=settings.app_name,
    description="Лабораторная работа №4: SQLAlchemy и Alembic",
    version="1.0.0"
)

# Middleware для логирования запросов
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    
    logger.info(f"Incoming request: {request.method} {request.url.path}")
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    logger.info(f"Response: {response.status_code} | Time: {process_time:.3f}s")
    
    response.headers["X-Process-Time"] = str(process_time)
    return response

app.include_router(users_router)
app.include_router(items_router)

@app.get("/")
def root():
    logger.info("Root endpoint called")
    return {"message": "Hello, DB!"}