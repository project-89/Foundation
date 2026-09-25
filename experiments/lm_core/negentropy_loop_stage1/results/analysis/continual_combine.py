#!/usr/bin/env python3
"""POST-HOC: combine the frozen stage-1 T2/T3 results with the EXPLORATORY diagnostics
(continual_diag_t2.json / continual_diag_t3.json). Read-only on everything except
results/analysis/continual_combined.json. Prints the tables used in continual.md."""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import json  # noqa: E402

import numpy as np  # noqa: E402

ROOT = ("/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-"
        "intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/"
        "scratchpad/negentropy_loop")
sys.path.insert(0, ROOT)
from negloop.world import _eval_set, _rng, make_task  # noqa: E402

R = ROOT + "/results"
A = R + "/analysis"
MAIN_T2 = R + "/stage1_main/stage1_T2_ts0_n3000_k4_s3_20260922_151526"
KVM_T2 = R + "/stage1_kv_matched/stage1_T2_ts0_n3000_k4_s3_20260922_161312"
MAIN_T3 = R + "/stage1_main/stage1_T3_ts0_n3000_k4_s3_20260922_151526"
KVM_T3 = R + "/stage1_kv_matched/stage1_T3_ts0_n3000_k4_s3_20260922_161312"
LN2 = np.log(2.0)


def msd(v):
    v = np.asarray(v, float)
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else None,
            "per_seed": [float(x) for x in v]}


def ise(x):
    x = np.asarray(x, float)
    return float(x.std(ddof=1) / np.sqrt(len(x)))


def comb_se(item_se, sd, n=3):
    """Conservative SE of a 3-seed mean: item SE of the seed-mean vector and seed sd / sqrt(n)."""
    return float(np.sqrt(item_se ** 2 + (sd or 0.0) ** 2 / n))


