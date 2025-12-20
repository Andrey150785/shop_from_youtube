from pydantic import BaseModel, Field
from typing import Optional


class CartItemBase(BaseModel):
    product_id: int = Field(..., description="Unique product identifier")
    quantity: int = Field(..., gt=0, description="Product quantity greater than 0")


class CartItemCreate(CartItemBase):
    pass


class CartItemUpdate(BaseModel):
    product_id: int = Field(..., description="Unique product identifier")
    quantity: int = Field(..., gt=0, description="New product quantity greater than 0")


class CartItem(BaseModel):
    product_id: int
    name: str = Field(..., description="Product name")
    price: float = Field(..., description="Product price")
    quantity: int = Field(..., description="Product quantity in cart")
    subtotal: float = Field(..., description="Product subtotal price in the cart (price * quantity)")
    image_url: Optional[str] = Field(None, description="Product image url")


class CartResponse(BaseModel):
    items: list[CartItem] = Field(..., description="Cart items")
    total: float = Field(..., description="Cart total price")
    item_count: int = Field(..., description="Total number of items in the cart")