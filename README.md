# Smart Monitoring System: From Raw Data to Decision

**CSC4104 — Numerical Methods Final Team Project**

## Overview

This project applies seven numerical methods to a shared hourly weather dataset for Assiut, Egypt. Each team member implemented one numerical method in a separate Python module. The project integrates all seven modules into a single executable pipeline through `main.py`.

The pipeline covers data loading and validation, error analysis, interpolation, least-squares fitting, root finding, numerical differentiation, numerical integration, and ODE simulation. It concludes with an integrated summary of the results, assumptions, and limitations.

## Objective

Build a simple, executable numerical-methods pipeline that transforms raw weather data into validated numerical estimates and meaningful decisions, while documenting the assumptions, error estimates, and limitations of each method.

## Team Members and Responsibilities

| Member | Folder / Files | Responsibility |
|---|---|---|
| **H — Abdelmenem Sabry Abdelaty** | Project root (`main.py`, `test_main.py`) | Project integration, pipeline implementation, and integration testing |
| A — Abdullah | `A_Abdullah/` | Data documentation and error analysis |
| B — Mohamed Khaled | `B_Mohamed_Khaled/` | Linear interpolation |
| C — Youssef Ehab Abdelrazek | `C_Youssef/` | Least-squares line fitting |
| D — Mohamed Ahmed Maher | `D_Mohamed_Ahmed/` | Numerical differentiation |
| E — Madonna Ashraf | `E_Madonna/` | Numerical integration |
| F — Radwa | `F_Radwa/` | Root finding for the temperature threshold |
| G — Renad | `G_Renad/` | Euler and RK4 ODE solvers |

## Dataset

