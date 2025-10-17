# Serveurs MCP Vordr

Serveurs Model Context Protocol personnalisables pour étendre les capacités de GitHub Copilot.

## Serveurs Disponibles

### 1. **database** - Requêtes Base de Données

Permet à Copilot d'interroger une base de données (PostgreSQL, MySQL, SQLite).

**Fonctionnalités** :
- Exécution de requêtes SQL sécurisées
- Support SELECT uniquement par défaut (sécurité)
- Connexion paramétrable

[Documentation complète →](./database/README.md)

### 2. **api-client** - Appels APIs Externes

Permet à Copilot d'interagir avec des APIs externes via HTTP.

**Fonctionnalités** :
- Requêtes GET, POST, PUT, DELETE
- Authentification configurable (Bearer, API Key, etc.)
- Rate limiting intégré

[Documentation complète →](./api-client/README.md)

### 3. **file-analyzer** - Analyse de Fichiers

Permet à Copilot d'analyser des fichiers projet (logs, configs, etc.).

**Fonctionnalités** :
- Parsing de formats courants (JSON, YAML, XML, CSV)
- Analyse de logs
- Extraction de statistiques

[Documentation complète →](./file-analyzer/README.md) *(À créer)*

### 4. **_template** - Template pour Nouveaux Serveurs

Template de base pour créer vos propres serveurs MCP.

[Documentation →](./_ template/README.md) *(À créer)*

## Créer un Nouveau Serveur

```bash
# Via Makefile
make mcp-create NAME=my-custom-server

# Via script
./scripts/create-mcp-server.sh my-custom-server
```

Ce qui sera créé :
```
mcp-servers/my-custom-server/
├── src/
│   └── server.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Personnaliser un Serveur

Chaque serveur est conçu pour être modifié selon vos besoins :

1. **Lire le README.md** du serveur pour comprendre ses capacités
2. **Identifier les points de personnalisation** (marqués dans le code)
3. **Modifier les variables d'environnement** ou le code directement
4. **Tester localement** avant de déployer

### Points de Personnalisation Communs

Tous les serveurs ont des **POINTS DE PERSONNALISATION** marqués dans le code :

```python
# POINT DE PERSONNALISATION : Configuration
SETTING_NAME = os.getenv('SETTING_NAME', 'default_value')
```

### Exemple : Database Server

```python
# Activer INSERT en plus de SELECT
ALLOWED_OPERATIONS = ['SELECT', 'INSERT']

# Restreindre à certaines tables
ALLOWED_TABLES = ['orders', 'products']
```

## Architecture d'un Serveur MCP

### Structure Standard

```python
from mcp import Server, Tool
from mcp.server.stdio import stdio_server

class MyMCPServer:
    def __init__(self):
        self.server = Server("my-server-name")
        self._register_tools()

    def _register_tools(self):
        @self.server.list_tools()
        async def list_tools():
            return [Tool(...)]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict):
            # Logique des tools
            pass

async def main():
    server = MyMCPServer()
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(read_stream, write_stream)
```

### Bonnes Pratiques

1. **Sécurité par défaut** : Permissions minimales, validation des inputs
2. **Documentation claire** : README.md avec exemples de personnalisation
3. **Variables d'environnement** : Toute config doit être paramétrable
4. **Gestion d'erreurs** : Retours structurés avec status + error/data
5. **Tests** : Tester chaque tool indépendamment

## Configuration dans mcp.json

Ajouter votre serveur dans `config/mcp.json` :

```json
{
  "mcpServers": {
    "my-server": {
      "type": "stdio",
      "command": "docker",
      "args": [
        "compose",
        "-f", ".infrastructure/docker/compose/docker-compose.dev.yml",
        "run", "mcp-my-server"
      ],
      "env": {
        "CONFIG_VAR": "${input:config-var}"
      }
    }
  }
}
```

## Développement

### Tester un Serveur Localement

```bash
# Installer les dépendances
cd mcp-servers/my-server
pip install -r requirements.txt

# Définir les variables d'environnement
export VAR1=value1

# Lancer le serveur
python src/server.py
```

### Build Docker

```bash
cd mcp-servers/my-server
docker build -t mcp-my-server .
```

### Tester avec Docker

```bash
docker run --env-file .env mcp-my-server
```

### Tests Automatisés

```bash
# Tests d'un serveur spécifique
pytest tests/mcp-servers/test_my_server.py

# Tous les tests MCP
make mcp-test
```

## Dépannage

### Le serveur ne démarre pas

1. Vérifier les logs : `make mcp-logs SERVER=my-server`
2. Vérifier les variables d'environnement
3. Vérifier que le Dockerfile build correctement

### Copilot ne voit pas le serveur

1. Vérifier `config/mcp.json`
2. Redémarrer VS Code
3. Vérifier les logs du serveur MCP

### Erreurs d'authentification

Vérifier que les credentials sont bien définis dans `.env` et propagés au container Docker.

## Références

- [MCP Specification](https://modelcontextprotocol.io/)
- [MCP Server SDK](https://github.com/anthropics/mcp-server-sdk)
- [ADR-003: Serveurs MCP](../docs/architecture/003-mcp-servers.md)

## Support

Pour des questions ou problèmes :
1. Consulter la documentation du serveur spécifique
2. Lire les ADR dans `docs/architecture/`
3. Ouvrir une issue sur GitHub
