#!/usr/bin/env python3
"""
THE L0/DRIVE-KEYED FLASH OVERLAY — CROSS-CONTEXT ROUTING PRE-TEST — a CONTROLLED SWAP on the KEY SOURCE.

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until
docs/L0_KEYED_ROUTER_PREREG_2026-07-07.md is git-committed clean).  Implements that prereg (frozen §1-§9).

------------------------------------------------------------------------------------------------
WHERE THIS SITS (§0).  Six frozen routing verdicts converge on one architecture: route on L0 (the
INPUT/DRIVE), not L1 (the coupled reservoir).  The RAW-DRIVE anchor (settle-timecourse, 38d8d39) routed
EXACT input keys under Gaussian σ_in (acc=0.9997, d'=10.85, same surface); the L1 fingerprint died on the
CROSS-CONTEXT / paraphrase wall (DG-FAILS / FLASH-ROUTES-BUT-TRIVIAL).  WORLD_I measured the L0 coupling
MANIFOLD holds paraphrase-invariant meaning (+0.092) where the histogram key does not.

THE OPEN QUESTION THIS BUILD TESTS (§0).  Does the L0/DRIVE key survive GENUINE cross-context invariance,
or does it hit the same invariance-vs-discrimination wall one level up?  And if it survives, is it the
RAW drive code (context-bound baseline) or the coupling-MANIFOLD position (the WORLD_I candidate)?

THE CONTROLLED SWAP.  Reuse the PROVEN Flash wire (fr.ca3_retrieve + fr.eval_flash_arm + §11 dissociation)
and the depth-read machinery (st.settle_n_depth + st._raw_over) and the manifold encoder (dg.encode_manifold)
VERBATIM.  Change ONLY (i) the TASK: the KEY-band drive factorises into IDENTITY × STYLE so the same
identity appears under different surfaces (φ(k,s)=wrap(G_id·c_k + G_st·n_s + η)); a store writes style
s_write, a query presents s_query≠s_write of the SAME identity — GENUINE cross-context invariance; and
(ii) the KEY SOURCE, read on the L0/DRIVE side (never the settled L1 reservoir): (a) RAW-DRIVE key =
[cosφ,sinφ] over trajectory[0] KEY band (= the anchor readout, context-bound baseline), (b) L0 MANIFOLD
key = dg.encode_manifold(trajectory[d_L0]) = the mean-pooled/rank-k Fiedler coordinate of the drive image
(the WORLD_I candidate).  ca3_retrieve is nearest-cosine on whichever L0 key the source produces.

*** THE ANTI-TRIVIALITY GUARD (PARAMOUNT — §6) ***
  The L0 key is a lossy function of the INPUT STATE (drive / manifold), NEVER the ground-truth identity ID.
  Cross-context means GENUINE surface variation (s_query ≠ s_write), NEVER exact re-presentation — enforced
  by the exact-match control that MUST FAIL (the invariance analogue of "memory-only must fail").  The
  paraphrase code seed is DISJOINT from the reservoir coupling seed + the Fiedler basis (anti-rig), so the
  manifold key can genuinely fail (not a projection onto a planted identity subspace).

Run:  python3 l0_keyed_router.py            # SMOKE (default): guard + cross-context grid + arms (NOT a verdict)
      python3 l0_keyed_router.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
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

import dg_key_encoder as dg            # encode_manifold (the MANIFOLD key) + reference_lines idiom  VERBATIM
import flash_routing as fr             # THE PROVEN WIRE (ca3_retrieve + eval_flash_arm + §11)         VERBATIM
import settle_timecourse_key as st     # settle_n_depth trajectory wrapper (+σ_in) + _raw_over         VERBATIM

rc = fr.rc                             # routing_check   (task + reservoir + anti-cheat)   VERBATIM
wr = fr.wr                             # winding_readout_proto  (Fiedler basis + mem-ctrl)  VERBATIM
ev = fr.ev                             # ep_vehicle (T=0 settle machinery; ev.settle_n is st.settle_n_depth)

PREREG = "docs/L0_KEYED_ROUTER_PREREG_2026-07-07.md"

# Capture the ORIGINAL wire callables so we can restore after each controlled swap (no fork, no edit).
_FR_ORIG_FINGERPRINT = fr.fingerprint          # the L1 fingerprint dispatcher (F3_plm etc.) — the FLOOR
_FR_ORIG_RCF = fr.run_context_flash            # the ORIGINAL (rc.PHI_KEY drive) context runner

# ============================================================================
# SCALES (inherited from fr VERBATIM — the swap holds every scale fixed; §8)
# ============================================================================
L_INT_SMOKE = fr.L_INT_SMOKE            # 6   (N_INT=36; machinery only)
N_SETTLE_SMOKE = fr.N_SETTLE_SMOKE      # 30
FP_BINS_SMOKE = fr.FP_BINS_SMOKE        # 32

L_INT_VERDICT = fr.L_INT_VERDICT        # 15  (N_INT=225, capacity-compliant floor(0.038*225)=8>=R=8)
N_SETTLE_VERDICT = fr.N_SETTLE_VERDICT  # 60
FP_BINS_VERDICT = fr.FP_BINS_VERDICT    # 64
N_FIEDLER_VERDICT = fr.N_FIEDLER_VERDICT     # 16
SEEDS_VERDICT = fr.SEEDS_VERDICT        # [101,102,103]

CHANCE = fr.CHANCE                      # 0.125
R_BINDINGS = fr.R_BINDINGS              # 8
PHASOR_ALPHA_C = fr.PHASOR_ALPHA_C      # 0.038
TASK_TRAIN_SEED = fr.TASK_TRAIN_SEED
TASK_HO_SEED = fr.TASK_HO_SEED

# verdict / smoke context counts (kept modest — this is a pre-test build, not the deployed run)
N_HO_SMOKE = 96
N_HO_VERDICT = 2000

# ============================================================================
# THE TWO L0 KEY SOURCES + PINNED PARAMS (§2, §8)
# ============================================================================
KEY_SOURCES = ("RAWDRIVE", "MANIFOLD")
KEY_PRIMARY = "MANIFOLD"                # the WORLD_I candidate is the headline

KEY_IDX = st.KEY_IDX                    # arange(0, N_KEY_OSC) — the clamped input KEY drive band (L0)
INPUT_NOISE_SIGMA = st.INPUT_NOISE_SIGMA     # 0.30 rad (VERBATIM st; the same-style jitter η)

# paraphrase drive model (§1.1) — IDENTITY × STYLE latent factorisation, DISJOINT code seed (anti-rig §6)
D_ID = 3                                # identity latent dim
D_ST = 3                                # style latent dim  (D_ID + D_ST == N_KEY_OSC == 6)
P_STYLES = 8                            # style bank size
CODE_SEED_XCTX = 606061                 # DISJOINT from rc.CODE_SEED(89), reservoir seeds, measurement seeds
assert D_ID + D_ST == rc.N_KEY_OSC, "identity+style latent dims must fill the KEY band"

_crng = np.random.default_rng(CODE_SEED_XCTX)
G_ID = _crng.normal(0.0, 1.0, (rc.N_KEY_OSC, D_ID))      # identity embedding (fixed)
G_ST = _crng.normal(0.0, 1.0, (rc.N_KEY_OSC, D_ST))      # style embedding (fixed, SHARED across identities)
C_ID = _crng.normal(0.0, 1.0, (rc.N_KEY_CLASSES, D_ID))  # per-identity latent vector c_k
N_ST = _crng.normal(0.0, 1.0, (P_STYLES, D_ST))          # per-style latent vector n_s (reusable register)

# depth ladder + read depth (§2.2, §8)
D_L0 = 2                                # shallow upstream read depth (the drive lifted into coupling coord)
RANKS_VERDICT = (None, 16, 8, 4)        # WORLD_I d_eff sweep; None=full; 2*rank_k>=R for any HEADLINE cell
RANKS_SMOKE = (None, 8, 4)              # smoke evecs has only N_FIEDLER=8 modes
HEADLINE_MIN_RANK = math.ceil(R_BINDINGS / 2)   # 2*rank_k >= R  =>  rank_k >= 4

# STYLE gain is PINNED by calibration (§1.1 genuine-invariance calibration).  TWO joint constraints:
#   (target)    RAW-code cross-context d' in [0.9,1.1]  — "no usable margin", the paraphrase surface
#               variation is as large as the identity difference on the surface code; AND
#   (PARAMOUNT) the exact-match CONTROL FAILS (pure-code nearest-cosine acc < XCTX_CONTROL_MAX, with a
#               calibration safety margin) — surface matching does not solve it, only identity matching can.
# The control gate is decisive (§1.2/§6): pinning to mean-d' alone does NOT make nearest-cosine fail,
# because within-identity the SHARED G_id·c_k biases the nearest neighbour toward the true identity — so
# the pin must drive the CONTROL to chance (a stronger style), reported alongside d'.
RAW_DPRIME_LO, RAW_DPRIME_HI = 0.9, 1.1
CONTROL_CALIB_MARGIN = 0.04             # calibrate control <= chance + this (=0.165) so it fails at scale
STYLE_GAIN = 1.0                        # provisional; PINNED by _calibrate_style_gain() below (deterministic)

# ============================================================================
# ADJUDICATION MARGINS (PINNED — §8; VERBATIM fr/dg + the cross-context additions)
# ============================================================================
ABOVE_CHANCE = fr.ABOVE_CHANCE          # 0.10
BEAT_L1_MARGIN = dg.ROUTE_LIFT          # 0.10  (acc must beat the L1 floor by this)
DPRIME_MIN = fr.DPRIME_MIN              # 1.0
DPRIME_LIFT = dg.DPRIME_LIFT            # 0.5
MEM_MATCHED_MARGIN = fr.MEM_MATCHED_MARGIN   # chance+0.10 = 0.225 (dissociation)
PARTIAL_DECAY = fr.PARTIAL_DECAY        # 0.15
ID_CEILING_MIN = fr.ID_CEILING_MIN      # 0.90 (the anchor must clear this — the wire works, surface-shared)
XCTX_CONTROL_MAX = CHANCE + ABOVE_CHANCE     # 0.225 — the exact-match control MUST sit below this (VOID gate)


# ============================================================================
# THE PARAPHRASE DRIVE MODEL (§1.1) — the ONLY task change; a thin extension of rc.make_context
# ============================================================================
def _wrap(x):
    """wrap to (-pi, pi]."""
    return np.angle(np.exp(1j * x))


def drive_phi(k, s, gain=None):
    """The KEY-band drive for identity k in style s:  φ(k,s) = wrap(G_id·c_k + gain·(G_st·n_s)).
    η ~ N(0, σ_in²) is added downstream by st.settle_n_depth (the σ_in jitter), completing the §1.1 form.
    A LOSSY function of (identity, style) — NEVER the ground-truth id (anti-triviality §6)."""
    g = STYLE_GAIN if gain is None else gain
    return _wrap(G_ID @ C_ID[int(k)] + g * (G_ST @ N_ST[int(s)]))


def _code_key(k, s, gain=None):
    """The RAW surface CODE (no reservoir, no η): [cos φ, sin φ] over the KEY band. The pure surface-match
    object used by the exact-match VOID control + the style-gain calibration."""
    phi = drive_phi(k, s, gain)
    return np.concatenate([np.cos(phi), np.sin(phi)])


def _code_dprime(gain):
    """RAW-code cross-context d' = S/Nz: S = cross-IDENTITY distance (same style), Nz = same-IDENTITY
    cross-STYLE distance (the invariance axis).  d' -> 1 means style variation == identity variation."""
    ids = list(range(rc.N_KEY_CLASSES)); styles = list(range(P_STYLES))
    keys0 = {k: _code_key(k, 0, gain) for k in ids}
    inter = [1.0 - fr._cos(keys0[a], keys0[b])
             for a in range(len(ids)) for b in range(a + 1, len(ids))]
    intra = []
    for k in ids:
        ks = {s: _code_key(k, s, gain) for s in styles}
        for i in range(len(styles)):
            for j in range(i + 1, len(styles)):
                intra.append(1.0 - fr._cos(ks[styles[i]], ks[styles[j]]))
    S = float(np.mean(inter)); Nz = float(np.mean(intra))
    return S / Nz if Nz > 1e-12 else float("inf")


