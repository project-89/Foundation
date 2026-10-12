#!/usr/bin/env python3
"""Pre-registered analysis of the v0.11 run (DRAFT until PREREG_V011.md is frozen).
All rung quantities are POOLED over the 1 + NX evaluation draws (gate_v011.suite_bandit). Every rung must pass on ALL
seeds. W1's draw-0 analyze_w1 results are reported alongside for continuity (not criteria).
  R1  r1 decoding p <= 0.05 and accuracy >= chance + 0.15
  R2  A_after_A >= 0.70 and >= +0.20 over frozen and shuffled (pooled)
  R3  A after delay + maintenance + SAVE / TERMINATE / FRESH-PROCESS restart retains >= 90% of the post-learning gain;
      the pre-learning-checkpoint restart and memory-reset controls retain < 50% of it
  R4  B >= 0.70 and >= +0.20 over frozen and shuffled; A_after_B keeps >= 80% of A's gain (pooled)
  R5  (robust) the changed cue's new rule >= 0.70; unchanged cues' mean |change| < 0.10 AND every unchanged cue drops
      < 0.25; restored (delay + byte-exact restore) new rule >= 0.70; the frozen control's new rule < 0.70 (pooled)
  R5_SLEEP  after two post-revision sleeps: new rule >= 0.70, old rule <= 0.30, every unchanged cue drops < 0.25
  R6  chained x -> a >= 0.50 and >= +0.15 over A-only and B-only (W1 chain suite)
  PRIMARY = R1 AND R2 AND R3 AND R4 (the Gate's first earned sentence, robustly) -- [proposal; see PREREG]
Secondary: R5, R5_SLEEP, R6, ROBUST_G2 (G2 >= 0.75 all seeds), GEN_G1/G2 (analyze_w1), and the ablation tokens
(paired means over seeds): EVIDENCE_GATE_PROTECTS_RETENTION (gain_kept - one-mismatch >= +0.05), HOP_CAUSES_R6 (no-hop
fails R6 on >= 4/5 seeds), and the pooled-B / gain_kept differences for no-elimination, no-familiar-read, no-merge
(descriptive with stated directional priors). Descriptive: v010 paired, R3's maintenance-disabled control, counters."""
from __future__ import annotations
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1")]
import numpy as np  # noqa: E402
import analyze_w1 as AW  # noqa: E402
CAND, V010 = "v011-candidate", "v010-candidate"
ABL = ("v011-no-hop", "v011-no-familiar-read", "v011-no-merge", "v011-no-elimination", "v011-one-mismatch")


