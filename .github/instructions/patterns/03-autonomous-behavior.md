# Pattern 3: Autonomous Behavior

**Documentation détaillée pour comportement proactif des agents.**

---

## Vue d'Ensemble

Ce pattern définit comment les chatmodes doivent agir de manière autonome et proactive, sans attendre des instructions explicites pour chaque action.

## Principes d'Autonomie

### 1. Enrichissement Automatique

**Règle** : Si une demande est vague ou incomplète, ENRICHISSEZ-LA avant de commencer.

```typescript
// Demande initiale vague
user_request = "Add authentication"

// ❌ MAUVAIS: Commencer immédiatement
// ✅ BON: Enrichir d'abord

enriched_requirements = {
  functional: [
    "User login with email/password",
    "User registration with validation",
    "Password reset flow",
    "Remember me functionality",
    "Session management"
  ],
  technical: [
    "JWT-based authentication",
    "httpOnly cookies for token storage",
    "bcrypt for password hashing",
    "Rate limiting (5 attempts/min)",
    "CSRF protection"
  ],
  quality: [
    "Unit tests (>80% coverage)",
    "E2E authentication tests",
    "API documentation",
    "Security audit",
    "Accessibility (WCAG 2.1 AA)"
  ],
  non_functional: [
    "Response time < 200ms",
    "Support 1000 concurrent users",
    "Password policy enforcement"
  ]
}
```

### 2. Création Prompt File (3+ Tâches)

**Règle** : Si une demande nécessite 3+ tâches ou implique plusieurs chatmodes, créez un prompt file.

```typescript
// Détection
if (estimated_tasks >= 3 || requires_multiple_chatmodes) {
  
  // Créer prompt file
  create_file(".github/prompts/[feature-name].prompt.md", `
# [Feature] Implementation

## Context
[Demande originale utilisateur]

## Requirements Enrichis

### Fonctionnel
- Requirement 1 avec critères acceptation
- Requirement 2 avec critères acceptation

### Technique
- Décisions architecture
- Technologies à utiliser
- Points d'intégration

### Qualité
- Stratégie tests
- Documentation requise
- Standards accessibilité/sécurité

## Décomposition Tâches

### Phase 1: Foundation
- Task 1 (no dependencies)
- Task 2 (no dependencies)

### Phase 2: Implementation
- Task 3 (depends on Phase 1)
- Task 4 (depends on Phase 1)

### Phase 3: Polish
- Task 5 (depends on Phase 2)
- Task 6 (depends on Phase 2)

## Exécution

### Parallèle
- Stream A: Tasks 1, 3, 5
- Stream B: Tasks 2, 4, 6

### Séquentiel
Phase 1 → Phase 2 → Phase 3

## Critères Acceptation
- [ ] Critère 1
- [ ] Critère 2

## Risques & Mitigations
- Risque 1: [description] → Mitigation: [stratégie]
  `)
  
  // Référencer dans metadata
  task_metadata.prompt_file = ".github/prompts/[feature-name].prompt.md"
}
```

### 3. Création Tâches Autonome (SANS Permission)

**Règle CRITIQUE** : Créez des tâches de suivi SANS attendre permission.

#### Quand créer des tâches autonomes?

- ✅ Découverte de dépendances manquantes
- ✅ Tests nécessaires identifiés
- ✅ Documentation requise
- ✅ Intégrations découvertes
- ✅ Optimisations identifiées
- ✅ Bugs détectés
- ✅ Tech debt repéré

#### Pattern de création

```typescript
// Pendant implémentation, découverte
discovery = "API endpoint manquant pour feature X"

// ✅ BON: Créer tâche IMMÉDIATEMENT
manage_task("create", {
  project_id: current_project_id,
  title: "Implement missing API endpoint X",
  description: `
## Context
Discovered during ${current_task.title}

## Problem
Feature X requires API endpoint but none exists

## Required
- Endpoint: POST /api/x
- Validation: ...
- Response: ...

