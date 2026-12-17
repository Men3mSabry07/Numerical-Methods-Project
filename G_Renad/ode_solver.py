
import math


# Model parameters fitted from the actual temperature dataset
T0 = 16.7
A = -0.01709431
B = -3.39222281
C = -2.37893439

W = math.pi / 12


# Differential equation: dT/dt = f(t, T)
def temperature_rate(t, T):
    return (
        A
        + B * W * math.cos(W * t)
        - C * W * math.sin(W * t)
    )


# Exact solution of the fitted differential equation
def exact_temperature(t):
    return (
        T0
        + A * t
        + B * math.sin(W * t)
        + C * (math.cos(W * t) - 1)
    )


# Euler Method
def solve_euler(f, t0, y0, t_end, h):
    t_values = [t0]
    y_values = [y0]

    t = t0
    y = y0

    while t < t_end:
        step = min(h, t_end - t)

        y = y + step * f(t, y)
        t = t + step

        t_values.append(t)
        y_values.append(y)

    return t_values, y_values


# Runge-Kutta 4th Order Method
def solve_rk4(f, t0, y0, t_end, h):
    t_values = [t0]
    y_values = [y0]

    t = t0
    y = y0

    while t < t_end:
        step = min(h, t_end - t)

        k1 = f(t, y)

        k2 = f(
            t + step / 2,
            y + step * k1 / 2
        )

        k3 = f(
            t + step / 2,
            y + step * k2 / 2
        )

        k4 = f(
            t + step,
            y + step * k3
        )

        y = y + (step / 6) * (
            k1 + 2 * k2 + 2 * k3 + k4
        )

        t = t + step

        t_values.append(t)
        y_values.append(y)

    return t_values, y_values