def gain_kept(b, pooled=True):
    sfx = "_pooled" if pooled else ""
    ap, aa, ab = b[f"A_pre{sfx}"], b[f"A_after_A{sfx}"], b[f"A_after_B{sfx}"]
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
        r1 = c["r1"]; p["R1"] = bool(r1["p_value"] <= 0.05 and r1["acc"] >= r1["chance"] + 0.15); p["r1_acc"] = r1["acc"]
        p["A"], p["B"], p["gain_kept"] = b["A_after_A_pooled"], b["B_after_B_pooled"], gain_kept(b)
        p["R2"] = bool(p["A"] >= 0.70 and p["A"] - max(bf["A_after_A_pooled"], bs["A_after_A_pooled"]) >= 0.20)
        r3 = c["r3"]; gain = r3["A_after_A"] - r3["A_pre"]
        frac = lambda x: (x - r3["A_pre"]) / gain if gain > 0 else 0.0
        p.update({"r3_retained": frac(r3["A_restart"]), "r3_prelearning": frac(r3["A_restart_prelearning"]),
                  "r3_memory_reset": frac(r3["A_memory_reset"]), "r3_no_maintenance": frac(r3["A_restart_no_maintenance"]),
                  "r3_fresh_process": r3["restart_pid"] != r3["parent_pid"]})
        p["R3"] = bool(p["r3_fresh_process"] and p["r3_retained"] >= 0.90 and p["r3_prelearning"] < 0.5 and p["r3_memory_reset"] < 0.5)
        p["R4"] = bool(p["B"] >= 0.70 and p["B"] - max(bf["B_after_B_pooled"], bs["B_after_B_pooled"]) >= 0.20
                       and p["gain_kept"] >= 0.80)
        rv, ps, frv = b["revision_pooled"], b["post_sleep_pooled"], bf["revision_pooled"]
        p.update({"rev_new": rv["new"], "rev_others": rv["others_mean_abs_change"], "rev_worst": rv["worst_drop"],
                  "rev_restored": rv["restored_new"], "frozen_new": frv["new"],
                  "sleep_new": ps["new"], "sleep_old": ps["old"], "sleep_worst": ps["worst_drop"]})
        p["R5"] = bool(rv["new"] >= 0.70 and rv["others_mean_abs_change"] < 0.10 and rv["worst_drop"] < 0.25
                       and rv["restored_new"] >= 0.70 and frv["new"] < 0.70)
        p["R5_SLEEP"] = bool(ps["new"] >= 0.70 and ps["old"] <= 0.30 and ps["worst_drop"] < 0.25)
        p["R6"] = r6(c["chain"]); p["chain"] = c["chain"]["CHAIN"]["chained_x_to_a"]
        p["G1"], p["G2"] = c["G1"]["test_after"], c["G2"]["test_after"]
        v = I[(V010, "native", s)]
        p.update({"v010_gain_kept": gain_kept(v["bandit"]), "v010_B": v["bandit"]["B_after_B_pooled"],
                  "v010_rev_worst": v["bandit"]["revision_pooled"]["worst_drop"], "v010_G2": v["G2"]["test_after"],
                  "v010_r3_retained": (v["r3"]["A_restart"] - v["r3"]["A_pre"]) / max(v["r3"]["A_after_A"] - v["r3"]["A_pre"], 1e-9)})
        for a in ABL:
            x = I[(a, "native", s)]
            p[f"{a}:gain_kept"], p[f"{a}:B"] = gain_kept(x["bandit"]), x["bandit"]["B_after_B_pooled"]
            p[f"{a}:R6"], p[f"{a}:G2"] = r6(x["chain"]), x["G2"]["test_after"]
            p[f"{a}:rev_worst"] = x["bandit"]["revision_pooled"]["worst_drop"]
        p["counters"] = c.get("v011_counters")
        per.append(p)
    n = len(per)
    mean = lambda k: float(np.mean([q[k] for q in per]))
    t = {"per_seed": per}
    for k in ("R1", "R2", "R3", "R4", "R5", "R5_SLEEP", "R6"):
        t[f"{k}_seeds"] = int(sum(q[k] for q in per)); t[k] = t[f"{k}_seeds"] == n
    t["PRIMARY"] = bool(t["R1"] and t["R2"] and t["R3"] and t["R4"])
    t["ROBUST_G2_seeds"] = int(sum(q["G2"] >= 0.75 for q in per)); t["ROBUST_G2"] = t["ROBUST_G2_seeds"] == n
    lc = legacy[CAND]
    t["GEN_G1"], t["GEN_G2"] = bool(lc.get("GEN_G1")), bool(lc.get("GEN_G2"))
    t["legacy_draw0"] = {k: lc.get(f"{k}_all_seeds") for k in ("R2", "R4", "R5", "R6")}
    t["EVIDENCE_GATE_PROTECTS_RETENTION_mean_diff"] = round(mean("gain_kept") - mean("v011-one-mismatch:gain_kept"), 4)
    t["EVIDENCE_GATE_PROTECTS_RETENTION"] = t["EVIDENCE_GATE_PROTECTS_RETENTION_mean_diff"] >= 0.05
    t["HOP_CAUSES_R6_no_hop_fail_seeds"] = int(sum(not q["v011-no-hop:R6"] for q in per))
    t["HOP_CAUSES_R6"] = bool(t["R6"] and t["HOP_CAUSES_R6_no_hop_fail_seeds"] >= 4)
    for a, k in (("v011-no-elimination", "B"), ("v011-no-familiar-read", "B"), ("v011-no-merge", "B"),
                 ("v011-no-elimination", "gain_kept"), ("v011-no-familiar-read", "gain_kept"), ("v011-no-merge", "gain_kept")):
        t[f"ABLATION_{a}_{k}_mean_diff"] = round(mean(k) - mean(f"{a}:{k}"), 4)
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
    print(json.dumps({"v011": {k: v for k, v in t.items() if k != "per_seed"}}, indent=1, sort_keys=True, default=str))
    if a.out:
        json.dump({"candidate": CAND, "v011": t, "legacy_summary": summary, "legacy_arms": legacy}, open(a.out, "w"),
                  indent=1, sort_keys=True, default=str)


if __name__ == "__main__":
    main()
