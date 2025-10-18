# Pattern 5: Workflow Execution

**Cycle d'exécution standard en 9 étapes pour toutes les tâches.**

---

## Cycle Standard (9 Étapes)

### 1. Récupérer Tâche

Trouver la prochaine tâche à exécuter :
- `find_tasks(filter_by: "assignee", filter_value: "mon-chatmode")` - Mes tâches
- `find_tasks(filter_by: "status", filter_value: "todo")` - Tâches disponibles
- Choisir la plus haute `task_order` (priorité)

### 2. Marquer En Cours

- `manage_task("update", { task_id, status: "doing" })`
- Ajouter metadata: `started_at`, `started_by`
- **Règle** : UN SEUL task en "doing" par chatmode

### 3. Enrichir la Demande

Si demande vague ou incomplète :
- Analyser : complet ? critères acceptation ? dépendances ?
- Enrichir : requirements fonctionnels, techniques, qualité
- Si 3+ tâches → créer prompt file `.github/prompts/[feature].prompt.md`
- Mettre à jour description avec enrichissement

### 4. Créer Tâches Autonomes (SANS attendre permission)

Identifier et créer AVANT implémentation :
- Dépendances manquantes → `manage_task("create", { assignee: "backend" })`
- Tests nécessaires → `manage_task("create", { assignee: "testing-simulation" })`
- Documentation → `manage_task("create", { assignee: "documentation" })`
- Mettre à jour metadata avec `spawned_tasks: [...]`

### 5. Rechercher (si besoin)

Consulter knowledge base :
- `rag_search_knowledge_base({ query: "2-3 keywords", match_count: 5 })`
- `rag_search_code_examples({ query: "keywords", match_count: 3 })`
- `rag_read_full_page({ page_id })` si besoin détails
- Documenter sources dans metadata

### 6. Implémenter

Faire le travail :
- Créer/modifier fichiers
- Valider après chaque modification (`problems.list()`)
- Exécuter tests (`runCommands("npm test")`)
- Vérifier linting (`runCommands("npm run lint")`)

### 7. Documenter

Pendant implémentation (pas après!) :
- Enregistrer décisions importantes avec rationale
- Créer document avec `manage_document("create", { document_type: "design" })`
- Inclure : décisions, implementation notes, gotchas, future improvements

### 8. Tester et Valider

Checklist avant completion :
- [ ] Code fonctionne (tests passent)
- [ ] Pas de régression (tests existants ok)
- [ ] Standards respectés (linter ok, no errors)
- [ ] Documentation à jour
- [ ] Critères acceptation satisfaits

### 9. Terminer

Marquer terminé avec metadata complète :
- `manage_task("update", { status: "review" })` (ou "done" si auto-validé)
- Metadata : `completed_at`, `output_files`, `spawned_tasks`, `lessons_learned`
- Output : fichiers modifiés, tests ajoutés, durée

## Statuts

`todo` → `doing` → `review` → `done`

**Règles** :
- Un seul task "doing" par chatmode
- Validation complète avant "review"
- Ne jamais sauter d'étapes
