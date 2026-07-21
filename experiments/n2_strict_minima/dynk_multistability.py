#!/usr/bin/env python3
"""
dynk_multistability.py — does DYNAMICAL K sustain >=4 distinct basins in a SINGLE C9(w=2)
winding-ring motif, where the identical topology under a STATIC uniform K_int medium gave
<=2 (`continue_c9_results.json`, `docs/SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md`)?

STATUS: DISCLOSED DEVELOPMENT PROBE. Prereg: docs/DYNK_MULTISTABILITY_PREREG_2026-07-17.md
(read that file for the full instrument-change disclosure). This is NOT a verdict rig and
emits NO frozen feasibility token.

INSTRUMENT CHANGE (see prereg): the free-Hessian strict-min eigenvalue certificate used by
continue_c9.py / substrate_search.py is NOT applicable once K is itself a dynamical variable
(it is only a valid second-order stability object for a FIXED-K static energy). This file
replaces it with PERTURB-AND-RETURN: joint (theta,K) relaxation to stationarity, then several
independent small random kicks, re-relaxed, checked for return to the same decoded value tuple
and phase-cluster. This is a weaker, numerical Lyapunov proxy, not an eigenvalue proof.

REUSES (read-only import): binding_by_relaxation.py (bb) for site_map_for, build_scaffold,
PHI/PSI_BASE/M_VALUES/K_CONS/ANCHOR_BIND/_wrap/_lipschitz/codeword; continue_c9.py (cc9) for
gen_c9, seed_winding_root, winding_residual, c9_twist -- unmodified, imported not copied.
substrate_search.py (ss) for merge_instances/gen_ring (optional 2-ring cheap check only).

Bond layout convention (bb.build_scaffold, verbatim): the FIRST len(PI) entries of the returned
(bi,bj,wmag,dph) arrays are the uniform torus MEDIUM bonds (initial weight K_int, dphase=0); all
bonds after that index are the FIXED constraint bonds (weight K_CONS) that encode the ring/tree
identity. Only the medium-bond weights are made dynamical here; constraint bonds are never
touched (rewiring them would be a different, out-of-scope experiment).

CLEAN-RIG: checkpoint/resume-safe (per-cell progress JSON), psutil memory watchdog, deterministic
pinned seeds, smoke mode, every threshold pinned in CONFIG and echoed into the results JSON.
"""
import argparse
import hashlib
import json
import os
import sys
import time

import numpy as np
import psutil

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ep_kuramoto"))
import binding_by_relaxation as bb  # noqa: E402
import continue_c9 as cc9  # noqa: E402
import substrate_search as ss  # noqa: E402 (read-only reuse: merge_instances, gen_ring)

# ---------------------------------------------------------------------------
# PINNED CONFIG
# ---------------------------------------------------------------------------
L = 10
N_RING = 9
W_TWIST = 2
ANALYTIC_BRANCHES = [-1, 0, 1, 2]

GRAD_TOL = 1e-7
K_TOL = 1e-4                 # joint-stationarity: max |delta K_ij| per outer step below this
OUTER_CHECK = 50             # theta micro-steps per outer (theta,K) coupling step
MAX_OUTER = 4000             # outer-step budget (verdict); smoke overrides
DECODE_MARGIN_TOL = 0.10
DISTINCT_PHASE_TOL = 0.30
MEM_LIMIT_GB = 8.0

N_KICKS = 3                  # perturb-and-return trials per joint-stationary config
THETA_KICK_STD = 0.05        # rad, free sites only
K_KICK_FRAC = 0.10           # multiplicative +-10% per medium edge

K_RULES = ["hebbian", "gated"]
ETAS = [0.05, 0.2]
K_INT_GRID = [0.3, 0.9]      # also serves as K_max scale (K_max = K_CONS = 2.0 fixed ceiling;
                              # K_int is the INITIAL medium weight / nominal scale, comparable to
                              # the static sweep's own tested points)
