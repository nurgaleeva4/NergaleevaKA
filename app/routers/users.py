from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext
from app import schemas
from app.models import User
from app.database import get_db

router = APIRouter(prefix="/users", tags=["users"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


@router.post(
    "/",
    response_model=schemas.User,
    summary="Создание пользователя",
    description="Регистрация нового пользователя с email и паролем"
)
async def create_user(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    # Проверка на существующий email
    result = await db.execute(select(User).where(User.email == user.email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Хешируем пароль
    hashed = get_password_hash(user.password)
    db_user = User(email=user.email, hashed_password=hashed)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


@router.get(
    "/",
    response_model=list[schemas.User],
    summary="Получение списка пользователей",
    description="Возвращает список пользователей с пагинацией"
)
async def read_users(
    skip: int = Query(0, ge=0, description="Количество пропускаемых записей"),
    limit: int = Query(10, ge=1, le=100, description="Максимальное количество записей"),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(User).offset(skip).limit(limit))
    return result.scalars().all()


@router.get(
    "/{user_id}",
    response_model=schemas.User,
    summary="Получение пользователя по ID",
    description="Возвращает информацию о конкретном пользователе"
)
async def read_user(
    user_id: int = Path(..., title="ID пользователя", ge=1, description="Уникальный идентификатор пользователя"),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user