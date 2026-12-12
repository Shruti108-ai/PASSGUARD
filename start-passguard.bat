
@echo off
title PASSGUARD Launcher

set "PROJECT_DIR=%~dp0"

echo Starting PASSGUARD...

start "PASSGUARD Backend" cmd /k "cd /d ""%PROJECT_DIR%"" && call "".venv\Scripts\activate.bat"" && python -m uvicorn backend.main:app --host 0.0.0.0 --port 8001"

timeout /t 3 /nobreak >nul

start "PASSGUARD Frontend" cmd /k "cd /d ""%PROJECT_DIR%frontend"" && npm run dev -- --host 0.0.0.0

timeout /t 5 /nobreak >nul

start "" http://localhost:5173

echo PASSGUARD launch commands started.
