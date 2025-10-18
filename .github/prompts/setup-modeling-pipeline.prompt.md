---
description: "🔧 Setup Complete Modeling & Testing Pipeline"
mode: "agent"
---

# Setup Complete Modeling & Testing Pipeline

Establish a comprehensive robotics modeling and testing pipeline using Archon MCP for knowledge-driven development.

## Phase 1: Archon Context Loading 🎯

**Research & Planning** (@archon-expert):

1. **Load Knowledge Base**:
   ```
   @archon rag_get_available_sources()
   @archon rag_search_knowledge_base(query="robotics modeling pipeline", match_count=5)
   @archon rag_search_code_examples(query="CadQuery robotics", match_count=3)
   ```

2. **Check Current Tasks**:
   ```
   @archon find_tasks(filter_by="status", filter_value="todo")
   @archon find_tasks(query="modeling pipeline")
   ```

3. **Create Pipeline Tasks** (if none exist):
   ```
   @archon manage_task("create", project_id="[PROJECT_ID]", title="Setup 3D modeling environment", task_order=10)
   @archon manage_task("create", project_id="[PROJECT_ID]", title="Implement parametric robot parts", task_order=9)
   @archon manage_task("create", project_id="[PROJECT_ID]", title="Setup physics simulation", task_order=8)
   @archon manage_task("create", project_id="[PROJECT_ID]", title="Create comprehensive test suite", task_order=7)
   @archon manage_task("create", project_id="[PROJECT_ID]", title="Setup CI/CD pipeline", task_order=6)
   ```

## Phase 2: Environment Setup 🛠️

**Development Environment** (@robotics + @3d-modeler):

1. **Python Environment**:
   ```python
   # Install core dependencies
   pip install cadquery-ocp cadquery
   pip install pybullet
   pip install trimesh[easy]
   pip install pytest hypothesis
   pip install urdfpy
   ```

2. **Project Structure**:
   ```
   src/
   ├── modeling/          # CadQuery parametric models
   ├── simulation/        # PyBullet physics tests
   ├── export/           # URDF/STL/STEP export
   └── validation/       # Geometry validation
   tests/
   ├── unit/            # Geometry unit tests
   ├── integration/     # Full pipeline tests
   ├── simulation/      # Physics simulation tests
   └── property/        # Hypothesis property tests
   ```

3. **Mark Current Task as Doing**:
   ```
   @archon manage_task("update", task_id="[SETUP_TASK_ID]", status="doing")
   ```

## Phase 3: 3D Modeling Implementation 🎨

**Parametric Modeling** (@3d-modeler):

1. **Research Patterns**:
   ```
   @archon rag_search_knowledge_base(query="CadQuery parametric design", match_count=3)
   @archon rag_search_code_examples(query="robot mount bracket", match_count=2)
   ```

2. **Implement Core Models**:
   ```python
   # src/modeling/robot_parts.py
   import cadquery as cq
   from typing import Tuple, Optional
   
   def create_mount_bracket(
       width: float = 80.0,
       height: float = 40.0,
       thickness: float = 10.0,
       hole_diameter: float = 5.0
   ) -> cq.Workplane:
       """Create parametric mount bracket for robotics"""
       # Implementation with CadQuery
       pass
   
   def create_servo_horn(
       spline_count: int = 25,
       outer_diameter: float = 20.0,
       thickness: float = 3.0
   ) -> cq.Workplane:
       """Create servo horn compatible with standard servos"""
       # Implementation
       pass
   ```

3. **Export Functions**:
   ```python
   # src/export/formats.py
   import cadquery as cq
   from pathlib import Path
   
   def export_to_stl(model: cq.Workplane, filepath: Path):
       """Export CadQuery model to STL"""
       cq.exporters.export(model, str(filepath))
   
   def export_to_urdf(model: cq.Workplane, name: str, output_dir: Path):
       """Export model as URDF with mesh"""
       # Generate URDF + STL mesh
       pass
   ```

