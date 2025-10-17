# MCP Servers Guide

Guide complet pour comprendre, utiliser et créer des serveurs MCP (Model Context Protocol) dans Vordr.

## Qu'est-ce qu'un Serveur MCP ?

Un serveur MCP étend les capacités de GitHub Copilot en lui donnant accès à :

- 🗄️ **Bases de données** (requêtes SQL sécurisées)
- 🌐 **APIs externes** (appels HTTP authentifiés)
- 📁 **Systèmes de fichiers** (analyse de structures complexes)
- 🔧 **Outils personnalisés** (logique métier spécifique)

## Serveurs Disponibles

### 1. Database Server

**Accès sécurisé à PostgreSQL**

**Tools** :

- `query_database` : Exécuter des requêtes SELECT
- `list_tables` : Lister toutes les tables
- `describe_table` : Obtenir le schéma d'une table

**Utilisation** :

```text
@mcp-database Quelles sont les tables disponibles ?
@mcp-database Montre-moi les 10 derniers utilisateurs créés
@mcp-database Quelle est la structure de la table 'products' ?
```

**Configuration** (`.env`) :

```env
# PostgreSQL
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=vordr_db
POSTGRES_USER=vordr
POSTGRES_PASSWORD=your_secure_password
```

**Sécurité** :

- ✅ Seules les requêtes SELECT sont autorisées
- ✅ Pas de DROP, DELETE, UPDATE possibles
- ✅ Timeout de 30 secondes par requête
- ✅ Limitation du nombre de résultats (1000 max)

### 2. API Client Server

**Effectuer des requêtes HTTP vers des APIs externes**

**Tools** :

- `api_get` : Requête GET
- `api_post` : Requête POST
- `api_put` : Requête PUT
- `api_delete` : Requête DELETE

**Utilisation** :

```text
@mcp-api-client GET https://api.github.com/users/octocat
@mcp-api-client POST https://api.example.com/users avec {"name": "John"}
```

**Configuration** (`.env`) :

```env
# API Client
API_BASE_URL=https://api.example.com
AUTH_TYPE=bearer  # ou 'basic', 'api_key', 'none'
API_TOKEN=your_api_token
ALLOWED_ENDPOINTS=users,products,orders
RATE_LIMIT=60
REQUEST_TIMEOUT=30
```

**Sécurité** :

- ✅ Rate limiting configurable
- ✅ Liste blanche d'endpoints
- ✅ Timeout de requête
- ✅ Support d'authentification multiple

### 3. File Analyzer Server *(À venir)*

**Analyse approfondie de structures de fichiers complexes**

**Tools prévus** :

- `analyze_structure` : Analyser l'arborescence complète
- `find_dependencies` : Trouver les dépendances entre fichiers
- `extract_symbols` : Extraire les symboles (fonctions, classes, etc.)

## Utiliser un Serveur MCP

### Configuration Initiale

Les serveurs sont définis dans **`config/mcp.json`** :

```json
{
  "mcpServers": {
    "mcp-database": {
      "type": "stdio",
      "command": "docker",
      "args": ["exec", "-i", "mcp-database", "python", "src/server.py"],
      "env": {
        "POSTGRES_HOST": "${input:postgres-host}",
        "POSTGRES_PASSWORD": "${input:postgres-password}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "postgres-password",
      "password": true,
      "description": "PostgreSQL password"
    }
  ]
}
```

### Démarrer un Serveur

```bash
# Démarrer un serveur spécifique
make mcp-database

# Ou démarrer tous les services
make dev
```

### Interagir avec Copilot

Dans le **Copilot Chat**, utilisez `@` pour cibler un serveur :

```text
@mcp-database Affiche toutes les tables
```

Copilot utilise automatiquement les tools disponibles du serveur.

## Créer un Nouveau Serveur MCP

### Méthode Rapide

```bash
# Générer la structure de base
make mcp-create NAME=my-custom-server

# Structure créée :
# mcp-servers/my-custom-server/
# ├── src/
# │   └── server.py
# ├── Dockerfile
# ├── requirements.txt
# └── README.md
```

