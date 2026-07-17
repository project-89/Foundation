#!/usr/bin/env python3
"""
substrate_search.py -- SYSTEMATIC substrate-config-space SEARCH for >=4 robust decoder-distinct
strict-minimum basins (the N2 steering-organ requirement).

STATUS: DISCLOSED DEVELOPMENT PROBE (same tier as continue_c9.py). NOT a verdict rig; emits NO
frozen feasibility token. Prereg: docs/SUBSTRATE_MULTISTABILITY_SEARCH_PREREG_2026-07-17.md.

MOTIVATION: continue_c9.py showed the C9(w=2) winding vehicle merges to <=2 certified distinct
basins everywhere in the full N1 torus (best case K_int=0.3). Rather than test one more candidate
vehicle by hand, this script SWEEPS the substrate config space -- coupling strength, ring size,
winding number, explicit symmetry-breaking field, and independent-ring (product-topology) --
reusing continue_c9's EXACT certifier (converge-to-stationarity, free-Hessian eigvalsh strict-min,
decoder margin, wrapped-phase distinctness) so results are directly comparable.

REUSES (read-only import): binding_by_relaxation.py (bb) -- same as continue_c9.py.
Certifier logic (converge / free_hessian_eigs / decode_margins / wrapped_dist / distinctness
clustering) is copied from continue_c9.py verbatim, generalized to (a) parametric ring size N_RING
and winding w, (b) parametric torus side L, (c) an explicit ANCHOR_BIND onsite symmetry-breaking
term (matches bb.settle_offset's anchor convention exactly: g += anchor*sin(theta)*free_mask,
Hessian diag += anchor*cos(theta)), (d) a two-independent-ring product-topology instance.

HONEST CEILING (same as continue_c9): floating-point eigvalsh + Gershgorin cross-check, NOT an
interval-Newton / Krawczyk / exact-LDL^T enclosure. Development readout, not proof.

CLEAN-RIG: checkpoint/resume-safe (incremental JSON after every cell), psutil memory watchdog,
deterministic pinned seeds, smoke mode.
"""
import argparse
import json
import os
import sys
import time
import hashlib

import numpy as np
import psutil

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ep_kuramoto"))
import binding_by_relaxation as bb  # noqa: E402

HERE = os.path.dirname(__file__)

# ---------------------------------------------------------------------------
# PINNED CONFIG (frozen before run; echoed into results)
# ---------------------------------------------------------------------------
GRAD_TOL = 1e-7
MAX_ITERS_FULL = 400_000
MAX_ITERS_SMOKE = 4_000
CHECK_EVERY = 500
EIG_TOL = 1e-6
DECODE_MARGIN_TOL = 0.10
DISTINCT_PHASE_TOL = 0.30
UNCON_SEED_BASE = 424251          # same stream family as continue_c9 (disjoint 424242-424250)
MEM_LIMIT_GB = 8.0
N_REPS = 2                        # independent unconstrained-site re-inits per (cell, q) for robustness

# --- AXIS GRIDS (justified in the prereg doc) ---
AXIS_K_INT_FINE = [0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.45, 0.6, 0.9, 1.5, 3.0]
AXIS_N_RING = [5, 6, 7, 8, 9, 12]           # ring size / "room"
AXIS_W = [1, 2, 3, 4]                        # winding number (at N_RING=9)
AXIS_ANCHOR = [0.0, 0.02, 0.05, 0.1, 0.2]    # explicit symmetry-breaking onsite field

BASELINE_K = 0.3       # best point found by continue_c9 for the intact C9(w=2) ring
BASELINE_N = 9
BASELINE_W = 2
BASELINE_L = 10


def _mem_guard():
    g = psutil.Process(os.getpid()).memory_info().rss / 1e9
    if g > MEM_LIMIT_GB:
        raise MemoryError(f"RSS {g:.2f} GB exceeded limit {MEM_LIMIT_GB} GB")
    return g