- **Source:** [Open-Meteo Archive API](https://archive-api.open-meteo.com), a free weather API that does not require an API key.
- **Location:** Assiut, Egypt (approximately 27.170473° N, 31.169264° E), elevation 59 m.
- **Time zone:** Africa/Cairo (UTC+2).
- **Period:** November 30, 2026, 00:00 to December 14, 2026, 23:00.
- **Download date:** December 16, 2026.
- **Sampling:** Hourly, with a uniform 1-hour interval.

### Dataset Files

- `raw_data.csv`: Original downloaded file, including its metadata header lines.
- `data.csv`: Shared cleaned dataset containing 360 rows and the following columns:
  - `time`
  - `t_hours`
  - `temperature_c`
  - `wind_speed_kmh`
  - `humidity_pct`

### Units and Data Quality

- `t_hours`: Hours since the first reading (0–359).
- `temperature_c`: Temperature in degrees Celsius (°C).
- `wind_speed_kmh`: Wind speed in kilometers per hour (km/h).
- `humidity_pct`: Relative humidity (%).
- Missing values: 0.
- Duplicate timestamps: 0.

| Variable | Minimum | Maximum | Mean |
|---|---:|---:|---:|
| Temperature (°C) | 7.9 | 23.7 | 15.73 |
| Wind speed (km/h) | 0.3 | 17.2 | 8.02 |
| Relative humidity (%) | 25 | 82 | 50.94 |

**Data limitation:** The values are model-based Open-Meteo reanalysis/forecast data, not direct measurements from a physical weather station.

**Reproducibility limitation:** The cleaning process is documented in `A_Abdullah/data_documentation.md`, but the `prepare_data.py` script mentioned in that documentation is not included in the repository. The values in `data.csv` match the measurements in `raw_data.csv`.

## Repository Structure

```text
Numerical-Methods-Project/
├── data.csv
├── raw_data.csv
├── A_Abdullah/
│   ├── error_analysis.py
│   ├── test_error_analysis.py
│   └── data_documentation.md
├── B_Mohamed_Khaled/
│   ├── interpolation.py
│   ├── test_interpolation.py
│   ├── interpolation_results.csv
│   └── report.md
├── C_Youssef/
│   ├── least_squares.py
│   ├── test_least_squares.py
│   ├── regression_results.csv
│   ├── regression_plot.png
│   └── report.md
├── D_Mohamed_Ahmed/
│   ├── differentiation.py
│   ├── test_differentiation.py
│   ├── differentiation_results.csv
│   ├── differentiation_plot.png
│   └── report.md
├── E_Madonna/
│   ├── integration.py
│   ├── test_integration.py
│   ├── integration_results.csv
│   └── report.md
├── F_Radwa/
│   ├── root_finding.py
│   ├── test_root_finding.py
│   ├── root_results.csv
│   └── report.md
├── G_Renad/
│   ├── ode_solver.py
│   ├── test_ode_solver.py
│   ├── ode_results.csv
│   ├── ode_comparison.png
│   └── report.md
├── main.py
├── test_main.py
├── README.md
└── requirements.txt
```

## Numerical Methods Implemented

### A — Error Analysis

Calculates absolute error, relative error, and percentage error, then evaluates whether measurements satisfy a specified tolerance.

Main function:

`error_report(measured, true, tolerance_pct=5.0)`

### B — Linear Interpolation

Estimates values between two surrounding data points. It also supports extrapolation outside the available range and validates duplicate x-values and mismatched input lengths.

Main function:

`interpolate(x_values, y_values, x)`

### C — Least-Squares Line Fitting

Implements a manual straight-line least-squares fit:

\[
y = ax + b
\]

Returns the slope, intercept, predicted values, residuals, and sum of squared errors (SSE).

Main function:

`fit_line(x, y)`

### D — Numerical Differentiation

Implements:
- Forward difference.
- Backward difference.
- Central difference.
- Central second derivative.

The input data are Python lists, and the step size `h` must correspond to valid sampling points.

### E — Numerical Integration

Implements:
- Composite trapezoidal rule.
- Composite Simpson's 1/3 rule.
- Simpson's rule with a final trapezoidal interval.

Input validation is included to handle invalid data and interval requirements.

### F — Root Finding

Fits a cubic polynomial near the first rising crossing of the 20 °C threshold, then solves:

\[
T(t) - 20 = 0
\]

using:
- Bisection method.
- Newton's method.

### G — ODE Solvers

Implements:
- Euler's method.
- Fourth-order Runge-Kutta (RK4).

Both methods solve the fitted temperature-rate model and are compared against its exact analytical solution.

## Project Integration

The integration module, `main.py`, connects the seven individual implementations into one execution pipeline.

The pipeline:

1. Loads the shared dataset from `data.csv`.
2. Validates the dataset and its sampling properties.
3. Runs the error analysis.
4. Performs interpolation.
5. Fits the least-squares model.
6. Finds the temperature threshold crossing.
7. Calculates numerical derivatives.
8. Computes numerical integrals.
9. Runs Euler and RK4 simulations.
10. Prints an integrated summary of the results and limitations.

Each numerical method remains implemented in its respective member module. The integration layer coordinates their execution and presents the results consistently.

## Python Dependencies

- Python 3 (tested with Python 3.13.2)
- NumPy
- Matplotlib
- Pytest

All dependencies are listed in `requirements.txt`. Other imports use the Python standard library.

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run the Project

Run the following command from the repository root:

```bash
python main.py
```

The program loads `data.csv`, validates it, executes the integrated numerical-methods pipeline, and prints the final summary.

The program does not overwrite the original or cleaned datasets.

## How to Run All Tests

Run:

```bash
python -m pytest -v
```

This executes the individual test files for the seven numerical methods, along with `test_main.py` for the integrated pipeline.

## Important Assumptions

- `data.csv` is the shared dataset used by all modules.
- `t_hours` is the independent variable, measured in hours.
- `temperature_c` is the primary dependent variable.
- Error analysis requires a reference or true value. Since the dataset has no independent ground truth, `main.py` clearly labels the illustrative 5% tolerance check and the leave-one-out interpolation check against an observed Open-Meteo reading.
- Interpolation is linear between adjacent hourly readings. In-range interpolation is preferred; extrapolation is reported as an unreliable estimate.
- The least-squares model describes the overall linear trend over the 15-day period. It does not capture the daily temperature cycle.
- Root finding uses a cubic fit near the first rising threshold crossing, from 18.8 °C at hour 9 to 20.4 °C at hour 10, with a threshold of 20 °C.
- Differentiation uses the existing hourly grid. Therefore, `h` must be an integer number of sampling intervals, and all required points must exist in the input lists.
- The dataset contains 360 points and 359 intervals. Therefore, the hybrid integration method applies Simpson's rule to the first 358 intervals and the trapezoidal rule to the final interval.
- Integrating temperature produces accumulated temperature in °C·h, not electrical energy. The dataset does not contain a power or electrical-load column.
- The ODE model uses the fitted periodic temperature model with parameters `T0=16.7`, `A=-0.01709431`, `B=-3.39222281`, `C=-2.37893439`, and `W=pi/12`.
- The exact ODE solution is exact for the fitted mathematical model, not a physical ground-truth measurement.

## Numerical Limitations

- The Open-Meteo dataset is model-based and covers only 15 days. It cannot establish long-term climate behavior.
- The linear trend has low explanatory power (R² approximately 0.095) because the temperature data contain a strong daily cycle.
- The cubic root-finding model differs from the readings by up to approximately 0.19 °C. This gives an estimated root uncertainty of roughly ±0.1 hour; the numerical stopping tolerance alone does not represent the total error.
- Numerical derivatives depend on the selected step size and are sensitive to noise. Forward and backward differences are generally less accurate than central differences for smooth functions.
- The trapezoidal and hybrid Simpson results differ by approximately 4.83 °C·h (0.086%). Without an analytical integral of the original data, this difference is not an exact error estimate.
- Simpson's rule requires equally spaced points and an even number of intervals. The hybrid method handles the final odd interval using the trapezoidal rule, retaining its associated approximation error.
- ODE errors are measured against the exact solution of the fitted model, not against physical ground truth. Simulation outside the observed 0–359 hour range is unvalidated extrapolation.
- The original data-preparation script is absent, so the documented cleaning process cannot be fully reproduced from this repository alone.

## AI Assistance Disclosure

An AI coding assistant was used to support the final project integration, including creating `main.py` and `test_main.py`, removing code comments, preparing this README and `requirements.txt`, checking the repository structure, and running verification.

The team members' numerical-method implementations, datasets, reports, and existing tests were preserved and used as the basis for the integrated project.
