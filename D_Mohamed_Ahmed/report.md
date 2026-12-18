# Numerical Differentiation
**Project:** Smart Monitoring System: From Raw Data to Decision  
**Course:** CSC4104 – Numerical Methods  
**Team Member:** Mohamed Ahmed Maher

## 1. Introduction

Numerical Differentiation is used to estimate the rate of change of a function using discrete data points.

In this project, numerical differentiation is applied to weather temperature data to study how temperature changes over time.

## 2. Dataset

The shared project dataset (`data.csv`) contains 360 hourly weather observations.

- Independent variable (X): `t_hours`
- Dependent variable (Y): `temperature_c`
- Time interval: 1 hour
- First derivative unit: °C/hour
- Second derivative unit: °C/hour²

## 3. Implemented Methods

Four numerical differentiation methods were implemented manually using Python.

### 3.1 Forward Difference

Uses the current point and the next point to estimate the first derivative.

\[
f'(x)\approx\frac{f(x+h)-f(x)}{h}
\]

### 3.2 Backward Difference

Uses the current point and the previous point.

\[
f'(x)\approx\frac{f(x)-f(x-h)}{h}
\]

### 3.3 Central Difference

Uses points before and after the current point.

\[
f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}
\]

### 3.4 Second Derivative

Estimates the second derivative using the central difference formula.

\[
f''(x)\approx\frac{f(x+h)-2f(x)+f(x-h)}{h^2}
\]

## 4. Step Size Analysis

Three different step sizes were tested: 1, 2, and 3 hours.

The following table summarizes the Central Difference results.

| Step Size (h) | Mean | Minimum | Maximum |
|---|---:|---:|---:|
| 1 hour | -0.0021 | -1.85 | 2.75 |
| 2 hours | -0.0001 | -1.50 | 2.45 |
| 3 hours | 0.0028 | -1.30 | 2.0333 |

All derivative values are measured in °C/hour.

### Discussion

Increasing the step size produces smoother derivative estimates in this dataset.

A smaller step size captures more local temperature variations, while a larger step size averages changes over a longer interval.

However, a larger step size is not necessarily more accurate. Accuracy depends on the behavior of the underlying function and the available data.

## 5. Testing

The implementation was tested using pytest.

Test cases included:

- Correct Forward Difference calculation.
- Correct Backward Difference calculation.
- Correct Central Difference calculation.
- Correct Second Derivative calculation.
- Invalid step size.
- Different X and Y lengths.
- Missing required data points.

**Testing result: 10 tests passed.**

## 6. Generated Files

- `differentiation.py`: Numerical differentiation functions.
- `test_differentiation.py`: Pytest test cases.
- `generate_differentiation_results.py`: Applies the methods to the dataset.
- `differentiation_results.csv`: Calculated derivative results.
- `plot_differentiation.py`: Generates the visualization.
- `differentiation_plot.png`: Generated plots.

## 7. Limitations

- Numerical differentiation estimates derivatives; it does not calculate exact analytical derivatives.
- Results depend on the selected step size.
- Measurement noise in temperature data can affect derivative estimates.
- The implemented formulas require equally spaced data points.
- Forward and backward differences are less accurate than central difference for smooth functions when using the same step size, under standard truncation-error assumptions.

## 8. Conclusion

Four numerical differentiation methods were successfully implemented and tested using the shared weather dataset.

The effect of different step sizes was studied, and the results were saved in CSV format and visualized using Python.

The project demonstrates how numerical differentiation can be used to estimate temperature change and understand weather data behavior.
