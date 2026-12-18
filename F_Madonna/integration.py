
import csv
import math
import numbers
from pathlib import Path


# ==========================================
# 1. Input Validation
# ==========================================

def _validate_data(x, y):
    x, y = list(x), list(y)

    if len(x) != len(y) or len(x) < 2:
        raise ValueError("x and y must have the same length and at least 2 points")

    for v in x + y:
        if isinstance(v, bool) or not isinstance(v, numbers.Real) or not math.isfinite(v):
            raise ValueError("All values must be finite numbers")

    if any(x[i + 1] <= x[i] for i in range(len(x) - 1)):
        raise ValueError("x values must be strictly increasing")

    return x, y

# ==========================================
# 2. Composite Trapezoidal Rule
# ==========================================

def trapz(x, y):
    x, y = _validate_data(x, y)

    total = 0.0

    for i in range(len(x) - 1):
        h = x[i + 1] - x[i]
        area = h * (y[i] + y[i + 1]) / 2
        total += area
    return total

# ==========================================
# 3. Simpson's 1/3 Rule
# ==========================================

def simpson(x, y):

    x, y = _validate_data(x, y)

    n = len(x) - 1

    if n < 2:
        raise ValueError("Simpson's 1/3 Rule requires at least 3 data points")

    if n % 2 != 0:
        raise ValueError("Simpson needs even n")

    h = x[1] - x[0]

    # Check equal spacing
    for i in range(1, n):

        current_h = x[i + 1] - x[i]

        if not math.isclose(
            current_h, h, rel_tol=1e-9, abs_tol=1e-12):
            raise ValueError("x values must be equally spaced")

    # Apply Simpson's 1/3 Rule
    total = y[0] + y[-1]

    for i in range(1, n):

        if i % 2 == 1:
            total += 4 * y[i]
        else:
            total += 2 * y[i]

    return (h / 3) * total

# ==========================================
# 4. Simpson + Final Trapezoid
# ==========================================
def simpson_with_final_trapezoid(x, y):

    x, y = _validate_data(x, y)

    n = len(x) - 1

    if n < 2:
        raise ValueError("At least 2 intervals are required")

    # If intervals are even, use Simpson directly
    if n % 2 == 0:
        return simpson(x, y)

    # Simpson on the first even number of intervals
    result = simpson(x[:-1], y[:-1])

    # Trapezoidal on the final interval
    result += trapz(x[-2:], y[-2:])

    return result

# ==========================================
# 5. Read Dataset
# ==========================================

def load_data():

    data_path = Path(__file__).resolve().parent / "data.csv"

    x = []
    y = []

    with open(data_path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            x.append(float(row["t_hours"]))
            y.append(float(row["temperature_c"]))

    return x, y

# ==========================================
# 6. Main Integration Calculations
# ==========================================

def main():

    x, y = load_data()

    trapezoidal_result = trapz(x, y)

    hybrid_result = simpson_with_final_trapezoid(x, y)

    difference = abs(trapezoidal_result - hybrid_result)

    # Error estimation on the common interval [0, 352]

    x_h1 = x[:353]
    y_h1 = y[:353]

    x_h2 = x[:353:2]
    y_h2 = y[:353:2]

    trapezoidal_h1 = trapz(x_h1, y_h1)
    trapezoidal_h2 = trapz(x_h2, y_h2)

    error_estimate = abs(trapezoidal_h1 - trapezoidal_h2) / 3

    # Display results

    print("===== Numerical Integration Results =====")

    print("Trapezoidal Rule:", trapezoidal_result, "°C.h")

    print("Simpson + Final Trapezoid:", hybrid_result, "°C.h")

    print("Absolute Difference:", difference, "°C.h")

    print("Trapezoidal Error Estimate (h=1, h=2):",
          error_estimate, "°C.h")

    # Save results

    output_path = Path(__file__).resolve().parent / "integration_results.csv"

    with open(output_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Method",
            "Interval_Start",
            "Interval_End",
            "Number_of_Readings",
            "Number_of_Intervals",
            "Accumulated_Temperature_C_h"
        ])

        writer.writerow([
            "Trapezoidal",
            x[0], x[-1], len(x), len(x) - 1,
            trapezoidal_result
        ])

        writer.writerow([
            "Simpson + Final Trapezoid",
            x[0], x[-1], len(x), len(x) - 1,
            hybrid_result
        ])

        writer.writerow([
            "Absolute Difference",
            x[0], x[-1], len(x), len(x) - 1,
            difference
        ])

        writer.writerow([
            "Trapezoidal Error Estimate (h=1, h=2)",
            x_h1[0], x_h1[-1], len(x_h1), len(x_h1) - 1,
            error_estimate
        ])

    print("\nResults saved to integration_results.csv")


if __name__ == "__main__":
    main()
