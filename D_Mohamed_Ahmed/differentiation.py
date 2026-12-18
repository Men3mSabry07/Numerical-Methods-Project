
def forward_difference(x_values, y_values, x, h):
    """
    Calculate the first derivative using Forward Difference.
    """

    if len(x_values) != len(y_values):
        raise ValueError("X and Y must have the same length.")

    if h <= 0:
        raise ValueError("h must be positive.")

    if x not in x_values or x + h not in x_values:
        raise ValueError("Required points are not available.")

    i = x_values.index(x)
    j = x_values.index(x + h)

    return (y_values[j] - y_values[i]) / h

def backward_difference(x_values, y_values, x, h):
    """
    Calculate the first derivative using Backward Difference.
    """

    if len(x_values) != len(y_values):
        raise ValueError("X and Y must have the same length.")

    if h <= 0:
        raise ValueError("h must be positive.")

    if x not in x_values or x - h not in x_values:
        raise ValueError("Required points are not available.")

    i = x_values.index(x)
    j = x_values.index(x - h)

    return (y_values[i] - y_values[j]) / h


def central_difference(x_values, y_values, x, h):
    """
    Calculate the first derivative using Central Difference.
    """

    if len(x_values) != len(y_values):
        raise ValueError("X and Y must have the same length.")

    if h <= 0:
        raise ValueError("h must be positive.")

    if x not in x_values or x + h not in x_values or x - h not in x_values:
        raise ValueError("Required points are not available.")

    i = x_values.index(x)
    j = x_values.index(x + h)
    k = x_values.index(x - h)

    return (y_values[j] - y_values[k]) / (2 * h)


def second_derivative(x_values, y_values, x, h):
    """
    Calculate the second derivative using Central Difference.
    """

    if len(x_values) != len(y_values):
        raise ValueError("X and Y must have the same length.")

    if h <= 0:
        raise ValueError("h must be positive.")

    if x not in x_values or x + h not in x_values or x - h not in x_values:
        raise ValueError("Required points are not available.")

    i = x_values.index(x)
    j = x_values.index(x + h)
    k = x_values.index(x - h)

    return (y_values[j] - 2 * y_values[i] + y_values[k]) / (h ** 2)
