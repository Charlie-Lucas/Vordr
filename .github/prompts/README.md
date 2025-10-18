# Prompt Files - Vordr Multi-Agent Framework

**Version**: 1.0  
**Date**: 17 octobre 2025  
**Status**: Production Ready

This directory contains reusable **Prompt Files** for the Vordr multi-agent framework. These prompts enable intelligent task execution with automatic chatmode switching.

---

## 🚀 Quick Start

### Enable Prompt Files in VS Code

1. Open VS Code settings
2. Enable `chat.promptFiles` setting
3. Prompts will be available in chat with `/` prefix

### Execute a Task

```
/execute-task
```

This will:
1. Find your current task in Archon
2. Analyze task metadata
3. Suggest appropriate chatmode switch
4. Guide you through execution

---

## 📁 Directory Structure

```
.github/prompts/
├── README.md              # This file
├── ANALYSIS_PROMPT_FILES.md   # Analysis of VS Code Prompt Files
├── ARCHITECTURE.md        # Architecture documentation
│
├── execute-task.prompt.md    # ⭐ Main execution prompt
├── start-task.prompt.md      # Start a task
├── complete-task.prompt.md   # Complete a task
├── list-tasks.prompt.md      # Browse tasks
│
├── workflows/             # Multi-step workflow prompts
│   └── (coming soon)
│
├── generators/            # Component generation prompts
│   └── (coming soon)
│
└── _templates/            # Reusable templates
    └── (coming soon)
```

---

## 🎯 Available Prompts

### Task Management (archon/)

| Prompt | Usage | Description |
|--------|-------|-------------|
| `/execute-task` | Execute current task | Auto-switches to appropriate chatmode |
| `/start-task` | Start a todo task | Marks task as "doing" |
| `/complete-task` | Complete current task | Marks as "review" or "done" |
| `/list-tasks` | Browse tasks | Filter by status, feature, assignee |

---

## 💡 How Automatic Chatmode Switching Works

### The Magic: Task Metadata

Every Archon task contains metadata like:

```json
{
  "suggested_chatmode": "3d-modeling-expert",
  "required_tools": ["modeling_3d"],
  "required_skills": ["cad", "geometry", "urdf"],
  "acceptance_criteria": "Bracket fits SG90 servo, exports to all formats"
}
```

### Execution Flow

```
1. User: /execute-task
   ↓
2. Prompt reads Archon task metadata
   ↓
3. Identifies suggested_chatmode: "3d-modeling-expert"
   ↓
4. Instructs user: "Switch to @3d-modeling-expert"
   ↓
5. User switches chatmode
   ↓
6. AI executes with 3D modeling expertise
   ↓
7. Updates task status when complete
```

### Chatmode Routing Table

| Suggested Chatmode | Expert | Domain |
|-------------------|--------|--------|
| `3d-modeling-expert` | @3d-modeling-expert | CAD, parametric design, URDF |
| `testing-simulation-expert` | @testing-simulation-expert | Testing, validation |
| `robotics-expert` | @robotics-expert | Kinematics, simulation |
| `documentation-expert` | @documentation-expert | Technical writing |
| `git-expert` | @git-expert | Git workflow, commits, PRs |
| `meta-expert` | @meta-expert | Configuration, chatmodes |
| `project-manager` | @project-manager | Task coordination |

---

## 📖 Usage Examples

### Example 1: Execute 3D Modeling Task

```bash
# 1. User invokes prompt
/execute-task

# 2. Prompt analyzes current task
Task: Design SG90 servo bracket
Suggested chatmode: @3d-modeling-expert

# 3. User switches
@3d-modeling-expert

# 4. AI executes with expertise
- Creates parametric CadQuery model
- Validates geometry
- Exports to STEP, STL, URDF
- Updates task status
```

### Example 2: Browse and Start Task

```bash
# 1. List available tasks
/list-tasks: status=todo

# Shows:
# - Task A: Design wheel (3d-modeling)
# - Task B: Create tests (testing)
# - Task C: Update docs (documentation)

# 2. Start specific task
/start-task: taskId=abc-123

# Marks as "doing" and suggests chatmode

# 3. Execute
/execute-task
```

### Example 3: Complete Task

```bash
# After finishing work
/complete-task

# Validates:
# ✅ Requirements met
# ✅ Acceptance criteria passed
# ✅ Files created
# ✅ Tests passing

# Marks as "review"
```

---

## 🔧 Advanced Usage

### Variables in Prompts

Prompts support variables:

