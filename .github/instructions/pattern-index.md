# Pattern Index

**Navigation rapide vers les patterns du système multi-agents.**

---

## Fichier Principal

📄 **[archon-multi-agent-system.instructions.md](archon-multi-agent-system.instructions.md)**  
→ Tous les patterns essentiels en un seul fichier (lu automatiquement par Copilot)

---

## Patterns Détaillés (Référence)

Pour documentation complète et exemples détaillés :

### 01 - Archon MCP Integration
📄 [patterns/01-archon-mcp-integration.md](patterns/01-archon-mcp-integration.md)

**Sujet** : Interaction avec serveur Archon MCP  
**Contenu** : Projects, Tasks, Documents, Versions, Knowledge Base (RAG)  
**Quand consulter** : Besoin détails API MCP ou exemples d'utilisation

---

### 02 - Multi-Agent Coordination
📄 [patterns/02-multi-agent-coordination.md](patterns/02-multi-agent-coordination.md)

**Sujet** : Collaboration et délégation entre chatmodes  
**Contenu** : Spécialisation, délégation, communication, patterns coordination  
**Quand consulter** : Besoin créer tâches pour autres chatmodes ou gérer dépendances

---

### 03 - Autonomous Behavior
📄 [patterns/03-autonomous-behavior.md](patterns/03-autonomous-behavior.md)

**Sujet** : Comportement proactif autonome  
**Contenu** : Enrichissement, prompt files, création tâches automatique, documentation proactive  
**Quand consulter** : Demande vague ou besoin créer tâches de suivi

---

### 04 - Copilot Workspace Integration
📄 [patterns/04-copilot-workspace.md](patterns/04-copilot-workspace.md)

**Sujet** : Outils VS Code et capacités Copilot  
**Contenu** : Problems API, Changes API, Terminal, Test Failure, Usages  
**Quand consulter** : Besoin validation pre-commit ou debugging

---

### 05 - Workflow Execution
📄 [patterns/05-workflow-execution.md](patterns/05-workflow-execution.md)

**Sujet** : Cycle d'exécution standard (9 étapes)  
**Contenu** : Récupérer, marquer, enrichir, créer, rechercher, implémenter, documenter, valider, terminer  
**Quand consulter** : Démarrer nouvelle tâche ou vérifier checklist complétion

---

### 06 - Knowledge Management
📄 [patterns/06-knowledge-management.md](patterns/06-knowledge-management.md)

**Sujet** : Capture et réutilisation de connaissance  
**Contenu** : Décisions, patterns, lessons learned, gotchas, RAG workflow  
**Quand consulter** : Besoin documenter décision ou rechercher connaissance existante

---

## Quick Reference

| Besoin | Pattern | Action Rapide |
|--------|---------|---------------|
| Récupérer tâche | 01, 05 | `find_tasks(filter_by: "assignee")` |
| Créer tâche pour autre | 02 | `manage_task("create", { assignee })` |
| Demande vague | 03 | Enrichir + prompt file si ≥3 tâches |
| Dépendance découverte | 03 | Créer tâche IMMÉDIATEMENT |
| Rechercher doc | 01, 06 | `rag_search_knowledge_base({ query: "2-3 mots" })` |
| Valider avant commit | 04 | `problems.list()` + `runCommands("lint/test")` |
| Documenter décision | 06 | `manage_document("create", { document_type: "design" })` |
| Marquer terminé | 05 | `manage_task("update", { status: "review" })` |

---

## Architecture Complète

```
.github/instructions/
├── archon-multi-agent-system.instructions.md  (PRINCIPAL - lu par Copilot)
├── pattern-index.md                            (CE FICHIER - navigation)
├── archon-workflow.instructions.md             (legacy - référence)
├── archon-original.instructions.md             (legacy - référence)
└── patterns/                                    (détails - référence)
    ├── 01-archon-mcp-integration.md
    ├── 02-multi-agent-coordination.md
    ├── 03-autonomous-behavior.md
    ├── 04-copilot-workspace.md
    ├── 05-workflow-execution.md
    └── 06-knowledge-management.md
```

**Workflow** :
1. Copilot lit automatiquement `archon-multi-agent-system.instructions.md`
2. Ce fichier contient tous les patterns essentiels
3. Patterns détaillés dans `/patterns/` pour référence quand besoin plus de détails
4. Cet index pour navigation rapide

---

**Commencer** → Lire `archon-multi-agent-system.instructions.md`  
**Approfondir** → Consulter patterns spécifiques dans `/patterns/`
