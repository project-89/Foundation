#!/usr/bin/env python3
"""POST-HOC ANALYSIS OF THE FROZEN STAGE-1 RUN (T2 continual, T3 composition). Read-only.

Reads results/stage1_main/*T2*, *T3* (JSON + per-item npz) and results/stage1_kv_matched/*T2*,
*T3*. Regenerates the T2/T3 task objects with negloop.world.make_task (deterministic, same spec
as the runner: {'n_train': 3000}, seed 0) ONLY to recover item labels (which prototype generated
each test item) and exact per-item Bayes scores; the regenerated cue arrays are checked
bit-identical against the task. No learner is trained here. Writes
results/analysis/continual_frozen_numbers.json and prints tables.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True  # never write .pyc into the frozen negloop tree

import json  # noqa: E402
import os  # noqa: E402

import numpy as np  # noqa: E402

ROOT = ("/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-"
        "intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/"
        "scratchpad/negentropy_loop")
sys.path.insert(0, ROOT)
from negloop.metrics import predictive_info_items  # noqa: E402
from negloop.world import _eval_set, _rng, make_task  # noqa: E402

R = ROOT + "/results"
OUT = R + "/analysis/continual_frozen_numbers.json"
MAIN_T2 = R + "/stage1_main/stage1_T2_ts0_n3000_k4_s3_20260922_151526"
MAIN_T3 = R + "/stage1_main/stage1_T3_ts0_n3000_k4_s3_20260922_151526"
KVM_T2 = R + "/stage1_kv_matched/stage1_T2_ts0_n3000_k4_s3_20260922_161312"
KVM_T3 = R + "/stage1_kv_matched/stage1_T3_ts0_n3000_k4_s3_20260922_161312"
EPS = ["A_after_A", "A_after_B", "B_after_B", "Aprime_after_Aprime"]
KVM = "F_kv_m456"


def load(prefix):
    return json.load(open(prefix + ".json")), np.load(prefix + "_items.npz")


def mean_sd(v):
    v = np.asarray(v, dtype=float)
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else None,
            "per_seed": [float(x) for x in v]}


def item_se(x):
    x = np.asarray(x, dtype=float)
    return float(x.std(ddof=1) / np.sqrt(len(x)))


def main():
    out = {"_note": "POST-HOC analysis of frozen stage-1 results; every number computed from the "
                    "files named in _sources.",
           "_sources": [MAIN_T2 + ".json", MAIN_T2 + "_items.npz", MAIN_T3 + ".json",
                        MAIN_T3 + "_items.npz", KVM_T2 + ".json", KVM_T2 + "_items.npz",
                        KVM_T3 + ".json", KVM_T3 + "_items.npz"]}

    # ------------------------------------------------------------------ T2
    d2, z2 = load(MAIN_T2)
    k2, zk2 = load(KVM_T2)
    arms = dict(d2["arms"])
    arms[KVM] = k2["arms"]["F_kv"]

    def items(arm, s, ep):
        if arm == KVM:
            return zk2[f"F_kv/seed{s}/{ep}"].astype(float)
        return z2[f"{arm}/seed{s}/{ep}"].astype(float)

    task2 = make_task("T2", {"n_train": 3000}, 0)
    # labels of the test items: replay r_test exactly as make_task does (A, B, Aprime order)
    r_test = _rng(0, 3)
    labels2 = {}
    for w in ("A", "B", "Aprime"):
        es, lab = _eval_set(task2["worlds"][w], 600, task2["cue_mask"], r_test)
        assert np.array_equal(es[0], task2["test_sets"][w][0]), w
        assert np.array_equal(es[2], task2["test_sets"][w][2]), w
        labels2[w] = lab
    revised = [int(v) for v in task2["revised_prototypes"]]
    kept = [p for p in range(4) if p not in revised]
    # per-item Bayes on each eval point
    bayes_items2 = {}
    for ep in task2["eval_points"]:
        w = ep["world"]
        cue, mask, tg = task2["test_sets"][w]
        pr = task2["worlds"][w].bayes_predict(cue, mask, 16)
        bayes_items2[ep["label"]] = predictive_info_items(pr, tg, task2["priors"][w]).mean(1)
    for lab in EPS:
        assert abs(bayes_items2[lab].mean() - d2["bayes"]["eval_points_test"][lab]["bits"]) < 1e-9

    t2 = {"revised_prototypes": revised, "kept_prototypes": kept,
          "bayes": {lab: float(bayes_items2[lab].mean()) for lab in EPS},
          "arms": {}}
    # check the headline A' value reproduces from the items file
    for arm, a in arms.items():
        seeds = [ps["seed"] for ps in a["per_seed"]]
        rec = {"hp": a["selection"]["selected_hp"], "selection_mode": a["selection"]["mode"],
               "seeds": seeds}
        for ep in EPS:
            per = [ps["eval_points"][ep]["bits"] for ps in a["per_seed"]]
            it = [items(arm, s, ep) for s in seeds]
            for s_i, s in enumerate(seeds):
                assert abs(it[s_i].mean() - per[s_i]) < 1e-5, (arm, ep, s)
            rec[ep] = mean_sd(per)
            rec[ep]["item_se_seedmean"] = item_se(np.mean(it, 0))
        # forgetting: paired over the same A test items and the same predict rng
        fz = [items(arm, s, "A_after_A") - items(arm, s, "A_after_B") for s in seeds]
        rec["forgetting"] = mean_sd([f.mean() for f in fz])
        rec["forgetting"]["item_se_seedmean"] = item_se(np.mean(fz, 0))
        rec["A_after_B_minus_prior"] = rec["A_after_B"]["mean"]
        # A' split: kept vs revised prototypes (A' items; paired Bayes on the same items)
        lab = labels2["Aprime"]
        mk = np.isin(lab, kept)
        ap = np.mean([items(arm, s, "Aprime_after_Aprime") for s in seeds], 0)
        bay = bayes_items2["Aprime_after_Aprime"]
        rec["Aprime_split"] = {
            "n_kept": int(mk.sum()), "n_revised": int((~mk).sum()),
            "kept_bits": float(ap[mk].mean()), "revised_bits": float(ap[~mk].mean()),
            "kept_gap_to_bayes": float((bay[mk] - ap[mk]).mean()),
            "revised_gap_to_bayes": float((bay[~mk] - ap[~mk]).mean()),
        }
        g = (bay - ap)
        dk = g[mk].mean() - g[~mk].mean()
        se = np.sqrt(g[mk].var(ddof=1) / mk.sum() + g[~mk].var(ddof=1) / (~mk).sum())
        rec["Aprime_split"]["gap_kept_minus_gap_revised"] = float(dk)
        rec["Aprime_split"]["gap_kept_minus_gap_revised_se"] = float(se)
        # per-prototype A_after_A and A_after_B (A test items)
        la = labels2["A"]
        aa = np.mean([items(arm, s, "A_after_A") for s in seeds], 0)
        ab = np.mean([items(arm, s, "A_after_B") for s in seeds], 0)
        rec["A_by_proto"] = {int(p): {"n": int((la == p).sum()),
                                      "A_after_A": float(aa[la == p].mean()),
                                      "A_after_B": float(ab[la == p].mean()),
                                      "bayes": float(bayes_items2["A_after_A"][la == p].mean()),
                                      "kept_in_Aprime": p in kept}
                             for p in range(4)}
        # segment ledgers
        segl = [ps.get("segment_ledger") for ps in a["per_seed"]]
        if segl[0]:
            nch = a["per_seed"][0]["thermo"]["n_chains"]
            L = {}
            for sg in ("A", "B", "Aprime"):
                L[sg] = {k: mean_sd([sl[sg][k] for sl in segl]) for k in ("Q_bath", "W_param",
                                                                         "W_clamp")}
                L[sg]["Q_per_chain_sample"] = mean_sd([sl[sg]["Q_bath"] / (1000 * nch)
                                                       for sl in segl])
            L["n_chains"] = nch
            L["ratio_QB_over_QA"] = mean_sd([sl["B"]["Q_bath"] / sl["A"]["Q_bath"] for sl in segl])
            L["ratio_QAp_over_QA"] = mean_sd([sl["Aprime"]["Q_bath"] / sl["A"]["Q_bath"]
                                              for sl in segl])
            L["ratio_QB_over_QAp"] = mean_sd([sl["B"]["Q_bath"] / sl["Aprime"]["Q_bath"]
                                              for sl in segl])
            L["closure_rel_total"] = mean_sd([ps["thermo"]["closure_rel"] for ps in a["per_seed"]])
            rec["segment_ledger"] = L
        t2["arms"][arm] = rec

    # rule 6a: forgetting of each oscillator arm vs D (paired items, seed-matched)
    def paired_forget_vs(arm, ref="D_backprop"):
        ds = []
        for s in (0, 1, 2):
            fa = items(arm, s, "A_after_A") - items(arm, s, "A_after_B")
            fr = items(ref, s, "A_after_A") - items(ref, s, "A_after_B")
            ds.append(fa - fr)
        per_seed = [x.mean() for x in ds]
        return {"diff_forgetting_arm_minus_D": mean_sd(per_seed),
                "item_se_seedmean": item_se(np.mean(ds, 0))}

    def paired_level_vs(arm, ep, ref="D_backprop"):
        ds = [items(arm, s, ep) - items(ref, s, ep) for s in (0, 1, 2)]
        return {"diff": mean_sd([x.mean() for x in ds]), "item_se_seedmean": item_se(np.mean(ds, 0))}

    t2["rule6a"] = {arm: paired_forget_vs(arm) for arm in
                    ("A1_replica", "A1_onebody", "B_precise", "C_gaussian_twin", "E_reservoir_pos",
                     "E_reservoir_signed", "F_kv", KVM)}
    t2["A_after_B_vs_D"] = {arm: paired_level_vs(arm, "A_after_B") for arm in
                            ("A1_replica", "A1_onebody", "B_precise", "C_gaussian_twin")}
    out["T2"] = t2

    # ------------------------------------------------------------------ T3
    d3, z3 = load(MAIN_T3)
    k3, zk3 = load(KVM_T3)
    arms3 = dict(d3["arms"])
    arms3[KVM] = k3["arms"]["F_kv"]

    def items3(arm, s):
        if arm == KVM:
            return zk3[f"F_kv/seed{s}/test"].astype(float)
        return z3[f"{arm}/seed{s}/test"].astype(float)

    task3 = make_task("T3", {"n_train": 3000}, 0)
    t3 = {"bayes": {k: v["bits"] for k, v in d3["bayes"].items()},
          "train_combos": task3["train_combos"].tolist(),
          "heldout_combos": task3["heldout_combos"].tolist(), "arms": {}}
    for arm, a in arms3.items():
        seeds = [ps["seed"] for ps in a["per_seed"]]
        held = [ps["test"]["bits"] for ps in a["per_seed"]]
        pc = np.array([ps["test"]["per_coord"] for ps in a["per_seed"]])
        ind = [ps["val_in_distribution"]["bits"] for ps in a["per_seed"]]
        it = [items3(arm, s) for s in seeds]
        for s_i in range(len(seeds)):
            assert abs(it[s_i].mean() - held[s_i]) < 1e-5
        rec = {"hp": a["selection"]["selected_hp"], "heldout_test": mean_sd(held),
               "heldout_item_se_seedmean": item_se(np.mean(it, 0)),
               "heldout_per_coord_mean": [float(v) for v in pc.mean(0)],
               "val_in_distribution": mean_sd(ind),
               "val_in_dist_item_se_mean": float(np.mean([ps["val_in_distribution"]["se"]
                                                          for ps in a["per_seed"]])),
               "selected_val_score_seed1000": a["selection"].get("selected_val_score")}
        rec["drop_in_minus_held"] = rec["val_in_distribution"]["mean"] - rec["heldout_test"]["mean"]
        rec["held_frac_of_factorized_bayes"] = rec["heldout_test"]["mean"] / d3["bayes"]["test_factorized"]["bits"]
        rec["in_frac_of_trainworld_bayes_val"] = rec["val_in_distribution"]["mean"] / d3["bayes"]["val_train_world"]["bits"]
        t3["arms"][arm] = rec
    # paired held-out differences vs A1_replica (same items, same predict rng per seed)
    t3["paired_heldout_vs_A1_replica"] = {}
    for arm in arms3:
        if arm == "A1_replica":
            continue
        ds = [items3(arm, s) - items3("A1_replica", s) for s in (0, 1, 2)]
        t3["paired_heldout_vs_A1_replica"][arm] = {"diff": mean_sd([x.mean() for x in ds]),
                                                   "item_se_seedmean": item_se(np.mean(ds, 0))}
    out["T3"] = t3

    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)

    # ------------------------------------------------------------------ print
    print("T2 revised prototypes", revised, "kept", kept)
    print("Bayes", {k: round(v, 3) for k, v in t2["bayes"].items()})
    hdr = f"{'arm':20s} {'AA':>14s} {'AB':>14s} {'BB':>14s} {'ApAp':>14s} {'forget':>16s}"
    print(hdr)
    for arm, r in t2["arms"].items():
        def f(x):
            return f"{x['mean']:+.3f}±{x['sd']:.3f}"
        print(f"{arm:20s} {f(r['A_after_A']):>14s} {f(r['A_after_B']):>14s} {f(r['B_after_B']):>14s} "
              f"{f(r['Aprime_after_Aprime']):>14s} {r['forgetting']['mean']:+.3f}(se{r['forgetting']['item_se_seedmean']:.3f})")
    print("\nitem SE (seed-mean vectors):")
    for arm, r in t2["arms"].items():
        print(f"{arm:20s}", " ".join(f"{ep[:6]}={r[ep]['item_se_seedmean']:.3f}" for ep in EPS))
    print("\nRule 6a: forgetting(arm) - forgetting(D), paired items")
    for arm, r in t2["rule6a"].items():
        x = r["diff_forgetting_arm_minus_D"]
        print(f"{arm:20s} {x['mean']:+.3f} sd_seeds {x['sd']:.3f} item_se {r['item_se_seedmean']:.3f} per-seed {[round(v,3) for v in x['per_seed']]}")
    print("\nA_after_B arm - D:")
    for arm, r in t2["A_after_B_vs_D"].items():
        print(f"{arm:20s} {r['diff']['mean']:+.3f} item_se {r['item_se_seedmean']:.3f}")
    print("\nA' split kept vs revised (seed-mean items)")
    for arm, r in t2["arms"].items():
        s = r["Aprime_split"]
        print(f"{arm:20s} kept {s['kept_bits']:+.3f} rev {s['revised_bits']:+.3f} gapK {s['kept_gap_to_bayes']:+.3f} gapR {s['revised_gap_to_bayes']:+.3f} gapK-gapR {s['gap_kept_minus_gap_revised']:+.3f}±{s['gap_kept_minus_gap_revised_se']:.3f}")
    print("\nA by prototype (AA / AB / bayes)")
    for arm, r in t2["arms"].items():
        print(f"{arm:20s}", " ".join(f"p{p}{'k' if v['kept_in_Aprime'] else 'r'}:{v['A_after_A']:+.2f}/{v['A_after_B']:+.2f}/{v['bayes']:.2f}" for p, v in r["A_by_proto"].items()))
    print("\nSegment ledgers (mean over seeds): Q_A, Q_B, Q_A', QB/QA, QA'/QA, QB/QA', Wp_A, Wp_B, Wp_A', Q/chain-sample A,B,A'")
    for arm, r in t2["arms"].items():
        L = r.get("segment_ledger")
        if not L:
            continue
        print(f"{arm:20s} Q {L['A']['Q_bath']['mean']:.4g} {L['B']['Q_bath']['mean']:.4g} {L['Aprime']['Q_bath']['mean']:.4g} | "
              f"B/A {L['ratio_QB_over_QA']['mean']:.3f}±{L['ratio_QB_over_QA']['sd']:.3f} A'/A {L['ratio_QAp_over_QA']['mean']:.3f}±{L['ratio_QAp_over_QA']['sd']:.3f} "
              f"B/A' {L['ratio_QB_over_QAp']['mean']:.3f}±{L['ratio_QB_over_QAp']['sd']:.3f} | Wp {L['A']['W_param']['mean']:.4g} {L['B']['W_param']['mean']:.4g} {L['Aprime']['W_param']['mean']:.4g} | "
              f"q/cs {L['A']['Q_per_chain_sample']['mean']:.3f} {L['B']['Q_per_chain_sample']['mean']:.3f} {L['Aprime']['Q_per_chain_sample']['mean']:.3f} | cl {L['closure_rel_total']['mean']:.1e}")
    print("\nT3 Bayes", {k: round(v, 3) for k, v in t3["bayes"].items()})
    print("heldout combos", t3["heldout_combos"])
    for arm, r in t3["arms"].items():
        print(f"{arm:20s} held {r['heldout_test']['mean']:+.3f}±{r['heldout_test']['sd']:.3f} (item se {r['heldout_item_se_seedmean']:.3f}) "
              f"coords {[round(v,3) for v in r['heldout_per_coord_mean']]} | in-dist val {r['val_in_distribution']['mean']:+.3f}±{r['val_in_distribution']['sd']:.3f} "
              f"(se {r['val_in_dist_item_se_mean']:.3f}) | drop {r['drop_in_minus_held']:+.3f} | held/fact {r['held_frac_of_factorized_bayes']:.2f} in/trainB {r['in_frac_of_trainworld_bayes_val']:.2f}")
    print("\nT3 held-out paired vs A1_replica")
    for arm, r in t3["paired_heldout_vs_A1_replica"].items():
        print(f"{arm:20s} {r['diff']['mean']:+.3f} (sd seeds {r['diff']['sd']:.3f}, item se {r['item_se_seedmean']:.3f})")


if __name__ == "__main__":
    main()
