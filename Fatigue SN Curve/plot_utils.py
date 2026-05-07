import numpy as np
import matplotlib.pyplot as plt

def plot_sn_curve(sigma_f, b, save_path=None):
    # Generate the S-N curve across a typical cycle range
    N = np.logspace(3, 7, 1000)
    sigma = sigma_f * (2 * N)**b

    # Create and format the plot
    plt.figure()
    plt.loglog(N, sigma)
    plt.xlabel("Number of Cycles (N)")
    plt.ylabel("Stress Amplitude (MPa)")
    plt.title("S-N Curve")
    plt.grid(True)

    # Save if requested
    if save_path:
        plt.savefig(save_path)

    plt.show()