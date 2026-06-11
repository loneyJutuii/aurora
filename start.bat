@echo off
title Aurora Launcher

echo [1/3] Starting Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    start /B "" "ollama" serve >nul 2>&1
    timeout /t 3 /nobreak >nul
) else (
    echo [1/3] Ollama already running
)

echo [2/3] Starting Backend...
cd /d D:\aurora\backend
start "Aurora-Backend" cmd /c ".venv\Scripts\activate && set CUDA_VISIBLE_DEVICES= && uvicorn main:app --reload --port 8000"
timeout /t 3 /nobreak >nul

echo [3/3] Starting Frontend...
cd /d D:\aurora\frontend
start "Aurora-Frontend" cmd /c "npm run dev"

echo.
echo === Aurora is running ===
echo Dashboard : http://localhost:3000
echo API       : http://localhost:8000
echo Swagger   : http://localhost:8000/docs
echo.
pause