## Phase 4: Physics Simulation Setup ⚡

**Simulation Testing** (@test-engineer + @robotics):

1. **Research Simulation Patterns**:
   ```
   @archon rag_search_knowledge_base(query="PyBullet headless testing", match_count=3)
   @archon rag_search_code_examples(query="robot stability test", match_count=2)
   ```

2. **PyBullet Test Framework**:
   ```python
   # tests/conftest.py
   import pytest
   import pybullet as p
   import tempfile
   from pathlib import Path
   
   @pytest.fixture
   def pybullet_client():
       """Headless PyBullet client for testing"""
       client = p.connect(p.DIRECT)  # Headless mode
       p.setGravity(0, 0, -9.81, physicsClientId=client)
       yield client
       p.disconnect(physicsClientId=client)
   
   @pytest.fixture
   def test_models_dir(tmp_path):
       """Temporary directory for generated test models"""
       return tmp_path / "models"
   ```

3. **Physics Validation Tests**:
   ```python
   # tests/simulation/test_physics_validation.py
   import pytest
   import pybullet as p
   from src.modeling.robot_parts import create_mount_bracket
   from src.export.formats import export_to_stl
   
   def test_mount_stability(pybullet_client, test_models_dir):
       """Test mount bracket stability under gravity"""
       # Generate model
       mount = create_mount_bracket(width=80, height=40, thickness=10)
       
       # Export to STL
       stl_path = test_models_dir / "mount.stl"
       export_to_stl(mount, stl_path)
       
       # Load in PyBullet
       mount_id = p.loadURDF("mount.urdf", [0, 0, 1], physicsClientId=pybullet_client)
       p.loadURDF("plane.urdf", physicsClientId=pybullet_client)
       
       # Simulate settling
       for _ in range(240):  # 1 second at 240Hz
           p.stepSimulation(physicsClientId=pybullet_client)
       
       # Validate stability
       pos, orn = p.getBasePositionAndOrientation(mount_id, physicsClientId=pybullet_client)
       assert abs(pos[2]) < 0.1, "Mount should settle on ground"
   ```

## Phase 5: Comprehensive Testing 🧪

**Test Suite Implementation** (@test-engineer):

1. **Property-Based Testing**:
   ```python
   # tests/property/test_geometry_properties.py
   from hypothesis import given, strategies as st, assume
   import trimesh
   from src.modeling.robot_parts import create_mount_bracket
   
   @given(
       width=st.floats(min_value=20.0, max_value=150.0),
       height=st.floats(min_value=15.0, max_value=100.0),
       thickness=st.floats(min_value=2.0, max_value=20.0)
   )
   def test_mount_always_watertight(width, height, thickness):
       """Property: Mount bracket is always watertight for valid parameters"""
       mount = create_mount_bracket(width=width, height=height, thickness=thickness)
       
       # Export and validate
       export_to_stl(mount, "temp_mount.stl")
       mesh = trimesh.load("temp_mount.stl")
       
       assert mesh.is_watertight, "Generated mount must be watertight"
       assert mesh.volume > 0, "Mount must have positive volume"
   ```

2. **Integration Tests**:
   ```python
   # tests/integration/test_full_pipeline.py
   def test_complete_modeling_pipeline():
       """Test complete pipeline: generate → validate → simulate"""
       # 1. Generate all robot parts
       # 2. Export to multiple formats
       # 3. Validate geometry
       # 4. Load in simulation
       # 5. Test physics behavior
       pass
   ```

3. **Performance Tests**:
   ```python
   # tests/unit/test_performance.py
   import time
   import pytest
   
   @pytest.mark.performance
   def test_model_generation_speed():
       """Model generation should be fast enough for interactive use"""
       start = time.time()
       mount = create_mount_bracket()
       duration = time.time() - start
       
       assert duration < 2.0, f"Model generation too slow: {duration}s"
   ```

## Phase 6: CI/CD Pipeline Setup 🚀

**Automation Setup** (@test-engineer):