def t2():
    d = json.load(open(MAIN_T2 + ".json"))
    z = np.load(MAIN_T2 + "_items.npz")
    dk = json.load(open(KVM_T2 + ".json"))
    zk = np.load(KVM_T2 + "_items.npz")
    g = json.load(open(A + "/continual_diag_t2.json"))
    gz = np.load(A + "/continual_diag_t2_items.npz")
    arms = dict(d["arms"])
    arms["F_kv_m456"] = dk["arms"]["F_kv"]

    def fz(arm, s, ep):
        if arm == "F_kv_m456":
            return zk[f"F_kv/seed{s}/{ep}"].astype(float)
        return z[f"{arm}/seed{s}/{ep}"].astype(float)

    task = make_task("T2", {"n_train": 3000}, 0)
    r = _rng(0, 3)
    lab = {}
    for w in ("A", "B", "Aprime"):
        es, l = _eval_set(task["worlds"][w], 600, task["cue_mask"], r)
        assert np.array_equal(es[0], task["test_sets"][w][0])
        lab[w] = l
    kept = [p for p in range(4) if p not in set(int(v) for v in task["revised_prototypes"])]

    res = {}
    diag = {}
    for rr in g["results"]:
        if rr["error"]:
            print("DIAG ERROR", rr["arm"], rr["seed"], rr["kind"], rr["error"])
        diag[(rr["arm"], rr["seed"], rr["kind"])] = rr
    arm_list = sorted({k[0] for k in diag})
    for arm in arm_list:
        a = arms[arm]
        ps = {p["seed"]: p for p in a["per_seed"]}
        out = {"repro": {}}
        # --- reproduction checks
        dA, dL, dU = [], [], []
        for s in (0, 1, 2):
            j1 = diag.get((arm, s, "withA"))
            if j1 and j1.get("scores"):
                dA.append(abs(j1["scores"]["trained_A"]["bits"] - ps[s]["eval_points"]["A_after_A"]["bits"]))
            if j1 and j1.get("ledger") and ps[s].get("segment_ledger"):
                dL.append(max(abs(j1["ledger"][k] - ps[s]["segment_ledger"]["A"][k])
                              for k in ("Q_bath", "W_param", "W_clamp")))
            j3 = diag.get((arm, s, "scratchAp"))
            if j3 and j3.get("scores") and ps[s].get("untrained_test"):
                dU.append(abs(j3["scores"]["untrained_Aprime"]["bits"] - ps[s]["untrained_test"]["bits"]))
        out["repro"] = {"max_abs_diff_A_after_A_bits": max(dA) if dA else None,
                        "max_abs_diff_segA_ledger": max(dL) if dL else None,
                        "max_abs_diff_untrained_Aprime_bits": max(dU) if dU else None,
                        "n_checked": [len(dA), len(dL), len(dU)]}
        # --- ledgers: B with vs without A; A' with vs without history
        if ps[0].get("segment_ledger") and diag[(arm, 0, "scratchB")].get("ledger"):
            QA = [ps[s]["segment_ledger"]["A"]["Q_bath"] for s in (0, 1, 2)]
            QB = [ps[s]["segment_ledger"]["B"]["Q_bath"] for s in (0, 1, 2)]
            QAp = [ps[s]["segment_ledger"]["Aprime"]["Q_bath"] for s in (0, 1, 2)]
            QBs = [diag[(arm, s, "scratchB")]["ledger"]["Q_bath"] for s in (0, 1, 2)]
            QAps = [diag[(arm, s, "scratchAp")]["ledger"]["Q_bath"] for s in (0, 1, 2)]
            WpB = [ps[s]["segment_ledger"]["B"]["W_param"] for s in (0, 1, 2)]
            WpBs = [diag[(arm, s, "scratchB")]["ledger"]["W_param"] for s in (0, 1, 2)]
            out["ledger"] = {
                "Q_A_scratch": msd(QA), "Q_B_withA": msd(QB), "Q_B_scratch": msd(QBs),
                "Q_Ap_withAB": msd(QAp), "Q_Ap_scratch": msd(QAps),
                "ratio_QB_withA_over_scratch": msd(np.array(QB) / np.array(QBs)),
                "ratio_QAp_hist_over_scratch": msd(np.array(QAp) / np.array(QAps)),
                "ratio_QBscratch_over_QAscratch": msd(np.array(QBs) / np.array(QA)),
                "ratio_QB_withA_over_QAp_withAB": msd(np.array(QB) / np.array(QAp)),
                "Wp_B_withA": msd(WpB), "Wp_B_scratch": msd(WpBs),
                "n_chains": diag[(arm, 0, "scratchB")].get("n_chains")}
        # --- bits
        if diag[(arm, 0, "scratchB")].get("scores"):
            def dz(s, kind, key):
                return gz[f"{arm}/seed{s}/{kind}/{key}"].astype(float)
            # B learned with A (frozen) vs without A (diag): same B items, same predict rng
            dBB = [fz(arm, s, "B_after_B") - dz(s, "scratchB", "trained_B") for s in (0, 1, 2)]
            out["BB_withA_minus_scratch"] = {**msd([x.mean() for x in dBB]), "item_se": ise(np.mean(dBB, 0))}
            out["BB_scratch"] = msd([dz(s, "scratchB", "trained_B").mean() for s in (0, 1, 2)])
            # residual trace of A after B: A_after_B (frozen) - A scored by a B-only model (diag)
            dAB = [fz(arm, s, "A_after_B") - dz(s, "scratchB", "trained_A") for s in (0, 1, 2)]
            out["AB_minus_Bonly_on_A"] = {**msd([x.mean() for x in dAB]), "item_se": ise(np.mean(dAB, 0))}
            out["Bonly_on_A"] = msd([dz(s, "scratchB", "trained_A").mean() for s in (0, 1, 2)])
            la = lab["A"]
            bo = np.mean([dz(s, "scratchB", "trained_A") for s in (0, 1, 2)], 0)
            ab = np.mean([fz(arm, s, "A_after_B") for s in (0, 1, 2)], 0)
            out["A_by_proto_AB_vs_Bonly"] = {int(p): [float(ab[la == p].mean()), float(bo[la == p].mean())]
                                             for p in range(4)}
            out["untrained_A"] = msd([dz(s, "scratchB", "untrained_A").mean() for s in (0, 1, 2)])
            out["untrained_B"] = msd([dz(s, "scratchB", "untrained_B").mean() for s in (0, 1, 2)])
            # A' with history (frozen) vs from scratch (diag); split kept / revised prototypes
            dAp = [fz(arm, s, "Aprime_after_Aprime") - dz(s, "scratchAp", "trained_Aprime") for s in (0, 1, 2)]
            m = np.isin(lab["Aprime"], kept)
            dm = np.mean(dAp, 0)
            out["ApAp_hist_minus_scratch"] = {**msd([x.mean() for x in dAp]), "item_se": ise(dm),
                                              "kept": float(dm[m].mean()), "kept_se": ise(dm[m]),
                                              "revised": float(dm[~m].mean()), "revised_se": ise(dm[~m])}
            out["ApAp_scratch"] = msd([dz(s, "scratchAp", "trained_Aprime").mean() for s in (0, 1, 2)])
            # information gained on B during the B segment, with vs without A
            if (arm, 0, "withA") in diag and diag[(arm, 0, "withA")].get("scores"):
                pre = [dz(s, "withA", "trained_B").mean() for s in (0, 1, 2)]
                out["B_before_B_givenA"] = msd(pre)
                gain_w = [fz(arm, s, "B_after_B").mean() - pre[i] for i, s in enumerate((0, 1, 2))]
                out["dI_B_withA"] = msd(gain_w)
            gain_s = [dz(s, "scratchB", "trained_B").mean() - dz(s, "scratchB", "untrained_B").mean()
                      for s in (0, 1, 2)]
            out["dI_B_scratch"] = msd(gain_s)
            if "ledger" in out and "dI_B_withA" in out:
                QB = np.array(out["ledger"]["Q_B_withA"]["per_seed"])
                QBs = np.array(out["ledger"]["Q_B_scratch"]["per_seed"])
                out["eff_B_withA"] = msd(LN2 * np.array(out["dI_B_withA"]["per_seed"]) / (QB / 1000))
                out["eff_B_scratch"] = msd(LN2 * np.array(gain_s) / (QBs / 1000))
        res[arm] = out
    return res


