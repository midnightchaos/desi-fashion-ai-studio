"""
API wrapper for WeShopAI Virtual Try-On (Hugging Face Space)
"""
import os
import time
from gradio_client import Client, handle_file

class VTONAPI:
    def __init__(self, token=None):
        self.token = token or os.getenv("HF_API_TOKEN")
        self.space_id = "WeShopAI/WeShopAI-Virtual-Try-On"
        self._client = None

    def get_client(self, max_retries=3, retry_delay=5):
        """Lazy initialization of the Gradio client with retries."""
        if self._client:
            return self._client
            
        for attempt in range(max_retries):
            try:
                print(f"Connecting to {self.space_id} (Attempt {attempt+1}/{max_retries})...")
                # Connecting to public spaces sometimes works better without a token
                self._client = Client(self.space_id)
                return self._client
            except Exception as e:
                if attempt < max_retries - 1:
                    print(f"Connection failed: {e}. Retrying in {retry_delay}s...")
                    time.sleep(retry_delay)
                else:
                    raise Exception(f"Failed to connect to WeShopAI Space after {max_retries} attempts: {e}")

    def run_tryon(self, model_path, cloth_path):
        """
        Run the virtual try-on process.
        Returns the path to the generated image.
        """
        client = self.get_client()
        
        try:
            # WeShopAI /generate_image API expects (garment, model)
            result = client.predict(
                handle_file(cloth_path),
                handle_file(model_path),
                api_name="/generate_image"
            )
            
            # Extract path from result (could be a string, dict, or list)
            res_item = result
            if isinstance(result, (list, tuple)) and len(result) > 0:
                res_item = result[0]
                
            if res_item is None:
                raise Exception("API returned an empty result.")

            if isinstance(res_item, dict) and 'path' in res_item:
                return res_item['path']
            elif isinstance(res_item, str):
                return res_item
            else:
                raise Exception(f"Unexpected result format from API: {type(res_item)}")
                
        except Exception as e:
            print(f"Error during VTON API call: {e}")
            raise e
