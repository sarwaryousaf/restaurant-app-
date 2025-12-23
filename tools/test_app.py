"""
Test script to verify the modular application structure
"""
import sys

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from app import create_app, settings
        print(f"✓ Main app imports successful")
        print(f"  App: {settings.app_name} v{settings.app_version}")
        
        from app.database import init_db, check_db_health
        print(f"✓ Database module imports successful")
        
        from app.services import order_service, chatbot_service, kb_service
        print(f"✓ Services module imports successful")
        
        from app.models import Order, OrderCreate, ChatRequest
        print(f"✓ Models module imports successful")
        
        from app.utils import get_logger, AppException
        print(f"✓ Utils module imports successful")
        
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False


def test_database():
    """Test database initialization"""
    print("\nTesting database...")
    try:
        from app.database import init_db, check_db_health
        
        init_db()
        print(f"✓ Database initialized")
        
        healthy = check_db_health()
        print(f"✓ Database health check: {'PASS' if healthy else 'FAIL'}")
        
        return healthy
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False


def test_services():
    """Test services"""
    print("\nTesting services...")
    try:
        from app.services import order_service, chatbot_service, kb_service
        
        menu = order_service.get_menu()
        print(f"✓ Order service loaded - {len(menu)} menu items")
        
        categories = kb_service.get_categories()
        print(f"✓ Knowledge base service loaded - {len(categories)} categories")
        
        intent = chatbot_service.get_intent("hello")
        print(f"✓ Chatbot service loaded - detected intent: {intent}")
        
        return True
    except Exception as e:
        print(f"✗ Services test failed: {e}")
        return False


def test_app_creation():
    """Test app creation"""
    print("\nTesting app creation...")
    try:
        from app import create_app
        
        app = create_app()
        print(f"✓ App created successfully")
        print(f"  Title: {app.title}")
        print(f"  Version: {app.version}")
        
        return True
    except Exception as e:
        print(f"✗ App creation failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("MODULAR APPLICATION VERIFICATION")
    print("=" * 60)
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Database", test_database()))
    results.append(("Services", test_services()))
    results.append(("App Creation", test_app_creation()))
    
    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{name:20} {status}")
    
    all_passed = all(result for _, result in results)
    
    print("=" * 60)
    if all_passed:
        print("✓ ALL TESTS PASSED - Application is properly modularized!")
    else:
        print("✗ SOME TESTS FAILED - Please review errors above")
    print("=" * 60)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