### Structure Manuelle

#### 1. Créer la Structure

```bash
mkdir -p mcp-servers/my-server/src
cd mcp-servers/my-server
```

#### 2. Créer `src/server.py`

```python
"""
Custom MCP Server

PERSONNALISATION :
- Adapter les tools à votre besoin
- Configurer via variables d'environnement
- Sécuriser les opérations sensibles
"""

import os
import asyncio
from mcp import Server, Tool
from mcp.server.stdio import stdio_server

class CustomMCPServer:
    def __init__(self):
        self.server = Server("my-server")
        self.api_key = os.getenv("API_KEY", "")
        self._register_tools()

    def _register_tools(self):
        """Enregistrer les tools disponibles"""

        @self.server.list_tools()
        async def list_tools():
            return [
                Tool(
                    name="custom_action",
                    description="Effectuer une action personnalisée",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "param1": {
                                "type": "string",
                                "description": "Premier paramètre"
                            },
                            "param2": {
                                "type": "number",
                                "description": "Deuxième paramètre",
                                "default": 10
                            }
                        },
                        "required": ["param1"]
                    }
                )
            ]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict):
            """Exécuter un tool"""

            if name == "custom_action":
                try:
                    param1 = arguments["param1"]
                    param2 = arguments.get("param2", 10)

                    # Votre logique ici
                    result = self._perform_action(param1, param2)

                    return {
                        "data": result,
                        "status": "success"
                    }
                except Exception as e:
                    return {
                        "error": str(e),
                        "status": "error"
                    }

            return {"error": "Tool not found", "status": "error"}

    def _perform_action(self, param1: str, param2: int) -> dict:
        """Logique métier"""
        return {
            "param1": param1,
            "param2": param2,
            "result": f"Processed {param1} with value {param2}"
        }

async def main():
    server = CustomMCPServer()
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(read_stream, write_stream)

if __name__ == "__main__":
    asyncio.run(main())
```

#### 3. Créer `requirements.txt`

```text
mcp>=0.1.0
python-dotenv>=1.0.0
# Ajouter vos dépendances
```

#### 4. Créer `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Sécurité : utilisateur non-root
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Variables d'environnement par défaut
ENV API_KEY=""
ENV LOG_LEVEL="INFO"

ENTRYPOINT ["python", "src/server.py"]
```

#### 5. Créer `README.md`

```markdown
# My Custom MCP Server

## Description

[Expliquer le rôle du serveur]

## Tools

### `custom_action`

Effectue une action personnalisée.

**Paramètres** :

- `param1` (string, requis) : Description
- `param2` (number, optionnel, défaut: 10) : Description

**Exemple** :

\`\`\`json
{
  "param1": "value",
  "param2": 20
}
\`\`\`

## Configuration

### Variables d'Environnement

- `API_KEY` : Clé API pour l'authentification
- `LOG_LEVEL` : Niveau de log (DEBUG, INFO, WARNING, ERROR)

## Développement Local

\`\`\`bash
pip install -r requirements.txt
export API_KEY=your_key
python src/server.py
\`\`\`

## Build Docker

\`\`\`bash
docker build -t mcp-my-server .
docker run -e API_KEY=your_key mcp-my-server
\`\`\`
```

#### 6. Enregistrer dans `config/mcp.json`

```json
{
  "mcpServers": {
    "mcp-my-server": {
      "type": "stdio",
      "command": "docker",
      "args": ["exec", "-i", "mcp-my-server", "python", "src/server.py"],
      "env": {
        "API_KEY": "${input:my-server-api-key}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "my-server-api-key",
      "password": true,
      "description": "API Key for My Server"
    }
  ]
}
```

#### 7. Ajouter au `docker-compose.dev.yml`

```yaml
services:
  mcp-my-server:
    build:
      context: ../../../mcp-servers/my-server
      dockerfile: Dockerfile
    container_name: mcp-my-server
    environment:
      - API_KEY=${MY_SERVER_API_KEY}
      - LOG_LEVEL=${LOG_LEVEL:-INFO}
    networks:
      - mcp-network
    restart: unless-stopped
```

