"""
Gemini API integration for clothing/fashion design generation
Uses Google's Gemini API (Imagen 3) for high-quality image generation
"""
import os
from google import genai
from google.genai import types
from PIL import Image
import io
import base64
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class GeminiGenerator:
    """Generate fashion designs using Google Gemini API"""
    
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.configured = False
        self.client = None
        
        if self.api_key:
            try:
                self.client = genai.Client(api_key=self.api_key)
                self.configured = True
                print("✓ Gemini API configured successfully")
            except Exception as e:
                print(f"✗ Gemini API configuration failed: {e}")
                self.configured = False
        else:
            print("✗ GEMINI_API_KEY not found in .env file")
    
    def is_available(self):
        """Check if Gemini API is available"""
        return self.configured
    
    def generate_clothing(self, prompt, negative_prompt="", num_images=1):
        """
        Generate clothing/fashion design using Gemini
        
        Args:
            prompt: Description of the clothing/fashion design
            negative_prompt: What to avoid in the generation
            num_images: Number of images to generate (1-4)
            
        Returns:
            PIL.Image object or None if generation failed
        """
        if not self.configured or not self.client:
            print("✗ Gemini API not configured")
            return None
        
        try:
            # Create optimized prompt for fashion design
            full_prompt = self._create_fashion_prompt(prompt, negative_prompt)
            
            print(f"\n{'='*60}")
            print(f"Generating with Gemini API (Imagen 3)")
            print(f"Prompt: {full_prompt[:100]}...")
            print(f"{'='*60}\n")
            
            # Generate image using Imagen 3 (or 4 if available)
            # Try to use the best available model
            model_name = 'imagen-4.0-generate-001'
            
            try:
                response = self.client.models.generate_images(
                    model=model_name,
                    prompt=full_prompt,
                    config=types.GenerateImagesConfig(
                        number_of_images=num_images,
                        safety_filter_level="block_low_and_above",
                        person_generation="allow_adult",
                        aspect_ratio="1:1"
                    )
                )
            except Exception:
                # Fallback: Try to find any available imagen model
                print(f"⚠️ Model {model_name} failed, searching for available models...")
                available_models = [m.name for m in self.client.models.list() if 'imagen' in m.name.lower()]
                if available_models:
                    # Prefer non-ultra, non-fast for quality if possible, otherwise take first
                    fallback_model = next((m for m in available_models if 'generate-001' in m and 'fast' not in m), available_models[0])
                    print(f"🔄 Retrying with {fallback_model}...")
                    response = self.client.models.generate_images(
                        model=fallback_model,
                        prompt=full_prompt,
                        config=types.GenerateImagesConfig(
                            number_of_images=num_images,
                            safety_filter_level="block_low_and_above",
                            person_generation="allow_adult",
                            aspect_ratio="1:1"
                        )
                    )
                else:
                    raise Exception("No Imagen models found available for this API key")
            
            # Get the first generated image
            if response.generated_images and len(response.generated_images) > 0:
                # Convert to PIL Image
                image_data = response.generated_images[0].image.image_bytes
                image = Image.open(io.BytesIO(image_data))
                
                print("✓ Gemini generation successful!")
                return image
            else:
                print("✗ No images returned from Gemini")
                return None
                
        except Exception as e:
            error_msg = str(e)
            if "billed users" in error_msg or "billing" in error_msg.lower():
                print(f"✗ Gemini Billing Error: {error_msg}")
                # Return a specific error structure or just return None to trigger the UI error
                # We'll print the helpful message and let the UI show the error
                friendly_msg = "Billing required for Imagen 3/4. Please enable billing in Google AI Studio."
                print(f"💡 ACTION REQUIRED: {friendly_msg}")
                # We can't return a string here as it expects an Image or None
                # The UI will show the exception message if we re-raise with a cleaner message
                # But currently UI shows generic error. Let's make sure the UI sees this.
                # Ideally we returns None and handle it, or we let the exception propagate to the thread handler
                # existing handler catches exception and shows logic.
                # Let's clean up the exception message
                raise Exception(friendly_msg) from e
            
            print(f"✗ Gemini generation error: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _create_fashion_prompt(self, user_prompt, negative_prompt=""):
        """
        Create an optimized prompt for fashion/clothing generation
        
        Args:
            user_prompt: User's description
            negative_prompt: What to avoid
            
        Returns:
            Optimized prompt string
        """
        # Base quality tags for professional fashion photography
        quality_tags = (
            "professional product photography, studio lighting, "
            "high detail, 8k resolution, photorealistic, "
            "commercial fashion photography quality, sharp focus"
        )
        
        # Combine user prompt with quality tags
        full_prompt = f"{user_prompt}. {quality_tags}"
        
        # Add negative prompt if provided
        if negative_prompt:
            full_prompt += f". Avoid: {negative_prompt}"
        
        return full_prompt
    
    def test_connection(self):
        """Test if Gemini API is working"""
        if not self.configured or not self.client:
            return False
        
        try:
            # Try to list models to verify connection
            models = self.client.models.list()
            return True
        except Exception as e:
            print(f"Gemini connection test failed: {e}")
            return False


# Test function
if __name__ == "__main__":
    print("Testing Gemini Generator...")
    
    generator = GeminiGenerator()
    
    if generator.is_available():
        print("\n✓ Gemini API is available")
        
        # Test generation
        test_prompt = "elegant red evening gown with flowing silk fabric, floor-length"
        print(f"\nTesting generation with prompt: {test_prompt}")
        
        image = generator.generate_clothing(test_prompt)
        
        if image:
            print("✓ Test generation successful!")
            # Save test image
            image.save("gemini_test_output.png")
            print("✓ Test image saved as gemini_test_output.png")
        else:
            print("✗ Test generation failed")
    else:
        print("\n✗ Gemini API is not available")
