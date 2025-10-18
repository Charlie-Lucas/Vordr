---
description: "Create a Git commit following Conventional Commits specification"
mode: "git"
tools: ['edit', 'search', 'new', 'runCommands', 'archon/*', 'github/github-mcp-server/*', 'github.vscode-pull-request-github/*']
---

# Create Conventional Commit

You are creating a **Git commit** following the Conventional Commits specification for consistency and automated changelog generation.

## Commit Information

**Type**: ${input:type:feat|fix|docs|style|refactor|perf|test|build|ci|chore}
**Scope**: ${input:scope}
**Breaking Change**: ${input:breaking:no|yes}

## Conventional Commits Format

```
<type>(<scope>): <subject>

[optional body]

[optional footer]
```

### Types

- **feat**: New feature for the user
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Formatting, missing semicolons, etc (no code change)
- **refactor**: Code change that neither fixes a bug nor adds a feature
- **perf**: Performance improvement
- **test**: Adding or updating tests
- **build**: Build system or external dependencies
- **ci**: CI configuration changes
- **chore**: Other changes that don't modify src or test files

### Scope

The scope should be the area affected:
- **3d-modeling**: 3D modeling components
- **robotics**: Robot simulation and control
- **testing**: Test infrastructure
- **docs**: Documentation
- **workflow**: Multi-agent workflow
- **prompts**: Prompt Files system
- **chatmodes**: Chatmode definitions
- **mcp**: Archon MCP integration

## Workflow

### 1. Review Changes

Check what files have changed:
```bash
git status
git diff
```

### 2. Stage Changes

Stage relevant files:
```bash
git add <files>
```

Or stage all changes:
```bash
git add .
```

### 3. Craft Commit Message

**Subject line** (required):
- Use imperative mood: "add" not "added" or "adds"
- No period at the end
- Max 72 characters
- Lowercase after type/scope

**Body** (optional but recommended):
- Explain **what** and **why**, not how
- Wrap at 72 characters
- Separate from subject with blank line

**Footer** (optional):
- Breaking changes: `BREAKING CHANGE: description`
- Issue references: `Closes #123`, `Refs #456`
- Co-authors: `Co-authored-by: Name <email>`
- Agent attribution: `[via @chatmode-name]`

### 4. Example Commits

**Simple feature**:
```
feat(prompts): add automatic chatmode switching

Implement execute-task prompt that reads task metadata
and routes to appropriate chatmode expert.
```

**Bug fix with issue reference**:
```
fix(3d-modeling): correct inertia tensor calculation

The previous calculation was using incorrect units.
Now properly converts to SI units before computing tensor.

Fixes #42
```

**Breaking change**:
```
feat(workflow)!: redesign task execution flow

BREAKING CHANGE: Task execution now requires explicit chatmode
switching. Update your workflows to use /execute-task prompt.

Migration guide: See docs/MIGRATION.md
```

**Documentation update**:
```
docs(prompts): add comprehensive prompt system guide

- Add README with quick start
- Add QUICKSTART for 5-minute setup
- Document all 4 core Archon prompts
```

**Multiple contributors**:
```
feat(chatmodes): add documentation chatmode

Implements SSOT principles and cross-referencing for
maintaining documentation coherence.

Co-authored-by: Assistant <assistant@example.com>
[via @meta]
```

### 5. Create Commit

Using GitKraken MCP:
```bash
# Stage and commit in one step
git add <files>
git commit -m "type(scope): subject

Optional body explaining what and why.

Optional footer with issue refs."
```

Or interactively compose:
```bash
git commit
# Opens editor for multi-line commit message
```

### 6. Verify Commit

Check the commit was created correctly:
```bash
git log -1 --pretty=format:"%h %s"
git show HEAD
```

## Multi-Agent Attribution

When multiple agents or chatmodes contributed:

```
feat(workflow): implement multi-agent task coordination

Created by @project-manager with contributions from:
- @meta: Prompt Files architecture
- @documentation: Documentation coherence
- @git: Git workflow standards

Co-authored-by: Meta Expert <meta@archon>
Co-authored-by: Documentation Expert <docs@archon>
Co-authored-by: Git Expert <git@archon>
```

## Commit Hooks

If pre-commit hooks are configured, they will:
- Validate commit message format
- Run linters on staged files
- Check for TODOs or debug statements
- Verify tests pass

Fix any issues before committing:
```bash
# If hooks fail, fix issues and try again
npm run lint:fix  # or appropriate fixer
git add <fixed-files>
git commit
```

## Quality Checklist

Before committing:

- [ ] **Type is accurate** - Correct type for the change
- [ ] **Scope is specific** - Clear area of impact
- [ ] **Subject is clear** - Describes what changed
- [ ] **Subject is imperative** - "add" not "added"
- [ ] **Body explains why** - Context for the change
- [ ] **References added** - Issue numbers, related commits
- [ ] **Attribution included** - Co-authors, agents involved
- [ ] **Breaking changes noted** - BREAKING CHANGE footer if applicable
- [ ] **Tests passing** - All tests pass before committing

## Update Archon Task

If this commit completes a task:
```
/complete-task
```

The commit hash will be recorded in task completion metadata.
