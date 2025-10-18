"""
Integration tests for complete modeling pipeline.

These tests verify that the entire workflow from generation to validation works correctly.
"""

import pytest
from pathlib import Path
from src.modeling.robot_parts import RobotParts
from src.export.formats import ModelExporter
from src.validation.geometry import GeometryValidator


class TestCompletePipeline:
    """Test complete modeling, export, and validation pipeline."""

    def test_bracket_pipeline(self, clean_output_dir):
        """Test complete pipeline for mount bracket."""
        # 1. Generate model
        robot_parts = RobotParts()
        bracket = robot_parts.mount_bracket()
        assert bracket is not None

        # 2. Export to all formats
        exporter = ModelExporter()
        base_path = clean_output_dir / "bracket"
        
        exporter.export_all_formats(
            bracket,
            base_path,
            robot_name="test_robot",
            link_name="bracket_link"
        )

        # 3. Verify all files exist
        assert (clean_output_dir / "bracket.stl").exists()
        assert (clean_output_dir / "bracket.step").exists()
        assert (clean_output_dir / "bracket.urdf").exists()

        # 4. Validate STL
        validator = GeometryValidator()
        result = validator.validate_stl(clean_output_dir / "bracket.stl")
        
        assert result["valid"] is True
        assert result["watertight"] is True
        assert result["volume"] > 0

    def test_all_parts_pipeline(self, clean_output_dir):
        """Test pipeline for all robot parts."""
        robot_parts = RobotParts()
        exporter = ModelExporter()
        validator = GeometryValidator()

        parts = {
            "mount_bracket": robot_parts.mount_bracket(),
            "servo_horn": robot_parts.servo_horn(),
            "motor_mount": robot_parts.motor_mount(),
            "wheel": robot_parts.wheel(),
            "spacer": robot_parts.spacer(),
        }

        for name, part in parts.items():
            # Export
            base_path = clean_output_dir / name
            exporter.export_all_formats(
                part,
                base_path,
                robot_name="test_robot",
                link_name=f"{name}_link"
            )

            # Validate
            stl_path = clean_output_dir / f"{name}.stl"
            result = validator.validate_stl(stl_path)
            
            assert result["valid"] is True, f"{name} failed validation"
            assert result["watertight"] is True, f"{name} not watertight"

    def test_custom_parameters_pipeline(self, clean_output_dir):
        """Test pipeline with custom parameters."""
        robot_parts = RobotParts()
        exporter = ModelExporter()
        validator = GeometryValidator()

        # Generate custom wheel
        wheel = robot_parts.wheel(
            diameter=100.0,
            width=20.0,
            spoke_count=8,
            shaft_diameter=8.0
        )

        # Export with custom density
        base_path = clean_output_dir / "custom_wheel"
        exporter.to_stl(wheel, clean_output_dir / "custom_wheel.stl", tolerance=0.01)
        exporter.to_urdf(
            wheel,
            clean_output_dir / "custom_wheel.urdf",
            robot_name="custom_robot",
            link_name="custom_wheel",
            density=2.7  # aluminum
        )

        # Validate
        result = validator.validate_stl(clean_output_dir / "custom_wheel.stl")
        assert result["valid"] is True

        # Check printability
        printability = validator.check_printability(clean_output_dir / "custom_wheel.stl")
        assert printability["manifold"] is True


class TestBatchOperations:
    """Test batch operations on multiple models."""

    def test_batch_generation(self, clean_output_dir):
        """Test generating multiple models in batch."""
        robot_parts = RobotParts()
        exporter = ModelExporter()

        # Generate all standard parts
        parts = [
            ("bracket1", robot_parts.mount_bracket(width=50, height=40)),
            ("bracket2", robot_parts.mount_bracket(width=60, height=50)),
            ("wheel1", robot_parts.wheel(diameter=60)),
            ("wheel2", robot_parts.wheel(diameter=80)),
            ("spacer1", robot_parts.spacer(height=5)),
            ("spacer2", robot_parts.spacer(height=10)),
        ]

        for name, part in parts:
            stl_path = clean_output_dir / f"{name}.stl"
            exporter.to_stl(part, stl_path)

        # Verify all created
        assert len(list(clean_output_dir.glob("*.stl"))) == len(parts)

    def test_batch_validation(self, clean_output_dir):
        """Test validating multiple models in batch."""
        robot_parts = RobotParts()
        exporter = ModelExporter()
        validator = GeometryValidator()

        # Generate several parts
        parts = {
            "bracket": robot_parts.mount_bracket(),
            "horn": robot_parts.servo_horn(),
            "mount": robot_parts.motor_mount(),
        }

        for name, part in parts.items():
            exporter.to_stl(part, clean_output_dir / f"{name}.stl")

        # Batch validate
        results = validator.validate_directory(clean_output_dir)

        assert len(results) == len(parts)
        assert all(r["valid"] for r in results)
        assert all(r["watertight"] for r in results)


