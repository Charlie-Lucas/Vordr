# 🗺️ Documentation Navigator

> **Quick navigation for the Multi-Agent Framework**  
> Find what you need in seconds

---

## 🎯 I Want To...

### Get Started (First Time User)

**⏱️ 5 Minutes**
1. 👉 **[QUICKSTART](./QUICKSTART.md)** - Get productive in 5 minutes
2. Run setup: `bash .github/scripts/setup-workflow.sh`
3. Try: `/list-tasks` in VS Code Copilot Chat

**⏱️ 15 Minutes**
1. Read [System Overview](#system-overview)
2. Understand [Core Concepts](#core-concepts)
3. Try [First Task Tutorial](#tutorials)

---

### Execute Tasks

**Use the workflow:**
```
/list-tasks        → See available tasks
/execute-task      → Auto-route to right chatmode
/complete-task     → Mark task done
```

📖 **Guides:**
- [Execute Task Workflow](./README.md#execute-a-task)
- [Task Management](./README.md#available-prompts)
- [Chatmode Routing](./AUTO_CHATMODE_SWITCHING.md)

---

### Create Content

**3D Models:**
- [Create Parametric Model Guide](#workflow-prompts) → Use `/create-parametric-model`
- [Validate 3D Model](#workflow-prompts) → Use `/validate-3d-model`

**Documentation:**
- [Create Documentation Guide](#workflow-prompts) → Use `/create-technical-documentation`
- [Documentation Best Practices](./README.md#creating-prompts)

**Git Commits:**
- [Conventional Commits Guide](#workflow-prompts) → Use `/create-commit`
- [Git Workflow Standards](../chatmodes/git-expert.chatmode.md)

---

### Understand the System

**Architecture:**
- [Architecture Overview](./ARCHITECTURE.md) - Complete system design
- [Prompt Files Analysis](./ANALYSIS_PROMPT_FILES.md) - Technical deep dive
- [Performance Analysis](../WORKFLOW_PERFORMANCE_ANALYSIS.md) - Metrics & optimization

**How It Works:**
- [Automatic Chatmode Switching](../AUTO_CHATMODE_SWITCHING.md)
- [Prompt Files Implementation](../PROMPT_FILES_IMPLEMENTATION.md)
- [Workflow Patterns](./README.md#workflow-patterns)

---

### Troubleshoot Issues

**Common Problems:**

❓ **Prompts not showing?**
→ [Troubleshooting: Prompts](./QUICKSTART.md#prompts-not-appearing)

❓ **Archon MCP not connecting?**
→ [Troubleshooting: MCP](./QUICKSTART.md#archon-mcp-connection-failed)

❓ **Wrong chatmode suggested?**
→ [Routing Issues](./README.md#routing-issues)

❓ **Setup taking too long?**
→ Use auto-setup: `bash .github/scripts/setup-workflow.sh`

**Full Troubleshooting:**
- [QUICKSTART Troubleshooting Section](./QUICKSTART.md#troubleshooting)
- [Performance Issues](../WORKFLOW_PERFORMANCE_ANALYSIS.md#points-de-friction)

---

## 📚 Documentation Index

### Quick Reference

| Document | Purpose | Time to Read |
|----------|---------|--------------|
| **[QUICKSTART](./QUICKSTART.md)** | Get started in 5 min | ⏱️ 5 min |
| **[README](./README.md)** | System overview | ⏱️ 15 min |
| **[Quick Ref](.vscode/QUICK_REFERENCE.md)** | Commands cheatsheet | ⏱️ 2 min |

### Core Concepts

| Topic | Document | Description |
|-------|----------|-------------|
| **Prompt Files** | [ANALYSIS](./ANALYSIS_PROMPT_FILES.md) | How Prompt Files work |
| **Architecture** | [ARCHITECTURE](./ARCHITECTURE.md) | System design & patterns |
| **Chatmodes** | [Chatmodes Dir](../chatmodes/) | Available experts |
| **Task Routing** | [Auto Switching](../AUTO_CHATMODE_SWITCHING.md) | How tasks route to chatmodes |

### Implementation Details

| Area | Document | For |
|------|----------|-----|
| **Prompt Files** | [Implementation](../PROMPT_FILES_IMPLEMENTATION.md) | Developers |
| **Performance** | [Analysis](../WORKFLOW_PERFORMANCE_ANALYSIS.md) | Optimization |
| **Progress** | [Demo Workflow](../DEMO_WORKFLOW_PROGRESS.md) | Status tracking |

### By Chatmode

| Chatmode | Main Prompt | Documentation |
|----------|-------------|---------------|
| **Project Manager** | `/execute-task` | [Chatmode](../chatmodes/project-manager.chatmode.md) |
| **3D Modeling** | `/create-parametric-model` | [Chatmode](../chatmodes/3d-modeling-expert.chatmode.md) |
| **Testing** | `/validate-3d-model` | [Chatmode](../chatmodes/testing-simulation-expert.chatmode.md) |
| **Robotics** | `/setup-robot-simulation` | [Chatmode](../chatmodes/robotics-expert.chatmode.md) |
| **Documentation** | `/create-technical-documentation` | [Chatmode](../chatmodes/documentation-expert.chatmode.md) |
| **Git** | `/create-commit` | [Chatmode](../chatmodes/git-expert.chatmode.md) |
| **Meta** | `/optimize-chatmode` | [Chatmode](../chatmodes/meta-expert.chatmode.md) |

---

## 🎯 By Task Type

## Prompt Files Index

Quick reference guide to all available prompt files.

---

## 🎯 Core Multi-Agent Prompts (Essential)

These 3 prompts are the foundation of our multi-agent workflow with Archon:

### 1. Execute Archon Task
**File**: `execute-archon-task.prompt.md`  
**Purpose**: Execute an Archon task with the appropriate chatmode  
**Usage**: `Execute task [task-id]`

**What it does**:
- Reads task details and metadata
- Switches to suggested chatmode
- Executes work with proper context
- Updates task status appropriately
- Creates documents if needed

**When to use**: You have an Archon task ID and want to execute it automatically.

---

### 2. Delegate Work
**File**: `delegate-work.prompt.md`  
**Purpose**: Delegate work to another chatmode by creating an Archon task  
**Usage**: `Delegate [work] to @[chatmode]`

**What it does**:
- Identifies right specialist chatmode
- Creates properly structured delegation task
- Sets appropriate priority and metadata
- Notifies user of delegation

**When to use**: Work requires expertise or tools outside your domain.

**Delegation mapping**:
- Documentation → `@documentation-expert`
- Git operations → `@git-expert`  
- 3D modeling → `@3d-modeling-expert`
- Testing/QA → `@testing-simulation-expert`
- Robotics → `@robotics-expert`
- Configuration → `@meta-expert`
- Coordination → `@project-manager`

---

### 3. Document Decision
**File**: `document-decision.prompt.md`  
**Purpose**: Document technical decisions in Archon Documents (not .md files)  
**Usage**: `Document [decision] for project [name]`

**What it does**:
- Creates structured document in Archon
- Chooses appropriate type (design/spec/guide/api/prp/note)
- Links to project and task
- Creates version snapshot
- Searchable and versionable

**When to use**: Any technical decision, design, or documentation that should be centralized and tracked.

**Benefits**: Centralized, searchable, versioned, linked, multi-agent collaboration.

---

## 📚 Specialized Prompts

### Task Management
- [List Tasks](./README.md#list-tasks) - Browse available tasks
- [Execute Task](./README.md#execute-task) - Run with auto-routing
- [Start Task](./README.md#start-task) - Mark as in-progress
- [Complete Task](./README.md#complete-task) - Finish and validate

### Workflow Prompts
- [Create Parametric Model](./README.md#create-parametric-model) - 3D modeling
- [Validate 3D Model](./README.md#validate-3d-model) - Testing
- [Setup Robot Simulation](./README.md#setup-robot-simulation) - Robotics
- [Create Technical Documentation](./README.md#create-technical-documentation) - Docs
- [Create Commit](./README.md#create-commit) - Git
- [Optimize Chatmode](./README.md#optimize-chatmode) - Meta

---

## 🎓 Learning Path

### Level 1: Beginner (Day 1)
1. ✅ Read [QUICKSTART](./QUICKSTART.md)
2. ✅ Run setup script
3. ✅ Execute first task with `/execute-task`
4. ✅ Complete task with `/complete-task`

### Level 2: Intermediate (Week 1)
1. ✅ Read [README](./README.md)
2. ✅ Try all core prompts
3. ✅ Switch between chatmodes
4. ✅ Create custom documentation

### Level 3: Advanced (Month 1)
1. ✅ Read [ARCHITECTURE](./ARCHITECTURE.md)
2. ✅ Create custom prompts
3. ✅ Optimize workflows
4. ✅ Contribute improvements

---

## 🔧 Advanced Topics

### Creating Custom Content

**New Prompts:**
- [Creating Prompts Guide](./README.md#creating-new-prompts)
- [Prompt Template](./README.md#prompt-structure)
- [Variables & Composition](./README.md#advanced-usage)

**New Chatmodes:**
- [Chatmode Structure](../chatmodes/README.md)
- [Tool Configuration](./ARCHITECTURE.md#tool-management)
- [Best Practices](./ARCHITECTURE.md#patterns)

### Optimization

- [Performance Analysis](../WORKFLOW_PERFORMANCE_ANALYSIS.md)
- [Quick Wins](../WORKFLOW_PERFORMANCE_ANALYSIS.md#priorité-1-réduction-friction)
- [Metrics & KPIs](../WORKFLOW_PERFORMANCE_ANALYSIS.md#kpis-de-succès)

---

## 📞 Getting Help

### Quick Answers

**Commands not working?**
1. Check `.vscode/settings.json` has `"chat.promptFiles": true`
2. Reload VS Code window
3. Verify Archon MCP is running: `curl http://localhost:8051/health`

**Want to contribute?**
1. Read [Architecture](./ARCHITECTURE.md)
2. Check [Performance Analysis](../WORKFLOW_PERFORMANCE_ANALYSIS.md)
3. Follow [Git Standards](../chatmodes/git-expert.chatmode.md)

### Resources

- 📖 [Full Documentation](./README.md)
- 🎯 [Quick Reference](.vscode/QUICK_REFERENCE.md)
- 🚀 [QUICKSTART](./QUICKSTART.md)
- 💡 [Troubleshooting](./QUICKSTART.md#troubleshooting)

---

## 📊 Document Map

```
.github/
├── prompts/
│   ├── INDEX.md (you are here) ⭐
│   ├── QUICKSTART.md (start here for new users)
│   ├── README.md (complete system overview)
│   ├── ARCHITECTURE.md (technical design)
│   ├── ANALYSIS_PROMPT_FILES.md (deep dive)
│   │
│   ├── execute-task.prompt.md (auto-routing)
│   ├── start-task.prompt.md
│   ├── complete-task.prompt.md
│   ├── list-tasks.prompt.md
│   │
│   ├── create-parametric-model.prompt.md
│   ├── validate-3d-model.prompt.md
│   ├── setup-robot-simulation.prompt.md
│   ├── create-technical-documentation.prompt.md
│   ├── create-commit.prompt.md
│   └── optimize-chatmode.prompt.md
│
├── chatmodes/
│   ├── project-manager.chatmode.md
│   ├── 3d-modeling-expert.chatmode.md
│   ├── testing-simulation-expert.chatmode.md
│   ├── robotics-expert.chatmode.md
│   ├── documentation-expert.chatmode.md
│   ├── git-expert.chatmode.md
│   └── meta-expert.chatmode.md
│
├── scripts/
│   └── setup-workflow.sh (auto-setup)
│
├── AUTO_CHATMODE_SWITCHING.md (routing system)
├── PROMPT_FILES_IMPLEMENTATION.md (implementation details)
├── WORKFLOW_PERFORMANCE_ANALYSIS.md (metrics & optimization)
└── DEMO_WORKFLOW_PROGRESS.md (progress tracking)
```

---

**Last Updated**: 2025-10-17  
**Version**: 1.0  
**Status**: Production Ready ✅
