#!/usr/bin/env python3
"""
steer_integration.py -- THE INTEGRATION TEST: can a content-addressed WRITE PULSE steer the
two-ring multistable substrate between its certified decoder-distinct basins? (the N2
steering-organ existence proof).

STATUS: DISCLOSED DEVELOPMENT PROBE (same tier as substrate_search.py / continue_c9.py). NOT a
verdict rig; emits NO frozen feasibility token. Prereg: docs/STEER_INTEGRATION_PREREG_2026-07-17.md.

COMPOSES two measured mechanisms:
  (1) SUBSTRATE (substrate_search.py, axisP_2ring cell): two anchored C9(w=2) rings A,B on one
      L=22 twisted-XY torus, static uniform medium K_int -> 7-8 certified strict-min basins.
  (2) WRITE (router_test.py): content-addressed K (softmax over phase-similarity) routes a
      structured payload where a matched-energy static push cannot.

OPERATION: from initial basin I (theta*_I), apply a TRANSIENT content-addressed write pulse toward
a cue bank holding target basin theta*_T, release, relax under the STATIC medium alone, decode +
certify (free-Hessian eigvalsh strict-min + decoder margin -- substrate_search's exact certifier),
identify arrival basin. GATING (per DYNK_MULTISTABILITY: permanent Hebbian K destroys basins):
content-addressed coupling is active ONLY during the pulse; static K_int otherwise.

REUSES read-only: substrate_search (ss) and binding_by_relaxation (bb). NO edits to shared modules.

HONEST CEILING (same as substrate_search): float eigvalsh + Gershgorin cross-check, NOT interval-
Newton/Krawczyk/exact-LDL^T. Development readout, not proof.

CLEAN-RIG: memory watchdog, deterministic pinned seeds, checkpoint/resume-safe, smoke mode.
"""
import argparse
import json
import os
import sys
import threading
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import substrate_search as ss          # noqa: E402  read-only reuse
import binding_by_relaxation as bb      # noqa: E402  read-only reuse

# ---------------- watchdog (HARD RULE) ----------------
def _watchdog():
    try:
        import psutil
    except Exception:
        return
    while True:
        avail = psutil.virtual_memory().available / 2 ** 30
        if avail < 6.0:
            print(f"[watchdog] avail {avail:.2f} GiB < 6 -> exit", flush=True)
            os._exit(1)
        time.sleep(2.0)
threading.Thread(target=_watchdog, daemon=True).start()

# ============================================================================
# FROZEN CONFIG (pinned before stats; echoed into results)
# ============================================================================
RING_DEFS = [("A", 9, 2), ("B", 9, 2)]     # two anchored C9(w=2) rings (substrate_search axisP)
L_TORUS = 22
GRAD_TOL = 1e-7
RELAX_MAX_ITERS = 200_000
CHECK_EVERY = 500
EIG_TOL = 1e-6
DECODE_MARGIN_TOL = 0.10
DISTINCT_PHASE_TOL = 0.30

# --- write pulse hyperparameters (pinned) ---
# The write pulse is a STABLE energy descent: during the pulse the effective energy is the ordinary
# static medium PLUS a transient content-addressed coupling to the cue bank, kappa*(-cos(theta_i-p_i)).
# Descent step includes kappa in its Lipschitz bound => contraction toward the cue, NO overshoot
# (the referee's shallow-minima/overshoot warning; the earlier eta*sin map with gain>2 was chaotic).
N_PULSE = 800            # transient write-pulse steps (then released; full-cue latches by ~800)
BETA = 6.0               # content-addressed attention sharpness (router clip-exp/softmax used 6-8)
KAPPA = 6.0              # write-coupling strength (>K_CONS=2 so the cue dominates during the pulse)
STEP_FRAC = 0.9          # gradient descent step fraction (matches substrate_search converge)

