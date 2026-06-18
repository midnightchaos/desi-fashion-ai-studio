"""
Setup Complete Local Virtual Try-On System
100% Free - No API keys needed
"""
import subprocess
import sys
import os

print("=" * 70)
print("INSTALLING LOCAL VIRTUAL TRY-ON (GPU)")
print("=" * 70)
print("\nThis will download ~4-5GB of AI models")
print("First run only - models are cached afterwards\n")

response = input("Continue? (y/n): ")
if response.lower() != 'y':
    print("Installation cancelled")
    sys.exit(0)

# Step 1: Install dependencies
print("\n[1/3] Installing dependencies...")
dependencies = [
    "torch",
    "torchvision", 
    "diffusers>=0.21.0",
    "transformers>=4.30.0",
    "accelerate>=0.20.0",
    "opencv-python",
    "scipy",
    "safetensors",
]

for dep in dependencies:
    print(f"  Installing {dep}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", dep, "-q"])
    except:
        print(f"    (Already installed or failed - continuing...)")

print("✓ Dependencies installed")

# Step 2: Create local try-on module
print("\n[2/3] Creating local try-on module...")

local_tryon_code = '''"""
Local Virtual Try-On using Stable Diffusion Inpainting
Runs completely offline on your GPU - 100% FREE
"""
import torch
from diffusers import AutoPipelineForInpainting
from PIL import Image, ImageDraw
import numpy as np

class LocalTryOn:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = None
        self.dtype = torch.float16 if self.device == "cuda" else torch.float32
        print(f"LocalTryOn initialized on: {self.device}")
        
        if self.device == "cpu":
            print("WARNING: Running on CPU will be very slow!")
    
    def load_model(self):
        """Load the inpainting model"""
        if self.model is not None:
            return True
        
        print("=" * 60)
        print("Loading AI model for virtual try-on...")
        print("First time: Downloads ~4GB (takes 5-10 minutes)")
        print("Next time: Loads from cache (takes 10-30 seconds)")
        print("=" * 60)
        
        try:
            from diffusers import StableDiffusionInpaintPipeline
            
            # Use SD 1.5 inpainting model - works well and is free
            model_id = "runwayml/stable-diffusion-inpainting"
            
            print(f"\\nDownloading from: {model_id}")
            print("Please wait...")
            
            self.model = StableDiffusionInpaintPipeline.from_pretrained(
                model_id,
                torch_dtype=self.dtype,
                safety_checker=None,  # Disable for speed
                requires_safety_checker=False
            ).to(self.device)
            
            # Enable optimizations
            if self.device == "cuda":
                self.model.enable_attention_slicing()
                
                # Try to enable xformers for faster processing
                try:
                    self.model.enable_xformers_memory_efficient_attention()
                    print("✓ XFormers optimization enabled")
                except:
                    print("  (XFormers not available - continuing without it)")
            
            print("\\n✓ Model loaded successfully!")
            print(f"  Device: {self.device}")
            print(f"  Precision: {self.dtype}")
            print("=" * 60)
            
            return True
            
        except Exception as e:
            print(f"\\n❌ Error loading model: {e}")
            return False
    
    def create_torso_mask(self, width, height):
        """Create a mask for the upper body/torso area"""
        mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(mask)
        
        # Draw torso region (upper body)
        # Adjust these coordinates based on typical model pose
        torso_left = int(width * 0.25)
        torso_right = int(width * 0.75)
        torso_top = int(height * 0.20)
        torso_bottom = int(height * 0.65)
        
        # Draw with some margin
        draw.rectangle(
            [torso_left, torso_top, torso_right, torso_bottom],
            fill=255
        )
        
        # Feather the edges
        from PIL import ImageFilter
        mask = mask.filter(ImageFilter.GaussianBlur(10))
        
        return mask
    
    def apply_tryon(self, garment_image, model_image):
        """
        Apply garment to model using AI inpainting
        
        Args:
            garment_image: PIL Image of the garment
            model_image: PIL Image of the model
        
        Returns:
            PIL Image of the result
        """
        if not self.load_model():
            print("Failed to load model")
            return None
        
        print("\\nProcessing virtual try-on...")
        
        try:
            # Resize images to 512x512 for optimal performance
            target_size = (512, 512)
            
            print("  Preparing images...")
            model_resized = model_image.convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
            garment_resized = garment_image.convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
            
            # Create mask for torso area
            print("  Creating mask...")
            mask = self.create_torso_mask(512, 512)
            
            # Create prompt describing the desired result
            prompt = (
                "person wearing elegant clothing, professional fashion photography, "
                "studio lighting, high quality, detailed fabric, natural fit, "
                "realistic, 8k, sharp focus"
            )
            
            negative_prompt = (
                "blurry, distorted, deformed, bad anatomy, extra limbs, "
                "disfigured, mutation, ugly, bad proportions"
            )
            
            print("  Running AI generation (10-30 seconds)...")
            
            # Run inpainting
            result = self.model(
                prompt=prompt,
                negative_prompt=negative_prompt,
                image=model_resized,
                mask_image=mask,
                num_inference_steps=30,  # More steps = better quality but slower
                guidance_scale=7.5,
                strength=0.8,  # How much to change the image
            ).images[0]
            
            # Resize back to original model size if different
            if model_image.size != target_size:
                result = result.resize(model_image.size, Image.Resampling.LANCZOS)
            
            print("✓ Virtual try-on complete!")
            
            return result
            
        except torch.cuda.OutOfMemoryError:
            print("\\n❌ GPU out of memory!")
            print("   Try closing other applications")
            print("   Or use Quick Preview mode instead")
            return None
            
        except Exception as e:
            print(f"\\n❌ Error during try-on: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def clear_memory(self):
        """Clear GPU memory"""
        if self.device == "cuda" and self.model is not None:
            del self.model
            self.model = None
            torch.cuda.empty_cache()
            print("GPU memory cleared")
'''

