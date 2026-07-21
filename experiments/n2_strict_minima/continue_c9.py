#!/usr/bin/env python3
"""
continue_c9.py — CONCRETE Fin-9 / full-N1 CONTINUATION of the four analytic C9(w=2)
winding branches into the actual twisted-XY torus energy.

STATUS: DISCLOSED DEVELOPMENT CONTINUATION (memo `N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md`
prereg-safe sequence STEP 4). This is NOT a verdict rig and emits NO frozen feasibility token.
It answers the existence question the whole N2 organ is gated behind:

    Do the four analytically-proven constraint-subsystem winding branches
    (Foundation/Rung0_Substrate/CycleWinding.lean: q in {-1,0,1,2}, all cos rho_q>0)
    PERSIST as strict, decoder-distinct, isolated minima once the FULL N1 torus
    (unconstrained sites + B_BAND replicated band channels + K_int medium) is restored?

The CycleWinding.lean scope note is explicit that this persistence is NOT proved analytically:
"Nothing here proves that any of the four roots persists after the unconstrained sites, band
channels, or full N1 energy are restored." This file is the disclosed development probe of exactly
that gap. A frozen `C9-FEASIBLE` / `VEHICLE-INFEASIBLE-MULTISTABILITY(v3)` token requires the
integrated v3 prereg (memo steps 6-7): fresh prereg referee, builder, built-rig referee, one clean
fire, separate adjudication. THIS FILE SUPPLIES NONE OF THOSE ROLES.

HONEST INSTRUMENT CEILING: the strict-min certificate here is a FLOATING-POINT numerical certificate
(gradient-norm stationarity + dense symmetric free-Hessian eigenvalue via numpy eigvalsh + a
Gershgorin cross-check). It is NOT the interval-Newton / Krawczyk / exact-LDL^T enclosure that the
memo's 8-point fail-closed certificate ultimately demands (`certs/n2_strict_minima/check.py` is the
exact-rational instrument, and it fails-closed on `full-n1-continuation` by design). A float certificate
can miss a marginal near-zero eigenvalue; it is a development readout, not a proof.

REUSES (read-only import, cited): binding_by_relaxation.py — build_scaffold:442, settle_offset:467,
_init_theta:489, decode_all_free:503, decode_band:218, site_map_for:412, codeword:204, PHI/PSI_BASE,
M_VALUES/B_BAND/K_CONS/ANCHOR_BIND constants. Bond/energy convention (:437-456):
H = -sum_e wmag_e cos(theta_i - theta_j - dphase_e).

CLEAN-RIG: checkpoint/resume-safe (per-branch progress JSON), psutil memory watchdog, deterministic
pinned seeds (SHA-free numpy default_rng), smoke mode, no silent re-roll. Every acceptance threshold is
pinned in CONFIG below BEFORE the run and echoed into the results JSON.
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

# ---------------------------------------------------------------------------
# PINNED CONFIG (frozen before run; echoed into results)
# ---------------------------------------------------------------------------
L = 10                       # torus side; 10 vars (E + V1..V9) need L>=10 (site_map_for:415)
N_RING = 9                   # C9
W_TWIST = 2                  # loop-sum = 2 (mod 5)  => Delta = 4*pi/5 = bb c9Twist
ANALYTIC_BRANCHES = [-1, 0, 1, 2]     # CycleWinding.lean c9StrictBranches (kernel-proven, card=4)

GRAD_TOL = 1e-7              # ||g_free||_inf stationarity tolerance (converge, do NOT stop at fixed depth)
MAX_ITERS = 400_000         # convergence budget (verdict); smoke overrides
CHECK_EVERY = 500           # gradient-norm check cadence
EIG_TOL = 1e-6              # strict-min: lambda_min(free Hessian) must exceed this
DECODE_MARGIN_TOL = 0.10    # min (2nd-nearest - nearest) codeword cost over free bands
DISTINCT_PHASE_TOL = 0.30   # wrapped-phase L2 distance (rad) below which two roots are the SAME basin
UNCON_SEED = 424251         # unconstrained-site init stream (disjoint from all pinned 424242-424250)
MEM_LIMIT_GB = 8.0          # watchdog

K_INT_GRID = [0.3, 0.9, 1.5, 3.0]   # same medium grid as the census pilot / scout


def _mem_guard():
    g = psutil.Process(os.getpid()).memory_info().rss / 1e9
    if g > MEM_LIMIT_GB:
        raise MemoryError(f"RSS {g:.2f} GB exceeded limit {MEM_LIMIT_GB} GB")
    return g


# ---------------------------------------------------------------------------
# Instance + analytic seed
# ---------------------------------------------------------------------------
def gen_c9(w=W_TWIST):
    """Anchored frustrated C9: vars [E,V1..V9]; clamp E=0; ring closes with twist w (mod M)."""
    vars_ = ["E"] + [f"V{k}" for k in range(1, N_RING + 1)]
    cons = [("E", "V1", 0)]
    for k in range(1, N_RING):
        cons.append((f"V{k}", f"V{k + 1}", 0))
    cons.append((f"V{N_RING}", "V1", w))
    return {"vars": vars_, "clamp": {"E": 0},
            "free": [f"V{k}" for k in range(1, N_RING + 1)], "cons": cons}


def c9_twist():
    return 2.0 * np.pi * (W_TWIST % bb.M_VALUES) / bb.M_VALUES   # = 4*pi/5


def winding_residual(q):
    """rho_q = (2*pi*q - Delta)/n  (CycleWinding.lean windingResidual, n=9)."""
    return (2.0 * np.pi * q - c9_twist()) / N_RING


def seed_winding_root(inst, smap, q, cut_closing=False):
    """Seed theta0 for branch q: rigid uniform-residual band rotation V_k = PSI_BASE - k*rho_q,
    E clamped at codeword(0), unconstrained sites from the pinned RNG. This places the state in the
    winding-q basin of the CONSTRAINT subgraph; the settle then relaxes it in the FULL torus."""
    n_tot = L * L
    rng = np.random.default_rng(UNCON_SEED + (q + 5))
    theta = rng.uniform(-np.pi, np.pi, size=n_tot)
    clamp_idx = []
    # E clamp
    theta[smap["E"]] = bb.codeword(0)
    clamp_idx.extend(list(smap["E"].astype(int)))
    rho = winding_residual(q)
    for k in range(1, N_RING + 1):
        theta[smap[f"V{k}"]] = bb.PSI_BASE + (-k * rho)   # rigid band offset
    return theta, np.array(sorted(set(clamp_idx)), dtype=int)


# ---------------------------------------------------------------------------
# Full-torus energy / gradient / Hessian (analytic; bb convention :437-456)
# ---------------------------------------------------------------------------
def _grad_free_inf(theta, bonds, clamp_mask):
    bi, bj, wmag, dph, n_tot = bonds
    d = theta[bi] - theta[bj] - dph
    s = wmag * np.sin(d)
    g = np.zeros(n_tot)
    np.add.at(g, bi, s)
    np.add.at(g, bj, -s)
    g = g * clamp_mask
    return float(np.max(np.abs(g)))


def converge(theta0, bonds, clamp_idx, max_iters, grad_tol):
    """Gradient descent to stationarity (NOT a fixed depth). Returns (theta*, trace)."""
    bi, bj, wmag, dph, n_tot = bonds
    theta = theta0.copy()
    clamp_mask = np.ones(n_tot)
    clamp_mask[clamp_idx] = 0.0
    step = 0.9 / bb._lipschitz(bi, bj, wmag, n_tot, bb.ANCHOR_BIND)
    trace = []
    it = 0
    while it < max_iters:
        for _ in range(CHECK_EVERY):
            d = theta[bi] - theta[bj] - dph
            s = wmag * np.sin(d)
            g = np.zeros(n_tot)
            np.add.at(g, bi, s)
            np.add.at(g, bj, -s)
            g = g * clamp_mask
            theta = theta - step * g
        it += CHECK_EVERY
        gn = float(np.max(np.abs(g)))
        trace.append((it, gn))
        if gn < grad_tol:
            break
    return theta, {"iters": it, "final_grad_inf": trace[-1][1], "converged": trace[-1][1] < grad_tol}


def free_hessian_eigs(theta, bonds, clamp_idx):
    """Dense symmetric free-free Hessian of H=-sum w cos(theta_i-theta_j-dph).
    H_full = graph Laplacian with edge weight c_e = w_e*cos(d_e). Restrict to free indices.
    Returns (lambda_min, lambda_max, gershgorin_lower)."""
    bi, bj, wmag, dph, n_tot = bonds
    d = theta[bi] - theta[bj] - dph
    c = wmag * np.cos(d)                       # effective edge stiffness
    Hmat = np.zeros((n_tot, n_tot))
    np.add.at(Hmat, (bi, bj), -c)
    np.add.at(Hmat, (bj, bi), -c)
    diag = np.zeros(n_tot)
    np.add.at(diag, bi, c)
    np.add.at(diag, bj, c)
    Hmat[np.diag_indices(n_tot)] += diag
    free = np.array([i for i in range(n_tot) if i not in set(clamp_idx.tolist())], dtype=int)
    Hf = Hmat[np.ix_(free, free)]
    ev = np.linalg.eigvalsh(Hf)
    # Gershgorin lower bound on lambda_min (cross-check, direction-safe: a lower bound)
    absoff = np.abs(Hf) - np.diag(np.abs(np.diag(Hf)))
    gersh = float(np.min(np.diag(Hf) - absoff.sum(axis=1)))
    return float(ev.min()), float(ev.max()), gersh


def decode_margins(theta, inst, smap):
    """Per free var: decoded value + (2nd-nearest - nearest) ring-codeword cost gap."""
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
# Continuation of one instance at one K_int
# ---------------------------------------------------------------------------
def continue_instance(inst, K_int, max_iters, tag, cut_label="C9"):
    smap, _ = bb.site_map_for(inst["vars"], L)
    bonds = bb.build_scaffold(inst, L, K_int, smap)
    roots = []
    for q in ANALYTIC_BRANCHES:
        theta0, clamp_idx = seed_winding_root(inst, smap, q)
        g0 = _grad_free_inf(theta0, bonds, np.where(
            np.isin(np.arange(L * L), clamp_idx, invert=True), 1.0, 0.0))
        theta, conv = converge(theta0, bonds, clamp_idx, max_iters, GRAD_TOL)
        lmin, lmax, gersh = free_hessian_eigs(theta, bonds, clamp_idx)
        decvals, min_margin = decode_margins(theta, inst, smap)
        vtuple = tuple(decvals[f"V{k}"]["value"] for k in range(1, N_RING + 1))
        strict = (conv["converged"] and lmin > EIG_TOL)
        decoded_ok = min_margin > DECODE_MARGIN_TOL
        roots.append({
            "q": q, "seed_grad_inf": g0, **conv,
            "lambda_min": lmin, "lambda_max": lmax, "gershgorin_lower": gersh,
            "min_decode_margin": min_margin, "value_tuple": list(vtuple),
            "strict_min": bool(strict), "decoder_clean": bool(decoded_ok),
            "theta_free_hash": hashlib.sha256(theta.round(6).tobytes()).hexdigest()[:16],
            "_theta": theta,
        })
    # distinctness clustering by wrapped-phase distance AND decoded value tuple
    clusters = []
    for r in roots:
        placed = False
        for cl in clusters:
            if wrapped_dist(r["_theta"], cl["rep_theta"]) < DISTINCT_PHASE_TOL:
                cl["members"].append(r["q"]); placed = True; break
        if not placed:
            clusters.append({"rep_theta": r["_theta"], "members": [r["q"]],
                             "value_tuple": r["value_tuple"]})
    distinct_tuples = {tuple(r["value_tuple"]) for r in roots
                       if r["strict_min"] and r["decoder_clean"]}
    certified = [r for r in roots if r["strict_min"] and r["decoder_clean"]]
    # a certified basin = strict-min + decoder-clean + distinct phase cluster
    n_phase_clusters_certified = len({
        id(cl) for cl in clusters
        for m in cl["members"]
        if any(r["q"] == m and r["strict_min"] and r["decoder_clean"] for r in roots)})
    for r in roots:
        del r["_theta"]
    return {
        "tag": tag, "cut_label": cut_label, "K_int": K_int,
        "roots": roots,
        "n_strict_min": sum(r["strict_min"] for r in roots),
        "n_decoder_clean": sum(r["decoder_clean"] for r in roots),
        "n_certified_roots": len(certified),
        "n_distinct_value_tuples_certified": len(distinct_tuples),
        "n_distinct_phase_clusters": len(clusters),
        "n_certified_distinct_basins": min(len(distinct_tuples), n_phase_clusters_certified),
    }


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------
def run(smoke, out_path, progress_path):
    max_iters = 4000 if smoke else MAX_ITERS
    grid = [0.3] if smoke else K_INT_GRID
    t0 = time.time()
    # resume
    done = {}
    if os.path.exists(progress_path):
        done = json.load(open(progress_path))
    results = done.get("results", {})
    for K_int in grid:
        # --- primary: intact C9 ring ---
        key = f"C9_K{K_int}"
        if key not in results:
            print(f"[{time.time()-t0:6.0f}s] continuing C9 ring at K_int={K_int} "
                  f"(mem {_mem_guard():.2f} GB)...", flush=True)
            results[key] = continue_instance(gen_c9(), K_int, max_iters, key, "C9")
            json.dump({"results": results}, open(progress_path, "w"), indent=2)
        # --- MECHANISM ABLATION: cut the closing edge -> tree; winding must collapse ---
        keyc = f"CUT_K{K_int}"
        if keyc not in results:
            print(f"[{time.time()-t0:6.0f}s] cut-edge ablation at K_int={K_int}...", flush=True)
            inst_cut = gen_c9()
            inst_cut["cons"] = inst_cut["cons"][:-1]     # remove (V9,V1,2): ring -> tree
            results[keyc] = continue_instance(inst_cut, K_int, max_iters, keyc, "CUT")
            json.dump({"results": results}, open(progress_path, "w"), indent=2)
    payload = {
        "kind": "DISCLOSED_DEVELOPMENT_CONTINUATION",
        "NOT_A_VERDICT": True,
        "prereg": "docs/N2_C9_CONTINUATION_PREREG_2026-07-17.md",
        "packet": "LM-N2-C9-CONTINUATION",
        "memo_step": "N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md prereg-safe step 4",
        "config": {
            "L": L, "N_RING": N_RING, "W_TWIST": W_TWIST, "analytic_branches": ANALYTIC_BRANCHES,
            "GRAD_TOL": GRAD_TOL, "MAX_ITERS": max_iters, "EIG_TOL": EIG_TOL,
            "DECODE_MARGIN_TOL": DECODE_MARGIN_TOL, "DISTINCT_PHASE_TOL": DISTINCT_PHASE_TOL,
            "M_VALUES": bb.M_VALUES, "B_BAND": bb.B_BAND, "K_CONS": bb.K_CONS,
            "ANCHOR_BIND": bb.ANCHOR_BIND, "smoke": smoke,
        },
        "results": results,
        "wall_seconds": time.time() - t0,
    }
    json.dump(payload, open(out_path, "w"), indent=2)
    print(f"\nwrote {out_path}", flush=True)
    for k, v in results.items():
        print(f"  {k}: certified_distinct_basins={v['n_certified_distinct_basins']} "
              f"strict={v['n_strict_min']}/4 decoder_clean={v['n_decoder_clean']}/4 "
              f"distinct_tuples={v['n_distinct_value_tuples_certified']}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    here = os.path.dirname(__file__)
    if args.smoke:
        run(True, os.path.join(here, "continue_c9_results_smoke.json"),
            os.path.join(here, "continue_c9_progress_smoke.json"))
    elif args.run:
        run(False, os.path.join(here, "continue_c9_results.json"),
            os.path.join(here, "continue_c9_progress.json"))
    else:
        print("pass --smoke or --run")
