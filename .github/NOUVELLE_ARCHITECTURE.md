# Nouvelle Architecture Archon + Copilot

## Vue d'ensemble

La nouvelle architecture sépare clairement les responsabilités entre Archon et Copilot pour une intégration optimale.

```mermaid
graph TD
    A[User Request] --> B[Project Manager Chatmode]
    B --> C[Archon MCP Server]
    C --> D[Task Creation with Metadata]
    D --> E[Task Queue]
    E --> F[Task Discovery]
    F --> G[Chatmode Selection]
    G --> H[Domain Expert Execution]
    H --> I[Progress Update]
    I --> C
    C --> J[Project Completion]
    
    subgraph "Archon Layer"
        C
        D
        E
        I
    end
    
    subgraph "Copilot Layer"
        B
        F
        G
        H
    end
```

## Séparation des Responsabilités

### Archon (Orchestration)
- ✅ **Task Management** - Création, assignation, suivi des tâches
- ✅ **Metadata Management** - Context, requirements, dependencies  
- ✅ **Progress Tracking** - Status updates, completion validation
- ✅ **Project Coordination** - Vue d'ensemble, planning

### Copilot (Execution)
- ✅ **Domain Expertise** - Chatmodes spécialisés (3D, robotics, testing)
- ✅ **Task Execution** - Implémentation technique concrète
- ✅ **Tool Access** - Accès aux outils appropriés par domaine
- ✅ **Quality Assurance** - Validation et tests

## Workflow Principal

### 1. Création de Tâche (Archon-driven)

```typescript
manage_task("create", {
  project_id: "project-id",
  title: "Design servo bracket",
  description: "Create parametric CadQuery model",
  metadata: {
    // Guidance d'exécution
    suggested_chatmode: "3d-modeling-expert",
    required_tools: "modeling_3d", 
    required_skills: ["cad", "urdf"],
    
    // Context utilisateur
    user_request: "Create servo bracket with tests",
    acceptance_criteria: "Bracket fits SG90 servo",
    
    // Validation
    export_formats: ["step", "stl", "urdf"],
    validation_required: true
  }
})
```

### 2. Découverte et Exécution (Copilot-driven)

```typescript
// 1. Découvrir les tâches en attente
find_tasks(filter_by: "status", filter_value: "todo")

// 2. Lire metadata pour sélectionner chatmode
const chatmode = task.metadata.suggested_chatmode;

// 3. Exécuter avec l'expertise appropriée
@3d-modeling-expert  // Utilise le chatmode suggéré

// 4. Mettre à jour le progrès
manage_task("update", {
  task_id: "<id>",
  status: "done",
  metadata: {
    output_files: ["bracket.step"],
    validation_passed: true
  }
})
```

## Avantages de l'Architecture

### 1. Séparation Claire
- **Pas de confusion** entre orchestration et exécution
- **Archon** gère la logistique, **Copilot** gère la technique
- **Chatmodes** focalisés uniquement sur l'expertise

### 2. Routing Intelligent
- **Metadata** détermine le chatmode approprié
- **Tools standardisés** par type de tâche
- **Context préservé** du début à la fin

### 3. Évolutivité
- **Nouveaux chatmodes** facilement intégrés
- **Tools centralisés** pour éviter la duplication
- **Workflows** réutilisables et standardisés

## Composants Clés

### 1. Task Metadata Schema

```typescript
{
  // Execution guidance
  suggested_chatmode: string,     // "3d-modeling-expert"
  required_tools: string,         // "modeling_3d" 
  required_skills: string[],      // ["cad", "urdf"]
  
  // User context
  user_request: string,           // Original request
  acceptance_criteria: string,    // How to verify completion
  
  // Dependencies
  depends_on: string[],           // Prerequisites
  blocks: string[],               // Tasks this unblocks
  
  // Validation
  validation_required: boolean,   // Needs testing
  export_formats: string[],       // Required outputs
  
  // Progress tracking
  execution_started?: string,     // ISO timestamp
  chatmode_used?: string,         // Which chatmode executed
  output_files?: string[],        // Files created
  validation_passed?: boolean     // Quality check
}
```

