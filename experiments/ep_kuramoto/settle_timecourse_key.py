#!/usr/bin/env python3
"""
THE SETTLE-TIMECOURSE KEY-SEPARABILITY ROUTING PRE-TEST — a CONTROLLED SWAP on WHEN the key is read.

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until
docs/SETTLE_TIMECOURSE_KEY_PREREG_2026-07-06.md is git-committed clean).  Implements that prereg
(frozen §1-§6).

------------------------------------------------------------------------------------------------
WHERE THIS SITS.  Two frozen verdicts bracket this rig:
  • FLASH-ROUTES-BUT-TRIVIAL (5293052): the WIRE WORKS (ID-keyed ceiling 1.000); the raw substrate
    fingerprint can't key it (acc≈0.088, d'≈1.0).
  • DG-FAILS-INFO-ABSENT   (062cd39): even the SUPERVISED LDA upper bound can't lift d' off ~1.0 or
    acc off chance — WHEN READING THE FULLY-SETTLED L1 FINGERPRINT.  Relocated UPSTREAM (HANDOFF §2 #6);
    WORLD_I independently MEASURED the invariant meaning PRESENT in L0/input (sep +0.092), DISCARDED by
    the L0->L1 settle.

THE HYPOTHESIS (this rig).  The discriminative key-information is present in the substrate BEFORE the
collective settle and is WASHED OUT BY it (strong critical coupling pulls oscillators into collective
modes, erasing per-key input structure).  Reading the key UPSTREAM (shallow settle depth) should
recover separability the DG-tested DOWNSTREAM (full-settle) read lost.

THE CONTROLLED SWAP.  Reuse the PROVEN wire (flash_routing.ca3_retrieve + task/A0/dissociation) and the
dg_key_encoder harness VERBATIM.  Change ONLY the SETTLE DEPTH at which the reservoir key is read.
ev.settle_n applies n grad steps; settle_n(k) IS the trajectory point after k steps, settle_n(N) the
final state the wire uses.  We wrap ev.settle_n to (i) record the step-trajectory and (ii) inject
per-context input noise, returning the IDENTICAL final state (wire dynamics byte-identical).  The
rebound fr.fingerprint reads trajectory[d], asserting trajectory[-1]==theta (the depth read is on the
SAME relaxation the wire just ran).  VERIFIED: FP full-depth / no-injection reproduces the unwrapped
wire acc bit-for-bit (0.183==0.183, smoke L=6).

TWO KEY FAMILIES (break the readout-vs-substrate confound the DG "info absent" left open):
  • FP  = feat_plm_fingerprint over int_idx∪out_idx  (the DG-tested LOSSY histogram)
  • RAW = feat_raw_theta = [cosθ,sinθ] over the SAME sites, UNCOMPRESSED (readout-lossiness discriminator;
          ca3_retrieve = nearest-cosine on the raw vector).
  + RAW-DRIVE anchor = feat_raw_theta over KEY_SLC of trajectory[0] (the clamped drive + injected input
    noise — content PROVABLY present; the fingerprint-ADEQUACY control).  Smoke: routes acc=1.000, d'=10.6.

*** THE ANTI-TRIVIALITY GUARD (PARAMOUNT — enforced at EVERY depth) ***
  The key at depth d MUST be a function of trajectory[d] (the STATE), NEVER the ground-truth id; and
  t=0 must NOT be a trivial pass-through of a clean input code.  Enforced: structural (encoder+
  ca3_retrieve see only θ); Nz(fam,d)>0 at EVERY depth INCLUDING d=0 (injected σ_in makes same-key/diff-
  context reads differ); collisions exist; key!=one-hot(id).

Run:  python3 settle_timecourse_key.py          # SMOKE (default): guard + 2-family curve + arms (NOT a verdict)
      python3 settle_timecourse_key.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
"""

import argparse
import contextlib
import inspect
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import dg_key_encoder as dg           # THE HARNESS (reference_lines idiom, prereg-gate)  VERBATIM
import flash_routing as fr            # THE PROVEN WIRE (ca3_retrieve + task/A0/dissociation) VERBATIM

rc = fr.rc                            # routing_check   VERBATIM
wr = fr.wr                            # winding_readout_proto   VERBATIM
ev = fr.ev                            # ep_vehicle (T=0 settle machinery)   VERBATIM

PREREG = "docs/SETTLE_TIMECOURSE_KEY_PREREG_2026-07-06.md"

# ============================================================================
# SCALES  (inherited from fr VERBATIM — the controlled swap holds every scale fixed)
# ============================================================================
L_INT_SMOKE = fr.L_INT_SMOKE            # 6
N_SETTLE_SMOKE = fr.N_SETTLE_SMOKE      # 30
FP_BINS_SMOKE = fr.FP_BINS_SMOKE        # 32
N_TRAIN_SMOKE = fr.N_TRAIN_SMOKE        # 200
N_HO_SMOKE = fr.N_HO_SMOKE              # 120

L_INT_VERDICT = fr.L_INT_VERDICT        # 15
N_SETTLE_VERDICT = fr.N_SETTLE_VERDICT  # 60
FP_BINS_VERDICT = fr.FP_BINS_VERDICT    # 64
N_TRAIN_VERDICT = fr.N_TRAIN_VERDICT    # 4000
N_HO_VERDICT = fr.N_HO_VERDICT          # 2000
N_FIEDLER_VERDICT = fr.N_FIEDLER_VERDICT
SEEDS_VERDICT = fr.SEEDS_VERDICT        # [101,102,103]

CHANCE = fr.CHANCE                      # 0.125
R_BINDINGS = fr.R_BINDINGS              # 8
TASK_TRAIN_SEED = fr.TASK_TRAIN_SEED
TASK_HO_SEED = fr.TASK_HO_SEED

