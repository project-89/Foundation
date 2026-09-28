#!/usr/bin/env python3
"""Pre-registered W1 analysis (criteria frozen in PREREG_W1.md before the registered run).

Gate rungs (GATE_SCOPED_v0.md §3 thresholds; a rung passes for an arm only if ALL seeds pass):
  R2  bandit A: A >= 0.70 and A - max(frozen A, shuffled A) >= 0.20                       (arms with controls)
  R4  B meets R2's criterion against its controls, gain_A = A_after_A - A_pre > 0, and
      A_after_B - A_pre >= 0.80 * gain_A                                                    (arms with controls)
  R5  native: after 10 episodes of the changed cue, its new-rule accuracy >= 0.70; the other A and B cues move
      < 0.10 (mean absolute change); after an idle delay and a byte-exact restore the new rule still >= 0.70 (no
      resurrection); and the FROZEN control's new-rule accuracy < 0.70 (it must not revise)  (arms with a frozen role)
  R6  native: chained x -> a(o(x)) >= 0.50 and >= 0.15 above max(A_ONLY, B_ONLY)            (oscillator arms)
Generalization (not Gate rungs; an arm passes with >= 4 of 5 seeds):
  GEN_G1, GEN_G2  held-out >= 0.40 (chance 0.25 + 0.15) and held-out - max(frozen, shuffled held-out) >= 0.15
  GEN_G2_BEATS_DIGITAL  the candidate's G2 held-out >= max(KV, reservoir G2 held-out of the same seed) + 0.15
Ladder (description): A12 and A24 accuracy with the R2 criterion applied at each size.
"""

from __future__ import annotations

import argparse
import json

import numpy as np

CAND = "v06-organ"


def idx(rows):
    return {(r["arm"], r["role"], r["seed"]): r for r in rows}


def r2_ok(x, fz, sh, key="A_after_A"):
    return x[key] >= 0.70 and x[key] - max(fz[key], sh[key]) >= 0.20


def analyze(d):
    rows = d["rows"]
    I = idx(rows)
    seeds = sorted({r["seed"] for r in rows})
    arms = sorted({r["arm"] for r in rows})
    out = {}
    for arm in arms:
        has_ctrl = all((arm, ro, s) in I for ro in ("frozen", "shuffled") for s in seeds)
        per = []
        for s in seeds:
            n = I[(arm, "native", s)]
            p = {"seed": s}
            b = n.get("bandit")
            if b:
                p.update({"A": b["A_after_A"], "B": b["B_after_B"], "A_after_B": b["A_after_B"], "A_pre": b["A_pre"]})
                gain = b["A_after_A"] - b["A_pre"]
                p["gain_kept"] = round((b["A_after_B"] - b["A_pre"]) / gain, 4) if gain > 0 else None
                rv = b.get("revision")
                if rv:
                    p["rev"] = {k: rv[k] for k in ("changed_new_rule_acc", "others_mean_abs_change",
                                                   "changed_after_delay_restore", "old_rule_after_delay_restore")}
                if has_ctrl:
                    fz, sh = I[(arm, "frozen", s)]["bandit"], I[(arm, "shuffled", s)]["bandit"]
                    p["R2"] = bool(r2_ok(b, fz, sh))
                    p["R4"] = bool(r2_ok(b, fz, sh, "B_after_B") and gain > 0
                                   and b["A_after_B"] - b["A_pre"] >= 0.8 * gain)
                if rv and (arm, "frozen", s) in I:
                    frv = I[(arm, "frozen", s)]["bandit"]["revision"]
                    p["R5"] = bool(rv["changed_new_rule_acc"] >= 0.70 and rv["others_mean_abs_change"] < 0.10
                                   and rv["changed_after_delay_restore"] >= 0.70 and frv["changed_new_rule_acc"] < 0.70)
            ch = n.get("chain")
            if ch:
                c = ch["CHAIN"]["chained_x_to_a"]
                p["chain"] = {k: ch[k]["chained_x_to_a"] for k in ch}
                p["R6"] = bool(c >= 0.50 and c - max(ch["A_ONLY"]["chained_x_to_a"], ch["B_ONLY"]["chained_x_to_a"]) >= 0.15)
            for g in ("G1", "G2"):
                x = n.get(g)
                if not x:
                    continue
                p[f"{g}_heldout"], p[f"{g}_train"] = x["test_after"], x["train_after"]
                if has_ctrl:
                    ctrl = max(I[(arm, "frozen", s)][g]["test_after"], I[(arm, "shuffled", s)][g]["test_after"])
                    p[f"GEN_{g}"] = bool(x["test_after"] >= 0.40 and x["test_after"] - ctrl >= 0.15)
            lad = n.get("ladder")
            if lad:
                for size in ("A12", "A24"):
                    p[f"{size}"] = lad[size]["after"]
                    if has_ctrl:
                        f_, s_ = I[(arm, "frozen", s)]["ladder"][size]["after"], I[(arm, "shuffled", s)]["ladder"][size]["after"]
                        p[f"{size}_R2"] = bool(lad[size]["after"] >= 0.70 and lad[size]["after"] - max(f_, s_) >= 0.20)
            if arm == CAND and "G2" in n:
                dig = [I[(a, "native", s)]["G2"]["test_after"] for a in ("kv-equal-bytes", "reservoir") if (a, "native", s) in I]
                if dig:
                    p["G2_minus_best_digital"] = round(n["G2"]["test_after"] - max(dig), 4)
            per.append(p)
        rep = {"per_seed": per}
        for k in ("R2", "R4", "R5", "R6", "A12_R2", "A24_R2"):
            if all(k in p for p in per):
                rep[f"{k}_all_seeds"] = all(p[k] for p in per)
        for k in ("GEN_G1", "GEN_G2"):
            if all(k in p for p in per):
                rep[f"{k}_seeds"] = int(sum(p[k] for p in per))
                rep[k] = sum(p[k] for p in per) >= 4
        if all("G2_minus_best_digital" in p for p in per):
            rep["GEN_G2_BEATS_DIGITAL_seeds"] = int(sum(p["G2_minus_best_digital"] >= 0.15 for p in per))
            rep["GEN_G2_BEATS_DIGITAL"] = rep["GEN_G2_BEATS_DIGITAL_seeds"] >= 4
        for k in ("A", "B", "A_after_B", "G1_heldout", "G2_heldout", "A12", "A24"):
            v = [p[k] for p in per if k in p]
            if v:
                rep[f"mean_{k}"] = round(float(np.mean(v)), 4)
        out[arm] = rep
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--result", required=True)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    res = analyze(json.load(open(a.result)))
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in res.items()}
    print(json.dumps(summary, indent=1, sort_keys=True))
    if a.out:
        with open(a.out, "w") as fh:
            json.dump({"candidate": CAND, "summary": summary, "arms": res}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
