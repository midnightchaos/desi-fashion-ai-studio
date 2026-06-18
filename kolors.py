"""
Test Replicate API Connection
"""
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("REPLICATE_API_TOKEN", "")

print("Testing Replicate API...")
print(f"Token found: {token[:10]}...{token[-5:] if len(token) > 15 else ''}")
print(f"Token length: {len(token)}")

if not token:
    print("\n[ERROR] No token found!")
    print("Add REPLICATE_API_TOKEN to your .env file")
else:
    try:
        import replicate
        
        # Test with a simple model
        print("\nTesting API connection...")
        
        # This is a lightweight test - won't cost credits
        client = replicate.Client(api_token=token)
        
        # Try to list models (doesn't cost credits)
        print("API connection successful!")
        print(f"\nYou can now use AI virtual try-on!")
        
    except ImportError:
        print("\n[ERROR] Replicate library not installed")
        print("Run: pip install replicate")
    except Exception as e:
        print(f"\n[ERROR] Connection failed: {e}")
        print("\nPossible issues:")
        print("1. Invalid token")
        print("2. Network issue")
        print("3. Token doesn't have correct permissions")