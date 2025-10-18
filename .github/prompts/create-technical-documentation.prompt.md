---
description: "Create comprehensive technical documentation following SSOT principles"
mode: "documentation"
tools: ['edit', 'search', 'new', 'archon/*', 'think']
---

# Create Technical Documentation

You are creating **technical documentation** that is comprehensive, coherent, and follows SSOT (Single Source of Truth) principles.

## Documentation to Create

**Topic**: ${input:topic}
**Type**: ${input:docType:README|Architecture|API|How-To|Tutorial}
**Target Audience**: ${input:audience:developers|users|maintainers}

## Documentation Workflow

### 1. Research Existing Documentation

**CRITICAL**: Before creating new documentation, search for existing content to avoid duplication.

```bash
# Search for existing documentation on this topic
grep -r "${input:topic}" .github/ docs/ --include="*.md"
```

Use semantic search to find related documentation:
- Search for similar concepts
- Identify existing documentation to reference
- Find related guides or tutorials

### 2. Determine Documentation Type

**README.md** - Project overview and quick start:
- What the project does
- Quick installation/setup
- Basic usage examples
- Links to detailed documentation

**Architecture.md** - System design and structure:
- High-level architecture diagrams
- Component relationships
- Design decisions and rationale
- Technology stack

**API.md** - API reference:
- Endpoints/functions/classes
- Parameters and return types
- Usage examples
- Error handling

**How-To.md** - Task-focused guides:
- Step-by-step instructions
- Specific use cases
- Troubleshooting tips
- Common patterns

**Tutorial.md** - Learning-focused content:
- Progressive lessons
- Explanations of concepts
- Hands-on examples
- Best practices

### 3. Follow SSOT Principles

**Define Once, Reference Everywhere**:

Instead of duplicating:
```markdown
<!-- ❌ Don't duplicate -->
# README.md
The API uses REST endpoints...

# API.md  
The API uses REST endpoints...
```

Use references:
```markdown
<!-- ✅ Do reference -->
# README.md
For API details, see [API Documentation](./API.md).

# API.md
# API Documentation
The API uses REST endpoints...
```

**Cross-Reference Related Topics**:
```markdown
For configuration options, see [Configuration Guide](./CONFIGURATION.md).
For deployment, refer to [Deployment Guide](./DEPLOYMENT.md).
Related: [Architecture Overview](./ARCHITECTURE.md)
```

### 4. Structure Documentation Hierarchically

Use progressive disclosure:

```markdown
# High-Level Overview
Brief introduction to the topic...

## Quick Start
Minimal steps to get started...

## Core Concepts
### Concept 1
Brief explanation...

#### Deep Dive: Concept 1
<details>
<summary>Click for detailed explanation</summary>

Comprehensive details about Concept 1...
</details>

## Advanced Topics
For experienced users...
```

### 5. Include Practical Examples

Every concept should have a concrete example:

```markdown
## Using the Component

The `ParametricComponent` class enables parametric modeling.

### Example: Creating a Servo Bracket

```python
from modeling.components import ServoBracket

# Create bracket with custom dimensions
bracket = ServoBracket(
    length=50.0,
    width=30.0,
    mounting_holes=4
)

# Export to multiple formats
bracket.export_step("bracket.step")
bracket.export_urdf("bracket/")
```

### Example: Batch Generation

For multiple components:
```python
components = [
    ServoBracket(length=50),
    ServoBracket(length=60),
    ServoBracket(length=70)
]

for i, comp in enumerate(components):
    comp.export_step(f"bracket_{i}.step")
```
\`\`\`
```

### 6. Add Navigation and Context

At the top of each document:
```markdown
# Document Title

> **Audience**: Developers working with 3D modeling
> **Prerequisites**: Python 3.12+, CadQuery installed  
> **Related**: [Architecture](./ARCHITECTURE.md) | [API Reference](./API.md)

Quick description of what this document covers...

---

[Previous: Installation](./INSTALLATION.md) | [Next: Advanced Usage](./ADVANCED.md)
```

At the bottom:
```markdown
---

## Related Documentation

- [Getting Started](./GETTING_STARTED.md)
- [Configuration](./CONFIGURATION.md)
- [Troubleshooting](./TROUBLESHOOTING.md)

## Contributing

Found an issue? [Report it](./CONTRIBUTING.md#reporting-issues)
Want to improve this doc? [Submit a PR](./CONTRIBUTING.md#documentation)
```

### 7. Coherence Audit

Before finalizing, verify:

**Consistency**:
- [ ] Terminology is consistent across all docs
- [ ] Code examples follow same style
- [ ] Cross-references are bidirectional

**Completeness**:
- [ ] All concepts introduced are explained
- [ ] Every reference links to actual content
- [ ] No dead links or missing pages

**Clarity**:
- [ ] Clear headings and structure
- [ ] Progressive complexity (simple → advanced)
- [ ] Examples illustrate every major concept

**Cross-Reference Integrity**:
```bash
# Verify all markdown links
grep -r "\[.*\](.*\.md)" . --include="*.md" | while read line; do
    # Extract and verify each link exists
done
```

## Quality Checklist

Before marking complete:

- [ ] **No duplication** - Information defined once, referenced elsewhere
- [ ] **Cross-referenced** - Related documentation linked bidirectionally
- [ ] **Examples included** - Practical code/usage examples for concepts
- [ ] **Navigation clear** - Easy to find related topics
- [ ] **Audience appropriate** - Language and detail level match target audience
- [ ] **Structure hierarchical** - Progressive disclosure from simple to advanced
- [ ] **Links verified** - All references point to existing content
- [ ] **Coherent** - Terminology and style consistent across docs

## Documentation Templates

Use templates from `.github/prompts/_templates/`:
- `README-template.md`
- `ARCHITECTURE-template.md`
- `API-template.md`
- `HOW-TO-template.md`
- `TUTORIAL-template.md`

## Update Archon Task

When documentation is complete:
```
/complete-task
```

Include links to created/updated documentation files.
