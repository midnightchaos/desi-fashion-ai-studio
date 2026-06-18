"""
Test script to verify image modification is working
Run this to diagnose issues with modifications
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("="*60)
print("Testing Image Modification Setup")
print("="*60)

# Test 1: Check PyTorch and CUDA
print("\n1. Checking PyTorch and CUDA...")
try:
    import torch
    print(f"   ✓ PyTorch installed: {torch.__version__}")
    print(f"   ✓ CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"   ✓ GPU: {torch.cuda.get_device_name(0)}")
        print(f"   ✓ VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
    else:
        print("   ⚠ No CUDA - will use CPU (VERY SLOW)")
except ImportError:
    print("   ✗ PyTorch not installed!")
    print("   Install with: pip install torch torchvision")
    sys.exit(1)

# Test 2: Check diffusers
print("\n2. Checking diffusers library...")
try:
    import diffusers
    print(f"   ✓ Diffusers installed: {diffusers.__version__}")
except ImportError:
    print("   ✗ Diffusers not installed!")
    print("   Install with: pip install diffusers transformers accelerate")
    sys.exit(1)

# Test 3: Check API initialization
print("\n3. Testing API initialization...")
try:
    from src.api.huggingface import HuggingFaceAPI
    api = HuggingFaceAPI()
    print(f"   ✓ API initialized")
    print(f"   ✓ Local GPU available: {api.has_local_gpu()}")
    print(f"   ✓ Using local mode: {api.use_local}")
except Exception as e:
    print(f"   ✗ Failed to initialize API: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Try loading a model
print("\n4. Testing model loading...")
print("   (This may take 10-15 minutes the first time - downloading ~6GB)")
print("   (Press Ctrl+C to skip if you want)")
try:
    from src.api.local_generator import get_generator
    generator = get_generator()
    success = generator.load_model("runwayml/stable-diffusion-v1-5")
    if success:
        print("   ✓ Model loaded successfully!")
    else:
        print("   ✗ Model failed to load")
except KeyboardInterrupt:
    print("\n   ⚠ Skipped model loading test")
except Exception as e:
    print(f"   ✗ Error loading model: {e}")
    import traceback
    traceback.print_exc()

# Test 5: Try a simple modification
print("\n5. Testing image modification...")
try:
    from PIL import Image
    
    # Create a simple test image
    test_img = Image.new('RGB', (512, 512), color='red')
    print("   Created test image (512x512 red)")
    
    print("   Attempting modification (this will take 20-60 seconds)...")
    result = api.modify_image_with_strength(
        test_img,
        "blue colored fabric, professional photography",
        strength=0.7
    )
    
    if result:
        print("   ✓ Modification successful!")
        result.save("test_modification_result.png")
        print("   ✓ Saved result to: test_modification_result.png")
        print("\n   Check the saved image - it should look different from red")
    else:
        print("   ✗ Modification returned None")
        
except KeyboardInterrupt:
    print("\n   ⚠ Test interrupted")
except Exception as e:
    print(f"   ✗ Modification failed: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("Testing complete!")
print("="*60)
print("\nIf all tests passed, modifications should work in the app.")
print("If any tests failed, check the error messages above.")