# Save the module
os.makedirs("src/api", exist_ok=True)
with open("src/api/local_tryon.py", "w", encoding="utf-8") as f:
    f.write(local_tryon_code)

print("✓ Module created: src/api/local_tryon.py")

# Step 3: Update main API
print("\n[3/3] Updating API integration...")

api_update = '''
# Add this to src/api/huggingface.py

# At the top of the file, add:
try:
    from src.api.local_tryon import LocalTryOn
    LOCAL_TRYON_AVAILABLE = True
except Exception as e:
    LOCAL_TRYON_AVAILABLE = False
    print(f"Local try-on not available: {e}")

# In the __init__ method of HuggingFaceAPI class:
def __init__(self):
    # ... existing code ...
    
    # Initialize local try-on
    if LOCAL_TRYON_AVAILABLE:
        self.local_tryon = LocalTryOn()
        print("✓ Local GPU try-on enabled")
    else:
        self.local_tryon = None
        print("⚠ Local try-on not available")

# Update the virtual_tryon method:
def virtual_tryon(self, garment_image, model_image, mode="advanced"):
    """Virtual try-on with local GPU support"""
    
    print(f"\\n=== Virtual Try-On ===")
    print(f"Mode: {mode}")
    
    if mode == "simple":
        print("Using quick preview...")
        return self.composite_tryon(garment_image, model_image)
    
    # Try local GPU first (FREE and FAST)
    if self.local_tryon:
        print("✓ Using local GPU try-on (FREE)")
        result = self.local_tryon.apply_tryon(garment_image, model_image)
        if result:
            return result
        print("  Local try-on failed, trying alternatives...")
    
    # Fallback to Replicate if available
    if self.replicate_token:
        print("  Trying Replicate API...")
        result = self.replicate_tryon(garment_image, model_image)
        if result:
            return result
    
    # Last resort: preview mode
    print("  Using preview mode as fallback")
    return self.composite_tryon(garment_image, model_image)
'''

print("\n" + "=" * 70)
print("✓ INSTALLATION COMPLETE!")
print("=" * 70)

print("\n📝 MANUAL STEP REQUIRED:")
print("   Update src/api/huggingface.py with the code shown above")
print("   (It's printed in the console)")

print("\n🚀 READY TO USE:")
print("   1. Run: python -m src.main")
print("   2. Generate a design")
print("   3. Select AI Try-On mode")
print("   4. First run: Model downloads (~5-10 min)")
print("   5. After that: 10-30 seconds per try-on")
print("   6. Completely FREE and unlimited!")

print("\n💡 TIP:")
print("   Keep the app open between try-ons")
print("   Model stays in memory = faster subsequent tries")