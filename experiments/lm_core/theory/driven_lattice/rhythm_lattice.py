#!/usr/bin/env python3
"""Rhythmic-source test (theory scratch, 2026-09-29; creditless).
QUESTION (before running): in a lattice that is incoherent on its own (heterogeneous natural frequencies), does a
rhythmic source plus the CLR grow a coherent network while the source is on, and when the source stops does that
network DISSOLVE (a dissipative structure, maintained by the flux) or PERSIST (a learned, self-sustaining memory)?
Lattice L x L, periodic in y, open in x; natural frequencies w_i ~ N(0, SIGMA); couplings k with the spine CLR.
Source: the left column feels F sin(OMEGA t - theta_i) (a rhythm at OMEGA, off the lattice mean 0) for t < T_ON.
Measures (EMA window TAU_W): locked-to-source fraction (|<e^{i(theta - OMEGA t)}>| > 0.8), coherent-bond fraction
(<cos dtheta> > 0.8), mean k, pruned fraction (k < 0.05), capital, source power sum F sin(OMEGA t - theta) * dtheta/dt."""
import json, os
import numpy as np
from scipy.special import i0e, i1e

L, R = 24, 6.92
ETA = float(os.environ.get("ETA", "0.5"))
SIGMA = float(os.environ.get("SIGMA", "0.5")); F = 3.0; OMEGA = 0.3; K0 = float(os.environ.get("K0", "1.0")); T_NOISE = 0.05
DT, T_ON, T_OFF, EVERY, TAU_W = 0.02, 300.0, 300.0, 500, 10.0
R0 = lambda k: i1e(k) / i0e(k)
idx = lambda x, y: x * L + y
H_SRC = np.array([idx(x, y) for x in range(L - 1) for y in range(L)]); H_DST = H_SRC + L
V_SRC = np.array([idx(x, y) for x in range(L) for y in range(L)]); V_DST = np.array([idx(x, (y + 1) % L) for x in range(L) for y in range(L)])
SRC, DST = np.concatenate([H_SRC, V_SRC]), np.concatenate([H_DST, V_DST])
SOURCE = np.arange(0, L)
from scipy.integrate import quad
_U = {}
def U(k):
    kk = round(float(k), 3)
    if kk not in _U:
        _U[kk] = quad(lambda s: 2 * s / (R * R0(s)), 1.0, max(kk, 1e-6))[0]
    return _U[kk]


def run(arm, seed=0):
    rng = np.random.default_rng([2929, seed])
    w = rng.normal(0.0, SIGMA, L * L)
    w0 = w.copy()                                        # intrinsic frequencies (restoring target)
    EPS = float(os.environ.get("EPS", "0.0")); GAM = float(os.environ.get("GAM", "0.0"))
    th = rng.uniform(-np.pi, np.pi, L * L)
    k = np.full(len(SRC), K0)
    zlock = np.zeros(L * L, dtype=complex); cbond = np.zeros(len(SRC))
    log = []
    n_on, n_off = int(T_ON / DT), int(T_OFF / DT)
    for step in range(n_on + n_off):
        t = step * DT
        on = step < n_on and not arm.startswith("no_source")
        d = th[SRC] - th[DST]
        s = k * np.sin(d)
        vel = w.copy()
        np.add.at(vel, SRC, -s); np.add.at(vel, DST, s)
        power = 0.0
        if on:
            drive = F * np.sin(OMEGA * t - th[SOURCE])
            vel[SOURCE] += drive
            power = float(np.sum(drive * vel[SOURCE]))
        th = th + DT * vel + np.sqrt(2 * T_NOISE * DT) * rng.standard_normal(L * L)
        if EPS > 0:                                          # frequency adaptation: omega follows the pull it feels
            w = w + DT * (EPS * (vel - w) - GAM * (w - w0))  # (vel - w) = coupling + drive pull on this oscillator
        if not arm.endswith("fixed"):
            k = np.maximum(k + DT * ETA * (R0(k) * np.cos(d) - 2 * k / R), 0.0)
        zlock += (np.exp(1j * (th - OMEGA * t)) - zlock) * (DT / TAU_W)
        cbond += (np.cos(d) - cbond) * (DT / TAU_W)
        if step % EVERY == 0:
            log.append({"t": round(t, 1), "on": bool(step < n_on), "locked": round(float(np.mean(np.abs(zlock) > 0.8)), 3),
                        "coherent_bonds": round(float(np.mean(cbond > 0.8)), 3), "mean_k": round(float(k.mean()), 3),
                        "pruned": round(float(np.mean(k < 0.05)), 3),
                        "capital": round(float(np.sum(k * np.cos(d)) - sum(U(x) for x in k)), 1), "power": round(power, 2),
                        "locked_by_column": [round(float(np.mean(np.abs(zlock[c * L:(c + 1) * L]) > 0.8)), 2) for c in (0, 2, 6, 12, 23)]})
    return log


if __name__ == "__main__":
    out = {}
    for arm in os.environ.get("ARMS", "no_source_clr,source_clr,source_fixed").split(","):
        log = run(arm)
        out[arm] = log
        on = [r for r in log if r["on"]]; off = [r for r in log if not r["on"]]
        pick = lambda r: {k: r[k] for k in ("locked", "coherent_bonds", "mean_k", "pruned", "capital", "power", "locked_by_column")}
        print(f"{arm}\n   ON  end: {pick(on[-1])}\n   OFF mid: {pick(off[len(off)//2])}\n   OFF end: {pick(off[-1])}", flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rhythm_sigma{SIGMA}_k{K0}_eps{os.environ.get('EPS','0')}_gam{os.environ.get('GAM','0')}.json"), "w"), indent=1)
