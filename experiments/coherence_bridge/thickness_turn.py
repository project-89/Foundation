"""CB-003F. Numerical wall alignment threshold on the connected branch."""
import mpmath as mp
import numpy as np
from scipy.interpolate import PPoly

from interacting_clr import R
from slab_clr import _response


LOW, HIGH, DEGREE = .08, 6., 6


def _roots(piece):
    points = piece.roots(extrapolate=False)
    return np.unique(points[(points > LOW) & (points < HIGH)])


def _direct(k, left, right):
    """Check the spline against the determinant sum on the turning segment."""
    with mp.workdps(50):
        def numerator(t):
            r, dr = _response(t, 50)
            return r-t*dr

        x = mp.mpf(float(k))
        a, b = mp.mpf(float(left)), mp.mpf(float(right))
        r, dr = _response(x, 50)
        root = mp.findroot(numerator, (a, b))
        rr, slope = _response(root, 65)
        return dict(R_at_spline_turn=float(r), dR_at_spline_turn=float(dr),
                    K_turn=float(root), d_at_turn=float(2*root/(DEGREE*rr)),
                    bracketed=bool(numerator(a) < 0 < numerator(b) and a < root < b),
                    residual=float(abs(rr-root*slope)))


def calibration():
    """Use the actual natural spline for the threshold, including cutoff limits.

    d(K) = 2 K / (6 R(K)). Its slope has the sign of G = R − K R′.
    All roots and extrema below are floating-point diagnostics.
    """
    knots = np.r_[LOW, R.x[(R.x > LOW) & (R.x < HIGH)], HIGH]
    r_min = float(R(np.r_[knots, _roots(R.derivative())]).min())
    # On each segment K = x + z and R = a z³ + b z² + c z + d.
    x = R.x[:-1]
    a, b, c, d = R.c
    g = PPoly(np.array([-2*a, -b-3*a*x, -2*b*x, d-c*x]), R.x, extrapolate=False)
    roots = _roots(g)
    candidates = np.r_[knots, roots]
    values = 2*candidates/(DEGREE*R(candidates))
    k = float(candidates[values.argmin()])
    minimum = float(values.min())
    # G′ = −K R″. Check every knot and every interior extremum on each side.
    probes = np.unique(np.r_[knots, _roots(R.derivative(2))])
    left, right = probes[probes < k], probes[probes > k]
    max_left, min_right = float(g(left).max()), float(g(right).min())
    segment = np.searchsorted(knots, k)
    direct = _direct(k, knots[segment-1], knots[segment])
    error = float(np.max(abs(g(probes)-(R(probes)-probes*R(probes, 1)))))
    checks = dict(positive=r_min > 0,
                  unique=len(roots) == 1 and float(roots[0]) == k,
                  signs=max_left < 0 < min_right,
                  polynomial=error < 1e-12 and abs(float(R(k)-k*R(k, 1))) < 1e-12,
                  response=abs(float(R(k))-direct['R_at_spline_turn']) < 1e-7
                  and abs(float(R(k, 1))-direct['dR_at_spline_turn']) < 2e-6,
                  direct_turn=direct['bracketed'] and direct['residual'] < 1e-40
                  and abs(k-direct['K_turn']) < 2e-6
                  and abs(minimum-direct['d_at_turn']) < 1e-8)
    return dict(K_turn=k, d_min=minimum, degree=DEGREE, domain=[LOW, HIGH], R_min=r_min,
                stationary_points=roots.tolist(), probes=len(probes), max_left=max_left,
                min_right=min_right, polynomial_error=error, direct=direct, checks=checks)
