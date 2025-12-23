"""
Export database to Excel/CSV for easy viewing
"""
import pandas as pd
from app.database import SessionLocal
from app.database.models import Order, OrderItem
from datetime import datetime


def export_to_excel():
    """Export database to Excel file"""
    db = SessionLocal()
    try:
        # Get all orders
        orders = db.query(Order).all()
        
        if not orders:
            print("No orders found in database.")
            return
        
        # Prepare orders data
        orders_data = []
        for order in orders:
            orders_data.append({
                'Order ID': order.id,
                'Customer': order.user_detail,
                'Status': order.status,
                'Total Amount (PKR)': order.total_amount,
                'Created At': order.created_at.strftime("%Y-%m-%d %H:%M:%S") if order.created_at else "N/A",
                'Updated At': order.updated_at.strftime("%Y-%m-%d %H:%M:%S") if order.updated_at else "N/A"
            })
        
        # Prepare order items data
        items_data = []
        for order in orders:
            for item in order.items:
                items_data.append({
                    'Order ID': order.id,
                    'Item Name': item.item_name,
                    'Quantity': item.qty,
                    'Price (PKR)': item.price,
                    'Subtotal (PKR)': item.price * item.qty
                })
        
        # Create Excel file with multiple sheets
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"database_export_{timestamp}.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Orders sheet
            df_orders = pd.DataFrame(orders_data)
            df_orders.to_excel(writer, sheet_name='Orders', index=False)
            
            # Order Items sheet
            if items_data:
                df_items = pd.DataFrame(items_data)
                df_items.to_excel(writer, sheet_name='Order Items', index=False)
            
            # Statistics sheet
            stats_data = {
                'Metric': [
                    'Total Orders',
                    'Total Items',
                    'Total Revenue (PKR)',
                    'Pending Orders',
                    'Completed Orders',
                    'Cancelled Orders'
                ],
                'Value': [
                    len(orders),
                    len(items_data),
                    sum(o['Total Amount (PKR)'] for o in orders_data),
                    sum(1 for o in orders if o.status == 'Pending'),
                    sum(1 for o in orders if o.status == 'Delivered'),
                    sum(1 for o in orders if o.status == 'Cancelled')
                ]
            }
            df_stats = pd.DataFrame(stats_data)
            df_stats.to_excel(writer, sheet_name='Statistics', index=False)
        
        print(f"\n✅ Database exported successfully!")
        print(f"📄 File: {filename}")
        print(f"📊 Sheets: Orders, Order Items, Statistics")
        print(f"📦 Total Orders: {len(orders)}")
        print(f"📋 Total Items: {len(items_data)}\n")
        
        return filename
        
    finally:
        db.close()


def export_to_csv():
    """Export database to CSV files"""
    db = SessionLocal()
    try:
        orders = db.query(Order).all()
        
        if not orders:
            print("No orders found in database.")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Export orders
        orders_data = []
        for order in orders:
            orders_data.append({
                'Order ID': order.id,
                'Customer': order.user_detail,
                'Status': order.status,
                'Total Amount (PKR)': order.total_amount,
                'Created At': order.created_at.strftime("%Y-%m-%d %H:%M:%S") if order.created_at else "N/A"
            })
        
        df_orders = pd.DataFrame(orders_data)
        orders_file = f"orders_{timestamp}.csv"
        df_orders.to_csv(orders_file, index=False)
        
        # Export order items
        items_data = []
        for order in orders:
            for item in order.items:
                items_data.append({
                    'Order ID': order.id,
                    'Item Name': item.item_name,
                    'Quantity': item.qty,
                    'Price (PKR)': item.price,
                    'Subtotal (PKR)': item.price * item.qty
                })
        
        if items_data:
            df_items = pd.DataFrame(items_data)
            items_file = f"order_items_{timestamp}.csv"
            df_items.to_csv(items_file, index=False)
        
        print(f"\n✅ Database exported to CSV successfully!")
        print(f"📄 Files created:")
        print(f"   - {orders_file}")
        print(f"   - {items_file}")
        print(f"📦 Total Orders: {len(orders)}")
        print(f"📋 Total Items: {len(items_data)}\n")
        
    finally:
        db.close()


if __name__ == "__main__":
    import sys
    
    print("\n" + "=" * 80)
    print("📊 DATABASE EXPORT TOOL")
    print("=" * 80)
    
    print("\nChoose export format:")
    print("1. Excel (.xlsx) - Recommended")
    print("2. CSV (.csv)")
    print("3. Both")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice == "1":
        export_to_excel()
    elif choice == "2":
        export_to_csv()
    elif choice == "3":
        export_to_excel()
        export_to_csv()
    else:
        print("Invalid choice!")