# ============================================================================
# THE DEPTH GRID + FAMILIES + PINNED PARAMS (prereg §2, §6)
# ============================================================================
DEPTHS_SMOKE = (0, 2, 4, 8, 15, 30)                # spans 0 -> N_SETTLE_SMOKE
DEPTHS_VERDICT = (0, 2, 4, 8, 16, 30, 45, 60)      # spans 0 -> N_SETTLE_VERDICT

KEY_FAMILIES = ("FP", "RAW")                        # compressed fingerprint vs uncompressed raw state
FAM_PRIMARY = "RAW"                                 # the readout-free discriminator is the headline read
KEY_IDX = np.arange(0, rc.N_KEY_OSC)               # the clamped input KEY drive band (the L0 anchor)

INPUT_NOISE_SIGMA = 0.30                            # rad, per-context input drive noise (DESIGN-CHOICE, §6)


def _set_sigma(sg):
    """Set the pinned input-noise σ (read by use_depth at call time). Used only for the smoke σ-scan."""
    global INPUT_NOISE_SIGMA
    INPUT_NOISE_SIGMA = float(sg)

# ============================================================================
# ADJUDICATION MARGINS  (PINNED — prereg §6; VERBATIM fr/dg + timecourse additions)
# ============================================================================
ABOVE_CHANCE = fr.ABOVE_CHANCE         # 0.10
ROUTE_LIFT = dg.ROUTE_LIFT             # 0.10
DPRIME_MIN = fr.DPRIME_MIN             # 1.0
DPRIME_LIFT = dg.DPRIME_LIFT           # 0.5
MEM_MATCHED_MARGIN = fr.MEM_MATCHED_MARGIN   # chance+0.10
PARTIAL_DECAY = fr.PARTIAL_DECAY       # 0.15
ID_CEILING_MIN = fr.ID_CEILING_MIN     # 0.90
DECAY_MARGIN = 0.3                     # min (d'_max_upstream - d'_full) for SEPARABILITY-DECAYS
MONO_TOL = 0.1                         # tolerance on "non-increasing past the max"
RAW_OVER_FP_DPRIME = 0.3               # RAW-beats-FP margin (d') for FINGERPRINT-INADEQUATE
RAW_OVER_FP_ACC = 0.10                 # RAW-beats-FP margin (acc)

# ============================================================================
# THE DEPTH-READ MACHINERY — wrap ev.settle_n (record trajectory + inject σ_in); rebind fr.fingerprint
# ----------------------------------------------------------------------------
# NO wire function is edited.  settle_n_depth returns the IDENTICAL final state (byte-for-byte the
# original relaxation) and stashes the full step-trajectory.  The depth-fingerprint reads trajectory[d].
# ============================================================================
_TRAJ = {"t": None}                    # last settle's step-trajectory (overwritten each call)
_STATE = {"depth": None, "inject": False, "rng": None, "sigma": INPUT_NOISE_SIGMA}

_ORIG_SETTLE_N = ev.settle_n           # the VERBATIM physics (ep_vehicle.py:174)


def settle_n_depth(W, theta0, beta, psi, n):
    """VERBATIM ev.settle_n, but (i) optionally inject per-context input noise into the clamped KEY band
    and (ii) record the full step-trajectory.  Returns the IDENTICAL final state the wire uses."""
    th0 = theta0.copy()
    if _STATE["inject"]:
        th0[rc.KEY_SLC] = th0[rc.KEY_SLC] + _STATE["rng"].normal(0.0, _STATE["sigma"], rc.N_KEY_OSC)
    theta = th0.copy()
    step = ev.step_of(W, beta)
    traj = [theta.copy()]
    for _ in range(n):
        g = ev.grad_theta(W, theta, beta, psi)
        g[ev.IN_IDX] = 0.0
        theta = theta - step * g
        traj.append(theta.copy())
    _TRAJ["t"] = traj
    return theta


ev.settle_n = settle_n_depth           # install globally (transparent: identical final state)


def _raw_over(theta, idx):
    """Uncompressed raw-state key = [cos θ, sin θ] over `idx` (no histogram/PLM/winding compression)."""
    return np.concatenate([np.cos(theta[idx]), np.sin(theta[idx])])


def fingerprint_depth(theta, family, int_idx, out_idx, L_int, fp_bins, evecs=None):
    """THE SWAP TARGET — same signature as fr.fingerprint (theta first, NO id/keys).  Reads the state at
    _STATE['depth'] of the trajectory the wire JUST settled.  Dispatches the key family (prereg §2)."""
    traj = _TRAJ["t"]
    d = _STATE["depth"]
    assert traj is not None, "fingerprint_depth called with no recorded trajectory"
    assert np.allclose(theta, traj[-1]), "trajectory/theta mismatch — depth read is off its own settle"
    dd = min(int(d), len(traj) - 1)
    st = traj[dd]
    if family == "FP":
        return wr.feat_plm_fingerprint(st, int_idx, out_idx, fp_bins)          # compressed (DG-tested)
    if family == "RAW":
        return wr.feat_raw_theta(st, int_idx, out_idx)                          # uncompressed, same sites
    if family == "DRIVE0":
        return _raw_over(traj[0], KEY_IDX)                                      # clamped drive+σ_in (L0)
    raise ValueError(f"unknown key family {family}")


