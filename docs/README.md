# How to Run the Restaurant Chatbot System

This guide explains how to run the Chatbot, Backend API, and Dashboard together.

## Prerequisites
Ensure you have Python installed. Install the required dependencies:
```bash
pip install fastapi uvicorn requests
```

## Step 1: Start the Backend API
The API serves the dashboard and handles order data.
1. Open a terminal.
2. Navigate to the project directory: `cd d:\resturant-app`
3. Run the server:
   ```bash
   uvicorn api:app --reload
   ```
   *The server will start at `http://127.0.0.1:8000`*

## Step 2: Open the Dashboard
1. Open your web browser.
2. Go to: [http://127.0.0.1:8000/dashboard](http://127.0.0.1:8000/dashboard)
3. You will see the admin panel. Initially, "Pending" orders might be 0.

## Step 3: Open the Customer Chat UI
1. Open a new tab in your browser.
2. Go to: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
3. You can chat with the bot to place orders directly from the web!

## Step 4: Run the CLI Chatbot (Optional)
1. Open a **new** terminal window.
2. Navigate to the project directory: `cd d:\resturant-app`
3. Run the chatbot:
   ```bash
   python main.py
   ```

## Step 5: Test the Connection
1. In the Web Chat or CLI, place an order:
   - Type `order burger`
   - Type `confirm`
2. The Chatbot will say "Order confirmed!".
3. **Refresh the Dashboard page** in your browser.
4. You should see the "Pending" count increase and the Pie Chart update!

## Architecture
- **main.py**: CLI Chatbot. Sends POST requests to `http://127.0.0.1:8000/orders`.
- **api.py**: FastAPI Server. Receives orders, stores them in memory, and serves `dashboard.html`.
- **dashboard.html**: Frontend. Fetches stats from `/api/dashboard-stats` and renders charts.
