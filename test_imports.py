#!/usr/bin/env python3
"""
Test script to verify all modules can be imported (when dependencies are installed).
"""

import sys

def test_imports():
    """Test that all modules can be imported."""
    modules = [
        'nuke_types',
        'grid_world',
        'simulation',
        'visualization',
        'api',
        'main',
        'examples',
    ]

    print("Testing module imports...")
    print("-" * 50)

    failed = []
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module}")
        except ImportError as e:
            print(f"✗ {module}: {e}")
            failed.append((module, str(e)))

    print("-" * 50)

    if failed:
        print(f"\n✗ {len(failed)} module(s) failed to import")
        print("\nFailed modules:")
        for module, error in failed:
            print(f"  - {module}: {error}")
        return False
    else:
        print(f"\n✓ All {len(modules)} modules imported successfully!")
        return True


def test_nuke_database():
    """Test nuke database is accessible."""
    try:
        from nuke_types import NUKE_DATABASE, list_nukes, get_nuke

        print("\nTesting nuke database...")
        print("-" * 50)

        nukes = list_nukes()
        print(f"✓ Found {len(nukes)} nuke types:")
        for nuke_id in nukes:
            nuke = get_nuke(nuke_id)
            print(f"  - {nuke.name} ({nuke.yield_kilotons} KT)")

        print("-" * 50)
        return True

    except Exception as e:
        print(f"✗ Nuke database test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("\n" + "=" * 50)
    print("NUCLEAR SIMULATOR - IMPORT TEST")
    print("=" * 50 + "\n")

    import_ok = test_imports()

    if import_ok:
        try:
            import numpy
            import matplotlib
            print("\n✓ Dependencies (numpy, matplotlib) available")
            nuke_ok = test_nuke_database()
        except ImportError as e:
            print(f"\n⚠ Dependencies not installed yet: {e}")
            print("Install with: pip install -r requirements.txt")
            nuke_ok = False
    else:
        nuke_ok = False

    print("\n" + "=" * 50)
    if import_ok and nuke_ok:
        print("✓ ALL TESTS PASSED - Ready to use!")
    elif import_ok:
        print("⚠ Basic structure OK - Install dependencies to run")
    else:
        print("✗ Some tests failed - Check errors above")
    print("=" * 50 + "\n")

    return 0 if import_ok else 1


if __name__ == "__main__":
    sys.exit(main())
