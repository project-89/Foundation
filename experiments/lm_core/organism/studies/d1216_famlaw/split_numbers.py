"""split_numbers.py: the numbers behind DESIGN 11.217 (Lean CopiesSplit), by arithmetic, not theorems.
For n equal copies lit together at drive h (CoLitCopies' symmetric steady state, lit-only inhibition 8 (n - 1)(2x^2 -
2 r_th^2)), solve the copies' amplitude x and print the split rate
    mu_n(x) = -1/5 + 3x^2 - 5x^4 + 16 ((3 - n) x^2 + (n - 1) r_th^2)
(positive: one copy wins; negative: the copies stay lit together), each copy's power P = 2x^2, and the drive on the
line (mu_n = 0)."""
import numpy as np
from scipy.optimize import brentq

th2 = (1 - np.sqrt(1 - 0.8)) / 2            # r_th^2, the lower root of y^2 - y + 1/5 = 0
H = lambda n, x: x * (0.2 + 16 * (n - 1) * (x * x - th2) - x * x + x ** 4)
mu = lambda n, x: -0.2 + 3 * x * x - 5 * x ** 4 + 16 * ((3 - n) * x * x + (n - 1) * th2)
print(f"r_th^2 {th2:.5f}")
for n in range(2, 11):
    lo = np.sqrt(th2) + 1e-9
    xs = brentq(lambda x: mu(n, x), lo, 3.0) if mu(n, lo) * mu(n, 3.0) < 0 else float("nan")
    row = []
    for h in (20, 22, 25.7, 27.5):
        x = brentq(lambda x: H(n, x) - h, np.sqrt(th2), 3.0)
        row.append(f"h {h}: P {2 * x * x:.2f} mu {mu(n, x):+.1f}")
    print(f"n {n}: line at x^2 {xs * xs:.3f}, drive {H(n, xs):.1f} | " + " | ".join(row))
