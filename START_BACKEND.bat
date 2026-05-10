@echo off
REM ResearchAI - Backend Only Startup Script for Windows

echo.
echo ====================================================================
echo   Multi-Agent AI Research Assistant - BACKEND ONLY
echo ====================================================================
echo.

setlocal enabledelayedexpansion

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.10+ from python.org
    pause
    exit /b 1
)

echo.
echo ✅ Python found
echo.

REM Check if .env exists
if not exist "backend\.env" (
    echo ⚠️  .env file not found. Creating from template...
    if exist "backend\.env.example" (
        copy "backend\.env.example" "backend\.env"
        echo ⚠️  IMPORTANT: Edit backend\.env and add your API keys!
        echo    - OPENAI_API_KEY (or use free GROQ_API_KEY)
        echo    - NEWS_API_KEY (optional, free from newsapi.org)
        echo    - WEATHER_API_KEY (optional, free from openweathermap.org)
    ) else (
        echo ERROR: .env.example not found!
        pause
        exit /b 1
    )
)

echo.
echo Testing dependencies...
cd /d backend

REM Install requirements if needed
python -m pip install -q -r requirements.txt 2>nul

echo.
echo ====================================================================
echo   STARTING BACKEND SERVER
echo ====================================================================
echo.
echo 🚀 Backend starting on: http://localhost:8000
echo 📊 Health check: http://localhost:8000/api/health
echo 💬 Chat API: http://localhost:8000/api/chat
echo 🔍 Research API: http://localhost:8000/api/research
echo.
echo Press Ctrl+C to stop the server
echo.
echo ====================================================================
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
