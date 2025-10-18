# 🤖 Multi-Agent System Guide

**Transformez GitHub Copilot + Archon en plateforme multi-agents collaborative - SANS modifier Archon!**

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Agents](#agents)
4. [Quick Start](#quick-start)
5. [Workflows](#workflows)
6. [Demo: Robot Gripper](#demo-robot-gripper)
7. [Advanced Usage](#advanced-usage)
8. [Best Practices](#best-practices)
9. [Files Structure](#files-structure)
10. [Troubleshooting](#troubleshooting)

---

## Overview

### What Is This?

Un **système multi-agents intelligent** où:
- Chaque chatmode = un agent spécialisé
- Les tâches Archon = système de coordination
- Le champ `assignee` = routing intelligent
- Les metadata JSONB = communication inter-agents

### Key Principle

**Un agent = Un chatmode + Un nom d'assignee**

Le champ `assignee` existant d'Archon devient le routing intelligent des tâches!

### Architecture Overview

```
User Request
     ↓
META Agent (@project-manager) ← Orchestrateur
     ↓
     ├─→ 3D Modeler (@3d-modeling-expert)
     ├─→ Test Engineer (@testing-simulation-expert)
     ├─→ Robotics Engineer (@robotics-expert)
     ├─→ Documentation Expert (@documentation-expert)
     ├─→ Git Expert (@git-expert)
     └─→ [Future agents...]
     
Tous coordonnés via Archon MCP Tasks (Supabase)
```

---

## Architecture

### Core Components

#### 1. Chatmodes (Agent Definitions)

Chaque chatmode définit:
- **Expertise domain**: 3D modeling, testing, robotics, etc.
- **Tool access**: Quels outils MCP l'agent peut utiliser
- **Prompt workflows**: Automated task checking and execution

#### 2. Agent Identity

Chaque agent a **deux identités**:

```yaml
Technical Role: "3D Modeling Expert"  # Chatmode description
Agent Name: "3d-modeler"              # Valeur dans assignee field
```

#### 3. Task Routing

```typescript
manage_task("create", {
  title: "Design servo bracket",
  assignee: "3d-modeler",  // ← Routes to appropriate agent
  metadata: {
    suggested_chatmode: "3d-modeling-expert",  // ← Which chatmode to invoke
    required_tools: "modeling_3d"
  }
})
```

#### 4. Communication Protocol

Agents communicate via **metadata JSONB**:

```json
{
  "metadata": {
    "created_by": "project-manager",
    "execution_context": {
      "knowledge_sources": ["cadquery-docs"],
      "special_requirements": ["M3 holes", "SG90 servo"]
    },
    "output": {
      "files_created": ["servo_bracket.step", "servo_bracket.stl"],
      "validation": {"passed": true, "tests_run": 5}
    },
    "next_agent": {
      "assignee": "test-engineer",
      "task_context": "Validate bracket geometry"
    }
  }
}
```

---

## Agents

### META Agent: Project Manager

**Chatmode**: `@project-manager`  
**Assignee Value**: `project-manager`  
**Role**: Orchestrateur et coordinateur

**Capabilities**:
- Analyzes user requests
- Decomposes into specialized tasks
- Assigns to appropriate agents
- Monitors progress
- Manages dependencies
- Escalates blockers

**When to use**: Complex features, project planning, coordination

---

### Specialized Agents

| Agent | Chatmode | Assignee | Specialization |
|-------|----------|----------|----------------|
| **3D Modeler** | `@3d-modeling-expert` | `3d-modeler` | CAD modeling, geometry, STEP/STL/URDF export |
| **Test Engineer** | `@testing-simulation-expert` | `test-engineer` | Unit tests, property tests, validation, QA |
| **Robotics Engineer** | `@robotics-expert` | `robotics-engineer` | Kinematics, simulation, URDF, control |
| **Documentation Expert** | `@documentation-expert` | `documentation-expert` | Technical writing, SSOT, coherence |
| **Git Expert** | `@git-expert` | `git-expert` | Commits, branching, PRs, reviews |
| **Meta Expert** | `@meta-expert` | `meta-expert` | Framework optimization, workflow analysis |

---

## Quick Start

### Scenario 1: Complex Feature with META

```typescript
// Invoke META agent
@project-manager

User: "I need a servo bracket for SG90 with complete tests"

// META analyzes and decomposes
META:
  "I'll break this down into 2 tasks:
  
  1. Design servo bracket (assigned to 3d-modeler)
  2. Validate geometry and create tests (assigned to test-engineer)
  
  Creating tasks..."
  
  [Uses manage_task to create tasks in Archon]
  
  "Tasks created! Agents can now execute them."
```

### Scenario 2: Agent Executes Tasks

```typescript
// Invoke 3D Modeler agent
@3d-modeling-expert

// Agent automatically checks for assigned tasks
3D-Modeler:
  "Checking my assigned tasks..."
  
  [Executes: find_tasks(filter_by="assignee", filter_value="3d-modeler")]
  
  "I have 1 task: 'Design SG90 servo bracket' (Priority 100)"
  
  "Starting work..."
  [Creates CadQuery parametric model]
  [Validates geometry]
  [Exports STEP, STL, URDF]
  
  "Task complete! ✅
  Files created:
  - artifacts/servo_bracket_sg90.step
  - artifacts/servo_bracket_sg90.stl
  - artifacts/servo_bracket_sg90/servo_bracket_sg90.urdf
  
  Validation: ✅ All dimensions correct
  Exports: ✅ All formats successful"
  
  [Updates task status to "done" with metadata]
```

### Scenario 3: Agent Creates Subtasks

```typescript
@testing-simulation-expert

Test-Engineer:
  "Checking my tasks..."
  
  [Finds: Validate servo bracket geometry]
  [Checks dependency: Design task is DONE ✅]
  
  "Main task is complex. Breaking it down into:
  1. Unit tests for bracket dimensions
  2. Property tests for parametric values
  3. Integration test for URDF structure"
  
  [Creates 3 subtasks, all assigned to test-engineer]
  
  "Subtasks created. Executing sequentially..."
```

---

## Workflows

### Pattern 1: Linear Workflow

```
Design → Validate → Document → Deploy
(3d-modeler → test-engineer → documentation-expert → user)
```

**Example**:
```typescript
Task 1: Design component (3d-modeler)
  ↓ (dependency)
Task 2: Create tests (test-engineer)
  ↓ (dependency)
Task 3: Document usage (documentation-expert)
```

### Pattern 2: Parallel Workflow

```
        ┌─→ Frontend (frontend-dev)
Design ─┼─→ Backend (backend-dev)
        └─→ Database (db-expert)
             ↓ (all complete)
           Testing (test-engineer)
```

### Pattern 3: Hierarchical Workflow

```
User Request
    ↓
META decomposes
    ├─→ Feature A (agent-1)
    │    ├─→ Subtask A1 (agent-1)
    │    └─→ Subtask A2 (agent-1)
    └─→ Feature B (agent-2)
         ├─→ Subtask B1 (agent-2)
         └─→ Subtask B2 (agent-3)  ← Can delegate to other agents
```

---

## Demo: Robot Gripper

### User Request

```typescript
@project-manager

User: "Create a 3-finger robot gripper with:
- Parametric finger design
- Configurable grip width
- URDF for simulation
- Complete test suite"
```

### META Decomposition

```typescript
META creates 6 tasks:

1. Design gripper base (3d-modeler) - Priority 100
2. Design finger mechanism (3d-modeler) - Priority 95
3. Create parametric configs (3d-modeler) - Priority 90
4. Generate URDF (robotics-engineer) - Priority 85
5. Unit tests (test-engineer) - Priority 80
6. Integration tests (test-engineer) - Priority 75
```

### Execution Flow

```
3D Modeler executes Tasks 1-3:
├─ Creates gripper_base.py (CadQuery)
├─ Creates gripper_finger.py (parametric)
├─ Exports STEP/STL for all components
└─ Updates metadata with dimensions

Robotics Engineer executes Task 4:
├─ Reads 3D models from metadata
├─ Generates URDF structure
├─ Adds joints and limits
└─ Validates in PyBullet

Test Engineer executes Tasks 5-6:
├─ Creates 8 unit tests (geometry validation)
├─ Creates 5 property tests (parametric ranges)
├─ Creates 5 integration tests (URDF loading)
└─ Achieves 89% code coverage

Result:
✅ 9 tasks completed
✅ 18 tests (all passing)
✅ 12 files generated
✅ 89% coverage
✅ Full traceability in Archon
```

---

## Advanced Usage

### Cross-Agent Coordination

Agents can coordinate via metadata:

```typescript
// 3D Modeler completes and signals next agent
manage_task("update", {
  task_id: "...",
  status: "done",
  metadata: {
    output: {
      files: ["bracket.step"],
      dimensions: {"width": 20, "height": 30}
    },
    next_steps: {
      agent: "test-engineer",
      validation_required: ["dimension_accuracy", "m3_hole_position"]
    }
  }
})

// Test Engineer reads metadata and executes
find_tasks(assignee="test-engineer")
// Reads previous task metadata
// Creates targeted validation tests
```

### Dynamic Reassignment

```typescript
// Agent encounters blocker
@3d-modeling-expert

"Task requires URDF expertise. Reassigning to robotics-engineer..."

manage_task("update", {
  task_id: "...",
  assignee: "robotics-engineer",  // ← Reassign
  metadata: {
    reassignment_reason: "URDF generation requires kinematics expertise",
    context_from_3d_modeler: {
      models_created: ["base.step", "finger.step"]
    }
  }
})
```

### Subtask Creation Pattern

```typescript
// Complex task → Agent creates subtasks
manage_task("create", {
  parent_task_id: "main-task-id",
  title: "Subtask 1: Validate dimensions",
  assignee: "test-engineer",
  task_order: 50,
  metadata: {
    created_by: "test-engineer",
    parent_context: "Full integration test suite"
  }
})
```

---

## Best Practices

### For Users

1. ✅ Use `@project-manager` for complex features
2. ✅ Invoke agents directly for simple tasks
3. ✅ Provide clear acceptance criteria
4. ✅ Check progress via META or Archon UI

### For Agents

1. ✅ **ALWAYS** check assigned tasks on startup
2. ✅ Enrich metadata with detailed output
3. ✅ Create subtasks if task > 4 hours
4. ✅ Escalate blockers to META quickly
5. ✅ Use `feature` field to group related tasks
6. ✅ Update status frequently (todo → doing → review → done)

### For META

1. ✅ Decompose into 30min - 4h tasks
2. ✅ Assign to correct specialist
3. ✅ Define dependencies clearly
4. ✅ Provide context in `agent_context` metadata
5. ✅ Monitor but don't micromanage
6. ✅ Use priority system (task_order)

### Metadata Standards

```typescript
{
  "metadata": {
    // WHO created the task
    "created_by": "project-manager",
    
    // WHAT the agent needs
    "execution_context": {
      "knowledge_sources": ["docs-url"],
      "special_requirements": ["constraint-1"]
    },
    
    // HOW to execute
    "suggested_chatmode": "3d-modeling-expert",
    "required_tools": "modeling_3d",
    
    // WHAT was produced
    "output": {
      "files_created": ["file1.step"],
      "validation": {"passed": true}
    },
    
    // WHAT's next
    "next_steps": {
      "agent": "test-engineer",
      "task_context": "Validate output"
    }
  }
}
```

---

## Files Structure

### Created for Multi-Agent System

```
.github/
├── chatmodes/                          # Agent definitions
│   ├── project-manager.chatmode.md     # META orchestrator
│   ├── 3d-modeling-expert.chatmode.md
│   ├── testing-simulation-expert.chatmode.md
│   ├── robotics-expert.chatmode.md
│   ├── documentation-expert.chatmode.md
│   ├── git-expert.chatmode.md
│   └── meta-expert.chatmode.md
│
├── prompts/                            # Agent workflows
│   ├── execute-task.prompt.md          # Auto task executor
│   ├── start-task.prompt.md
│   ├── complete-task.prompt.md
│   ├── list-tasks.prompt.md
│   ├── create-parametric-model.prompt.md
│   ├── validate-3d-model.prompt.md
│   └── ...
│
├── instructions/                       # Integration rules
│   ├── archon-workflow.instructions.md
│   └── archon-workflow-integration.instructions.md
│
└── MULTI_AGENT.md                      # This guide (SSOT)
```

---

## Troubleshooting

### Agent not finding tasks

**Problem**: Agent says "No tasks assigned to me"

**Solution**:
```typescript
// Verify assignee value matches
find_tasks(filter_by="assignee", filter_value="3d-modeler")

// Check task was created with correct assignee
manage_task("create", {
  assignee: "3d-modeler"  // ← Must match agent's identity
})
```

### Task stuck in "doing" status

**Problem**: Task marked "doing" but not completed

**Solution**:
```typescript
// Agent should update status
manage_task("update", {
  task_id: "...",
  status: "review"  // or "done"
})

// Or META can reassign
manage_task("update", {
  task_id: "...",
  status: "todo",
  assignee: "another-agent"
})
```

### Dependencies not working

**Problem**: Agent starts before dependency complete

**Solution**:
```typescript
// Use task_order for priority
manage_task("create", {
  title: "Task A",
  task_order: 100  // Higher = executes first
})

manage_task("create", {
  title: "Task B (depends on A)",
  task_order: 90,  // Lower = executes after
  metadata: {
    depends_on: ["task-a-id"]
  }
})

// Agent checks dependency status before starting
```

---

## Advantages

### ✅ No Archon Modifications Required

- Uses existing `assignee` field
- Uses existing `metadata` JSONB
- Uses existing MCP tools
- Zero database migrations!

### ✅ Scalable

- Add agent = create new chatmode
- No limit on number of agents
- Agents are decoupled
- Parallel execution supported

### ✅ Flexible

- Agents create subtasks
- Dynamic reassignment
- Parallel AND sequential workflows
- Cross-agent coordination

### ✅ Traceable

- Full history in metadata
- Progress visible in Archon UI
- Dependencies tracked
- Performance metrics available

---

## Next Steps

### Immediate

1. ✅ Create project in Archon
2. ✅ Invoke `@project-manager` with request
3. ✅ Let agents execute tasks
4. ✅ Monitor in Archon UI

### Short Term

- [ ] Test with real Vordr project
- [ ] Refine agent workflows
- [ ] Collect performance metrics
- [ ] Document lessons learned

### Long Term

- [ ] Auto-assignment with ML
- [ ] Agent performance dashboards
- [ ] Workflow templates library
- [ ] GitHub Projects integration

---

## Conclusion

🎉 **You now have a complete multi-agent system!**

**Without modifying Archon**, just by intelligently using:
- The `assignee` field
- JSONB metadata
- Existing MCP tools
- Copilot chatmodes
- Custom prompts

**Result**: A platform where specialized agents collaborate naturally to build complex features.

🚀 **Ready to start?** Create a project in Archon and invoke `@project-manager`!

---

**Documentation**: This is the SSOT (Single Source of Truth) for the multi-agent system.  
**Last Updated**: 2025-10-18  
**Consolidated from**: MULTI_AGENT_SUMMARY.md, MULTI_AGENT_README.md, MULTI_AGENT_WORKFLOW.md, DEMO_MULTI_AGENT.md
