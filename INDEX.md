# Nuclear Simulator - File Index and Navigation Guide

## Quick Navigation

### 🚀 START HERE
- **[QUICKSTART.md](QUICKSTART.md)** - Get up and running in 5 minutes
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Project overview and features

### 📖 DOCUMENTATION
- **[README.md](README.md)** - Complete documentation (most comprehensive)
- **[USAGE.md](USAGE.md)** - Detailed usage guide with examples
- **[INDEX.md](INDEX.md)** - This file (navigation guide)

### 🐍 PYTHON MODULES

#### Core Simulation
- **[nuke_types.py](nuke_types.py)** - Nuclear weapon specifications
  - `NukeType` class
  - `NUKE_DATABASE` with 6 weapons
  - `get_nuke()`, `list_nukes()` functions

- **[grid_world.py](grid_world.py)** - 2D world generation
  - `TerrainType` enum (5 terrain types)
  - `Cell` data class
  - `GridWorld` class with procedural generation

- **[simulation.py](simulation.py)** - Detonation physics
  - `DetonationZone` class
  - `DetonationResult` class
  - `Simulation` main engine

#### Interfaces
- **[visualization.py](visualization.py)** - Matplotlib visualization
  - `SimulationVisualizer` class
  - Methods: `plot_world_state()`, `plot_detonation()`, `plot_multiple_detonations()`

- **[api.py](api.py)** - High-level API
  - `NukeSimulationAPI` class
  - Convenience functions: `quick_simulation()`, `batch_simulation()`, `compare_nukes()`

- **[main.py](main.py)** - Interactive CLI
  - `NukeSimulator` class with menu interface
  - 8 menu options

#### Startup
- **[__main__.py](__main__.py)** - Package entry point

### 🧪 TESTING
- **[test_imports.py](test_imports.py)** - Test module imports
  - Verifies all modules can be imported
  - Tests nuke database accessibility

- **[test_functionality.py](test_functionality.py)** - Full functional tests
  - 7 comprehensive test suites
  - Tests all major components

### 📚 EXAMPLES & DEMONSTRATIONS
- **[examples.py](examples.py)** - 7 example scenarios
  1. Quick single simulation
  2. API usage with multiple detonations
  3. Visualization generation
  4. Batch scenario processing
  5. Nuclear weapons comparison
  6. Wind direction effects
  7. Data analysis

### ⚙️ CONFIGURATION
- **[requirements.txt](requirements.txt)** - Python dependencies
  - numpy >= 1.19.0
  - matplotlib >= 3.0.0

- **[.gitignore](.gitignore)** - Git ignore patterns

## File Size Reference

| File | Size | Lines | Purpose |
|------|------|-------|---------|
| nuke_types.py | 3.7K | 85 | Weapon database |
| grid_world.py | 5.8K | 184 | World generation |
| simulation.py | 12K | 320 | Physics engine |
| visualization.py | 9.8K | 270 | Visualization |
| api.py | 7.5K | 200 | Public API |
| main.py | 11K | 350 | CLI interface |
| examples.py | 5.9K | 200 | Examples |
| test_imports.py | 2.6K | 80 | Import tests |
| test_functionality.py | 6.6K | 200 | Functional tests |
| __main__.py | 184B | 10 | Entry point |
| **Code Total** | **~65K** | **~1,900** | |
| README.md | 11K | 450 | Documentation |
| USAGE.md | 14K | 550 | Usage guide |
| QUICKSTART.md | 5.3K | 200 | Quick start |
| PROJECT_SUMMARY.md | 10K | 400 | Summary |
| INDEX.md | This | — | Navigation |
| **Docs Total** | **~50K** | **~1,600** | |
| **TOTAL** | **~115K** | **~3,500** | |

## Module Dependencies

```
nuke_types.py
    │
    ├─→ grid_world.py (numpy, enum, dataclass)
    │       │
    │       └─→ simulation.py (numpy, typing)
    │               │
    │               └─→ visualization.py (matplotlib, numpy)
    │                       │
    │                       └─→ api.py (matplotlib, json)
    │                               │
    │                               ├─→ main.py (CLI interface)
    │                               ├─→ examples.py (examples)
    │                               └─→ test_*.py (testing)
    │
    └─→ External: json, datetime, typing
```

## Class Hierarchy

```
NukeType (dataclass)
    ├─ name, description
    ├─ material, yield_kilotons
    └─ blast_radius, thermal_radius, emp_radius, fallout_strength

TerrainType (Enum)
    ├─ WATER (property: population_factor, fallout_protection, color_code)
    ├─ RURAL
    ├─ FOREST
    ├─ SUBURBAN
    └─ URBAN

Cell (dataclass)
    ├─ x, y
    ├─ terrain: TerrainType
    └─ population_density

GridWorld
    ├─ width, height, seed
    ├─ terrain (numpy array)
    ├─ population_density (numpy array)
    └─ Methods: get_terrain_at(), get_population_at(), get_cells_in_radius()

DetonationZone
    ├─ zone_type, radius, center
    └─ Methods: contains_point(), distance_to_point()

DetonationResult
    ├─ nuke, location, grid, timestamp
    ├─ blast_zone, thermal_zone, emp_zone, fallout_zone
    ├─ casualty counts (blast, thermal, fallout)
    ├─ affected_cells_data
    └─ Methods: calculate_effects(), get_total_casualties(), to_dict(), generate_report()

Simulation
    ├─ grid, detonations (list)
    └─ Methods: detonate(), get_combined_casualties(), export_to_json(), generate_summary_report()

SimulationVisualizer
    ├─ grid, figure, ax
    └─ Methods: plot_world_state(), plot_detonation(), plot_multiple_detonations(), save()

NukeSimulationAPI
    ├─ grid, simulation, visualizer
    └─ Methods: detonate(), detonate_multiple(), plot_*(), export_json(), get_*_report()

NukeSimulator (CLI)
    ├─ grid, simulation, visualizer
    └─ Methods: menu methods for each CLI option
```

