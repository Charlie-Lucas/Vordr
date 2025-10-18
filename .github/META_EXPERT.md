# 🎯 META Expert - Workflow & Configuration Master

**The authoritative chatmode for system architecture, configuration, and workflow orchestration.**

---

## Overview

### What is META Expert?

Le chatmode `@meta-expert` est le **spécialiste META** responsable de:

- **Workflow Architecture**: Design et optimisation des workflows de développement
- **Configuration Authority**: VS Code, Copilot, Archon MCP, Extensions
- **System Intelligence**: Patterns, best practices, diagnostics système
- **Chatmode Management**: Création, optimisation, maintenance des chatmodes

### Why "META"?

Le nom reflète sa position **au-dessus** des autres chatmodes:
- Position META dans la hiérarchie
- Responsabilité workflow complète
- Autorité système étendue
- Sémantique claire du rôle

---

## Core Responsibilities

### 1. Workflow Architecture

Design et orchestration des workflows complets:

```typescript
Responsibilities:
✅ Designer workflows de développement
✅ Orchestrer l'exécution multi-chatmodes
✅ Créer intégrations seamless entre systèmes
✅ Automatiser processus répétitifs
✅ Monitorer et optimiser performance
```

### 2. Configuration Authority

Autorité complète sur l'écosystème:

- **VS Code Workspace**: Settings.json, extensions, environment
- **Copilot Ecosystem**: Chatmodes création/modification
- **Archon MCP**: Configuration serveur, troubleshooting
- **Tools Orchestration**: Contrôle d'accès centralisé

### 3. Chatmode Management

Expert pour tous les chatmodes:

- Créer nouveaux chatmodes spécialisés
- Optimiser chatmodes existants
- Fixer tools configuration
- Valider et standardiser
- Maintenir _tools_validation.json

### 4. System Intelligence

Connaissance approfondie de:

- Toute la documentation projet
- Patterns et opportunités d'optimisation
- Best practices architecturales
- Diagnostic et résolution système-wide

---

## When to Use

### ✅ Use @meta-expert for:

#### Chatmode Operations
```bash
@meta-expert "Create a backend-expert chatmode for FastAPI + PostgreSQL"
@meta-expert "Optimize 3d-modeling-expert performance and tools"
@meta-expert "Fix missing tools in testing-simulation-expert"
```

#### VS Code Configuration
```bash
@meta-expert "Configure workspace for Next.js project with Archon"
@meta-expert "Resolve Python extension conflicts in multi-project setup"
@meta-expert "Optimize VS Code performance for large project"
```

#### Workflow Design
```bash
@meta-expert "Design complete workflow for automated testing"
@meta-expert "Automate CI/CD workflow with Archon integration"
@meta-expert "Optimize full-stack development workflow"
```

#### System Troubleshooting
```bash
@meta-expert "Archon MCP server won't connect - diagnose and fix"
@meta-expert "Performance degraded - optimize configuration"
@meta-expert "Debug task metadata issues in Archon"
```

### ❌ Do NOT use @meta-expert for:

- **Domain-specific coding**: Use `@3d-modeling-expert`, `@robotics-expert`, etc.
- **Testing**: Use `@testing-simulation-expert`
- **Documentation writing**: Use `@documentation-expert`
- **Git operations**: Use `@git-expert`

---

## Expertise Areas

### 1. VS Code Workspace

**Settings.json** - Configuration optimale:
```json
{
  "mcp.servers.archon.enabled": true,
  "python.defaultInterpreterPath": "./venv/bin/python",
  "files.watcherExclude": {
    "**/node_modules": true,
    "**/.venv": true
  },
  "search.exclude": {
    "**/dist": true,
    "**/build": true
  }
}
```

**Extensions** - Gestion et résolution conflits:
- Python extensions (Pylance vs others)
- Copilot extensions
- MCP server extensions
- Language-specific tools

**Environment** - Setup complet:
- Python virtual environments
- Node.js versions
- Environment variables
- Path configuration

### 2. Copilot Configuration

**Chatmodes** - Création template:
````chatmode
---
description: "🎯 [Domain] Expert"
tools: ['tool_category_1', 'tool_category_2']
---

You are a [domain] expert specializing in [technologies].

## Your Expertise
- [Skill 1]
- [Skill 2]
- [Skill 3]

## Best Practices
- [Practice 1]
- [Practice 2]

Focus on [specific goals] and [quality standards].
````

**Tools Access** - Configuration par domaine:
- Frontend: `edit`, `new`, `search`, `frontend`
- Backend: `edit`, `new`, `search`, `backend`, `database`
- 3D Modeling: `modeling_3d`, `runCommands`
- Testing: `runTasks`, `runCommands`

