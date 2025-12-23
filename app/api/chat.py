"""
Chat/Chatbot API endpoints
"""
from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse
from app.services import chatbot_service, order_service

router = APIRouter(prefix="", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    """Handle chat messages"""
    user_input = request.message
    user_id = request.user_id
    intent = chatbot_service.get_intent(user_input)
    
    cart = order_service.get_user_cart(user_id)
    response = ""
    
    # Handle ordering intents
    if intent == "take_order":
        found = False
        menu = order_service.get_menu()
        for key, item in menu.items():
            if key in user_input.lower() or item['name'].lower() in user_input.lower():
                order_service.add_to_cart(user_id, key)
                response = f"Added {item['name']} to your cart. Anything else?"
                found = True
                break
        if not found:
            response = "I didn't catch which item you wanted."
    
    elif intent == "confirm_order":
        if not cart:
            response = "Your cart is empty."
        else:
            import random
            total = sum(item['price'] for item in cart)
            order_id = random.randint(1000, 9999)
            
            new_order = {
                "order_id": order_id,
                "items": cart[:],
                "total_amount": total,
                "status": "Pending",
                "user_detail": f"Web User {user_id}"
            }
            order_service.orders_db.append(new_order)
            order_service.clear_cart(user_id)
            response = f"Order confirmed! Order ID: #{order_id}. Total: PKR {total}. Ready in 15 mins."
    
    elif intent == "cancel_order":
        if cart:
            order_service.clear_cart(user_id)
            response = "I've cleared your current cart."
        else:
            response = "You don't have an active cart to cancel."
    
    elif intent == "track_order":
        import re
        match = re.search(r'#?(\d{4})', user_input)
        if match:
            oid = int(match.group(1))
            found_order = order_service.get_order(oid)
            if found_order:
                response = f"Order #{oid} is currently: {found_order['status']}"
            else:
                response = f"Order #{oid} not found."
        else:
            response = "Please provide your Order ID (e.g., #1234)."
    
    elif intent == "show_menu":
        menu = order_service.get_menu()
        response = "Here is our menu:\\n"
        for key, item in menu.items():
            response += f"- {item['name']} (PKR {item['price']})\\n"
    
    elif intent == "show_item_details":
        found = False
        menu = order_service.get_menu()
        for key, item in menu.items():
            if key in user_input.lower() or item['name'].lower() in user_input.lower():
                response = f"{item['name']}: {item['description']} - PKR {item['price']}"
                found = True
                break
        if not found:
            response = "Which item would you like to know about?"
    
    else:
        # Use chatbot service for other intents
        response = chatbot_service.generate_response(intent, user_input)
    
    return ChatResponse(response=response)
