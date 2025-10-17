# ADR 003 : Serveurs MCP - Rôle et Personnalisation

**Date** : 2025-10-17
**Statut** : Accepté
**Décideurs** : Équipe Vordr
**Lié à** : [ADR-001: Vision du Projet](./001-project-vision.md), [ADR-002: Organisation des Dossiers](./002-folder-structure.md)

## Contexte

Model Context Protocol (MCP) permet d'étendre les capacités de GitHub Copilot avec des outils personnalisés. Dans le cadre de Vordr (framework d'outillage), nous devons définir :

1. Quel est le rôle des serveurs MCP dans le framework
2. Comment ils doivent être structurés
3. Comment l'utilisateur les personnalise pour son contexte
4. Quels serveurs de base fournir

## Décision

### Nature des Serveurs MCP dans Vordr

**Les serveurs MCP sont des STARTERS personnalisables, pas des exemples figés.**

```text
┌───────────────────────────────────────┐
│  Serveur MCP dans Vordr               │
│  = Point de départ fonctionnel        │
│  ≠ Exemple à copier ailleurs          │
│  ≠ Outil générique universel          │
└───────────────────────────────────────┘
              │
              ▼
    ┌──────────────────────┐
    │  L'utilisateur :     │
    │  1. Analyse          │
    │  2. Modifie          │
    │  3. Adapte           │
    └──────────────────────┘
```

### Philosophie

1. **Personnalisables par Design**
   - Chaque serveur est conçu pour être modifié
   - Documentation claire sur comment personnaliser
   - Code commenté expliquant les points d'extension

2. **Sécurisés par Défaut**
   - Restrictions conservatrices
   - Ex: serveur database n'autorise que SELECT
   - L'utilisateur peut assouplir selon ses besoins

3. **Documentés**
   - Chaque serveur a son README
   - Exemples de personnalisation fournis
   - Tools exposés clairement documentés

## Serveurs de Base Fournis

### 1. Database Server (`mcp-servers/database/`)

**Rôle** : Permettre à Copilot d'interroger une base de données

**Fonctionnalités de Base** :

- Exécution de requêtes SELECT sécurisées
- Connexion à PostgreSQL/MySQL/SQLite
- Paramètres bindés pour prévenir SQL injection
- Limitations : pas de INSERT/UPDATE/DELETE par défaut

**Points de Personnalisation** :

```python
# À modifier selon votre contexte :
1. DATABASE_URL : chaîne de connexion
2. ALLOWED_OPERATIONS : ['SELECT'] → ajouter 'INSERT', etc.
3. ALLOWED_TABLES : [] → restreindre à certaines tables
4. QUERY_TIMEOUT : 30s → ajuster selon besoins
5. MAX_ROWS : 1000 → limiter résultats
```

**Cas d'Usage** :

- Permettre à Copilot d'explorer le schéma DB
- Générer des requêtes SQL basées sur la structure réelle
- Analyser les données pour suggestions contextuelles

**Customisation Typique** :

```python
# Projet e-commerce : autoriser INSERT pour commandes de test
ALLOWED_OPERATIONS = ['SELECT', 'INSERT']
ALLOWED_TABLES = ['orders', 'order_items']  # Seulement tables de test

# Projet analytique : optimiser pour grandes requêtes
QUERY_TIMEOUT = 300  # 5 minutes
MAX_ROWS = 100000
```

### 2. API Client Server (`mcp-servers/api-client/`)

**Rôle** : Permettre à Copilot d'interagir avec des APIs externes

**Fonctionnalités de Base** :

- Appels HTTP (GET, POST, PUT, DELETE)
- Gestion authentification (Bearer, API Key)
- Rate limiting
- Timeout configurables

**Points de Personnalisation** :

