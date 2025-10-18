# Pattern 2: Multi-Agent Coordination

**Documentation détaillée pour coordination entre chatmodes.**

---

## Vue d'Ensemble

Ce pattern définit comment les chatmodes collaborent, se délèguent des tâches, et coordonnent leur travail dans un système multi-agents.

## Principes de Coordination

### 1. Spécialisation

Chaque chatmode a une expertise claire et non-overlapping :

| Chatmode | Domaine | Responsabilités |
|----------|---------|-----------------|
| `project-manager` | Orchestration | Décomposition, coordination globale |
| `meta` | Configuration | VS Code, workspace, settings |
| `copilot` | Copilot ecosystem | Chatmodes, instructions, prompts |
| `frontend` | UI/UX | Vite, Nuxt, Vue, TypeScript |
| `backend` | API/Data | FastAPI, MongoDB, Python |
| `devops` | Infrastructure | Docker, CI/CD, deployment |
| `3d-modeling` | CAD | CadQuery, URDF, 3D models |
| `robotics` | Simulation | PyBullet, physics, kinematics |
| `testing-simulation` | QA | Tests, validation, benchmarks |
| `documentation` | Docs | Technical writing, guides |
| `git` | VCS | Git operations, commits |
| `debug` | Debugging | Root cause analysis, bug fixing |
| `code-janitor` | Maintenance | Tech debt, cleanup, refactoring |

### 2. Délégation Appropriée

**Règle** : Si une tâche sort de votre expertise, **créez une tâche pour le bon chatmode**.

```typescript
// Pattern de délégation
if (task_requires_expertise_outside_mine) {
  manage_task("create", {
    project_id: current_project_id,
    title: "[Clear, actionable title]",
    description: `
Context: [Why this task exists]

Required: [What needs to be done]

Acceptance Criteria:
- [ ] Criterion 1
- [ ] Criterion 2

Related: Task ${current_task_id}
    `,
    assignee: "appropriate-chatmode",
    task_order: <priority>,
    metadata: {
      created_by: "my-chatmode",
      delegation_reason: "Requires specialized expertise",
      parent_task: current_task_id
    }
  })
}
```

### 3. Communication via Metadata

Les chatmodes communiquent via les metadata des tâches :

```typescript
// Chatmode A crée tâche pour B
manage_task("create", {
  title: "Implement API endpoint",
  assignee: "backend",
  metadata: {
    created_by: "frontend",
    context: "Login form needs POST /api/auth/login",
    expected_contract: {
      request: { email: "string", password: "string" },
      response: { token: "string", user: "object" }
    },
    blocks_task: "frontend-login-form-task-id"
  }
})

// Chatmode B met à jour après complétion
manage_task("update", {
  task_id: "backend-api-task-id",
  status: "done",
  metadata: {
    api_endpoint: "POST /api/auth/login",
    implementation_notes: "Added rate limiting (5 attempts/min)",
    unblocks_task: "frontend-login-form-task-id"
  }
})
```

## Patterns de Coordination

### Pattern 1: Décomposition Hiérarchique

**Utilisé par** : `project-manager`

```typescript
// 1. User request complexe
user_request = "Implement user authentication system"

// 2. Analyser et décomposer
const phases = [
  {
    name: "Foundation",
    tasks: [
      { title: "Design auth schema", assignee: "backend", order: 190 },
      { title: "Create auth types", assignee: "frontend", order: 190 }
    ]
  },
  {
    name: "Core Implementation",
    tasks: [
      { title: "Implement login API", assignee: "backend", order: 180 },
      { title: "Implement register API", assignee: "backend", order: 180 },
      { title: "Create login form", assignee: "frontend", order: 170 }
    ]
  },
  {
    name: "Testing & Docs",
    tasks: [
      { title: "Write API tests", assignee: "testing-simulation", order: 160 },
      { title: "Document auth flow", assignee: "documentation", order: 150 }
    ]
  }
]

// 3. Créer toutes les tâches
phases.forEach(phase => {
  phase.tasks.forEach(task => {
    manage_task("create", {
      project_id: project_id,
      title: task.title,
      assignee: task.assignee,
      task_order: task.order,
      feature: "authentication",
      metadata: {
        phase: phase.name,
        created_by: "project-manager",
        prompt_file: ".github/prompts/user-authentication.prompt.md"
      }
    })
  })
})
```

### Pattern 2: Dependency Chain

**Situation** : Tâche B dépend de tâche A

```typescript
// Tâche A (backend)
manage_task("create", {
  title: "Create user model and migrations",
  assignee: "backend",
  task_order: 190,
  metadata: {
    phase: "foundation"
  }
})
// ID: "task-a"

// Tâche B (dépend de A)
manage_task("create", {
  title: "Implement CRUD endpoints for users",
  assignee: "backend",
  task_order: 180,
  metadata: {
    phase: "implementation",
    depends_on: "task-a",
    blocked_until: "User model exists"
  }
})
```

**Quand A est complété** :
```typescript
manage_task("update", {
  task_id: "task-a",
  status: "done",
  metadata: {
    unblocks_tasks: ["task-b"]
  }
})
```