class TestPhysicsIntegration:
    """Test integration of physical properties with export."""

    def test_physical_properties_in_urdf(self, clean_output_dir):
        """Test that URDF contains correct physical properties."""
        import xml.etree.ElementTree as ET

        robot_parts = RobotParts()
        exporter = ModelExporter()

        bracket = robot_parts.mount_bracket()
        urdf_path = clean_output_dir / "bracket.urdf"
        
        exporter.to_urdf(
            bracket,
            urdf_path,
            robot_name="test_robot",
            link_name="bracket_link",
            density=1.0
        )

        # Parse URDF
        tree = ET.parse(urdf_path)
        root = tree.getroot()

        # Find inertial element
        inertial = root.find(".//inertial")
        assert inertial is not None

        # Check mass
        mass_elem = inertial.find("mass")
        assert mass_elem is not None
        mass_value = float(mass_elem.get("value"))
        assert mass_value > 0

        # Check inertia
        inertia_elem = inertial.find("inertia")
        assert inertia_elem is not None
        
        for attr in ["ixx", "iyy", "izz", "ixy", "ixz", "iyz"]:
            value = float(inertia_elem.get(attr))
            assert value >= 0

    def test_mass_consistency_across_exports(self, clean_output_dir):
        """Test that mass calculation is consistent."""
        robot_parts = RobotParts()
        exporter = ModelExporter()

        wheel = robot_parts.wheel()
        
        # Get properties directly
        props1 = exporter.get_physical_properties(wheel, density=1.0)
        
        # Export to URDF and check mass matches
        import xml.etree.ElementTree as ET
        
        urdf_path = clean_output_dir / "wheel.urdf"
        exporter.to_urdf(
            wheel,
            urdf_path,
            robot_name="test_robot",
            link_name="wheel_link",
            density=1.0
        )
        
        tree = ET.parse(urdf_path)
        mass_elem = tree.find(".//mass")
        urdf_mass = float(mass_elem.get("value"))
        
        # Should be very close (within 1%)
        assert abs(urdf_mass - props1["mass"]) / props1["mass"] < 0.01


class TestErrorHandling:
    """Test error handling in the integrated pipeline."""

    def test_pipeline_with_invalid_output_path(self):
        """Test pipeline behavior with invalid paths."""
        robot_parts = RobotParts()
        exporter = ModelExporter()

        bracket = robot_parts.mount_bracket()
        
        # Try to export to a path with invalid characters (varies by OS)
        # This test might need adjustment based on OS
        invalid_path = Path("/invalid/path/that/does/not/exist/bracket.stl")
        
        # Should handle gracefully - either create dirs or raise clear error
        try:
            exporter.to_stl(bracket, invalid_path)
        except (PermissionError, FileNotFoundError, OSError):
            # Expected for truly invalid paths
            pass

    def test_validation_of_nonexistent_directory(self):
        """Test directory validation with nonexistent path."""
        validator = GeometryValidator()
        
        results = validator.validate_directory(Path("/nonexistent/path"))
        
        # Should return empty list or handle gracefully
        assert isinstance(results, list)

    def test_export_without_required_parameters(self, clean_output_dir):
        """Test URDF export without required robot/link names."""
        robot_parts = RobotParts()
        exporter = ModelExporter()

        bracket = robot_parts.mount_bracket()
        urdf_path = clean_output_dir / "bracket.urdf"
        
        # Should work with defaults or raise clear error
        try:
            exporter.to_urdf(bracket, urdf_path, robot_name="", link_name="")
        except ValueError:
            # Expected if empty names not allowed
            pass


class TestConvenienceFunctionsPipeline:
    """Test integration with convenience wrapper functions."""

    def test_standard_parts_pipeline(self, clean_output_dir):
        """Test pipeline with standard convenience functions."""
        robot_parts = RobotParts()
        exporter = ModelExporter()
        validator = GeometryValidator()

        standard_parts = {
            "servo_bracket": robot_parts.standard_servo_bracket(),
            "motor_mount": robot_parts.large_motor_mount(),
            "wheel": robot_parts.standard_wheel(),
        }

        for name, part in standard_parts.items():
            # Export and validate
            stl_path = clean_output_dir / f"{name}.stl"
            exporter.to_stl(part, stl_path)
            
            result = validator.validate_stl(stl_path)
            assert result["valid"] is True

    def test_convenience_parts_are_valid_for_simulation(self, clean_output_dir):
        """Test that convenience parts export properly for simulation."""
        robot_parts = RobotParts()
        exporter = ModelExporter()

        parts = {
            "servo_bracket": robot_parts.standard_servo_bracket(),
            "motor_mount": robot_parts.large_motor_mount(),
            "wheel": robot_parts.standard_wheel(),
        }

        for name, part in parts.items():
            urdf_path = clean_output_dir / f"{name}.urdf"
            exporter.to_urdf(
                part,
                urdf_path,
                robot_name=f"{name}_robot",
                link_name=name
            )

            # Check URDF is valid XML
            import xml.etree.ElementTree as ET
            tree = ET.parse(urdf_path)
            root = tree.getroot()
            
            assert root.tag == "robot"
            assert root.find(".//link") is not None


class TestDifferentTolerances:
    """Test integration with different export tolerances."""

    def test_tolerance_affects_file_size(self, clean_output_dir):
        """Test that tolerance affects mesh resolution."""
        robot_parts = RobotParts()
        exporter = ModelExporter()

        wheel = robot_parts.wheel()

        # Export with different tolerances
        high_res = clean_output_dir / "wheel_high_res.stl"
        low_res = clean_output_dir / "wheel_low_res.stl"

        exporter.to_stl(wheel, high_res, tolerance=0.001)
        exporter.to_stl(wheel, low_res, tolerance=0.1)

        # Higher tolerance (lower res) should create smaller file
        assert low_res.stat().st_size < high_res.stat().st_size

    def test_all_tolerances_produce_valid_meshes(self, clean_output_dir):
        """Test that different tolerances all produce valid meshes."""
        robot_parts = RobotParts()
        exporter = ModelExporter()
        validator = GeometryValidator()

        bracket = robot_parts.mount_bracket()

        tolerances = [0.001, 0.01, 0.1]

        for tol in tolerances:
            stl_path = clean_output_dir / f"bracket_tol_{tol}.stl"
            exporter.to_stl(bracket, stl_path, tolerance=tol)

            result = validator.validate_stl(stl_path)
            assert result["valid"] is True
            assert result["watertight"] is True
