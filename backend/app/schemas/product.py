from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from .category import CategoryResponse


class ProductBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=200,
                      description="Enter product name")
    description: Optional[str] = Field(None, description="Enter product description")
    price: float = Field(..., gt=0, description="Enter product price")

    category_id: int = Field(..., description="Enter category id")

    image_url: Optional[str] = Field(None, description="Enter image url")


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int = Field(..., description="Unique product identifier")
    name: str
    description = Optional[str]
    price: float
    created_at: datetime
    category_id: int
    image_url: Optional[str]
    category: CategoryResponse = Field(..., description="Product category details")

    class Config:
        form_attributes = True

class ProductUpdate(BaseModel):
    products: list[ProductResponse]
    total: int = Field(..., description="Total number of products")


class ProductListResponse(BaseModel):
    products: list[ProductResponse]
    total: int = Field(..., description="Total number of products")
