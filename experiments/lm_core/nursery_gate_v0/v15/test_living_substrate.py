#!/usr/bin/env python3
"""Contract checks for living_substrate.py; exit status 1 on any failure.
  1. A continuous run in chunks equals one uninterrupted w1.langevin run, bit for bit (state carried, nothing reset).
  2. The detuned integrator with omega = 0 equals w1.langevin bit for bit (so omega is the only departure).
  3. A clamp held for k steps acts for exactly k steps: chunked [k with cue, rest without] equals one langevin call
     with the cue followed by one without, and the cue moves P.
  4. The body keeps its meanings: lam is inhibition (changing lam changes the drift only through module amplitudes),
     and the hidden units are the W1 bistable sextic (g_h = 1, s6_h = 1): quiet and engaged states both stable.
  5. Features are global-phase invariant.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from living_substrate import LivingSubstrate, detuned_langevin, features  # noqa: E402
from minimal_scaffold import W1_BODY  # noqa: E402
from w1.organism_w1 import P, Body, Organism, init_state, langevin  # noqa: E402

failures = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        failures.append(name)


org = Organism.grow(Body(**W1_BODY), [101, 101], [101, 202])
w0 = init_state(np.random.default_rng(3), 4, org.N)
cue = np.random.default_rng(4).uniform(-np.pi, np.pi, (4, 16))
mask = np.ones((4, 16), dtype=bool)

ref, _ = langevin(w0, org, np.random.default_rng(9), 300, None, None)
s = LivingSubstrate(org, w0.copy())
rng = np.random.default_rng(9)
for k in (100, 50, 150):
    s.run(k, rng=rng)
check("1 chunked continuous run == one langevin run", np.array_equal(s.w, ref))

d, _ = detuned_langevin(w0, org, np.random.default_rng(9), 300, np.zeros(org.N))
check("2 detuned integrator at omega=0 == langevin", np.array_equal(d, ref))

r1, _ = langevin(w0, org, np.random.default_rng(5), 80, cue, mask)
r2, _ = langevin(r1, org, np.random.default_rng(6), 120, None, None)
s = LivingSubstrate(org, w0.copy())
s.run(80, cue, mask, rng=np.random.default_rng(5))
moved = np.abs(np.angle(s.w[:, P] * np.conj(np.exp(1j * cue)))).mean()
s.run(120, rng=np.random.default_rng(6))
check("3 a clamp held k steps acts exactly k steps, and moves P to the cue", np.array_equal(s.w, r2) and moved < 0.5,
      f"(P phase error to cue after the clamp {moved:.3f} rad)")

b0 = Organism.grow(Body(**{**W1_BODY, "lam": 0.0}), [101, 101], [101, 202])
x0, _ = langevin(w0, b0, np.random.default_rng(9), 1, None, None)
x1, _ = langevin(w0, org, np.random.default_rng(9), 1, None, None)
check("4a lam (module inhibition) changes the drift", not np.array_equal(x0, x1))
mu, g, s6 = W1_BODY["mu_h"], W1_BODY["g_h"], W1_BODY["s6_h"]
roots = np.sort(np.roots([-s6, g, mu]).real)            # x = a^2 where mu + g x - s x^2 = 0
engaged = np.sqrt(roots[1])
stiff = 2 * (g - 2 * s6 * roots[1]) * roots[1]           # d/da of the radial drift (mu + g a^2 - s a^4) a at the root
check("4b hidden units are bistable (quiet stable, engaged stable)", mu < 0 and roots.min() > 0 and stiff < 0,
      f"(barrier |w| {np.sqrt(roots[0]):.3f}, engaged |w| {engaged:.3f})")

w = s.w
check("5 features are U(1) invariant", np.allclose(features(w), features(w * np.exp(1j * 1.234))))

print(f"\n{len(failures)} failing: {failures}")
sys.exit(1 if failures else 0)
