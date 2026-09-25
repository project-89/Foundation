#!/usr/bin/env python3
"""POST-HOC analysis of the frozen stage-1 results (read-only), plus the EXPLORATORY diagnostics
in diag_*.json / diag_*_items.npz. It trains nothing: it only reads result files and
regenerates the task data (negloop.world.make_task, deterministic) to score a uniform predictor.

For every preregistered rule comparison it reports the mean difference of test bits and three
standard errors, because PREREG_STAGE1_RUN.md says "2 (combined) standard errors" without
defining them:
  se_item  : paired over the 600 test items (each arm's per-item bits averaged over its seeds
             first); captures item sampling only.
  se_seed  : sqrt(sd_a^2/n_a + sd_b^2/n_b) over learner seeds of the per-seed test means; captures
             learner/predict-rng variability only (the same 600 items for every seed).
  se_comb  : sqrt(se_item^2 + se_seed^2) (the two components are close to independent).
Writes fairness_paired_stats.json next to this file.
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
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import numpy as np  # noqa: E402

from negloop.metrics import predictive_info_items  # noqa: E402  (read-only)
from negloop.world import make_task  # noqa: E402  (read-only)

RES = os.path.join(ROOT, "results")


def load(dirname, task):
    j = glob.glob(os.path.join(RES, dirname, f"stage1_{task}_*.json"))
    j = [p for p in j if not p.endswith("_items.npz")]
    assert len(j) == 1, j
    d = json.load(open(j[0]))
    z = np.load(j[0].replace(".json", "_items.npz"))
    return d, {k: z[k].astype(float) for k in z.files}, j[0]


MAIN = {t: load("stage1_main", t) for t in ("T1", "T2", "T3")}
KVM = {t: load("stage1_kv_matched", t) for t in ("T1", "T2", "T3")}

DIAG = {}
for p in sorted(glob.glob(os.path.join(HERE, "diag_*_items.npz"))):
    z = np.load(p)
    for k in z.files:
        DIAG[k] = z[k].astype(float)


def items_of(task, arm, label, source="main"):
    """(n_seeds, n_items) per-item test bits for an arm at a test label."""
    if source == "main":
        it = MAIN[task][1]
    elif source == "kvm":
        it = KVM[task][1]
    else:
        raise ValueError(source)
    rows = [it[f"{arm}/seed{s}/{label}"] for s in range(3) if f"{arm}/seed{s}/{label}" in it]
    return np.stack(rows)


def items_diag(variant, task, label, ts=0):
    rows = [DIAG[k] for s in range(3)
            for k in [f"{variant}/{task}/ts{ts}/seed{s}/{label}"] if k in DIAG]
    return np.stack(rows)


def compare(A, B, name_a, name_b):
    """A, B: (n_seeds, n_items) or (n_items,) (a constant baseline). Returns dict."""
    A = np.atleast_2d(A)
    B = np.atleast_2d(B)
    a_seed, b_seed = A.mean(1), B.mean(1)
    d_items = A.mean(0) - B.mean(0)
    n = d_items.size
    diff = float(d_items.mean())
    se_item = float(d_items.std(ddof=1) / math.sqrt(n))
    va = a_seed.var(ddof=1) / len(a_seed) if len(a_seed) > 1 else 0.0
    vb = b_seed.var(ddof=1) / len(b_seed) if len(b_seed) > 1 else 0.0
    se_seed = float(math.sqrt(va + vb))
    se_comb = float(math.sqrt(se_item ** 2 + se_seed ** 2))
    return {"a": name_a, "b": name_b, "a_mean": float(a_seed.mean()), "b_mean": float(b_seed.mean()),
            "a_seed_means": a_seed.round(4).tolist(), "b_seed_means": b_seed.round(4).tolist(),
            "diff_a_minus_b": diff, "se_item": se_item, "se_seed": se_seed, "se_comb": se_comb,
            "z_item": diff / se_item if se_item > 0 else None,
            "z_seed": diff / se_seed if se_seed > 0 else None,
            "z_comb": diff / se_comb if se_comb > 0 else None, "n_items": n}


# ---------------------------------------------------------------------- uniform predictor
def uniform_items():
    out = {}
    for t in ("T1", "T2", "T3"):
        task = make_task(t, {"n_train": 3000}, 0)
        nb = int(task["n_bins"])
        if t == "T2":
            for ep in task["eval_points"]:
                cue, mask, tg = task["test_sets"][ep["world"]]
                U = np.full((len(cue), tg.shape[1], nb), 1.0 / nb)
                out[(t, ep["label"])] = predictive_info_items(U, tg, task["priors"][ep["world"]]).mean(1)
        else:
            cue, mask, tg = task["test"]
            U = np.full((len(cue), tg.shape[1], nb), 1.0 / nb)
            out[(t, "test")] = predictive_info_items(U, tg, task["prior"]).mean(1)
    return out


UNI = uniform_items()
T2L = ["A_after_A", "A_after_B", "B_after_B", "Aprime_after_Aprime"]


def lab(t):
    return "Aprime_after_Aprime" if t == "T2" else "test"


res = {"label": "POST-HOC analysis of frozen results + EXPLORATORY diagnostics",
       "se_definitions": __doc__, "sources": {t: MAIN[t][2] for t in MAIN} | {f"kvm_{t}": KVM[t][2] for t in KVM},
       "uniform_bits": {f"{k[0]}/{k[1]}": float(v.mean()) for k, v in UNI.items()},
       "rules": {}, "diag": {}}

# ---------------------------------------------------------------------- rule 2
r2 = []
for t in ("T1", "T2", "T3"):
    labels = T2L if t == "T2" else ["test"]
    for L in labels:
        c = compare(items_of(t, "A1_replica", L), items_of(t, "C_gaussian_twin", L), "A1_replica", "C")
        c.update(task=t, label=L)
        for k in ("item", "seed", "comb"):
            c[f"decorative_{k}"] = bool(c["diff_a_minus_b"] <= 2 * c[f"se_{k}"])
        r2.append(c)
res["rules"]["rule2_A1_vs_C"] = r2

# ---------------------------------------------------------------------- rule 4
r4 = []
for t in ("T2", "T3"):
    labels = T2L if t == "T2" else ["test"]
    for L in labels:
        for arm, src, nm in (("D_backprop", "main", "D"), ("E_reservoir_pos", "main", "E_pos"),
                             ("E_reservoir_signed", "main", "E_signed"), ("F_kv", "main", "F_full"),
                             ("F_kv", "kvm", "F_matched456")):
            c = compare(items_of(t, "A1_replica", L), items_of(t, arm, L, src), "A1_replica", nm)
            c.update(task=t, label=L)
            r4.append(c)
res["rules"]["rule4_A1_vs_DEF"] = r4

# ---------------------------------------------------------------------- rule 5
r5 = []
for t in ("T1", "T2", "T3"):
    L = lab(t)
    A = items_of(t, "A1_replica", L)
    c = compare(A, items_of(t, "G_heat_matched", L), "A1_replica", "G")
    c.update(task=t, label=L)
    r5.append(c)
    z0 = compare(A, np.zeros(A.shape[1]), "A1_replica", "prior(0 bits): an ideal G that stores nothing")
    z0.update(task=t, label=L)
    r5.append(z0)
res["rules"]["rule5_A1_vs_G"] = r5
res["rules"]["rule5_heat_check"] = {t: MAIN[t][0]["checks"]["G_shadow_equals_A1_replica_heat"] for t in MAIN}

# ---------------------------------------------------------------------- rule 7
r7 = []
for t in ("T1", "T2", "T3"):
    labels = T2L if t == "T2" else ["test"]
    for L in labels:
        H = items_of(t, "H_native_clr", L)
        for B, nm in ((np.zeros(H.shape[1]), "prior (0 bits)"), (UNI[(t, L)], "uniform predictor"),
                      (items_of(t, "I_frozen", L), "I_frozen")):
            c = compare(H, B, "H_native_clr", nm)
            c.update(task=t, label=L)
            r7.append(c)
res["rules"]["rule7_H"] = r7

# ---------------------------------------------------------------------- rule 3 (no prereg margin)
r3 = []
for t in ("T1", "T2", "T3"):
    L = lab(t)
    c = compare(items_of(t, "B_precise", L), items_of(t, "A1_replica", L), "B_precise", "A1_replica")
    c.update(task=t, label=L)
    r3.append(c)
res["rules"]["rule3_B_vs_A1_no_prereg_margin"] = r3

# ---------------------------------------------------------------------- diagnostics
dg = []
if DIAG:
    def have(v, t, L):
        return any(k.startswith(f"{v}/{t}/ts0/") and k.endswith("/" + L) for k in DIAG)

    for t in ("T1", "T2", "T3"):
        L = lab(t)
        A = items_of(t, "A1_replica", L)
        cands = [("A1_replica (frozen)", A)]
        if t == "T2" and have("A1_replica_T2_cand39", t, L):
            cands.append(("A1_replica cand39 (A'-val-best, diag)", items_diag("A1_replica_T2_cand39", t, L)))
        others = []
        for v in ("D_sel_repro", "D_randmask", "D_nonoise", "D_parity", "D_parity_h6", "D_parity_h3",
                  "D_linear_task", "F_c456_auto_repro", "F_c456_fixed", "F_c208_auto", "F_c208_fixed",
                  "F_c57_fixed", "F_c26_fixed"):
            if have(v, t, L):
                others.append((v, items_diag(v, t, L)))
        for arm in ("E_reservoir_pos", "E_reservoir_signed"):
            for v in ("noinput", "noinput_rand", "input_rand"):
                vv = f"{arm}__{v}"
                if have(vv, t, L):
                    others.append((vv, items_diag(vv, t, L)))
        for an, AA in cands:
            for on, OO in others:
                c = compare(AA, OO, an, on)
                c.update(task=t, label=L)
                dg.append(c)
    # T2: all eval points for the D parity variants vs A1 (frozen and cand39)
    for L in T2L:
        for an, AA in (("A1_replica (frozen)", items_of("T2", "A1_replica", L)),
                       ("A1_replica cand39", items_diag("A1_replica_T2_cand39", "T2", L)
                        if have("A1_replica_T2_cand39", "T2", L) else None)):
            if AA is None:
                continue
            for v in ("D_sel_repro", "D_parity", "D_parity_h6", "F_c208_fixed", "F_c456_fixed"):
                if have(v, "T2", L):
                    c = compare(AA, items_diag(v, "T2", L), an, v)
                    c.update(task="T2", label=L, all_eval_points=True)
                    dg.append(c)
    # val-picked D families (diag_dsym.py, diag_dsym_min.py, diag_dsym_min15.py)
    for fn, prefix in (("diag_Dsym.json", "Dsym"), ("diag_Dmin.json", "Dmin"), ("diag_Dmin15.json", "Dmin15")):
        p = os.path.join(HERE, fn)
        if not os.path.exists(p):
            continue
        picks = json.load(open(p))["picks"]
        for key, pk in picks.items():
            parts = key.split("/")
            t, fam = parts[0], parts[1]
            L = lab(t)
            v = f"{prefix}_{fam}_{pk['picked_by_val']}"
            if not have(v, t, L):
                continue
            OO = items_diag(v, t, L)
            cands = [("A1_replica (frozen)", items_of(t, "A1_replica", L))]
            if t == "T2" and have("A1_replica_T2_cand39", t, L):
                cands.append(("A1_replica cand39", items_diag("A1_replica_T2_cand39", t, L)))
            for an, AA in cands:
                c = compare(AA, OO, an, f"{v} [val-picked, {pk['n_params']} params]")
                c.update(task=t, label=L, family=key)
                dg.append(c)
    # H at r* vs the uniform predictor and the prior
    for cfg in ("rstar_init0.1", "rstar_init0.5"):
        for t in ("T1", "T2", "T3"):
            L = lab(t)
            if have(f"H_{cfg}", t, L):
                HH = items_diag(f"H_{cfg}", t, L)
                for B, nm in ((UNI[(t, L)], "uniform predictor"), (np.zeros(HH.shape[1]), "prior (0 bits)")):
                    c = compare(HH, B, f"H r*=6.92 {cfg}", nm)
                    c.update(task=t, label=L)
                    dg.append(c)
    # R2: rule 2 at extra world seeds
    for ts in (1, 2, 3, 4):
        ka = [k for k in DIAG if k.startswith(f"A1_replica_T1_ts{ts}/T1/ts{ts}/")]
        kc = [k for k in DIAG if k.startswith(f"C_gaussian_twin_T1_ts{ts}/T1/ts{ts}/")]
        if ka and kc:
            A = np.stack([DIAG[k] for k in sorted(ka)])
            C = np.stack([DIAG[k] for k in sorted(kc)])
            c = compare(A, C, f"A1_replica ts{ts}", f"C ts{ts}")
            c.update(task="T1", label="test", world_seed=ts)
            for k in ("item", "seed", "comb"):
                c[f"decorative_{k}"] = bool(c["diff_a_minus_b"] <= 2 * c[f"se_{k}"])
            dg.append(c)
res["diag"] = dg

# ---------------------------------------------------------------------- budget tables
tables = {}
for t in ("T1", "T2", "T3"):
    d = MAIN[t][0]
    rows = {}
    for a, e in d["arms"].items():
        s = e["summary"]
        ps = e["per_seed"][0]
        rows[a] = {"sel_mode": e["selection"]["mode"], "k": e["selection"].get("k"),
                   "hp_space": e["selection"].get("hp_space_size"),
                   "selected_hp": e["selection"].get("selected_hp"),
                   "n_params": s["n_params"]["mean"], "memory_bytes": s["memory_bytes"]["mean"],
                   "state_bytes": ps.get("state_bytes"), "optimizer_state_bytes": ps.get("optimizer_state_bytes"),
                   "n_chains": s.get("n_chains"),
                   "Q_bath": (s.get("Q_bath") or {}).get("mean") if isinstance(s.get("Q_bath"), dict) else None,
                   "test_bits": s["test_bits"]["mean"],
                   "efficiency": s["efficiency"]["mean"], "efficiency_per_chain": s["efficiency_per_chain"]["mean"],
                   "efficiency_gain": s["efficiency_gain"]["mean"],
                   "dS_per_sample": s["dS_med_per_sample"]["mean"],
                   "train_ms_per_sample": 1e3 * float(np.mean([r["train_s_per_sample"] for r in e["per_seed"]])),
                   "cpu_s_final_mean": float(np.mean([r["cpu_s"] for r in e["per_seed"]]))}
        if rows[a]["dS_per_sample"] is not None and rows[a]["n_chains"]:
            rows[a]["dS_per_chain_sample"] = rows[a]["dS_per_sample"] / rows[a]["n_chains"]
        th = ps.get("thermo")
        if th:
            rows[a]["W_clamp_over_Q"] = float(np.mean([r["thermo"]["W_clamp"] / r["thermo"]["Q_bath"]
                                                       for r in e["per_seed"]]))
    tables[t] = rows
    ek = KVM[t][0]["arms"]["F_kv"]["summary"]
    tables[t]["F_kv_matched456"] = {"n_params": ek["n_params"]["mean"], "memory_bytes": ek["memory_bytes"]["mean"],
                                    "test_bits": ek["test_bits"]["mean"],
                                    "selected_hp": KVM[t][0]["arms"]["F_kv"]["selection"]["selected_hp"]}
res["tables"] = tables


def main():
    out = os.path.join(HERE, "fairness_paired_stats.json")
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=float)
    fmt = lambda c: (f"{c['task']} {c['label'][:12]:12s} {c['a'][:34]:34s} - {c['b'][:40]:40s} "
                     f"{c['a_mean']:+.3f} {c['b_mean']:+.3f} d {c['diff_a_minus_b']:+.3f} "
                     f"se i/s/c {c['se_item']:.3f}/{c['se_seed']:.3f}/{c['se_comb']:.3f} "
                     f"z_c {c['z_comb'] if c['z_comb'] is None else round(c['z_comb'], 2)}")
    print("uniform bits", res["uniform_bits"])
    for k, v in res["rules"].items():
        print("==", k)
        if isinstance(v, list):
            for c in v:
                extra = "" if "decorative_item" not in c else \
                    f"  decor i/s/c {c['decorative_item']}/{c['decorative_seed']}/{c['decorative_comb']}"
                print("  " + fmt(c) + extra)
    print("== diag")
    for c in res["diag"]:
        extra = "" if "decorative_item" not in c else \
            f"  decor i/s/c {c['decorative_item']}/{c['decorative_seed']}/{c['decorative_comb']}"
        print("  " + fmt(c) + extra)
    print("wrote", out)


if __name__ == "__main__":
    main()
