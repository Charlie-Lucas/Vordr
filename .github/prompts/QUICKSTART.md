# 🚀 Quick Start: Automatic Chatmode Switching

**Get started with intelligent task execution in 5 minutes**

---

## Step 1: Enable Prompt Files (One-time setup)

### In VS Code:

1. Press `Ctrl+,` (or `Cmd+,` on Mac) to open Settings
2. Search for: `chat.promptFiles`
3. ✅ Enable the setting
4. Restart VS Code (optional but recommended)

---

## Step 2: See Available Tasks

In the Chat view, type:

```
/list-tasks
```

You'll see all available tasks with their suggested chatmodes:

```markdown
📋 Available Tasks (3)

1. **Design SG90 servo bracket**
   Chatmode: @3d-modeling-expert
   Feature: servo-bracket
   
2. **Create test suite**
   Chatmode: @testing-simulation-expert
   Feature: testing
   
3. **Update documentation**
   Chatmode: @documentation-expert
   Feature: docs
```

---

## Step 3: Execute a Task

Simply type:

```
/execute-task
```

The prompt will:
1. ✅ Find your current task
2. ✅ Analyze metadata
3. ✅ Suggest chatmode to switch to
4. ✅ Guide execution

### Example Response:

```markdown
📍 **Chatmode Switch Required**

To execute this task properly, please switch to: **@3d-modeling-expert**

Task: Design SG90 servo bracket
Description: Create parametric CadQuery model with mounting holes

Once switched, I'll execute the task with 3D modeling expertise.
```

---

## Step 4: Switch Chatmode

In the chat, switch to the suggested chatmode:

```
@3d-modeling-expert
```

Or use the chatmode dropdown in the Chat view.

---

## Step 5: Execute with Expertise

Now in the correct chatmode, the AI will:
- ✅ Use specialized tools (e.g., `modeling_3d`)
- ✅ Apply domain expertise
- ✅ Follow best practices
- ✅ Validate results
- ✅ Update task status

---

## Complete Workflow Example

### Scenario: Create a servo bracket

```bash
# 1. List tasks
You: /list-tasks

AI: Shows "Design SG90 servo bracket" in todo

# 2. Start the task
You: /start-task: taskId=abc-123

AI: ✅ Task marked as "doing"

# 3. Execute with auto-switch
You: /execute-task

AI: 📍 Switch to @3d-modeling-expert

# 4. Switch chatmode
You: @3d-modeling-expert

# 5. AI executes with expertise
AI (as 3D expert):
- Creates parametric design
- Exports to STEP, STL, URDF
- Adds tests
- ✅ Task complete

# 6. Complete the task
You: /complete-task

AI: ✅ Task marked as "review"
```

---

## Available Prompts

| Prompt | What it does |
|--------|--------------|
| `/list-tasks` | Browse available tasks |
| `/start-task` | Mark a task as "doing" |
| `/execute-task` | Execute with auto chatmode switch ⭐ |
| `/complete-task` | Mark task as done |

---

## Chatmode Reference

When prompted to switch, use these chatmode names:

- `@3d-modeling-expert` - CAD, parametric design, URDF
- `@testing-simulation-expert` - Testing, validation
- `@robotics-expert` - Kinematics, simulation, control
- `@documentation-expert` - Technical writing, docs
- `@git-expert` - Git workflow, commits, PRs
- `@meta-expert` - Configuration, chatmodes, workflow
- `@project-manager` - Task coordination, planning

---

## Pro Tips 💡

### Tip 1: Let the system guide you

Don't guess which chatmode to use - let `/execute-task` analyze the task metadata and suggest the right one.

### Tip 2: Use task metadata

When creating tasks, include:
```json
{
  "suggested_chatmode": "3d-modeling-expert",
  "acceptance_criteria": "What success looks like",
  "required_tools": ["modeling_3d"]
}
```

### Tip 3: Check task status flow

```
todo → doing → review → done
```

Use prompts to move through this flow.

### Tip 4: Filter tasks

```
/list-tasks: status=todo
/list-tasks: feature=servo-bracket
/list-tasks: assignee=meta-expert
```

### Tip 5: Complete to review first

Use `/complete-task` to mark as "review" - let others validate before marking "done".

---

## Troubleshooting

### "Prompt not found"

✅ Make sure `chat.promptFiles` is enabled in VS Code settings

### "No current task"

✅ Use `/start-task` to mark a task as "doing" first

### "Wrong chatmode"

✅ Always follow the suggested chatmode from `/execute-task`

### "Task not updating"

✅ Check that Archon MCP server is running (port 8051)

---

## Next Steps

1. ✅ Enable prompt files (done)
2. ✅ Try `/list-tasks` to see available work
3. ✅ Execute a task with `/execute-task`
4. 📚 Read [README.md](./README.md) for full documentation
5. 🎨 Explore [chatmodes](../chatmodes/) for capabilities

---

## Getting Help

- 📖 [Full Documentation](./README.md)
- 🏗️ [Architecture Guide](./ARCHITECTURE.md)
- 📋 [Task Workflow](../instructions/archon-workflow.instructions.md)
- 💬 Ask in chat: "How do I use prompt files?"

---

**You're ready to go! 🎉**

Start with `/list-tasks` and let the system guide you to the right expertise for each task.
