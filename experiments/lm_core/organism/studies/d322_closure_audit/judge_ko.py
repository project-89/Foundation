"""d322 knock-out readout (DESIGN 11.102; development, no claim). For each arm: the context world on 105-112 judged by
C1's line (targets >= 0.85 on at least 6 of 8) with C2/C3 reported; for the Gate arms on 101-104, C4's lines (R1-R5 on
every seed, A after B >= 0.98, hops >= 0.85) and C5's (controls <= 0.55). The baseline is calibration 15's elig_d5.
usage: python3 judge_ko.py D322_RESULTS CALIB15_RESULTS"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

res, base = sys.argv[1], sys.argv[2]
WSEEDS, GSEEDS = range(105, 113), range(101, 105)
arms = [("elig_d5 (baseline)", os.path.join(base, "calib15world"), "elig_d5", os.path.join(base, "calib15gate"), "elig_d5"),
        ("KO-1 no split", f"{res}/world", "ko1", None, None),
        ("KO-2 no key inheritance", f"{res}/world", "ko2", f"{res}/gate", "ko2"),
        ("KO-3 no recency guard", f"{res}/world", "ko3", f"{res}/gate", "ko3"),
        ("KO-4 no consistency", f"{res}/world", "ko4", f"{res}/gate", "ko4"),
        ("KO-5 context-blind merging", f"{res}/world", "ko5", None, None)]
print("| arm | world targets (min, mean) | >= 0.85 | C1 | nulls max | P/Q min | splits | Gate R1-R5 | A after B min | hops min | controls max | C4 and C5 |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for label, wd, wa, gd, ga in arms:
    W = [json.load(open(f"{wd}/{wa}_{s}.json")) for s in WSEEDS if os.path.exists(f"{wd}/{wa}_{s}.json")]
    if not W:
        print(f"| {label} | not run yet |")
        continue
    t = np.array([r["eval"]["target"] for r in W])
    nulls = max(max(r["shuffled"]["target"], r["frozen"]["target"]) for r in W) if W else float("nan")
    pq = min(r["eval"]["context"] for r in W) if W else float("nan")
    splits = [r["splits"] for r in W]
    n85 = int(np.sum(t >= 0.85))
    world = f"{t.min():.3f}, {t.mean():.3f}" if len(t) else "-"
    c1 = ("holds" if n85 >= 6 else "FAILS") + (f" ({len(t)} seeds)" if len(t) != 8 else "")
    gate_cols = "- | - | - | - | -"
    if gd:
        R = {}
        for s in GSEEDS:
            for part in ("life", "controls"):
                f = f"{gd}/{ga}_R64_W64_{part}_{s}.json"
                if os.path.exists(f):
                    R[(part, s)] = json.load(open(f))
        rungs = {s: gate.seed_rungs(R, s) for s in GSEEDS if ("life", s) in R}
        if rungs:
            per = [sum(bool(rungs[s].get(k, False)) for s in rungs) for k in ("R1", "R2", "R3", "R4", "R5")]
            ab = min(R[("life", s)]["A_after_B"] for s in rungs)
            hop = min(R[("life", s)]["chain_in_life_hop"] for s in rungs)
            ctrl = max(R[("controls", s)][k] for s in rungs if ("controls", s) in R
                       for k in ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule"))
            ok = all(p == len(rungs) for p in per) and ab >= 0.98 and hop >= 0.85 and ctrl <= 0.55
            gate_cols = (f"{'/'.join(map(str, per))} of {len(rungs)} | {ab:.3f} | {hop:.3f} | {ctrl:.3f} | "
                         f"{'hold' if ok else 'FAIL'}")
    print(f"| {label} | {world} | {n85}/{len(t)} | {c1} | {nulls:.3f} | {pq:.3f} | {min(splits)}-{max(splits)} | {gate_cols} |")