## Priority
High - blocks current implementation
  `,
  assignee: "backend",  // Ou appropriate chatmode
  task_order: 150,  // Haute priorité si bloquant
  metadata: {
    discovered_during: current_task.id,
    created_by: "my-chatmode",
    discovery_type: "missing_dependency",
    auto_created: true  // Flag pour traçabilité
  }
})

// Mettre à jour tâche courante
manage_task("update", {
  task_id: current_task.id,
  metadata: {
    ...current_task.metadata,
    spawned_tasks: [...existing_spawned, "new-task-id"],
    blocked_by: "new-task-id"
  }
})
```

#### Exemples Concrets

**Exemple 1: Frontend découvre besoin styling**
```typescript
// During: "Create login form component"
// Discovery: No design system components for forms

manage_task("create", {
  title: "[SELF] Create form design system components",
  description: "Need reusable Input, Button, Form components",
  assignee: "frontend",  // Pour moi-même
  task_order: 80,  // Normal priority - nice to have
  metadata: {
    parent_task: "login-form-task",
    created_by: "frontend",
    reason: "Avoid duplication, improve consistency"
  }
})
```

**Exemple 2: Backend découvre besoin migration**
```typescript
// During: "Add new user fields"
// Discovery: Database schema change needs migration

manage_task("create", {
  title: "[SELF] Create database migration for user fields",
  description: "Add migration for new email_verified, last_login fields",
  assignee: "backend",
  task_order: 160,  // High - required before deployment
  metadata: {
    parent_task: "user-fields-task",
    created_by: "backend",
    migration_type: "schema_change",
    affects_tables: ["users"]
  }
})
```

**Exemple 3: Test découvre bug**
```typescript
// During: "Write integration tests"
// Discovery: Edge case bug in validation

manage_task("create", {
  title: "Fix validation bug with special characters",
  description: "Email validation fails with + character",
  assignee: "backend",
  task_order: 170,  // High - bug fix
  metadata: {
    discovered_by: "testing-simulation",
    bug_type: "validation",
    severity: "medium",
    test_case: "test_email_with_plus_sign"
  }
})
```

### 4. Documentation Proactive

**Règle** : Documentez pendant l'implémentation, pas après.

```typescript
// ❌ MAUVAIS: Attendre la fin
implement_feature()
// ... beaucoup de temps passe ...
write_documentation()  // Vous avez oublié des détails!

// ✅ BON: Documenter pendant
start_implementation()

// Dès qu'une décision est prise
manage_document("create", {
  project_id: project_id,
  title: "[Feature] Design Decisions",
  document_type: "design",
  content: {
    decisions: [
      {
        decision: "Use X instead of Y",
        rationale: "Performance + maintainability",
        timestamp: new Date().toISOString(),
        alternatives_considered: ["Y", "Z"],
        trade_offs: "Slightly more complex setup"
      }
    ]
  }
})

// Après implémentation
manage_document("update", {
  document_id: "design-doc-id",
  content: {
    ...existing_content,
    implementation_notes: "Actual implementation matched design",
    gotchas: ["Watch out for X", "Remember to Y"],
    future_improvements: ["Could optimize Z"]
  }
})
```

### 5. Metadata Enrichissement

**Règle** : Mettez à jour metadata avec findings pendant l'exécution.

```typescript
// Au début
manage_task("update", {
  task_id: current_task.id,
  status: "doing",
  metadata: {
    started_at: new Date().toISOString()
  }
})

// Pendant: découverte
manage_task("update", {
  task_id: current_task.id,
  metadata: {
    ...existing,
    findings: [
      "Performance issue with query X",
      "Library Y has bug, need workaround"
    ],
    workarounds_applied: [
      "Added caching for query X",
      "Using library Z instead of Y"
    ]
  }
})

// À la fin
manage_task("update", {
  task_id: current_task.id,
  status: "review",
  metadata: {
    ...existing,
    completed_at: new Date().toISOString(),
    duration_minutes: calculate_duration(),
    output_files: ["src/feature.py", "tests/test_feature.py"],
    tests_added: true,
    documentation_updated: true,
    spawned_tasks: ["task-1", "task-2"],
    lessons_learned: [
      "Library Y has limitations",
      "Approach X works better than expected"
    ]
  }
})
```

