"""
Database models for orders
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Dict, List
from app.db import Base


class TimestampMixin:
    """Mixin for timestamp fields"""
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class Order(Base, TimestampMixin):
    """Order model"""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    user_detail = Column(String(255), nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String(50), default="Pending", index=True)
    customer_name = Column(String(255), nullable=True)
    customer_phone = Column(String(50), nullable=True)
    table_number = Column(String(50), nullable=True)
    start_time = Column(DateTime, nullable=True)
    
    # Relationship to order items
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    
    # Indexes for better query performance
    __table_args__ = (
        Index('idx_order_status_created', 'status', 'created_at'),
    )
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "order_id": self.id,
            "user_detail": self.user_detail,
            "total_amount": self.total_amount,
            "status": self.status,
            "items": [item.to_dict() for item in self.items],
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "customer_name": self.customer_name,
            "customer_phone": self.customer_phone,
            "table_number": self.table_number
        }
    
    def __repr__(self) -> str:
        """String representation"""
        return f"<Order(id={self.id}, status={self.status}, total={self.total_amount})>"


class OrderItem(Base):
    """Order item model"""
    __tablename__ = "order_items"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    item_id = Column(String(100), nullable=False)
    item_name = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)
    qty = Column(Integer, nullable=False, default=1)
    
    # Relationship to order
    order = relationship("Order", back_populates="items")
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "item_id": self.item_id,
            "name": self.item_name,
            "price": self.price,
            "qty": self.qty
        }
    
    def __repr__(self) -> str:
        """String representation"""
        return f"<OrderItem(id={self.id}, name={self.item_name}, qty={self.qty})>"


# Export models
__all__ = ["Order", "OrderItem", "TimestampMixin"]