# ---------------------------------------------------------------------------
# Generalized instance + seed (axis: ring size N_RING, winding w, torus side L)
# ---------------------------------------------------------------------------
def gen_ring(n_ring, w, prefix="V"):
    """Anchored frustrated C_n_ring(w): vars [E,V1..Vn]; clamp E=0; ring closes with twist w (mod M)."""
    vars_ = [f"{prefix}E"] + [f"{prefix}{k}" for k in range(1, n_ring + 1)]
    cons = [(f"{prefix}E", f"{prefix}1", 0)]
    for k in range(1, n_ring):
        cons.append((f"{prefix}{k}", f"{prefix}{k + 1}", 0))
    cons.append((f"{prefix}{n_ring}", f"{prefix}1", w))
    return {"vars": vars_, "clamp": {f"{prefix}E": 0},
            "free": [f"{prefix}{k}" for k in range(1, n_ring + 1)], "cons": cons}


def merge_instances(insts):
    """Merge multiple independent ring instances onto one shared torus (product topology)."""
    vars_ = []
    clamp = {}
    free = []
    cons = []
    for inst in insts:
        vars_ += inst["vars"]
        clamp.update(inst["clamp"])
        free += inst["free"]
        cons += inst["cons"]
    return {"vars": vars_, "clamp": clamp, "free": free, "cons": cons}


def ring_twist(w, M):
    return 2.0 * np.pi * (w % M) / M


def winding_residual(q, w, n_ring, M):
    return (2.0 * np.pi * q - ring_twist(w, M)) / n_ring


