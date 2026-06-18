@echo off
echo ==========================================
echo   Starting FashionAI Complete System
echo ==========================================
echo.

:: Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run SETUP.bat first
    pause
    exit /b 1
)

:: Start Flask API Server in a new window
echo Starting Flask API Server...
start "FashionAI API Server" cmd /k "venv\Scripts\activate && python api_server.py"
timeout /t 3 /nobreak > nul

:: Start React Frontend in a new window
echo Starting React Frontend...
start "React Frontend" cmd /k "cd "Fashion Design App Homepage" && npm run dev"
timeout /t 3 /nobreak > nul

echo.
echo ==========================================
echo   All Services Started!
echo ==========================================
echo.
echo API Server: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Press any key to stop all services...
pause > nul

:: Kill all related processes
taskkill /FI "WindowTitle eq FashionAI API Server*" /F
taskkill /FI "WindowTitle eq React Frontend*" /F