1. **GitHub Actions Workflow**:
   ```yaml
   # .github/workflows/modeling-pipeline.yml
   name: Robotics Modeling Pipeline
   
   on: [push, pull_request]
   
   jobs:
     test-and-generate:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         
         - name: Setup Python
           uses: actions/setup-python@v5
           with:
             python-version: '3.11'
             cache: 'pip'
         
         - name: Install dependencies
           run: |
             pip install -r requirements.txt
             pip install pytest pytest-cov hypothesis
         
         - name: Run unit tests
           run: pytest tests/unit/ -v --cov=src
         
         - name: Run property-based tests
           run: pytest tests/property/ -v --hypothesis-show-statistics
         
         - name: Run physics simulation tests
           run: pytest tests/simulation/ -v
         
         - name: Generate robot models
           run: |
             python scripts/generate_all_models.py --output artifacts/
         
         - name: Validate generated models
           run: python scripts/validate_models.py artifacts/
         
         - name: Upload artifacts
           uses: actions/upload-artifact@v4
           with:
             name: robot-models
             path: artifacts/
   ```

2. **Docker Setup**:
   ```dockerfile
   # Dockerfile
   FROM python:3.11-slim
   
   RUN apt-get update && apt-get install -y \
       libgl1-mesa-glx \
       libglib2.0-0 \
       && rm -rf /var/lib/apt/lists/*
   
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   
   WORKDIR /app
   COPY . .
   
   CMD ["pytest", "tests/", "-v"]
   ```

## Phase 7: Documentation & Knowledge Capture 📚

**Documentation Integration** (@archon-expert):

1. **Document Pipeline in Archon**:
   ```
   @archon manage_document("create", 
       project_id="[PROJECT_ID]",
       title="Robotics Modeling Pipeline",
       document_type="guide",
       content={
           "overview": "Complete modeling and testing pipeline",
           "tools": ["CadQuery", "PyBullet", "pytest", "hypothesis"],
           "workflow": "Research → Model → Test → Simulate → Deploy"
       }
   )
   ```

2. **Update Tasks Progress**:
   ```
   @archon manage_task("update", task_id="[TASK_ID]", status="review", 
       description="Pipeline setup complete, ready for validation")
   ```

3. **Capture Learnings**:
   ```
   @archon rag_search_knowledge_base(query="pipeline setup learnings", match_count=2)
   # Document any new patterns discovered during implementation
   ```

## Phase 8: Validation & Iteration 🔄

**Pipeline Validation** (All chatmodes):

1. **Run Complete Test Suite**:
   ```bash
   # Local validation
   pytest tests/ -v --cov=src --cov-report=html
   python scripts/generate_all_models.py
   python scripts/validate_models.py generated/
   ```

2. **Performance Benchmarking**:
   ```bash
   pytest tests/ -v -m performance
   # Measure model generation speed, test execution time
   ```

3. **Integration Verification**:
   ```bash
   # Test with real robot parameters
   python examples/generate_robot_arm.py
   python examples/simulate_robot_arm.py
   ```

## Success Criteria ✅

**Pipeline Complete When**:

- [ ] All 4 Archon chatmodes integrated and functional
- [ ] CadQuery parametric models generating correctly
- [ ] PyBullet physics simulations running headless
- [ ] Property-based tests discovering edge cases
- [ ] CI/CD pipeline running all tests automatically
- [ ] Generated models exported to multiple formats (STL, URDF, STEP)
- [ ] >90% test coverage achieved
- [ ] Documentation captured in Archon knowledge base
- [ ] Performance benchmarks meeting targets (<2s model generation)

**Archon Integration Verification**:
- [ ] Knowledge base queries returning relevant results
- [ ] Tasks properly tracked and updated throughout pipeline
- [ ] Code examples from knowledge base successfully adapted
- [ ] Project documentation comprehensive and searchable

---

**Run this prompt to establish a complete, Archon-driven robotics modeling and testing pipeline that leverages knowledge-based development patterns.** 🚀