K_MAX = bb.K_CONS             # 2.0 -- medium can never out-couple the constraint bonds

RANDOM_SEED_BASE = 424900     # disjoint from continue_c9's 424242-424251 and substrate_search's stream
N_RANDOM_SEEDS = 4


def _mem_guard():
    g = psutil.Process(os.getpid()).memory_info().rss / 1e9
    if g > MEM_LIMIT_GB:
        raise MemoryError(f"RSS {g:.2f} GB exceeded limit {MEM_LIMIT_GB} GB")
    return g


# ---------------------------------------------------------------------------
# Joint (theta, K) coupled relaxation
# ---------------------------------------------------------------------------
def split_medium_constraint(bonds, n_medium):
    bi, bj, wmag, dph, n_tot = bonds
    return n_medium, bi, bj, wmag.copy(), dph, n_tot


def theta_micro_steps(theta, bi, bj, wmag, dph, clamp_mask, step, n_steps):
    g = np.zeros_like(theta)
    for _ in range(n_steps):
        d = theta[bi] - theta[bj] - dph
        s = wmag * np.sin(d)
        g = np.zeros_like(theta)
        np.add.at(g, bi, s)
        np.add.at(g, bj, -s)
        g = g * clamp_mask
        theta = theta - step * g
    return theta, float(np.max(np.abs(g)))


def k_update(rule, eta, theta, bi_m, bj_m, wmag_m, n_free_ids=None):
    """One K-dynamics step on the medium-bond subset only. Returns new wmag_m, max|delta|."""
    d = theta[bi_m] - theta[bj_m]
    cos_d = np.cos(d)
    if rule == "hebbian":
        target = K_MAX * cos_d
    elif rule == "gated":
        # global order parameter over ALL sites (medium is the whole torus here)
        z = np.mean(np.exp(1j * theta))
        psi = np.angle(z)
        a_i = np.clip(np.cos(theta[bi_m] - psi), 0.0, 1.0)
        a_j = np.clip(np.cos(theta[bj_m] - psi), 0.0, 1.0)
        g_ij = a_i * a_j
        target = K_MAX * cos_d * (1.0 - g_ij)
    else:
        raise ValueError(rule)
    new_wmag = wmag_m + eta * (target - wmag_m)
    new_wmag = np.clip(new_wmag, 0.0, K_MAX)
    dk = float(np.max(np.abs(new_wmag - wmag_m)))
    return new_wmag, dk


def joint_relax(theta0, bonds, n_medium, clamp_idx, rule, eta, max_outer, grad_tol=GRAD_TOL,
                 k_tol=K_TOL):
    bi, bj, wmag0, dph, n_tot = bonds
    wmag = wmag0.copy()
    theta = theta0.copy()
    clamp_mask = np.ones(n_tot)
    clamp_mask[clamp_idx] = 0.0
    bi_m, bj_m, wmag_m_idx = bi[:n_medium], bj[:n_medium], slice(0, n_medium)
    outer = 0
    theta_gn = 1e18
    k_dn = 1e18
    while outer < max_outer:
        step = 0.9 / bb._lipschitz(bi, bj, wmag, n_tot, bb.ANCHOR_BIND)
        theta, theta_gn = theta_micro_steps(theta, bi, bj, wmag, dph, clamp_mask, step, OUTER_CHECK)
        new_medium, k_dn = k_update(rule, eta, theta, bi_m, bj_m, wmag[wmag_m_idx])
        wmag[wmag_m_idx] = new_medium
        outer += 1
        if theta_gn < grad_tol and k_dn < k_tol:
            break
    return theta, wmag, {
        "outer_steps": outer, "final_theta_grad_inf": theta_gn, "final_k_delta": k_dn,
        "joint_converged": bool(theta_gn < grad_tol and k_dn < k_tol),
    }


