# Getting Started with Vordr

Guide de démarrage rapide pour utiliser le framework Vordr avec GitHub Copilot.

## Prérequis

- **Docker** et **Docker Compose** installés
- **VS Code** avec l'extension **GitHub Copilot**
- **Git** pour le versioning
- *(Optionnel)* Python 3.11+ pour développement local des serveurs MCP

## Installation en 3 Minutes

### 1. Cloner ou Créer Votre Projet

```bash
# Utiliser Vordr comme template
git clone https://github.com/your-org/vordr.git my-project
cd my-project

# Ou partir d'un projet existant
# Copiez les dossiers .github/, .infrastructure/, config/, mcp-servers/, scripts/
```

### 2. Configuration Initiale

```bash
# Exécuter le script de setup automatique
make install
```

Ce script va :

- ✅ Vérifier les prérequis (Docker, Docker Compose)
- ✅ Créer votre `.env` à partir de `.env.example`
- ✅ *(Optionnel)* Installer les dépendances Python des serveurs MCP

**Éditer `.env`** avec vos configurations :

```bash
# Services
POSTGRES_PASSWORD=your_secure_password
REDIS_PASSWORD=your_secure_password

# GitHub MCP Server
GITHUB_TOKEN=ghp_your_github_token
```

### 3. Démarrer l'Environnement

```bash
# Démarrer tous les services
make dev

# Vérifier le statut
make status
```

## Configuration VS Code

### Activer les Fonctionnalités Copilot

Le fichier `.vscode/settings.json` est déjà configuré avec :

```json
{
  "github.copilot.chat.codeGeneration.useInstructionFiles": true,
  "chat.promptFiles": true,
  "chat.mcp.access": "all",
  "chat.mcp.autostart": true,
  "chat.mcp.configFile": "config/mcp.json"
}
```

### Vérifier la Connexion MCP

1. Ouvrir la **Command Palette** (`Ctrl+Shift+P` / `Cmd+Shift+P`)
2. Chercher **"GitHub Copilot: Refresh MCP Servers"**
3. Vérifier dans le **Chat Copilot** que les serveurs sont disponibles

## Premier Test avec Copilot

### Utiliser les Instructions Contextuelles

Les instructions dans `.github/instructions/` s'appliquent automatiquement selon le type de fichier :

- `typescript.instructions.md` → fichiers `.ts`, `.tsx`
- `python.instructions.md` → fichiers `.py`
- `testing.instructions.md` → fichiers de tests

**Créer un fichier TypeScript** et demander à Copilot :

```typescript
// Demandez : "Créer une fonction utilitaire pour valider un email"
```

Copilot utilisera automatiquement les conventions définies dans `typescript.instructions.md`.

### Utiliser les Prompts Slash

Les prompts dans `.github/prompts/` sont disponibles via `/` dans le chat :

```
/generate-tests
/code-review
/generate-docs
/refactor-code
```

**Exemple** :

```
/generate-tests pour la fonction validateEmail() dans utils.ts
```

### Utiliser les Chat Modes

Les chat modes dans `.github/chatmodes/` définissent des rôles spécialisés :

- **Architect** : Conception d'architecture système
- **Planner** : Planification de fonctionnalités complexes
- **Debugger** : Débogage et analyse d'erreurs

**Activer un chat mode** :

1. Ouvrir le chat Copilot
2. Sélectionner le mode dans le menu déroulant
3. Poser votre question dans ce contexte

### Utiliser les Serveurs MCP

Les serveurs MCP étendent les capacités de Copilot avec des tools personnalisés.

**Exemple avec le serveur Database** :

```
@mcp-database Quelles sont les tables dans la base de données ?
@mcp-database Affiche les 10 derniers utilisateurs créés
```

**Exemple avec le serveur API Client** :

```
@mcp-api-client Faire une requête GET vers https://api.github.com/users/octocat
```

## Workflow de Développement Quotidien

### Démarrage

```bash
# Matin : démarrer l'environnement
make dev

# Vérifier que tout fonctionne
make status
```

### Développement

1. **Ouvrir VS Code** dans le projet
2. **Activer Copilot** (toujours actif avec les instructions contextuelles)
3. **Créer/éditer du code** avec assistance automatique
4. **Utiliser les prompts** pour tâches spécifiques (`/generate-tests`, etc.)
5. **Consulter les serveurs MCP** pour données externes

### Tests et Validation

```bash
# Exécuter les tests
make test

# Vérifier le linting
make lint

# Formater le code
make format
```

### Arrêt

```bash
# Arrêter les services
make dev-stop

# Ou tout nettoyer
make clean
```

## Commandes Essentielles

### Développement

- `make dev` - Démarrer l'environnement complet
- `make dev-logs` - Voir les logs en temps réel
- `make dev-stop` - Arrêter l'environnement
- `make status` - État du projet

### Infrastructure

- `make infra-up` - Démarrer tous les services Docker
- `make infra-down` - Arrêter tous les services
- `make infra-restart` - Redémarrer les services
- `make infra-logs` - Logs de tous les services

### MCP Servers

- `make mcp-list` - Lister les serveurs disponibles
- `make mcp-create NAME=myserver` - Créer un nouveau serveur
- `make mcp-database` - Démarrer uniquement le serveur database
- `make mcp-github` - Démarrer uniquement le serveur GitHub

### Tests

- `make test` - Tous les tests
- `make test-unit` - Tests unitaires uniquement
- `make test-integration` - Tests d'intégration
- `make test-coverage` - Rapport de couverture

### Nettoyage

- `make clean` - Nettoyer les fichiers temporaires
- `make clean-docker` - Nettoyer les volumes Docker
- `make clean-all` - Nettoyage complet

## Architecture Simplifiée

```
vordr/
├── .github/                  # Configuration Copilot
│   ├── instructions/         # Instructions contextuelles auto
│   ├── prompts/              # Commandes slash (/)
│   └── chatmodes/            # Modes de chat spécialisés
│
├── .infrastructure/          # Infrastructure isolée
│   └── docker/               # Dockerfiles et Compose
│
├── config/                   # Configurations centralisées
│   ├── mcp.json              # Serveurs MCP
│   ├── eslint/               # Config ESLint
│   └── prettier/             # Config Prettier
│
├── mcp-servers/              # Serveurs MCP personnalisables
│   ├── database/             # Accès base de données
│   ├── api-client/           # Requêtes API externes
│   └── _template/            # Template pour nouveau serveur
│
├── scripts/                  # Scripts d'automatisation
│   ├── setup.sh              # Installation initiale
│   ├── dev.sh                # Démarrage dev
│   └── create-mcp-server.sh  # Générateur de serveur
│
└── Makefile                  # Toutes les commandes
```

## Prochaines Étapes

1. **Personnaliser les Instructions** → [02-customizing-instructions.md](./02-customizing-instructions.md)
2. **Créer des Prompts Slash** → [03-creating-prompts.md](./03-creating-prompts.md)
3. **Développer un Serveur MCP** → [05-mcp-servers.md](./05-mcp-servers.md)
4. **Configurer l'Infrastructure** → [06-infrastructure.md](./06-infrastructure.md)

## Ressources

- [Documentation MCP](https://modelcontextprotocol.io/)
- [GitHub Copilot Docs](https://docs.github.com/copilot)
- [VS Code Custom Instructions](https://code.visualstudio.com/docs/copilot/copilot-customization)

## Besoin d'Aide ?

- Consulter `make help` pour toutes les commandes
- Voir `docs/reference/` pour la référence complète
- Lire les ADR dans `docs/architecture/` pour comprendre les décisions
