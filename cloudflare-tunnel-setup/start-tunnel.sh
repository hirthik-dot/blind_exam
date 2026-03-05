#!/bin/bash

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m' # No Color

echo ""
echo -e "${CYAN}${BOLD}============================================${NC}"
echo -e "${CYAN}${BOLD}  Blind Exam Backend - Cloudflare Tunnel${NC}"
echo -e "${CYAN}${BOLD}============================================${NC}"
echo ""
echo -e "  This script connects your local Flask backend"
echo -e "  (port 5000) to the internet via Cloudflare Tunnel."
echo ""
echo -e "  ${YELLOW}IMPORTANT: Make sure Flask is already running!${NC}"
echo -e "  (In another terminal: cd backend && python app.py)"
echo ""
echo -e "  --------------------------------------------"
echo ""

# Check if cloudflared is installed
if ! command -v cloudflared &> /dev/null; then
    echo -e "  ${RED}[ERROR] cloudflared is not installed!${NC}"
    echo ""
    echo -e "  To install:"
    echo -e "    macOS:  brew install cloudflared"
    echo -e "    Linux:  Run ./install.sh"
    echo ""
    exit 1
fi

echo -e "  ${GREEN}[OK]${NC} cloudflared found: $(cloudflared --version 2>&1 | head -1)"

# Determine config file location
CONFIG_FILE="$HOME/.cloudflared/config.yml"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if [ ! -f "$CONFIG_FILE" ]; then
    CONFIG_FILE="$SCRIPT_DIR/config.yml"
fi

if [ ! -f "$CONFIG_FILE" ]; then
    echo -e "  ${YELLOW}[WARNING] No config.yml found!${NC}"
    echo ""
    echo -e "  Looked in:"
    echo -e "    1. $HOME/.cloudflared/config.yml"
    echo -e "    2. $SCRIPT_DIR/config.yml"
    echo ""
    echo -e "  ${YELLOW}Starting quick tunnel instead (temporary URL)...${NC}"
    echo -e "  Note: This URL changes every time you restart!"
    echo ""
    echo -e "  --------------------------------------------"
    echo ""
    cloudflared tunnel --url http://localhost:5000
    exit $?
fi

echo -e "  ${GREEN}[OK]${NC} Found config: $CONFIG_FILE"
echo -e "  ${GREEN}[OK]${NC} Starting named tunnel: blind-exam-backend"
echo ""
echo -e "  Your backend will be available at your tunnel URL."
echo -e "  Press ${BOLD}Ctrl+C${NC} to stop the tunnel."
echo ""
echo -e "${CYAN}  ============================================${NC}"
echo ""

cloudflared tunnel --config "$CONFIG_FILE" run blind-exam-backend
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo ""
    echo -e "  ${RED}[ERROR] Tunnel failed to start! (exit code: $EXIT_CODE)${NC}"
    echo ""
    echo -e "  Common fixes:"
    echo -e "    1. Make sure Flask is running (python app.py)"
    echo -e "    2. Check credentials file path in config.yml"
    echo -e "    3. Run: cloudflared tunnel list"
    echo ""
fi

echo ""
echo -e "  ${YELLOW}Tunnel stopped.${NC}"
