# FashionAI Studio - Complete Setup Guide

## Quick Start

### Option 1: Start Everything at Once
Run the complete system with one command:
```bash
START_COMPLETE.bat
```

This will launch:
- Flask API Server (Backend) on `http://localhost:5000`
- React Frontend (Web UI) on `http://localhost:3000`

### Option 2: Start Manually

#### 1. Start the Backend API Server
```bash
# Activate virtual environment
.\venv\Scripts\activate

# Start Flask server
python api_server.py
```

#### 2. Start the React Frontend
```bash
# Navigate to frontend directory
cd "Fashion Design App Homepage"

# Start development server
npm run dev
```

## Using the Application

### Step 1: Open the Web Interface
Open your browser and go to: `http://localhost:3000`

### Step 2: Navigate to Dashboard
- Login or create an account
- Click on the Dashboard

### Step 3: Launch Desimorph
1. Click on the **"+"** (Create) icon in the sidebar
2. Click the **"Launch Desimorph"** button
3. The Desimorph desktop application will launch automatically

## Architecture Overview

```
┌─────────────────────────────────────────┐
│   React Frontend (Port 3000)            │
│   - Modern web interface                │
│   - Dashboard with designs              │
│   - Launch button for Python app        │
└──────────────┬──────────────────────────┘
               │ HTTP API Calls
               ↓
┌─────────────────────────────────────────┐
│   Flask API Server (Port 5000)          │
│   - REST API endpoints                  │
│   - /api/launch-studio endpoint         │
│   - AI model integration                │
└──────────────┬──────────────────────────┘
               │ subprocess.Popen()
               ↓
┌─────────────────────────────────────────┐
│   Python Desktop App (main.py)          │
│   - CustomTkinter GUI                   │
│   - Canvas for sketching                │
│   - AI generation controls              │
└─────────────────────────────────────────┘
```

## API Endpoints

### Health Check
```bash
GET http://localhost:5000/api/health
```

### Launch Python Studio
```bash
POST http://localhost:5000/api/launch-studio
```

### Generate from Prompt
```bash
POST http://localhost:5000/api/generate/prompt
Body: { "prompt": "A flowing summer dress" }
```

### Generate from Sketch
```bash
POST http://localhost:5000/api/generate/sketch
Body: { "image": "base64_encoded_image" }
```

## Troubleshooting

### Port Already in Use
If you see "Port 3000 is in use", the server will automatically use port 3001.

### Backend Not Responding
Make sure the Flask server is running:
```bash
python api_server.py
```

### Python Studio Won't Launch
1. Check that `src/main.py` exists
2. Ensure virtual environment is activated
3. Check Flask server logs for errors

### CORS Issues
The Flask server has CORS enabled. If you still face issues:
```python
CORS(app, resources={r"/api/*": {"origins": "*"}})
```

## Development

### Frontend Development
```bash
cd "Fashion Design App Homepage"
npm run dev
```

### Backend Development
```bash
python api_server.py
```

### Testing API Endpoints
```bash
# Test health endpoint
curl http://localhost:5000/api/health

# Test launch studio
curl -X POST http://localhost:5000/api/launch-studio
```

## File Structure

```
dsi/
├── api_server.py                    # Flask backend server
├── START_COMPLETE.bat               # Start all services
├── src/
│   └── main.py                      # Python desktop application
└── Fashion Design App Homepage/     # React frontend
    ├── src/
    │   ├── components/
    │   │   └── DashboardPage.tsx   # Dashboard with launch button
    │   └── App.tsx
    └── package.json
```

## Next Steps

1. Implement actual AI generation in `api_server.py`
2. Connect results back to the frontend
3. Add database for saving designs
4. Implement user authentication

## Support

For issues or questions:
- Check TROUBLESHOOTING.md
- Review console logs in both terminal windows
- Check browser console (F12) for frontend errors
