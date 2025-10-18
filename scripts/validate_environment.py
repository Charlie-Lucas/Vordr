#!/usr/bin/env python3
"""
Validation script to check that all dependencies are correctly installed
and the Docker environment is properly configured.
"""

import sys
from typing import List, Tuple


def check_imports() -> List[Tuple[str, str, bool]]:
    """Check all required imports and return their status."""
    results = []
    
    # Core 3D Modeling
    try:
        import cadquery as cq
        results.append(("CadQuery", cq.__version__, True))
    except ImportError as e:
        results.append(("CadQuery", str(e), False))
    
    # Physics Simulation
    try:
        import pybullet as p
        results.append(("PyBullet", "✓ Loaded", True))
    except ImportError as e:
        results.append(("PyBullet", str(e), False))
    
    # Geometry Processing
    try:
        import trimesh
        results.append(("Trimesh", trimesh.__version__, True))
    except ImportError as e:
        results.append(("Trimesh", str(e), False))
    
    # Testing Framework
    try:
        import pytest
        results.append(("Pytest", pytest.__version__, True))
    except ImportError as e:
        results.append(("Pytest", str(e), False))
    
    try:
        import hypothesis
        results.append(("Hypothesis", hypothesis.__version__, True))
    except ImportError as e:
        results.append(("Hypothesis", str(e), False))
    
    # URDF Processing
    try:
        import urdfpy
        results.append(("URDFpy", urdfpy.__version__, True))
    except ImportError as e:
        results.append(("URDFpy", str(e), False))
    
    # Scientific Computing
    try:
        import numpy
        results.append(("NumPy", numpy.__version__, True))
    except ImportError as e:
        results.append(("NumPy", str(e), False))
    
    try:
        import scipy
        results.append(("SciPy", scipy.__version__, True))
    except ImportError as e:
        results.append(("SciPy", str(e), False))
    
    # Development Tools
    try:
        import black
        results.append(("Black", black.__version__, True))
    except ImportError as e:
        results.append(("Black", str(e), False))
    
    try:
        import ruff
        results.append(("Ruff", "✓ Installed", True))
    except ImportError as e:
        results.append(("Ruff", str(e), False))
    
    return results


def print_results(results: List[Tuple[str, str, bool]]) -> bool:
    """Print validation results and return overall status."""
    print("\n" + "="*60)
    print("🔍 Vordr Environment Validation")
    print("="*60 + "\n")
    
    all_passed = True
    for name, version, success in results:
        if success:
            print(f"✅ {name:<20} {version}")
        else:
            print(f"❌ {name:<20} {version}")
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("✅ All dependencies validated successfully!")
        print("🚀 Environment is ready for robotics modeling pipeline")
    else:
        print("❌ Some dependencies are missing or failed to load")
        print("⚠️  Please check the installation")
    print("="*60 + "\n")
    
    return all_passed


def test_cadquery_basic():
    """Test basic CadQuery functionality."""
    print("🧪 Testing CadQuery basic functionality...")
    try:
        import cadquery as cq
        
        # Create a simple box
        box = cq.Workplane("XY").box(10, 10, 10)
        
        # Check that we can export (without actually exporting)
        assert box is not None
        print("   ✓ CadQuery box creation: OK")
        return True
    except Exception as e:
        print(f"   ✗ CadQuery test failed: {e}")
        return False


def test_pybullet_headless():
    """Test PyBullet in headless mode."""
    print("🧪 Testing PyBullet headless mode...")
    try:
        import pybullet as p
        
        # Connect in DIRECT (headless) mode
        client = p.connect(p.DIRECT)
        p.setGravity(0, 0, -9.81, physicsClientId=client)
        p.disconnect(physicsClientId=client)
        
        print("   ✓ PyBullet headless connection: OK")
        return True
    except Exception as e:
        print(f"   ✗ PyBullet test failed: {e}")
        return False


def test_trimesh_basic():
    """Test basic Trimesh functionality."""
    print("🧪 Testing Trimesh basic functionality...")
    try:
        import trimesh
        import numpy as np
        
        # Create a simple mesh
        vertices = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
        faces = np.array([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])
        mesh = trimesh.Trimesh(vertices=vertices, faces=faces)
        
        # Check if watertight
        is_watertight = mesh.is_watertight
        print(f"   ✓ Trimesh mesh creation: OK (watertight={is_watertight})")
        return True
    except Exception as e:
        print(f"   ✗ Trimesh test failed: {e}")
        return False


def main():
    """Main validation function."""
    # Check imports
    results = check_imports()
    imports_ok = print_results(results)
    
    if not imports_ok:
        sys.exit(1)
    
    # Run functional tests
    print("\n" + "="*60)
    print("🧪 Running Functional Tests")
    print("="*60 + "\n")
    
    tests_passed = True
    tests_passed &= test_cadquery_basic()
    tests_passed &= test_pybullet_headless()
    tests_passed &= test_trimesh_basic()
    
    print("\n" + "="*60)
    if tests_passed:
        print("✅ All functional tests passed!")
        print("🎉 Docker environment is fully operational")
    else:
        print("❌ Some functional tests failed")
        print("⚠️  Environment may have issues")
    print("="*60 + "\n")
    
    sys.exit(0 if tests_passed else 1)


if __name__ == "__main__":
    main()