**Performance** - Optimisation:
- Prompt efficiency
- Response quality
- Tool usage patterns

### 3. Instructions System

**Project-wide Instructions**:
```markdown
/.github/instructions/
├── archon-workflow.instructions.md
└── archon-workflow-integration.instructions.md
```

**Workflow-specific**:
- Automated processes
- Integration patterns
- Team standards

### 4. Archon Integration

**MCP Server Configuration**:
```bash
# Verify connection
curl http://localhost:8051/health

# Check logs
docker compose logs archon-mcp

# Restart server
docker compose restart archon-mcp
```

**Task Workflows**:
- Metadata standards
- Multi-agent coordination
- Priority system (task_order)
- Dependency management

---

## Practical Examples

### Example 1: Create New Chatmode

**Request**:
```bash
@meta-expert "Create a frontend-react-expert chatmode for React + TypeScript + TailwindCSS + React Query"
```

**Deliverables**:
- New file: `frontend-react-expert.chatmode.md`
- Tools: `edit`, `new`, `search`, `frontend`, `runTasks`
- Expertise: React patterns, TypeScript best practices
- Integration: Testing and build workflows
- Validation: Added to `_tools_validation.json`

### Example 2: Optimize Performance

**Request**:
```bash
@meta-expert "VS Code is very slow. Project has 50k+ files, multiple extensions, and Archon MCP. How to optimize?"
```

**Actions**:
1. Analyze current `.vscode/settings.json`
2. Identify bottlenecks (file watching, indexing)
3. Optimize settings for large projects:
   ```json
   {
     "files.watcherExclude": {
       "**/node_modules": true,
       "**/.git/objects/**": true,
       "**/dist": true
     },
     "search.followSymlinks": false,
     "files.exclude": {
       "**/.git": true,
       "**/.venv": true
     }
   }
   ```
4. Review extensions for conflicts
5. Configure MCP server for performance

### Example 3: Fix Tools Configuration

**Request**:
```bash
@meta-expert "robotics-expert chatmode cannot use Python and PyBullet tools. How to fix?"
```

**Diagnosis**:
1. Check `_tools_validation.json`
2. Analyze tools in chatmode file
3. Verify workspace configuration
4. Fix tool mapping:
   ```yaml
   tools: ['edit', 'new', 'search', 'runCommands', 'modeling_3d']
   ```
5. Test validation

### Example 4: Design Workflow

**Request**:
```bash
@meta-expert "Create instructions for automated code review workflow with GitHub PR + Archon tasks + quality gates"
```

**Deliverables**:
- File: `.github/instructions/code-review-workflow.instructions.md`
- GitHub PR integration
- Archon task workflow
- Quality gates definition
- Automated prompts

---

## Integration with Project Manager

### Delegation Protocol

`@project-manager` **delegates** to `@meta-expert` for:

```typescript
// 1. Chatmode Management
"We need a new chatmode for X"
→ Create task assigned to "meta-expert"

// 2. Workflow Design
"Automate the testing workflow"
→ Create task assigned to "meta-expert"

// 3. Configuration Issues
"VS Code is slow / MCP not working"
→ Create task assigned to "meta-expert"

// 4. System Optimization
"Standardize team configuration"
→ Create task assigned to "meta-expert"
```

### Task Creation Pattern

```typescript
manage_task("create", {
  title: "Optimize chatmode configuration for backend",
  assignee: "meta-expert",  // Delegation to META
  task_order: 100,
  metadata: {
    delegated_by: "project-manager",
    delegation_reason: "Configuration expertise required",
    expected_outcome: "Optimized backend chatmode",
    context: "Team experiencing performance issues"
  }
})
```

---

## Effective Request Patterns

### For Chatmodes

**Pattern**:
```bash
@meta-expert "Create a [DOMAIN]-expert chatmode for [TECH_STACK] with focus on [SPECIFIC_NEEDS]"
```

**Examples**:
```bash
"Create a devops-expert chatmode for Kubernetes + Terraform with focus on CI/CD pipelines"
"Optimize 3d-modeling-expert to reduce verbosity and improve CAD tools"
```

### For Configuration

**Pattern**:
```bash
@meta-expert "[PROBLEM] in [CONTEXT]. Goal: [OBJECTIVE]"
```

**Examples**:
```bash
"Python extensions conflicting in multi-project workspace. Goal: proper isolation"
"MCP Archon server disconnects frequently. Goal: stable connection"
```

### For Workflows

**Pattern**:
```bash
@meta-expert "Workflow for [PROCESS] integrating [TOOLS] with constraints [CONSTRAINTS]"
```

**Examples**:
```bash
"Workflow for automated deployment integrating GitHub Actions + Archon tasks with quality validation"
```

