"""
Chatbot Service - Information-only mode (no ordering)
"""
from typing import Dict
from app.services.knowledge_base import kb_service
from app.utils.logging import get_logger

logger = get_logger(__name__)



class ChatbotService:
    """Service for chatbot logic - information assistant only"""
    
    def __init__(self):
        self.kb = kb_service
    

    def get_intent(self, user_input: str) -> str:
        """Detect user intent from input"""
        user_input = user_input.lower()
        
        # Redirect order attempts to main UI
        if any(word in user_input for word in ["order", "buy", "purchase", "want", "get", "have"]) and not any(word in user_input for word in ["status", "track", "how", "can", "do", "where"]):
            return "redirect_to_order"
        
        # Ingredients queries
        if any(word in user_input for word in ["ingredient", "contain", "made of", "what's in", "whats in", "inside"]):
            return "show_ingredients"

        # Dietary queries
        if "vegan" in user_input:
            return "vegan_options"
        elif "vegetarian" in user_input:
            return "vegetarian_options"
        elif "gluten" in user_input or "gluten-free" in user_input:
            return "gluten_free_options"
        elif "allergen" in user_input or "allergy" in user_input or "allergic" in user_input:
            return "allergen_info"
        
        # Promotions and deals
        elif "promo" in user_input or "deal" in user_input or "offer" in user_input or "discount" in user_input:
            return "show_promotions"
        
        # Restaurant info
        elif "hours" in user_input or "open" in user_input or "close" in user_input:
            return "restaurant_hours"
        elif "location" in user_input or "address" in user_input or ("where" in user_input and "order" not in user_input) or "located" in user_input:
            return "restaurant_location"
        elif "delivery" in user_input and "track" not in user_input:
            return "delivery_info"
        elif "phone" in user_input or "contact" in user_input or "call" in user_input or "email" in user_input:
            return "contact_info"
        elif "about" in user_input:
             return "general_info"
        
        # Menu queries
        elif any(word in user_input for word in ["menu", "food", "list", "items"]):
            return "show_menu"
        elif any(word in user_input for word in ["category", "categories"]):
            return "show_categories"
        elif "recommend" in user_input or "popular" in user_input or "best" in user_input:
            return "show_popular"
        
        # Track order
        elif "track" in user_input or "status" in user_input:
            return "track_order"
        
        # Greetings
        elif any(word in user_input for word in ["hi", "hello", "hey", "start", "good morning", "good evening"]):
            return "greet"
        
        # Help
        elif "help" in user_input:
            return "help"
        
        else:
            return "fallback"
    
    def generate_response(self, intent: str, user_input: str = "") -> str:
        """Generate response based on intent"""
        
        # Redirect ordering attempts
        if intent == "redirect_to_order":
            return "🛒 **To place an order**, please use our main ordering page. I'm here to act as your concierge to answer questions about our menu, ingredients, and services. Is there anything specific you'd like to know?"
        
        # Greetings
        elif intent == "greet":
            info = self.kb.get_restaurant_info()
            if info:
                return f"👋 **Welcome to {info['name']}!**\n\n{info['tagline']}\n\nI am your virtual assistant. I can help you with:\n• Menu Details & Ingredients\n• Dietary References\n• Restaurant Information\n\nHow can I accept assist you today?"
            return "Hello! Welcome to Crispy Nation. How can I help you today?"
        
        # Help
        elif intent == "help":
            return """**Here's what I can do for you:**

📋 **Menu & Ingredients**: Ask "What's in the Classic Burger?" or "Show me the menu".
🥗 **Dietary Needs**: Aks about vegan, vegetarian, or gluten-free options.
📍 **Restaurant Info**: Ask about locations, hours, or delivery policies.
❓ **General Questions**: Ask me anything about our restaurant!

To place an order, please navigate to the active Menu page."""
        
        # Ingredients
        elif intent == "show_ingredients":
            found = False
            # Fix: Access menu directly from loaded KB dict
            menu = self.kb.knowledge_base.get('menu', [])
            
            target_item = None
            # Basic partial match
            user_input_lower = user_input.lower()
            
            # Helper to find item
            for category in menu:
                for item in category['items']:
                    if item['name'].lower() in user_input_lower:
                        target_item = item
                        break
                if target_item: break
            
            if target_item:
                ingredients_list = ", ".join(target_item.get('ingredients', ['Information unavailable']))
                return f"🥣 **Ingredients for {target_item['name']}**:\n{ingredients_list}.\n\nContains: {', '.join(target_item.get('allergens', [])) if target_item.get('allergens') else 'No common allergens listed'}."
            
            return "Could you please specify which item's ingredients you would like to know? For example: 'ingredients of Classic Burger'."

        # Dietary queries
        elif intent == "vegan_options":
            vegan_items = self.kb.get_dietary_items('vegan')
            if vegan_items:
                return f"🌱 **Vegan Options**:\n" + "\n".join([f"• {item}" for item in vegan_items])
            return "I apologize, but I couldn't find specific vegan items at the moment."
        
        elif intent == "vegetarian_options":
            veg_items = self.kb.get_dietary_items('vegetarian')
            if veg_items:
                return f"🥗 **Vegetarian Options**:\n" + "\n".join([f"• {item}" for item in veg_items])
            return "I apologize, but I couldn't find specific vegetarian items at the moment."
        
        elif intent == "gluten_free_options":
            gf_items = self.kb.get_dietary_items('gluten_free')
            if gf_items:
                return f"🌾 **Gluten-Free Options**:\n" + "\n".join([f"• {item}" for item in gf_items])
            return "We have limited gluten-free options. Please check our menu descriptions."
        
        elif intent == "allergen_info":
            return "⚠️ **Allergen Information**: All our menu items have detailed allergen listings. We track gluten, dairy, eggs, and soy. Please ask about a specific item for more details."
        
        # Promotions
        elif intent == "show_promotions":
            promos = self.kb.get_promotions()
            if promos:
                response = "🎉 **Current Promotions**:\n\n"
                for promo in promos:
                    response += f"• **{promo['name']}**: {promo['description']}"
                    if 'savings' in promo:
                        response += f" (Save PKR {promo['savings']})"
                    elif 'discount_percentage' in promo:
                        response += f" ({promo['discount_percentage']}% OFF)"
                    response += "\n"
                return response
            return "We don't have any specific promotions running right now, but our everyday prices offer great value!"
        
        # Restaurant info
        elif intent == "restaurant_hours":
            hours = self.kb.get_restaurant_info('hours')
            if hours:
                return f"⏰ **Operating Hours**:\n• Weekdays: {hours['weekdays']}\n• Weekends: {hours['weekends']}\n• Note: {hours['special']}"
            return "Our standard hours are 11 AM - 10 PM."
        
        elif intent == "restaurant_location":
            info = self.kb.get_restaurant_info()
            if info:
                return f"📍 **Our Location**:\n{info['location']}, {info['city']}.\n\n🚗 Parking is available!"
            return "We are located at 123 Digital Ave."
        
        elif intent == "delivery_info":
            delivery = self.kb.get_policy('delivery')
            if delivery:
                return f"🚚 **Delivery Service**:\n• Area: {delivery['delivery_radius_km']} km radius\n• Time: {delivery['estimated_time']}\n• Fee: PKR {delivery['delivery_fee']} (Free over PKR {delivery['free_delivery_threshold']})"
            return "Yes, we offer delivery! Please check our main page for zone details."
        
        elif intent == "contact_info":
            info = self.kb.get_restaurant_info()
            if info:
                return f"📞 **Contact Us**:\n• Phone: {info['phone']}\n• Email: {info['email']}"
            return "You can reach us by phone or email."

        elif intent == "general_info":
             info = self.kb.get_restaurant_info()
             if info:
                 return f"**About {info['name']}**\n{info['description']}\n\nOur philosophy: *{info['tagline']}*."
             return "We are a premier dining establishment."
        
        # Menu
        elif intent == "show_menu":
            categories = self.kb.get_categories()
            if categories:
                return f"📋 **Our Menu Categories**:\n" + "\n".join([f"• {c}" for c in categories]) + "\n\nNavigate to our Menu page to view all items and prices."
            return "We serve Burgers, Pizzas, Pasta, and more!"
        
        elif intent == "show_categories":
            categories = self.kb.get_categories()
            if categories:
                return f"We serve: {', '.join(categories)}."
            return "We have a wide variety of dishes."

        elif intent == "show_popular":
             # Need logic to find popular items
            popular = []
            for category in self.kb.knowledge_base.get('menu', []):
                for item in category['items']:
                    if item.get('popular'):
                        popular.append(item['name'])
            
            if popular:
                 # Random 5
                import random
                selected = random.sample(popular, min(5, len(popular)))
                return f"🌟 **Popular Choices**:\n" + "\n".join([f"• {item}" for item in selected])
            return "Our Classic Burger is a crowd favorite!"
        
        # Track order
        elif intent == "track_order":
            return "📦 **Order Tracking**: Please visit the 'My Orders' section on the main page to track your real-time status."
        
        # Fallback - Deep Search
        else:
            # 1. Search FAQs
            faq_answer = self.kb.search_faqs(user_input)
            if faq_answer:
                return f"💡 {faq_answer}"
            
            # 2. Search Item Descriptions (Broad Search)
            user_tokens = user_input.lower().split()
            best_match_item = None
            max_matches = 0
            
            for category in self.kb.knowledge_base.get('menu', []):
                for item in category['items']:
                    matches = sum(1 for token in user_tokens if token in item['description'].lower() or token in item['name'].lower())
                    if matches > max_matches:
                        max_matches = matches
                        best_match_item = item
            
            if best_match_item and max_matches >= 2: # Threshold to avoid noise
                 return f"It sounds like you might be interested in our **{best_match_item['name']}**.\n\n{best_match_item['description']}\nPrice: {best_match_item['currency']} {best_match_item['price']}"

            return "I apologize, I didn't verify distinct keyword in your question. I can help with Menu, Ingredients, Hours, Location, Policies, and Allergens. Could you please rephrase?"


# Global instance
chatbot_service = ChatbotService()
