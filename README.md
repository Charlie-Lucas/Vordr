# Vordr - Plateforme de Génération 3D Robotique# Vordr - Plateforme de Génération 3D Robotique# 🚀 Vordr - GitHub Copilot + Archon Integration# 🚀 Vordr - GitHub Copilot + Archon Integration



[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)

[![Docker](https://img.shields.io/badge/docker-required-blue.svg)](https://www.docker.com/)[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[![MongoDB](https://img.shields.io/badge/mongodb-7.0-green.svg)](https://www.mongodb.com/)

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)

**Génération paramétrique de modèles 3D robotiques avec simulation physique intégrée.**

[![Docker](https://img.shields.io/badge/docker-required-blue.svg)](https://www.docker.com/)[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---



## 📋 Vue d'Ensemble

**Génération paramétrique de modèles 3D robotiques avec simulation physique.**

Vordr est une plateforme complète pour :

- 🎨 **Génération CAD** : Modèles 3D paramétriques avec CadQuery

- 🤖 **Simulation physique** : Tests PyBullet headless

- 📦 **Export multi-formats** : STEP, STL, URDF---Template GitHub ultra-optimisé pour maximiser la synergie entre **GitHub Copilot** et **[Archon](https://github.com/coleam00/Archon)** - le système de knowledge base et task management pour développeurs.Template GitHub ultra-optimisé pour maximiser la synergie entre **GitHub Copilot** et **[Archon](https://github.com/coleam00/Archon)** - le système de knowledge base et task management pour développeurs.

- 💾 **Gestion centralisée** : MongoDB + API FastAPI

- 🎯 **Interface moderne** : Nuxt 3 + Three.js



---## 📋 Vue d'Ensemble



## 🚀 Quick Start



### PrérequisVordr est une plateforme complète pour la génération paramétrique de modèles 3D robotiques. Elle combine CadQuery pour la génération CAD, PyBullet pour la simulation physique, et une architecture moderne multi-app.> **Philosophie** : Développement guidé par la connaissance et les tâches, avec IA contextuelle maximale.> **Philosophie** : Développement guidé par la connaissance et les tâches, avec IA contextuelle maximale.



- Docker & Docker Compose

- Git

## 🏗️ Architecture

### Installation



```bash

# Cloner le repository```## ✨ Qu'est-ce que Vordr ?## ✨ Fonctionnalités

git clone https://github.com/Charlie-Lucas/Vordr.git

cd VordrVordr/



# Configurer l'environnement├── backend-3d/         # Service génération 3D (Python, CadQuery, PyBullet)

cp .env.example .env

# Éditer .env avec vos credentials├── frontend/           # Interface utilisateur (Nuxt 3, Vue 3, Three.js)



# Lancer les services├── database/           # Configuration MongoDB**Vordr** résout le problème de la **déconnexion entre les outils** :### 🎯 Instructions Personnalisées

cd .infrastructure

docker compose up -d├── .infrastructure/    # Docker, CI/CD



# Vérifier le statut├── docs/              # Documentation complète- **Instructions globales** : Appliquées automatiquement à tous les chats

docker compose ps

```├── artifacts/         # Modèles générés



### Accès aux services└── scripts/           # Scripts utilitaires- ❌ **Avant** : Copilot sans contexte métier + documentation dispersée + tâches non synchronisées- **Instructions spécifiques** : Par langage (TypeScript, Python, etc.) avec patterns `applyTo`



- **MongoDB**: `localhost:27017````

- **Mongo Express** (dev): `localhost:8081`

- **Backend API** (futur): `localhost:8000`- ✅ **Avec Vordr** : Copilot enrichi par Archon + knowledge base centralisée + développement task-driven- **Instructions contextuelles** : Testing, documentation, sécurité

- **Frontend** (futur): `localhost:3000`

### Services

---



## 🏗️ Architecture

- **backend-3d** - API REST FastAPI pour génération de modèles (port 8000)

```

Vordr/- **frontend** - Interface utilisateur Nuxt 3 (port 3000) *à venir*### Architecture Simple### 📝 Prompts Réutilisables

├── backend-3d/          # Service génération 3D

│   ├── src/- **mongodb** - Base de données pour métadonnées (port 27017) *à venir*

│   │   ├── modeling/    # CadQuery models

│   │   ├── simulation/  # PyBullet simulation- `/generate-tests` - Génération complète de tests

│   │   ├── export/      # Format conversion

│   │   └── validation/  # Model validation## 🚀 Quick Start

│   └── tests/           # Tests unitaires

│```- `/code-review` - Revue de code constructive

├── frontend/            # Interface utilisateur (futur)

│   ├── components/      # Vue components### Prerequisites

│   ├── composables/     # Vue composables

│   └── pages/           # Nuxt pagesArchon (Knowledge + Tasks) ←→ GitHub Copilot (Code Generation)- `/generate-docs` - Documentation automatique

│

├── database/            # MongoDB configuration- Docker & Docker Compose

│   ├── init/            # Init scripts

│   └── schemas/         # JSON schemas- Python 3.12+ (pour développement local)                ↑- `/refactor-code` - Refactoring intelligent

│

├── .infrastructure/     # Docker & deployment- Node.js 18+ (pour frontend, à venir)

│   ├── docker-compose.yml

│   ├── Dockerfile.backend        Vordr Template (Configuration Optimale)

│   └── README.md

│### Installation

├── docs/                # Documentation

│   ├── architecture.md  # System design```### 💭 Chat Modes Spécialisés

│   ├── api.md          # API reference

│   ├── development.md  # Dev guide```bash

│   ├── deployment.md   # Production guide

│   ├── security.md     # Security practices# Cloner le repository- **Architect** - Conception d'architecture logicielle

│   └── disaster-recovery.md  # DR runbook

│git clone https://github.com/yourusername/vordr.git

├── artifacts/           # Generated models

│   └── [model_name]/    # STEP, STL, URDF, meshescd vordr## 🎯 Fonctionnalités- **Planner** - Création de plans d'implémentation

│

└── scripts/             # Utility scripts

    ├── backup_*.sh      # Backup scripts

    ├── restore_*.sh     # Restore scripts# Démarrer les services Docker- **Debugger** - Résolution de bugs méthodique

    └── validate_*.py    # Validation

```make docker-up



### Technologies### Expert Archon Intelligent



| Component | Stack |# OU manuellement

|-----------|-------|

| **Backend** | Python 3.11, FastAPI, CadQuery, PyBullet |cd .infrastructure### 🔧 Serveurs MCP

| **Frontend** | Nuxt 3, Vue 3, TypeScript, Three.js, TailwindCSS |

| **Database** | MongoDB 7.0 |docker compose up -d

| **Infrastructure** | Docker, Docker Compose, GitHub Actions |

| **3D Modeling** | CadQuery (Python CAD library) |```**Un seul chatmode** ultra-optimisé : `@archon-expert`- Configuration Docker pour serveurs MCP locaux

| **Simulation** | PyBullet (headless physics engine) |



---

### Development Local (Backend)- Exemple de serveur personnalisé (Database)

## 📚 Documentation



| Document | Description |

|----------|-------------|```bash- ✅ **Knowledge-First Development** : Consulte automatiquement la base de connaissances Archon- Intégration GitHub, Git, FileSystem

| [Architecture](docs/architecture.md) | System design and rationale |

| [API Reference](docs/api.md) | API endpoints and schemas |cd backend-3d

| [Development Guide](docs/development.md) | Setup and workflow |

| [Deployment Guide](docs/deployment.md) | Production deployment |- ✅ **Task-Driven Implementation** : Aligne le code avec les tâches métier actuelles

| [Security](docs/security.md) | Security practices and scanning |

| [Disaster Recovery](docs/disaster-recovery.md) | Backup & DR procedures |# Créer environnement virtuel



### Component READMEspython -m venv .venv- ✅ **Context-Aware Generation** : Génère des configurations Copilot adaptées au projet## 📦 Installation



- [Backend](backend-3d/README.md) - Python backend setupsource .venv/bin/activate  # Linux/Mac

- [Frontend](frontend/README.md) - Nuxt frontend guide (à venir)

- [Infrastructure](.infrastructure/README.md) - Docker & deployment# .venv\Scripts\activate   # Windows- ✅ **Pattern Documentation** : Enrichit automatiquement la knowledge base



---



## 💡 Features# Installer dépendances### 1. Cloner le Template



### ✅ Implémenté (Phase 1-2)pip install -r requirements.txt



- [x] Architecture multi-app restructurée### Configuration Intelligente

- [x] MongoDB database avec schemas et indexes

- [x] Scripts backup/restore automatisés# Exécuter tests

- [x] Security scanning (Trivy, CodeQL, Dependabot)

- [x] Disaster recovery runbookpytest tests/ -v```bash

- [x] CI/CD workflows (backend tests, Docker build, security)

- [x] Génération modèles 3D (8 modèles robotiques)

- [x] Export multi-formats (STEP, STL, URDF)

# Lancer génération modèles- 📋 **Instructions Archon-First** : Workflow optimal avec knowledge base et tasksgit clone <your-repo-url>

### 🔄 En Cours (Phase 3)

python ../scripts/generate_all_models.py

- [ ] Backend FastAPI REST API

- [ ] Frontend Nuxt 3 UI```- 🎯 **Prompts Contextuels** : `/generate-copilot-config`, `/setup-archon`cd <project-name>

- [ ] Simulation PyBullet intégrée

- [ ] Monitoring stack (Prometheus + Grafana)

- [ ] Production deployment config

## 🎨 Modèles Disponibles- 🔄 **Sync Parfaite** : Développement aligné avec business context```

### 📅 Planifié (Phase 4+)



- [ ] Tests d'intégration complets

- [ ] Staging environmentVordr peut générer les modèles robotiques suivants :

- [ ] Performance optimizations

- [ ] Advanced 3D features



---| Modèle | Description | Paramètres Clés |## 🚀 Installation### 2. Installer les Dépendances



## 🔧 Development|--------|-------------|-----------------|



### Backend Development| **robot_wheel** | Roue robotique avec rayons | diameter, width, spoke_count |



```bash| **motor_mount** | Support moteur DC | motor_diameter, mount_holes |

# Setup Python environment

cd backend-3d| **servo_bracket** | Support servo SG90 | servo_type, mounting_style |### 1. Utiliser ce Template```bash

python -m venv venv

source venv/bin/activate  # or `venv\Scripts\activate` on Windows| **mount_bracket** | Équerre de montage | length, width, hole_diameter |

pip install -r requirements.txt

| **servo_horn** | Trompette de servo | arm_count, length |# Si vous utilisez Node.js

# Run tests

pytest tests/ -v --cov=src| **spacer** | Entretoise cylindrique | diameter, height |



# Validate models```bashnpm install

python scripts/validate_models.py

```## 📦 Export Formats



### Infrastructure# Créer nouveau projet depuis template



```bash- **STL** - Pour impression 3D

# Start all services

cd .infrastructure- **STEP** - Pour CAD interchangegh repo create mon-projet --template Charlie-Lucas/Vordr# Si vous utilisez Python

docker compose up -d

- **URDF** - Pour simulation robotique (avec propriétés physiques)

# View logs

docker compose logs -f mongodbpip install -r requirements.txt



# Restart service## 🧪 Tests

docker compose restart mongodb

# Ou cloner directement```

# Stop all

docker compose down```bash

```

# Tous les testsgit clone https://github.com/Charlie-Lucas/Vordr.git mon-projet

### Backup & Restore

make test

```bash

# Complete backupcd mon-projet### 3. Configurer les Variables d'Environnement

./scripts/backup_complete.sh ./backups

# Tests par catégorie

# MongoDB only

./scripts/backup_mongodb.sh ./backups/mongodbmake test-unit          # Tests unitaires```



# Artifacts onlymake test-integration   # Tests d'intégration

./scripts/backup_artifacts.sh ./artifacts ./backups/artifacts

make test-property      # Property-based tests (Hypothesis)```bash

# Restore MongoDB

./scripts/restore_mongodb.sh ./backups/mongodb/20251018_123456make test-simulation    # Tests simulation physique



# Restore artifacts```### 2. Installer et Configurer Archoncp .env.example .env

./scripts/restore_artifacts.sh ./backups/artifacts/20251018_123456/artifacts.tar.gz

```



---## 📚 Documentation# Éditer .env avec vos tokens et configurations



## 🧪 Testing



```bash### Guides Principaux```bash```

# Unit tests

pytest tests/unit/ -v



# Property-based tests- [Architecture](docs/architecture.md) - Vue d'ensemble système# Cloner et setup Archon (instance locale)

pytest tests/property/ -v

- [API Documentation](docs/api.md) - Endpoints REST (à venir)

# Integration tests (requires Docker)

pytest tests/integration/ -v- [Development Guide](docs/development.md) - Guide développement (à créer)git clone -b stable https://github.com/coleam00/archon.git### 4. Démarrer les Serveurs MCP (Optionnel)



# Coverage report- [Deployment Guide](docs/deployment.md) - Guide déploiement (à créer)

pytest --cov=src --cov-report=html

open htmlcov/index.htmlcd archon

```

### Documentation par Application

---

```bash

## 📦 Generated Models

- [Backend 3D](backend-3d/README.md) - Service génération 3D

Currently available in `artifacts/`:

- [Frontend](frontend/README.md) - Interface utilisateur# Configuration (voir doc Archon)docker-compose up -d

- **Motor Mounts**: Standard & large motor mounts

- **Wheels**: Standard & robot wheels- [Database](database/README.md) - Configuration MongoDB

- **Brackets**: Mount bracket & servo bracket (SG90)

- **Components**: Servo horn, spacer- [Infrastructure](.infrastructure/README.md) - Docker & CI/CDcp .env.example .env```



Each model includes:

- `.step` - STEP CAD file

- `.stl` - STL mesh for 3D printing## 🛠️ Development# Éditer .env avec vos credentials Supabase

- `*.urdf` - URDF robot description

- `meshes/` - Mesh files for simulation



---### Makefile Commands### 5. Ouvrir dans VS Code



## 🔒 Security



Vordr implements multiple security layers:```bash# Lancement



- **Container Scanning**: Trivy (daily)# Docker

- **SAST**: CodeQL analysis (weekly)

- **Dependency Updates**: Dependabot (automated)make docker-up          # Démarrer servicesdocker compose up --build -d```bash

- **SBOM Generation**: Software Bill of Materials

- **Secrets Management**: Environment variables + Docker secretsmake docker-down        # Arrêter services

- **Backup & DR**: Automated backups, 1h RTO/RPO

make docker-logs        # Voir logs```code .

See [Security Documentation](docs/security.md) for details.



---

# Build```

## 🤝 Contributing

make build              # Build production image

1. Fork the repository

2. Create a feature branch (`git checkout -b feature/amazing-feature`)make build-dev          # Build development image### 3. Configuration Initiale

3. Commit your changes (`git commit -m 'feat: add amazing feature'`)

4. Push to the branch (`git push origin feature/amazing-feature`)make build-all          # Build toutes images

5. Open a Pull Request

VS Code devrait automatiquement :

### Commit Conventions

# Tests

Follow [Conventional Commits](https://www.conventionalcommits.org/):

make test               # Tous tests```bash- Suggérer d'installer les extensions recommandées

- `feat:` - New feature

- `fix:` - Bug fixmake test-unit          # Tests unitaires

- `docs:` - Documentation only

- `style:` - Code style changesmake test-integration   # Tests intégration# Dans VS Code avec votre projet- Activer les instructions Copilot

- `refactor:` - Code refactoring

- `test:` - Add tests

- `chore:` - Maintenance tasks

# Code Quality# 1. Reload Window pour charger la config Copilot- Détecter les prompts et chat modes

---

make lint               # Linter

## 📄 License

make format             # FormatterCtrl+Shift+P → "Developer: Reload Window"

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

make check-format       # Vérifier format

---

```## 📁 Structure du Projet

## 🙏 Acknowledgments



- **CadQuery** - Python CAD library

- **PyBullet** - Physics simulation### Structure de Développement# 2. Tester le chatmode

- **FastAPI** - Modern Python web framework

- **Nuxt 3** - Vue.js meta-framework

- **MongoDB** - NoSQL database

```bash@archon-expert Hello! Can you help me setup this project optimally?```

---

# Backend

## 📞 Support

cd backend-3d.

- **Documentation**: See [docs/](docs/) directory

- **Issues**: [GitHub Issues](https://github.com/Charlie-Lucas/Vordr/issues)pytest tests/           # Exécuter tests

- **Discussions**: [GitHub Discussions](https://github.com/Charlie-Lucas/Vordr/discussions)

ruff check src/         # Linter# 3. Générer config adaptée à votre projet├── .github/

---

black src/              # Formatter

**Made with ❤️ for the robotics community**

/generate-copilot-config│   ├── copilot-instructions.md        # Instructions globales

# Frontend (à venir)

cd frontend│   ├── instructions/                  # Instructions spécifiques

npm run dev             # Dev server

npm run test            # Tests# 4. Setup Archon optimal pour votre domaine│   │   ├── typescript.instructions.md

npm run lint            # Linter

```/setup-archon│   │   ├── python.instructions.md



## 🔧 Stack Technique```│   │   └── testing.instructions.md



### Backend│   ├── prompts/                       # Prompts réutilisables

- **Python 3.12+** - Langage principal

- **CadQuery** - Génération CAD paramétrique## 💡 Utilisation Optimale│   │   ├── generate-tests.prompt.md

- **PyBullet** - Simulation physique

- **FastAPI** - API REST (à implémenter)│   │   ├── code-review.prompt.md

- **Motor** - MongoDB async driver (à implémenter)

- **Pytest** - Testing framework### Workflow Recommandé│   │   ├── generate-docs.prompt.md

- **Hypothesis** - Property-based testing

│   │   └── refactor-code.prompt.md

### Frontend (à venir)

- **Nuxt 3** - Vue framework#### 1. **Knowledge Base First**│   └── chatmodes/                     # Modes de chat

- **Vue 3** - UI framework

- **TypeScript** - Langage│       ├── architect.chatmode.md

- **Three.js** - Visualisation 3D

- **Tailwind CSS** - Styling```│       ├── planner.chatmode.md



### Infrastructure@archon-expert What should I crawl in Archon for a [Next.js e-commerce] project?│       └── debugger.chatmode.md

- **Docker** - Containerisation

- **docker-compose** - Orchestration│

- **MongoDB** - Database

- **GitHub Actions** - CI/CD (à configurer)→ Setup knowledge base avec documentation pertinente├── .vscode/



## 📊 Status du Projet→ Index code examples similaires│   ├── settings.json                  # Configuration VS Code



### ✅ Complété (Phase 1-3)→ Structure projets et tâches métier│   └── extensions.json                # Extensions recommandées



- [x] Structure multi-app```│

- [x] Backend 3D avec CadQuery

- [x] 8 modèles robotiques paramétriques├── mcp-servers/                       # Serveurs MCP personnalisés

- [x] Export STL, STEP, URDF

- [x] Tests unitaires et intégration#### 2. **Task-Driven Development**│   └── database/

- [x] Docker configuration

- [x] Documentation de base│       ├── Dockerfile



### 🚧 En Cours```│       ├── server.py



- [ ] API REST FastAPI@archon-expert Based on current Archon tasks, what should I implement next?│       └── requirements.txt

- [ ] Intégration MongoDB

- [ ] Frontend Nuxt 3│

- [ ] Simulation PyBullet

- [ ] Tests d'intégration complets→ Développement guidé par priorités métier├── mcp.json                           # Configuration MCP

- [ ] CI/CD GitHub Actions

→ Context automatique via knowledge base├── docker-compose.yml                 # Services MCP

### 📅 Roadmap

→ Patterns validés par exemples indexés├── .env.example                       # Variables d'environnement

**Court Terme**

1. Implémenter API FastAPI```├── .gitignore

2. Setup MongoDB

3. Initialiser frontend Nuxt└── README.md

4. Intégration PyBullet

#### 3. **Context-Aware Coding**```

**Moyen Terme**

1. Frontend UI complet

2. Visualisation 3D Three.js

3. Authentification utilisateurs```## 🎯 Utilisation

4. Tests E2E

# Au lieu de :

**Long Terme**

1. Bibliothèque modèles prédéfinis"How do I implement authentication?"### Instructions Personnalisées

2. Collaboration temps réel

3. Machine learning pour optimisation

4. Marketplace modèles

# Demander :Les instructions sont **appliquées automatiquement** selon le contexte :

## 🤝 Contributing

@archon-expert "Based on our Archon knowledge base and current tasks, what's the best authentication approach for our [domain] project?"

Les contributions sont bienvenues ! Voir [CONTRIBUTING.md](CONTRIBUTING.md) (à créer).

```markdown

### Development Workflow

→ Réponse enrichie par contexte métier.github/copilot-instructions.md     → Toujours appliqué

1. Fork le projet

2. Créer branche feature (`git checkout -b feature/AmazingFeature`)→ Patterns spécifiques au domaine.github/instructions/*.instructions.md → Selon le pattern applyTo

3. Commit changements (`git commit -m 'feat: Add AmazingFeature'`)

4. Push vers branche (`git push origin feature/AmazingFeature`)→ Alignement avec architecture existante```

5. Ouvrir Pull Request

```

### Conventions

**Exemple** : `typescript.instructions.md` avec `applyTo: "**/*.ts,**/*.tsx"` s'applique uniquement aux fichiers TypeScript.

- **Commits** : Conventional Commits (`feat:`, `fix:`, `docs:`, etc.)

- **Branches** : `feature/`, `bugfix/`, `refactor/`### Exemples Concrets

- **Code** : Black formatter, Ruff linter, type hints

- **Tests** : Coverage >80%### Prompts Réutilisables



## 📄 License#### Génération Configuration Projet



Ce projet est sous licence MIT - voir [LICENSE](LICENSE).Utiliser les prompts avec la commande `/` dans le chat :



## 🙏 Acknowledgments```



- [CadQuery](https://github.com/CadQuery/cadquery) - Génération CAD en Python/generate-copilot-config```

- [PyBullet](https://pybullet.org/) - Simulation physique

- [FastAPI](https://fastapi.tiangolo.com/) - Framework API moderne/generate-tests

- [Nuxt](https://nuxt.com/) - Framework Vue full-stack

→ Analyse stack technique automatique/code-review

## 📞 Contact

→ Génère chatmodes domaine-spécifiques/generate-docs

- **Project Lead** : [Your Name]

- **Repository** : [https://github.com/yourusername/vordr](https://github.com/yourusername/vordr)→ Instructions adaptées au contexte/refactor-code

- **Issues** : [https://github.com/yourusername/vordr/issues](https://github.com/yourusername/vordr/issues)

→ Prompts exploitant knowledge base Archon```

---

```

**Built with ❤️ using GitHub Copilot and Archon MCP**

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
