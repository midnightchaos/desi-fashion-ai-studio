"""
Advanced Image Modifications with ControlNet and Direct Processing
Provides ACCURATE color changes and modifications
"""
import numpy as np
from PIL import Image, ImageEnhance, ImageColor
import cv2

class AdvancedModifier:
    def __init__(self):
        self.controlnet_available = False
        self.setup_controlnet()
    
    def setup_controlnet(self):
        """Try to load ControlNet for structure-preserving modifications"""
        try:
            from diffusers import StableDiffusionControlNetPipeline, ControlNetModel
            import torch
            
            print("Loading ControlNet for accurate modifications...")
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            self.dtype = torch.float16 if self.device == "cuda" else torch.float32
            
            # Load ControlNet (for structure preservation)
            controlnet = ControlNetModel.from_pretrained(
                "lllyasviel/control_v11p_sd15_canny",
                torch_dtype=self.dtype
            )
            
            self.controlnet_pipe = StableDiffusionControlNetPipeline.from_pretrained(
                "runwayml/stable-diffusion-v1-5",
                controlnet=controlnet,
                torch_dtype=self.dtype,
                safety_checker=None
            )
            
            self.controlnet_pipe = self.controlnet_pipe.to(self.device)
            
            if self.device == "cuda":
                self.controlnet_pipe.enable_attention_slicing()
                self.controlnet_pipe.enable_vae_slicing()
            
            self.controlnet_available = True
            print("✓ ControlNet loaded - structure-preserving edits enabled!")
            
        except Exception as e:
            print(f"ControlNet not available: {e}")
            print("Will use direct image processing instead")
            self.controlnet_available = False
        
        # Load InstructPix2Pix for AI-based editing
        self.instruct_pix2pix_available = False
        try:
            from diffusers import StableDiffusionInstructPix2PixPipeline
            import torch
            
            print("Loading InstructPix2Pix for AI modifications...")
            
            self.pix2pix_pipe = StableDiffusionInstructPix2PixPipeline.from_pretrained(
                "timbrooks/instruct-pix2pix",
                torch_dtype=self.dtype,
                safety_checker=None
            )
            
            self.pix2pix_pipe = self.pix2pix_pipe.to(self.device)
            
            if self.device == "cuda":
                self.pix2pix_pipe.enable_attention_slicing()
                self.pix2pix_pipe.enable_vae_slicing()
                try:
                    self.pix2pix_pipe.enable_model_cpu_offload()
                except:
                    pass
            
            self.instruct_pix2pix_available = True
            print("✓ InstructPix2Pix loaded - AI editing enabled!")
            
        except Exception as e:
            print(f"InstructPix2Pix not available: {e}")
            print("Install with: pip install diffusers transformers")
    
    def change_color_direct(self, image, target_color_name, intensity=0.8):
        """
        Directly change the dominant colors in image to target color
        This is ACCURATE and fast!
        """
        print(f"\n🎨 Applying DIRECT color change to {target_color_name}")
        print(f"   Intensity: {intensity} (0=no change, 1=full change)")
        
        # Convert to numpy array
        img_array = np.array(image.convert('RGB'))
        
        # Get target color RGB
        target_rgb = self.get_color_rgb(target_color_name)
        print(f"   Target RGB: {target_rgb}")
        
        # Convert to HSV for better color manipulation
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV).astype(float)
        
        # Get target HSV
        target_hsv = cv2.cvtColor(
            np.uint8([[target_rgb]]), 
            cv2.COLOR_RGB2HSV
        )[0][0].astype(float)
        
        # Create a mask for non-white/non-black areas (the clothing)
        h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
        
        # Mask: areas with enough saturation and reasonable brightness
        # (not pure white/black, which are likely background/shadows)
        color_mask = (s > 30) & (v > 40) & (v < 240)
        
        # Blend the hue toward target
        hsv[:, :, 0] = np.where(
            color_mask,
            hsv[:, :, 0] * (1 - intensity) + target_hsv[0] * intensity,
            hsv[:, :, 0]
        )
        
        # Boost saturation slightly for vivid colors
        hsv[:, :, 1] = np.where(
            color_mask,
            np.clip(hsv[:, :, 1] * 1.2, 0, 255),
            hsv[:, :, 1]
        )
        
        # Convert back to RGB
        result_array = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
        result = Image.fromarray(result_array)
        
        print("✓ Direct color change complete!")
        return result
    
    def change_color_ai(self, image, target_color_name, original_prompt=""):
        """
        Use InstructPix2Pix AI to change color with natural language instruction
        Best for: intelligent understanding of color changes
        """
        if not self.instruct_pix2pix_available:
            print("⚠ InstructPix2Pix not available, using direct method")
            return self.change_color_direct(image, target_color_name)
        
        print(f"\n🤖 Using AI (InstructPix2Pix) to change color to {target_color_name}")
        
        try:
            # Resize if too large
            max_size = 512
            if max(image.size) > max_size:
                image = image.copy()
                image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                print(f"   Resized to {image.size}")
            
            # Create natural instruction
            instruction = f"Change the garment color to {target_color_name}"
            
            print(f"   Instruction: {instruction}")
            print(f"   Processing with AI (20-30 seconds)...")
            
            result = self.pix2pix_pipe(
                instruction,
                image=image,
                num_inference_steps=30,
                image_guidance_scale=1.5,  # How much to preserve original structure
                guidance_scale=7.5,  # How much to follow instruction
            ).images[0]
            
            print("✓ AI color change complete!")
            return result
            
        except Exception as e:
            print(f"✗ AI method failed: {e}")
            print("   Falling back to direct method")
            return self.change_color_direct(image, target_color_name)
    
    def change_color_controlnet(self, image, target_color_name, original_prompt="fashion garment"):
        """
        Use ControlNet to change color while preserving structure
        MOST ACCURATE but requires ControlNet
        """
        if not self.controlnet_available:
            print("⚠ ControlNet not available, using direct method")
            return self.change_color_direct(image, target_color_name)
        
        print(f"\n🎨 Using ControlNet for ACCURATE color change to {target_color_name}")
        
        try:
            # Get edge map for structure preservation
            edges = self.get_canny_edges(image)
            
            # Create prompt focused on color
            prompt = f"{original_prompt}, {target_color_name} color, vibrant {target_color_name}, detailed fabric texture, professional photography, high quality"
            
            negative_prompt = "blurry, low quality, distorted, multiple colors, mixed colors"
            
            print(f"   Generating with prompt: {prompt[:80]}...")
            
            result = self.controlnet_pipe(
                prompt=prompt,
                image=edges,
                negative_prompt=negative_prompt,
                num_inference_steps=25,
                controlnet_conditioning_scale=0.8,  # Keep structure
            ).images[0]
            
            print("✓ ControlNet color change complete!")
            return result
            
        except Exception as e:
            print(f"✗ ControlNet failed: {e}")
            print("   Falling back to direct method")
            return self.change_color_direct(image, target_color_name)
    
    def change_color_hybrid(self, image, target_color_name, original_prompt="", intensity=0.95):
        """
        BEST METHOD: Combine direct processing + AI refinement
        """
        print(f"\n🚀 HYBRID color change to {target_color_name}")
        
        # Step 1: Direct color change (fast, accurate)
        direct_result = self.change_color_direct(image, target_color_name, intensity=intensity)
        
        # Step 2: If ControlNet available, refine the result
        if self.controlnet_available:
            print("   Refining with ControlNet...")
            try:
                edges = self.get_canny_edges(direct_result)
                
                prompt = f"{original_prompt}, {target_color_name} colored {original_prompt}, vibrant {target_color_name}, professional photography"
                
                refined = self.controlnet_pipe(
                    prompt=prompt,
                    image=edges,
                    num_inference_steps=15,  # Fewer steps since we're refining
                    controlnet_conditioning_scale=0.9,  # High structure preservation
                ).images[0]
                
                # Use MORE of the direct result (80% direct, 20% AI)
                # The direct method is more accurate!
                blended = Image.blend(direct_result, refined, 0.2)
                print("✓ Hybrid method complete!")
                return blended
                
            except Exception as e:
                print(f"   Refinement failed: {e}")
                print("   Using direct result only")
                return direct_result
        else:
            print("✓ Direct method complete (ControlNet not available)")
            return direct_result
    
    def change_color_smart(self, image, target_color_name, original_prompt="", method="auto"):
        """
        Smart color change - choose best method automatically or by user preference
        
        Methods:
        - "direct": Fast & accurate HSV color manipulation (instant)
        - "ai": InstructPix2Pix AI-based editing (20-30 sec, creative)
        - "controlnet": ControlNet structure-preserving (30-40 sec, precise structure)
        - "hybrid": Direct + ControlNet refinement (40 sec, best quality)
        - "auto": Automatically choose best method
        """
        print(f"\n🎯 Smart color change: method={method}")
        
        if method == "auto":
            # Auto-select based on available models
            if self.instruct_pix2pix_available:
                print("   Auto: Using AI (InstructPix2Pix) - best balance")
                return self.change_color_ai(image, target_color_name, original_prompt)
            elif self.controlnet_available:
                print("   Auto: Using Hybrid (Direct + ControlNet)")
                return self.change_color_hybrid(image, target_color_name, original_prompt)
            else:
                print("   Auto: Using Direct (only option available)")
                return self.change_color_direct(image, target_color_name)
        
        elif method == "direct":
            return self.change_color_direct(image, target_color_name)
        
        elif method == "ai":
            return self.change_color_ai(image, target_color_name, original_prompt)
        
        elif method == "controlnet":
            return self.change_color_controlnet(image, target_color_name, original_prompt)
        
        elif method == "hybrid":
            return self.change_color_hybrid(image, target_color_name, original_prompt)
        
        else:
            print(f"⚠ Unknown method '{method}', using direct")
            return self.change_color_direct(image, target_color_name)
    
    def get_canny_edges(self, image, low_threshold=100, high_threshold=200):
        """Extract edge map from image for ControlNet"""
        # Convert to grayscale
        gray = np.array(image.convert('L'))
        
        # Apply Canny edge detection
        edges = cv2.Canny(gray, low_threshold, high_threshold)
        
        # Convert to 3-channel for ControlNet
        edges_rgb = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
        
        return Image.fromarray(edges_rgb)
    
    def get_color_rgb(self, color_name):
        """Convert color name to RGB tuple"""
        color_map = {
            'red': (220, 20, 20),
            'blue': (20, 20, 220),
            'green': (20, 180, 20),
            'yellow': (255, 220, 0),
            'purple': (160, 20, 200),
            'pink': (255, 100, 180),
            'orange': (255, 140, 0),
            'black': (20, 20, 20),
            'white': (240, 240, 240),
            'gold': (255, 215, 0),
            'silver': (192, 192, 192),
            'brown': (139, 69, 19),
            'navy': (0, 0, 128),
            'teal': (0, 128, 128),
            'maroon': (128, 0, 0),
        }
        
        color_lower = color_name.lower()
        if color_lower in color_map:
            return color_map[color_lower]
        
        # Try PIL color names
        try:
            return ImageColor.getrgb(color_name)
        except:
            print(f"   Unknown color '{color_name}', using red")
            return (220, 20, 20)
    
    def add_texture_overlay(self, image, texture_type):
        """Add visual texture to image"""
        print(f"\n🧵 Adding {texture_type} texture")
        
        img_array = np.array(image)
        
        if texture_type.lower() == 'velvet':
            # Add soft blur and slight grain
            img_pil = Image.fromarray(img_array)
            enhancer = ImageEnhance.Contrast(img_pil)
            img_pil = enhancer.enhance(0.9)  # Soften
            enhancer = ImageEnhance.Brightness(img_pil)
            img_pil = enhancer.enhance(1.1)  # Slightly brighter
            return img_pil
            
        elif texture_type.lower() == 'silk':
            # Add shine effect
            img_pil = Image.fromarray(img_array)
            enhancer = ImageEnhance.Contrast(img_pil)
            img_pil = enhancer.enhance(1.2)  # Higher contrast
            enhancer = ImageEnhance.Sharpness(img_pil)
            img_pil = enhancer.enhance(1.3)  # Sharper
            return img_pil
            
        elif texture_type.lower() == 'denim':
            # Add grain
            noise = np.random.normal(0, 8, img_array.shape).astype(np.uint8)
            textured = np.clip(img_array.astype(int) + noise, 0, 255).astype(np.uint8)
            return Image.fromarray(textured)
        
        else:
            print(f"   Texture '{texture_type}' not implemented yet")
            return image


# Global instance
_modifier = None

def get_modifier():
    """Get or create global modifier instance"""
    global _modifier
    if _modifier is None:
        _modifier = AdvancedModifier()
    return _modifier
