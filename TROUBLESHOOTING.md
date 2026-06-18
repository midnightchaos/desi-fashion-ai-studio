# 🔧 INSTALLATION & TROUBLESHOOTING GUIDE

## ⚠️ Current Issue: ModuleNotFoundError: No module named 'customtkinter'

### Quick Fix (Run this now):

```bash
cd C:\Archive\Coding\dsi
pip install customtkinter
```

### Better Fix (Recommended):

Run the setup script:
```bash
cd C:\Archive\Coding\dsi
SETUP.bat
```

This will install all required dependencies.

---

## 📦 Complete Installation Steps

### Step 1: Install Python Dependencies

```bash
cd C:\Archive\Coding\dsi

# If using virtual environment (recommended)
venv\Scripts\activate

# Install all dependencies
pip install --upgrade pip
pip install customtkinter flask flask-cors Pillow
pip install -r requirements.txt
```

### Step 2: Install Node.js Dependencies

```bash
cd "C:\Archive\Coding\dsi\Fashion Design App Homepage"
npm install
```

### Step 3: Test Installation

```bash
# Test Python imports
python -c "import customtkinter; print('CustomTkinter OK')"
python -c "import flask; print('Flask OK')"

# Test Node
cd "Fashion Design App Homepage"
npm run dev
```

---

## 🐛 Common Issues & Solutions

### Issue 1: "ModuleNotFoundError: No module named 'customtkinter'"

**Solution:**
```bash
pip install customtkinter
```

If that doesn't work:
```bash
pip install --upgrade customtkinter
```

Still not working? Check your Python environment:
```bash
# Show current Python path
python -c "import sys; print(sys.executable)"

# List installed packages
pip list | findstr customtkinter
```

### Issue 2: "No module named 'flask'" or "No module named 'flask_cors'"

**Solution:**
```bash
pip install flask flask-cors
```

### Issue 3: Virtual Environment Issues

If you're using a virtual environment and packages aren't found:

```bash
cd C:\Archive\Coding\dsi

# Deactivate current environment
deactivate

# Activate again
venv\Scripts\activate

# Verify you're in the venv
python -c "import sys; print(sys.prefix)"

# Reinstall
pip install -r requirements.txt
```

### Issue 4: Permission Errors

Run Command Prompt as Administrator:
```bash
pip install --user customtkinter flask flask-cors
```

### Issue 5: Python App Launches but Crashes

Check the full error in the console where you ran `api_server.py`

Common causes:
- Missing API keys in `.env` file
- Wrong Python version (needs 3.8+)
- Missing GPU libraries (if using GPU features)

---

## ✅ Verify Installation

Run this to check everything:

```bash
cd C:\Archive\Coding\dsi

# Check Python packages
python -c "import customtkinter; import flask; import PIL; print('✓ All Python packages OK')"

# Check Node packages
cd "Fashion Design App Homepage"
npm list --depth=0
```

---

## 🚀 After Installation

Once customtkinter is installed, restart everything:

1. **Stop** the Flask server (Ctrl+C in the backend terminal)
2. **Restart** Flask:
   ```bash
   cd C:\Archive\Coding\dsi
   python api_server.py
   ```
3. **Test** the frontend:
   - Go to http://localhost:3000
   - Click "Create" → "Full Studio"
   - Python app should launch!

---

## 📋 Complete Dependency List

### Python (Backend)
```
customtkinter>=5.2.0
flask==3.0.0
flask-cors==4.0.0
Pillow>=10.0.0
requests>=2.31.0
python-dotenv>=1.0.0
numpy>=1.24.0
huggingface_hub>=0.20.0
gradio_client>=0.10.0
```

### Node.js (Frontend)
Already in `package.json` - just run `npm install`

---

## 🔍 Debug Mode

If issues persist, run Python app directly to see detailed errors:

```bash
cd C:\Archive\Coding\dsi
python src/main.py
```

This will show you exactly what's failing.

---

## 💡 Pro Tips

1. **Use Virtual Environment**: Keeps dependencies isolated
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Update pip first**: Old pip versions cause issues
   ```bash
   python -m pip install --upgrade pip
   ```

3. **Check Python version**: Needs 3.8 or higher
   ```bash
   python --version
   ```

4. **Environment Variables**: Make sure `.env` file exists
   ```
   HUGGINGFACE_TOKEN=your_token_here
   ```

---

## 🆘 Still Having Issues?

1. Check the error message carefully
2. Make sure you're in the right directory
3. Verify Python path: `python -c "import sys; print(sys.executable)"`
4. Try reinstalling in a fresh virtual environment
5. Check that ports 3000 and 5000 are available

---

## ✨ Success Checklist

- [ ] `pip list` shows `customtkinter`
- [ ] `pip list` shows `flask` and `flask-cors`
- [ ] Backend starts without errors
- [ ] Frontend opens at http://localhost:3000
- [ ] Clicking "Full Studio" launches Python app
- [ ] No red error messages in terminals

Once all checked, you're good to go! 🎉

---

**Need more help?** Check the terminal output for specific error messages and search for those.
