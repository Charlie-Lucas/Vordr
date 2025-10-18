# Pattern 4: Copilot Workspace Integration

**Documentation détaillée pour intégration VS Code et Copilot.**

---

## Vue d'Ensemble

Ce pattern définit comment utiliser efficacement les outils VS Code et les capacités GitHub Copilot dans le workflow multi-agents.

## Outils VS Code Disponibles

### 1. Problems API

Accéder aux problèmes détectés par le linter/compiler.

```typescript
// Lister tous les problèmes
const problems = problems.list()

// Filtrer par sévérité
const errors = problems.filter(p => p.severity === "error")
const warnings = problems.filter(p => p.severity === "warning")

// Utiliser pour validation
before_commit() {
  const errors = problems.list().filter(p => p.severity === "error")
  
  if (errors.length > 0) {
    console.log(`Cannot commit: ${errors.length} errors found`)
    errors.forEach(e => console.log(`  - ${e.file}:${e.line} ${e.message}`))
    return false
  }
  
  return true
}
```

### 2. Changes API

Voir les modifications en cours.

```typescript
// Voir le diff
const diff = changes.diff()

// Valider avant complétion de tâche
validate_changes() {
  const changed_files = changes.list()
  
  // Vérifier que modifications sont dans scope
  const out_of_scope = changed_files.filter(f => 
    !expected_files.includes(f)
  )
  
  if (out_of_scope.length > 0) {
    console.warn("Files modified outside task scope:", out_of_scope)
  }
  
  return {
    files_changed: changed_files.length,
    lines_added: count_additions(diff),
    lines_removed: count_removals(diff)
  }
}
```

### 3. Terminal Integration

Exécuter des commandes.

```typescript
// Exécuter tests
const test_result = await runCommands("npm test")

// Exécuter linter
const lint_result = await runCommands("npm run lint")

// Build
const build_result = await runCommands("npm run build")

// Pattern: Validation pipeline
async function validate_implementation() {
  const steps = [
    { name: "Linting", cmd: "npm run lint" },
    { name: "Type checking", cmd: "npx tsc --noEmit" },
    { name: "Tests", cmd: "npm test" },
    { name: "Build", cmd: "npm run build" }
  ]
  
  for (const step of steps) {
    console.log(`Running ${step.name}...`)
    const result = await runCommands(step.cmd)
    
    if (result.exitCode !== 0) {
      console.error(`❌ ${step.name} failed`)
      return { success: false, failed_at: step.name }
    }
    
    console.log(`✅ ${step.name} passed`)
  }
  
  return { success: true }
}
```

### 4. Test Failure API

Accéder aux détails des tests qui ont échoué.

```typescript
// Obtenir failures
const failures = testFailure.get()

// Analyser et créer tâches de fix
failures.forEach(failure => {
  manage_task("create", {
    title: `Fix failing test: ${failure.test_name}`,
    description: `
Test: ${failure.test_name}
File: ${failure.file}
Error: ${failure.error}

Stack trace:
${failure.stack}
    `,
    assignee: determine_owner(failure.file),
    task_order: 170,  // High priority - broken tests
    metadata: {
      test_failure: true,
      test_name: failure.test_name,
      discovered_by: "testing-simulation"
    }
  })
})
```

### 5. Usages API

Trouver toutes les utilisations d'un symbole.

```typescript
// Avant de supprimer/modifier une fonction
const usages = usages.find("functionName")

if (usages.length > 0) {
  console.log(`Function used in ${usages.length} places:`)
  usages.forEach(u => console.log(`  - ${u.file}:${u.line}`))
  
  // Créer tâches pour mettre à jour usages
  manage_task("create", {
    title: "Update all usages of functionName",
    description: `Found ${usages.length} usages to update`,
    metadata: {
      usages: usages.map(u => ({ file: u.file, line: u.line }))
    }
  })
}
```

## Patterns GitHub Copilot

### 1. Chatmode Switching

Utiliser le bon chatmode pour chaque tâche.

```typescript
// Démarrage de tâche
const task = find_tasks(filter_by: "status", filter_value: "todo")[0]

// Déterminer chatmode approprié
const chatmode_map = {
  "api": "backend",
  "ui": "frontend",
  "docker": "devops",
  "test": "testing-simulation",
  "bug": "debug"
}

const keywords = task.title.toLowerCase()
const appropriate_chatmode = determine_chatmode(keywords)

// Instructions pour utilisateur
console.log(`
Pour cette tâche, utilisez:
@${appropriate_chatmode}

Commande:
@${appropriate_chatmode} ${task.description}
`)
```

### 2. executePrompt Pattern

Déléguer à un sub-agent.

```typescript
// Pattern: Orchestration par project-manager
const complex_task = "Implement full authentication system"

// Créer prompt file
create_prompt_file(".github/prompts/auth-system.prompt.md")

// Pour chaque phase, exécuter avec chatmode approprié
phases.forEach(phase => {
  phase.tasks.forEach(task => {
    // executePrompt permet de "spawner" un sub-agent
    executePrompt(`
      @${task.assignee}
      
      Task: ${task.title}
      Context: ${phase.context}
      Prompt file: .github/prompts/auth-system.prompt.md
      
      Execute this task following the plan.
    `)
  })
})
```

