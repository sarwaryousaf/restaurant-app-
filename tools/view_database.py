"""
Database viewer script - View database contents in a readable format
"""
from app.database import SessionLocal
from app.database.models import Order, OrderItem


def print_table(headers, rows):
    """Print data in a simple table format"""
    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    # Print header
    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    print(header_line)
    print("-" * len(header_line))
    
    # Print rows
    for row in rows:
        print(" | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row)))


def view_orders():
    """View all orders in a table format"""
    db = SessionLocal()
    try:
        orders = db.query(Order).all()
        
        if not orders:
            print("\n📦 No orders found in database.\n")
            return
        
        print("\n" + "=" * 100)
        print("📦 ORDERS TABLE")
        print("=" * 100)
        
        # Orders table
        order_rows = []
        for order in orders:
            order_rows.append([
                order.id,
                order.user_detail[:30],
                order.status,
                f"PKR {order.total_amount:.2f}",
                order.created_at.strftime("%Y-%m-%d %H:%M") if order.created_at else "N/A"
            ])
        
        print_table(
            ["Order ID", "Customer", "Status", "Total", "Created"],
            order_rows
        )
        
        print("\n" + "=" * 100)
        print("📋 ORDER ITEMS TABLE")
        print("=" * 100)
        
        # Order items table
        item_rows = []
        for order in orders:
            for item in order.items:
                item_rows.append([
                    order.id,
                    item.item_name[:30],
                    item.qty,
                    f"PKR {item.price:.2f}",
                    f"PKR {item.price * item.qty:.2f}"
                ])
        
        if item_rows:
            print_table(
                ["Order ID", "Item Name", "Qty", "Price", "Subtotal"],
                item_rows
            )
        else:
            print("No items found.")
        
        print("\n" + "=" * 100)
        print(f"📊 Total Orders: {len(orders)}")
        print(f"📊 Total Items: {len(item_rows)}")
        print("=" * 100 + "\n")
        
    finally:
        db.close()


def view_stats():
    """View database statistics"""
    db = SessionLocal()
    try:
        total_orders = db.query(Order).count()
        total_items = db.query(OrderItem).count()
        
        # Count by status
        statuses = {}
        total_revenue = 0
        orders = db.query(Order).all()
        for order in orders:
            statuses[order.status] = statuses.get(order.status, 0) + 1
            total_revenue += order.total_amount
        
        print("\n" + "=" * 100)
        print("📊 DATABASE STATISTICS")
        print("=" * 100)
        print(f"Total Orders:    {total_orders}")
        print(f"Total Items:     {total_items}")
        print(f"Total Revenue:   PKR {total_revenue:.2f}")
        print("\nOrders by Status:")
        for status, count in statuses.items():
            print(f"  • {status:15} {count}")
        print("=" * 100)
        
    finally:
        db.close()


if __name__ == "__main__":
    print("\n" + "=" * 100)
    print("🍔 RESTAURANT DATABASE VIEWER")
    print("=" * 100)
    
    view_stats()
    view_orders()
