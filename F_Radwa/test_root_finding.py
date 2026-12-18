"""Four test cases for root_finding.py (run with: pytest -q)."""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import root_finding as rf


def test_valid_case_temperature():
    hours, temps = rf.load_data()
    p = rf.make_problem(hours, temps)
    a, b = p["a"], p["b"]

    bis = rf.bisection(p["f"], a, b)
    new = rf.newton(p["f"], p["df"], a)

    assert (a, b) == (9.0, 10.0)
    assert bis["converged"] and new["converged"]
    assert a < bis["root"] < b and a < new["root"] < b
    assert bis["residual"] <= 1e-6 and new["residual"] <= 1e-6
    assert abs(bis["root"] - new["root"]) < 1e-5
    assert new["iterations"] < bis["iterations"]


def test_edge_case_root_at_the_start():
    def f(x):
        return x - 3

    def df(x):
        return 1

    assert rf.bisection(f, 3, 5)["root"] == 3
    assert rf.bisection(f, 3, 5)["iterations"] == 0
    assert rf.bisection(f, 1, 3)["root"] == 3
    assert rf.newton(f, df, 3)["root"] == 3
    assert rf.newton(f, df, 3)["iterations"] == 0


def test_wrong_inputs_are_rejected():
    def g(x):
        return x * x - 2

    def dg(x):
        return 2 * x

    with pytest.raises(ValueError):
        rf.bisection(g, 2, 3)
    with pytest.raises(ValueError):
        rf.bisection(g, 2, 1)
    with pytest.raises(ValueError):
        rf.bisection(g, 1, 2, tol=0)
    with pytest.raises(ValueError):
        rf.newton(g, dg, 0)
    with pytest.raises(ValueError):
        rf.newton(g, dg, 1.5, max_iter=0)


def test_comparison_with_hand_solution():
    def g(x):
        return x * x - 2

    def dg(x):
        return 2 * x

    bis = rf.bisection(g, 1, 2, tol=1e-15, max_iter=4)
    assert bis["history"] == [1.5, 1.25, 1.375, 1.4375]

    new = rf.newton(g, dg, 1.5, tol=1e-12, max_iter=3)
    assert new["history"][0] == pytest.approx(1.4166666667, abs=1e-9)
    assert new["history"][1] == pytest.approx(1.4142156863, abs=1e-9)
    assert new["history"][2] == pytest.approx(math.sqrt(2), abs=1e-9)
