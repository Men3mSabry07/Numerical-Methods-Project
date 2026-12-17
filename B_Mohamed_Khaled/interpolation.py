
def interpolate(x_values, y_values, x):
    """
    Estimate y using Linear Interpolation.
    Supports extrapolation outside the data range.
    """

    if len(x_values) != len(y_values):
        raise ValueError("X and Y must have the same length.")

    if len(x_values) < 2:
        raise ValueError("At least two data points are required.")

    points = sorted(zip(x_values, y_values))
    sorted_x = [p[0] for p in points]

    if len(set(sorted_x)) != len(sorted_x):
        raise ValueError("Duplicate X values are not allowed.")

    if x <= sorted_x[0]:
        x1, y1 = points[0]
        x2, y2 = points[1]

    elif x >= sorted_x[-1]:
        x1, y1 = points[-2]
        x2, y2 = points[-1]

    else:
        for i in range(len(points) - 1):
            if points[i][0] <= x <= points[i + 1][0]:
                x1, y1 = points[i]
                x2, y2 = points[i + 1]
                break

    return y1 + ((x - x1) / (x2 - x1)) * (y2 - y1)
