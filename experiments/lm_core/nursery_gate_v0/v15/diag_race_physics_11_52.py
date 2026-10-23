#!/usr/bin/env python3
"""DESIGN 11.52 diagnostic (no rule, dev seed 101): which physical parameter limits the recall race's capacity?
The trained IW organism at 64 registers (A24; pickled by diag_race_11_52.py) recalls each cue (6 recalls per cue, the
frozen evaluation's protocol) with all but the k registers the cue drives hardest quenched in the competitions (as
diag_race_11_52's capacity part), while one parameter of the race is varied in evaluation only:
  q    the between-item clear's depth (11.36 derived 4 for 16 registers under the body's inhibition)
  lam  lit-only inhibition's strength (LAM_STAR 4)
Reported: accuracy, how often the cue's own register wins, how often the winner was lit before the window began.
usage: diag_race_physics_11_52.py [--pkl PATH] [--out DIR]"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import pickle

import numpy as np

import test_minimal_scaffold as T
from physical_filing import VIS
from world1 import make_bandit_world

RECALLS = 6
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d268_race")


def run(sc, w, owner, k, q, lam):
    regs, R = sc._registers(), sc.n_registers
    size = (sc.organism.N - VIS) // R
    carved = [m for m in range(R) if sc.carved[m]]
    orig_c, orig_w, orig_run = sc._compete, sc._winner, sc.sub.run
    keep, won, first = [None], [], []
    st = {"in": False}

    def compete(cue, mask, mu, rng_, first):           # the callers pass first= by keyword
        if sc._evaluating and keep[0] is not None:
            mu = mu.copy()
            for m, u in enumerate(regs):
                if m not in keep[0]:
                    mu[u] -= sc.branch_quench
        st["in"] = sc._evaluating
        try:
            return orig_c(cue, mask, mu, rng_, first)
        finally:
            st["in"] = False

    def run_(steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None, record_every=0):
        if st["in"] and cue is not None and not first:      # the window's first clamped call: who is lit at its start
            A = (np.abs(sc.sub.w[0, VIS:]) ** 2).reshape(R, size).sum(axis=1)
            first.append(set(np.flatnonzero(A > sc.sub.theta).tolist()))
        return orig_run(steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every)

    def winner(rec):
        m = orig_w(rec)
        won.append(m)
        return m

    sc._compete, sc._winner, sc.sub.run = compete, winner, run_
    sc.clear_q, sc.sub.lam_rect = q, lam
    hits = owns = pre = tot = 0
    try:
        for c in w.cues("A24"):
            e_rng, dyn = np.random.default_rng([4242, c]), np.random.default_rng([4243, c])
            noisy, mask = w.present(c, e_rng, RECALLS)
            for r in range(RECALLS):
                km = sorted(carved, key=lambda m: -sc.key_match(noisy[r], mask[r], regs[m]))
                keep[0] = set(km[:k])
                del won[:], first[:]
                a = sc.present(noisy[r], mask[r], learn=False, rng=dyn)[1]
                hits += int(a == w.rule[c])
                owns += int(owner.get(won[-1]) == c)
                pre += int(bool(first) and won[-1] in first[0])
                tot += 1
    finally:
        sc._compete, sc._winner, sc.sub.run = orig_c, orig_w, orig_run
    return {"k": k, "q": q, "lam": lam, "accuracy": hits / tot, "own_wins": owns / tot, "winner_lit_at_start": pre / tot}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pkl", default=os.path.join(OUT, "iw_R64_A24.pkl"))
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    T.BODY_EXTRA.clear()
    T.BODY_EXTRA.update(n_hidden=128, modules=64)
    w = make_bandit_world(101, n_ladder_max=96)
    rows = []
    for k, q, lam in itertools.product((4, 8, 16, 57), (4.0, 8.0), (2.0, 4.0, 8.0)):
        sc, owner = pickle.load(open(a.pkl, "rb"))          # the organism as trained, for every setting
        sc.sub.kernel = True
        r = run(sc, w, owner, k, q, lam)
        rows.append(r)
        print(f"k {k:2d}  q {q:3.0f}  lam {lam:3.0f}: accuracy {r['accuracy']:.2f}  own wins {r['own_wins']:.2f}  "
              f"winner lit at the start {r['winner_lit_at_start']:.2f}", flush=True)
    os.makedirs(a.out, exist_ok=True)
    json.dump(rows, open(os.path.join(a.out, "race_physics.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
