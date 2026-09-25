#!/usr/bin/env python3
"""POST-HOC adversarial-review recomputation of fairness.md (NOT preregistered; trains nothing).

Independent re-implementation (does not import fairness_paired_stats.py) of the audit's most
consequential numbers, from the frozen per-item files and the audit's own diag_*_items.npz:
  R5   rule 5 T1: A1_replica - G, heat ratios.
  R2   rule 2 T1 across world seeds 0..4: per-world z, and two pooled readings
       (random-effects: SE over world means; fixed-effect: sqrt(sum se_comb^2)/5).
  R4D  D at matched size, 1-mask vs 15-mask (val-picked), against A1.
  R4E  E variants against A1 (T2 A', T3).
  R4F  F strict-bytes against A1.
  R7   H vs the uniform predictor per seed, all tasks.
  T3C  T3 per-held-out-combination breakdown (the 600 test items fall in 4 combos).
Reads only; imports negloop.world / negloop.metrics read-only (bytecode off) to rebuild the
deterministic test labels, prior and the uniform predictor. Writes review_fairness_recompute.json
next to this file.
"""
from __future__ import annotations

import glob
import json
import math
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402
from negloop.world import make_task  # noqa: E402
from negloop.metrics import predictive_info_items  # noqa: E402

RES = os.path.join(ROOT, "results")


def npz(pattern):
    p = glob.glob(os.path.join(RES, pattern))
    assert len(p) == 1, p
    z = np.load(p[0])
    return {k: z[k].astype(float) for k in z.files}, p[0]


M = {t: npz(f"stage1_main/stage1_{t}_*_items.npz") for t in ("T1", "T2", "T3")}
KV = {t: npz(f"stage1_kv_matched/stage1_{t}_*_items.npz") for t in ("T1", "T2", "T3")}
MJ = {t: json.load(open(glob.glob(os.path.join(RES, f"stage1_main/stage1_{t}_*[0-9].json"))[0]))
      for t in ("T1", "T2", "T3")}
DG = {}
for p in sorted(glob.glob(os.path.join(HERE, "diag_*_items.npz"))):
    z = np.load(p)
    for k in z.files:
        DG[k] = z[k].astype(float)


def lab(t):
    return "Aprime_after_Aprime" if t == "T2" else "test"


def main_arm(t, arm, L=None, src=M):
    L = L or lab(t)
    return np.stack([src[t][0][f"{arm}/seed{s}/{L}"] for s in range(3)])


def diag(v, t, L=None, ts=0):
    L = L or lab(t)
    return np.stack([DG[f"{v}/{t}/ts{ts}/seed{s}/{L}"] for s in range(3)])


def cmp(A, B):
    A = np.atleast_2d(A)
    B = np.atleast_2d(B)
    d_it = A.mean(0) - B.mean(0)
    d = float(d_it.mean())
    se_i = float(d_it.std(ddof=1) / math.sqrt(d_it.size))
    va = A.mean(1).var(ddof=1) / A.shape[0] if A.shape[0] > 1 else 0.0
    vb = B.mean(1).var(ddof=1) / B.shape[0] if B.shape[0] > 1 else 0.0
    se_s = math.sqrt(va + vb)
    se_c = math.sqrt(se_i ** 2 + se_s ** 2)
    return {"a": round(float(A.mean()), 4), "b": round(float(B.mean()), 4), "d": round(d, 4),
            "se_item": round(se_i, 4), "se_seed": round(se_s, 4), "se_comb": round(se_c, 4),
            "z_comb": round(d / se_c, 2), "a_seeds": A.mean(1).round(4).tolist(),
            "b_seeds": B.mean(1).round(4).tolist()}


out = {"label": "POST-HOC adversarial review recomputation (not preregistered)",
       "sources": {"main": {t: M[t][1] for t in M}, "kv": {t: KV[t][1] for t in KV}}}

# ------------------------------------------------------------------ R5
r5 = {"T1_A1_minus_G": cmp(main_arm("T1", "A1_replica"), main_arm("T1", "G_heat_matched"))}
ratios = [c["Q_G_over_Q_A1"] for t in MJ for c in MJ[t]["checks"]["G_shadow_equals_A1_replica_heat"]]
r5["Q_G_over_Q_A1_min_max"] = [round(min(ratios), 4), round(max(ratios), 4)]
out["R5"] = r5

