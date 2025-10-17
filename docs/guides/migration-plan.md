# Guide de Migration - Architecture Vordr

**Version** : 1.0
**Date** : 2025-10-17
**Auteur** : Équipe Vordr

## Vue d'Ensemble

Ce guide détaille la migration de la structure actuelle du projet Vordr vers l'architecture documentée dans les ADR.

## Objectifs de la Migration

1. ✅ Séparer infrastructure du code
2. ✅ Organiser la configuration de manière centralisée
3. ✅ Clarifier le rôle de chaque composant
4. ✅ Faciliter la personnalisation par l'utilisateur

## État Actuel vs État Cible

### Structure Actuelle

```text
Vordr/
├── .github/
├── .vscode/
├── mcp-servers/database/
├── tests/
├── docker-compose.yml
├── .env.example
├── mcp.json
├── .prettierrc.json
└── README.md
```

### Structure Cible

```text
Vordr/
├── .infrastructure/
│   └── docker/
│       ├── compose/
│       │   ├── docker-compose.dev.yml
│       │   ├── docker-compose.test.yml
│       │   └── docker-compose.prod.yml
│       └── base/
│           ├── node.Dockerfile
│           └── python.Dockerfile
├── .github/
├── .vscode/
├── mcp-servers/
│   ├── database/
│   ├── api-client/
│   ├── file-analyzer/
│   └── _template/
├── scripts/
├── config/
│   ├── env/
│   ├── mcp.json
│   ├── eslint/
│   ├── prettier/
│   └── typescript/
├── docs/
│   ├── architecture/
│   ├── guides/
│   └── reference/
├── tests/
├── Makefile
└── README.md
```

## Plan de Migration

### Prérequis

- [ ] Git repository propre (aucune modification non commitée)
- [ ] Backup du projet actuel
- [ ] Docker installé et fonctionnel
- [ ] Node.js/npm installés (si applicable)
- [ ] Python 3.8+ installé (pour serveurs MCP)

### Phase 1 : Backup et Préparation

```bash
# 1. Créer une branche pour la migration
git checkout -b migration/architecture-restructure

# 2. Commit de l'état actuel
git add -A
git commit -m "chore: snapshot avant migration architecture"

# 3. Créer un tag de backup
git tag backup-pre-migration

# 4. Vérifier l'état
git status
```

### Phase 2 : Création de la Structure

#### 2.1 Créer les Nouveaux Dossiers

```bash
# Infrastructure
mkdir -p .infrastructure/docker/compose
mkdir -p .infrastructure/docker/base
mkdir -p .infrastructure/kubernetes/{deployments,services}
mkdir -p .infrastructure/monitoring

# Configuration
mkdir -p config/env
mkdir -p config/eslint
mkdir -p config/prettier
mkdir -p config/typescript

# Scripts
mkdir -p scripts

# Documentation
mkdir -p docs/architecture
mkdir -p docs/guides
mkdir -p docs/reference

# MCP Servers
mkdir -p mcp-servers/{api-client,file-analyzer,_template}

# Tests
mkdir -p tests/{infrastructure,mcp-servers,config}
```

#### 2.2 Créer les README.md

```bash
# README.md pour chaque dossier majeur
touch .infrastructure/README.md
touch mcp-servers/README.md
touch scripts/README.md
touch config/README.md
touch docs/README.md
```

### Phase 3 : Migration de l'Infrastructure

#### 3.1 Docker Compose

```bash
# Copier et adapter docker-compose.yml
cp docker-compose.yml .infrastructure/docker/compose/docker-compose.dev.yml

# Créer les variantes
cp .infrastructure/docker/compose/docker-compose.dev.yml \
   .infrastructure/docker/compose/docker-compose.test.yml

cp .infrastructure/docker/compose/docker-compose.dev.yml \
   .infrastructure/docker/compose/docker-compose.prod.yml
```

**Modifications nécessaires dans les docker-compose.*.yml** :

```yaml
# Mettre à jour les build contexts
services:
  mcp-database:
    build:
      context: ../../../mcp-servers/database  # Ajuster le chemin
```

#### 3.2 Dockerfiles de Base

Créer `.infrastructure/docker/base/node.Dockerfile` :

```dockerfile
FROM node:20-alpine

WORKDIR /app

# Dépendances système communes
RUN apk add --no-cache \
    git \
    bash

# Configuration npm
RUN npm config set update-notifier false

USER node
```

