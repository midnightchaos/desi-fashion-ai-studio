"""
Kolors Virtual Try-On - SIMPLIFIED VERSION
"""
from gradio_client import Client, handle_file
from PIL import Image
import tempfile
import os

class KolorsTryOn:
    def __init__(self):
        self.client = None
        self.space_id = "Kwai-Kolors/Kolors-Virtual-Try-On"
        print(f"Kolors VTON initialized: {self.space_id}")
    
    def connect(self):
        if self.client is None:
            try:
                self.client = Client(self.space_id)
                return True
            except:
                return False
        return True
    
    def apply_tryon(self, garment_image, model_image):
        if not self.connect():
            return None
        
        print("\nKOLORS VIRTUAL TRY-ON - Processing...")
        
        try:
            # Save images
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
                model_image.convert("RGB").save(f.name, "JPEG", quality=95)
                model_path = f.name
            
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
                garment_image.convert("RGB").save(f.name, "JPEG", quality=95)
                garment_path = f.name
            
            # Call API with positional arguments only
            result = self.client.predict(
                {"background": handle_file(model_path), "layers": [], "composite": None},
                handle_file(garment_path),
                "A garment",
                True,
                False,
                30,
                42,
                fn_index=0
            )
            
            # Get result
            if isinstance(result, tuple):
                result_path = result[0]
            else:
                result_path = result
            
            if os.path.exists(result_path):
                result_image = Image.open(result_path)
                os.unlink(model_path)
                os.unlink(garment_path)
                print("✓ Kolors try-on complete!\n")
                return result_image
            
            return None
            
        except Exception as e:
            print(f"Kolors error: {e}\n")
            return None
