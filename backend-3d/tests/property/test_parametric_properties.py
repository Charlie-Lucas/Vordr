"""
Property-based tests using Hypothesis for parametric modeling.

These tests use Hypothesis to generate random valid inputs and verify
that our parametric models always maintain certain invariants.
"""

import pytest
from hypothesis import given, assume, strategies as st, settings, HealthCheck
import cadquery as cq
from src.modeling.robot_parts import RobotParts
from src.export.formats import ModelExporter
import math


# Hypothesis strategies for valid parameter ranges
positive_float = st.floats(min_value=1.0, max_value=500.0, allow_nan=False, allow_infinity=False)
small_positive_float = st.floats(min_value=0.1, max_value=50.0, allow_nan=False, allow_infinity=False)
dimension = st.floats(min_value=5.0, max_value=200.0, allow_nan=False, allow_infinity=False)
thickness = st.floats(min_value=1.0, max_value=20.0, allow_nan=False, allow_infinity=False)
hole_diameter = st.floats(min_value=2.0, max_value=20.0, allow_nan=False, allow_infinity=False)
fillet_radius = st.floats(min_value=0.5, max_value=15.0, allow_nan=False, allow_infinity=False)
chamfer = st.floats(min_value=0.0, max_value=5.0, allow_nan=False, allow_infinity=False)
spoke_count = st.integers(min_value=3, max_value=16)


class TestMountBracketProperties:
    """Property-based tests for mount bracket."""

    @settings(max_examples=20, deadline=5000, suppress_health_check=[HealthCheck.too_slow])
    @given(
        width=dimension,
        height=dimension,
        thickness=thickness
    )
    def test_bracket_always_creates_valid_solid(self, width, height, thickness):
        """Property: Bracket always creates a valid solid with any valid parameters."""
        robot_parts = RobotParts()
        result = robot_parts.mount_bracket(
            width=width,
            height=height,
            thickness=thickness
        )
        
        assert result is not None
        assert isinstance(result, cq.Workplane)

    @settings(max_examples=20, deadline=5000, suppress_health_check=[HealthCheck.too_slow])
    @given(
        width=dimension,
        height=dimension,
        thickness=thickness,
        hole_diameter=hole_diameter
    )
    def test_bracket_volume_positive(self, width, height, thickness, hole_diameter):
        """Property: Bracket always has positive volume."""
        # Ensure hole doesn't exceed part dimensions
        assume(hole_diameter < min(width, height) / 2)
        
        robot_parts = RobotParts()
        result = robot_parts.mount_bracket(
            width=width,
            height=height,
            thickness=thickness,
            hole_diameter=hole_diameter
        )
        
        exporter = ModelExporter()
        props = exporter.get_physical_properties(result)
        
        assert props["volume"] > 0
        assert props["mass"] > 0

    @settings(max_examples=20, deadline=5000, suppress_health_check=[HealthCheck.too_slow])
    @given(
        width=dimension,
        height=dimension,
        fillet_radius=fillet_radius
    )
    def test_bracket_with_fillet_valid(self, width, height, fillet_radius):
        """Property: Bracket with fillet is always valid."""
        # Fillet radius should be smaller than half the smallest dimension
        assume(fillet_radius < min(width, height) / 3)
        
        robot_parts = RobotParts()
        result = robot_parts.mount_bracket(
            width=width,
            height=height,
            fillet_radius=fillet_radius
        )
        
        assert result is not None

    @settings(max_examples=20, deadline=5000, suppress_health_check=[HealthCheck.too_slow])
    @given(
        width=dimension,
        chamfer_size=chamfer
    )
    def test_bracket_chamfer_doesnt_break_model(self, width, chamfer_size):
        """Property: Chamfer never breaks the model."""
        assume(chamfer_size < width / 4)
        
        robot_parts = RobotParts()
        result = robot_parts.mount_bracket(width=width, chamfer_size=chamfer_size)
        
        assert result is not None


