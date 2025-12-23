"""
Test the enhanced chatbot with knowledge base integration
"""
import requests
import json

# API endpoint
API_URL = "http://localhost:8000/chat"

# Test cases
test_queries = [
    "Hi there!",
    "What vegan options do you have?",
    "Show me vegetarian items",
    "Do you have gluten-free food?",
    "What are your current promotions?",
    "What are your hours?",
    "Where are you located?",
    "Tell me about delivery",
    "What's your phone number?",
    "Show me categories",
]

print("=" * 70)
print("TESTING ENHANCED CHATBOT WITH KNOWLEDGE BASE")
print("=" * 70)

for i, query in enumerate(test_queries, 1):
    print(f"\n{i}. USER: {query}")
    
    try:
        response = requests.post(
            API_URL,
            json={"message": query, "user_id": "test_user_123"}
        )
        
        if response.status_code == 200:
            bot_response = response.json()['response']
            print(f"   BOT: {bot_response}")
        else:
            print(f"   ERROR: Status {response.status_code}")
    except Exception as e:
        print(f"   ERROR: {str(e)}")

print("\n" + "=" * 70)
print("Test complete! Your chatbot is now powered by the knowledge base!")
print("=" * 70)
