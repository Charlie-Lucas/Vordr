# Test Suite Documentation

## Overview

Comprehensive test suite for the Vordr robotics modeling pipeline, covering:
- **Unit Tests**: Individual function and class testing
- **Property-Based Tests**: Fuzzing with Hypothesis
- **Integration Tests**: Complete pipeline workflows
- **Simulation Tests**: Physics simulation validation (TODO)

## Test Structure

```
tests/
├── conftest.py                 # Shared fixtures and configuration
├── unit/                       # Unit tests
│   ├── test_robot_parts.py     # Parametric modeling tests
│   ├── test_export.py          # Export functionality tests
│   └── test_validation.py      # Validation tests
├── property/                   # Property-based tests
│   └── test_parametric_properties.py  # Hypothesis tests
├── integration/                # Integration tests
│   └── test_pipeline.py        # End-to-end pipeline tests
└── simulation/                 # Simulation tests (TODO)
    └── test_pybullet.py        # Physics simulation tests
```

## Running Tests

### All Tests
```bash
# Run all tests
make test

# Or with docker-compose
docker compose run --rm test

# Or with pytest directly
pytest
```

### By Test Type
```bash
# Unit tests only
pytest tests/unit/

# Property-based tests only
pytest tests/property/

# Integration tests only
pytest tests/integration/

# Skip slow tests
pytest -m "not slow"
```

### With Coverage
```bash
# Generate coverage report
pytest --cov=src --cov-report=html

# View HTML report
open htmlcov/index.html
```

### Specific Tests
```bash
# Run specific test file
pytest tests/unit/test_robot_parts.py

# Run specific test class
pytest tests/unit/test_robot_parts.py::TestMountBracket

# Run specific test
pytest tests/unit/test_robot_parts.py::TestMountBracket::test_default_parameters

# Run with keyword filter
pytest -k "bracket"
```

## Test Categories

### Unit Tests (`tests/unit/`)

Test individual components in isolation:

- **test_robot_parts.py**: Parametric modeling functions
  - Each robot part (bracket, wheel, servo horn, etc.)
  - Parameter variations
  - Edge cases

- **test_export.py**: Export functionality
  - STL export with different tolerances
  - STEP export
  - URDF export with physics properties
  - Batch export operations

- **test_validation.py**: Geometry validation
  - Watertight checking
  - Volume validation
  - Printability checks
  - Batch validation

**Run unit tests:**
```bash
pytest tests/unit/ -v
```

### Property-Based Tests (`tests/property/`)

Use Hypothesis to generate random valid inputs and verify invariants:

- **test_parametric_properties.py**: Parametric model properties
  - Models always create valid solids
  - Volume is always positive
  - Mass scales with density
  - Physical properties are consistent
  - Export always succeeds

**Run property tests:**
```bash
pytest tests/property/ -v
```

**Hypothesis Configuration:**
- Default: 50 examples per test
- Deadline: 5 seconds per example
- Shrinking enabled for minimal failing cases

### Integration Tests (`tests/integration/`)

Test complete workflows end-to-end:

- **test_pipeline.py**: Full pipeline tests
  - Generate → Export → Validate
  - Batch operations
  - Physical properties integration
  - Error handling
  - Different tolerance levels

**Run integration tests:**
```bash
pytest tests/integration/ -v
```

### Simulation Tests (`tests/simulation/`) [TODO]

Physics simulation with PyBullet:

- Headless simulation tests
- Collision detection
- Gravity and stability tests
- Control system tests

## Test Fixtures

Common fixtures available in all tests (from `conftest.py`):

- `test_output_dir`: Temporary directory for test outputs (session scope)
- `clean_output_dir`: Clean directory per test (function scope)
- `robot_parts`: RobotParts instance
- `model_exporter`: ModelExporter instance
- `geometry_validator`: GeometryValidator instance
- `sample_bracket`: Pre-generated mount bracket
- `sample_wheel`: Pre-generated wheel
- `sample_servo_horn`: Pre-generated servo horn
- `any_robot_part`: Parametrized fixture for all part types
- `all_robot_parts`: Dictionary of all robot parts

## Coverage Goals

Target coverage: **>90%**

