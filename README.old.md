# 🚀 Vordr - GitHub Copilot + Archon Integration# 🚀 Vordr - GitHub Copilot + Archon Integration



[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)



Template GitHub ultra-optimisé pour maximiser la synergie entre **GitHub Copilot** et **[Archon](https://github.com/coleam00/Archon)** - le système de knowledge base et task management pour développeurs.Template GitHub ultra-optimisé pour maximiser la synergie entre **GitHub Copilot** et **[Archon](https://github.com/coleam00/Archon)** - le système de knowledge base et task management pour développeurs.



> **Philosophie** : Développement guidé par la connaissance et les tâches, avec IA contextuelle maximale.> **Philosophie** : Développement guidé par la connaissance et les tâches, avec IA contextuelle maximale.



## ✨ Qu'est-ce que Vordr ?## ✨ Fonctionnalités



**Vordr** résout le problème de la **déconnexion entre les outils** :### 🎯 Instructions Personnalisées

- **Instructions globales** : Appliquées automatiquement à tous les chats

- ❌ **Avant** : Copilot sans contexte métier + documentation dispersée + tâches non synchronisées- **Instructions spécifiques** : Par langage (TypeScript, Python, etc.) avec patterns `applyTo`

- ✅ **Avec Vordr** : Copilot enrichi par Archon + knowledge base centralisée + développement task-driven- **Instructions contextuelles** : Testing, documentation, sécurité



### Architecture Simple### 📝 Prompts Réutilisables

- `/generate-tests` - Génération complète de tests

```- `/code-review` - Revue de code constructive

Archon (Knowledge + Tasks) ←→ GitHub Copilot (Code Generation)- `/generate-docs` - Documentation automatique

                ↑- `/refactor-code` - Refactoring intelligent

        Vordr Template (Configuration Optimale)

```### 💭 Chat Modes Spécialisés

- **Architect** - Conception d'architecture logicielle

## 🎯 Fonctionnalités- **Planner** - Création de plans d'implémentation

- **Debugger** - Résolution de bugs méthodique

### Expert Archon Intelligent

### 🔧 Serveurs MCP

**Un seul chatmode** ultra-optimisé : `@archon-expert`- Configuration Docker pour serveurs MCP locaux

- Exemple de serveur personnalisé (Database)

- ✅ **Knowledge-First Development** : Consulte automatiquement la base de connaissances Archon- Intégration GitHub, Git, FileSystem

- ✅ **Task-Driven Implementation** : Aligne le code avec les tâches métier actuelles

- ✅ **Context-Aware Generation** : Génère des configurations Copilot adaptées au projet## 📦 Installation

- ✅ **Pattern Documentation** : Enrichit automatiquement la knowledge base

### 1. Cloner le Template

### Configuration Intelligente

```bash

- 📋 **Instructions Archon-First** : Workflow optimal avec knowledge base et tasksgit clone <your-repo-url>

- 🎯 **Prompts Contextuels** : `/generate-copilot-config`, `/setup-archon`cd <project-name>

- 🔄 **Sync Parfaite** : Développement aligné avec business context```



## 🚀 Installation### 2. Installer les Dépendances



### 1. Utiliser ce Template```bash

# Si vous utilisez Node.js

```bashnpm install

# Créer nouveau projet depuis template

gh repo create mon-projet --template Charlie-Lucas/Vordr# Si vous utilisez Python

pip install -r requirements.txt

# Ou cloner directement```

git clone https://github.com/Charlie-Lucas/Vordr.git mon-projet

cd mon-projet### 3. Configurer les Variables d'Environnement

```

```bash

### 2. Installer et Configurer Archoncp .env.example .env

# Éditer .env avec vos tokens et configurations

```bash```

# Cloner et setup Archon (instance locale)

git clone -b stable https://github.com/coleam00/archon.git### 4. Démarrer les Serveurs MCP (Optionnel)

cd archon

```bash

# Configuration (voir doc Archon)docker-compose up -d

cp .env.example .env```

# Éditer .env avec vos credentials Supabase

### 5. Ouvrir dans VS Code

# Lancement

docker compose up --build -d```bash

```code .

```

### 3. Configuration Initiale

VS Code devrait automatiquement :

```bash- Suggérer d'installer les extensions recommandées

# Dans VS Code avec votre projet- Activer les instructions Copilot

# 1. Reload Window pour charger la config Copilot- Détecter les prompts et chat modes

Ctrl+Shift+P → "Developer: Reload Window"

## 📁 Structure du Projet

# 2. Tester le chatmode

@archon-expert Hello! Can you help me setup this project optimally?```

.

# 3. Générer config adaptée à votre projet├── .github/

/generate-copilot-config│   ├── copilot-instructions.md        # Instructions globales

│   ├── instructions/                  # Instructions spécifiques

# 4. Setup Archon optimal pour votre domaine│   │   ├── typescript.instructions.md

/setup-archon│   │   ├── python.instructions.md

```│   │   └── testing.instructions.md

│   ├── prompts/                       # Prompts réutilisables

## 💡 Utilisation Optimale│   │   ├── generate-tests.prompt.md

│   │   ├── code-review.prompt.md

### Workflow Recommandé│   │   ├── generate-docs.prompt.md

│   │   └── refactor-code.prompt.md

#### 1. **Knowledge Base First**│   └── chatmodes/                     # Modes de chat

│       ├── architect.chatmode.md

```│       ├── planner.chatmode.md

@archon-expert What should I crawl in Archon for a [Next.js e-commerce] project?│       └── debugger.chatmode.md

│

→ Setup knowledge base avec documentation pertinente├── .vscode/

→ Index code examples similaires│   ├── settings.json                  # Configuration VS Code

→ Structure projets et tâches métier│   └── extensions.json                # Extensions recommandées

```│

├── mcp-servers/                       # Serveurs MCP personnalisés

#### 2. **Task-Driven Development**│   └── database/

│       ├── Dockerfile

```│       ├── server.py

@archon-expert Based on current Archon tasks, what should I implement next?│       └── requirements.txt

│

→ Développement guidé par priorités métier├── mcp.json                           # Configuration MCP

→ Context automatique via knowledge base├── docker-compose.yml                 # Services MCP

→ Patterns validés par exemples indexés├── .env.example                       # Variables d'environnement

```├── .gitignore

└── README.md

#### 3. **Context-Aware Coding**```



```## 🎯 Utilisation

# Au lieu de :

"How do I implement authentication?"### Instructions Personnalisées



# Demander :Les instructions sont **appliquées automatiquement** selon le contexte :

@archon-expert "Based on our Archon knowledge base and current tasks, what's the best authentication approach for our [domain] project?"

```markdown

→ Réponse enrichie par contexte métier.github/copilot-instructions.md     → Toujours appliqué

→ Patterns spécifiques au domaine.github/instructions/*.instructions.md → Selon le pattern applyTo

→ Alignement avec architecture existante```

```

**Exemple** : `typescript.instructions.md` avec `applyTo: "**/*.ts,**/*.tsx"` s'applique uniquement aux fichiers TypeScript.

### Exemples Concrets

### Prompts Réutilisables

#### Génération Configuration Projet

Utiliser les prompts avec la commande `/` dans le chat :

```

/generate-copilot-config```

/generate-tests

→ Analyse stack technique automatique/code-review

→ Génère chatmodes domaine-spécifiques/generate-docs

→ Instructions adaptées au contexte/refactor-code

→ Prompts exploitant knowledge base Archon```

```

Ou via le Command Palette :

#### Setup Archon Optimal1. `Ctrl+Shift+P` (ou `Cmd+Shift+P` sur Mac)

2. `Chat: Run Prompt`

```3. Sélectionner le prompt

/setup-archon

### Modes de Chat

→ Sources documentation à crawler

→ Structure projets recommandéeChanger de mode dans le Chat view :

→ Templates tâches optimisées1. Ouvrir le Chat (`Ctrl+Alt+I`)

→ Integration Copilot configurée2. Cliquer sur le sélecteur de mode en haut

```3. Choisir : Architect, Planner, ou Debugger



## 🎨 Exemples d'ImpactChaque mode adapte le comportement de Copilot pour des tâches spécifiques.



### Avant Vordr### Serveurs MCP



```#### Démarrer les Serveurs

Développeur: "Comment implémenter un checkout?"

Copilot: Réponse générique sans contexte métier```bash

Résultat: Code déconnecté des requirements, patterns non optimaux# Démarrer tous les services

```docker-compose up -d



### Avec Vordr# Voir les logs

docker-compose logs -f

```

@archon-expert: "Based on our e-commerce knowledge base and current checkout optimization task, implement the checkout flow"# Arrêter les services

Copilot: Code contextuel avec patterns e-commerce validés, intégration Stripe selon docs crawlées, aligné avec tâche Archondocker-compose down

Résultat: Implementation optimale, business-aware, réutilisable```

```

#### Utiliser les Tools MCP

## 🔧 Structure Template

En mode **Agent**, les tools MCP sont disponibles :

```

Vordr/1. Ouvrir le Chat en mode Agent

├── README.md                           # Cette documentation2. Cliquer sur l'icône "Tools"

├── LICENSE                             # MIT License3. Sélectionner les tools à activer

├── .github/4. Utiliser dans vos prompts

│   ├── chatmodes/

│   │   └── archon-expert.chatmode.md   # Le chatmode intelligent unique**Exemple** :

│   ├── instructions/```

│   │   └── archon-workflow.instructions.md  # Workflow Archon-FirstListe mes issues GitHub ouvertes

│   └── prompts/```

│       ├── generate-copilot-config.prompt.md  # Génération config

│       └── setup-archon.prompt.md             # Setup Archon optimalCopilot utilisera automatiquement le tool GitHub MCP.

└── .gitignore

```## 🛠️ Configuration



**Simplicité maximale** : Pas de complexité inutile, juste l'essentiel pour exploiter Archon + Copilot.### Personnaliser les Instructions



## 🎯 Cas d'UsageÉditer `.github/copilot-instructions.md` pour vos règles globales.



### E-commerce PlatformCréer de nouvelles instructions dans `.github/instructions/` :



``````markdown

Knowledge Base: Shopify docs, Stripe guides, e-commerce patterns---

Tasks: Product catalog, checkout flow, inventory managementapplyTo: "**/*.java"

Résultat: Code optimisé pour conversion et performancedescription: "Java coding standards"

```---



### SaaS Application# Java Standards



```- Use Java 17 features

Knowledge Base: Authentication best practices, SaaS metrics, scaling patterns- Follow Google Java Style Guide

Tasks: User onboarding, subscription management, analytics- ...

Résultat: Architecture SaaS proven, patterns scalables```

```

### Créer un Nouveau Prompt

### Fintech Application

Créer un fichier dans `.github/prompts/` :

```

Knowledge Base: Compliance guides, security patterns, payment regulations```markdown

Tasks: KYC implementation, transaction processing, audit trails---

Résultat: Code compliant et sécurisé by designdescription: "What this prompt does"

```mode: "agent"

tools: ["codebase", "search"]

## 🚀 Bénéfices---



### Productivité# My Custom Prompt



- **3-5x faster** développement avec context pré-chargéInstructions pour Copilot...

- **Réduction 80%** temps recherche documentation

- **Élimination** développement en siloVariables disponibles :

- ${selection}

### Qualité- ${file}

- ${workspaceFolder}

- **Patterns validés** par knowledge base d'experts```

- **Cohérence** architecture via context partagé

- **Réutilisabilité** patterns documentés automatiquement### Créer un Chat Mode



### Alignement BusinessCréer un fichier dans `.github/chatmodes/` :



- **Développement task-driven** aligné priorités métier```markdown

- **Decisions traçables** via Archon knowledge base---

- **Context métier** intégré dans chaque ligne de codedescription: "Description of the chat mode"

tools: ["codebase"]

## 📚 Resourcesmodel: "Claude Sonnet 4"

---

### Archon

# My Custom Chat Mode

- [Archon Repository](https://github.com/coleam00/Archon) - Le système knowledge base + task management

- [Archon Documentation](https://github.com/coleam00/Archon/blob/main/README.md) - Setup et utilisationVous êtes un expert en...

- [MCP Protocol](https://modelcontextprotocol.io/) - Model Context Protocol specs

## Votre Expertise

### GitHub Copilot- Skill 1

- Skill 2

- [Copilot Customization](https://code.visualstudio.com/docs/copilot/customization/overview) - Configuration avancée

- [Chat Modes](https://code.visualstudio.com/docs/copilot/customization/chat-modes) - Documentation chatmodes## Votre Approche

- [Instructions](https://code.visualstudio.com/docs/copilot/customization/instructions) - Instructions personnalisées- How you help

```

---

### Ajouter un Serveur MCP

**Vordr transforme votre développement** : de l'implémentation en aveugle vers le développement intelligent, contextuel et aligné business.

#### Via mcp.json

🚀 **Commencez maintenant** : Utilisez ce template et découvrez la puissance d'Archon + Copilot ensemble !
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