## Getting Started Paths

### Path 1: CLI Exploration (30 minutes)
1. Install: `pip install -r requirements.txt`
2. Run: `python main.py`
3. Follow menu options 1-7
4. Read: QUICKSTART.md

### Path 2: Python Programming (1 hour)
1. Install dependencies
2. Read: api.py docstrings
3. Run: `python examples.py`
4. Create your own script based on examples
5. Read: USAGE.md

### Path 3: Educational Understanding (2 hours)
1. Read: PROJECT_SUMMARY.md
2. Read: README.md
3. Run: `python main.py` with different scenarios
4. Examine: grid_world.py and simulation.py source code
5. Modify: nuke_types.py to add new weapons

### Path 4: Development & Extension (ongoing)
1. Read: All documentation
2. Run: `python test_functionality.py`
3. Study: Source code architecture
4. Extend: Add features, modify calculations
5. Contribute: Create pull requests

## Key Concepts

### Weapons
- **Little Boy**: Gun-type uranium device (15 KT)
- **Castle Bravo**: Multi-stage thermonuclear (15,000 KT)
- **Tsar Bomba**: Largest weapon ever detonated (50,000 KT)
- **Fat Man**: Plutonium implosion device (22 KT)
- **Tactical Nuke**: Small-yield weapon (1 KT)
- **Neutron Bomb**: Enhanced radiation (1 KT)

### Zones
- **Blast Zone**: Instant destruction
- **Thermal Zone**: Heat and fire effects
- **EMP Zone**: Electronics damage
- **Fallout Zone**: Long-term radiation

### Terrain Types
- **Urban** (100%): Dense population, good infrastructure
- **Suburban** (70%): Mixed population and buildings
- **Rural** (30%): Sparse population, farms
- **Forest** (10%): Very sparse population, trees
- **Water** (0%): No population

### Casualty Types
- **Blast**: Pressure wave injuries (95% fatality in zone)
- **Thermal**: Heat burns and fires (60% at edge, decreasing)
- **Fallout**: Radiation sickness (population/terrain dependent)

## Common Tasks

### Run Quick Test
```bash
python test_imports.py
```

### Run Full Tests
```bash
python test_functionality.py
```

### Run Examples
```bash
python examples.py
```

### Interactive Simulation
```bash
python main.py
```

### Python Script
```python
from api import quick_simulation
results = quick_simulation('tsar_bomba', 250, 250)
print(results['report'])
```

## Important Files

### To Understand Core Concepts
1. nuke_types.py (weapon specs)
2. grid_world.py (world model)
3. simulation.py (physics)

### To Use the System
1. api.py (primary interface)
2. main.py (CLI)
3. examples.py (demonstrations)

### To Learn More
1. README.md (comprehensive)
2. USAGE.md (detailed guide)
3. PROJECT_SUMMARY.md (overview)

### To Extend
1. nuke_types.py (add weapons)
2. simulation.py (modify physics)
3. visualization.py (new plots)
4. api.py (new convenience functions)

## Troubleshooting

### Import Errors
→ Check: requirements.txt and requirements installation

### Test Failures
→ Run: test_imports.py first, then test_functionality.py

### Visualization Issues
→ Check: Matplotlib backend (may need GUI)

### Performance Issues
→ Use: Smaller grids (300×300) or more powerful system

### Unknown Issues
→ Read: USAGE.md Troubleshooting section

## Learning Resources in Order

1. **QUICKSTART.md** (5 min) - Get running
2. **PROJECT_SUMMARY.md** (15 min) - Understand project
3. **examples.py** (30 min) - See it in action
4. **api.py docstrings** (30 min) - API reference
5. **README.md** (45 min) - Comprehensive guide
6. **USAGE.md** (60 min) - Detailed instructions
7. **Source code** (ongoing) - Deep understanding

## Next Steps

- [ ] Install dependencies
- [ ] Run test_imports.py
- [ ] Run examples.py
- [ ] Try interactive CLI (main.py)
- [ ] Create custom Python script
- [ ] Read full documentation
- [ ] Extend with new features
- [ ] Integrate into your project

---

**Total Project Size**: ~3,700 lines of code and documentation
**Complexity**: Intermediate (good learning project)
**Time to Master**: 2-4 hours
**Time to Extend**: 1-2 hours per feature

Enjoy the simulator! 🚀
