
# Linear Interpolation - Task B

**Student Name:** Mohamed Khaled

## 1. Objective

The objective is to implement Linear Interpolation
to estimate missing values using known data points.

## 2. Method

Linear Interpolation estimates an unknown value
between two known points using the formula:

y = y1 + ((x - x1) / (x2 - x1)) * (y2 - y1)

The program selects the two closest surrounding
points and calculates the estimated value.

## 3. Interpolation vs Extrapolation

- Interpolation: Estimating a value inside the data range.
- Extrapolation: Estimating a value outside the data range.

## 4. Validation

The program rejects:
- Duplicate X values.
- Different X and Y list lengths.
- Less than two data points.

## 5. Results

| Test Case | Expected Result | Status |
|---|---|---|
| Interpolation (X=2) | 20 | PASS |
| Extrapolation (X=4) | 40 | PASS |
| Duplicate X values | ValueError | PASS |
| Different list lengths | ValueError | PASS |

## 6. Limitations

- Assumes a linear relationship between points.
- Extrapolation may be inaccurate.
- Duplicate X values cannot be used.
- Estimated values may differ from actual values.

## 7. How to Run

Run the following command:

python -m unittest -v test_interpolation.py
