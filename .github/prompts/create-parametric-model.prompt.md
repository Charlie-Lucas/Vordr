---
description: "Create a parametric 3D model with configurable dimensions"
mode: "3d-modeling"
tools: ['edit', 'search', 'new', 'runCommands', 'archon/*', 'think', 'runTasks']
---

# Create Parametric 3D Model

You are creating a **parametric 3D model** using CadQuery with configurable dimensions.

## Model to Create

**Component**: ${input:componentName}
**Type**: ${input:componentType:bracket|wheel|mount|spacer|custom}
**Export Formats**: ${input:exportFormats:step,stl,urdf}

## Input Validation

Before proceeding, validate the inputs:

```python
# Validate componentType
valid_types = ["bracket", "wheel", "mount", "spacer", "custom"]
if componentType not in valid_types:
    print(f"⚠️  Unknown type '{componentType}', using 'custom'")
    componentType = "custom"

# Validate exportFormats
valid_formats = ["step", "stl", "urdf", "gltf"]
requested_formats = exportFormats.split(",")
invalid_formats = [f for f in requested_formats if f not in valid_formats]

if invalid_formats:
    print(f"⚠️  Invalid formats: {invalid_formats}")
    print(f"✅ Valid formats: {valid_formats}")
    requested_formats = [f for f in requested_formats if f in valid_formats]

# Validate componentName (no spaces, lowercase)
import re
if not re.match(r'^[a-z0-9_]+$', componentName):
    print(f"⚠️  Component name should be lowercase with underscores")
    componentName = componentName.lower().replace(" ", "_").replace("-", "_")
    print(f"✅ Using: {componentName}")
```

## Requirements

### Parametric Design
- All dimensions should be configurable via parameters
- Include sensible default values
- Add tolerance parameters for fitting parts (default 0.2mm)
- Support scaling factor for size variations

### Physical Properties
- Calculate accurate mass properties
- Define appropriate density for material type
- Compute center of mass and inertia tensor
- Include these in URDF export

### Export Standards
- **STEP**: High-precision CAD format for manufacturing
- **STL**: Binary format optimized for 3D printing
- **URDF**: Robot description with collision geometry
- **glTF**: Optional for web visualization

### Validation
- Ensure geometry is watertight (closed solid)
- Verify positive volume
- Check for self-intersections
- Validate collision geometry simplification

## Implementation Workflow

1. **Create parametric model** in `src/modeling/components/${input:componentName}.py`
   ```python
   from modeling.base import ParametricComponent
   
   class ${input:componentName}(ParametricComponent):
       def __init__(self, **params):
           # Define configurable parameters
           self.length = params.get('length', 50.0)
           self.width = params.get('width', 30.0)
           # ...
       
       def build(self):
           # Create geometry using CadQuery
           result = cq.Workplane("XY")...
           return result
   ```

2. **Add export configuration** in component metadata
   ```python
   EXPORT_CONFIG = {
       'step': True,
       'stl': True,
       'urdf': True,
       'collision_simplification': 0.8  # Simplify to 80% of detail
   }
   ```

3. **Create validation tests** in `tests/unit/test_${input:componentName}.py`
   - Test parameter variations
   - Validate geometry integrity
   - Check export formats
   - Verify physical properties

4. **Generate artifacts**
   ```bash
   python scripts/generate_all_models.py --component ${input:componentName}
   ```

5. **Verify outputs** in `artifacts/${input:componentName}/`
   - STEP file for CAD
   - STL file for 3D printing
   - URDF with meshes for simulation
   - Validation report

## Quality Checklist

Before marking complete, verify:

- [ ] **Parametric design** with configurable dimensions
- [ ] **Default values** are sensible for typical use case
- [ ] **Tolerance parameters** for fitting with other parts
- [ ] **Physical properties** accurately calculated
- [ ] **All requested formats** exported successfully
- [ ] **Geometry validation** passes (watertight, positive volume)
- [ ] **Collision geometry** simplified appropriately
- [ ] **Tests created** covering parameter variations
- [ ] **Documentation** in docstrings and comments
- [ ] **Artifacts generated** in correct directory structure

## Example Components

Reference existing implementations:
- `src/modeling/components/servo_bracket.py` - Mounting bracket
- `src/modeling/components/wheel.py` - Robot wheel
- `src/modeling/components/motor_mount.py` - Motor mounting

## Update Archon Task

When complete, update the task status:
```
/complete-task
```

This will validate against acceptance criteria and mark the task for review.
