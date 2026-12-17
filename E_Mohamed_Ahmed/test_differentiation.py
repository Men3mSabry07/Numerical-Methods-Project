
import pytest

from E_Mohamed_Ahmed.differentiation import (
    forward_difference,
    backward_difference,
    central_difference,
    second_derivative
)


# Test 1: Forward Difference
def test_forward_difference():
    result = forward_difference(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        1, 1
    )
    assert result == 3.0


# Test 2: Backward Difference
def test_backward_difference():
    result = backward_difference(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        2, 1
    )
    assert result == 3.0


# Test 3: Central Difference
def test_central_difference():
    result = central_difference(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        2, 1
    )
    assert result == 3.5


# Test 4: Second Derivative
def test_second_derivative():
    result = second_derivative(
        [0, 1, 2, 3],
        [20, 22, 25, 29],
        2, 1
    )
    assert result == 1.0


# Test 5: Invalid h
@pytest.mark.parametrize("function", [
    forward_difference,
    backward_difference,
    central_difference,
    second_derivative
])
def test_invalid_h(function):
    with pytest.raises(ValueError):
        function([0, 1, 2], [10, 20, 30], 1, 0)


# Test 6: Different lengths
def test_different_lengths():
    with pytest.raises(ValueError):
        forward_difference([0, 1], [10], 0, 1)


# Test 7: Missing required points
def test_missing_points():
    with pytest.raises(ValueError):
        central_difference([0, 1, 2], [10, 20, 30], 0, 1)
