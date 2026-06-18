# Desimorph - Complete Application

A comprehensive AI-powered fashion design platform with sketch-to-design transformation, text-to-image generation, and customization tools.

## 🚀 Quick Start

### Prerequisites
- Node.js (v18 or higher)
- npm or yarn

### Installation

1. Navigate to the project directory:
```bash
cd "C:\Archive\Coding\dsi\Fashion Design App Homepage"
```

2. Install dependencies (if not already installed):
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

4. Open your browser to `http://localhost:3000`

## ✨ Features Implemented

### 🔐 Authentication & Onboarding
- **Welcome/Login Page** - Sign in or create account
- **Onboarding Flow** - Interest selection for personalized experience
- Smooth page transitions with proper state management

### 🏠 Dashboard Features

#### 1. Home Feed
- Pinterest-style masonry grid layout
- Browse trending fashion designs
- Like and save designs to your collection
- Hover effects with interactive actions

#### 2. Explore Page
- Search functionality for designs and designers
- Category filters: Trending, Haute Couture, Streetwear, Sustainable, Vintage
- Curated design gallery with beautiful cards

#### 3. Create Studio (Main Feature)
- **Text Prompt Mode**: Generate designs from text descriptions
- **Sketch Upload Mode**: Upload hand-drawn sketches for AI transformation
- **Customization Mode**: Fine-tune styles, colors, and patterns
- Real-time generation with loading states
- Download and save generated designs

#### 4. Profile Page
- View user statistics (saved designs, followers, following)
- Saved designs gallery in grid layout
- Share profile functionality
- Sign out option

#### 5. Notifications & Messages
- Beautiful empty states
- Ready for backend integration

### 🎨 UI/UX Features
- **Responsive Sidebar Navigation** - Icon-based menu for easy access
- **Gradient Backgrounds** - Purple/pink brand colors throughout
- **Smooth Transitions** - All interactions feel polished
- **Loading States** - Spinner animations during async operations
- **Modern Design** - Rounded corners, shadows, and hover effects

## 📁 Project Structure

```
Fashion Design App Homepage/
├── src/
│   ├── components/
│   │   ├── FashionAIStudio.tsx    # Main application component (NEW)
│   │   ├── HomePage.tsx            # Original landing page
│   │   ├── DashboardPage.tsx       # Original dashboard
│   │   └── ...                     # Other components
│   ├── App.tsx                     # Root component (UPDATED)
│   ├── main.tsx                    # Entry point
│   └── index.css                   # Global styles
├── index.html
├── package.json
├── vite.config.ts
└── README_NEW.md                   # This file
```

## 🔄 How It Works

### State Management
The app uses React hooks for state management:
- `useState` for UI state (current page, active tab, etc.)
- `useRef` for file input handling
- All state is managed in memory (no localStorage used)

### Page Flow
1. **Welcome Page** → User signs in/up
2. **Onboarding Page** → User selects interests
3. **Dashboard** → Main app with sidebar navigation
   - Home Feed
   - Explore
   - Create Studio
   - Profile
   - Notifications
   - Messages

### Create Studio Modes
- **Prompt Mode**: Enter text description → Generate → View results
- **Sketch Mode**: Upload image → Transform → View results
- **Customize Mode**: Select style/colors → Apply → View results

## 🔌 Backend Integration (To Do)

The app is currently using mock data. To connect to the Python backend:

### 1. Create Flask API Server

Create `api_server.py` in the root directory:

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from src.api.huggingface import HuggingFaceAPI
import base64
from io import BytesIO

app = Flask(__name__)
CORS(app)

api = HuggingFaceAPI()

@app.route('/api/generate/prompt', methods=['POST'])
def generate_from_prompt():
    data = request.json
    prompt = data.get('prompt')
    # Call your existing generation logic
    result = api.generate_from_prompt(prompt)
    return jsonify({'image': result})

@app.route('/api/generate/sketch', methods=['POST'])
def generate_from_sketch():
    data = request.json
    image_data = data.get('image')
    # Process sketch and generate
    result = api.generate_from_sketch(image_data)
    return jsonify({'image': result})

if __name__ == '__main__':
    app.run(port=5000, debug=True)
```

### 2. Update Frontend API Calls

In `FashionAIStudio.tsx`, replace the `handleGenerate` function:

```typescript
const handleGenerate = async () => {
  setLoading(true);
  try {
    const endpoint = activeMode === 'prompt' 
      ? '/api/generate/prompt' 
      : '/api/generate/sketch';
    
    const body = activeMode === 'prompt'
      ? { prompt }
      : { image: selectedImage };

    const response = await fetch(`http://localhost:5000${endpoint}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });

    const data = await response.json();
    setGeneratedImages([data.image]);
  } catch (error) {
    console.error('Generation failed:', error);
  } finally {
    setLoading(false);
  }
};
```

### 3. Run Both Servers

Terminal 1 (Backend):
```bash
cd C:\Archive\Coding\dsi
python api_server.py
```

Terminal 2 (Frontend):
```bash
cd "C:\Archive\Coding\dsi\Fashion Design App Homepage"
npm run dev
```

## 🎯 Next Steps

1. **Backend Integration**
   - Connect to existing Python AI models
   - Implement real-time generation

2. **Database Setup**
   - User authentication (PostgreSQL/MongoDB)
   - Design storage and retrieval
   - User profiles and social features

3. **Virtual Try-On**
   - Integrate VTON from `main.py`
   - Add as separate page/modal

4. **Real-time Features**
   - WebSocket for messaging
   - Live notifications
   - Collaborative design sessions

5. **Cloud Storage**
   - S3/CloudStorage for images
   - CDN for fast loading

6. **Production Deployment**
   - Build optimized version
   - Deploy to Vercel/Netlify (frontend)
   - Deploy to AWS/GCP (backend)

## 🐛 Troubleshooting

### Port Already in Use
If port 3000 is busy:
```bash
# Change port in vite.config.ts
server: {
  port: 3001,  // or any other port
  open: true,
}
```

### Dependencies Missing
```bash
npm install
```

### TypeScript Errors
```bash
# Check tsconfig.json exists
# Ensure all types are properly defined
```

## 📝 Notes

- All features work with mock data
- No localStorage/sessionStorage used (as per Claude.ai restrictions)
- Ready for production backend integration
- Fully responsive and mobile-friendly
- Modern React best practices used

## 🎨 Design Credits

- UI Design inspired by Pinterest/Behance
- Icons from Lucide React
- Images from Unsplash

---

**Built with React, TypeScript, Vite, and Tailwind CSS**

For questions or issues, check the main project README or contact the development team.

