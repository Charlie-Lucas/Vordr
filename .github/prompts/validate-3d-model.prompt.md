---
description: "Validate 3D model geometry and exports"
mode: "testing-simulation"
tools: ['edit', 'search', 'new', 'runCommands', 'runTasks', 'archon/*', 'think']
---

# Validate 3D Model

You are validating a **3D model** for geometry integrity, export quality, and simulation readiness.

## Model to Validate

**Component**: ${input:componentName}
**Location**: `artifacts/${input:componentName}/`

## Validation Workflow

### 1. Geometry Validation

Run the validation script:
```bash
python scripts/validate_models.py --component ${input:componentName}
```

Check for:
- ✅ **Watertight**: No gaps or holes in geometry
- ✅ **Positive volume**: Solid has measurable volume
- ✅ **No self-intersections**: Geometry is clean
- ✅ **Proper orientation**: Correct coordinate system

### 2. Export Format Validation

Verify each export format:

**STEP File** (`${input:componentName}.step`):
- Can be opened in FreeCAD or other CAD software
- Dimensions match specifications
- Parametric features preserved

**STL File** (`${input:componentName}.stl`):
- Binary format (smaller file size)
- Appropriate triangle count for detail vs performance
- No holes or degenerate triangles
- Ready for 3D printing slicers

**URDF Package** (`${input:componentName}/`):
- URDF file references meshes correctly
- Visual and collision meshes present
- Physical properties defined (mass, inertia, CoM)
- Collision geometry simplified appropriately

### 3. Physical Properties Validation

Check calculated properties:
```python
# Expected in URDF
<inertial>
  <mass value="0.123"/>  # Realistic mass
  <origin xyz="0 0 0"/>  # Center of mass
  <inertia ixx="..." iyy="..." izz="..."/>  # Inertia tensor
</inertial>
```

Validate:
- Mass is realistic for material and size
- Center of mass is within geometry bounds
- Inertia tensor is positive definite

### 4. Test Suite Execution

Run component tests:
```bash
pytest tests/unit/test_${input:componentName}.py -v
```

Required tests:
- Parameter variation tests
- Geometry integrity tests
- Export format tests
- Physical properties tests
- Edge case handling

### 5. Property-Based Testing

For robust validation, create property-based tests:
```python
from hypothesis import given, strategies as st

@given(
    length=st.floats(min_value=10, max_value=100),
    width=st.floats(min_value=10, max_value=100)
)
def test_geometry_always_valid(length, width):
    component = Component(length=length, width=width)
    result = component.build()
    assert result.val().isValid()
    assert result.val().Volume() > 0
```

## Validation Report

Create a validation report documenting:

1. **Geometry Status**
   - Watertight: ✅/❌
   - Volume: [value] mm³
   - Bounding box: [dimensions]

2. **Export Quality**
   - STEP: ✅/❌
   - STL: ✅/❌ ([triangle_count] triangles)
   - URDF: ✅/❌

3. **Physical Properties**
   - Mass: [value] kg
   - Center of mass: [x, y, z]
   - Inertia tensor: [matrix]

4. **Test Results**
   - Unit tests: [passed]/[total]
   - Property tests: [passed]/[total]
   - Coverage: [percentage]%

5. **Issues Found**
   - List any problems
   - Severity (critical/warning/info)
   - Recommended fixes

## Acceptance Criteria

Mark validation complete when:

- [ ] All geometry checks pass
- [ ] All export formats validated
- [ ] Physical properties are realistic
- [ ] All tests pass with >80% coverage
- [ ] No critical issues found
- [ ] Validation report created

## Update Archon Task

When validation is complete:
```
/complete-task
```

Include validation report in task completion notes.
