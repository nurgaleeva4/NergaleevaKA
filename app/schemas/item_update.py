from pydantic import BaseModel, Field

class ItemUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=100, example="Обновленный ноутбук")
    description: str | None = Field(None, max_length=500, example="Обновленное описание товара")