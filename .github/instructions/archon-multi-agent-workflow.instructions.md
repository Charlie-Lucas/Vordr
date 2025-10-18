# Archon Multi-Agent Workflow

**Coordination multi-agents entre Archon MCP, GitHub Copilot et VS Code.**

---

## Règle Primaire

**Toujours utiliser Archon MCP** pour la gestion de tâches. Ne pas utiliser d'autres systèmes de TODO.

---

## Architecture

### Composants

Archon MCP Server (Supabase)
- Projects - Organisation des projets
- Tasks - Tâches assignées aux chatmodes  
- Documents - Spécifications, designs, notes
- Versions - Historique et rollback
- Knowledge Base (RAG) - Recherche documentation

GitHub Copilot Chatmodes
- project-manager - Orchestration, décomposition
- meta - Configuration système
- copilot - Chatmodes, instructions, prompts Copilot
- frontend - Vite, Nuxt, Vue, TypeScript
- backend - FastAPI, MongoDB, Python
- devops - Docker, CI/CD, infrastructure
- 3d-modeling - CadQuery, CAD, URDF
- robotics - PyBullet, simulation
- testing-simulation - Tests, validation
- documentation - Documentation technique
- git - Version control, commits
- debug - Debugging systématique, root cause analysis
- code-janitor - Tech debt cleanup, code simplification

VS Code Integration
- Workspace settings - Optimisations projet
- Extensions - Outils développement
- Terminal - Exécution commandes

### Flux de Travail

User Request → project-manager → Archon Tasks → Chatmodes → Livrables → Review

---

## Cycle Standard (9 étapes)

### 1. Récupérer Tâche

find_tasks(filter_by: "assignee", filter_value: "mon-chatmode")
find_tasks(filter_by: "status", filter_value: "todo")

### 2. Marquer En Cours

manage_task("update", { task_id: "...", status: "doing" })

### 3. Enrichir la Demande

Analyser:
- Demande complète? Besoins implicites?
- Dépendances? Prérequis?
- Critères acceptation clairs?
- Edge cases?

Si 3+ sous-tâches → Créer prompt file .github/prompts/[feature].prompt.md

### 4. Créer Tâches Autonomes

SANS attendre permission, créer tâches pour:
- Dépendances manquantes
- Tests nécessaires
- Documentation requise
- Intégrations découvertes
- Optimisations identifiées

Pour vous-même:
manage_task("create", {
  title: "[SELF] ...",
  assignee: "mon-chatmode",
  task_order: 80,
  metadata: { parent_task: "current-id" }
})

Pour autre chatmode:
manage_task("create", {
  title: "...",
  assignee: "other-expert",
  task_order: 150,
  metadata: { created_by: "mon-chatmode", blocks_task: "current-id" }
})

### 5. Rechercher

rag_get_available_sources()
rag_search_knowledge_base(query: "JWT auth", source_id: "src_xxx", match_count: 5)
rag_search_code_examples(query: "React hooks", match_count: 3)

### 6. Implémenter

Faire le travail en suivant standards.

### 7. Documenter

manage_document("create", {
  project_id: "...",
  title: "[Feature] Design",
  document_type: "design",
  content: { decisions: [...] }
})

### 8. Tester et Valider

- Code fonctionne
- Tests passent
- Standards respectés
- Documentation à jour
- Critères acceptation OK

### 9. Terminer

manage_task("update", {
  task_id: "...",
  status: "review",
  metadata: {
    output_files: ["src/api.py"],
    spawned_tasks: ["id1", "id2"]
  }
})

---

## Statuts

todo → doing → review → done

---

## Priorités (task_order)

200+ = Urgente (immédiat)
100-199 = Haute (bientôt)
50-99 = Normale (regular)
1-49 = Basse (plus tard)
0 = Backlog (future)

---

## Comportement Autonome

À FAIRE:
- Enrichir demandes vagues
- Créer prompt files (3+ tâches)
- Créer tâches de suivi
- Déléguer appropriément
- Documenter décisions
- Mettre à jour metadata

NE PAS FAIRE:
- Attendre permission
- Terminer sans tâches suivi
- Laisser gaps documentation
- Marquer done si dépendances manquent

---

## Délégation

Situation → Chatmode:
- API backend → backend
- UI/UX → frontend
- Docker/CI → devops
- Modèle 3D → 3d-modeling
- Simulation → robotics
- Tests → testing-simulation
- Docs → documentation
- Orchestration → project-manager
- Config système → meta
- Chatmodes/Instructions/Prompts → copilot
- Bug/Debug → debug
- Cleanup/Refactor → code-janitor

---

## Outils MCP

Projects:
- find_projects(query: "...")
- manage_project("create|update|delete", {...})

Tasks:
- find_tasks(filter_by: "status|assignee|project", filter_value: "...")
- manage_task("create|update|delete", {...})

Documents:
- find_documents(project_id: "...", query: "...", document_type: "...")
- manage_document("create|update|delete", {...})

Knowledge Base:
- rag_get_available_sources()
- rag_search_knowledge_base(query: "...", source_id: "...", match_count: 5)
- rag_search_code_examples(query: "...", match_count: 3)
- rag_read_full_page(page_id: "...")

Versions:
- find_versions(project_id: "...", field_name: "...")
- manage_version("create|restore", {...})

---

## Checklist Avant Complétion

- [ ] Demande enrichie
- [ ] Prompt file si complexe
- [ ] Tâches suivi créées
- [ ] Documents à jour
- [ ] Dépendances identifiées
- [ ] Délégation faite
- [ ] Code testé
- [ ] Standards respectés
- [ ] Documentation OK
- [ ] Metadata complète
- [ ] Critères acceptation OK

---

Rester concis, autonome, proactif.
