"""
Test script for WeShopAI Virtual Try-On API
"""
import os
import sys

# Add project root to path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from src.api.vton_api import VTONAPI
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    api = VTONAPI()
    try:
        print("Testing connection to WeShopAI Space...")
        client = api.get_client()
        print("✅ Connection successful!")
        return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_connection()
