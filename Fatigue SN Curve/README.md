# Fatigue S-N Curve Tool

## Overview
This project calculates fatigue life using the Basquin S-N curve model.

It is designed as a lightweight engineering tool for:
- Fatigue life estimation
- FEM post-processing workflows
- Automated durability checks

## Features
- Multiple materials (steel, aluminum)
- CSV input (FEM-like stress data)
- Fatigue life calculation
- Endurance limit check
- S-N curve plotting

## How to Run

1. **Install dependencies:**
   ```bash
   pip install pandas matplotlib numpy
   ```

2. **Prepare input data:**
   - Create or use the existing `data/stress_data.csv` file with a `stress` column
   - Example format:
     ```csv
     stress
     400
     350
     300
     ```

3. **Configure material:**
   - Edit `main.py` and set the `material_name` variable:
     ```python
     material_name = "steel"  # or "aluminum"
     ```

4. **Run the analysis:**
   ```bash
   python main.py
   ```

5. **View results:**
   - Check `results/fatigue_results.csv` for calculated fatigue life
   - View the generated S-N curve plot

## Project Structure

```
Fatigue SN Curve/
├── main.py                 # Entry point for the analysis
├── fatigue_model.py        # Core fatigue life calculation (Basquin's formula)
├── materials.py            # Material properties database
├── io_utils.py             # CSV file I/O operations
├── plot_utils.py           # S-N curve visualization
├── PHYSICS.md              # Detailed physics background
├── README.md               # This file
├── data/
│   └── stress_data.csv     # Input: Stress amplitude values
└── results/
    └── fatigue_results.csv # Output: Calculated fatigue life
```

## Input Format

**Input file:** `data/stress_data.csv`

Must contain a `stress` column with stress amplitude values (in MPa):

```csv
stress
400
350
300
250
200
150
```

## Output Format

**Output file:** `results/fatigue_results.csv`

Contains the original stress data plus calculated results:

| stress | life_cycles | infinite_life |
|--------|-------------|---------------|
| 400    | 1234.5      | False         |
| 350    | 2456.7      | False         |
| 300    | 5678.9      | False         |
| 250    | 15234.2     | False         |
| 200    | 45678.9     | True          |
| 150    | True        | True          |

- **life_cycles:** Number of stress cycles to failure (Basquin's formula result)
- **infinite_life:** True if stress is below endurance limit (no failure expected)

## Available Materials

Two materials are pre-configured in `materials.py`:

### Steel
- **Fatigue strength coefficient (σ_f):** 1000 MPa
- **Fatigue exponent (b):** -0.1
- **Endurance limit:** 200 MPa

### Aluminum
- **Fatigue strength coefficient (σ_f):** 500 MPa
- **Fatigue exponent (b):** -0.08
- **Endurance limit:** None (no clear limit)

To add custom materials, edit `materials.py`:

```python
materials = {
    "custom_alloy": {
        "sigma_f": 800,
        "b": -0.12,
        "endurance_limit": 250
    }
}
```

## Physics Background

For detailed information about:
- S-N curve theory and Basquin's equation
- Fatigue mechanisms and failure modes
- Endurance limits and material differences
- Mathematical formulas and derivations

See [PHYSICS.md](PHYSICS.md)

## Usage Example

```python
from fatigue_model import fatigue_life
from materials import materials
from io_utils import read_stress_data, save_results

# Get material properties
mat = materials["steel"]
sigma_f = mat["sigma_f"]
b = mat["b"]

# Load stress data
df = read_stress_data("data/stress_data.csv")

# Calculate fatigue life
df["life_cycles"] = fatigue_life(df["stress"], sigma_f, b)

# Save results
save_results(df, "results/fatigue_results.csv")
```

## Interpreting Results

1. **life_cycles:** Lower stress → more cycles needed to fail
   - Values can be very large for low stress amplitudes
   - Compare against expected service cycle count

2. **infinite_life flag:** Material won't fail if stressed below endurance limit
   - Only applies to materials with defined endurance limits (steel)
   - Aluminum has no clear limit and can eventually fail

3. **S-N curve:** Visualizes the stress-life relationship
   - Generated automatically and shows material behavior across cycle range
   - Saved as `sn_curve.png`

## Dependencies

- `pandas` - Data manipulation and CSV I/O
- `numpy` - Numerical calculations
- `matplotlib` - Plotting S-N curves

## Technical Notes

- Basquin's formula uses a power-law relationship between stress and cycles
- The factor 0.5 in calculations accounts for half-life in cyclic loading
- Stress amplitude must be positive; very small values are clamped to 1e-6
- Results are accurate within the range of experimental data used to calibrate material properties

## License

This project is provided as-is for educational and engineering purposes.