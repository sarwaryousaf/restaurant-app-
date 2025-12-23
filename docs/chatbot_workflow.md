# Restaurant Chatbot User Workflow

This document outlines the step-by-step interaction flow between the user and the restaurant chatbot.

## 1. Bot Greeting
- **Trigger**: User opens the chat or sends a start command.
- **Action**: Bot displays a welcome message.
- **Example**: "Welcome to Crispy Nation! How can I help you today?"

## 2. User Question
- **Trigger**: User types a message.
- **Action**: System receives the input string.
- **Example**: "Show me the menu" or "I want to order a burger".

## 3. Bot Detects Intent
- **Action**: NLP/Logic analyzes the user input to determine the intent.
- **Possible Intents**: `show_menu`, `place_order`, `cancel_order`, `track_order`, `fallback`.

## 4. Scenario: Menu Request
- **Intent**: `show_menu`
- **Step 4a**: Bot fetches menu data from `menu.json` or Database.
- **Step 4b**: Bot formats the list of items and prices.
- **Step 4c**: Bot replies to the user.
- **Example Reply**: "Here is our menu: Burger ($10), Pizza ($12)..."

## 5. Scenario: Place Order
- **Intent**: `place_order` (e.g., "Order a burger")
- **Step 5a**: Bot identifies the item (e.g., "Burger") and quantity.
- **Step 5b**: Bot calculates the total price.
- **Step 5c**: Bot saves the order to the `orders` database table with status 'Pending'.
- **Step 5d**: Bot replies with confirmation and Order ID.
- **Example Reply**: "Order placed! Your Order ID is #1234. Total: $10."

## 6. Scenario: Cancel Order
- **Intent**: `cancel_order` (e.g., "Cancel order #1234")
- **Step 6a**: Bot extracts the Order ID from the input.
- **Step 6b**: Bot queries the database to find the order.
- **Step 6c**: Bot updates the order status to 'Cancelled' in the database.
- **Step 6d**: Bot confirms the cancellation to the user.
- **Example Reply**: "Order #1234 has been successfully cancelled."

## 7. Scenario: Track Order
- **Intent**: `track_order` (e.g., "Where is my order #1234?")
- **Step 7a**: Bot extracts the Order ID.
- **Step 7b**: Bot queries the database for the current status of that ID.
- **Step 7c**: Bot replies with the status.
- **Example Reply**: "Order #1234 is currently: Preparing."