```python
# À configurer pour votre projet :
1. API_BASE_URL : URL de votre API
2. AUTH_TYPE : 'bearer', 'api-key', 'oauth'
3. API_KEY/TOKEN : credentials
4. ALLOWED_ENDPOINTS : [] → whitelist endpoints
5. RATE_LIMIT : 100/min → ajuster selon API
```

**Cas d'Usage** :

- Tester des endpoints pendant développement
- Analyser les réponses API pour suggestions
- Générer du code client basé sur l'API réelle

**Customisation Typique** :

```python
# Projet SaaS : accéder à API interne
API_BASE_URL = "https://api.internal.company.com"
AUTH_TYPE = "oauth"
ALLOWED_ENDPOINTS = ["/users", "/products", "/analytics"]

# Projet intégration : multiple APIs
APIS = {
    "stripe": {"base_url": "...", "key": "..."},
    "sendgrid": {"base_url": "...", "key": "..."},
}
```

### 3. File Analyzer Server (`mcp-servers/file-analyzer/`)

**Rôle** : Analyser des fichiers spécifiques du projet (logs, configs, etc.)

**Fonctionnalités de Base** :

- Parser des formats courants (JSON, YAML, XML, CSV)
- Analyser des logs
- Extraire statistiques de fichiers
- Recherche dans fichiers volumineux

**Points de Personnalisation** :

```python
# À adapter pour votre projet :
1. WATCHED_DIRS : ['/logs', '/configs'] → dossiers à surveiller
2. FILE_PATTERNS : ['*.log', '*.yaml'] → types de fichiers
3. PARSERS : custom parsers pour formats spécifiques
4. MAX_FILE_SIZE : 100MB → limiter taille
```

**Cas d'Usage** :

- Analyser logs d'erreurs pour debugging
- Parser configs complexes pour suggestions
- Extraire métriques de fichiers

**Customisation Typique** :

```python
# Projet avec logs custom :
WATCHED_DIRS = ['/var/log/myapp', '/tmp/debug']
CUSTOM_LOG_PARSER = MyAppLogParser()

# Projet avec configs spéciales :
FILE_PATTERNS = ['*.toml', '*.ini', 'config.*.js']
CONFIG_VALIDATORS = {
    'toml': validate_toml_config,
    'ini': validate_ini_config,
}
```

### 4. Template Server (`mcp-servers/_template/`)

**Rôle** : Template pour créer de nouveaux serveurs MCP

**Contenu** :

```text
_template/
├── src/
│   └── server.py.template      # Template Python
├── Dockerfile.template          # Template Docker
├── requirements.txt.template    # Dépendances
└── README.md                    # Guide de création
```

**Utilisation** :

```bash
# Script fourni pour créer nouveau serveur
make mcp-create NAME=my-custom-server
# → Copie _template/ vers mcp-servers/my-custom-server/
# → Remplace les placeholders
# → Génère Dockerfile et config
```

## Structure d'un Serveur MCP

### Anatomie Standard

```text
mcp-servers/[nom-serveur]/
├── src/
│   ├── server.py           # Point d'entrée MCP
│   ├── tools.py            # Définition des tools
│   ├── handlers.py         # Logique métier
│   └── config.py           # Configuration
├── tests/
│   └── test_server.py      # Tests unitaires
├── Dockerfile              # Image Docker
├── requirements.txt        # Dépendances Python
└── README.md               # Documentation
```

### Code Type (server.py)

