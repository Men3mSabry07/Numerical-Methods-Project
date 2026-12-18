# Task F — Numerical Integration

## 1. Objective

The objective of this task is to estimate the accumulated temperature over time using numerical integration methods.

Two numerical integration methods were implemented and compared:

- Composite Trapezoidal Rule.
- Simpson's 1/3 Rule.

A hybrid approach combining Simpson's 1/3 Rule with the Trapezoidal Rule was also implemented to handle an odd number of intervals.

Additionally, the effect of changing the step size \(h\) was investigated, including the effects of truncation error and rounding error.

## 2. Dataset Description

The integration was performed using the shared hourly weather dataset collected from the Open-Meteo Archive API for Assiut, Egypt.

| Property | Value |
|---|---:|
| Total readings | 360 |
| Time interval | 0 to 359 hours |
| Number of intervals | 359 |
| Sampling interval | 1 hour |
| Temperature unit | °C |
| Missing values | 0 |
| Duplicate timestamps | 0 |

The temperature values were integrated with respect to time to estimate the accumulated temperature.

The resulting unit is:

\[
^\circ C \cdot h
\]

## 3. Implementation

### 3.1 Composite Trapezoidal Rule

The Composite Trapezoidal Rule approximates the area under the temperature curve by dividing it into trapezoids.

\[
I \approx \sum_{i=0}^{n-1}
\frac{x_{i+1}-x_i}{2}(y_i+y_{i+1})
\]

The method was implemented manually using a loop to calculate the area of each trapezoid and accumulate the total area.

### 3.2 Simpson's 1/3 Rule

Simpson's 1/3 Rule approximates the curve using quadratic polynomials.

For equally spaced data points, the formula is:

\[
I \approx \frac{h}{3}
\left[
y_0+y_n+
4\sum_{\text{odd }i}y_i+
2\sum_{\text{even }i}y_i
\right]
\]

The implementation checks that:

- At least three data points are available.
- The number of intervals is even.
- The spacing between consecutive data points is equal.

### 3.3 Hybrid Simpson and Trapezoidal Method

Simpson's 1/3 Rule requires an even number of intervals. However, the dataset contains 359 intervals, which is an odd number.

To handle this condition:

1. Simpson's 1/3 Rule was applied to the first 358 intervals.
2. The Trapezoidal Rule was applied to the final interval.
3. The two results were added to obtain the total integral.

This approach allows the complete dataset to be used without removing any readings.

## 4. Numerical Integration Results

The two methods were applied to the complete dataset, covering the interval from 0 to 359 hours.

| Method | Result (°C·h) |
|---|---:|
| Composite Trapezoidal Rule | 5645.6500 |
| Simpson + Final Trapezoid | 5640.8167 |
| Absolute Difference | 4.8333 |

The absolute difference was calculated as:

\[
D=|I_T-I_S|
\]

\[
D=|5645.6500-5640.8167|
\]

\[
D\approx 4.8333\ ^\circ C\cdot h
\]

The relative difference with respect to the hybrid result is approximately:

\[
\frac{4.8333}{5640.8167}\times100
\approx 0.0857\%
\]

The two methods produced close results. However, the difference is not an exact measure of the error because the analytical integral of the measured temperature data is not known.

## 5. Trapezoidal Error Estimation

The error estimate was calculated by comparing two Trapezoidal approximations using different step sizes.

For the Composite Trapezoidal Rule, the global truncation error is of order \(O(h^2)\). The error estimate is:

\[
E\approx\frac{|T_h-T_{2h}|}{3}
\]

Both calculations used the same interval:

\[
[0,352]
\]

| Step size | Number of intervals | Trapezoidal Result (°C·h) |
|---|---:|---:|
| \(h=1\) | 352 | 5529.2500 |
| \(h=2\) | 176 | 5543.1000 |

Therefore:

\[
E\approx\frac{|5529.25-5543.10|}{3}
\]

\[
E\approx 4.6167\ ^\circ C\cdot h
\]

This is an estimated truncation error based on the step-size comparison, not an exact error against a known analytical integral.

## 6. Effect of Step Size \(h\)

An additional experiment was performed to investigate how changing the step size affects the integration results.

Three step sizes were tested:

\[
h=1,\quad h=2,\quad h=4
\]

All calculations were performed over the same time interval:

\[
[0,352]
\]

This ensures that the methods are compared over an identical integration range.

### 6.1 Comparison Results

| Step size | Intervals | Trapezoidal (°C·h) | Simpson (°C·h) |
|---:|---:|---:|---:|
| 1 | 352 | 5529.2500 | 5524.6333 |
| 2 | 176 | 5543.1000 | 5542.7333 |
| 4 | 88 | 5544.2000 | 5580.9333 |

