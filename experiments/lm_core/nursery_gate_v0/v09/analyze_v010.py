#!/usr/bin/env python3
"""Pre-registered analysis of the v0.10 run (criteria frozen in PREREG_V010.md).
Gate rungs and generalization cells: W1's analyze_w1 unchanged, CAND = v010-candidate. A rung passes only if ALL 5
seeds pass (analyze_w1). Seed tokens need >= 4 of 5 seeds unless stated.
  PRIMARY = R4 AND R5 AND R6   (all seeds each; analyze_w1 definitions, GATE_SCOPED_v0 thresholds)
    R4  B >= 0.70 and >= +0.20 over frozen and shuffled; A keeps >= 80% of its gain after B
    R5  the changed cue's new rule >= 0.70 within 10 episodes; the other cues move < 0.10; the new rule >= 0.70 after
        delay + byte-exact restore; the frozen control does not revise (< 0.70)
    R6  chained x -> a >= 0.50 and >= +0.15 over A-only and B-only
  R2_ALL                    R2 on all seeds (A >= 0.70 and >= +0.20 over frozen and shuffled)
  ROBUST_G2                 G2 >= 0.75 on ALL 5 seeds (the v0.9.2 floor)
  G2_NONINFERIOR_V092       mean over seeds of (G2 - v092-candidate G2) >= -0.05 (paired)
  GEN_G1, GEN_G2            analyze_w1 (>= 4/5 seeds)
  EVIDENCE_GATE_PROTECTS_G2 mean over seeds of (G2 - v010-one-mismatch G2) >= +0.02 (paired; the ablation removes only
                            the evidence threshold, alpha = 1)
  EVIDENCE_GATE_PROTECTS_RETENTION  mean over seeds of (gain_kept - v010-one-mismatch gain_kept) >= +0.05 (paired;
                            gain_kept = (A_after_B - A_pre) / (A_after_A - A_pre))
Descriptive: v092-candidate paired (G1, G2, A, B, A_after_B, revision, chain: its R6 per seed), the ablation's rungs
quantities, every arm's means, the v0.10 event counters per suite (reopens in the stable G1/G2 worlds; grants, merges,
eliminations), ladder A12/A24, twin-rule and KV G1/G2."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import analyze_w1 as AW  # noqa: E402
CAND, V092, ABL = "v010-candidate", "v092-candidate", "v010-one-mismatch"


def analyze(d):
    AW.CAND = CAND
    arms = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    per = []
    for s in seeds:
        c, v, ab = I[(CAND, "native", s)], I[(V092, "native", s)], I[(ABL, "native", s)]
        p = {"seed": s}
        for g in ("G1", "G2"):
            p.update({g: c[g]["test_after"], f"{g}_v092": v[g]["test_after"], f"{g}_one_mismatch": ab[g]["test_after"],
                      f"{g}_twin_rule": I[("twin-rule", "native", s)][g]["test_after"],
                      f"{g}_kv": I[("kv-equal-bytes", "native", s)][g]["test_after"]})
            p[f"{g}_reopens"] = c.get("v010_counters", {}).get(g, {}).get("cusum_reopens")
            p[f"{g}_reopens_one_mismatch"] = ab.get("v010_counters", {}).get(g, {}).get("cusum_reopens")
        for tag, row in (("", c), ("_v092", v), ("_one_mismatch", ab)):
            b = row["bandit"]; rv = b.get("revision", {})
            gain = b["A_after_A"] - b["A_pre"]
            p[f"gain_kept{tag}"] = (b["A_after_B"] - b["A_pre"]) / gain if gain > 0 else 0.0
            p.update({f"A{tag}": b["A_after_A"], f"B{tag}": b["B_after_B"], f"A_after_B{tag}": b["A_after_B"],
                      f"rev_new{tag}": rv.get("changed_new_rule_acc"), f"rev_others{tag}": rv.get("others_mean_abs_change"),
                      f"rev_restored{tag}": rv.get("changed_after_delay_restore")})
            ch = row.get("chain")
            if ch:
                cx = ch["CHAIN"]["chained_x_to_a"]
                p[f"chain{tag}"] = cx
                p[f"R6{tag}"] = bool(cx >= 0.50 and cx - max(ch["A_ONLY"]["chained_x_to_a"], ch["B_ONLY"]["chained_x_to_a"]) >= 0.15)
        p["A12"], p["A24"] = c["ladder"]["A12"]["after"], c["ladder"]["A24"]["after"]
        p["counters"] = c.get("v010_counters")
        per.append(p)
    cand = arms[CAND]
    extra = {"per_seed": per}
    for k in ("R2", "R4", "R5", "R6"):
        extra[f"{k}_ALL"] = bool(cand.get(f"{k}_all_seeds"))
        extra[f"{k}_seeds"] = int(sum(bool(q.get(k)) for q in cand["per_seed"]))
    extra["PRIMARY"] = bool(extra["R4_ALL"] and extra["R5_ALL"] and extra["R6_ALL"])
    mean = lambda k: sum(q[k] for q in per) / len(per)
    extra["ROBUST_G2_seeds"] = int(sum(q["G2"] >= 0.75 for q in per)); extra["ROBUST_G2"] = extra["ROBUST_G2_seeds"] == len(per)
    extra["G2_min"] = round(min(q["G2"] for q in per), 4)
    extra["G2_NONINFERIOR_V092_mean_diff"] = round(mean("G2") - mean("G2_v092"), 4)
    extra["G2_NONINFERIOR_V092"] = extra["G2_NONINFERIOR_V092_mean_diff"] >= -0.05
    extra["EVIDENCE_GATE_PROTECTS_G2_mean_diff"] = round(mean("G2") - mean("G2_one_mismatch"), 4)
    extra["EVIDENCE_GATE_PROTECTS_G2"] = extra["EVIDENCE_GATE_PROTECTS_G2_mean_diff"] >= 0.02
    extra["EVIDENCE_GATE_PROTECTS_RETENTION_mean_diff"] = round(mean("gain_kept") - mean("gain_kept_one_mismatch"), 4)
    extra["EVIDENCE_GATE_PROTECTS_RETENTION"] = extra["EVIDENCE_GATE_PROTECTS_RETENTION_mean_diff"] >= 0.05
    for k in ("GEN_G1", "GEN_G2"):
        extra[k] = bool(cand.get(k)); extra[f"{k}_seeds"] = cand.get(f"{k}_seeds")
    extra["R6_v092_seeds"] = int(sum(bool(q.get("R6_v092")) for q in per))
    extra["R6_one_mismatch_seeds"] = int(sum(bool(q.get("R6_one_mismatch")) for q in per))
    extra["descriptive"] = {k: round(mean(k), 4) for k in per[0] if k != "seed" and isinstance(per[0][k], float)
                            and all(isinstance(q.get(k), float) for q in per)}
    return arms, extra


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--result", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    arms, extra = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in arms.items()}
    for arm in summary:                                                  # unguarded W1 form: not citable (v0.9.1 P3-1)
        summary[arm].pop("GEN_G2_BEATS_DIGITAL", None); summary[arm].pop("GEN_G2_BEATS_DIGITAL_seeds", None)
    print(json.dumps({"v010": {k: v for k, v in extra.items() if k != "per_seed"}, "candidate_rungs": summary.get(CAND, {})},
                     indent=1, sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v010": extra, "summary": summary, "arms": arms}, open(a.out, "w"), indent=1,
                  sort_keys=True, default=str)


if __name__ == "__main__":
    main()
