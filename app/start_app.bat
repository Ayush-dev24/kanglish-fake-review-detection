@echo off
:: Kanglish Review Veracity Research Application - Windows Launcher
:: Starts the FastAPI backend and opens the frontend in the default browser.

setlocal enabledelayedexpansion

set APP_DIR=%~dp0
set BACKEND_DIR=%APP_DIR%backend
set PORT=8000
set URL=http://127.0.0.1:%PORT%

echo ==========================================
echo Kanglish Review Veracity Research App
echo ==========================================
echo.

:: Check Python
where python >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found in PATH.
    echo Please install Python from https://python.org and try again.
    pause
    exit /b 1
)

:: Change to backend directory
cd /d "%BACKEND_DIR%"
if errorlevel 1 (
    echo ERROR: Could not find backend directory at %BACKEND_DIR%
    pause
    exit /b 1
)

:: Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo WARNING: Some dependencies may not have installed correctly.
    echo Continuing anyway...
)

:: Check if port is already in use
echo Checking port %PORT%...
netstat -an | findstr :%PORT% >nul 2>&1
if errorlevel 0 (
    echo Port %PORT% appears to be in use. Attempting to start anyway...
) else (
    echo Port %PORT% is available.
)

echo.
echo Starting backend server on %URL%...
echo Press Ctrl+C to stop the server.
echo.

:: Start uvicorn
python -m uvicorn api:app --host 127.0.0.1 --port %PORT% --no-access-log
endlocal
