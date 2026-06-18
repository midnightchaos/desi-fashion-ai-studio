@echo off
echo Running FashionAI Studio Diagnostics...
echo.

:: Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate
)

python diagnose_launch.py

echo.
pause