```python
from mcp import Server, Tool
from mcp.server.stdio import stdio_server
import os

class MyMCPServer:
    """
    Serveur MCP personnalisable pour [USAGE].

    Personnalisation :
    - Variable X : pour faire Y
    - Variable Z : pour faire W
    """

    def __init__(self):
        self.server = Server("my-server-name")

        # POINT DE PERSONNALISATION : Configuration
        self.config = {
            'setting1': os.getenv('SETTING1', 'default'),
            'setting2': os.getenv('SETTING2', 'default'),
        }

        self._register_tools()

    def _register_tools(self):
        """
        POINT DE PERSONNALISATION : Ajouter/modifier tools
        """

        @self.server.list_tools()
        async def list_tools():
            return [
                Tool(
                    name="my_tool",
                    description="Description claire",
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
            # POINT DE PERSONNALISATION : Logique des tools
            if name == "my_tool":
                return await self._handle_my_tool(arguments)

    async def _handle_my_tool(self, args):
        """
        POINT DE PERSONNALISATION : Implémenter logique
        """
        # Validation
        # Traitement
        # Retour
        pass

# Point d'entrée
async def main():
    server = MyMCPServer()
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(read_stream, write_stream)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

### Documentation Standard (README.md)

```markdown
# [Nom Serveur] MCP Server

## Description
[Description claire du rôle du serveur]

## Tools Exposés

### `tool_name`
Description de ce que fait le tool
- **Input**: `param1` (type) - description
- **Output**: Description du résultat
- **Exemple**:
  ```json
  {
    "param1": "value"
  }
  ```

## Configuration

### Variables d'Environnement
- `VAR1`: Description (défaut: `value`)
- `VAR2`: Description (défaut: `value`)

### Fichier .env
```bash
VAR1=my_value
VAR2=other_value
```

## Personnalisation