def decode_and_hash(theta, inst, smap):
    decvals, min_margin = ss.decode_margins(theta, inst, smap)
    vtuple = tuple(decvals[name]["value"] for name in inst["free"])
    return vtuple, min_margin


# ---------------------------------------------------------------------------
# Perturb-and-return stability check
# ---------------------------------------------------------------------------
def perturb_and_return(theta_star, wmag_star, bonds, n_medium, clamp_idx, rule, eta, inst, smap,
                        rng, max_outer):
    bi, bj, _, dph, n_tot = bonds
    vtuple0, _ = decode_and_hash(theta_star, inst, smap)
    n_return = 0
    for _ in range(N_KICKS):
        theta_k = theta_star.copy()
        free_mask = np.ones(n_tot, dtype=bool)
        free_mask[clamp_idx] = False
        theta_k[free_mask] += rng.normal(0.0, THETA_KICK_STD, size=int(free_mask.sum()))
        wmag_k = wmag_star.copy()
        wmag_k[:n_medium] *= (1.0 + rng.uniform(-K_KICK_FRAC, K_KICK_FRAC, size=n_medium))
        wmag_k[:n_medium] = np.clip(wmag_k[:n_medium], 0.0, K_MAX)
        bonds_k = (bi, bj, wmag_k, dph, n_tot)
        theta_r, wmag_r, conv = joint_relax(theta_k, bonds_k, n_medium, clamp_idx, rule, eta, max_outer)
        vtuple_r, _ = decode_and_hash(theta_r, inst, smap)
        pdist = cc9.wrapped_dist(theta_r, theta_star)
        returned = conv["joint_converged"] and vtuple_r == vtuple0 and pdist < DISTINCT_PHASE_TOL
        if returned:
            n_return += 1
    return n_return, n_return == N_KICKS


# ---------------------------------------------------------------------------
# One cell: (rule, eta, K_int) x seeds
# ---------------------------------------------------------------------------
def n_medium_bonds(L):
    PI, PJ, _ = bb.em.lattice_neighbors(L)
    return len(PI)


