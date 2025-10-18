#!/usr/bin/env python3
"""
Generate all robot models and export to multiple formats.

This script creates parametric robot parts and exports them to:
- STL (for 3D printing and visualization)
- STEP (for CAD interchange)
- URDF (for robotics simulation)
"""

import sys
from pathlib import Path
import argparse

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.modeling.robot_parts import RobotParts, standard_servo_bracket, large_motor_mount, standard_wheel
from src.export.formats import export_model


def generate_all_models(output_dir: Path = Path("artifacts"), formats: list = None):
    """
    Generate all predefined robot models.
    
    Args:
        output_dir: Output directory for generated files
        formats: List of formats to export
    """
    if formats is None:
        formats = ["stl", "step", "urdf"]
    
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 70)
    print("🤖 Vordr Robot Parts Generator")
    print("=" * 70)
    print(f"\nOutput directory: {output_dir.absolute()}")
    print(f"Export formats: {', '.join(formats)}\n")
    
    models_generated = []
    
    # 1. Standard Mount Bracket
    print("\n1️⃣  Generating Mount Bracket...")
    bracket = RobotParts.mount_bracket(
        width=80.0,
        height=40.0,
        thickness=10.0,
        hole_diameter=5.0,
        hole_spacing=60.0,
    )
    files = export_model(bracket, "mount_bracket", output_dir, formats)
    models_generated.append(("Mount Bracket", files))
    
    # 2. Servo Horn
    print("\n2️⃣  Generating Servo Horn...")
    servo_horn = RobotParts.servo_horn(
        outer_diameter=20.0,
        thickness=3.0,
        mounting_holes_count=4,
    )
    files = export_model(servo_horn, "servo_horn", output_dir, formats)
    models_generated.append(("Servo Horn", files))
    
    # 3. Motor Mount
    print("\n3️⃣  Generating Motor Mount...")
    motor_mount = RobotParts.motor_mount(
        motor_diameter=28.0,
        mount_width=40.0,
        mount_height=50.0,
    )
    files = export_model(motor_mount, "motor_mount", output_dir, formats)
    models_generated.append(("Motor Mount", files))
    
    # 4. Wheel
    print("\n4️⃣  Generating Robot Wheel...")
    wheel = RobotParts.wheel(
        diameter=60.0,
        width=20.0,
        spoke_count=6,
    )
    files = export_model(wheel, "robot_wheel", output_dir, formats)
    models_generated.append(("Robot Wheel", files))
    
    # 5. Spacer
    print("\n5️⃣  Generating Spacer...")
    spacer = RobotParts.spacer(
        outer_diameter=10.0,
        inner_diameter=5.0,
        height=5.0,
    )
    files = export_model(spacer, "spacer", output_dir, formats)
    models_generated.append(("Spacer", files))
    
    # 6. Standard Servo Bracket
    print("\n6️⃣  Generating Standard Servo Bracket...")
    servo_bracket = standard_servo_bracket()
    files = export_model(servo_bracket, "servo_bracket_sg90", output_dir, formats)
    models_generated.append(("Servo Bracket (SG90)", files))
    
    # 7. Large Motor Mount
    print("\n7️⃣  Generating Large Motor Mount...")
    large_mount = large_motor_mount()
    files = export_model(large_mount, "large_motor_mount", output_dir, formats)
    models_generated.append(("Large Motor Mount", files))
    
    # 8. Standard Wheel
    print("\n8️⃣  Generating Standard Wheel...")
    std_wheel = standard_wheel()
    files = export_model(std_wheel, "standard_wheel", output_dir, formats)
    models_generated.append(("Standard Wheel (65mm)", files))
    
    # Summary
    print("\n" + "=" * 70)
    print("✅ Generation Complete!")
    print("=" * 70)
    print(f"\n📦 Generated {len(models_generated)} models:\n")
    
    for name, files in models_generated:
        print(f"  • {name}")
        for fmt, filepath in files.items():
            print(f"    - {fmt.upper()}: {filepath.relative_to(output_dir.parent)}")
    
    print(f"\n📁 All files saved to: {output_dir.absolute()}\n")
    
    return models_generated


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Generate all robot models",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=Path("artifacts"),
        help="Output directory for generated files",
    )
    parser.add_argument(
        "--formats",
        "-f",
        nargs="+",
        choices=["stl", "step", "urdf", "all"],
        default=["all"],
        help="Export formats",
    )
    
    args = parser.parse_args()
    
    # Handle 'all' format
    if "all" in args.formats:
        formats = ["stl", "step", "urdf"]
    else:
        formats = args.formats
    
    try:
        generate_all_models(args.output, formats)
        return 0
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