### Cas d'Usage 1: [Titre]
[Description du cas d'usage]

**Modifications nécessaires**:
1. Dans `src/config.py`: changer `X` en `Y`
2. Dans `src/tools.py`: ajouter tool `Z`

**Exemple**:
```python
# Code modifié
```

### Cas d'Usage 2: [Titre]
[...]

## Développement

### Tests
```bash
pytest tests/
```

### Build Local
```bash
docker build -t mcp-[nom] .
```

### Debug
```bash
docker run -it --env-file .env mcp-[nom]
```

## Sécurité

### Restrictions Actuelles
- [Liste des restrictions]

### Élargir les Permissions
⚠️ **Attention**: Élargir les permissions peut créer des risques

Pour autoriser [action]:
```python
# Dans src/config.py
ALLOWED_OPERATIONS.append('[action]')
```

## Références
- [MCP Specification](https://modelcontextprotocol.io/)
- [Documentation projet X]
```

## Processus de Personnalisation

### 1. Analyse du Besoin

```text
Question : Qu'est-ce que Copilot doit pouvoir faire ?
↓
Identifier le serveur de base approprié
↓
Lister les modifications nécessaires
```

### 2. Modification Guidée

Chaque serveur fournit des "POINT DE PERSONNALISATION" dans le code :

```python
# POINT DE PERSONNALISATION : Configuration
# Modifier ces valeurs selon votre contexte
ALLOWED_OPERATIONS = ['SELECT']  # Ajouter 'INSERT', 'UPDATE', etc.
ALLOWED_TABLES = []              # Restreindre à certaines tables
```

### 3. Test et Validation

```bash
# Tester le serveur modifié
make mcp-test SERVER=database

# Vérifier les logs
make mcp-logs SERVER=database

# Tester dans Copilot
# → Utiliser le tool modifié dans un chat
```

### 4. Documentation

L'utilisateur documente ses modifications :

```markdown
# Personnalisations Appliquées

## Database Server
- ✅ Activé INSERT sur table `orders` pour tests
- ✅ Augmenté timeout à 60s pour requêtes analytiques
- ✅ Ajouté outil `analyze_schema` personnalisé
```

## Configuration MCP (`config/mcp.json`)

### Structure

```json
{
  "mcpServers": {
    "database": {
      "type": "stdio",
      "command": "docker",
      "args": [
        "compose",
        "-f", ".infrastructure/docker/compose/docker-compose.dev.yml",
        "run", "mcp-database"
      ],
      "env": {
        "DATABASE_URL": "${input:database-url}"
      }
    },
    "api-client": {
      "type": "stdio",
      "command": "docker",
      "args": ["..."],
      "env": {
        "API_KEY": "${input:api-key}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "database-url",
      "description": "Database connection string",
      "password": true
    }
  ]
}
```

### Personnalisation

L'utilisateur modifie `config/mcp.json` pour :

1. Activer/désactiver des serveurs
2. Ajouter nouveaux serveurs créés
3. Configurer les variables d'environnement
4. Ajuster les commandes de lancement

## Sécurité

### Principe : Sécurisé par Défaut

Tous les serveurs MCP suivent le principe du **moindre privilège** :

1. **Database** : SELECT uniquement par défaut
2. **API Client** : Whitelist d'endpoints par défaut
3. **File Analyzer** : Lecture seule par défaut

### Élargir les Permissions

Documentation claire de comment et POURQUOI élargir :

```python
# ⚠️ SÉCURITÉ : Permettre INSERT
# Risque : Copilot pourrait créer des données non voulues
# Usage approprié : Tests automatisés uniquement
#
# Pour activer :
ALLOWED_OPERATIONS = ['SELECT', 'INSERT']
ALLOWED_TABLES = ['test_*']  # Seulement tables de test
```

### Variables Sensibles

- Toujours via variables d'environnement
- Jamais hardcodées
- Utiliser `password: true` dans `mcp.json` inputs

## Création de Nouveaux Serveurs

### Quand Créer un Nouveau Serveur ?

**Créer un nouveau serveur quand** :

- ✅ Besoin d'accéder à un système externe spécifique (API propriétaire, service interne)
- ✅ Besoin d'analyser des formats de fichiers non standards
- ✅ Besoin d'opérations complexes spécifiques au domaine métier

**Ne PAS créer de nouveau serveur quand** :

- ❌ Le besoin peut être couvert en personnalisant un serveur existant
- ❌ L'outil existe déjà dans MCP ecosystem (filesystem, git, etc.)

### Processus de Création

```bash
# 1. Utiliser le template
make mcp-create NAME=my-analytics-server

# 2. Implémenter la logique
cd mcp-servers/my-analytics-server/src
nano server.py  # Implémenter tools

# 3. Tester
pytest tests/

# 4. Dockeriser
docker build -t mcp-my-analytics .

# 5. Intégrer dans mcp.json
nano config/mcp.json  # Ajouter configuration

# 6. Documenter
nano README.md  # Expliquer usage et personnalisation
```

## Conséquences

### Avantages

1. **Personnalisation Simple**
   - Points de personnalisation clairement marqués
   - Documentation guide les modifications
   - Template facilite création de nouveaux serveurs

2. **Sécurité**
   - Permissions minimales par défaut
   - Documentation claire des risques
   - Validation des inputs

3. **Évolutivité**
   - Facile d'ajouter nouveaux serveurs
   - Structure cohérente entre serveurs
   - Réutilisation de code via shared/

4. **Contexte Projet**
   - Chaque serveur adapté au projet spécifique
   - Copilot a accès aux données réelles du projet
   - Suggestions plus pertinentes

### Inconvénients

1. **Maintenance**
   - L'utilisateur doit maintenir ses modifications
   - Updates du framework peuvent nécessiter merges

2. **Complexité Initiale**
   - Nécessite compréhension de MCP
   - Courbe d'apprentissage pour personnalisation

### Mitigations

1. **Documentation Excellente**
   - README détaillé par serveur
   - Exemples de personnalisation
   - Guides pas-à-pas

2. **Versioning Clair**
   - Changelog pour chaque serveur
   - Guide de migration pour updates

3. **Tests Automatisés**
   - Tests fournis pour chaque serveur
   - L'utilisateur peut valider ses modifications

## Références

- [Model Context Protocol Specification](https://modelcontextprotocol.io/)
- [MCP Server SDK](https://github.com/anthropics/mcp-server-sdk)
- [ADR-001: Vision du Projet](./001-project-vision.md)

## Révisions

- **2025-10-17** : Version initiale - définition du rôle des serveurs MCP