def run_cell(rule, eta, K_int, max_outer, tag, ring_gen=None, L_local=L):
    """ring_gen: optional callable() -> inst, for the two-ring cheap check; default = single C9(w=2)."""
    inst = ring_gen() if ring_gen is not None else cc9.gen_c9(W_TWIST)
    smap, _ = bb.site_map_for(inst["vars"], L_local)
    bonds0 = bb.build_scaffold(inst, L_local, K_int, smap)
    n_medium = n_medium_bonds(L_local)

    n_ring_vars = [v for v in inst["free"]]
    roots = []
    seed_specs = [("q", q) for q in ANALYTIC_BRANCHES] + \
                 [("r", i) for i in range(N_RANDOM_SEEDS)]
    for kind, sid in seed_specs:
        if kind == "q":
            theta0, clamp_idx = cc9.seed_winding_root(inst, smap, sid) if ring_gen is None else \
                _seed_multiring_q(inst, smap, L_local, sid)
        else:
            rng = np.random.default_rng(RANDOM_SEED_BASE + sid)
            n_tot = L_local * L_local
            theta0 = rng.uniform(-np.pi, np.pi, size=n_tot)
            clamp_idx = np.array(sorted({int(i) for name in inst["clamp"]
                                          for i in smap[name].astype(int)}), dtype=int)
            for name, v in inst["clamp"].items():
                theta0[smap[name]] = bb.codeword(v)

        theta_star, wmag_star, conv = joint_relax(theta0, bonds0, n_medium, clamp_idx, rule, eta,
                                                    max_outer)
        vtuple, min_margin = decode_and_hash(theta_star, inst, smap)
        rng_pert = np.random.default_rng(RANDOM_SEED_BASE + 9000 + hash((kind, sid)) % 1000)
        n_return, all_returned = perturb_and_return(theta_star, wmag_star, bonds0, n_medium,
                                                      clamp_idx, rule, eta, inst, smap, rng_pert,
                                                      max_outer)
        decoder_ok = min_margin > DECODE_MARGIN_TOL
        roots.append({
            "seed_kind": kind, "seed_id": sid, **conv,
            "value_tuple": list(vtuple), "min_decode_margin": min_margin,
            "decoder_clean": bool(decoder_ok),
            "n_kick_returns": n_return, "perturb_stable": bool(all_returned and decoder_ok),
            "theta_hash": hashlib.sha256(theta_star.round(6).tobytes()).hexdigest()[:16],
            "_theta": theta_star,
        })

    # cluster by phase distance (same threshold as continue_c9) among perturb-stable, decoder-clean roots
    stable_roots = [r for r in roots if r["perturb_stable"]]
    clusters = []
    for r in stable_roots:
        placed = False
        for cl in clusters:
            if cc9.wrapped_dist(r["_theta"], cl["rep_theta"]) < DISTINCT_PHASE_TOL:
                cl["members"].append((r["seed_kind"], r["seed_id"])); placed = True; break
        if not placed:
            clusters.append({"rep_theta": r["_theta"], "members": [(r["seed_kind"], r["seed_id"])],
                              "value_tuple": r["value_tuple"]})
    distinct_tuples_stable = {tuple(r["value_tuple"]) for r in stable_roots}
    n_certified_distinct_basins = min(len(distinct_tuples_stable), len(clusters))
    for r in roots:
        del r["_theta"]
    return {
        "tag": tag, "rule": rule, "eta": eta, "K_int": K_int,
        "n_free_vars": len(n_ring_vars),
        "roots": roots,
        "n_joint_converged": sum(r["joint_converged"] for r in roots),
        "n_decoder_clean": sum(r["decoder_clean"] for r in roots),
        "n_perturb_stable": sum(r["perturb_stable"] for r in roots),
        "n_distinct_value_tuples_stable": len(distinct_tuples_stable),
        "n_phase_clusters_stable": len(clusters),
        "n_certified_distinct_basins": n_certified_distinct_basins,
    }


