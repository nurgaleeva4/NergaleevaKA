from pydantic import BaseModel, Field

class ItemBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, example="Ноутбук")
    description: str | None = Field(None, max_length=500, example="Мощный ноутбук для разработки")

class ItemCreate(ItemBase):
    owner_id: int = Field(..., ge=1, example=1)

class Item(ItemBase):
    id: int = Field(..., ge=1, example=1)
    owner_id: int = Field(..., ge=1, example=1)

    class Config:
        from_attributes = True