### 2. Tool Sets Configuration

```yaml
# Par type de tâche
modeling_3d: [essential, archon, development, python, github, web]
testing: [essential, archon, development, python, github, web] 
robotics: [essential, archon, development, python, github, web]
project_management: [essential, archon, github]
```

### 3. Chatmode Specialization

| Chatmode | Focus | Tools | Skills |
|----------|-------|-------|--------|
| `project-manager` | Task decomposition, coordination | Basic + Archon + GitHub | Planning, analysis |
| `3d-modeling-expert` | CAD modeling, geometry | Full stack | CadQuery, URDF, validation |
| `robotics-expert` | Simulation, kinematics | Full stack | PyBullet, ROS, physics |
| `testing-simulation-expert` | Testing, validation | Full stack | pytest, Hypothesis, QA |

## Migration depuis l'Ancien Système

### Avant (Problématique)
- ❌ **Prompts agents** créaient confusion architecturale
- ❌ **Identités agents** dupliquées entre prompts et chatmodes
- ❌ **Tools fragmentés** définis individuellement
- ❌ **Workflow complexe** avec coordination manuelle

### Après (Solution)
- ✅ **Chatmodes purs** - expertise technique seulement
- ✅ **Archon centralisé** - gestion complète des assignments
- ✅ **Tools standardisés** - configuration centralisée
- ✅ **Workflow automatique** - routing intelligent

### Étapes de Migration

1. **Supprimer prompts agents** ✅ (Done)
2. **Nettoyer chatmodes** ✅ (Done) 
3. **Centraliser tools** ✅ (Done)
4. **Documenter workflow** ✅ (Done)
5. **Configurer VS Code** ✅ (Done)

## Guide d'Utilisation

### Créer un Nouveau Projet

```typescript
// 1. Créer le projet Archon
manage_project("create", {
  title: "Robot Arm Controller",
  description: "Design and control system for 6-DOF robot arm"
})

// 2. Utiliser @project-manager pour décomposer
"I need a 6-DOF robot arm with inverse kinematics and simulation"

// 3. Le project manager crée automatiquement les tâches avec metadata
```

### Exécuter les Tâches

```typescript
// 1. Découvrir les tâches en attente
find_tasks(filter_by: "status", filter_value: "todo")

// 2. Utiliser le chatmode suggéré
@3d-modeling-expert  // Pour les tâches de CAD
@robotics-expert     // Pour la simulation
@testing-simulation-expert // Pour les tests

// 3. Les tâches s'exécutent avec l'expertise appropriée
```

### Suivre le Progrès

```typescript
// Vue d'ensemble du projet
find_tasks(project_id: "<id>")

// Tâches par statut
find_tasks(filter_by: "status", filter_value: "doing")
find_tasks(filter_by: "status", filter_value: "done")

// Métriques de progression automatiques via metadata
```

## Fichiers de Configuration

### VS Code Workspace
- `Vordr.code-workspace` - Configuration workspace complète
- `.vscode/settings.json` - Paramètres projet

### Tools Management
- `.github/TOOLS_CONFIG.md` - Définition des tool sets
- `.github/scripts/standardize_tools.py` - Script de synchronisation
- `.github/chatmodes/_tools_validation.json` - Validation metadata

### Workflow Documentation
- `.github/instructions/archon-workflow-integration.instructions.md` - Instructions intégration
- `.github/ARCHON_WORKFLOW_DEMO.md` - Exemple complet
- `.github/prompts/archon-task-executor.prompt.md` - Prompt d'exécution

## Prochaines Étapes

1. **Tester le workflow** avec un projet concret
2. **Affiner les metadata schemas** selon les besoins
3. **Ajouter chatmodes** (backend, frontend) si nécessaire
4. **Automatiser** la découverte de tâches
5. **Optimiser** les performances d'exécution

Cette architecture garantit une séparation claire des responsabilités tout en maintenant une intégration fluide entre Archon et Copilot.