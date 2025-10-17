# 🚀 Template Projet GitHub Copilot - Configuration Ultime

[![CI Status](https://github.com/<username>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<username>/<repo>/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/<username>/<repo>/branch/main/graph/badge.svg)](https://codecov.io/gh/<username>/<repo>)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Template de projet optimisé pour tirer le maximum de **GitHub Copilot** et de toutes ses fonctionnalités avancées dans VS Code. Ce template inclut des instructions personnalisées, des prompts réutilisables, des modes de chat spécialisés, et une configuration complète pour les serveurs MCP (Model Context Protocol).

## ✨ Fonctionnalités

### 🎯 Instructions Personnalisées
- **Instructions globales** : Appliquées automatiquement à tous les chats
- **Instructions spécifiques** : Par langage (TypeScript, Python, etc.) avec patterns `applyTo`
- **Instructions contextuelles** : Testing, documentation, sécurité

### 📝 Prompts Réutilisables
- `/generate-tests` - Génération complète de tests
- `/code-review` - Revue de code constructive
- `/generate-docs` - Documentation automatique
- `/refactor-code` - Refactoring intelligent

### 💭 Chat Modes Spécialisés
- **Architect** - Conception d'architecture logicielle
- **Planner** - Création de plans d'implémentation
- **Debugger** - Résolution de bugs méthodique

### 🔧 Serveurs MCP
- Configuration Docker pour serveurs MCP locaux
- Exemple de serveur personnalisé (Database)
- Intégration GitHub, Git, FileSystem

## 📦 Installation

### 1. Cloner le Template

```bash
git clone <your-repo-url>
cd <project-name>
```

### 2. Installer les Dépendances

```bash
# Si vous utilisez Node.js
npm install

# Si vous utilisez Python
pip install -r requirements.txt
```

### 3. Configurer les Variables d'Environnement

```bash
cp .env.example .env
# Éditer .env avec vos tokens et configurations
```

### 4. Démarrer les Serveurs MCP (Optionnel)

```bash
docker-compose up -d
```

### 5. Ouvrir dans VS Code

```bash
code .
```

VS Code devrait automatiquement :
- Suggérer d'installer les extensions recommandées
- Activer les instructions Copilot
- Détecter les prompts et chat modes

## 📁 Structure du Projet

```
.
├── .github/
│   ├── copilot-instructions.md        # Instructions globales
│   ├── instructions/                  # Instructions spécifiques
│   │   ├── typescript.instructions.md
│   │   ├── python.instructions.md
│   │   └── testing.instructions.md
│   ├── prompts/                       # Prompts réutilisables
│   │   ├── generate-tests.prompt.md
│   │   ├── code-review.prompt.md
│   │   ├── generate-docs.prompt.md
│   │   └── refactor-code.prompt.md
│   └── chatmodes/                     # Modes de chat
│       ├── architect.chatmode.md
│       ├── planner.chatmode.md
│       └── debugger.chatmode.md
│
├── .vscode/
│   ├── settings.json                  # Configuration VS Code
│   └── extensions.json                # Extensions recommandées
│
├── mcp-servers/                       # Serveurs MCP personnalisés
│   └── database/
│       ├── Dockerfile
│       ├── server.py
│       └── requirements.txt
│
├── mcp.json                           # Configuration MCP
├── docker-compose.yml                 # Services MCP
├── .env.example                       # Variables d'environnement
├── .gitignore
└── README.md
```

## 🎯 Utilisation

### Instructions Personnalisées

Les instructions sont **appliquées automatiquement** selon le contexte :

```markdown
.github/copilot-instructions.md     → Toujours appliqué
.github/instructions/*.instructions.md → Selon le pattern applyTo
```

**Exemple** : `typescript.instructions.md` avec `applyTo: "**/*.ts,**/*.tsx"` s'applique uniquement aux fichiers TypeScript.

### Prompts Réutilisables

Utiliser les prompts avec la commande `/` dans le chat :

```
/generate-tests
/code-review
/generate-docs
/refactor-code
```

Ou via le Command Palette :
1. `Ctrl+Shift+P` (ou `Cmd+Shift+P` sur Mac)
2. `Chat: Run Prompt`
3. Sélectionner le prompt

### Modes de Chat

Changer de mode dans le Chat view :
1. Ouvrir le Chat (`Ctrl+Alt+I`)
2. Cliquer sur le sélecteur de mode en haut
3. Choisir : Architect, Planner, ou Debugger

Chaque mode adapte le comportement de Copilot pour des tâches spécifiques.

### Serveurs MCP

#### Démarrer les Serveurs

```bash
# Démarrer tous les services
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter les services
docker-compose down
```

#### Utiliser les Tools MCP

En mode **Agent**, les tools MCP sont disponibles :

1. Ouvrir le Chat en mode Agent
2. Cliquer sur l'icône "Tools"
3. Sélectionner les tools à activer
4. Utiliser dans vos prompts

**Exemple** :
```
Liste mes issues GitHub ouvertes
```

Copilot utilisera automatiquement le tool GitHub MCP.

## 🛠️ Configuration

### Personnaliser les Instructions

Éditer `.github/copilot-instructions.md` pour vos règles globales.

Créer de nouvelles instructions dans `.github/instructions/` :

```markdown
---
applyTo: "**/*.java"
description: "Java coding standards"
---

# Java Standards

- Use Java 17 features
- Follow Google Java Style Guide
- ...
```

### Créer un Nouveau Prompt

Créer un fichier dans `.github/prompts/` :

```markdown
---
description: "What this prompt does"
mode: "agent"
tools: ["codebase", "search"]
---

# My Custom Prompt

Instructions pour Copilot...

Variables disponibles :
- ${selection}
- ${file}
- ${workspaceFolder}
```

### Créer un Chat Mode

Créer un fichier dans `.github/chatmodes/` :

```markdown
---
description: "Description of the chat mode"
tools: ["codebase"]
model: "Claude Sonnet 4"
---

# My Custom Chat Mode

Vous êtes un expert en...

## Votre Expertise
- Skill 1
- Skill 2

## Votre Approche
- How you help
```

### Ajouter un Serveur MCP

#### Via mcp.json

```json
{
  "servers": {
    "myserver": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@myorg/mcp-server"]
    }
  }
}
```

#### Via Docker

Ajouter dans `docker-compose.yml` :

```yaml
services:
  my-mcp-server:
    image: myorg/mcp-server:latest
    ports:
      - "3200:3200"
    environment:
      - API_KEY=${MY_API_KEY}
    networks:
      - mcp-network
```

## 🧪 Tests et CI/CD

Ce projet inclut une infrastructure complète de tests automatisés via **GitHub Actions**.

### Tests Disponibles

- **Tests unitaires** : Serveurs MCP (Database, API Client)
- **Tests d'intégration** : PostgreSQL + Redis + interactions services
- **Tests d'infrastructure** : Docker Compose, configuration
- **Tests de sécurité** : Scan Trivy des images Docker
- **Tests de performance** : Benchmarks PostgreSQL et Redis

### Exécution Locale

```bash
# Tous les tests
make test

# Tests unitaires seulement
make test-unit

# Tests d'intégration (nécessite Docker)
make dev                    # Démarrer les services
make test-integration       # Exécuter les tests

# Tests avec couverture
make test-coverage
```

### CI/CD GitHub Actions

Le workflow `.github/workflows/ci.yml` s'exécute automatiquement :

- ✅ **Push** vers `main`, `develop`, ou branches `migration/**`
- ✅ **Pull Requests** vers `main` ou `develop`
- ✅ **Déclenchement manuel** via GitHub UI

**10 jobs exécutés** :

1. **Validation** : Docker Compose, JSON, scripts
2. **Linting** : Markdown, Prettier
3. **Build** : Images Docker avec cache
4. **Tests unitaires** : pytest avec coverage → Codecov
5. **Tests infrastructure** : Configuration Docker
6. **Tests intégration** : PostgreSQL + Redis
7. **Tests scripts** : ShellCheck
8. **Scan sécurité** : Trivy → GitHub Security
9. **Validation docs** : Structure + liens
10. **Rapport** : Résumé dans GitHub Actions

📖 **Documentation complète** : [`tests/README.md`](tests/README.md)

## 🔐 Sécurité et Tokens

Les tokens et secrets doivent être dans `.env` (jamais commité) :

```bash
GITHUB_TOKEN=ghp_xxxxxxxxxxxxx
DATABASE_URL=postgresql://...
OPENAI_API_KEY=sk-...
```

Le fichier `.gitignore` est configuré pour ignorer `.env`.

## 📚 Ressources

### Documentation Officielle
- [GitHub Copilot Customization](https://code.visualstudio.com/docs/copilot/customization/overview)
- [Custom Instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- [Prompt Files](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
- [Chat Modes](https://code.visualstudio.com/docs/copilot/customization/custom-chat-modes)
- [MCP Servers](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)
- [Model Context Protocol](https://modelcontextprotocol.io/)

### Communauté
- [Awesome Copilot](https://github.com/github/awesome-copilot) - Collection communautaire
- [MCP Servers Registry](https://github.com/mcp) - Serveurs MCP officiels

## 🎓 Bonnes Pratiques

### Instructions
1. **Soyez spécifique** : Instructions claires et précises
2. **Utilisez des exemples** : Le code parle mieux que les mots
3. **Organisez par contexte** : Séparez par langage/framework
4. **Maintenez à jour** : Revoyez régulièrement vos instructions

### Prompts
1. **Un prompt = une tâche** : Évitez les prompts trop génériques
2. **Incluez des variables** : Utilisez `${selection}`, `${file}`, etc.
3. **Définissez le format de sortie** : Copilot saura quoi générer
4. **Testez et itérez** : Améliorez vos prompts avec l'usage

### Chat Modes
1. **Rôle clair** : Définissez précisément l'expertise du mode
2. **Tools appropriés** : Sélectionnez uniquement les tools nécessaires
3. **Format de réponse** : Structurez les réponses attendues
4. **Documentez** : Expliquez quand utiliser chaque mode

### MCP Servers
1. **Sécurisez** : N'exposez que les tools nécessaires
2. **Validez les entrées** : Toujours valider côté serveur
3. **Logs appropriés** : Facilitez le debugging
4. **Gérez les erreurs** : Retournez des erreurs explicites

## 🤝 Contribution

Améliorations bienvenues ! Pour contribuer :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 License

MIT License - voir le fichier [LICENSE](LICENSE) pour détails.

## 💡 Support

- 📖 [Documentation](https://code.visualstudio.com/docs/copilot)
- 💬 [GitHub Discussions](https://github.com/github/copilot-discussion)
- 🐛 [Issues](https://github.com/your-repo/issues)

---

**Fait avec ❤️ pour maximiser votre productivité avec GitHub Copilot**
