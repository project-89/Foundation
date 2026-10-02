#!/usr/bin/env python3
"""Pre-registered analysis of the v0.8 run (criteria frozen in PREREG_V08.md).
Gate rungs and generalization cells: W1's analyze_w1 unchanged (R2, R4, R5, R6 need all seeds; GEN_G1/GEN_G2 >= 4/5).
Candidate-only, each >= 4 of 5 seeds:
  CONSOLIDATION_EFFICACY_Gk   held-out >= 0.40 and >= max(v08-no-replay, v08-random-replay) + 0.15   (RELATIVE ONLY:
                              a pass says replay helps over this organism's own no/random-replay controls, nothing more)
  BEATS_EQUAL_STORAGE_Gk      held-out >= 0.40 and >= kv-equal-bytes + 0.15
  GEN_G2_BEATS_DIGITAL_GUARDED  G2 held-out >= 0.40 AND >= max(KV, reservoir) + 0.15  (W1's unguarded token is reported
                              but not cited: digital baselines score below chance on G2, so the unguarded form is an
                              artifact -- v0.7 Review P1)
  V08_IMPROVES_G1             candidate G1 held-out >= v07-two-system's + 0.05 (same seed)
  V08_IMPROVES_RETENTION      candidate A_after_B >= v07-two-system's + 0.05 (same seed)
  ARCHIVE_DISCONNECTED        every candidate-native job (all 5 seeds)
Secondary (>= 4/5): PROTO_IMPROVES_G2  v08-proto G2 held-out >= candidate's + 0.05."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import analyze_w1 as AW  # noqa: E402
CAND = "v08-candidate"


def analyze(d):
    AW.CAND = CAND
    arms = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    per = []
    for s in seeds:
        c = I[(CAND, "native", s)]; v7 = I.get(("v07-two-system", "native", s)); pr = I.get(("v08-proto", "native", s))
        p = {"seed": s, "archive_disconnected_identical": c.get("archive_disconnected_identical")}
        for g in ("G1", "G2"):
            h = c[g]["test_after"]
            ctrl = [I[(a, "native", s)][g]["test_after"] for a in ("v08-no-replay", "v08-random-replay") if (a, "native", s) in I]
            kv = I[("kv-equal-bytes", "native", s)][g]["test_after"]
            res = I[("reservoir", "native", s)][g]["test_after"]
            p[f"{g}_heldout"], p[f"{g}_best_replay_control"], p[f"{g}_kv"], p[f"{g}_reservoir"] = h, max(ctrl), kv, res
            p[f"CONSOLIDATION_EFFICACY_{g}"] = h >= 0.40 and h >= max(ctrl) + 0.15
            p[f"BEATS_EQUAL_STORAGE_{g}"] = h >= 0.40 and h >= kv + 0.15
        p["GEN_G2_BEATS_DIGITAL_GUARDED"] = c["G2"]["test_after"] >= 0.40 and c["G2"]["test_after"] >= max(p["G2_kv"], p["G2_reservoir"]) + 0.15
        p["V08_IMPROVES_G1"] = c["G1"]["test_after"] >= v7["G1"]["test_after"] + 0.05
        p["V08_IMPROVES_RETENTION"] = c["bandit"]["A_after_B"] >= v7["bandit"]["A_after_B"] + 0.05
        p["v07_G1"], p["v07_A_after_B"], p["A_after_B"] = v7["G1"]["test_after"], v7["bandit"]["A_after_B"], c["bandit"]["A_after_B"]
        p["PROTO_IMPROVES_G2"] = pr is not None and pr["G2"]["test_after"] >= c["G2"]["test_after"] + 0.05
        p["proto_G2"] = pr["G2"]["test_after"] if pr else None
        per.append(p)
    extra = {"per_seed": per}
    for k in ("CONSOLIDATION_EFFICACY_G1", "CONSOLIDATION_EFFICACY_G2", "BEATS_EQUAL_STORAGE_G1", "BEATS_EQUAL_STORAGE_G2",
              "GEN_G2_BEATS_DIGITAL_GUARDED", "V08_IMPROVES_G1", "V08_IMPROVES_RETENTION", "PROTO_IMPROVES_G2"):
        n = int(sum(bool(p[k]) for p in per)); extra[f"{k}_seeds"] = n; extra[k] = n >= 4
    extra["ARCHIVE_DISCONNECTED"] = all(p["archive_disconnected_identical"] is True for p in per)
    return arms, extra


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--result", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    arms, extra = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in arms.items()}
    print(json.dumps({"v08": {k: v for k, v in extra.items() if k != "per_seed"}, "candidate_rungs": summary.get(CAND)}, indent=1, sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v08": extra, "summary": summary, "arms": arms}, open(a.out, "w"), indent=1, sort_keys=True, default=str)


if __name__ == "__main__":
    main()