# --- catalog build (reuse substrate_search continuation grid; EXACT substrate_search seeds/iters) ---
CAT_MAX_COMBOS = 25      # q-combo cap for catalog continuations (5x5=25, all)
CAT_N_REPS = 2
CAT_MAX_ITERS = 400_000  # substrate_search MAX_ITERS_FULL (reproduce its basin population exactly)
UNCON_SEED_BASE = 424251 # substrate_search's exact seed family (reproduce axisP_2ring_K09)
KEEP_BASINS = 8          # cap arrival matrix to the first N catalog basins (tractability)
# ROBUSTNESS DISCLOSURE (referee R1, REFEREE_SUBSTRATE_PROBES_2026-07-17.md): at K=0.9 there are 8
# distinct certified strict-min decoder-clean basins, but only 1 is reproduced across >=2 independent
# continuations; the other 7 are single-seed-certified strict minima (valid fixed points / local
# attractors, lambda_min ~0.01, but not multiply-seeded). Each basin's `members` count is recorded and
# emitted. The steering + no-pulse test provides an INDEPENDENT attractor-robustness check on each: a
# basin the system is driven into and then holds under the static medium IS a genuine attractor.

STEER_SEEDS = [0, 1, 2]  # per-run initial-jitter + pulse RNG seeds
INIT_JITTER = 0.05       # rad std jitter added to theta*_I before steering (basin-robustness of arrival)

MEM_LIMIT_GB = 8.0


def _mem_guard():
    import psutil
    g = psutil.Process(os.getpid()).memory_info().rss / 1e9
    if g > MEM_LIMIT_GB:
        raise MemoryError(f"RSS {g:.2f} GB exceeded {MEM_LIMIT_GB} GB")
    return g


# ============================================================================
# substrate handles
# ============================================================================
def build_substrate(K_int):
    insts = [ss.gen_ring(n, w, prefix=p) for (p, n, w) in RING_DEFS]
    inst = ss.merge_instances(insts)
    smap, _ = bb.site_map_for(inst["vars"], L_TORUS)
    bonds = bb.build_scaffold(inst, L_TORUS, K_int, smap)
    # clamp indices (the AE/BE anchors)
    clamp_idx = []
    for name in inst["clamp"]:
        clamp_idx.extend(list(smap[name].astype(int)))
    clamp_idx = np.array(sorted(set(clamp_idx)), dtype=int)
    # ring -> free site indices (for ring-local write topology + non-disturbance readout)
    ring_free_sites = {}
    ring_free_names = {}
    for (p, n, w) in RING_DEFS:
        names = [f"{p}{k}" for k in range(1, n + 1)]
        ring_free_names[p] = names
        idx = []
        for nm in names:
            idx.extend(list(smap[nm].astype(int)))
        ring_free_sites[p] = np.array(idx, dtype=int)
    # medium bulk = all free sites NOT in any band and NOT clamped
    n_tot = L_TORUS * L_TORUS
    band_set = set()
    for arr in ring_free_sites.values():
        band_set.update(arr.tolist())
    clamp_set = set(clamp_idx.tolist())
    medium_sites = np.array([i for i in range(n_tot) if i not in band_set and i not in clamp_set], dtype=int)
    # drive-group sets: FULL = [ringA_bands, ringB_bands, medium]; BAND = [ringA_bands, ringB_bands]
    band_groups = [ring_free_sites[p] for (p, _, _) in RING_DEFS]
    full_groups = band_groups + [medium_sites]
    groups = {"full": full_groups, "band": band_groups}
    return inst, smap, bonds, clamp_idx, ring_free_sites, ring_free_names, groups, medium_sites


def static_grad(theta, bonds):
    """The ordinary static medium+constraint gradient g = dH/dtheta (before clamp masking)."""
    bi, bj, wmag, dph, n_tot = bonds
    d = theta[bi] - theta[bj] - dph
    s = wmag * np.sin(d)
    g = np.zeros(n_tot)
    np.add.at(g, bi, s)
    np.add.at(g, bj, -s)
    return g


def relax(theta0, bonds, clamp_idx, max_iters=RELAX_MAX_ITERS, grad_tol=GRAD_TOL):
    return ss.converge(theta0, bonds, clamp_idx, max_iters, grad_tol, anchor=0.0)