Créer `.infrastructure/docker/base/python.Dockerfile` :

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Dépendances système communes
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Configuration pip
RUN pip install --no-cache-dir --upgrade pip

USER nobody
```

#### 3.3 Supprimer l'Ancien Fichier

```bash
# Seulement après avoir validé que les nouveaux fonctionnent
git rm docker-compose.yml
```

### Phase 4 : Migration de la Configuration

#### 4.1 Variables d'Environnement

```bash
# Déplacer .env.example
mv .env.example config/env/.env.example

# Créer variantes
cp config/env/.env.example config/env/.env.dev.example
cp config/env/.env.example config/env/.env.prod.example
```

#### 4.2 Configuration MCP

```bash
# Déplacer mcp.json
mv mcp.json config/mcp.json
```

Mettre à jour `.vscode/settings.json` :

```json
{
  "chat.mcp.configFile": "config/mcp.json"
}
```

#### 4.3 Configuration Prettier

```bash
# Déplacer
mv .prettierrc.json config/prettier/.prettierrc.json
mv .prettierignore config/prettier/.prettierignore

# Créer symlinks à la racine pour compatibilité
ln -s config/prettier/.prettierrc.json .prettierrc.json
ln -s config/prettier/.prettierignore .prettierignore
```

#### 4.4 Configuration ESLint

Créer `config/eslint/base.js` :

```javascript
module.exports = {
  root: true,
  env: {
    node: true,
    es2022: true,
  },
  extends: ['eslint:recommended'],
  parserOptions: {
    ecmaVersion: 'latest',
    sourceType: 'module',
  },
  rules: {
    'no-console': 'warn',
    'no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
  },
};
```

Créer `config/eslint/typescript.js` :

```javascript
module.exports = {
  extends: ['./base.js'],
  parser: '@typescript-eslint/parser',
  plugins: ['@typescript-eslint'],
  rules: {
    '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
  },
};
```

#### 4.5 Configuration TypeScript

Créer `config/typescript/tsconfig.base.json` :

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "node",
    "lib": ["ES2022"],
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  }
}
```

### Phase 5 : Migration des Serveurs MCP

#### 5.1 Améliorer le Serveur Database

Modifier `mcp-servers/database/src/server.py` pour ajouter points de personnalisation :

```python
# POINT DE PERSONNALISATION : Configuration
ALLOWED_OPERATIONS = os.getenv('ALLOWED_OPERATIONS', 'SELECT').split(',')
ALLOWED_TABLES = os.getenv('ALLOWED_TABLES', '').split(',') if os.getenv('ALLOWED_TABLES') else []
QUERY_TIMEOUT = int(os.getenv('QUERY_TIMEOUT', '30'))
MAX_ROWS = int(os.getenv('MAX_ROWS', '1000'))
```

Créer `mcp-servers/database/README.md` selon template ADR-003.

#### 5.2 Créer Serveur API Client

Créer `mcp-servers/api-client/src/server.py` :

```python
from mcp import Server, Tool
from mcp.server.stdio import stdio_server
import httpx
import os

class APIClientMCPServer:
    """
    Serveur MCP pour interagir avec des APIs externes.

    POINT DE PERSONNALISATION :
    - API_BASE_URL : URL de votre API
    - AUTH_TYPE : 'bearer', 'api-key', 'oauth'
    - ALLOWED_ENDPOINTS : Whitelist des endpoints
    """

    def __init__(self):
        self.server = Server("api-client")
        self.base_url = os.getenv('API_BASE_URL', '')
        self.auth_type = os.getenv('AUTH_TYPE', 'bearer')
        self.token = os.getenv('API_TOKEN', '')
        self.allowed_endpoints = os.getenv('ALLOWED_ENDPOINTS', '').split(',')

        self._register_tools()

    def _register_tools(self):
        @self.server.list_tools()
        async def list_tools():
            return [
                Tool(
                    name="api_get",
                    description="Effectue un GET sur l'API",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "endpoint": {"type": "string"},
                            "params": {"type": "object"}
                        },
                        "required": ["endpoint"]
                    }
                )
            ]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict):
            if name == "api_get":
                return await self._handle_get(arguments)

    async def _handle_get(self, args):
        endpoint = args.get('endpoint', '')

        # Validation whitelist
        if self.allowed_endpoints and endpoint not in self.allowed_endpoints:
            return {"error": f"Endpoint {endpoint} non autorisé", "status": "error"}

        try:
            async with httpx.AsyncClient() as client:
                headers = self._get_auth_headers()
                url = f"{self.base_url}{endpoint}"
                response = await client.get(url, headers=headers, params=args.get('params', {}))
                response.raise_for_status()
                return {"data": response.json(), "status": "success"}
        except Exception as e:
            return {"error": str(e), "status": "error"}

    def _get_auth_headers(self):
        if self.auth_type == 'bearer':
            return {"Authorization": f"Bearer {self.token}"}
        elif self.auth_type == 'api-key':
            return {"X-API-Key": self.token}
        return {}

async def main():
    server = APIClientMCPServer()
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(read_stream, write_stream)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

Créer Dockerfile, requirements.txt, README.md.

#### 5.3 Créer Serveur File Analyzer

Structure similaire dans `mcp-servers/file-analyzer/`.

#### 5.4 Créer Template

Créer `mcp-servers/_template/` avec fichiers .template.

Créer `mcp-servers/README.md` :

```markdown
# Serveurs MCP Vordr