@contextlib.contextmanager
def use_depth(family, depth, inject=True, seed=0):
    """Rebind ONLY the key read: fr.fingerprint -> depth reader, and set depth / injection.  Restores on
    exit.  This is the controlled swap — the ONLY thing that changes is WHEN (and which family) is read."""
    old_fp, old_fam, old_prim = fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY
    fr.fingerprint = fingerprint_depth
    fr.FP_FAMILIES = (family,)
    fr.FP_PRIMARY = family
    _STATE["depth"] = int(depth)
    _STATE["inject"] = bool(inject)
    _STATE["rng"] = np.random.default_rng(seed)
    _STATE["sigma"] = INPUT_NOISE_SIGMA
    try:
        yield
    finally:
        fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY = old_fp, old_fam, old_prim
        _STATE["depth"] = None
        _STATE["inject"] = False
        _STATE["rng"] = None


# ============================================================================
# MEASURE ONE (family, depth) CELL through the UNCHANGED wire
# ============================================================================
def measure_cell(family, depth, contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                 seed, mem_contexts=None):
    """Swap in the (family, depth) read, then call the PROVEN wire VERBATIM: routing acc + margins
    (eval_flash_arm) + d' separation (pattern_separation) + optional memory-control dissociation."""
    with use_depth(family, depth, inject=True, seed=seed):
        arm = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                family, beta_flash=None, target_key="target")
        sep = fr.pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, family,
                                    n_key_probe=24, seed=seed)
        interaction = None
        mem_acc = None
        if mem_contexts is not None:
            mem = fr.eval_flash_arm(mem_contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                                    fp_bins, family, beta_flash=None, target_key="target")
            mem_acc = mem["acc"]
            interaction = arm["acc"] - mem["acc"]
    return {"family": family, "depth": int(depth), "acc": arm["acc"], "accd": arm["accd"],
            "frac_margin_pos": arm["frac_margin_pos"], "margin_mean": arm["margin_mean"],
            "dprime": sep["dprime_S_over_Nz"], "inter_key_sep_S": sep["inter_key_sep_S"],
            "intra_key_noise_Nz": sep["intra_key_noise_Nz"], "collisions_exist": sep["collisions_exist"],
            "decay": dg._decay(arm["accd"]), "interaction": interaction, "mem_ctrl_acc": mem_acc}


def measure_anchor(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed,
                   mem_contexts=None):
    """The RAW-DRIVE info-present anchor (clamped drive + σ_in, read at trajectory[0], KEY band)."""
    return measure_cell("DRIVE0", 0, contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                        fp_bins, seed, mem_contexts=mem_contexts)


# ============================================================================
# REFERENCE LINES — the two FIXED lines (FP full-settle DG floor + ID-ceiling), ORIGINAL read, NO inject
# ============================================================================
def reference_lines(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed):
    """Reproduce the DG floor (FP full-settle, original fr.fingerprint, NO injection) + ID-ceiling.
    With the wrapper installed but injection OFF and the ORIGINAL read at full depth, this reproduces the
    committed 0.088 / 1.000 lines (the depth machinery is transparent when off)."""
    return dg.reference_lines(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed)


def wrapper_faithfulness(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins):
    """S3: the FP full-depth read reproduces the UNWRAPPED wire acc within tol (the depth machinery does
    not perturb the wire).  Compares the wrapped-transparent FP-full read to the pristine original."""
    # wrapped, transparent (injection OFF), FP at full depth via the depth reader
    with use_depth("FP", n_settle, inject=False, seed=0):
        wrapped = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                    "FP", beta_flash=None, target_key="target")["acc"]
    # pristine original wire (restore the VERBATIM settle_n + original fingerprint)
    ev.settle_n = _ORIG_SETTLE_N
    try:
        orig = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                 "F3_plm", beta_flash=None, target_key="target")["acc"]
    finally:
        ev.settle_n = settle_n_depth
    return {"wrapped_fp_full_acc": float(wrapped), "unwrapped_wire_acc": float(orig),
            "match": bool(abs(wrapped - orig) < 1e-9)}


# ============================================================================
# THE TIMECOURSE ADJUDICATOR — frozen both-way tokens (prereg §3)
# ============================================================================
def _survives_upstream(cells, full_d, fixedk_crit):
    """WASHOUT test for ONE family: an UPSTREAM depth lifts d' + routes ABOVE the family's OWN full-settle
    read, AND the family's OWN full-settle read FAILS to route (the downstream loss = the washout). This
    "own-full fails" clause is what distinguishes a genuine settle-washout (KEY-SURVIVES-UPSTREAM) from a
    family that simply routes at every depth (FINGERPRINT-INADEQUATE)."""
    own_full = cells[full_d]
    own_dp, own_acc = own_full["dprime"], own_full["acc"]
    downstream_fails = (own_acc - CHANCE) < ABOVE_CHANCE          # the full-settle read does NOT route
    if not downstream_fails:
        return []
    hits = []
    for d, c in cells.items():
        if d >= full_d:
            continue
        lift_sep = (c["dprime"] - own_dp) >= DPRIME_LIFT and c["dprime"] > DPRIME_MIN
        routes = ((c["acc"] - CHANCE) >= ABOVE_CHANCE
                  and (c["acc"] - own_acc) >= ROUTE_LIFT
                  and c["acc"] > fixedk_crit
                  and (c["interaction"] is None or c["interaction"] > MEM_MATCHED_MARGIN))
        if lift_sep and routes:
            hits.append(d)
    return hits


def _decays(cells, full_d):
    """d' rises to an early/mid max then is non-increasing toward full, with a decisive drop to full."""
    depths = sorted(cells)
    ups = [d for d in depths if d < full_d]
    if not ups:
        return False, 0.0
    dmax = max(ups, key=lambda d: cells[d]["dprime"])
    dp_max = cells[dmax]["dprime"]
    dp_full = cells[full_d]["dprime"]
    decisive = (dp_max - dp_full) >= DECAY_MARGIN
    # non-increasing past the max (within tol)
    past = [d for d in depths if d >= dmax]
    mono = all(cells[past[i + 1]]["dprime"] <= cells[past[i]]["dprime"] + MONO_TOL
               for i in range(len(past) - 1))
    return bool(decisive and mono), float(dp_max - dp_full)


