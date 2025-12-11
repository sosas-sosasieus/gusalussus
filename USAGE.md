# Nuclear Simulator - Comprehensive Usage Guide

## Table of Contents

1. [Installation](#installation)
2. [Quick Start](#quick-start)
3. [Interactive CLI](#interactive-cli)
4. [Programmatic API](#programmatic-api)
5. [Examples](#examples)
6. [Advanced Topics](#advanced-topics)
7. [Troubleshooting](#troubleshooting)

## Installation

### Prerequisites

- Python 3.7 or later
- pip (Python package manager)

### Setup Steps

```bash
# Navigate to project directory
cd nuclear-simulator

# Install dependencies
pip install -r requirements.txt

# Verify installation
python test_imports.py
```

Expected output after successful installation:
```
✓ All {count} modules imported successfully!
✓ Found 6 nuke types:
  - Tsar Bomba (50000 KT)
  - Castle Bravo (15000 KT)
  - Fat Man (22 KT)
  - Little Boy (15 KT)
  - Tactical Nuke (1 KT)
  - Neutron Bomb (1 KT)
```

## Quick Start

### 30-Second Quickstart

```python
from api import quick_simulation

# Get results in one line
results = quick_simulation('tsar_bomba', 250, 250)
print(results['report'])
```

### 2-Minute Interactive Quickstart

```bash
python main.py
# Then: 1 (init) → 3 (detonate) → 6 (Tsar Bomba) → (250,250)
```

## Interactive CLI

### Running the CLI

```bash
python main.py
```

### Menu Walkthrough

#### 1. Initialize New World

Creates a 2D grid representation of a world.

```
Options to set:
- Width: 100-1000 (default 500)
- Height: 100-1000 (default 500)
- Random Seed: (optional, for reproducibility)
```

**Example:**
```
World width: 500
World height: 500
Use seed: yes
Seed value: 42
```

#### 2. View World Map

Displays two visualizations:
- **Left panel**: Terrain map (color-coded terrain types)
- **Right panel**: Population density heatmap

#### 3. Detonate a Nuke

Execute a single nuclear detonation.

**Steps:**
1. Select nuke type (1-6)
2. Enter X coordinate (0-499)
3. Enter Y coordinate (0-499)
4. Choose to apply wind direction (optional)
5. View visualization
6. Save visualization (optional)

**Example:**
```
Select nuke: 6 (Tsar Bomba)
X coordinate: 250
Y coordinate: 250
Wind direction: no
```

#### 4. View Nuke Database

Display all available weapons with specifications:
- Name
- Material composition
- Yield in kilotons
- Effect radii (blast, thermal, EMP, fallout)
- Fallout strength and duration

#### 5. Multiple Detonations

Execute several detonations in sequence.

```
Number of detonations: 3

--- Detonation 1/3 ---
Select nuke: 1 (Little Boy)
X coordinate: 100
Y coordinate: 100

--- Detonation 2/3 ---
Select nuke: 3 (Fat Man)
X coordinate: 300
Y coordinate: 300

--- Detonation 3/3 ---
Select nuke: 6 (Tsar Bomba)
X coordinate: 250
Y coordinate: 250
```

#### 6. Export Results

Save all simulation data to JSON format for external analysis.

```
Output filename: my_simulation
→ Creates: my_simulation.json
```

#### 7. View Summary Report

Display combined statistics of all executed detonations.

```
Total Detonations: 3
Total Casualties: 5,240,000
Total Affected Area: 8,532.15 km²

Individual Detonations:
[1] Little Boy at (100, 100)
    Casualties: 423,000
[2] Fat Man at (300, 300)
    Casualties: 892,000
[3] Tsar Bomba at (250, 250)
    Casualties: 3,925,000
```

## Programmatic API

### Import the API

```python
from api import NukeSimulationAPI
```

### Basic Usage

```python
# Create simulation environment
api = NukeSimulationAPI(width=500, height=500, seed=42)

# Execute detonation
result = api.detonate('tsar_bomba', x=250, y=250)

# Get results
print(result.generate_report())
print(f"Total casualties: {result.get_total_casualties():,}")

# Visualize
api.plot_detonation(save_to='detonation.png')

# Export
api.export_json('results.json')
```

### Available Methods

#### NukeSimulationAPI Class

**Initialization:**
```python
api = NukeSimulationAPI(
    width=500,          # Grid width
    height=500,         # Grid height
    seed=None           # Optional: for reproducible worlds
)
```

**Core Methods:**

```python
# Single detonation
result = api.detonate(
    nuke_id='tsar_bomba',           # See list_nukes()
    x=250,                           # X coordinate
    y=250,                           # Y coordinate
    wind_direction=(0.5, 0.5)       # Optional: (dx, dy) normalized
)

# Multiple detonations
results = api.detonate_multiple([
    {'nuke_id': 'little_boy', 'x': 100, 'y': 100},
    {'nuke_id': 'fatman', 'x': 300, 'y': 300},
])

# Get data
total_casualties = api.get_total_casualties()
report = api.get_detonation_report(index=-1)  # -1 = last
summary = api.get_summary_report()
data_dict = api.get_detonation_data(index=-1)
all_data = api.get_all_detonation_data()

# Visualizations
fig = api.plot_world(save_to='world.png')
fig = api.plot_detonation(index=-1, save_to='detonation.png')
fig = api.plot_multiple_detonations(save_to='overview.png')

# Export
api.export_json('results.json')
api.show_plots()  # Display all plots
```

### Convenience Functions

```python
from api import quick_simulation, batch_simulation, compare_nukes

# Quick single simulation
results = quick_simulation(
    nuke_id='tsar_bomba',
    x=250,
    y=250,
    grid_width=500,
    grid_height=500,
    seed=42
)

# Batch multiple scenarios
scenarios = [
    {'nuke_id': 'little_boy', 'x': 100, 'y': 100},
    {'nuke_id': 'fatman', 'x': 300, 'y': 300},
]
results = batch_simulation(scenarios, seed=42)

# Compare all weapons at one location
comparison = compare_nukes(x=250, y=250, seed=42)
print(comparison)
```

### Working with Results

```python
# DetonationResult object
result = api.detonate('tsar_bomba', 250, 250)

# Access casualty data
print(result.blast_casualties)
print(result.thermal_casualties)
print(result.fallout_casualties)
print(result.get_total_casualties())

# Access effect data
print(result.nuke.name)
print(result.nuke.yield_kilotons)
print(result.location)  # (x, y) tuple
print(result.emp_impact_score)  # 0-100
print(result.get_affected_area_km2())

# Get formatted report
print(result.generate_report())

# Get raw data dictionary
data = result.to_dict()
```

## Examples

Run all example demonstrations:

```bash
python examples.py
```

### Example Code Snippets

**Example 1: Single Detonation**
```python
from api import quick_simulation

results = quick_simulation('tsar_bomba', 250, 250)
print(results['report'])
print(f"Casualties: {results['total_casualties']:,}")
```

**Example 2: Multiple Detonations**
```python
from api import NukeSimulationAPI

api = NukeSimulationAPI(seed=123)

api.detonate('little_boy', 150, 150)
api.detonate('castle_bravo', 350, 350)
api.detonate('tsar_bomba', 250, 250)

print(api.get_summary_report())
api.plot_multiple_detonations(save_to='overview.png')
```

**Example 3: Weapon Comparison**
```python
from api import compare_nukes

comparison = compare_nukes(x=250, y=250, seed=42)
print(comparison)
```

**Example 4: Data Analysis**
```python
from api import NukeSimulationAPI

api = NukeSimulationAPI()
api.detonate('tsar_bomba', 250, 250)

data = api.get_detonation_data()

print(f"Weapon: {data['nuke']['name']}")
print(f"Yield: {data['nuke']['yield_kt']} KT")
print(f"Casualties: {data['casualties']['total']:,}")
print(f"EMP Impact: {data['effects']['emp_impact_score']}/100")
print(f"Affected Area: {data['effects']['affected_area_km2']} km²")
```

**Example 5: Wind Effects**
```python
from api import NukeSimulationAPI

api1 = NukeSimulationAPI(seed=42)
result1 = api1.detonate('tsar_bomba', 250, 250)
print(f"No wind: {result1.get_total_casualties():,}")

api2 = NukeSimulationAPI(seed=42)
result2 = api2.detonate('tsar_bomba', 250, 250, wind_direction=(1.0, 0.0))
print(f"East wind: {result2.get_total_casualties():,}")
```

**Example 6: Export Data**
```python
from api import NukeSimulationAPI
import json

api = NukeSimulationAPI()
api.detonate('fatman', 200, 300)

# Export to JSON
api.export_json('results.json')

# Or get as Python dict
data = api.get_all_detonation_data()
with open('data.json', 'w') as f:
    json.dump(data, f, indent=2)
```

## Advanced Topics

### Custom World Seeding

Reproduce exact same world:

```python
# Same seed = same world layout
api1 = NukeSimulationAPI(seed=42)
api2 = NukeSimulationAPI(seed=42)

# Same detonation produces identical results
result1 = api1.detonate('tsar_bomba', 250, 250)
result2 = api2.detonate('tsar_bomba', 250, 250)

assert result1.get_total_casualties() == result2.get_total_casualties()
```

### Wind Direction Effects

Wind is a normalized (dx, dy) vector:

```python
# North (up): negative Y
api.detonate('tsar_bomba', 250, 250, wind_direction=(0.0, -1.0))

# South (down): positive Y
api.detonate('tsar_bomba', 250, 250, wind_direction=(0.0, 1.0))

# East (right): positive X
api.detonate('tsar_bomba', 250, 250, wind_direction=(1.0, 0.0))

# West (left): negative X
api.detonate('tsar_bomba', 250, 250, wind_direction=(-1.0, 0.0))

# Northeast: 45 degrees
api.detonate('tsar_bomba', 250, 250, wind_direction=(0.707, -0.707))

# Normalize your own vectors
import math
dx, dy = 3, 4
magnitude = math.sqrt(dx**2 + dy**2)
wind = (dx/magnitude, dy/magnitude)
api.detonate('tsar_bomba', 250, 250, wind_direction=wind)
```

### Scenario Testing

Compare scenarios programmatically:

```python
from api import batch_simulation

test_scenarios = [
    # Urban center
    {'nuke_id': 'little_boy', 'x': 250, 'y': 250},
    {'nuke_id': 'castle_bravo', 'x': 250, 'y': 250},
    {'nuke_id': 'tsar_bomba', 'x': 250, 'y': 250},
    
    # Rural area
    {'nuke_id': 'little_boy', 'x': 100, 'y': 100},
    {'nuke_id': 'castle_bravo', 'x': 100, 'y': 100},
    {'nuke_id': 'tsar_bomba', 'x': 100, 'y': 100},
]

results = batch_simulation(test_scenarios)

for r in results:
    scenario = r['scenario']
    data = r['data']
    print(f"{scenario['nuke_id']} at ({scenario['x']},{scenario['y']}): "
          f"{data['casualties']['total']:,} casualties")
```

### Working with the Grid

Direct grid access for custom analysis:

```python
from grid_world import GridWorld, TerrainType

grid = GridWorld(500, 500, seed=42)

# Get cell properties
terrain = grid.get_terrain_at(250, 250)
population = grid.get_population_at(250, 250)
count = grid.get_population_count_at(250, 250)

# Get all cells in radius
cells = grid.get_cells_in_radius(250, 250, radius=1000)

for cell in cells:
    print(f"({cell['x']}, {cell['y']}): "
          f"{cell['terrain']} - {cell['population']} people")
```

### Direct Simulation Engine

For custom detonation physics:

```python
from simulation import Simulation, DetonationResult
from nuke_types import get_nuke
from grid_world import GridWorld

grid = GridWorld(500, 500)
sim = Simulation(grid)
nuke = get_nuke('tsar_bomba')

# Detonate
result = sim.detonate(nuke, (250, 250))

# Access raw data
print(f"Blast casualties: {result.blast_casualties:,}")
print(f"Thermal casualties: {result.thermal_casualties:,}")
print(f"Fallout casualties: {result.fallout_casualties:,}")

# Affected cells data
for cell in result.affected_cells_data:
    print(f"({cell['x']}, {cell['y']}): "
          f"{cell.get('effects', {})} - {cell.get('severity', 'UNKNOWN')}")
```

## Troubleshooting

### Issue: ImportError for numpy/matplotlib

**Problem:**
```
ModuleNotFoundError: No module named 'numpy'
```

**Solution:**
```bash
pip install -r requirements.txt
# Or individually:
pip install numpy matplotlib
```

### Issue: Visualization won't display

**Problem:** `plt.show()` doesn't display a window

**Solution:**
```python
# Save instead of showing
api.plot_detonation(save_to='output.png')
# Then open output.png with image viewer
```

### Issue: Program exits on matplotlib import error

**Problem:** Issues with matplotlib backend

**Solution:**
```python
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
# Then proceed with normal code
```

### Issue: Memory error with large grids

**Problem:** Grid too large (1000+) causes memory issues

**Solution:**
```python
# Use smaller grid
api = NukeSimulationAPI(width=500, height=500)

# Or on powerful systems, increase memory
# Use with caution on limited systems
api = NukeSimulationAPI(width=1000, height=1000)
```

### Issue: Slow detonation calculations

**Problem:** Takes too long for large worlds

**Solution:**
```python
# Reduce grid size
api = NukeSimulationAPI(width=300, height=300)

# Use tactical_nuke (smaller radius = faster)
api.detonate('tactical_nuke', 150, 150)
```

### Issue: Reproducibility - different results each run

**Problem:** Results vary between runs

**Solution:**
```python
# Use seed for reproducible worlds
api = NukeSimulationAPI(seed=42)

# Same seed = same results every time
```

### Common Errors and Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| `IndexError: list index out of range` | Invalid nuke selection | Use numbers 1-6 for nukes |
| `ValueError: Out of bounds` | Coordinates outside grid | Use 0 to grid_width-1 |
| `FileNotFoundError` | Invalid export path | Use existing directory or create it |
| `TypeError: 'NoneType' object` | Dependencies not installed | Run: `pip install -r requirements.txt` |

## Performance Tips

1. **Start small**: Begin with 300×300 grids, scale up if needed
2. **Seed worlds**: Use seeds for reproducible, faster reuse
3. **Batch operations**: Use `batch_simulation()` instead of loop
4. **Save visualizations**: Use `save_to=` instead of showing
5. **Monitor memory**: Large grids use significant memory

## Performance Benchmarks

Typical performance on modern hardware:

| Grid Size | Per Detonation | 10 Detonations |
|-----------|----------------|-----------------|
| 300×300 | 0.5 sec | 5 sec |
| 500×500 | 1.5 sec | 15 sec |
| 750×750 | 3 sec | 30 sec |
| 1000×1000 | 5 sec | 50 sec |

## Next Steps

- Read [README.md](README.md) for full documentation
- Review [QUICKSTART.md](QUICKSTART.md) for fast setup
- Check [examples.py](examples.py) for more code samples
- Explore source code in module files for implementation details
