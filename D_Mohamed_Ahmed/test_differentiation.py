
import pytest

from D_Mohamed_Ahmed.differentiation import (
    forward_difference,
    backward_difference,
    central_difference,
    second_derivative
)


def test_forward_difference():
    result = forward_difference(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        1, 1
    )
    assert result == 3.0


def test_backward_difference():
    result = backward_difference(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        2, 1
    )
    assert result == 3.0


def test_central_difference():
    result = central_difference(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        2, 1
    )
    assert result == 3.5


def test_second_derivative():
    result = second_derivative(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        2, 1
    )
    assert result == 1.0


@pytest.mark.parametrize("function", [
    forward_difference,
    backward_difference,
    central_difference,
    second_derivative
])
def test_invalid_h(function):
    with pytest.raises(ValueError):
        function([0, 1, 2], [10, 20, 30], 1, 0)


def test_different_lengths():
    with pytest.raises(ValueError):
        forward_difference([0, 1], [10], 0, 1)


def test_missing_points():
    with pytest.raises(ValueError):
        central_difference([0, 1, 2], [10, 20, 30], 0, 1)
