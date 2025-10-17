#!/bin/bash
set -euo pipefail

# Couleurs
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
RESET='\033[0m'

echo -e "${BLUE}🚀 Setting up Vordr Framework...${RESET}"

# Vérifier prérequis
echo -e "${BLUE}Checking prerequisites...${RESET}"

if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker is required but not installed${RESET}"
    exit 1
fi
echo -e "${GREEN}  ✓ Docker found${RESET}"

if ! command -v docker compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose is required but not installed${RESET}"
    exit 1
fi
echo -e "${GREEN}  ✓ Docker Compose found${RESET}"

# Copier .env si n'existe pas
if [ ! -f .env ]; then
    echo -e "${BLUE}Creating .env from example...${RESET}"
    cp config/env/.env.example .env
    echo -e "${YELLOW}⚠️  Please edit .env with your configuration${RESET}"
else
    echo -e "${GREEN}  ✓ .env already exists${RESET}"
fi

# Installer dépendances MCP servers (si Python est disponible)
if command -v pip &> /dev/null; then
    echo -e "${BLUE}Installing MCP server dependencies...${RESET}"
    for server in mcp-servers/*/; do
        if [ -f "$server/requirements.txt" ]; then
            echo -e "  - $(basename $server)"
            pip install -q -r "$server/requirements.txt" || echo -e "${YELLOW}  ⚠️  Failed to install dependencies for $(basename $server)${RESET}"
        fi
    done
else
    echo -e "${YELLOW}⚠️  Python/pip not found, skipping MCP dependencies installation${RESET}"
    echo -e "${YELLOW}   Dependencies will be installed in Docker containers${RESET}"
fi

echo ""
echo -e "${GREEN}✅ Setup complete!${RESET}"
echo ""
echo -e "${BLUE}Next steps:${RESET}"
echo "  1. Edit .env with your configuration"
echo "  2. Run 'make dev' to start development environment"
echo "  3. Open VS Code and start coding with Copilot!"
