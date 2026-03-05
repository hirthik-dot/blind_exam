@echo off
title Blind Exam - Cloudflare Tunnel
color 0A

echo.
echo  ============================================
echo    Blind Exam Backend - Cloudflare Tunnel
echo  ============================================
echo.
echo  This script connects your local Flask backend
echo  (port 5000) to the internet via Cloudflare Tunnel.
echo.
echo  IMPORTANT: Make sure Flask is already running!
echo  (In another terminal: cd backend ^& python app.py)
echo.
echo  --------------------------------------------
echo.

:: Check if cloudflared is installed
where cloudflared >nul 2>nul
if %errorlevel% neq 0 (
    color 0C
    echo  [ERROR] cloudflared is not installed or not in PATH!
    echo.
    echo  To install, run install.bat or:
    echo    winget install --id Cloudflare.cloudflared
    echo.
    echo  Then restart this terminal.
    echo.
    pause
    exit /b 1
)

:: Determine config file location
set CONFIG_FILE=%USERPROFILE%\.cloudflared\config.yml
if not exist "%CONFIG_FILE%" (
    :: Try local config.yml
    set CONFIG_FILE=%~dp0config.yml
)

if not exist "%CONFIG_FILE%" (
    color 0E
    echo  [WARNING] No config.yml found!
    echo.
    echo  Looked in:
    echo    1. %USERPROFILE%\.cloudflared\config.yml
    echo    2. %~dp0config.yml
    echo.
    echo  Starting quick tunnel instead (temporary URL)...
    echo  Note: This URL changes every time you restart!
    echo.
    echo  --------------------------------------------
    echo.
    cloudflared tunnel --url http://localhost:5000
    goto :end
)

echo  [OK] Found config: %CONFIG_FILE%
echo  [OK] Starting named tunnel: blind-exam-backend
echo.
echo  Your backend will be available at your tunnel URL.
echo  Press Ctrl+C to stop the tunnel.
echo.
echo  ============================================
echo.

cloudflared tunnel --config "%CONFIG_FILE%" run blind-exam-backend

if %errorlevel% neq 0 (
    color 0C
    echo.
    echo  [ERROR] Tunnel failed to start!
    echo.
    echo  Common fixes:
    echo    1. Make sure Flask is running (python app.py)
    echo    2. Check credentials file path in config.yml
    echo    3. Run: cloudflared tunnel list
    echo.
)

:end
echo.
echo  Tunnel stopped.
pause
