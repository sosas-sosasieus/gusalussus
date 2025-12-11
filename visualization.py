"""
Visualization module for nuclear simulation using matplotlib.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from typing import List, Optional, Tuple
from grid_world import GridWorld, TerrainType
from simulation import DetonationResult, Simulation


class SimulationVisualizer:
    """Handles visualization of the grid world and detonation effects."""

    def __init__(self, grid: GridWorld):
        self.grid = grid
        self.figure = None
        self.ax = None

    def plot_world_state(self, figsize: Tuple[int, int] = (14, 6)) -> plt.Figure:
        """
        Plot the initial world state showing terrain and population density.

        Args:
            figsize: Figure size (width, height)

        Returns:
            matplotlib Figure object
        """
        self.figure, axes = plt.subplots(1, 2, figsize=figsize)

        # Plot 1: Terrain map
        ax1 = axes[0]
        terrain_map = np.zeros((self.grid.height, self.grid.width, 3))

        for y in range(self.grid.height):
            for x in range(self.grid.width):
                terrain = TerrainType(self.grid.terrain[y, x])
                color_hex = terrain.color_code
                rgb = tuple(int(color_hex[i:i+2], 16) / 255.0 for i in (1, 3, 5))
                terrain_map[y, x] = rgb

        ax1.imshow(terrain_map, origin='upper')
        ax1.set_title('World Terrain Map', fontsize=12, fontweight='bold')
        ax1.set_xlabel('X Coordinate')
        ax1.set_ylabel('Y Coordinate')
        ax1.grid(alpha=0.3)

        # Plot 2: Population density heatmap
        ax2 = axes[1]
        population_heatmap = ax2.imshow(
            self.grid.population_density,
            cmap='YlOrRd',
            origin='upper',
            interpolation='bilinear'
        )
        ax2.set_title('Population Density Map', fontsize=12, fontweight='bold')
        ax2.set_xlabel('X Coordinate')
        ax2.set_ylabel('Y Coordinate')
        cbar = plt.colorbar(population_heatmap, ax=ax2)
        cbar.set_label('Population Density')
        ax2.grid(alpha=0.3)

        plt.tight_layout()
        return self.figure

    def plot_detonation(self, result: DetonationResult, figsize: Tuple[int, int] = (12, 10),
                       show_zones: bool = True, show_casualties: bool = True) -> plt.Figure:
        """
        Plot a single detonation with all its effects.

        Args:
            result: DetonationResult object
            figsize: Figure size
            show_zones: Whether to show zone circles
            show_casualties: Whether to show casualty heatmap

        Returns:
            matplotlib Figure object
        """
        self.figure = plt.figure(figsize=figsize)

        if show_zones and show_casualties:
            gs = self.figure.add_gridspec(2, 2)
            self._plot_detonation_zones(self.figure.add_subplot(gs[0, :]), result)
            self._plot_casualty_heatmap(self.figure.add_subplot(gs[1, 0]), result)
            self._plot_effect_breakdown(self.figure.add_subplot(gs[1, 1]), result)
        elif show_zones:
            self._plot_detonation_zones(self.figure.add_subplot(111), result)
        else:
            self._plot_casualty_heatmap(self.figure.add_subplot(111), result)

        self.figure.suptitle(
            f'Nuclear Detonation: {result.nuke.name} at ({result.location[0]}, {result.location[1]})',
            fontsize=14,
            fontweight='bold'
        )

        plt.tight_layout()
        return self.figure

    def _plot_detonation_zones(self, ax, result: DetonationResult):
        """Plot the detonation zones as circles on the map."""
        # Background: terrain
        terrain_map = np.zeros((self.grid.height, self.grid.width, 3))
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                terrain = TerrainType(self.grid.terrain[y, x])
                color_hex = terrain.color_code
                rgb = tuple(int(color_hex[i:i+2], 16) / 255.0 for i in (1, 3, 5))
                terrain_map[y, x] = rgb

        ax.imshow(terrain_map, origin='upper', alpha=0.7)

        # Draw zones as semi-transparent circles
        zones = [
            (result.blast_zone, '#ff0000', 'Blast Zone', 0.4),
            (result.thermal_zone, '#ff6600', 'Thermal Zone', 0.3),
            (result.fallout_zone, '#ffff00', 'Fallout Zone', 0.2),
            (result.emp_zone, '#00ff00', 'EMP Zone', 0.15),
        ]

        for zone, color, label, alpha in zones:
            circle = patches.Circle(
                zone.center,
                zone.radius,
                fill=True,
                facecolor=color,
                edgecolor='black',
                linewidth=2,
                alpha=alpha,
                label=label
            )
            ax.add_patch(circle)

        # Mark ground zero
        ax.plot(result.location[0], result.location[1], 'kx', markersize=15, markeredgewidth=3, label='Ground Zero')

        ax.set_xlim(0, self.grid.width)
        ax.set_ylim(0, self.grid.height)
        ax.set_aspect('equal')
        ax.set_xlabel('X Coordinate')
        ax.set_ylabel('Y Coordinate')
        ax.set_title('Detonation Zones', fontsize=11, fontweight='bold')
        ax.legend(loc='upper right', fontsize=9)
        ax.grid(alpha=0.3)

    def _plot_casualty_heatmap(self, ax, result: DetonationResult):
        """Plot a heatmap of casualties."""
        casualty_map = np.zeros((self.grid.height, self.grid.width))

        for cell in result.affected_cells_data:
            x, y = cell['x'], cell['y']
            total_cell_casualties = sum(cell['effects'].values())
            casualty_map[y, x] = total_cell_casualties

        im = ax.imshow(casualty_map, cmap='Reds', origin='upper', interpolation='bilinear')
        ax.plot(result.location[0], result.location[1], 'b+', markersize=15, markeredgewidth=2)
        ax.set_xlabel('X Coordinate')
        ax.set_ylabel('Y Coordinate')
        ax.set_title(f'Casualty Distribution (Total: {result.get_total_casualties():,})', fontsize=11, fontweight='bold')
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Casualties per Cell')
        ax.grid(alpha=0.3)

    def _plot_effect_breakdown(self, ax, result: DetonationResult):
        """Plot a pie chart of casualty breakdown."""
        casualties = [
            result.blast_casualties,
            result.thermal_casualties,
            result.fallout_casualties
        ]
        labels = ['Blast', 'Thermal', 'Fallout']
        colors = ['#ff0000', '#ff6600', '#ffff00']

        total = sum(casualties)
        if total > 0:
            wedges, texts, autotexts = ax.pie(
                casualties,
                labels=labels,
                colors=colors,
                autopct='%1.1f%%',
                startangle=90
            )
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
        else:
            ax.text(0.5, 0.5, 'No Casualties', ha='center', va='center', fontsize=12)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)

        ax.set_title('Casualty Breakdown', fontsize=11, fontweight='bold')

    def plot_multiple_detonations(self, simulation: Simulation, figsize: Tuple[int, int] = (14, 10)) -> plt.Figure:
        """
        Plot all detonations from a simulation on one map.

        Args:
            simulation: Simulation object with multiple detonations
            figsize: Figure size

        Returns:
            matplotlib Figure object
        """
        self.figure = plt.figure(figsize=figsize)
        ax = self.figure.add_subplot(111)

        # Background: terrain
        terrain_map = np.zeros((self.grid.height, self.grid.width, 3))
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                terrain = TerrainType(self.grid.terrain[y, x])
                color_hex = terrain.color_code
                rgb = tuple(int(color_hex[i:i+2], 16) / 255.0 for i in (1, 3, 5))
                terrain_map[y, x] = rgb

        ax.imshow(terrain_map, origin='upper', alpha=0.7)

        # Colors for different detonations
        colors = ['#ff0000', '#00ff00', '#0000ff', '#ffff00', '#ff00ff']

        for idx, result in enumerate(simulation.detonations):
            color = colors[idx % len(colors)]

            # Draw fallout zone
            circle = patches.Circle(
                result.location,
                result.fallout_zone.radius,
                fill=True,
                facecolor=color,
                edgecolor='black',
                linewidth=1,
                alpha=0.15
            )
            ax.add_patch(circle)

            # Draw blast zone outline
            circle = patches.Circle(
                result.location,
                result.nuke.blast_radius,
                fill=False,
                edgecolor=color,
                linewidth=2,
                linestyle='--'
            )
            ax.add_patch(circle)

            # Mark ground zero
            ax.plot(result.location[0], result.location[1], 'x', color=color, markersize=12,
                   markeredgewidth=2, label=f'{idx+1}. {result.nuke.name}')

        ax.set_xlim(0, self.grid.width)
        ax.set_ylim(0, self.grid.height)
        ax.set_aspect('equal')
        ax.set_xlabel('X Coordinate')
        ax.set_ylabel('Y Coordinate')
        ax.set_title('Multiple Detonations Overview', fontsize=13, fontweight='bold')
        ax.legend(loc='upper right', fontsize=9)
        ax.grid(alpha=0.3)

        plt.tight_layout()
        return self.figure

    def show(self):
        """Display the current figure."""
        plt.show()

    def save(self, filename: str):
        """Save the current figure to file."""
        if self.figure:
            self.figure.savefig(filename, dpi=150, bbox_inches='tight')
            print(f"Saved visualization to {filename}")