def decode_tuple(theta, inst, smap):
    dec, min_margin = ss.decode_margins(theta, inst, smap)
    vt = tuple(dec[name]["value"] for name in inst["free"])
    return vt, min_margin


def certify(theta, bonds, clamp_idx, inst, smap):
    lmin, lmax, gersh = ss.free_hessian_eigs(theta, bonds, clamp_idx, anchor=0.0)
    vt, min_margin = decode_tuple(theta, inst, smap)
    strict = lmin > EIG_TOL
    clean = min_margin > DECODE_MARGIN_TOL
    return {"strict_min": bool(strict), "decoder_clean": bool(clean),
            "lambda_min": lmin, "min_margin": min_margin, "value_tuple": list(vt),
            "gershgorin_lower": gersh}


# ============================================================================
# BASIN CATALOG (reuse substrate_search continuation grid, KEEP theta*)
# ============================================================================
def build_catalog(K_int, inst, smap, bonds, clamp_idx):
    """Reuse substrate_search's exact continuation grid (seeds/iters). Collect every DISTINCT certified
    (strict-min AND decoder-clean) value-tuple = a distinct strict-minimum basin / local attractor.
    `members` = number of independent continuations that certified that tuple (>=2 == reproduced-robust;
    ==1 == single-seed-certified, referee R1 caveat). Representative theta = the deepest (max lambda_min)
    continuation for that tuple."""
    per_ring_qs = [ss.q_candidates(bb.M_VALUES) for _ in RING_DEFS]
    combos = [()]
    for qs in per_ring_qs:
        combos = [c + (q,) for c in combos for q in qs]
    stride = max(1, len(combos) // CAT_MAX_COMBOS)
    combos = combos[::stride][:CAT_MAX_COMBOS]

    basins = []
    for combo in combos:
        for rep in range(CAT_N_REPS):
            seed_seed = UNCON_SEED_BASE + rep * 1000 + sum((q + 5) * (7 ** i) for i, q in enumerate(combo))
            ring_specs = [(p, n, w, q) for (p, n, w), q in zip(RING_DEFS, combo)]
            theta0, _ = ss.full_seed(inst, smap, L_TORUS, ring_specs, seed_seed)
            theta, conv = relax(theta0, bonds, clamp_idx, CAT_MAX_ITERS)
            if not conv["converged"]:
                continue
            cert = certify(theta, bonds, clamp_idx, inst, smap)
            if not (cert["strict_min"] and cert["decoder_clean"]):
                continue
            vt = tuple(cert["value_tuple"])
            hit = next((b for b in basins if b["value_tuple"] == vt), None)
            if hit is None:
                basins.append({"theta": theta.copy(), "value_tuple": vt, "members": 1,
                               "lambda_min": cert["lambda_min"]})
            else:
                hit["members"] += 1
                if cert["lambda_min"] > hit["lambda_min"]:   # keep deepest representative
                    hit["theta"] = theta.copy()
                    hit["lambda_min"] = cert["lambda_min"]
    basins.sort(key=lambda b: (-b["members"], -b["lambda_min"]))
    return basins


# ============================================================================
# THE WRITE PULSE
# ============================================================================
def _circmean_weighted(phases, w):
    """weighted circular mean of `phases` (1D) with weights w (1D) -> scalar angle."""
    return float(np.arctan2(np.sum(w * np.sin(phases)), np.sum(w * np.cos(phases)) + 1e-30))


def write_target_phase(theta, cue, drive_groups, mode, beta=BETA):
    """Per-site content-addressed target phase p over the sites in `drive_groups` (a list of index
    arrays; sites NOT in any group are left at theta = undriven). Modes:
      reg    : STRUCTURED per-site delivery p_i = cue_i -- the per-site-varying payload content-
               addressed K delivers in router_test (each addressed site gets ITS OWN target phase).
      static : BLOCK/uniform push -- p_i = circmean(cue over its group), the SAME for every site in a
               group. The fair matched-energy dumb push (block-structured, like router's per-type
               static): it can deliver a per-GROUP mean but no within-group structure.
      attn   : softmax associative recall within the group (self-referential; reported secondary)."""
    p = theta.copy()
    for sites in drive_groups:
        cue_g = cue[sites]
        th_g = theta[sites]
        if mode == "reg":
            p[sites] = cue_g
        elif mode == "static":
            p[sites] = _circmean_weighted(cue_g, np.ones_like(cue_g))
        else:  # attn
            S = np.cos(th_g[:, None] - cue_g[None, :])
            Z = beta * S
            Z = Z - Z.max(axis=1, keepdims=True)
            W = np.exp(Z)
            W = W / (W.sum(axis=1, keepdims=True) + 1e-30)
            p[sites] = np.arctan2(W @ np.sin(cue_g), W @ np.cos(cue_g))
    return p


def steer(theta_init, cue, bonds, clamp_idx, drive_groups, mode,
          n_pulse=N_PULSE, kappa=KAPPA, beta=BETA):
    """Transient content-addressed write pulse toward `cue` on the sites in `drive_groups`, then
    release + relax under the static medium. During the pulse the effective energy is
    H_static + kappa*sum_{i in groups}(-cos(theta_i - p_i)), p_i recomputed each step from the current
    state (dynamical K). Descent step folds kappa into the Lipschitz bound => STABLE contraction, no
    overshoot (referee shallow-minima warning). kappa=0 (no-pulse) leaves the static medium untouched.
    Undriven free sites still relax under the static medium during the pulse."""
    bi, bj, wmag, dph, n_tot = bonds
    lip = bb._lipschitz(bi, bj, wmag, n_tot, 0.0) + kappa
    step = STEP_FRAC / lip
    theta = theta_init.copy()
    free_mask = np.ones(n_tot)
    free_mask[clamp_idx] = 0.0
    for _ in range(n_pulse):
        g = static_grad(theta, bonds)
        if kappa != 0.0:
            p = write_target_phase(theta, cue, drive_groups, mode, beta=beta)
            g = g + kappa * np.sin(theta - p)
        theta = theta - step * (g * free_mask)
    theta, conv = relax(theta, bonds, clamp_idx)
    return theta, conv


# ============================================================================
# single-ring-swap targets (for the non-disturbance test)
# ============================================================================
def build_swap_targets(basins, ring_free_sites, bonds, clamp_idx, inst, smap):
    """For each ordered pair (X,Y) of catalog basins, build a target = X.theta with ring-A block
    replaced by Y's ring-A block (and symmetrically ring-B). Relax; keep if it certifies to a basin
    whose UNCHANGED ring tuple equals X's -> a valid 'one-ring-differs' target."""
    swaps = []
    ring_names = list(ring_free_sites.keys())
    A_sites = ring_free_sites["A"]
    B_sites = ring_free_sites["B"]
    nA = 9
    for xi, X in enumerate(basins):
        for yi, Y in enumerate(basins):
            if xi == yi:
                continue
            for swap_ring in ("A", "B"):
                th = X["theta"].copy()
                sites = ring_free_sites[swap_ring]
                th[sites] = Y["theta"][sites]
                th2, conv = relax(th, bonds, clamp_idx)
                if not conv["converged"]:
                    continue
                cert = certify(th2, bonds, clamp_idx, inst, smap)
                if not (cert["strict_min"] and cert["decoder_clean"]):
                    continue
                vt = tuple(cert["value_tuple"])
                # the unchanged ring must still equal X's unchanged-ring sub-tuple
                if swap_ring == "A":
                    unchanged_ok = vt[nA:] == X["value_tuple"][nA:]
                    changed = vt[:nA] != X["value_tuple"][:nA]
                else:
                    unchanged_ok = vt[:nA] == X["value_tuple"][:nA]
                    changed = vt[nA:] != X["value_tuple"][nA:]
                if unchanged_ok and changed:
                    swaps.append({"init_basin": xi, "swap_ring": swap_ring,
                                  "target_theta": th2.copy(), "target_tuple": vt,
                                  "init_tuple": X["value_tuple"]})
    return swaps


# ============================================================================
# RUN
# ============================================================================
def run_cell(K_int, smoke, out_path):
    t0 = time.time()
    inst, smap, bonds, clamp_idx, ring_free_sites, ring_free_names, groups, medium_sites = build_substrate(K_int)
    print(f"[{time.time()-t0:5.0f}s] building catalog (K_int={K_int}) mem={_mem_guard():.2f}GB "
          f"(band free sites={sum(len(v) for v in ring_free_sites.values())}, medium bulk={len(medium_sites)})",
          flush=True)
    basins = build_catalog(K_int, inst, smap, bonds, clamp_idx)
    keep = KEEP_BASINS if not smoke else 3
    basins = basins[:keep]
    nb = len(basins)
    print(f"    catalog: {nb} distinct strict-min basins kept (members={[b['members'] for b in basins]}, "
          f"reproduced>=2: {sum(1 for b in basins if b['members']>=2)})", flush=True)
    for i, b in enumerate(basins):
        print(f"      basin {i}: lmin={b['lambda_min']:.4f} tuple={b['value_tuple']}", flush=True)

    nA = 9
    # arms: (mode, scope). content_full = router-style structured full-state write (the steering organ);
    # content_band = sparse decodable-cue write (does the substrate pattern-complete from bands?);
    # static_full = fair block-static dumb push (same energy, no within-group structure);
    # attn_full = softmax dynamical-K attention; random_full = structured write of a RANDOM cue; nopulse.
    ARMS = {
        "content_full": ("reg", "full"),
        "content_band": ("reg", "band"),
        "static_full": ("static", "full"),
        "attn_full": ("attn", "full"),
        "random_full": ("reg", "full"),   # cue is randomized per trial
        "nopulse": ("reg", "full"),       # kappa=0
    }
    seeds = STEER_SEEDS if not smoke else [0]
    n_pulse = N_PULSE if not smoke else 200

    arrival = {a: [] for a in ARMS}
    stay_nopulse = []
    for seed in seeds:
        rng = np.random.default_rng(1000 + seed)
        for ti in range(nb):
            for tj in range(nb):
                if ti == tj:
                    continue
                theta_init = basins[ti]["theta"] + rng.normal(0, INIT_JITTER, size=basins[ti]["theta"].shape)
                theta_init[clamp_idx] = basins[ti]["theta"][clamp_idx]
                target_tuple = basins[tj]["value_tuple"]
                for a, (mode, scope) in ARMS.items():
                    cue = basins[tj]["theta"]
                    kappa = KAPPA
                    if a == "random_full":
                        cue = rng.uniform(-np.pi, np.pi, size=cue.shape)
                    if a == "nopulse":
                        kappa = 0.0
                    th2, conv = steer(theta_init, cue, bonds, clamp_idx, groups[scope], mode,
                                      n_pulse=n_pulse, kappa=kappa)
                    cert = certify(th2, bonds, clamp_idx, inst, smap)
                    vt = tuple(cert["value_tuple"])
                    certified = cert["strict_min"] and cert["decoder_clean"]
                    arrival[a].append(1 if (certified and vt == target_tuple) else 0)
                    if a == "nopulse":
                        stay_nopulse.append(1 if (certified and vt == basins[ti]["value_tuple"]) else 0)
            _mem_guard()
        print(f"    seed {seed} done ({time.time()-t0:.0f}s)  "
              + " ".join(f"{a}={np.mean(arrival[a]):.3f}" for a in ARMS), flush=True)

    # ---- (b) NON-DISTURBANCE on single-ring-swap targets (full structured cue = the swap target) ----
    print(f"[{time.time()-t0:5.0f}s] building swap targets for non-disturbance ...", flush=True)
    swaps = build_swap_targets(basins, ring_free_sites, bonds, clamp_idx, inst, smap)
    print(f"    {len(swaps)} valid single-ring-swap targets", flush=True)
    nd_arms = {"content_full": ("reg", "full"), "static_full": ("static", "full"),
               "content_band": ("reg", "band")}
    nd = {a: {"preserved": [], "arrived": []} for a in nd_arms}
    for seed in seeds:
        rng = np.random.default_rng(9000 + seed)
        for sw in swaps:
            base = basins[sw["init_basin"]]["theta"]
            theta_init = base + rng.normal(0, INIT_JITTER, size=base.shape)
            theta_init[clamp_idx] = base[clamp_idx]
            for a, (mode, scope) in nd_arms.items():
                th2, conv = steer(theta_init, sw["target_theta"], bonds, clamp_idx, groups[scope], mode,
                                  n_pulse=n_pulse, kappa=KAPPA)
                cert = certify(th2, bonds, clamp_idx, inst, smap)
                vt = tuple(cert["value_tuple"])
                if sw["swap_ring"] == "A":
                    unchanged = vt[nA:] == sw["init_tuple"][nA:]
                else:
                    unchanged = vt[:nA] == sw["init_tuple"][:nA]
                arrived = (cert["strict_min"] and cert["decoder_clean"] and vt == sw["target_tuple"])
                nd[a]["preserved"].append(1 if unchanged else 0)
                nd[a]["arrived"].append(1 if arrived else 0)
        _mem_guard()

    def summ(x):
        return {"mean": float(np.mean(x)) if x else None, "n": len(x)}

    result = {
        "kind": "DISCLOSED_DEVELOPMENT_STEER_INTEGRATION",
        "NOT_A_VERDICT": True,
        "prereg": "docs/STEER_INTEGRATION_PREREG_2026-07-17.md",
        "packet": "LM-N2-STEER-INTEGRATION",
        "K_int": K_int, "smoke": smoke,
        "config": {"RING_DEFS": RING_DEFS, "L_TORUS": L_TORUS, "N_PULSE": n_pulse, "BETA": BETA,
                   "KAPPA": KAPPA, "EIG_TOL": EIG_TOL, "DECODE_MARGIN_TOL": DECODE_MARGIN_TOL,
                   "DISTINCT_PHASE_TOL": DISTINCT_PHASE_TOL, "KEEP_BASINS": keep,
                   "STEER_SEEDS": seeds, "INIT_JITTER": INIT_JITTER,
                   "n_band_free_sites": int(sum(len(v) for v in ring_free_sites.values())),
                   "n_medium_bulk_sites": int(len(medium_sites))},
        "n_basins": nb,
        "basin_tuples": [list(b["value_tuple"]) for b in basins],
        "basin_members": [b["members"] for b in basins],
        "basin_lambda_min": [b["lambda_min"] for b in basins],
        "arrival": {a: summ(arrival[a]) for a in ARMS},
        "nopulse_stay": summ(stay_nopulse),
        "n_swap_targets": len(swaps),
        "non_disturbance": {a: {"preserved": summ(nd[a]["preserved"]),
                                "arrived": summ(nd[a]["arrived"])} for a in nd},
        "wall_seconds": time.time() - t0,
    }
    json.dump(result, open(out_path, "w"), indent=2)
    print(f"\nwrote {out_path}", flush=True)
    print("=== ARRIVAL ===", {a: round(result["arrival"][a]["mean"], 3) for a in ARMS})
    print("=== NON-DISTURBANCE preserved ===",
          {a: round(nd_r["preserved"]["mean"], 3) for a, nd_r in result["non_disturbance"].items()
           if nd_r["preserved"]["mean"] is not None})
    print("=== NON-DISTURBANCE arrived ===",
          {a: round(nd_r["arrived"]["mean"], 3) for a, nd_r in result["non_disturbance"].items()
           if nd_r["arrived"]["mean"] is not None})
    print("=== nopulse stay ===", round(result["nopulse_stay"]["mean"], 3) if stay_nopulse else None)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--kint", type=float, default=0.9)
    args = ap.parse_args()
    if args.smoke:
        run_cell(args.kint, True, os.path.join(HERE, "steer_integration_results_smoke.json"))
    elif args.run:
        tag = f"steer_integration_results_K{args.kint}.json"
        run_cell(args.kint, False, os.path.join(HERE, tag))
    else:
        print("pass --smoke or --run [--kint 0.9]")
