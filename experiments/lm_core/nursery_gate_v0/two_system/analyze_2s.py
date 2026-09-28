#!/usr/bin/env python3
"""Pre-registered analysis of the v0.7 two-system run (criteria frozen in PREREG_2S.md before the registered run).

Per-arm Gate rungs and generalization cells are W1's (../w1/analyze_w1.py, imported unchanged: R2, R4, R5, R6 need all
seeds; GEN_G1 and GEN_G2 need >= 4/5 seeds; the ladder is description). v0.7 adds the claim LM-ARCHIVE-REPLAY's own
falsifiers, for the candidate v07-two-system, each needing >= 4 of 5 seeds:
  CONSOLIDATION_EFFICACY_Gk  candidate held-out >= 0.40, and >= max(v07-no-replay, v07-random-replay held-out) + 0.15
  BEATS_EQUAL_STORAGE_Gk     candidate held-out >= 0.40, and >= kv-equal-bytes held-out + 0.15
  (k = 1, 2. The absolute 0.40 floor is W1's lesson: a comparison arm scoring below chance must not manufacture a pass.
   Held-out combinations never occur in the archive, so exact lookup cannot answer them.)
  ARCHIVE_DISCONNECTED       every candidate-native job reports that emptying the archive left every answer identical
Description only: the replay-arm differences on R2/R4 cells, the arbitration ablation, sleep accept/restore counts.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]

import numpy as np  # noqa: E402

import analyze_w1 as AW  # noqa: E402

CAND = "v07-two-system"


def analyze(d):
    AW.CAND = CAND
    arms = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    extra = {"per_seed": []}
    for s in seeds:
        c = I[(CAND, "native", s)]
        p = {"seed": s, "archive_disconnected_identical": c.get("archive_disconnected_identical")}
        for g in ("G1", "G2"):
            h = c[g]["test_after"]
            ctrl = [I[(a, "native", s)][g]["test_after"] for a in ("v07-no-replay", "v07-random-replay") if (a, "native", s) in I]
            kv = I[("kv-equal-bytes", "native", s)][g]["test_after"] if ("kv-equal-bytes", "native", s) in I else None
            p[f"{g}_heldout"] = h
            p[f"{g}_best_replay_control"] = max(ctrl) if ctrl else None
            p[f"{g}_kv"] = kv
            p[f"CONSOLIDATION_EFFICACY_{g}"] = bool(ctrl) and h >= 0.40 and h >= max(ctrl) + 0.15
            p[f"BEATS_EQUAL_STORAGE_{g}"] = kv is not None and h >= 0.40 and h >= kv + 0.15
        extra["per_seed"].append(p)
    for k in ("CONSOLIDATION_EFFICACY_G1", "CONSOLIDATION_EFFICACY_G2", "BEATS_EQUAL_STORAGE_G1", "BEATS_EQUAL_STORAGE_G2"):
        n = int(sum(p[k] for p in extra["per_seed"]))
        extra[f"{k}_seeds"] = n
        extra[k] = n >= 4
    extra["ARCHIVE_DISCONNECTED"] = all(p["archive_disconnected_identical"] is True for p in extra["per_seed"])
    return arms, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--result", required=True)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    arms, extra = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in arms.items()}
    two = {k: v for k, v in extra.items() if k != "per_seed"}
    print(json.dumps({"two_system": two, "arms": summary}, indent=1, sort_keys=True))
    if a.out:
        with open(a.out, "w") as fh:
            json.dump({"candidate": CAND, "two_system": extra, "summary": summary, "arms": arms}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
