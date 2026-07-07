#!/usr/bin/env python3
"""
THE DENTATE-GYRUS KEY-ENCODER ROUTING PRE-TEST — a CONTROLLED SWAP on the PROVEN Flash wire.

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until docs/DG_KEY_ENCODER_PREREG_2026-07-06.md
is git-committed clean).  Implements that prereg (frozen §1-§6).

------------------------------------------------------------------------------------------------
WHERE THIS SITS (the Flash verdict FLASH-ROUTES-BUT-TRIVIAL, commit 5293052, froze TWO reference lines):
  • ID-keyed CEILING  = 1.000 every cell  — THE WIRE WORKS (a dedicated content-addressable overlay,
    given clean keys, routes perfectly; the architecture lattice=medium + Flash=wire is SOUND).
  • raw-fingerprint FLOOR = 0.088 at criticality (< chance 0.125), d'≈1.0 every cell — the substrate's
    RAW readout fingerprints (histogram/PLM/winding/field) do NOT separate keys across contexts
    (inter-key separation ≈ intra-key noise = no margin).
  DIAGNOSIS (= WORLD_I + LM-05 invariance tension): content-routing needs a key INVARIANT-across-context
  yet DISCRIMINATIVE-across-keys; LM-05's 1.000 was SELF-retrieval (trivially invariant); the raw
  fingerprint collapses cross-context (d'→1).  The coupling MANIFOLD holds the invariant meaning; the
  histogram KEY discards it.

THE NAMED MISSING ORGAN (this build): a learned/structured PATTERN-SEPARATION KEY-ENCODER — the dentate
gyrus — mapping substrate STATE θ -> a context-invariant, separable key.  THE EXPERIMENT IS A CONTROLLED
SWAP: reuse flash_routing.py's ca3_retrieve + the whole task/anti-cheat/dissociation/capacity pipeline
VERBATIM (import-and-rebind fr.fingerprint — the wire resolves it as a module global at call time; NO
wire function is edited); change ONLY the key-encoder; measure whether d' climbs off the ~1.0 floor and
the routing gap closes.  The ID-ceiling (1.000) and the raw-fp floor (0.088, d'≈1.0) are the two FIXED
reference lines already measured — this test asks where the DG-encoded key LANDS between them.

THE THREE KEY-ENCODER FAMILIES (prereg §2 — each a candidate for the missing organ):
  (a) DG-PROXY  [structured, UNLEARNED]: expand (random high-dim proj of the FAILING F3 PLM fingerprint)
      + sparsify (k-winners-take-all) + optional binarize + orthogonalise — the textbook DG computation.
      Cheapest test: does EXPAND+SPARSIFY alone decorrelate near-collisions and lift d'?
  (b) MANIFOLD-KEY [the WORLD_I lead]: key = the coupling-MANIFOLD POSITION (continuous projection of
      e^{iθ} onto the low graph-Laplacian / Fiedler soft modes) not the surface histogram — tests
      whether invariance is a WRONG-READOUT problem (manifold not histogram), the WORLD_I diagnosis.
  (c) LEARNED-SEPARATION [the supervised UPPER BOUND]: a tiny learned (Fisher-LDA) map pulling same-key
      fingerprints together / pushing different-key apart — the ceiling for "is the info EVEN THERE to
      be separated".  If even this can't lift d' off the floor => the invariant info is NOT in the state.

*** THE ANTI-TRIVIALITY GUARD (PARAMOUNT — inherited VERBATIM from fr, extended for the learned map) ***
  The DG key MUST be a function of the substrate STATE θ, NEVER the ground-truth key ID.  Structural
  (encoder + ca3_retrieve see only θ), intra-key noise>0, collisions exist, key != one-hot(id); AND the
  LEARNED map W is fit on a DISJOINT seed + fixed at test + never sees the test ID (assert_learned_disjoint).

Run:  python3 dg_key_encoder.py            # SMOKE (default): guard + d' deliverable + arms (NOT a verdict)
      python3 dg_key_encoder.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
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

import flash_routing as fr          # THE PROVEN WIRE (ca3_retrieve + task/anti-cheat/dissociation/capacity)

rc = fr.rc                          # routing_check  (task + reservoir + anti-cheat)  VERBATIM
wr = fr.wr                          # winding_readout_proto  (base readouts F3/manifold modes) VERBATIM
ev = fr.ev                          # ep_vehicle  (T=0 settle machinery that PRODUCES θ) VERBATIM

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
PREREG = "docs/DG_KEY_ENCODER_PREREG_2026-07-06.md"

# ============================================================================
# SCALES  (inherited from fr VERBATIM — the controlled swap holds every scale fixed)
# ============================================================================
L_INT_SMOKE = fr.L_INT_SMOKE            # 6  (N_INT=36; machinery only)
N_SETTLE_SMOKE = fr.N_SETTLE_SMOKE      # 30
FP_BINS_SMOKE = fr.FP_BINS_SMOKE        # 32
N_TRAIN_SMOKE = fr.N_TRAIN_SMOKE        # 200
N_HO_SMOKE = fr.N_HO_SMOKE              # 120

L_INT_VERDICT = fr.L_INT_VERDICT        # 15 (N_INT=225, capacity-compliant floor(0.038*225)=8>=R=8)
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
# THE DG KEY-ENCODER FAMILIES + PINNED PARAMS (prereg §2, §6)
# ============================================================================
DG_FAMILIES = ("DGPROXY", "MANIFOLD", "LEARNED")
DG_PRIMARY = "MANIFOLD"                 # the WORLD_I lead is the headline candidate

# (a) DG-PROXY: expand + sparsify + (optional) binarize on the FAILING F3 PLM fingerprint
DGPROXY_M = 2048                        # expansion dim (>> dim(b)); DG granule-cell overcompleteness
DGPROXY_KWTA_FRAC = 0.05               # k-winners-take-all sparsity (DG sparse code ~5%)
DGPROXY_BINARIZE = False               # winners -> 1 (optional; swept in verdict)
DGPROXY_SEED = 4242                    # FIXED random expansion R (=> pure function of θ)

# (b) MANIFOLD-KEY: continuous projection of e^{iθ} onto the low Laplacian (Fiedler) soft modes
MANIFOLD_RANK_K = None                 # None = all fiedler modes; verdict sweeps rank-k truncation
MANIFOLD_MEAN_CENTER = True            # subtract per-key mode mean (WORLD_I rank-k removes shared suffix)

# (c) LEARNED-SEPARATION: Fisher-LDA fit on the base fingerprint over a DISJOINT labelled probe
LEARNED_FIT_SEED = 919191              # DISJOINT from every measurement seed (anti-triviality §1.1.5)
LEARNED_FIT_CLASSES_SMOKE = 12
LEARNED_FIT_CTX_SMOKE = 3
LEARNED_FIT_CLASSES_VERDICT = rc.N_KEY_CLASSES
LEARNED_FIT_CTX_VERDICT = 6
LEARNED_LDA_REG = 1e-3                 # shrinkage on S_w (numerical)

# ============================================================================
# ADJUDICATION MARGINS  (PINNED — prereg §6)
# ============================================================================
ABOVE_CHANCE = fr.ABOVE_CHANCE         # 0.10  min (acc − chance)
ROUTE_LIFT = 0.10                      # min (acc − raw_floor_acc) to count as closing the routing gap
DPRIME_MIN = fr.DPRIME_MIN             # 1.0
DPRIME_LIFT = 0.5                      # min (d' − d'_floor) to count as a DECISIVE separation lift
MEM_MATCHED_MARGIN = fr.MEM_MATCHED_MARGIN   # chance+0.10 (dissociation)
PARTIAL_DECAY = fr.PARTIAL_DECAY       # 0.15
ID_CEILING_MIN = fr.ID_CEILING_MIN     # 0.90

# Module-global learned-map state (set by fit_learned_encoder; read by the encoder at call time).
_LEARNED_W = None
_LEARNED_FIT_SEED = None
_LEARNED_BASE_DIM = None


# ============================================================================
# THE ENCODERS — each a PURE FUNCTION OF θ (+ fixed params).  Anti-triviality: NO id/keys arg.
# ----------------------------------------------------------------------------
# Base readouts are reused VERBATIM from wr (fr.wr): the FAILING F3 PLM histogram (the 0.088 floor) for
# DG-PROXY + LEARNED (expand / separate the very thing that failed); the coupling-manifold modes for the
# MANIFOLD-KEY.  These functions are the ONLY new code; the wire is untouched.
# ============================================================================
_DGPROXY_R_CACHE = {}


def _dgproxy_expansion(base_dim):
    """FIXED random Gaussian expansion R: base_dim -> DGPROXY_M (seed-pinned => deterministic => f(θ))."""
    key = (base_dim, DGPROXY_M, DGPROXY_SEED)
    if key not in _DGPROXY_R_CACHE:
        rng = np.random.default_rng(DGPROXY_SEED)
        _DGPROXY_R_CACHE[key] = rng.normal(0.0, math.sqrt(1.0 / base_dim), size=(DGPROXY_M, base_dim))
    return _DGPROXY_R_CACHE[key]


def _kwta(h, frac):
    """k-winners-take-all: keep the top-k activations, zero the rest (the DG sparse code)."""
    M = h.shape[0]
    k = max(1, int(round(frac * M)))
    if k >= M:
        return h
    thresh = np.partition(h, M - k)[M - k]      # k-th largest value
    out = np.where(h >= thresh, h, 0.0)
    return out


def encode_dgproxy(theta, int_idx, out_idx, L_int, fp_bins):
    """(a) DG-PROXY: expand(F3 PLM fingerprint) -> relu -> kWTA -> (binarize) -> L2.  UNLEARNED."""
    b = wr.feat_plm_fingerprint(theta, int_idx, out_idx, fp_bins)   # the FAILING 0.088-floor fingerprint
    R = _dgproxy_expansion(b.shape[0])
    h = np.maximum(0.0, R @ b)                                      # expansion + relu (granule cells)
    h = _kwta(h, DGPROXY_KWTA_FRAC)                                 # sparsification (pattern separation)
    if DGPROXY_BINARIZE:
        h = (h > 0.0).astype(float)
    n = np.linalg.norm(h)
    return h / n if n > 1e-12 else h


def encode_manifold(theta, int_idx, L_int, evecs, rank_k=MANIFOLD_RANK_K):
    """(b) MANIFOLD-KEY: project e^{iθ_int} onto the low graph-Laplacian (Fiedler) soft modes = the
    coupling-derived coordinates (the substrate analogue of WORLD_I's coupling-manifold position); key =
    [Re z, Im z], optional rank-k truncation + mean-centre.  CONTINUOUS readout, NOT a histogram."""
    if evecs is None:                                              # defensive (verdict/smoke always pass)
        evecs = wr._torus_laplacian_low_evecs(L_int, wr.N_FIEDLER)
    U = evecs if rank_k is None else evecs[:, :rank_k]
    z = np.exp(1j * theta[int_idx]) @ U                            # complex coupling-manifold coordinates
    key = np.concatenate([z.real, z.imag])
    if MANIFOLD_MEAN_CENTER:
        key = key - key.mean()
    n = np.linalg.norm(key)
    return key / n if n > 1e-12 else key


def encode_learned(theta, int_idx, out_idx, L_int, fp_bins):
    """(c) LEARNED-SEPARATION: fixed Fisher-LDA map W (fit on a DISJOINT labelled probe) applied to the
    F3 PLM base fingerprint -> L2.  The supervised UPPER BOUND on separating THIS fingerprint.  W is set
    by fit_learned_encoder BEFORE any measurement; at call time this is a pure function of θ (no label)."""
    if _LEARNED_W is None:
        raise RuntimeError("LEARNED encoder used before fit_learned_encoder() — call it first.")
    b = wr.feat_plm_fingerprint(theta, int_idx, out_idx, fp_bins)
    key = _LEARNED_W.T @ b
    n = np.linalg.norm(key)
    return key / n if n > 1e-12 else key


def fingerprint_dg(theta, family, int_idx, out_idx, L_int, fp_bins, evecs=None):
    """THE SWAP TARGET — same signature as fr.fingerprint (theta first, NO id/keys).  Dispatches to the
    DG encoder for `family`.  Rebound onto fr.fingerprint by use_encoder(); the wire resolves it as a
    module global at call time, so the ENTIRE pipeline (run_context_flash / ca3_retrieve / eval_flash_arm
    / pattern_separation / anti_triviality_guard) runs VERBATIM with ONLY the key-encoder changed."""
    if family == "DGPROXY":
        return encode_dgproxy(theta, int_idx, out_idx, L_int, fp_bins)
    if family == "MANIFOLD":
        return encode_manifold(theta, int_idx, L_int, evecs)
    if family == "LEARNED":
        return encode_learned(theta, int_idx, out_idx, L_int, fp_bins)
    raise ValueError(f"unknown DG family {family}")


@contextlib.contextmanager
def use_encoder(families, primary):
    """Rebind ONLY the key-encoder (fr.fingerprint) + the family list the wire iterates.  NO wire code is
    edited — this is the controlled swap.  Restores the originals on exit."""
    old_fp, old_fam, old_prim = fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY
    fr.fingerprint = fingerprint_dg
    fr.FP_FAMILIES = tuple(families)
    fr.FP_PRIMARY = primary
    try:
        yield
    finally:
        fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY = old_fp, old_fam, old_prim


# ============================================================================
# LEARNED-SEPARATION FIT (the supervised upper bound) — Fisher LDA on a DISJOINT labelled probe
# ----------------------------------------------------------------------------
# For each of many key classes, drive the class into the reservoir from several INDEPENDENT random
# distractor contexts (the cross-context noise the routing must survive; mirrors fr.pattern_separation's
# probe VERBATIM in spirit) and record the F3 PLM base fingerprint + its class label.  Fit multiclass
# LDA: W = top eigvecs of pinv(S_w+reg) @ S_b.  ANTI-TRIVIALITY: seed is DISJOINT; W is fixed at test.
# ============================================================================
def _collect_labeled_base(W, L_int, n_settle, int_idx, out_idx, n_tot, fp_bins, n_classes, n_ctx, seed):
    free_idx = ev.FREE_IDX
    rng = np.random.default_rng(seed)
    classes = rng.choice(rc.N_KEY_CLASSES, size=min(n_classes, rc.N_KEY_CLASSES), replace=False)
    X, y = [], []
    for k in classes:
        for _ in range(n_ctx):
            distractors = rng.choice([x for x in range(rc.N_KEY_CLASSES) if x != k],
                                     size=R_BINDINGS - 1, replace=False)
            th = rc._fixed_init(n_tot, free_idx)
            for kk in distractors:
                th[rc.KEY_SLC] = rc.PHI_KEY[int(kk)]
                th[rc.VAL_SLC] = rc.PHI_VAL[int(rng.integers(rc.N_VAL_CLASSES))]
                th = ev.settle_n(W, th, 0.0, None, n_settle)
            th[rc.KEY_SLC] = rc.PHI_KEY[int(k)]
            th[rc.VAL_SLC] = rc.QUERY_CODE
            th_key = ev.settle_n(W, th, 0.0, None, n_settle)
            X.append(wr.feat_plm_fingerprint(th_key, int_idx, out_idx, fp_bins))
            y.append(int(k))
    return np.array(X), np.array(y)


def fit_learned_encoder(W, L_int, n_settle, int_idx, out_idx, n_tot, fp_bins,
                        n_classes, n_ctx, seed=LEARNED_FIT_SEED):
    """Fit the Fisher-LDA separation map on a DISJOINT probe; store W globally.  Returns fit metadata."""
    global _LEARNED_W, _LEARNED_FIT_SEED, _LEARNED_BASE_DIM
    X, y = _collect_labeled_base(W, L_int, n_settle, int_idx, out_idx, n_tot, fp_bins,
                                 n_classes, n_ctx, seed)
    d = X.shape[1]
    mu = X.mean(axis=0)
    classes = np.unique(y)
    Sw = np.zeros((d, d))
    Sb = np.zeros((d, d))
    for c in classes:
        Xc = X[y == c]
        muc = Xc.mean(axis=0)
        Xc0 = Xc - muc
        Sw += Xc0.T @ Xc0
        dmu = (muc - mu).reshape(-1, 1)
        Sb += Xc.shape[0] * (dmu @ dmu.T)
    Sw += LEARNED_LDA_REG * np.trace(Sw) / max(1, d) * np.eye(d)
    evals, evecs = np.linalg.eig(np.linalg.pinv(Sw) @ Sb)
    order = np.argsort(-evals.real)
    dim_out = int(min(len(classes) - 1, d))
    Wlda = evecs[:, order[:dim_out]].real
    # column-normalise (numerical stability of the projection)
    norms = np.linalg.norm(Wlda, axis=0, keepdims=True)
    Wlda = Wlda / np.where(norms > 1e-12, norms, 1.0)
    _LEARNED_W = Wlda
    _LEARNED_FIT_SEED = seed
    _LEARNED_BASE_DIM = d
    return {"fit_seed": seed, "n_classes": int(len(classes)), "n_ctx": int(n_ctx),
            "base_dim": int(d), "lda_dim": int(dim_out), "n_samples": int(X.shape[0])}


def assert_learned_disjoint(measurement_seeds):
    """ANTI-TRIVIALITY (§1.1.5): the LEARNED map was fit on a seed DISJOINT from every measurement seed,
    and W is fixed (a matrix, not a lookup on the id).  Raises if violated."""
    assert _LEARNED_W is not None, "LEARNED encoder not fit"
    assert _LEARNED_FIT_SEED is not None and _LEARNED_FIT_SEED not in set(measurement_seeds), (
        f"LEARNED fit seed {_LEARNED_FIT_SEED} overlaps a measurement seed {measurement_seeds} "
        "— disjointness violated (info could leak)")
    # structural: the encoder signature takes only θ-derived args, never id/keys
    args = list(inspect.signature(encode_learned).parameters)
    assert "keys" not in args and "id" not in args, "LEARNED encoder signature leaks the id"
    return {"fit_seed": _LEARNED_FIT_SEED, "measurement_seeds": list(measurement_seeds),
            "disjoint": True, "W_shape": list(_LEARNED_W.shape), "W_is_fixed_matrix": True}


# ============================================================================
# THE DG ADJUDICATOR — frozen both-way tokens (prereg §4)
# ============================================================================
def adjudicate_dg(per_family, floor, id_ceiling, fixedk_crit):
    """per_family[fam] = {dprime, acc, frac_margin_pos, decay, interaction}.  floor = {dprime, acc}
    (raw-fp reference line, ~1.0 / 0.088).  Frozen tokens (§4):
      DG-ROUTES                        : a family lifts d' decisively AND closes the routing gap AND
                                         memory-dissociated => the missing organ FOUND.
      DG-LIFTS-SEPARATION-NOT-ROUTING  : some family lifts d' but none closes the routing gap.
      DG-FAILS-INFO-ABSENT             : even LEARNED can't lift d' off the floor => info not in state.
      DG-PARTIAL                       : routes + clears margins but acc(d) decays / capacity-limited."""
    d_floor = floor["dprime"]
    a_floor = floor["acc"]

    def lifts_sep(f):
        return (f["dprime"] - d_floor) >= DPRIME_LIFT and f["dprime"] > DPRIME_MIN

    def routes(f):
        return ((f["acc"] - CHANCE) >= ABOVE_CHANCE
                and (f["acc"] - a_floor) >= ROUTE_LIFT
                and f["acc"] > fixedk_crit
                and (f["interaction"] is None or f["interaction"] > MEM_MATCHED_MARGIN))

    fam_flags = {fam: {"lifts_sep": bool(lifts_sep(f)), "routes": bool(routes(f)),
                       "decays": bool(f.get("decay", 0.0) >= PARTIAL_DECAY)}
                 for fam, f in per_family.items()}
    any_routes = [fam for fam, fl in fam_flags.items() if fl["routes"]]
    any_lifts = [fam for fam, fl in fam_flags.items() if fl["lifts_sep"]]
    learned_lifts = fam_flags.get("LEARNED", {}).get("lifts_sep", False)

    # winner = best routing acc (tie-break best d')
    winner = max(per_family, key=lambda fam: (per_family[fam]["acc"], per_family[fam]["dprime"]))

    if any_routes:
        # if the routing family decays with range => PARTIAL, else ROUTES
        route_win = max(any_routes, key=lambda fam: per_family[fam]["acc"])
        token = "DG-PARTIAL" if fam_flags[route_win]["decays"] else "DG-ROUTES"
        winner = route_win
    elif any_lifts:
        token = "DG-LIFTS-SEPARATION-NOT-ROUTING"
        winner = max(any_lifts, key=lambda fam: per_family[fam]["dprime"])
    elif not learned_lifts:
        token = "DG-FAILS-INFO-ABSENT"
    else:
        token = "DG-LIFTS-SEPARATION-NOT-ROUTING"

    return {"TOKEN": token, "winner_family": winner, "family_flags": fam_flags,
            "floor_dprime": d_floor, "floor_acc": a_floor, "id_ceiling_acc": id_ceiling,
            "fixedk_crit": fixedk_crit, "any_routes": any_routes, "any_lifts": any_lifts,
            "learned_lifts_sep": bool(learned_lifts),
            "margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "ROUTE_LIFT": ROUTE_LIFT,
                        "DPRIME_LIFT": DPRIME_LIFT, "DPRIME_MIN": DPRIME_MIN,
                        "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN, "PARTIAL_DECAY": PARTIAL_DECAY},
            "ANTI_TRIVIALITY": "every DG key is a function of the substrate STATE θ, never the id"}


# ============================================================================
# REFERENCE LINES — reproduce the two FIXED lines (raw-fp floor + ID-ceiling) with the ORIGINAL wire
# ============================================================================
def reference_lines(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed):
    """raw-fp FLOOR (F3 PLM through the ORIGINAL fr.fingerprint) + ID-ceiling (encoder-independent).
    These reproduce the frozen 0.088 / 1.000 lines as controls (the DG families are measured BETWEEN)."""
    # ORIGINAL fingerprint (F3 PLM) — no swap: fr.fingerprint / FP_FAMILIES are the committed originals.
    raw = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                            "F3_plm", beta_flash=None, target_key="target")
    raw_sep = fr.pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                    "F3_plm", n_key_probe=24, seed=seed)
    idc = fr.eval_flash_id_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                               target_key="target")
    return {"raw_fp_floor": {"acc": raw["acc"], "dprime": raw_sep["dprime_S_over_Nz"],
                             "frac_margin_pos": raw["frac_margin_pos"]},
            "id_ceiling": {"acc": idc["acc"]}}


# ============================================================================
# MEASURE ONE DG FAMILY through the UNCHANGED wire (swap in the encoder; call fr VERBATIM)
# ============================================================================
def measure_family(fam, contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, seed,
                   mem_contexts=None):
    """Swap in the DG encoder for `fam`, then call the PROVEN wire VERBATIM: routing acc + margins
    (eval_flash_arm) + d' separation (pattern_separation).  Optionally the memory-control interaction."""
    with use_encoder((fam,), fam):
        arm = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                fam, beta_flash=None, target_key="target")
        sep = fr.pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam,
                                    n_key_probe=24, seed=seed)
        interaction = None
        mem_acc = None
        if mem_contexts is not None:
            mem = fr.eval_flash_arm(mem_contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                                    fp_bins, fam, beta_flash=None, target_key="target")
            mem_acc = mem["acc"]
            # dissociation proxy: routing acc − memory-control acc (routing-specific gain)
            interaction = arm["acc"] - mem["acc"]
    return {"acc": arm["acc"], "accd": arm["accd"], "frac_margin_pos": arm["frac_margin_pos"],
            "margin_mean": arm["margin_mean"], "dprime": sep["dprime_S_over_Nz"],
            "inter_key_sep_S": sep["inter_key_sep_S"], "intra_key_noise_Nz": sep["intra_key_noise_Nz"],
            "decay": _decay(arm["accd"]), "interaction": interaction, "mem_ctrl_acc": mem_acc}