### 3. Context Preservation

Maintenir le contexte à travers les interactions.

```typescript
// Au début de session
const session_context = {
  project_id: current_project_id,
  current_task_id: task.id,
  phase: "implementation",
  related_files: ["src/api.py", "tests/test_api.py"],
  decisions_made: []
}

// Lors de décision importante
session_context.decisions_made.push({
  decision: "Use JWT tokens",
  timestamp: new Date(),
  rationale: "Industry standard, secure"
})

// Partager context dans metadata
manage_task("update", {
  task_id: task.id,
  metadata: {
    session_context: session_context
  }
})
```

## Workflow Intégré VS Code

### Pattern: Pre-commit Validation

```typescript
async function pre_commit_checks() {
  console.log("🔍 Running pre-commit checks...")
  
  // 1. Check for errors
  const errors = problems.list().filter(p => p.severity === "error")
  if (errors.length > 0) {
    console.error(`❌ ${errors.length} errors found`)
    return false
  }
  
  // 2. Run linter
  const lint = await runCommands("npm run lint")
  if (lint.exitCode !== 0) {
    console.error("❌ Linting failed")
    return false
  }
  
  // 3. Run tests
  const tests = await runCommands("npm test")
  if (tests.exitCode !== 0) {
    console.error("❌ Tests failed")
    return false
  }
  
  // 4. Check changes are in scope
  const changed = changes.list()
  const expected = task.metadata.expected_files || []
  const unexpected = changed.filter(f => !expected.includes(f))
  
  if (unexpected.length > 0) {
    console.warn(`⚠️  Unexpected files changed: ${unexpected.join(", ")}`)
  }
  
  console.log("✅ All pre-commit checks passed")
  return true
}
```

### Pattern: Continuous Validation

```typescript
// Pendant développement
function validate_continuously() {
  // Check problems après chaque sauvegarde
  watch_file_saves(() => {
    const new_problems = problems.list()
    
    if (new_problems.length > last_check_problems.length) {
      console.warn(`⚠️  New problems introduced: ${new_problems.length - last_check_problems.length}`)
      
      // Afficher nouveaux problèmes
      const new_ones = new_problems.filter(p => 
        !last_check_problems.some(lp => 
          lp.file === p.file && lp.line === p.line
        )
      )
      
      new_ones.forEach(p => {
        console.log(`  - ${p.file}:${p.line} ${p.message}`)
      })
    }
    
    last_check_problems = new_problems
  })
}
```

### Pattern: Task-File Mapping

```typescript
// Mapper tâches aux fichiers attendus
const task_file_mapping = {
  "implement-login-api": {
    expected_new: ["src/api/routes/auth.py"],
    expected_modified: ["src/api/__init__.py"],
    tests_required: ["tests/api/test_auth.py"]
  },
  "create-login-form": {
    expected_new: ["src/components/LoginForm.vue"],
    expected_modified: ["src/router/index.ts"],
    tests_required: ["tests/components/LoginForm.test.ts"]
  }
}

// Validation
function validate_task_completion(task_id) {
  const mapping = task_file_mapping[task_id]
  const changed = changes.list()
  
  // Vérifier fichiers requis créés
  const missing_new = mapping.expected_new.filter(f => !changed.includes(f))
  if (missing_new.length > 0) {
    console.error(`❌ Missing new files: ${missing_new.join(", ")}`)
    return false
  }
  
  // Vérifier tests créés
  const missing_tests = mapping.tests_required.filter(f => !changed.includes(f))
  if (missing_tests.length > 0) {
    console.error(`❌ Missing test files: ${missing_tests.join(", ")}`)
    return false
  }
  
  return true
}
```

## Configuration Workspace

### settings.json

```json
{
  "chat.promptFiles": true,
  "chat.mode.default": "project-manager",
  "files.associations": {
    "*.prompt.md": "markdown",
    "*.chatmode.md": "markdown"
  },
  "markdown.validate.enabled": false,
  "editor.wordWrap": "on",
  
  // Copilot settings
  "github.copilot.enable": {
    "*": true
  },
  
  // Auto-save for rapid iteration
  "files.autoSave": "afterDelay",
  "files.autoSaveDelay": 1000
}
```

### tasks.json

Tâches VS Code pour automation.

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Validate Task",
      "type": "shell",
      "command": "npm run lint && npm test",
      "problemMatcher": [],
      "group": {
        "kind": "test",
        "isDefault": true
      }
    },
    {
      "label": "Pre-commit Checks",
      "type": "shell",
      "command": "npm run lint && npm test && npm run build",
      "problemMatcher": []
    }
  ]
}
```

## Best Practices

### ✅ À FAIRE

- Vérifier problems avant commit
- Exécuter tests après chaque changement
- Utiliser usages avant de supprimer code
- Valider changes dans scope de tâche
- Documenter dans metadata

### ❌ À ÉVITER

- Commit avec erreurs de linting
- Ignorer test failures
- Supprimer code sans vérifier usages
- Modifier fichiers hors scope
- Ne pas valider avant complétion

---

**Ce pattern assure une intégration fluide avec VS Code et utilisation optimale de Copilot.**
