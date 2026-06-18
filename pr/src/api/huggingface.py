"""
HuggingFace API Client - With LOCAL GPU Generation
Falls back to local GPU generation when API fails - completely FREE and unlimited!
"""
from huggingface_hub import InferenceClient
from PIL import Image, ImageFilter, ImageDraw
import io
import os
from dotenv import load_dotenv

load_dotenv()

# Try to import Kolors VTON
try:
    from src.api.kolors_tryon import KolorsTryOn
    KOLORS_AVAILABLE = True
except Exception as e:
    KOLORS_AVAILABLE = False
    print(f"Kolors not available: {e}")

# Try to import local try-on (backup)
try:
    from src.api.local_tryon import LocalTryOn
    LOCAL_TRYON_AVAILABLE = True
except Exception as e:
    LOCAL_TRYON_AVAILABLE = False
    print(f"Local try-on not available: {e}")

# Try to import local generator
try:
    from src.api.local_generator import get_generator
    LOCAL_GENERATOR_AVAILABLE = True
except Exception as e:
    LOCAL_GENERATOR_AVAILABLE = False
    print(f"Local generator not available: {e}")

# Try to import advanced modifier
try:
    from src.api.advanced_modifier import get_modifier
    ADVANCED_MODIFIER_AVAILABLE = True
except Exception as e:
    ADVANCED_MODIFIER_AVAILABLE = False
    print(f"Advanced modifier not available: {e}")


