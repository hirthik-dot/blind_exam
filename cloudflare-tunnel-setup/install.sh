#!/bin/bash

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

echo ""
echo -e "${CYAN}${BOLD}============================================${NC}"
echo -e "${CYAN}${BOLD}  Installing Cloudflared${NC}"
echo -e "${CYAN}${BOLD}============================================${NC}"
echo ""

# Check if already installed
if command -v cloudflared &> /dev/null; then
    echo -e "  ${GREEN}[OK] cloudflared is already installed!${NC}"
    cloudflared --version
    echo ""
else
    # Detect OS
    OS="$(uname -s)"
    case "$OS" in
        Darwin)
            echo -e "  Detected: ${BOLD}macOS${NC}"
            echo ""
            if command -v brew &> /dev/null; then
                echo "  Installing via Homebrew..."
                brew install cloudflared
            else
                echo -e "  ${YELLOW}Homebrew not found. Installing Homebrew first...${NC}"
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
                brew install cloudflared
            fi
            ;;
        Linux)
            echo -e "  Detected: ${BOLD}Linux${NC}"
            echo ""
            if command -v apt-get &> /dev/null; then
                echo "  Installing via apt (Debian/Ubuntu)..."
                curl -L https://pkg.cloudflare.com/cloudflared-stable-linux-amd64.deb -o /tmp/cloudflared.deb
                sudo dpkg -i /tmp/cloudflared.deb
                rm /tmp/cloudflared.deb
            elif command -v yum &> /dev/null; then
                echo "  Installing via rpm (CentOS/RHEL)..."
                curl -L https://pkg.cloudflare.com/cloudflared-stable-linux-amd64.rpm -o /tmp/cloudflared.rpm
                sudo rpm -i /tmp/cloudflared.rpm
                rm /tmp/cloudflared.rpm
            else
                echo "  Installing binary directly..."
                curl -L https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -o /tmp/cloudflared
                chmod +x /tmp/cloudflared
                sudo mv /tmp/cloudflared /usr/local/bin/
            fi
            ;;
        *)
            echo -e "  ${RED}[ERROR] Unsupported OS: $OS${NC}"
            echo "  Please install manually from:"
            echo "  https://github.com/cloudflare/cloudflared/releases/latest"
            exit 1
            ;;
    esac

    # Verify installation
    echo ""
    if command -v cloudflared &> /dev/null; then
        echo -e "  ${GREEN}[SUCCESS] cloudflared installed!${NC}"
        cloudflared --version
    else
        echo -e "  ${RED}[ERROR] Installation may have failed.${NC}"
        echo "  Try restarting your terminal, or install manually:"
        echo "  https://github.com/cloudflare/cloudflared/releases/latest"
        exit 1
    fi
fi

echo ""
echo -e "${CYAN}============================================${NC}"
echo -e "${CYAN}  NEXT STEPS${NC}"
echo -e "${CYAN}============================================${NC}"
echo ""
echo -e "  If you are the ${BOLD}TUNNEL OWNER${NC} (creating the tunnel):"
echo "    1. Run: cloudflared tunnel login"
echo "    2. Run: cloudflared tunnel create blind-exam-backend"
echo "    3. Copy config.yml.template to ~/.cloudflared/config.yml"
echo "    4. Edit config.yml with your Tunnel ID"
echo ""
echo -e "  If you are the ${BOLD}TEAMMATE${NC} (running the tunnel):"
echo "    1. Copy the .json credentials file to ~/.cloudflared/"
echo "    2. Copy config.yml to ~/.cloudflared/"
echo "    3. Edit config.yml to update the credentials-file path"
echo "    4. Run ./start-tunnel.sh"
echo ""
echo -e "${CYAN}============================================${NC}"
echo ""