## Serveurs Disponibles

- **database** : Requêtes vers base de données
- **api-client** : Appels APIs externes
- **file-analyzer** : Analyse de fichiers projet

## Créer un Nouveau Serveur

```bash
make mcp-create NAME=my-custom-server
```

## Personnaliser un Serveur

Voir le README.md de chaque serveur pour les points de personnalisation.
```

### Phase 6 : Scripts et Automatisation

#### 6.1 Script de Setup

Créer `scripts/setup.sh` :

```bash
#!/bin/bash
set -euo pipefail

BLUE='\033[0;34m'
GREEN='\033[0;32m'
RESET='\033[0m'

echo -e "${BLUE}🚀 Setting up Vordr Framework...${RESET}"

# Vérifier prérequis
command -v docker >/dev/null 2>&1 || { echo "Docker requis"; exit 1; }

# Copier .env si n'existe pas
if [ ! -f .env ]; then
    echo -e "${BLUE}Creating .env from example...${RESET}"
    cp config/env/.env.example .env
fi

# Installer dépendances MCP servers
echo -e "${BLUE}Installing MCP server dependencies...${RESET}"
for server in mcp-servers/*/; do
    if [ -f "$server/requirements.txt" ]; then
        echo "  - $(basename $server)"
        pip install -r "$server/requirements.txt" --quiet
    fi
done

echo -e "${GREEN}✓ Setup complete!${RESET}"
echo ""
echo "Next steps:"
echo "  1. Edit .env with your configuration"
echo "  2. Run 'make dev' to start development environment"
```

Rendre exécutable :

```bash
chmod +x scripts/setup.sh
```

#### 6.2 Autres Scripts

Créer `scripts/dev.sh`, `scripts/create-mcp-server.sh`, `scripts/deploy.sh`.

#### 6.3 Makefile

Créer le `Makefile` complet (voir section Makefile dans le document d'architecture).

### Phase 7 : Documentation

#### 7.1 Guides Utilisateur

Créer dans `docs/guides/` :

- `01-getting-started.md`
- `02-customizing-instructions.md`
- `03-creating-prompts.md`
- `04-creating-chatmodes.md`
- `05-mcp-servers.md`
- `06-infrastructure.md`
- `07-best-practices.md`

#### 7.2 Référence

Créer dans `docs/reference/` :

- `mcp-api.md` - Documentation des tools MCP
- `makefile-commands.md` - Liste complète des commandes
- `environment-variables.md` - Variables disponibles

#### 7.3 Mettre à Jour README Principal

Mettre à jour `README.md` avec nouvelle structure et commandes.

#### 7.4 Mettre à Jour QUICKSTART

Adapter `QUICKSTART.md` aux nouvelles commandes.

### Phase 8 : Tests

#### 8.1 Restructurer Tests

```bash
# Organiser tests existants
mv tests/test_example.py tests/framework/
mv tests/test_integration.py tests/integration/
mv tests/test_database_server.py tests/mcp-servers/
```

#### 8.2 Créer Nouveaux Tests

Créer `tests/infrastructure/test_docker_compose.py` :

```python
import pytest
import subprocess

def test_docker_compose_valid():
    """Vérifie que les docker-compose sont valides"""
    envs = ['dev', 'test', 'prod']
    for env in envs:
        result = subprocess.run(
            ['docker', 'compose', '-f', f'.infrastructure/docker/compose/docker-compose.{env}.yml', 'config'],
            capture_output=True
        )
        assert result.returncode == 0, f"docker-compose.{env}.yml invalide"
```

Créer tests pour chaque serveur MCP.

### Phase 9 : Validation

#### 9.1 Checklist de Validation

- [ ] `make install` fonctionne
- [ ] `make dev` démarre l'environnement
- [ ] `make test` passe tous les tests
- [ ] Les serveurs MCP sont accessibles dans Copilot
- [ ] Docker Compose files valides pour tous les environnements
- [ ] Documentation complète et à jour
- [ ] Aucun fichier orphelin
- [ ] Git status propre (fichiers supprimés bien trackés)

#### 9.2 Tests Manuels

```bash
# Test 1 : Installation propre
make clean
make install

# Test 2 : Démarrage environnement
make dev
make infra-ps  # Vérifier que services tournent

# Test 3 : Tests automatisés
make test

# Test 4 : Serveurs MCP
# Ouvrir VS Code
# Ouvrir Copilot Chat
# Essayer d'utiliser un tool MCP

# Test 5 : Arrêt propre
make infra-down
```

### Phase 10 : Commit et Merge

```bash
# 1. Review des changements
git status
git diff

# 2. Commit par phase
git add .infrastructure/
git commit -m "feat: restructure infrastructure in .infrastructure/"

git add config/
git commit -m "feat: centralize configuration in config/"

git add mcp-servers/
git commit -m "feat: enhance MCP servers with customization points"

git add scripts/ Makefile
git commit -m "feat: add automation scripts and Makefile"

git add docs/
git commit -m "docs: add comprehensive documentation"

git add tests/
git commit -m "test: restructure and add infrastructure tests"

# 3. Supprimer anciens fichiers
git rm docker-compose.yml .env.example mcp.json .prettierrc.json
git commit -m "chore: remove old files after migration"

# 4. Mettre à jour documentation
git add README.md QUICKSTART.md
git commit -m "docs: update README and QUICKSTART for new structure"

# 5. Merge dans main
git checkout main
git merge migration/architecture-restructure

# 6. Tag de version
git tag v2.0.0 -m "Version 2.0.0 - Architecture restructure"

# 7. Push
git push origin main --tags
```

## Rollback en Cas de Problème

Si quelque chose ne va pas pendant la migration :

```bash
# Retour à l'état pré-migration
git reset --hard backup-pre-migration

# Ou revenir à un commit spécifique
git log --oneline  # Trouver le commit
git reset --hard <commit-hash>

# Nettoyer les fichiers non trackés
git clean -fd
```

## Troubleshooting

### Problème : Docker Compose ne trouve pas les fichiers

**Solution** : Vérifier les paths relatifs dans les build contexts

```yaml
# Incorrect
build: ./mcp-servers/database

# Correct depuis .infrastructure/docker/compose/
build: ../../../mcp-servers/database
```

### Problème : VS Code ne trouve pas mcp.json

**Solution** : Mettre à jour `.vscode/settings.json`

```json
{
  "chat.mcp.configFile": "config/mcp.json"
}
```

### Problème : Tests échouent après migration

**Solution** : Vérifier les imports et paths dans les tests

```python
# Mettre à jour les imports si nécessaire
import sys
sys.path.insert(0, '../..')
```

## Suivi Post-Migration

### Semaine 1

- [ ] Surveiller les logs pour erreurs
- [ ] Vérifier que tous les contributeurs peuvent setup
- [ ] Recueillir feedback sur la nouvelle structure

### Mois 1

- [ ] Évaluer si la structure facilite le développement
- [ ] Identifier améliorations possibles
- [ ] Mettre à jour documentation selon feedback

## Ressources

- [ADR-001: Vision du Projet](../architecture/001-project-vision.md)
- [ADR-002: Organisation des Dossiers](../architecture/002-folder-structure.md)
- [ADR-003: Serveurs MCP](../architecture/003-mcp-servers.md)
- [Prompt d'Implémentation](../../.github/prompts/architecture-implementation.prompt.md)

## Support

En cas de problème pendant la migration :

1. Consulter ce guide
2. Vérifier les ADR
3. Ouvrir une issue sur GitHub
4. Demander de l'aide à l'équipe

---

**Bon courage pour la migration ! 🚀**
