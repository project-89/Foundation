#!/usr/bin/env python3
"""Pre-registered analysis of the v0.9.2 run (criteria frozen in PREREG_V092.md).
Gate rungs and generalization cells: W1's analyze_w1 unchanged, CAND = v092-candidate.
G = held-out test accuracy after training; seed tokens need >= 4 of 5 seeds unless stated:
  PRIMARY = ROBUST_G2 AND PARITY_G2_TWIN_RULE
    ROBUST_G2               G2 >= 0.75 on ALL 5 seeds (v0.9.1's registered failure mode: one seed at 0.451)
    PARITY_G2_TWIN_RULE     mean over seeds of (G2 - twin-rule G2) >= -0.10 (the STRONGER digital twin: its rule organ
                            alone, no lookup memory; Review v0.9.1 P2-2)
  PARITY_G2_TWIN_L1         mean (G2 - twin-l1 G2) >= -0.10 (a sparse digital learner, dev-tuned L1; Review P2-3)
  PARITY_G1_TWIN_RULE       mean (G1 - twin-rule G1) >= -0.05
  RULE_ORGAN_EFFECT_G2      G2 >= v091-no-rule G2 + 0.10
  NO_MEMORY_REGRESSION      bandit A >= v091-no-rule - 0.05 AND A12 >= v091-no-rule - 0.05
  CONSOLIDATION_EFFICACY_G2 G2 >= 0.40 and >= v092-random-replay G2 + 0.15 (RELATIVE ONLY)
  BEATS_EQUAL_STORAGE_G1/G2 Gk >= 0.40 and >= kv-equal-bytes + 0.15
  ARCHIVE_DISCONNECTED      every candidate-native job
Descriptive: v091-candidate paired (mean and minimum G2: the robustness comparison), twin-cls, mlp, reservoir,
memorization vs twins, A24, A_after_B, B, every arm's means."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import analyze_w1 as AW  # noqa: E402
CAND = "v092-candidate"
SEED_TOKENS = ("RULE_ORGAN_EFFECT_G2", "NO_MEMORY_REGRESSION", "CONSOLIDATION_EFFICACY_G2", "BEATS_EQUAL_STORAGE_G1", "BEATS_EQUAL_STORAGE_G2")


def analyze(d):
    AW.CAND = CAND
    arms = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    t = lambda arm, s, g: I[(arm, "native", s)][g]["test_after"]
    per = []
    for s in seeds:
        c, nr = I[(CAND, "native", s)], I[("v091-no-rule", "native", s)]
        p = {"seed": s, "archive_disconnected_identical": c.get("archive_disconnected_identical")}
        for g in ("G1", "G2"):
            p.update({g: t(CAND, s, g), f"{g}_twin_rule": t("twin-rule", s, g), f"{g}_twin_cls": t("twin-cls", s, g),
                      f"{g}_twin_l1": t("twin-l1", s, g), f"{g}_v091": t("v091-candidate", s, g), f"{g}_no_rule": t("v091-no-rule", s, g),
                      f"{g}_random_replay": t("v092-random-replay", s, g), f"{g}_mlp": t("mlp-policy", s, g),
                      f"{g}_kv": t("kv-equal-bytes", s, g), f"{g}_reservoir": t("reservoir", s, g)})
            p[f"BEATS_EQUAL_STORAGE_{g}"] = p[g] >= 0.40 and p[g] >= p[f"{g}_kv"] + 0.15
        p["RULE_ORGAN_EFFECT_G2"] = p["G2"] >= p["G2_no_rule"] + 0.10
        p["CONSOLIDATION_EFFICACY_G2"] = p["G2"] >= 0.40 and p["G2"] >= p["G2_random_replay"] + 0.15
        p["A"], p["A_no_rule"] = c["bandit"]["A_after_A"], nr["bandit"]["A_after_A"]
        p["A12"], p["A12_no_rule"] = c["ladder"]["A12"]["after"], nr["ladder"]["A12"]["after"]
        p["NO_MEMORY_REGRESSION"] = p["A"] >= p["A_no_rule"] - 0.05 and p["A12"] >= p["A12_no_rule"] - 0.05
        p["A24"], p["A_after_B"], p["B"] = c["ladder"]["A24"]["after"], c["bandit"]["A_after_B"], c["bandit"]["B_after_B"]
        tw = I[("twin-cls", "native", s)]
        p.update({"A_twin_cls": tw["bandit"]["A_after_A"], "A12_twin_cls": tw["ladder"]["A12"]["after"], "A24_twin_cls": tw["ladder"]["A24"]["after"]})
        per.append(p)
    extra = {"per_seed": per}
    for k in SEED_TOKENS:
        n = int(sum(bool(p[k]) for p in per)); extra[f"{k}_seeds"] = n; extra[k] = n >= 4
    mean = lambda k: sum(p[k] for p in per) / len(per)
    extra["ROBUST_G2_seeds"] = int(sum(p["G2"] >= 0.75 for p in per)); extra["ROBUST_G2"] = extra["ROBUST_G2_seeds"] == len(per)
    extra["G2_min"] = round(min(p["G2"] for p in per), 4); extra["G2_v091_min"] = round(min(p["G2_v091"] for p in per), 4)
    for tok, ref, g, bar in (("PARITY_G2_TWIN_RULE", "twin_rule", "G2", -0.10), ("PARITY_G2_TWIN_L1", "twin_l1", "G2", -0.10),
                             ("PARITY_G1_TWIN_RULE", "twin_rule", "G1", -0.05)):
        extra[f"{tok}_mean_diff"] = round(mean(g) - mean(f"{g}_{ref}"), 4); extra[tok] = extra[f"{tok}_mean_diff"] >= bar
    extra["PRIMARY"] = bool(extra["ROBUST_G2"] and extra["PARITY_G2_TWIN_RULE"])
    extra["ARCHIVE_DISCONNECTED"] = all(p["archive_disconnected_identical"] is True for p in per)
    extra["descriptive"] = {k: round(mean(k), 4) for k in per[0] if k != "seed" and isinstance(per[0][k], float)}
    return arms, extra


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--result", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    arms, extra = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in arms.items()}
    cr = dict(summary.get(CAND, {}))
    cr.pop("GEN_G2_BEATS_DIGITAL", None); cr.pop("GEN_G2_BEATS_DIGITAL_seeds", None)   # unguarded W1 form: not citable
    for arm in summary:                                                                 # Review v0.9.1 P3-1
        summary[arm].pop("GEN_G2_BEATS_DIGITAL", None); summary[arm].pop("GEN_G2_BEATS_DIGITAL_seeds", None)
    print(json.dumps({"v092": {k: v for k, v in extra.items() if k != "per_seed"}, "candidate_rungs": cr}, indent=1, sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v092": extra, "summary": summary, "arms": arms}, open(a.out, "w"), indent=1, sort_keys=True, default=str)


if __name__ == "__main__":
    main()
