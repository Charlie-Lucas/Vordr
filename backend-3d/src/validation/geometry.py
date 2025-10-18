"""
Geometry validation utilities for 3D models.

Validates meshes for common issues like:
- Non-watertight geometry
- Zero volume
- Self-intersections
- Inverted normals
"""

import trimesh
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple, Any


class GeometryValidator:
    """Validate 3D geometry for manufacturing and simulation."""
    
    @staticmethod
    def validate_stl(filepath: Path) -> Dict[str, Any]:
        """
        Validate an STL file for common issues.
        
        Args:
            filepath: Path to STL file
            
        Returns:
            Dictionary with validation results
        """
        filepath = Path(filepath)
        
        if not filepath.exists():
            return {
                "valid": False,
                "error": f"File not found: {filepath}",
            }
        
        try:
            mesh = trimesh.load(str(filepath))
        except Exception as e:
            return {
                "valid": False,
                "error": f"Failed to load mesh: {e}",
            }
        
        # Run validation checks
        issues = []
        warnings = []
        
        # Check if watertight
        if not mesh.is_watertight:
            issues.append("Mesh is not watertight (has holes or gaps)")
        
        # Check volume
        if mesh.volume <= 0:
            issues.append("Mesh has zero or negative volume")
        
        # Check for self-intersections (expensive, so optional)
        if hasattr(mesh, 'is_self_intersecting'):
            if mesh.is_self_intersecting():
                warnings.append("Mesh may have self-intersections")
        
        # Check face count
        if len(mesh.faces) < 4:
            issues.append("Mesh has too few faces (minimum 4 for tetrahedron)")
        
        # Check for degenerate faces
        face_areas = mesh.area_faces
        degenerate_count = np.sum(face_areas < 1e-10)
        if degenerate_count > 0:
            warnings.append(f"{degenerate_count} degenerate faces (very small area)")
        
        # Calculate bounds
        bounds = mesh.bounds
        dimensions = bounds[1] - bounds[0]
        
        # Check for reasonable dimensions (not too small or too large)
        if np.any(dimensions < 0.1):
            warnings.append(f"Very small model (min dimension: {np.min(dimensions):.3f} mm)")
        if np.any(dimensions > 10000):
            warnings.append(f"Very large model (max dimension: {np.max(dimensions):.3f} mm)")
        
        # Build result
        result = {
            "valid": len(issues) == 0,
            "filepath": str(filepath),
            "issues": issues,
            "warnings": warnings,
            "stats": {
                "vertices": len(mesh.vertices),
                "faces": len(mesh.faces),
                "edges": len(mesh.edges),
                "watertight": mesh.is_watertight,
                "volume_mm3": float(mesh.volume),
                "volume_cm3": float(mesh.volume / 1000.0),
                "surface_area_mm2": float(mesh.area),
                "bounds_mm": {
                    "min": bounds[0].tolist(),
                    "max": bounds[1].tolist(),
                    "dimensions": dimensions.tolist(),
                },
                "center_of_mass": mesh.center_mass.tolist(),
            },
        }
        
        return result
    
    @staticmethod
    def validate_directory(directory: Path) -> List[Dict[str, Any]]:
        """
        Validate all STL files in a directory.
        
        Args:
            directory: Path to directory containing STL files
            
        Returns:
            List of validation results
        """
        directory = Path(directory)
        stl_files = list(directory.glob("**/*.stl"))
        
        results = []
        for stl_file in stl_files:
            result = GeometryValidator.validate_stl(stl_file)
            results.append(result)
        
        return results
    
    @staticmethod
    def print_validation_report(result: Dict[str, Any]) -> None:
        """Print a formatted validation report."""
        filepath = result.get("filepath", "Unknown")
        valid = result.get("valid", False)
        
        print("\n" + "=" * 70)
        if valid:
            print(f"✅ VALID: {Path(filepath).name}")
        else:
            print(f"❌ INVALID: {Path(filepath).name}")
        print("=" * 70)
        
        # Issues
        issues = result.get("issues", [])
        if issues:
            print("\n🔴 ISSUES:")
            for issue in issues:
                print(f"  • {issue}")
        
        # Warnings
        warnings = result.get("warnings", [])
        if warnings:
            print("\n⚠️  WARNINGS:")
            for warning in warnings:
                print(f"  • {warning}")
        
        # Stats
        stats = result.get("stats", {})
        if stats:
            print("\n📊 STATISTICS:")
            print(f"  • Vertices: {stats.get('vertices', 0):,}")
            print(f"  • Faces: {stats.get('faces', 0):,}")
            print(f"  • Edges: {stats.get('edges', 0):,}")
            print(f"  • Watertight: {stats.get('watertight', False)}")
            print(f"  • Volume: {stats.get('volume_cm3', 0):.2f} cm³")
            print(f"  • Surface Area: {stats.get('surface_area_mm2', 0):.2f} mm²")
            
            bounds = stats.get('bounds_mm', {})
            dims = bounds.get('dimensions', [0, 0, 0])
            print(f"  • Dimensions: {dims[0]:.2f} × {dims[1]:.2f} × {dims[2]:.2f} mm")
            
            com = stats.get('center_of_mass', [0, 0, 0])
            print(f"  • Center of Mass: ({com[0]:.2f}, {com[1]:.2f}, {com[2]:.2f}) mm")
        
        print()
    
    @staticmethod
    def check_printability(
        mesh: trimesh.Trimesh,
        max_overhang_angle: float = 45.0,
        min_wall_thickness: float = 0.4,
    ) -> Dict[str, Any]:
        """
        Check if a mesh is suitable for 3D printing.
        
        Args:
            mesh: Trimesh object to check
            max_overhang_angle: Maximum overhang angle (degrees)
            min_wall_thickness: Minimum wall thickness (mm)
            
        Returns:
            Dictionary with printability assessment
        """
        issues = []
        warnings = []
        
        # Check for overhangs
        # (Simplified - just check if faces point significantly downward)
        face_normals = mesh.face_normals
        z_normals = face_normals[:, 2]
        
        # Faces pointing down (negative Z)
        overhang_threshold = np.cos(np.radians(90 + max_overhang_angle))
        overhang_faces = np.sum(z_normals < overhang_threshold)
        
        if overhang_faces > 0:
            overhang_pct = (overhang_faces / len(mesh.faces)) * 100
            if overhang_pct > 10:
                warnings.append(
                    f"{overhang_pct:.1f}% of faces have steep overhangs (may need supports)"
                )
        
        # Check minimum feature size (very simplified)
        edge_lengths = np.sqrt(np.sum((mesh.vertices[mesh.edges[:, 0]] - 
                                       mesh.vertices[mesh.edges[:, 1]])**2, axis=1))
        min_edge = np.min(edge_lengths)
        
        if min_edge < min_wall_thickness:
            warnings.append(
                f"Minimum edge length {min_edge:.3f}mm may be too small to print reliably"
            )
        
        # Check if model is manifold (required for slicing)
        if not mesh.is_watertight:
            issues.append("Non-manifold geometry - cannot be sliced properly")
        
        # Check for very thin walls (simplified heuristic)
        if mesh.volume > 0:
            volume_to_area_ratio = mesh.volume / mesh.area
            if volume_to_area_ratio < min_wall_thickness / 2:
                warnings.append("Model may have very thin walls")
        
        return {
            "printable": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "stats": {
                "overhang_faces": int(overhang_faces),
                "min_edge_length_mm": float(min_edge),
                "max_edge_length_mm": float(np.max(edge_lengths)),
            },
        }


def validate_model(filepath: Path, verbose: bool = True) -> bool:
    """
    Validate a model file and print report.
    
    Args:
        filepath: Path to model file
        verbose: Print detailed report
        
    Returns:
        True if valid, False otherwise
    """
    result = GeometryValidator.validate_stl(filepath)
    
    if verbose:
        GeometryValidator.print_validation_report(result)
    
    return result["valid"]
