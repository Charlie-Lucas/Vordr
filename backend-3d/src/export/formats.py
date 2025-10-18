"""
Export module for CadQuery models to various formats.

Supports: STL, STEP, VRML, glTF (via conversion), and custom URDF.
"""

import cadquery as cq
from pathlib import Path
from typing import Optional, Dict, Any
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom


class ModelExporter:
    """Export CadQuery models to various formats."""
    
    @staticmethod
    def to_stl(
        model: cq.Workplane,
        filepath: Path,
        binary: bool = True,
        tolerance: float = 0.001,
    ) -> None:
        """
        Export model to STL format.
        
        Args:
            model: CadQuery Workplane model
            filepath: Output file path
            binary: Use binary STL format (more compact)
            tolerance: Mesh tolerance (mm)
        """
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        # Export to STL
        cq.exporters.export(
            model,
            str(filepath),
            tolerance=tolerance,
            angularTolerance=0.1,
        )
        
        print(f"✓ Exported STL: {filepath}")
    
    @staticmethod
    def to_step(
        model: cq.Workplane,
        filepath: Path,
    ) -> None:
        """
        Export model to STEP format (CAD interchange).
        
        Args:
            model: CadQuery Workplane model
            filepath: Output file path
        """
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        # Export to STEP
        cq.exporters.export(model, str(filepath))
        
        print(f"✓ Exported STEP: {filepath}")
    
    @staticmethod
    def to_vrml(
        model: cq.Workplane,
        filepath: Path,
    ) -> None:
        """
        Export model to VRML format.
        
        Args:
            model: CadQuery Workplane model
            filepath: Output file path
        """
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        # Export to VRML
        cq.exporters.export(model, str(filepath))
        
        print(f"✓ Exported VRML: {filepath}")
    
    @staticmethod
    def get_physical_properties(model: cq.Workplane, density: float = 1.0) -> Dict[str, Any]:
        """
        Calculate physical properties of the model.
        
        Args:
            model: CadQuery Workplane model
            density: Material density in g/cm³ (default: 1.0 for reference)
            
        Returns:
            Dictionary with volume, mass, center_of_mass, and inertia
        """
        # Get the solid - handle both Solid and Compound
        solid = model.val()
        
        # If it's a Compound, combine it into a single solid
        if hasattr(solid, 'Solids'):
            solids = solid.Solids()
            if solids:
                solid = solids[0]  # Use first solid for properties
        
        # Volume in mm³
        volume_mm3 = solid.Volume()
        volume_cm3 = volume_mm3 / 1000.0  # Convert to cm³
        
        # Mass in grams
        mass = volume_cm3 * density
        
        # Center of mass
        if hasattr(solid, 'CenterOfMass'):
            com = solid.CenterOfMass()
            center_of_mass = (com.x, com.y, com.z)
        else:
            # Fallback to center of bounding box
            bbox = solid.BoundingBox()
            center_of_mass = (
                (bbox.xmin + bbox.xmax) / 2,
                (bbox.ymin + bbox.ymax) / 2,
                (bbox.zmin + bbox.zmax) / 2,
            )
        
        # Moment of inertia
        if hasattr(solid, 'MatrixOfInertia'):
            inertia = solid.MatrixOfInertia()
        else:
            # Approximate inertia for simple box
            inertia = [1.0, 1.0, 1.0, 0.0, 0.0, 0.0]
        
        return {
            "volume_mm3": volume_mm3,
            "volume_cm3": volume_cm3,
            "mass_g": mass,
            "center_of_mass": center_of_mass,
            "inertia": inertia,
        }
    
    @staticmethod
    def to_urdf(
        model: cq.Workplane,
        name: str,
        output_dir: Path,
        density: float = 1.04,  # PLA density in g/cm³
        mesh_format: str = "stl",
    ) -> Path:
        """
        Export model as URDF with mesh file.
        
        Args:
            model: CadQuery Workplane model
            name: Name for the link/part
            output_dir: Output directory
            density: Material density in g/cm³
            mesh_format: Mesh format ('stl' or 'dae')
            
        Returns:
            Path to generated URDF file
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Export mesh
        mesh_dir = output_dir / "meshes"
        mesh_dir.mkdir(exist_ok=True)
        
        if mesh_format == "stl":
            mesh_file = mesh_dir / f"{name}.stl"
            ModelExporter.to_stl(model, mesh_file)
        else:
            raise ValueError(f"Unsupported mesh format: {mesh_format}")
        
        # Calculate physical properties
        props = ModelExporter.get_physical_properties(model, density)
        mass_kg = props["mass_g"] / 1000.0  # Convert to kg
        com = props["center_of_mass"]
        
        # Convert inertia to kg·m²
        # CadQuery returns inertia in g·mm², we need kg·m²
        inertia = props["inertia"]
        ixx = inertia[0] / 1e9  # g·mm² to kg·m²
        iyy = inertia[1] / 1e9
        izz = inertia[2] / 1e9
        ixy = inertia[3] / 1e9 if len(inertia) > 3 else 0.0
        ixz = inertia[4] / 1e9 if len(inertia) > 4 else 0.0
        iyz = inertia[5] / 1e9 if len(inertia) > 5 else 0.0
        
        # Create URDF structure
        robot = ET.Element("robot", name=name)
        
        # Link element
        link = ET.SubElement(robot, "link", name=name)
        
        # Visual
        visual = ET.SubElement(link, "visual")
        visual_origin = ET.SubElement(visual, "origin", xyz="0 0 0", rpy="0 0 0")
        visual_geometry = ET.SubElement(visual, "geometry")
        ET.SubElement(visual_geometry, "mesh", filename=f"meshes/{name}.{mesh_format}")
        
        # Collision (simplified - same as visual)
        collision = ET.SubElement(link, "collision")
        collision_origin = ET.SubElement(collision, "origin", xyz="0 0 0", rpy="0 0 0")
        collision_geometry = ET.SubElement(collision, "geometry")
        ET.SubElement(collision_geometry, "mesh", filename=f"meshes/{name}.{mesh_format}")
        
        # Inertial
        inertial = ET.SubElement(link, "inertial")
        com_str = f"{com[0]/1000:.6f} {com[1]/1000:.6f} {com[2]/1000:.6f}"  # mm to m
        ET.SubElement(inertial, "origin", xyz=com_str, rpy="0 0 0")
        ET.SubElement(inertial, "mass", value=f"{mass_kg:.6f}")
        ET.SubElement(
            inertial,
            "inertia",
            ixx=f"{ixx:.9f}",
            iyy=f"{iyy:.9f}",
            izz=f"{izz:.9f}",
            ixy=f"{ixy:.9f}",
            ixz=f"{ixz:.9f}",
            iyz=f"{iyz:.9f}",
        )
        
        # Pretty print XML
        xml_str = ET.tostring(robot, encoding="unicode")
        dom = minidom.parseString(xml_str)
        pretty_xml = dom.toprettyxml(indent="  ")
        
        # Remove extra blank lines
        pretty_xml = "\n".join([line for line in pretty_xml.split("\n") if line.strip()])
        
        # Write URDF file
        urdf_file = output_dir / f"{name}.urdf"
        urdf_file.write_text(pretty_xml)
        
        print(f"✓ Exported URDF: {urdf_file}")
        print(f"  - Mass: {mass_kg:.3f} kg")
        print(f"  - Volume: {props['volume_cm3']:.2f} cm³")
        print(f"  - COM: ({com[0]:.2f}, {com[1]:.2f}, {com[2]:.2f}) mm")
        
        return urdf_file
    
    @staticmethod
    def export_all_formats(
        model: cq.Workplane,
        name: str,
        output_dir: Path,
        formats: Optional[list] = None,
        density: float = 1.04,
    ) -> Dict[str, Path]:
        """
        Export model to multiple formats.
        
        Args:
            model: CadQuery Workplane model
            name: Name for the files
            output_dir: Output directory
            formats: List of formats to export ['stl', 'step', 'urdf']
            density: Material density for URDF (g/cm³)
            
        Returns:
            Dictionary mapping format to file path
        """
        if formats is None:
            formats = ["stl", "step", "urdf"]
        
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        exported_files = {}
        
        if "stl" in formats:
            stl_file = output_dir / f"{name}.stl"
            ModelExporter.to_stl(model, stl_file)
            exported_files["stl"] = stl_file
        
        if "step" in formats:
            step_file = output_dir / f"{name}.step"
            ModelExporter.to_step(model, step_file)
            exported_files["step"] = step_file
        
        if "urdf" in formats:
            urdf_dir = output_dir / name
            urdf_file = ModelExporter.to_urdf(model, name, urdf_dir, density)
            exported_files["urdf"] = urdf_file
        
        return exported_files


# Convenience function
def export_model(
    model: cq.Workplane,
    name: str,
    output_dir: Path = Path("artifacts"),
    formats: Optional[list] = None,
) -> Dict[str, Path]:
    """
    Quick export function for models.
    
    Args:
        model: CadQuery model
        name: Output filename base
        output_dir: Output directory
        formats: Formats to export
        
    Returns:
        Dictionary of exported file paths
    """
    return ModelExporter.export_all_formats(model, name, output_dir, formats)
