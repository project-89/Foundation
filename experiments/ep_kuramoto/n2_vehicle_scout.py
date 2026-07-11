#!/usr/bin/env python3
"""
n2_vehicle_scout.py — EXPLORATORY vehicle scout for the N2 steering campaign. NOT A VERDICT RIG.

STATUS: EXPLORATORY / INFORMATIONAL ONLY. The v2.4 prereg's census pilot (n2_steering_census_pilot.json)
found the gen_G1 CHAIN vehicle infeasible (median certified-B < 4 at every K_int; genuine ceiling under
16x oversampling) — the frozen token VEHICLE-INFEASIBLE-MULTISTABILITY stands untouched by anything in
this file. This scout asks whether a FRUSTRATED-CYCLE instance family clears the same certification bar,
to inform a *future* v3 vehicle amendment (which must re-certify BLIND on fresh calibration seeds).
Nothing here is fished: the v2.4 census procedure is reproduced EXACTLY (occupancy >= 2, 8/8
perturbation-stability at sigma=0.05 depth 300, ridge probe eps_barrier = 0.25*K_int vs the
higher-energy endpoint, wrapped interpolation, N_census=64 depth 300); only the INSTANCE FAMILY differs.

THE PHYSICS (why cycles): gen_G1 builds constraint CHAINS (trees). Trees have no frustration — with the
reference band clamped, constraints propagate uniquely, so the satisfying core is one basin and defect
diversity is poor (the measured pilot result). A RING of variables whose constraint deltas sum to
w != 0 (mod M) is unsatisfiable BY CONSTRUCTION (the loop-sum obstruction, binding_by_relaxation.py
:450-454 bond convention): every ground state must place the violated "defect" edge somewhere on the
ring, and each placement propagates a DISTINCT decodable value tuple (defect on ring edge k =>
V_1..V_k = 0, V_{k+1}..V_n = -w mod M). n_ring placements => up to ~n_ring barrier-separated basins,
each a genuine attractor (moving the defect costs a bond-scale barrier).

Instance: vars = [E, V1..Vn]; clamp = {E: 0} (the v2.4 hard reference, breaks U(1));
cons = (E,V1,0) attachment + ring (V1,V2,0), ..., (V_{n-1},Vn,0), (Vn,V1,w) with w != 0 mod M.

Scout grid: n_ring in {4,5,6} x w in {1,2} x K_INT_GRID x scout seeds {930,931,932}.
Seed streams: init stream base 424250 (disjoint from every pinned stream 424242-424249).
Output: n2_vehicle_scout_results.json (header marks EXPLORATORY).

Reuses (read-only imports, cited): binding_by_relaxation.py build_scaffold:442, settle_offset:467,
_init_theta:489, decode_all_free:503, site_map_for:412, codeword:204, M_VALUES/B_BAND constants.
"""
import json
import time
from collections import Counter

import numpy as np

import binding_by_relaxation as bb

K_INT_GRID = [0.3, 0.9, 1.5, 3.0]          # binding_by_relaxation.py:1303 (same grid as the pilot)
N_CENSUS = 64                                # v2.4 SS1 (frozen census size, reproduced exactly)
DEPTH = 300                                  # census / stability / re-settle depth (v2.4)
SIGMA_PERTURB = 0.05                         # v2.4 stability probe
N_PROBES = 8                                 # v2.4 stability probe count
EPS_BARRIER_PER_KINT = 0.25                  # v2.4 round-4 S2: eps_barrier = 0.25*K_int
L = 10                                       # verdict scale (pilot used L=10)
SCOUT_SEEDS = [930, 931, 932]                # fresh; v3 must re-certify on DIFFERENT fresh seeds
INIT_STREAM_BASE = 424250                    # disjoint from pinned streams 424242-424249
RIDGE_STEPS = 41


def gen_cycle(n_ring, w):
    """Frustrated ring: deltas sum to w != 0 mod M => unsatisfiable; defect placements = basins."""
    vars_ = ["E"] + [f"V{k}" for k in range(1, n_ring + 1)]
    cons = [("E", "V1", 0)]
    for k in range(1, n_ring):
        cons.append((f"V{k}", f"V{k + 1}", 0))
    cons.append((f"V{n_ring}", "V1", w))     # loop-sum = w (mod M): the frustration
    return {"vars": vars_, "cons": cons, "clamp": {"E": 0},
            "free": [f"V{k}" for k in range(1, n_ring + 1)]}


def scaffold_energy(theta, bonds):
    bi, bj, wmag, dph, _ = bonds
    return float(-(wmag * np.cos(theta[bi] - theta[bj] - dph)).sum())


def wrap(x):
    return (x + np.pi) % (2.0 * np.pi) - np.pi


