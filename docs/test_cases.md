# Restaurant Chatbot Test Cases

## 1. Menu Test
- **Test Name**: Verify Menu Display
- **Input**: "Show me the menu"
- **Expected Output**: A list of available items (Burger, Pizza, Salad, Soda) with their prices.

## 2. Order Test
- **Test Name**: Place a Valid Order
- **Input**: "I want to order a burger"
- **Expected Output**: "Added Classic Burger to your order. Anything else?"

## 3. Cancel Test
- **Test Name**: Cancel Active Order
- **Input**: "Cancel my order"
- **Expected Output**: "I've cleared your current order." (If an order was in progress)

## 4. Track Order Test
- **Test Name**: Track Existing Order
- **Input**: "Track order #123"
- **Expected Output**: "Order #123 is currently: [Status]" (e.g., Preparing, Delivered, or "Order #123 not found" if invalid).

## 5. Wrong Input Test
- **Test Name**: Handle Invalid Input
- **Input**: "What is the capital of France?"
- **Expected Output**: "I'm not sure I understand. You can ask for the menu, place an order, or check your order status."
