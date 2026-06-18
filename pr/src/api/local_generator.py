"""
Local GPU Image Generation - With Image-to-Image
Uses Stable Diffusion locally on your GPU - completely FREE and unlimited!
"""
import torch
from PIL import Image
import os

class LocalImageGenerator:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.dtype = torch.float16 if self.device == "cuda" else torch.float32
        self.pipe = None
        self.img2img_pipe = None
        
        print(f"LocalImageGenerator initialized on: {self.device}")
        
        if self.device == "cpu":
            print("⚠ Warning: Generation will be slow on CPU. GPU recommended!")
    
    def load_model(self, model_name="stabilityai/stable-diffusion-xl-base-1.0"):
        """Load Stable Diffusion model locally"""
        if self.pipe is not None:
            return True
        
        print("\n" + "=" * 60)
        print(f"Loading {model_name}...")
        print("First time: Downloads model (~6-7GB, takes 10-15 min)")
        print("Next time: Loads from cache (~20-30 seconds)")
        print("=" * 60)
        
        try:
            from diffusers import DiffusionPipeline, StableDiffusionXLPipeline, StableDiffusionPipeline
            
            # Choose pipeline based on model
            if "xl" in model_name.lower() or "sdxl" in model_name.lower():
                print("Loading SDXL pipeline...")
                self.pipe = StableDiffusionXLPipeline.from_pretrained(
                    model_name,
                    torch_dtype=self.dtype,
                    use_safetensors=True,
                    variant="fp16" if self.device == "cuda" else None
                )
            else:
                print("Loading SD pipeline...")
                self.pipe = StableDiffusionPipeline.from_pretrained(
                    model_name,
                    torch_dtype=self.dtype,
                    use_safetensors=True,
                )
            
            self.pipe = self.pipe.to(self.device)
            
            # Enable optimizations for GPU
            if self.device == "cuda":
                print("Enabling GPU optimizations...")
                self.pipe.enable_attention_slicing()
                self.pipe.enable_vae_slicing()
                
                try:
                    self.pipe.enable_xformers_memory_efficient_attention()
                    print("✓ XFormers optimization enabled")
                except:
                    print("  (XFormers not available - install for faster generation)")
                
                try:
                    # Try model CPU offload for lower VRAM usage
                    self.pipe.enable_model_cpu_offload()
                    print("✓ Model CPU offload enabled (lower VRAM usage)")
                except:
                    pass
            
            print(f"\n✓ Model loaded successfully!")
            print(f"  Device: {self.device}")
            print(f"  Precision: {self.dtype}")
            print("=" * 60 + "\n")
            
            return True
            
        except Exception as e:
            print(f"\n❌ Error loading model: {e}")
            print("\nTrying smaller SD 1.5 model as fallback...")
            
            try:
                # Fallback to smaller model
                from diffusers import StableDiffusionPipeline
                
                self.pipe = StableDiffusionPipeline.from_pretrained(
                    "runwayml/stable-diffusion-v1-5",
                    torch_dtype=self.dtype,
                )
                self.pipe = self.pipe.to(self.device)
                
                if self.device == "cuda":
                    self.pipe.enable_attention_slicing()
                    self.pipe.enable_vae_slicing()
                
                print("✓ Fallback model loaded (SD 1.5)")
                return True
                
            except Exception as e2:
                print(f"❌ Fallback also failed: {e2}")
                return False
    
    def load_img2img_model(self):
        """Load image-to-image pipeline"""
        if self.img2img_pipe is not None:
            return True
        
        # If we have txt2img pipe, convert it
        if self.pipe is None:
            if not self.load_model():
                return False
        
        try:
            from diffusers import StableDiffusionXLImg2ImgPipeline, StableDiffusionImg2ImgPipeline
            
            print("Loading image-to-image pipeline...")
            
            # Check which model type we have
            if "xl" in str(type(self.pipe)).lower():
                # Convert SDXL to img2img
                self.img2img_pipe = StableDiffusionXLImg2ImgPipeline(
                    vae=self.pipe.vae,
                    text_encoder=self.pipe.text_encoder,
                    text_encoder_2=self.pipe.text_encoder_2,
                    tokenizer=self.pipe.tokenizer,
                    tokenizer_2=self.pipe.tokenizer_2,
                    unet=self.pipe.unet,
                    scheduler=self.pipe.scheduler,
                )
            else:
                # Convert SD 1.5 to img2img
                self.img2img_pipe = StableDiffusionImg2ImgPipeline(
                    vae=self.pipe.vae,
                    text_encoder=self.pipe.text_encoder,
                    tokenizer=self.pipe.tokenizer,
                    unet=self.pipe.unet,
                    scheduler=self.pipe.scheduler,
                    safety_checker=self.pipe.safety_checker if hasattr(self.pipe, 'safety_checker') else None,
                    feature_extractor=self.pipe.feature_extractor if hasattr(self.pipe, 'feature_extractor') else None,
                )
            
            self.img2img_pipe = self.img2img_pipe.to(self.device)
            
            if self.device == "cuda":
                self.img2img_pipe.enable_attention_slicing()
                self.img2img_pipe.enable_vae_slicing()
            
            print("✓ Image-to-image pipeline ready!")
            return True
            
        except Exception as e:
            print(f"❌ Error loading img2img pipeline: {e}")
            return False
    
    def generate(self, prompt, negative_prompt=None, num_steps=10, guidance_scale=7.5, width=512, height=512):
        """Generate image from text prompt"""
        if not self.load_model():
            print("Failed to load model")
            return None
        
        if negative_prompt is None:
            negative_prompt = (
                "low quality, blurry, distorted, deformed, ugly, bad anatomy, "
                "disfigured, poorly drawn, mutation, cartoon, anime, sketch"
            )
        
        print(f"\n🎨 Generating image...")
        print(f"   Prompt: {prompt[:80]}...")
        print(f"   Steps: {num_steps}, Guidance: {guidance_scale}")
        print(f"   This will take 20-60 seconds...")
        
        try:
            # Generate
            result = self.pipe(
                prompt=prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=num_steps,
                guidance_scale=guidance_scale,
                width=width,
                height=height,
            ).images[0]
            
            print("✓ Generation complete!\n")
            return result
            
        except torch.cuda.OutOfMemoryError:
            print("\n❌ GPU out of memory!")
            print("   Trying with reduced resolution...")
            
            try:
                # Try with smaller size
                result = self.pipe(
                    prompt=prompt,
                    negative_prompt=negative_prompt,
                    num_inference_steps=num_steps,
                    guidance_scale=guidance_scale,
                    width=min(width, 512),
                    height=min(height, 512),
                ).images[0]
                
                print("✓ Generation complete (reduced size)\n")
                return result
                
            except Exception as e2:
                print(f"❌ Still failed: {e2}")
                return None
                
        except Exception as e:
            print(f"\n❌ Error during generation: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def modify_image(self, image, prompt, strength=0.9, negative_prompt=None, num_steps=10, guidance_scale=9.5):
        """Modify an existing image (image-to-image)"""
        if not self.load_img2img_model():
            print("Failed to load img2img model")
            return None
        
        if negative_prompt is None:
            negative_prompt = (
                "low quality, blurry, distorted, deformed, ugly, bad anatomy, "
                "disfigured, poorly drawn, mutation"
            )
        
        print(f"\n🔧 Modifying image...")
        print(f"   Prompt: {prompt[:80]}...")
        print(f"   Strength: {strength} (0=keep original, 1=completely new)")
        print(f"   Steps: {num_steps}")
        print(f"   This will take 20-60 seconds...")
        
        try:
            # Ensure image is RGB
            if image.mode != "RGB":
                image = image.convert("RGB")
            
            # Resize if needed (optimal size for SDXL is 1024x1024, SD 1.5 is 512x512)
            max_size = 768
            if max(image.size) > max_size:
                image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                print(f"   Resized to {image.size}")
            
            # Modify
            result = self.img2img_pipe(
                prompt=prompt,
                image=image,
                negative_prompt=negative_prompt,
                strength=strength,
                num_inference_steps=num_steps,
                guidance_scale=guidance_scale,
            ).images[0]
            
            print("✓ Modification complete!\n")
            return result
            
        except torch.cuda.OutOfMemoryError:
            print("\n❌ GPU out of memory!")
            print("   Try reducing image size or using lower strength")
            return None
            
        except Exception as e:
            print(f"\n❌ Error during modification: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def clear_memory(self):
        """Clear GPU memory"""
        if self.device == "cuda":
            if self.pipe is not None:
                del self.pipe
                self.pipe = None
            if self.img2img_pipe is not None:
                del self.img2img_pipe
                self.img2img_pipe = None
            torch.cuda.empty_cache()
            print("GPU memory cleared")


# Global instance
_generator = None

def get_generator():
    """Get or create global generator instance"""
    global _generator
    if _generator is None:
        _generator = LocalImageGenerator()
    return _generator
