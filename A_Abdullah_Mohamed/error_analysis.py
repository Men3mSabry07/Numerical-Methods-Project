"""Error analysis for the CSC4104 team project (member A).

error_report(measured, true, tolerance_pct) returns the absolute error,
relative error, percentage error and an accept/reject decision.

    abs_error = |measured - true|
    rel_error = abs_error / |true|
    pct_error = rel_error * 100
    accepted  = pct_error <= tolerance_pct

Works on scalars and on NumPy arrays (one decision per reading).
"""
import numpy as np

_EPS = 1e-12  # floating-point slack so a reading exactly on the limit is accepted


def error_report(measured, true, tolerance_pct=5.0):
    """Return a dict with abs_error, rel_error, pct_error, accepted, tolerance_pct.

    Raises ValueError for non-numeric / non-finite input, shape mismatch,
    a non-positive tolerance, or a true value equal to zero (relative error undefined).
    """
    try:
        m = np.asarray(measured, dtype=float)
        t = np.asarray(true, dtype=float)
    except (TypeError, ValueError):
        raise ValueError("measured and true must be numeric")

    if not (np.all(np.isfinite(m)) and np.all(np.isfinite(t))):
        raise ValueError("measured and true must be finite (no NaN or inf)")
    try:
        np.broadcast(m, t)
    except ValueError:
        raise ValueError("measured and true must have compatible shapes")
    if not np.isscalar(tolerance_pct) or not np.isfinite(tolerance_pct) or tolerance_pct <= 0:
        raise ValueError("tolerance_pct must be a positive number")
    if np.any(t == 0):
        raise ValueError("true value is zero: relative error is undefined")

    abs_err = np.abs(m - t)
    rel_err = abs_err / np.abs(t)
    pct_err = rel_err * 100.0
    accepted = pct_err <= tolerance_pct + _EPS

    if abs_err.ndim == 0:  # scalar in -> plain Python types out
        return {
            "abs_error": float(abs_err),
            "rel_error": float(rel_err),
            "pct_error": float(pct_err),
            "accepted": bool(accepted),
            "tolerance_pct": float(tolerance_pct),
        }
    return {
        "abs_error": abs_err,
        "rel_error": rel_err,
        "pct_error": pct_err,
        "accepted": accepted,
        "tolerance_pct": float(tolerance_pct),
    }


# The project brief calls this function report_error; keep both names working.
report_error = error_report


if __name__ == "__main__":
    # Team case 1 from the brief: reading with 4% error, allowed tolerance 5%.
    print(error_report(measured=20.8, true=20.0, tolerance_pct=5.0))
