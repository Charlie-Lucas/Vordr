# Vordr - GitHub Copilot Instructions

**Vordr : Plateforme de génération paramétrique de modèles 3D et simulation robotique.**

---

## Système Multi-Agents

Ce projet utilise **Archon MCP** pour gestion de projets, tâches et knowledge base, coordonné avec **13 chatmodes spécialisés**.

📄 **Instructions principales** : `.github/instructions/archon-multi-agent-system.instructions.md`

---

## Quick Start

### Pour Tous Les Chatmodes

1. **Récupérer tâche** : `find_tasks(filter_by: "assignee", filter_value: "mon-chatmode")`
2. **Marquer en cours** : `manage_task("update", { status: "doing" })`
3. **Enrichir** si vague
4. **Créer tâches autonomes** si découvertes (SANS attendre permission)
5. **Rechercher** : `rag_search_knowledge_base({ query: "2-3 keywords" })`
6. **Implémenter** + tests + docs
7. **Valider** : tests, linter, critères acceptation
8. **Terminer** : `manage_task("update", { status: "review", metadata })`

### Cycle Complet

```
todo → doing → review → done
```

**Règle** : UN SEUL task "doing" par chatmode.

---

## Chatmodes Disponibles

| Chatmode | Usage |
|----------|-------|
| `@project-manager` | Orchestration, décomposition requêtes complexes |
| `@meta` | Configuration VS Code, workspace |
| `@copilot` | Chatmodes, instructions, prompts |
| `@frontend` | Vite, Nuxt, Vue, TypeScript UI |
| `@backend` | FastAPI, MongoDB, Python API |
| `@devops` | Docker, CI/CD, infrastructure |
| `@3d-modeling` | CadQuery, CAD, URDF modèles 3D |
| `@robotics` | PyBullet, simulation, kinematics |
| `@testing-simulation` | Tests, validation, benchmarks |
| `@documentation` | Technical writing, guides |
| `@git` | Git operations, commits |
| `@debug` | Root cause analysis, debugging |
| `@code-janitor` | Tech debt cleanup, refactoring |

---

## Architecture Vordr

### Stack Technique

**Frontend** :
- Nuxt 3 (Vue 3 + TypeScript)
- TailwindCSS pour styling
- Vite pour build

**Backend** :
- FastAPI (Python)
- MongoDB pour storage
- PyBullet pour simulation

**3D Modeling** :
- CadQuery pour génération paramétrique
- Export : STEP, URDF, STL

**Infrastructure** :
- Docker + Docker Compose
- CI/CD : GitHub Actions

### Structure Projet

```
Vordr/
├── src/
│   ├── modeling/        # CadQuery models paramétriques
│   ├── simulation/      # PyBullet simulations
│   ├── export/          # Export formats (STEP, URDF, STL)
│   └── validation/      # Validation modèles
├── artifacts/           # Modèles générés
├── tests/               # Tests unitaires et intégration
└── scripts/             # Scripts utilitaires
```

---

## Règles Importantes

### Comportement Autonome

- ✅ Enrichir demandes vagues AVANT de commencer
- ✅ Créer tâches de suivi IMMÉDIATEMENT (sans attendre)
- ✅ Documenter décisions PENDANT implémentation
- ✅ Signaler blockers DÈS que détectés
- ✅ Queries RAG courtes (2-5 keywords)

### Qualité

- ✅ Tests avant commit (>80% coverage)
- ✅ Linter sans erreurs
- ✅ Documentation à jour
- ✅ Valider critères acceptation

### Coordination

- ✅ Déléguer aux bons chatmodes
- ✅ Utiliser metadata pour communication
- ✅ Un seul task "doing" à la fois
- ✅ Ne jamais sauter d'étapes statuts

---

## Standards Projet

### Python
- Python 3.12+
- Type hints obligatoires
- Docstrings (Google style)
- Black formatter
- Ruff linter

### TypeScript
- Strict mode
- ESLint + Prettier
- Composables pattern (Nuxt)

### Git
- Commits conventionnels (`feat:`, `fix:`, `docs:`, etc.)
- Branches : `feature/`, `bugfix/`, `refactor/`

### Tests
- Unit tests : pytest (Python), Vitest (TypeScript)
- Coverage >80%
- Integration tests pour API

---

## Ressources

**Documentation** :
- Instructions complètes : `.github/instructions/archon-multi-agent-system.instructions.md`
- Index patterns : `.github/instructions/pattern-index.md`
- Patterns détaillés : `.github/instructions/patterns/`

**Prompts** :
- Templates : `.github/prompts/`
- Exemple : `.github/prompts/login-feature-example.prompt.md`

**Archon MCP** :
- Tools disponibles : `find_tasks`, `manage_task`, `find_documents`, `rag_search_*`
- Status flow : `todo → doing → review → done`

---

**Commencer** → Lire `.github/instructions/archon-multi-agent-system.instructions.md`  
**Questions** → Consulter `.github/instructions/pattern-index.md` pour navigation
