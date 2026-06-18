"""
HuggingFace API Client - CLEANED VERSION (No Replicate)
Simplified to use only HuggingFace and Kolors VTON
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


class HuggingFaceAPI:
    def __init__(self):
        self.api_token = os.getenv("HF_API_TOKEN", "")
        
        if self.api_token:
            self.client = InferenceClient(token=self.api_token)
        else:
            self.client = None
        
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
        
        status = []
        if self.api_token: status.append("HuggingFace: Yes")
        if self.kolors: status.append("Kolors VTON: Yes")
        if self.local_tryon: status.append("Local GPU: Yes")
        
        print(f"API initialized - {', '.join(status)}")
    
    def has_local_gpu(self):
        """Check if local GPU try-on is available"""
        return bool(self.local_tryon)
        
    def generate_from_sketch(self, sketch_image, prompt, model="black-forest-labs/FLUX.1-schnell"):
        """Generate design from text prompt"""
        if not self.client:
            print("Error: No API token configured")
            return None
        
        full_prompt = f"fashion design: {prompt}, professional sketch, detailed clothing, haute couture, elegant"
        
        try:
            print(f"Generating with {model}...")
            print(f"Prompt: {full_prompt}")
            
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
        """
        Quick preview overlay mode (FREE)
        """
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
    
    def modify_with_prompt(self, image, modification_prompt, model="black-forest-labs/FLUX.1-schnell"):
        """Modify image based on text instruction"""
        if not self.client:
            print("Error: No API token configured")
            return None
        
        try:
            print(f"Modifying with prompt: {modification_prompt}")
            
            modified_image = self.client.text_to_image(
                prompt=modification_prompt,
                model=model
            )
            
            print("Modification successful!")
            return modified_image
            
        except Exception as e:
            print(f"Error modifying: {e}")
            return None
    
    def change_color(self, image, color_name, original_prompt):
        """Change the color of the garment"""
        new_prompt = f"{original_prompt}, in {color_name} color, vibrant, professional fashion photography"
        return self.modify_with_prompt(image, new_prompt)
    
    def add_texture(self, image, texture_type, original_prompt):
        """Add texture to the garment"""
        new_prompt = f"{original_prompt}, with {texture_type} texture, detailed fabric, professional"
        return self.modify_with_prompt(image, new_prompt)
    
    def add_pattern(self, image, pattern_type, original_prompt):
        """Add pattern to the garment"""
        new_prompt = f"{original_prompt}, with {pattern_type} pattern, detailed, fashionable"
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