# ------------------------------------------------------------------ R2 across worlds
worlds = [("ts0", main_arm("T1", "A1_replica"), main_arm("T1", "C_gaussian_twin"))]
for ts in (1, 2, 3, 4):
    worlds.append((f"ts{ts}", diag(f"A1_replica_T1_ts{ts}", "T1", ts=ts),
                   diag(f"C_gaussian_twin_T1_ts{ts}", "T1", ts=ts)))
per = {w: cmp(a, c) for w, a, c in worlds}
ds = np.array([per[w]["d"] for w in per])
ses = np.array([per[w]["se_comb"] for w in per])
re_se = float(ds.std(ddof=1) / math.sqrt(len(ds)))
fe_se = float(math.sqrt(np.sum(ses ** 2)) / len(ds))
w_iv = 1 / ses ** 2
ivw_d = float(np.sum(w_iv * ds) / np.sum(w_iv))
ivw_se = float(1 / math.sqrt(np.sum(w_iv)))
# DerSimonian-Laird between-world variance
Qh = float(np.sum(w_iv * (ds - ivw_d) ** 2))
tau2 = max(0.0, (Qh - (len(ds) - 1)) / (np.sum(w_iv) - np.sum(w_iv ** 2) / np.sum(w_iv)))
w_re = 1 / (ses ** 2 + tau2)
dl_d = float(np.sum(w_re * ds) / np.sum(w_re))
dl_se = float(1 / math.sqrt(np.sum(w_re)))
sd_w = float(ds.std(ddof=1))
out["R2_T1_worlds"] = {
    "per_world": per,
    "n_worlds_z_gt_2": int(np.sum(ds / ses > 2)),
    "pooled_mean_d": round(float(ds.mean()), 4),
    "between_world_sd_of_d": round(sd_w, 4),
    "mean_within_world_se_comb": round(float(ses.mean()), 4),
    "random_effects_se(sd/sqrt5)": round(re_se, 4), "z_RE": round(float(ds.mean()) / re_se, 2),
    "decorative_RE": bool(ds.mean() <= 2 * re_se),
    "fixed_effect_se(sqrt(sum se^2)/5)": round(fe_se, 4), "z_FE": round(float(ds.mean()) / fe_se, 2),
    "decorative_FE": bool(ds.mean() <= 2 * fe_se),
    "inverse_variance_d": round(ivw_d, 4), "inverse_variance_se": round(ivw_se, 4),
    "z_IVW": round(ivw_d / ivw_se, 2),
    "Cochran_Q": round(Qh, 2), "DL_tau": round(math.sqrt(tau2), 4),
    "DL_d": round(dl_d, 4), "DL_se": round(dl_se, 4), "z_DL": round(dl_d / dl_se, 2),
    "n_worlds_at_which_mean_d_crosses_2SE_if_sd_fixed": int(math.ceil((2 * sd_w / ds.mean()) ** 2)),
}

# ------------------------------------------------------------------ R4 D
A1 = {t: main_arm(t, "A1_replica") for t in ("T1", "T2", "T3")}
A1c39 = diag("A1_replica_T2_cand39", "T2")
dj = {n: json.load(open(os.path.join(HERE, f"diag_{n}.json")))["picks"] for n in ("Dmin", "Dmin15")}
r4d = {}
for fam, pref, key in (("Dmin", "Dmin_min_rand", "min_rand"), ("Dmin15", "Dmin15_min_rand15", "min_rand15")):
    for t in ("T1", "T2", "T3"):
        for w in (1, 2):
            pk = dj[fam][f"{t}/{key}/w{w}"]
            D = diag(f"{pref}_{pk['picked_by_val']}", t)
            r4d[f"{t}/{fam}/w{w} ({pk['n_params']}p, {pk['picked_by_val']}) vs A1 frozen"] = cmp(A1[t], D)
            if t == "T2":
                r4d[f"{t}/{fam}/w{w} ({pk['n_params']}p, {pk['picked_by_val']}) vs A1 cand39"] = cmp(A1c39, D)
out["R4_D"] = r4d

