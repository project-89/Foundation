#!/usr/bin/env python3
"""Pre-registered analysis of the v0.12 run (criteria frozen in PREREG_V012.md).
All A/B quantities are POOLED over the 5 registered evaluation draws. Every rung must pass on ALL seeds.
  R1   adaptation-sensitive (r1x): the cue is decoded from the unclamped units after the clamp is RELEASED, for the
       trained organism with p <= 0.05 and acc >= chance + 0.15, AND acc_trained - acc_untrained >= R1_GAIN
  R2   A >= 0.70 and >= +0.20 over frozen and shuffled; answer-leak control: |A_native - A_corrupt| <= 0.05
  R3   r3x (interference delay + sleeps + fresh-process restart) retains >= 90% of the post-learning gain; its
       pre-learning-checkpoint and memory-reset controls retain < 50%. r3i (the v0.11 idle protocol) must also retain
       >= 90% (it can only fail by a regression)
  R4   B >= 0.70 and >= +0.20 over frozen and shuffled; A keeps >= 80% of its gain; PER CUE: no A cue drops >= 0.25 from
       after-A to after-B; carrier control: with A's registers AND the slow store ablated, A keeps < 50% of its gain
  PRIMARY = R1 AND R2 AND R3 AND R4 (the Gate's first sentence, with the Gate's must-fail controls)
Secondary (as v0.11): R5 (robust per-cue), R5_SLEEP, R6, ROBUST_G2, GEN_G1/G2, HOP_CAUSES_R6, and the v0.12 tokens:
  IDENTITY_CHECK_PROTECTS_UNDER_INTERFERENCE  mean(r3x retained) - mean(no-identity-check r3x retained) >= +0.05
  PROTO_HYGIENE_PROTECTS_UNDER_INTERFERENCE    mean(r3x retained) - mean(no-proto-hygiene r3x retained) >= +0.03
  EVIDENCE_GATE_PROTECTS_RETENTION             mean(gain_kept) - mean(one-mismatch gain_kept) >= +0.05
Descriptive: v011 paired (r3x, carrier, gain_kept, G2), no-write-gating (B, gain_kept, G2), the carrier 2x2 and its
irrelevant-blocks control, r3 maintenance-disabled, r1 (v0.11 within-settle) and r1x untrained, counters."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import numpy as np  # noqa: E402
import analyze_w1 as AW  # noqa: E402
CAND, V011 = "v012-candidate", "v011-candidate"
R1_GAIN = 0.10


def gain_kept(b):
    ap, aa, ab = b["A_pre_pooled"], b["A_after_A_pooled"], b["A_after_B_pooled"]
    return (ab - ap) / (aa - ap) if aa > ap else 0.0


def r6(ch):
    c = ch["CHAIN"]["chained_x_to_a"]
    return bool(c >= 0.50 and c - max(ch["A_ONLY"]["chained_x_to_a"], ch["B_ONLY"]["chained_x_to_a"]) >= 0.15)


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
        x = c["r1x"]
        p.update({"r1x_trained": x["acc_trained"], "r1x_untrained": x["acc_untrained"], "r1x_gain": x["adaptation_gain"],
                  "r1x_p": x["p_trained"], "r1_within_settle": c["r1"]["acc"]})
        p["R1"] = bool(x["p_trained"] <= 0.05 and x["acc_trained"] >= x["chance"] + 0.15 and x["adaptation_gain"] >= R1_GAIN)
        p["A"], p["B"], p["gain_kept"] = b["A_after_A_pooled"], b["B_after_B_pooled"], gain_kept(b)
        lk = c["leak"]; p["leak_effect"] = lk["leak_effect"]
        p["R2"] = bool(p["A"] >= 0.70 and p["A"] - max(bf["A_after_A_pooled"], bs["A_after_A_pooled"]) >= 0.20
                       and abs(lk["leak_effect"]) <= 0.05)
        r3, r3i = c["r3x"], c["r3i"]
        p.update({"r3x_retained": r3["A_restart_kept"], "r3x_prelearning": r3["A_restart_prelearning_kept"],
                  "r3x_memory_reset": r3["A_memory_reset_kept"], "r3x_no_maintenance": r3["A_restart_no_maintenance_kept"],
                  "r3i_retained": r3i["A_restart_kept"], "r3_fresh_process": r3["restart_pid"] != r3["parent_pid"]})
        p["R3"] = bool(p["r3_fresh_process"] and r3["A_restart_kept"] is not None and r3["A_restart_kept"] >= 0.90
                       and r3["A_restart_prelearning_kept"] < 0.5 and r3["A_memory_reset_kept"] < 0.5
                       and r3i["A_restart_kept"] is not None and r3i["A_restart_kept"] >= 0.90)
        aA, aB = b["A_per_cue_after_A_pooled"], b["A_per_cue_after_B_pooled"]
        p["A_cue_worst_drop"] = float(max(aA[k] - aB[k] for k in aA))
        cr = c["carrier"]
        p.update({"carrier_full_kept": cr["A_blocks_and_slow_store_ablated_kept"], "carrier_blocks_kept": cr["A_blocks_ablated_kept"],
                  "carrier_slow_kept": cr["A_slow_store_ablated_kept"], "carrier_irrelevant_kept": cr["A_irrelevant_blocks_ablated_kept"]})
        p["R4"] = bool(p["B"] >= 0.70 and p["B"] - max(bf["B_after_B_pooled"], bs["B_after_B_pooled"]) >= 0.20
                       and p["gain_kept"] >= 0.80 and p["A_cue_worst_drop"] < 0.25
                       and cr["A_blocks_and_slow_store_ablated_kept"] is not None and cr["A_blocks_and_slow_store_ablated_kept"] < 0.5)
        rv, ps, frv = b["revision_pooled"], b["post_sleep_pooled"], bf["revision_pooled"]
        p.update({"rev_new": rv["new"], "rev_worst": rv["worst_drop"], "sleep_new": ps["new"], "sleep_old": ps["old"],
                  "sleep_worst": ps["worst_drop"]})
        p["R5"] = bool(rv["new"] >= 0.70 and rv["others_mean_abs_change"] < 0.10 and rv["worst_drop"] < 0.25
                       and rv["restored_new"] >= 0.70 and frv["new"] < 0.70)
        p["R5_SLEEP"] = bool(ps["new"] >= 0.70 and ps["old"] <= 0.30 and ps["worst_drop"] < 0.25)
        p["R6"] = r6(c["chain"]); p["chain"] = c["chain"]["CHAIN"]["chained_x_to_a"]
        p["G1"], p["G2"] = c["G1"]["test_after"], c["G2"]["test_after"]
        v = I[(V011, "native", s)]
        p.update({"v011_gain_kept": gain_kept(v["bandit"]), "v011_B": v["bandit"]["B_after_B_pooled"], "v011_G2": v["G2"]["test_after"],
                  "v011_r3x_retained": v["r3x"]["A_restart_kept"], "v011_carrier_full_kept": v["carrier"]["A_blocks_and_slow_store_ablated_kept"],
                  "v011_A_cue_worst_drop": float(max(v["bandit"]["A_per_cue_after_A_pooled"][k] - v["bandit"]["A_per_cue_after_B_pooled"][k]
                                                     for k in v["bandit"]["A_per_cue_after_A_pooled"]))})
        ni = I[("v012-no-identity-check", "native", s)]
        p["no_identity:r3x_retained"], p["no_identity:gain_kept"] = ni["r3x"]["A_restart_kept"], gain_kept(ni["bandit"])
        nb = ni["bandit"]
        p["no_identity:A_cue_worst_drop"] = float(max(nb["A_per_cue_after_A_pooled"][k] - nb["A_per_cue_after_B_pooled"][k]
                                                      for k in nb["A_per_cue_after_A_pooled"]))
        p["no_identity:rev_new"] = nb["revision_pooled"]["new"]
        nw = I[("v012-no-write-gating", "native", s)]
        p["no_write_gating:gain_kept"], p["no_write_gating:B"], p["no_write_gating:G2"] = gain_kept(nw["bandit"]), nw["bandit"]["B_after_B_pooled"], nw["G2"]["test_after"]
        p["one_mismatch:gain_kept"] = gain_kept(I[("v012-one-mismatch", "native", s)]["bandit"])
        p["no_hop:R6"] = r6(I[("v012-no-hop", "native", s)]["chain"])
        p["no_proto_hygiene:r3x_retained"] = I[("v012-no-proto-hygiene", "native", s)]["r3x"]["A_restart_kept"]
        p["counters"] = c.get("v012_counters")
        per.append(p)
    n = len(per)
    mean = lambda k: float(np.mean([0.0 if q[k] is None else q[k] for q in per]))
    t = {"per_seed": per}
    for k in ("R1", "R2", "R3", "R4", "R5", "R5_SLEEP", "R6"):
        t[f"{k}_seeds"] = int(sum(q[k] for q in per)); t[k] = t[f"{k}_seeds"] == n
    t["PRIMARY"] = bool(t["R1"] and t["R2"] and t["R3"] and t["R4"])
    t["ROBUST_G2_seeds"] = int(sum(q["G2"] >= 0.75 for q in per)); t["ROBUST_G2"] = t["ROBUST_G2_seeds"] == n
    lc = legacy[CAND]
    t["GEN_G1"], t["GEN_G2"] = bool(lc.get("GEN_G1")), bool(lc.get("GEN_G2"))
    t["HOP_CAUSES_R6_no_hop_fail_seeds"] = int(sum(not q["no_hop:R6"] for q in per))
    t["HOP_CAUSES_R6"] = bool(t["R6"] and t["HOP_CAUSES_R6_no_hop_fail_seeds"] >= 4)
    t["IDENTITY_CHECK_PROTECTS_UNDER_INTERFERENCE_mean_diff"] = round(mean("r3x_retained") - mean("no_identity:r3x_retained"), 4)
    t["IDENTITY_CHECK_PROTECTS_UNDER_INTERFERENCE"] = t["IDENTITY_CHECK_PROTECTS_UNDER_INTERFERENCE_mean_diff"] >= 0.05
    t["PROTO_HYGIENE_PROTECTS_UNDER_INTERFERENCE_mean_diff"] = round(mean("r3x_retained") - mean("no_proto_hygiene:r3x_retained"), 4)
    t["PROTO_HYGIENE_PROTECTS_UNDER_INTERFERENCE"] = t["PROTO_HYGIENE_PROTECTS_UNDER_INTERFERENCE_mean_diff"] >= 0.03
    t["EVIDENCE_GATE_PROTECTS_RETENTION_mean_diff"] = round(mean("gain_kept") - mean("one_mismatch:gain_kept"), 4)
    t["EVIDENCE_GATE_PROTECTS_RETENTION"] = t["EVIDENCE_GATE_PROTECTS_RETENTION_mean_diff"] >= 0.05
    t["descriptive"] = {k: round(mean(k), 4) for k in per[0] if isinstance(per[0][k], float)}
    return legacy, t


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--result", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    d = json.load(open(a.result))
    legacy, t = analyze(d)
    summary = {arm: {k: v for k, v in r.items() if k != "per_seed"} for arm, r in legacy.items()}
    for arm in summary:
        summary[arm].pop("GEN_G2_BEATS_DIGITAL", None); summary[arm].pop("GEN_G2_BEATS_DIGITAL_seeds", None)
    print(json.dumps({"v012": {k: v for k, v in t.items() if k != "per_seed"}}, indent=1, sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v012": t, "legacy_summary": summary, "legacy_arms": legacy}, open(a.out, "w"),
                  indent=1, sort_keys=True, default=str)


if __name__ == "__main__":
    main()
