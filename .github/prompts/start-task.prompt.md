---
description: "🚀 Start an Archon task and prepare for execution"
mode: "project-manager"
tools: ['archon/*', 'think']
---

# Start Archon Task

Mark a task as "doing" and prepare it for execution with the appropriate chatmode.

## Usage

```
/start-task
/start-task: taskId=abc-123-def
```

## Workflow

### Step 1: Identify Task

If `taskId` provided:
```typescript
find_tasks(task_id: "${input:taskId}")
```

If no `taskId`, show available tasks:
```typescript
find_tasks(filter_by: "status", filter_value: "todo")
```

### Step 2: Mark as Doing

```typescript
manage_task("update", {
  task_id: "${taskId}",
  status: "doing"
})
```

### Step 3: Prepare Execution Context

Extract from task:
- `title`: What to accomplish
- `description`: Detailed requirements
- `feature`: Feature grouping
- `metadata.suggested_chatmode`: Which expert to use
- `metadata.acceptance_criteria`: How to verify completion
- `metadata.required_tools`: Tools needed

### Step 4: Provide Execution Instructions

```markdown
✅ Task Started

**Task**: {title}
**Status**: doing
**Assigned to**: {assignee}

**Description**:
{description}

**Recommended Chatmode**: @{suggested_chatmode}

**Next Steps**:
1. Switch to @{suggested_chatmode}
2. Execute the task requirements
3. Validate against acceptance criteria
4. Update status to "review" when complete

**Use this prompt to execute**:
/execute-task
```

## Example Usage

### Example 1: Start Specific Task

```
User: /start-task: taskId=41f0f18c-e2c0-4fd4-8a26-35e5e0a52377

AI:
✅ Task Started

Task: Design SG90 servo bracket
Status: doing → todo
Feature: servo-bracket

Description:
Create parametric CadQuery model with configurable dimensions

Recommended Chatmode: @3d-modeling

Next: Switch to @3d-modeling and execute the task
```

### Example 2: Browse Available Tasks

```
User: /start-task

AI:
📋 Available Tasks (todo):

1. Task: Design SG90 servo bracket
   Feature: servo-bracket
   Chatmode: @3d-modeling
   
2. Task: Create test suite
   Feature: testing
   Chatmode: @testing-simulation

3. Task: Update documentation
   Feature: docs
   Chatmode: @documentation

Which task would you like to start? (provide task ID)
```

## Integration

This prompt works with:
- `/execute-task` - Execute after starting
- `/complete-task` - Complete after execution
- `/list-tasks` - Browse available tasks

## References

- [Execute Task](./execute-task.prompt.md)
- [Complete Task](./complete-task.prompt.md)
- [Archon Workflow](../../instructions/archon-workflow.instructions.md)