def _seed_multiring_q(inst, smap, L_local, q_pack):
    """Seed for the multi-ring cheap check: q_pack is a tuple of per-ring q values (matched to the
    order rings were merged). Falls back to a single-ring style seed per ring prefix found in inst."""
    n_tot = L_local * L_local
    rng = np.random.default_rng(RANDOM_SEED_BASE + 500)
    theta = rng.uniform(-np.pi, np.pi, size=n_tot)
    clamp_idx = []
    prefixes = sorted({name[0] for name in inst["clamp"]})
    qs = q_pack if isinstance(q_pack, tuple) else (q_pack,) * len(prefixes)
    for prefix, q in zip(prefixes, qs):
        e_name = f"{prefix}E"
        theta[smap[e_name]] = bb.codeword(0)
        clamp_idx.extend(list(smap[e_name].astype(int)))
        ring_vars = sorted([v for v in inst["free"] if v.startswith(prefix) and v != e_name],
                            key=lambda s: int(s[len(prefix):]))
        n_ring = len(ring_vars)
        rho = cc9.winding_residual(q) if n_ring == N_RING else (2.0 * np.pi * q) / n_ring
        for k, vname in enumerate(ring_vars, start=1):
            theta[smap[vname]] = bb.PSI_BASE + (-k * rho)
    return theta, np.array(sorted(set(clamp_idx)), dtype=int)


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------
def run(smoke, out_path, progress_path):
    max_outer = 60 if smoke else MAX_OUTER
    rules = K_RULES
    etas = [0.05] if smoke else ETAS
    k_grid = [0.3] if smoke else K_INT_GRID
    t0 = time.time()
    done = {}
    if os.path.exists(progress_path):
        done = json.load(open(progress_path))
    results = done.get("results", {})

    for rule in rules:
        for eta in etas:
            for K_int in k_grid:
                key = f"{rule}_eta{eta}_K{K_int}"
                if key not in results:
                    print(f"[{time.time()-t0:6.0f}s] single-ring cell {key} "
                          f"(mem {_mem_guard():.2f} GB)...", flush=True)
                    results[key] = run_cell(rule, eta, K_int, max_outer, key)
                    json.dump({"results": results}, open(progress_path, "w"), indent=2)

    # optional 2-ring cheap check at the best single-ring cell (highest n_certified_distinct_basins)
    single_cells = {k: v for k, v in results.items() if v.get("n_free_vars") == N_RING}
    if single_cells and "two_ring_check" not in results:
        best_key = max(single_cells, key=lambda k: single_cells[k]["n_certified_distinct_basins"])
        best = single_cells[best_key]
        print(f"[{time.time()-t0:6.0f}s] best single-ring cell = {best_key} "
              f"({best['n_certified_distinct_basins']} basins); running 2-ring cheap check "
              f"with same (rule,eta,K_int)...", flush=True)
        ring_defs = [("A", N_RING, W_TWIST), ("B", N_RING, W_TWIST)]
        L_two = max(L, len(ring_defs) * (N_RING + 1) + 2)

        def gen_two():
            insts = [ss.gen_ring(n, w, prefix=p) for (p, n, w) in ring_defs]
            return ss.merge_instances(insts)

        results["two_ring_check"] = run_cell(best["rule"], best["eta"], best["K_int"],
                                              max_outer, "two_ring_check",
                                              ring_gen=gen_two, L_local=L_two)
        results["two_ring_check"]["based_on_single_cell"] = best_key
        json.dump({"results": results}, open(progress_path, "w"), indent=2)

    payload = {
        "kind": "DISCLOSED_DEVELOPMENT_PROBE",
        "NOT_A_VERDICT": True,
        "prereg": "docs/DYNK_MULTISTABILITY_PREREG_2026-07-17.md",
        "packet": "LM-N2-DYNK-MULTISTABILITY",
        "instrument_change": "perturb-and-return replaces the free-Hessian eigvalsh strict-min "
                              "certificate; see prereg for why the latter does not apply once K "
                              "is dynamical.",
        "config": {
            "L": L, "N_RING": N_RING, "W_TWIST": W_TWIST, "analytic_branches": ANALYTIC_BRANCHES,
            "GRAD_TOL": GRAD_TOL, "K_TOL": K_TOL, "OUTER_CHECK": OUTER_CHECK,
            "MAX_OUTER": max_outer, "DECODE_MARGIN_TOL": DECODE_MARGIN_TOL,
            "DISTINCT_PHASE_TOL": DISTINCT_PHASE_TOL, "N_KICKS": N_KICKS,
            "THETA_KICK_STD": THETA_KICK_STD, "K_KICK_FRAC": K_KICK_FRAC,
            "K_RULES": K_RULES, "ETAS": etas, "K_INT_GRID": k_grid, "K_MAX": K_MAX,
            "M_VALUES": bb.M_VALUES, "K_CONS": bb.K_CONS, "smoke": smoke,
        },
        "results": results,
        "wall_seconds": time.time() - t0,
    }
    json.dump(payload, open(out_path, "w"), indent=2)
    print(f"\nwrote {out_path}", flush=True)
    for k, v in results.items():
        print(f"  {k}: certified_distinct_basins={v['n_certified_distinct_basins']} "
              f"joint_converged={v['n_joint_converged']} decoder_clean={v['n_decoder_clean']} "
              f"perturb_stable={v['n_perturb_stable']}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    here = os.path.dirname(__file__)
    if args.smoke:
        run(True, os.path.join(here, "dynk_multistability_results_smoke.json"),
            os.path.join(here, "dynk_multistability_progress_smoke.json"))
    elif args.run:
        run(False, os.path.join(here, "dynk_multistability_results.json"),
            os.path.join(here, "dynk_multistability_progress.json"))
    else:
        print("pass --smoke or --run")
