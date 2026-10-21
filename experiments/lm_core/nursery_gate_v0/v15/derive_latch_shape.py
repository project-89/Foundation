#!/usr/bin/env python3
"""The latch SHAPE, derived (after derive_latch_competition.py). The W1 hidden unit (mu -0.2, g = s = 1) sits near its
fold (mu_fold = -g^2/(4s) = -0.25): disc = 0.2, so the coexistence room is delta/k < 0.05 and a load that suppresses
rivals also erodes every engaged latch (part 4 there: the least load giving CRM keys a 5% window needs k ~ 215, and the
loaded latch then falls in ~26 tu). Moving mu_h toward the Hopf point (still subcritical, -0.25 < mu_h < 0) moves the unit
away from its fold: a deeper engaged barrier, more coexistence room, and a larger competition factor, at the cost of an
easier switch-on (the hair trigger at mu_h -> 0, LatchWindow / d236 HOPF_sub).

For mu_h in {-0.20, -0.15, -0.10, -0.05} (g = s = 1) and the two measured key selectivities (EP-trained keys with small
birth keys S 0.67, CRM keys S 0.83; derive_latch_competition.py), find the least load delta/k giving a >= 5% window
(S f >= 1.05), then:
  k_hold    depth for a mean engaged dwell >= 100 tu under that load (Arrhenius fit of DESIGN 11.13);
  k_quiet   depth for a quiet unit at rest (no load, no input) to wait >= 100 tu before switching on by itself, by the
            same fit applied to the quiet-side barrier (a rough guide: checked by simulation below);
  stiffness dt k |d rate / d rho| at the engaged state (Euler at dt 0.01 is reliable below ~0.5);
  lam       2 lam A = delta at k = max(k_hold, k_quiet);
and check the engaged dwell under load and the quiet dwell at rest by direct simulation at that k.
usage: derive_latch_shape.py
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from derive_latch_competition import OUT, barrier1, h_on1, loaded_dwell  # noqa: E402

G = S = 1.0
T, DT, HOLD, MARGIN = 0.05, 0.01, 100.0, 1.05
NEED = (math.log(HOLD) - 1.81) / 0.53
KEYS = {"EP (small birth)": 0.67, "CRM": 0.83}


def roots(mu):
    d = math.sqrt(G * G + 4 * mu * S)
    return (G - d) / (2 * S), (G + d) / (2 * S)


def V(mu, r):
    return -(mu / 2) * r - (G / 4) * r ** 2 + (S / 6) * r ** 3


def quiet_dwell(k, mu, n=2000, steps=60000, seed=1):
    """Isolated quiet unit (potential k x landau(mu)) started at rest: mean time to cross the barrier amplitude."""
    ab = math.sqrt(roots(mu)[0])
    rng = np.random.default_rng(seed)
    w = np.zeros(n, dtype=complex)
    quiet, t_out = np.ones(n, bool), np.full(n, np.nan)
    sc = math.sqrt(2 * T * DT)
    for i in range(steps):
        a2 = (w * w.conj()).real
        w = w + DT * k * (mu + G * a2 - S * a2 * a2) * w + sc * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        up = quiet & (np.abs(w) > 1.5 * ab)
        t_out[up] = (i + 1) * DT
        quiet &= ~up
    return (float(np.nanmean(t_out)) if quiet.sum() == 0 else None), float(quiet.mean()), steps * DT


rows = []
for mu in (-0.20, -0.15, -0.10, -0.05):
    r1, r2 = roots(mu)
    disc = G * G + 4 * mu * S
    room = disc / (4 * S)
    h1, A = h_on1(mu), 2 * r2
    dV_eng, dV_quiet = barrier1(mu), V(mu, r1) - V(mu, 0.0)
    f_max = h_on1(mu - room * (1 - 1e-9)) / h1
    print(f"\nmu_h {mu:+.2f}: disc {disc:.2f}, room delta/k < {room:.3f}, h_on1 {h1:.4f}, engaged barrier {dV_eng:.4f} "
          f"(x{dV_eng / 0.00745:.1f} W1), quiet-side barrier {dV_quiet:.4f}, competition factor at the room limit "
          f"x{f_max:.2f} (S needed {1 / f_max:.2f}), A {A:.3f}")
    for name, S_k in KEYS.items():
        xs = np.linspace(0.0, room * 0.95, 96)
        ok = [x for x in xs if S_k * h_on1(mu - x) / h1 >= MARGIN]
        if not ok:
            print(f"  {name:16s} S {S_k:.2f}: no load gives a 5% window")
            continue
        x = ok[0]
        f = h_on1(mu - x) / h1
        k_hold = NEED * T / barrier1(mu - x)
        k_quiet = NEED * T / dV_quiet
        k = max(k_hold, k_quiet)
        r2x = roots(mu - x)[1]
        stiff = DT * k * 2 * r2x * abs(G - 2 * S * r2x)      # |d(rate)/d rho| x 2 rho at the engaged state
        lam = x * k / (2 * A)
        m_eng, alive, hor = loaded_dwell(k, mu - x, steps=30000)
        m_q, still, hor_q = quiet_dwell(k, mu, steps=30000)
        row = {"mu_h": mu, "keys": name, "S": S_k, "load_per_k": float(x), "factor": f, "k_hold": k_hold,
               "k_quiet": k_quiet, "k": k, "lam": lam, "stiffness": stiff, "engaged_dwell_sim": m_eng,
               "engaged_alive": alive, "quiet_dwell_sim": m_q, "quiet_still": still, "horizon": hor}
        rows.append(row)
        print(f"  {name:16s} S {S_k:.2f}: delta/k {x:.4f} (rivals x{f:.2f}); k_hold {k_hold:.1f}, k_quiet {k_quiet:.1f} "
              f"-> k {k:.1f}, lam {lam:.3f}, stiffness {stiff:.2f}{' (TOO STIFF for dt 0.01)' if stiff > 0.5 else ''}")
        print(f"    simulated at k {k:.1f}: engaged under load "
              + (f"falls after {m_eng:.0f} tu" if m_eng is not None else f"{alive:.0%} still engaged at {hor:.0f} tu")
              + "; quiet at rest "
              + (f"switches on after {m_q:.0f} tu" if m_q is not None else f"{still:.0%} still quiet at {hor_q:.0f} tu"))
with open(os.path.join(OUT, "shape.json"), "w") as f:
    json.dump(rows, f, indent=1)
