# Numerical Solution of an ODE Using Euler and Runge-Kutta 4 Methods

## 1. Introduction

This part of the Numerical Methods project focuses on solving an Ordinary Differential Equation (ODE) using two numerical methods:

- Euler Method
- Fourth-Order Runge-Kutta Method (RK4)

The methods are applied to a temperature model derived from the provided weather dataset for Assiut, Egypt.

The main objective is to compare the accuracy of both numerical methods against the exact solution of the mathematical model.

## 2. Dataset Description

The project uses weather data obtained from the Open-Meteo Archive API for Assiut, Egypt.

The dataset contains 360 hourly observations covering the period from November 30, 2026, to December 14, 2026.

The relevant columns are:

| Column | Description |
|---|---|
| `time` | Date and time of the observation |
| `t_hours` | Time in hours, starting from 0 |
| `temperature_c` | Temperature in Celsius |
| `wind_speed_kmh` | Wind speed in km/h |
| `humidity_pct` | Relative humidity percentage |

The temperature values range from 7.9°C to 23.7°C, with an average of approximately 15.73°C.

The temperature column is used to construct the mathematical model.

**Note:** The dataset contains model-based weather data provided through Open-Meteo, rather than direct measurements from a physical weather station.

## 3. Mathematical Model

A periodic mathematical model was fitted to the temperature observations to represent the daily temperature variation and the overall trend.

The fitted temperature function is:

\[
T(t)=T_0+At+B\sin(Wt)+C(\cos(Wt)-1)
\]

Where:

- \(t\) is time in hours.
- \(T_0=16.7\) is the initial temperature.
- \(A=-0.01709431\)
- \(B=-3.39222281\)
- \(C=-2.37893439\)
- \(W=\frac{\pi}{12}\), corresponding to a 24-hour period.

Substituting the fitted parameters:

\[
T(t)=16.7-0.01709431t
-3.39222281\sin\left(\frac{\pi t}{12}\right)
-2.37893439\left(\cos\left(\frac{\pi t}{12}\right)-1\right)
\]

### 3.1 Differential Equation

To obtain the ODE, differentiate the temperature function with respect to time:

\[
\frac{dT}{dt}
=A+BW\cos(Wt)-CW\sin(Wt)
\]

Therefore, the differential equation is:

\[
\frac{dT}{dt}=
-0.01709431
-3.39222281\frac{\pi}{12}\cos\left(\frac{\pi t}{12}\right)
+2.37893439\frac{\pi}{12}\sin\left(\frac{\pi t}{12}\right)
\]

The initial condition is:

\[
T(0)=16.7
\]

The exact solution of this fitted differential equation is the temperature function defined above.

## 4. Numerical Methods

### 4.1 Euler Method

Euler Method is a first-order numerical method used to approximate the solution of an initial value problem.

Its formula is:

\[
y_{n+1}=y_n+h f(t_n,y_n)
\]

Where:

- \(y_n\) is the current approximate temperature.
- \(h\) is the step size.
- \(f(t_n,y_n)\) is the derivative at the current point.

In this project, Euler Method is applied using two step sizes:

- \(h=0.5\) hours
- \(h=0.1\) hours

### 4.2 Fourth-Order Runge-Kutta Method (RK4)

RK4 is a fourth-order numerical method that uses four slope evaluations at different points within each step.

The four slopes are:

\[
k_1=f(t_n,y_n)
\]

\[
k_2=f\left(t_n+\frac{h}{2},y_n+\frac{hk_1}{2}\right)
\]

\[
k_3=f\left(t_n+\frac{h}{2},y_n+\frac{hk_2}{2}\right)
\]

\[
k_4=f(t_n+h,y_n+hk_3)
\]

The next value is calculated using:

\[
y_{n+1}=y_n+\frac{h}{6}(k_1+2k_2+2k_3+k_4)
\]

RK4 is generally more accurate than Euler Method because it considers multiple slope estimates within each step.

## 5. Implementation

The implementation is organized into three Python files:

| File | Responsibility |
|---|---|
| `ode_solver.py` | Defines the differential equation, exact solution, Euler Method, and RK4 |
| `test_ode_solver.py` | Tests the initial condition, output length, and numerical accuracy |
| `generate_ode_results.py` | Reads the dataset, runs the methods, calculates errors, and generates the comparison plot |

Both numerical methods are evaluated over the dataset time interval, from 0 to 359 hours.

The methods are tested using step sizes of 0.5 and 0.1 hours.

## 6. Results and Error Analysis

The numerical solutions are compared with the exact solution of the fitted differential equation.

The absolute error is calculated as:

\[
E(t)=|T_{\text{exact}}(t)-T_{\text{numerical}}(t)|
\]

The following table presents the maximum and mean absolute errors over the full time interval.

| Method | Step Size (hours) | Maximum Absolute Error (°C) | Mean Absolute Error (°C) |
|---|---:|---:|---:|
| Euler | 0.5 | 0.4960898384 | 0.2369923096 |
| Euler | 0.1 | 0.0987747729 | 0.0471317379 |
| RK4 | 0.5 | 0.0000006648 | 0.0000003150 |
| RK4 | 0.1 | 0.0000000011 | 0.0000000005 |

### 6.1 Discussion

The results show that reducing the step size improves the accuracy of both numerical methods.

For Euler Method, reducing the step size from 0.5 to 0.1 hours significantly decreases the numerical error.

RK4 achieves much smaller errors than Euler Method for both step sizes.

This difference is expected because Euler Method uses one slope evaluation per step, while RK4 uses four slope evaluations to obtain a more accurate estimate.

The results demonstrate the higher accuracy of RK4 for solving the fitted differential equation.

## 7. Visualization

The generated comparison plot includes:

- The observed temperature values from the dataset.
- The exact solution of the fitted mathematical model.
- Euler numerical solutions.
- RK4 numerical solutions.

The plot helps visualize how closely each numerical method follows the exact mathematical solution.

The generated figure is saved as:

`G_Renad/ode_comparison.png`

The numerical results are also saved in:

`G_Renad/ode_results.csv`

## 8. Testing

The implementation was tested using four automated tests:

1. Checking that the exact solution satisfies the initial condition.
2. Checking the number of output points generated by Euler Method.
3. Checking RK4 accuracy against the exact solution.
4. Verifying that reducing the Euler step size improves its accuracy.

All four tests passed successfully.

## 9. Conclusion

Both Euler Method and the Fourth-Order Runge-Kutta Method were successfully implemented and applied to the temperature differential equation derived from the provided dataset.

The numerical comparison shows that RK4 provides substantially higher accuracy than Euler Method.

The experiment also confirms that smaller step sizes generally improve numerical accuracy.

Overall, the project demonstrates how numerical methods can be used to approximate solutions of differential equations and how their accuracy can be evaluated using an exact mathematical solution.