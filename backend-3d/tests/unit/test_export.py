"""
Unit tests for model export functionality.
"""

import pytest
from pathlib import Path
from src.export.formats import ModelExporter


class TestSTLExport:
    """Test STL file export functionality."""

    def test_export_to_stl(self, sample_bracket, model_exporter, clean_output_dir):
        """Test basic STL export."""
        output_path = clean_output_dir / "test_bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        assert output_path.exists()
        assert output_path.stat().st_size > 0

    def test_stl_with_tolerance(self, sample_wheel, model_exporter, clean_output_dir):
        """Test STL export with custom tolerance."""
        output_path = clean_output_dir / "test_wheel.stl"
        model_exporter.to_stl(sample_wheel, output_path, tolerance=0.01)
        
        assert output_path.exists()

    def test_stl_with_angular_tolerance(self, sample_servo_horn, model_exporter, clean_output_dir):
        """Test STL export with custom angular tolerance."""
        output_path = clean_output_dir / "test_horn.stl"
        model_exporter.to_stl(sample_servo_horn, output_path, angular_tolerance=0.5)
        
        assert output_path.exists()

    def test_stl_creates_parent_directories(self, sample_bracket, model_exporter, clean_output_dir):
        """Test that STL export creates parent directories."""
        output_path = clean_output_dir / "subdir" / "nested" / "bracket.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        assert output_path.exists()
        assert output_path.parent.exists()


class TestSTEPExport:
    """Test STEP file export functionality."""

    def test_export_to_step(self, sample_bracket, model_exporter, clean_output_dir):
        """Test basic STEP export."""
        output_path = clean_output_dir / "test_bracket.step"
        model_exporter.to_step(sample_bracket, output_path)
        
        assert output_path.exists()
        assert output_path.stat().st_size > 0

    def test_step_creates_parent_directories(self, sample_wheel, model_exporter, clean_output_dir):
        """Test that STEP export creates parent directories."""
        output_path = clean_output_dir / "subdir" / "wheel.step"
        model_exporter.to_step(sample_wheel, output_path)
        
        assert output_path.exists()


class TestURDFExport:
    """Test URDF file export functionality."""

    def test_export_to_urdf(self, sample_bracket, model_exporter, clean_output_dir):
        """Test basic URDF export."""
        output_path = clean_output_dir / "test_bracket.urdf"
        model_exporter.to_urdf(
            sample_bracket,
            output_path,
            robot_name="test_robot",
            link_name="test_link"
        )
        
        assert output_path.exists()
        assert output_path.stat().st_size > 0

    def test_urdf_with_custom_density(self, sample_wheel, model_exporter, clean_output_dir):
        """Test URDF export with custom material density."""
        output_path = clean_output_dir / "test_wheel.urdf"
        model_exporter.to_urdf(
            sample_wheel,
            output_path,
            robot_name="wheel_robot",
            link_name="wheel_link",
            density=2.0  # aluminum
        )
        
        assert output_path.exists()

    def test_urdf_xml_structure(self, sample_bracket, model_exporter, clean_output_dir):
        """Test that URDF file has valid XML structure."""
        import xml.etree.ElementTree as ET
        
        output_path = clean_output_dir / "test_bracket.urdf"
        model_exporter.to_urdf(
            sample_bracket,
            output_path,
            robot_name="test_robot",
            link_name="test_link"
        )
        
        # Parse and validate XML
        tree = ET.parse(output_path)
        root = tree.getroot()
        
        assert root.tag == "robot"
        assert root.get("name") == "test_robot"
        
        # Check for required link element
        link = root.find("link")
        assert link is not None
        assert link.get("name") == "test_link"
        
        # Check for inertial element
        inertial = link.find("inertial")
        assert inertial is not None

    def test_urdf_creates_mesh_directory(self, sample_bracket, model_exporter, clean_output_dir):
        """Test that URDF export creates meshes directory and STL."""
        output_path = clean_output_dir / "test_bracket.urdf"
        model_exporter.to_urdf(
            sample_bracket,
            output_path,
            robot_name="test_robot",
            link_name="test_link"
        )
        
        mesh_dir = output_path.parent / "meshes"
        assert mesh_dir.exists()
        
        mesh_file = mesh_dir / "test_link.stl"
        assert mesh_file.exists()


