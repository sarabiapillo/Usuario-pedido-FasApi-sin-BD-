from pydantic import BaseModel, Field
from typing import Optional

class UserCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, 
                     example="Carlos Perez")
    email: str = Field(..., example="carlos@email.com")
    age: int = Field(..., ge=0, le=120, example=30)

class UserUpdateRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=2, 
                               example="Carlos Andres")
    email: Optional[str] = Field(None, 
                               example="carlos.andres@email.com")
    age: Optional[int] = Field(None, ge=0, le=120, example=31)

class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    age: int
    
    class Config:
        from_attributes = True

class ProductCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, 
                     example="Laptop Gamer")
    price: float = Field(..., gt=0, example=1200.50)
    quantity: int = Field(..., gt=0, example=1)

class ProductUpdateRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=2, 
                               example="Laptop Gamer Pro")
    price: Optional[float] = Field(None, gt=0, 
                                  example=1500.00)
    quantity: Optional[int] = Field(None, gt=0, example=2)

class ProductResponse(BaseModel):
    id: str
    name: str
    price: float
    quantity: int
    total: float