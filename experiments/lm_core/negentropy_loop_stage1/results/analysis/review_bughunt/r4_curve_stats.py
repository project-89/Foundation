#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC. Review of bughunt.md, R4: paired statistics over the R3 curves (VAL only).
Writes only results/analysis/review_bughunt/r4_curve_stats.json."""
import json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
out = {}
A = {s: np.load(os.path.join(H, f"r3_T3_A1_replica_s{s}.npz")) for s in (0, 1, 2)}
Cg = {0: None}
Cg.update({s: np.load(os.path.join(H, f"r3_T3_C_gaussian_twin_s{s}.npz")) for s in (1, 2)})
for s in (0, 1, 2):
    d = A[s]["val_heldout/n9000"] - A[s]["val_heldout/n3000"]
    out[f"A1_s{s}_heldout_9000_minus_3000"] = {"mean": float(d.mean()), "se_items": float(d.std(ddof=1) / np.sqrt(d.size))}
    j = json.load(open(os.path.join(H, f"r3_T3_A1_replica_s{s}.json")))
    out[f"A1_s{s}_curve"] = j["curve"]
for n in (3000, 6000, 9000):
    ho = np.array([A[s][f"val_heldout/n{n}"].mean() for s in (0, 1, 2)])
    iv = np.array([A[s][f"val/n{n}"].mean() for s in (0, 1, 2)])
    out[f"A1_n{n}"] = {"heldout_per_seed": ho.tolist(), "heldout_mean": float(ho.mean()),
                       "heldout_sd": float(ho.std(ddof=1)), "indist_per_seed": iv.tolist(), "indist_mean": float(iv.mean())}
    cs = [json.load(open(os.path.join(H, "..", "bughunt", "d1_T3_C_sel.json")))]
    c0 = {r["n"]: r["val_heldout"]["bits"] for r in cs[0]["curve"]}
    ch = [c0[n]] + [float(Cg[s][f"val_heldout/n{n}"].mean()) for s in (1, 2)]
    out[f"C_n{n}"] = {"heldout_per_seed": ch, "heldout_mean": float(np.mean(ch))}
    out[f"gap_A1_minus_C_n{n}"] = float(ho.mean() - np.mean(ch))
# pooled per-seed rise
r = np.array([out[f"A1_s{s}_heldout_9000_minus_3000"]["mean"] for s in (0, 1, 2)])
out["A1_heldout_rise_9000_minus_3000_seeds"] = {"per_seed": r.tolist(), "mean": float(r.mean()),
                                               "se_seeds": float(r.std(ddof=1) / np.sqrt(3))}
json.dump(out, open(os.path.join(H, "r4_curve_stats.json"), "w"), indent=1)
for k, v in out.items():
    if "curve" in k: continue
    print(k, json.dumps(v)[:300])
