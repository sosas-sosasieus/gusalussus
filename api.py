"""
Public API for the nuclear simulation system.
Provides easy programmatic access to the simulation.
"""

from typing import Tuple, Optional, List, Dict
from grid_world import GridWorld
from nuke_types import NukeType, get_nuke
from simulation import Simulation, DetonationResult
from visualization import SimulationVisualizer
import matplotlib.pyplot as plt


class NukeSimulationAPI:
    """Simple API for running nuclear simulations programmatically."""

    def __init__(self, width: int = 500, height: int = 500, seed: Optional[int] = None):
        """
        Initialize the simulation environment.

        Args:
            width: Grid width
            height: Grid height
            seed: Random seed for reproducibility
        """
        self.grid = GridWorld(width=width, height=height, seed=seed)
        self.simulation = Simulation(self.grid)
        self.visualizer = SimulationVisualizer(self.grid)

    def detonate(self, nuke_id: str, x: int, y: int, 
                wind_direction: Optional[Tuple[float, float]] = None) -> DetonationResult:
        """
        Execute a nuclear detonation.

        Args:
            nuke_id: ID of the nuke to use (from nuke_types.NUKE_DATABASE)
            x: X coordinate for ground zero
            y: Y coordinate for ground zero
            wind_direction: Optional (dx, dy) normalized wind vector

        Returns:
            DetonationResult object with all calculations
        """
        nuke = get_nuke(nuke_id)
        return self.simulation.detonate(nuke, (x, y), wind_direction)

    def detonate_multiple(self, detonations: List[Dict]) -> List[DetonationResult]:
        """
        Execute multiple detonations.

        Args:
            detonations: List of dicts with keys 'nuke_id', 'x', 'y', 'wind_direction' (optional)

        Returns:
            List of DetonationResult objects
        """
        results = []
        for det in detonations:
            result = self.detonate(
                det['nuke_id'],
                det['x'],
                det['y'],
                det.get('wind_direction', None)
            )
            results.append(result)
        return results

    def get_total_casualties(self) -> int:
        """Get total casualties from all detonations."""
        return self.simulation.get_combined_casualties()

    def get_detonation_report(self, index: int = -1) -> str:
        """Get formatted report for a specific detonation (default: last)."""
        if not self.simulation.detonations:
            return "No detonations to report."
        return self.simulation.detonations[index].generate_report()

    def get_summary_report(self) -> str:
        """Get summary report of all detonations."""
        return self.simulation.generate_summary_report()

    def get_detonation_data(self, index: int = -1) -> Dict:
        """Get raw data for a detonation as dictionary."""
        if not self.simulation.detonations:
            return {}
        return self.simulation.detonations[index].to_dict()

    def get_all_detonation_data(self) -> List[Dict]:
        """Get raw data for all detonations."""
        return [d.to_dict() for d in self.simulation.detonations]

    def export_json(self, filename: str):
        """Export all results to JSON file."""
        self.simulation.export_to_json(filename)

    def plot_world(self, save_to: Optional[str] = None) -> plt.Figure:
        """
        Plot the initial world state.

        Args:
            save_to: Optional filename to save the figure

        Returns:
            matplotlib Figure object
        """
        fig = self.visualizer.plot_world_state()
        if save_to:
            self.visualizer.save(save_to)
        return fig

    def plot_detonation(self, index: int = -1, save_to: Optional[str] = None) -> plt.Figure:
        """
        Plot a single detonation.

        Args:
            index: Index of detonation to plot (default: last)
            save_to: Optional filename to save the figure

        Returns:
            matplotlib Figure object
        """
        if not self.simulation.detonations:
            raise ValueError("No detonations to plot.")
        result = self.simulation.detonations[index]
        fig = self.visualizer.plot_detonation(result)
        if save_to:
            self.visualizer.save(save_to)
        return fig

    def plot_multiple_detonations(self, save_to: Optional[str] = None) -> plt.Figure:
        """
        Plot all detonations on one map.

        Args:
            save_to: Optional filename to save the figure

        Returns:
            matplotlib Figure object
        """
        if not self.simulation.detonations:
            raise ValueError("No detonations to plot.")
        fig = self.visualizer.plot_multiple_detonations(self.simulation)
        if save_to:
            self.visualizer.save(save_to)
        return fig

    def show_plots(self):
        """Display all current plots."""
        plt.show()


# Convenience functions for quick simulation

def quick_simulation(nuke_id: str, x: int, y: int, grid_width: int = 500, 
                     grid_height: int = 500, seed: int = 42) -> Dict:
    """
    Quick way to run a single simulation and get results.

    Args:
        nuke_id: ID of nuke to use
        x: X coordinate
        y: Y coordinate
        grid_width: World width
        grid_height: World height
        seed: Random seed

    Returns:
        Dictionary with simulation results
    """
    api = NukeSimulationAPI(width=grid_width, height=grid_height, seed=seed)
    result = api.detonate(nuke_id, x, y)
    return {
        'report': result.generate_report(),
        'data': result.to_dict(),
        'total_casualties': result.get_total_casualties()
    }


def batch_simulation(scenarios: List[Dict], seed: int = 42) -> List[Dict]:
    """
    Run multiple simulation scenarios.

    Args:
        scenarios: List of scenario dicts with 'nuke_id', 'x', 'y'
        seed: Random seed for world generation

    Returns:
        List of results for each scenario
    """
    api = NukeSimulationAPI(seed=seed)
    results = []
    for scenario in scenarios:
        result = api.detonate(scenario['nuke_id'], scenario['x'], scenario['y'])
        results.append({
            'scenario': scenario,
            'report': result.generate_report(),
            'data': result.to_dict()
        })
    return results


def compare_nukes(x: int, y: int, seed: int = 42) -> str:
    """
    Compare the effects of all available nukes at the same location.

    Args:
        x: X coordinate
        y: Y coordinate
        seed: Random seed

    Returns:
        Formatted comparison report
    """
    from nuke_types import list_nukes

    api = NukeSimulationAPI(seed=seed)
    results = api.detonate_multiple([
        {'nuke_id': nuke_id, 'x': x, 'y': y}
        for nuke_id in list_nukes()
    ])

    report = ["=" * 70]
    report.append("NUCLEAR WEAPONS COMPARISON")
    report.append(f"Location: ({x}, {y})")
    report.append("=" * 70)
    report.append("")

    for i, result in enumerate(results, 1):
        report.append(f"{i}. {result.nuke.name} ({result.nuke.yield_kilotons} KT)")
        report.append(f"   Total Casualties: {result.get_total_casualties():,}")
        report.append(f"   Blast Casualties: {result.blast_casualties:,}")
        report.append(f"   Thermal Casualties: {result.thermal_casualties:,}")
        report.append(f"   Fallout Casualties: {result.fallout_casualties:,}")
        report.append("")

    report.append("=" * 70)
    return "\n".join(report)
