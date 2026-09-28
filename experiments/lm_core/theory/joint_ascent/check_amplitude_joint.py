#!/usr/bin/env python3
"""Numerical companion to AmplitudeJointCoherenceAscent.lean (theory scratch; creditless).

Stuart-Landau units in real coordinates w = x + i y, energy
    E = sum_i V(x_i^2 + y_i^2) - sum_e k_e (x_s x_d + y_s y_d) - sum_i (x_i ux_i(t) + y_i uy_i(t)),
Landau potential V(rho) = -(mu/2) rho - (g/4) rho^2 + (s/6) rho^3 with mu = 1, g = -1 (supercritical) and
  CONFINED s = 1 (sextic, as in the organisms' hidden units) or QUARTIC-ONLY s = 0,
state on the gradient flow, couplings on the amplitude-weighted bulk CLR k' = eta [R0(k) (x_s x_d + y_s y_d) - 2k/r].
Graph: two triangles joined by two bridges (6 units, 8 bonds). Drive: rotating field on sites 0 and 3.
Checks: (a) undriven capital sum k c - sum V - sum U never decreases, finite-difference rate = D;
        (b) driven rate = D + sum_i (x u'x + y u'y); (c) integrated balance C(T) - C(0) = int (D + P) dt.
Regime QUARTIC-ONLY (s = 0) is reported separately: amplitude-weighted Hebbian learning runs away (the alignment
a_s a_d grows with k), so the capital rises without bound; the run is stopped when |state| > 1e4.
"""
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

R0 = lambda k: i1e(k) / i0e(k)
EDGES = np.array([(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 3), (0, 5)])
n, ETA, R = 6, 0.4, 6.92
MU, G = 1.0, -1.0
S6 = 1.0
V = lambda rho: -(MU / 2) * rho - (G / 4) * rho ** 2 + (S6 / 6) * rho ** 3
Vp = lambda rho: -(MU / 2) - (G / 2) * rho + (S6 / 2) * rho ** 2
def U(k):
    return quad(lambda s: 2 * s / (R * R0(s)), 1.0, float(k), epsabs=1e-13, epsrel=1e-13, limit=200)[0]
Up = lambda k: 2 * k / (R * R0(k))
DRIVE_SITES, A, OM = np.array([0, 3]), 0.6, 1.3

def drive(t, on):
    ux, uy, uxd, uyd = (np.zeros(n) for _ in range(4))
    if on:
        ph = OM * t + np.array([0.0, 2.0])
        ux[DRIVE_SITES], uy[DRIVE_SITES] = A * np.cos(ph), A * np.sin(ph)
        uxd[DRIVE_SITES], uyd[DRIVE_SITES] = -A * OM * np.sin(ph), A * OM * np.cos(ph)
    return ux, uy, uxd, uyd

def align(x, y):
    return x[EDGES[:, 0]] * x[EDGES[:, 1]] + y[EDGES[:, 0]] * y[EDGES[:, 1]]

def grads(x, y, k, ux, uy):
    rho = x ** 2 + y ** 2
    px, py = np.zeros(n), np.zeros(n)
    np.add.at(px, EDGES[:, 0], k * x[EDGES[:, 1]]); np.add.at(px, EDGES[:, 1], k * x[EDGES[:, 0]])
    np.add.at(py, EDGES[:, 0], k * y[EDGES[:, 1]]); np.add.at(py, EDGES[:, 1], k * y[EDGES[:, 0]])
    return 2 * x * Vp(rho) - px - ux, 2 * y * Vp(rho) - py - uy

def field(t, st, on):
    x, y, k = st[:n], st[n:2 * n], st[2 * n:]
    ux, uy, _, _ = drive(t, on)
    gx, gy = grads(x, y, k, ux, uy)
    kd = ETA * (R0(k) * align(x, y) - 2 * k / R)
    return np.concatenate([-gx, -gy, kd])

