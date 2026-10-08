"""Modified Bessel ratios I_k(x)/I_0(x) by their power series (pure numpy; the pinned runtime has no scipy)."""
import math


def iv(k, x, terms=80):
    return sum((x / 2.0) ** (2 * m + k) / (math.factorial(m) * math.factorial(m + k)) for m in range(terms))


def iv_ratio(k, x):
    return iv(k, x) / iv(0, x)
