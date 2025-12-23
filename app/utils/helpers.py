"""
Helper functions and utilities
"""
from typing import Dict, Any, Optional
from datetime import datetime


def format_currency(amount: float, currency: str = "PKR") -> str:
    """
    Format amount as currency
    
    Args:
        amount: Amount to format
        currency: Currency code (default: PKR)
    
    Returns:
        Formatted currency string
    """
    return f"{currency} {amount:,.2f}"


def format_datetime(dt: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Format datetime object
    
    Args:
        dt: Datetime object
        format_str: Format string
    
    Returns:
        Formatted datetime string
    """
    return dt.strftime(format_str)


def sanitize_input(text: str) -> str:
    """
    Sanitize user input
    
    Args:
        text: Input text
    
    Returns:
        Sanitized text
    """
    return text.strip().lower()


def calculate_total(items: list, menu: Dict[str, Dict]) -> float:
    """
    Calculate total amount for items
    
    Args:
        items: List of items with item_id and qty
        menu: Menu dictionary
    
    Returns:
        Total amount
    """
    total = 0.0
    for item in items:
        item_id = item.get('item_id')
        qty = item.get('qty', 1)
        if item_id in menu:
            total += menu[item_id]['price'] * qty
    return total


def validate_order_items(items: list, menu: Dict[str, Dict]) -> tuple[bool, Optional[str]]:
    """
    Validate order items
    
    Args:
        items: List of items to validate
        menu: Menu dictionary
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not items:
        return False, "Order must contain at least one item"
    
    for item in items:
        item_id = item.get('item_id')
        qty = item.get('qty', 0)
        
        if not item_id:
            return False, "Item ID is required"
        
        if item_id not in menu:
            return False, f"Menu item '{item_id}' not found"
        
        if qty <= 0:
            return False, "Quantity must be greater than 0"
    
    return True, None
