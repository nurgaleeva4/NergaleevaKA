from fastapi import FastAPI 
from app.database import engine, Base 
app = FastAPI() 
@app.on_event("startup") 
async def init_tables(): 
    async with engine.begin() as conn: 
        await conn.run_sync(Base.metadata.create_all) 
@app.get("/") 
def root(): 
    return {"message": "Hello, DB!"} 