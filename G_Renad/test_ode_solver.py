
import math

from ode_solver import (
    T0,
    temperature_rate,
    exact_temperature,
    solve_euler,
    solve_rk4
)


# Test 1: Initial condition
def test_initial_condition():
    assert exact_temperature(0) == T0


# Test 2: Euler returns the correct number of values
def test_euler_output_length():
    t_values, y_values = solve_euler(
        temperature_rate, 0, T0, 2, 0.5
    )

    assert len(t_values) == 5
    assert len(y_values) == 5
    assert t_values[-1] == 2


# Test 3: RK4 is close to the exact solution
def test_rk4_accuracy():
    t_values, y_values = solve_rk4(
        temperature_rate, 0, T0, 24, 0.1
    )

    exact_values = [
        exact_temperature(t) for t in t_values
    ]

    errors = [
        abs(y - exact)
        for y, exact in zip(y_values, exact_values)
    ]

    assert max(errors) < 1e-6



# Test 4: Smaller step size improves Euler accuracy
def test_euler_step_size():
    t_large, y_large = solve_euler(
        temperature_rate, 0, T0, 24, 0.5
    )

    t_small, y_small = solve_euler(
        temperature_rate, 0, T0, 24, 0.1
    )

    errors_large = [
        abs(y - exact_temperature(t))
        for t, y in zip(t_large, y_large)
    ]

    errors_small = [
        abs(y - exact_temperature(t))
        for t, y in zip(t_small, y_small)
    ]

    max_error_large = max(errors_large)
    max_error_small = max(errors_small)

    assert max_error_small < max_error_large
