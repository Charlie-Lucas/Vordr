# Execute Archon Task

Execute a task from Archon with the appropriate chatmode expertise.

## Purpose

This prompt automates the execution of Archon tasks by:
1. Reading task details and metadata
2. Switching to the suggested chatmode
3. Executing the work with proper context
4. Updating task status appropriately

## Usage

```
Use this prompt when you want to execute an Archon task automatically.
```

## Workflow

### 1. Get Task Details

First, retrieve the task to execute:

```typescript
find_tasks(task_id: "<task-id>")
```

### 2. Validate Task

Check before executing:
- **Status**: Must be "todo" or "doing"
- **Assignee**: Matches your chatmode identity
- **Priority**: Note task_order for importance
- **Dependencies**: Check `metadata.depends_on` are complete

### 3. Mark as In Progress

```typescript
manage_task("update", {
  task_id: "<task-id>",
  status: "doing",
  metadata: {
    ...existing_metadata,
    execution_started: new Date().toISOString(),
    chatmode_used: "<your-chatmode>"
  }
})
```

### 4. Execute Work

Based on `metadata.suggested_chatmode`, execute with appropriate expertise:

- **3d-modeling**: CAD modeling, STEP/STL export
- **documentation**: Technical writing, create Archon documents
- **git**: Commits, branches, PRs
- **testing-simulation**: Tests, validation
- **robotics**: URDF, kinematics, simulation
- **meta**: Configuration, chatmode optimization
- **project-manager**: Orchestration, task decomposition

### 5. Create Documents (if applicable)

For design decisions or documentation:

```typescript
manage_document("create", {
  project_id: "<project-id>",
  title: "Title from task context",
  document_type: "design|spec|guide|api|note",
  content: { /* structured decision/info */ },
  author: "<your-chatmode>"
})
```

### 6. Complete Task

```typescript
manage_task("update", {
  task_id: "<task-id>",
  status: "done",  // or "review" if validation needed
  metadata: {
    ...existing_metadata,
    execution_completed: new Date().toISOString(),
    output_files: ["file1.ext", "file2.ext"],
    output_documents: ["<doc-id>"],
    validation_passed: true
  }
})
```

## Error Handling

If task cannot be completed:

1. **Partial completion**: Set status to "review" with partial_completion metadata
2. **Blocker**: Create new task for the blocking issue
3. **Wrong expertise**: Delegate to correct chatmode (see delegate-work.prompt.md)

## Example

```
I want to execute Archon task abc-123
```

Will:
1. Get task details
2. Mark as "doing"  
3. Execute based on suggested_chatmode
4. Create documents if needed
5. Mark as "done" or "review"
