"""Least squares line fit: y = a*x + b  (member C - Youssef)."""
import csv
from pathlib import Path

import numpy as np


def fit_line(x, y):
    """Return slope a, intercept b, predicted values, residuals and SSE."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    # Check the inputs
    if x.ndim != 1 or x.shape != y.shape:
        raise ValueError("x and y must be lists of the same length")
    if len(x) < 2:
        raise ValueError("at least two points are required")
    if not (np.all(np.isfinite(x)) and np.all(np.isfinite(y))):
        raise ValueError("x and y must not contain NaN or infinity")
    if np.all(x == x[0]):
        raise ValueError("all x values are equal: the slope is undefined")

    # Least squares formulas
    dx = x - x.mean()
    dy = y - y.mean()
    a = np.sum(dx * dy) / np.sum(dx ** 2)
    b = y.mean() - a * x.mean()

    predicted = a * x + b
    residuals = y - predicted
    sse = np.sum(residuals ** 2)

    return {"a": float(a), "b": float(b), "predicted": predicted,
            "residuals": residuals, "sse": float(sse)}


def main():
    import matplotlib.pyplot as plt

    here = Path(__file__).resolve().parent

    # Read the shared dataset
    with open(here.parent / "data.csv", newline="") as file:
        rows = list(csv.DictReader(file))
    t = np.array([float(row["t_hours"]) for row in rows])
    temp = np.array([float(row["temperature_c"]) for row in rows])

    # Fit the line
    fit = fit_line(t, temp)
    a, b, sse = fit["a"], fit["b"], fit["sse"]
    rmse = np.sqrt(sse / len(t))
    r2 = 1 - sse / np.sum((temp - temp.mean()) ** 2)

    print(f"Slope a     = {a:.5f} C/hour = {a * 24:.3f} C/day")
    print(f"Intercept b = {b:.3f} C")
    print(f"SSE         = {sse:.2f} C^2")
    print(f"RMSE        = {rmse:.2f} C")
    print(f"R^2         = {r2:.3f}")

    # Check: fit the 15 daily averages, which removes the day/night cycle
    daily = temp.reshape(-1, 24).mean(axis=1)
    daily_fit = fit_line(np.arange(len(daily)), daily)
    daily_r2 = 1 - daily_fit["sse"] / np.sum((daily - daily.mean()) ** 2)
    print(f"Daily averages: slope = {daily_fit['a']:.3f} C/day, R^2 = {daily_r2:.3f}")

    # Save the results
    with open(here / "regression_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["t_hours", "temperature_c", "predicted_c", "residual_c"])
        for ti, yi, pi, ri in zip(t, temp, fit["predicted"], fit["residuals"]):
            writer.writerow([ti, yi, f"{pi:.4f}", f"{ri:.4f}"])

    # Plot the data and the trend line
    plt.figure(figsize=(10, 5))
    plt.scatter(t, temp, s=14, color="#257de0", label="Hourly readings")
    plt.plot(t, fit["predicted"], color="#f47230", linewidth=2.5,
             label=f"Trend line: y = {a:.4f}x + {b:.2f}")
    plt.title("Assiut air temperature, 30 Nov to 14 Dec 2026")
    plt.xlabel("Time since first reading (hours)")
    plt.ylabel("Temperature (°C)")
    plt.ylim(5, 27)
    plt.grid(alpha=0.25)
    plt.legend(loc="upper right", ncol=2)
    plt.tight_layout()
    plt.savefig(here / "regression_plot.png", dpi=150)


if __name__ == "__main__":
    main()
