# Member F (Radwa): Root Finding and the Decision Point

**Question:** at what time does the temperature first reach the limit L = 20 °C?
**Data:** `data.csv` (Open-Meteo, Assiut, hourly, 30 Nov 2026 00:00 onward; time in hours since the first reading, temperature in °C).

## 1. Method
1. First rising crossing: the readings are 18.8 °C at hour 9 and 20.4 °C at hour 10, so the bracket is [9, 10] h.
2. A cubic is fitted by least squares on hours 7–12 to turn the readings into a smooth T(t). Then f(t) = T(t) − 20 and we solve f(t) = 0.
3. `bisection()` (midpoint c = (a+b)/2, keep the half with a sign change) and `newton()` (x_{k+1} = x_k − f(x_k)/f′(x_k), start x0 = 9). Both are written by hand. Tolerance 1e-6, max iterations 100 (bisection) and 50 (Newton).
4. Bisection rejects any interval without a sign change (ValueError). Newton rejects a derivative close to zero.

## 2. Results (tol = 1e-6)
| Method | Root (h) | Clock time | Iterations | Residual \|f\| (°C) | Error vs reference (h) |
|---|---|---|---|---|---|
| Bisection, [9, 10] | 9.7482538 | 30 Nov 2026, about 09:45 | 20 | 9.2e-08 | 5.4e-08 |
| Newton, x0 = 9 | 9.7482539 | 30 Nov 2026, about 09:45 | 3 | 1.8e-08 | 1.1e-08 |

The reference root (9.74825388 h) comes from bisection with tol = 1e-12. Full numbers, including tol = 1e-3 and 1e-9, are in `root_results.csv`; the plot is `root_plot.png`.

**Decision:** the temperature first reaches 20 °C at **about 9.75 h after midnight, i.e. around 09:45 on 30 Nov 2026**.

## 3. Comparison
- **Iterations:** bisection needs n ≥ log2((b−a)/tol) = log2(10^6) ≈ 20 steps; Newton needs 3 (the error roughly squares each step: 5e-2 → 3e-4 → 1e-8 → 4e-13).
- **Safety:** bisection always converges once the sign change is verified. Newton is faster but depends on the start. From x0 between 7 and 12 it reaches the same root (3–5 iterations); from x0 = 14 it jumps to 15.14 h, a different root outside the fitted window where the cubic is meaningless.
- **Stopping rule:** bisection stops when the half-width (b−a)/2 ≤ tol, so its residual can be slightly above tol (e.g. 1.6e-6 on x² − 2).

## 4. Error and limits
- **Numerical error** (truncation from stopping, 1e-6 h at most) is negligible. Rounding appears only near 1e-13 h.
- **Model error dominates.** The cubic differs from the readings by up to 0.19 °C; with a slope of 1.71 °C/h at the root, that is about 0.11 h (≈ 7 min). A straight line between the two readings gives 9.75 h, which agrees. So the answer is trustworthy to roughly ±0.1 h, not to 1e-6 h.
- **Limits:** the temperature crosses 20 °C twice a day (21 crossings in 15 days); only the first rising crossing is solved. Open-Meteo values are model-based, not station readings. Newton needs a derivative and a sensible start.

