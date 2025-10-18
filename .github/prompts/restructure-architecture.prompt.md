---
description: "🔧 Setup Complete Modeling & Testing Pipeline"
mode: "devops"
---
# Restructure Vordr Project - Architecture Multi-App

**Tâche Archon** : `16e0b7e3-a99b-4fa4-aa8f-b8d78096e5a5`  
**Assigné à** : @devops  
**Priorité** : 190 (CRITIQUE - Bloque toutes les autres tâches)  
**Feature** : architecture-restructure  
**Temps estimé** : 2-3h

---

## Context

Le projet Vordr est actuellement une structure monolithique avec tout dans la racine. Nous devons le restructurer en architecture multi-app claire avec séparation backend 3D, frontend, et infrastructure.

**État actuel** :
```
Vordr/
├── src/            # Code Python mélangé
├── tests/          # Tests mélangés
├── Dockerfile      # Config Docker dans racine
├── docker-compose.yml
└── artifacts/      # Modèles générés
```

**Problèmes** :
- Pas de séparation frontend/backend
- Docker config mélangée avec code
- Difficile d'ajouter nouvelles apps
- Tests et source dans même hiérarchie

---

## Objectif

Créer structure multi-app professionnelle avec séparation claire des responsabilités.

**Architecture cible** :
```
Vordr/
├── .infrastructure/        # Docker, CI/CD
│   ├── docker-compose.yml
│   ├── docker-compose.dev.yml
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   ├── .dockerignore
│   └── nginx.conf (optionnel)
│
├── backend-3d/            # Service génération 3D
│   ├── src/
│   │   ├── modeling/      # CadQuery models
│   │   ├── export/        # Export formats
│   │   ├── validation/    # Validation
│   │   ├── simulation/    # PyBullet (futur)
│   │   └── api/           # FastAPI (futur)
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   ├── property/
│   │   └── simulation/
│   ├── requirements.txt
│   ├── pyproject.toml
│   ├── pytest.ini
│   └── README.md
│
├── frontend/              # UI Nuxt/Vite (à créer)
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── README.md
│
├── database/              # MongoDB config
│   ├── init/
│   │   └── 01-init.js
│   ├── schemas/
│   │   ├── models.json
│   │   └── exports.json
│   └── README.md
│
├── docs/                  # Documentation
│   ├── architecture.md
│   ├── api.md
│   ├── development.md
│   └── deployment.md
│
├── artifacts/             # Modèles générés (reste en place)
├── scripts/               # Scripts utilitaires (reste en place)
├── migrations/            # Migrations DB (reste en place)
├── .github/              # Copilot config (reste en place)
├── README.md             # Mis à jour
└── Makefile              # Mis à jour
```

---

## Tâches Détaillées

### Phase 1: Créer Nouvelle Structure

```bash
# 1. Créer dossiers principaux
mkdir -p .infrastructure
mkdir -p backend-3d/src backend-3d/tests
mkdir -p frontend/src frontend/public
mkdir -p database/init database/schemas
mkdir -p docs

# 2. Créer sous-dossiers backend
mkdir -p backend-3d/src/{modeling,export,validation,simulation,api}
mkdir -p backend-3d/tests/{unit,integration,property,simulation}
```

### Phase 2: Déplacer Code Backend

```bash
# 1. Déplacer code source Python
mv src/* backend-3d/src/
rmdir src

# 2. Déplacer tests
mv tests/* backend-3d/tests/
rmdir tests

# 3. Déplacer fichiers config Python
mv requirements.txt backend-3d/
mv pyproject.toml backend-3d/
mv pytest.ini backend-3d/
```

### Phase 3: Déplacer Configuration Docker

```bash
# 1. Déplacer et renommer Dockerfile
mv Dockerfile .infrastructure/Dockerfile.backend

# 2. Déplacer docker-compose
mv docker-compose.yml .infrastructure/

# 3. Déplacer .dockerignore si existe
if [ -f .dockerignore ]; then
  mv .dockerignore .infrastructure/
fi
```

### Phase 4: Créer READMEs

**backend-3d/README.md** :
```markdown
# Backend 3D - Vordr

Service de génération paramétrique de modèles 3D robotiques.

## Stack
- Python 3.12+
- CadQuery (génération 3D)
- PyBullet (simulation physique)
- FastAPI (API REST)

## Setup
```bash
cd backend-3d
pip install -r requirements.txt
```

## Tests
```bash
pytest tests/
```

## API (à venir)
FastAPI sur port 8000
```

**frontend/README.md** :
```markdown
# Frontend - Vordr

Interface utilisateur pour génération et visualisation 3D.

## Stack (à configurer)
- Vite
- Nuxt 3
- Vue 3 + TypeScript
- Three.js
- Tailwind CSS

## Setup
```bash
cd frontend
npm install
npm run dev
```
```

**database/README.md** :
```markdown
# Database - MongoDB

Configuration et schémas MongoDB pour Vordr.

## Collections
- `models` - Métadonnées modèles générés
- `exports` - Historique exports
- `simulations` - Résultats simulations
- `users` - Gestion utilisateurs (futur)

## Setup
Voir `.infrastructure/docker-compose.yml`
```

**.infrastructure/README.md** :
```markdown
# Infrastructure - Vordr

Configuration Docker et CI/CD.

## Services
- backend-3d: API Python (port 8000)
- frontend: UI Nuxt (port 3000)
- mongodb: Database (port 27017)

## Commands
```bash
# Démarrer tous services
docker compose up -d

