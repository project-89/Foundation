#!/usr/bin/env python3
"""DESIGN 11.57's preregistered claim for the unified organism (FEMSGIWSR3, U) against FEMSGR3 (the matched null), from
gate_life's job files (bandit), by half of the fresh seeds. Per-seed rung verdicts are gate_life.seed_rungs (the Gate's
frozen criteria); a missing job fails its rung.
  P1  in each half, R1, R2, R3, R4, R6 and A12 each pass on at least 7 of 8 seeds for U;
  P2  in each half, no rung (R1-R6, R6_life, A12, G1, G2) passes on more than one seed fewer for U than for FEMSGR3.
CLAIM SUPPORTED iff P1 and P2 hold.
usage: unified_claims.py --u DIR --null DIR"""

from __future__ import annotations

import argparse

import gate_life as GL

HALVES = (tuple(range(265, 273)), tuple(range(273, 281)))
CORE = ("R1", "R2", "R3", "R4", "R6", "A12")
RUNGS = ("R1", "R2", "R3", "R4", "R5", "R6", "R6_life", "A12", "G1", "G2")


def counts(out_dir, seeds):
    R = GL.load_results(out_dir, "bandit")
    per = {s: GL.seed_rungs(R, s) for s in seeds}
    return {r: sum(bool(per[s].get(r, False)) for s in seeds) for r in RUNGS}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--u", required=True)
    ap.add_argument("--null", required=True)
    a = ap.parse_args()
    p1 = p2 = True
    for seeds in HALVES:
        cu, cn = counts(a.u, seeds), counts(a.null, seeds)
        print(f"seeds {seeds[0]}-{seeds[-1]}:  rung  U  FEMSGR3")
        for r in RUNGS:
            print(f"  {r:8s} {cu[r]}/8  {cn[r]}/8")
        h1 = all(cu[r] >= 7 for r in CORE)
        h2 = all(cu[r] >= cn[r] - 1 for r in RUNGS)
        print(f"  P1 {'holds' if h1 else 'FAILS'}   P2 {'holds' if h2 else 'FAILS'}")
        p1, p2 = p1 and h1, p2 and h2
    print("CLAIM SUPPORTED" if p1 and p2 else "CLAIM NOT SUPPORTED")


if __name__ == "__main__":
    main()
