import numpy as np
import pytest

from error_analysis import error_report


def test_1_valid_reading_is_accepted():
    """Valid case (brief, team case 1): 4% error with 5% tolerance -> accepted."""
    r = error_report(measured=20.8, true=20.0, tolerance_pct=5.0)
    assert r["pct_error"] == pytest.approx(4.0)
    assert r["accepted"] is True


def test_2_boundary_exactly_on_tolerance():
    """Boundary case: error exactly equals the tolerance -> still accepted."""
    r = error_report(measured=105.0, true=100.0, tolerance_pct=5.0)
    assert r["pct_error"] == pytest.approx(5.0)
    assert r["accepted"] is True


def test_3_invalid_input_is_rejected():
    """Wrong case: true value 0, bad tolerance, or NaN must raise ValueError."""
    with pytest.raises(ValueError):
        error_report(measured=1.0, true=0.0, tolerance_pct=5.0)
    with pytest.raises(ValueError):
        error_report(measured=1.0, true=2.0, tolerance_pct=-1.0)
    with pytest.raises(ValueError):
        error_report(measured=float("nan"), true=2.0, tolerance_pct=5.0)


def test_4_hand_calculation_and_array_input():
    """Comparison with the hand solution.

    By hand: measured 9.4, true 10  ->  abs = 0.6, rel = 0.6/10 = 0.06,
    pct = 6% > 5%  -> rejected.   Second reading 10.2: pct = 2% -> accepted.
    """
    r = error_report(measured=[9.4, 10.2], true=10.0, tolerance_pct=5.0)
    assert r["abs_error"] == pytest.approx([0.6, 0.2])
    assert r["rel_error"] == pytest.approx([0.06, 0.02])
    assert r["pct_error"] == pytest.approx([6.0, 2.0])
    assert list(r["accepted"]) == [False, True]
