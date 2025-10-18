"""
Unit tests for geometry validation functionality.
"""

import pytest
import numpy as np
from pathlib import Path
from src.validation.geometry import GeometryValidator


class TestSTLValidation:
    """Test STL file validation."""

    def test_validate_existing_stl(self, geometry_validator):
        """Test validation of existing STL files."""
        # Use previously generated model
        stl_path = Path("artifacts/mount_bracket/mount_bracket.stl")
        
        if stl_path.exists():
            result = geometry_validator.validate_stl(stl_path)
            
            assert result is not None
            assert result["valid"] is True
            assert result["watertight"] is True
            assert result["volume"] > 0
            assert result["face_count"] > 0

    def test_validate_watertight(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir):
        """Test watertight validation."""
        output_path = clean_output_dir / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        assert result["watertight"] is True

    def test_validate_volume_positive(self, sample_wheel, model_exporter, geometry_validator, clean_output_dir):
        """Test that volume is positive."""
        output_path = clean_output_dir / "wheel.stl"
        model_exporter.to_stl(sample_wheel, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        assert result["volume"] > 0

    def test_validate_bounds(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir):
        """Test that bounding box is calculated."""
        output_path = clean_output_dir / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        assert "bounds" in result
        
        bounds = result["bounds"]
        assert len(bounds) == 2
        assert len(bounds[0]) == 3  # min point
        assert len(bounds[1]) == 3  # max point

    def test_validate_face_count(self, sample_servo_horn, model_exporter, geometry_validator, clean_output_dir):
        """Test that face count is reasonable."""
        output_path = clean_output_dir / "horn.stl"
        model_exporter.to_stl(sample_servo_horn, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        assert result["face_count"] > 0
        # Should have reasonable number of faces (not too few or too many)
        assert 10 < result["face_count"] < 100000

    def test_validate_self_intersections(self, sample_wheel, model_exporter, geometry_validator, clean_output_dir):
        """Test self-intersection detection."""
        output_path = clean_output_dir / "wheel.stl"
        model_exporter.to_stl(sample_wheel, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        # Our models should not have self-intersections
        assert result["self_intersecting"] is False


class TestDirectoryValidation:
    """Test batch validation of directories."""

    def test_validate_empty_directory(self, geometry_validator, clean_output_dir):
        """Test validation of empty directory."""
        results = geometry_validator.validate_directory(clean_output_dir)
        
        assert isinstance(results, list)
        assert len(results) == 0

    def test_validate_directory_with_models(self, all_robot_parts, model_exporter, geometry_validator, clean_output_dir):
        """Test validation of directory with multiple models."""
        # Export several models
        for name, part in all_robot_parts.items():
            output_path = clean_output_dir / f"{name}.stl"
            model_exporter.to_stl(part, output_path)
        
        results = geometry_validator.validate_directory(clean_output_dir)
        
        assert len(results) == len(all_robot_parts)
        # All should be valid
        assert all(r["valid"] for r in results)

    def test_validate_directory_recursive(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir):
        """Test recursive directory validation."""
        # Create nested structure
        subdir = clean_output_dir / "subdir"
        subdir.mkdir()
        
        model_exporter.to_stl(sample_bracket, clean_output_dir / "bracket1.stl")
        model_exporter.to_stl(sample_bracket, subdir / "bracket2.stl")
        
        results = geometry_validator.validate_directory(clean_output_dir)
        
        # Should find both files
        assert len(results) == 2


class TestPrintabilityChecks:
    """Test 3D printing validation."""

    def test_check_printability(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir):
        """Test basic printability check."""
        output_path = clean_output_dir / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        result = geometry_validator.check_printability(output_path)
        
        assert "manifold" in result
        assert "overhangs" in result
        assert "wall_thickness" in result

    def test_manifold_check(self, sample_wheel, model_exporter, geometry_validator, clean_output_dir):
        """Test manifold geometry check."""
        output_path = clean_output_dir / "wheel.stl"
        model_exporter.to_stl(sample_wheel, output_path)
        
        result = geometry_validator.check_printability(output_path)
        assert result["manifold"] is True

    def test_overhang_detection(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir):
        """Test overhang angle detection."""
        output_path = clean_output_dir / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        result = geometry_validator.check_printability(output_path, overhang_angle=45.0)
        
        assert "overhangs" in result
        assert isinstance(result["overhangs"], list)

    def test_wall_thickness_check(self, sample_servo_horn, model_exporter, geometry_validator, clean_output_dir):
        """Test wall thickness validation."""
        output_path = clean_output_dir / "horn.stl"
        model_exporter.to_stl(sample_servo_horn, output_path)
        
        result = geometry_validator.check_printability(output_path, min_wall_thickness=1.0)
        
        assert "wall_thickness" in result
        # Our models should have adequate wall thickness
        if result["wall_thickness"] is not None:
            assert result["wall_thickness"] >= 1.0


class TestValidationReports:
    """Test validation report generation."""

    def test_print_validation_report(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir, capsys):
        """Test that validation report can be printed."""
        output_path = clean_output_dir / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        geometry_validator.print_validation_report(result)
        
        captured = capsys.readouterr()
        assert "bracket.stl" in captured.out

    def test_report_contains_key_info(self, sample_wheel, model_exporter, geometry_validator, clean_output_dir, capsys):
        """Test that report contains important information."""
        output_path = clean_output_dir / "wheel.stl"
        model_exporter.to_stl(sample_wheel, output_path)
        
        result = geometry_validator.validate_stl(output_path)
        geometry_validator.print_validation_report(result)
        
        captured = capsys.readouterr()
        output = captured.out
        
        assert "Valid" in output or "valid" in output
        assert "watertight" in output.lower()
        assert "volume" in output.lower()


class TestValidationEdgeCases:
    """Test edge cases in validation."""

    def test_validate_nonexistent_file(self, geometry_validator):
        """Test validation of nonexistent file."""
        result = geometry_validator.validate_stl(Path("nonexistent.stl"))
        
        assert result["valid"] is False
        assert "error" in result

    def test_validate_invalid_stl(self, geometry_validator, clean_output_dir):
        """Test validation of invalid STL file."""
        # Create a fake STL file with invalid content
        fake_stl = clean_output_dir / "invalid.stl"
        fake_stl.write_text("This is not a valid STL file")
        
        result = geometry_validator.validate_stl(fake_stl)
        assert result["valid"] is False

    def test_validate_with_quiet_mode(self, sample_bracket, model_exporter, geometry_validator, clean_output_dir):
        """Test validation with quiet mode."""
        output_path = clean_output_dir / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        # Should not raise any exceptions
        result = geometry_validator.validate_stl(output_path)
        assert result is not None
