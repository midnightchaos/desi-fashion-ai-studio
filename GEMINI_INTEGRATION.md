# Gemini API Integration for Desimorph

## Overview
Desimorph now supports **Google's Gemini API (Imagen 3)** for generating high-quality clothing and fashion designs! This gives you an additional premium option alongside the existing Stable Diffusion models.

## Features
- ✨ **Premium Quality**: Google's Imagen 3 model produces exceptional, photorealistic results
- ⚡ **Fast Generation**: Quick turnaround times compared to local GPU processing
- 🎨 **Easy Toggle**: Simple switch between Stable Diffusion and Gemini in the UI
- 🤖 **Smart Prompts**: Automatically optimized prompts for fashion photography

## Setup

### 1. Get Your Gemini API Key
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### 2. Add API Key to .env File
Open your `.env` file and ensure you have:
```
GEMINI_API_KEY=your_api_key_here
```

### 3. Install Dependencies
The required package is already in `requirements_clean.txt`:
```bash
pip install google-genai
```

## Usage

### In the Design Studio:
1. Navigate to **Design Studio** from the sidebar
2. Look for the **"🤖 Gemini API (Imagen 3)"** section in the controls panel
3. Toggle **"Use Gemini for Generation"** switch
4. Enter your clothing description
5. Click **"🤖 Generate with Gemini (Imagen 3)"**

### Generation Modes:
- **Stable Diffusion (Local GPU)**: Free, unlimited, customizable steps
- **Stable Diffusion (API)**: HuggingFace API, limited by quotas
- **Gemini (Imagen 3)**: Premium quality, fast, requires API key

## Tips for Best Results

### Good Prompts:
- ✅ "elegant red evening gown with flowing silk fabric, floor-length"
- ✅ "modern cocktail dress with sequin details, knee-length"
- ✅ "vintage wedding dress with lace overlay and long train"

### What to Avoid:
- ❌ Don't mention "person" or "model" (handled automatically)
- ❌ Avoid vague descriptions like "nice dress"
- ❌ No need to mention "photorealistic" (added automatically)

## Comparison

| Feature | Stable Diffusion (Local) | Stable Diffusion (API) | Gemini (Imagen 3) |
|---------|-------------------------|------------------------|-------------------|
| Quality | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Speed | Medium (depends on GPU) | Fast | Very Fast |
| Cost | Free | Free (limited) | Paid (API usage) |
| Customization | High (steps, guidance) | Medium | Low |
| Setup | GPU required | API key | API key |

## Troubleshooting

### "Gemini API not configured"
- Check that `GEMINI_API_KEY` is set in your `.env` file
- Verify the API key is valid
- Restart the application after adding the key

### "No images returned from Gemini"
- Check your API quota/billing
- Verify your prompt doesn't violate content policies
- Try a simpler prompt

### Gemini option not showing
- Ensure `google-genai` package is installed
- Check console for initialization errors
- Verify `.env` file is in the correct location

## API Costs
Gemini API usage is billed by Google. Check current pricing at:
https://ai.google.dev/pricing

**Note**: You may get free credits when you first sign up!

## Code Structure
```
src/api/gemini_generator.py  # Gemini API integration
src/ui/controls_panel.py     # UI controls with Gemini toggle
```

## Example Output
The Gemini API produces:
- High-resolution images (1024x1024 by default)
- Photorealistic quality
- Professional fashion photography style
- Clean backgrounds
- Accurate fabric textures and details

## Future Enhancements
- [ ] Multiple image generation (1-4 images)
- [ ] Custom aspect ratios
- [ ] Batch generation
- [ ] Style presets optimized for Gemini
- [ ] Image-to-image with Gemini

---

**Happy Designing! 🎨**
