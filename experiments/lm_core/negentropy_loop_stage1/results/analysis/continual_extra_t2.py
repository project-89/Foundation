#!/usr/bin/env python3
"""POST-HOC: ledger channel split (W_clamp, W_param) for B with/without A and A' with/without
history, and the normalised retention fraction r = (A_after_B - Bonly_on_A)/(A_after_A - Bonly_on_A)
per seed. Reads frozen JSON + continual_diag_t2.json; writes continual_extra_t2.json."""
import json, numpy as np
R = ("/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-"
     "coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/negentropy_loop/results")
d = json.load(open(R + "/stage1_main/stage1_T2_ts0_n3000_k4_s3_20260922_151526.json"))
dk = json.load(open(R + "/stage1_kv_matched/stage1_T2_ts0_n3000_k4_s3_20260922_161312.json"))
g = json.load(open(R + "/analysis/continual_diag_t2.json"))
arms = dict(d["arms"]); arms["F_kv_m456"] = dk["arms"]["F_kv"]
diag = {(r["arm"], r["seed"], r["kind"]): r for r in g["results"]}
out = {}
for arm in sorted({k[0] for k in diag}):
    ps = {p["seed"]: p for p in arms[arm]["per_seed"]}
    o = {}
    if ps[0].get("segment_ledger"):
        for ch in ("W_clamp", "W_param", "Q_bath"):
            o[ch] = {"B_withA": [ps[s]["segment_ledger"]["B"][ch] for s in range(3)],
                     "B_scratch": [diag[(arm, s, "scratchB")]["ledger"][ch] for s in range(3)],
                     "Ap_hist": [ps[s]["segment_ledger"]["Aprime"][ch] for s in range(3)],
                     "Ap_scratch": [diag[(arm, s, "scratchAp")]["ledger"][ch] for s in range(3)],
                     "A_scratch": [ps[s]["segment_ledger"]["A"][ch] for s in range(3)]}
        # closure residual of the B-segment ledger: dU not stored per segment; report Q-(Wc+Wp) gap
        o["n_chains"] = diag[(arm, 0, "scratchB")].get("n_chains")
        o["closure_rel_scratch"] = [diag[(arm, s, k)].get("closure_rel") for s in range(3) for k in ("scratchB", "scratchAp")]
    if diag[(arm, 0, "scratchB")].get("scores"):
        r = []
        for s in range(3):
            aa = ps[s]["eval_points"]["A_after_A"]["bits"]; ab = ps[s]["eval_points"]["A_after_B"]["bits"]
            bo = diag[(arm, s, "scratchB")]["scores"]["trained_A"]["bits"]
            r.append((ab - bo) / (aa - bo))
        o["retention_fraction"] = {"per_seed": r, "mean": float(np.mean(r)), "sd": float(np.std(r, ddof=1))}
    out[arm] = o
json.dump(out, open(R + "/analysis/continual_extra_t2.json", "w"), indent=1)
for arm, o in out.items():
    s = f"{arm:20s}"
    if "retention_fraction" in o:
        rf = o["retention_fraction"]; s += f" retention r {rf['mean']:+.3f}±{rf['sd']:.3f} {np.round(rf['per_seed'],3).tolist()}"
    if "W_clamp" in o:
        for ch in ("W_clamp", "W_param", "Q_bath"):
            m = {k: np.mean(v) for k, v in o[ch].items()}
            s += f"\n    {ch:8s} A {m['A_scratch']:.4g} | B|A {m['B_withA']:.4g} B|scr {m['B_scratch']:.4g} | A'|AB {m['Ap_hist']:.4g} A'|scr {m['Ap_scratch']:.4g}"
        s += f"\n    closure_rel(scratch runs) max {max(o['closure_rel_scratch']):.1e}"
    print(s)