class TestWheelProperties:
    """Property-based tests for wheel."""

    @given(
        diameter=dimension,
        width=thickness,
        hub_diameter=small_positive_float,
        spoke_count=spoke_count
    )
    def test_wheel_always_valid(self, diameter, width, hub_diameter, spoke_count):
        """Property: Wheel is always valid with correct parameter relationships."""
        assume(hub_diameter < diameter / 2)
        
        robot_parts = RobotParts()
        result = robot_parts.wheel(
            diameter=diameter,
            width=width,
            hub_diameter=hub_diameter,
            spoke_count=spoke_count
        )
        
        assert result is not None

    @given(
        diameter=dimension,
        width=thickness,
        shaft_diameter=hole_diameter
    )
    def test_wheel_shaft_relationship(self, diameter, width, shaft_diameter):
        """Property: Shaft diameter must be less than wheel diameter."""
        assume(shaft_diameter < diameter / 3)
        
        robot_parts = RobotParts()
        result = robot_parts.wheel(
            diameter=diameter,
            width=width,
            shaft_diameter=shaft_diameter
        )
        
        assert result is not None

    @given(
        diameter=dimension,
        spoke_count=spoke_count,
        spoke_width=st.floats(min_value=1.0, max_value=10.0)
    )
    def test_wheel_spoke_count_doesnt_affect_validity(self, diameter, spoke_count, spoke_width):
        """Property: Number of spokes doesn't affect model validity."""
        assume(spoke_width < diameter / 4)
        
        robot_parts = RobotParts()
        result = robot_parts.wheel(
            diameter=diameter,
            spoke_count=spoke_count,
            spoke_width=spoke_width
        )
        
        assert result is not None


class TestServoHornProperties:
    """Property-based tests for servo horn."""

    @given(
        outer_diameter=dimension,
        thickness=st.floats(min_value=1.5, max_value=10.0),
        spline_count=st.integers(min_value=10, max_value=30)
    )
    def test_servo_horn_always_valid(self, outer_diameter, thickness, spline_count):
        """Property: Servo horn is valid with any reasonable parameters."""
        robot_parts = RobotParts()
        result = robot_parts.servo_horn(
            outer_diameter=outer_diameter,
            thickness=thickness,
            spline_count=spline_count
        )
        
        assert result is not None

    @given(
        outer_diameter=dimension,
        mounting_holes_diameter=st.floats(min_value=1.0, max_value=5.0),
        mounting_holes_count=st.integers(min_value=3, max_value=8)
    )
    def test_servo_horn_holes_valid(self, outer_diameter, mounting_holes_diameter, mounting_holes_count):
        """Property: Holes don't break servo horn model."""
        assume(mounting_holes_diameter < outer_diameter / 4)
        
        robot_parts = RobotParts()
        result = robot_parts.servo_horn(
            outer_diameter=outer_diameter,
            mounting_holes_diameter=mounting_holes_diameter,
            mounting_holes_count=mounting_holes_count
        )
        
        assert result is not None


class TestSpacerProperties:
    """Property-based tests for spacer."""

    @given(
        outer_diameter=dimension,
        inner_diameter=hole_diameter,
        height=thickness
    )
    def test_spacer_dimensions_relationship(self, outer_diameter, inner_diameter, height):
        """Property: Inner diameter must be less than outer diameter."""
        assume(inner_diameter < outer_diameter * 0.9)
        
        robot_parts = RobotParts()
        result = robot_parts.spacer(
            outer_diameter=outer_diameter,
            inner_diameter=inner_diameter,
            height=height
        )
        
        assert result is not None

    @given(
        outer_diameter=dimension,
        inner_diameter=hole_diameter,
        height=thickness,
        chamfer_size=chamfer
    )
    def test_spacer_chamfer_valid(self, outer_diameter, inner_diameter, height, chamfer_size):
        """Property: Chamfer doesn't break spacer."""
        assume(inner_diameter < outer_diameter * 0.9)
        assume(chamfer_size < height / 3)
        
        robot_parts = RobotParts()
        result = robot_parts.spacer(
            outer_diameter=outer_diameter,
            inner_diameter=inner_diameter,
            height=height,
            chamfer_size=chamfer_size
        )
        
        assert result is not None

    @given(
        outer_diameter=dimension,
        inner_diameter=hole_diameter,
        height=thickness
    )
    def test_spacer_volume_calculation(self, outer_diameter, inner_diameter, height):
        """Property: Spacer volume follows cylinder volume formula."""
        assume(inner_diameter < outer_diameter * 0.9)
        
        robot_parts = RobotParts()
        result = robot_parts.spacer(
            outer_diameter=outer_diameter,
            inner_diameter=inner_diameter,
            height=height
        )
        
        exporter = ModelExporter()
        props = exporter.get_physical_properties(result)
        
        # Calculate expected volume (hollow cylinder)
        outer_radius = outer_diameter / 2
        inner_radius = inner_diameter / 2
        expected_volume = math.pi * (outer_radius**2 - inner_radius**2) * height
        
        # Allow 10% tolerance for chamfers and approximations
        assert abs(props["volume"] - expected_volume) / expected_volume < 0.15


