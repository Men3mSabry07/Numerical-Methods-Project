import csv
import math
from pathlib import Path

import numpy as np

from A_Abdullah.error_analysis import error_report
from B_Mohamed_Khaled.interpolation import interpolate
from C_Youssef.least_squares import fit_line
from D_Mohamed_Ahmed.differentiation import (
    backward_difference,
    central_difference,
    forward_difference,
    second_derivative,
)
from E_Madonna.integration import (
    simpson_with_final_trapezoid,
    trapz,
)
from F_Radwa.root_finding import bisection, make_problem, newton
from G_Renad.ode_solver import (
    T0,
    exact_temperature,
    solve_euler,
    solve_rk4,
    temperature_rate,
)


def load_dataset(path):
    """Load the shared dataset once and return its columns as Python lists."""
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    required = [
        "time",
        "t_hours",
        "temperature_c",
        "wind_speed_kmh",
        "humidity_pct",
    ]
    missing_columns = [name for name in required if name not in fieldnames]
    if missing_columns:
        raise ValueError(f"Missing dataset columns: {missing_columns}")

    times = []
    hours = []
    temps = []
    winds = []
    humidity = []
    missing_values = 0

    for row in rows:
        if any(row.get(name) is None or str(row.get(name)).strip() == "" for name in required):
            missing_values += 1
            continue
        times.append(row["time"])
        hours.append(float(row["t_hours"]))
        temps.append(float(row["temperature_c"]))
        winds.append(float(row["wind_speed_kmh"]))
        humidity.append(float(row["humidity_pct"]))

    return {
        "fieldnames": fieldnames,
        "total_rows": len(rows),
        "missing_values": missing_values,
        "times": times,
        "hours": hours,
        "temps": temps,
        "winds": winds,
        "humidity": humidity,
    }


