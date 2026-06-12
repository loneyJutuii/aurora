@echo off
title Aurora Launcher

echo [1/4] Starting Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    start /B "" "ollama" serve >nul 2>&1
    timeout /t 3 /nobreak >nul
) else (
    echo [1/4] Ollama already running
)

echo [2/4] Starting Backend...
cd /d D:\aurora\backend
start "Aurora-Backend" cmd /c ".venv\Scripts\activate && set CUDA_VISIBLE_DEVICES= && set NO_PROXY=localhost,127.0.0.1 && uvicorn main:app --reload --port 8000"
timeout /t 3 /nobreak >nul

echo [3/4] Starting Frontend...
cd /d D:\aurora\frontend
start "Aurora-Frontend" cmd /c "npm run dev"
timeout /t 3 /nobreak >nul

echo [4/4] Starting Nginx...
cd /d D:\nginx-1.31.1
start "Aurora-Nginx" cmd /c "nginx.exe"

echo.
echo === Aurora is running ===
echo URL       : http://localhost:8888
echo Backend   : http://localhost:8000
echo Swagger   : http://localhost:8000/docs
echo.
pause
