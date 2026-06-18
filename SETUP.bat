@echo off
echo ================================
echo   FashionAI Studio Setup
echo ================================
echo.
echo Installing Python dependencies...
echo.

cd /d "C:\Archive\Coding\dsi"

REM Check if venv exists
if exist "venv\Scripts\activate.bat" (
    echo Virtual environment found. Activating...
    call venv\Scripts\activate.bat
) else (
    echo No virtual environment found.
    echo Using global Python installation...
)

echo.
echo Installing required packages...
pip install --upgrade pip
pip install customtkinter
pip install flask flask-cors
pip install -r requirements.txt

echo.
echo ================================
echo   Setup Complete!
echo ================================
echo.
echo Now you can run:
echo   START_ALL.bat
echo.
pause
