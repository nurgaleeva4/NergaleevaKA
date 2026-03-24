from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app import schemas
from app.models import Item
from app.database import get_db
from app.schemas import ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])


@router.post(
    "/",
    response_model=schemas.Item,
    summary="Создание товара",
    description="Создает новый товар для пользователя"
)
async def create_item(item: schemas.ItemCreate, db: AsyncSession = Depends(get_db)):
    db_item = Item(**item.model_dump())
    db.add(db_item)
    await db.commit()
    await db.refresh(db_item)
    return db_item


@router.get(
    "/",
    response_model=list[schemas.Item],
    summary="Получение списка товаров",
    description="Возвращает список товаров с пагинацией"
)
async def read_items(
    skip: int = Query(0, ge=0, description="Количество пропускаемых записей"),
    limit: int = Query(10, ge=1, le=100, description="Максимальное количество записей"),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Item).offset(skip).limit(limit))
    return result.scalars().all()


@router.get(
    "/{item_id}",
    response_model=schemas.Item,
    summary="Получение товара по ID",
    description="Возвращает информацию о конкретном товаре"
)
async def read_item(
    item_id: int = Path(..., title="ID товара", ge=1, description="Уникальный идентификатор товара"),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Item).where(Item.id == item_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.put(
    "/{item_id}",
    response_model=schemas.Item,
    summary="Обновление товара",
    description="Обновляет информацию о товаре"
)
async def update_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    item_update: ItemUpdate = None,
    db: AsyncSession = Depends(get_db)
):
    # Проверяем существование товара
    result = await db.execute(select(Item).where(Item.id == item_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Обновляем поля
    update_data = item_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(item, key, value)
    
    await db.commit()
    await db.refresh(item)
    return item

@router.delete(
    "/{item_id}",
    summary="Удаление товара",
    description="Удаляет товар по ID (проверяет принадлежность пользователю)"
)
async def delete_item(
    item_id: int = Path(..., title="ID товара", ge=1, description="Уникальный идентификатор товара"),
    user_id: int = Query(..., title="ID пользователя", ge=1, description="ID владельца товара"),
    db: AsyncSession = Depends(get_db)
):
    # Проверяем существование товара и принадлежность пользователю
    result = await db.execute(
        select(Item).where(Item.id == item_id, Item.owner_id == user_id)
    )
    item = result.scalar_one_or_none()
    if item is None:
        raise HTTPException(
            status_code=404, 
            detail="Item not found or not owned by this user"
        )
    
    await db.delete(item)
    await db.commit()
    return {"ok": True, "message": "Item deleted successfully"}