# Logs
docker compose logs -f

# Stop
docker compose down
```
```

### Phase 5: Mettre à Jour Chemins

**Mettre à jour `.infrastructure/docker-compose.yml`** :
```yaml
services:
  backend-3d:
    build:
      context: ../backend-3d
      dockerfile: ../.infrastructure/Dockerfile.backend
    volumes:
      - ../backend-3d/src:/app/src
      - ../artifacts:/app/artifacts
    # ... reste config
```

**Mettre à jour Makefile** (racine) :
```makefile
# Backend commands
backend-shell:
	cd backend-3d && make shell

backend-test:
	cd backend-3d && make test

# Frontend commands (à ajouter)
frontend-dev:
	cd frontend && npm run dev

# Docker commands
docker-up:
	cd .infrastructure && docker compose up -d

docker-down:
	cd .infrastructure && docker compose down

docker-logs:
	cd .infrastructure && docker compose logs -f
```

**Mettre à jour scripts/*** :
```bash
# Dans scripts/generate_all_models.py
# Mettre à jour imports:
# from src.modeling import ... 
# devient:
# import sys
# sys.path.insert(0, '../backend-3d')
# from backend-3d.src.modeling import ...
```

### Phase 6: Créer Documentation

**docs/architecture.md** - Vue d'ensemble architecture  
**docs/development.md** - Guide développement  
**docs/api.md** - Documentation API (skeleton)  
**docs/deployment.md** - Guide déploiement

### Phase 7: Mettre à Jour README Principal

```markdown
# Vordr - Plateforme de Génération 3D Robotique

Génération paramétrique de modèles 3D et simulation robotique.

## Architecture

- **backend-3d/** - Service génération 3D (Python, CadQuery, PyBullet)
- **frontend/** - Interface utilisateur (Nuxt, Vue 3, Three.js)
- **database/** - Configuration MongoDB
- **.infrastructure/** - Docker, CI/CD

## Quick Start

```bash
# Backend
cd backend-3d
pip install -r requirements.txt
pytest

# Frontend (à configurer)
cd frontend
npm install
npm run dev

# Docker
cd .infrastructure
docker compose up -d
```

## Documentation

Voir [docs/](docs/) pour documentation complète.
```

---

## Validation

### Checklist

- [ ] **Structure créée** - Tous dossiers existent
- [ ] **Code déplacé** - Aucun fichier perdu
- [ ] **Docker fonctionne** - `docker compose up` ok
- [ ] **Tests passent** - `pytest backend-3d/tests/` ok
- [ ] **Chemins mis à jour** - Imports corrects
- [ ] **READMEs créés** - Documentation de base présente
- [ ] **Makefile fonctionnel** - Commandes raccourcies ok
- [ ] **Git status propre** - Pas de fichiers oubliés

### Commandes de Validation

```bash
# 1. Vérifier structure
tree -L 2 -d

# 2. Tester imports Python
cd backend-3d
python -c "from src.modeling import robot_parts; print('OK')"

# 3. Exécuter tests
pytest tests/ -v

# 4. Tester Docker
cd ../.infrastructure
docker compose config  # Valider config
docker compose up -d backend-3d
docker compose ps

# 5. Vérifier artifacts
ls -la ../artifacts/

# 6. Git status
git status
```

---

## Acceptance Criteria

- [x] Structure de dossiers créée selon plan
- [x] Code Python existant dans `backend-3d/src/`
- [x] Tests existants dans `backend-3d/tests/`
- [x] Docker config dans `.infrastructure/`
- [x] READMEs présents dans chaque app
- [x] `docker compose up` démarre backend sans erreurs
- [x] `pytest backend-3d/tests/` passe tous tests
- [x] Documentation de base créée dans `docs/`
- [x] README principal mis à jour
- [x] Makefile avec nouveaux chemins fonctionne
- [x] Pas de régression - tout fonctionne comme avant

---

## Risques & Mitigations

| Risque | Mitigation |
|--------|------------|
| Imports cassés | Mettre à jour `sys.path` ou `PYTHONPATH` |
| Tests échouent | Vérifier chemins fixtures et artifacts |
| Docker build fail | Vérifier `context` et `dockerfile` paths |
| Scripts cassés | Mettre à jour tous chemins relatifs |
| Artifacts perdus | Volume `artifacts/` reste à racine |

---

## Next Steps (Après Restructure)

Une fois cette tâche terminée et validée :

1. **Task 180** - @devops : Setup MongoDB
2. **Task 170** - @backend : Create FastAPI backend
3. **Task 160** - @frontend : Initialize Vite + Nuxt 3

---

## Workflow Archon

```bash
# 1. Récupérer tâche
find_tasks(filter_by: "assignee", filter_value: "devops")

# 2. Marquer en cours
manage_task("update", { 
  task_id: "16e0b7e3-a99b-4fa4-aa8f-b8d78096e5a5",
  status: "doing",
  metadata: { started_at: "2025-10-18T..." }
})

# 3. Exécuter restructuration (suivre ce prompt)

# 4. Documenter
manage_document("create", {
  title: "[Decision] Multi-app architecture",
  document_type: "design",
  content: { rationale, benefits, trade_offs }
})

# 5. Terminer
manage_task("update", { 
  status: "review",
  metadata: {
    completed_at: "...",
    output_files: [...],
    validation_passed: true,
    lessons_learned: [...]
  }
})
```

---

**Bonne chance @devops ! Cette restructuration est la fondation de toute l'architecture Vordr.** 🚀
