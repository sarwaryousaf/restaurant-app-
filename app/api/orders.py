"""
Order API endpoints
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from sqlalchemy.orm import Session
from app.schemas.order import Order, OrderCreate, StatusUpdate
from app.services import order_service
from app.db import get_db
from app.utils.exceptions import OrderNotFoundException, MenuItemNotFoundException
from app.utils.logging import get_logger

logger = get_logger(__name__)

router = APIRouter(prefix="", tags=["orders"])


@router.get("/menu")
def get_menu():
    """Get the restaurant menu"""
    return order_service.get_menu()


@router.get("/orders", response_model=List[Order])
def get_all_orders(db: Session = Depends(get_db)):
    """Get all orders"""
    return order_service.get_all_orders(db)


@router.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """Get a specific order"""
    order = order_service.get_order(order_id, db)
    if order:
        return order
    raise HTTPException(status_code=404, detail="Order not found")


@router.post("/orders", response_model=Order)
def create_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    """Create a new order"""
    try:
        return order_service.create_order(order_data, db)
    except MenuItemNotFoundException as e:
        logger.error(f"Menu item not found: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Failed to create order: {e}")
        raise HTTPException(status_code=500, detail="Failed to create order")


@router.post("/orders/{order_id}/cancel")
def cancel_order(order_id: int, db: Session = Depends(get_db)):
    """Cancel an order"""
    try:
        return order_service.cancel_order(order_id, db)
    except OrderNotFoundException as e:
        logger.error(f"Order not found: {e}")
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate, db: Session = Depends(get_db)):
    """Update order status"""
    result = order_service.update_order_status(order_id, data.status, db)
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    return result
