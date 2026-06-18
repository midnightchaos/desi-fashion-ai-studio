@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"

:: Activate the virtual environment
call "venv\\Scripts\\activate.bat"

:: Run the main application
python src\\main.py

pause