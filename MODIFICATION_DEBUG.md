# Modification Feature Debug Guide

## What I Fixed

1. **Better Error Logging**: Added detailed console output showing:
   - Original prompt
   - Modification text
   - Full prompt being sent
   - Success/failure status
   - Full error tracebacks

2. **Better User Feedback**: 
   - Custom loading messages ("Applying modifications...")
   - Error dialogs showing what went wrong
   - Console logs for debugging

## How to Debug Modifications Not Working

### Step 1: Check the Console Output

When you click to modify (change color, add texture, etc.), look at your terminal/console. You should see:

```
============================================================
Applying modification: change color to Blue
Original prompt: Current design
Full prompt: Current design, change color to Blue, high quality, detailed, professional fashion photography
============================================================

Using strength: 0.7
```

### Step 2: Common Issues & Solutions

#### Issue 1: "Modification returned None"
**Cause**: The AI model failed to generate an image.

**Solutions**:
- Check if you have a GPU and CUDA installed
- Install required packages: `pip install diffusers transformers torch`
- The first time might take 10-15 minutes to download models (~6-7GB)
- Try reducing the image size before modifying

#### Issue 2: GPU Out of Memory
**Symptoms**: Error about CUDA out of memory

**Solutions**:
- Close other GPU-intensive applications
- Reduce the modification strength slider (try 0.5 instead of 0.7)
- Resize your image to smaller dimensions before importing
- Install a lower VRAM model (SD 1.5 instead of SDXL)

#### Issue 3: Model Not Loading
**Symptoms**: Errors about missing models or failing to load

**Solutions**:
```bash
# Install dependencies
pip install --upgrade diffusers transformers accelerate torch

# For CUDA support (NVIDIA GPU)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

#### Issue 4: Very Slow Generation
**Symptoms**: Takes 5+ minutes per image

**Solutions**:
- You're probably using CPU instead of GPU
- Check GPU availability: Run `python -c "import torch; print(torch.cuda.is_available())"`
- If False, install CUDA-enabled PyTorch (see Issue 3)

### Step 3: Testing the Setup

Create a test script to verify your setup:

```python
# test_gpu.py
import torch
print(f"CUDA Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
```

Run: `python test_gpu.py`

### Step 4: Manual Test

Try this in Python to test image modification:

```python
from src.api.huggingface import HuggingFaceAPI
from PIL import Image

api = HuggingFaceAPI()

# Load a test image
img = Image.open("path/to/your/image.png")

# Try modification
result = api.modify_image_with_strength(
    img,
    "fashion design, blue color, professional",
    strength=0.7
)

if result:
    result.show()
    print("Success!")
else:
    print("Failed - check console for errors")
```

## Quick Fixes

### If modifications aren't changing anything:
1. **Increase strength**: Move slider to 0.8 or 0.9
2. **Be more specific**: Instead of "change color to blue", try "change entire outfit to bright blue color, vibrant blue fabric"
3. **Check original prompt**: If it's empty or generic ("Current design"), be very detailed in your modification

### If you get immediate errors:
1. Make sure you've imported an image first
2. Check that the image loaded successfully (should appear in results panel)
3. Look at console for specific error messages

## Performance Tips

1. **First run is slow**: Model downloads take 10-15 minutes, but only once
2. **Optimal image size**: 512x512 or 768x768 work best
3. **Strength values**:
   - 0.3-0.5: Subtle changes (good for small color tweaks)
   - 0.6-0.7: Balanced (recommended)
   - 0.8-1.0: Major changes (can look very different)

## Still Not Working?

Run the app and try a modification, then send me:
1. Full console output
2. The exact error message
3. Your GPU info (from test_gpu.py above)
4. What modification you tried (color change, texture, etc.)