```markdown
${input:taskId}          # User input parameter
${workspaceFolder}       # Current workspace path
${file}                  # Current file
${selection}             # Selected text
```

Example:
```
/start-task: taskId=abc-123-def
```

### Composing Prompts

Prompts can reference other prompts:

```markdown
# In execute-task.prompt.md
After execution, use:
[Complete Task](./complete-task.prompt.md)
```

### Custom Filters

```bash
# By feature
/list-tasks: feature=servo-bracket

# By assignee
/list-tasks: assignee=meta-expert

# By status
/list-tasks: status=doing
```

---

## 🎨 Creating New Prompts

### Template Structure

```markdown
---
description: "Short description"
mode: "agent"  # or chatmode name
tools: ['archon/*', 'edit', 'search']
---

# Prompt Title

Description of what this prompt does.

## Usage

\`\`\`
/prompt-name
/prompt-name: param=value
\`\`\`

## Workflow

1. Step 1
2. Step 2
3. Step 3

## Examples

...
```

### Naming Convention

```
{verb}-{noun}.prompt.md

Examples:
- execute-task.prompt.md
- create-bracket.prompt.md
- review-code.prompt.md
- validate-export.prompt.md
```

### Storage Location

- **Archon integration**: `archon/`
- **Workflows**: `workflows/`
- **Generators**: `generators/`
- **Reviews**: `reviews/`
- **Templates**: `_templates/`

---

## 🔗 Integration with Chatmodes

### Chatmode Reference in Prompts

Prompts specify which chatmode to use:

```yaml
---
mode: "3d-modeling-expert"
---
```

Or dynamically based on task metadata:

```markdown
Switch to: @${task.metadata.suggested_chatmode}
```

### Tool Inheritance

Tools are inherited in this order:
1. Tools in prompt file (highest priority)
2. Tools from referenced chatmode
3. Default tools for mode

---

## 📊 Task Status Flow

```
todo
  ↓ /start-task
doing
  ↓ /execute-task (with chatmode switch)
review
  ↓ /complete-task
done
```

---

## 🏗️ Workflow Patterns

### Pattern 1: Simple Task Execution

```
/list-tasks → /start-task → /execute-task → /complete-task
```

### Pattern 2: Multi-Chatmode Task

```
/execute-task
  → Switch to @3d-modeling-expert (design)
  → Switch to @testing-simulation-expert (tests)
  → Switch to @documentation-expert (docs)
/complete-task
```

### Pattern 3: Feature Development

```
/list-tasks: feature=robot-arm
  → Multiple related tasks
  → Execute each with appropriate chatmode
  → Complete feature
```

---

## 🎓 Best Practices

### 1. Always Read Task Metadata

Before executing, check:
- `suggested_chatmode`
- `acceptance_criteria`
- `required_tools`

### 2. Use Appropriate Chatmode

Don't skip the chatmode switch - each expert has specialized tools and knowledge.

### 3. Update Task Status

Keep Archon up to date:
- `todo` → `doing` when starting
- `doing` → `review` when complete
- `review` → `done` after validation

### 4. Validate Completion

Check acceptance criteria before marking complete.

### 5. Document Output

Record what was created in task metadata.

---

## 📚 Related Documentation

- [ANALYSIS_PROMPT_FILES.md](./ANALYSIS_PROMPT_FILES.md) - Deep dive into Prompt Files
- [ARCHITECTURE.md](./ARCHITECTURE.md) - Architecture and design decisions
- [Archon Workflow Instructions](../instructions/archon-workflow.instructions.md)
- [Archon Integration](../instructions/archon-workflow-integration.instructions.md)
- [Available Chatmodes](../chatmodes/)

---

## 🚀 Next Steps

1. **Try the prompts**: Use `/list-tasks` to see available work
2. **Execute a task**: Use `/execute-task` with automatic chatmode switching
3. **Create custom prompts**: Follow the templates for your own workflows
4. **Explore chatmodes**: See available experts in `..chatmodes/`

---

## 🤝 Contributing

To add new prompts:

1. Create `.prompt.md` file in appropriate directory
2. Follow naming convention: `{verb}-{noun}.prompt.md`
3. Include YAML frontmatter with description, mode, tools
4. Document usage, workflow, and examples
5. Update this README with the new prompt

---

## 📝 Changelog

### v1.0 - 2025-10-17

- ✅ Initial prompt files structure
- ✅ Archon task management prompts
- ✅ Automatic chatmode switching
- ✅ Task execution workflow
- ✅ Documentation complete

---

**Happy prompting! 🎉**

For questions or issues, see the main project documentation or create an issue in the repository.