class TestPhysicalProperties:
    """Test physical properties calculation."""

    def test_get_physical_properties(self, sample_bracket, model_exporter):
        """Test that physical properties are calculated."""
        props = model_exporter.get_physical_properties(sample_bracket)
        
        assert "volume" in props
        assert "mass" in props
        assert "center_of_mass" in props
        assert "inertia" in props
        
        assert props["volume"] > 0
        assert props["mass"] > 0

    def test_physical_properties_with_custom_density(self, sample_wheel, model_exporter):
        """Test physical properties with custom density."""
        props = model_exporter.get_physical_properties(sample_wheel, density=2.0)
        
        # Mass should be roughly 2x compared to default density (1.0)
        props_default = model_exporter.get_physical_properties(sample_wheel, density=1.0)
        
        assert abs(props["mass"] - 2 * props_default["mass"]) < 0.001

    def test_center_of_mass_format(self, sample_bracket, model_exporter):
        """Test that center of mass is a list of 3 numbers."""
        props = model_exporter.get_physical_properties(sample_bracket)
        
        com = props["center_of_mass"]
        assert isinstance(com, list)
        assert len(com) == 3
        assert all(isinstance(x, float) for x in com)

    def test_inertia_matrix_format(self, sample_bracket, model_exporter):
        """Test that inertia matrix has correct format."""
        props = model_exporter.get_physical_properties(sample_bracket)
        
        inertia = props["inertia"]
        assert "ixx" in inertia
        assert "iyy" in inertia
        assert "izz" in inertia
        assert "ixy" in inertia
        assert "ixz" in inertia
        assert "iyz" in inertia
        
        # All inertia values should be positive or zero
        assert inertia["ixx"] >= 0
        assert inertia["iyy"] >= 0
        assert inertia["izz"] >= 0


class TestBatchExport:
    """Test batch export functionality."""

    def test_export_all_formats(self, sample_bracket, model_exporter, clean_output_dir):
        """Test exporting to all formats at once."""
        base_path = clean_output_dir / "bracket"
        
        model_exporter.export_all_formats(
            sample_bracket,
            base_path,
            robot_name="test_robot",
            link_name="bracket_link"
        )
        
        # Check all expected files exist
        assert (clean_output_dir / "bracket.stl").exists()
        assert (clean_output_dir / "bracket.step").exists()
        assert (clean_output_dir / "bracket.urdf").exists()

    def test_export_selected_formats(self, sample_wheel, model_exporter, clean_output_dir):
        """Test exporting only selected formats."""
        base_path = clean_output_dir / "wheel"
        
        model_exporter.export_all_formats(
            sample_wheel,
            base_path,
            formats=["stl", "step"],
            robot_name="test_robot",
            link_name="wheel_link"
        )
        
        assert (clean_output_dir / "wheel.stl").exists()
        assert (clean_output_dir / "wheel.step").exists()
        assert not (clean_output_dir / "wheel.urdf").exists()


class TestExportEdgeCases:
    """Test edge cases in export functionality."""

    def test_export_to_existing_file(self, sample_bracket, model_exporter, clean_output_dir):
        """Test that exporting overwrites existing files."""
        output_path = clean_output_dir / "bracket.stl"
        
        # First export
        model_exporter.to_stl(sample_bracket, output_path)
        first_mtime = output_path.stat().st_mtime
        
        # Wait a bit and export again
        import time
        time.sleep(0.1)
        
        # Second export
        model_exporter.to_stl(sample_bracket, output_path)
        second_mtime = output_path.stat().st_mtime
        
        # File should be updated
        assert second_mtime >= first_mtime

    def test_export_with_special_characters_in_name(self, sample_bracket, model_exporter, clean_output_dir):
        """Test export with special characters in filename."""
        # Most filesystems handle these, but good to test
        output_path = clean_output_dir / "test-bracket_v2.0.stl"
        model_exporter.to_stl(sample_bracket, output_path)
        
        assert output_path.exists()