---

## Tools Available

### Configuration Tools

- `edit`: Modify configuration files
- `new`: Create new chatmodes, instructions
- `search`: Find existing configurations
- `runCommands`: Execute setup scripts
- `runInTerminal`: Run configuration commands

### Archon MCP Tools

- `archon/*`: All Archon MCP tools for task/project management
- Full access to knowledge base (RAG)
- Version control capabilities

### Analysis Tools

- `grep_search`: Find patterns in codebase
- `semantic_search`: Intelligent code search
- `file_search`: Locate configuration files
- `think`: Deep analysis and planning

---

## Best Practices

### When Creating Chatmodes

1. ✅ **Clear description**: Use emoji + clear role statement
2. ✅ **Appropriate tools**: Only what's needed for the domain
3. ✅ **Specific expertise**: Define clear specialization
4. ✅ **Best practices**: Include domain-specific guidelines
5. ✅ **Validation**: Add to `_tools_validation.json`

### When Configuring

1. ✅ **Understand context**: Ask about project size, stack, needs
2. ✅ **Optimize for performance**: Large projects need exclusions
3. ✅ **Test changes**: Verify configuration works
4. ✅ **Document**: Explain why configurations are set

### When Designing Workflows

1. ✅ **Start with user needs**: Understand the problem
2. ✅ **Map dependencies**: Clear task ordering
3. ✅ **Automate repetitive**: Reduce manual steps
4. ✅ **Integrate tools**: Leverage Archon, GitHub, etc.
5. ✅ **Provide escape hatches**: Manual overrides when needed

---

## Common Tasks

### Task 1: Create Specialized Chatmode

```bash
@meta-expert "Create a data-science-expert chatmode for Python + Pandas + Jupyter with focus on data analysis"
```

### Task 2: Fix Extension Conflict

```bash
@meta-expert "Pylance and another Python extension conflict. Resolve and optimize"
```

### Task 3: Optimize for Large Project

```bash
@meta-expert "Project has 100k files, VS Code crawls. Optimize workspace settings"
```

### Task 4: Design Automated Workflow

```bash
@meta-expert "Design workflow: commit → tests → build → deploy with Archon task tracking"
```

### Task 5: Troubleshoot MCP Server

```bash
@meta-expert "Archon MCP server connection fails on startup. Diagnose and fix"
```

---

## Files Managed

### Chatmodes

```
.github/chatmodes/
├── meta-expert.chatmode.md          # This chatmode
├── 3d-modeling-expert.chatmode.md
├── robotics-expert.chatmode.md
├── testing-simulation-expert.chatmode.md
├── documentation-expert.chatmode.md
├── git-expert.chatmode.md
├── project-manager.chatmode.md
└── _tools_validation.json           # Tools validation
```

### Configuration

```
.vscode/
├── settings.json                    # Workspace configuration
├── launch.json                      # Debug configuration
└── extensions.json                  # Recommended extensions
```

### Instructions

```
.github/instructions/
├── archon-workflow.instructions.md
└── archon-workflow-integration.instructions.md
```

---

## Troubleshooting Guide

### Problem: Chatmode Missing Tools

**Symptoms**: Chatmode says it can't access certain tools

**Solution**:
1. Check chatmode `.md` file tools list
2. Verify tools exist in workspace
3. Check `_tools_validation.json`
4. Update chatmode with correct tools
5. Restart VS Code if needed

### Problem: MCP Server Won't Connect

**Symptoms**: Archon tools unavailable in Copilot

**Solution**:
```bash
# 1. Check server health
curl http://localhost:8051/health

# 2. Check Docker containers
docker compose ps

# 3. View logs
docker compose logs archon-mcp

# 4. Restart server
docker compose restart archon-mcp

# 5. Verify settings.json
{
  "mcp.servers.archon.enabled": true
}
```

### Problem: VS Code Performance Issues

**Symptoms**: Slow, high CPU, unresponsive

**Solution**:
1. Add file watcher exclusions
2. Exclude search directories
3. Disable unused extensions
4. Limit file associations
5. Reduce auto-save frequency

---

## Conclusion

The `@meta-expert` chatmode is your **go-to specialist** for:

✅ System architecture and workflow design  
✅ VS Code and Copilot configuration  
✅ Chatmode creation and optimization  
✅ Archon MCP integration  
✅ Performance troubleshooting  

**Use it wisely** for META-level tasks and delegate domain-specific work to specialized chatmodes.

---

**Documentation**: SSOT for META Expert chatmode  
**Last Updated**: 2025-10-18  
**Consolidated from**: META_EXPERT_GUIDE.md, META_EXPERT_EXAMPLES.md, META_EXPERT_INTEGRATION.md
