"""Modified Bessel ratios I_k(x)/I_0(x) (pure numpy; the pinned runtime has no scipy).
iv(k, x): power series (small x only). iv_ratio(k, x): stable for all x >= 0 via Gauss's continued fraction
I_{n+1}/I_n = x / (2(n+1) + x^2 / (2(n+2) + x^2 / ...)), chained over n = 0..k-1."""
import math


def iv(k, x, terms=80):
    return sum((x / 2.0) ** (2 * m + k) / (math.factorial(m) * math.factorial(m + k)) for m in range(terms))


def _ratio_next(n, x, depth=None):
    """I_{n+1}(x) / I_n(x) by the continued fraction, evaluated from the tail."""
    if x == 0.0:
        return 0.0
    depth = depth or int(60 + 4 * x)
    t = 2.0 * (n + depth)
    for m in range(depth - 1, 0, -1):
        t = 2.0 * (n + m) + x * x / t
    return x / t


def iv_ratio(k, x):
    r = 1.0
    for n in range(k):
        r *= _ratio_next(n, x)
    return r
