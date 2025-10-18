---
description: "🎯 Execute Archon task with automatic chatmode switching"
mode: "agent"
tools: ['archon/*', 'edit', 'search', 'new', 'runCommands', 'think']
---

# Execute Archon Task with Auto-Switch

This prompt automatically switches to the appropriate chatmode based on Archon task metadata and executes the task.

## Usage

```
/execute-task
```

The prompt will:
1. Find your current "doing" task in Archon
2. Read the task metadata
3. Switch to the suggested chatmode
4. Execute with appropriate expertise
5. Update task status

## Workflow

### Step 1: Get Current Task

First, retrieve the task currently in "doing" status or prompt for task ID:

```typescript
// Find current task
find_tasks(filter_by: "status", filter_value: "doing")
```

### Step 2: Analyze Task Metadata

Read the task metadata to determine execution strategy:

```json
{
  "suggested_chatmode": "3d-modeling",
  "required_tools": ["modeling_3d"],
  "required_skills": ["cad", "geometry", "urdf"],
  "acceptance_criteria": "Bracket fits SG90 servo, exports to all formats",
  "user_request": "Create servo bracket with tests"
}
```

### Step 3: Route to Appropriate Chatmode

Based on `suggested_chatmode` metadata, switch to the right expert:

| Suggested Chatmode | Expert to Use | Domain |
|-------------------|---------------|---------|
| `3d-modeling` | @3d-modeling | CAD, parametric design, URDF |
| `testing-simulation` | @testing-simulation | Testing, validation, simulation |
| `robotics` | @robotics | Kinematics, control, simulation |
| `documentation` | @documentation | Technical writing, coherence |
| `git` | @git | Git workflow, commits, PRs |
| `meta` | @meta | Configuration, workflow, chatmodes |
| `project-manager` | @project-manager | Coordination, planning |

### Step 4: Execute with Expertise

**Tell the user to switch to the appropriate chatmode**:

```markdown
📍 **Chatmode Switch Required**

To execute this task properly, switch to the appropriate chatmode:

**→ Type: `@{suggested_chatmode}`** in the chat

---

**Task**: {task_title}  
**Description**: {task_description}  
**Required Skills**: {required_skills}  
**Acceptance Criteria**: {acceptance_criteria}

---

**Quick Chatmode Reference**:
- 3D Modeling → `@3d-modeling`
- Testing/Validation → `@testing-simulation`
- Robot Simulation → `@robotics`
- Documentation → `@documentation`
- Git/Commits → `@git`
- Config/Workflow → `@meta`
- Task Coordination → `@project-manager`

Once switched, the chatmode will execute the task with appropriate expertise.
```

### Step 5: Update Task Status

After completion:

```typescript
manage_task("update", {
  task_id: "{task_id}",
  status: "review"  // or "done" if fully validated
})
```

## Example Execution Flow

### Example 1: 3D Modeling Task

```
User: /execute-task

AI reads task:
  - Title: "Design SG90 servo bracket"
  - suggested_chatmode: "3d-modeling"

AI response:
  📍 Please switch to @3d-modeling to execute this task.
  
  Task: Design SG90 servo bracket
  Required: Create parametric CadQuery model with mounting holes

User switches to @3d-modeling

AI (now as 3d-modeling):
  - Creates parametric bracket design
  - Validates geometry
  - Exports to STEP, STL, URDF
  - Updates task status to "review"
```

### Example 2: Documentation Task

```
User: /execute-task

AI reads task:
  - Title: "Document framework architecture"
  - suggested_chatmode: "documentation"

AI response:
  📍 Please switch to @documentation to execute this task.

User switches to @documentation

AI (now as documentation):
  - Checks existing documentation for redundancy
  - Creates coherent architecture document
  - Cross-references related docs
  - Updates task status
```

## Smart Routing Logic

If no `suggested_chatmode` in metadata, analyze task content:

```typescript
// Analyze task title and description for keywords
const keywords = {
  "3d-modeling": ["model", "bracket", "wheel", "CAD", "URDF", "STEP", "STL"],
  "testing": ["test", "validate", "coverage", "property-based"],
  "robotics": ["simulation", "kinematics", "control", "gazebo"],
  "documentation": ["document", "README", "guide", "architecture"],
  "git": ["commit", "PR", "branch", "merge", "git"]
}

// Match keywords to determine chatmode
```

## Integration with Other Prompts

This prompt can be called from:

- User chat input: `/execute-task`
- Other prompts: Reference this for task execution pattern
- Workflows: Part of larger multi-step processes

## Task Status Flow

```
todo → (execute-task) → doing → (work completed) → review → (validated) → done
```

## Error Handling

**No current task**:
```
⚠️ No task currently in "doing" status.

Available tasks:
- Task #123: Design servo bracket (todo)
- Task #456: Create tests (todo)

Which task would you like to execute?
```

**Missing metadata**:
```
⚠️ Task metadata incomplete. Using default routing based on task description.

Analyzing: "{task_title}"
Suggested: @{inferred_chatmode}
```

**Unsupported chatmode**:
```
⚠️ Suggested chatmode "{chatmode}" not recognized.

Available chatmodes:
- @3d-modeling
- @testing-simulation
- @robotics
- @documentation
- @git
- @meta
- @project-manager

Please specify which chatmode to use.
```

## Best Practices

1. **Always read task metadata first** - Don't assume chatmode
2. **Explicit switch instructions** - Tell user to switch to appropriate chatmode
3. **Preserve context** - Include task details when switching
4. **Update status** - Always update Archon task status
5. **Validate completion** - Check acceptance criteria before marking "done"

## Advanced Features

### Multi-Chatmode Tasks

Some tasks require multiple chatmodes:

```markdown
Task: "Create servo bracket with tests"

Execution plan:
1. Switch to @3d-modeling
   - Create bracket design
   - Export formats

2. Switch to @testing-simulation  
   - Create geometry tests
   - Validate exports

3. Switch to @documentation
   - Update component documentation
```

### Parallel Task Execution

For independent tasks:

```markdown
Available tasks (all ready to execute):
- Task #123: Design bracket → @3d-modeling
- Task #456: Write tests → @testing-simulation
- Task #789: Update docs → @documentation

Choose which task to execute first, or delegate to appropriate agents.
```

## References

- [Archon Workflow Instructions](../../instructions/archon-workflow.instructions.md)
- [Chatmode Integration](../../instructions/archon-workflow-integration.instructions.md)
- [Available Chatmodes](../../chatmodes/)

---

**Remember**: This prompt enables **intelligent task routing** - automatically matching tasks to the right expertise!
