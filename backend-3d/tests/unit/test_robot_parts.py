"""
Unit tests for robot_parts.py parametric modeling functions.
"""

import pytest
import cadquery as cq
from src.modeling.robot_parts import RobotParts


class TestMountBracket:
    """Test the mount_bracket parametric model."""

    def test_default_parameters(self, robot_parts):
        """Test bracket creation with default parameters."""
        result = robot_parts.mount_bracket()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_custom_dimensions(self, robot_parts):
        """Test bracket with custom dimensions."""
        result = robot_parts.mount_bracket(
            width=60.0,
            height=40.0,
            thickness=4.0
        )
        assert result is not None
        # Check bounding box
        bbox = result.val().BoundingBox()
        assert abs(bbox.xlen - 60.0) < 1.0
        assert abs(bbox.ylen - 40.0) < 1.0

    def test_hole_parameters(self, robot_parts):
        """Test bracket with different hole configurations."""
        result = robot_parts.mount_bracket(
            hole_diameter=6.0,
            hole_spacing=45.0
        )
        assert result is not None

    def test_fillet_parameter(self, robot_parts):
        """Test bracket with custom fillet radius."""
        result = robot_parts.mount_bracket(fillet_radius=5.0)
        assert result is not None

    def test_chamfer_parameter(self, robot_parts):
        """Test bracket with custom chamfer."""
        result = robot_parts.mount_bracket(chamfer_size=1.5)
        assert result is not None

    def test_zero_chamfer(self, robot_parts):
        """Test bracket with no chamfer."""
        result = robot_parts.mount_bracket(chamfer_size=0.0)
        assert result is not None

    def test_minimum_dimensions(self, robot_parts):
        """Test bracket with minimum viable dimensions."""
        result = robot_parts.mount_bracket(
            width=20.0,
            height=20.0,
            thickness=2.0,
            hole_diameter=3.0,
            hole_spacing=10.0
        )
        assert result is not None

    def test_large_dimensions(self, robot_parts):
        """Test bracket with large dimensions."""
        result = robot_parts.mount_bracket(
            width=200.0,
            height=150.0,
            thickness=10.0
        )
        assert result is not None
        bbox = result.val().BoundingBox()
        assert bbox.xlen > 150.0


class TestServoHorn:
    """Test the servo_horn parametric model."""

    def test_default_parameters(self, robot_parts):
        """Test servo horn with default parameters."""
        result = robot_parts.servo_horn()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_custom_dimensions(self, robot_parts):
        """Test servo horn with custom dimensions."""
        result = robot_parts.servo_horn(
            outer_diameter=25.0,
            thickness=4.0
        )
        assert result is not None

    def test_spline_parameters(self, robot_parts):
        """Test servo horn with different spline configurations."""
        result = robot_parts.servo_horn(
            spline_count=30,
            inner_diameter=6.0
        )
        assert result is not None

    def test_hole_parameters(self, robot_parts):
        """Test servo horn with custom hole configuration."""
        result = robot_parts.servo_horn(
            mounting_holes_diameter=2.0,
            mounting_holes_count=6
        )
        assert result is not None

    def test_minimum_dimensions(self, robot_parts):
        """Test servo horn with minimum dimensions."""
        result = robot_parts.servo_horn(
            outer_diameter=15.0,
            thickness=2.0
        )
        assert result is not None


class TestMotorMount:
    """Test the motor_mount parametric model."""

    def test_default_parameters(self, robot_parts):
        """Test motor mount with default parameters."""
        result = robot_parts.motor_mount()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_custom_dimensions(self, robot_parts):
        """Test motor mount with custom dimensions."""
        result = robot_parts.motor_mount(
            mount_width=60.0,
            mount_height=60.0,
            mount_thickness=6.0
        )
        assert result is not None

    def test_motor_parameters(self, robot_parts):
        """Test motor mount with different motor configurations."""
        result = robot_parts.motor_mount(
            motor_diameter=35.0,
            hole_diameter=4.0,
            hole_spacing=40.0
        )
        assert result is not None

    def test_clearance_parameter(self, robot_parts):
        """Test motor mount with custom clearance."""
        result = robot_parts.motor_mount(
            motor_diameter=30.0,
            clearance=0.5
        )
        assert result is not None