def _control_acc_at(gain, calib_contexts):
    """The pure-code exact-match control acc (nearest-cosine on the raw surface code, cross-context) at a
    trial gain, on a fixed calibration context set.  The PARAMOUNT genuine-invariance gate object."""
    cor = 0
    for c in calib_contexts:
        keys = c["keys"]; sw = c["s_write"]; q = c["q"]
        bank = np.array([_code_key(keys[p], sw[p], gain) for p in range(c["R"])])
        qc = _code_key(keys[q], c["s_query"], gain)
        sims = [fr._cos(qc, bank[p]) for p in range(c["R"])]
        cor += int(int(c["vals"][int(np.argmax(sims))]) == c["target"])
    return cor / len(calib_contexts)


def _calibrate_style_gain(calib_n=600, calib_seed=515151):
    """PIN ‖G_st‖ (a scalar gain) jointly (§1.1): (PARAMOUNT) the exact-match CONTROL FAILS
    (control_acc <= chance + CONTROL_CALIB_MARGIN, so it stays < XCTX_CONTROL_MAX at measurement scale),
    AND (target) the RAW-code d' sits near [0.9,1.1].  Among gains that pass the paramount control gate,
    pick d' closest to 1.0 (keep as much legitimate surface structure as the invariance gate allows).
    DETERMINISTIC (fixed code + calib seeds) => a frozen pin.  Falls back to min-control if none pass."""
    calib = make_xctx_contexts(calib_n, seed=calib_seed)
    ceil = CHANCE + CONTROL_CALIB_MARGIN
    scan = []
    passing = []
    for gain in np.geomspace(0.3, 12.0, 120):
        dp = _code_dprime(gain)
        ca = _control_acc_at(gain, calib)
        scan.append({"gain": float(gain), "dprime": float(dp), "control_acc": float(ca)})
        if ca <= ceil and dp <= RAW_DPRIME_HI + 0.05:
            passing.append((float(gain), float(dp), float(ca)))
    if passing:
        gain, dp, ca = min(passing, key=lambda t: abs(t[1] - 1.0))     # d' closest to 1.0 among gate-passers
    else:                                                              # fallback: strongest invariance
        s = min(scan, key=lambda r: r["control_acc"])
        gain, dp, ca = s["gain"], s["dprime"], s["control_acc"]
    in_band = RAW_DPRIME_LO <= dp <= RAW_DPRIME_HI
    return gain, dp, ca, bool(in_band), scan


def _add_styles(ctx, rng):
    """Extend a base rc context with per-slot write-styles s_write and a query-style s_query ≠ s_write[q]
    (the surface/context split, §1.1). GENUINE cross-context: the query identity is presented in a style
    DIFFERENT from the one it was stored under."""
    R = ctx["R"]; q = ctx["q"]
    s_write = rng.integers(0, P_STYLES, size=R).astype(int)
    others = [s for s in range(P_STYLES) if s != int(s_write[q])]
    s_query = int(rng.choice(others))                              # s_query != s_write[q]  (asserted §6)
    c = dict(ctx)
    c["s_write"] = s_write
    c["s_query"] = s_query
    return c


def make_xctx_contexts(n, seed, R=R_BINDINGS):
    """Cross-context routing contexts: rc.make_context VERBATIM + the paraphrase style assignment."""
    rng = np.random.default_rng(seed)
    return [_add_styles(rc.make_context(rng, R), rng) for _ in range(n)]


