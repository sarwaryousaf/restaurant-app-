"""
Order Service - Handles order processing logic with database
"""
import json
from typing import List, Optional, Dict
from datetime import datetime, timedelta
from sqlalchemy import func, desc
from sqlalchemy.orm import Session
from app.core.config import settings
from app.schemas.order import OrderCreate
from app.db import get_db
from app.models.sql import Order, OrderItem
from app.utils.logging import get_logger
from app.utils.exceptions import OrderNotFoundException, MenuItemNotFoundException
from app.utils.helpers import validate_order_items

logger = get_logger(__name__)


class OrderService:
    """Service for order management with database"""
    
    def __init__(self):
        self.menu = self._load_menu()
        self.user_carts = {}  # Keep carts in-memory (session-based)
    
    def _load_menu(self) -> Dict:
        """Load menu from knowledge base and convert to flat format"""
        try:
            # Load from knowledge base
            with open(settings.knowledge_base_file, 'r', encoding='utf-8') as f:
                kb = json.load(f)
            
            # Convert structured menu to flat dictionary format
            menu_dict = {}
            for category in kb.get('menu', []):
                for item in category['items']:
                    menu_dict[item['id']] = {
                        'name': item['name'],
                        'price': item['price'],
                        'description': item['description'],
                        'category': category['category'],
                        'calories': item.get('calories', 0),
                        'vegetarian': item.get('vegetarian', False),
                        'vegan': item.get('vegan', False),
                        'gluten_free': item.get('gluten_free', False),
                        'allergens': item.get('allergens', []),
                        'spicy_level': item.get('spicy_level', 0),
                        'preparation_time': item.get('preparation_time', ''),
                        'popular': item.get('popular', False)
                    }
            return menu_dict
        except FileNotFoundError:
            # Fallback to old menu.json if knowledge base not found
            try:
                with open(settings.menu_file, 'r') as f:
                    return json.load(f)
            except FileNotFoundError:
                return {}
    
    def get_menu(self) -> Dict:
        """Get the menu"""
        return self.menu
    
    def get_all_orders(self, db: Session) -> List[Dict]:
        """Get all orders from database"""
        orders = db.query(Order).all()
        return [order.to_dict() for order in orders]
    
    def get_order(self, order_id: int, db: Session) -> Optional[Dict]:
        """Get a specific order from database"""
        logger.debug(f"Fetching order {order_id}")
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            return order.to_dict()
        logger.warning(f"Order {order_id} not found")
        return None
    
    def create_order(self, order_data: OrderCreate, db: Session) -> Dict:
        """Create a new order in database"""
        logger.info(f"Creating order for {order_data.user_detail}")
        
        # Validate order items
        items_list = [{'item_id': item.item_id, 'qty': item.qty} for item in order_data.items]
        is_valid, error_msg = validate_order_items(items_list, self.menu)
        if not is_valid:
            logger.error(f"Order validation failed: {error_msg}")
            raise MenuItemNotFoundException(error_msg)
        
        # Calculate total and prepare items
        total_amount = 0.0
        order_items = []
        
        for item in order_data.items:
            if item.item_id in self.menu:
                menu_item = self.menu[item.item_id]
                total_amount += menu_item['price'] * item.qty
                order_items.append({
                    'item_id': item.item_id,
                    'item_name': menu_item['name'],
                    'price': menu_item['price'],
                    'qty': item.qty
                })
        
        try:
            # Create order in database
            new_order = Order(
                user_detail=order_data.user_detail,
                total_amount=total_amount,
                status="Pending",
                customer_name=order_data.customer_name,
                customer_phone=order_data.customer_phone,
                table_number=order_data.table_number
            )
            
            # Add order items
            for item_data in order_items:
                order_item = OrderItem(
                    item_id=item_data['item_id'],
                    item_name=item_data['item_name'],
                    price=item_data['price'],
                    qty=item_data['qty']
                )
                new_order.items.append(order_item)
            
            db.add(new_order)
            db.commit()
            db.refresh(new_order)
            
            logger.info(f"Order created successfully: {new_order.id}")
            return new_order.to_dict()
        except Exception as e:
            logger.error(f"Failed to create order: {e}")
            db.rollback()
            raise
    
    def cancel_order(self, order_id: int, db: Session) -> Dict:
        """Cancel an order in database"""
        logger.info(f"Cancelling order {order_id}")
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            order.status = "Cancelled"
            db.commit()
            logger.info(f"Order {order_id} cancelled successfully")
            return {"message": "Order cancelled successfully", "order_id": order_id}
        logger.warning(f"Order {order_id} not found for cancellation")
        raise OrderNotFoundException(order_id)
    
    def update_order_status(self, order_id: int, new_status: str, db: Session) -> Dict:
        """Update order status in database"""
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            # Update start time if status changes to Preparing
            if new_status.lower() == "preparing" and order.status != "Preparing":
                order.start_time = datetime.utcnow()
            
            order.status = new_status.capitalize()
            db.commit()
            return {
                "message": "Order status updated",
                "order_id": order_id,
                "new_status": order.status
            }
        return {"error": "Order not found"}
    
    def get_dashboard_stats(self, db: Session) -> Dict:
        """Get dashboard statistics from database"""
        # 1. Order Status Counts
        status_counts = {"Pending": 0, "Preparing": 0, "Ready": 0, "Delivered": 0, "Cancelled": 0}
        status_query = db.query(Order.status, func.count(Order.id)).group_by(Order.status).all()
        for status, count in status_query:
            capitalized_status = status.capitalize()
            if capitalized_status in status_counts:
                status_counts[capitalized_status] = count
            else:
                status_counts[capitalized_status] = count

        # 2. Daily Orders (Last 7 Days)
        today = datetime.utcnow().date()
        date_7_days_ago = today - timedelta(days=6)
        
        daily_orders_query = db.query(
            func.date(Order.created_at).label('date'),
            func.count(Order.id)
        ).filter(
            Order.created_at >= date_7_days_ago
        ).group_by('date').all()
        
        daily_data_map = {str(day): 0 for day in [today - timedelta(days=i) for i in range(7)]}
        # Correctly map query results to dates. 
        # Note: SQLite func.date returns string 'YYYY-MM-DD'
        for date_str, count in daily_orders_query:
             # Ensure date_str is a string in YYYY-MM-DD format
            if hasattr(date_str, 'strftime'): # if it comes back as date obj
                 daily_data_map[str(date_str)] = count
            else:
                 daily_data_map[str(date_str)] = count

        # Sort by date for chart
        sorted_dates = sorted(daily_data_map.keys())
        daily_labels = [datetime.strptime(d, '%Y-%m-%d').strftime('%a') for d in sorted_dates]
        daily_values = [daily_data_map[d] for d in sorted_dates]

        # 3. Weekly Sales (Last 7 Days)
        weekly_sales = db.query(func.sum(Order.total_amount)).filter(
            Order.created_at >= date_7_days_ago,
            Order.status != 'Cancelled'
        ).scalar() or 0.0

        # 4. Monthly Sales (Current Month)
        first_day_of_month = today.replace(day=1)
        monthly_sales = db.query(func.sum(Order.total_amount)).filter(
            Order.created_at >= first_day_of_month,
            Order.status != 'Cancelled'
        ).scalar() or 0.0

        # 5. Top Selling Items
        top_items_query = db.query(
            OrderItem.item_name,
            func.sum(OrderItem.qty).label('total_qty')
        ).join(Order).filter(
            Order.status != 'Cancelled'
        ).group_by(OrderItem.item_name).order_by(desc('total_qty')).limit(5).all()
        
        top_items = [
            {"name": name, "qty": qty} 
            for name, qty in top_items_query
        ]

        return {
            "orderStatus": status_counts,
            "dailyOrders": {
                "labels": daily_labels,
                "data": daily_values
            },
            "sales": {
                "weekly": float(weekly_sales),
                "monthly": float(monthly_sales)
            },
            "topItems": top_items
        }
    
    def get_user_cart(self, user_id: str) -> List:
        """Get user's cart (in-memory)"""
        if user_id not in self.user_carts:
            self.user_carts[user_id] = []
        return self.user_carts[user_id]
    
    def add_to_cart(self, user_id: str, item_id: str) -> bool:
        """Add item to user's cart (in-memory)"""
        if item_id in self.menu:
            cart = self.get_user_cart(user_id)
            cart.append(self.menu[item_id])
            return True
        return False
    
    def clear_cart(self, user_id: str):
        """Clear user's cart (in-memory)"""
        self.user_carts[user_id] = []


# Global instance
order_service = OrderService()
