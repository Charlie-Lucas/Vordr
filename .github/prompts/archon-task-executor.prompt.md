---
description: "Auto-execute Archon tasks with appropriate chatmodes"
---

# Archon Task Executor

This prompt helps you automatically read pending tasks from Archon and execute them using the appropriate chatmode.

## Workflow

### 1. Check for Assigned Tasks

```typescript
// Check for tasks in todo status 
find_tasks(filter_by: "status", filter_value: "todo", per_page: 5)

// For each task, analyze metadata to determine execution approach
```

### 2. Select Appropriate Chatmode

Based on task metadata:

```typescript
// Read task metadata
{
  "suggested_chatmode": "3d-modeling",  // Use this chatmode
  "required_tools": "modeling_3d",             // Validate tools available
  "required_skills": ["cad", "geometry"],      // Confirm expertise match
  "user_request": "Create servo bracket"       // Original context
}
```

### 3. Execute with Context

```typescript
// Update task status to 'doing'
manage_task("update", {
  task_id: "<task-id>",
  status: "doing",
  metadata: {
    ...existing_metadata,
    execution_started: new Date().toISOString(),
    chatmode_used: "3d-modeling"
  }
})

// Switch to recommended chatmode and execute
// Use @chatmode-name to invoke the appropriate expert
```

### 4. Complete and Report

```typescript
// Mark task as done
manage_task("update", {
  task_id: "<task-id>", 
  status: "done",
  metadata: {
    ...existing_metadata,
    execution_completed: new Date().toISOString(),
    output_files: ["servo_bracket.step", "servo_bracket.stl"],
    validation_passed: true
  }
})
```

## Metadata Standards

### Required Fields

- `suggested_chatmode`: Which chatmode to use
- `required_tools`: Tool set needed (from TOOLS_CONFIG.md)
- `user_request`: Original user context

### Optional Fields

- `required_skills`: Skills validation
- `dependencies`: Prerequisites  
- `validation_criteria`: How to verify completion
- `estimated_effort`: Time estimate
- `priority_reason`: Why this priority

## Error Handling

### Missing Chatmode
- Fall back to general expertise
- Log warning in task metadata
- Request user clarification

### Tool Unavailability
- Check workspace configuration
- Install missing extensions if possible
- Mark task as blocked

### Execution Failure
- Mark task as 'todo' with error context
- Add failure details to metadata
- Suggest troubleshooting steps

## Usage

Invoke this workflow by:

1. **Manual**: Run this prompt to check and execute pending tasks
2. **Automated**: Set up VS Code task to run periodically
3. **Event-driven**: Trigger when new tasks are created

The workflow ensures tasks are executed with the right expertise and tools automatically.