def q_candidates(M):
    """Heuristic seed set: M consecutive integers centered at 0. Generalizes CycleWinding.lean's
    proven {-1,0,1,2} (M=5,w=2 special case) to arbitrary (n_ring,w) -- NOT a proven branch set,
    an empirical seed sweep. Disclosed."""
    lo = -(M // 2)
    return list(range(lo, lo + M))


def seed_ring(theta, smap, prefix, n_ring, w, q, M, rng):
    """Seed one ring's band offsets for winding branch q (continue_c9.seed_winding_root, generalized)."""
    rho = winding_residual(q, w, n_ring, M)
    theta[smap[f"{prefix}E"]] = bb.codeword(0)
    for k in range(1, n_ring + 1):
        theta[smap[f"{prefix}{k}"]] = bb.PSI_BASE + (-k * rho)
    return theta


def full_seed(inst, smap, L, ring_specs, seed_seed):
    """ring_specs: list of (prefix, n_ring, w, q). Unconstrained sites from pinned rng; each ring's
    band set per its own q."""
    n_tot = L * L
    rng = np.random.default_rng(seed_seed)
    theta = rng.uniform(-np.pi, np.pi, size=n_tot)
    clamp_idx = []
    smap_ = smap
    for prefix, n_ring, w, q in ring_specs:
        theta = seed_ring(theta, smap_, prefix, n_ring, w, q, bb.M_VALUES, rng)
        clamp_idx.extend(list(smap_[f"{prefix}E"].astype(int)))
    return theta, np.array(sorted(set(clamp_idx)), dtype=int)


# ---------------------------------------------------------------------------
# Certifier (verbatim logic from continue_c9.py, generalized with anchor support)
# ---------------------------------------------------------------------------
def converge(theta0, bonds, clamp_idx, max_iters, grad_tol, anchor=0.0):
    bi, bj, wmag, dph, n_tot = bonds
    theta = theta0.copy()
    clamp_mask = np.ones(n_tot)
    clamp_mask[clamp_idx] = 0.0
    step = 0.9 / (bb._lipschitz(bi, bj, wmag, n_tot, anchor))
    trace = []
    it = 0
    while it < max_iters:
        for _ in range(CHECK_EVERY):
            d = theta[bi] - theta[bj] - dph
            s = wmag * np.sin(d)
            g = np.zeros(n_tot)
            np.add.at(g, bi, s)
            np.add.at(g, bj, -s)
            if anchor:
                g += anchor * np.sin(theta)
            g = g * clamp_mask
            theta = theta - step * g
        it += CHECK_EVERY
        gn = float(np.max(np.abs(g)))
        trace.append((it, gn))
        if gn < grad_tol:
            break
    return theta, {"iters": it, "final_grad_inf": trace[-1][1], "converged": trace[-1][1] < grad_tol}


def free_hessian_eigs(theta, bonds, clamp_idx, anchor=0.0):
    bi, bj, wmag, dph, n_tot = bonds
    d = theta[bi] - theta[bj] - dph
    c = wmag * np.cos(d)
    Hmat = np.zeros((n_tot, n_tot))
    np.add.at(Hmat, (bi, bj), -c)
    np.add.at(Hmat, (bj, bi), -c)
    diag = np.zeros(n_tot)
    np.add.at(diag, bi, c)
    np.add.at(diag, bj, c)
    if anchor:
        diag += anchor * np.cos(theta)
    Hmat[np.diag_indices(n_tot)] += diag
    free = np.array([i for i in range(n_tot) if i not in set(clamp_idx.tolist())], dtype=int)
    Hf = Hmat[np.ix_(free, free)]
    ev = np.linalg.eigvalsh(Hf)
    absoff = np.abs(Hf) - np.diag(np.abs(np.diag(Hf)))
    gersh = float(np.min(np.diag(Hf) - absoff.sum(axis=1)))
    return float(ev.min()), float(ev.max()), gersh


def decode_margins(theta, inst, smap):
    out = {}
    min_margin = 1e18
    for name in inst["free"]:
        ts = theta[smap[name]]
        costs = np.sum(1.0 - np.cos(ts[None, :] - bb.PHI), axis=1)
        order = np.argsort(costs)
        val = int(order[0])
        margin = float(costs[order[1]] - costs[order[0]])
        out[name] = {"value": val, "margin": margin}
        min_margin = min(min_margin, margin)
    return out, min_margin


def wrapped_dist(ta, tb):
    return float(np.sqrt(np.sum(bb._wrap(ta - tb) ** 2)))


# ---------------------------------------------------------------------------
# One cell: multiple ring instances sharing one substrate, multi-seed continuation
# ---------------------------------------------------------------------------
def run_cell(cell_tag, ring_defs, K_int, L, anchor, max_iters, n_reps=N_REPS):
    """ring_defs: list of (prefix, n_ring, w). Seeds the cartesian product of each ring's
    q_candidates (capped) x n_reps. Returns cell result dict."""
    insts = [gen_ring(n, w, prefix=p) for (p, n, w) in ring_defs]
    inst = merge_instances(insts)
    smap, _ = bb.site_map_for(inst["vars"], L)
    bonds = bb.build_scaffold(inst, L, K_int, smap)

    # cartesian product of q over rings (cap total combos to keep tractable)
    per_ring_qs = [q_candidates(bb.M_VALUES) for _ in ring_defs]
    combos = [()]
    for qs in per_ring_qs:
        combos = [c + (q,) for c in combos for q in qs]
    MAX_COMBOS = 30
    if len(combos) > MAX_COMBOS:
        # deterministic stride subsample to stay tractable, always keep the all-zero-index combo
        stride = max(1, len(combos) // MAX_COMBOS)
        combos = combos[::stride][:MAX_COMBOS]

    roots = []
    for combo in combos:
        for rep in range(n_reps):
            seed_seed = UNCON_SEED_BASE + rep * 1000 + sum((q + 5) * (7 ** i) for i, q in enumerate(combo))
            ring_specs = [(p, n, w, q) for (p, n, w), q in zip(ring_defs, combo)]
            theta0, clamp_idx = full_seed(inst, smap, L, ring_specs, seed_seed)
            theta, conv = converge(theta0, bonds, clamp_idx, max_iters, GRAD_TOL, anchor=anchor)
            lmin, lmax, gersh = free_hessian_eigs(theta, bonds, clamp_idx, anchor=anchor)
            decvals, min_margin = decode_margins(theta, inst, smap)
            vtuple = tuple(decvals[name]["value"] for name in inst["free"])
            strict = (conv["converged"] and lmin > EIG_TOL)
            decoded_ok = min_margin > DECODE_MARGIN_TOL
            roots.append({
                "combo": combo, "rep": rep, **conv,
                "lambda_min": lmin, "lambda_max": lmax, "gershgorin_lower": gersh,
                "min_decode_margin": min_margin, "value_tuple": list(vtuple),
                "strict_min": bool(strict), "decoder_clean": bool(decoded_ok),
                "theta_free_hash": hashlib.sha256(theta.round(6).tobytes()).hexdigest()[:16],
                "_theta": theta,
            })

    # distinctness clustering (identical logic to continue_c9)
    clusters = []
    for r in roots:
        placed = False
        for cl in clusters:
            if wrapped_dist(r["_theta"], cl["rep_theta"]) < DISTINCT_PHASE_TOL:
                cl["members"].append((tuple(r["combo"]), r["rep"])); placed = True; break
        if not placed:
            clusters.append({"rep_theta": r["_theta"], "members": [(tuple(r["combo"]), r["rep"])],
                              "value_tuple": r["value_tuple"]})
    certified = [r for r in roots if r["strict_min"] and r["decoder_clean"]]
    distinct_tuples = {tuple(r["value_tuple"]) for r in certified}
    n_phase_clusters_certified = len({
        id(cl) for cl in clusters
        for (combo, rep) in cl["members"]
        if any(tuple(r["combo"]) == combo and r["rep"] == rep and r["strict_min"] and r["decoder_clean"]
               for r in roots)})

    # robustness across reps: for each combo, do its n_reps land in the same cluster + same value tuple?
    robust_combos = 0
    total_combos_certified = 0
    for combo in combos:
        reps_r = [r for r in roots if tuple(r["combo"]) == combo]
        if all(r["strict_min"] and r["decoder_clean"] for r in reps_r):
            total_combos_certified += 1
            tuples_here = {tuple(r["value_tuple"]) for r in reps_r}
            if len(tuples_here) == 1:
                robust_combos += 1

    for r in roots:
        del r["_theta"]

    n_certified_distinct_basins = min(len(distinct_tuples), n_phase_clusters_certified)
    return {
        "cell_tag": cell_tag, "ring_defs": ring_defs, "K_int": K_int, "L": L, "anchor": anchor,
        "n_seed_combos": len(combos), "n_reps": n_reps,
        "n_strict_min": sum(r["strict_min"] for r in roots),
        "n_decoder_clean": sum(r["decoder_clean"] for r in roots),
        "n_certified_roots": len(certified),
        "n_distinct_value_tuples_certified": len(distinct_tuples),
        "n_distinct_phase_clusters": len(clusters),
        "n_certified_distinct_basins": n_certified_distinct_basins,
        "n_combos_certified_robust_across_reps": robust_combos,
        "n_combos_certified_total": total_combos_certified,
        "lambda_min_range": [min((r["lambda_min"] for r in roots), default=None),
                             max((r["lambda_min"] for r in roots), default=None)],
        "gershgorin_all_positive": bool(all(r["gershgorin_lower"] > 0 for r in roots)) if roots else None,
        "roots_sample": roots[:8],   # keep JSON bounded; full roots not needed for the map
    }


# ---------------------------------------------------------------------------
# Grid driver
# ---------------------------------------------------------------------------
def build_grid(smoke):
    """Return list of (cell_tag, ring_defs, K_int, L, anchor) -- the whole sweep, axis by axis."""
    cells = []
    k_grid = AXIS_K_INT_FINE if not smoke else [0.3, 0.9]
    n_grid = AXIS_N_RING if not smoke else [9]
    w_grid = AXIS_W if not smoke else [2]
    a_grid = AXIS_ANCHOR if not smoke else [0.0, 0.1]

    # AXIS 1: K_int fine/weak sweep (baseline ring N=9,w=2)
    for K in k_grid:
        cells.append((f"axisK_K{K}", [("V", BASELINE_N, BASELINE_W)], K, BASELINE_L, 0.0))

    # AXIS 2: ring size / room (at best-known K=0.3)
    for n in n_grid:
        L = max(BASELINE_L, n + 2)
        cells.append((f"axisN_N{n}", [("V", n, BASELINE_W)], BASELINE_K, L, 0.0))

    # AXIS 3: winding number (at N=9, K=0.3)
    for w in w_grid:
        cells.append((f"axisW_w{w}", [("V", BASELINE_N, w)], BASELINE_K, BASELINE_L, 0.0))

    # AXIS 4: explicit symmetry-breaking field (at N=9,w=2,K=0.3)
    for a in a_grid:
        cells.append((f"axisA_a{a}", [("V", BASELINE_N, BASELINE_W)], BASELINE_K, BASELINE_L, a))

    # AXIS 5: product topology -- two independent C9(w=2) rings sharing one torus
    L_prod = 22
    cells.append(("axisP_2ring", [("A", BASELINE_N, BASELINE_W), ("B", BASELINE_N, BASELINE_W)],
                   BASELINE_K, L_prod, 0.0))
    if not smoke:
        # also at the next K up, and a 3-ring product (more room -> more sectors?)
        cells.append(("axisP_2ring_K09", [("A", BASELINE_N, BASELINE_W), ("B", BASELINE_N, BASELINE_W)],
                       0.9, L_prod, 0.0))
        L_prod3 = 32
        cells.append(("axisP_3ring", [("A", BASELINE_N, BASELINE_W), ("B", BASELINE_N, BASELINE_W),
                                       ("C", BASELINE_N, BASELINE_W)], BASELINE_K, L_prod3, 0.0))
    return cells


def run(smoke, out_path, progress_path):
    max_iters = MAX_ITERS_SMOKE if smoke else MAX_ITERS_FULL
    t0 = time.time()
    done = {}
    if os.path.exists(progress_path):
        done = json.load(open(progress_path))
    results = done.get("results", {})
    grid = build_grid(smoke)
    print(f"grid has {len(grid)} cells", flush=True)
    for (tag, ring_defs, K_int, L, anchor) in grid:
        if tag in results:
            continue
        print(f"[{time.time()-t0:6.0f}s] cell {tag} (rings={ring_defs}, K={K_int}, L={L}, "
              f"anchor={anchor}) mem={_mem_guard():.2f}GB ...", flush=True)
        try:
            results[tag] = run_cell(tag, ring_defs, K_int, L, anchor, max_iters)
        except MemoryError as e:
            results[tag] = {"cell_tag": tag, "error": str(e)}
        json.dump({"results": results}, open(progress_path, "w"), indent=2)
        r = results[tag]
        if "error" not in r:
            print(f"    -> certified_distinct_basins={r['n_certified_distinct_basins']} "
                  f"robust_combos={r['n_combos_certified_robust_across_reps']}/"
                  f"{r['n_combos_certified_total']} strict={r['n_strict_min']}", flush=True)

    payload = {
        "kind": "DISCLOSED_DEVELOPMENT_SEARCH",
        "NOT_A_VERDICT": True,
        "prereg": "docs/SUBSTRATE_MULTISTABILITY_SEARCH_PREREG_2026-07-17.md",
        "packet": "LM-N2-SUBSTRATE-SEARCH",
        "config": {
            "GRAD_TOL": GRAD_TOL, "MAX_ITERS": max_iters, "EIG_TOL": EIG_TOL,
            "DECODE_MARGIN_TOL": DECODE_MARGIN_TOL, "DISTINCT_PHASE_TOL": DISTINCT_PHASE_TOL,
            "M_VALUES": bb.M_VALUES, "B_BAND": bb.B_BAND, "K_CONS": bb.K_CONS, "N_REPS": N_REPS,
            "smoke": smoke,
        },
        "results": results,
        "wall_seconds": time.time() - t0,
    }
    json.dump(payload, open(out_path, "w"), indent=2)
    print(f"\nwrote {out_path}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    if args.smoke:
        run(True, os.path.join(HERE, "substrate_search_results_smoke.json"),
            os.path.join(HERE, "substrate_search_progress_smoke.json"))
    elif args.run:
        run(False, os.path.join(HERE, "substrate_search_results.json"),
            os.path.join(HERE, "substrate_search_progress.json"))
    else:
        print("pass --smoke or --run")
