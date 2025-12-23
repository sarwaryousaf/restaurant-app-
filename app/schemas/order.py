"""
Pydantic models for orders
"""
from pydantic import BaseModel, Field, field_validator
from typing import List


class OrderItem(BaseModel):
    """Single item in an order"""
    item_id: str = Field(..., description="Menu item ID")
    qty: int = Field(..., gt=0, description="Quantity (must be greater than 0)")
    
    @field_validator('qty')
    @classmethod
    def validate_qty(cls, v):
        if v <= 0:
            raise ValueError('Quantity must be greater than 0')
        return v


class OrderCreate(BaseModel):
    """Request model for creating an order"""
    items: List[OrderItem] = Field(..., min_length=1, description="List of items to order")
    user_detail: str = Field(..., min_length=1, description="User details")
    customer_name: str | None = None
    customer_phone: str | None = None
    table_number: str | None = None


class Order(BaseModel):
    """Complete order model"""
    order_id: int
    items: List[dict]
    total_amount: float
    status: str
    user_detail: str
    customer_name: str | None = None
    customer_phone: str | None = None
    table_number: str | None = None
    start_time: str | None = None


class StatusUpdate(BaseModel):
    """Model for updating order status"""
    status: str = Field(..., description="New order status")