def _raw_beats_fp(grid, anchor):
    """FINGERPRINT-INADEQUATE precondition: RAW separates/routes where FP does not (any shared depth),
    and the info-present anchor routes."""
    fp = grid["FP"]; raw = grid["RAW"]
    beat_depths = []
    for d in sorted(fp):
        dfp, draw = fp[d], raw[d]
        near_floor_fp = (dfp["acc"] - CHANCE) < ABOVE_CHANCE
        raw_sep_wins = (draw["dprime"] - dfp["dprime"]) >= RAW_OVER_FP_DPRIME
        raw_acc_wins = (draw["acc"] - dfp["acc"]) >= RAW_OVER_FP_ACC and (draw["acc"] - CHANCE) >= ABOVE_CHANCE
        if near_floor_fp and (raw_sep_wins or raw_acc_wins):
            beat_depths.append(d)
    anchor_routes = (anchor["acc"] - CHANCE) >= ABOVE_CHANCE
    return beat_depths, bool(anchor_routes)


def adjudicate_timecourse(grid, floor, anchor, id_ceiling, fixedk_crit):
    """grid[fam][depth] = cell dict.  floor = FP full-settle {dprime, acc}.  anchor = RAW-DRIVE cell.
    Frozen tokens (§3):
      KEY-SURVIVES-UPSTREAM        : an upstream depth lifts d' + routes above the full floor (any family).
      SEPARABILITY-DECAYS-THROUGH-SETTLE : d' peaks upstream then decays to the floor, no full route.
      FINGERPRINT-INADEQUATE       : RAW separates/routes where FP fails + the info-present anchor routes
                                     => the READOUT is the culprit (DG 'info absent' mis-scoped).
      INFO-ABSENT-EVEN-RAW         : RAW collapses everywhere INCLUDING the provably-present anchor
                                     => the ONLY token earning a substrate-limit claim.
      MIXED                        : families disagree / non-monotone / no clean split."""
    floor_dp, floor_acc = floor["dprime"], floor["acc"]
    full_depths = {fam: max(grid[fam]) for fam in grid}

    survives = {fam: _survives_upstream(grid[fam], full_depths[fam], fixedk_crit) for fam in grid}
    decays = {}
    for fam in grid:
        ok, mag = _decays(grid[fam], full_depths[fam])
        decays[fam] = {"decays": ok, "drop": mag}

    beat_depths, anchor_routes = _raw_beats_fp(grid, anchor)
    # RAW collapses everywhere: no RAW upstream lift AND RAW full at floor
    raw_cells = grid["RAW"]
    raw_full = raw_cells[full_depths["RAW"]]
    raw_best_up = max((raw_cells[d]["dprime"] for d in raw_cells if d < full_depths["RAW"]), default=0.0)
    raw_lifts_anywhere = (raw_best_up - floor_dp) >= DPRIME_LIFT or (raw_full["dprime"] - floor_dp) >= DPRIME_LIFT
    raw_routes_anywhere = any((raw_cells[d]["acc"] - CHANCE) >= ABOVE_CHANCE for d in raw_cells)
    anchor_fails = (anchor["acc"] - CHANCE) < ABOVE_CHANCE

    survivors = [fam for fam in grid if survives[fam]]
    decayers = [fam for fam in grid if decays[fam]["decays"]]

    if survivors:
        token = "KEY-SURVIVES-UPSTREAM"
        winner = survivors[0]
    elif decayers:
        token = "SEPARABILITY-DECAYS-THROUGH-SETTLE"
        winner = decayers[0]
    elif anchor_fails and not raw_lifts_anywhere and not raw_routes_anywhere:
        token = "INFO-ABSENT-EVEN-RAW"
        winner = "RAW"
    elif beat_depths and anchor_routes:
        token = "FINGERPRINT-INADEQUATE"
        winner = "RAW"
    else:
        token = "MIXED"
        winner = FAM_PRIMARY

    return {"TOKEN": token, "winner_family": winner, "survives_upstream": survives,
            "decays": decays, "raw_beats_fp_depths": beat_depths, "anchor_routes": bool(anchor_routes),
            "anchor_fails": bool(anchor_fails), "raw_lifts_anywhere": bool(raw_lifts_anywhere),
            "raw_routes_anywhere": bool(raw_routes_anywhere),
            "floor_dprime": floor_dp, "floor_acc": floor_acc, "anchor_acc": anchor["acc"],
            "anchor_dprime": anchor["dprime"], "id_ceiling_acc": id_ceiling, "fixedk_crit": fixedk_crit,
            "margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "ROUTE_LIFT": ROUTE_LIFT, "DPRIME_MIN": DPRIME_MIN,
                        "DPRIME_LIFT": DPRIME_LIFT, "DECAY_MARGIN": DECAY_MARGIN,
                        "RAW_OVER_FP_DPRIME": RAW_OVER_FP_DPRIME, "RAW_OVER_FP_ACC": RAW_OVER_FP_ACC,
                        "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN, "sigma_in": INPUT_NOISE_SIGMA},
            "ANTI_TRIVIALITY": "every key is a function of trajectory[d] (the STATE), never the id"}


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark × the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = rc.make_context(np.random.default_rng(1))
    with use_depth("FP", ns, inject=True, seed=0):
        fr.run_context_flash(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        t0 = time.time(); nb = 2
        for _ in range(nb):
            fr.run_context_flash(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        sec_flash = (time.time() - t0) / nb
    n_phase, n_seed = 3, len(SEEDS_VERDICT)
    n_family, n_depth = len(KEY_FAMILIES), len(DEPTHS_VERDICT)
    ctx_total = N_TRAIN_VERDICT + N_HO_VERDICT
    # per (family, depth): routing + mem-ctrl context runs (verbatim eval re-settles each cell)
    verbatim_runs = n_phase * n_seed * n_family * n_depth * 2 * ctx_total
    ref_runs = n_phase * n_seed * 2 * ctx_total
    # OPTIMIZED single-pass: settle ONCE per (family-independent) context, read all depths => /n_depth,
    # and FP+RAW share the SAME settle => /n_family too (both read from one trajectory).
    optimized_runs = n_phase * n_seed * 2 * ctx_total + ref_runs
    verbatim_hours = (verbatim_runs + ref_runs) * sec_flash / 3600.0
    optimized_hours = optimized_runs * sec_flash / 3600.0
    return {"sec_per_flash_context_run": sec_flash, "verbatim_context_runs": int(verbatim_runs),
            "reference_context_runs": int(ref_runs), "N_INT": n_int, "n_families": n_family,
            "n_depths": n_depth, "projected_verbatim_hours": verbatim_hours,
            "projected_optimized_single_pass_hours": optimized_hours,
            "note": "VERBATIM re-settles each (family,depth) cell (headline, correctness-first).  The "
                    "OPTIMIZED single-pass settles ONCE per context and reads ALL depths + BOTH families "
                    "from the one recorded trajectory (ca3_retrieve still VERBATIM), ~n_depth×n_family "
                    "cheaper — recommended for the actual verdict; identical numbers."}


# ============================================================================
# GATE — reuse the house idiom (refuse --run until the prereg is git-committed clean)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:   # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# SMOKE — anti-triviality guard (per family × depth) + the 2-family curve + arms (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, fpb = L_INT_SMOKE, N_SETTLE_SMOKE, FP_BINS_SMOKE
    depths = DEPTHS_SMOKE
    full_d = depths[-1]
    print("=" * 104)
    print("THE SETTLE-TIMECOURSE KEY-SEPARABILITY PRE-TEST [SMOKE] — controlled swap on WHEN the key is "
          "read; anti-triviality guard + the 2-family (FP/RAW) × depth curve + arms (NOT a verdict)")
    print("=" * 104)
    out = {"mode": "smoke",
           "scale": {"L_INT": L, "N_SETTLE": ns, "FP_BINS": fpb, "K_CRIT": rc.K_CRIT,
                     "R_BINDINGS": R_BINDINGS, "sigma_in": INPUT_NOISE_SIGMA},
           "design": "CONTROLLED SWAP: reuse flash_routing.ca3_retrieve + task/A0/dissociation + the "
                     "dg_key_encoder harness VERBATIM; change ONLY the settle DEPTH (and family FP/RAW) "
                     "at which the reservoir key is read.  Two fixed lines: FP full-settle DG floor + "
                     "ID-ceiling; RAW-DRIVE info-present anchor.",
           "depths": list(depths), "families": list(KEY_FAMILIES), "chance": CHANCE}

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER)
    meas_seed = 707

    # --- S1. task content-addressed (rc anti-cheat VERBATIM) ---
    print("\n[S1] TASK content-addressed?  rc recency oracles at chance + memory-only ESN fails (VERBATIM):")
    orc = rc.oracle_accuracies(rc.make_contexts(3000, seed=1))
    recency_ok = all(orc[k] <= CHANCE + rc.ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    memc = rc.memory_only_control(rc.make_contexts(1200, seed=2), rc.make_contexts(600, seed=3),
                                  seed=90001, target_key="target")
    mem_fails = (memc["acc_esn_ridge"] < CHANCE + 0.10) and (memc["acc_ewma_ridge_best"] < CHANCE + 0.10)
    s1_ok = bool(recency_ok and mem_fails)
    print(f"    oracles last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
          f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} (chance={CHANCE:.3f}); "
          f"memory-only ESN={memc['acc_esn_ridge']:.3f} EWMA={memc['acc_ewma_ridge_best']:.3f}")
    print(f"    -> content-addressed: {'PASS' if s1_ok else 'FAIL'}")
    out["s1_content_addressed"] = {"oracles": orc, "memory_only": memc, "pass": s1_ok}

    # --- reference lines (DG floor FP-full + ID-ceiling) ---
    print("\n[ref] REFERENCE LINES (DG floor = FP full-settle original read; ID-ceiling):")
    hos = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED, R=R_BINDINGS)
    ref = reference_lines(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
    floor = {"dprime": ref["raw_fp_floor"]["dprime"], "acc": ref["raw_fp_floor"]["acc"]}
    print(f"    FP full-settle DG floor: acc={floor['acc']:.3f} d'={floor['dprime']:.2f}   |   "
          f"ID-ceiling acc={ref['id_ceiling']['acc']:.3f}")
    out["reference_lines"] = ref

    # --- S3. WRAPPER FAITHFULNESS (the depth machinery does not perturb the wire) ---
    print("\n[S3] WRAPPER FAITHFULNESS (FP full-depth read == unwrapped wire acc):")
    faith = wrapper_faithfulness(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb)
    print(f"    wrapped FP-full acc={faith['wrapped_fp_full_acc']:.4f}  unwrapped wire acc="
          f"{faith['unwrapped_wire_acc']:.4f}  -> {'MATCH' if faith['match'] else '*** MISMATCH ***'}")
    out["s3_wrapper_faithfulness"] = faith

    # --- the RAW-DRIVE info-present anchor ---
    print("\n[anchor] RAW-DRIVE info-present control (clamped drive + σ_in, trajectory[0], KEY band):")
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_SMOKE, TASK_HO_SEED + 1, lag=wr.MEM_CTRL_LAG)
    anchor = measure_anchor(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed,
                            mem_contexts=mem_ho)
    print(f"    RAW-DRIVE(t0): acc={anchor['acc']:.3f} d'={anchor['dprime']:.2f} "
          f"Nz={anchor['intra_key_noise_Nz']:.4f} (info PROVABLY present iff acc>>chance {CHANCE:.3f})")
    # transparency: report the anchor at a few sigma to show noise-robustness
    sig_scan = {}
    _save = INPUT_NOISE_SIGMA
    for sg in (0.30, 0.60, 1.00):
        _set_sigma(sg)
        a = measure_anchor(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
        sig_scan[sg] = a["acc"]
    _set_sigma(_save)
    print("    σ_in scan (anchor acc): " + "  ".join(f"σ={s:.2f}->{a:.3f}" for s, a in sig_scan.items()))
    out["anchor"] = {**anchor, "sigma_scan_acc": {str(k): v for k, v in sig_scan.items()}}

    # --- S4. THE 2-FAMILY × DEPTH CURVE (the KEY deliverable) ---
    print("\n[S4] *** THE 2-FAMILY × DEPTH CURVE (the KEY deliverable) *** d'/acc vs settle depth, FP vs RAW:")
    print(f"      floor(FP,full): d'={floor['dprime']:.2f} acc={floor['acc']:.3f}   "
          f"anchor(RAW-DRIVE t0): d'={anchor['dprime']:.2f} acc={anchor['acc']:.3f}")
    print(f"      {'depth':>6} | {'FP d′':>7} {'FP acc':>7} {'FP Nz':>7} | {'RAW d′':>7} {'RAW acc':>8} {'RAW Nz':>7}")
    grid = {"FP": {}, "RAW": {}}
    for d in depths:
        for fam in KEY_FAMILIES:
            grid[fam][d] = measure_cell(fam, d, hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                        seed=meas_seed, mem_contexts=mem_ho)
        fp, raw = grid["FP"][d], grid["RAW"][d]
        print(f"      {d:>6} | {fp['dprime']:>7.3f} {fp['acc']:>7.3f} {fp['intra_key_noise_Nz']:>7.4f} | "
              f"{raw['dprime']:>7.3f} {raw['acc']:>8.3f} {raw['intra_key_noise_Nz']:>7.4f}")
    out["s4_grid"] = grid

    # --- S2. ANTI-TRIVIALITY GUARD at EVERY depth (Nz>0 per cell + structural + collisions) ---
    print("\n[S2] *** ANTI-TRIVIALITY GUARD *** — key = f(trajectory[d]), NEVER the id; Nz>0 at EVERY depth:")
    nz_ok = all(grid[fam][d]["intra_key_noise_Nz"] > 1e-6 for fam in KEY_FAMILIES for d in depths)
    nz0_ok = all(grid[fam][0]["intra_key_noise_Nz"] > 1e-6 for fam in KEY_FAMILIES)   # t=0 non-trivial
    coll_ok = all(grid[fam][d]["collisions_exist"] for fam in KEY_FAMILIES for d in depths)
    anchor_nz_ok = anchor["intra_key_noise_Nz"] > 1e-6
    # structural: the read + retrieve signatures take only θ / fingerprints, never id/keys
    fp_args = list(inspect.signature(fingerprint_depth).parameters)
    ca3_args = list(inspect.signature(fr.ca3_retrieve).parameters)
    structural_ok = ("keys" not in fp_args and "id" not in fp_args
                     and "keys" not in ca3_args and "id" not in ca3_args)
    # in-code full guard at d=0 for FP and RAW (reuses fr.anti_triviality_guard VERBATIM at this depth)
    fam_guards = {}
    for fam in KEY_FAMILIES:
        with use_depth(fam, 0, inject=True, seed=meas_seed):
            g = fr.anti_triviality_guard(Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, fam=fam)
        fam_guards[fam] = {"passed": bool(g["passed"]), "fp_not_onehot_id": bool(g["fp_not_onehot_id"]),
                           "fp_dim": g["fp_dim"]}
    onehot_ok = all(fam_guards[f]["fp_not_onehot_id"] for f in KEY_FAMILIES)
    guard_pass = bool(structural_ok and nz_ok and nz0_ok and coll_ok and anchor_nz_ok and onehot_ok)
    print(f"    structural(θ-only sigs)={structural_ok}  Nz>0 all depths={nz_ok}  Nz(d=0)>0={nz0_ok}  "
          f"collisions={coll_ok}  anchor Nz>0={anchor_nz_ok}  fp!=onehot={onehot_ok}")
    print(f"    -> ANTI-TRIVIALITY GUARD: {'PASS' if guard_pass else '*** FAIL — VOID ***'}")
    out["s2_anti_triviality_guard"] = {"structural": structural_ok, "nz_all_depths": nz_ok,
                                       "nz_d0": nz0_ok, "collisions": coll_ok, "anchor_nz": anchor_nz_ok,
                                       "fp_not_onehot": onehot_ok, "per_family_d0": fam_guards,
                                       "pass": guard_pass}

    # --- fixed-K anchor (A≡0, in-medium; ≈chance) ---
    fixedk = fr.eval_fixedk_baseline(rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED), hos, Wc, L, ns,
                                     int_idx, out_idx, n_tot, evecs, fpb, target_key="target")
    print(f"\n[arms] FIXED-K in-medium (A≡0) acc={fixedk['best_structured']:.3f} ({fixedk['best_family']}) "
          f"(anchor ≈chance {CHANCE:.3f}); ID-ceiling acc={ref['id_ceiling']['acc']:.3f}")
    id_live = ref["id_ceiling"]["acc"] >= ID_CEILING_MIN
    out["arms"] = {"fixedk": fixedk, "id_ceiling_live": bool(id_live)}

    # --- S5. the timecourse adjudicator fires correctly on synthetic grids ---
    print("\n[S5] TIMECOURSE ADJUDICATOR on synthetic grids (does the token logic fire correctly?):")
    floor_syn = {"dprime": 1.0, "acc": 0.088}

    def cell(dp, ac, inter=0.6):
        return {"dprime": dp, "acc": ac, "interaction": inter, "decay": 0.0}
    dsyn = (0, 2, 8, 30)
    # T1: FP lifts+routes at an upstream depth => KEY-SURVIVES-UPSTREAM
    g1 = {"FP": {0: cell(1.1, 0.10), 2: cell(2.5, 0.80), 8: cell(1.6, 0.40), 30: cell(1.0, 0.09)},
          "RAW": {0: cell(1.2, 0.12), 2: cell(2.0, 0.30), 8: cell(1.3, 0.20), 30: cell(1.1, 0.10)}}
    t1 = adjudicate_timecourse(g1, floor_syn, cell(10.0, 1.0), 1.0, 0.15)
    # T2: FP peaks then decays, never routes => SEPARABILITY-DECAYS-THROUGH-SETTLE
    g2 = {"FP": {0: cell(1.0, 0.09), 2: cell(1.9, 0.16), 8: cell(1.5, 0.13), 30: cell(1.0, 0.09)},
          "RAW": {0: cell(1.0, 0.09), 2: cell(1.7, 0.14), 8: cell(1.4, 0.12), 30: cell(1.0, 0.09)}}
    t2 = adjudicate_timecourse(g2, floor_syn, cell(10.0, 1.0), 1.0, 0.15)
    # T3: RAW separates/routes where FP sits at floor + anchor routes => FINGERPRINT-INADEQUATE
    g3 = {"FP": {0: cell(1.0, 0.09), 2: cell(1.0, 0.10), 8: cell(1.05, 0.11), 30: cell(1.0, 0.09)},
          "RAW": {0: cell(1.6, 0.30), 2: cell(1.7, 0.35), 8: cell(1.6, 0.28), 30: cell(1.5, 0.26)}}
    t3 = adjudicate_timecourse(g3, floor_syn, cell(9.0, 1.0), 1.0, 0.15)
    # T4: RAW collapses everywhere INCLUDING the anchor => INFO-ABSENT-EVEN-RAW
    g4 = {"FP": {0: cell(1.0, 0.09), 2: cell(1.0, 0.09), 8: cell(1.0, 0.09), 30: cell(1.0, 0.09)},
          "RAW": {0: cell(1.05, 0.10), 2: cell(1.05, 0.10), 8: cell(1.05, 0.10), 30: cell(1.05, 0.10)}}
    t4 = adjudicate_timecourse(g4, floor_syn, cell(1.05, 0.10), 1.0, 0.15)   # anchor FAILS (acc 0.10)
    print(f"    T1 fp-lifts+routes upstream    -> {t1['TOKEN']:34s} expect KEY-SURVIVES-UPSTREAM")
    print(f"    T2 peaks-then-decays-no-route  -> {t2['TOKEN']:34s} expect SEPARABILITY-DECAYS-THROUGH-SETTLE")
    print(f"    T3 raw-routes-where-fp-fails   -> {t3['TOKEN']:34s} expect FINGERPRINT-INADEQUATE")
    print(f"    T4 raw-collapses-incl-anchor   -> {t4['TOKEN']:34s} expect INFO-ABSENT-EVEN-RAW")
    adj_ok = (t1["TOKEN"] == "KEY-SURVIVES-UPSTREAM"
              and t2["TOKEN"] == "SEPARABILITY-DECAYS-THROUGH-SETTLE"
              and t3["TOKEN"] == "FINGERPRINT-INADEQUATE"
              and t4["TOKEN"] == "INFO-ABSENT-EVEN-RAW")
    out["s5_adjudicator"] = {"T1": t1["TOKEN"], "T2": t2["TOKEN"], "T3": t3["TOKEN"], "T4": t4["TOKEN"],
                             "pass": bool(adj_ok)}
    print(f"    -> adjudicator fires correctly (all 4 synthetic tokens): {'PASS' if adj_ok else 'FAIL'}")

    # --- live adjudication on the tiny smoke grid (NOT a verdict, eyeball only) ---
    live_grid = {fam: {d: {"dprime": grid[fam][d]["dprime"], "acc": grid[fam][d]["acc"],
                           "interaction": grid[fam][d]["interaction"], "decay": grid[fam][d]["decay"]}
                       for d in depths} for fam in KEY_FAMILIES}
    live = adjudicate_timecourse(live_grid, floor, {"dprime": anchor["dprime"], "acc": anchor["acc"]},
                                 ref["id_ceiling"]["acc"], fixedk["best_structured"])
    out["live_smoke_adjudication_NONVERDICT"] = live
    print(f"    [tiny-smoke live token, NOT a verdict]: {live['TOKEN']} (winner={live['winner_family']})")

    # --- E. runtime projection ---
    print("\n[E] RUNTIME PROJECTION (micro-benchmark × frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/flash-context(L={L_INT_VERDICT})={proj['sec_per_flash_context_run']:.3e}  "
          f"verbatim runs={proj['verbatim_context_runs']:.2e} => ~{proj['projected_verbatim_hours']:.2f} h; "
          f"OPTIMIZED single-pass => ~{proj['projected_optimized_single_pass_hours']:.2f} h")

    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(s1_ok and faith["match"] and guard_pass and id_live and adj_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 104)
    print(f"SMOKE SUMMARY: content-addressed={s1_ok} wrapper-faithful={faith['match']} "
          f"ANTI-TRIVIALITY-GUARD={guard_pass} id-ceiling-live={id_live} adjudicator={adj_ok}  =>  "
          f"{'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"KEY DELIVERABLE (d' vs depth, FP|RAW): " +
          "  ".join(f"d{d}=[{grid['FP'][d]['dprime']:.2f}|{grid['RAW'][d]['dprime']:.2f}]" for d in depths) +
          f"  | floor(FP,full) d'={floor['dprime']:.2f}  anchor(RAW-DRIVE) acc={anchor['acc']:.3f}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed.")
    print("=" * 104)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "settle_timecourse_key_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid (prereg §3): 3 phases × seeds × 2 families × depths
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, fpb = L_INT_VERDICT, N_SETTLE_VERDICT, FP_BINS_VERDICT
    depths = DEPTHS_VERDICT
    print("=" * 104)
    print("THE SETTLE-TIMECOURSE KEY-SEPARABILITY PRE-TEST [VERDICT] — the frozen grid (this IS the run)")
    print("=" * 104)

    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a shortcut leaked OR memory-only did not fail. NO rows.")

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    routing_ho = rc.make_contexts(N_HO_VERDICT, TASK_HO_SEED)
    routing_tr = rc.make_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED)
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=wr.MEM_CTRL_LAG_VERDICT)

    results = {"mode": "verdict", "anticheat_battery": battery, "depths": list(depths),
               "families": list(KEY_FAMILIES), "per_seed": {}, "phase": {}}
    for name, K in rc.OP_POINTS:
        results["phase"][name] = [rc.operating_point_certificate(K, L, seed=sd,
                                  n_record=rc.CERT_NREC_VERDICT, n_anneal=rc.CERT_ANNEAL_VERDICT)
                                  for sd in SEEDS_VERDICT]

    per_seed = {}
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        for name, K in rc.OP_POINTS:
            W = rc.make_reservoir(sd, K, L)
            ref = reference_lines(routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=sd + 7000)
            fixedk = fr.eval_fixedk_baseline(routing_tr, routing_ho, W, L, ns, int_idx, out_idx, n_tot,
                                             evecs, fpb, target_key="target")
            anchor = measure_anchor(routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                    seed=sd + 7000, mem_contexts=mem_ho)
            grid = {fam: {d: measure_cell(fam, d, routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs,
                                          fpb, seed=sd + 7000, mem_contexts=mem_ho) for d in depths}
                    for fam in KEY_FAMILIES}
            per_seed[sd][name] = {"reference": ref, "fixedk": fixedk, "anchor": anchor, "grid": grid}
            print(f"  seed{sd} {name:11s}: floor(FP,full) d'={ref['raw_fp_floor']['dprime']:.2f}/"
                  f"acc={ref['raw_fp_floor']['acc']:.3f} anchor acc={anchor['acc']:.3f} | " +
                  " ".join(f"d{d}[FP{grid['FP'][d]['acc']:.2f}/RAW{grid['RAW'][d]['acc']:.2f}]" for d in depths))
    results["per_seed"] = per_seed

    def mean_over_seeds(getter):
        return float(np.mean([getter(per_seed[sd]["critical"]) for sd in per_seed]))

    grid_agg = {fam: {} for fam in KEY_FAMILIES}
    for fam in KEY_FAMILIES:
        for d in depths:
            grid_agg[fam][d] = {
                "dprime": mean_over_seeds(lambda x, fam=fam, d=d: x["grid"][fam][d]["dprime"]),
                "acc": mean_over_seeds(lambda x, fam=fam, d=d: x["grid"][fam][d]["acc"]),
                "interaction": mean_over_seeds(lambda x, fam=fam, d=d: x["grid"][fam][d]["interaction"]),
                "decay": mean_over_seeds(lambda x, fam=fam, d=d: x["grid"][fam][d]["decay"]),
            }
    floor = {"dprime": mean_over_seeds(lambda x: x["reference"]["raw_fp_floor"]["dprime"]),
             "acc": mean_over_seeds(lambda x: x["reference"]["raw_fp_floor"]["acc"])}
    anchor = {"dprime": mean_over_seeds(lambda x: x["anchor"]["dprime"]),
              "acc": mean_over_seeds(lambda x: x["anchor"]["acc"])}
    id_ceiling = mean_over_seeds(lambda x: x["reference"]["id_ceiling"]["acc"])
    fixedk_crit = mean_over_seeds(lambda x: x["fixedk"]["best_structured"])

    verdict = adjudicate_timecourse(grid_agg, floor, anchor, id_ceiling, fixedk_crit)
    results["VERDICT"] = verdict
    results["grid_critical"] = grid_agg
    results["floor_critical"] = floor
    results["anchor_critical"] = anchor
    results["id_ceiling_critical"] = id_ceiling
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 104)
    print("FROZEN VERDICT  —  ", verdict["TOKEN"], f"(winner={verdict['winner_family']})")
    print(f"  floor(FP,full) d'={floor['dprime']:.2f}/acc={floor['acc']:.3f}  anchor(RAW-DRIVE) "
          f"d'={anchor['dprime']:.2f}/acc={anchor['acc']:.3f}  ID-ceiling={id_ceiling:.3f}")
    for fam in KEY_FAMILIES:
        print(f"  {fam}: " + " ".join(f"d{d}(d'={grid_agg[fam][d]['dprime']:.2f}/acc={grid_agg[fam][d]['acc']:.3f})"
                                       for d in depths))
    print("=" * 104)
    with open(os.path.join(_HERE, "settle_timecourse_key_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guard + 2-family curve (fast); NOT verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
