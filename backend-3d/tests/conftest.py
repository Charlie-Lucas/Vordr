"""
Pytest configuration and shared fixtures for all tests.
"""

import pytest
from pathlib import Path
import tempfile
import shutil
import cadquery as cq
from src.modeling.robot_parts import RobotParts
from src.export.formats import ModelExporter
from src.validation.geometry import GeometryValidator


@pytest.fixture(scope="session")
def test_output_dir():
    """Create a temporary directory for test outputs."""
    temp_dir = Path(tempfile.mkdtemp(prefix="vordr_test_"))
    yield temp_dir
    # Cleanup after all tests
    if temp_dir.exists():
        shutil.rmtree(temp_dir)


@pytest.fixture(scope="function")
def clean_output_dir(test_output_dir):
    """Provide a clean output directory for each test."""
    test_dir = test_output_dir / "test_run"
    test_dir.mkdir(exist_ok=True, parents=True)
    yield test_dir
    # Clean up after each test
    if test_dir.exists():
        shutil.rmtree(test_dir)


@pytest.fixture
def robot_parts():
    """Provide a RobotParts instance."""
    return RobotParts()


@pytest.fixture
def model_exporter():
    """Provide a ModelExporter instance."""
    return ModelExporter()


@pytest.fixture
def geometry_validator():
    """Provide a GeometryValidator instance."""
    return GeometryValidator()


@pytest.fixture
def simple_workplane():
    """Provide a simple CadQuery workplane."""
    return cq.Workplane("XY")


@pytest.fixture
def sample_bracket(robot_parts):
    """Provide a sample mount bracket for testing."""
    return robot_parts.mount_bracket()


@pytest.fixture
def sample_wheel(robot_parts):
    """Provide a sample wheel for testing."""
    return robot_parts.wheel()


@pytest.fixture
def sample_servo_horn(robot_parts):
    """Provide a sample servo horn for testing."""
    return robot_parts.servo_horn()


@pytest.fixture(params=[
    "mount_bracket",
    "servo_horn",
    "motor_mount",
    "wheel",
    "spacer",
])
def any_robot_part(request, robot_parts):
    """Parametrized fixture that provides each robot part type."""
    method = getattr(robot_parts, request.param)
    return method()


@pytest.fixture
def all_robot_parts(robot_parts):
    """Provide a dictionary of all robot parts."""
    return {
        "mount_bracket": robot_parts.mount_bracket(),
        "servo_horn": robot_parts.servo_horn(),
        "motor_mount": robot_parts.motor_mount(),
        "wheel": robot_parts.wheel(),
        "spacer": robot_parts.spacer(),
    }
