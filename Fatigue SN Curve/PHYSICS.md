# Physics of Fatigue and S-N Curves

## What is Fatigue?

Fatigue is material failure that occurs when a component is subjected to **repeated or cyclic stress**, even if that stress is below the material's ultimate tensile strength. This is fundamentally different from static failure.

### Why Does Fatigue Happen?

When stress is applied repeatedly:
1. **Microscopic cracks initiate** at material defects (grain boundaries, impurities, surface scratches)
2. **Cracks propagate** through the material with each stress cycle
3. **Critical crack size** is reached when the remaining material can no longer support the load
4. **Sudden failure** occurs

This progressive failure happens because cyclic stress causes:
- Dislocation movement in the crystal lattice
- Plastic strain accumulation
- Microstructural damage that weakens the material
- Eventually catastrophic fracture

## The S-N Curve (Wöhler Curve)

The **Stress-Number of cycles (S-N) curve** is the fundamental relationship in fatigue analysis:

```
       Stress (σ)
          │
    High │     ╲  ╲
         │      ╲   ╲_____ Fatigue Limit / Endurance Limit
         │       ╲      (some materials)
    Low  │        ╲___
         │             ╲___
         └─────────────────────► Cycles to Failure (N)
          10³    10⁶    10⁷    10⁹  (log scale)
```

### Key Observations:

1. **Higher stress → Fewer cycles to failure** (inverse relationship)
2. **Lower stress → More cycles needed to fail**
3. **Some materials have an endurance limit** (horizontal asymptote)
   - Steel: typically has a clear endurance limit (~40% of ultimate strength)
   - Aluminum: no clear endurance limit (always gradually fails with enough cycles)

## Basquin's Equation (Power Law Model)

The relationship between stress and cycles is modeled using **Basquin's power law**:

### The Formula:

$$N = C \cdot \sigma^m$$

Or more commonly written as:

$$\sigma = \sigma_f \cdot (2N)^b$$

Where:
- **N** = Cycles to failure
- **σ** = Stress amplitude (repeated stress level in MPa or Pa)
- **σ_f** = Fatigue strength coefficient (material property, MPa)
- **b** = Fatigue strength exponent (material property, typically -0.05 to -0.2, negative!)
- **2N** = Factor accounting for half-life in cyclic loading (strain-based correction)

### Rearranged for Calculation:

$$N = \left(\frac{\sigma}{\sigma_f}\right)^{1/b}$$

This is what the code uses:
```python
N = 0.5 * (stress / sigma_f) ** (1 / b)
```

### Physical Interpretation:

- **σ_f (fatigue strength)**: Material resistance to cyclic loading
  - Higher value → Material is more durable
  - Steel: ~1000 MPa, Aluminum: ~500 MPa
  
- **b (fatigue exponent)**: Controls curve steepness
  - Typical: -0.05 to -0.2
  - More negative (e.g., -0.2) → Steeper curve → Stress has larger effect
  - Less negative (e.g., -0.05) → Gentler curve → Stress has smaller effect
  - This relates to how material accumulates damage

## Endurance Limit (Fatigue Limit)

### Definition:

The **endurance limit** is the stress level below which a material can theoretically handle infinite cycles without failing.

```
       Stress (σ)
          │
  σ_ult   │ ─────── Ultimate tensile strength
          │
  σ_e     │ ─ ─ ─ ─ Endurance limit (e.g., 200 MPa for steel)
    (200) │        Once below this, no failure
          │
          └──────────────────────────► Cycles (log scale)
```

### Why Does It Exist?

1. **Material self-healing**: At very low stresses, some damage reversal occurs
2. **Stress concentration factors**: Only significant in certain regions
3. **Surface finishing**: Micro-scratches don't propagate below certain stress
4. **Equilibrium state**: Material reaches a stable microstructure

### Not All Materials Have It:

- **Steel**: Clear endurance limit (typically 40-50% of ultimate strength)
- **Aluminum**: NO clear limit (lives finite even at very low stress)
- **Polymers**: Typically no endurance limit (temperature-dependent)

This is why the code checks:
```python
if endurance_limit:
    df["infinite_life"] = df["stress"].apply(
        lambda x: check_infinite_life(x, endurance_limit)
    )
```

## Material Properties Used in This Project

### Steel Example:
```
sigma_f = 1000 MPa (fatigue strength coefficient)
b = -0.1 (fatigue exponent)
endurance_limit = 200 MPa
```

This means:
- At 400 MPa: N = (400/1000)^(1/-0.1) ≈ 10⁴ cycles
- At 300 MPa: N = (300/1000)^(1/-0.1) ≈ 10⁵ cycles  
- At 200 MPa: N = (200/1000)^(1/-0.1) ≈ 10⁶ cycles (also at endurance limit)
- Below 200 MPa: **Infinite life** (safe forever)

### Aluminum Example:
```
sigma_f = 500 MPa
b = -0.08 (less negative → gentler curve)
endurance_limit = None (no limit)
```

No matter how low the stress, aluminum will eventually fail. The curve never flattens.

## How Fatigue Relates to Real Engineering

### Common Applications:

1. **Rotating machinery** (turbines, bearings)
   - Shaft rotations = cycles
   - Daily operation × years = millions of cycles

2. **Vibrating structures** (bridges, buildings)
   - Wind/seismic vibrations = repeated stress cycles
   - Low amplitude but countless cycles

3. **Vehicle components** (axles, suspension springs)
   - Every bump/pothole = a stress cycle
   - 100,000+ miles = billions of cycles

4. **Pressure vessels** (pipes, tanks)
   - Pressure fluctuations = repeated stress
   - Start-stop cycles in industrial plants

### Example: Rotating Shaft

```
Peak stress: 300 MPa
Expected fatigue life (steel): 10⁵ cycles

If shaft rotates at 3600 RPM:
- Cycles per minute: 3600
- Minutes for failure: 100,000 / 3600 ≈ 28 minutes

Critical! Need higher safety factor or lower stress.
```

## The Complete Physics Chain

```
Material Composition
    ↓
Microstructure (grain size, inclusions, defects)
    ↓
Material Properties (σ_f, b, endurance_limit)
    ↓
Applied Cyclic Stress
    ↓
Crack Initiation & Propagation
    ↓
Crack Growth per Cycle
    ↓
Total Cycles to Critical Crack
    ↓
FAILURE (or infinite life if stress < σ_e)
```

## Safety Factors in Practice

Engineers typically use **safety factors** because:
- Basquin's equation is empirical (doesn't capture all physics)
- Material variability exists (batch-to-batch differences)
- Load conditions are uncertain
- Environmental factors (temperature, corrosion) worsen fatigue
- Stress concentrations at holes/fillets are real

**Typical safety factor on life:** 5-10x
- If calculated life = 10⁶ cycles, design for only 10⁵ cycles

**Typical safety factor on stress:** 1.5-2.0x
- If allowed stress = 300 MPa, only apply 150-200 MPa

## Summary

| Concept | Meaning |
|---------|---------|
| **Fatigue** | Progressive failure under repeated stress |
| **S-N Curve** | Inverse relationship: higher stress → fewer cycles |
| **Basquin's Law** | Power-law model: σ = σ_f × (2N)^b |
| **Fatigue Strength (σ_f)** | Material resistance to cyclic loading |
| **Fatigue Exponent (b)** | Controls sensitivity to stress (usually -0.05 to -0.2) |
| **Endurance Limit (σ_e)** | Threshold below which material survives forever (if it exists) |
| **Cycles to Failure (N)** | How many stress cycles before catastrophic break |

This tool implements Basquin's model to predict fatigue life and identify safe operating stress levels for your components.
