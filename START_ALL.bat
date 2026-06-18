@echo off
echo ================================
echo   FashionAI Studio - Full Stack
echo ================================
echo.
echo Starting Backend API Server...
echo.

cd /d "C:\Archive\Coding\dsi"
start "FashionAI Backend" cmd /k python api_server.py

timeout /t 3 /nobreak >nul

echo.
echo Starting Frontend React App...
echo.

cd /d "C:\Archive\Coding\dsi\Fashion Design App Homepage"
start "FashionAI Frontend" cmd /k npm run dev

echo.
echo ================================
echo   Both servers are starting!
echo ================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit this window...
pause >nul
