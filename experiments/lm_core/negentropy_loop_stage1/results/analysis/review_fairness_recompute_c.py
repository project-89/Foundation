#!/usr/bin/env python3
"""POST-HOC (review of fairness.md; not preregistered; trains nothing).
fairness.md's se_seed is UNPAIRED over learner seeds: sqrt(sd_a^2/3 + sd_b^2/3). The runner pairs
learner seeds (same learner seed -> same predict rng; arms with the same hp and seed also share the
init and stream). rules.md uses the PAIRED seed SE: sd_s(d_s)/sqrt(3). This script reports both for
the comparisons fairness.md leans on, so the effect of the unit choice is visible.
Writes review_fairness_recompute_c.json."""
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
DG = {}
for p in glob.glob(os.path.join(HERE, "diag_*_items.npz")):
    DG.update(ld(p))


def lab(t):
    return "Aprime_after_Aprime" if t == "T2" else "test"


def mm(t, a):
    return np.stack([M[t][f"{a}/seed{s}/{lab(t)}"] for s in range(3)])


def dg(v, t, ts=0):
    return np.stack([DG[f"{v}/{t}/ts{ts}/seed{s}/{lab(t)}"] for s in range(3)])


def both(A, B):
    d_it = A.mean(0) - B.mean(0)
    d = float(d_it.mean())
    si = float(d_it.std(ddof=1) / math.sqrt(d_it.size))
    su = math.sqrt(A.mean(1).var(ddof=1) / 3 + B.mean(1).var(ddof=1) / 3)
    ds = A.mean(1) - B.mean(1)
    sp = float(ds.std(ddof=1) / math.sqrt(3))
    cu, cp = math.sqrt(si ** 2 + su ** 2), math.sqrt(si ** 2 + sp ** 2)
    return {"d": round(d, 4), "per_seed_d": ds.round(4).tolist(), "se_item": round(si, 4),
            "se_seed_unpaired(fairness)": round(su, 4), "se_seed_paired(rules)": round(sp, 4),
            "z_comb_unpaired": round(d / cu, 2), "z_comb_paired": round(d / cp, 2)}


out = {"label": "POST-HOC review: paired vs unpaired seed SE"}
out["rule3_B_minus_A1"] = {t: both(mm(t, "B_precise"), mm(t, "A1_replica")) for t in ("T1", "T2", "T3")}
r2 = {"ts0": both(mm("T1", "A1_replica"), mm("T1", "C_gaussian_twin"))}
for ts in (1, 2, 3, 4):
    r2[f"ts{ts}"] = both(dg(f"A1_replica_T1_ts{ts}", "T1", ts), dg(f"C_gaussian_twin_T1_ts{ts}", "T1", ts))
out["rule2_T1_A1_minus_C_by_world"] = r2
out["rule2_T2T3_A1_minus_C"] = {t: both(mm(t, "A1_replica"), mm(t, "C_gaussian_twin")) for t in ("T2", "T3")}


def main():
    p = os.path.join(HERE, "review_fairness_recompute_c.json")
    json.dump(out, open(p, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
