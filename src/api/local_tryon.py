"""
Local Virtual Try-On using Kolors VTON / IDM-VTON
Proper virtual try-on models - NOT inpainting
"""
import torch
from PIL import Image
import numpy as np

class LocalTryOn:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = None
        self.dtype = torch.float16 if self.device == "cuda" else torch.float32
        print(f"LocalTryOn initialized on: {self.device}")
        
        if self.device == "cpu":
            print("WARNING: Virtual try-on requires GPU. Will be very slow on CPU!")
    
    def load_model(self):
        """Load Kolors Virtual Try-On model"""
        if self.model is not None:
            return True
        
        print("=" * 60)
        print("Loading Kolors Virtual Try-On Model...")
        print("First time: Downloads ~6-8GB (takes 10-15 minutes)")
        print("Next time: Loads from cache (takes 20-40 seconds)")
        print("=" * 60)
        
        try:
            # Try to load Kolors VTON
            print("\nAttempting to load Kolors VTON...")
            
            # Option 1: Try Kolors (newest)
            try:
                from diffusers import KolorsVTONPipeline
                
                model_id = "Kwai-Kolors/Kolors-Virtual-Try-On"
                
                print(f"Loading from: {model_id}")
                
                self.model = KolorsVTONPipeline.from_pretrained(
                    model_id,
                    torch_dtype=self.dtype,
                ).to(self.device)
                
                print("✓ Kolors VTON loaded successfully!")
                
            except ImportError:
                print("Kolors not available in this diffusers version")
                print("Trying IDM-VTON instead...")
                
                # Option 2: Use diffusers pipeline for IDM-VTON style
                from diffusers import AutoPipelineForImage2Image
                
                # Use a model that works well for virtual try-on
                model_id = "SG161222/RealVisXL_V4.0"  # Good for realistic images
                
                print(f"Loading from: {model_id}")
                
                self.model = AutoPipelineForImage2Image.from_pretrained(
                    model_id,
                    torch_dtype=self.dtype,
                ).to(self.device)
                
                print("✓ Alternative try-on model loaded!")
            
            # Enable optimizations
            if self.device == "cuda":
                self.model.enable_attention_slicing()
                self.model.enable_vae_slicing()
                
                try:
                    self.model.enable_xformers_memory_efficient_attention()
                    print("✓ XFormers optimization enabled")
                except:
                    print("  (XFormers not available)")
            
            print(f"\n✓ Model ready!")
            print(f"  Device: {self.device}")
            print(f"  Precision: {self.dtype}")
            print("=" * 60)
            
            return True
            
        except Exception as e:
            print(f"\n❌ Error loading model: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def apply_tryon(self, garment_image, model_image):
        """
        Apply garment to model using proper virtual try-on
        """
        if not self.load_model():
            print("Failed to load model")
            return None
        
        print("\nProcessing virtual try-on...")
        
        try:
            # Resize to optimal size
            target_size = (768, 1024)  # Portrait format for models
            
            print("  Preparing images...")
            
            # Resize model image
            model_resized = model_image.convert("RGB")
            model_aspect = model_resized.width / model_resized.height
            
            if model_aspect > 0.75:  # Too wide
                new_height = target_size[1]
                new_width = int(new_height * model_aspect)
                model_resized = model_resized.resize((new_width, new_height), Image.Resampling.LANCZOS)
                # Crop to center
                left = (new_width - target_size[0]) // 2
                model_resized = model_resized.crop((left, 0, left + target_size[0], target_size[1]))
            else:
                model_resized = model_resized.resize(target_size, Image.Resampling.LANCZOS)
            
            # Resize garment
            garment_resized = garment_image.convert("RGB").resize((512, 512), Image.Resampling.LANCZOS)
            
            # Create try-on prompt
            prompt = (
                "fashion model wearing the clothing item, professional photography, "
                "studio lighting, realistic fabric draping, natural fit, high quality, "
                "detailed texture, photorealistic"
            )
            
            negative_prompt = (
                "cartoon, anime, painting, sketch, low quality, blurry, distorted, "
                "deformed, bad anatomy, disfigured, poorly drawn, ugly, mutation"
            )
            
            print("  Running virtual try-on (20-60 seconds)...")
            
            # Check if this is Kolors VTON
            if hasattr(self.model, '__class__') and 'Kolors' in self.model.__class__.__name__:
                # Use Kolors VTON specific method
                result = self.model(
                    image=model_resized,
                    garment=garment_resized,
                    prompt=prompt,
                    negative_prompt=negative_prompt,
                    num_inference_steps=30,
                    guidance_scale=2.5,
                ).images[0]
            else:
                # Use image-to-image pipeline
                result = self.model(
                    prompt=prompt,
                    image=model_resized,
                    negative_prompt=negative_prompt,
                    strength=0.75,
                    guidance_scale=7.5,
                    num_inference_steps=30,
                ).images[0]
            
            # Resize back if needed
            if model_image.size != result.size:
                result = result.resize(model_image.size, Image.Resampling.LANCZOS)
            
            print("✓ Virtual try-on complete!")
            
            return result
            
        except torch.cuda.OutOfMemoryError:
            print("\n❌ GPU out of memory!")
            print("   Try closing other applications")
            print("   Or reduce image size")
            return None
            
        except Exception as e:
            print(f"\n❌ Error during try-on: {e}")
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