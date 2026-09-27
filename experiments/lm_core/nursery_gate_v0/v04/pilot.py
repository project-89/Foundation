#!/usr/bin/env python3
"""DEVELOPMENT pilot for organism v0.4 (unregistered, creditless). Dev seeds 101-102 only; registered seeds
(1-5) are never touched.

v1 of this pilot (grid nu x eta, rigid modules with intra-module seed 1.0) was aborted after 8 runs:
pilot_v1_aborted.log. The oracle-address arm, with perfect A/B segregation, sat at chance (A 0.27-0.31). A
rigidly locked module moves as ONE meta-oscillator, and the MOUTH decoder ignores global phase, so a rigid
module can drive only one output pattern. With 3 cues per module needing 3 outcomes, the ceiling is 1/3. v2
therefore adds the intra-module seed as a design dimension.

Rule for v2, fixed before it ran. Score = mean over dev seeds of (A after A + B after B + A after B) / 3 for
the native learner, full R1-R4 schedule, 96 episodes per cue, eta 0.05 (at nu 0.1, eta 0.15 was no better in
v1).
  Stage 1: choose (intra_init, nu) in {1.0, 0.2, 0.0} x {0.1, 0.3, 1.0} by the 'gated' arm's score. The
           oracle-address arm runs on the same grid for information only.
  Stage 2: at the stage-1 choice, choose (eta_clr, r_clr) in {0.005, 0.02} x {6, 12} by the 'gated-clr' score.
init_scale 0.1 is inherited from the v0.3 pilot. The chosen values are frozen into research_manifest_v04.json.
"""
import itertools
import json
import multiprocessing as mp
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))

from gate import run_job  # noqa: E402

SEEDS = (101, 102)
PER_CUE = 96


def score(rows, arm, key):
    rs = [r for r in rows if r["arm"] == arm and key(r["op"])]
    return sum((r["A_after_A"] + r["B_after_B"] + r["A_after_B"]) / 3 for r in rs) / len(rs)


def run(jobs):
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            print(json.dumps({"arm": row["arm"], "seed": row["seed"], "op": row["op"], "A": row["A_after_A"],
                              "B": row["B_after_B"], "AB": row["A_after_B"], "secs": secs}), flush=True)
    return rows


def main(out):
    base = {"eta_clr": 0.02, "r_clr": 6.0, "init_scale": 0.1, "eta": 0.05}
    grid1 = [dict(base, intra_init=ii, nu=nu) for ii, nu in itertools.product((1.0, 0.2, 0.0), (0.1, 0.3, 1.0))]
    rows1 = run([(arm, "native", s, op, PER_CUE) for op in grid1 for arm in ("gated", "oracle-address")
                 for s in SEEDS])
    s1 = {(op["intra_init"], op["nu"]): score(rows1, "gated", lambda o, op=op: o == op) for op in grid1}
    ii, nu = max(s1, key=s1.get)
    eta = 0.05
    grid2 = [dict(base, intra_init=ii, nu=nu, eta_clr=ec, r_clr=rc) for ec, rc in itertools.product((0.005, 0.02), (6.0, 12.0))]
    rows2 = run([("gated-clr", "native", s, op, PER_CUE) for op in grid2 for s in SEEDS])
    s2 = {(op["eta_clr"], op["r_clr"]): score(rows2, "gated-clr", lambda o, op=op: o == op) for op in grid2}
    ec, rc = max(s2, key=s2.get)
    oracle = {(op["intra_init"], op["nu"]): score(rows1, "oracle-address", lambda o, op=op: o == op) for op in grid1}
    sel = {"intra_init": ii, "nu": nu, "eta": eta, "eta_clr": ec, "r_clr": rc, "init_scale": 0.1,
           "stage1_scores": {f"intra={k[0]},nu={k[1]}": round(v, 4) for k, v in s1.items()},
           "stage1_oracle_scores_info_only": {f"intra={k[0]},nu={k[1]}": round(v, 4) for k, v in oracle.items()},
           "stage2_scores": {f"eta_clr={k[0]},r_clr={k[1]}": round(v, 4) for k, v in s2.items()}}
    print(json.dumps(sel, indent=1))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"selection": sel, "rows": rows1 + rows2}, open(out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main(sys.argv[1])
