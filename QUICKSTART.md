# 🚀 Quick Start Guide - FashionAI Studio

## What You Have Now

A complete system with 3 components:
1. **React Web App** - Modern browser interface
2. **Flask API Server** - Backend API
3. **Python Desktop App** - AI Studio application

## 🎯 How to Use

### Simple Method (Recommended)

1. **Double-click** `START_COMPLETE.bat`
   - This opens 2 terminal windows automatically
   - Wait 5-10 seconds for everything to start

2. **Open browser** to `http://localhost:3000`

3. **Navigate** through the web app:
   - Login/Signup
   - Go to Dashboard
   - Click the **+** icon (Create) in the left sidebar

4. **Click** the purple **"Launch FashionAI Studio"** button
   - The Python desktop app opens automatically!

### Manual Method

If you prefer to start things separately:

#### Terminal 1 - API Server:
```bash
.\venv\Scripts\activate
python api_server.py
```

#### Terminal 2 - React App:
```bash
cd "Fashion Design App Homepage"
npm run dev
```

## 🔧 What Happens When You Click the Button

```
Web Browser (React)
     │
     │ 1. User clicks "Launch FashionAI Studio"
     ↓
     │ 2. HTTP POST to http://localhost:5000/api/launch-studio
     ↓
Flask API Server
     │
     │ 3. Executes: subprocess.Popen([python, "src/main.py"])
     ↓
Python Desktop App Opens! 🎨
```

## 📁 Important Files

| File | Purpose |
|------|---------|
| `START_COMPLETE.bat` | Starts everything at once |
| `START_API.bat` | Starts just the backend server |
| `api_server.py` | Backend API with `/api/launch-studio` endpoint |
| `src/main.py` | Python desktop application |
| `Fashion Design App Homepage/src/components/DashboardPage.tsx` | React component with launch button |

## ✅ Verification Checklist

After starting the system:

- [ ] Terminal 1 shows: "Server running on http://localhost:5000"
- [ ] Terminal 2 shows: "Local: http://localhost:3000/"
- [ ] Browser opens to `http://localhost:3000`
- [ ] You can navigate to the Dashboard
- [ ] You can see the "Launch Desimorph" button
- [ ] Clicking it opens the Python app

## 🐛 Common Issues & Fixes

### Issue: "Port 3000 is in use"
**Fix:** The system will auto-use port 3001. Just use that instead.

### Issue: Button does nothing
**Fix:** Check Terminal 1 - is the Flask server running?
```bash
# Should see this:
Server running on http://localhost:5000
```

### Issue: "Failed to launch studio"
**Fix:** 
1. Make sure you're in the correct directory
2. Virtual environment must be activated
3. Check if `src/main.py` exists

### Issue: Can't connect to API
**Fix:** 
1. Open `http://localhost:5000/api/health` in browser
2. Should see: `{"status": "ok", "message": "FashionAI API is running"}`

## 🎨 What to Do After Launch

Once the Python desktop app opens:
1. Use the canvas to draw sketches
2. Enter text prompts for generation
3. Adjust settings and controls
4. Generate AI fashion designs
5. Save your creations

## 🔄 Workflow Diagram

```
┌─────────────────────────────────────────────────┐
│  1. START_COMPLETE.bat                          │
│     Launches both servers                       │
└────────────────┬────────────────────────────────┘
                 │
    ┌────────────┴───────────┐
    │                        │
    ↓                        ↓
┌────────────┐        ┌────────────┐
│ Flask API  │        │ React Web  │
│ :5000      │←──────→│ :3000      │
└─────┬──────┘        └────────────┘
      │                      ↑
      │ subprocess           │
      │ .Popen()            │ User clicks
      ↓                      │ launch button
┌────────────┐               │
│ Python     │               │
│ Desktop    │───────────────┘
│ App        │
└────────────┘
```

## 💡 Tips

- Keep both terminal windows open while using the app
- The Flask server must be running for the launch button to work
- You can launch multiple instances of the Python app
- Press Ctrl+C in terminals to stop servers

## 📖 Further Reading

- `INTEGRATION_README.md` - Detailed technical documentation
- `TROUBLESHOOTING.md` - More problem-solving guides
- `api_server.py` - See all available API endpoints

---

**Need help?** Check the terminal output for error messages!
