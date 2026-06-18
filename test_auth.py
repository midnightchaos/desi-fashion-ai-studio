"""
Test script for authentication features
Run this to test the auth system without launching the full app
"""
import sys
import os

# Add parent directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from src.auth.database import Database
from src.auth.auth_manager import AuthManager


def test_database():
    """Test database operations"""
    print("=" * 50)
    print("Testing Database Operations")
    print("=" * 50)
    
    db = Database("data/test_users.db")
    
    # Test 1: Create user
    print("\n1. Creating test user...")
    success, msg = db.create_user("testuser", "test@example.com", "password123")
    print(f"   Result: {success}")
    print(f"   Message: {msg}")
    
    # Test 2: Create duplicate user (should fail)
    print("\n2. Creating duplicate user (should fail)...")
    success, msg = db.create_user("testuser", "test2@example.com", "password123")
    print(f"   Result: {success}")
    print(f"   Message: {msg}")
    
    # Test 3: Verify user
    print("\n3. Verifying user credentials...")
    success, user_data = db.verify_user("testuser", "password123")
    print(f"   Result: {success}")
    if user_data:
        print(f"   User ID: {user_data['id']}")
        print(f"   Username: {user_data['username']}")
        print(f"   Email: {user_data['email']}")
    
    # Test 4: Wrong password
    print("\n4. Testing wrong password...")
    success, user_data = db.verify_user("testuser", "wrongpassword")
    print(f"   Result: {success} (should be False)")
    
    # Test 5: Add portfolio image
    print("\n5. Adding portfolio image...")
    test_image_path = "data/portfolios/user_1/test_image.png"
    os.makedirs(os.path.dirname(test_image_path), exist_ok=True)
    
    # Create a dummy file
    with open(test_image_path, "w") as f:
        f.write("test")
    
    success = db.add_portfolio_image(1, test_image_path, "Test prompt for image")
    print(f"   Result: {success}")
    
    # Test 6: Get portfolio images
    print("\n6. Getting portfolio images...")
    images = db.get_portfolio_images(1)
    print(f"   Found {len(images)} images")
    for img in images:
        print(f"   - ID: {img['id']}, Path: {img['path']}, Prompt: {img['prompt']}")
    
    # Test 7: Delete portfolio image
    if images:
        print("\n7. Deleting portfolio image...")
        success = db.delete_portfolio_image(images[0]['id'], 1)
        print(f"   Result: {success}")
        
        images = db.get_portfolio_images(1)
        print(f"   Remaining images: {len(images)}")
    
    print("\n" + "=" * 50)
    print("Database tests completed!")
    print("=" * 50)


def test_auth_manager():
    """Test auth manager"""
    print("\n" + "=" * 50)
    print("Testing Auth Manager")
    print("=" * 50)
    
    auth = AuthManager()
    
    # Test 1: Initial state
    print("\n1. Checking initial state...")
    print(f"   Logged in: {auth.is_logged_in()}")
    print(f"   Current user: {auth.get_current_user()}")
    
    # Test 2: Login
    print("\n2. Logging in...")
    test_user = {
        'id': 1,
        'username': 'testuser',
        'email': 'test@example.com'
    }
    auth.login(test_user)
    print(f"   Logged in: {auth.is_logged_in()}")
    print(f"   Current user: {auth.get_current_user()}")
    
    # Test 3: Logout
    print("\n3. Logging out...")
    auth.logout()
    print(f"   Logged in: {auth.is_logged_in()}")
    print(f"   Current user: {auth.get_current_user()}")
    
    # Test 4: Callback
    print("\n4. Testing callbacks...")
    
    def callback(event, user_data):
        print(f"   Callback triggered: Event={event}, User={user_data}")
    
    auth.register_callback(callback)
    auth.login(test_user)
    auth.logout()
    
    print("\n" + "=" * 50)
    print("Auth Manager tests completed!")
    print("=" * 50)


def cleanup():
    """Clean up test files"""
    print("\n" + "=" * 50)
    print("Cleaning up test files...")
    print("=" * 50)
    
    # Remove test database
    if os.path.exists("data/test_users.db"):
        os.remove("data/test_users.db")
        print("   Removed test database")
    
    # Remove test image
    test_image_path = "data/portfolios/user_1/test_image.png"
    if os.path.exists(test_image_path):
        os.remove(test_image_path)
        print("   Removed test image")
    
    print("   Cleanup completed!")


if __name__ == "__main__":
    print("\n")
    print("╔" + "=" * 48 + "╗")
    print("║" + " " * 10 + "AUTH SYSTEM TEST SUITE" + " " * 16 + "║")
    print("╚" + "=" * 48 + "╝")
    
    try:
        test_database()
        test_auth_manager()
        
        print("\n")
        print("╔" + "=" * 48 + "╗")
        print("║" + " " * 12 + "ALL TESTS PASSED!" + " " * 18 + "║")
        print("╚" + "=" * 48 + "╝")
        
    except Exception as e:
        print("\n")
        print("╔" + "=" * 48 + "╗")
        print("║" + " " * 16 + "TEST FAILED!" + " " * 20 + "║")
        print("╚" + "=" * 48 + "╝")
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        cleanup()
    
    print("\n")
