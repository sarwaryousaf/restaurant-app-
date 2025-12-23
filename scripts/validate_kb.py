import json

# Validate the knowledge base JSON
with open('restaurant_knowledge_base.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    
print("✓ JSON is valid!")
print(f"✓ Restaurant: {data['restaurant_info']['name']}")
print(f"✓ Menu categories: {len(data['menu'])}")
print(f"✓ Total menu items: {sum(len(cat['items']) for cat in data['menu'])}")
print(f"✓ FAQ categories: {len(data['faqs'])}")
print(f"✓ Total FAQs: {sum(len(cat['questions']) for cat in data['faqs'])}")
print(f"✓ Promotions: {len(data['promotions'])}")
