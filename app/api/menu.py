"""
Menu Management API endpoints
"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
import json
from app.core.config import settings
from app.utils.security import get_current_admin

router = APIRouter(prefix="/api/menu", tags=["menu"])

class MenuItem(BaseModel):
    name: str
    price: float
    description: str

class MenuItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None

def load_menu():
    """Load menu from JSON file"""
    try:
        with open(settings.menu_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_menu(menu_data):
    """Save menu to JSON file"""
    with open(settings.menu_file, 'w', encoding='utf-8') as f:
        json.dump(menu_data, f, indent=2, ensure_ascii=False)

@router.post("/items", dependencies=[Depends(get_current_admin)])
def create_menu_item(item_id: str, item: MenuItem):
    """Create a new menu item"""
    menu = load_menu()
    
    if item_id in menu:
        raise HTTPException(status_code=400, detail="Item ID already exists")
    
    menu[item_id] = {
        "name": item.name,
        "price": item.price,
        "description": item.description
    }
    
    save_menu(menu)
    return {"message": "Item created successfully", "item_id": item_id}

@router.put("/items/{item_id}", dependencies=[Depends(get_current_admin)])
def update_menu_item(item_id: str, item: MenuItemUpdate):
    """Update an existing menu item"""
    menu = load_menu()
    
    if item_id not in menu:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Update only provided fields
    if item.name is not None:
        menu[item_id]["name"] = item.name
    if item.price is not None:
        menu[item_id]["price"] = item.price
    if item.description is not None:
        menu[item_id]["description"] = item.description
    
    save_menu(menu)
    return {"message": "Item updated successfully", "item": menu[item_id]}

@router.delete("/items/{item_id}", dependencies=[Depends(get_current_admin)])
def delete_menu_item(item_id: str):
    """Delete a menu item"""
    menu = load_menu()
    
    if item_id not in menu:
        raise HTTPException(status_code=404, detail="Item not found")
    
    deleted_item = menu.pop(item_id)
    save_menu(menu)
    
    return {"message": "Item deleted successfully", "deleted_item": deleted_item}
