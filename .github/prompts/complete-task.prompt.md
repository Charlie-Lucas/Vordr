---
description: "✅ Complete an Archon task and update status"
mode: "project-manager"
tools: ['archon/*', 'think']
---

# Complete Archon Task

Mark a task as complete (review or done) after execution.

## Usage

```
/complete-task
/complete-task: taskId=abc-123-def
/complete-task: taskId=abc-123-def, status=done
```

## Workflow

### Step 1: Identify Task

If `taskId` provided:
```typescript
find_tasks(task_id: "${input:taskId}")
```

If no `taskId`, find current "doing" task:
```typescript
find_tasks(filter_by: "status", filter_value: "doing")
```

### Step 2: Validate Completion

Check against acceptance criteria from task metadata:
```typescript
const criteria = task.metadata.acceptance_criteria;
// Verify all criteria met
```

### Step 3: Update Status

Default to "review" for peer validation:
```typescript
manage_task("update", {
  task_id: "${taskId}",
  status: "${input:status:review}"  // Default: review
})
```

Use "done" only if fully validated:
```typescript
manage_task("update", {
  task_id: "${taskId}",
  status: "done"
})
```

### Step 4: Record Completion Details

Update task metadata with completion info:
```typescript
manage_task("update", {
  task_id: "${taskId}",
  status: "review",
  metadata: {
    ...existing_metadata,
    completed_at: new Date().toISOString(),
    completed_by: current_chatmode,
    output_files: [...],
    validation_passed: true
  }
})
```

## Completion Checklist

Before marking complete, verify:

- [ ] **Requirements met**: All task requirements completed
- [ ] **Acceptance criteria**: Criteria from metadata validated
- [ ] **Tests passing**: If applicable, tests pass
- [ ] **Documentation updated**: If applicable
- [ ] **Files committed**: Changes saved to repository
- [ ] **No errors**: No linting/compilation errors

## Example Usage

### Example 1: Complete to Review

```
User: /complete-task

AI checks current "doing" task:
Task: Design SG90 servo bracket

Acceptance criteria:
✅ Parametric design created
✅ Mounting holes for SG90
✅ Exported to STEP, STL, URDF
✅ Tests added

✅ Task Completed

Task: Design SG90 servo bracket
Status: doing → review

Output files:
- artifacts/servo_bracket_sg90/servo_bracket_sg90.step
- artifacts/servo_bracket_sg90/servo_bracket_sg90.stl
- artifacts/servo_bracket_sg90/servo_bracket_sg90.urdf
- tests/unit/test_servo_bracket.py

Next: Task ready for review. Another team member can validate.
```

### Example 2: Complete to Done (Validated)

```
User: /complete-task: taskId=abc-123, status=done

AI:
✅ Task Completed and Validated

Task: Design SG90 servo bracket
Status: doing → done

All acceptance criteria met and validated.
Task fully complete.

Next available tasks:
- Create wheel component
- Add integration tests
```

## Status Transition

```
todo → doing → review → done
           ↓
         (back to doing if changes needed)
```

## Integration

Works with:
- `/start-task` - Start before completing
- `/execute-task` - Execute before completing
- `/list-tasks` - See completed tasks

## Best Practices

1. **Use "review" by default** - Let others validate
2. **Check acceptance criteria** - Don't skip validation
3. **Record output files** - Document what was created
4. **Update metadata** - Completion details helpful for tracking

## References

- [Start Task](./start-task.prompt.md)
- [Execute Task](./execute-task.prompt.md)
- [Archon Workflow](../../instructions/archon-workflow.instructions.md)