### Tester Votre Serveur

```bash
# Build et démarrage
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml build mcp-my-server
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml up -d mcp-my-server

# Voir les logs
docker logs -f mcp-my-server

# Tester dans VS Code
# 1. Recharger MCP servers (Command Palette → "Refresh MCP Servers")
# 2. Dans Copilot Chat : @mcp-my-server test the custom_action tool
```

## Patterns Avancés

### Gestion d'État

```python
class StatefulMCPServer:
    def __init__(self):
        self.server = Server("stateful-server")
        self.cache = {}  # État partagé entre appels

    def _perform_action_with_cache(self, key: str):
        if key in self.cache:
            return self.cache[key]

        result = expensive_operation(key)
        self.cache[key] = result
        return result
```

### Rate Limiting

```python
import time
from collections import deque

class RateLimitedServer:
    def __init__(self):
        self.server = Server("rate-limited")
        self.requests = deque()
        self.max_requests_per_minute = 60

    def _check_rate_limit(self) -> bool:
        now = time.time()
        # Nettoyer les requêtes anciennes
        while self.requests and self.requests[0] < now - 60:
            self.requests.popleft()

        if len(self.requests) >= self.max_requests_per_minute:
            return False

        self.requests.append(now)
        return True
```

### Authentification Multiple

```python
class AuthenticatedServer:
    def __init__(self):
        self.auth_type = os.getenv("AUTH_TYPE", "none")
        self.api_key = os.getenv("API_KEY", "")

    def _get_auth_headers(self) -> dict:
        if self.auth_type == "bearer":
            return {"Authorization": f"Bearer {self.api_key}"}
        elif self.auth_type == "api_key":
            return {"X-API-Key": self.api_key}
        elif self.auth_type == "basic":
            import base64
            token = base64.b64encode(self.api_key.encode()).decode()
            return {"Authorization": f"Basic {token}"}
        return {}
```

## Debugging

### Logs Détaillés

```python
import logging

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("mcp-server")

# Dans vos tools
logger.info(f"Tool called: {name} with args: {arguments}")
logger.error(f"Error in tool: {str(e)}")
```

### Test Unitaire Local

```python
# tests/test_server.py
import pytest
from mcp_servers.my_server.src.server import CustomMCPServer

def test_perform_action():
    server = CustomMCPServer()
    result = server._perform_action("test", 42)
    assert result["param1"] == "test"
    assert result["param2"] == 42
```

### Docker Logs

```bash
# Logs en temps réel
make mcp-my-server-logs

# Logs avec timestamps
docker logs --timestamps mcp-my-server

# Dernières 100 lignes
docker logs --tail 100 mcp-my-server
```

## Sécurité

### Checklist

- [ ] **Validation des entrées** : Vérifier tous les paramètres
- [ ] **Rate limiting** : Limiter les appels par minute
- [ ] **Timeout** : Définir un timeout pour opérations longues
- [ ] **Secrets** : Utiliser variables d'environnement, jamais de hardcoding
- [ ] **Utilisateur non-root** : Docker avec user dédié
- [ ] **Opérations restreintes** : Principe du moindre privilège
- [ ] **Logs** : Tracer les actions, jamais les secrets

### Exemples de Validation

```python
def _validate_input(self, value: str, max_length: int = 255) -> bool:
    if not value or len(value) > max_length:
        raise ValueError(f"Invalid input: must be 1-{max_length} characters")

    # Éviter les injections
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT"]
    if any(word in value.upper() for word in forbidden):
        raise ValueError("Forbidden operation detected")

    return True
```

## Ressources

- [MCP Protocol Specification](https://modelcontextprotocol.io/)
- [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Exemples de serveurs](../mcp-servers/)

## Prochaines Étapes

- [Configuration Infrastructure](./06-infrastructure.md)
- [Référence des Variables d'Environnement](../reference/environment-variables.md)