def t3():
    g = json.load(open(A + "/continual_diag_t3.json"))
    gz = np.load(A + "/continual_diag_t3_items.npz")
    d = json.load(open(MAIN_T3 + ".json"))
    dk = json.load(open(KVM_T3 + ".json"))
    arms = dict(d["arms"])
    arms["F_kv_m456"] = dk["arms"]["F_kv"]
    out = {"bayes": g["bayes"], "arms": {}}
    by = {}
    for rr in g["results"]:
        if rr["error"]:
            print("DIAG T3 ERROR", rr["arm"], rr["seed"], rr["error"])
        by.setdefault(rr["arm"], []).append(rr)
    for arm, rows in by.items():
        ps = {p["seed"]: p for p in arms[arm]["per_seed"]}
        rep = max(abs(rr["bits"]["held_full"] - ps[rr["seed"]]["test"]["bits"]) for rr in rows)
        o = {"repro_max_abs_diff_heldout": rep}
        keys = ["held_full", "indist_full", "held_block", "indist_block"]
        for kk in keys:
            if f"{arm}/seed0/{kk}" in gz.files:
                it = [gz[f"{arm}/seed{s}/{kk}"].astype(float) for s in (0, 1, 2)]
                o[kk] = {**msd([x.mean() for x in it]), "item_se": ise(np.mean([x.mean(1) for x in it], 0)),
                         "per_coord": [float(v) for v in np.mean([x.mean(0) for x in it], 0)]}
        def pdiff(a, b):
            ds = [gz[f"{arm}/seed{s}/{a}"].astype(float).mean(1) - gz[f"{arm}/seed{s}/{b}"].astype(float).mean(1)
                  for s in (0, 1, 2)]
            return {**msd([x.mean() for x in ds]), "item_se": ise(np.mean(ds, 0))}
        if "held_block" in o:
            o["held_block_minus_full"] = pdiff("held_block", "held_full")
            o["indist_block_minus_full"] = pdiff("indist_block", "indist_full")
        o["drop_indist_minus_held_full"] = o["indist_full"]["mean"] - o["held_full"]["mean"]
        o["held_over_indist"] = o["held_full"]["mean"] / o["indist_full"]["mean"] if o["indist_full"]["mean"] > 0 else None
        o["frozen_val_in_distribution"] = msd([ps[s]["val_in_distribution"]["bits"] for s in (0, 1, 2)])
        out["arms"][arm] = o
    return out


