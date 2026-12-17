import pytest

from least_squares import fit_line


# 1) Valid case: points exactly on y = 2x + 1
def test_valid_exact_line():
    fit = fit_line([0, 1, 2, 3], [1, 3, 5, 7])
    assert fit["a"] == pytest.approx(2)
    assert fit["b"] == pytest.approx(1)
    assert fit["sse"] == pytest.approx(0)


# 2) Edge case: only two points, the line passes through both
def test_edge_two_points():
    fit = fit_line([1, 3], [10, 4])
    assert fit["a"] == pytest.approx(-3)
    assert fit["b"] == pytest.approx(13)
    assert fit["residuals"] == pytest.approx([0, 0])


# 3) Invalid cases: must be rejected
@pytest.mark.parametrize("x, y", [
    ([2, 2, 2], [1, 5, 9]),             # constant x
    ([1, 2, 3], [1, 2]),                # different lengths
    ([1], [1]),                         # one point only
    ([1, 2, 3], [1, float("nan"), 3]),  # missing value
])
def test_invalid_input_is_rejected(x, y):
    with pytest.raises(ValueError):
        fit_line(x, y)


# 4) Comparison with the hand solution (steps are in report.md)
def test_matches_hand_solution():
    fit = fit_line([1, 2, 3], [2, 4, 5])
    assert fit["a"] == pytest.approx(3 / 2)
    assert fit["b"] == pytest.approx(2 / 3)
    assert fit["predicted"] == pytest.approx([13 / 6, 11 / 3, 31 / 6])
    assert fit["residuals"] == pytest.approx([-1 / 6, 1 / 3, -1 / 6])
    assert fit["sse"] == pytest.approx(1 / 6)
