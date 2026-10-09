#!/usr/bin/env python3
"""Pre-registered analysis of the v0.9.1 run (criteria frozen in PREREG_V091.md).
Gate rungs and generalization cells: W1's analyze_w1 unchanged, CAND = v091-candidate (R2, R4, R5, R6 need all seeds;
GEN_G1 / GEN_G2 >= 4/5 against the candidate's own frozen and shuffled controls).
G = held-out test accuracy after training; tokens count seeds (>= 4 of 5) unless stated:
  PRIMARY = GEN_G2_BEATS_TRAINED_DIGITAL AND TWIN_PARITY_G2
    GEN_G2_BEATS_TRAINED_DIGITAL  G2 >= 0.40 AND G2 >= max(kv-equal-bytes, reservoir, mlp-policy) + 0.15   (>= 4/5)
    TWIN_PARITY_G2                mean over seeds of (G2 - twin-cls G2) >= -0.10  (non-inferiority to the fair digital
                                  twin of the candidate's own algorithm; a MEAN criterion)
  V091_IMPROVES_G2              G2 >= v09-candidate G2 + 0.10
  RULE_ORGAN_EFFECT_G2          G2 >= v091-no-rule G2 + 0.10
  NO_MEMORY_REGRESSION          bandit A_after_A >= v091-no-rule - 0.05 AND ladder A12 >= v091-no-rule - 0.05 (same memorizer
                                and gated read: the rule organ + arbitration must not cost memorization; the gated read's
                                own cost vs v0.9's leaky read is dev D14, descriptive here as A_v09 / A12_v09)
  TWIN_PARITY_G1                mean over seeds of (G1 - twin-cls G1) >= -0.05
  CONSOLIDATION_EFFICACY_G2     G2 >= 0.40 and >= max(v091-no-replay, v091-random-replay) + 0.15   (RELATIVE ONLY)
  BEATS_EQUAL_STORAGE_G1/G2     Gk >= 0.40 and >= kv-equal-bytes + 0.15
  ARCHIVE_DISCONNECTED          every candidate-native job
Descriptive (no pass/fail): twin-rule (the rule organ alone, digital), twin-cls memorization, A24, A_after_B, B,
revision, every arm's means."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import analyze_w1 as AW  # noqa: E402
CAND = "v091-candidate"
SEED_TOKENS = ("GEN_G2_BEATS_TRAINED_DIGITAL", "V091_IMPROVES_G2", "RULE_ORGAN_EFFECT_G2", "NO_MEMORY_REGRESSION",
               "CONSOLIDATION_EFFICACY_G2", "BEATS_EQUAL_STORAGE_G1", "BEATS_EQUAL_STORAGE_G2")


def analyze(d):
    AW.CAND = CAND
    arms = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    t = lambda arm, s, g: I[(arm, "native", s)][g]["test_after"]
    per = []
    for s in seeds:
        c, v9, nr = I[(CAND, "native", s)], I[("v09-candidate", "native", s)], I[("v091-no-rule", "native", s)]
        p = {"seed": s, "archive_disconnected_identical": c.get("archive_disconnected_identical")}
        for g in ("G1", "G2"):
            p.update({g: t(CAND, s, g), f"{g}_twin_cls": t("twin-cls", s, g), f"{g}_twin_rule": t("twin-rule", s, g),
                      f"{g}_mlp": t("mlp-policy", s, g), f"{g}_kv": t("kv-equal-bytes", s, g), f"{g}_reservoir": t("reservoir", s, g),
                      f"{g}_v09": t("v09-candidate", s, g), f"{g}_no_rule": t("v091-no-rule", s, g),
                      f"{g}_replay_ctrl": max(t("v091-no-replay", s, g), t("v091-random-replay", s, g))})
            p[f"BEATS_EQUAL_STORAGE_{g}"] = p[g] >= 0.40 and p[g] >= p[f"{g}_kv"] + 0.15
        p["GEN_G2_BEATS_TRAINED_DIGITAL"] = p["G2"] >= 0.40 and p["G2"] >= max(p["G2_kv"], p["G2_reservoir"], p["G2_mlp"]) + 0.15
        p["V091_IMPROVES_G2"] = p["G2"] >= p["G2_v09"] + 0.10
        p["RULE_ORGAN_EFFECT_G2"] = p["G2"] >= p["G2_no_rule"] + 0.10
        p["CONSOLIDATION_EFFICACY_G2"] = p["G2"] >= 0.40 and p["G2"] >= p["G2_replay_ctrl"] + 0.15
        p["A"], p["A_v09"] = c["bandit"]["A_after_A"], v9["bandit"]["A_after_A"]
        p["A12"], p["A12_v09"] = c["ladder"]["A12"]["after"], v9["ladder"]["A12"]["after"]
        p["A_no_rule"], p["A12_no_rule"] = nr["bandit"]["A_after_A"], nr["ladder"]["A12"]["after"]
        p["NO_MEMORY_REGRESSION"] = p["A"] >= p["A_no_rule"] - 0.05 and p["A12"] >= p["A12_no_rule"] - 0.05
        p["A24"], p["A24_v09"] = c["ladder"]["A24"]["after"], v9["ladder"]["A24"]["after"]
        p["A_after_B"], p["A_after_B_v09"] = c["bandit"]["A_after_B"], v9["bandit"]["A_after_B"]
        p["B"] = c["bandit"]["B_after_B"]
        tw = I[("twin-cls", "native", s)]
        p.update({"A_twin_cls": tw["bandit"]["A_after_A"], "A12_twin_cls": tw["ladder"]["A12"]["after"],
                  "A24_twin_cls": tw["ladder"]["A24"]["after"]})
        per.append(p)
    extra = {"per_seed": per}
    for k in SEED_TOKENS:
        n = int(sum(bool(p[k]) for p in per)); extra[f"{k}_seeds"] = n; extra[k] = n >= 4
    mean = lambda k: sum(p[k] for p in per) / len(per)
    extra["TWIN_PARITY_G2_mean_diff"] = round(mean("G2") - mean("G2_twin_cls"), 4)
    extra["TWIN_PARITY_G2"] = extra["TWIN_PARITY_G2_mean_diff"] >= -0.10
    extra["TWIN_PARITY_G1_mean_diff"] = round(mean("G1") - mean("G1_twin_cls"), 4)
    extra["TWIN_PARITY_G1"] = extra["TWIN_PARITY_G1_mean_diff"] >= -0.05
    extra["PRIMARY"] = bool(extra["GEN_G2_BEATS_TRAINED_DIGITAL"] and extra["TWIN_PARITY_G2"])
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
    print(json.dumps({"v091": {k: v for k, v in extra.items() if k != "per_seed"}, "candidate_rungs": cr}, indent=1,
                     sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v091": extra, "summary": summary, "arms": arms}, open(a.out, "w"), indent=1,
                  sort_keys=True, default=str)


if __name__ == "__main__":
    main()