class TestWheel:
    """Test the wheel parametric model."""

    def test_default_parameters(self, robot_parts):
        """Test wheel with default parameters."""
        result = robot_parts.wheel()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_custom_dimensions(self, robot_parts):
        """Test wheel with custom dimensions."""
        result = robot_parts.wheel(
            diameter=80.0,
            width=15.0,
            hub_diameter=25.0
        )
        assert result is not None

    def test_spoke_parameters(self, robot_parts):
        """Test wheel with different spoke configurations."""
        result = robot_parts.wheel(
            spoke_count=8,
            spoke_thickness=4.0
        )
        assert result is not None

    def test_shaft_parameters(self, robot_parts):
        """Test wheel with custom shaft hole."""
        result = robot_parts.wheel(shaft_diameter=8.0)
        assert result is not None

    def test_minimum_spokes(self, robot_parts):
        """Test wheel with minimum number of spokes."""
        result = robot_parts.wheel(spoke_count=3)
        assert result is not None

    def test_many_spokes(self, robot_parts):
        """Test wheel with many spokes."""
        result = robot_parts.wheel(spoke_count=12)
        assert result is not None


class TestSpacer:
    """Test the spacer parametric model."""

    def test_default_parameters(self, robot_parts):
        """Test spacer with default parameters."""
        result = robot_parts.spacer()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_custom_dimensions(self, robot_parts):
        """Test spacer with custom dimensions."""
        result = robot_parts.spacer(
            outer_diameter=15.0,
            inner_diameter=6.0,
            height=12.0
        )
        assert result is not None

    def test_chamfer_parameter(self, robot_parts):
        """Test spacer with custom chamfer."""
        result = robot_parts.spacer(chamfer_size=1.0)
        assert result is not None

    def test_zero_chamfer(self, robot_parts):
        """Test spacer with no chamfer."""
        result = robot_parts.spacer(chamfer_size=0.0)
        assert result is not None

    def test_thin_wall(self, robot_parts):
        """Test spacer with thin wall thickness."""
        result = robot_parts.spacer(
            outer_diameter=10.0,
            inner_diameter=8.0
        )
        assert result is not None

    def test_thick_wall(self, robot_parts):
        """Test spacer with thick wall."""
        result = robot_parts.spacer(
            outer_diameter=20.0,
            inner_diameter=6.0
        )
        assert result is not None


class TestConvenienceFunctions:
    """Test convenience wrapper functions."""

    def test_standard_servo_bracket(self):
        """Test standard servo bracket creation."""
        from src.modeling.robot_parts import standard_servo_bracket
        result = standard_servo_bracket()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_large_motor_mount(self):
        """Test large motor mount creation."""
        from src.modeling.robot_parts import large_motor_mount
        result = large_motor_mount()
        assert result is not None
        assert isinstance(result, cq.Workplane)

    def test_standard_wheel(self):
        """Test standard wheel creation."""
        from src.modeling.robot_parts import standard_wheel
        result = standard_wheel()
        assert result is not None
        assert isinstance(result, cq.Workplane)


class TestEdgeCases:
    """Test edge cases and error conditions."""

    def test_invalid_hole_spacing(self, robot_parts):
        """Test that hole spacing larger than part dimensions is handled."""
        # Should not crash, might adjust internally or skip holes
        result = robot_parts.mount_bracket(
            width=30.0,
            hole_spacing=50.0
        )
        assert result is not None

    def test_very_small_dimensions(self, robot_parts):
        """Test with very small dimensions."""
        result = robot_parts.spacer(
            outer_diameter=5.0,
            inner_diameter=3.0,
            height=2.0
        )
        assert result is not None

    def test_zero_spokes(self, robot_parts):
        """Test wheel with zero spokes (should still work, no spokes added)."""
        # With 0 spokes, it should just create rim and hub without spokes
        result = robot_parts.wheel(spoke_count=0)
        assert result is not None
