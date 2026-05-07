from fatigue_model import fatigue_life, check_infinite_life
from materials import materials
from io_utils import read_stress_data, save_results
from plot_utils import plot_sn_curve
import os

# Set up the analysis
material_name = "steel"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(BASE_DIR, "data", "stress_data.csv")
#input_file = "data/stress_data.csv"
output_file = os.path.join(BASE_DIR, "results", "fatigue_results.csv")

# Get material properties
mat = materials[material_name]
sigma_f = mat["sigma_f"]
b = mat["b"]
endurance_limit = mat["endurance_limit"]

# Load the test data
df = read_stress_data(input_file)

# Run the fatigue calculations
df["life_cycles"] = fatigue_life(df["stress"], sigma_f, b)

# Flag any stresses that won't cause failure
if endurance_limit:
    df["infinite_life"] = df["stress"].apply(
        lambda x: check_infinite_life(x, endurance_limit)
    )

# Write the results to file
save_results(df, output_file)

print("Fatigue analysis complete!")
print(df)

# Generate and display the S-N curve
plot_sn_curve(sigma_f, b, save_path=os.path.join(BASE_DIR, "data", "sn_curve.png"))