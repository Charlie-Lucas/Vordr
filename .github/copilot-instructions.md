# Instructions GitHub Copilot - Vordr

Template de projet optimisé pour GitHub Copilot avec MCP (Model Context Protocol). Ces instructions s'appliquent automatiquement à toutes les interactions dans ce workspace.

## Architecture du Projet

Ce projet est un **template/framework pour développeurs** qui fournit:

- **Instructions contextuelles** dans `.github/instructions/` (TypeScript, Python, Testing)
- **Prompts réutilisables** dans `.github/prompts/` (generate-tests, code-review, generate-docs, refactor-code)
- **Chat modes spécialisés** dans `.github/chatmodes/` (Architect, Planner, Debugger)
- **Serveurs MCP personnalisés** dans `mcp-servers/` pour étendre les capacités IA

### Structure des Fichiers d'Extension Copilot

Tous les fichiers de configuration Copilot utilisent un **frontmatter YAML** avec métadonnées:

```markdown
---
applyTo: "**/*.ts,**/*.tsx" # Instructions
description: "Description" # Tous types
mode: "agent" # Prompts
tools: ["codebase", "edit"] # Prompts/Chatmodes
model: "Claude Sonnet 4" # Chatmodes
---
```

**Convention de nommage**:

- Instructions: `*.instructions.md`
- Prompts: `*.prompt.md`
- Chat modes: `*.chatmode.md`

## Configuration MCP (Model Context Protocol)

### Architecture MCP

Le fichier `mcp.json` définit les serveurs MCP disponibles:

- **Type http**: Serveurs REST dockerisés (ex: GitHub server sur port 3100)
- **Type stdio**: Serveurs npm exécutés localement (ex: filesystem, git)
- **Type stdio/docker**: Serveurs Python conteneurisés (ex: database server)

### Développement de Serveurs MCP Personnalisés

Lors de la création d'un nouveau serveur MCP dans `mcp-servers/`:

1. **Structure Python recommandée** (voir `mcp-servers/database/server.py`):

   ```python
   from mcp import Server, Tool
   from mcp.server.stdio import stdio_server

   class MyMCPServer:
       def __init__(self):
           self.server = Server("my-server-name")
   ```

2. **Sécurité critique**: Toujours valider et restreindre les opérations sensibles

   - Exemple: Le database server n'autorise que les requêtes SELECT
   - Toujours utiliser des paramètres bindés, jamais de concaténation SQL

3. **Gestion des erreurs**: Retourner des objets structurés avec `status` + `error`/`data`

   ```python
   return {"data": result, "status": "success"}
   # ou
   return {"error": str(e), "status": "error"}
   ```

4. **Configuration Docker**:
   - Dockerfile dans le répertoire du serveur
   - Variables d'environnement via `docker-compose.yml`
   - Utiliser le réseau `mcp-network` pour la communication inter-services

### Variables d'Environnement MCP

Le `mcp.json` utilise des **input prompts** sécurisés:

```json
"inputs": [
  {
    "type": "promptString",
    "id": "github-token",
    "password": true  // Masque la saisie
  }
]
```

Référencés avec `${input:github-token}` dans les configurations serveur.

## Workflow de Développement

### Démarrage Rapide

```bash
# Copier les variables d'environnement
cp .env.example .env

# Démarrer les serveurs MCP (optionnel)
docker-compose up -d

# Vérifier les services
docker-compose ps
```

### Commandes Docker Importantes

- `docker-compose logs -f [service]` - Déboguer un serveur MCP
- `docker-compose down && docker-compose up -d --force-recreate` - Redémarrer proprement
- `docker-compose build mcp-database` - Reconstruire un serveur spécifique

### Ajout de Nouvelles Fonctionnalités Copilot

**Nouvelle instruction langage**:

1. Créer `.github/instructions/[language].instructions.md`
2. Définir `applyTo` avec glob pattern précis
3. Référencer les standards existants dans `copilot-instructions.md`

**Nouveau prompt**:

1. Créer `.github/prompts/[task].prompt.md`
2. Spécifier `mode: "agent"` pour accès tools
3. Documenter les outils utilisés dans `tools: []`

**Nouveau chat mode**:

1. Créer `.github/chatmodes/[role].chatmode.md`
2. Lister explicitement les tools VS Code disponibles
3. Définir l'expertise et l'approche méthodique

### Configuration VS Code Requise

Vérifier que `.vscode/settings.json` contient:

```json
"github.copilot.chat.codeGeneration.useInstructionFiles": true,
"chat.promptFiles": true,
"chat.mcp.access": "all",
"chat.mcp.autostart": true
```

## Standards de Code

### Nommage

- Fichiers template Copilot: `kebab-case.[type].md`
- Variables/fonctions: `camelCase`
- Classes: `PascalCase`
- Constantes: `UPPER_SNAKE_CASE`

### Documentation

- Documenter le "pourquoi" plus que le "quoi" dans les instructions
- Inclure des exemples de code concrets tirés du projet
- Pour les serveurs MCP: documenter les tools exposés et leur usage

### Sécurité MCP

- Ne JAMAIS exposer de tokens dans le code ou les logs
- Utiliser `password: true` pour les inputs sensibles
- Valider toutes les entrées utilisateur côté serveur
- Restreindre les opérations à leur minimum nécessaire (principe du moindre privilège)

## Ressources du Projet

- **README.md** - Documentation complète et exemples d'utilisation
- **QUICKSTART.md** - Guide de démarrage en 5 minutes
- **CONTRIBUTING.md** - Guide de contribution et conventions
- `.github/instructions/` - Instructions contextuelles par technologie
- `.github/prompts/` - Prompts slash commands (`/generate-tests`, etc.)
- `.github/chatmodes/` - Modes spécialisés (Architect, Planner, Debugger)
