@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ==========================================
echo   FashionAI Studio - Fresh Install
echo ==========================================
echo.

:: 1. Check Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.10+ from python.org and ensure it's in PATH.
    pause
    exit /b 1
)

:: 2. Check Node.js
where npm >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Node.js/npm is not installed or not in PATH.
    echo Please install Node.js from nodejs.org
    pause
    exit /b 1
)

echo [Step 1] Creating Python Virtual Environment...
if exist "venv" (
    echo Virtual environment 'venv' already exists. Removing old environment...
    rmdir /s /q venv
)
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment.
    pause
    exit /b 1
)

echo.
echo [Step 2] Installing Python Dependencies...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install customtkinter flask flask-cors
if exist "requirements.txt" (
    pip install -r requirements.txt
) else (
    echo WARNING: requirements.txt not found. 
)

echo.
echo [Step 3] Installing Frontend Dependencies...
if exist "Fashion Design App Homepage" (
    cd "Fashion Design App Homepage"
    call npm install
    cd ..
) else (
    echo ERROR: 'Fashion Design App Homepage' directory not found.
)

echo.
echo [Step 4] Setting up Environment Variables...
if not exist ".env" (
    if exist ".env.example" (
        copy .env.example .env
        echo .env file created from .env.example.
    ) else (
        echo WARNING: .env.example not found. Please create .env manually.
    )
) else (
    echo .env file already exists.
)

echo.
echo ==========================================
echo   Fresh Install Complete!
echo ==========================================
echo.
echo Please review your .env file to ensure your API keys are set.
echo You can now use START_ALL.bat or run.bat to launch the application.
echo.
pause
