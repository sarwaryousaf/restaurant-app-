"""
API package - Router registration and configuration
"""
from fastapi import APIRouter
from . import chat, orders, dashboard, menu

# Create main API router
api_router = APIRouter()

# Include all route modules
api_router.include_router(chat.router, tags=["chat"])
api_router.include_router(orders.router, tags=["orders"])
api_router.include_router(dashboard.router, tags=["dashboard"])
api_router.include_router(menu.router, tags=["menu"])

__all__ = ["api_router"]

