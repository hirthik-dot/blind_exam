@echo off
title Install Cloudflared - Blind Exam
color 0B

echo.
echo  ============================================
echo    Installing Cloudflared (Windows)
echo  ============================================
echo.

:: Check if already installed
where cloudflared >nul 2>nul
if %errorlevel% equ 0 (
    echo  [OK] cloudflared is already installed!
    cloudflared --version
    echo.
    goto :next_steps
)

echo  Installing via winget...
echo.

winget install --id Cloudflare.cloudflared --accept-source-agreements --accept-package-agreements

if %errorlevel% equ 0 (
    color 0A
    echo.
    echo  [SUCCESS] cloudflared installed!
    echo.
) else (
    color 0C
    echo.
    echo  [ERROR] Installation failed!
    echo.
    echo  Try these alternatives:
    echo    1. Download manually from:
    echo       https://github.com/cloudflare/cloudflared/releases/latest
    echo       (Download cloudflared-windows-amd64.msi)
    echo.
    echo    2. Using Chocolatey:
    echo       choco install cloudflared
    echo.
    pause
    exit /b 1
)

:next_steps
echo  ============================================
echo    NEXT STEPS
echo  ============================================
echo.
echo  If you are the TUNNEL OWNER (creating the tunnel):
echo    1. Run: cloudflared tunnel login
echo    2. Run: cloudflared tunnel create blind-exam-backend
echo    3. Copy config.yml.template to %%USERPROFILE%%\.cloudflared\config.yml
echo    4. Edit config.yml with your Tunnel ID
echo.
echo  If you are the TEAMMATE (running the tunnel):
echo    1. Copy the .json credentials file to %%USERPROFILE%%\.cloudflared\
echo    2. Copy config.yml to %%USERPROFILE%%\.cloudflared\
echo    3. Edit config.yml to update the credentials-file path
echo    4. Run start-tunnel.bat
echo.
echo  ============================================
echo.
echo  IMPORTANT: Close and reopen your terminal
echo  after installation for cloudflared to be in PATH!
echo.
pause
