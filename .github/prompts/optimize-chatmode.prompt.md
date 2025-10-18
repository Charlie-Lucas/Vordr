---
description: "Optimize chatmode configuration and workflow performance"
mode: "meta"
tools: ['edit', 'search', 'new', 'runCommands', 'archon/*', 'think']
---

# Optimize Chatmode Configuration

You are optimizing the **chatmode configuration and workflow** for maximum performance and usability.

## Optimization Target

**Chatmode**: ${input:chatmode:3d-modeling|robotics|testing-simulation|documentation|git|meta|project-manager}
**Focus**: ${input:focus:performance|tools|workflow|usability}

## Optimization Workflow

### 1. Analyze Current Configuration

Review the chatmode file:
```bash
cat .github/chatmodes/${input:chatmode}.chatmode.md
```

Check:
- **Tools configured**: Are all necessary tools available?
- **Tool redundancy**: Are there unused or duplicate tools?
- **Description clarity**: Is the chatmode purpose clear?
- **Workflow efficiency**: Are instructions optimized?

### 2. Benchmark Performance

Measure current performance:

**Chatmode loading time**:
- How long to initialize the chatmode?
- Are there slow tool initializations?

**Task execution time**:
- Average time to complete typical tasks
- Bottlenecks in the workflow

**User friction points**:
- Steps that require clarification
- Manual interventions needed
- Error recovery complexity

### 3. Tool Optimization

**Remove unused tools**:
```yaml
# Before: Too many tools
tools: ['edit', 'search', 'new', 'runCommands', 'executePrompt', 'think', 'usages', 'vscodeAPI', 'archon/*', 'runNotebooks', 'runTasks', ...]

# After: Only essential tools
tools: ['edit', 'search', 'new', 'runCommands', 'archon/*', 'think']
```

**Organize by priority**:
```yaml
# High priority (frequently used)
tools: [
  'edit',           # File editing
  'search',         # Code search
  'archon/*',       # Task management
  
  # Medium priority (occasional use)
  'runCommands',    # Terminal commands
  'think',          # Complex reasoning
  
  # Low priority (rare use)
  'executePrompt'   # Delegate to other chatmodes
]
```

**Validate tool availability**:
```bash
# Check which tools are actually available
grep -r "tools:" .github/chatmodes/
```

### 4. Workflow Streamlining

**Before optimization**:
```markdown
1. Read the file
2. Analyze the structure
3. Plan the changes
4. Make the edits
5. Verify the changes
6. Update documentation
7. Commit the changes
```

**After optimization**:
```markdown
1. Analyze and plan changes
2. Execute changes with verification
3. Update related docs and commit
```

Combine steps that can be done together.

### 5. Instruction Clarity

**Improve chatmode description**:

Before:
```yaml
description: "Expert for 3D modeling"
```

After:
```yaml
description: "🎨 3D Modeling Expert - Parametric CAD, URDF exports, geometry validation"
```

**Optimize workflow instructions**:
- Use clear, actionable headers
- Provide decision trees for common scenarios
- Include troubleshooting for known issues
- Add quality checklists

### 6. Create Performance Test

Test chatmode efficiency:

```python
# tests/chatmode_performance.py
import time
from chatmode_tester import ChatmodeTester

def test_3d_modeling_performance():
    """Measure 3D modeling chatmode performance"""
    tester = ChatmodeTester("3d-modeling")
    
    # Test 1: Simple task
    start = time.time()
    result = tester.execute("Create a simple bracket")
    simple_time = time.time() - start
    
    assert simple_time < 30  # Should complete in <30s
    
    # Test 2: Complex task
    start = time.time()
    result = tester.execute("Create parametric wheel with URDF")
    complex_time = time.time() - start
    
    assert complex_time < 120  # Should complete in <2min
    
    return {
        'simple_task_time': simple_time,
        'complex_task_time': complex_time
    }
```

### 7. Measure Improvements

Compare before/after metrics:

| Metric | Before | After | Improvement |
|--------|--------|-------|-------------|
| Load time | 2.5s | 1.2s | 52% faster |
| Avg task time | 45s | 28s | 38% faster |
| Tools count | 15 | 8 | 47% reduction |
| User errors | 5/10 | 1/10 | 80% fewer |

### 8. Common Optimizations

**For 3D Modeling chatmode**:
- Ensure `modeling_3d` toolset available
- Pre-validate CadQuery installation
- Cache common geometry calculations
- Optimize export pipelines

**For Testing chatmode**:
- Fast test discovery
- Parallel test execution
- Efficient coverage reporting
- Clear failure diagnostics

**For Documentation chatmode**:
- Fast semantic search
- Template caching
- Cross-reference indexing
- Markdown linting optimization

**For Git chatmode**:
- GitKraken MCP availability check
- Batch commit validation
- PR template caching
- Branch naming validation

**For Robotics chatmode**:
- Simulation startup optimization
- Physics solver tuning
- Mesh simplification
- Real-time performance monitoring

**For Project Manager chatmode**:
- Archon MCP connection pooling
- Task query optimization
- Batch status updates
- Efficient task filtering

**For Meta Expert chatmode**:
- Tool availability validation
- Chatmode hot-reloading
- Configuration caching
- Workflow template optimization

## Quality Checklist

Before marking complete:

- [ ] **Tools minimized** - Only essential tools configured
- [ ] **Tools organized** - Logical priority ordering
- [ ] **Instructions clear** - Easy to follow workflows
- [ ] **Performance tested** - Measurable improvements
- [ ] **Edge cases handled** - Error scenarios documented
- [ ] **Documentation updated** - Changes reflected in docs
- [ ] **Backward compatible** - Existing workflows still work
- [ ] **User validated** - Tested with real use cases

## Performance Targets

Target metrics for chatmode performance:

- **Load time**: < 2 seconds
- **Simple task**: < 30 seconds
- **Complex task**: < 2 minutes
- **Error rate**: < 10%
- **User satisfaction**: > 4/5

## Update Archon Task

When optimization is complete:
```
/complete-task
```

Include performance metrics in completion notes.
