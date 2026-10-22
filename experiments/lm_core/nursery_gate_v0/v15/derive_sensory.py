#!/usr/bin/env python3
"""SENSORY ADAPTATION FOR THE BEAT, derived (DESIGN 11.44; no organism, no seeds; the canon's parameters).

Question (from the 11.43 diagnostic): during the re-entrant beat, can the cue's clamp decay to a FRACTION f of its
strength (sensory adaptation), rather than to zero, so that
  (a) a relayed STORED pattern o (a cue some register's key was trained on) hands the state to o's register, and
  (b) a relayed UNSTRUCTURED residual (an uncertain answer's off-code pattern) cannot displace the incumbent?

The race (11.35, 11.41): a register driven h_r displaces the engaged incumbent driven h_x when h_r / h_x > r_hi, with
r_hi = 1.35 without adaptation and ~1.04 at kappa 0.65.

The drives, computed explicitly (Monte Carlo over random W1 patterns, no learning):
- P site j is a supercritical Stuart-Landau unit (mu 1, g -1) driven by u_j = f*6*e^{i theta_x,j} on the cue's 11 shown
  sites, plus the relay g_r * r_j e^{i theta_o,j} on all 16 (r_j: the cancelled residual's magnitude, ~0.87 on average,
  drawn per site). Its steady state has the phase of u_j and the amplitude a with a^3 - a = |u_j|.
- A register's key rows are 2 x 16 complex (row norm 1.2 = 4 init_ph). A trained key matches its own cue at the canon's
  median for 16 presentations (OWN_P50 0.700; key = alpha * pattern + (1 - alpha) * random, alpha tuned to that match).
  The 14 other registers carry random keys (chance match ~0.25).
- The drive is h_r = mean over its units |K_r,unit . w_P| (observables.drives).
For each (f, relay gain), it reports the ratios h_o / h_x (structured relay, o's register keyed to o) and
max_b h_b / h_x over the background registers (unstructured relay: a random residual, no register keyed to it), and the
probabilities that each exceeds r_hi: P(o takes over) and P(a residual displaces). A STATIC check: drive ratios at the
steady sensory state, with the race criterion of 11.35, not the race's dynamics.

usage: derive_sensory.py
"""

from __future__ import annotations

import json
import os

import numpy as np

N, SHOWN, CLAMP, ROW = 16, 11, 6.0, 1.2
OWN = 0.700                                   # OWN_P50 at 16 presentations (11.32 calibration)
R_HI = {0.0: 1.35, 0.65: 1.04}                # 11.35, 11.41 part 1
FS = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0)
GAINS = (4.0, 6.0, 8.0)
TRIALS = 4000
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09", "artifacts", "v014_dev",
                   "d259_sensory")


def amp(u):
    """Steady amplitude of a supercritical unit (mu 1, g -1) under drive |u|: the real root of a^3 - a - |u| = 0."""
    out = np.empty_like(u)
    for i, x in np.ndenumerate(u):
        r = np.roots([1.0, 0.0, -1.0, -x])
        out[i] = max(z.real for z in r if abs(z.imag) < 1e-9)
    return out


def key_for(pattern, rng, alpha):
    rows = []
    for _ in range(2):
        z = alpha * np.exp(1j * pattern) + (1 - alpha) * np.exp(1j * rng.uniform(-np.pi, np.pi, N))
        rows.append(ROW * np.conj(z) / np.linalg.norm(z))
    return np.array(rows)


def match(K, u):
    return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))


def tune_alpha(rng):
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        ms = []
        for _ in range(300):
            th = rng.uniform(-np.pi, np.pi, N)
            mask = np.zeros(N, bool)
            mask[rng.choice(N, SHOWN, replace=False)] = True
            ms.append(match(key_for(th, rng, mid), np.where(mask, np.exp(1j * th), 0)))
        lo, hi = (mid, hi) if np.median(ms) < OWN else (lo, mid)
    return 0.5 * (lo + hi)


def drive(K, w):
    return float(np.mean(np.abs(K @ w)))


def main():
    rng = np.random.default_rng(20261022)
    alpha = tune_alpha(rng)
    res = {"alpha": alpha, "rows": []}
    print(f"key alpha {alpha:.3f} gives the own-cue median match {OWN}")
    for g in GAINS:
        for f in FS:
            ro, rn, hx_rel = [], [], []
            for _ in range(TRIALS // 10):
                tx, to = rng.uniform(-np.pi, np.pi, N), rng.uniform(-np.pi, np.pi, N)
                mask = np.zeros(N, bool)
                mask[rng.choice(N, SHOWN, replace=False)] = True
                Kx, Ko = key_for(tx, rng, alpha), key_for(to, rng, alpha)
                Kb = [key_for(rng.uniform(-np.pi, np.pi, N), rng, alpha) for _ in range(14)]
                r = np.clip(rng.normal(0.87, 0.12, N), 0.3, 1.0)
                base = np.where(mask, CLAMP * np.exp(1j * tx), 0)
                w0 = amp(np.abs(base)) * np.exp(1j * np.angle(base + 1e-15))
                for structured in (True, False):
                    tr = to if structured else rng.uniform(-np.pi, np.pi, N)
                    u = np.where(mask, f * CLAMP * np.exp(1j * tx), 0) + g * r * np.exp(1j * tr)
                    w = amp(np.abs(u)) * np.exp(1j * np.angle(u))
                    hx = drive(Kx, w)
                    if structured:
                        ro.append(drive(Ko, w) / hx)
                        hx_rel.append(hx / drive(Kx, w0))
                    else:
                        rn.append(max(drive(K, w) for K in Kb) / hx)
            ro, rn = np.array(ro), np.array(rn)
            row = {"gain": g, "f": f, "handover_median": float(np.median(ro)), "noise_median": float(np.median(rn)),
                   "noise_p95": float(np.quantile(rn, 0.95)), "incumbent_drive_kept": float(np.median(hx_rel)),
                   "p_handover": {str(k): float(np.mean(ro > v)) for k, v in R_HI.items()},
                   "p_false": {str(k): float(np.mean(rn > v)) for k, v in R_HI.items()}}
            res["rows"].append(row)
            print(f"gain {g}, clamp fraction {f:.1f}: ratio to the incumbent, o's register median {row['handover_median']:.2f}, "
                  f"best rival under an unstructured residual median {row['noise_median']:.2f}; P(o takes over) / "
                  f"P(a residual displaces): kappa 0 {row['p_handover']['0.0']:.2f} / {row['p_false']['0.0']:.2f}, "
                  f"kappa 0.65 {row['p_handover']['0.65']:.2f} / {row['p_false']['0.65']:.2f}; incumbent keeps "
                  f"{row['incumbent_drive_kept']:.2f} of its recall drive", flush=True)
    os.makedirs(OUT, exist_ok=True)
    json.dump(res, open(os.path.join(OUT, "derive_sensory.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
