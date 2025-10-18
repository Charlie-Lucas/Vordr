# Pattern 1: Archon MCP Integration

**Documentation détaillée pour développeurs et maintenance du pattern.**

---

## Vue d'Ensemble

Ce pattern définit comment interagir avec le serveur Archon MCP (Model Context Protocol) qui fournit la gestion centralisée des projets, tâches, documents et knowledge base.

## Composants Archon MCP

### 1. Projects
Organisation de haut niveau pour regrouper le travail.

**Opérations** :
```typescript
// Lister tous les projets
find_projects()

// Rechercher projets
find_projects(query: "authentication")

// Obtenir projet spécifique
find_projects(project_id: "proj-uuid")

// Créer projet
manage_project("create", {
  title: "User Authentication System",
  description: "Implement JWT-based auth",
  github_repo: "https://github.com/org/repo"
})

// Mettre à jour
manage_project("update", {
  project_id: "proj-uuid",
  description: "Updated scope..."
})

// Supprimer
manage_project("delete", { project_id: "proj-uuid" })
```

### 2. Tasks
Unités de travail assignées aux chatmodes.

**Structure Task** :
```typescript
{
  id: string,
  project_id: string,
  title: string,
  description: string,
  status: "todo" | "doing" | "review" | "done",
  assignee: string,  // Nom du chatmode
  task_order: number,  // 0-200+ (plus haut = plus prioritaire)
  feature: string,  // Grouping label
  metadata: {
    // Champs personnalisés
    created_by: string,
    blocks_task: string,
    parent_task: string,
    // ...
  }
}
```

**Opérations** :
```typescript
// Trouver mes tâches
find_tasks(filter_by: "assignee", filter_value: "frontend")

// Filtrer par statut
find_tasks(filter_by: "status", filter_value: "todo")

// Filtrer par projet
find_tasks(filter_by: "project", filter_value: "proj-uuid")

// Rechercher
find_tasks(query: "authentication")

// Créer tâche
manage_task("create", {
  project_id: "proj-uuid",
  title: "Implement login form",
  description: "Create Vue component with validation",
  assignee: "frontend",
  task_order: 150,
  feature: "auth",
  metadata: {
    estimated_time: "2h",
    dependencies: ["api-login-endpoint"]
  }
})

// Mettre à jour
manage_task("update", {
  task_id: "task-uuid",
  status: "doing"
})

// Supprimer
manage_task("delete", { task_id: "task-uuid" })
```

### 3. Documents
Stockage structuré de spécifications, designs, notes.

**Types de documents** :
- `spec` - Spécifications techniques
- `design` - Documents de design/architecture
- `note` - Notes diverses
- `prp` - Project Requirements Planning
- `api` - Documentation API
- `guide` - Guides utilisateur

**Opérations** :
```typescript
// Lister documents d'un projet
find_documents(project_id: "proj-uuid")

// Rechercher
find_documents(project_id: "proj-uuid", query: "authentication")

// Filtrer par type
find_documents(project_id: "proj-uuid", document_type: "spec")

// Créer document
manage_document("create", {
  project_id: "proj-uuid",
  title: "Authentication Design",
  document_type: "design",
  content: {
    overview: "JWT-based authentication",
    decisions: [
      {
        decision: "Use httpOnly cookies",
        rationale: "Better security than localStorage",
        alternatives: ["localStorage", "sessionStorage"],
        trade_offs: "Slightly more complex to implement"
      }
    ],
    architecture: "...",
    implementation_notes: "..."
  },
  tags: ["backend", "security"],
  author: "backend"
})

// Mettre à jour
manage_document("update", {
  project_id: "proj-uuid",
  document_id: "doc-uuid",
  content: { updated_field: "value" }
})
```

### 4. Versions
Historique et rollback des documents.

**Opérations** :
```typescript
// Lister versions
find_versions(project_id: "proj-uuid")

// Versions d'un champ spécifique
find_versions(project_id: "proj-uuid", field_name: "docs")

// Obtenir version spécifique
find_versions(
  project_id: "proj-uuid",
  field_name: "docs",
  version_number: 3
)

// Créer snapshot
manage_version("create", {
  project_id: "proj-uuid",
  field_name: "docs",
  content: { current_state: "..." },
  change_summary: "Updated API endpoints",
  created_by: "backend"
})

// Restaurer version précédente
manage_version("restore", {
  project_id: "proj-uuid",
  field_name: "docs",
  version_number: 2
})
```

### 5. Knowledge Base (RAG)
Recherche sémantique dans la documentation.

