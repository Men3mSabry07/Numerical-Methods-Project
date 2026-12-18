# Least Squares and Trend Analysis - Task C

**Student Name:** Youssef Ehab Abdelrazek

## 1. Question

Is the temperature in Assiut rising or falling over the 15 days, despite the hourly ups and downs?

- x: `t_hours`, time since the first reading (hours)
- y: `temperature_c`, air temperature (°C)
- 360 hourly readings from the shared `data.csv`

## 2. Method

We fit the line y = ax + b that makes the sum of squared residuals as small as possible:

- Slope: a = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²
- Intercept: b = ȳ − a·x̄
- Predicted value: ŷ = ax + b
- Residual: r = y − ŷ
- SSE = Σr²

The formulas are written by hand in `fit_line()`. NumPy is used only for array operations. The solution is direct, so there are no iterations.

## 3. Results

| Quantity | Value | Unit |
|---|---|---|
| Slope a | −0.01107 | °C/hour |
| Slope per day (a × 24) | −0.266 | °C/day |
| Intercept b | 17.713 | °C |
| SSE | 4534.53 | °C² |
| RMSE = √(SSE/n) | 3.55 | °C |
| R² | 0.095 | none |

All predicted values and residuals are in `regression_results.csv`.

![Temperature readings and trend line](regression_plot.png)

## 4. Meaning of the slope

The unit of the slope is the unit of y divided by the unit of x: **°C per hour**.
The negative sign means cooling: about 0.011 °C per hour, or 0.27 °C per day, which is about 4 °C over the whole period.
The intercept is the temperature the line gives at t = 0. It is not the first reading, which was 16.7 °C.

## 5. How good is the line?

The line explains only about 9.5% of the variation (R² = 0.095), and a typical error is 3.55 °C.
The reason is the day/night cycle, which a straight line cannot follow.

To check the trend, the same function was applied to the 15 daily averages, where the day/night cycle is removed. The slope was −0.294 °C/day with R² = 0.618. Both fits show cooling at a similar rate.

**Decision:** there is a slow cooling trend, but the line must not be used to predict the temperature at a given hour.

## 6. Tests

| Case | Input | Expected |
|---|---|---|
| Valid | Points on y = 2x + 1 | a = 2, b = 1, SSE = 0 |
| Edge | Two points only | Line passes through both |
| Invalid | Constant x, different lengths, one point, NaN | `ValueError` |
| Hand solution | x = 1, 2, 3 and y = 2, 4, 5 | a = 3/2, b = 2/3, SSE = 1/6 |

Hand solution:

- x̄ = 2, ȳ = 11/3
- Σ(x − x̄)(y − ȳ) = (−1)(−5/3) + (0)(1/3) + (1)(4/3) = 3
- Σ(x − x̄)² = 1 + 0 + 1 = 2
- a = 3/2, b = 11/3 − (3/2)(2) = 2/3
- Residuals: −1/6, 1/3, −1/6, so SSE = 1/36 + 4/36 + 1/36 = 1/6

## 7. Limitations

- It only describes a straight-line trend, not the daily cycle.
- Squaring the residuals gives outliers a large effect on the line.
- The trend belongs to these 15 days. Daily averages rise again after day 10, so extending the line further is unreliable.
- If all x values are equal, the slope is undefined and the function rejects the input.

## 8. How to run

From the main project folder:

```
python -m pip install numpy matplotlib pytest
python C_Youssef_Ehab_Abdelrazek/least_squares.py
python -m pytest C_Youssef_Ehab_Abdelrazek
```
