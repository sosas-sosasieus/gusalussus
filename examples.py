"""
Example usage of the nuclear simulation system.
Demonstrates both CLI and programmatic API usage.
"""

from api import NukeSimulationAPI, quick_simulation, batch_simulation, compare_nukes
import json


def example_1_quick_simulation():
    """Example 1: Run a quick single simulation."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Quick Single Simulation")
    print("="*70)

    results = quick_simulation(
        nuke_id='tsar_bomba',
        x=250,
        y=250,
        seed=42
    )

    print(results['report'])
    print(f"Total Casualties: {results['total_casualties']:,}")


def example_2_api_usage():
    """Example 2: Using the API for more control."""
    print("\n" + "="*70)
    print("EXAMPLE 2: API Usage with Multiple Detonations")
    print("="*70)

    api = NukeSimulationAPI(width=500, height=500, seed=123)

    detonations = [
        {'nuke_id': 'little_boy', 'x': 150, 'y': 150},
        {'nuke_id': 'castle_bravo', 'x': 350, 'y': 350},
        {'nuke_id': 'tactical_nuke', 'x': 250, 'y': 150},
    ]

    results = api.detonate_multiple(detonations)

    for i, result in enumerate(results, 1):
        print(f"\n--- Detonation {i} ---")
        print(f"Nuke: {result.nuke.name}")
        print(f"Location: {result.location}")
        print(f"Casualties: {result.get_total_casualties():,}")

    print("\n" + api.get_summary_report())

    api.export_json('example_2_results.json')
    print("Results exported to example_2_results.json")


def example_3_visualization():
    """Example 3: Visualization examples."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Visualizations")
    print("="*70)

    api = NukeSimulationAPI(seed=456)

    # Plot world
    print("Generating world map...")
    api.plot_world(save_to='world_map.png')

    # Single detonation
    print("Simulating detonation...")
    api.detonate('fatman', 200, 300)
    api.plot_detonation(save_to='single_detonation.png')

    print("Visualizations saved to:")
    print("  - world_map.png")
    print("  - single_detonation.png")


def example_4_batch_scenarios():
    """Example 4: Running multiple predefined scenarios."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Batch Simulation")
    print("="*70)

    scenarios = [
        {'nuke_id': 'little_boy', 'x': 100, 'y': 100},
        {'nuke_id': 'castle_bravo', 'x': 300, 'y': 300},
        {'nuke_id': 'tsar_bomba', 'x': 250, 'y': 250},
        {'nuke_id': 'neutron_bomb', 'x': 400, 'y': 100},
    ]

    results = batch_simulation(scenarios, seed=789)

    for i, result in enumerate(results, 1):
        data = result['data']
        print(f"\n[{i}] {data['nuke']['name']} at {data['location']}")
        print(f"    Total Casualties: {data['casualties']['total']:,}")

    with open('batch_results.json', 'w') as f:
        json.dump(results, f, indent=2)

    print("\nBatch results saved to batch_results.json")


def example_5_nuke_comparison():
    """Example 5: Compare all nukes at a single location."""
    print("\n" + "="*70)
    print("EXAMPLE 5: Nuclear Weapons Comparison")
    print("="*70)

    comparison = compare_nukes(x=250, y=250, seed=999)
    print(comparison)


def example_6_wind_effects():
    """Example 6: Simulating wind direction effects on fallout."""
    print("\n" + "="*70)
    print("EXAMPLE 6: Wind Direction Effects")
    print("="*70)

    api = NukeSimulationAPI(seed=111)

    # Detonate without wind
    print("Detonation 1: No wind")
    result1 = api.detonate('castle_bravo', 250, 250)
    print(f"Total Casualties: {result1.get_total_casualties():,}")

    # Same nuke, same location, but with wind
    api2 = NukeSimulationAPI(seed=111)
    print("\nDetonation 2: With northward wind")
    result2 = api2.detonate('castle_bravo', 250, 250, wind_direction=(0.0, -1.0))
    print(f"Total Casualties: {result2.get_total_casualties():,}")

    print(f"\nCasualty difference: {abs(result2.get_total_casualties() - result1.get_total_casualties())}")


def example_7_data_analysis():
    """Example 7: Analyzing simulation data."""
    print("\n" + "="*70)
    print("EXAMPLE 7: Data Analysis")
    print("="*70)

    api = NukeSimulationAPI(seed=222)

    api.detonate('tsar_bomba', 250, 250)
    data = api.get_detonation_data()

    print(f"Weapon: {data['nuke']['name']}")
    print(f"Yield: {data['nuke']['yield_kt']} kilotons")
    print(f"\nEffect Zones:")
    print(f"  Blast Radius: {data['zones']['blast_radius']} m")
    print(f"  Thermal Radius: {data['zones']['thermal_radius']} m")
    print(f"  EMP Radius: {data['zones']['emp_radius']} m")
    print(f"  Fallout Radius: {data['zones']['fallout_radius']} m")

    print(f"\nCasualties by Cause:")
    print(f"  Blast: {data['casualties']['blast']:,}")
    print(f"  Thermal: {data['casualties']['thermal']:,}")
    print(f"  Fallout: {data['casualties']['fallout']:,}")
    print(f"  Total: {data['casualties']['total']:,}")

    print(f"\nEffects:")
    print(f"  EMP Impact: {data['effects']['emp_impact_score']}/100.0")
    print(f"  Affected Area: {data['effects']['affected_area_km2']} km²")
    print(f"  Fallout Duration: {data['effects']['fallout_duration_hours']} hours")


def run_all_examples():
    """Run all example functions."""
    examples = [
        example_1_quick_simulation,
        example_2_api_usage,
        example_3_visualization,
        example_4_batch_scenarios,
        example_5_nuke_comparison,
        example_6_wind_effects,
        example_7_data_analysis,
    ]

    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"\n✗ Error in {example.__name__}: {e}")

    print("\n" + "="*70)
    print("All examples completed!")
    print("="*70)


if __name__ == "__main__":
    print("""
    Nuclear Simulation Examples
    ===========================

    This script demonstrates various ways to use the nuclear simulation system.
    Each example shows different features and capabilities.

    Running all examples...
    """)

    run_all_examples()
