# Delegate Work

Delegate work to another chatmode by creating an Archon task.

## Purpose

This prompt helps you properly delegate work when:
- Task requires expertise outside your domain
- Work needs specialist tools you don't have
- Multi-domain work needs coordination

## Usage

```
Delegate [description of work] to @[chatmode]
```

## Workflow

### 1. Identify Right Chatmode

Choose the appropriate specialist:

| Work Type | Delegate To |
|-----------|-------------|
| Documentation | `documentation` |
| Git operations | `git` |
| 3D modeling | `3d-modeling` |
| Testing/QA | `testing-simulation` |
| Robotics | `robotics` |
| Configuration | `meta` |
| Coordination | `project-manager` |

### 2. Create Delegation Task

```typescript
manage_task("create", {
  project_id: "<same-project-id>",
  title: "[Clear, actionable title]",
  description: `
Context: [Why this work is needed]
What: [Specific work to be done]
Acceptance Criteria: [How to know when done]
  `,
  assignee: "[target-chatmode]",
  task_order: 100,  // Set appropriate priority
  feature: "[same-feature-if-related]",
  metadata: {
    delegated_by: "[your-chatmode]",
    original_task: "<task-id-if-applicable>",
    delegation_reason: "[Why delegating]",
    user_request: "[Original user context]",
    completed_work: "[What you've done so far]",
    needed_next: "[What specialist must do]",
    acceptance_criteria: "[Clear success criteria]"
  }
})
```

### 3. Inform User

```
I've created task [task-id] for @[chatmode] to handle [work].
This requires [expertise/tools] that are outside my domain.
They'll be able to [what they'll do].
```

## Delegation Patterns

### Pattern 1: Simple Delegation

When work is entirely outside your domain:

```typescript
manage_task("create", {
  title: "Create API documentation",
  assignee: "documentation",
  description: "Document REST API endpoints with examples",
  metadata: {
    delegated_by: "backend",
    delegation_reason: "Documentation expertise needed"
  }
})
```

### Pattern 2: Sequential Work

When you complete part, delegate the rest:

```typescript
// 1. Update your task to "review"
manage_task("update", {
  task_id: "<your-task>",
  status: "review",
  metadata: {
    partial_completion: {
      completed: "Implemented feature",
      remaining_work: "Needs documentation"
    }
  }
})

// 2. Create follow-up task
manage_task("create", {
  title: "Document [feature]",
  assignee: "documentation",
  metadata: {
    follows: "<your-task-id>",
    completed_by: "[your-chatmode]"
  }
})
```

### Pattern 3: Coordinate Complex Work

When multiple domains involved:

```typescript
manage_task("create", {
  title: "Coordinate: [complex situation]",
  assignee: "project-manager",
  description: "Multi-domain work needs breakdown",
  metadata: {
    delegated_by: "[your-chatmode]",
    components: ["aspect-1", "aspect-2"],
    suggested_breakdown: "Your decomposition ideas"
  }
})
```

## Priority Guidelines

Set appropriate `task_order`:
- **200+**: Critical/urgent - blocking your work
- **100-199**: High priority - needed soon
- **50-99**: Normal workflow
- **1-49**: Low priority

## Example

```
Delegate creating API documentation to @documentation
```

Will create a task assigned to documentation with:
- Clear title and description
- Your chatmode as delegator
- Appropriate metadata
- User notification
