# Restaurant Admin Dashboard Design

## Layout Overview
The dashboard uses a clean, grid-based layout divided into three main sections: **Key Metrics**, **Analytics**, and **Data Management**.

### 1. Header
- **Left**: "Crispy Nation Admin" Logo/Title.
- **Right**: User Profile Icon, Logout Button.

### 2. Top Row: Key Metrics (Cards)
Four small rectangular cards displayed in a horizontal row to give an instant snapshot of performance.
- **Card 1: Total Orders** (e.g., "150 Today")
- **Card 2: Total Revenue** (e.g., "110,200")
- **Card 3: Pending Orders** (e.g., "5 Active")
- **Card 4: Delivered Orders** (e.g., "145 Completed")

### 3. Middle Row: Analytics (Charts)
Two large containers side-by-side.
- **Left Container: Order Status (Pie Chart)**
  - Visualizes the proportion of orders in different states (Pending, Preparing, Delivered, Cancelled).
- **Right Container: Daily Orders (Bar Chart)**
  - Shows the number of orders received per day for the last 7 days.

### 4. Bottom Row: Detailed Data (Tables)
Two sections, either side-by-side or stacked depending on screen width.
- **Section A: Recent Orders**
  - A table listing the last 10 orders.
  - Columns: Order ID, Customer Name, Items, Total, Status, Time.
  - Action: "View Details" button next to each row.
- **Section B: Menu Management**
  - A table listing all current menu items.
  - Columns: Item Name, Category, Price, Stock Status.
  - Action: "Edit" and "Delete" buttons next to each row. "Add New Item" button at the top.

## Visual Style
- **Colors**: Light background, white cards with soft shadows, primary color (e.g., Orange/Red) for action buttons.
- **Typography**: Clean sans-serif font (e.g., Inter or Roboto).
- **Responsiveness**: On mobile, columns stack vertically (Metrics -> Charts -> Tables).