Current coverage by module:
```bash
# Generate coverage report
pytest --cov=src --cov-report=term

# View detailed HTML report
pytest --cov=src --cov-report=html
open htmlcov/index.html
```

## Writing New Tests

### Unit Test Template

```python
def test_my_feature(robot_parts, clean_output_dir):
    """Test description."""
    # Arrange
    result = robot_parts.mount_bracket(width=50)
    
    # Act
    # ... perform actions
    
    # Assert
    assert result is not None
```

### Property-Based Test Template

```python
from hypothesis import given, strategies as st, settings

@settings(max_examples=20, deadline=5000)
class TestMyProperties:
    
    @given(width=st.floats(min_value=10.0, max_value=200.0))
    def test_my_property(self, width):
        """Property: Description of invariant."""
        robot_parts = RobotParts()
        result = robot_parts.mount_bracket(width=width)
        
        assert result is not None  # Invariant holds
```

### Integration Test Template

```python
def test_my_pipeline(clean_output_dir):
    """Test complete workflow."""
    # 1. Generate
    robot_parts = RobotParts()
    part = robot_parts.mount_bracket()
    
    # 2. Export
    exporter = ModelExporter()
    exporter.to_stl(part, clean_output_dir / "part.stl")
    
    # 3. Validate
    validator = GeometryValidator()
    result = validator.validate_stl(clean_output_dir / "part.stl")
    
    assert result["valid"] is True
```

## Test Markers

Mark tests for selective execution:

```python
@pytest.mark.slow
def test_expensive_operation():
    """This test takes a long time."""
    pass

@pytest.mark.integration
def test_full_pipeline():
    """Integration test."""
    pass
```

Run marked tests:
```bash
# Skip slow tests
pytest -m "not slow"

# Only integration tests
pytest -m integration
```

## Debugging Tests

### Verbose Output
```bash
pytest -vv
```

### Show Print Statements
```bash
pytest -s
```

### Stop on First Failure
```bash
pytest -x
```

### Drop into Debugger on Failure
```bash
pytest --pdb
```

### Show Local Variables on Failure
```bash
pytest -l
```

### Run Last Failed Tests
```bash
pytest --lf
```

## CI/CD Integration

Tests are designed for CI/CD pipelines:

```yaml
# GitHub Actions example
- name: Run tests
  run: |
    docker compose run --rm test
```

Exit codes:
- `0`: All tests passed
- `1`: Test failures
- `2`: Test execution interrupted
- `3`: Internal error

## Performance Considerations

### Fast Tests
- Unit tests: <1s each
- Total unit test suite: <30s

### Slow Tests
- Property-based tests: up to 5s per example
- Integration tests: variable
- Mark slow tests with `@pytest.mark.slow`

### Optimization Tips
1. Use fixtures for expensive setup
2. Parametrize tests instead of duplicating
3. Mock external dependencies
4. Use smaller test data when possible

## Best Practices

1. **Test Names**: Descriptive, documenting intent
   ```python
   def test_bracket_with_custom_dimensions_creates_valid_solid()
   ```

2. **Arrange-Act-Assert**: Clear test structure
   ```python
   # Arrange
   robot_parts = RobotParts()
   
   # Act
   result = robot_parts.mount_bracket(width=50)
   
   # Assert
   assert result is not None
   ```

3. **One Concept Per Test**: Keep tests focused
   
4. **Test Edge Cases**: Not just happy paths
   
5. **Use Fixtures**: Avoid duplication
   
6. **Property Tests**: Let Hypothesis find edge cases

## Common Issues

### Issue: CadQuery operations fail
**Solution**: Wrap in try/except, test with valid parameter ranges

### Issue: Tests too slow
**Solution**: Mark as slow, optimize fixtures, use smaller test data

### Issue: Random test failures
**Solution**: Check for state pollution, use `clean_output_dir` fixture

### Issue: Coverage gaps
**Solution**: Run `pytest --cov=src --cov-report=term-missing` to see uncovered lines

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Hypothesis Documentation](https://hypothesis.readthedocs.io/)
- [Python Testing Best Practices](https://docs.python-guide.org/writing/tests/)
