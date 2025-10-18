"""
Parametric robot parts library using CadQuery.

This module provides configurable 3D models for robotics applications
with sensible defaults and manufacturing tolerances.

All dimensions are in millimeters (mm).
"""

import cadquery as cq
from typing import Optional, Tuple


class RobotParts:
    """Collection of parametric robot parts."""
    
    # Default tolerances for 3D printing (mm)
    TIGHT_FIT = 0.1
    NORMAL_FIT = 0.2
    LOOSE_FIT = 0.3
    
    @staticmethod
    def mount_bracket(
        width: float = 80.0,
        height: float = 40.0,
        thickness: float = 10.0,
        hole_diameter: float = 5.0,
        hole_spacing: float = 60.0,
        fillet_radius: float = 2.0,
        chamfer_size: float = 1.0,
    ) -> cq.Workplane:
        """
        Create a parametric mount bracket for robotics.
        
        Args:
            width: Total width of the bracket (mm)
            height: Total height of the bracket (mm)
            thickness: Bracket thickness (mm)
            hole_diameter: Diameter of mounting holes (mm)
            hole_spacing: Distance between hole centers (mm)
            fillet_radius: Radius for rounded edges (mm)
            chamfer_size: Size of chamfer on holes (mm)
            
        Returns:
            CadQuery Workplane with the bracket model
            
        Example:
            >>> bracket = RobotParts.mount_bracket()
            >>> bracket.exportStl("bracket.stl")
        """
        # Create base plate
        result = (
            cq.Workplane("XY")
            .box(width, height, thickness)
            .edges("|Z")
            .fillet(fillet_radius)
        )
        
        # Add mounting holes
        hole_offset = hole_spacing / 2
        result = (
            result
            .faces(">Z")
            .workplane()
            .pushPoints([(-hole_offset, 0), (hole_offset, 0)])
            .hole(hole_diameter)
        )
        
        # Add chamfer to holes (optional - may fail on small geometries)
        if chamfer_size > 0:
            try:
                result = result.faces(">Z").chamfer(chamfer_size)
            except:
                # Chamfer failed, continue without it
                pass
        
        return result
    
    @staticmethod
    def servo_horn(
        spline_count: int = 25,
        outer_diameter: float = 20.0,
        inner_diameter: float = 5.0,
        thickness: float = 3.0,
        center_hole_diameter: float = 4.0,
        mounting_holes_diameter: float = 1.5,
        mounting_holes_count: int = 4,
        mounting_holes_radius: float = 7.0,
    ) -> cq.Workplane:
        """
        Create a parametric servo horn compatible with standard servos.
        
        Args:
            spline_count: Number of splines for servo shaft
            outer_diameter: Outer diameter of horn (mm)
            inner_diameter: Inner diameter for spline (mm)
            thickness: Horn thickness (mm)
            center_hole_diameter: Center mounting hole diameter (mm)
            mounting_holes_diameter: Small mounting holes diameter (mm)
            mounting_holes_count: Number of mounting holes around center
            mounting_holes_radius: Radius of mounting holes circle (mm)
            
        Returns:
            CadQuery Workplane with the servo horn model
        """
        # Create main disc
        result = (
            cq.Workplane("XY")
            .circle(outer_diameter / 2)
            .extrude(thickness)
        )
        
        # Add center hole
        result = result.faces(">Z").workplane().hole(center_hole_diameter)
        
        # Add spline pattern (simplified - use circle for now)
        result = (
            result.faces(">Z")
            .workplane()
            .circle(inner_diameter / 2)
            .cutThruAll()
        )
        
        # Add mounting holes in circular pattern
        if mounting_holes_count > 0:
            angles = [360 * i / mounting_holes_count for i in range(mounting_holes_count)]
            import math
            points = [
                (
                    mounting_holes_radius * math.cos(math.radians(angle)),
                    mounting_holes_radius * math.sin(math.radians(angle)),
                )
                for angle in angles
            ]
            result = (
                result.faces(">Z")
                .workplane()
                .pushPoints(points)
                .hole(mounting_holes_diameter)
            )
        
        return result
    
    @staticmethod
    def motor_mount(
        motor_diameter: float = 28.0,
        mount_width: float = 40.0,
        mount_height: float = 50.0,
        mount_thickness: float = 5.0,
        clearance: float = 0.3,
        hole_diameter: float = 3.0,
        hole_spacing: float = 32.0,
    ) -> cq.Workplane:
        """
        Create a parametric motor mount bracket.
        
        Args:
            motor_diameter: Diameter of motor body (mm)
            mount_width: Width of mounting plate (mm)
            mount_height: Height of mounting plate (mm)
            mount_thickness: Thickness of mounting plate (mm)
            clearance: Clearance around motor (mm)
            hole_diameter: Mounting hole diameter (mm)
            hole_spacing: Distance between mounting holes (mm)
            
        Returns:
            CadQuery Workplane with the motor mount model
        """
        # Create base plate
        result = (
            cq.Workplane("XY")
            .box(mount_width, mount_height, mount_thickness)
        )
        
        # Create motor cutout
        motor_cutout_diameter = motor_diameter + clearance * 2
        result = (
            result.faces(">Z")
            .workplane()
            .circle(motor_cutout_diameter / 2)
            .cutThruAll()
        )
        
        # Add mounting holes
        hole_offset = hole_spacing / 2
        result = (
            result.faces(">Z")
            .workplane()
            .pushPoints([
                (-hole_offset, hole_offset),
                (hole_offset, hole_offset),
                (-hole_offset, -hole_offset),
                (hole_offset, -hole_offset),
            ])
            .hole(hole_diameter)
        )
        
        return result
    
    @staticmethod
    def wheel(
        diameter: float = 60.0,
        width: float = 20.0,
        hub_diameter: float = 10.0,
        shaft_diameter: float = 4.0,
        spoke_count: int = 6,
        spoke_thickness: float = 3.0,
    ) -> cq.Workplane:
        """
        Create a parametric wheel with spokes.
        
        Args:
            diameter: Outer wheel diameter (mm)
            width: Wheel width/thickness (mm)
            hub_diameter: Central hub diameter (mm)
            shaft_diameter: Motor shaft diameter (mm)
            spoke_count: Number of spokes
            spoke_thickness: Thickness of each spoke (mm)
            
        Returns:
            CadQuery Workplane with the wheel model
        """
        # Create outer rim
        result = (
            cq.Workplane("XY")
            .circle(diameter / 2)
            .circle(diameter / 2 - 5.0)  # 5mm rim thickness
            .extrude(width)
        )
        
        # Create center hub
        hub = (
            cq.Workplane("XY")
            .circle(hub_diameter / 2)
            .extrude(width)
            .faces(">Z")
            .workplane()
            .hole(shaft_diameter)
        )
        
        result = result.union(hub)
        
        # Create spokes
        import math
        for i in range(spoke_count):
            angle = 360 * i / spoke_count
            spoke = (
                cq.Workplane("XY")
                .transformed(rotate=(0, 0, angle))
                .center(hub_diameter / 2, 0)
                .rect((diameter / 2 - hub_diameter / 2 - 5.0), spoke_thickness)
                .extrude(width)
            )
            result = result.union(spoke)
        
        return result
    
    @staticmethod
    def spacer(
        outer_diameter: float = 10.0,
        inner_diameter: float = 5.0,
        height: float = 5.0,
        chamfer_size: float = 0.5,
    ) -> cq.Workplane:
        """
        Create a simple cylindrical spacer.
        
        Args:
            outer_diameter: Outer diameter (mm)
            inner_diameter: Inner hole diameter (mm)
            height: Spacer height (mm)
            chamfer_size: Chamfer on edges (mm)
            
        Returns:
            CadQuery Workplane with the spacer model
        """
        result = (
            cq.Workplane("XY")
            .circle(outer_diameter / 2)
            .extrude(height)
            .faces(">Z")
            .workplane()
            .hole(inner_diameter)
        )
        
        # Chamfer top and bottom edges if requested
        if chamfer_size > 0:
            try:
                result = result.faces(">Z").chamfer(chamfer_size)
                result = result.faces("<Z").chamfer(chamfer_size)
            except:
                # If chamfer fails, just return without it
                pass
        
        return result


# Convenience functions for common configurations
def standard_servo_bracket() -> cq.Workplane:
    """Standard servo motor bracket (SG90 size)."""
    return RobotParts.mount_bracket(
        width=32.5,
        height=12.0,
        thickness=3.0,
        hole_diameter=2.0,
        hole_spacing=28.0,
        fillet_radius=1.0,
    )


def large_motor_mount() -> cq.Workplane:
    """Large DC motor mount (e.g., 37mm gearmotor)."""
    return RobotParts.motor_mount(
        motor_diameter=37.0,
        mount_width=50.0,
        mount_height=60.0,
        mount_thickness=5.0,
        hole_diameter=4.0,
        hole_spacing=45.0,
    )


def standard_wheel() -> cq.Workplane:
    """Standard robot wheel (65mm diameter)."""
    return RobotParts.wheel(
        diameter=65.0,
        width=25.0,
        hub_diameter=15.0,
        shaft_diameter=6.0,
        spoke_count=6,
        spoke_thickness=4.0,
    )
