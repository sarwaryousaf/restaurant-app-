import json
import os
import random

def add_ingredients():
    file_path = "data/restaurant_knowledge_base.json"
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Simple mapping of keywords to ingredients for demo purposes
    # followed by some generic ingredients if description doesn't help
    common_ingredients = {
        "burger": ["Beef Patty", "Lettuce", "Tomato", "Bun", "Secret Sauce"],
        "cheese": ["Cheddar Cheese", "Swiss Cheese", "Mozzarella"],
        "chicken": ["Grilled Chicken Breast", "Spices"],
        "pizza": ["Pizza Dough", "Tomato Sauce", "Mozzarella Cheese", "Oregano"],
        "salad": ["Romaine Lettuce", "Croutons", "Olive Oil"],
        "pasta": ["Pasta", "Olive Oil", "Garlic"],
        "fries": ["Potatoes", "Salt", "Vegetable Oil"],
        "soda": ["Carbonated Water", "High Fructose Corn Syrup", "Flavoring"],
        "coffee": ["Coffee Beans", "Water", "Milk (optional)"]
    }

    for category in data.get("menu", []):
        for item in category.get("items", []):
            # Generate ingredients based on name/desc keywords
            ingredients = set()
            
            text = (item['name'] + " " + item['description']).lower()
            
            # Extract from common mapping
            for key, vals in common_ingredients.items():
                if key in text:
                    ingredients.update(vals)
            
            # Add specific things mentioned in description
            desc_words = item['description'].replace(',', '').split()
            potential_ingredients = ["mushroom", "bacon", "onion", "pepper", "olive", "tomato", "spinach", "egg", "milk", "cream", "chocolate", "vanilla", "strawberry", "mango", "apple", "cinnamon"]
            
            for word in desc_words:
                cleaned = word.lower().strip('.')
                if cleaned in potential_ingredients:
                    ingredients.add(cleaned.capitalize())
            
            # Fallback if empty
            if not ingredients:
                ingredients.add("Secret Family Recipe Ingredients")
            
            # Sort and list
            item['ingredients'] = sorted(list(ingredients))
            print(f"Updated {item['name']} with ingredients: {item['ingredients']}")

    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    
    print("Successfully added ingredients to knowledge base.")

if __name__ == "__main__":
    add_ingredients()
