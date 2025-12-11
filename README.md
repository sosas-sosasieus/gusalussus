# Nuclear Detonation Simulator

A comprehensive Python simulation program for fictional nuclear detonations. Designed for educational and game-style demonstrations of nuclear weapon effects.

## Overview

This simulator models the effects of nuclear weapons on a 2D grid world, including:

- **Blast zones** - immediate destruction area
- **Thermal radiation zones** - heat and fire effects
- **EMP zones** - electromagnetic pulse effects
- **Fallout zones** - radioactive fallout spread
- **Casualty calculations** - based on population density and terrain

## Features

### Core Simulation Features

✓ **2D Grid World** (customizable size, 500×500 cells default)
✓ **6 Historical/Fictional Nuclear Weapons** with accurate data
✓ **Population Density Mapping** with terrain-based variations
✓ **Terrain Types** (Urban, Suburban, Rural, Forest, Water) with different vulnerability profiles
✓ **Dynamic Casualty Calculation** based on distance and terrain
✓ **Wind Direction Effects** on fallout spread
✓ **Multiple Detonations** in a single simulation
✓ **EMP Impact Scoring** for infrastructure damage
✓ **Fallout Duration Tracking** with realistic timescales

### Visualization

✓ **Terrain and Population Heatmaps**
✓ **Detonation Zone Visualization** (blast, thermal, EMP, fallout)
✓ **Casualty Distribution Heatmaps**
✓ **Casualty Breakdown Charts** (pie charts)
✓ **Multi-detonation Overview Maps**
✓ **PNG Export** for all visualizations

### Output & Analysis

✓ **Detailed Text Reports** for each detonation
✓ **Summary Reports** for multiple detonations
✓ **JSON Export** for programmatic analysis
✓ **Interactive CLI Menu** for guided usage
✓ **Programmatic API** for automation

## Installation

### Requirements

- Python 3.7+
- numpy
- matplotlib

### Setup

```bash
# Clone or navigate to the project directory
cd nuclear-simulator

# Install dependencies (if using pip)
pip install numpy matplotlib
```

## Usage

### Interactive CLI

Run the interactive menu-driven interface:

```bash
python main.py
```

Menu options:
1. **Initialize new world** - Create a new 2D grid with terrain and population
2. **View world map** - Display terrain and population density visualization
3. **Detonate a nuke** - Execute a single nuclear detonation
4. **View nuke database** - List all available weapons and their specs
5. **Multiple detonations** - Execute several detonations in sequence
6. **Export results** - Save simulation results to JSON file
7. **View summary report** - Display overview of all detonations
8. **Exit** - Quit the program

### Programmatic API

Use the Python API for automation and integration:

```python
from api import NukeSimulationAPI

# Create simulation environment
api = NukeSimulationAPI(width=500, height=500, seed=42)

# Execute detonations
result = api.detonate('tsar_bomba', x=250, y=250)

# Get results
print(result.get_total_casualties())
print(api.get_detonation_report())

# Export data
api.export_json('results.json')

# Visualize
api.plot_detonation(save_to='detonation.png')
```

### Quick Functions

For quick simulations:

```python
from api import quick_simulation, compare_nukes

# Single quick simulation
results = quick_simulation('tsar_bomba', 250, 250)

# Compare all weapons at same location
comparison = compare_nukes(250, 250)
print(comparison)
```

### Examples

Run example scripts:

```bash
python examples.py
```

Examples included:
1. Quick single simulation
2. API usage with multiple detonations
3. Visualization generation
4. Batch scenario processing
5. Nuclear weapons comparison
6. Wind direction effects
7. Data analysis

## Nuclear Weapons

Available weapons (historically inspired, fictional data):

| Name | Yield (KT) | Material | Blast Radius | Notes |
|------|-----------|----------|--------------|-------|
| Tsar Bomba | 50,000 | U-238/Li-6 | 11,000m | Largest thermonuclear weapon |
| Castle Bravo | 15,000 | U-238/Li-6 | 8,000m | Multi-stage thermonuclear |
| Fat Man | 22 | Pu-239 | 1,500m | Plutonium implosion device |
| Little Boy | 15 | U-235 | 1,200m | Uranium gun-type device |
| Tactical Nuke | 1 | Pu-239 | 400m | Small-yield tactical weapon |
| Neutron Bomb | 1 | Li-6 | 200m | Enhanced radiation device |

## Simulation Details

### Grid World

- **Cells**: Each cell represents 1m × 1m area
- **Terrain Types**: Water (0% population), Rural (30%), Forest (10%), Suburban (70%), Urban (100%)
- **Population**: Procedurally generated based on terrain with random variation
- **Customization**: Width, height, and random seed all configurable

### Detonation Zones

**Blast Zone (0 to blast_radius)**
- 95% casualty rate
- Complete destruction
- Instant effect

**Thermal Zone (blast_radius to thermal_radius)**
- Distance-based casualty rate (60% to 0%)
- Severe burns, fires, heat casualties
- Extends beyond blast zone

**EMP Zone (0 to emp_radius)**
- Electronics damage scoring
- Infrastructure impact calculation
- Varies by distance from ground zero

**Fallout Zone (0 to calculated radius)**
- Time-dependent casualty calculation
- Population density and terrain-dependent
- Wind direction affects spread pattern
- Duration varies by weapon (12-504 hours)

### Casualty Calculations

Casualties are calculated using simplified fictional formulas:

```
Blast Casualties = population * 0.95 (within blast radius)
Thermal Casualties = population * factor * (1 - distance_ratio)
Fallout Casualties = population * fallout_strength * distance_factor * terrain_modifier
EMP Score = distance_weighted_sum
```