def main():
    data_path = Path(__file__).resolve().parent / "data.csv"
    data = load_dataset(data_path)

    times = data["times"]
    hours = data["hours"]
    temps = data["temps"]
    winds = data["winds"]
    humidity = data["humidity"]

    print("=" * 72)
    print("SMART MONITORING SYSTEM: FROM RAW DATA TO DECISION")
    print("=" * 72)

    print("\n[1] DATASET LOADING AND VALIDATION")
    print(f"File: {data_path}")
    print(f"Columns: {', '.join(data['fieldnames'])}")
    print(f"Total data rows: {data['total_rows']}")
    print(f"Valid numeric readings: {len(hours)}")
    print(f"Missing or blank readings: {data['missing_values']}")
    print(f"Time range: {times[0]} to {times[-1]}")
    print(f"t_hours range: {hours[0]} to {hours[-1]} hours")

    if len(hours) < 2:
        raise ValueError("At least two readings are required")

    diffs = [hours[i + 1] - hours[i] for i in range(len(hours) - 1)]
    step = diffs[0]
    uniform_spacing = all(math.isclose(d, step, rel_tol=0.0, abs_tol=1e-9) for d in diffs)
    duplicate_times = len(times) - len(set(times))
    duplicate_hours = len(hours) - len(set(hours))
    finite_values = all(
        math.isfinite(v)
        for values in (hours, temps, winds, humidity)
        for v in values
    )
    range_violations = sum(
        1
        for t, w, h in zip(temps, winds, humidity)
        if not (-10.0 <= t <= 60.0 and 0.0 <= w <= 150.0 and 0.0 <= h <= 100.0)
    )

    print(f"Uniform sampling step: {step:g} hour(s) -> {uniform_spacing}")
    print(f"Duplicate timestamps: {duplicate_times}")
    print(f"Duplicate time values: {duplicate_hours}")
    print(f"All numeric values finite: {finite_values}")
    print(f"Physical range violations: {range_violations}")
    print(f"Temperature: min={min(temps):.2f} C, max={max(temps):.2f} C, mean={sum(temps) / len(temps):.2f} C")
    print(f"Wind speed: min={min(winds):.2f} km/h, max={max(winds):.2f} km/h, mean={sum(winds) / len(winds):.2f} km/h")
    print(f"Humidity: min={min(humidity):.1f} %, max={max(humidity):.1f} %, mean={sum(humidity) / len(humidity):.2f} %")

    if not finite_values or duplicate_times > 0 or not uniform_spacing:
        raise ValueError("Dataset validation failed")

    print("\n[2] ERROR ANALYSIS")
    demo = error_report(measured=[20.8, 9.4], true=[20.0, 10.0], tolerance_pct=5.0)
    demo_overall = bool(np.all(demo["accepted"]))
    print("Illustrative calibration check (not dataset readings):")
    for measured, truth, pct, accepted in zip(
        [20.8, 9.4], [20.0, 10.0], demo["pct_error"], demo["accepted"]
    ):
        print(
            f"  measured={measured:g}, reference={truth:g}: "
            f"pct_error={pct:.2f}%, accepted={bool(accepted)}"
        )
    print(f"Overall acceptance of the illustrative list: {demo_overall}")

    validation_index = 100
    train_x = hours[:validation_index] + hours[validation_index + 1:]
    train_y = temps[:validation_index] + temps[validation_index + 1:]
    loo_estimate = interpolate(train_x, train_y, hours[validation_index])
    loo_check = error_report(
        measured=loo_estimate,
        true=temps[validation_index],
        tolerance_pct=5.0,
    )
    print(
        f"Leave-one-out interpolation check at t={hours[validation_index]:g} h: "
        f"estimate={loo_estimate:.4f} C, observed={temps[validation_index]:.4f} C, "
        f"pct_error={loo_check['pct_error']:.2f}%, accepted={loo_check['accepted']}"
    )
    print(
        "Note: the dataset has no independent true measurement; the observed "
        "Open-Meteo value is used as the reference for this check."
    )

    print("\n[3] INTERPOLATION")
    print(
        "Missing readings found in the dataset: "
        f"{data['missing_values']} (no gap filling is required for data.csv)"
    )
    inside_x = 9.5
    outside_x = hours[-1] + 1.0
    inside_estimate = interpolate(hours, temps, inside_x)
    outside_estimate = interpolate(hours, temps, outside_x)
    print(
        f"Linear interpolation inside range at t={inside_x:g} h: "
        f"{inside_estimate:.4f} C"
    )
    print(
        f"Linear extrapolation outside range [{hours[0]:g}, {hours[-1]:g}] "
        f"at t={outside_x:g} h: {outside_estimate:.4f} C"
    )
    print(
        "Inside-range interpolation uses bracketing readings and is preferred; "
        "outside-range extrapolation assumes the last trend continues and is unreliable."
    )

    print("\n[4] LEAST-SQUARES TREND ANALYSIS")
    fit = fit_line(hours, temps)
    slope = fit["a"]
    intercept = fit["b"]
    sse = fit["sse"]
    mean_temp = sum(temps) / len(temps)
    sst = sum((value - mean_temp) ** 2 for value in temps)
    r2 = 1.0 - sse / sst if sst > 0 else float("nan")
    rmse = math.sqrt(sse / len(temps))
    print(f"Model: temperature = a * t_hours + b")
    print(f"Slope a = {slope:.6f} C/hour ({slope * 24.0:.4f} C/day)")
    print(f"Intercept b = {intercept:.4f} C")
    print(f"SSE = {sse:.4f} C^2")
    print(f"RMSE = {rmse:.4f} C")
    print(f"R^2 = {r2:.4f}")
    print(
        "Limitation: a straight line cannot capture the strong daily "
        "temperature cycle, so the fit describes only the overall linear trend."
    )

    print("\n[5] THRESHOLD CROSSING BY ROOT FINDING")
    problem = make_problem(hours, temps, level=20.0)
    a = problem["a"]
    b = problem["b"]
    bisection_result = bisection(problem["f"], a, b, tol=1e-6)
    newton_result = newton(problem["f"], problem["df"], a, tol=1e-6)
    fit_gap = max(
        abs(problem["f"](t) + problem["level"] - y)
        for t, y in zip(problem["x_win"], problem["y_win"])
    )
    print(f"Threshold level: {problem['level']:.1f} C")
    print(f"Bracket from readings: [{a:g}, {b:g}] hours")
    print(
        f"Bisection: root={bisection_result['root']:.8f} h, "
        f"iterations={bisection_result['iterations']}, "
        f"residual={bisection_result['residual']:.3e}, "
        f"converged={bisection_result['converged']}"
    )
    print(
        f"Newton: root={newton_result['root']:.8f} h, "
        f"iterations={newton_result['iterations']}, "
        f"residual={newton_result['residual']:.3e}, "
        f"converged={newton_result['converged']}"
    )
    print(
        f"Difference between root estimates: "
        f"{abs(bisection_result['root'] - newton_result['root']):.3e} h"
    )
    print(
        f"Cubic fit maximum residual in the window: {fit_gap:.3f} C. "
        "Model error dominates the stopping tolerance."
    )

    print("\n[6] NUMERICAL DIFFERENTIATION")
    selected_x = 180.0
    print(
        "Selected point: t=180 h; derivatives in C/hour and C/hour^2 "
        "(h is an integer number of hourly samples)"
    )
    differentiation_results = {}
    for h in (1, 2, 3):
        valid = (
            isinstance(h, int)
            and h > 0
            and selected_x in hours
            and (selected_x - h) in hours
            and (selected_x + h) in hours
        )
        if not valid:
            print(f"  h={h}: skipped because required points are unavailable")
            continue
        fwd = forward_difference(hours, temps, selected_x, h)
        bwd = backward_difference(hours, temps, selected_x, h)
        cen = central_difference(hours, temps, selected_x, h)
        sec = second_derivative(hours, temps, selected_x, h)
        differentiation_results[h] = (fwd, bwd, cen, sec)
        print(
            f"  h={h:g} h: forward={fwd:.4f}, backward={bwd:.4f}, "
            f"central={cen:.4f} C/hour, second={sec:.4f} C/hour^2"
        )
    print(
        "Limitation: the grid spacing is fixed at 1 hour, so h must be an "
        "integer multiple of that step; results depend on h and on data noise."
    )

    print("\n[7] NUMERICAL INTEGRATION")
    trapz_result = trapz(hours, temps)
    hybrid_result = simpson_with_final_trapezoid(hours, temps)
    integration_difference = abs(trapz_result - hybrid_result)
    relative_difference = (
        integration_difference / abs(hybrid_result) * 100.0
        if hybrid_result != 0
        else float("nan")
    )
    x_h1 = hours[:353]
    y_h1 = temps[:353]
    x_h2 = hours[:353:2]
    y_h2 = temps[:353:2]
    trapz_h1 = trapz(x_h1, y_h1)
    trapz_h2 = trapz(x_h2, y_h2)
    trapz_error_estimate = abs(trapz_h1 - trapz_h2) / 3.0
    print(
        f"Number of points: {len(hours)}, intervals: {len(hours) - 1} "
        "(odd, so ordinary composite Simpson is not directly applicable)"
    )
    print(f"Composite Trapezoidal: {trapz_result:.4f} C*h")
    print(f"Simpson + final Trapezoid: {hybrid_result:.4f} C*h")
    print(
        f"Absolute difference: {integration_difference:.4f} C*h "
        f"({relative_difference:.4f}%)"
    )
    print(
        "Trapezoidal error estimate on [0, 352] from h=1 and h=2: "
        f"{trapz_error_estimate:.4f} C*h"
    )
    print(
        "Assumption and limitation: this is accumulated temperature "
        "(thermal exposure), not electrical energy because the dataset "
        "contains no power or load readings."
    )

    print("\n[8] ODE SIMULATION WITH EULER AND RK4")
    t_start = hours[0]
    t_end = hours[-1]
    ode_summary = {}
    for h in (0.5, 0.1):
        for method_name, solver in (("Euler", solve_euler), ("RK4", solve_rk4)):
            t_values, y_values = solver(temperature_rate, t_start, T0, t_end, h)
            exact_values = [exact_temperature(t) for t in t_values]
            errors = [
                abs(y - exact) for y, exact in zip(y_values, exact_values)
            ]
            max_error = max(errors)
            mean_error = sum(errors) / len(errors)
            ode_summary[(method_name, h)] = max_error
            print(
                f"  {method_name}, h={h:g}: final_T={y_values[-1]:.6f} C, "
                f"max_abs_error={max_error:.10f} C, "
                f"mean_abs_error={mean_error:.10f} C"
            )
    model_errors = [
        abs(exact_temperature(t) - observed)
        for t, observed in zip(hours, temps)
    ]
    print(
        f"Fitted model vs observed dataset: max_abs_difference="
        f"{max(model_errors):.4f} C, mean_abs_difference="
        f"{sum(model_errors) / len(model_errors):.4f} C"
    )
    print(
        "Assumption and limitation: the ODE is the derivative of the fitted "
        "periodic model, with initial condition T0=16.7 C at t=0; errors are "
        "against that model's exact solution, not against physical truth. "
        "The run covers the monitored horizon 0-359 h; extrapolation beyond "
        "this horizon is not validated."
    )

    print("\n[9] FINAL SUMMARY")
    print(
        f"Data: {len(hours)} hourly readings, 0 missing, uniform step {step:g} h; "
        "raw_data.csv and data.csv are the shared references."
    )
    print(
        f"Error analysis: illustrative 4% reading accepted, 6% reading rejected; "
        f"leave-one-out interpolation error at t={hours[validation_index]:g} h "
        f"is {loo_check['pct_error']:.2f}%."
    )
    print(
        f"Interpolation: {inside_x:g} h estimate={inside_estimate:.4f} C; "
        f"extrapolation at {outside_x:g} h={outside_estimate:.4f} C is flagged unreliable."
    )
    print(
        f"Trend: slope={slope:.6f} C/h, intercept={intercept:.4f} C, "
        f"SSE={sse:.4f} C^2, R^2={r2:.4f} (weak linear fit due to daily cycle)."
    )
    print(
        f"Threshold 20 C: root={bisection_result['root']:.6f} h "
        f"(bisection {bisection_result['iterations']} iterations, "
        f"Newton {newton_result['iterations']} iterations), "
        "about 09:45 on the first day."
    )
    if differentiation_results:
        h0 = sorted(differentiation_results)[0]
        fwd, bwd, cen, sec = differentiation_results[h0]
        print(
            f"Differentiation at t=180 h (h={h0:g}): central={cen:.4f} C/h, "
            f"second={sec:.4f} C/h^2; forward={fwd:.4f}, backward={bwd:.4f} C/h."
        )
    print(
        f"Integration: trapezoidal={trapz_result:.4f} C*h, "
        f"Simpson+final trapezoid={hybrid_result:.4f} C*h, "
        f"difference={integration_difference:.4f} C*h."
    )
    print(
        f"ODE: Euler max errors: h=0.5 -> {ode_summary[('Euler', 0.5)]:.6f} C, "
        f"h=0.1 -> {ode_summary[('Euler', 0.1)]:.6f} C; "
        f"RK4 max errors: h=0.5 -> {ode_summary[('RK4', 0.5)]:.10f} C, "
        f"h=0.1 -> {ode_summary[('RK4', 0.1)]:.10f} C. "
        "RK4 is more accurate and smaller h reduces Euler error."
    )
    print(
        "Main limitations: no independent ground truth in the dataset; "
        "model-based Open-Meteo values; temperature integration is not energy; "
        "extrapolation and trend predictions outside the observed range are unsafe."
    )
    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
