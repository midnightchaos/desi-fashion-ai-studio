# Fashion AI Studio - Complete Application

A modern AI-powered fashion design application with both web and desktop interfaces.

## 🌟 Features

### 1. AI Design Studio
- Generate fashion designs from text descriptions
- Upload reference sketches for inspiration
- Use advanced AI models (FLUX, Stable Diffusion)
- Modify designs with AI-powered editing

### 2. Virtual Try-On
- Upload garment images
- Upload model/person images
- AI-powered realistic garment fitting
- Uses Kolors VTON (best quality)

### 3. Explore Gallery
- Browse community designs
- Filter by categories
- Search functionality
- Trending designs

## 📁 Project Structure

```
dsi/
├── src/
│   ├── api/
│   │   ├── huggingface_clean.py    # Clean API (no Replicate)
│   │   ├── kolors_tryon.py         # Kolors Virtual Try-On
│   │   └── local_tryon.py          # Local GPU try-on (optional)
│   ├── ui/
│   │   ├── main.py                 # Desktop app (CustomTkinter)
│   │   └── ...other UI panels
│   └── utils/
├── Fashion Design App Homepage/     # React web frontend
│   ├── src/
│   │   ├── App.tsx
│   │   └── components/
│   └── package.json
├── requirements_clean.txt           # Clean dependencies
└── .env                            # API keys
```

## 🚀 Installation

### Backend (Python)

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

2. Install dependencies:
```bash
pip install -r requirements_clean.txt
```

3. Create `.env` file:
```env
HF_API_TOKEN=your_huggingface_token_here
```

### Frontend (React - Optional)

1. Navigate to frontend folder:
```bash
cd "Fashion Design App Homepage"
```

2. Install dependencies:
```bash
npm install
```

3. Run development server:
```bash
npm run dev
```

## 🎨 Usage

### Desktop App (Python)
```bash
python src/main.py
```

### Web App (React)
The web interface artifact I created above provides:
- Modern, responsive UI
- All core features
- No installation needed (runs in browser)

## 🔑 API Keys

### HuggingFace (Required)
1. Go to https://huggingface.co/settings/tokens
2. Create a new token
3. Add to `.env` file as `HF_API_TOKEN`

### What Was Removed
- ❌ Replicate API (paid service)
- ❌ replicate package dependency
- ❌ Replicate-based try-on methods

### What Remains
- ✅ HuggingFace Inference API (free tier available)
- ✅ Kolors Virtual Try-On (free via HF Spaces)
- ✅ Local GPU support (optional)
- ✅ Preview mode (always works, no API needed)

## 🛠️ Technical Stack

### Backend
- **Language**: Python 3.8+
- **UI Framework**: CustomTkinter
- **AI APIs**: HuggingFace Inference API, Gradio Client
- **Image Processing**: Pillow

### Frontend
- **Framework**: React + TypeScript
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **Build Tool**: Vite

## 📊 Features Comparison

| Feature | Desktop App | Web App |
|---------|------------|---------|
| AI Design Generation | ✅ | ✅ |
| Virtual Try-On | ✅ | ✅ |
| Sketch Upload | ✅ | ✅ |
| Explore Gallery | ✅ | ✅ |
| Offline Mode | ✅ | ❌ |
| Cross-Platform | ❌ | ✅ |
| No Installation | ❌ | ✅ |

## 🎯 Recommended Setup

For **best experience**:
1. Use the **Web App** (artifact above) - modern, responsive, no installation
2. Set up HuggingFace API key
3. Enable Kolors VTON for best quality try-on

For **development**:
1. Use the **Desktop App** for rapid testing
2. Enable local GPU if available
3. Use preview mode as fallback

## 🐛 Troubleshooting

### "Model is loading" error
Wait 20-30 seconds and try again. HuggingFace models need to wake up.

### No API token
Get free token from https://huggingface.co/settings/tokens

### Kolors try-on not working
Falls back to preview mode automatically. Check internet connection.

### Desktop app not opening
Make sure CustomTkinter is installed: `pip install customtkinter`

## 📝 Notes

- The web app artifact runs entirely in your browser
- Desktop app requires Python environment
- Both interfaces connect to the same backend APIs
- Preview mode works offline (no API needed)

## 🎨 Customization

Edit these files to customize:
- Colors/Theme: `src/ui/main.py` or web app Tailwind classes
- AI Models: `src/api/huggingface_clean.py`
- UI Layout: Component files in respective directories

## 📄 License

MIT License - Feel free to use and modify!
