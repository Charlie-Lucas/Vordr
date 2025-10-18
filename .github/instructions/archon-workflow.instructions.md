# Archon Multi-Agent Workflow Instructions

**Instructions concises pour coordination multi-agents avec Archon MCP.**

---

## 🚨 Règle Primaire

**TOUJOURS** utiliser Archon MCP comme système de gestion de tâches principal. Ne pas utiliser d'autres systèmes de TODO.

---

## Architecture

```
Archon MCP (Supabase)
├── Projects - Organisation projets
├── Tasks - Tâches assignées aux chatmodes
├── Documents - Spécifications, designs
├── Knowledge Base (RAG) - Recherche documentation
└── Versions - Historique et rollback

Chatmodes Spécialisés
├── project-manager - Orchestration
├── meta - Configuration système
├── frontend - Vite, Nuxt, Vue
├── backend - FastAPI, MongoDB
├── devops - Docker, CI/CD
├── 3d-modeling - CAD
├── robotics - PyBullet
├── testing-simulation - Tests
└── documentation - Docs
```

---

## Cycle de Travail

### 1. Récupérer Tâche

```typescript
find_tasks(filter_by: "assignee", filter_value: "mon-chatmode")
```

### 2. Marquer En Cours

```typescript
manage_task("update", task_id: "...", status: "doing")
```

### 3. Enrichir la Demande (Autonomie)

Avant de commencer, analyser :
- Demande complète ? Besoins implicites ?
- Dépendances ? Critères d'acceptation ?
- **Si 3+ sous-tâches** → Créer prompt file `.github/prompts/[feature].prompt.md`

### 4. Créer Tâches Autonomes (Proactivité)

**Sans attendre permission**, créer tâches pour :
- Dépendances manquantes
- Tests nécessaires
- Documentation requise
- Intégrations découvertes

```typescript
manage_task("create", {
  title: "[SELF] Optimiser DB queries",
  assignee: "mon-chatmode",
  task_order: 80,
  metadata: { parent_task: "current-id" }
})

// Ou déléguer
manage_task("create", {
  title: "Create API endpoint",
  assignee: "backend",
  task_order: 150,
  metadata: { 
    created_by: "mon-chatmode",
    blocks_task: "current-id"
  }
})
```

### 5. Rechercher Documentation

```typescript
// Lister sources
rag_get_available_sources()

// Rechercher (2-5 mots-clés max)
rag_search_knowledge_base(query: "JWT auth", source_id: "src_xxx", match_count: 5)
```

### 6. Implémenter

Faire le travail.

### 7. Documenter

```typescript
manage_document("create", {
  project_id: "...",
  title: "[Feature] Design",
  document_type: "design",
  content: { decisions: [...] }
})
```

### 8. Terminer

```typescript
manage_task("update", {
  task_id: "...",
  status: "review",
  metadata: {
    output_files: ["src/api.py"],
    spawned_tasks: ["task-1", "task-2"]
  }
})
```

---

## Statuts Tâches

```
todo → doing → review → done
```

---

## Priorités (task_order)

| Range | Priorité | Quand |
|-------|----------|-------|
| 200+ | Urgente | Immédiat |
| 100-199 | Haute | Bientôt |
| 50-99 | Normale | Regular |
| 1-49 | Basse | Plus tard |

---

## Comportement Autonome

### ✅ FAIRE
- Enrichir demandes vagues
- Créer prompt files (3+ tâches)
- Créer tâches de suivi
- Déléguer appropriément
- Documenter décisions

### ❌ NE PAS FAIRE
- Attendre permission
- Laisser gaps documentation
- Marquer done si dépendances manquent

---

## Template Prompt File

```markdown
# [Feature] Implementation

## Context
[Demande utilisateur]

## Requirements
### Fonctionnel
- Req 1 + acceptance criteria

### Technique
- Architecture
- Technologies

### Qualité
- Tests
- Docs

## Décomposition
### Phase 1
Sans dépendances

### Phase 2
Dépend Phase 1

## Critères Acceptation
- [ ] Critère 1
```

---

## Outils MCP

### Projects
```typescript
find_projects(query: "auth")
manage_project("create", { title: "...", description: "..." })
```

### Tasks
```typescript
find_tasks(filter_by: "status", filter_value: "todo")
find_tasks(filter_by: "assignee", filter_value: "frontend")

manage_task("create", {
  project_id: "...",
  title: "...",
  assignee: "chatmode-name",
  task_order: 100,
  metadata: { ... }
})
```

### Documents
```typescript
find_documents(project_id: "...", document_type: "spec")
manage_document("create", { project_id: "...", title: "...", content: {...} })
```

### Knowledge Base
```typescript
rag_get_available_sources()
rag_search_knowledge_base(query: "...", source_id: "...", match_count: 5)
rag_search_code_examples(query: "...", match_count: 3)
rag_read_full_page(page_id: "...")
```

---

## Checklist Avant Complétion

- [ ] Demande enrichie
- [ ] Prompt file si complexe
- [ ] Tâches suivi créées
- [ ] Documents à jour
- [ ] Dépendances créées
- [ ] Metadata à jour

---

## Exemple Concret

```typescript
// Tâche: "Créer login form"
// Découverte: API manquante

// 1. Créer tâche bloquante
manage_task("create", {
  title: "Implement POST /api/auth/login",
  assignee: "backend",
  task_order: 150,
  metadata: {
    created_by: "frontend",
    blocks_task: "login-form-id"
  }
})

// 2. Continuer avec mock pour l'instant
// 3. Mettre à jour metadata
manage_task("update", {
  task_id: "login-form-id",
  metadata: {
    blocked_by: "api-login-task-id",
    using_mock: true
  }
})
```

---

**Rester concis, autonome, proactif.**