def main():
    import os
    res = {"_note": "POST-HOC combination of frozen stage-1 results and EXPLORATORY diagnostics",
           "T2": t2()}
    if os.path.exists(A + "/continual_diag_t3.json"):
        res["T3"] = t3()
    json.dump(res, open(A + "/continual_combined.json", "w"), indent=1)
    T2 = res["T2"]
    print("=== T2 reproduction checks")
    for arm, o in T2.items():
        print(f"{arm:20s}", o["repro"])
    print("\n=== T2 ledgers: Q_A(scratch) Q_B|A Q_B|scratch ratio(B|A / B|scr) Q_A'|AB Q_A'|scr ratio  QBscr/QA")
    for arm, o in T2.items():
        L = o.get("ledger")
        if not L:
            continue
        f = lambda x: f"{x['mean']:.4g}"
        print(f"{arm:20s} {f(L['Q_A_scratch'])} {f(L['Q_B_withA'])} {f(L['Q_B_scratch'])} "
              f"{L['ratio_QB_withA_over_scratch']['mean']:.3f}±{L['ratio_QB_withA_over_scratch']['sd']:.3f} {[round(v,3) for v in L['ratio_QB_withA_over_scratch']['per_seed']]} | "
              f"{f(L['Q_Ap_withAB'])} {f(L['Q_Ap_scratch'])} {L['ratio_QAp_hist_over_scratch']['mean']:.3f}±{L['ratio_QAp_hist_over_scratch']['sd']:.3f} | "
              f"{L['ratio_QBscratch_over_QAscratch']['mean']:.3f}±{L['ratio_QBscratch_over_QAscratch']['sd']:.3f} | B|A / A'|AB {L['ratio_QB_withA_over_QAp_withAB']['mean']:.3f} | Wp B|A {L['Wp_B_withA']['mean']:.4g} scr {L['Wp_B_scratch']['mean']:.4g}")
    print("\n=== T2 bits: BB scratch, BB(withA)-BB(scratch), Bonly-on-A, AB - Bonly(A), A'A' scratch, A'A'(hist)-scratch [kept / revised]")
    for arm, o in T2.items():
        if "BB_scratch" not in o:
            continue
        def pm(x):
            return f"{x['mean']:+.3f}(sd{x['sd']:.3f},ise{x['item_se']:.3f})"
        ap = o["ApAp_hist_minus_scratch"]
        print(f"{arm:20s} BBscr {o['BB_scratch']['mean']:+.3f} | dBB {pm(o['BB_withA_minus_scratch'])} | Bonly@A {o['Bonly_on_A']['mean']:+.3f} | "
              f"AB-Bonly {pm(o['AB_minus_Bonly_on_A'])} | A'scr {o['ApAp_scratch']['mean']:+.3f} | dA' {pm(ap)} kept {ap['kept']:+.3f}±{ap['kept_se']:.3f} rev {ap['revised']:+.3f}±{ap['revised_se']:.3f}")
    print("\n=== T2 information gained on B in segment B, and per heat (nats/coord per k_B/sample)")
    for arm, o in T2.items():
        if "dI_B_scratch" not in o:
            continue
        s = f"{arm:20s} untrained A {o['untrained_A']['mean']:+.3f} B {o['untrained_B']['mean']:+.3f} | "
        if "dI_B_withA" in o:
            s += f"B before B|A {o['B_before_B_givenA']['mean']:+.3f} dI_B|A {o['dI_B_withA']['mean']:+.3f} | "
        s += f"dI_B|scr {o['dI_B_scratch']['mean']:+.3f}"
        if "eff_B_withA" in o:
            s += f" | eff|A {o['eff_B_withA']['mean']:.2e} eff|scr {o['eff_B_scratch']['mean']:.2e}"
        print(s)
    print("\n=== A by prototype: A_after_B vs B-only model on A")
    for arm, o in T2.items():
        if "A_by_proto_AB_vs_Bonly" in o:
            print(f"{arm:20s}", " ".join(f"p{p}:{v[0]:+.2f}/{v[1]:+.2f}" for p, v in o["A_by_proto_AB_vs_Bonly"].items()))
    if "T3" not in res:
        return
    T3 = res["T3"]
    print("\n=== T3 Bayes refs")
    for k, v in T3["bayes"].items():
        print(f"  {k:28s} {v['bits']:+.3f} {np.round(v['per_coord'], 3).tolist()}")
    print("\n=== T3 arms: held_full (repro) | indist_full | drop | held/in | held_block | block-full(held) | indist_block | block-full(indist) | frozen val-in")
    for arm, o in T3["arms"].items():
        s = (f"{arm:20s} rep{o['repro_max_abs_diff_heldout']:.1e} held {o['held_full']['mean']:+.3f}±{o['held_full']['sd']:.3f} "
             f"in {o['indist_full']['mean']:+.3f}±{o['indist_full']['sd']:.3f}(ise{o['indist_full']['item_se']:.3f}) "
             f"drop {o['drop_indist_minus_held_full']:+.3f} ratio {o['held_over_indist'] if o['held_over_indist'] is None else round(o['held_over_indist'],2)}")
        if "held_block" in o:
            s += (f" | hb {o['held_block']['mean']:+.3f} hb-hf {o['held_block_minus_full']['mean']:+.3f}(sd{o['held_block_minus_full']['sd']:.3f},ise{o['held_block_minus_full']['item_se']:.3f})"
                  f" ib {o['indist_block']['mean']:+.3f} ib-if {o['indist_block_minus_full']['mean']:+.3f}(ise{o['indist_block_minus_full']['item_se']:.3f})")
        s += f" | frozen val-in {o['frozen_val_in_distribution']['mean']:+.3f}"
        print(s)
        print(" " * 22, "per-coord held", np.round(o["held_full"]["per_coord"], 3).tolist(), "in", np.round(o["indist_full"]["per_coord"], 3).tolist(),
              ("hb " + str(np.round(o["held_block"]["per_coord"], 3).tolist())) if "held_block" in o else "")


if __name__ == "__main__":
    main()
