@echo off
REM ResearchAI - Startup Script for Windows
REM This script starts both the backend and frontend servers

echo.
echo ====================================================================
echo   Multi-Agent AI Research Assistant - Startup Script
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

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from nodejs.org
    pause
    exit /b 1
)

echo.
echo ✅ Python and Node.js found
echo.

REM Create .env file if it doesn't exist
if not exist "backend\.env" (
    echo Creating .env file from template...
    if exist "backend\.env.example" (
        copy "backend\.env.example" "backend\.env"
        echo ⚠️  Please edit backend\.env and add your API keys
    )
)

echo.
echo ====================================================================
echo   STARTING BACKEND SERVER (Port 8000)
echo ====================================================================
echo.
echo The backend will start in a new window...
echo.

REM Start backend in new window
cd /d backend
start "ResearchAI Backend" cmd /k "python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

REM Wait for backend to start
echo Waiting for backend to start (10 seconds)...
timeout /t 10 /nobreak

echo.
echo ====================================================================
echo   STARTING FRONTEND SERVER (Port 3000)
echo ====================================================================
echo.

REM Go back to root and start frontend
cd /d ..
cd /d frontend

REM Check if node_modules exists, if not run npm install
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

echo Starting frontend...
call npm start

pause
