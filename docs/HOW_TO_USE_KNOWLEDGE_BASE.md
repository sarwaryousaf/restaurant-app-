# 📚 How to Use restaurant_knowledge_base.json

## What is it?
`restaurant_knowledge_base.json` is a **data file** containing comprehensive information about your restaurant. It's not a program you "run" - instead, you **load and use** the data in your applications.

## 🚀 Quick Start - 3 Ways to Use It

### **Method 1: Run Demo Scripts**
I've created example scripts for you:

```bash
# Simple demo (recommended to start)
python demo_kb.py

# Detailed examples with all features
python use_knowledge_base.py

# Helper functions for chatbot
python kb_helper.py
```

### **Method 2: Use in Python Code**
```python
import json

# Load the knowledge base
with open('restaurant_knowledge_base.json', 'r', encoding='utf-8') as f:
    kb = json.load(f)

# Access restaurant info
print(kb['restaurant_info']['name'])  # "Crispy Nation"
print(kb['restaurant_info']['phone'])  # "+92-300-1234567"

# Get all menu items
for category in kb['menu']:
    print(f"Category: {category['category']}")
    for item in category['items']:
        print(f"  - {item['name']}: PKR {item['price']}")

# Find vegan items
vegan_items = []
for category in kb['menu']:
    for item in category['items']:
        if item.get('vegan', False):
            vegan_items.append(item['name'])

# Get FAQs
for faq_cat in kb['faqs']:
    print(f"Category: {faq_cat['category']}")
    for q in faq_cat['questions']:
        print(f"Q: {q['question']}")
        print(f"A: {q['answer']}")
```

### **Method 3: Integrate with Your API** (Best for Production)

Add to your `api.py`:

```python
# At the top of api.py
import json

# Load knowledge base
with open('restaurant_knowledge_base.json', 'r', encoding='utf-8') as f:
    KNOWLEDGE_BASE = json.load(f)

# Use in your chatbot endpoint
@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    user_input = request.message.lower()
    
    # Example: Answer dietary questions
    if "vegan" in user_input:
        vegan_items = []
        for cat in KNOWLEDGE_BASE['menu']:
            for item in cat['items']:
                if item.get('vegan', False):
                    vegan_items.append(item['name'])
        return {"response": f"Vegan options: {', '.join(vegan_items)}"}
    
    # Example: Answer hours question
    if "hours" in user_input or "open" in user_input:
        hours = KNOWLEDGE_BASE['restaurant_info']['hours']
        return {"response": f"We're open {hours['weekdays']} on weekdays, {hours['weekends']} on weekends"}
    
    # ... rest of your chatbot logic
```

## 📊 What's Inside the Knowledge Base?

### 1. **Restaurant Info**
- Name, tagline, location
- Contact: phone, email
- Hours: weekdays, weekends, holidays
- Facilities: WiFi, parking, seating

### 2. **Menu** (18 items across 6 categories)
- Burgers (4 items)
- Pizzas (4 items)
- Salads (3 items)
- Drinks (4 items)
- Sides (3 items)
- Desserts (2 items)

Each item includes:
- Price, description
- Calories, preparation time
- Dietary flags (vegan, vegetarian, gluten-free)
- Allergen information
- Spicy level
- Popularity indicator

### 3. **FAQs** (17 questions in 4 categories)
- Hours & Location
- Dietary & Allergens
- Payment & Pricing
- Orders & Delivery

### 4. **Policies**
- Delivery (fees, minimum order, radius)
- Refund (cancellation policy)
- Hygiene (certifications, practices)

### 5. **Promotions** (3 active offers)
- Burger Combo
- Pizza Party
- Weekday Lunch Special

### 6. **Contact Information**
- Phone, email
- Social media links
- Support hours

## 🎯 Common Use Cases

### Find items by dietary preference:
```python
# Vegetarian
vegetarian = [item for cat in kb['menu'] for item in cat['items'] if item.get('vegetarian')]

# Vegan
vegan = [item for cat in kb['menu'] for item in cat['items'] if item.get('vegan')]

# Gluten-free
gluten_free = [item for cat in kb['menu'] for item in cat['items'] if item.get('gluten_free')]
```

### Search by allergen:
```python
def find_items_without_allergen(allergen):
    safe_items = []
    for cat in kb['menu']:
        for item in cat['items']:
            if allergen not in item.get('allergens', []):
                safe_items.append(item['name'])
    return safe_items

# Example: Find dairy-free items
dairy_free = find_items_without_allergen('dairy')
```

### Get popular items:
```python
popular = [item for cat in kb['menu'] for item in cat['items'] if item.get('popular')]
```

### Answer customer questions:
```python
def search_faq(keyword):
    for faq_cat in kb['faqs']:
        for q in faq_cat['questions']:
            if keyword.lower() in q['question'].lower():
                return q['answer']
    return "Sorry, I don't have information about that."
```

## 🔧 Helper Scripts Created

1. **`demo_kb.py`** - Simple demonstration
2. **`use_knowledge_base.py`** - Comprehensive examples
3. **`kb_helper.py`** - Ready-to-use helper functions
4. **`validate_kb.py`** - Validate JSON structure

## ✅ Your API is Already Running!

Your FastAPI server (`uvicorn api:app --reload`) is running and can access this data anytime. You can enhance your chatbot by importing and using the knowledge base data.

## 🎓 Next Steps

1. **Test the demos**: Run `python demo_kb.py`
2. **Review helper functions**: Check `kb_helper.py`
3. **Integrate with chatbot**: Add knowledge base queries to your `/chat` endpoint in `api.py`
4. **Customize**: Add more items, FAQs, or promotions as needed

## 📝 Notes

- The file is **JSON format** - easy to read and edit
- **No installation needed** - just use Python's built-in `json` module
- **Already validated** - the file structure is correct and ready to use
- **Auto-reloads** - Your API server will pick up changes automatically
