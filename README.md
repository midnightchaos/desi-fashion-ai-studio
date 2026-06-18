<!-- BANNER -->
<div align="center">

```
██████╗ ███████╗███████╗██╗    ███████╗ █████╗ ███████╗██╗  ██╗██╗  ██████╗ ███╗   ██╗
██╔══██╗██╔════╝██╔════╝██║    ██╔════╝██╔══██╗██╔════╝██║  ██║██║ ██╔═══██╗████╗  ██║
██║  ██║█████╗  ███████╗██║    █████╗  ███████║███████╗███████║██║ ██║   ██║██╔██╗ ██║
██║  ██║██╔══╝  ╚════██║██║    ██╔══╝  ██╔══██║╚════██║██╔══██║██║ ██║   ██║██║╚██╗██║
██████╔╝███████╗███████║██║    ██║     ██║  ██║███████║██║  ██║██║ ╚██████╔╝██║ ╚████║
╚═════╝ ╚══════╝╚══════╝╚═╝    ╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═════╝ ╚═╝  ╚═══╝

          A I   S T U D I O   —   where culture meets couture
```

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![React](https://img.shields.io/badge/React-TypeScript-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-Inference_API-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co)
[![Gemini](https://img.shields.io/badge/Google-Gemini_Imagen-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

**Desi Fashion AI Studio** is a full-stack AI-powered fashion design platform that blends South Asian aesthetics with cutting-edge generative AI. Generate garments from text, try them on virtually, and explore a community gallery — all from a desktop app or a browser.

</div>

---

## ✨ Features

| Feature | Desktop | Web |
|---|---|---|
| 🎨 AI Design Generation (FLUX / SD / Gemini Imagen) | ✅ | ✅ |
| 👗 Virtual Try-On (Kolors VTON) | ✅ | ✅ |
| ✏️ Sketch-to-Design | ✅ | ✅ |
| 🖌️ AI Design Modification (color, texture, pattern) | ✅ | ✅ |
| 🖼️ Explore & Gallery | ✅ | ✅ |
| 🔐 User Auth (login / register) | ✅ | ✅ |
| 🖥️ Offline / Preview Mode | ✅ | ❌ |
| 📱 No-install cross-platform | ❌ | ✅ |

---

## 🏗️ Architecture

```
desi-fashion-ai-studio/
│
├── src/                          # Python backend
│   ├── main.py                   # Desktop app entry point (CustomTkinter)
│   ├── api/
│   │   ├── huggingface_clean.py  # HuggingFace Inference API client
│   │   ├── gemini_generator.py   # Google Gemini / Imagen 3 integration
│   │   ├── kolors_tryon.py       # Kolors virtual try-on (best quality)
│   │   ├── local_tryon.py        # Local GPU try-on (optional)
│   │   ├── advanced_modifier.py  # AI design modification pipeline
│   │   └── vton_api.py           # VTON API abstraction
│   ├── auth/
│   │   ├── auth_manager.py       # Session management
│   │   └── database.py           # User data persistence
│   ├── models/                   # Data models
│   ├── ui/                       # CustomTkinter UI panels
│   └── utils/                    # Shared utilities
│
├── api_server.py                 # Flask REST API (bridges web frontend ↔ Python)
│
├── Fashion Design App Homepage/  # React + TypeScript web frontend (Vite)
│   ├── src/
│   │   ├── App.tsx
│   │   └── components/
│   └── package.json
│
├── assets/                       # Static assets (icons, images, styles)
├── docs/                         # Extended documentation
├── tests/                        # Test suite
│
├── requirements_clean.txt        # Minimal Python dependencies
├── requirements.txt              # Full Python dependencies
├── .env.example                  # ← copy to .env and fill in keys
└── .gitignore
```

### System Diagram

```
┌────────────────────────────────────────────┐
│              User Interfaces               │
│  ┌──────────────────┐  ┌─────────────────┐ │
│  │  Desktop App     │  │  Web App        │ │
│  │  (CustomTkinter) │  │  (React + Vite) │ │
│  └────────┬─────────┘  └────────┬────────┘ │
└───────────┼────────────────────┼───────────┘
            │                    │ HTTP
            │             ┌──────▼──────┐
            │             │ Flask API   │
            │             │ :5000       │
            │             └──────┬──────┘
            └────────────────────┘
                          │
            ┌─────────────▼─────────────┐
            │       AI Backend          │
            │  ┌──────────────────────┐ │
            │  │ HuggingFace API      │ │
            │  │ (FLUX, SD, VTON)     │ │
            │  ├──────────────────────┤ │
            │  │ Gemini Imagen 3/4    │ │
            │  ├──────────────────────┤ │
            │  │ Kolors VTON (Spaces) │ │
            │  ├──────────────────────┤ │
            │  │ Local GPU (optional) │ │
            │  └──────────────────────┘ │
            └───────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+ (for web frontend)
- HuggingFace account (free)

### 1. Clone & Configure

```bash
git clone https://github.com/midnightchaos/desi-fashion-ai-studio.git
cd desi-fashion-ai-studio

# Copy the example env file and fill in your keys
cp .env.example .env
```

Edit `.env`:
```env
# Required
HF_API_TOKEN=hf_your_token_here

# Optional — enables premium Imagen 3/4 generation
GEMINI_API_KEY=your_gemini_key_here
```

### 2. Backend (Python)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements_clean.txt
```

### 3a. Desktop App

```bash
python src/main.py
```

### 3b. Web App

Terminal 1 — API server:
```bash
python api_server.py
```

Terminal 2 — frontend:
```bash
cd "Fashion Design App Homepage"
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

---

## 🔑 API Keys

### HuggingFace (Required)
1. Go to [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Create a new **Read** token
3. Add as `HF_API_TOKEN` in `.env`

Free tier is sufficient for most generation tasks.

### Google Gemini (Optional — premium quality)
1. Go to [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Create an API key
3. Add as `GEMINI_API_KEY` in `.env`
4. [Enable billing](https://ai.google.dev/pricing) for Imagen 3/4 access

> **Tip:** Both Gemini and HuggingFace offer free credits on signup.

---

## 🤖 AI Models

| Model | Provider | Quality | Cost | Use Case |
|---|---|---|---|---|
| FLUX.1-schnell | HuggingFace | ⭐⭐⭐⭐ | Free | Fast text-to-image |
| Stable Diffusion XL | HuggingFace | ⭐⭐⭐ | Free | General generation |
| Imagen 3 / 4 | Google Gemini | ⭐⭐⭐⭐⭐ | Paid | Photorealistic fashion |
| Kolors VTON | HF Spaces | ⭐⭐⭐⭐⭐ | Free | Virtual try-on |
| Local GPU | Local | ⭐⭐⭐⭐ | Free | Unlimited offline |

---

## 🛠️ Tech Stack

**Backend**
- Python 3.8+ · CustomTkinter · Flask · Pillow
- HuggingFace Hub · Gradio Client · Google GenAI · python-dotenv

**Frontend**
- React 18 · TypeScript · Vite · Tailwind CSS · Lucide React

---

## 🗺️ Roadmap

- [x] Text-to-fashion generation (FLUX, SD)
- [x] Virtual try-on (Kolors)
- [x] Gemini Imagen 3/4 integration
- [x] User auth system
- [x] Flask API bridge
- [ ] Gallery with community uploads
- [ ] Multi-image Gemini batch generation
- [ ] Custom aspect ratios & style presets
- [ ] Mobile-responsive web UI polish
- [ ] Docker deployment
- [ ] CI/CD pipeline

---

## 🐛 Troubleshooting

**"Model is loading" / 503 error**
HuggingFace cold-starts models after inactivity. Wait 20–30 seconds and retry.

**Kolors VTON not working**
Falls back to preview mode automatically. Check your internet connection.

**Gemini "billing required" error**
Imagen 3/4 requires an active billing account in Google AI Studio. See [pricing](https://ai.google.dev/pricing).

**Desktop app won't open**
```bash
pip install customtkinter
```

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

*Made with ❤️ for South Asian fashion & open-source AI*

</div>
