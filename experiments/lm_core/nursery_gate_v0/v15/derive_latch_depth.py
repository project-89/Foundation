#!/usr/bin/env python3
"""Derive the hidden latch depth k (the hidden site potential scaled by k: mu_h, g_h, s6_h -> k mu_h, k g_h, k s6_h; the
latch positions do not move, every energy and force scales by k) from five requirements (DESIGN 11.13):

  hold      an engaged register outlives the memory horizon H: Arrhenius tau = tau0(k) exp(k dV1 / T) >= H
  coexist   an engaged register stays bistable while another engaged module inhibits it (2 lam A):
            k (g^2 + 4 mu s) >= 8 s lam A   (bistability of mu_eff = k mu - 2 lam A)
  no false  random inputs through untrained keys do not switch a quiet register on: k h_on1 > |I|_untrained (q99)
  write     a learned key switches its own register on: k h_on1 < |I|_matched (q01)
  erasable  the training quench q removes the engaged state: k (g^2 + 4 mu s) < 4 q s
Quantities with subscript 1 are for k = 1 (the W1 hidden unit). |I| = |sum_j C_hj w_j| over the sensory units under the
clamp. Prints every number; the d235 prediction is written from this output before d235 is read.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from minimal_scaffold import W1_BODY, MinimalScaffold  # noqa: E402
from test_minimal_scaffold import train  # noqa: E402
from w1.organism_w1 import P, Body, Organism, Physics, init_state, langevin  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

mu, g, s = W1_BODY["mu_h"], W1_BODY["g_h"], W1_BODY["s6_h"]
T, lam, q = Physics().T, W1_BODY["lam"], MinimalScaffold.quench
V = lambda a: -(mu / 2) * a**2 - (g / 4) * a**4 + (s / 6) * a**6  # noqa: E731
xb, xe = np.sort(np.roots([-s, g, mu]).real)
ab, ae = np.sqrt(xb), np.sqrt(xe)
dV1 = V(ab) - V(ae)
grid = np.linspace(0, ab, 20001)
force = -(mu + g * grid**2 - s * grid**4) * grid            # restoring force toward quiet, below the barrier
h_on1 = force.max()
A = 2 * xe                                                  # amplitude^2 of an engaged two-unit module
disc = g**2 + 4 * mu * s
print(f"W1 hidden unit: barrier |w| {ab:.3f}, engaged |w| {ae:.3f}; dV1 = {dV1:.5f}; T = {T}; dV1/T = {dV1 / T:.3f}")
print(f"switch-on threshold h_on1 = {h_on1:.4f} (at |w| {grid[force.argmax()]:.3f}); engaged module A = {A:.3f}")
k_coexist = 8 * s * lam * A / disc
k_erase = 4 * q * s / disc
print(f"coexist (lam {lam}): k >= {k_coexist:.1f};  erasable by quench {q}: k < {k_erase:.1f}")

# hold: isolated-unit dwell times at T, fitted to the Arrhenius form
def dwell(k, n=2000, steps=40000, seed=0, dt=0.01):
    if os.environ.get("SKIP_HOLD"):
        return None, float("nan"), 0.0
    rng = np.random.default_rng(seed)
    w = np.full(n, ae + 0j)
    alive = np.ones(n, bool)
    t_out = np.full(n, np.nan)
    sc = np.sqrt(2 * T * dt)
    for i in range(steps):
        a2 = (w * w.conj()).real
        w = w + dt * k * (mu + g * a2 - s * a2 * a2) * w + sc * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        out = alive & (np.abs(w) < 0.5 * ab)
        t_out[out] = (i + 1) * dt
        alive &= ~out
    return np.nanmean(t_out) if np.isnan(t_out).sum() == 0 else None, alive.mean(), steps * dt

print("\nhold: isolated latch at T (mean time to fall quiet, or fraction still engaged at the horizon)")
fit = []
for k in (10, 20, 30, 40, 50):
    m, frac, hor = dwell(k)
    print(f"  k {k:3d} (k dV1/T = {k * dV1 / T:5.2f}): mean dwell {m if m is None else round(m, 1)} tu; engaged at {hor:.0f} tu: {frac:.3f}")
    if m is not None:
        fit.append((k * dV1 / T, np.log(m)))
if len(fit) >= 2:
    b, a0 = np.polyfit(*zip(*fit), 1)
    print(f"  Arrhenius fit ln(dwell) = {a0:.2f} + {b:.2f} (k dV1/T)  [Kramers slope 1]")
    for H in (100, 1000):
        print(f"  dwell >= {H} tu needs k dV1/T >= {(np.log(H) - a0) / b:.2f}, i.e. k >= {(np.log(H) - a0) / b * T / dV1:.0f}")

# input currents from the sensory layer under the clamp, untrained and after supervised A6 training
init_ph = float(sys.argv[1]) if len(sys.argv) > 1 else W1_BODY["init_ph"]
print(f"\ninput currents |I_h| = |sum_j C_hj w_j| from P under a W1 presentation (8 organisms, init_ph {init_ph})")

# ideal formed keys (the CRM limit): a register's key row is conj(exp(i cue)) at the W1 key norm 4 init_ph
rng0 = np.random.default_rng(3)
w0 = make_bandit_world(101)
ideal_m, ideal_u = [], []
for c in range(24):
    key = np.conj(np.exp(1j * w0.cue_codes[c]))
    key = key * (4 * W1_BODY["init_ph"] / np.linalg.norm(key))
    for d in range(24):
        x, m = w0.present(d, rng0, 16)
        wP = np.where(m, 2.05 * np.exp(1j * x), np.exp(1j * rng0.uniform(-np.pi, np.pi, x.shape)))
        (ideal_m if d == c else ideal_u).extend(np.abs(wP @ key))
ideal_m, ideal_u = np.array(ideal_m), np.array(ideal_u)
print(f"  ideal formed key, own cue: median {np.median(ideal_m):.3f} q01 {np.percentile(ideal_m, 1):.3f} | other cues:"
      f" median {np.median(ideal_u):.3f} q99 {np.percentile(ideal_u, 99):.3f} | selectivity q01/q99 = "
      f"{np.percentile(ideal_m, 1) / np.percentile(ideal_u, 99):.2f}")

untrained, matched, unmatched = [], [], []
for seed in range(101, 109):
    world = make_bandit_world(seed)
    org = Organism.grow(Body(**{**W1_BODY, "init_ph": init_ph}), [seed, 101], [seed, 202, 0])
    rng = np.random.default_rng([seed, 5])

    def currents(o, cue_id, units):
        x, m = world.present(cue_id, rng, 8)
        w, _ = langevin(init_state(rng, 8, o.N), o, rng, 300, x, m)
        return np.abs(w[:, P] @ o.C[np.ix_(units, np.arange(16))].T).ravel()

    hidden = np.arange(32, 64)
    for c in world.cues("A"):
        untrained.extend(currents(org, c, hidden))
    sc = MinimalScaffold(organism=org, codes=world.action_codes, hard_gate=True)
    train(sc, world, world.cues("A"), 24, np.random.default_rng([seed, 7]))
    full = np.ones(16, dtype=bool)
    reg_of = {c: sc.find_or_assign_register(world.cue_codes[c], full, learn=False) for c in world.cues("A")}
    size = org.body.n_hidden // org.body.modules
    for c, r in reg_of.items():
        units = np.arange(32 + r * size, 32 + (r + 1) * size)
        matched.extend(currents(sc.organism, c, units))
        for c2 in world.cues("A"):
            if reg_of[c2] != r:
                unmatched.extend(currents(sc.organism, c2, units))
for name, v in (("untrained (any register, any cue)", untrained), ("trained register, its own cue", matched),
                ("trained register, another trained cue", unmatched)):
    v = np.array(v)
    print(f"  {name:40s} median {np.median(v):6.3f}  q01 {np.percentile(v, 1):6.3f}  q99 {np.percentile(v, 99):6.3f}")
k_false = np.percentile(untrained, 99) / h_on1
k_false_trained = np.percentile(unmatched, 99) / h_on1
k_write = np.percentile(matched, 1) / h_on1
print(f"\nno false write (untrained keys, q99): k > {k_false:.1f};  (trained registers, other cues, q99): k > {k_false_trained:.1f}")
print(f"write (own cue, q01): k < {k_write:.1f}")
lo = max(k_coexist, k_false, k_false_trained)
hi = min(k_erase, k_write)
print(f"\nDERIVED WINDOW at lam {lam}, T {T}, quench {q}: {lo:.1f} <= k < {hi:.1f}" + ("" if lo < hi else "  (EMPTY)"))
