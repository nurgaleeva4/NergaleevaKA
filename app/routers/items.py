from fastapi import APIRouter, Depends, HTTPException 
from sqlalchemy import select 
from sqlalchemy.ext.asyncio import AsyncSession 
from app import schemas 
from app.models import Item 
from app.database import get_db 
router = APIRouter(prefix="/items", tags=["items"]) 

@router.post("/", response_model=schemas.Item) 
async def create_item(item: schemas.ItemCreate, db: AsyncSession = Depends(get_db)): 
    # Можно добавить проверку существования пользователя 
    db_item = Item(**item.dict()) 
    db.add(db_item) 
    await db.commit() 
    await db.refresh(db_item) 
    return db_item 

@router.get("/", response_model=list[schemas.Item]) 
async def read_items(skip: int = 0, limit: int = 10, db: AsyncSession = Depends(get_db)): 
    result = await db.execute(select(Item).offset(skip).limit(limit)) 
    return result.scalars().all() 

@router.get("/{item_id}", response_model=schemas.Item) 
async def read_item(item_id: int, db: AsyncSession = Depends(get_db)): 
    result = await db.execute(select(Item).where(Item.id == item_id)) 
    item = result.scalar_one_or_none() 
    if item is None: 
        raise HTTPException(404, "Item not found") 
    return item 