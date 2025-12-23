"""
Dashboard and export API endpoints
"""
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import pandas as pd
from datetime import datetime
from app.services import order_service
from app.db import get_db
from app.utils.logging import get_logger
from app.utils.security import get_current_admin

logger = get_logger(__name__)


router = APIRouter(prefix="", tags=["dashboard"])


@router.get("/api/dashboard-stats")
def get_dashboard_stats(db: Session = Depends(get_db), authenticated: bool = Depends(get_current_admin)):
    """Get dashboard statistics"""
    return order_service.get_dashboard_stats(db)


@router.get("/export/orders")
def export_orders_excel(db: Session = Depends(get_db), authenticated: bool = Depends(get_current_admin)):
    """Export orders to Excel"""
    orders = order_service.get_all_orders(db)
    
    if not orders:
        raise HTTPException(status_code=404, detail="No orders to export")
    
    # Flatten orders for Excel
    rows = []
    for order in orders:
        items_str = ", ".join([f"{item.get('name', item.get('item_id'))} x{item.get('qty', 1)}" for item in order['items']])
        rows.append({
            "Order ID": order['order_id'],
            "Items": items_str,
            "Total Amount": order['total_amount'],
            "Status": order['status'],
            "Customer": order['user_detail']
        })
    
    df = pd.DataFrame(rows)
    filename = f"orders_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False)
    
    return FileResponse(
        filename,
        media_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        filename=filename
    )


@router.get("/export/menu")
def export_menu_excel(authenticated: bool = Depends(get_current_admin)):
    """Export menu to Excel"""
    menu = order_service.get_menu()
    
    if not menu:
        raise HTTPException(status_code=404, detail="No menu items to export")
    
    rows = []
    for key, item in menu.items():
        rows.append({
            "Item ID": key,
            "Name": item['name'],
            "Price": item['price'],
            "Description": item.get('description', '')
        })
    
    df = pd.DataFrame(rows)
    filename = f"menu_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False)
    
    return FileResponse(
        filename,
        media_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        filename=filename
    )
