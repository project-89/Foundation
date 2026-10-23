#!/usr/bin/env python3
"""Check (DESIGN 11.52): the compiled step loop (fast_kernel.py) against FastSubstrate's numpy loop, from the same
state with the same generator: lit-only and body inhibition, the exponential and the explicit inhibition step, a
fixed field (the EP windows), cue and mask, the L nudge, mu_extra, records across noise chunks, batch 1 and 2.
The two loops sum the coupling products in different orders, so they differ at the 1e-15 level, and a close race
between registers amplifies that difference (measured: about 50 per time unit at 448 registers, from 1e-15 to O(1)
in a time unit). Two conditions, on the state recorded every step for 1100 steps:
- SHORT: over the first 50 steps every state agrees to 1e-12;
- SMOOTH: the difference never jumps more than 10x in one step once above 1e-13 (amplification by the dynamics
  grows it about 1.6x a step; a mistake in the loop shows as a jump).
usage: [NURSERY_WIDTH=64] check_fast_kernel.py [R ...]"""

from __future__ import annotations

import os
import sys

import numpy as np

import test_minimal_scaffold as T
from w1 import organism_w1 as ow
from w1.organism_w1 import N_P
from world1 import make_bandit_world

SHORT, SHORT_TOL, JUMP, FLOOR = 50, 1e-12, 10.0, 1e-13


def organism(variant, R):
    T.BODY_EXTRA.clear()
    T.BODY_EXTRA.update(n_hidden=2 * R, modules=R)
    world = make_bandit_world(101, n_ladder_max=96)
    sc = T.make(101, variant, world, 24)
    rng = np.random.default_rng(5)
    org = sc.organism
    C = org.C.copy()                                          # give the registers learned-looking couplings
    noise = 0.3 * (rng.standard_normal(C.shape) + 1j * rng.standard_normal(C.shape))
    org.C = ow.v05.project(np.where(org.mask, C + noise, C), org.mask, org.body.hermitian, org.phys.entry_cap)
    return sc, world


def compare(sub, steps, B, record_every=0, **kw):
    """Both loops from one state and one generator. Returns (short-horizon max diff, largest one-step jump of the
    diff once above FLOOR, final diff, the caller's record count): the caller's records are compared too (shape and
    values against the every-step trace)."""
    rng0 = np.random.default_rng(11)
    w0 = 0.6 * (rng0.standard_normal((B, sub.organism.N)) + 1j * rng0.standard_normal((B, sub.organism.N)))
    out, asked = [], []
    for kernel in (False, True):
        sub.kernel = kernel
        sub.w = w0.copy()
        out.append(sub.run(steps, rng=np.random.default_rng(12), record_every=1, **kw))
        if record_every:
            sub.w = w0.copy()
            asked.append(sub.run(steps, rng=np.random.default_rng(12), record_every=record_every, **kw))
    sub.kernel = False
    d = np.abs(out[0] - out[1]).reshape(steps, -1).max(axis=1)
    jump = max([d[t + 1] / d[t] for t in range(steps - 1) if d[t] > FLOOR] or [1.0])
    n_rec = 0
    if record_every:
        assert asked[0].shape == asked[1].shape == (steps // record_every,) + w0.shape, (asked[0].shape, asked[1].shape)
        assert np.array_equal(asked[1], out[1][record_every - 1::record_every]), "kernel records misplaced"
        n_rec = asked[0].shape[0]
    return float(d[:SHORT].max()), float(jump), float(d[-1]), n_rec


def main():
    Rs = [int(x) for x in sys.argv[1:]] or [16, 64]
    worst_short, worst_jump = 0.0, 0.0

    def line(R, variant, exp_inh, name, B, res):
        nonlocal worst_short, worst_jump
        short, jump, final, n_rec = res
        worst_short, worst_jump = max(worst_short, short), max(worst_jump, jump)
        print(f"R{R:<4d} width {N_P:<3d} {variant[-6:]:6s} exp_inh {exp_inh!s:5s} {name:24s} B{B} records {n_rec:3d}  "
              f"first {SHORT} steps {short:.1e}  largest one-step jump x{jump:.2f}  at the end {final:.1e}", flush=True)

    for R in Rs:
        for variant in ("lv-resC-cal-L4-MV583-FEMSGIW", "lv-resC-cal-L4-MV583-FEMSGF"):
            sc, world = organism(variant, R)
            sub = sc.sub
            noisy, mask = world.present(3, np.random.default_rng(2), 2)
            mu_x = np.zeros(sc.organism.N)
            mu_x[sc._registers()[1]] -= 4.0
            target = world.action_codes[1][None, :].repeat(2, axis=0)
            cases = {
                "free": dict(),
                "cue": dict(cue=noisy[:1], cue_mask=mask[:1]),
                "cue+nudge+mu, records": dict(cue=noisy[:1], cue_mask=mask[:1], target=target[:1], nudge=0.4,
                                              mu_extra=mu_x, record_every=4),
            }
            for exp_inh in (True, False):
                sub.exp_inh = exp_inh
                for name, kw in cases.items():
                    for B in (1, 2):
                        kwb = {k: (np.repeat(v, B, axis=0) if k in ("cue", "cue_mask", "target") else v)
                               for k, v in kw.items()}
                        line(R, variant, exp_inh, name, B, compare(sub, 1100, B, **kwb))
                sub.field = sub.inh_field(sub.w[:1]) if sub.inh == "rect" else None
                if sub.field is not None:
                    line(R, variant, exp_inh, "fixed field (EP window)", 1,
                         compare(sub, 700, 1, cue=noisy[:1], cue_mask=mask[:1], target=target[:1], nudge=-0.4,
                                 record_every=4))
                sub.field = None
    ok = worst_short < SHORT_TOL and worst_jump < JUMP
    print(f"WORST first-{SHORT}-step diff {worst_short:.1e} (< {SHORT_TOL:g}), largest one-step jump "
          f"x{worst_jump:.2f} (< {JUMP:g}): {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    main()
