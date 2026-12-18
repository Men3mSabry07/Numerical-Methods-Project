"""Integration tests for the CSC4104 numerical methods project."""
import csv
import math
from pathlib import Path

import numpy as np
import pytest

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
    simpson,
    simpson_with_final_trapezoid,
    trapz,
)
from F_Radwa.root_finding import bisection, newton
from G_Renad.ode_solver import (
    T0,
    exact_temperature,
    solve_euler,
    solve_rk4,
    temperature_rate,
)


def load_shared_data():
    data_path = Path(__file__).resolve().parent / "data.csv"
    hours = []
    temps = []
    with open(data_path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            hours.append(float(row["t_hours"]))
            temps.append(float(row["temperature_c"]))
    return hours, temps


def test_error_analysis_five_percent_boundary_and_rejection():
    accepted = error_report(measured=21.0, true=20.0, tolerance_pct=5.0)
    assert accepted["pct_error"] == pytest.approx(5.0)
    assert accepted["accepted"] is True

    rejected = error_report(measured=21.2, true=20.0, tolerance_pct=5.0)
    assert rejected["pct_error"] == pytest.approx(6.0)
    assert rejected["accepted"] is False

    array_result = error_report(
        measured=[21.0, 21.2], true=20.0, tolerance_pct=5.0
    )
    assert list(array_result["accepted"]) == [True, False]
    assert bool(np.all(array_result["accepted"])) is False


def test_interpolation_inside_and_outside_range():
    inside = interpolate([0, 2], [10, 20], 1)
    assert inside == pytest.approx(15.0)

    outside = interpolate([0, 2], [10, 20], 3)
    assert outside == pytest.approx(25.0)

    with pytest.raises(ValueError):
        interpolate([0, 2, 2], [10, 20, 30], 1)
    with pytest.raises(ValueError):
        interpolate([0, 2, 3], [10, 20], 1)


def test_interpolation_reliability_explanation():
    """Interpolation is bounded by known points; extrapolation extends the last slope beyond the data range and is less reliable."""
    x_values = [0.0, 1.0, 2.0]
    y_values = [0.0, 1.0, 4.0]
    inside = interpolate(x_values, y_values, 0.5)
    outside = interpolate(x_values, y_values, 3.0)
    assert x_values[0] <= 0.5 <= x_values[-1]
    assert outside == pytest.approx(7.0)
    assert inside == pytest.approx(0.5)


def test_least_squares_linear_fit():
    fit = fit_line([0, 1, 2, 3], [1, 3, 5, 7])
    assert fit["a"] == pytest.approx(2.0)
    assert fit["b"] == pytest.approx(1.0)
    assert fit["sse"] == pytest.approx(0.0)
    assert fit["predicted"] == pytest.approx([1.0, 3.0, 5.0, 7.0])


def test_root_finding_bisection_newton_and_invalid_interval():
    def f(x):
        return x * x - 2.0

    def df(x):
        return 2.0 * x

    bis = bisection(f, 1.0, 2.0, tol=1e-6)
    new = newton(f, df, 1.5, tol=1e-6)

    assert bis["converged"] is True
    assert new["converged"] is True
    assert bis["root"] == pytest.approx(math.sqrt(2.0), abs=1e-5)
    assert new["root"] == pytest.approx(math.sqrt(2.0), abs=1e-5)
    assert abs(bis["root"] - new["root"]) < 1e-5
    assert new["iterations"] < bis["iterations"]

    with pytest.raises(ValueError):
        bisection(f, 2.0, 3.0)


def test_simpson_even_intervals_and_reject_odd_intervals():
    x = [0.0, 1.0, 2.0, 3.0, 4.0]
    y = [value ** 2 for value in x]

    assert simpson(x, y) == pytest.approx(64.0 / 3.0)
    assert simpson([0, 1, 2], [0, 1, 4]) == pytest.approx(8.0 / 3.0)

    with pytest.raises(ValueError):
        simpson([0, 1, 2, 3], [0, 1, 4, 9])

    hybrid = simpson_with_final_trapezoid(
        [0, 1, 2, 3], [0, 1, 4, 9]
    )
    assert hybrid == pytest.approx(8.0 / 3.0 + 6.5)


def test_ode_euler_and_rk4_for_both_step_sizes():
    t_end = 24.0
    max_errors = {}

    for h in (0.5, 0.1):
        for name, solver in (("euler", solve_euler), ("rk4", solve_rk4)):
            t_values, y_values = solver(
                temperature_rate, 0.0, T0, t_end, h
            )
            exact_values = [
                exact_temperature(t) for t in t_values
            ]
            errors = [
                abs(y - exact)
                for y, exact in zip(y_values, exact_values)
            ]
            assert all(math.isfinite(value) for value in y_values)
            assert t_values[-1] == pytest.approx(t_end)
            max_errors[(name, h)] = max(errors)

    for h in (0.5, 0.1):
        assert max_errors[("euler", h)] > 0.0
        assert max_errors[("rk4", h)] < max_errors[("euler", h)]
        assert max_errors[("rk4", h)] < 1e-5

    assert max_errors[("euler", 0.1)] < max_errors[("euler", 0.5)]
    assert max_errors[("rk4", 0.1)] < max_errors[("rk4", 0.5)]


def test_differentiation_three_h_values_and_invalid_h():
    hours, temps = load_shared_data()
    x = 180.0

    for h in (1, 2, 3):
        fwd = forward_difference(hours, temps, x, h)
        bwd = backward_difference(hours, temps, x, h)
        cen = central_difference(hours, temps, x, h)
        sec = second_derivative(hours, temps, x, h)

        i = hours.index(x)
        j = hours.index(x + h)
        k = hours.index(x - h)

        assert fwd == pytest.approx((temps[j] - temps[i]) / h)
        assert bwd == pytest.approx((temps[i] - temps[k]) / h)
        assert cen == pytest.approx((temps[j] - temps[k]) / (2 * h))
        assert sec == pytest.approx(
            (temps[j] - 2 * temps[i] + temps[k]) / (h ** 2)
        )
        assert all(
            math.isfinite(value) for value in (fwd, bwd, cen, sec)
        )

    functions = (
        forward_difference,
        backward_difference,
        central_difference,
        second_derivative,
    )
    for function in functions:
        with pytest.raises(ValueError):
            function(hours, temps, x, 0)
        with pytest.raises(ValueError):
            function(hours, temps, x, -1)
        with pytest.raises(ValueError):
            function(hours, temps, x, 1.5)
        with pytest.raises(ValueError):
            function(hours[:-1], temps, x, 1)


def test_differentiation_truncation_and_rounding_effects():
    """On f(x)=x^3 central-difference error is h^2 for moderate h, while an extremely small h is dominated by floating-point cancellation."""
    moderate_errors = []
    for h in (1e-2, 1e-3, 1e-4):
        x_values = [1.0 - h, 1.0, 1.0 + h]
        y_values = [value ** 3 for value in x_values]
        estimate = central_difference(x_values, y_values, 1.0, h)
        error = abs(estimate - 3.0)
        moderate_errors.append(error)
        assert error == pytest.approx(h ** 2, rel=1e-6)

    assert moderate_errors[0] > moderate_errors[1] > moderate_errors[2]

    tiny_h = 1e-9
    x_values = [1.0 - tiny_h, 1.0, 1.0 + tiny_h]
    y_values = [value ** 3 for value in x_values]
    tiny_estimate = central_difference(x_values, y_values, 1.0, tiny_h)
    tiny_error = abs(tiny_estimate - 3.0)
    assert tiny_error > moderate_errors[2]
    assert tiny_error > tiny_h ** 2 * 10.0


def test_integration_trapezoidal_simpson_and_input_validation():
    x = [0.0, 1.0, 2.0, 3.0, 4.0]
    y = [value ** 2 for value in x]

    assert trapz(x, y) == pytest.approx(22.0)
    assert simpson(x, y) == pytest.approx(64.0 / 3.0)
    assert simpson_with_final_trapezoid(
        [0, 1, 2, 3], [0, 1, 4, 9]
    ) == pytest.approx(8.0 / 3.0 + 6.5)

    with pytest.raises(ValueError):
        trapz([0, 1, 2], [0, 1])
    with pytest.raises(ValueError):
        trapz([0, 2, 1], [0, 4, 1])
    with pytest.raises(ValueError):
        trapz([], [])
    with pytest.raises(ValueError):
        simpson([0, 1, 2, 3], [0, 1, 4, 9])
    with pytest.raises(ValueError):
        simpson([0, 1, 2, 4, 5], [0, 1, 4, 16, 25])