### Pattern 3: Parallel Execution

**Situation** : Plusieurs tâches indépendantes

```typescript
// Stream A: Backend
const backend_tasks = [
  { title: "Setup MongoDB", order: 190 },
  { title: "Create base models", order: 180 }
]

// Stream B: Frontend
const frontend_tasks = [
  { title: "Setup Vite project", order: 190 },
  { title: "Create base components", order: 180 }
]

// Stream C: DevOps
const devops_tasks = [
  { title: "Setup Docker", order: 190 },
  { title: "Configure CI/CD", order: 180 }
]

// Toutes peuvent s'exécuter en parallèle
[...backend_tasks, ...frontend_tasks, ...devops_tasks].forEach(task => {
  manage_task("create", {
    project_id: project_id,
    title: task.title,
    assignee: determine_assignee(task.title),
    task_order: task.order,
    metadata: {
      execution_mode: "parallel",
      stream: determine_stream(task)
    }
  })
})
```

### Pattern 4: Handoff avec Context

**Situation** : Frontend découvre besoin backend

```typescript
// Frontend travaille sur tâche
current_task = "Create login form"

// Découvre : API manquante
manage_task("create", {
  project_id: project_id,
  title: "Implement POST /api/auth/login",
  description: `
## Context
Frontend login form needs authentication API endpoint.

## Required
- Accept { email: string, password: string }
- Validate credentials against MongoDB
- Return JWT token if valid
- Handle errors (401 invalid, 429 rate limit)

## Contract
Request:
\`\`\`typescript
{ email: string, password: string }
\`\`\`

Response (success):
\`\`\`typescript
{ token: string, user: { id, email, name } }
\`\`\`

## Acceptance Criteria
- [ ] Endpoint returns 200 with token if valid
- [ ] Endpoint returns 401 if invalid credentials
- [ ] Rate limiting configured (5 attempts/min)
- [ ] Unit tests cover happy path + errors
  `,
  assignee: "backend",
  task_order: 150,  // Bloquant
  metadata: {
    created_by: "frontend",
    blocks_task: current_task.id,
    handoff_context: "Frontend form is ready, needs API"
  }
})

// Mettre à jour tâche courante
manage_task("update", {
  task_id: current_task.id,
  metadata: {
    blocked_by: "api-login-task-id",
    using_mock: true,
    mock_file: "composables/useAuthMock.ts"
  }
})
```

### Pattern 5: Review Chain

**Situation** : Code review entre chatmodes

```typescript
// Developer chatmode termine implémentation
manage_task("update", {
  task_id: "implementation-task",
  status: "review",
  metadata: {
    output_files: ["src/api/auth.py", "tests/test_auth.py"],
    review_needed: ["code-quality", "security", "tests"],
    awaiting_review_from: ["code-janitor", "debug", "testing-simulation"]
  }
})

// Créer tâches de review
["code-janitor", "debug", "testing-simulation"].forEach(reviewer => {
  manage_task("create", {
    project_id: project_id,
    title: `Review: ${implementation_task.title}`,
    description: `Review code from implementation task ${implementation_task.id}`,
    assignee: reviewer,
    task_order: 140,
    metadata: {
      review_type: determine_review_type(reviewer),
      reviews_task: implementation_task.id
    }
  })
})
```

## Résolution de Conflits

### Conflit: Deux Chatmodes Mêmes Fichiers

```typescript
// Chatmode A crée tâche
task_a = { title: "Add auth middleware", assignee: "backend" }

// Chatmode B crée tâche similaire
task_b = { title: "Update middleware for auth", assignee: "backend" }

// Résolution: Backend détecte duplication
manage_task("update", {
  task_id: task_b.id,
  status: "done",
  metadata: {
    resolution: "Merged with task_a",
    duplicate_of: task_a.id
  }
})
```

### Conflit: Approches Différentes

```typescript
// Documenter les alternatives
manage_document("create", {
  project_id: project_id,
  title: "[Decision] Auth Storage Approach",
  document_type: "design",
  content: {
    context: "Frontend and Backend propose different approaches",
    options: [
      {
        name: "localStorage (frontend proposal)",
        pros: ["Simple", "Easy to implement"],
        cons: ["XSS vulnerable", "Not httpOnly"]
      },
      {
        name: "httpOnly cookies (backend proposal)",
        pros: ["More secure", "CSRF protection possible"],
        cons: ["Slightly more complex"]
      }
    ],
    decision: "httpOnly cookies",
    rationale: "Security is priority for auth",
    decided_by: "project-manager"
  }
})
```

## Best Practices

### ✅ À FAIRE

- Créer tâches claires avec acceptance criteria
- Inclure context dans description
- Utiliser metadata pour communication
- Documenter décisions importantes
- Signaler blockers immédiatement
- Reviewer code des autres chatmodes

### ❌ À ÉVITER

- Faire travail d'un autre chatmode
- Créer tâches vagues sans context
- Ignorer dépendances
- Ne pas communiquer blockers
- Dupliquer travail en cours

---

**Ce pattern assure une collaboration efficace et sans friction entre tous les chatmodes.**
