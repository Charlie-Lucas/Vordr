# Tools Configuration for Copilot Chatmodes

This document defines tool sets by task category to ensure proper access and eliminate redundancy.

## Core Tool Categories

### 1. Essential Tools (All chatmodes)
```yaml
essential:
  - 'edit'               # File editing
  - 'search'             # Code search  
  - 'new'                # Create new files
  - 'runCommands'        # Terminal access
  - 'executePrompt'      # Prompt execution
  - 'think'              # Reasoning
  - 'usages'             # Code usage analysis
  - 'vscodeAPI'          # VS Code integration
```

### 2. Archon Integration (Task-driven chatmodes)
```yaml
archon:
  - 'archon/*'           # All Archon MCP tools
```

### 3. Development Tools (Code-focused chatmodes)
```yaml
development:
  - 'runNotebooks'       # Jupyter notebook execution
  - 'runTasks'           # VS Code tasks
  - 'problems'           # Error/warning analysis
  - 'changes'            # Git changes
  - 'testFailure'        # Test result analysis
```

### 4. Python Environment (Python-based work)
```yaml
python:
  - 'ms-python.python/getPythonEnvironmentInfo'
  - 'ms-python.python/getPythonExecutableCommand'  
  - 'ms-python.python/installPythonPackage'
  - 'ms-python.python/configurePythonEnvironment'
```

### 5. GitHub Integration (Project collaboration)
```yaml
github:
  - 'github/github-mcp-server/*'                    # GitHub API access
  - 'github.vscode-pull-request-github/copilotCodingAgent'
  - 'github.vscode-pull-request-github/activePullRequest'
  - 'github.vscode-pull-request-github/openPullRequest'
```

### 6. Web & External (Research and documentation)
```yaml
web:
  - 'openSimpleBrowser'   # Web preview
  - 'fetch'               # HTTP requests
  - 'githubRepo'          # External repo access
  - 'ms-vscode.vscode-websearchforcopilot/websearch'
  - 'extensions'          # VS Code extensions
```

## Task-Specific Tool Sets

### Project Management
```yaml
project_management:
  - essential
  - archon
  - github
```

### 3D Modeling & CAD
```yaml
modeling_3d:
  - essential
  - archon
  - development
  - python
  - github
  - web
```

### Testing & Validation
```yaml
testing:
  - essential
  - archon
  - development
  - python
  - github
  - web
```

### Robotics & Simulation
```yaml
robotics:
  - essential
  - archon
  - development
  - python
  - github
  - web
```

### Backend Development
```yaml
backend:
  - essential
  - archon
  - development
  - python
  - github
  - web
```

### Frontend Development
```yaml
frontend:
  - essential
  - archon
  - development
  - github
  - web
```

## Implementation Strategy

1. **Standardize chatmode tools** - Use predefined tool sets
2. **Archon metadata** - Include `required_tools` in task metadata
3. **VS Code workspace** - Configure extensions for all tool categories
4. **Tool validation** - Ensure required tools are available before task execution

## Usage in Task Creation

When creating tasks with Archon, include tool requirements:

```typescript
manage_task("create", {
  title: "Design servo bracket",
  metadata: {
    suggested_chatmode: "3d-modeling-expert",
    required_tools: "modeling_3d",  // Reference to tool set
    tools_validated: false          // Will be set to true after validation
  }
})
```

This ensures each task has the necessary tools available for successful execution.