### 6.2 Difference from the Reference Value

Simpson's result at \(h=1\) was selected as the numerical reference value:

\[
I_{ref}=5524.6333
\]

The absolute differences from this reference were:

| Step size | Trapezoidal Difference | Simpson Difference |
|---:|---:|---:|
| 1 | 4.6167 | 0.0000 |
| 2 | 18.4667 | 18.1000 |
| 4 | 19.5667 | 56.3000 |

The results show that increasing the step size can produce larger differences from the selected reference value.

The Simpson result at \(h=4\) has a particularly large deviation of \(56.3000\ ^\circ C\cdot h\). This happens because the temperature data contains relatively narrow daily peaks and variations. With a four-hour step, only six readings are sampled per 24-hour day, so some peaks may be missed or poorly represented by the quadratic approximation.

This illustrates a limitation of numerical integration with coarse sampling: a method may be mathematically accurate under its assumptions, but a large step size can fail to capture important variations in the sampled function.

### 6.3 Truncation Error and Rounding Error

The differences observed when changing \(h\) are mainly associated with **truncation error**, which results from approximating a continuous curve using a finite number of intervals.

**Rounding error** is caused by the finite precision used to represent and calculate floating-point numbers in a computer. In this experiment, rounding error is very small compared with the differences caused by changing the step size.

Therefore, the observed changes between \(h=1\), \(h=2\), and \(h=4\) are mainly due to truncation error and the loss of detail when fewer data points are used, rather than floating-point rounding.

### 6.4 Additional Trapezoidal Error Estimates

The error estimates from successive step sizes were also calculated.

For \(h=1\) and \(h=2\):

\[
E_1=\frac{|5529.25-5543.10|}{3}
\]

\[
E_1=4.6167\ ^\circ C\cdot h
\]

For \(h=2\) and \(h=4\):

\[
E_2=\frac{|5543.10-5544.20|}{3}
\]

\[
E_2=0.3667\ ^\circ C\cdot h
\]

These estimates are based on the second-order error behavior of the Trapezoidal Rule. Their reliability depends on the asymptotic error assumptions being sufficiently valid for the selected step sizes.

## 7. Data Visualization

Two plots were generated to visualize the integration experiment.

### Plot 1: Temperature Curve and Area Under the Curve

This plot shows the temperature variation over time and the shaded area beneath the temperature curve. The shaded area represents the quantity estimated by numerical integration.

### Plot 2: Effect of Step Size \(h\)

This plot compares the absolute differences between the integration results and the selected reference value for different step sizes. It illustrates how changing the step size affects the numerical approximations.

## 8. Testing and Validation

Unit testing was performed using **pytest** to verify the correctness of the implemented numerical integration functions.

The final test suite contains ten test cases covering:

- Valid Trapezoidal Rule calculation.
- Trapezoidal Rule with only two data points.
- Valid Simpson's 1/3 Rule calculation.
- Rejection of an odd number of intervals by Simpson's Rule.
- Rejection of unequally spaced data.
- Rejection of non-increasing \(x\) values.
- Rejection of unequal input lengths.
- Rejection of empty input.
- Hybrid Simpson and final Trapezoidal calculation.
- Trapezoidal Rule with NumPy arrays.

**Testing command:**

```bash
pytest -v
```

**Final testing result:**

```text
====================== 10 passed in 0.12s =======================
```

All ten test cases passed successfully, confirming that the implemented functions satisfy the tested numerical and input-validation requirements.

## 9. Generated Output Files

The implementation generates the following output files:

| File | Description |
|---|---|
| `integration_results.csv` | Main numerical integration results and error estimate |
| `h_study_results.csv` | Results of the step-size comparison |
| `integration_plots.png` | Generated visualization plots |

The project also includes the following source files:

| File | Description |
|---|---|
| `integration.py` | Numerical integration methods, input validation, data loading, and main calculations |
| `h_study.py` | Step-size experiment and plot generation |
| `test_integration.py` | Automated unit tests |

## 10. Conclusion

In this task, numerical integration was applied to the hourly temperature dataset to estimate the accumulated temperature over time.

The Composite Trapezoidal Rule and the hybrid Simpson and Trapezoidal approach produced close results, with an absolute difference of approximately \(4.8333\ ^\circ C\cdot h\).

The step-size experiment showed that larger step sizes can lose important details in the temperature curve. In particular, Simpson's result at \(h=4\) deviated noticeably from the selected reference because the coarse sampling could not represent some narrow temperature peaks accurately.

The observed differences are mainly associated with truncation error, while rounding error is comparatively small.

The implementation also includes input validation, unit testing, error estimation, and data visualization. All ten automated tests passed successfully, helping verify the correctness and reliability of the implemented functions within the tested cases.