# Core Multi-Agent Prompts

Essential prompt files for multi-agent workflow with Archon.

## 🎯 The Essential 3

### 1. Execute Archon Task
```
Execute task abc-123
```
Automatically executes an Archon task with the right chatmode.

**File**: `execute-archon-task.prompt.md`

### 2. Delegate Work
```
Delegate creating API docs to @documentation-expert
```
Creates a properly structured delegation task in Archon.

**File**: `delegate-work.prompt.md`

### 3. Document Decision
```
Document the JWT authentication architecture for project auth-system
```
Creates structured documentation in Archon Documents (not .md files).

**File**: `document-decision.prompt.md`

---

## Quick Start

1. **Open GitHub Copilot Chat**
2. **Type** `#file:` and select one of the prompts above
3. **Follow the prompt** - it will guide you through the process

## When to Use Each

| Scenario | Use Prompt |
|----------|------------|
| You have a task ID to execute | `execute-archon-task.prompt.md` |
| Need to delegate work to specialist | `delegate-work.prompt.md` |
| Making a technical decision to document | `document-decision.prompt.md` |

## Examples

### Execute Task
```
User: Execute task 5a549bb6-5c65-4f0a-8507-1487337ecbef
Result: Task executed with appropriate chatmode, status updated
```

### Delegate Work
```
User: Delegate Git commit work to @git-expert
Result: Task created for git-expert with proper context
```

### Document Decision
```
User: Document the servo bracket design decisions
Result: Design document created in Archon with version snapshot
```

---

## Integration

These prompts work with:
- **Archon MCP Server** - Task and document management
- **Multi-agent instructions** - `.github/instructions/archon-multi-agent-workflow.instructions.md`
- **Chatmodes** - All specialist chatmodes use these patterns

## Benefits

✅ **Standardized workflow** - Everyone uses same patterns  
✅ **ARCHON-FIRST** - Respects task-driven development  
✅ **Documents-First** - Centralized knowledge in Archon  
✅ **Proper delegation** - Right work to right specialist  
✅ **Audit trail** - Everything tracked and versioned  

---

For more details, see:
- [Prompt Files INDEX](./INDEX.md)
- [Multi-Agent Workflow Instructions](../instructions/archon-multi-agent-workflow.instructions.md)
