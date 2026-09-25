#!/usr/bin/env python3
"""POST-HOC (review of fairness.md; not preregistered; trains nothing). Paired comparisons for the
two review diagnostics (review_fairness_a1_quant*, review_fairness_f_auto*) against A1 and the
audit's own F variants. Same SE convention as fairness.md (item-paired after seed averaging,
seed SE, combined in quadrature). Writes review_fairness_recompute_b.json."""
import glob
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, ".."))


def ld(p):
    z = np.load(p)
    return {k: z[k].astype(float) for k in z.files}


M = {t: ld(glob.glob(os.path.join(RES, f"stage1_main/stage1_{t}_*_items.npz"))[0]) for t in ("T1", "T2", "T3")}
Q = ld(os.path.join(HERE, "review_fairness_a1_quant_items.npz"))
FA = ld(os.path.join(HERE, "review_fairness_f_auto_items.npz"))
DF = ld(os.path.join(HERE, "diag_F_items.npz"))
A1T2 = ld(os.path.join(HERE, "diag_A1T2_items.npz"))


def lab(t):
    return "Aprime_after_Aprime" if t == "T2" else "test"


def st(d, fmt):
    return np.stack([d[fmt.format(s=s)] for s in range(3)])


def cmp(A, B):
    d_it = A.mean(0) - B.mean(0)
    d = float(d_it.mean())
    si = float(d_it.std(ddof=1) / math.sqrt(d_it.size))
    ss = math.sqrt(A.mean(1).var(ddof=1) / 3 + B.mean(1).var(ddof=1) / 3)
    sc = math.sqrt(si ** 2 + ss ** 2)
    return {"a": round(float(A.mean()), 4), "b": round(float(B.mean()), 4), "d_a_minus_b": round(d, 4),
            "se_comb": round(sc, 4), "z": round(d / sc, 2)}


out = {"label": "POST-HOC review comparisons"}
q = {}
for key, t in (("T1", "T1"), ("T2", "T2"), ("T2c39", "T2"), ("T3", "T3")):
    fp = st(Q, f"A1q/{key}/seed{{s}}/fp64")
    ref = st(M[t], f"A1_replica/seed{{s}}/{lab(t)}") if key != "T2c39" else \
        st(A1T2, f"A1_replica_T2_cand39/T2/ts0/seed{{s}}/{lab(t)}")
    q[key] = {"repro_max_abs_diff_vs_frozen": float(np.max(np.abs(fp - ref))),
              **{f"q{b}_minus_fp64": cmp(st(Q, f"A1q/{key}/seed{{s}}/q{b}"), fp) for b in (8, 6, 4)}}
out["A1_quantisation"] = q
f = {}
pairs = [("T1", "T1", "F_c57_auto", "F_c57_fixed"), ("T3", "T3", "F_c57_auto", "F_c57_fixed"),
         ("T2", "T2", "F_c26_auto", "F_c26_fixed"), ("T2c39", "T2", "F_c57_auto", "F_c57_fixed")]
for key, t, va, vf in pairs:
    A8 = st(Q, f"A1q/{key}/seed{{s}}/q8")
    FAu = st(FA, f"{va}/{t}/ts0/seed{{s}}/{lab(t)}")
    FFx = st(DF, f"{vf}/{t}/ts0/seed{{s}}/{lab(t)}")
    f[f"{key}: A1@8bit ({'342' if key != 'T2' else '156'} B) vs {va}"] = cmp(A8, FAu)
    f[f"{key}: A1@8bit vs {vf} (audit's comparator)"] = cmp(A8, FFx)
out["A1_8bit_vs_F"] = f


def main():
    p = os.path.join(HERE, "review_fairness_recompute_b.json")
    json.dump(out, open(p, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
