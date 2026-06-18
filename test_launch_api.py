"""
Simple test script to verify the launch functionality
"""
import requests
import json

print("=" * 60)
print("  Testing FashionAI Studio Launch")
print("=" * 60)
print()

# Test 1: Check API health
print("1. Checking API server health...")
try:
    response = requests.get('http://localhost:5000/api/health')
    data = response.json()
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(data, indent=2)}")
    if data.get('status') == 'ok':
        print("   ✓ API server is running")
    else:
        print("   ✗ API server returned unexpected response")
except Exception as e:
    print(f"   ✗ Cannot connect to API server: {e}")
    print("   Make sure Flask server is running: python api_server.py")
    exit(1)

print()

# Test 2: Try to launch studio
print("2. Attempting to launch FashionAI Studio...")
try:
    response = requests.post('http://localhost:5000/api/launch-studio')
    data = response.json()
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(data, indent=2)}")
    
    if data.get('success'):
        print("   ✓ Launch command sent successfully")
        print(f"   Process ID: {data.get('pid')}")
        print()
        print("   Check if the Python window appeared!")
        print("   If not, check the Flask server terminal for errors.")
    else:
        print("   ✗ Launch failed!")
        print(f"   Error: {data.get('error')}")
        if 'traceback' in data:
            print(f"\n   Traceback:\n{data.get('traceback')}")
except Exception as e:
    print(f"   ✗ Request failed: {e}")

print()
print("=" * 60)
