"""d340's preregistered comparison (DESIGN 11.115): FG under the active-set simulation ("reduced", FGsr) against d335's
exact FG on the same development workloads. The active-set simulation is ADOPTED for development runs if
  K = 8 (105, 106, 111, 112): FGsr >= 0.85 on at least 3 of 4 and its mean within 0.03 of FG's (0.977);
  stage 2's world (105-108): FGsr >= 0.85 on at least 3 of 4, mean within 0.03 of FG's, P/Q >= 0.95 on every seed;
  the Gate (101-104): R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55.
It is not adopted for claims by this test (a claim states its simulation in its preregistration).
usage: python3 check_d340.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
ref = os.path.join(here, "..", "d335_home", "results")
KS, WS, GS = [105, 106, 111, 112], [105, 106, 107, 108], [101, 102, 103, 104]
CTRL = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")
k_fg = np.array([json.load(open(os.path.join(ref, "kworld", f"FG_K8_{s}.json")))["eval"]["target"] for s in KS])
k_sr = [json.load(open(os.path.join(rdir, "kworld", f"FGsr_K8_{s}.json"))) for s in KS]
w_fg = np.array([json.load(open(os.path.join(ref, "world", f"FG_{s}.json")))["eval"]["target"] for s in WS])
w_sr = [json.load(open(os.path.join(rdir, "world", f"FGsr_{s}.json"))) for s in WS]
kt = np.array([r["eval"]["target"] for r in k_sr])
wt = np.array([r["eval"]["target"] for r in w_sr])
pq = np.array([r["eval"]["context"] for r in w_sr])
R = {(p, s): json.load(open(os.path.join(rdir, "gate", f"FGsr_R64_W64_{p}_{s}.json"))) for p in ("life", "controls") for s in GS}
rungs = {s: gate.seed_rungs(R, s) for s in GS}
count = lambda k: sum(bool(rungs[s].get(k, False)) for s in GS)
ab = min(R[("life", s)]["A_after_B"] for s in GS)
hop = min(R[("life", s)]["chain_in_life_hop"] for s in GS)
ctrl = max(R[("controls", s)][k] for s in GS for k in CTRL)
print("K = 8   FG " + " ".join(f"{x:.3f}" for x in k_fg) + f" (mean {k_fg.mean():.3f});  FGsr " + " ".join(f"{x:.3f}" for x in kt)
      + f" (mean {kt.mean():.3f}); seconds per run FGsr " + " ".join(f"{r['seconds']:.0f}" for r in k_sr))
print("world   FG " + " ".join(f"{x:.3f}" for x in w_fg) + f" (mean {w_fg.mean():.3f});  FGsr " + " ".join(f"{x:.3f}" for x in wt)
      + f" (mean {wt.mean():.3f}); P/Q min {pq.min():.3f}")
print(f"Gate    FGsr R1-R5 {[count(k) for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/4, A after B min {ab:.3f}, hops min {hop:.3f}, "
      f"largest control {ctrl:.3f}")
lines = {
    "K = 8 >= 0.85 on 3/4, mean within 0.03": int(np.sum(kt >= 0.85)) >= 3 and abs(kt.mean() - k_fg.mean()) <= 0.03,
    "world >= 0.85 on 3/4, mean within 0.03, P/Q >= 0.95": int(np.sum(wt >= 0.85)) >= 3 and abs(wt.mean() - w_fg.mean()) <= 0.03
        and bool(np.all(pq >= 0.95)),
    "Gate R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55":
        all(count(k) == 4 for k in ("R1", "R2", "R3", "R4")) and count("R5") >= 3 and ab >= 0.98 and hop >= 0.85 and ctrl <= 0.55,
}
for k, v in lines.items():
    print(f"  {k}: {'yes' if v else 'NO'}")
print("ACTIVE-SET SIMULATION " + ("ADOPTED for development runs" if all(lines.values()) else "NOT adopted"))
