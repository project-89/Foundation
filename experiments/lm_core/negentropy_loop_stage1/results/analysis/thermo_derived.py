#!/usr/bin/env python3
"""POST-HOC derived ratios from thermo_extract.json (itself read from the frozen stage1_main JSONs).
Pure arithmetic on frozen numbers; no learner is run. Output: thermo_derived.json + stdout."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
X = json.load(open(os.path.join(HERE, "thermo_extract.json")))
LN2 = math.log(2)
out = {}
for task in ("T1", "T2", "T3"):
    t = X["tables"][task]
    o = {}
    one, rep, B, G = t["A1_onebody"], t["A1_replica"], t["B_precise"], t["G_heat_matched"]
    o["Q_ratio_rep_over_one"] = rep["Q"][0] / one["Q"][0]
    o["Q_ratio_B_over_rep"] = B["Q"][0] / rep["Q"][0]
    o["bits_ratio_one_over_rep"] = one["bits"][0] / rep["bits"][0] if rep["bits"][0] else None
    o["eff_ratio_one_over_rep"] = one["eff"][0] / rep["eff"][0] if rep["eff"][0] else None
    o["per_chain_Q_rep_over_one"] = (rep["Q"][0] / rep["n_chains"]) / (one["Q"][0] / one["n_chains"])
    o["eff_per_chain_ratio_one_over_rep"] = one["eff_per_chain"][0] / rep["eff_per_chain"][0] if rep["eff_per_chain"][0] else None
    # rule 5: A1_replica - G, combined SE over seeds (sd/sqrt(n)) and item-level paired SE
    n = 3
    se_a = rep["bits"][1] / math.sqrt(n); se_g = G["bits"][1] / math.sqrt(n)
    diff = rep["bits"][0] - G["bits"][0]
    comb = math.sqrt(se_a**2 + se_g**2)
    pr = X["paired"][task]["A1_replica-G_heat_matched"]
    o["rule5"] = {"A1_bits": rep["bits"], "G_bits": G["bits"], "diff": diff,
                  "combined_seed_SE": comb, "z_seed": diff / comb,
                  "paired_item_diff": pr["mean"], "paired_item_SE": pr["se_items"],
                  "z_item": pr["mean"] / pr["se_items"], "min_per_seed_paired": min(p[0] for p in pr["per_seed"]),
                  "Q_ratio_G_over_A1_mean": G["Q_ratio_to_ref"][0],
                  "Q_ratio_per_seed": [c["Q_G_over_Q_A1"] for c in X["G_checks"][task]],
                  "max_abs_Q_ratio_minus_1": max(abs(c["Q_G_over_Q_A1"] - 1) for c in X["G_checks"][task]),
                  "G_minus_its_untrained": G["bits"][0] - G["untrained"][0]}
    # heat fractions
    o["first_law_split"] = {a: {"Wclamp/Q": t[a]["frac_Wclamp_of_Q"][0], "Wparam/Q": t[a]["frac_Wparam_of_Q"][0],
                                "-dU/Q": t[a]["frac_negdU_of_Q"][0], "Q_tag_frac": {k: v[0] for k, v in t[a]["Q_tag_frac"].items()}}
                            for a in t if t[a]}
    # gain metric pathology: arms ranked by eff_gain vs by bits
    o["eff_gain_rank"] = sorted(((a, t[a]["eff_gain"][0], t[a]["bits"][0], t[a]["gain_bits"][0]) for a in t if t[a]),
                                key=lambda r: -r[1])
    # Landauer-equivalent exported bits
    o["landauer_bits_exported"] = {a: t[a]["Q"][0] / LN2 for a in t if t[a]}
    o["closure_rel_max_over_seeds_approx"] = {a: t[a]["closure_rel"][0] + (t[a]["closure_rel"][1] or 0) for a in t if t[a]}
    o["G_vs_A1_Wclamp_ratio"] = G["W_clamp"][0] / rep["W_clamp"][0]
    o["Ishuf_over_A1_Q"] = t["I_shuffled"]["Q"][0] / rep["Q"][0]
    out[task] = o
json.dump(out, open(os.path.join(HERE, "thermo_derived.json"), "w"), indent=1)
for task, o in out.items():
    print("==", task)
    for k, v in o.items():
        if k in ("first_law_split",):
            for a, s in v.items():
                print("   split", a, {kk: (round(vv, 4) if isinstance(vv, float) else {x: round(y, 4) for x, y in vv.items()}) for kk, vv in s.items()})
        elif k == "eff_gain_rank":
            print("   eff_gain rank (arm, eff_gain, bits, gain_bits):", [(a, round(e, 4), round(b, 3), round(g, 3)) for a, e, b, g in v])
        elif k in ("landauer_bits_exported", "closure_rel_max_over_seeds_approx"):
            print("  ", k, {a: f"{x:.3g}" for a, x in v.items()})
        else:
            print("  ", k, json.dumps(v, default=float) if isinstance(v, dict) else v)
