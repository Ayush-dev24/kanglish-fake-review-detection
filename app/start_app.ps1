#!/usr/bin/env pwsh
# Kanglish Review Veracity Research Application - PowerShell Launcher
# Starts the FastAPI backend and opens the frontend in the default browser.

$ErrorActionPreference = "Stop"

$appDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$backendDir = Join-Path $appDir "backend"
$port = 8000
$url = "http://127.0.0.1:$port"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Kanglish Review Veracity Research App" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: Python not found in PATH." -ForegroundColor Red
    Write-Host "Please install Python from https://python.org and try again." -ForegroundColor Red
    pause
    exit 1
}

# Change to backend directory
Push-Location $backendDir
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Could not find backend directory at $backendDir" -ForegroundColor Red
    pause
    exit 1
}

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
& python -m pip install -r requirements.txt > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARNING: Some dependencies may not have installed correctly." -ForegroundColor Yellow
    Write-Host "Continuing anyway..." -ForegroundColor Yellow
}

# Check if port is already in use
Write-Host "Checking port $port..." -ForegroundColor Yellow
$portInUse = netstat -an | Select-String ":$port" -ErrorAction SilentlyContinue
if ($portInUse) {
    Write-Host "Port $port appears to be in use. Attempting to start anyway..." -ForegroundColor Yellow
} else {
    Write-Host "Port $port is available." -ForegroundColor Green
}

Write-Host ""
Write-Host "Starting backend server on $url..." -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server." -ForegroundColor Green
Write-Host ""

# Start uvicorn
python -m uvicorn api:app --host 127.0.0.1 --port $port --no-access-log
Pop-Location