**Workflow RAG** :
```typescript
// 1. Lister sources disponibles
const sources = rag_get_available_sources()
// Retourne: [{ id: "src_xxx", title: "FastAPI Docs", url: "..." }]

// 2. Rechercher (2-5 mots-clés max!)
rag_search_knowledge_base({
  query: "JWT authentication",  // Concis, pas de phrases longues
  source_id: "src_xxx",  // Optionnel: filtrer par source
  match_count: 5,
  return_mode: "pages"  // Ou "chunks"
})

// 3. Rechercher exemples de code
rag_search_code_examples({
  query: "React hooks",
  source_id: "src_xxx",
  match_count: 3
})

// 4. Lire page complète
rag_read_full_page({
  page_id: "page-uuid"  // Ou url: "https://..."
})

// 5. Lister pages d'une source
rag_list_pages_for_source({
  source_id: "src_xxx",
  section: "# Core Concepts"  // Optionnel
})
```

**Best Practices RAG** :
- ✅ Queries courtes (2-5 mots-clés)
- ✅ Filtrer par source_id si documentation spécifique
- ✅ Utiliser `pages` mode pour meilleur contexte
- ✅ Lire page complète si besoin plus de détails
- ❌ Éviter longues phrases dans query
- ❌ Ne pas faire trop de requêtes en parallèle

## Flow d'Intégration Standard

### Au Démarrage d'une Tâche

```typescript
// 1. Récupérer la tâche
const myTasks = find_tasks(
  filter_by: "assignee",
  filter_value: "mon-chatmode"
)

// 2. Prendre la plus haute priorité (task_order)
const task = myTasks.sort((a, b) => b.task_order - a.task_order)[0]

// 3. Marquer comme en cours
manage_task("update", {
  task_id: task.id,
  status: "doing",
  metadata: {
    ...task.metadata,
    started_at: new Date().toISOString()
  }
})

// 4. Rechercher documentation pertinente
const knowledge = rag_search_knowledge_base({
  query: "keywords from task",
  match_count: 5
})
```

### Pendant l'Exécution

```typescript
// Créer tâches de suivi si découvertes
manage_task("create", {
  project_id: task.project_id,
  title: "Fix discovered issue",
  assignee: "appropriate-chatmode",
  task_order: 140,
  metadata: {
    parent_task: task.id,
    created_by: "mon-chatmode"
  }
})

// Documenter décisions importantes
manage_document("create", {
  project_id: task.project_id,
  title: `[${task.feature}] Implementation Notes`,
  document_type: "design",
  content: {
    context: "...",
    decisions: [...]
  },
  author: "mon-chatmode"
})
```

### À la Complétion

```typescript
// Marquer terminé
manage_task("update", {
  task_id: task.id,
  status: "review",  // Ou "done" si auto-validé
  metadata: {
    ...task.metadata,
    completed_at: new Date().toISOString(),
    output_files: ["src/api/routes.py", "tests/test_api.py"],
    spawned_tasks: ["task-id-1", "task-id-2"],
    validation_notes: "All tests passing"
  }
})
```

## Patterns Anti-patterns

### ✅ À FAIRE

- Toujours récupérer tâche avant de commencer
- Mettre à jour statut régulièrement
- Créer tâches de suivi découvertes
- Documenter décisions dans Documents
- Utiliser metadata pour traçabilité
- Queries RAG courtes et précises

### ❌ À ÉVITER

- Coder sans tâche assignée
- Oublier de mettre à jour statut
- Laisser tâches en "doing" indéfiniment
- Ne pas créer tâches de suivi
- Ignorer knowledge base disponible
- Queries RAG trop longues

## Dépannage

### Tâches Bloquées

```typescript
// Signaler blocker dans metadata
manage_task("update", {
  task_id: "task-uuid",
  metadata: {
    blocked_by: "missing-api-endpoint",
    blocker_description: "Need POST /api/auth before continuing"
  }
})

// Créer tâche pour débloquer
manage_task("create", {
  title: "Implement blocking API endpoint",
  assignee: "backend",
  task_order: 180,  // Haute priorité
  metadata: {
    unblocks_task: "task-uuid"
  }
})
```

### Erreurs MCP

```typescript
// Si erreur de connexion Archon
try {
  find_tasks(...)
} catch (error) {
  // Vérifier que Archon MCP est démarré
  // Vérifier mcp.json configuration
  // Vérifier SUPABASE_URL et SUPABASE_SERVICE_KEY
}
```

---

**Ce pattern est la fondation du système multi-agents. Tous les autres patterns s'appuient sur celui-ci.**
