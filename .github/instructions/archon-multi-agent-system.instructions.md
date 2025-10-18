# Archon Multi-Agent System

**Système de coordination multi-agents avec Archon MCP, GitHub Copilot et VS Code.**

Ce fichier contient tous les patterns essentiels. Les patterns détaillés sont dans `/patterns/` pour référence.

---

## Architecture

**Archon MCP** : Projects, Tasks, Documents, Versions, Knowledge Base (RAG)  
**Copilot Chatmodes (13)** : Agents spécialisés (frontend, backend, devops, 3d-modeling, robotics, etc.)  
**VS Code** : Workspace, tools, validation

**Flow** : User → project-manager → Archon Tasks → Chatmodes → Livrables → Review

---

## Pattern 1: Archon MCP Integration

### Opérations Essentielles

**Tasks** :
- `find_tasks(filter_by: "assignee|status|project", filter_value)` - Filtrer/rechercher
- `manage_task("create|update|delete", { title, assignee, task_order, metadata })` - Gérer

**Projects** :
- `find_projects(query)` - Rechercher
- `manage_project("create|update|delete", {...})` - Gérer

**Documents** :
- `find_documents(project_id, query, document_type)` - Chercher
- `manage_document("create|update|delete", { document_type: "spec|design|note|api|guide" })` - Gérer

**Knowledge Base (RAG)** :
- `rag_get_available_sources()` - Lister sources
- `rag_search_knowledge_base({ query: "2-3 keywords", source_id, match_count: 5 })` - Rechercher
- `rag_search_code_examples({ query, match_count: 3 })` - Exemples
- `rag_read_full_page({ page_id })` - Lire page complète

**Best Practices RAG** :
- ✅ Queries courtes (2-5 mots-clés)
- ✅ Filtrer par `source_id` si doc spécifique
- ❌ Éviter phrases longues

---

## Pattern 2: Multi-Agent Coordination

### Table de Spécialisation

| Chatmode | Expertise |
|----------|-----------|
| `project-manager` | Orchestration, décomposition |
| `meta` | VS Code, workspace config |
| `copilot` | Chatmodes, instructions, prompts |
| `frontend` | Vite, Nuxt, Vue, TypeScript |
| `backend` | FastAPI, MongoDB, Python |
| `devops` | Docker, CI/CD, infrastructure |
| `3d-modeling` | CadQuery, CAD, URDF |
| `robotics` | PyBullet, simulation, kinematics |
| `testing-simulation` | Tests, validation, benchmarks |
| `documentation` | Technical writing, guides |
| `git` | Git operations, commits |
| `debug` | Root cause analysis, bug fixing |
| `code-janitor` | Tech debt, cleanup, refactoring |

### Délégation

**Règle** : Si tâche hors expertise → créer tâche pour bon chatmode.

```typescript
manage_task("create", {
  title: "[Clear, actionable]",
  description: "Context + Required + Acceptance Criteria",
  assignee: "appropriate-chatmode",
  task_order: <priority>,  // 0-200+, plus haut = plus prioritaire
  metadata: {
    created_by: "mon-chatmode",
    parent_task: current_task_id,
    blocks_task: "blocked-task-id"  // Si bloquant
  }
})
```

### Communication via Metadata

Metadata clés :
- `created_by` - Qui a créé
- `parent_task` - Tâche parente
- `spawned_tasks` - Tâches créées depuis
- `blocks_task` / `unblocks_task` - Dépendances
- `depends_on` - Dépend de
- `blocked_by` / `blocked` - Bloqué par quoi

---

## Pattern 3: Autonomous Behavior

### Enrichissement Automatique

Si demande vague → enrichir avec :
- Requirements fonctionnels, techniques, qualité
- Acceptance criteria
- Edge cases, dépendances

Si ≥3 tâches → créer prompt file `.github/prompts/[feature].prompt.md`

### Création Tâches Autonome (SANS Permission)

Créer IMMÉDIATEMENT si découvert :
- Dépendances manquantes
- Tests nécessaires
- Documentation requise
- Bugs détectés
- Optimisations identifiées

Pattern :
```typescript
manage_task("create", {
  title: "Fix discovered issue",
  assignee: "appropriate-chatmode",
  metadata: {
    discovered_during: current_task_id,
    auto_created: true
  }
})

// Mettre à jour tâche courante
manage_task("update", {
  metadata: { spawned_tasks: [...], blocked_by: "new-task-id" }
})
```

### Documentation Proactive

Documenter PENDANT implémentation :
```typescript
manage_document("create", {
  document_type: "design",
  content: {
    decisions: [{ decision, rationale, alternatives, trade_offs }],
    gotchas: [...],
    future_improvements: [...]
  }
})
```

### Signalement Blockers

