@echo off
echo Testing FashionAI Studio Launch...
echo.

:: Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate
) else (
    echo ERROR: Virtual environment not found!
    pause
    exit /b 1
)

:: Run test
python test_launch_api.py

echo.
echo ============================================
echo Check above for any errors!
echo ============================================
echo.
pause