def census(inst, K_int, cell_seed):
    """The v2.4 census, verbatim procedure, on one instance at one K_int. Returns the cell report."""
    smap, _ = bb.site_map_for(inst["vars"], L)
    bonds = bb.build_scaffold(inst, L, K_int, smap)
    n_tot = bonds[4]

    # -- N_CENSUS free settles from varied inits --------------------------------
    reps, labels = {}, []
    clamp_idx_ref = None
    for t in range(N_CENSUS):
        theta0, clamp_idx = bb._init_theta(inst, L, smap, INIT_STREAM_BASE + cell_seed * 100000 + t)
        clamp_idx_ref = clamp_idx
        th = bb.settle_offset(theta0, bonds, n_tot, clamp_idx, DEPTH)
        lab = tuple(sorted(bb.decode_all_free(th, inst, smap).items()))
        labels.append(lab)
        reps.setdefault(lab, th)
    occ = Counter(labels)

    # -- occupancy >= 2 ----------------------------------------------------------
    cands = [l for l, c in occ.items() if c >= 2]

    # -- 8/8 perturbation stability ----------------------------------------------
    free = np.ones(n_tot, dtype=bool)
    free[clamp_idx_ref] = False
    stable = []
    for lab in cands:
        th = reps[lab]
        rngp = np.random.default_rng((abs(hash(lab)) + cell_seed) % (2 ** 32))
        ok = True
        for _ in range(N_PROBES):
            pert = th.copy()
            pert[free] = pert[free] + rngp.normal(0.0, SIGMA_PERTURB, int(free.sum()))
            th2 = bb.settle_offset(pert, bonds, n_tot, clamp_idx_ref, DEPTH)
            if tuple(sorted(bb.decode_all_free(th2, inst, smap).items())) != lab:
                ok = False
                break
        if ok:
            stable.append(lab)

    # -- ridge-probe merge (wrapped interpolation, higher endpoint, 0.25*K_int) --
    eps = EPS_BARRIER_PER_KINT * K_int
    parent = {l: l for l in stable}

    def find(l):
        while parent[l] != l:
            l = parent[l]
        return l

    barrier_report = []
    for a in range(len(stable)):
        for b in range(a + 1, len(stable)):
            la, lb = stable[a], stable[b]
            ta, tb = reps[la], reps[lb]
            dvec = wrap(tb - ta)
            path = [scaffold_energy(ta + t * dvec, bonds) for t in np.linspace(0.0, 1.0, RIDGE_STEPS)]
            path_max = max(path)
            higher = max(path[0], path[-1])
            has_barrier = bool(path_max >= higher + eps)
            barrier_report.append({"pair": [str(la), str(lb)], "path_max": path_max,
                                   "higher_endpoint": higher, "eps": eps, "has_barrier": has_barrier})
            if not has_barrier:
                ra, rb = find(la), find(lb)
                if ra != rb:
                    parent[rb] = ra

    B = len({find(l) for l in stable})
    return {"B_certified": B, "n_distinct_labels": len(occ),
            "occupancy_top": [[str(l), c] for l, c in occ.most_common(8)],
            "n_occ2_candidates": len(cands), "n_stability_certified": len(stable),
            "barrier_report": barrier_report}


def main():
    t0 = time.time()
    out = {"STATUS": "EXPLORATORY VEHICLE SCOUT — NOT A VERDICT; the v2.4 chain-vehicle token "
                     "VEHICLE-INFEASIBLE-MULTISTABILITY stands untouched. Informs a FUTURE v3 vehicle "
                     "amendment, which must re-certify BLIND on fresh calibration seeds.",
           "procedure": "v2.4 census reproduced exactly (N=64, depth 300, occ>=2, 8/8 stability "
                        "sigma=0.05, ridge 0.25*K_int vs higher endpoint, wrapped interpolation); "
                        "only the instance family differs (frustrated cycles vs gen_G1 chains).",
           "grid": {"n_ring": [4, 5, 6], "w": [1, 2], "K_int": K_INT_GRID, "seeds": SCOUT_SEEDS},
           "cells": []}
    for n_ring in [4, 5, 6]:
        for w in [1, 2]:
            inst = gen_cycle(n_ring, w)
            for K_int in K_INT_GRID:
                for s in SCOUT_SEEDS:
                    rep = census(inst, K_int, cell_seed=s * 10 + n_ring)
                    rep.update({"n_ring": n_ring, "w": w, "K_int": K_int, "seed": s})
                    out["cells"].append(rep)
                    print(f"n_ring={n_ring} w={w} K_int={K_int} seed={s}: "
                          f"B={rep['B_certified']} (labels={rep['n_distinct_labels']}, "
                          f"occ2={rep['n_occ2_candidates']}, stable={rep['n_stability_certified']})")
    # summary: median B per (n_ring, w, K_int)
    summ = {}
    for c in out["cells"]:
        key = f"n{c['n_ring']}_w{c['w']}_K{c['K_int']}"
        summ.setdefault(key, []).append(c["B_certified"])
    out["median_B_by_config"] = {k: float(np.median(v)) for k, v in sorted(summ.items())}
    out["configs_with_median_B_ge_4"] = [k for k, v in out["median_B_by_config"].items() if v >= 4]
    out["wall_seconds"] = round(time.time() - t0, 1)
    with open("n2_vehicle_scout_results.json", "w") as f:
        json.dump(out, f, indent=1)
    print("\nmedian B by config:", json.dumps(out["median_B_by_config"], indent=1))
    print("configs with median B >= 4:", out["configs_with_median_B_ge_4"])
    print(f"wall: {out['wall_seconds']}s -> n2_vehicle_scout_results.json")


if __name__ == "__main__":
    main()
