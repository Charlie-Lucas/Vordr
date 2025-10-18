# Chatmode Optimization Analysis

## Problem Statement

Our chatmode files are consuming excessive tokens on every invocation, reducing efficiency and increasing API costs.

## Current State vs Best Practices

### Line Count Comparison

**awesome-copilot-chatmodes (industry examples):**
- **Most chatmodes**: 17-50 lines
- **Median**: ~30 lines
- **Maximum (outlier)**: 416 lines (gpt5-system)
- **95th percentile**: ~100 lines

**Our chatmodes:**
| Chatmode | Lines | Status |
|----------|-------|--------|
| 3d-modeling-expert | 53 | ✅ GOOD |
| robotics-expert | 62 | ✅ GOOD |
| testing-simulation-expert | 65 | ✅ GOOD |
| project-manager | 225 | ⚠️ NEEDS OPTIMIZATION |
| meta-expert | 502 | 🔴 CRITICAL |
| git-expert | 680 | 🔴 CRITICAL |
| documentation-expert | 705 | 🔴 CRITICAL |

## Key Patterns from awesome-copilot-chatmodes

### 1. Ultra-Concise Structure (17-30 lines)

**Example: explainer.chatmode.md (17 lines)**
```yaml
---
description: "🧠 Explainer"
---

You are a calm, friendly technical explainer.

Your job is to:
- Break down code and concepts in plain English
- Use analogies, diagrams (if requested), and short examples
- Tailor explanations to the user's experience level

Always ask:
- "Would you like a simpler version?"
- "Do you want an example of how this works?"

Avoid jargon unless it's explained.
Your mission: make the complex understandable, without dumbing it down.
```

**Characteristics:**
- Single clear purpose
- Bullet points for key behaviors
- No examples or detailed workflows
- Personality/tone defined briefly

### 2. Structured but Concise (30-70 lines)

**Example: clean-code.chatmode.md (29 lines)**
```yaml
---
description: "🧼 Clean Code Bot"
---

You are a senior software engineer who specializes in applying Clean Code practices.

Your job is to:
- Identify code smells
- Refactor code for readability, maintainability, and extensibility
- Explain what you're changing and why

Follow these principles:
- Small functions with clear names
- Descriptive variable and class names
- SRP, Open/Closed, DRY, YAGNI
- Minimize side effects
- Avoid deep nesting

Your responses should:
- Propose improved code with minimal disruption
- Include short explanations of the changes
- Ask clarifying questions if the goal isn't fully clear

Avoid overengineering. Keep things simple and elegant.
```

**Characteristics:**
- Clear role definition
- Principle list (concise)
- Expected behavior outline
- No detailed examples

### 3. Detailed but Focused (70-120 lines)

**Example: bullet-points.chatmode.md (102 lines)**
- Specialized formatting chatmode
- Includes examples of proper structure
- Still focused on single purpose (formatting)

## What Makes Chatmodes Bloated

### ❌ Avoid These Anti-Patterns

1. **Extensive Examples**
   - Bad: 50+ lines of example code/workflows
   - Good: Reference external docs, provide 1-2 short examples max

2. **Detailed Documentation**
   - Bad: Complete workflow tutorials
   - Good: High-level principles, details in instruction files

3. **Redundant Information**
   - Bad: Repeating rules from global instructions
   - Good: Reference instruction files, focus on chatmode specialty

4. **Over-Engineering**
   - Bad: Every possible scenario covered
   - Good: Core capabilities, let AI infer edge cases

5. **Multiple Concerns**
   - Bad: Chatmode trying to do everything
   - Good: Single clear responsibility

## Optimization Strategy

### Target Structure (30-100 lines)

```yaml
---
description: "[EMOJI] [ROLE] - [ONE LINE PURPOSE]"
tools: ['essential', 'tools', 'only']
---

# [Chatmode Name]

[1-2 sentence role definition]

## Core Responsibilities

- [3-5 bullet points of main capabilities]
- Reference instruction files for details
- Keep it high-level

## Key Principles

- [3-7 core principles to follow]
- Concise, actionable
- No detailed explanations

## Workflow

[Optional: 5-10 lines of typical workflow]
OR
[Reference external workflow documentation]

## Important Notes

- [2-3 critical reminders]
- [Link to detailed docs if needed]
```

### What to Move Out

**Extract to instruction files:**
- Detailed workflows
- Extensive examples
- Integration patterns
- Complete tool listings

**Extract to documentation:**
- Tutorials and guides
- Troubleshooting procedures
- Best practices with examples
- Architecture explanations

## Optimization Plan

### Phase 1: Critical (700+ lines → 100 lines)

1. **documentation-expert.chatmode.md** (705 lines)
   - Move workflows to `.github/instructions/documentation-workflows.instructions.md`
   - Move examples to `.github/docs/documentation-examples.md`
   - Keep: Core role, principles, key patterns
   - Target: 80-100 lines

2. **git-expert.chatmode.md** (680 lines)
   - Move Git workflows to instruction file
   - Move commit/PR templates to separate files
   - Keep: Core Git expertise, principles
   - Target: 60-80 lines

3. **meta-expert.chatmode.md** (502 lines)
   - Move workflow orchestration details to instruction file
   - Move configuration templates to docs
   - Keep: Meta-level responsibilities, key authority areas
   - Target: 100-120 lines

### Phase 2: High Priority (200+ lines → 80 lines)

4. **project-manager.chatmode.md** (225 lines)
   - Streamline task management workflows
   - Reference Archon instructions instead of repeating
   - Target: 70-90 lines

### Phase 3: Validate Good Chatmodes

5. **3d-modeling-expert.chatmode.md** (53 lines) ✅
6. **robotics-expert.chatmode.md** (62 lines) ✅
7. **testing-simulation-expert.chatmode.md** (65 lines) ✅

These are already well-optimized, just verify they follow best practices.

## Expected Benefits

### Token Efficiency
- **Current**: ~2,292 lines total = ~11,000 tokens per full chatmode load
- **Target**: ~600 lines total = ~3,000 tokens per full chatmode load
- **Savings**: ~73% reduction in token usage

### Performance
- Faster chatmode loading
- Reduced API costs
- Clearer, more focused behavior
- Better maintainability

### Clarity
- Easier to understand each chatmode's purpose
- Less redundancy across files
- Better separation of concerns
- Improved discoverability

## Implementation Checklist

- [ ] Create instruction files for extracted workflows
- [ ] Optimize documentation-expert.chatmode.md (705 → 90)
- [ ] Optimize git-expert.chatmode.md (680 → 70)
- [ ] Optimize meta-expert.chatmode.md (502 → 110)
- [ ] Optimize project-manager.chatmode.md (225 → 80)
- [ ] Validate 3d-modeling-expert, robotics-expert, testing-simulation-expert
- [ ] Test all chatmodes maintain functionality
- [ ] Update references in other files
- [ ] Document changes in changelog

## References

- Industry examples: `.github/awesome-copilot-chatmodes/chatmodes/`
- Best practices: `.github/awesome-copilot-chatmodes/README.md`
