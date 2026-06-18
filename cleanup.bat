@echo off
setlocal enabledelayedexpansion

echo ==================================================
echo       DSI PROJECT CLEANUP & MIGRATION
echo ==================================================
echo.

set /p confirm="Are you sure you want to cleanup this project for migration? (y/N) "
if /i "%confirm%" neq "y" (
    echo Cleanup aborted.
    exit /b 1
)

echo.
echo [1/5] Removing Secrets ^& Sensitive Data...
if exist ".env" (
    del /f /q ".env"
    echo [OK] .env removed
)
if exist "data\users.db" (
    del /f /q "data\users.db"
    echo [OK] data/users.db removed
)
if exist "data\portfolios" (
    del /f /q /s "data\portfolios\*.*" >nul 2>&1
    echo [OK] data/portfolios/ cleared
)

echo.
echo [2/5] Removing Environment ^& Build Artifacts...
if exist "venv" (
    echo [WAIT] Removing venv (this may take a moment)...
    rd /s /q "venv"
    echo [OK] venv/ removed
)
if exist "build" (
    rd /s /q "build"
    echo [OK] build/ removed
)
if exist "dist" (
    rd /s /q "dist"
    echo [OK] dist/ removed
)

echo.
echo [3/5] Cleaning Python Cache...
for /d /r . %%d in (__pycache__) do (
    if exist "%%d" (
        rd /s /q "%%d"
    )
)
echo [OK] All __pycache__ directories removed

echo.
echo [4/5] Removing Temporary ^& Junk Files...
if exist "temp" (
    rd /s /q "temp"
    echo [OK] temp/ removed
)
if exist "test_output.png" (
    del /f /q "test_output.png"
    echo [OK] test_output.png removed
)
if exist "api_view.txt" (
    del /f /q "api_view.txt"
    echo [OK] api_view.txt removed
)
if exist "requirements.txt.backup" (
    del /f /q "requirements.txt.backup"
    echo [OK] requirements.txt.backup removed
)

echo.
echo [5/5] Cleaning Developer Logs ^& Trackers...
if exist "MODIFICATION_DEBUG.md" (
    del /f /q "MODIFICATION_DEBUG.md"
    echo [OK] MODIFICATION_DEBUG.md removed
)
if exist "GEMINI_UPDATE_SUMMARY.md" (
    del /f /q "GEMINI_UPDATE_SUMMARY.md"
    echo [OK] GEMINI_UPDATE_SUMMARY.md removed
)

echo.
echo ==================================================
echo             CLEANUP COMPLETE
echo ==================================================
echo On the new system:
echo 1. Recreate the .env file.
echo 2. Run 'python -m venv venv' and install requirements.
echo 3. The app will initialize a fresh database on launch.
echo.
pause
