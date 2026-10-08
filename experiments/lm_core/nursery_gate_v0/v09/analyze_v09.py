#!/usr/bin/env python3
"""Pre-registered analysis of the v0.9 run (criteria frozen in PREREG_V09.md).
Gate rungs and generalization cells: W1's analyze_w1 unchanged, with CAND = v09-candidate (R2, R4, R5, R6 need all
seeds; GEN_G1 / GEN_G2 >= 4/5 against the candidate's own frozen and shuffled controls).
Candidate tokens, each >= 4 of 5 seeds (G = held-out test accuracy after training):
  GEN_G2_BEATS_DIGITAL_GUARDED  (PRIMARY) G2 >= 0.40 AND G2 >= max(kv-equal-bytes, reservoir) + 0.15
  V09_BEATS_V06_G2              candidate G2 >= v06-organ G2 + 0.10   (the plain organ beat v0.8 on G2)
  V09_IMPROVES_G2               candidate G2 >= v08-candidate G2 + 0.15
  V09_IMPROVES_A24              candidate ladder A24 >= v08-candidate A24 + 0.10
  CONSOLIDATION_EFFICACY_Gk     Gk >= 0.40 and >= max(v09-no-replay, v09-random-replay) + 0.15   (RELATIVE ONLY)
  BEATS_EQUAL_STORAGE_Gk        Gk >= 0.40 and >= kv-equal-bytes + 0.15
  ARCHIVE_DISCONNECTED          every candidate-native job
Descriptive (no pass/fail): READ_POLICY (candidate vs v09-vote, same body and training), RETENTION (A_after_B vs
v08-candidate), B per seed, revision, and every arm's means."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import analyze_w1 as AW  # noqa: E402
CAND = "v09-candidate"
TOKENS = ("GEN_G2_BEATS_DIGITAL_GUARDED", "V09_BEATS_V06_G2", "V09_IMPROVES_G2", "V09_IMPROVES_A24",
          "CONSOLIDATION_EFFICACY_G1", "CONSOLIDATION_EFFICACY_G2", "BEATS_EQUAL_STORAGE_G1", "BEATS_EQUAL_STORAGE_G2")


def analyze(d):
    AW.CAND = CAND
    arms = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    per = []
    for s in seeds:
        c = I[(CAND, "native", s)]; v8 = I[("v08-candidate", "native", s)]; v6 = I[("v06-organ", "native", s)]
        vote = I.get(("v09-vote", "native", s))
        p = {"seed": s, "archive_disconnected_identical": c.get("archive_disconnected_identical")}
        for g in ("G1", "G2"):
            h = c[g]["test_after"]
            ctrl = max(I[(a, "native", s)][g]["test_after"] for a in ("v09-no-replay", "v09-random-replay"))
            kv, res = I[("kv-equal-bytes", "native", s)][g]["test_after"], I[("reservoir", "native", s)][g]["test_after"]
            p.update({f"{g}": h, f"{g}_replay_ctrl": ctrl, f"{g}_kv": kv, f"{g}_reservoir": res,
                      f"{g}_v08": v8[g]["test_after"], f"{g}_v06": v6[g]["test_after"],
                      f"{g}_vote": vote[g]["test_after"] if vote else None})
            p[f"CONSOLIDATION_EFFICACY_{g}"] = h >= 0.40 and h >= ctrl + 0.15
            p[f"BEATS_EQUAL_STORAGE_{g}"] = h >= 0.40 and h >= kv + 0.15
        p["GEN_G2_BEATS_DIGITAL_GUARDED"] = p["G2"] >= 0.40 and p["G2"] >= max(p["G2_kv"], p["G2_reservoir"]) + 0.15
        p["V09_BEATS_V06_G2"] = p["G2"] >= p["G2_v06"] + 0.10
        p["V09_IMPROVES_G2"] = p["G2"] >= p["G2_v08"] + 0.15
        p["A24"], p["A24_v08"] = c["ladder"]["A24"]["after"], v8["ladder"]["A24"]["after"]
        p["V09_IMPROVES_A24"] = p["A24"] >= p["A24_v08"] + 0.10
        p["A_after_B"], p["A_after_B_v08"] = c["bandit"]["A_after_B"], v8["bandit"]["A_after_B"]
        p["B"], p["revision_new_rule"] = c["bandit"]["B_after_B"], c["bandit"]["revision"]["changed_new_rule_acc"]
        per.append(p)
    extra = {"per_seed": per}
    for k in TOKENS:
        n = int(sum(bool(p[k]) for p in per)); extra[f"{k}_seeds"] = n; extra[k] = n >= 4
    extra["ARCHIVE_DISCONNECTED"] = all(p["archive_disconnected_identical"] is True for p in per)
    mean = lambda k: round(sum(p[k] for p in per if p[k] is not None) / max(1, sum(p[k] is not None for p in per)), 4)
    extra["descriptive"] = {k: mean(k) for k in ("G1", "G2", "G1_vote", "G2_vote", "G2_v06", "G2_v08", "G2_kv",
                                                   "G2_reservoir", "A24", "A24_v08", "A_after_B", "A_after_B_v08", "B",
                                                   "revision_new_rule")}
    return arms, extra


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--result", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    arms, extra = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in arms.items()}
    cr = dict(summary.get(CAND, {}))
    cr.pop("GEN_G2_BEATS_DIGITAL", None); cr.pop("GEN_G2_BEATS_DIGITAL_seeds", None)   # unguarded form: not citable
    print(json.dumps({"v09": {k: v for k, v in extra.items() if k != "per_seed"}, "candidate_rungs": cr}, indent=1,
                     sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v09": extra, "summary": summary, "arms": arms}, open(a.out, "w"), indent=1,
                  sort_keys=True, default=str)


if __name__ == "__main__":
    main()
