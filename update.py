"""
Final update - uses official Hugging Face client library
"""
import subprocess
import sys

print("Installing huggingface_hub library...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "huggingface_hub"])

print("\nUpdating files...")

# Update requirements.txt
with open("requirements.txt", "w", encoding="utf-8") as f:
    f.write("""customtkinter>=5.2.0
Pillow>=10.0.0
requests>=2.31.0
python-dotenv>=1.0.0
numpy>=1.24.0
huggingface_hub>=0.20.0
""")

# Update src/api/huggingface.py
hf_api = '''"""
HuggingFace API Client - Using official client
"""
from huggingface_hub import InferenceClient
from PIL import Image
import io
import os
from dotenv import load_dotenv

load_dotenv()

class HuggingFaceAPI:
    def __init__(self):
        self.api_token = os.getenv("HF_API_TOKEN", "")
        if self.api_token:
            self.client = InferenceClient(token=self.api_token)
        else:
            self.client = None
        
    def generate_from_sketch(self, sketch_image, prompt, model="black-forest-labs/FLUX.1-schnell"):
        """
        Generate design from text prompt
        """
        if not self.client:
            print("Error: No API token configured")
            return None
        
        # Enhanced prompt for fashion
        full_prompt = f"fashion design: {prompt}, professional sketch, detailed clothing, haute couture, elegant"
        
        try:
            print(f"Generating with {model}...")
            print(f"Prompt: {full_prompt}")
            
            # Use text_to_image
            image = self.client.text_to_image(
                prompt=full_prompt,
                model=model
            )
            
            print("Generation successful!")
            return image
            
        except Exception as e:
            error_msg = str(e)
            print(f"Error: {error_msg}")
            
            if "loading" in error_msg.lower() or "503" in error_msg:
                print("Model is loading. Wait 20-30 seconds and try again.")
            
            return None
    
    def test_connection(self):
        """Test API connection"""
        if not self.api_token:
            return False
        
        try:
            # Test with whoami
            from huggingface_hub import whoami
            info = whoami(token=self.api_token)
            return True
        except:
            return False
'''

with open("src/api/huggingface.py", "w", encoding="utf-8") as f:
    f.write(hf_api)

# Update test_api.py
test_api = '''"""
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
        print("\\nTesting connection...")
        info = whoami(token=api_token)
        print(f"[OK] Connected successfully!")
        print(f"     User: {info.get('name', 'Unknown')}")
        return True
    except Exception as e:
        print(f"[ERROR] Connection failed: {e}")
        return False

def test_generation():
    """Test image generation"""
    print("\\n" + "=" * 60)
    print("Testing Image Generation")
    print("=" * 60)
    
    api_token = os.getenv("HF_API_TOKEN", "")
    client = InferenceClient(token=api_token)
    
    model = "black-forest-labs/FLUX.1-schnell"
    prompt = "elegant red evening dress, fashion design, professional, haute couture"
    
    try:
        print(f"\\nModel: {model}")
        print(f"Prompt: {prompt}")
        print("This may take 20-60 seconds...\\n")
        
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
            print("\\n[INFO] Model is loading (first time use)")
            print("       Wait 30-60 seconds and try again")
        
        return False

def main():
    print("\\nFashionAI Studio - API Test\\n")
    
    if not test_api_connection():
        print("\\n[ERROR] Cannot proceed without valid connection")
        return
    
    print("\\nUsing FLUX.1-schnell (fast and free)")
    response = input("\\nTest image generation? (y/n): ")
    
    if response.lower() == "y":
        success = test_generation()
        
        if success:
            print("\\n" + "=" * 60)
            print("[SUCCESS] ALL TESTS PASSED!")
            print("=" * 60)
            print("\\nReady to run the app!")
            print("Command: python -m src.main")
        else:
            print("\\n[INFO] If model is loading, wait and try again")

if __name__ == "__main__":
    main()
'''

with open("test_api.py", "w", encoding="utf-8") as f:
    f.write(test_api)

print("\n" + "=" * 60)
print("UPDATE COMPLETE!")
print("=" * 60)
print("\nNow run: python test_api.py")