class HuggingFaceAPI:
    # API models (have usage limits)
    API_MODELS = [
        "black-forest-labs/FLUX.1-schnell",
        "stabilityai/stable-diffusion-xl-base-1.0",
        "runwayml/stable-diffusion-v1-5",
        "prompthero/openjourney",
    ]
    
    # Local models (unlimited, requires GPU)
    LOCAL_MODELS = [
        "stabilityai/stable-diffusion-xl-base-1.0",
        "runwayml/stable-diffusion-v1-5",
        "stabilityai/sdxl-turbo",
    ]
    
    def __init__(self):
        self.api_token = os.getenv("HF_API_TOKEN", "")
        
        if self.api_token:
            self.client = InferenceClient(token=self.api_token)
        else:
            self.client = None
        
        # Default to local generation if available
        self.use_local = LOCAL_GENERATOR_AVAILABLE
        self.current_model = self.LOCAL_MODELS[0] if self.use_local else self.API_MODELS[0]
        
        # Initialize Kolors VTON (BEST - proper virtual try-on)
        if KOLORS_AVAILABLE:
            try:
                self.kolors = KolorsTryOn()
                print("✓ Kolors VTON enabled (BEST quality)")
            except Exception as e:
                print(f"⚠ Could not initialize Kolors: {e}")
                self.kolors = None
        else:
            self.kolors = None
        
        # Initialize local try-on as backup
        if LOCAL_TRYON_AVAILABLE:
            self.local_tryon = LocalTryOn()
            print("✓ Local GPU try-on enabled (backup)")
        else:
            self.local_tryon = None
        
        # Initialize local generator
        if LOCAL_GENERATOR_AVAILABLE:
            self.local_generator = get_generator()
            print("✓ Local GPU generation enabled (unlimited!)")
        else:
            self.local_generator = None
        
        # Initialize advanced modifier (for accurate color changes)
        if ADVANCED_MODIFIER_AVAILABLE:
            self.advanced_modifier = get_modifier()
            print("✓ Advanced modifier enabled (ACCURATE color changes!)")
        else:
            self.advanced_modifier = None
        
        status = []
        if self.api_token: status.append("HuggingFace API: Yes")
        if self.kolors: status.append("Kolors VTON: Yes")
        if self.local_tryon: status.append("Local Try-On: Yes")
        if self.local_generator: status.append("Local Generation: Yes (UNLIMITED)")
        status.append(f"Mode: {'LOCAL GPU' if self.use_local else 'API'}")
        
        print(f"API initialized - {', '.join(status)}")
    
    def has_local_gpu(self):
        """Check if local GPU generation is available"""
        return LOCAL_GENERATOR_AVAILABLE
    
    def set_mode(self, use_local=True):
        """Switch between local GPU and API mode"""
        if use_local and not LOCAL_GENERATOR_AVAILABLE:
            print("⚠ Local generation not available, staying in API mode")
            return False
        
        self.use_local = use_local
        mode = "LOCAL GPU (unlimited)" if use_local else "API (limited)"
        print(f"✓ Switched to {mode} mode")
        return True
    
    def set_model(self, model_name):
        """Switch to a different model"""
        self.current_model = model_name
        print(f"✓ Switched to model: {model_name}")
    
    def generate_from_sketch(self, sketch_image, prompt, model=None):
        """Generate design from text prompt - tries LOCAL GPU first, then API"""
        use_model = model if model else self.current_model
        
        full_prompt = f"fashion design: {prompt}, professional sketch, detailed clothing, haute couture, elegant, high quality, 4k"
        
        # Priority 1: Try LOCAL GPU generation (UNLIMITED!)
        if self.use_local and LOCAL_GENERATOR_AVAILABLE:
            print(f"\n{'='*60}")
            print("🚀 Using LOCAL GPU Generation (UNLIMITED, FREE!)")
            print(f"{'='*60}")
            
            try:
                result = self.local_generator.generate(
                    prompt=full_prompt,
                    num_steps=30,
                    guidance_scale=7.5,
                    width=768,
                    height=768
                )
                
                if result:
                    print("✓ Local generation successful!")
                    return result
                else:
                    print("✗ Local generation failed, trying API...")
                    
            except Exception as e:
                print(f"✗ Local generation error: {e}")
                print("Falling back to API...")
        
        # Priority 2: Try API models (has limits)
        if self.client:
            print(f"\n{'='*60}")
            print("🌐 Using HuggingFace API (has usage limits)")
            print(f"{'='*60}")
            
            models_to_try = [use_model] + [m for m in self.API_MODELS if m != use_model]
            
            for model_name in models_to_try:
                try:
                    print(f"\nTrying {model_name}...")
                    
                    image = self.client.text_to_image(
                        prompt=full_prompt,
                        model=model_name
                    )
                    
                    print(f"✓ API generation successful with {model_name}!")
                    return image
                    
                except Exception as e:
                    error_msg = str(e)
                    print(f"✗ {model_name} failed: {error_msg}")
                    
                    if "402" in error_msg or "limit" in error_msg.lower():
                        print(f"  {model_name} has usage limits, trying next...")
                        continue
        
        # Nothing worked
        print("\n❌ All methods failed!")
        if not LOCAL_GENERATOR_AVAILABLE:
            print("💡 Install diffusers and torch for unlimited LOCAL GPU generation:")
            print("   pip install diffusers transformers accelerate torch")
        
        return None
    
    def virtual_tryon(self, garment_image, model_image, mode="advanced"):
        """
        Apply garment to model using virtual try-on
        Priority: Kolors > Local GPU > Preview
        """
        print(f"\n=== Virtual Try-On ===")
        print(f"Mode: {mode}")
        
        if mode == "simple":
            print("Using quick preview...")
            return self.composite_tryon(garment_image, model_image)
        
        # Priority 1: Kolors VTON (BEST - proper garment fitting)
        if self.kolors:
            print("✓ Using Kolors Virtual Try-On (BEST - proper garment fitting)")
            result = self.kolors.apply_tryon(garment_image, model_image)
            if result:
                return result
            print("  Kolors failed, trying alternatives...")
        
        # Priority 2: Local GPU
        if self.local_tryon:
            print("  Trying local GPU...")
            result = self.local_tryon.apply_tryon(garment_image, model_image)
            if result:
                return result
        
        # Priority 3: Preview mode (last resort)
        print("  Using preview mode as fallback")
        return self.composite_tryon(garment_image, model_image)
    
    def composite_tryon(self, garment_image, model_image):
        """Quick preview overlay mode (FREE)"""
        try:
            print("🎨 Creating quick preview overlay...")
            
            model_width, model_height = model_image.size
            
            garment_aspect = garment_image.width / garment_image.height
            target_width = int(model_width * 0.45)
            target_height = int(target_width / garment_aspect)
            
            if target_height > model_height * 0.6:
                target_height = int(model_height * 0.6)
                target_width = int(target_height * garment_aspect)
            
            garment_resized = garment_image.resize(
                (target_width, target_height),
                Image.Resampling.LANCZOS
            )
            
            result = model_image.copy().convert("RGBA")
            garment_rgba = garment_resized.convert("RGBA")
            
            mask = Image.new('L', garment_rgba.size, 0)
            draw = ImageDraw.Draw(mask)
            
            margin = 20
            draw.rectangle([
                margin, 
                margin, 
                garment_rgba.width - margin, 
                garment_rgba.height - margin
            ], fill=255)
            
            mask = mask.filter(ImageFilter.GaussianBlur(15))
            
            pixels = mask.load()
            for i in range(mask.width):
                for j in range(mask.height):
                    pixels[i, j] = int(pixels[i, j] * 0.51)
            
            garment_rgba.putalpha(mask)
            
            x_pos = (model_width - target_width) // 2
            y_pos = int(model_height * 0.18)
            
            result.paste(garment_rgba, (x_pos, y_pos), garment_rgba)
            
            draw_result = ImageDraw.Draw(result)
            try:
                from PIL import ImageFont
                font = ImageFont.truetype("arial.ttf", 30)
            except:
                font = None
            
            watermark_text = "PREVIEW MODE"
            text_x = 10
            text_y = model_height - 40
            
            draw_result.text((text_x + 2, text_y + 2), watermark_text, fill=(0, 0, 0, 100), font=font)
            draw_result.text((text_x, text_y), watermark_text, fill=(255, 255, 255, 180), font=font)
            
            print("✓ Quick preview created")
            return result.convert("RGB")
            
        except Exception as e:
            print(f"❌ Composite error: {e}")
            return model_image
    
    def modify_with_prompt(self, image, modification_prompt, model=None):
        """Modify image based on text instruction"""
        # Try local first, then API
        if self.use_local and LOCAL_GENERATOR_AVAILABLE:
            try:
                return self.local_generator.generate(
                    prompt=modification_prompt,
                    num_steps=30,
                    guidance_scale=7.5
                )
            except Exception as e:
                print(f"Local modification failed: {e}")
        
        # Fall back to API
        if not self.client:
            return None
        
        try:
            return self.client.text_to_image(
                prompt=modification_prompt,
                model=model or self.current_model
            )
        except Exception as e:
            print(f"API modification failed: {e}")
            return None
    
    def change_color(self, image, color_name, original_prompt="", method="direct"):
        """
        Change the color of the garment with method selection
        
        Methods:
        - "direct": Fast & accurate (instant, recommended for simple color changes)
        - "ai": AI-based with InstructPix2Pix (20-30s, creative, best for complex changes)
        - "auto": Automatically choose best available method
        """
        print(f"\n{'='*60}")
        print(f"🎨 Color Change to {color_name} (method: {method})")
        print(f"{'='*60}")
        
        # Priority 1: Use advanced modifier with selected method
        if ADVANCED_MODIFIER_AVAILABLE and self.advanced_modifier:
            try:
                result = self.advanced_modifier.change_color_smart(
                    image, 
                    color_name,
                    original_prompt=original_prompt,
                    method=method
                )
                print("✓ Color change successful!")
                return result
            except Exception as e:
                print(f"⚠ Advanced modifier failed: {e}")
                print("  Trying fallback method...")
                import traceback
                traceback.print_exc()
        
        # Priority 2: Fallback to img2img (less accurate)
        print("⚠ Using img2img fallback (less accurate)")
        new_prompt = f"{original_prompt}, entire garment in solid {color_name} color, uniform {color_name}, vibrant {color_name} fabric, monochrome {color_name}, professional fashion photography, high quality"
        return self.modify_image_with_strength(image, new_prompt, strength=0.95)
    
    def add_texture(self, image, texture_type, original_prompt):
        """Add texture to the garment"""
        new_prompt = f"{original_prompt}, with {texture_type} texture, detailed fabric, professional, high quality"
        return self.modify_with_prompt(image, new_prompt)
    
    def add_pattern(self, image, pattern_type, original_prompt):
        """Add pattern to the garment"""
        new_prompt = f"{original_prompt}, with {pattern_type} pattern, detailed, fashionable, high quality"
        return self.modify_with_prompt(image, new_prompt)
    
    def test_connection(self):
        """Test API connection"""
        if not self.api_token:
            return False
        
        try:
            from huggingface_hub import whoami
            info = whoami(token=self.api_token)
            return True
        except:
            return False
    
    def modify_image_with_strength(self, image, prompt, strength=0.7):
        """Modify image using image-to-image (accurate modifications)"""
        # Priority 1: Local GPU img2img (BEST for accurate modifications)
        if self.use_local and LOCAL_GENERATOR_AVAILABLE:
            print(f"\n{'='*60}")
            print("🎨 Using LOCAL GPU Image-to-Image (ACCURATE)")
            print(f"{'='*60}")
            
            try:
                result = self.local_generator.modify_image(
                    image=image,
                    prompt=prompt,
                    strength=strength,
                    num_steps=30,
                    guidance_scale=7.5
                )
                
                if result:
                    print("✓ Local img2img successful!")
                    return result
                else:
                    print("✗ Local img2img failed")
                    
            except Exception as e:
                print(f"✗ Local img2img error: {e}")
        
        # Priority 2: Fall back to text-to-image (less accurate)
        print("\n⚠ Using text-to-image as fallback (less accurate)")
        return self.modify_with_prompt(image, prompt)
    
    def get_available_models(self):
        """Get list of available models"""
        if self.use_local:
            return self.LOCAL_MODELS.copy()
        else:
            return self.API_MODELS.copy()