def _decay(accd):
    if not accd:
        return 0.0
    ds = sorted(accd)
    return float(accd[ds[0]] - accd[ds[-1]])


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark × the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = rc.make_context(np.random.default_rng(1))
    with use_encoder((DG_PRIMARY,), DG_PRIMARY):
        # LEARNED needs a fit before it can run; time the manifold family (cheapest encoder) as the unit.
        fr.run_context_flash(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        t0 = time.time(); nb = 2
        for _ in range(nb):
            fr.run_context_flash(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        sec_flash = (time.time() - t0) / nb
    n_phase, n_seed = 3, len(SEEDS_VERDICT)
    n_family = len(DG_FAMILIES)
    ctx_total = N_TRAIN_VERDICT + N_HO_VERDICT
    # per family: routing + mem-ctrl context runs + separation probes; + reference lines (raw+id) + LDA fit
    flash_runs = n_phase * n_seed * n_family * 2 * ctx_total
    ref_runs = n_phase * n_seed * 2 * ctx_total          # raw-fp floor + id-ceiling (id reuses settle)
    fit_runs = n_phase * n_seed * LEARNED_FIT_CLASSES_VERDICT * LEARNED_FIT_CTX_VERDICT
    total = (flash_runs + ref_runs) * sec_flash + fit_runs * (sec_flash / R_BINDINGS)
    return {"sec_per_flash_context_run": sec_flash, "flash_context_runs": int(flash_runs),
            "reference_context_runs": int(ref_runs), "lda_fit_settles": int(fit_runs),
            "N_INT": n_int, "n_families": n_family,
            "projected_total_hours": total / 3600.0,
            "note": "3 phases × 3 seeds × 3 DG families × (routing + mem-ctrl) context runs + separation "
                    "probes, + the two reference lines (raw-fp floor F3 PLM + ID-ceiling) + the LEARNED "
                    "LDA fit (disjoint probe); each DG family swaps ONLY the key-encoder into the "
                    "VERBATIM Flash wire (same settle, same ca3_retrieve completion, same decode)."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom)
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
# SMOKE — anti-triviality guard (per family) + the d' deliverable + arms (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, fpb = L_INT_SMOKE, N_SETTLE_SMOKE, FP_BINS_SMOKE
    print("=" * 100)
    print("THE DENTATE-GYRUS KEY-ENCODER PRE-TEST [SMOKE] — controlled swap on the PROVEN Flash wire; "
          "anti-triviality guard + d' deliverable + arms (NOT a verdict)")
    print("=" * 100)
    out = {"mode": "smoke",
           "scale": {"L_INT": L, "N_SETTLE": ns, "FP_BINS": fpb, "K_CRIT": rc.K_CRIT,
                     "R_BINDINGS": R_BINDINGS},
           "design": "CONTROLLED SWAP: reuse flash_routing.py's ca3_retrieve + task/anti-cheat/dissociation "
                     "VERBATIM; change ONLY the key-encoder (fr.fingerprint rebound). Two FIXED reference "
                     "lines: raw-fp floor (0.088, d'≈1.0) and ID-ceiling (1.000).",
           "dg_families": list(DG_FAMILIES), "dg_primary": DG_PRIMARY, "chance": CHANCE}

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER)
    meas_seed = 707                     # measurement/probe seed (DISJOINT from LEARNED_FIT_SEED)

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

    # --- fit the LEARNED-SEPARATION upper bound (DISJOINT probe) BEFORE any LEARNED measurement ---
    print("\n[fit] LEARNED-SEPARATION (Fisher LDA) on a DISJOINT labelled probe (upper bound)...")
    fitmeta = fit_learned_encoder(Wc, L, ns, int_idx, out_idx, n_tot, fpb,
                                  LEARNED_FIT_CLASSES_SMOKE, LEARNED_FIT_CTX_SMOKE, seed=LEARNED_FIT_SEED)
    print(f"    fit: seed={fitmeta['fit_seed']} classes={fitmeta['n_classes']} ctx={fitmeta['n_ctx']} "
          f"base_dim={fitmeta['base_dim']} lda_dim={fitmeta['lda_dim']} n={fitmeta['n_samples']}")
    out["learned_fit"] = fitmeta

    # --- S2. ANTI-TRIVIALITY GUARD (per DG family; inherited fr guard + LEARNED disjointness) ---
    print("\n[S2] *** ANTI-TRIVIALITY GUARD *** (per DG family) — the DG key is f(θ), NEVER the id:")
    guard = {}
    all_guard_pass = True
    for fam in DG_FAMILIES:
        with use_encoder((fam,), fam):
            g = fr.anti_triviality_guard(Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, fam=fam)
        guard[fam] = g
        all_guard_pass = all_guard_pass and g["passed"]
        print(f"    {fam:8s}: θ-only={g['structural_theta_only']} noise>0={g['intra_key_noise_positive']} "
              f"(Nz={g['separation']['intra_key_noise_Nz']:.4f}) collisions={g['collisions_exist']} "
              f"not-onehot={g['fp_not_onehot_id']} (dim {g['fp_dim']}) -> {'PASS' if g['passed'] else 'FAIL'}")
    disj = assert_learned_disjoint([meas_seed, 101, 102, 103, TASK_TRAIN_SEED, TASK_HO_SEED])
    print(f"    LEARNED disjoint fit: fit_seed={disj['fit_seed']} NOT in measurement seeds -> "
          f"{'PASS' if disj['disjoint'] else 'FAIL'} (W {disj['W_shape']}, fixed matrix)")
    out["s2_anti_triviality_guard"] = {"per_family": guard, "learned_disjoint": disj,
                                       "all_pass": bool(all_guard_pass and disj["disjoint"])}
    print(f"    -> ANTI-TRIVIALITY GUARD: {'PASS' if all_guard_pass and disj['disjoint'] else '*** FAIL — VOID ***'}")

    # --- reference lines (reproduce the two FIXED lines) ---
    print("\n[ref] REFERENCE LINES (reproduce the frozen lines: raw-fp floor 0.088/d'≈1.0, ID-ceiling 1.000):")
    hos = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED, R=R_BINDINGS)
    ref = reference_lines(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
    print(f"    raw-fp FLOOR (F3 PLM): acc={ref['raw_fp_floor']['acc']:.3f} d'={ref['raw_fp_floor']['dprime']:.2f} "
          f"complete↑={ref['raw_fp_floor']['frac_margin_pos']:.3f}   |   ID-ceiling acc={ref['id_ceiling']['acc']:.3f}")
    out["reference_lines"] = ref

    # --- S3. THE d' DELIVERABLE (the KEY numbers): does ANY encoder lift d' above the ~1.0 floor? ---
    print("\n[S3] *** d' SEPARATION DELIVERABLE (the KEY deliverable) *** per DG family vs the raw floor:")
    print(f"      {'encoder':>10} {'S(sep)':>8} {'Nz(noise)':>9} {'dprime':>7} {'Δd(vs floor)':>12} "
          f"{'complete↑':>9} {'acc':>6}")
    print(f"      {'raw-floor':>10} {'--':>8} {'--':>9} {ref['raw_fp_floor']['dprime']:7.2f} "
          f"{0.0:12.2f} {ref['raw_fp_floor']['frac_margin_pos']:9.3f} {ref['raw_fp_floor']['acc']:6.3f}")
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_SMOKE, TASK_HO_SEED + 1, lag=wr.MEM_CTRL_LAG)
    per_family = {}
    for fam in DG_FAMILIES:
        m = measure_family(fam, hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed,
                           mem_contexts=mem_ho)
        per_family[fam] = m
        print(f"      {fam:>10} {m['inter_key_sep_S']:8.4f} {m['intra_key_noise_Nz']:9.4f} "
              f"{m['dprime']:7.2f} {m['dprime']-ref['raw_fp_floor']['dprime']:+12.2f} "
              f"{m['frac_margin_pos']:9.3f} {m['acc']:6.3f}")
    print(f"      {'ID-ceiling':>10} {'--':>8} {'--':>9} {'inf':>7} {'--':>12} "
          f"{'1.000':>9} {ref['id_ceiling']['acc']:6.3f}")
    lifted = [fam for fam in DG_FAMILIES
              if per_family[fam]["dprime"] - ref["raw_fp_floor"]["dprime"] >= DPRIME_LIFT
              and per_family[fam]["dprime"] > DPRIME_MIN]
    print(f"    -> encoders lifting d' decisively (Δd'≥{DPRIME_LIFT} & d'>{DPRIME_MIN}): "
          f"{lifted if lifted else 'NONE (all at the ~1.0 floor)'}")
    out["s3_dprime_deliverable"] = per_family

    # --- S4. arms RAN through the UNCHANGED wire (acc already measured; report the swap held) ---
    print("\n[S4] ARMS RAN through the UNCHANGED wire (routing acc between the two fixed lines):")
    for fam in DG_FAMILIES:
        print(f"    {fam:8s} acc={per_family[fam]['acc']:.3f}  mem-ctrl={per_family[fam]['mem_ctrl_acc']:.3f}  "
              f"interaction(route−mem)={per_family[fam]['interaction']:+.3f}  decay={per_family[fam]['decay']:+.3f}")
    fixedk = fr.eval_fixedk_baseline(rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED), hos, Wc, L, ns,
                                     int_idx, out_idx, n_tot, evecs, fpb, target_key="target")
    print(f"    FIXED-K in-medium (A≡0) acc={fixedk['best_structured']:.3f} ({fixedk['best_family']}) "
          f"(anchor ≈chance {CHANCE:.3f})")
    arms_ran = all(np.isfinite(per_family[fam]["acc"]) for fam in DG_FAMILIES)
    id_live = ref["id_ceiling"]["acc"] >= ID_CEILING_MIN
    out["s4_arms"] = {"per_family_acc": {f: per_family[f]["acc"] for f in DG_FAMILIES},
                      "fixedk_baseline": fixedk, "arms_ran": bool(arms_ran), "id_ceiling_live": bool(id_live)}
    print(f"    -> arms ran={arms_ran}; ID-ceiling live={id_live}: {'PASS' if arms_ran and id_live else 'CHECK'}")

    # --- S5. the DG adjudicator fires correctly on synthetic outcomes ---
    print("\n[S5] DG ADJUDICATOR on synthetic outcomes (does the token logic fire correctly?):")
    floor_syn = {"dprime": 1.0, "acc": 0.088}
    # T1: MANIFOLD lifts d' + routes + dissociated => DG-ROUTES
    t1 = adjudicate_dg({"DGPROXY": {"dprime": 1.1, "acc": 0.20, "frac_margin_pos": 0.3, "decay": 0.0, "interaction": 0.1},
                        "MANIFOLD": {"dprime": 2.5, "acc": 0.85, "frac_margin_pos": 0.9, "decay": 0.0, "interaction": 0.6},
                        "LEARNED": {"dprime": 3.0, "acc": 0.90, "frac_margin_pos": 0.95, "decay": 0.0, "interaction": 0.7}},
                       floor_syn, id_ceiling=1.0, fixedk_crit=0.15)
    # T2: DGPROXY lifts d' but acc stuck at floor => DG-LIFTS-SEPARATION-NOT-ROUTING
    t2 = adjudicate_dg({"DGPROXY": {"dprime": 1.9, "acc": 0.12, "frac_margin_pos": 0.2, "decay": 0.0, "interaction": 0.0},
                        "MANIFOLD": {"dprime": 1.1, "acc": 0.10, "frac_margin_pos": 0.13, "decay": 0.0, "interaction": 0.0},
                        "LEARNED": {"dprime": 1.8, "acc": 0.14, "frac_margin_pos": 0.2, "decay": 0.0, "interaction": 0.0}},
                       floor_syn, id_ceiling=1.0, fixedk_crit=0.15)
    # T3: even LEARNED can't lift d' off the floor => DG-FAILS-INFO-ABSENT
    t3 = adjudicate_dg({"DGPROXY": {"dprime": 1.05, "acc": 0.09, "frac_margin_pos": 0.12, "decay": 0.0, "interaction": 0.0},
                        "MANIFOLD": {"dprime": 1.10, "acc": 0.10, "frac_margin_pos": 0.13, "decay": 0.0, "interaction": 0.0},
                        "LEARNED": {"dprime": 1.15, "acc": 0.11, "frac_margin_pos": 0.13, "decay": 0.0, "interaction": 0.0}},
                       floor_syn, id_ceiling=1.0, fixedk_crit=0.15)
    # T4: MANIFOLD routes but acc(d) decays => DG-PARTIAL
    t4 = adjudicate_dg({"DGPROXY": {"dprime": 1.1, "acc": 0.15, "frac_margin_pos": 0.2, "decay": 0.0, "interaction": 0.1},
                        "MANIFOLD": {"dprime": 2.2, "acc": 0.70, "frac_margin_pos": 0.8, "decay": 0.25, "interaction": 0.5},
                        "LEARNED": {"dprime": 2.4, "acc": 0.72, "frac_margin_pos": 0.82, "decay": 0.22, "interaction": 0.5}},
                       floor_syn, id_ceiling=1.0, fixedk_crit=0.15)
    print(f"    T1 manifold-lifts+routes+dissoc -> {t1['TOKEN']:32s} expect DG-ROUTES")
    print(f"    T2 lifts-d'-but-no-route        -> {t2['TOKEN']:32s} expect DG-LIFTS-SEPARATION-NOT-ROUTING")
    print(f"    T3 even-learned-cant-lift       -> {t3['TOKEN']:32s} expect DG-FAILS-INFO-ABSENT")
    print(f"    T4 routes-but-decays            -> {t4['TOKEN']:32s} expect DG-PARTIAL")
    adj_ok = (t1["TOKEN"] == "DG-ROUTES" and t2["TOKEN"] == "DG-LIFTS-SEPARATION-NOT-ROUTING"
              and t3["TOKEN"] == "DG-FAILS-INFO-ABSENT" and t4["TOKEN"] == "DG-PARTIAL")
    out["s5_adjudicator"] = {"T1": t1["TOKEN"], "T2": t2["TOKEN"], "T3": t3["TOKEN"], "T4": t4["TOKEN"],
                             "pass": bool(adj_ok)}
    print(f"    -> adjudicator fires correctly (all 4 synthetic tokens): {'PASS' if adj_ok else 'FAIL'}")

    # --- live adjudication on the (tiny, non-verdict) smoke numbers, for eyeballing only ---
    live = adjudicate_dg({f: {"dprime": per_family[f]["dprime"], "acc": per_family[f]["acc"],
                              "frac_margin_pos": per_family[f]["frac_margin_pos"],
                              "decay": per_family[f]["decay"], "interaction": per_family[f]["interaction"]}
                          for f in DG_FAMILIES},
                         {"dprime": ref["raw_fp_floor"]["dprime"], "acc": ref["raw_fp_floor"]["acc"]},
                         id_ceiling=ref["id_ceiling"]["acc"], fixedk_crit=fixedk["best_structured"])
    out["live_smoke_adjudication_NONVERDICT"] = live
    print(f"    [tiny-smoke live token, NOT a verdict]: {live['TOKEN']} (winner={live['winner_family']})")

    # --- E. runtime projection ---
    print("\n[E] RUNTIME PROJECTION (micro-benchmark × frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/flash-context(L={L_INT_VERDICT})={proj['sec_per_flash_context_run']:.3e}  "
          f"flash runs={proj['flash_context_runs']:.2e}  (+refs {proj['reference_context_runs']:.2e}, "
          f"LDA fit {proj['lda_fit_settles']:.2e})  => ~{proj['projected_total_hours']:.2f} h")

    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(s1_ok and all_guard_pass and disj["disjoint"] and arms_ran and id_live and adj_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 100)
    print(f"SMOKE SUMMARY: content-addressed={s1_ok} ANTI-TRIVIALITY-GUARD={all_guard_pass and disj['disjoint']} "
          f"arms-ran={arms_ran} id-ceiling-live={id_live} adjudicator={adj_ok}  =>  "
          f"{'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"KEY DELIVERABLE (d' vs the ~{ref['raw_fp_floor']['dprime']:.2f} raw floor): " +
          "  ".join(f"{f}={per_family[f]['dprime']:.2f}(acc {per_family[f]['acc']:.3f})" for f in DG_FAMILIES) +
          f"  |  ID-ceiling acc={ref['id_ceiling']['acc']:.3f}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed.")
    print("=" * 100)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "dg_key_encoder_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid (prereg §3-§4): 3 phases × seeds × 3 DG families
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, fpb = L_INT_VERDICT, N_SETTLE_VERDICT, FP_BINS_VERDICT
    print("=" * 100)
    print("THE DG KEY-ENCODER PRE-TEST [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)

    # A0 HARD GATE (rc.anticheat_battery VERBATIM)
    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a shortcut leaked OR memory-only did not fail. NO rows.")

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    routing_ho = rc.make_contexts(N_HO_VERDICT, TASK_HO_SEED)
    routing_tr = rc.make_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED)
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=wr.MEM_CTRL_LAG_VERDICT)

    results = {"mode": "verdict", "anticheat_battery": battery, "per_seed": {}, "phase": {}}
    for name, K in rc.OP_POINTS:
        results["phase"][name] = [rc.operating_point_certificate(K, L, seed=sd,
                                  n_record=rc.CERT_NREC_VERDICT, n_anneal=rc.CERT_ANNEAL_VERDICT)
                                  for sd in SEEDS_VERDICT]

    per_seed = {}
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        for name, K in rc.OP_POINTS:
            W = rc.make_reservoir(sd, K, L)
            # fit the LEARNED upper bound on the DISJOINT probe (per phase/seed reservoir)
            fit_learned_encoder(W, L, ns, int_idx, out_idx, n_tot, fpb,
                                LEARNED_FIT_CLASSES_VERDICT, LEARNED_FIT_CTX_VERDICT, seed=LEARNED_FIT_SEED)
            assert_learned_disjoint([sd] + list(SEEDS_VERDICT) + [TASK_TRAIN_SEED, TASK_HO_SEED])
            ref = reference_lines(routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=sd + 7000)
            fixedk = fr.eval_fixedk_baseline(routing_tr, routing_ho, W, L, ns, int_idx, out_idx, n_tot,
                                             evecs, fpb, target_key="target")
            fam_res = {fam: measure_family(fam, routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                           seed=sd + 7000, mem_contexts=mem_ho) for fam in DG_FAMILIES}
            per_seed[sd][name] = {"reference": ref, "fixedk": fixedk, "families": fam_res}
            best = max(DG_FAMILIES, key=lambda f: fam_res[f]["acc"])
            print(f"  seed{sd} {name:11s}: floor(d'={ref['raw_fp_floor']['dprime']:.2f},acc={ref['raw_fp_floor']['acc']:.3f}) "
                  + " ".join(f"{f}(d'={fam_res[f]['dprime']:.2f},acc={fam_res[f]['acc']:.3f})" for f in DG_FAMILIES)
                  + f" id={ref['id_ceiling']['acc']:.3f} best={best}")
    results["per_seed"] = per_seed

    # aggregate at criticality (best-of family)
    def mean_over_seeds(getter):
        return float(np.mean([getter(per_seed[sd]["critical"]) for sd in per_seed]))

    per_family_agg = {}
    for fam in DG_FAMILIES:
        per_family_agg[fam] = {
            "dprime": mean_over_seeds(lambda d, fam=fam: d["families"][fam]["dprime"]),
            "acc": mean_over_seeds(lambda d, fam=fam: d["families"][fam]["acc"]),
            "frac_margin_pos": mean_over_seeds(lambda d, fam=fam: d["families"][fam]["frac_margin_pos"]),
            "decay": mean_over_seeds(lambda d, fam=fam: d["families"][fam]["decay"]),
            "interaction": mean_over_seeds(lambda d, fam=fam: d["families"][fam]["interaction"]),
        }
    floor = {"dprime": mean_over_seeds(lambda d: d["reference"]["raw_fp_floor"]["dprime"]),
             "acc": mean_over_seeds(lambda d: d["reference"]["raw_fp_floor"]["acc"])}
    id_ceiling = mean_over_seeds(lambda d: d["reference"]["id_ceiling"]["acc"])
    fixedk_crit = mean_over_seeds(lambda d: d["fixedk"]["best_structured"])

    verdict = adjudicate_dg(per_family_agg, floor, id_ceiling, fixedk_crit)
    results["VERDICT"] = verdict
    results["per_family_critical"] = per_family_agg
    results["floor_critical"] = floor
    results["id_ceiling_critical"] = id_ceiling
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 100)
    print("FROZEN VERDICT  —  ", verdict["TOKEN"], f"(winner={verdict['winner_family']})")
    print(f"  raw floor d'={floor['dprime']:.2f}/acc={floor['acc']:.3f}  " +
          " ".join(f"{f}: d'={per_family_agg[f]['dprime']:.2f}/acc={per_family_agg[f]['acc']:.3f}" for f in DG_FAMILIES) +
          f"  ID-ceiling={id_ceiling:.3f}")
    print("=" * 100)
    with open(os.path.join(_HERE, "dg_key_encoder_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guard + d' deliverable (fast); NOT verdict")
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
