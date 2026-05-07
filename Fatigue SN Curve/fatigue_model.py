import numpy as np

def fatigue_life(stress_amplitude, sigma_f, b):
    """
    Estimate cycles to failure using Basquin's formula
    """
    stress_amplitude = np.array(stress_amplitude)

    # make sure we don't divide by tiny numbers
    stress_amplitude = np.maximum(stress_amplitude, 1e-6)

    N = 0.5 * (stress_amplitude / sigma_f) ** (1 / b)
    return N


def check_infinite_life(stress, endurance_limit=200):
    """
    Check if stress is below the material's endurance limit
    """
    return stress < endurance_limit