def make_anchor_contexts(n, seed, R=R_BINDINGS):
    """Same-surface EXACT-MATCH anchor contexts: s_query = s_write[q] (the complementary reference that
    MUST route — the wire works when surface is shared, §1.2)."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        c = _add_styles(rc.make_context(rng, R), rng)
        c["s_query"] = int(c["s_write"][c["q"]])                  # SAME style at query (exact-match)
        out.append(c)
    return out


def make_xctx_mem_contexts(n, seed, lag=None, R=R_BINDINGS):
    """The §11 position-addressed memory-control task, VERBATIM wr.make_mem_ctrl_contexts + styles."""
    lag = wr.MEM_CTRL_LAG_VERDICT if lag is None else lag
    base = wr.make_mem_ctrl_contexts(n, seed, lag=lag, R=R)
    rng = np.random.default_rng(seed + 13)
    return [_add_styles(c, rng) for c in base]


# PIN the style gain at import — deterministic (fixed code + calib seeds) => a FROZEN constant. The gate
# is the exact-match control failing (genuine invariance); d' is reported alongside.
STYLE_GAIN, _RAW_CODE_DPRIME_PIN, _CONTROL_ACC_PIN, _RAW_DPRIME_IN_BAND, _GAIN_SCAN = _calibrate_style_gain()


# ============================================================================
# THE CROSS-CONTEXT CONTEXT RUNNER (§7) — fr.run_context_flash mirrored, ONLY the KEY drive is paraphrase.
# ----------------------------------------------------------------------------
# Same signature + same store shape as fr.run_context_flash, so fr.eval_flash_arm / ca3_retrieve run
# VERBATIM on top of it (installed by rebinding fr.run_context_flash — the module global the wire resolves
# at call time; the dg.use_encoder / st.use_depth idiom).  ev.settle_n is st.settle_n_depth (records the
# trajectory + injects σ_in); the KEY drive is drive_phi(identity, style) instead of rc.PHI_KEY[id].
# ============================================================================
def run_context_xctx(W, ctx, n_settle, n_tot, free_idx, int_idx, out_idx, L_int, fp_bins, evecs,
                     value_present=False):
    th = rc._fixed_init(n_tot, free_idx)
    fams = fr.FP_FAMILIES
    key_fps = {f: [] for f in fams}
    values = []
    q = ctx["q"]; keys = ctx["keys"]; s_write = ctx["s_write"]
    for p in range(ctx["R"]):
        th[rc.KEY_SLC] = drive_phi(keys[p], s_write[p])            # PARAPHRASE drive (identity × style)
        th[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]]
        th_ctx = ev.settle_n(W, th, 0.0, None, n_settle)          # (st.settle_n_depth: records traj + η)
        th = th_ctx.copy()
        th_probe = th_ctx.copy()
        th_probe[rc.KEY_SLC] = drive_phi(keys[p], s_write[p])      # KEY probe: same WRITE style, value blank
        th_probe[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]] if value_present else rc.QUERY_CODE
        th_key = ev.settle_n(W, th_probe, 0.0, None, n_settle)
        for f in fams:
            key_fps[f].append(fr.fingerprint(th_key, f, int_idx, out_idx, L_int, fp_bins, evecs))
        values.append(int(ctx["vals"][p]))
    # QUERY: identity k_q under s_query (!= s_write[q]) — the cross-context surface (value blanked)
    th[rc.KEY_SLC] = drive_phi(keys[q], ctx["s_query"])
    th[rc.VAL_SLC] = rc.QUERY_CODE
    th_query = ev.settle_n(W, th, 0.0, None, n_settle)
    query_fps = {f: fr.fingerprint(th_query, f, int_idx, out_idx, L_int, fp_bins, evecs) for f in fams}
    return {"key_fps": {f: np.array(v) for f, v in key_fps.items()}, "values": np.array(values),
            "query_fps": query_fps, "matched": q, "th_query": th_query}


# ============================================================================
# THE L0 KEY SOURCES (§2) — read on the DRIVE/L0 side (never the settled L1 reservoir)
# ----------------------------------------------------------------------------
# Same signature as fr.fingerprint (theta first, NO id/style/keys).  Reads st._TRAJ (the trajectory the
# wire JUST settled) at st._STATE['depth'].  Rebound onto fr.fingerprint by use_l0key.
# ============================================================================
_RANK_K = None                          # manifold rank-k truncation (set by use_l0key)


def fingerprint_l0(theta, family, int_idx, out_idx, L_int, fp_bins, evecs=None):
    """(a) RAWDRIVE = [cosφ,sinφ] over the KEY band of trajectory[0] (= st._raw_over, the anchor readout);
    (b) MANIFOLD  = dg.encode_manifold(trajectory[d_L0]) over int_idx (rank-k Fiedler coordinate, mean-
    centred, WORLD_I mirror).  Both read the DRIVE/L0 side; NEITHER reads the settled L1 fingerprint."""
    traj = st._TRAJ["t"]
    assert traj is not None, "fingerprint_l0 called with no recorded trajectory"
    assert np.allclose(theta, traj[-1]), "trajectory/theta mismatch — the L0 read is off its own settle"
    if family == "RAWDRIVE":
        return st._raw_over(traj[0], KEY_IDX)                      # trajectory[0] KEY band (context-bound)
    if family == "MANIFOLD":
        d = st._STATE["depth"]
        dd = min(int(d), len(traj) - 1)
        return dg.encode_manifold(traj[dd], int_idx, L_int, evecs, rank_k=_RANK_K)
    raise ValueError(f"unknown L0 key source {family}")


@contextlib.contextmanager
def use_l0key(fingerprint_fn, families, primary, depth, rank_k, inject=True, seed=0):
    """The CONTROLLED SWAP: rebind fr.fingerprint (the KEY source) + fr.run_context_flash (the paraphrase
    task runner) + the family list the wire iterates, and set st._STATE (depth / σ_in injection).  NO wire
    function is edited.  Restores every original on exit."""
    global _RANK_K
    old_fp, old_fam, old_prim = fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY
    old_rcf = fr.run_context_flash
    old_state = dict(st._STATE)
    old_rank = _RANK_K
    fr.fingerprint = fingerprint_fn
    fr.FP_FAMILIES = tuple(families)
    fr.FP_PRIMARY = primary
    fr.run_context_flash = run_context_xctx                        # the paraphrase task (cross-context)
    st._STATE["depth"] = int(depth)
    st._STATE["inject"] = bool(inject)
    st._STATE["rng"] = np.random.default_rng(seed)
    st._STATE["sigma"] = INPUT_NOISE_SIGMA
    _RANK_K = rank_k
    try:
        yield
    finally:
        fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY = old_fp, old_fam, old_prim
        fr.run_context_flash = old_rcf
        st._STATE.update(old_state)
        _RANK_K = old_rank


# ============================================================================
# CROSS-CONTEXT PATTERN SEPARATION (§3) — S/Nz/d' with the INVARIANCE axis (same identity, diff style)
# ----------------------------------------------------------------------------
# Same signature as fr.pattern_separation; reads fr.fingerprint (the swapped L0 key).  The ONLY change vs
# fr.pattern_separation: the two probes of an identity use DIFFERENT styles (the cross-context Nz), and the
# inter-identity S uses a shared style — so d' reads paraphrase-invariance-vs-discrimination, not jitter.
# ============================================================================
def pattern_separation_xctx(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam,
                            n_key_probe=24, seed=707):
    free_idx = ev.FREE_IDX
    rng = np.random.default_rng(seed)
    ids = rng.choice(rc.N_KEY_CLASSES, size=min(n_key_probe, rc.N_KEY_CLASSES), replace=False)
    fps = {}
    for k in ids:
        fps[int(k)] = []
        # two reads of identity k under TWO DIFFERENT styles (the cross-context invariance axis)
        s_pair = rng.choice(P_STYLES, size=2, replace=False)
        for s in s_pair:
            distractors = rng.choice([x for x in range(rc.N_KEY_CLASSES) if x != k],
                                     size=R_BINDINGS - 1, replace=False)
            th = rc._fixed_init(n_tot, free_idx)
            for kk in distractors:
                th[rc.KEY_SLC] = drive_phi(kk, int(rng.integers(P_STYLES)))
                th[rc.VAL_SLC] = rc.PHI_VAL[int(rng.integers(rc.N_VAL_CLASSES))]
                th = ev.settle_n(W, th, 0.0, None, n_settle)
            th[rc.KEY_SLC] = drive_phi(k, int(s))                  # identity k under style s
            th[rc.VAL_SLC] = rc.QUERY_CODE
            th_key = ev.settle_n(W, th, 0.0, None, n_settle)
            fps[int(k)].append(fr.fingerprint(th_key, fam, int_idx, out_idx, L_int, fp_bins, evecs))
    intra = [1.0 - fr._cos(fps[k][0], fps[k][1]) for k in fps]      # same identity, DIFFERENT style (Nz)
    ks = list(fps)
    inter = [1.0 - fr._cos(fps[ks[a]][0], fps[ks[b]][0])
             for a in range(len(ks)) for b in range(a + 1, len(ks))]  # different identity (S)
    S = float(np.mean(inter)); Nz = float(np.mean(intra))
    dprime = float(S / Nz) if Nz > 1e-9 else float("inf")
    collisions_exist = bool(np.min(inter) < np.max(intra)) if inter and intra else False
    return {"family": fam, "inter_key_sep_S": S, "intra_key_noise_Nz": Nz, "dprime_S_over_Nz": dprime,
            "inter_min": float(np.min(inter)) if inter else None,
            "intra_max": float(np.max(intra)) if intra else None,
            "collisions_exist": collisions_exist, "n_key_classes": len(ks),
            "intra_key_noise_positive": bool(Nz > 1e-6)}


# ============================================================================
# MEASURE ONE (source, depth, rank_k) CELL through the UNCHANGED wire (§2, §3)
# ============================================================================
def measure_cell(source, depth, rank_k, contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                 fp_bins, seed, mem_contexts=None):
    with use_l0key(fingerprint_l0, (source,), source, depth, rank_k, inject=True, seed=seed):
        arm = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                source, beta_flash=None, target_key="target")
        sep = pattern_separation_xctx(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, source,
                                      n_key_probe=24, seed=seed)
        interaction = mem_acc = None
        if mem_contexts is not None:
            mem = fr.eval_flash_arm(mem_contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                                    fp_bins, source, beta_flash=None, target_key="target")
            mem_acc = mem["acc"]
            interaction = arm["acc"] - mem["acc"]
    return {"source": source, "depth": int(depth), "rank_k": rank_k, "acc": arm["acc"],
            "accd": arm["accd"], "frac_margin_pos": arm["frac_margin_pos"],
            "dprime": sep["dprime_S_over_Nz"], "inter_key_sep_S": sep["inter_key_sep_S"],
            "intra_key_noise_Nz": sep["intra_key_noise_Nz"], "collisions_exist": sep["collisions_exist"],
            "decay": dg._decay(arm["accd"]), "interaction": interaction, "mem_ctrl_acc": mem_acc,
            "headline": bool(rank_k is None or rank_k >= HEADLINE_MIN_RANK)}


def measure_anchor(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed):
    """The same-surface EXACT-MATCH ANCHOR (RAW-drive key, depth 0, s_query=s_write): MUST route (§1.2)."""
    c = measure_cell("RAWDRIVE", 0, None, contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                     fp_bins, seed, mem_contexts=None)
    return c


def exact_match_control(contexts):
    """The cross-context EXACT-MATCH control (§1.2, the genuine-invariance VOID gate).  Nearest-cosine on
    the RAW surface CODE (pure code space, no reservoir): stored codes = write-style surface, query = the
    DIFFERENT-style surface.  MUST FAIL (acc < XCTX_CONTROL_MAX): surface matching does not solve it, only
    identity matching can.  If it clears, the 'paraphrase' is jitter => the task is secretly exact-match."""
    correct = 0
    for c in contexts:
        keys = c["keys"]; s_write = c["s_write"]; q = c["q"]
        bank = np.array([_code_key(keys[p], s_write[p]) for p in range(c["R"])])   # stored WRITE-style codes
        qcode = _code_key(keys[q], c["s_query"])                                   # cross-context query code
        sims = np.array([fr._cos(qcode, bank[p]) for p in range(c["R"])])
        pred = int(c["vals"][int(np.argmax(sims))])
        correct += int(pred == c["target"])
    return {"acc": correct / len(contexts), "n": len(contexts)}


# ============================================================================
# REFERENCE LINES (§3) — L1 fingerprint FLOOR (F3_plm) + ID-ceiling, reproduced on the CROSS-CONTEXT task
# ============================================================================
def reference_lines_xctx(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed):
    """L1-fingerprint FLOOR = F3_plm (the ORIGINAL fr.fingerprint, the settled L1 histogram) on the cross-
    context task; ID-ceiling = fr.eval_flash_id_arm (the trivial dict).  The floor the L0 key must beat."""
    with use_l0key(_FR_ORIG_FINGERPRINT, ("F3_plm",), "F3_plm", n_settle, None, inject=True, seed=seed):
        raw = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                "F3_plm", beta_flash=None, target_key="target")
        sep = pattern_separation_xctx(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, "F3_plm",
                                      n_key_probe=24, seed=seed)
        idc = fr.eval_flash_id_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                   target_key="target")
    return {"l1_floor": {"acc": raw["acc"], "dprime": sep["dprime_S_over_Nz"],
                         "frac_margin_pos": raw["frac_margin_pos"]},
            "id_ceiling": {"acc": idc["acc"]}}


# ============================================================================
# ANTI-RIG (§6) — the paraphrase code seed is DISJOINT from the reservoir/basis seeds
# ============================================================================
def assert_codes_disjoint(measurement_seeds, reservoir_seeds):
    """The paraphrase transform (G_id, G_st, c_k, n_s) is drawn from CODE_SEED_XCTX, DISJOINT from and
    independent of rc.CODE_SEED (the reservoir/basis phase codes), the reservoir coupling seeds, and every
    measurement seed — so the MANIFOLD key reads through a coupling-derived basis INDEPENDENT of the
    identity subspace and can GENUINELY fail (not rigged to pass).  Mirrors dg.assert_learned_disjoint."""
    disjoint_from = set(measurement_seeds) | set(reservoir_seeds) | {rc.CODE_SEED}
    assert CODE_SEED_XCTX not in disjoint_from, (
        f"code seed {CODE_SEED_XCTX} overlaps a reservoir/basis/measurement seed {disjoint_from}")
    # structural: neither key source signature takes id/style/keys
    for fn in (fingerprint_l0, drive_phi):
        args = list(inspect.signature(fn).parameters)
        assert "keys" not in args and "ctx" not in args, f"{fn.__name__} signature leaks the task labels"
    return {"code_seed": CODE_SEED_XCTX, "reservoir_seeds": list(reservoir_seeds),
            "measurement_seeds": list(measurement_seeds), "rc_code_seed": rc.CODE_SEED, "disjoint": True}


# ============================================================================
# THE CROSS-CONTEXT ADJUDICATOR — frozen both-way tokens (§5)
# ============================================================================
def _routes(cell, floor_acc, fixedk_crit):
    return ((cell["acc"] - CHANCE) >= ABOVE_CHANCE
            and (cell["acc"] - floor_acc) >= BEAT_L1_MARGIN
            and cell["acc"] > fixedk_crit
            and (cell["interaction"] is None or cell["interaction"] > MEM_MATCHED_MARGIN)
            and cell.get("decay", 0.0) < PARTIAL_DECAY)


def _lifts(cell, floor_dp):
    return (cell["dprime"] - floor_dp) >= DPRIME_LIFT and cell["dprime"] > DPRIME_MIN


def adjudicate_xctx(cells, floor, anchor_acc, control_acc, id_ceiling_acc, fixedk_crit,
                    anticheat_pass=True):
    """cells = list of measured (source,depth,rank_k) cell dicts on the CROSS-CONTEXT task.  floor =
    {dprime, acc} (L1 fingerprint floor).  Frozen tokens (§5):
      VOID GATE first: A0 fails / anchor does NOT route (acc<ID_CEILING_MIN) / control ROUTES
                       (acc>=chance+ABOVE_CHANCE) => the wire or the task is mis-calibrated => abort, no token.
      L0-KEY-ROUTES-CROSS-CONTEXT : some L0 key (headline MANIFOLD; RAW reported) lifts d' AND routes AND
                                    memory-dissociated => the architecture WORKS, routing lives at L0.
                                    MANIFOLD wins => WORLD_I fix CONFIRMED; only RAW wins => weaker (flagged).
      L0-RAW-ONLY                 : the anchor routes (same surface) but NEITHER L0 key routes cross-context
                                    (both fail the lift/route), control failing => the invariance wall is
                                    FUNDAMENTAL even at L0 => a LEARNED invariant encoder is the frontier.
      PARTIAL                     : some L0 key lifts d' but does not close the routing gap; OR routes but
                                    decays / not-dissociated / capacity-limited."""
    floor_dp, floor_acc = floor["dprime"], floor["acc"]

    # ---- VOID gate (§5) ----
    void_reasons = []
    if not anticheat_pass:
        void_reasons.append("A0_anticheat_fail")
    if anchor_acc < ID_CEILING_MIN:
        void_reasons.append(f"anchor_does_not_route({anchor_acc:.3f}<{ID_CEILING_MIN})")
    if control_acc >= XCTX_CONTROL_MAX:
        void_reasons.append(f"exact_match_control_routes({control_acc:.3f}>={XCTX_CONTROL_MAX})")
    if void_reasons:
        return {"TOKEN": "VOID", "void_reasons": void_reasons, "winner_source": None,
                "floor": floor, "anchor_acc": anchor_acc, "control_acc": control_acc,
                "id_ceiling_acc": id_ceiling_acc}

    headline = [c for c in cells if c["headline"]]
    man = [c for c in headline if c["source"] == "MANIFOLD"]
    raw = [c for c in headline if c["source"] == "RAWDRIVE"]
    man_routes = [c for c in man if _routes(c, floor_acc, fixedk_crit) and _lifts(c, floor_dp)]
    raw_routes = [c for c in raw if _routes(c, floor_acc, fixedk_crit) and _lifts(c, floor_dp)]
    any_lift = [c for c in headline if _lifts(c, floor_dp)]
    # a cell that routes+lifts but is NOT dissociated, or decays => PARTIAL evidence
    partial_evidence = [c for c in headline
                        if _lifts(c, floor_dp)
                        and (c["acc"] - CHANCE) >= ABOVE_CHANCE
                        and not (_routes(c, floor_acc, fixedk_crit) and _lifts(c, floor_dp))]

    winner = None
    if man_routes:
        token = "L0-KEY-ROUTES-CROSS-CONTEXT"; winner = "MANIFOLD"
    elif raw_routes:
        token = "L0-KEY-ROUTES-CROSS-CONTEXT"; winner = "RAWDRIVE"     # weaker WORLD_I (flagged)
    elif any_lift or partial_evidence:
        token = "PARTIAL"
        winner = max(any_lift, key=lambda c: c["dprime"])["source"] if any_lift else None
    else:
        token = "L0-RAW-ONLY"                                          # anchor routes; nothing survives xctx

    def best(cells_):
        return max(cells_, key=lambda c: c["acc"]) if cells_ else None
    return {"TOKEN": token, "winner_source": winner, "void_reasons": [],
            "manifold_routes": bool(man_routes), "rawdrive_routes": bool(raw_routes),
            "any_lift_sources": sorted({c["source"] for c in any_lift}),
            "best_manifold": best(man), "best_rawdrive": best(raw),
            "floor": floor, "anchor_acc": anchor_acc, "control_acc": control_acc,
            "id_ceiling_acc": id_ceiling_acc, "fixedk_crit": fixedk_crit,
            "world_i_confirmed": bool(winner == "MANIFOLD"),
            "margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "BEAT_L1_MARGIN": BEAT_L1_MARGIN,
                        "DPRIME_MIN": DPRIME_MIN, "DPRIME_LIFT": DPRIME_LIFT,
                        "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN, "PARTIAL_DECAY": PARTIAL_DECAY,
                        "ID_CEILING_MIN": ID_CEILING_MIN, "XCTX_CONTROL_MAX": XCTX_CONTROL_MAX,
                        "STYLE_GAIN": STYLE_GAIN, "sigma_in": INPUT_NOISE_SIGMA},
            "ANTI_TRIVIALITY": "L0 key = lossy f(input STATE), never the id; cross-context = s_query!=s_write"}


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark × the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = make_xctx_contexts(1, seed=1)[0]
    with use_l0key(fingerprint_l0, ("MANIFOLD",), "MANIFOLD", D_L0, None, inject=True, seed=0):
        run_context_xctx(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        t0 = time.time(); nb = 2
        for _ in range(nb):
            run_context_xctx(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        sec_flash = (time.time() - t0) / nb
    n_phase, n_seed = 3, len(SEEDS_VERDICT)
    depths = (0, D_L0, ns // 2, ns)
    n_raw_cells = len(depths)                                   # RAW: depths only (rank irrelevant)
    n_man_cells = len(depths) * len(RANKS_VERDICT)             # MANIFOLD: depths × ranks
    ctx_total = 2 * N_HO_VERDICT                                # routing + mem-ctrl
    verbatim_runs = n_phase * n_seed * (n_raw_cells + n_man_cells) * ctx_total
    ref_runs = n_phase * n_seed * 2 * N_HO_VERDICT             # L1 floor + anchor
    total = (verbatim_runs + ref_runs) * sec_flash
    # OPTIMIZED single-pass: settle ONCE per context, read all depths+ranks+sources off the one trajectory.
    optimized = (n_phase * n_seed * ctx_total + ref_runs) * sec_flash
    return {"sec_per_flash_context_run": sec_flash, "verbatim_context_runs": int(verbatim_runs),
            "reference_context_runs": int(ref_runs), "N_INT": n_int, "n_depths": len(depths),
            "n_ranks": len(RANKS_VERDICT), "n_raw_cells": n_raw_cells, "n_man_cells": n_man_cells,
            "capacity_compliant": bool(R_BINDINGS <= math.floor(PHASOR_ALPHA_C * n_int)),
            "R_over_Pmax": float(R_BINDINGS / (PHASOR_ALPHA_C * n_int)),
            "projected_verbatim_hours": total / 3600.0,
            "projected_optimized_single_pass_hours": optimized / 3600.0,
            "note": "VERBATIM re-settles each (source,depth,rank) cell (headline, correctness-first). The "
                    "OPTIMIZED single-pass settles ONCE per context and reads ALL depths+ranks+BOTH sources "
                    "off the one recorded st._TRAJ (ca3_retrieve still VERBATIM) — identical numbers."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom; VERBATIM shape)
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
# SMOKE — the anti-triviality guard + the cross-context grid + arms (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, fpb = L_INT_SMOKE, N_SETTLE_SMOKE, FP_BINS_SMOKE
    depths = (0, D_L0, ns // 2, ns)
    ranks = RANKS_SMOKE
    print("=" * 108)
    print("THE L0/DRIVE-KEYED FLASH OVERLAY — CROSS-CONTEXT ROUTING PRE-TEST [SMOKE] — controlled swap on "
          "the KEY SOURCE; anti-triviality guard + the cross-context (d',acc) grid + arms (NOT a verdict)")
    print("=" * 108)
    out = {"mode": "smoke",
           "scale": {"L_INT": L, "N_SETTLE": ns, "FP_BINS": fpb, "K_CRIT": rc.K_CRIT,
                     "R_BINDINGS": R_BINDINGS, "sigma_in": INPUT_NOISE_SIGMA,
                     "STYLE_GAIN": STYLE_GAIN, "raw_code_dprime_pin": _RAW_CODE_DPRIME_PIN},
           "design": "CONTROLLED SWAP: reuse fr.ca3_retrieve + fr.eval_flash_arm + §11 + st.settle_n_depth "
                     "+ dg.encode_manifold VERBATIM; change ONLY (i) the task (paraphrase IDENTITY×STYLE "
                     "drive, s_query!=s_write) and (ii) the KEY SOURCE (RAWDRIVE vs MANIFOLD, on the L0 "
                     "side). Three fixed lines: L1 floor, ID-ceiling, exact-match anchor; a VOID control.",
           "key_sources": list(KEY_SOURCES), "key_primary": KEY_PRIMARY, "depths": list(depths),
           "ranks": [("full" if r is None else r) for r in ranks], "chance": CHANCE}

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER)      # smoke: 8 Fiedler modes
    meas_seed = 707

    # --- style-gain calibration report (§1.1 genuine-invariance pin) ---
    print(f"\n[cal] STYLE-GAIN calibration (control-gate PARAMOUNT; d' target [{RAW_DPRIME_LO},{RAW_DPRIME_HI}]): "
          f"gain={STYLE_GAIN:.4f} -> raw-code d'={_RAW_CODE_DPRIME_PIN:.3f} (in-band={_RAW_DPRIME_IN_BAND}); "
          f"calib control acc={_CONTROL_ACC_PIN:.3f} (<= {CHANCE + CONTROL_CALIB_MARGIN:.3f}, "
          f"gate {XCTX_CONTROL_MAX})  [genuine paraphrase, not jitter]")
    out["style_gain_calibration"] = {"gain": STYLE_GAIN, "raw_code_dprime": _RAW_CODE_DPRIME_PIN,
                                     "in_band": _RAW_DPRIME_IN_BAND, "band": [RAW_DPRIME_LO, RAW_DPRIME_HI],
                                     "calib_control_acc": _CONTROL_ACC_PIN,
                                     "calib_control_ceil": CHANCE + CONTROL_CALIB_MARGIN,
                                     "control_gate": XCTX_CONTROL_MAX}

    # --- S1. task content-addressed (rc anti-cheat VERBATIM; distinct-value binding intact) ---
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

    # --- reference lines (L1 floor + ID-ceiling on the cross-context task) + anchor + control ---
    print("\n[ref] REFERENCE LINES on the CROSS-CONTEXT task (L1 fingerprint floor + ID-ceiling), the "
          "same-surface EXACT-MATCH ANCHOR, and the cross-context EXACT-MATCH VOID control:")
    xctx_ho = make_xctx_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    anchor_ho = make_anchor_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    mem_ho = make_xctx_mem_contexts(N_HO_SMOKE, TASK_HO_SEED + 1, lag=wr.MEM_CTRL_LAG)
    ref = reference_lines_xctx(xctx_ho, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
    floor = {"dprime": ref["l1_floor"]["dprime"], "acc": ref["l1_floor"]["acc"]}
    anchor = measure_anchor(anchor_ho, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
    control = exact_match_control(xctx_ho)
    print(f"    L1-fingerprint FLOOR (F3_plm, xctx): acc={floor['acc']:.3f} d'={floor['dprime']:.2f}   |   "
          f"ID-ceiling acc={ref['id_ceiling']['acc']:.3f}")
    print(f"    EXACT-MATCH ANCHOR (same-surface RAW-drive): acc={anchor['acc']:.3f} d'={anchor['dprime']:.2f} "
          f"(must ROUTE >= {ID_CEILING_MIN})   |   cross-context VOID control: acc={control['acc']:.3f} "
          f"(must FAIL < {XCTX_CONTROL_MAX})")
    out["reference_lines"] = ref
    out["anchor"] = anchor
    out["exact_match_control"] = control

    # --- S2. ANTI-TRIVIALITY GUARD (paramount; §6) ---
    print("\n[S2] *** ANTI-TRIVIALITY GUARD *** — L0 key = f(input STATE), NEVER the id; cross-context "
          "GENUINE (s_query!=s_write); the exact-match control FAILS; anti-rig seed-disjoint:")
    # structural: neither key source signature takes id/style/keys; ca3_retrieve too
    fp_args = list(inspect.signature(fingerprint_l0).parameters)
    ca3_args = list(inspect.signature(fr.ca3_retrieve).parameters)
    structural_ok = ("keys" not in fp_args and "id" not in fp_args and "style" not in fp_args
                     and "keys" not in ca3_args and "id" not in ca3_args)
    # s_query != s_write on every query (the genuine cross-context clause)
    sq_ok = all(int(c["s_query"]) != int(c["s_write"][c["q"]]) for c in xctx_ho)
    # exact-match control FAILS (the VOID gate) — surface matching does not solve it
    control_fails = control["acc"] < XCTX_CONTROL_MAX
    # anti-rig: code seed disjoint from reservoir/basis/measurement seeds
    disj = assert_codes_disjoint([meas_seed, TASK_TRAIN_SEED, TASK_HO_SEED], [101, 102, 103])
    # per-source in-code guard (Nz>0 at the read depth, collisions, key != one-hot id) via fr.anti_triviality
    src_guards = {}
    onehot_ok = True
    for src in KEY_SOURCES:
        d_read = 0 if src == "RAWDRIVE" else D_L0
        rk = None if src == "RAWDRIVE" else HEADLINE_MIN_RANK
        old_ps = fr.pattern_separation
        fr.pattern_separation = pattern_separation_xctx        # cross-style Nz inside the guard
        try:
            with use_l0key(fingerprint_l0, (src,), src, d_read, rk, inject=True, seed=meas_seed):
                g = fr.anti_triviality_guard(Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, fam=src)
        finally:
            fr.pattern_separation = old_ps
        src_guards[src] = {"passed": bool(g["passed"]), "Nz": g["separation"]["intra_key_noise_Nz"],
                           "collisions": bool(g["collisions_exist"]), "not_onehot": bool(g["fp_not_onehot_id"]),
                           "fp_dim": g["fp_dim"], "structural": bool(g["structural_theta_only"])}
        onehot_ok = onehot_ok and g["fp_not_onehot_id"]
        print(f"    {src:9s}(d={d_read},rank={rk}): θ-only={g['structural_theta_only']} "
              f"Nz>0={g['intra_key_noise_positive']} (Nz={g['separation']['intra_key_noise_Nz']:.4f}) "
              f"collisions={g['collisions_exist']} not-onehot={g['fp_not_onehot_id']} (dim {g['fp_dim']}) "
              f"-> {'PASS' if g['passed'] else 'FAIL'}")
    guard_pass = bool(structural_ok and sq_ok and control_fails and disj["disjoint"] and onehot_ok
                      and all(src_guards[s]["passed"] for s in KEY_SOURCES))
    print(f"    structural={structural_ok}  s_query!=s_write={sq_ok}  control-FAILS={control_fails} "
          f"({control['acc']:.3f}<{XCTX_CONTROL_MAX})  anti-rig-disjoint={disj['disjoint']}  "
          f"fp!=onehot={onehot_ok}")
    print(f"    -> ANTI-TRIVIALITY GUARD: {'PASS' if guard_pass else '*** FAIL — VOID ***'}")
    out["s2_anti_triviality_guard"] = {"structural": structural_ok, "s_query_ne_s_write": sq_ok,
                                       "control_fails": control_fails, "anti_rig_disjoint": disj,
                                       "per_source": src_guards, "fp_not_onehot": onehot_ok,
                                       "pass": guard_pass}

    # --- S3. reference lines reproduce (L1 floor ~chance/d'~1, ID-ceiling 1.0, anchor routes) ---
    id_live = ref["id_ceiling"]["acc"] >= ID_CEILING_MIN
    anchor_routes = anchor["acc"] >= ID_CEILING_MIN
    s3_ok = bool(id_live and anchor_routes and control_fails)
    print(f"\n[S3] REFERENCE LINES reproduce: ID-ceiling-live={id_live} anchor-routes={anchor_routes} "
          f"control-fails={control_fails} -> {'PASS' if s3_ok else 'CHECK'}")
    out["s3_reference_lines"] = {"id_ceiling_live": id_live, "anchor_routes": anchor_routes,
                                 "control_fails": control_fails, "pass": s3_ok}

    # --- the MANIFOLD key is a real function of the drive manifold (not constant, not the id) ---
    with use_l0key(fingerprint_l0, ("MANIFOLD",), "MANIFOLD", D_L0, None, inject=False, seed=1):
        thA = rc._fixed_init(n_tot, ev.FREE_IDX); thA[rc.KEY_SLC] = drive_phi(0, 0)
        thA = ev.settle_n(Wc, thA, 0.0, None, ns); kA = fingerprint_l0(thA, "MANIFOLD", int_idx, out_idx, L, fpb, evecs)
        thB = rc._fixed_init(n_tot, ev.FREE_IDX); thB[rc.KEY_SLC] = drive_phi(5, 3)
        thB = ev.settle_n(Wc, thB, 0.0, None, ns); kB = fingerprint_l0(thB, "MANIFOLD", int_idx, out_idx, L, fpb, evecs)
    manifold_is_fn = bool(np.any(np.abs(kA - kB) > 1e-9) and len(kA) != rc.N_KEY_CLASSES)
    print(f"    MANIFOLD key is a real fn of the drive manifold (varies with θ, dim {len(kA)}!=id-dim "
          f"{rc.N_KEY_CLASSES}): {manifold_is_fn}")
    out["manifold_is_drive_fn"] = manifold_is_fn

    # --- S4. THE CROSS-CONTEXT DELIVERABLE (the KEY numbers) ---
    print("\n[S4] *** THE CROSS-CONTEXT GRID (the KEY deliverable) *** (d', acc, interaction) vs depth×rank, "
          "RAWDRIVE vs MANIFOLD, against the L1 floor:")
    print(f"      floor(L1,F3): d'={floor['dprime']:.2f} acc={floor['acc']:.3f}   "
          f"anchor(RAW same-surface): acc={anchor['acc']:.3f}   control(xctx surface): acc={control['acc']:.3f}")
    cells = []
    # RAWDRIVE: depth ladder (rank irrelevant)
    print("      RAWDRIVE (rank n/a):")
    for d in depths:
        c = measure_cell("RAWDRIVE", d, None, xctx_ho, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                         seed=meas_seed, mem_contexts=mem_ho)
        cells.append(c)
        print(f"        d={d:>3}: d'={c['dprime']:6.3f} acc={c['acc']:.3f} "
              f"inter={c['interaction']:+.3f} Nz={c['intra_key_noise_Nz']:.4f}")
    # MANIFOLD: depth ladder × rank sweep
    print("      MANIFOLD (depth × rank_k):")
    for d in depths:
        for rk in ranks:
            c = measure_cell("MANIFOLD", d, rk, xctx_ho, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                             seed=meas_seed, mem_contexts=mem_ho)
            cells.append(c)
            tag = "full" if rk is None else str(rk)
            hl = "H" if c["headline"] else "d"     # H=headline (2*rank>=R), d=diagnostic (capacity-limited)
            print(f"        d={d:>3} rank={tag:>4}[{hl}]: d'={c['dprime']:6.3f} acc={c['acc']:.3f} "
                  f"inter={c['interaction']:+.3f} Nz={c['intra_key_noise_Nz']:.4f}")
    out["s4_cross_context_grid"] = cells

    # --- fixed-K in-medium anchor (A≡0; ≈chance) ---
    fixedk = fr.eval_fixedk_baseline(rc.make_contexts(200, seed=TASK_TRAIN_SEED), xctx_ho, Wc, L, ns,
                                     int_idx, out_idx, n_tot, evecs, fpb, target_key="target")
    print(f"\n[arms] FIXED-K in-medium (A≡0) acc={fixedk['best_structured']:.3f} ({fixedk['best_family']}) "
          f"(≈chance {CHANCE:.3f})")
    out["fixedk"] = fixedk

    # --- S5. the cross-context adjudicator fires correctly on synthetic grids ---
    print("\n[S5] CROSS-CONTEXT ADJUDICATOR on synthetic grids (does the token logic fire correctly?):")
    floor_syn = {"dprime": 1.0, "acc": 0.09}

    def cell(src, dp, ac, rk=None, inter=0.6, decay=0.0):
        return {"source": src, "depth": D_L0, "rank_k": rk, "dprime": dp, "acc": ac, "interaction": inter,
                "decay": decay, "headline": bool(rk is None or rk >= HEADLINE_MIN_RANK)}
    # T1: MANIFOLD lifts+routes+dissoc, RAW fails, anchor routes, control fails => L0-KEY-ROUTES (MANIFOLD)
    g1 = [cell("RAWDRIVE", 1.05, 0.12), cell("MANIFOLD", 2.6, 0.82, rk=8), cell("MANIFOLD", 1.1, 0.11, rk=4)]
    t1 = adjudicate_xctx(g1, floor_syn, anchor_acc=1.0, control_acc=0.10, id_ceiling_acc=1.0,
                         fixedk_crit=0.15, anticheat_pass=True)
    # T2: anchor routes, both L0 collapse cross-context, control fails => L0-RAW-ONLY
    g2 = [cell("RAWDRIVE", 1.02, 0.10), cell("MANIFOLD", 1.05, 0.11, rk=8)]
    t2 = adjudicate_xctx(g2, floor_syn, anchor_acc=1.0, control_acc=0.10, id_ceiling_acc=1.0,
                         fixedk_crit=0.15, anticheat_pass=True)
    # T3: MANIFOLD lifts d' but does NOT route => PARTIAL
    g3 = [cell("RAWDRIVE", 1.03, 0.10), cell("MANIFOLD", 1.9, 0.13, rk=8)]
    t3 = adjudicate_xctx(g3, floor_syn, anchor_acc=1.0, control_acc=0.10, id_ceiling_acc=1.0,
                         fixedk_crit=0.15, anticheat_pass=True)
    # T4: the exact-match control ROUTES (task secretly exact-match) => VOID
    g4 = [cell("RAWDRIVE", 2.0, 0.80), cell("MANIFOLD", 2.5, 0.85, rk=8)]
    t4 = adjudicate_xctx(g4, floor_syn, anchor_acc=1.0, control_acc=0.60, id_ceiling_acc=1.0,
                         fixedk_crit=0.15, anticheat_pass=True)
    # T5: MANIFOLD routes but NOT dissociated (interaction below margin) => PARTIAL
    g5 = [cell("RAWDRIVE", 1.02, 0.10), cell("MANIFOLD", 2.6, 0.82, rk=8, inter=0.05)]
    t5 = adjudicate_xctx(g5, floor_syn, anchor_acc=1.0, control_acc=0.10, id_ceiling_acc=1.0,
                         fixedk_crit=0.15, anticheat_pass=True)
    print(f"    T1 manifold-lifts+routes+dissoc -> {t1['TOKEN']:28s}(win={t1['winner_source']}) "
          f"expect L0-KEY-ROUTES-CROSS-CONTEXT (MANIFOLD)")
    print(f"    T2 anchor-routes both-L0-collapse-> {t2['TOKEN']:28s} expect L0-RAW-ONLY")
    print(f"    T3 lifts-d'-but-no-route         -> {t3['TOKEN']:28s} expect PARTIAL")
    print(f"    T4 exact-match-control-routes    -> {t4['TOKEN']:28s} expect VOID")
    print(f"    T5 routes-but-not-dissociated    -> {t5['TOKEN']:28s} expect PARTIAL")
    adj_ok = (t1["TOKEN"] == "L0-KEY-ROUTES-CROSS-CONTEXT" and t1["winner_source"] == "MANIFOLD"
              and t2["TOKEN"] == "L0-RAW-ONLY" and t3["TOKEN"] == "PARTIAL"
              and t4["TOKEN"] == "VOID" and t5["TOKEN"] == "PARTIAL")
    out["s5_adjudicator"] = {"T1": t1["TOKEN"], "T1_win": t1["winner_source"], "T2": t2["TOKEN"],
                             "T3": t3["TOKEN"], "T4": t4["TOKEN"], "T5": t5["TOKEN"], "pass": bool(adj_ok)}
    print(f"    -> adjudicator fires correctly (all 5 synthetic tokens): {'PASS' if adj_ok else 'FAIL'}")

    # --- live adjudication on the tiny smoke grid (NOT a verdict, eyeball only) ---
    live = adjudicate_xctx(cells, floor, anchor["acc"], control["acc"], ref["id_ceiling"]["acc"],
                           fixedk["best_structured"], anticheat_pass=True)
    out["live_smoke_adjudication_NONVERDICT"] = {"TOKEN": live["TOKEN"], "winner": live["winner_source"],
                                                 "void_reasons": live["void_reasons"]}
    print(f"    [tiny-smoke live token, NOT a verdict]: {live['TOKEN']} (winner={live['winner_source']}, "
          f"void={live['void_reasons']})")

    # --- E. capacity + runtime projection ---
    print("\n[E] CAPACITY + RUNTIME PROJECTION (micro-benchmark × frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    N_INT={proj['N_INT']} capacity_compliant={proj['capacity_compliant']} "
          f"(R/Pmax={proj['R_over_Pmax']:.2f}); sec/flash-context(L={L_INT_VERDICT})="
          f"{proj['sec_per_flash_context_run']:.3e}  verbatim runs={proj['verbatim_context_runs']:.2e} "
          f"=> ~{proj['projected_verbatim_hours']:.2f} h; OPTIMIZED single-pass => "
          f"~{proj['projected_optimized_single_pass_hours']:.2f} h")

    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    out["verdict_launch_command"] = ("cd foundation/experiments/ep_kuramoto && "
                                     "python3 -u l0_keyed_router.py --run --confirm-verdict")
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(s1_ok and guard_pass and s3_ok and manifold_is_fn and adj_ok
                      and proj["capacity_compliant"])
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 108)
    print(f"SMOKE SUMMARY: content-addressed={s1_ok} ANTI-TRIVIALITY-GUARD={guard_pass} "
          f"reference-lines={s3_ok} manifold-is-fn={manifold_is_fn} adjudicator={adj_ok} "
          f"capacity-compliant={proj['capacity_compliant']}  =>  {'ALL PASS' if smoke_pass else 'CHECK'}")
    best_man = max((c for c in cells if c["source"] == "MANIFOLD" and c["headline"]),
                   key=lambda c: c["acc"], default=None)
    best_raw = max((c for c in cells if c["source"] == "RAWDRIVE"), key=lambda c: c["acc"], default=None)
    print(f"KEY DELIVERABLE (best headline cell): "
          f"MANIFOLD d'={best_man['dprime']:.2f}/acc={best_man['acc']:.3f} (d={best_man['depth']},"
          f"rank={'full' if best_man['rank_k'] is None else best_man['rank_k']})  |  "
          f"RAWDRIVE d'={best_raw['dprime']:.2f}/acc={best_raw['acc']:.3f}  |  "
          f"L1 floor acc={floor['acc']:.3f}  anchor acc={anchor['acc']:.3f}  control acc={control['acc']:.3f}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed.")
    print("=" * 108)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "l0_keyed_router_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid (§5, §8): 3 phases × seeds × 2 sources × depths × ranks
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, fpb = L_INT_VERDICT, N_SETTLE_VERDICT, FP_BINS_VERDICT
    depths = (0, D_L0, ns // 2, ns)
    ranks = RANKS_VERDICT
    print("=" * 108)
    print("THE L0/DRIVE-KEYED FLASH OVERLAY — CROSS-CONTEXT ROUTING PRE-TEST [VERDICT] — the frozen grid")
    print("=" * 108)

    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a shortcut leaked OR memory-only did not fail. NO rows.")

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    assert_codes_disjoint([TASK_TRAIN_SEED, TASK_HO_SEED] + list(SEEDS_VERDICT), list(SEEDS_VERDICT))
    xctx_ho = make_xctx_contexts(N_HO_VERDICT, TASK_HO_SEED)
    anchor_ho = make_anchor_contexts(N_HO_VERDICT, TASK_HO_SEED)
    mem_ho = make_xctx_mem_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=wr.MEM_CTRL_LAG_VERDICT)

    results = {"mode": "verdict", "anticheat_battery": battery, "depths": list(depths),
               "ranks": [("full" if r is None else r) for r in ranks],
               "style_gain": STYLE_GAIN, "raw_code_dprime_pin": _RAW_CODE_DPRIME_PIN,
               "per_seed": {}, "phase": {}}
    for name, K in rc.OP_POINTS:
        results["phase"][name] = [rc.operating_point_certificate(K, L, seed=sd,
                                  n_record=rc.CERT_NREC_VERDICT, n_anneal=rc.CERT_ANNEAL_VERDICT)
                                  for sd in SEEDS_VERDICT]

    per_seed = {}
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        for name, K in rc.OP_POINTS:
            W = rc.make_reservoir(sd, K, L)
            ref = reference_lines_xctx(xctx_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=sd + 7000)
            anchor = measure_anchor(anchor_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=sd + 7000)
            control = exact_match_control(xctx_ho)
            fixedk = fr.eval_fixedk_baseline(rc.make_contexts(4000, TASK_TRAIN_SEED), xctx_ho, W, L, ns,
                                             int_idx, out_idx, n_tot, evecs, fpb, target_key="target")
            cells = []
            for d in depths:
                cells.append(measure_cell("RAWDRIVE", d, None, xctx_ho, W, L, ns, int_idx, out_idx, n_tot,
                                          evecs, fpb, seed=sd + 7000, mem_contexts=mem_ho))
                for rk in ranks:
                    cells.append(measure_cell("MANIFOLD", d, rk, xctx_ho, W, L, ns, int_idx, out_idx, n_tot,
                                              evecs, fpb, seed=sd + 7000, mem_contexts=mem_ho))
            per_seed[sd][name] = {"reference": ref, "anchor": anchor, "control": control, "fixedk": fixedk,
                                  "cells": cells}
            best_man = max((c for c in cells if c["source"] == "MANIFOLD" and c["headline"]),
                           key=lambda c: c["acc"])
            print(f"  seed{sd} {name:11s}: L1floor d'={ref['l1_floor']['dprime']:.2f}/acc="
                  f"{ref['l1_floor']['acc']:.3f} anchor={anchor['acc']:.3f} control={control['acc']:.3f} "
                  f"MANIFOLD-best d'={best_man['dprime']:.2f}/acc={best_man['acc']:.3f}")
    results["per_seed"] = per_seed

    # aggregate at criticality (mean over seeds), per (source,depth,rank) cell
    def mean_over_seeds(getter):
        return float(np.mean([getter(per_seed[sd]["critical"]) for sd in per_seed]))

    def cell_key(c):
        return (c["source"], c["depth"], c["rank_k"])
    templ = per_seed[SEEDS_VERDICT[0]]["critical"]["cells"]
    cells_agg = []
    for i, c0 in enumerate(templ):
        agg = {"source": c0["source"], "depth": c0["depth"], "rank_k": c0["rank_k"],
               "headline": c0["headline"]}
        for m in ("acc", "dprime", "interaction", "decay"):
            agg[m] = mean_over_seeds(lambda x, i=i, m=m: x["cells"][i][m])
        cells_agg.append(agg)
    floor = {"dprime": mean_over_seeds(lambda x: x["reference"]["l1_floor"]["dprime"]),
             "acc": mean_over_seeds(lambda x: x["reference"]["l1_floor"]["acc"])}
    anchor_acc = mean_over_seeds(lambda x: x["anchor"]["acc"])
    control_acc = mean_over_seeds(lambda x: x["control"]["acc"])
    id_ceiling = mean_over_seeds(lambda x: x["reference"]["id_ceiling"]["acc"])
    fixedk_crit = mean_over_seeds(lambda x: x["fixedk"]["best_structured"])

    verdict = adjudicate_xctx(cells_agg, floor, anchor_acc, control_acc, id_ceiling, fixedk_crit,
                              anticheat_pass=battery_pass)
    results["VERDICT"] = verdict
    results["cells_critical"] = cells_agg
    results["floor_critical"] = floor
    results["anchor_acc_critical"] = anchor_acc
    results["control_acc_critical"] = control_acc
    results["id_ceiling_critical"] = id_ceiling
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 108)
    print("FROZEN VERDICT  —  ", verdict["TOKEN"], f"(winner={verdict['winner_source']})")
    print(f"  L1 floor d'={floor['dprime']:.2f}/acc={floor['acc']:.3f}  anchor={anchor_acc:.3f}  "
          f"control={control_acc:.3f}  ID-ceiling={id_ceiling:.3f}  world_i_confirmed="
          f"{verdict.get('world_i_confirmed')}")
    print("=" * 108)
    with open(os.path.join(_HERE, "l0_keyed_router_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guard + cross-context grid (fast); NOT verdict")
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