# ------------------------------------------------------------------ R4 E
r4e = {}
for t in ("T2", "T3"):
    for arm in ("E_reservoir_pos", "E_reservoir_signed"):
        r4e[f"{t}/{arm} frozen"] = cmp(A1[t], main_arm(t, arm))
        for v in ("noinput", "noinput_rand", "input_rand"):
            k = f"{arm}__{v}"
            if f"{k}/{t}/ts0/seed0/{lab(t)}" in DG:
                r4e[f"{t}/{k} vs A1 frozen"] = cmp(A1[t], diag(k, t))
                if t == "T2":
                    r4e[f"{t}/{k} vs A1 cand39"] = cmp(A1c39, diag(k, t))
out["R4_E"] = r4e

# ------------------------------------------------------------------ R4 F
r4f = {}
for t in ("T1", "T2", "T3"):
    for v in ("F_c456_fixed", "F_c208_fixed", "F_c208_auto", "F_c456_auto_repro"):
        r4f[f"{t}/{v} vs A1 frozen"] = cmp(A1[t], diag(v, t))
    r4f[f"{t}/F_kv_matched456(frozen kv run) vs A1 frozen"] = cmp(A1[t], main_arm(t, "F_kv", src=KV))
r4f["T2/F_c456_fixed vs A1 cand39"] = cmp(A1c39, diag("F_c456_fixed", "T2"))
out["R4_F"] = r4f

# ------------------------------------------------------------------ R7 + T3 combos (rebuild tasks)
r7 = {}
t3c = {}
for t in ("T1", "T2", "T3"):
    task = make_task(t, {"n_train": 3000}, 0)
    nb = int(task["n_bins"])
    if t == "T2":
        ep = [e for e in task["eval_points"] if e["label"] == "Aprime_after_Aprime"][0]
        cue, mask, tg = task["test_sets"][ep["world"]]
        prior = task["priors"][ep["world"]]
    else:
        cue, mask, tg = task["test"]
        prior = task["prior"]
    U = np.full((len(cue), tg.shape[1], nb), 1.0 / nb)
    uni = predictive_info_items(U, tg, prior).mean(1)
    H = main_arm(t, "H_native_clr")
    r7[t] = {"H_seed_means": H.mean(1).round(4).tolist(), "uniform": round(float(uni.mean()), 4),
             "H_minus_uniform_per_seed": (H.mean(1) - uni.mean()).round(4).tolist(),
             "H_minus_uniform_mean": round(float(H.mean() - uni.mean()), 4)}
    if t == "T3":
        labels = np.asarray(task["test_labels"])
        combos = task["heldout_combos"]
        arms = {"A1_replica": A1["T3"], "C": main_arm("T3", "C_gaussian_twin"),
                "D": main_arm("T3", "D_backprop"), "E_pos": main_arm("T3", "E_reservoir_pos"),
                "E_signed": main_arm("T3", "E_reservoir_signed"), "F_full": main_arm("T3", "F_kv"),
                "F_matched456": main_arm("T3", "F_kv", src=KV),
                "Dmin15_w1": diag("Dmin15_min_rand15_" + dj["Dmin15"]["T3/min_rand15/w1"]["picked_by_val"], "T3"),
                "Dmin_w2": diag("Dmin_min_rand_" + dj["Dmin"]["T3/min_rand/w2"]["picked_by_val"], "T3")}
        rows = {}
        for ci in np.unique(labels):
            sel = labels == ci
            rows[f"combo {ci} {combos[ci].tolist()} (n={int(sel.sum())})"] = {
                a: round(float(v[:, sel].mean()), 3) for a, v in arms.items()}
        # cluster-level SE of D - A1 using the combos as the unit (n = 4)
        dd = {a: np.array([arms[a][:, labels == ci].mean() - A1["T3"][:, labels == ci].mean()
                           for ci in np.unique(labels)]) for a in arms if a != "A1_replica"}
        t3c = {"per_combo_mean_bits": rows,
               "arm_minus_A1_per_combo": {a: v.round(3).tolist() for a, v in dd.items()},
               "arm_minus_A1_combo_level_se": {a: round(float(v.std(ddof=1) / math.sqrt(len(v))), 3)
                                               for a, v in dd.items()},
               "arm_minus_A1_combo_level_z": {a: round(float(v.mean() / (v.std(ddof=1) / math.sqrt(len(v)))), 2)
                                              for a, v in dd.items()}}
    # per-seed H on T2 all points
out["R7_H_vs_uniform"] = r7
out["T3_per_combo"] = t3c


def main():
    p = os.path.join(HERE, "review_fairness_recompute.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))
    print("wrote", p)


if __name__ == "__main__":
    main()