All calculations are purely for educational simulation purposes.

## Output Examples

### Text Report

```
============================================================
NUCLEAR DETONATION SIMULATION REPORT
============================================================

Simulation Timestamp: 2024-01-15T10:30:45.123456
Weapon Used: Tsar Bomba
Material: Uranium-238/Lithium-6 Deuteride
Yield: 50000 kilotons

--- DETONATION LOCATION ---
Ground Zero: (250, 250)

--- EFFECT ZONES ---
Blast Radius: 11,000 meters
Thermal Radius: 21,000 meters
EMP Radius: 35,000 meters
Fallout Radius: 31,500 meters

--- CASUALTY ESTIMATES ---
Blast Casualties: 2,450,000
Thermal Casualties: 1,230,000
Fallout Casualties: 890,000
Total Casualties: 4,570,000

--- INFRASTRUCTURE IMPACT ---
EMP Impact Score: 85.3/100.0
Affected Area: 3,117.46 km²
Fallout Duration: 504 hours
```

### Visualizations

- **World Map**: Shows terrain distribution and population density
- **Detonation Map**: Displays blast, thermal, EMP, and fallout zones with color coding
- **Casualty Heatmap**: Shows concentration of casualties
- **Breakdown Chart**: Pie chart of casualty sources (blast/thermal/fallout)

### JSON Export

```json
{
  "simulation_metadata": {
    "grid_width": 500,
    "grid_height": 500,
    "total_detonations": 1
  },
  "detonations": [
    {
      "timestamp": "2024-01-15T10:30:45.123456",
      "nuke": {
        "name": "Tsar Bomba",
        "material": "Uranium-238/Lithium-6 Deuteride",
        "yield_kt": 50000
      },
      "location": {"x": 250, "y": 250},
      "zones": {
        "blast_radius": 11000,
        "thermal_radius": 21000,
        "emp_radius": 35000,
        "fallout_radius": 31500
      },
      "casualties": {
        "blast": 2450000,
        "thermal": 1230000,
        "fallout": 890000,
        "total": 4570000
      }
    }
  ]
}
```

## Module Structure

### Core Modules

- **nuke_types.py** - Nuclear weapon specifications and database
- **grid_world.py** - 2D world generation with terrain and population
- **simulation.py** - Detonation physics and casualty calculations
- **visualization.py** - Matplotlib-based visualization system
- **api.py** - High-level programmatic API

### Interface

- **main.py** - Interactive CLI menu interface
- **examples.py** - Usage examples and demonstrations

## Advanced Usage

### Custom World Generation

```python
from grid_world import GridWorld

# Create custom world
grid = GridWorld(width=1000, height=1000, seed=12345)
```

### Multiple Detonations with Wind

```python
from api import NukeSimulationAPI

api = NukeSimulationAPI()

# Detonate multiple times with wind effects
api.detonate('tsar_bomba', 200, 200, wind_direction=(1.0, 0.0))  # East wind
api.detonate('castle_bravo', 300, 300, wind_direction=(0.0, 1.0))  # South wind

api.plot_multiple_detonations(save_to='results.png')
```

### Batch Analysis

```python
from api import batch_simulation

scenarios = [
    {'nuke_id': 'little_boy', 'x': 100, 'y': 100},
    {'nuke_id': 'tsar_bomba', 'x': 250, 'y': 250},
    {'nuke_id': 'fatman', 'x': 400, 'y': 400},
]

results = batch_simulation(scenarios, seed=42)

for result in results:
    print(f"{result['scenario']}: {result['data']['casualties']['total']:,} casualties")
```

## Educational Context

This simulator is designed for:

- **Historical Education** - Understanding scale of historical weapons
- **Physics Demonstration** - Visual representation of detonation effects
- **Game Development** - Game mechanics and consequence simulation
- **Emergency Planning** - Educational scenario modeling
- **Risk Assessment** - Understanding impact zones and populations

**Important**: This is a **simplified fictional model** for educational purposes only. Real nuclear effects are far more complex and involve radiation, environmental factors, and psychological impacts not captured in this basic simulation.

## Performance Notes

- **Small worlds** (100×100): < 1 second per detonation
- **Medium worlds** (500×500): 1-3 seconds per detonation
- **Large worlds** (1000×1000): 5-10 seconds per detonation

Performance depends on:
- Grid size
- Number of affected cells
- System specifications

## Limitations & Disclaimers

1. **Simplified Model**: Real nuclear effects are vastly more complex
2. **Fictional Data**: Not based on actual classified information
3. **Educational Only**: Designed for learning purposes
4. **Population Estimates**: Using simplified distribution model
5. **No Radiation Physics**: Not modeling actual radiation transport
6. **No Environmental Effects**: Not modeling weather, atmospheric dispersion realistically
7. **No Long-term Effects**: No modeling of genetic damage, economy impact, etc.

## License

This is educational software. Use responsibly for learning and game development purposes.

## Author Notes

This simulation demonstrates:
- Grid-based spatial modeling
- Python class design
- Matplotlib visualization
- Data processing and analysis
- CLI interface design
- API design patterns
- JSON serialization
- Procedural generation

It's a complete example of a medium-complexity educational simulation system with multiple interfaces and output formats.

## Support & Documentation

All modules include comprehensive docstrings. Key classes:

- `NukeType` - Weapon specification
- `GridWorld` - World representation
- `Simulation` - Main simulation engine
- `DetonationResult` - Result of one detonation
- `SimulationVisualizer` - Visualization system
- `NukeSimulationAPI` - High-level API

See docstrings in each module for detailed method documentation.
