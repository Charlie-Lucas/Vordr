#!/bin/bash
set -euo pipefail

# Couleurs
BLUE='\033[0;34m'
GREEN='\033[0;32m'
RESET='\033[0m'

ENV=${1:-dev}

echo -e "${BLUE}🚀 Starting Vordr development environment (${ENV})...${RESET}"

# Démarrer les services Docker
docker compose -f .infrastructure/docker/compose/docker-compose.${ENV}.yml up -d

echo ""
echo -e "${GREEN}✅ Environment started!${RESET}"
echo ""
echo -e "${BLUE}Services running:${RESET}"
docker compose -f .infrastructure/docker/compose/docker-compose.${ENV}.yml ps

echo ""
echo -e "${BLUE}To view logs:${RESET}"
echo "  make infra-logs"
echo ""
echo -e "${BLUE}To stop:${RESET}"
echo "  make infra-down"
