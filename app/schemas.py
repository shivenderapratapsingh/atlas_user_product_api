from pydantic import BaseModel, EmailStr
from typing import Optional




class UserCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None


class UserResponse(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None

    model_config = {
        "from_attributes": True
    }



class ProductCreate(BaseModel):
    sku: str
    name: str
    price: float
    stock: int
    description: Optional[str] = None


class ProductResponse(BaseModel):
    sku: str
    name: str
    price: float
    stock: int
    description: Optional[str] = None

    model_config = {
        "from_attributes": True
    }