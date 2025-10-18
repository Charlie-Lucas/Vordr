#!/usr/bin/env python3
"""
Validate all generated robot models.

Checks for:
- Watertight geometry
- Positive volume
- Reasonable dimensions
- Printability issues
"""

import sys
from pathlib import Path
import argparse

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.validation.geometry import GeometryValidator


def validate_all_models(directory: Path = Path("artifacts"), verbose: bool = True):
    """
    Validate all STL files in a directory.
    
    Args:
        directory: Directory containing STL files
        verbose: Print detailed reports
        
    Returns:
        True if all models are valid, False otherwise
    """
    directory = Path(directory)
    
    if not directory.exists():
        print(f"❌ Directory not found: {directory}")
        return False
    
    print("=" * 70)
    print("🔍 Vordr Model Validator")
    print("=" * 70)
    print(f"\nValidating models in: {directory.absolute()}\n")
    
    # Find all STL files
    stl_files = list(directory.glob("**/*.stl"))
    
    if not stl_files:
        print(f"⚠️  No STL files found in {directory}")
        return False
    
    print(f"Found {len(stl_files)} STL files\n")
    
    # Validate each file
    results = []
    for stl_file in sorted(stl_files):
        result = GeometryValidator.validate_stl(stl_file)
        results.append(result)
        
        if verbose:
            GeometryValidator.print_validation_report(result)
    
    # Summary
    valid_count = sum(1 for r in results if r["valid"])
    invalid_count = len(results) - valid_count
    
    print("\n" + "=" * 70)
    print("📊 Validation Summary")
    print("=" * 70)
    print(f"\n✅ Valid models: {valid_count}/{len(results)}")
    if invalid_count > 0:
        print(f"❌ Invalid models: {invalid_count}/{len(results)}")
        
        # List invalid models
        print("\n🔴 Invalid models:")
        for result in results:
            if not result["valid"]:
                filepath = Path(result["filepath"])
                print(f"  • {filepath.name}")
                for issue in result.get("issues", []):
                    print(f"    - {issue}")
    
    print()
    
    return invalid_count == 0


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Validate all generated robot models",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "directory",
        type=Path,
        nargs="?",
        default=Path("artifacts"),
        help="Directory containing models to validate",
    )
    parser.add_argument(
        "--quiet",
        "-q",
        action="store_true",
        help="Only show summary (no detailed reports)",
    )
    
    args = parser.parse_args()
    
    try:
        all_valid = validate_all_models(args.directory, verbose=not args.quiet)
        return 0 if all_valid else 1
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
