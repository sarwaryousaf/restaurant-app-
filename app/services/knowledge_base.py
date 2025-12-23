"""
Knowledge Base Service - Handles all knowledge base queries
"""
import json
from typing import List, Optional, Dict
from app.core.config import settings
from app.utils.logging import get_logger

logger = get_logger(__name__)



class KnowledgeBaseService:
    """Service for querying the restaurant knowledge base"""
    
    def __init__(self):
        self.knowledge_base = self._load_knowledge_base()
    
    def _load_knowledge_base(self) -> Optional[Dict]:
        """Load knowledge base from JSON file"""
        try:
            with open(settings.knowledge_base_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return None
    
    def search_menu(self, search_term: str) -> List[Dict]:
        """Search for menu items"""
        if not self.knowledge_base:
            return []
        
        results = []
        for category in self.knowledge_base['menu']:
            for item in category['items']:
                if search_term.lower() in item['name'].lower():
                    results.append({**item, 'category': category['category']})
        return results
    
    def get_dietary_items(self, diet_type: str) -> List[str]:
        """Get items by dietary preference (vegan, vegetarian, gluten_free)"""
        if not self.knowledge_base:
            return []
        
        items = []
        for category in self.knowledge_base['menu']:
            for item in category['items']:
                if item.get(diet_type, False):
                    items.append(f"{item['name']} (PKR {item['price']})")
        return items
    
    def search_faqs(self, keyword: str) -> Optional[str]:
        """Search FAQs for relevant answers"""
        if not self.knowledge_base:
            return None
        
        import string
        
        # Helper to clean text
        def clean_text(text):
            return text.lower().translate(str.maketrans("", "", string.punctuation)).split()

        input_words = set(clean_text(keyword))
        
        for faq_cat in self.knowledge_base['faqs']:
            for q in faq_cat['questions']:
                q_words = set(clean_text(q['question']))
                
                # count matches: exact match OR one is substring of other (e.g. "veg" in "vegetarian")
                matches = 0
                for iw in input_words:
                    if iw in q_words:
                        matches += 1
                        continue
                    # Check for partial matches (substrings of length >= 3)
                    for qw in q_words:
                        if len(iw) >= 3 and len(qw) >= 3 and (iw in qw or qw in iw):
                            matches += 1
                            break
                            
                # If good overlap
                if matches >= 2 or (matches >= 1 and len(q_words) < 4):
                     return q['answer']
                
                # Fallback to direct substring match (original phrase in question)
                if keyword.lower() in q['question'].lower():
                    return q['answer']
        return None
    
    def get_promotions(self) -> List[Dict]:
        """Get current promotions"""
        if not self.knowledge_base:
            return []
        return self.knowledge_base.get('promotions', [])
    
    def get_restaurant_info(self, key: Optional[str] = None):
        """Get restaurant information"""
        if not self.knowledge_base:
            return None
        
        info = self.knowledge_base.get('restaurant_info', {})
        if key:
            return info.get(key)
        return info
    
    def get_policy(self, policy_type: str):
        """Get specific policy (delivery, refund, hygiene)"""
        if not self.knowledge_base:
            return None
        return self.knowledge_base.get('policies', {}).get(policy_type)
    
    def get_categories(self) -> List[str]:
        """Get all menu categories"""
        if not self.knowledge_base:
            return []
        return [cat['category'] for cat in self.knowledge_base['menu']]


# Global instance
kb_service = KnowledgeBaseService()
