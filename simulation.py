"""
Nuclear detonation simulation engine.
"""

import numpy as np
import json
from datetime import datetime
from typing import List, Dict, Tuple, Optional
from nuke_types import NukeType
from grid_world import GridWorld, TerrainType


class DetonationZone:
    """Represents a zone affected by a detonation."""

    def __init__(self, zone_type: str, radius: int, center: Tuple[int, int]):
        self.zone_type = zone_type  # 'blast', 'thermal', 'emp', 'fallout'
        self.radius = radius
        self.center = center
        self.affected_cells = []

    def contains_point(self, x: int, y: int) -> bool:
        """Check if a point is within this zone."""
        dist = np.sqrt((x - self.center[0]) ** 2 + (y - self.center[1]) ** 2)
        return dist <= self.radius

    def distance_to_point(self, x: int, y: int) -> float:
        """Get distance from center to a point."""
        return np.sqrt((x - self.center[0]) ** 2 + (y - self.center[1]) ** 2)


class DetonationResult:
    """Results of a single nuclear detonation."""

    def __init__(self, nuke: NukeType, location: Tuple[int, int], grid: GridWorld):
        self.nuke = nuke
        self.location = location
        self.grid = grid
        self.timestamp = datetime.now().isoformat()

        # Zones
        self.blast_zone = DetonationZone('blast', nuke.blast_radius, location)
        self.thermal_zone = DetonationZone('thermal', nuke.thermal_radius, location)
        self.emp_zone = DetonationZone('emp', nuke.emp_radius, location)
        self.fallout_zone = DetonationZone('fallout', int(nuke.fallout_strength * nuke.thermal_radius * 1.5), location)

        # Casualty counts
        self.blast_casualties = 0
        self.thermal_casualties = 0
        self.fallout_casualties = 0
        self.emp_impact_score = 0.0

        # Detailed impact data
        self.affected_cells_data = []

    def calculate_effects(self, wind_direction: Tuple[float, float] = None):
        """
        Calculate all effects of the detonation.

        Args:
            wind_direction: (dx, dy) normalized wind vector for fallout drift
        """
        self.affected_cells_data = []

        cells = self.grid.get_cells_in_radius(
            self.location[0],
            self.location[1],
            int(self.nuke.fallout_strength * self.nuke.thermal_radius * 1.5)
        )

        for cell in cells:
            x, y = cell['x'], cell['y']
            distance = cell['distance']
            population = cell['population']
            terrain = cell['terrain']

            cell_data = {
                'x': x,
                'y': y,
                'population': population,
                'terrain': terrain.name,
                'distance': distance,
                'effects': {}
            }

            # Blast zone (instant death)
            if distance <= self.nuke.blast_radius:
                blast_casualty_factor = 0.95
                casualties = int(population * blast_casualty_factor)
                self.blast_casualties += casualties
                cell_data['effects']['blast'] = casualties
                cell_data['severity'] = 'CRITICAL'

            # Thermal zone (severe burns, fires)
            elif distance <= self.nuke.thermal_radius:
                thermal_casualty_factor = 0.6 * (1.0 - (distance - self.nuke.blast_radius) / (self.nuke.thermal_radius - self.nuke.blast_radius))
                casualties = int(population * thermal_casualty_factor)
                self.thermal_casualties += casualties
                cell_data['effects']['thermal'] = casualties
                cell_data['severity'] = 'SEVERE'

            # Fallout zone
            if distance <= self.fallout_zone.radius:
                fallout_distance_factor = 1.0 - (distance / self.fallout_zone.radius)
                fallout_casualty_base = population * self.nuke.fallout_strength * fallout_distance_factor * 0.3
                terrain_protection = terrain.fallout_protection
                casualties = int(fallout_casualty_base * (2.0 - terrain_protection))
                self.fallout_casualties += casualties
                cell_data['effects']['fallout'] = casualties

                if 'severity' not in cell_data:
                    if distance <= self.nuke.thermal_radius * 0.5:
                        cell_data['severity'] = 'HIGH'
                    elif distance <= self.nuke.thermal_radius:
                        cell_data['severity'] = 'MODERATE'
                    else:
                        cell_data['severity'] = 'LOW'

            # EMP impact
            if distance <= self.nuke.emp_radius:
                emp_factor = 1.0 - (distance / self.nuke.emp_radius)
                self.emp_impact_score += emp_factor * 10.0

            if cell_data['effects']:
                self.affected_cells_data.append(cell_data)

        # Calculate average EMP impact
        if self.emp_zone.radius > 0:
            self.emp_impact_score = min(100.0, self.emp_impact_score / (self.nuke.emp_radius / 100.0))

    def get_total_casualties(self) -> int:
        """Get total casualty count."""
        return self.blast_casualties + self.thermal_casualties + self.fallout_casualties

    def get_affected_area_km2(self) -> float:
        """Estimate affected area in square kilometers."""
        area_m2 = np.pi * (self.nuke.fallout_zone.radius ** 2)
        area_km2 = area_m2 / (1000 ** 2)
        return area_km2

    def to_dict(self) -> dict:
        """Convert results to dictionary format."""
        return {
            'timestamp': self.timestamp,
            'nuke': {
                'name': self.nuke.name,
                'material': self.nuke.material,
                'yield_kt': self.nuke.yield_kilotons,
            },
            'location': {'x': self.location[0], 'y': self.location[1]},
            'zones': {
                'blast_radius': self.nuke.blast_radius,
                'thermal_radius': self.nuke.thermal_radius,
                'emp_radius': self.nuke.emp_radius,
                'fallout_radius': self.fallout_zone.radius,
            },
            'casualties': {
                'blast': self.blast_casualties,
                'thermal': self.thermal_casualties,
                'fallout': self.fallout_casualties,
                'total': self.get_total_casualties(),
            },
            'effects': {
                'emp_impact_score': round(self.emp_impact_score, 2),
                'affected_area_km2': round(self.get_affected_area_km2(), 2),
                'fallout_duration_hours': self.nuke.fallout_duration_hours,
            }
        }

    def generate_report(self) -> str:
        """Generate a formatted text report of the simulation."""
        report = []
        report.append("\n" + "=" * 60)
        report.append("NUCLEAR DETONATION SIMULATION REPORT")
        report.append("=" * 60)

        report.append(f"\nSimulation Timestamp: {self.timestamp}")
        report.append(f"\nWeapon Used: {self.nuke.name}")
        report.append(f"Material: {self.nuke.material}")
        report.append(f"Yield: {self.nuke.yield_kilotons} kilotons")

        report.append(f"\n--- DETONATION LOCATION ---")
        report.append(f"Ground Zero: ({self.location[0]}, {self.location[1]})")

        report.append(f"\n--- EFFECT ZONES ---")
        report.append(f"Blast Radius: {self.nuke.blast_radius:,} meters")
        report.append(f"Thermal Radius: {self.nuke.thermal_radius:,} meters")
        report.append(f"EMP Radius: {self.nuke.emp_radius:,} meters")
        report.append(f"Fallout Radius: {self.fallout_zone.radius:,} meters")

        report.append(f"\n--- CASUALTY ESTIMATES ---")
        report.append(f"Blast Casualties: {self.blast_casualties:,}")
        report.append(f"Thermal Casualties: {self.thermal_casualties:,}")
        report.append(f"Fallout Casualties: {self.fallout_casualties:,}")
        report.append(f"Total Casualties: {self.get_total_casualties():,}")

        report.append(f"\n--- INFRASTRUCTURE IMPACT ---")
        report.append(f"EMP Impact Score: {self.emp_impact_score:.1f}/100.0")
        report.append(f"Affected Area: {self.get_affected_area_km2():.2f} km²")
        report.append(f"Fallout Duration: {self.nuke.fallout_duration_hours} hours")

        if self.affected_cells_data:
            report.append(f"\nMost Severely Impacted Areas: {len(self.affected_cells_data)} cells")
            critical_cells = [c for c in self.affected_cells_data if c.get('severity') == 'CRITICAL']
            report.append(f"  - Critical: {len(critical_cells)} cells")

        report.append("\n" + "=" * 60 + "\n")

        return "\n".join(report)


