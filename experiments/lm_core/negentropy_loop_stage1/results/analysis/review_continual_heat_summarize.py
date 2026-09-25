#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC review: summarise review_continual_heat_timecourse.json (no runs)."""
import sys; sys.dont_write_bytecode = True
import json
import numpy as np
A = ("/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-"
     "coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/negentropy_loop/results")
g = json.load(open(A + "/analysis/review_continual_heat_timecourse.json"))
fz = json.load(open(A + "/stage1_main/stage1_T2_ts0_n3000_k4_s3_20260922_151526.json"))
R = {(r["arm"], r["init_scale"], r["seed"], r["kind"]): r for r in g["results"]}
out = {}

def bseg(r):
    tr = r["trace"]
    b = [t for t in tr if t["seg"] == "B"]
    start = [t for t in tr if t["seg"] != "B"][-1]
    Q = np.array([start["Q"]] + [t["Q"] for t in b]); Wc = np.array([start["Wc"]] + [t["Wc"] for t in b])
    Wp = np.array([start["Wp"]] + [t["Wp"] for t in b])
    return Q, Wc, Wp, start, b[-1]

for arm, init in (("A1_replica", None), ("A1_replica", 0.1), ("C_gaussian_twin", None)):
    kinds = [k for k in ("AB", "B", "shufAB", "unifAB") if (arm, init, 0, k) in R]
    print(f"\n=== {arm} init_scale={'frozen' if init is None else init} ===")
    res = {}
    for k in kinds:
        qs, wins, norms_s, norms_e = [], [], [], []
        for s in range(3):
            r = R[(arm, init, s, k)]
            assert r["error"] is None, r["error"]
            Q, Wc, Wp, st, en = bseg(r)
            qs.append([Q[-1] - Q[0], Wc[-1] - Wc[0], Wp[-1] - Wp[0]])
            wins.append(np.diff(Q))
            norms_s.append({kk: st[kk] for kk in st if kk.startswith("|")})
            norms_e.append({kk: en[kk] for kk in en if kk.startswith("|")})
            if k == "AB" and init is None:
                fq = fz["arms"][arm]["per_seed"][s]["segment_ledger"]["B"]["Q_bath"]
                print(f"  repro seed{s}: diag Q_B|A {Q[-1]-Q[0]:.3f} frozen {fq:.3f} diff {Q[-1]-Q[0]-fq:.3e}")
        res[k] = {"Q": np.array(qs), "win": np.array(wins), "ns": norms_s, "ne": norms_e}
    base = res["B"]
    for k in kinds:
        q = res[k]["Q"]; rat = q[:, 0] / base["Q"][:, 0]
        print(f"  {k:7s} Q_B per seed {np.round(q[:,0]).tolist()} mean {q[:,0].mean():.0f} | ratio to scratch {np.round(rat,3).tolist()} "
              f"mean {rat.mean():.3f} sd {rat.std(ddof=1):.3f} | Wclamp {q[:,1].mean():.0f} Wparam {q[:,2].mean():.0f}")
        out[f"{arm}/{init}/{k}"] = {"Q_B": q[:, 0].tolist(), "ratio_to_scratch": rat.tolist(),
                                    "Wclamp_B": q[:, 1].tolist(), "Wparam_B": q[:, 2].tolist()}
    # time course: per-50 windows, seed-mean
    wb = base["win"].mean(0)
    print("  window heat (seed mean), samples 1-50,51-100,...: scratch B", np.round(wb[:6]).tolist(), "... last4", np.round(wb[-4:]).tolist())
    for k in kinds:
        if k == "B":
            continue
        wk = res[k]["win"].mean(0)
        gap = wb - wk
        tot = gap.sum()
        print(f"  {k:7s} windows", np.round(wk[:6]).tolist(), "... last4", np.round(wk[-4:]).tolist())
        c = np.cumsum(gap) / tot
        print(f"     gap(scratch-{k}) total {tot:.0f}; share in first 100 samples {c[1]:.3f}, first 200 {c[3]:.3f}, first 500 {c[9]:.3f}; "
              f"gap in last 500 samples {gap[10:].sum():.0f} ({gap[10:].sum()/tot:.3f})")
        # last-half ratio
        lh = res[k]["win"][:, 10:].sum(1) / base["win"][:, 10:].sum(1)
        fh = res[k]["win"][:, :2].sum(1) / base["win"][:, :2].sum(1)
        print(f"     ratio samples 1-100: {np.round(fh,3).tolist()}; ratio samples 501-1000: {np.round(lh,3).tolist()} mean {lh.mean():.3f}")
        out[f"{arm}/{init}/{k}"].update({"share_gap_first100": float(c[1]), "share_gap_first200": float(c[3]),
                                          "ratio_last500": lh.tolist(), "ratio_first100": fh.tolist()})
    for k in kinds:
        ns = res[k]["ns"]; ne = res[k]["ne"]
        keys = [kk for kk in ns[0]]
        print(f"  norms {k:7s} at B start:", {kk: round(float(np.mean([n[kk] for n in ns])), 3) for kk in keys},
              " at B end:", {kk: round(float(np.mean([n[kk] for n in ne])), 3) for kk in keys})
json.dump(out, open(A + "/analysis/review_continual_heat_summary.json", "w"), indent=1)
