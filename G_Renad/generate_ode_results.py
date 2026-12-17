
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Allow importing ode_solver.py from this folder
sys.path.insert(0, str(Path(__file__).parent))

from ode_solver import (
    T0,
    temperature_rate,
    exact_temperature,
    solve_euler,
    solve_rk4
)


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data.csv"
OUTPUT_CSV = Path(__file__).parent / "ode_results.csv"
OUTPUT_PNG = Path(__file__).parent / "ode_comparison.png"


# Read the actual shared dataset
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}\n"
        "Place data.csv in the main project folder."
    )

df = pd.read_csv(DATA_PATH)

time_data = df["t_hours"].to_numpy()
temperature_data = df["temperature_c"].to_numpy()

# Use the actual dataset time interval
t_start = float(time_data[0])
t_end = float(time_data[-1])

# Step sizes required by the project
step_sizes = [0.5, 0.1]

results = []

# Run Euler and RK4
for h in step_sizes:

    methods = {
        "Euler": solve_euler,
        "RK4": solve_rk4
    }

    for method_name, solver in methods.items():

        t_values, y_values = solver(
            temperature_rate,
            t_start,
            T0,
            t_end,
            h
        )

        exact_values = np.array([
            exact_temperature(t) for t in t_values
        ])

        # Interpolate observed temperatures at numerical time points
        observed_values = np.interp(
            t_values,
            time_data,
            temperature_data
        )

        for i in range(len(t_values)):
            results.append({
                "method": method_name,
                "step_size": h,
                "t_hours": t_values[i],
                "numerical_temperature": y_values[i],
                "exact_temperature": exact_values[i],
                "numerical_absolute_error": abs(
                    y_values[i] - exact_values[i]
                ),
                "observed_temperature": observed_values[i],
                "model_data_absolute_error": abs(
                    exact_values[i] - observed_values[i]
                )
            })


# Save all numerical results
results_df = pd.DataFrame(results)
results_df.to_csv(OUTPUT_CSV, index=False)

# Print numerical error summary
print("\nNumerical Error Summary")
print("-" * 55)

for method_name in ["Euler", "RK4"]:
    for h in step_sizes:

        subset = results_df[
            (results_df["method"] == method_name) &
            (results_df["step_size"] == h)
        ]

        max_error = subset[
            "numerical_absolute_error"
        ].max()

        mean_error = subset[
            "numerical_absolute_error"
        ].mean()

        print(
            f"{method_name}, h={h}: "
            f"Max Error = {max_error:.10f}, "
            f"Mean Error = {mean_error:.10f}"
        )


# Plot actual data, exact solution, Euler and RK4
plt.figure(figsize=(14, 7))

plt.scatter(
    time_data,
    temperature_data,
    s=12,
    alpha=0.5,
    label="Actual Temperature Data"
)

# Plot exact solution
t_plot = np.linspace(t_start, t_end, 2000)

exact_plot = [
    exact_temperature(t) for t in t_plot
]

plt.plot(
    t_plot,
    exact_plot,
    linewidth=2,
    label="Exact Solution"
)

# Plot numerical solutions
for method_name in ["Euler", "RK4"]:
    for h in step_sizes:

        subset = results_df[
            (results_df["method"] == method_name) &
            (results_df["step_size"] == h)
        ]

        plt.plot(
            subset["t_hours"],
            subset["numerical_temperature"],
            linestyle="--",
            linewidth=1,
            label=f"{method_name}, h={h}"
        )

plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.title("Euler and RK4 Comparison with Exact Solution and Actual Data")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(OUTPUT_PNG, dpi=300)
plt.show()

print("\nFiles generated successfully:")
print(OUTPUT_CSV)
print(OUTPUT_PNG)
