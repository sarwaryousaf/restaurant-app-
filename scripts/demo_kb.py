"""
Quick demo: How to use restaurant_knowledge_base.json
"""
import json

# Load the knowledge base
with open('restaurant_knowledge_base.json', 'r', encoding='utf-8') as f:
    kb = json.load(f)

print("✓ Knowledge Base Loaded Successfully!\n")

# Example 1: Get restaurant info
print("1. Restaurant Info:")
print(f"   {kb['restaurant_info']['name']} - {kb['restaurant_info']['tagline']}")
print(f"   Phone: {kb['restaurant_info']['phone']}\n")

# Example 2: Count items
total_items = sum(len(cat['items']) for cat in kb['menu'])
print(f"2. Menu: {len(kb['menu'])} categories, {total_items} items\n")

# Example 3: Find vegan items
vegan_items = []
for category in kb['menu']:
    for item in category['items']:
        if item.get('vegan', False):
            vegan_items.append(item['name'])
print(f"3. Vegan Options: {', '.join(vegan_items)}\n")

# Example 4: Show promotions
print("4. Promotions:")
for promo in kb['promotions']:
    print(f"   - {promo['name']}: {promo['description']}")

print("\n✓ Demo complete!")
