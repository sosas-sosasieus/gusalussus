"""
2D Grid world representation for the nuclear simulation.
"""

import numpy as np
from dataclasses import dataclass
from typing import Tuple
from enum import Enum


class TerrainType(Enum):
    """Terrain types with different vulnerability characteristics."""
    WATER = 0
    RURAL = 1
    FOREST = 2
    SUBURBAN = 3
    URBAN = 4

    @property
    def population_factor(self) -> float:
        """Population density modifier for this terrain type."""
        factors = {
            TerrainType.WATER: 0.0,
            TerrainType.RURAL: 0.3,
            TerrainType.FOREST: 0.1,
            TerrainType.SUBURBAN: 0.7,
            TerrainType.URBAN: 1.0,
        }
        return factors[self]

    @property
    def fallout_protection(self) -> float:
        """Fallout protection factor (higher = better protection)."""
        factors = {
            TerrainType.WATER: 1.0,
            TerrainType.RURAL: 0.6,
            TerrainType.FOREST: 0.5,
            TerrainType.SUBURBAN: 0.8,
            TerrainType.URBAN: 0.9,
        }
        return factors[self]

    @property
    def color_code(self) -> str:
        """Color representation for visualization."""
        colors = {
            TerrainType.WATER: '#0066cc',
            TerrainType.RURAL: '#99cc00',
            TerrainType.FOREST: '#336600',
            TerrainType.SUBURBAN: '#ffcc99',
            TerrainType.URBAN: '#ff6666',
        }
        return colors[self]


@dataclass
class Cell:
    """A single cell in the grid."""
    x: int
    y: int
    terrain: TerrainType
    population_density: float

    def __post_init__(self):
        self.population = int(self.population_density * 1000)


class GridWorld:
    """2D grid world representing a simplified map."""

    def __init__(self, width: int = 500, height: int = 500, seed: int = None):
        """
        Initialize the grid world.

        Args:
            width: Grid width in cells
            height: Grid height in cells
            seed: Random seed for reproducibility
        """
        self.width = width
        self.height = height
        self.seed = seed

        if seed is not None:
            np.random.seed(seed)

        # Initialize grids
        self.terrain = np.zeros((height, width), dtype=int)
        self.population_density = np.zeros((height, width), dtype=float)

        self._generate_world()

    def _generate_world(self):
        """Generate random world with terrain and population distribution."""

        for y in range(self.height):
            for x in range(self.width):
                terrain_type = self._generate_terrain(x, y)
                self.terrain[y, x] = terrain_type.value

                density = self._generate_population_density(x, y, terrain_type)
                self.population_density[y, x] = density

    def _generate_terrain(self, x: int, y: int) -> TerrainType:
        """
        Generate terrain for a cell.
        Uses Perlin-like noise to create coherent regions.
        """
        # Simplified: create regions based on simple gradients and noise
        noise = np.random.random()
        region_value = (x + y) / (self.width + self.height)

        if region_value < 0.15 or noise < 0.05:
            return TerrainType.WATER
        elif noise < 0.2:
            return TerrainType.FOREST
        elif region_value < 0.4 or noise < 0.35:
            return TerrainType.RURAL
        elif region_value < 0.7 or noise < 0.6:
            return TerrainType.SUBURBAN
        else:
            return TerrainType.URBAN

    def _generate_population_density(self, x: int, y: int, terrain: TerrainType) -> float:
        """
        Generate population density for a cell.
        Varies by terrain type with some randomness.
        """
        base_density = terrain.population_factor

        if terrain == TerrainType.WATER:
            return 0.0

        noise = np.random.normal(1.0, 0.2)
        noise = max(0.1, noise)

        if terrain == TerrainType.URBAN:
            density = base_density * noise * np.random.uniform(0.7, 1.0)
        else:
            density = base_density * noise * np.random.uniform(0.3, 0.8)

        return min(max(density, 0.0), 1.0)

    def get_terrain_at(self, x: int, y: int) -> TerrainType:
        """Get terrain type at coordinates."""
        if self._in_bounds(x, y):
            return TerrainType(self.terrain[y, x])
        return TerrainType.WATER

    def get_population_at(self, x: int, y: int) -> float:
        """Get population density at coordinates."""
        if self._in_bounds(x, y):
            return self.population_density[y, x]
        return 0.0

    def get_population_count_at(self, x: int, y: int) -> int:
        """Get actual population count in a cell."""
        density = self.get_population_at(x, y)
        return int(density * 1000)

    def _in_bounds(self, x: int, y: int) -> bool:
        """Check if coordinates are within bounds."""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cells_in_radius(self, center_x: int, center_y: int, radius: int) -> list:
        """Get all cells within a radius of a center point."""
        cells = []
        radius_sq = radius ** 2

        for y in range(max(0, center_y - radius), min(self.height, center_y + radius + 1)):
            for x in range(max(0, center_x - radius), min(self.width, center_x + radius + 1)):
                dist_sq = (x - center_x) ** 2 + (y - center_y) ** 2
                if dist_sq <= radius_sq:
                    cells.append({
                        'x': x,
                        'y': y,
                        'distance': int(np.sqrt(dist_sq)),
                        'terrain': self.get_terrain_at(x, y),
                        'population': self.get_population_count_at(x, y),
                        'density': self.get_population_at(x, y)
                    })

        return cells