class Simulation:
    """Main simulation controller for managing multiple detonations."""

    def __init__(self, grid: GridWorld):
        self.grid = grid
        self.detonations: List[DetonationResult] = []

    def detonate(self, nuke: NukeType, location: Tuple[int, int], wind_direction: Tuple[float, float] = None) -> DetonationResult:
        """
        Execute a nuclear detonation at the specified location.

        Args:
            nuke: The nuclear weapon to detonate
            location: (x, y) coordinates for ground zero
            wind_direction: Normalized (dx, dy) vector for fallout drift

        Returns:
            DetonationResult object with all calculations
        """
        result = DetonationResult(nuke, location, self.grid)
        result.calculate_effects(wind_direction)
        self.detonations.append(result)
        return result

    def get_combined_casualties(self) -> int:
        """Get total casualties from all detonations."""
        return sum(d.get_total_casualties() for d in self.detonations)

    def export_to_json(self, filename: str):
        """Export all detonation results to JSON file."""
        data = {
            'simulation_metadata': {
                'grid_width': self.grid.width,
                'grid_height': self.grid.height,
                'total_detonations': len(self.detonations),
            },
            'detonations': [d.to_dict() for d in self.detonations],
            'summary': {
                'total_casualties': self.get_combined_casualties(),
                'total_affected_area_km2': sum(d.get_affected_area_km2() for d in self.detonations),
            }
        }

        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

    def generate_summary_report(self) -> str:
        """Generate a summary report for all detonations."""
        report = []
        report.append("\n" + "=" * 60)
        report.append("SIMULATION SUMMARY")
        report.append("=" * 60)
        report.append(f"\nTotal Detonations: {len(self.detonations)}")
        report.append(f"Total Casualties: {self.get_combined_casualties():,}")
        report.append(f"Total Affected Area: {sum(d.get_affected_area_km2() for d in self.detonations):.2f} km²")

        if self.detonations:
            report.append("\n--- INDIVIDUAL DETONATIONS ---")
            for i, det in enumerate(self.detonations, 1):
                report.append(f"\n[{i}] {det.nuke.name} at ({det.location[0]}, {det.location[1]})")
                report.append(f"    Casualties: {det.get_total_casualties():,}")

        report.append("\n" + "=" * 60 + "\n")
        return "\n".join(report)
