@echo off
REM ResearchAI - Frontend Only Startup Script for Windows

echo.
echo ====================================================================
echo   Multi-Agent AI Research Assistant - FRONTEND ONLY
echo ====================================================================
echo.

setlocal enabledelayedexpansion

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from nodejs.org
    pause
    exit /b 1
)

echo.
echo ✅ Node.js found
echo.

REM Check if backend is running
echo Checking if backend is running on port 8000...
netstat -ano | findstr :8000 >nul 2>&1
if errorlevel 1 (
    echo.
    echo ⚠️  WARNING: Backend server is NOT running on port 8000
    echo    You must start the backend first before using the frontend
    echo.
    echo    Start backend with: START_BACKEND.bat
    echo.
)

cd /d frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
    if errorlevel 1 (
        echo ERROR: npm install failed
        pause
        exit /b 1
    )
)

echo.
echo ====================================================================
echo   STARTING FRONTEND SERVER
echo ====================================================================
echo.
echo 🌐 Frontend starting on: http://localhost:3000
echo 🔗 Backend API: http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.
echo ====================================================================
echo.

call npm start

pause
