#!/bin/bash
set -euo pipefail

# Couleurs
BLUE='\033[0;34m'
GREEN='\033[0;32m'
RED='\033[0;31m'
RESET='\033[0m'

SERVER_NAME=$1

if [ -z "$SERVER_NAME" ]; then
    echo -e "${RED}Usage: $0 <server-name>${RESET}"
    exit 1
fi

TARGET_DIR="mcp-servers/${SERVER_NAME}"

if [ -d "$TARGET_DIR" ]; then
    echo -e "${RED}❌ Server ${SERVER_NAME} already exists!${RESET}"
    exit 1
fi

echo -e "${BLUE}Creating new MCP server: ${SERVER_NAME}...${RESET}"

# Créer la structure
mkdir -p "${TARGET_DIR}/src"

# Créer server.py basique
cat > "${TARGET_DIR}/src/server.py" << 'EOF'
"""
MCP Server Template

POINTS DE PERSONNALISATION :
- Ajouter vos propres tools
- Configurer via variables d'environnement
- Adapter la logique métier
"""

import os
import asyncio
from mcp import Server, Tool
from mcp.server.stdio import stdio_server

class CustomMCPServer:
    def __init__(self):
        self.server = Server("SERVERNAME")
        self._register_tools()

    def _register_tools(self):
        @self.server.list_tools()
        async def list_tools():
            return [
                Tool(
                    name="example_tool",
                    description="Description du tool",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "param": {"type": "string"}
                        }
                    }
                )
            ]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict):
            if name == "example_tool":
                return {"data": "result", "status": "success"}

async def main():
    server = CustomMCPServer()
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(read_stream, write_stream)

if __name__ == "__main__":
    asyncio.run(main())
EOF

# Remplacer SERVERNAME
sed -i "s/SERVERNAME/${SERVER_NAME}/g" "${TARGET_DIR}/src/server.py"

# Créer Dockerfile
cat > "${TARGET_DIR}/Dockerfile" << EOF
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

ENTRYPOINT ["python", "src/server.py"]
EOF

# Créer requirements.txt
cat > "${TARGET_DIR}/requirements.txt" << EOF
mcp>=0.1.0
python-dotenv>=1.0.0
EOF

# Créer README.md
cat > "${TARGET_DIR}/README.md" << EOF
# ${SERVER_NAME} MCP Server

## Description

[Décrire le rôle de ce serveur]

## Tools Exposés

### \`example_tool\`

[Description du tool]

## Configuration

### Variables d'Environnement

- \`VAR1\`: Description
- \`VAR2\`: Description

## Développement

\`\`\`bash
pip install -r requirements.txt
python src/server.py
\`\`\`

## Build Docker

\`\`\`bash
docker build -t mcp-${SERVER_NAME} .
\`\`\`
EOF

echo -e "${GREEN}✅ Server ${SERVER_NAME} created successfully!${RESET}"
echo ""
echo -e "${BLUE}Next steps:${RESET}"
echo "  1. cd ${TARGET_DIR}"
echo "  2. Edit src/server.py to implement your tools"
echo "  3. Update README.md with documentation"
echo "  4. Add to config/mcp.json"
echo "  5. Test with: python src/server.py"
