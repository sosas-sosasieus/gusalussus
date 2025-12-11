"""
Nuclear weapon types and their specifications.
Educational/fictional data for simulation purposes.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class NukeType:
    """Represents a nuclear weapon with its characteristics."""
    name: str
    description: str
    material: str
    yield_kilotons: float
    blast_radius: int
    thermal_radius: int
    emp_radius: int
    fallout_strength: float
    fallout_duration_hours: int

    def __str__(self) -> str:
        return f"{self.name} ({self.yield_kilotons} KT)"


# Dictionary of historically inspired fictional nukes
NUKE_DATABASE: Dict[str, NukeType] = {
    "little_boy": NukeType(
        name="Little Boy",
        description="Gun-type uranium-235 device. Historical reference from 1945.",
        material="Uranium-235",
        yield_kilotons=15,
        blast_radius=1200,
        thermal_radius=2200,
        emp_radius=3500,
        fallout_strength=0.6,
        fallout_duration_hours=48
    ),
    "castle_bravo": NukeType(
        name="Castle Bravo",
        description="Hydrogen bomb. Multi-stage thermonuclear device.",
        material="Uranium-238/Lithium-6 Deuteride",
        yield_kilotons=15000,
        blast_radius=8000,
        thermal_radius=15000,
        emp_radius=25000,
        fallout_strength=0.85,
        fallout_duration_hours=240
    ),
    "tsar_bomba": NukeType(
        name="Tsar Bomba",
        description="Largest thermonuclear weapon ever detonated. Soviet Union, 1961.",
        material="Uranium-238/Lithium-6 Deuteride",
        yield_kilotons=50000,
        blast_radius=11000,
        thermal_radius=21000,
        emp_radius=35000,
        fallout_strength=0.95,
        fallout_duration_hours=504
    ),
    "tactical_nuke": NukeType(
        name="Tactical Nuke",
        description="Small-yield tactical nuclear weapon.",
        material="Plutonium-239",
        yield_kilotons=1,
        blast_radius=400,
        thermal_radius=800,
        emp_radius=1500,
        fallout_strength=0.4,
        fallout_duration_hours=24
    ),
    "fatman": NukeType(
        name="Fat Man",
        description="Implosion-type plutonium device. Historical reference from 1945.",
        material="Plutonium-239",
        yield_kilotons=22,
        blast_radius=1500,
        thermal_radius=2700,
        emp_radius=4500,
        fallout_strength=0.7,
        fallout_duration_hours=72
    ),
    "neutron_bomb": NukeType(
        name="Neutron Bomb",
        description="Enhanced radiation device with lower blast yield.",
        material="Lithium-6 Deuteride",
        yield_kilotons=1,
        blast_radius=200,
        thermal_radius=500,
        emp_radius=2000,
        fallout_strength=0.2,
        fallout_duration_hours=12
    ),
}


def get_nuke(nuke_id: str) -> NukeType:
    """Get a nuke type by ID."""
    if nuke_id not in NUKE_DATABASE:
        raise ValueError(f"Unknown nuke type: {nuke_id}. Available: {list(NUKE_DATABASE.keys())}")
    return NUKE_DATABASE[nuke_id]


def list_nukes() -> List[str]:
    """List all available nuke types."""
    return list(NUKE_DATABASE.keys())


def get_nuke_display_info(nuke_id: str) -> str:
    """Get formatted display information about a nuke."""
    nuke = get_nuke(nuke_id)
    return f"""
    {nuke.name}
    {'-' * len(nuke.name)}
    Description: {nuke.description}
    Material: {nuke.material}
    Yield: {nuke.yield_kilotons} kilotons
    
    EFFECTS RADIUS:
    - Blast: {nuke.blast_radius} meters
    - Thermal: {nuke.thermal_radius} meters
    - EMP: {nuke.emp_radius} meters
    - Fallout Strength: {nuke.fallout_strength * 100:.0f}%
    - Fallout Duration: {nuke.fallout_duration_hours} hours
    """
