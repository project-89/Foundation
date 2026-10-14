#!/usr/bin/env python3
"""Pre-registered analysis of the v0.13 run (criteria frozen in PREREG_V013.md).
All A/B quantities are POOLED over the 5 registered evaluation draws. Every rung must pass on ALL seeds.
  R1  within-episode adaptation (r1y, released clamp, pooled over 5 noise draws): trained decode >= chance + 0.15 with
      every draw's p <= 0.05, AND the causal control (sensory->body couplings cut) <= chance + 0.10.
      (Descriptive: untrained and shuffled-reward-trained decodes; R1 does not claim learned content.)
  R2  A >= 0.70 and >= +0.20 over frozen and shuffled; leak13: |candidate effect| <= 0.05 AND both positive controls
      (leak-at-answer, leak-at-training) show an effect >= 0.30
  R3  r3x13: EVERY one of the 3 distractor draws retains >= 90% of the post-learning gain after a fresh-process restart;
      the pre-learning-checkpoint and memory-reset controls retain < 50%. (r3i and maintenance-disabled descriptive.)
  R4  B >= 0.70 and >= +0.20 over frozen and shuffled; A keeps >= 80% of its gain; PER CUE no A cue drops >= 0.25;
      carrier13: the A-union ablation (A's registers + slow store) keeps < 50% of A's gain AND the matched
      union-irrelevant ablation keeps >= 50%
  PRIMARY = R1 AND R2 AND R3 AND R4
Secondary: R5, R5_SLEEP, R6, ROBUST_G2, GEN_G1/G2, HOP_CAUSES_R6 (as v0.11/v0.12), and seed-level ablation tokens
(the effect must be positive on >= 4/5 seeds AND the mean must clear the bar):
  COMMITTED_ACCEPTANCE_PROTECTS   r3x13 worst-draw kept: candidate - no-committed-acceptance, mean >= +0.03
  COHERENT_FAMILIARITY_PROTECTS   r3x13 worst-draw kept: candidate - no-coherent-familiarity, mean >= +0.03
  EVIDENCE_GATE_PROTECTS_RETENTION gain_kept: candidate - one-mismatch, mean >= +0.05
Descriptive: v012 paired, the identity-check and write-gating ablations, similar (rho 0.8), r1 within-settle, counters."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import numpy as np  # noqa: E402
import analyze_w1 as AW  # noqa: E402
CAND, V012 = "v013-candidate", "v012-candidate"


def gain_kept(b):
    ap, aa, ab = b["A_pre_pooled"], b["A_after_A_pooled"], b["A_after_B_pooled"]
    return (ab - ap) / (aa - ap) if aa > ap else 0.0


def cue_worst(b):
    aA, aB = b["A_per_cue_after_A_pooled"], b["A_per_cue_after_B_pooled"]
    return float(max(aA[k] - aB[k] for k in aA))


def r6(ch):
    c = ch["CHAIN"]["chained_x_to_a"]
    return bool(c >= 0.50 and c - max(ch["A_ONLY"]["chained_x_to_a"], ch["B_ONLY"]["chained_x_to_a"]) >= 0.15)


def r3_worst(x):
    ks = [d["kept"] for d in x["draws"].values()]
    return None if any(k is None for k in ks) else float(min(ks))


def token(diffs, bar):
    pos = sum(d > 0 for d in diffs); m = float(np.mean(diffs))
    return {"mean_diff": round(m, 4), "positive_seeds": int(pos), "pass": bool(pos >= 4 and m >= bar), "per_seed": [round(d, 4) for d in diffs]}


def analyze(d):
    AW.CAND = CAND
    legacy = AW.analyze(d)
    I = {(r["arm"], r["role"], r["seed"]): r for r in d["rows"]}
    seeds = sorted({r["seed"] for r in d["rows"]})
    per = []
    for s in seeds:
        c, fz, sh = I[(CAND, "native", s)], I[(CAND, "frozen", s)], I[(CAND, "shuffled", s)]
        b, bf, bs = c["bandit"], fz["bandit"], sh["bandit"]
        p = {"seed": s}
        y = c["r1y"]
        p.update({"r1_trained": y["trained"], "r1_trained_pmax": y["trained_pmax"], "r1_cut": y["trained_cut"],
                  "r1_untrained": y["untrained"], "r1_shuffled": y["shuffled"], "r1_chance": y["chance"]})
        p["R1"] = bool(y["trained"] >= y["chance"] + 0.15 and y["trained_pmax"] <= 0.05 and y["trained_cut"] <= y["chance"] + 0.10)
        p["A"], p["B"], p["gain_kept"] = b["A_after_A_pooled"], b["B_after_B_pooled"], gain_kept(b)
        lk = c["leak13"]
        p.update({"leak_candidate": lk["candidate:leak_effect"], "leak_pos_answer": lk["leak_at_answer:leak_effect"],
                  "leak_pos_training": lk["leak_at_training:leak_effect"]})
        p["R2"] = bool(p["A"] >= 0.70 and p["A"] - max(bf["A_after_A_pooled"], bs["A_after_A_pooled"]) >= 0.20
                       and abs(p["leak_candidate"]) <= 0.05 and p["leak_pos_answer"] >= 0.30 and p["leak_pos_training"] >= 0.30)
        x = c["r3x13"]
        p.update({"r3_worst": r3_worst(x), "r3_mean": x["kept_mean"], "r3_prelearning": x["A_restart_prelearning_kept"],
                  "r3_memory_reset": x["A_memory_reset_kept"], "r3_fresh": x["fresh_process"],
                  "r3_no_maintenance_worst": float(min(dd["kept_no_maintenance"] for dd in x["draws"].values())),
                  "r3i": c["r3i"]["A_restart_kept"]})
        p["R3"] = bool(x["fresh_process"] and p["r3_worst"] is not None and p["r3_worst"] >= 0.90
                       and p["r3_prelearning"] < 0.5 and p["r3_memory_reset"] < 0.5)
        cr = c["carrier13"]
        p.update({"A_cue_worst_drop": cue_worst(b), "carrier_union": cr["A_blocks_and_slow_store_ablated_kept"],
                  "carrier_irrelevant_union": cr["A_irrelevant_blocks_and_slow_store_ablated_kept"],
                  "carrier_blocks": cr["A_blocks_ablated_kept"], "carrier_slow": cr["A_slow_store_ablated_kept"],
                  "carrier_n_irrelevant": cr["n_irrelevant"], "carrier_n_A": cr["n_A_blocks"]})
        p["R4"] = bool(p["B"] >= 0.70 and p["B"] - max(bf["B_after_B_pooled"], bs["B_after_B_pooled"]) >= 0.20
                       and p["gain_kept"] >= 0.80 and p["A_cue_worst_drop"] < 0.25
                       and p["carrier_union"] is not None and p["carrier_union"] < 0.5
                       and p["carrier_irrelevant_union"] is not None and p["carrier_irrelevant_union"] >= 0.5)
        rv, ps, frv = b["revision_pooled"], b["post_sleep_pooled"], bf["revision_pooled"]
        p.update({"rev_new": rv["new"], "rev_worst": rv["worst_drop"], "sleep_new": ps["new"], "sleep_old": ps["old"],
                  "sleep_worst": ps["worst_drop"]})
        p["R5"] = bool(rv["new"] >= 0.70 and rv["others_mean_abs_change"] < 0.10 and rv["worst_drop"] < 0.25
                       and rv["restored_new"] >= 0.70 and frv["new"] < 0.70)
        p["R5_SLEEP"] = bool(ps["new"] >= 0.70 and ps["old"] <= 0.30 and ps["worst_drop"] < 0.25)
        p["R6"] = r6(c["chain"]); p["chain"] = c["chain"]["CHAIN"]["chained_x_to_a"]
        p["G1"], p["G2"] = c["G1"]["test_after"], c["G2"]["test_after"]
        sim = c["similar"]
        p.update({"similar_A_worst_drop": sim["A_cue_worst_drop"], "similar_S": sim["S_after_S"]})
        v = I[(V012, "native", s)]
        p.update({"v012_gain_kept": gain_kept(v["bandit"]), "v012_G2": v["G2"]["test_after"], "v012_r3_worst": r3_worst(v["r3x13"]),
                  "v012_cue_worst": cue_worst(v["bandit"]), "v012_carrier_union": v["carrier13"]["A_blocks_and_slow_store_ablated_kept"]})
        p["no_ca:r3_worst"] = r3_worst(I[("v013-no-committed-acceptance", "native", s)]["r3x13"])
        npf = I[("v013-no-coherent-familiarity", "native", s)]
        p["no_pf:r3_worst"], p["no_pf:G2"] = r3_worst(npf["r3x13"]), npf["G2"]["test_after"]
        ni = I[("v013-no-identity-check", "native", s)]
        p["no_identity:r3_worst"], p["no_identity:gain_kept"], p["no_identity:cue_worst"] = r3_worst(ni["r3x13"]), gain_kept(ni["bandit"]), cue_worst(ni["bandit"])
        p["one_mismatch:gain_kept"] = gain_kept(I[("v013-one-mismatch", "native", s)]["bandit"])
        p["no_hop:R6"] = r6(I[("v013-no-hop", "native", s)]["chain"])
        nw = I[("v013-no-write-gating", "native", s)]
        p["no_write_gating:gain_kept"], p["no_write_gating:G2"] = gain_kept(nw["bandit"]), nw["G2"]["test_after"]
        p["counters"] = c.get("v013_counters")
        per.append(p)
    n = len(per)
    t = {"per_seed": per}
    for k in ("R1", "R2", "R3", "R4", "R5", "R5_SLEEP", "R6"):
        t[f"{k}_seeds"] = int(sum(q[k] for q in per)); t[k] = t[f"{k}_seeds"] == n
    t["PRIMARY"] = bool(t["R1"] and t["R2"] and t["R3"] and t["R4"])
    t["ROBUST_G2_seeds"] = int(sum(q["G2"] >= 0.75 for q in per)); t["ROBUST_G2"] = t["ROBUST_G2_seeds"] == n
    lc = legacy[CAND]
    t["GEN_G1"], t["GEN_G2"] = bool(lc.get("GEN_G1")), bool(lc.get("GEN_G2"))
    t["HOP_CAUSES_R6_no_hop_fail_seeds"] = int(sum(not q["no_hop:R6"] for q in per))
    t["HOP_CAUSES_R6"] = bool(t["R6"] and t["HOP_CAUSES_R6_no_hop_fail_seeds"] >= 4)
    z = lambda v: 0.0 if v is None else v
    t["COMMITTED_ACCEPTANCE_PROTECTS"] = token([z(q["r3_worst"]) - z(q["no_ca:r3_worst"]) for q in per], 0.03)
    t["COHERENT_FAMILIARITY_PROTECTS"] = token([z(q["r3_worst"]) - z(q["no_pf:r3_worst"]) for q in per], 0.03)
    t["EVIDENCE_GATE_PROTECTS_RETENTION"] = token([q["gain_kept"] - q["one_mismatch:gain_kept"] for q in per], 0.05)
    t["descriptive"] = {k: round(float(np.mean([z(q[k]) for q in per])), 4) for k in per[0] if isinstance(per[0][k], (float, int)) and not isinstance(per[0][k], bool) and k != "seed"}
    return legacy, t


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--result", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    legacy, t = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in legacy.items()}
    for arm in summary:
        summary[arm].pop("GEN_G2_BEATS_DIGITAL", None); summary[arm].pop("GEN_G2_BEATS_DIGITAL_seeds", None)
    print(json.dumps({"v013": {k: v for k, v in t.items() if k != "per_seed"}}, indent=1, sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v013": t, "legacy_summary": summary, "legacy_arms": legacy}, open(a.out, "w"),
                  indent=1, sort_keys=True, default=str)


if __name__ == "__main__":
    main()
