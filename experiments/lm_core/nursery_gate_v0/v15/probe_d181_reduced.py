"""d181: reduced model of one EP write on a register's output bonds. One L unit (Stuart-Landau, mu 1, g -1) in the frame
rotated by its code phase, driven by the register (field D = a_h * act / (2 sqrt 2), along the code) and by the nudge
(+-nu/16), with the organism's noise (T 0.05, dt 0.01) and settle schedule (free settle 856 steps from init_state;
nudged settles from the free state, common random numbers, burn-in 600, 64 samples every 4 steps). The hidden units
are cue-locked (drive ~14 vs back-reaction ~1), amplitude a_h. Write: |C_lh| += eta * a_h * Re(E+[w] - E-[w]) / (2 nu);
act = 4 sqrt2 |C_lh|. Iterates the map from act 0 and prints the curve (and the equilibrium/linear-response estimates).
argv: a_h [n_writes] [batch]"""
import sys
import numpy as np
from scipy.special import i0e, i1e

a_h = float(sys.argv[1]); nw = int(sys.argv[2]) if len(sys.argv) > 2 else 12; Bn = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
T, dt, eta, nu, steps, burn, ns, stride = 0.05, 0.01, 0.05, 1.0, 856, 600, 64, 4
delta = nu / 16.0
rng = np.random.default_rng(181)


def run(w, D, s, rng, sample):
    acc, n = 0.0, 0
    sc = np.sqrt(2 * T * dt)
    for k in range(1, steps + 1):
        f = (1.0 - (w * np.conj(w)).real) * w + D + s * delta
        w = w + dt * f + sc * (rng.standard_normal(w.shape) + 1j * rng.standard_normal(w.shape))
        if sample and k > burn and (k - burn) % stride == 0:
            acc = acc + w.mean(); n += 1
    return w, (acc / n if n else None)


def contrast(act, rng):
    D = a_h * act / (2 * np.sqrt(2))
    w0 = 0.5 * (rng.standard_normal(Bn) + 1j * rng.standard_normal(Bn))
    free, _ = run(w0, D, 0.0, rng, False)
    seed = int(rng.integers(2 ** 63))
    _, ep = run(free.copy(), D, +1.0, np.random.default_rng(seed), True)
    _, em = run(free.copy(), D, -1.0, np.random.default_rng(seed), True)
    return (ep - em).real / (2 * nu), float(np.abs(free / np.abs(free)).mean() if False else (free / np.abs(free)).real.mean())


def A(k):
    return i1e(k) / i0e(k)


act, curve, mfree = 0.0, [0.0], []
for n in range(nw):
    c, m = contrast(act, rng)
    mfree.append(round(m, 3))
    act = act + 4 * np.sqrt(2) * eta * a_h * c
    curve.append(round(float(act), 4))
print("reduced model act after n writes:", curve)
print("free-state alignment before each write:", mfree)
# equilibrium susceptibility estimate (no finite-time factor), for reference
act, eq = 0.0, [0.0]
for n in range(nw):
    D = a_h * act / (2 * np.sqrt(2)); kp, km = (D + delta) / T, (D - delta) / T
    act = act + 4 * np.sqrt(2) * eta * a_h * (A(kp) - A(km)) / (2 * nu)
    eq.append(round(float(act), 4))
print("equilibrium-response map:", eq)
