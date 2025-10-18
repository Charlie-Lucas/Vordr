---
description: "📋 List and browse Archon tasks"
mode: "project-manager"
tools: ['archon/*']
---

# List Archon Tasks

Browse available tasks filtered by status, feature, or assignee.

## Usage

```
/list-tasks
/list-tasks: status=todo
/list-tasks: feature=servo-bracket
/list-tasks: assignee=meta
```

## Filters

### By Status

```typescript
// Todo tasks (available to start)
find_tasks(filter_by: "status", filter_value: "todo")

// In progress (currently being worked on)
find_tasks(filter_by: "status", filter_value: "doing")

// Ready for review
find_tasks(filter_by: "status", filter_value: "review")

// Completed
find_tasks(filter_by: "status", filter_value: "done")
```

### By Feature

```typescript
find_tasks(project_id: "...", filter_by: "feature", filter_value: "servo-bracket")
```

### By Assignee

```typescript
find_tasks(filter_by: "assignee", filter_value: "meta")
```

## Output Format

```markdown
📋 Tasks ({status})

1. **Task Title**
   Feature: {feature}
   Assignee: {assignee}
   Chatmode: @{suggested_chatmode}
   Priority: {task_order}
   
   Description: {brief_description}
   
   Acceptance criteria: {criteria}

2. **Another Task**
   ...
```

## Example Usage

### Example 1: List Todo Tasks

```
User: /list-tasks: status=todo

AI:
📋 Available Tasks (3)

1. **Implement Prompt Files structure**
   Feature: prompt-files-integration
   Assignee: @meta
   Priority: 97
   
   Create directory structure and implement prompt files for each chatmode.
   
2. **Create test suite for brackets**
   Feature: testing
   Assignee: @testing-simulation
   Priority: 85
   
   Property-based tests for geometry validation.

3. **Document framework architecture**
   Feature: documentation
   Assignee: @documentation
   Priority: 79
   
   Create comprehensive architecture documentation.
```

### Example 2: List Tasks by Feature

```
User: /list-tasks: feature=servo-bracket

AI:
📋 Tasks in 'servo-bracket' (2)

✅ Done: Design SG90 servo bracket
⏳ Todo: Create geometry tests for bracket

Use /start-task to begin working on todo tasks.
```

## Quick Actions

After listing, provide quick action suggestions:

```markdown
**Quick Actions**:
- /start-task: taskId={first_todo_task_id}
- /execute-task (if task already "doing")
- /complete-task (if task in "review")
```

## Integration

Works with:
- `/start-task` - Start a listed task
- `/execute-task` - Execute a task
- `/complete-task` - Complete a task

## References

- [Start Task](./start-task.prompt.md)
- [Execute Task](./execute-task.prompt.md)
- [Archon Workflow](../../instructions/archon-workflow.instructions.md)
