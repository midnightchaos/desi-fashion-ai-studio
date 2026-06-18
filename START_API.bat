@echo off
echo ==========================================
echo   Starting FashionAI API Server
echo ==========================================
echo.

:: Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run SETUP.bat first
    pause
    exit /b 1
)

:: Activate virtual environment and start server
call venv\Scripts\activate
python api_server.py

pause
