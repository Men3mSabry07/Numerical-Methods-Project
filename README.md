# Smart Monitoring System: From Raw Data to Decision

CSC4104 — Numerical Methods final team project.

## Overview

This project applies seven numerical methods to a shared hourly weather dataset for Assiut, Egypt. Each team member implemented one method in a separate module, and `main.py` runs the complete pipeline from data loading and validation through error analysis, interpolation, trend fitting, root finding, differentiation, integration, and ODE simulation to a final summary.

## Objective

Build a simple, executable numerical-methods pipeline that turns raw weather data into validated estimates and decisions, while documenting assumptions, error estimates, and limitations.

## Team Members and Responsibilities

| Member | Folder | Responsibility |
|---|---|---|
| A — Abdullah | `A_Abdullah/` | Data documentation and error analysis |
| B — Mohamed Khaled | `B_Mohamed_Khaled/` | Linear interpolation |
| C — Youssef Ehab Abdelrazek | `C_Youssef/` | Least-squares line fitting |
| D — Mohamed Ahmed Maher | `D_Mohamed_Ahmed/` | Numerical differentiation |
| E — Madonna Ashraf | `E_Madonna/` | Numerical integration |
| F — Radwa | `F_Radwa/` | Root finding for the temperature threshold |
| G — Renad | `G_Renad/` | Euler and RK4 ODE solvers |

## Dataset

- Source: Open-Meteo Archive API (https://archive-api.open-meteo.com), free weather API, no API key.
- Location: Assiut, Egypt, approximately 27.170473 N, 31.169264 E, elevation 59 m.
- Time zone: Africa/Cairo (UTC+2).
- Period: 2026-11-30 00:00 to 2026-12-14 23:00 (15 days), downloaded 2026-12-16.
- Sampling: hourly, uniform 1-hour step.
- Files:
  - `raw_data.csv`: original downloaded file, including its metadata header lines.
  - `data.csv`: shared cleaned dataset with 360 rows and columns `time`, `t_hours`, `temperature_c`, `wind_speed_kmh`, `humidity_pct`.
- Units: time in local ISO timestamps, `t_hours` in hours since the first reading (0 to 359), temperature in °C, wind speed in km/h, relative humidity in %.
- Missing values and duplicate timestamps in `data.csv`: 0.
- Observed ranges: temperature 7.9 to 23.7 °C (mean 15.73 °C), wind 0.3 to 17.2 km/h (mean 8.02 km/h), humidity 25 to 82 % (mean 50.94 %).
- Data are model-based Open-Meteo reanalysis/forecast values, not direct physical-station measurements.
- Reproducibility limitation: the cleaning steps are documented in `A_Abdullah/data_documentation.md`, but the `prepare_data.py` script mentioned there is not present in this repository. The values in `data.csv` match the measurements in `raw_data.csv`.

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

- **A — Error analysis:** absolute error, relative error, percentage error, and tolerance-based accept/reject decisions using `error_report(measured, true, tolerance_pct=5.0)`.
- **B — Linear interpolation:** `interpolate(x_values, y_values, x)` uses the two surrounding points inside the range and supports extrapolation outside the range; it rejects duplicate x values and mismatched lengths.
- **C — Least squares:** manual straight-line fit `y = a*x + b` returning slope `a`, intercept `b`, predictions, residuals, and SSE.
- **D — Differentiation:** forward, backward, and central first-difference formulas, plus the central second-derivative formula; inputs are Python lists and `h` must correspond to valid sampling points.
- **E — Integration:** composite trapezoidal rule, composite Simpson's 1/3 rule, and Simpson plus a final trapezoidal interval for an odd number of intervals, with input validation.
- **F — Root finding:** fits a cubic polynomial near the first rising crossing of 20 °C and solves `T(t) - 20 = 0` with bisection and Newton's method.
- **G — ODE solver:** Euler and fourth-order Runge-Kutta solvers for the fitted temperature-rate model, compared against its exact analytical solution.

## Python Dependencies

- Python 3 (tested with Python 3.13.2)
- `numpy`
- `matplotlib`
- `pytest`

These are listed in `requirements.txt`. All other imports are from the Python standard library.

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

On Linux or macOS, activate with `source .venv/bin/activate`.

## How to Run the Project

From the repository root:

```bash
python main.py
```

`main.py` loads `data.csv` once, validates it, and prints the integrated results and final summary. It does not overwrite the datasets.

## How to Run All Tests

From the repository root:

```bash
python -m pytest -v
```

This runs the seven member test files plus `test_main.py`.

## Important Assumptions

- `data.csv` is the shared dataset; `t_hours` is the independent variable in hours and `temperature_c` is the main dependent variable.
- Error analysis requires a reference ("true") value. The dataset has no independent ground truth, so `main.py` clearly labels its illustrative 5 % tolerance check and its leave-one-out interpolation check against an observed Open-Meteo reading.
- Interpolation is linear between adjacent hourly readings. In-range interpolation is preferred; out-of-range extrapolation is reported only as an unreliable estimate.
- The least-squares fit describes only the overall linear trend over the 15-day window; the daily cycle is not modeled by a straight line.
- The threshold crossing uses a cubic fit in a short window around the first rising crossing from 18.8 °C at hour 9 to 20.4 °C at hour 10, with threshold 20 °C.
- Differentiation uses the existing hourly grid, so the step `h` must be an integer number of sampling intervals, and all required points must exist in the lists.
- The dataset has 360 points and 359 intervals (odd), so composite Simpson's rule is applied to the first 358 intervals plus one trapezoidal interval for the last interval.
- Integration of temperature gives accumulated temperature in °C·h, not electrical energy; the dataset contains no power or load column.
- The ODE is the derivative of the fitted periodic temperature model with parameters `T0=16.7`, `A=-0.01709431`, `B=-3.39222281`, `C=-2.37893439`, and `W=pi/12`. Its exact solution is the exact solution of the fitted model, not a physical ground truth.

## Numerical Limitations

- The Open-Meteo series is model-based and the dataset covers only 15 days; conclusions do not establish long-term climate behavior.
- The linear trend has a low explanatory power (R² approximately 0.095) because of the strong day/night cycle.
- The cubic root-finding model differs from the readings by up to about 0.19 °C, giving a root uncertainty of roughly ±0.1 hour; stopping tolerance alone does not represent total error.
- Numerical derivatives depend on the chosen step size and are sensitive to noise; forward and backward differences are less accurate than central differences for smooth functions.
- The trapezoidal and Simpson results differ slightly (about 4.83 °C·h, or 0.086 %); without an analytical integral of the data, this difference is not an exact error.
- Simpson's rule requires equally spaced points and an even number of intervals; the hybrid method handles the odd final interval but retains the trapezoidal rule's error there.
- ODE error is measured against the fitted model's exact solution. The model differs from the observed dataset, and simulation outside the 0–359 hour monitored horizon is unvalidated extrapolation.
- The original data-preparation script is absent, so the documented cleaning cannot be re-executed from this repository.

## AI Assistance Disclosure

An AI coding assistant was used to finish the final integration: creating `main.py` and `test_main.py`, removing code comments, writing this README and `requirements.txt`, checking the repository structure, and running verification. The team members' numerical implementations, datasets, reports, and existing tests were preserved and used as the basis of the integrated project.
