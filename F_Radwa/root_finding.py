"""Root finding for the team project (member F).

Finds when the temperature in data.csv first reaches the limit (20 C)
using bisection and Newton, then compares the two methods.
Time is in hours and temperature is in degrees C.
"""
import csv
import os

import numpy as np

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(FOLDER, "..", "data.csv")
LEVEL = 20.0
TOL = 1e-6


def make_result(root, iterations, f, history, converged):
    """Pack the answer of a method in one dictionary."""
    return {
        "root": root,
        "iterations": iterations,
        "residual": abs(f(root)),
        "converged": converged,
        "history": history,
    }


def bisection(f, a, b, tol=TOL, max_iter=100):
    """Bisection method on [a, b]. Rejects an interval without a sign change."""
    if a >= b:
        raise ValueError("a must be smaller than b")
    if tol <= 0 or max_iter < 1:
        raise ValueError("tol must be positive and max_iter at least 1")

    fa = f(a)
    fb = f(b)
    if fa == 0:
        return make_result(a, 0, f, [], True)
    if fb == 0:
        return make_result(b, 0, f, [], True)
    if fa * fb > 0:
        raise ValueError("no sign change on the interval")

    history = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        history.append(c)
        if fc == 0 or abs(fc) <= tol or (b - a) / 2 <= tol:
            return make_result(c, k, f, history, True)
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return make_result(c, max_iter, f, history, False)


def newton(f, df, x0, tol=TOL, max_iter=50):
    """Newton method. Rejects a derivative that is too close to zero."""
    if tol <= 0 or max_iter < 1:
        raise ValueError("tol must be positive and max_iter at least 1")

    x = x0
    if abs(f(x)) <= tol:
        return make_result(x, 0, f, [], True)

    history = []
    for k in range(1, max_iter + 1):
        slope = df(x)
        if abs(slope) < 1e-12:
            raise ValueError("derivative is too close to zero")
        step = f(x) / slope
        x = x - step
        history.append(x)
        if abs(f(x)) <= tol or abs(step) <= tol:
            return make_result(x, k, f, history, True)
    return make_result(x, max_iter, f, history, False)


def poly_value(coefs, x):
    """Value of a polynomial (highest power first) using Horner's rule."""
    value = 0.0
    for c in coefs:
        value = value * x + c
    return value


def load_data(path=DATA_FILE):
    """Read the hours and the temperatures from data.csv."""
    hours = []
    temps = []
    with open(path) as file:
        for row in csv.DictReader(file):
            hours.append(float(row["t_hours"]))
            temps.append(float(row["temperature_c"]))
    return hours, temps


def find_crossing(hours, temps, level=LEVEL):
    """First two readings where the temperature rises to the level."""
    for i in range(len(hours) - 1):
        if temps[i] < level <= temps[i + 1]:
            return hours[i], hours[i + 1]
    raise ValueError("the temperature never rises to the level")


def make_problem(hours, temps, level=LEVEL, pad=2, degree=3):
    """Fit a cubic around the crossing and build f(t) = T(t) - level."""
    a, b = find_crossing(hours, temps, level)
    x_win = []
    y_win = []
    for t, y in zip(hours, temps):
        if a - pad <= t <= b + pad:
            x_win.append(t)
            y_win.append(y)
    if len(x_win) <= degree:
        raise ValueError("not enough readings to fit")

    coefs = [float(c) for c in np.polyfit(x_win, y_win, degree)]
    n = len(coefs) - 1
    dcoefs = [coefs[i] * (n - i) for i in range(n)]

    def f(t):
        return poly_value(coefs, t) - level

    def df(t):
        return poly_value(dcoefs, t)

    return {"a": a, "b": b, "f": f, "df": df,
            "x_win": x_win, "y_win": y_win, "coefs": coefs, "level": level}


def make_row(case, method, tol, start, result, exact):
    """One row of root_results.csv."""
    return [case, method, tol, start,
            f"{result['root']:.10g}", result["iterations"],
            f"{result['residual']:.3g}", f"{abs(result['root'] - exact):.3g}",
            result["converged"]]


def run_all(csv_path):
    """Solve both problems with both methods and save the results."""
    hours, temps = load_data()
    p = make_problem(hours, temps)
    a, b, f, df = p["a"], p["b"], p["f"], p["df"]
    exact = bisection(f, a, b, tol=1e-12, max_iter=200)["root"]

    rows = []
    for tol in (1e-3, 1e-6, 1e-9):
        rows.append(make_row("temperature reaches 20 C (hours)", "bisection", tol,
                             f"[{a:g}, {b:g}]", bisection(f, a, b, tol), exact))
        rows.append(make_row("temperature reaches 20 C (hours)", "newton", tol,
                             f"x0={a:g}", newton(f, df, a, tol), exact))

    def g(x):
        return x * x - 2

    def dg(x):
        return 2 * x

    sqrt2 = 2 ** 0.5
    rows.append(make_row("check: x^2 - 2 = 0", "bisection", TOL, "[1, 2]",
                         bisection(g, 1, 2), sqrt2))
    rows.append(make_row("check: x^2 - 2 = 0", "newton", TOL, "x0=1.5",
                         newton(g, dg, 1.5), sqrt2))

    with open(csv_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["case", "method", "tol", "start", "root",
                         "iterations", "residual", "error", "converged"])
        writer.writerows(rows)
    return p, exact, rows


def save_plot(p, exact, path):
    """Plot the data with the fit and the convergence of both methods."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    xs = np.linspace(p["x_win"][0], p["x_win"][-1], 200)
    fit = [p["f"](x) + p["level"] for x in xs]

    bis = bisection(p["f"], p["a"], p["b"], tol=1e-12, max_iter=200)
    new = newton(p["f"], p["df"], p["a"], tol=1e-12)

    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.2))
    left.plot(p["x_win"], p["y_win"], "o", label="readings")
    left.plot(xs, fit, label="cubic fit")
    left.axhline(p["level"], color="red", linestyle="--", label="limit 20 C")
    left.axvline(exact, color="green", linestyle=":", label=f"root = {exact:.4f} h")
    left.set_xlabel("time (hours)")
    left.set_ylabel("temperature (C)")
    left.set_title("When the limit is reached")
    left.legend()

    bis_err = [max(abs(x - exact), 1e-17) for x in bis["history"]]
    new_err = [max(abs(x - exact), 1e-17) for x in new["history"]]
    right.semilogy(range(1, len(bis_err) + 1), bis_err, "o-", label="bisection")
    right.semilogy(range(1, len(new_err) + 1), new_err, "s-", label="Newton")
    right.set_xlabel("iteration")
    right.set_ylabel("error (hours)")
    right.set_title("Convergence")
    right.legend()

    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    p, exact, rows = run_all(os.path.join(FOLDER, "root_results.csv"))
    save_plot(p, exact, os.path.join(FOLDER, "root_plot.png"))
    gap = max(abs(poly_value(p["coefs"], x) - y)
              for x, y in zip(p["x_win"], p["y_win"]))
    print(f"bracket [{p['a']:g}, {p['b']:g}], biggest gap of the fit {gap:.3f} C")
    print(f"root = {exact:.8f} hours")
    for row in rows:
        print(row)
