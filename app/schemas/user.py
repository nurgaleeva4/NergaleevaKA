from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    email: EmailStr = Field(..., example="user@example.com")
    is_active: bool = Field(True, example=True)

class UserCreate(UserBase):
    password: str = Field(..., min_length=6, example="secret123")

class User(UserBase):
    id: int = Field(..., ge=1, example=1)

    class Config:
        from_attributes = True