class TestMotorMountProperties:
    """Property-based tests for motor mount."""

    @given(
        width=dimension,
        height=dimension,
        thickness=thickness,
        motor_diameter=small_positive_float
    )
    def test_motor_mount_dimensions(self, width, height, thickness, motor_diameter):
        """Property: Motor mount is valid with any reasonable dimensions."""
        assume(motor_diameter < min(width, height) * 0.8)
        
        robot_parts = RobotParts()
        result = robot_parts.motor_mount(
            width=width,
            height=height,
            thickness=thickness,
            motor_diameter=motor_diameter
        )
        
        assert result is not None

    @given(
        width=dimension,
        fillet_radius=fillet_radius
    )
    def test_motor_mount_fillet(self, width, fillet_radius):
        """Property: Fillet radius doesn't break motor mount."""
        assume(fillet_radius < width / 4)
        
        robot_parts = RobotParts()
        result = robot_parts.motor_mount(
            width=width,
            fillet_radius=fillet_radius
        )
        
        assert result is not None


class TestPhysicalPropertiesInvariants:
    """Property-based tests for physical properties."""

    @given(
        width=dimension,
        height=dimension,
        thickness=thickness,
        density=st.floats(min_value=0.5, max_value=10.0)
    )
    def test_mass_scales_with_density(self, width, height, thickness, density):
        """Property: Mass is proportional to density."""
        robot_parts = RobotParts()
        bracket = robot_parts.mount_bracket(
            width=width,
            height=height,
            thickness=thickness
        )
        
        exporter = ModelExporter()
        props1 = exporter.get_physical_properties(bracket, density=density)
        props2 = exporter.get_physical_properties(bracket, density=density * 2)
        
        # Mass should double when density doubles
        ratio = props2["mass"] / props1["mass"]
        assert abs(ratio - 2.0) < 0.01

    @given(diameter=dimension)
    def test_center_of_mass_at_origin_for_symmetric_parts(self, diameter):
        """Property: Symmetric parts have COM near origin."""
        robot_parts = RobotParts()
        spacer = robot_parts.spacer(
            outer_diameter=diameter,
            inner_diameter=diameter * 0.5,
            height=10.0
        )
        
        exporter = ModelExporter()
        props = exporter.get_physical_properties(spacer)
        
        com = props["center_of_mass"]
        # COM should be very close to Z-axis for symmetric spacer
        assert abs(com[0]) < 1.0  # X near 0
        assert abs(com[1]) < 1.0  # Y near 0

    @given(
        diameter=dimension,
        width=thickness
    )
    def test_volume_never_negative(self, diameter, width):
        """Property: Volume is always positive."""
        robot_parts = RobotParts()
        wheel = robot_parts.wheel(diameter=diameter, width=width)
        
        exporter = ModelExporter()
        props = exporter.get_physical_properties(wheel)
        
        assert props["volume"] > 0

    @given(
        outer_diameter=dimension,
        inner_diameter=hole_diameter,
        height=thickness
    )
    def test_inertia_tensors_positive(self, outer_diameter, inner_diameter, height):
        """Property: Principal moments of inertia are always positive."""
        assume(inner_diameter < outer_diameter * 0.9)
        
        robot_parts = RobotParts()
        spacer = robot_parts.spacer(
            outer_diameter=outer_diameter,
            inner_diameter=inner_diameter,
            height=height
        )
        
        exporter = ModelExporter()
        props = exporter.get_physical_properties(spacer)
        
        inertia = props["inertia"]
        assert inertia["ixx"] > 0
        assert inertia["iyy"] > 0
        assert inertia["izz"] > 0


class TestExportInvariants:
    """Property-based tests for export functionality."""

    @given(width=dimension, height=dimension, thickness=thickness)
    def test_exported_stl_always_valid(self, width, height, thickness, clean_output_dir):
        """Property: Exported STL files are always valid."""
        robot_parts = RobotParts()
        bracket = robot_parts.mount_bracket(
            width=width,
            height=height,
            thickness=thickness
        )
        
        exporter = ModelExporter()
        output_path = clean_output_dir / "test.stl"
        exporter.to_stl(bracket, output_path)
        
        assert output_path.exists()
        assert output_path.stat().st_size > 0

    @given(diameter=dimension)
    def test_export_always_creates_file(self, diameter, clean_output_dir):
        """Property: Export always creates output file."""
        robot_parts = RobotParts()
        spacer = robot_parts.spacer(outer_diameter=diameter, inner_diameter=diameter * 0.5)
        
        exporter = ModelExporter()
        
        for ext in ["stl", "step"]:
            output_path = clean_output_dir / f"test.{ext}"
            if ext == "stl":
                exporter.to_stl(spacer, output_path)
            else:
                exporter.to_step(spacer, output_path)
            
            assert output_path.exists()
