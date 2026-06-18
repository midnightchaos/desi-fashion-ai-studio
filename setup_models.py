# Save as setup_models.py
import os
import requests
from PIL import Image
import io

# Create models directory
os.makedirs("assets/models", exist_ok=True)

print("Creating sample model images...")

# We'll create placeholder models for now
# You can replace these with actual model photos later

def create_placeholder_model(name, filename):
    """Create a simple placeholder model image"""
    # For now, we'll just create colored rectangles as placeholders
    # You should replace these with actual model photos
    img = Image.new('RGB', (512, 768), color=(200, 200, 200))
    img.save(f"assets/models/{filename}")
    print(f"Created placeholder: {filename}")

# Create sample models
models = [
    ("Male Model 1", "male_model_1.jpg"),
    ("Male Model 2", "male_model_2.jpg"),
    ("Female Model 1", "female_model_1.jpg"),
    ("Female Model 2", "female_model_2.jpg"),
    ("Female Model 3", "female_model_3.jpg"),
]

for name, filename in models:
    create_placeholder_model(name, filename)

print("\n" + "="*60)
print("Setup complete!")
print("="*60)
print("\nNOTE: Replace placeholder images in assets/models/")
print("with actual model photos (512x768 recommended)")
print("\nYou can find free model photos from:")
print("- Unsplash.com")
print("- Pexels.com")
print("- Pixabay.com")
print("\nSearch for: 'fashion model full body white background'")