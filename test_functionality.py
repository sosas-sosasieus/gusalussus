#!/usr/bin/env python3
"""
Functional tests for the nuclear simulator.
Run after dependencies are installed with: python test_functionality.py
"""

import sys
import traceback


def test_nuke_database():
    """Test that nuke database works."""
    try:
        from nuke_types import NUKE_DATABASE, list_nukes, get_nuke, NukeType

        assert len(NUKE_DATABASE) == 6, "Should have 6 nukes"
        assert len(list_nukes()) == 6, "list_nukes() should return 6"

        tsar = get_nuke('tsar_bomba')
        assert isinstance(tsar, NukeType)
        assert tsar.yield_kilotons == 50000
        assert tsar.blast_radius == 11000

        return True, "Nuke database tests passed"
    except Exception as e:
        return False, f"Nuke database test failed: {e}\n{traceback.format_exc()}"


def test_grid_world():
    """Test that grid world generation works."""
    try:
        from grid_world import GridWorld, TerrainType

        grid = GridWorld(100, 100, seed=42)
        assert grid.width == 100
        assert grid.height == 100

        # Test terrain access
        terrain = grid.get_terrain_at(50, 50)
        assert isinstance(terrain, TerrainType)

        # Test population access
        population = grid.get_population_at(50, 50)
        assert 0 <= population <= 1.0

        # Test cells in radius
        cells = grid.get_cells_in_radius(50, 50, 10)
        assert len(cells) > 0

        return True, "Grid world tests passed"
    except Exception as e:
        return False, f"Grid world test failed: {e}\n{traceback.format_exc()}"


def test_simulation():
    """Test that simulation works."""
    try:
        from grid_world import GridWorld
        from simulation import Simulation, DetonationResult
        from nuke_types import get_nuke

        grid = GridWorld(100, 100, seed=42)
        sim = Simulation(grid)
        nuke = get_nuke('little_boy')

        result = sim.detonate(nuke, (50, 50))

        assert isinstance(result, DetonationResult)
        assert result.location == (50, 50)
        assert result.nuke == nuke
        assert result.get_total_casualties() > 0

        return True, "Simulation tests passed"
    except Exception as e:
        return False, f"Simulation test failed: {e}\n{traceback.format_exc()}"


def test_api():
    """Test that API works."""
    try:
        from api import NukeSimulationAPI, quick_simulation

        # Test quick simulation
        results = quick_simulation('little_boy', 50, 50, 100, 100, seed=42)
        assert 'report' in results
        assert 'data' in results
        assert 'total_casualties' in results
        assert results['total_casualties'] > 0

        # Test API
        api = NukeSimulationAPI(100, 100, seed=42)
        result = api.detonate('castle_bravo', 50, 50)
        assert result.get_total_casualties() > 0

        # Test data export
        data = api.get_detonation_data()
        assert 'nuke' in data
        assert 'casualties' in data
        assert 'zones' in data

        return True, "API tests passed"
    except Exception as e:
        return False, f"API test failed: {e}\n{traceback.format_exc()}"


def test_reports():
    """Test that report generation works."""
    try:
        from api import NukeSimulationAPI

        api = NukeSimulationAPI(100, 100, seed=42)
        api.detonate('fatman', 50, 50)

        report = api.get_detonation_report()
        assert isinstance(report, str)
        assert 'Fat Man' in report
        assert 'Casualties' in report

        summary = api.get_summary_report()
        assert isinstance(summary, str)
        assert 'Total' in summary

        return True, "Report tests passed"
    except Exception as e:
        return False, f"Report test failed: {e}\n{traceback.format_exc()}"


def test_data_structures():
    """Test that data structures work correctly."""
    try:
        from api import NukeSimulationAPI

        api = NukeSimulationAPI(100, 100, seed=42)
        api.detonate('little_boy', 50, 50)

        data = api.get_all_detonation_data()
        assert isinstance(data, list)
        assert len(data) == 1

        det_data = data[0]
        assert 'timestamp' in det_data
        assert 'nuke' in det_data
        assert 'location' in det_data
        assert 'zones' in det_data
        assert 'casualties' in det_data
        assert 'effects' in det_data

        casualties = det_data['casualties']
        assert 'blast' in casualties
        assert 'thermal' in casualties
        assert 'fallout' in casualties
        assert 'total' in casualties

        return True, "Data structure tests passed"
    except Exception as e:
        return False, f"Data structure test failed: {e}\n{traceback.format_exc()}"


def test_multiple_detonations():
    """Test that multiple detonations work."""
    try:
        from api import NukeSimulationAPI

        api = NukeSimulationAPI(200, 200, seed=42)

        api.detonate('little_boy', 50, 50)
        api.detonate('fatman', 150, 150)
        api.detonate('castle_bravo', 100, 100)

        total = api.get_total_casualties()
        assert total > 0

        data = api.get_all_detonation_data()
        assert len(data) == 3

        return True, "Multiple detonations tests passed"
    except Exception as e:
        return False, f"Multiple detonations test failed: {e}\n{traceback.format_exc()}"


def run_all_tests():
    """Run all test functions."""
    tests = [
        test_nuke_database,
        test_grid_world,
        test_simulation,
        test_api,
        test_reports,
        test_data_structures,
        test_multiple_detonations,
    ]

    print("\n" + "=" * 70)
    print("NUCLEAR SIMULATOR - FUNCTIONAL TESTS")
    print("=" * 70 + "\n")

    results = []
    for test_func in tests:
        test_name = test_func.__name__
        try:
            success, message = test_func()
            if success:
                print(f"✓ {test_name}: {message}")
                results.append(True)
            else:
                print(f"✗ {test_name}: {message}")
                results.append(False)
        except Exception as e:
            print(f"✗ {test_name}: Unexpected error: {e}")
            traceback.print_exc()
            results.append(False)

    print("\n" + "=" * 70)
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} tests passed")

    if all(results):
        print("✓ ALL TESTS PASSED - Simulator is fully functional!")
        return 0
    else:
        print("✗ Some tests failed - See errors above")
        return 1

    print("=" * 70 + "\n")


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
