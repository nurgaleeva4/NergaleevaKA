from fastapi import FastAPI
from app.database import engine, Base
from app.models import User
from app.routers import users_router, items_router 

app = FastAPI()

app.include_router(users_router) 
app.include_router(items_router) 

@app.get("/")
def root():
    return {"message": "Hello, DB!"}