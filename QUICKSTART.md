# Nuclear Simulator - Quick Start Guide

## Installation & Setup (2 minutes)

```bash
# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import numpy, matplotlib; print('✓ Ready to go!')"
```

## Option 1: Interactive CLI (Guided Experience)

Best for: Learning, experimentation, exploring features

```bash
python main.py
```

Then follow the menu:
1. Select "Initialize new world"
2. Use default sizes or customize
3. Select "Detonate a nuke"
4. Choose a nuke type (try "Tsar Bomba")
5. Enter coordinates (250, 250)
6. View the visualization when prompted

## Option 2: Quick Python Script

Best for: Quick results, automation

```python
from api import quick_simulation

# Run a simulation in one line
results = quick_simulation('tsar_bomba', 250, 250)

# Get the report
print(results['report'])

# See total casualties
print(f"Total casualties: {results['total_casualties']:,}")
```

## Option 3: Run Examples

Best for: Seeing all features

```bash
python examples.py
```

This runs 7 different example scenarios showing:
- Single detonations
- Multiple detonations
- Visualizations
- Data export
- Comparisons
- Wind effects
- Data analysis

## First Simulation: Step by Step

### Using CLI

```
1. Run: python main.py
2. Press "1" to initialize world (accept defaults)
3. Press "3" to detonate a nuke
4. Select nuke #6 (Tsar Bomba)
5. Enter X: 250, Y: 250
6. No wind needed
7. View the visualization
```

### Using Python API

```python
from api import NukeSimulationAPI

# Create world
api = NukeSimulationAPI()

# Execute detonation
result = api.detonate('tsar_bomba', x=250, y=250)

# See results
print(result.generate_report())

# Visualize
api.plot_detonation(save_to='my_detonation.png')
```

## Common Tasks

### Compare All Weapons

```python
from api import compare_nukes

print(compare_nukes(x=250, y=250))
```

### Run Multiple Detonations

```python
from api import NukeSimulationAPI

api = NukeSimulationAPI()

api.detonate('little_boy', 100, 100)
api.detonate('castle_bravo', 300, 300)
api.detonate('tsar_bomba', 250, 250)

print(api.get_summary_report())
api.plot_multiple_detonations(save_to='overview.png')
```

### Export Results

```python
from api import NukeSimulationAPI

api = NukeSimulationAPI()
api.detonate('fatman', 250, 250)

# Export to JSON
api.export_json('results.json')

# Get as dictionary
data = api.get_detonation_data()
print(f"Casualties: {data['casualties']['total']:,}")
```

### Generate Visualizations

```python
api = NukeSimulationAPI()

# World map
api.plot_world(save_to='world.png')

# After detonation
api.detonate('castle_bravo', 200, 300)
api.plot_detonation(save_to='detonation.png')
```

## Output Files

### Visualization Files (.png)

- **world_map.png** - Terrain and population density
- **detonation.png** - Zones and casualty heatmap
- **multiple.png** - All detonations on one map

### Data Files (.json)

- **results.json** - Complete simulation data
- Can be imported into other analysis tools

## Understanding the Output

### Casualty Numbers

```
Blast Casualties: 2,450,000
  - Instant death within blast radius
  - 95% fatality rate in affected areas

Thermal Casualties: 1,230,000
  - Severe burns and heat effects
  - Decreases with distance from ground zero

Fallout Casualties: 890,000
  - Long-term radiation effects
  - Depends on terrain protection

Total: 4,570,000
```

### Zone Sizes

- **Blast Zone** (red) - Instant destruction
- **Thermal Zone** (orange) - Severe burns/fires
- **EMP Zone** (green) - Electronics damage
- **Fallout Zone** (yellow) - Radiation effects

### EMP Impact Score

- 0-30: Minor (limited electronics affected)
- 30-60: Moderate (widespread disruption)
- 60-85: Severe (critical infrastructure down)
- 85-100: Catastrophic (regional blackout)

## Terrain Types & Effects

| Type | Population | Fallout Protection | Notes |
|------|-----------|-------------------|-------|
| Water | 0% | High | Safe but low population |
| Forest | 10% | Moderate | Some shelter |
| Rural | 30% | Low | Sparse population |
| Suburban | 70% | Moderate-High | Dense population |
| Urban | 100% | High | Maximum population, good shelters |

## Tips for Experimentation

1. **Vary Location**: Try different coordinates to see population effects
2. **Compare Weapons**: Use same location for different nukes
3. **Wind Direction**: See how fallout spreads differently
4. **World Seed**: Use same seed to compare different scenarios
5. **Multiple Detonations**: See cumulative effects

## Troubleshooting

**Issue**: "No module named 'numpy'"
```bash
pip install numpy matplotlib
```

**Issue**: Visualization won't display
```python
# Instead of showing, save to file
api.plot_detonation(save_to='output.png')
```

**Issue**: Program crashes on large grids
- Start with 300×300 grid
- Use larger systems for 1000×1000 grids

## Next Steps

1. Read **README.md** for comprehensive documentation
2. Explore **examples.py** for advanced usage
3. Try **api.py** for programmatic integration
4. Study **simulation.py** to understand calculations

## Educational Use

Perfect for:
- Understanding weapon effects
- Studying urban planning impacts
- Teaching simulation concepts
- Game development mechanics
- Risk assessment exercises
- Historical comparison analysis

**Remember**: This is a simplified educational model for learning purposes only.