def capital(t, st, on):
    x, y, k = st[:n], st[n:2 * n], st[2 * n:]
    ux, uy, _, _ = drive(t, on)
    return np.sum(k * align(x, y)) - np.sum(V(x ** 2 + y ** 2)) - sum(U(v) for v in k) + np.sum(x * ux + y * uy)

def D_and_P(t, st, on):
    x, y, k = st[:n], st[n:2 * n], st[2 * n:]
    ux, uy, uxd, uyd = drive(t, on)
    gx, gy = grads(x, y, k, ux, uy)
    D = np.sum(gx ** 2) + np.sum(gy ** 2) + np.sum(ETA * R0(k) * (Up(k) - align(x, y)) ** 2)
    return D, np.sum(x * uxd + y * uyd)

def run(seed, on, T=25.0, dt=2e-3, stop=None):
    """RK4 on the joint state augmented with q' = D + P, so the integrated balance uses the same fourth-order stages."""
    rng = np.random.default_rng(seed)
    st = np.concatenate([rng.normal(0, 0.8, n), rng.normal(0, 0.8, n), rng.uniform(0.3, 2.0, len(EDGES))])
    def aug(t, z):
        return np.concatenate([field(t, z[:-1], on), [sum(D_and_P(t, z[:-1], on))]])
    z = np.concatenate([st, [0.0]])
    t, worst_rel, drops, kmin, kmax = 0.0, 0.0, 0, np.inf, 0.0
    C0 = capital(0.0, st, on)
    prev = C0
    for step in range(int(T / dt)):
        st = z[:-1]
        if stop is not None and np.abs(st[:2 * n]).max() > stop:
            return C0, capital(t, st, on), None, worst_rel, drops, kmin, t, kmax
        if step % 500 == 0:
            D, P = D_and_P(t, st, on)
            h = 1e-6
            fd = (capital(t + h, st + h * field(t, st, on), on) - capital(t - h, st - h * field(t, st, on), on)) / (2 * h)
            worst_rel = max(worst_rel, abs(fd - (D + P)) / max(1e-9, abs(D + P)))
        a1 = aug(t, z); a2 = aug(t + dt / 2, z + dt / 2 * a1)
        a3 = aug(t + dt / 2, z + dt / 2 * a2); a4 = aug(t + dt, z + dt * a3)
        z = z + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        t += dt
        c = capital(t, z[:-1], on)
        if not on and c < prev - 1e-9 * max(1.0, abs(prev)):
            drops += 1
        prev = c
        kmin = min(kmin, z[2 * n:-1].min()); kmax = max(kmax, z[2 * n:-1].max())
    return C0, capital(t, z[:-1], on), z[-1], worst_rel, drops, kmin, t, kmax

print("CONFINED (s = 1):")
for on in (False, True):
    label = "driven" if on else "undriven"
    for seed in range(4):
        C0, CT, integ, rel, drops, kmin, tend, kmax = run(seed, on)
        extra = f"capital drops {drops}" if not on else f"|C(T)-C(0) - int(D+P)| = {abs((CT - C0) - integ):.2e}"
        print(f"  {label:8s} seed {seed}: C0 {C0:8.4f} CT {CT:8.4f}  max rel err d/dt vs D+P {rel:.1e}  {extra}  k in [{kmin:.3f}, {kmax:.3f}]")
S6 = 0.0
print("QUARTIC-ONLY (s = 0), undriven, stopped once max |x|,|y| > 10 (before the integrator loses stability):")
for seed in range(4):
    C0, CT, integ, rel, drops, kmin, tend, kmax = run(seed, False, T=12.0, stop=10.0)
    print(f"  seed {seed}: C0 {C0:8.4f} -> {CT:10.4f} by t = {tend:5.2f}; max k {kmax:8.2f} (runaway: {'yes' if integ is None else 'no'}); capital drops {drops}; min k {kmin:.3f}; max rel err {rel:.1e}")
