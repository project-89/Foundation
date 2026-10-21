#!/usr/bin/env python3
"""Why lock-in EP failed in d239 (DESIGN 11.21 result): the bandwidth of the L response to the EP nudge.

The EP nudge is a weak drive on L, (nu/16) exp(i target), and L units are supercritical oscillators (mu_io 1, amplitude
~1): the nudge turns their phases against the pull of the engaged register's output bonds. The L response therefore
relaxes at the phase stiffness |h_L| / a, not at mu_io. Measured here: organisms trained by the living arm on memorize A
(seed's own d237 stream), a cue clamped with its register engaged, a batch of copies settled 1000 steps, then the
nudge switched from -nu to +nu; the response is the projection of L on the target code, Re <w_L, exp(i target)>,
averaged over the batch, normalized by its steady-state change. Reported: the 63% rise time tau, and, for a first-order
response with that tau, the fraction of the steady contrast that d239's lock-in windows (periodic regime, half-period
200, last 50 recorded) and sequential EP (two 800-step windows, last 200 recorded) capture.
usage: derive_lockin_bandwidth.py [--seeds 101,102]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from w1.organism_w1 import L, langevin  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d239_lockin", "bandwidth.json")


def response(sc, world, cue, batch=64, settle=1000, steps=1600, every=10, seed=0):
    org = sc.organism
    rng = np.random.default_rng([seed, 5])
    x, m = world.present(cue, rng, 1)
    xs, ms = np.repeat(x, batch, 0), np.repeat(m, batch, 0)
    reg = sc.find_or_assign_register(x[0], m[0], learn=False)
    mu = sc.engage(reg)
    tgt = np.repeat(world.action_codes[world.rule[cue]][None, :], batch, 0)
    w0 = np.zeros((batch, org.N), complex) + 0.3 * np.exp(1j * rng.uniform(-np.pi, np.pi, (batch, org.N)))
    w, _ = langevin(w0, org, rng, settle, xs, ms, tgt, -sc.nu, burn_in=settle, samples=0, mu_extra=mu)
    _, rec = langevin(w, org, rng, steps, xs, ms, tgt, +sc.nu, burn_in=0, samples=1, stride=every, mu_extra=mu)
    proj = np.real(np.sum(rec[:, :, L] * np.exp(-1j * tgt[None]), axis=2)).mean(axis=1)   # (steps/every,)
    return proj


def fractions(tau, H=200, rec=50, window=800, record=200):
    """Fractions of the steady contrast captured for a first-order response with time constant tau (steps).
    Lock-in, periodic regime with half-period H: each half starts at -tanh(H / 2 tau) and records its last rec steps.
    Sequential EP: the +nu window starts from the free state (0), the -nu window from the end of the +nu window; each
    records its last `record` steps."""
    if not tau:
        return None, None
    t_li = np.arange(H - rec + 1, H + 1)
    li = float(np.mean(1 - (1 + np.tanh(H / (2 * tau))) * np.exp(-t_li / tau)))
    t_sq = np.arange(window - record + 1, window + 1)
    plus = 1 - np.exp(-t_sq / tau)
    end = 1 - np.exp(-window / tau)
    minus = -1 + (1 + end) * np.exp(-t_sq / tau)
    seq = float(np.mean(plus - minus) / 2)
    return li, seq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102")
    a = ap.parse_args()
    out = {}
    for s in [int(v) for v in a.seeds.split(",")]:
        world = T.make_bandit_world(s)
        sc = T.make(s, "living", world)
        T.train(sc, world, world.cues("A"), T.CFG["per_cue"], np.random.default_rng([s, 7]))
        rows = []
        for c in world.cues("A"):
            p = response(sc, world, c, seed=s * 100 + int(c))
            base, top = p[:3].mean(), p[-20:].mean()
            f = (p - base) / (top - base) if abs(top - base) > 1e-9 else np.full_like(p, np.nan)
            t = np.arange(1, len(p) + 1) * 10
            rise = int(t[np.argmax(f >= 1 - np.exp(-1))]) if np.any(f >= 1 - np.exp(-1)) else None
            li, seq = fractions(rise)
            rows.append({"cue": int(c), "swing": float(top - base), "rise_steps": rise, "lockin_fraction": li,
                         "sequential_fraction": seq})
            print(f"seed {s} cue {c}: swing {top - base:+.3f} rise(63%) {rise} steps; lock-in captures {li:+.2f}, "
                  f"sequential {seq:+.2f} of the steady contrast", flush=True)
        out[s] = rows
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=1)
    allr = [r for rows in out.values() for r in rows]
    print("median rise", np.median([r["rise_steps"] for r in allr if r["rise_steps"]]), "steps; lock-in",
          round(float(np.median([r["lockin_fraction"] for r in allr])), 2), "sequential",
          round(float(np.median([r["sequential_fraction"] for r in allr])), 2))


if __name__ == "__main__":
    main()
