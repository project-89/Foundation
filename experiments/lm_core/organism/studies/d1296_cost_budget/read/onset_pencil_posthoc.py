"""Pencil condition for the onset of gathering in a budget lattice, from the fixed-lattice table of 11.281 alone.
g(K, T) = d ln u(K/T, K dt) / d ln K at fixed T and dt (pchip table); s(K) = 1 - K R0'(K)/R0(K).
Onset (long wavelength, linear): g = s. usage: onset_pencil.py TABLE_DIR PREDICT_DIR FORM2D_DIR"""
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.special import ive
sys.path.insert(0, sys.argv[3]); sys.path.insert(0, sys.argv[2])
import predict  # noqa: E402
cells, _ = predict.load(sys.argv[1]); tab = predict.Table(cells)
DT = 0.02
R0 = lambda K: ive(1, K) / ive(0, K)
def s(K):
    r = R0(K); return 1 - K * (1 - r / K - r * r) / r
def g(K, T, h=1e-3):
    up, dn = K * np.exp(h), K * np.exp(-h)
    return (np.log(tab.get("u", up / T, up * DT)) - np.log(tab.get("u", dn / T, dn * DT))) / (2 * h)
def edge(K):
    b = brentq(lambda b: tab.get("yT", b, K * DT) - 2 / np.pi, 0.95, 1.3); return K / b
def onset(K):
    Te = edge(K); f = lambda fr: g(K, fr * Te) - s(K)
    grid = np.arange(0.30, 1.60, 0.005); v = [f(x) for x in grid]
    for a, b, va, vb in zip(grid[:-1], grid[1:], v[:-1], v[1:]):
        if va < 0 <= vb:
            return brentq(f, a, b), Te
    return None, Te
if __name__ == "__main__":
    Kb = 2.17248; Te = edge(Kb)
    print("K_b: T_KT %.4f  s %.4f" % (Te, s(Kb)))
    print("  g at fractions:", "  ".join("%.2f:%.3f" % (fr, g(Kb, fr * Te)) for fr in (0.75, 0.85, 0.88, 0.90, 0.92, 0.94, 0.96, 1.00, 1.04, 1.08, 1.15, 1.30)))
    for K in (1.0, 1.25, 1.5, 1.75, 2.0, 2.17248, 2.5, 2.75, 3.0, 3.5, 4.0):
        fr, Te = onset(K)
        print("K %.3f  x %.4f  T_KT %.4f  K/T_KT %.4f  s %.4f  g at edge %.3f  onset at %s of T_KT" % (K, K * DT, Te, K / Te, s(K), g(K, Te), "%.3f" % fr if fr else "none"))