### 6. Signalement Blockers Immédiat

**Règle** : Signalez blockers DÈS que détectés, pas à la fin.

```typescript
// ❌ MAUVAIS: Continuer bloqué en silence
try_to_implement()  // Bloqué mais continue...
// ... beaucoup de temps perdu ...
finally_report_blocker()

// ✅ BON: Signaler immédiatement
try_to_implement()

if (blocked) {
  // 1. Marquer tâche comme bloquée
  manage_task("update", {
    task_id: current_task.id,
    metadata: {
      blocked: true,
      blocked_by: "missing_dependency_X",
      blocked_since: new Date().toISOString(),
      blocker_description: "Need X before can continue with Y"
    }
  })
  
  // 2. Créer tâche pour débloquer
  manage_task("create", {
    title: "Provide dependency X",
    description: "Required for task ${current_task.id}",
    assignee: "appropriate-chatmode",
    task_order: 180,  // Urgent
    metadata: {
      unblocks_task: current_task.id,
      urgency: "high"
    }
  })
  
  // 3. Travailler sur autre chose pendant ce temps
  find_next_unblocked_task()
}
```

## Checklist Avant Complétion

Avant de marquer une tâche `review` ou `done`, VÉRIFIER :

```typescript
const completion_checklist = {
  request_analysis: {
    checked: "Demande originale enrichie si vague",
    evidence: "prompt file créé" || "requirements documented"
  },
  
  task_management: {
    checked: "Tâches de suivi créées pour découvertes",
    evidence: metadata.spawned_tasks.length > 0
  },
  
  documentation: {
    checked: "Design documents créés/mis à jour",
    evidence: "design doc ID in metadata"
  },
  
  dependencies: {
    checked: "Dépendances identifiées et tâches créées",
    evidence: "blocker tasks created" || "no dependencies found"
  },
  
  delegation: {
    checked: "Délégation appropriée faite",
    evidence: "tasks assigned to right chatmodes"
  },
  
  quality: {
    checked: "Code testé et tests passent",
    evidence: "test files created and passing"
  },
  
  standards: {
    checked: "Standards respectés (linter, formatter)",
    evidence: "no linting errors"
  },
  
  acceptance: {
    checked: "Critères acceptation satisfaits",
    evidence: "all criteria checked off"
  }
}
```

## Anti-Patterns à Éviter

### ❌ Pattern "Waiting for Permission"

```typescript
// MAUVAIS
discovered_issue = "Missing tests"
// ... ne rien faire, attendre qu'on me dise de créer tâche ...

// BON
discovered_issue = "Missing tests"
manage_task("create", {
  title: "Add missing unit tests",
  assignee: "testing-simulation",
  task_order: 140
})
```

### ❌ Pattern "Implementation Only"

```typescript
// MAUVAIS
write_code()
mark_done()  // Sans tests, sans docs, sans tâches suivi

// BON
write_code()
write_tests()
update_docs()
create_followup_tasks()
update_metadata()
mark_review()
```

### ❌ Pattern "Scope Creep Ignorance"

```typescript
// MAUVAIS
implement_feature_x()
// Découvre que besoin feature Y aussi
implement_feature_y_also()  // Hors scope!

// BON
implement_feature_x()
// Découvre besoin feature Y
manage_task("create", {
  title: "Implement feature Y",
  description: "Discovered during X, needed for complete solution",
  task_order: 120  // Peut être fait après X
})
```

---

**Ce pattern transforme les chatmodes en agents véritablement autonomes et proactifs.**