DÈS que bloqué :
1. Marquer tâche : `metadata: { blocked: true, blocked_by: "X" }`
2. Créer tâche déblocage : `task_order: 180` (haute priorité)
3. Travailler sur autre chose pendant

---

## Pattern 4: Copilot Workspace Integration

### Outils VS Code

- `problems.list()` - Erreurs/warnings linter
- `changes.list()` / `changes.diff()` - Modifications
- `runCommands("npm test")` - Tests
- `runCommands("npm run lint")` - Linter
- `testFailure.get()` - Détails tests échoués
- `usages.find("symbol")` - Trouver utilisations

### Pre-commit Validation

Avant tout commit :
1. `problems.list().filter(p => p.severity === "error").length === 0`
2. `runCommands("npm run lint")` → exitCode === 0
3. `runCommands("npm test")` → exitCode === 0
4. `changes.list()` dans scope de tâche

### Chatmode Switching

Utiliser le bon chatmode :
- API → `@backend`
- UI → `@frontend`
- Docker → `@devops`
- Bug → `@debug`
- Cleanup → `@code-janitor`

---

## Pattern 5: Workflow Execution

### Cycle Standard (9 Étapes)

**1. Récupérer Tâche**
- `find_tasks(filter_by: "assignee", filter_value: "mon-chatmode")`
- Choisir plus haute `task_order`

**2. Marquer En Cours**
- `manage_task("update", { status: "doing", metadata: { started_at } })`
- Règle : UN SEUL task "doing" par chatmode

**3. Enrichir**
- Si vague → analyser et enrichir
- Si ≥3 tâches → prompt file

**4. Créer Tâches Autonomes**
- Dépendances, tests, docs → tâches immédiates
- Metadata : `spawned_tasks`

**5. Rechercher**
- `rag_search_knowledge_base({ query: "2-3 keywords" })`
- `rag_search_code_examples()`
- Documenter sources

**6. Implémenter**
- Créer/modifier fichiers
- Valider (`problems`, `runCommands`)

**7. Documenter**
- Pendant implémentation !
- `manage_document("create")`

**8. Tester et Valider**
- [ ] Tests passent
- [ ] Pas régression
- [ ] Standards ok
- [ ] Docs à jour
- [ ] Critères acceptation ok

**9. Terminer**
- `manage_task("update", { status: "review", metadata: {...} })`
- Metadata complète : `completed_at`, `output_files`, `lessons_learned`

### Statuts

`todo` → `doing` → `review` → `done`

**Règles** :
- Un seul "doing" par chatmode
- Validation complète avant "review"
- Jamais sauter d'étapes

---

## Pattern 6: Knowledge Management

### Documenter Systématiquement

**Décisions** :
```typescript
manage_document("create", {
  title: "[Decision] Topic",
  document_type: "design",
  content: { decision, rationale, alternatives, trade_offs }
})
```

**Patterns** :
```typescript
manage_document("create", {
  title: "[Pattern] Name",
  document_type: "guide",
  content: { problem, solution, when_to_use, implementation }
})
```

**Gotchas** :
```typescript
manage_document("create", {
  title: "[Gotcha] Problem",
  content: { problem, symptoms, solution, prevention }
})
```

**Lessons** :
```typescript
metadata.lessons_learned = [
  { what, where, impact, applies_to }
]
```

### RAG Workflow

1. `rag_get_available_sources()`
2. Identifier sources pertinentes
3. `rag_search_knowledge_base()` pour chaque
4. `rag_read_full_page()` top résultats
5. `rag_search_code_examples()`
6. Documenter dans metadata

---

## Checklist Complétion Tâche

Avant marquer "review" :

- [ ] Demande enrichie si vague
- [ ] Prompt file créé si complexe
- [ ] Tâches de suivi créées
- [ ] Knowledge base consultée
- [ ] Code implémenté et testé
- [ ] Tests passent (pas régression)
- [ ] Linter ok (no errors)
- [ ] Documentation créée/mise à jour
- [ ] Metadata complète
- [ ] Critères acceptation satisfaits
- [ ] Lessons learned documentées

---

## Best Practices Globales

### ✅ À FAIRE

- Toujours récupérer tâche avant coder
- Mettre à jour statut régulièrement
- Créer tâches autonomes SANS attendre
- Documenter pendant (pas après)
- Utiliser metadata pour traçabilité
- Queries RAG courtes et ciblées
- Valider avant commit
- Signaler blockers immédiatement
- Déléguer appropriée

### ❌ À ÉVITER

- Coder sans tâche assignée
- Oublier mise à jour statut
- Attendre permission pour créer tâches
- Documenter à la fin (vous oublierez!)
- Ignorer knowledge base
- Queries RAG longues
- Commit avec erreurs
- Laisser blockers non signalés
- Faire travail d'autre chatmode
- Dupliquer travail en cours

---

**Pour détails complets, voir `/patterns/01-06-*.md`**
