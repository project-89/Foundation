#!/usr/bin/env python3
"""d294 scoring (DESIGN 11.72), written before any fresh-seed run.

The arm: the full physical stack: physical selection (decoupled gap before every competition, encoding feedback 0),
Hebbian-trace keys, race-decided familiarity, maturity from the trace, lit writes, collision test "accept"; T1 timing
(gap 50, race 200). The control: the Hebbian organism with computed familiarity, count maturity, routed writes and the
median collision test (d284's T1 runs), same timing, same seeds.

  claims   the preregistered claim on fresh seeds 297-304:
             C1  arm accuracy on A96 at 448 registers >= 0.90                         on >= 7 of 8 seeds
             C2  the arm's shuffled-reward null <= 0.35                              on >= 7 of 8 seeds
             C3  arm accuracy - its null >= 0.50 (same seed)                          on >= 7 of 8 seeds
             C4  PARITY: mean over the 8 seeds of (arm - control, same seed) >= -0.02
             C5  the Gate's life with the same stack (64 registers, width 64, same timing): R1, R2, R3 and R4 each pass
                 on >= 7 of 8 seeds (gate.seed_rungs, the frozen criteria)
           PASS iff C1-C5 all hold. Descriptive only (not part of the claim): registers in use, merges, refiles, R5.
  report   every result file present.
usage: score_d294.py claims|report"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.run_experiments import load_results  # noqa: E402

RESULTS = os.path.join(HERE, "..", "d280_selection_scale", "results")
GATE_RESULTS = os.path.join(HERE, "results")
ARM = "physical-decoupled-every-fb0-hebb-t50.200.800.800.200.4.200-frace-mtrace-wlit-ctaccept"
CONTROL = "physical-decoupled-every-fb0-hebb-t50.200.800.800.200.4.200"
FRESH = tuple(range(297, 305))
C1, C2, C3, C4, NEED = 0.90, 0.35, 0.50, -0.02, 7


def load(name):
    path = os.path.join(RESULTS, f"train_{name}.json")
    return json.load(open(path)) if os.path.exists(path) else None


def acc_of(d):
    return d["acc"] if d and "acc" in d else None


def claims():
    lines = [f"d294 claims (DESIGN 11.72, preregistered): {ARM} against {CONTROL}, A96, 448 registers, width 64, "
             f"fresh seeds {FRESH[0]}-{FRESH[-1]}; plus the Gate's R1-R4 at 64 registers"]
    c1 = c2 = c3 = 0
    diffs = []
    fmt = lambda x: "missing" if x is None else f"{x:.3f}"
    for s in FRESH:
        a, z, c = load(f"{ARM}_A96_{s}"), load(f"{ARM}_shuffled_A96_{s}"), load(f"{CONTROL}_A96_{s}")
        acc, null, ctrl = acc_of(a), acc_of(z), acc_of(c)
        c1 += acc is not None and acc >= C1
        c2 += null is not None and null <= C2
        c3 += acc is not None and null is not None and acc - null >= C3
        if acc is not None and ctrl is not None:
            diffs.append(acc - ctrl)
        extra = ""
        if a:
            st = a["stats"]
            extra += f"  | arm: in use {a['in_use']} merges {st.get('merges', 0)} refiles {st.get('eg_refiled', 0)}"
        if c:
            st = c["stats"]
            extra += f"  | control: in use {c['in_use']} merges {st.get('merges', 0)} refiles {st.get('eg_refiled', 0)}"
        lines.append(f"  seed {s}: arm {fmt(acc)}  null {fmt(null)}  control {fmt(ctrl)}{extra}")
    mean_diff = float(np.mean(diffs)) if len(diffs) == len(FRESH) else None
    c4 = mean_diff is not None and mean_diff >= C4
    R = load_results(GATE_RESULTS, "full_stack")
    rungs = {r: 0 for r in ("R1", "R2", "R3", "R4", "R5")}
    for s in FRESH:
        sr = gate.seed_rungs(R, s)
        for r in rungs:
            rungs[r] += bool(sr.get(r, False))
    c5 = all(rungs[r] >= NEED for r in ("R1", "R2", "R3", "R4"))
    verdict = c1 >= NEED and c2 >= NEED and c3 >= NEED and c4 and c5
    lines.append(f"  C1 acc >= {C1}: {c1}/8   C2 null <= {C2}: {c2}/8   C3 acc - null >= {C3}: {c3}/8   "
                 f"C4 mean(arm - control) {'missing' if mean_diff is None else f'{mean_diff:+.4f}'} >= {C4}: "
                 f"{'yes' if c4 else 'no'}")
    lines.append(f"  C5 Gate: R1 {rungs['R1']}/8  R2 {rungs['R2']}/8  R3 {rungs['R3']}/8  R4 {rungs['R4']}/8 "
                 f"(each >= {NEED}): {'yes' if c5 else 'no'}   (descriptive: R5 {rungs['R5']}/8)")
    lines.append(f"  CLAIM {'PASSES' if verdict else 'FAILS'}")
    open(os.path.join(GATE_RESULTS, "claims_d294.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


def report():
    for path in sorted(glob.glob(os.path.join(RESULTS, "train_*A96_29[7-9].json")) +
                       glob.glob(os.path.join(RESULTS, "train_*A96_30[0-4].json"))):
        d = json.load(open(path))
        st = d["stats"]
        print(f"{os.path.basename(path)[6:-5]:<96} acc {d.get('acc', float('nan')):.3f}  in use {d['in_use']}  "
              f"merges {st.get('merges', 0)}  refiles {st.get('eg_refiled', 0)}  {d['train_seconds'] / 3600:.2f} h")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=("claims", "report"))
    a = p.parse_args()
    os.makedirs(GATE_RESULTS, exist_ok=True)
    claims() if a.cmd == "claims" else report()
