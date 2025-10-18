# Architecture d'intégration Prompt Files

**Version**: 1.0  
**Date**: 17 octobre 2025  
**Status**: Design Phase  
**Auteur**: META Expert

---

## 🎯 Objectifs d'intégration

### Objectifs principaux

1. **Standardisation des workflows** - Créer des workflows réutilisables pour tâches récurrentes
2. **Composition avec chatmodes** - Exploiter nos chatmodes spécialisés existants
3. **Intégration Archon MCP** - Automatiser la gestion des tâches via prompts
4. **Paramètres dynamiques** - Permettre la personnalisation via variables d'input
5. **Documentation cohérente** - Maintenir la cohérence avec notre documentation existante

### Principes de design

- **DRY (Don't Repeat Yourself)** - Réutiliser les instructions et chatmodes existants
- **Composition over Duplication** - Référencer plutôt que dupliquer
- **Convention over Configuration** - Conventions de nommage claires et prévisibles
- **Progressive Enhancement** - Ajouter progressivement les prompts sans casser l'existant

---

## 📁 Structure de répertoires

### Vue d'ensemble

```
.github/
├── chatmodes/                   # Chatmodes spécialisés (existant)
│   ├── 3d-modeling-expert.chatmode.md
│   ├── robotics-expert.chatmode.md
│   ├── testing-simulation-expert.chatmode.md
│   ├── meta-expert.chatmode.md
│   ├── project-manager.chatmode.md
│   ├── documentation-expert.chatmode.md  # NOUVEAU
│   └── git-expert.chatmode.md            # NOUVEAU
│
├── prompts/                     # Prompt Files (NOUVEAU)
│   ├── README.md               # Index des prompts disponibles
│   ├── _templates/             # Templates réutilisables
│   │   ├── base-workflow.prompt.md
│   │   ├── task-executor.prompt.md
│   │   └── component-generator.prompt.md
│   │
│   ├── workflows/              # Workflows multi-étapes
│   │   ├── execute-modeling-task.prompt.md
│   │   ├── execute-testing-task.prompt.md
│   │   ├── execute-robotics-task.prompt.md
│   │   ├── execute-documentation-task.prompt.md
│   │   ├── full-feature-workflow.prompt.md
│   │   └── bug-fix-workflow.prompt.md
│   │
│   ├── generators/             # Générateurs de composants
│   │   ├── create-servo-bracket.prompt.md
│   │   ├── create-wheel.prompt.md
│   │   ├── create-motor-mount.prompt.md
│   │   ├── create-test-suite.prompt.md
│   │   └── create-documentation.prompt.md
│   │
│   ├── reviews/                # Code review & validation
│   │   ├── review-3d-model.prompt.md
│   │   ├── review-tests.prompt.md
│   │   ├── review-documentation.prompt.md
│   │   └── validate-export.prompt.md
│   │
│   └── archon/                 # Intégration Archon MCP
│       ├── start-task.prompt.md
│       ├── complete-task.prompt.md
│       ├── update-task-status.prompt.md
│       ├── create-subtasks.prompt.md
│       └── sync-with-github.prompt.md
│
└── instructions/                # Instructions globales (existant)
    ├── archon-workflow.instructions.md
    └── archon-workflow-integration.instructions.md
```

### Catégories de prompts

| Catégorie | Objectif | Exemples |
|-----------|----------|----------|
| **workflows/** | Workflows complets multi-étapes | Task executors, feature implementation |
| **generators/** | Génération de composants paramétrés | Brackets, wheels, tests, docs |
| **reviews/** | Validation et code review | Model review, test coverage, doc coherence |
| **archon/** | Intégration Archon MCP | Task management, status updates, GitHub sync |
| **_templates/** | Templates réutilisables | Base patterns pour créer nouveaux prompts |

---

## 🔧 Conventions de nommage

### Format général

```
{verbe}-{nom}.prompt.md
```

### Exemples par catégorie

**Workflows**:
- `execute-{domain}-task.prompt.md` (ex: `execute-modeling-task.prompt.md`)
- `{action}-workflow.prompt.md` (ex: `full-feature-workflow.prompt.md`)

**Generators**:
- `create-{component}.prompt.md` (ex: `create-servo-bracket.prompt.md`)
- `generate-{artifact}.prompt.md` (ex: `generate-test-suite.prompt.md`)

**Reviews**:
- `review-{target}.prompt.md` (ex: `review-3d-model.prompt.md`)
- `validate-{aspect}.prompt.md` (ex: `validate-export.prompt.md`)

**Archon**:
- `{action}-task.prompt.md` (ex: `start-task.prompt.md`, `complete-task.prompt.md`)
- `{action}-{target}.prompt.md` (ex: `sync-with-github.prompt.md`)

---

## 🏗️ Templates de base

### Template 1: Task Executor

**Fichier**: `_templates/task-executor.prompt.md`

```markdown
---
description: "Execute ${domain} task from Archon"
mode: "${chatmode}"
tools: ['${toolset}', 'archon/*']
---

# ${Domain} Task Executor

Execute a task from Archon MCP with ${domain} expertise.

## Workflow

1. **Retrieve Task**: Get current task details from Archon
2. **Analyze Requirements**: Understand acceptance criteria
3. **Execute**: Apply ${domain} expertise
4. **Validate**: Verify completion criteria
5. **Update Status**: Mark task as complete in Archon

## Task Context

Task ID: ${input:taskId}
Project: ${workspaceFolder}

## Instructions

[Domain Instructions](../../instructions/${domain}-instructions.md)
[Archon Workflow](../../instructions/archon-workflow.instructions.md)

## Steps

\`\`\`
# Get task details
find_tasks(task_id="${input:taskId}")

# Execute based on task requirements
# ... domain-specific work ...

# Update status
manage_task("update", task_id="${input:taskId}", status="review")
\`\`\`
```

### Template 2: Component Generator

**Fichier**: `_templates/component-generator.prompt.md`

```markdown
---
description: "Generate ${component} with configurable parameters"
mode: "${chatmode}"
tools: ['${toolset}']
---

# ${Component} Generator

Create a parametric ${component} with the following specifications.

## Parameters

- Component Name: ${input:name}
- Specifications: ${input:specs}
- Export Formats: ${input:formats:STEP,STL,URDF}

## Context

Workspace: ${workspaceFolder}
Current File: ${file}

## Instructions

[Component Design Guidelines](../../instructions/${domain}-guidelines.md)

## Requirements

1. Create parametric design with CadQuery
2. Apply validation constraints
3. Generate exports in specified formats
4. Create documentation
5. Add to artifacts directory

## Output Structure

\`\`\`
artifacts/${input:name}/
  ├── ${input:name}.step
  ├── ${input:name}.stl
  ├── ${input:name}.urdf
  └── meshes/
      └── ${input:name}.stl
\`\`\`
```

### Template 3: Multi-Step Workflow

**Fichier**: `_templates/base-workflow.prompt.md`

```markdown
---
description: "${workflow} multi-step workflow"
mode: "agent"
tools: ['edit', 'search', 'runCommands', 'archon/*']
---

# ${Workflow} Workflow

Execute a complete ${workflow} workflow with multiple coordinated steps.

## Workflow Steps

### Step 1: ${Step1Name}
[Step 1 Prompt](./step1.prompt.md)

### Step 2: ${Step2Name}
[Step 2 Prompt](./step2.prompt.md)

### Step 3: ${Step3Name}
[Step 3 Prompt](./step3.prompt.md)

## Context

Project: ${workspaceFolder}
Task: ${input:taskId}

## Instructions

[Workflow Guidelines](../../instructions/workflow-guidelines.md)

## Execution

Execute each step in sequence, validating results before proceeding.
```

---

## 🔗 Mapping Chatmodes → Prompts

### 3D Modeling Expert

**Chatmode**: `3d-modeling-expert.chatmode.md`

**Prompts associés**:

| Prompt File | Usage | Variables |
|-------------|-------|-----------|
| `execute-modeling-task.prompt.md` | Exécuter une tâche 3D depuis Archon | `taskId` |
| `create-servo-bracket.prompt.md` | Générer un servo bracket | `servoModel`, `formats` |
| `create-wheel.prompt.md` | Générer une roue | `diameter`, `width`, `axleSize` |
| `create-motor-mount.prompt.md` | Générer un support moteur | `motorType`, `mountingHoles` |
| `review-3d-model.prompt.md` | Review d'un modèle 3D | `file` |
| `validate-export.prompt.md` | Valider les exports | `componentName`, `formats` |

### Testing & Simulation Expert

**Chatmode**: `testing-simulation-expert.chatmode.md`

**Prompts associés**:

| Prompt File | Usage | Variables |
|-------------|-------|-----------|
| `execute-testing-task.prompt.md` | Exécuter une tâche de test depuis Archon | `taskId` |
| `create-test-suite.prompt.md` | Générer une suite de tests | `componentName`, `testType` |
| `review-tests.prompt.md` | Review de tests | `file`, `coverage` |
| `validate-export.prompt.md` | Valider exports et formats | `componentName` |

### Robotics Expert

**Chatmode**: `robotics-expert.chatmode.md`

**Prompts associés**:

| Prompt File | Usage | Variables |
|-------------|-------|-----------|
| `execute-robotics-task.prompt.md` | Exécuter une tâche robotique | `taskId` |
| `simulate-assembly.prompt.md` | Simuler un assemblage | `assemblyName`, `components` |
| `validate-kinematics.prompt.md` | Valider la cinématique | `urdfFile` |

### Documentation Expert (NOUVEAU)

**Chatmode**: `documentation-expert.chatmode.md`

**Prompts associés**:

| Prompt File | Usage | Variables |
|-------------|-------|-----------|
| `execute-documentation-task.prompt.md` | Exécuter une tâche de documentation | `taskId` |
| `create-documentation.prompt.md` | Créer de la documentation | `topic`, `format` |
| `update-documentation.prompt.md` | Mettre à jour documentation existante | `file`, `changes` |
| `review-documentation.prompt.md` | Review de cohérence | `files` |

### Git Expert (NOUVEAU)

**Chatmode**: `git-expert.chatmode.md`

**Prompts associés**:

| Prompt File | Usage | Variables |
|-------------|-------|-----------|
| `create-commit.prompt.md` | Créer un commit sémantique | `type`, `scope`, `message` |
| `create-pr.prompt.md` | Créer une Pull Request | `branch`, `title`, `description` |
| `review-commits.prompt.md` | Review de commits | `branch` |
| `sync-with-github.prompt.md` | Synchroniser avec GitHub | None |

### Project Manager

**Chatmode**: `project-manager.chatmode.md`

**Prompts associés**:

| Prompt File | Usage | Variables |
|-------------|-------|-----------|
| `start-task.prompt.md` | Démarrer une tâche Archon | `taskId` |
| `complete-task.prompt.md` | Compléter une tâche | `taskId` |
| `update-task-status.prompt.md` | Mettre à jour le statut | `taskId`, `status` |
| `create-subtasks.prompt.md` | Décomposer en sous-tâches | `taskId`, `count` |
| `full-feature-workflow.prompt.md` | Workflow feature complète | `featureName` |

---

## 🔄 Patterns d'interaction

### Pattern 1: Task Executor Pattern

**Flux**:

```
User → /execute-modeling-task:taskId=123
  ↓
Prompt File (mode: 3d-modeling-expert)
  ↓
1. find_tasks(task_id="123")
2. Read task description & requirements
3. Execute with 3D modeling expertise
4. Validate results
5. manage_task("update", task_id="123", status="review")
  ↓
Result → Task marked for review in Archon
```

**Exemple de prompt**:

```markdown
---
description: "Execute 3D modeling task from Archon"
mode: "3d-modeling-expert"
tools: ['modeling_3d', 'archon/*']
---

# 3D Modeling Task Executor

Execute task ID: ${input:taskId}

1. Get task: `find_tasks(task_id="${input:taskId}")`
2. Analyze requirements from task description
3. Apply 3D modeling expertise
4. Validate against acceptance criteria
5. Update: `manage_task("update", task_id="${input:taskId}", status="review")`
```

### Pattern 2: Parametric Generator Pattern

**Flux**:

```
User → /create-servo-bracket:servoModel=SG90,formats=STEP,STL,URDF
  ↓
Prompt File (mode: 3d-modeling-expert)
  ↓
1. Create parametric model for SG90
2. Apply geometry constraints
3. Validate dimensions
4. Export to STEP, STL, URDF
5. Create meshes directory
6. Update documentation
  ↓
Result → Component ready in artifacts/
```

**Exemple de prompt**:

```markdown
---
description: "Create servo bracket with configurable parameters"
mode: "3d-modeling-expert"
tools: ['modeling_3d']
---

# Servo Bracket Generator

Create bracket for: ${input:servoModel:SG90}
Export formats: ${input:formats:STEP,STL,URDF}

[Design Guidelines](../../instructions/3d-modeling-guidelines.md)

Requirements:
- Parametric design with CadQuery
- Mounting holes for ${input:servoModel}
- Export to all specified formats
- Generate URDF with meshes
```

### Pattern 3: Composite Workflow Pattern

**Flux**:

```
User → /full-feature-workflow:featureName=RobotGripper
  ↓
Prompt File (mode: agent)
  ↓
1. [Design Phase](./design-component.prompt.md)
2. [Implementation Phase](./implement-component.prompt.md)
3. [Testing Phase](./create-tests.prompt.md)
4. [Documentation Phase](./update-docs.prompt.md)
5. [Review Phase](./review-all.prompt.md)
  ↓
Result → Complete feature implemented
```

**Exemple de prompt**:

```markdown
---
description: "Complete feature implementation workflow"
mode: "agent"
tools: ['edit', 'search', 'runCommands', 'archon/*']
---

# Full Feature Workflow: ${input:featureName}

Execute complete workflow for: ${input:featureName}

## Phase 1: Design
[Design Component](../generators/create-component.prompt.md)

## Phase 2: Implementation
Mode switch to: @3d-modeling-expert
Execute implementation

## Phase 3: Testing
[Create Test Suite](../generators/create-test-suite.prompt.md)

## Phase 4: Documentation
Mode switch to: @documentation-expert
[Update Documentation](../generators/update-documentation.prompt.md)

## Phase 5: Review
[Review Complete Feature](../reviews/review-feature.prompt.md)
```

### Pattern 4: Review & Validation Pattern

**Flux**:

```
User → /review-3d-model (with file selected)
  ↓
Prompt File (mode: 3d-modeling-expert)
  ↓
1. Read current file: ${file}
2. Load selection: ${selection}
3. Apply review criteria from instructions
4. Check geometry constraints
5. Validate export formats
6. Generate review report
  ↓
Result → Review report with suggestions
```

**Exemple de prompt**:

```markdown
---
description: "Review 3D model for quality and standards"
mode: "3d-modeling-expert"
tools: ['modeling_3d', 'search']
---

# 3D Model Review

Reviewing: [${fileBasename}](${file})

Selected code:
\`\`\`python
${selection}
\`\`\`

[Review Standards](../../instructions/3d-review-standards.md)

Check:
1. Parametric design principles
2. Geometry constraints
3. Export compatibility
4. Code quality and documentation
5. Test coverage
```

---

## 🎨 Intégration avec Archon MCP

### Archon-Specific Prompts

#### start-task.prompt.md

```markdown
---
description: "Start an Archon task and switch to appropriate chatmode"
mode: "project-manager"
tools: ['archon/*']
---

# Start Archon Task

Task ID: ${input:taskId}

## Workflow

1. **Retrieve task**: `find_tasks(task_id="${input:taskId}")`
2. **Analyze metadata**: Read `suggested_chatmode` from task
3. **Switch mode**: Change to suggested chatmode
4. **Update status**: `manage_task("update", task_id="${input:taskId}", status="doing")`
5. **Execute**: Run task-specific workflow

## Chatmode Routing

Based on task metadata:
- `3d-modeling-expert` → Execute modeling workflow
- `testing-simulation-expert` → Execute testing workflow
- `robotics-expert` → Execute robotics workflow
- `documentation-expert` → Execute documentation workflow
- `git-expert` → Execute git workflow
```

#### complete-task.prompt.md

```markdown
---
description: "Complete an Archon task and update status"
mode: "project-manager"
tools: ['archon/*']
---

# Complete Archon Task

Task ID: ${input:taskId}

## Workflow

1. **Validate completion**: Verify acceptance criteria met
2. **Update task**: `manage_task("update", task_id="${input:taskId}", status="done")`
3. **Add metadata**: Record completion details
4. **Check dependencies**: Identify tasks that can now start
5. **Report**: Generate completion summary

## Validation Checklist

- [ ] Acceptance criteria met
- [ ] Tests passing
- [ ] Documentation updated
- [ ] Code reviewed
- [ ] Artifacts committed
```

#### sync-with-github.prompt.md

```markdown
---
description: "Synchronize Archon tasks with GitHub issues/PRs"
mode: "git-expert"
tools: ['archon/*', 'github-pull-request/*', 'mcp_gitkraken/*']
---

# Sync Archon with GitHub

Project: ${workspaceFolder}

## Workflow

1. **Get Archon tasks**: `find_tasks(filter_by="status", filter_value="done")`
2. **Check GitHub PRs**: `github-pull-request_activePullRequest()`
3. **Sync status**: Update GitHub based on Archon task status
4. **Create PRs**: For completed tasks without PRs
5. **Update metadata**: Link Archon tasks to GitHub items

## Sync Rules

- Archon task `done` → Close GitHub issue
- Archon task `doing` → Update PR status
- New Archon task → Create GitHub issue (optional)
```

---

## 📊 Diagramme d'architecture

### Vue d'ensemble des interactions

```
┌─────────────────────────────────────────────────────────────┐
│                         VS Code UI                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Chat Input   │  │ Command      │  │ Editor       │      │
│  │ /prompt-name │  │ Palette      │  │ Play Button  │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                 │                 │               │
└─────────┼─────────────────┼─────────────────┼───────────────┘
          │                 │                 │
          └─────────────────┼─────────────────┘
                            ▼
                  ┌─────────────────────┐
                  │   Prompt File       │
                  │  (.prompt.md)       │
                  │                     │
                  │ - description       │
                  │ - mode              │
                  │ - tools             │
                  │ - instructions      │
                  └──────────┬──────────┘
                             │
                 ┌───────────┼───────────┐
                 ▼           ▼           ▼
          ┌──────────┐ ┌──────────┐ ┌──────────┐
          │ Chatmode │ │Instructions│ │ Other   │
          │  (.chatmode)│ │  (.instructions)│ │ Prompts │
          └─────┬────┘ └──────────┘ └──────────┘
                │
                ▼
          ┌──────────────────┐
          │   Tool Sets      │
          ├──────────────────┤
          │ - modeling_3d    │
          │ - archon/*       │
          │ - github/*       │
          │ - edit/search    │
          └────────┬─────────┘
                   │
                   ▼
          ┌──────────────────┐
          │  Archon MCP      │
          ├──────────────────┤
          │ - find_tasks     │
          │ - manage_task    │
          │ - find_projects  │
          │ - RAG search     │
          └────────┬─────────┘
                   │
                   ▼
          ┌──────────────────┐
          │   Supabase DB    │
          │ - tasks          │
          │ - projects       │
          │ - documents      │
          └──────────────────┘
```

### Flux d'exécution d'un prompt

```
┌─────────────────┐
│ User invokes    │
│ /prompt-name    │
└────────┬────────┘
         │
         ▼
┌────────────────────────────┐
│ Prompt File loads          │
│ - Parse YAML frontmatter   │
│ - Load instructions body   │
│ - Resolve variables        │
│ - Apply tool list priority │
└────────┬───────────────────┘
         │
         ▼
┌────────────────────────────┐
│ Chatmode activated         │
│ (if mode specified)        │
│ - Load chatmode config     │
│ - Merge with prompt tools  │
└────────┬───────────────────┘
         │
         ▼
┌────────────────────────────┐
│ Instructions resolved      │
│ - Load referenced .md files│
│ - Merge all instructions   │
│ - Apply to AI context      │
└────────┬───────────────────┘
         │
         ▼
┌────────────────────────────┐
│ Tools activated            │
│ - MCP tools available      │
│ - VS Code tools ready      │
│ - GitHub tools connected   │
└────────┬───────────────────┘
         │
         ▼
┌────────────────────────────┐
│ AI executes prompt         │
│ - Follow instructions      │
│ - Use available tools      │
│ - Apply chatmode expertise │
└────────┬───────────────────┘
         │
         ▼
┌────────────────────────────┐
│ Results delivered          │
│ - Code edits applied       │
│ - Files created/updated    │
│ - Tasks updated in Archon  │
└────────────────────────────┘
```

---

## ✅ Checklist d'implémentation

### Phase 1: Infrastructure (Tâche actuelle)

- [x] Analyse des Prompt Files VS Code
- [ ] Design de l'architecture
- [ ] Création de la structure de répertoires
- [ ] Création des templates de base
- [ ] Documentation des conventions

### Phase 2: Prompts de base

- [ ] Prompts workflow (execute-*-task)
- [ ] Prompts generators (create-*)
- [ ] Prompts reviews (review-*)
- [ ] Prompts Archon (start/complete-task)

### Phase 3: Chatmodes nouveaux

- [ ] Documentation Expert chatmode
- [ ] Git Expert chatmode
- [ ] Prompts associés aux nouveaux chatmodes

### Phase 4: Tests & Validation

- [ ] Tests de chaque prompt avec son chatmode
- [ ] Validation de l'intégration Archon
- [ ] Tests des workflows complets
- [ ] Documentation des exemples

---

## 🎯 Prochaines étapes

1. **Créer la structure de répertoires** dans `.github/prompts/`
2. **Implémenter les templates** dans `_templates/`
3. **Créer le README.md** listant tous les prompts disponibles
4. **Implémenter les prompts prioritaires**:
   - `execute-modeling-task.prompt.md`
   - `start-task.prompt.md`
   - `complete-task.prompt.md`
   - `create-servo-bracket.prompt.md`
5. **Créer les nouveaux chatmodes** (documentation-expert, git-expert)
6. **Tester l'intégration complète**

---

## 📚 Références

- [ANALYSIS_PROMPT_FILES.md](./ANALYSIS_PROMPT_FILES.md) - Analyse détaillée
- [VS Code Prompt Files Docs](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
- [Archon Workflow Instructions](../instructions/archon-workflow.instructions.md)
- [Chatmodes existants](../chatmodes/)

---

**Conclusion**: Cette architecture propose une intégration **modulaire et évolutive** des Prompt Files dans notre framework multi-agent. Elle respecte les conventions VS Code tout en exploitant pleinement nos chatmodes spécialisés et l'intégration Archon MCP.
