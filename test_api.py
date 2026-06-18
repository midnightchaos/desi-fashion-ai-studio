"""
Test HuggingFace API - Using official client
"""
import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient, whoami

load_dotenv()

def test_api_connection():
    """Test API connection"""
    print("=" * 60)
    print("Testing HuggingFace API Connection")
    print("=" * 60)
    
    api_token = os.getenv("HF_API_TOKEN", "")
    
    if not api_token:
        print("[ERROR] No API token found!")
        return False
    
    print(f"[OK] Token found: {api_token[:10]}...{api_token[-5:]}")
    
    try:
        print("\nTesting connection...")
        info = whoami(token=api_token)
        print(f"[OK] Connected successfully!")
        print(f"     User: {info.get('name', 'Unknown')}")
        return True
    except Exception as e:
        print(f"[ERROR] Connection failed: {e}")
        return False

def test_generation():
    """Test image generation"""
    print("\n" + "=" * 60)
    print("Testing Image Generation")
    print("=" * 60)
    
    api_token = os.getenv("HF_API_TOKEN", "")
    client = InferenceClient(token=api_token)
    
    model = "black-forest-labs/FLUX.1-schnell"
    prompt = "elegant red evening dress, fashion design, professional, haute couture"
    
    try:
        print(f"\nModel: {model}")
        print(f"Prompt: {prompt}")
        print("This may take 20-60 seconds...\n")
        
        image = client.text_to_image(
            prompt=prompt,
            model=model
        )
        
        image.save("test_output.png")
        print(f"[OK] Generation successful!")
        print(f"     Image size: {image.size}")
        print(f"     Saved as: test_output.png")
        return True
        
    except Exception as e:
        error_msg = str(e)
        print(f"[ERROR] {error_msg}")
        
        if "loading" in error_msg.lower():
            print("\n[INFO] Model is loading (first time use)")
            print("       Wait 30-60 seconds and try again")
        
        return False

def main():
    print("\nFashionAI Studio - API Test\n")
    
    if not test_api_connection():
        print("\n[ERROR] Cannot proceed without valid connection")
        return
    
    print("\nUsing FLUX.1-schnell (fast and free)")
    response = input("\nTest image generation? (y/n): ")
    
    if response.lower() == "y":
        success = test_generation()
        
        if success:
            print("\n" + "=" * 60)
            print("[SUCCESS] ALL TESTS PASSED!")
            print("=" * 60)
            print("\nReady to run the app!")
            print("Command: python -m src.main")
        else:
            print("\n[INFO] If model is loading, wait and try again")

if __name__ == "__main__":
    main()
