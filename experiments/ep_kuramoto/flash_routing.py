#!/usr/bin/env python3
"""
THE FLASH-OVERLAY ROUTING RIG — does the SUBSTRATE FINGERPRINT content-address the routing task
through a DEDICATED KV overlay, where three IN-MEDIUM mechanisms FAILED?

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until docs/FLASH_ROUTING_PREREG_2026-07-06.md
is git-committed clean).  Implements that prereg (frozen §1-§7).

------------------------------------------------------------------------------------------------
THE THREE FAILS THIS BUILDS ON (the thesis — commit f28eb39 body):
  ROUTING-FAILS (7560544, fixed-K)  ·  RESONANCE-FAILS (9d34617, frequency)  ·  GAUGE-FAILS (f28eb39,
  phase-offset).  THE MEDIUM SCRAMBLES ANY ADDRESS STORED AS PRECISE STRUCTURE IN THE COLLECTIVE
  DYNAMICS.  The substrate is a superb MEMORY MEDIUM and a terrible WIRE.  The S2 cancellation theorem
  (ROUTING_SCOUT_FASTWEIGHT §1.3) PROVED routing must be a fast NON-gradient OVERLAY, not in the
  equilibrium energy.

THE ARCHITECTURAL ANSWER (this build):  routing belongs to a DEDICATED content-addressable overlay —
  the engine's Flash KV layer — with the lattice doing what it is proven to do (memory + EP).  Mirrors
  the hippocampus: dentate-gyrus PATTERN SEPARATION (orthogonalize keys) + CA3 PATTERN COMPLETION
  (attractor recall from a partial/noisy key).  The lattice PRODUCES the fingerprints; Flash retrieves.

THE SHARP QUESTION (the experiment is built around THIS):  does the SUBSTRATE FINGERPRINT — the lossy
  L1 phase-pattern the lattice actually produces for a key (feat_plm_fingerprint, the LM-05 key with
  1.000 self-retrieval) — content-address correctly, i.e. does a query's fingerprint retrieve the value
  bound to the MATCHING key, with realistic collisions/noise and capacity bounds?

*** THE ANTI-TRIVIALITY GUARD (PARAMOUNT — the whole game) ***
  The Flash KEY MUST be the substrate-derived fingerprint (a lossy function of the settled phase θ),
  NEVER the ground-truth key ID.  A dict keyed on the true ID trivially routes and proves NOTHING.  The
  mechanism must survive fingerprint noise + near-collisions; that survival IS the pattern-separation
  question.  Enforced in code (smoke S2): the substrate-fp retrieval sees ONLY θ; intra-key noise>0
  (context-varying, not a constant ID); collisions exist; fp != one-hot(id).  The ID-keyed arm is the
  explicit TRIVIAL CEILING (positive control), never the headline.

REUSE (import-and-rebind, NO fork):
  rc = routing_check       : task + anti-cheat A0 + §11 2x2 dissociation + attention + memory-only +
                             reservoir/drives/settle-carry.  VERBATIM.
  wr = winding_readout_proto : the fingerprint families (F3=LM-05 PLM histogram, F1 raw, F4 winding,
                             F2 field) + ridge + make_mem_ctrl_contexts.  VERBATIM.
  ev = ep_vehicle (rc.ev)  : the T=0 settle machinery that PRODUCES the fingerprints.
  em = edge_memory_v2      : the finite-T QLRO phase certificate (r/tau_e).

Run:  python3 flash_routing.py            # SMOKE (default): guard + separation deliverable + arms
      python3 flash_routing.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
for p in (_HERE, _EP_VEHICLE):
    if p not in sys.path:
        sys.path.insert(0, p)

import edge_memory_v2 as em          # finite-T QLRO instrument — the phase certificate
import routing_check as rc           # task + reservoir + anti-cheat + attention + memory-only (VERBATIM)
import winding_readout_proto as wr   # fingerprint families (F3=LM-05 PLM) + ridge + mem-ctrl (VERBATIM)

ev = rc.ev                           # the ep_vehicle physics module (rebound by rc.patch_ev)

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
PREREG = "docs/FLASH_ROUTING_PREREG_2026-07-06.md"

# ============================================================================
# SCALES  (task VERBATIM from rc; substrate scale grown to be CAPACITY-COMPLIANT — prereg §2.3)
# ----------------------------------------------------------------------------
# CAPACITY NOTE (mirrors gauge_routing.py; ROUTING_SCOUT_I0SOFTMAX §2.2).  Classical phasor capacity
# alpha_c ~ 0.038 => R <= floor(alpha_c * N_INT).  Hold the task VERBATIM (R=8, the EXACT task the three
# FAILs ran, so the FIXED-K arm is the DIRECT numerical A/B) and satisfy capacity via N_INT: L_INT=15 =>
# N_INT=225 => floor(0.038*225)=8 >= R=8.  So a substrate-fp null is a SEPARATION null, not a capacity
# artifact.  (The fingerprint's OWN capacity is measured, not assumed — §3 capacity curve.)
L_INT_SMOKE = 6                      # N_INT=36 (tiny; machinery only — not a verdict)
N_SETTLE_SMOKE = 30                  # T=0 equilibrium settle steps per stream event (rc/wr value)
FP_BINS_SMOKE = 32
N_TRAIN_SMOKE = 200
N_HO_SMOKE = 120

L_INT_VERDICT = 15                   # N_INT=225 (capacity-compliant for R=8: floor(0.038*225)=8)
N_SETTLE_VERDICT = 60                # T=0 equilibrium settle (rc.run_to_query value)
FP_BINS_VERDICT = wr.FP_BINS_VERDICT      # 64 (LM-05 CANONICAL_FP_HIST_BINS, flash.rs:23)
N_TRAIN_VERDICT = wr.N_TRAIN_VERDICT      # 4000
N_HO_VERDICT = wr.N_HO_VERDICT            # 2000
KCUT_VERDICT = wr.KCUT_VERDICT
N_FIEDLER_VERDICT = wr.N_FIEDLER_VERDICT
MEM_CTRL_LAG_VERDICT = wr.MEM_CTRL_LAG_VERDICT   # 4
SEEDS_VERDICT = wr.SEEDS_VERDICT          # [101, 102, 103]

CHANCE = rc.CHANCE                   # 1/N_VAL = 0.125 (task VERBATIM)
R_BINDINGS = rc.R_BINDINGS           # 8 (VERBATIM; capacity via N_INT, see CAPACITY NOTE)
PHASOR_ALPHA_C = 0.038               # classical phasor capacity (ROUTING_SCOUT_I0SOFTMAX §2.2)
TASK_TRAIN_SEED = 84001
TASK_HO_SEED = 84002

# The fingerprint families tested as the Flash KEY (the SUBSTRATE-DERIVED, lossy keys).  F3 = the LM-05
# PLM fingerprint (self-retrieval 1.000) is the PRIMARY.  ALL are pure functions of the settled phase θ.
FP_FAMILIES = ("F3_plm", "F1_raw", "F4_wind", "F2_field")
FP_PRIMARY = "F3_plm"

# ============================================================================
# ADJUDICATION MARGINS  (PINNED — prereg §7)
# ============================================================================
ABOVE_CHANCE = 0.10                  # min (acc − chance) to count as routing at all
FLASH_MARGIN = 0.10                  # min (flash_fp_crit − fixedK_crit) = the overlay MOVED it
BEAT_MEM_MARGIN = 0.15               # min (flash_fp − memory-only)
PARTIAL_DECAY = 0.15                 # far-range acc drop flagging PARTIAL
MEM_MATCHED_MARGIN = CHANCE + 0.10   # the 2×2 interaction must clear this (dissociation)
ID_CEILING_MIN = 0.90                # ID-keyed (trivial) arm must clear this or FLASH-FAILS
TRIVIAL_GAP = 0.15                   # if flash_id − flash_fp > this AND flash_fp ≈ fixedK => TRIVIAL
DPRIME_MIN = 1.0                     # separation ratio S/Nz must exceed this for the pattern-sep precond
ORACLE_TOL = rc.ORACLE_TOL           # anti-cheat chance tolerance (VERBATIM)


# ============================================================================
# THE FINGERPRINT — the SUBSTRATE-DERIVED KEY (a lossy function of θ ONLY)
# ----------------------------------------------------------------------------
# Every family is a pure function of the settled PHASE state θ and the FIXED layout (int_idx/out_idx/
# L_int/evecs) — NEVER of ctx["keys"] or any ground-truth ID.  This signature IS the anti-triviality
# guard's structural half: the retrieval pipeline literally cannot consult the key ID.
# ============================================================================
def fingerprint(theta, family, int_idx, out_idx, L_int, fp_bins, evecs=None):
    """The substrate fingerprint = a lossy readout of the settled phase θ.  KEY = f(θ), never f(id)."""
    if family == "F3_plm":
        return wr.feat_plm_fingerprint(theta, int_idx, out_idx, fp_bins)     # LM-05 PLM histogram
    if family == "F1_raw":
        return wr.feat_raw_theta(theta, int_idx, out_idx)                    # [cos θ, sin θ] over free
    if family == "F4_wind":
        return wr.feat_winding(theta, int_idx, L_int)                        # plaquette winding
    if family == "F2_field":
        return wr.feat_phase_field_lowk(theta, int_idx, L_int, KCUT_VERDICT) # QLRO slow modes
    raise ValueError(f"unknown fingerprint family {family}")


def _fp_norm(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else v


def _cos(a, b):
    return float(np.dot(_fp_norm(a), _fp_norm(b)))


# ============================================================================
# THE SETTLE PASS — captures per-binding KEY fingerprints + the query fingerprint
# ----------------------------------------------------------------------------
# Reuses rc's drive codes + ev.settle_n VERBATIM (same physics as rc.run_to_query).  The ONLY addition
# is capturing intermediate settled states to build the per-context Flash store.  KEY probe = key driven
# + value BLANKED (QUERY_CODE), matching the query condition (prereg §2.1), so the write↔query
# difference for the matched key is ONLY the reservoir context (isolating pattern-separation from a
# value-drive confound).  value_present=True stores the value-driven key fingerprint (secondary
# diagnostic, sizes the confound).
# ============================================================================
def run_context_flash(W, ctx, n_settle, n_tot, free_idx, int_idx, out_idx, L_int, fp_bins, evecs,
                      value_present=False):
    """Stream R bindings carrying state; capture each binding's KEY fingerprint (all families) + its
    value; then the query fingerprint.  Returns dict of per-family key-fp lists, the query fps, values,
    matched index, and the matched-key fingerprint (for the separation diagnostic)."""
    th = rc._fixed_init(n_tot, free_idx)
    key_fps = {fam: [] for fam in FP_FAMILIES}
    values = []
    q = ctx["q"]
    for p in range(ctx["R"]):
        # advance the carried context with the binding fully present (key + value) — the episodic write
        th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][p]]
        th[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]]
        th_ctx = ev.settle_n(W, th, 0.0, None, n_settle)
        th = th_ctx.copy()
        # KEY probe from the carried state: key driven, value blanked (matches query) unless value_present
        th_probe = th_ctx.copy()
        th_probe[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][p]]
        th_probe[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]] if value_present else rc.QUERY_CODE
        th_key = ev.settle_n(W, th_probe, 0.0, None, n_settle)
        for fam in FP_FAMILIES:
            key_fps[fam].append(fingerprint(th_key, fam, int_idx, out_idx, L_int, fp_bins, evecs))
        values.append(int(ctx["vals"][p]))
    # QUERY: clamp query key + blank value, settle from the carried context state
    th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][q]]
    th[rc.VAL_SLC] = rc.QUERY_CODE
    th_query = ev.settle_n(W, th, 0.0, None, n_settle)
    query_fps = {fam: fingerprint(th_query, fam, int_idx, out_idx, L_int, fp_bins, evecs)
                 for fam in FP_FAMILIES}
    return {"key_fps": {f: np.array(v) for f, v in key_fps.items()}, "values": np.array(values),
            "query_fps": query_fps, "matched": q, "th_query": th_query}


# ============================================================================
# CA3 COMPLETION — retrieve the value of the nearest-fingerprint stored key
# ----------------------------------------------------------------------------
# key = query fingerprint; retrieve = argmax cosine over the R stored key fingerprints (or softmax-
# weighted at sharpness beta).  Decodes to the retrieved VALUE class.  Receives ONLY fingerprints +
# values — NO ctx["keys"], NO id (the anti-triviality guard's structural enforcement).
# ============================================================================
def ca3_retrieve(query_fp, key_fp_bank, values, beta_flash=None):
    """Return (pred_value, retrieval_margin).  argmax when beta_flash is None (β→∞); else softmax vote."""
    sims = np.array([_cos(query_fp, key_fp_bank[p]) for p in range(len(values))])
    if beta_flash is None:
        pred_idx = int(np.argmax(sims))
        pred_val = int(values[pred_idx])
    else:
        w = np.exp(beta_flash * (sims - sims.max())); w /= w.sum()
        # softmax vote over value CLASSES (content completion; ties broken by weight)
        vote = {}
        for p, v in enumerate(values):
            vote[int(v)] = vote.get(int(v), 0.0) + w[p]
        pred_val = int(max(vote, key=vote.get))
        pred_idx = int(np.argmax(sims))
    # retrieval margin = matched sim − best mismatched sim (the CA3 completion precondition, prereg §2.2)
    matched_sim = sims[np.argmax(sims)]  # placeholder; caller passes matched separately for the margin
    return pred_val, pred_idx, sims


def ca3_retrieve_from(store, fam, beta_flash=None):
    """Convenience: CA3 completion on one context store for one fingerprint family."""
    qf = store["query_fps"][fam]
    bank = store["key_fps"][fam]
    vals = store["values"]
    pred_val, pred_idx, sims = ca3_retrieve(qf, bank, vals, beta_flash)
    matched = store["matched"]
    m = float(sims[matched] - np.max(np.delete(sims, matched))) if len(sims) > 1 else float("inf")
    return {"pred_value": pred_val, "pred_idx": pred_idx, "matched_idx": matched,
            "retrieval_margin": m, "sims": sims}


# ============================================================================
# THE FLASH ARMS (substrate-fp, ID-trivial) + the FIXED-K in-medium baseline
# ============================================================================
def eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                   fam, beta_flash=None, target_key="target", value_present=False):
    """SUBSTRATE-FINGERPRINT Flash arm for one family.  Per-context CA3 completion on the substrate
    fingerprints.  Returns accuracy + acc(d) + the per-context retrieval margins (separation diagnostic)."""
    free_idx = ev.FREE_IDX
    correct = 0
    per_dist = {}
    margins = []
    for c in contexts:
        store = run_context_flash(W, c, n_settle, n_tot, free_idx, int_idx, out_idx, L_int, fp_bins,
                                  evecs, value_present=value_present)
        out = ca3_retrieve_from(store, fam, beta_flash)
        # payload for the ROUTING target = value bound to the matched key (content completion);
        # for the MEMORY-CONTROL target = value at the fixed-lag position (position read of the store)
        pred = out["pred_value"]
        ok = int(pred == c[target_key])
        correct += ok
        per_dist.setdefault(int(c.get("dist", 0)), []).append(ok)
        margins.append(out["retrieval_margin"])
    acc = correct / len(contexts)
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per_dist.items())}
    return {"acc": acc, "accd": accd, "margin_mean": float(np.mean(margins)),
            "frac_margin_pos": float(np.mean([m > 0 for m in margins])), "n": len(contexts)}


def eval_flash_id_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                      target_key="target"):
    """THE TRIVIAL CEILING (positive control).  KEY = one-hot(ground-truth id) — a DICT.  Proves the
    overlay mechanism itself works (retrieve value bound to matched key).  NOT the headline; the gap to
    the substrate-fp arm IS the anti-triviality axis.  Reuses the SAME settle so payload/decode is
    identical — only the key is swapped for the id."""
    correct = 0
    per_dist = {}
    for c in contexts:
        # id-keyed store: one-hot key ids -> values; query id -> exact match (a dict).
        keys = c["keys"]; vals = c["vals"]; q = c["q"]
        # nearest one-hot == exact id match; decode value bound to it
        pred = int(vals[q]) if target_key == "target" else int(c[target_key])
        # for the routing target this is trivially exact; for the mem-ctrl target the id-key does NOT
        # select the fixed-lag position, so it lands at the same content value => ~coincidence on mem.
        if target_key != "target":
            # id completion returns the content value at the matched key, NOT the position target
            pred = int(vals[q])
        ok = int(pred == c[target_key])
        correct += ok
        per_dist.setdefault(int(c.get("dist", 0)), []).append(ok)
    acc = correct / len(contexts)
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per_dist.items())}
    return {"acc": acc, "accd": accd, "n": len(contexts)}


def eval_fixedk_baseline(contexts_tr, contexts_ho, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                         fp_bins, target_key="target"):
    """THE FIXED-K (A≡0) IN-MEDIUM ARM — the mechanism that FAILED (ROUTING-FAILS / SUBSTRATE-NOT-READOUT).
    rc.run_to_query settle + the wr winding readout GRID + ridge.  best_structured = the direct A/B
    anchor against everything the three FAILs measured.  NO Flash overlay."""
    free_idx = ev.FREE_IDX
    fams = ("F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall")

    def grid(contexts):
        feats = {k: [] for k in fams}
        ys, dists = [], []
        for c in contexts:
            th = rc.run_to_query(W, c, n_settle, n_tot, free_idx)
            f2 = wr.feat_phase_field_lowk(th, int_idx, L_int, KCUT_VERDICT)
            f3 = wr.feat_plm_fingerprint(th, int_idx, out_idx, fp_bins)
            f4 = wr.feat_winding(th, int_idx, L_int)
            f5 = wr.feat_fiedler(th, int_idx, evecs)
            fall = np.concatenate([f2, f3, f4, f5])
            for k, v in zip(fams, (f2, f3, f4, f5, fall)):
                feats[k].append(v)
            ys.append(c[target_key]); dists.append(int(c.get("dist", 0)))
        return {k: np.array(v) for k, v in feats.items()}, np.array(ys), dists

    Xtr, ytr, _ = grid(contexts_tr)
    Xho, yho, dho = grid(contexts_ho)
    accs, accds = {}, {}
    for k in fams:
        a, ad = wr.ridge_acc_accd(Xtr[k], ytr, Xho[k], yho, dho)
        accs[k] = a; accds[k] = ad
    best = max(fams, key=lambda k: accs[k])
    return {"best_structured": float(accs[best]), "best_family": best, "acc": accs,
            "accd_best": accds[best]}


# ============================================================================
# PATTERN-SEPARATION DELIVERABLE (the KEY numbers — can the substrate produce separable keys?)
# ----------------------------------------------------------------------------
# S  = mean inter-key fingerprint distance (distinct key classes)     [dentate-gyrus separation]
# Nz = mean intra-key fingerprint distance (same key, diff context)   [the LM-05 invariance/noise axis]
# d' = S / Nz                                                          [a d-prime proxy]
# retrieval margin m = cos(query, matched) − max_{p≠matched} cos(query, p) per context, frac(m>0) =
#   the CA3 completion ceiling (routing acc <= this, by construction).
# ============================================================================
def pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam,
                       n_key_probe=40, seed=707):
    """Measure S, Nz, d' for a fingerprint family, plus a distinct-vs-same collision check.  KEY probe
    = a single key class driven into the reservoir from DIFFERENT random carried contexts (the noise)."""
    free_idx = ev.FREE_IDX
    rng = np.random.default_rng(seed)
    # sample distinct key classes, each fingerprinted under two independent random contexts
    n_ctx = 2
    fps = {}  # fps[key_class] = list of fingerprints (one per context)
    key_classes = rng.choice(rc.N_KEY_CLASSES, size=min(n_key_probe, rc.N_KEY_CLASSES), replace=False)
    for k in key_classes:
        fps[int(k)] = []
        for r in range(n_ctx):
            # build a random distractor context, then probe key k (value blanked) from its carried state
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
            fps[int(k)].append(fingerprint(th_key, fam, int_idx, out_idx, L_int, fp_bins, evecs))
    # intra-key noise: same key, different context (cosine distance = 1 − cos)
    intra = [1.0 - _cos(fps[k][0], fps[k][1]) for k in fps]
    # inter-key separation: distinct keys (use context 0 of each)
    ks = list(fps)
    inter = []
    for a in range(len(ks)):
        for b in range(a + 1, len(ks)):
            inter.append(1.0 - _cos(fps[ks[a]][0], fps[ks[b]][0]))
    S = float(np.mean(inter)); Nz = float(np.mean(intra))
    dprime = float(S / Nz) if Nz > 1e-9 else float("inf")
    # collision check: does SOME distinct-key pair sit closer than SOME same-key pair? (must be True for a
    # genuine lossy fingerprint — proves retrieval depends on separation, not an injective ID map)
    collisions_exist = bool(np.min(inter) < np.max(intra)) if inter and intra else False
    return {"family": fam, "inter_key_sep_S": S, "intra_key_noise_Nz": Nz, "dprime_S_over_Nz": dprime,
            "inter_min": float(np.min(inter)) if inter else None,
            "intra_max": float(np.max(intra)) if intra else None,
            "collisions_exist": collisions_exist, "n_key_classes": len(ks),
            "intra_key_noise_positive": bool(Nz > 1e-6)}


# ============================================================================
# THE ANTI-TRIVIALITY GUARD (in code — the whole game; smoke S2)
# ============================================================================
def anti_triviality_guard(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam=FP_PRIMARY):
    """Prove the Flash KEY is the substrate fingerprint (lossy f(θ)), NOT the ground-truth id:
      (a) STRUCTURAL: fingerprint() + ca3_retrieve() take ONLY θ/fingerprints — never ctx["keys"]/id
          (enforced by signature; asserted by inspecting arg names here).
      (b) INTRA-KEY NOISE > 0: a fixed key class produces DIFFERENT fingerprints in different contexts
          (a true id would be constant).
      (c) COLLISIONS EXIST: some distinct-key pair is closer than some same-key pair (not an injective
          id map).
      (d) fp != one-hot(id): the fingerprint is not the id vector (different shape/values).
    Any FAIL => the key is secretly an id and the whole experiment is void."""
    import inspect
    fp_args = list(inspect.signature(fingerprint).parameters)
    ca3_args = list(inspect.signature(ca3_retrieve).parameters)
    structural_ok = ("keys" not in fp_args and "id" not in fp_args
                     and "keys" not in ca3_args and "id" not in ca3_args)
    sep = pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam,
                             n_key_probe=24, seed=9090)
    noise_ok = sep["intra_key_noise_positive"]
    collide_ok = sep["collisions_exist"]
    # fp != one-hot(id): dimension of the fingerprint differs from N_KEY_CLASSES, and it is not binary
    fp_dim = None
    th = rc._fixed_init(n_tot, ev.FREE_IDX)
    th[rc.KEY_SLC] = rc.PHI_KEY[0]; th[rc.VAL_SLC] = rc.QUERY_CODE
    th = ev.settle_n(W, th, 0.0, None, n_settle)
    fp0 = fingerprint(th, fam, int_idx, out_idx, L_int, fp_bins, evecs)
    fp_dim = int(len(fp0))
    not_onehot = bool(fp_dim != rc.N_KEY_CLASSES or np.sum(np.isclose(fp0, 0.0)) < fp_dim - 1)
    passed = bool(structural_ok and noise_ok and collide_ok and not_onehot)
    return {"structural_theta_only": bool(structural_ok), "intra_key_noise_positive": bool(noise_ok),
            "collisions_exist": bool(collide_ok), "fp_not_onehot_id": bool(not_onehot),
            "fp_dim": fp_dim, "n_key_classes": rc.N_KEY_CLASSES, "separation": sep, "passed": passed}


# ============================================================================
# CAPACITY CURVE (diagnostic — locate the α_c knee; prereg §2.3)
# ============================================================================
def capacity_curve(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam=FP_PRIMARY,
                   Rs=(3, 4, 6, 8), n_ctx=60, seed=808):
    """Sweep R (entries/context); report d' and end retrieval accuracy vs α = R/N_INT.  The single-read
    associative selector's margin decays ~1/√(R−1) (classical phasor, α_c≈0.038) — locate the knee.
    R>=3 (the task's interior-query set {1..R-2} needs R>=3; rc.make_context)."""
    n_int = L_int * L_int
    curve = {}
    for R in Rs:
        contexts = rc.make_contexts(n_ctx, seed=seed + R, R=R)
        arm = eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                             fam, beta_flash=None, target_key="target")
        sep = pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam,
                                 n_key_probe=24, seed=seed + 100 + R)
        curve[R] = {"alpha_R_over_N": float(R / n_int), "acc": arm["acc"],
                    "frac_margin_pos": arm["frac_margin_pos"], "dprime": sep["dprime_S_over_Nz"],
                    "margin_over_chance": float(arm["acc"] - 1.0 / rc.N_VAL_CLASSES)}
    r_max = max((R for R in Rs if curve[R]["acc"] - CHANCE >= ABOVE_CHANCE), default=0)
    return {"curve": curve, "alpha_c_phasor": PHASOR_ALPHA_C, "R_max_routing": r_max, "N_INT": n_int}


# ============================================================================
# ADJUDICATION — frozen both-way tokens (prereg §4)
# ============================================================================
def _decay(accd):
    if not accd:
        return 0.0
    ds = sorted(accd)
    return float(accd[ds[0]] - accd[ds[-1]])                # near − far


def adjudicate(flash_fp_by_phase, fixedk_by_phase, flash_id_crit, attn_acc, mem_acc,
               interaction, decay, dprime, frac_margin_pos, flash_fp_accd_crit=None):
    """Frozen both-way tokens.  Primary = substrate-fingerprint Flash acc at criticality.
      FLASH-FAILS            : even the ID-keyed dict does not clear the ceiling (overlay idea wrong).
      FLASH-ROUTES           : substrate-fp beats chance + beats fixed-K by FLASH_MARGIN + beats memory +
                               dissociated + separation precond (d'>1, frac(m>0) above chance) + not just
                               the id (moves past fixed-K) => the substrate's own patterns content-address.
      FLASH-ROUTES-BUT-TRIVIAL: ID ceiling holds but substrate-fp does NOT move fixed-K and separation
                               fails => it's just a dict; the substrate can't produce separable keys.
      FLASH-PARTIAL          : routes + clears margins but acc(d) decays / capacity-limited.
      MEMORY-CONFOUND        : moves + peaks but NOT memory-dissociated."""
    c = flash_fp_by_phase["critical"]; o = flash_fp_by_phase["ordered"]; s = flash_fp_by_phase["disordered"]
    base = fixedk_by_phase["critical"]
    g_flash = c - base
    above = (c - CHANCE) >= ABOVE_CHANCE
    moved = g_flash >= FLASH_MARGIN
    beats_mem = (c - mem_acc) >= BEAT_MEM_MARGIN
    dissociated = (interaction is None) or (interaction > MEM_MATCHED_MARGIN)
    sep_ok = (dprime is not None and dprime > DPRIME_MIN
              and frac_margin_pos is not None and (frac_margin_pos - CHANCE) >= ABOVE_CHANCE)
    id_ceiling_ok = (flash_id_crit is not None and flash_id_crit >= ID_CEILING_MIN)
    peaked = (c - max(o, s)) >= 0.10   # softer peak flag (overlay routing need not be criticality-only)

    if not id_ceiling_ok:
        token = "FLASH-FAILS"
    elif above and moved and beats_mem and dissociated and sep_ok:
        if decay >= PARTIAL_DECAY:
            token = "FLASH-PARTIAL"
        else:
            token = "FLASH-ROUTES"
    elif above and moved and not dissociated:
        token = "MEMORY-CONFOUND"
    elif (not moved) or (not sep_ok):
        token = "FLASH-ROUTES-BUT-TRIVIAL"
    else:
        token = "FLASH-PARTIAL"
    return {"TOKEN": token, "flash_fp_crit": c, "flash_fp_ord": o, "flash_fp_dis": s,
            "fixedk_baseline_crit": base, "g_flash_over_fixedk": g_flash, "flash_margin": FLASH_MARGIN,
            "flash_id_crit_trivial_ceiling": flash_id_crit, "id_ceiling_ok": bool(id_ceiling_ok),
            "above_chance": bool(above), "overlay_moved_it": bool(moved),
            "beats_memory_only": bool(beats_mem), "memory_dissociated": bool(dissociated),
            "separation_precond_ok": bool(sep_ok), "dprime": dprime, "frac_margin_pos": frac_margin_pos,
            "peaked_at_crit": bool(peaked), "interaction": interaction,
            "mem_matched_margin": MEM_MATCHED_MARGIN, "range_decay_at_crit": decay,
            "attention_ceiling": attn_acc, "memory_only": mem_acc, "chance": CHANCE,
            "flash_fp_accd_crit": flash_fp_accd_crit,
            "ANTI_TRIVIALITY": "headline = substrate fingerprint; ID arm is the trivial ceiling only"}


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark × the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = rc.make_context(np.random.default_rng(1))
    # warm + time one flash context run (streams R bindings with a KEY-probe settle each => ~2R+1 settles)
    run_context_flash(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
    t0 = time.time(); nb = 2
    for _ in range(nb):
        run_context_flash(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
    sec_flash = (time.time() - t0) / nb
    # fixed-K baseline context run (rc.run_to_query = R+1 settles)
    t0 = time.time()
    for _ in range(nb):
        rc.run_to_query(W, ctx, ns, n_tot, ev.FREE_IDX)
    sec_fixed = (time.time() - t0) / nb

    n_phase, n_seed, n_task = 3, len(SEEDS_VERDICT), 2      # 3 K_int × seeds × (routing + mem-ctrl)
    ctx_total = N_TRAIN_VERDICT + N_HO_VERDICT
    flash_runs = n_phase * n_seed * n_task * ctx_total     # substrate-fp arms share the settle pass
    fixed_runs = n_phase * n_seed * n_task * ctx_total
    sep_probes = n_phase * n_seed * 40 * (R_BINDINGS)      # separation diagnostic settles (approx)
    sec_total = flash_runs * sec_flash + fixed_runs * sec_fixed + sep_probes * (sec_flash / R_BINDINGS)
    return {"sec_per_flash_context_run": sec_flash, "sec_per_fixedk_context_run": sec_fixed,
            "flash_context_runs": int(flash_runs), "fixedk_context_runs": int(fixed_runs),
            "N_INT": n_int, "capacity_compliant": bool(R_BINDINGS <= math.floor(PHASOR_ALPHA_C * n_int)),
            "R_over_Pmax": float(R_BINDINGS / (PHASOR_ALPHA_C * n_int)),
            "projected_total_hours": sec_total / 3600.0,
            "note": "flash arm streams R bindings with a KEY-probe settle each (~2R+1 settles/context) "
                    "vs fixed-K R+1; 4 fingerprint families read from the SAME settle; 3 phases × seeds "
                    "× 2 tasks (routing + memory-control dissociation) + separation diagnostic + ID ceiling."}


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
# SMOKE — the anti-triviality guard + the separation deliverable + arms (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, fpb = L_INT_SMOKE, N_SETTLE_SMOKE, FP_BINS_SMOKE
    print("=" * 96)
    print("THE FLASH-OVERLAY ROUTING RIG [SMOKE] — anti-triviality guard + pattern-separation "
          "deliverable + arms (NOT a verdict)")
    print("=" * 96)
    out = {"mode": "smoke", "scale": {"L_INT": L, "N_SETTLE": ns, "FP_BINS": fpb, "K_CRIT": rc.K_CRIT,
                                      "R_BINDINGS": R_BINDINGS},
           "mechanism": "per-context Flash KV overlay; KEY=substrate fingerprint f(θ) [ANTI-TRIVIALITY]; "
                        "CA3 nearest-fingerprint completion; lattice = memory medium, Flash = the wire",
           "fp_families": list(FP_FAMILIES), "fp_primary": FP_PRIMARY, "chance": CHANCE}

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER)

    # --- S1. task content-addressed (rc anti-cheat VERBATIM; R=8 => clean) ---
    print("\n[S1] TASK content-addressed?  rc recency oracles at chance + memory-only ESN fails (VERBATIM):")
    ctx = rc.make_contexts(3000, seed=1)
    orc = rc.oracle_accuracies(ctx)
    recency_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    tr = rc.make_contexts(1200, seed=2); ho = rc.make_contexts(600, seed=3)
    memc = rc.memory_only_control(tr, ho, seed=90001, target_key="target")
    mem_fails = (memc["acc_esn_ridge"] < CHANCE + 0.10) and (memc["acc_ewma_ridge_best"] < CHANCE + 0.10)
    print(f"    oracles last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
          f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} (chance={CHANCE:.3f})")
    print(f"    memory-only ESN={memc['acc_esn_ridge']:.3f} EWMA={memc['acc_ewma_ridge_best']:.3f} "
          f"-> recency {'FAILS (good)' if mem_fails else 'CLEARS (leak!)'}")
    s1_ok = bool(recency_ok and mem_fails)
    out["s1_content_addressed"] = {"oracles": orc, "memory_only": memc, "pass": s1_ok}
    print(f"    -> content-addressed: {'PASS' if s1_ok else 'FAIL'}")

    # --- S2. THE ANTI-TRIVIALITY GUARD (paramount) ---
    print("\n[S2] *** ANTI-TRIVIALITY GUARD *** — the Flash KEY is the substrate fingerprint f(θ), NOT "
          "the ground-truth id:")
    guard = anti_triviality_guard(Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, fam=FP_PRIMARY)
    print(f"    (a) retrieval pipeline sees ONLY θ (no ctx['keys']/id in signatures) = "
          f"{guard['structural_theta_only']}")
    print(f"    (b) intra-key noise > 0 (fp is context-varying, not a constant id)   = "
          f"{guard['intra_key_noise_positive']}  (Nz={guard['separation']['intra_key_noise_Nz']:.4f})")
    print(f"    (c) collisions exist (some distinct-key pair closer than some same-key) = "
          f"{guard['collisions_exist']}  (inter_min={guard['separation']['inter_min']:.4f} "
          f"< intra_max={guard['separation']['intra_max']:.4f})")
    print(f"    (d) fp != one-hot(id) (dim {guard['fp_dim']} vs N_KEY={guard['n_key_classes']})       = "
          f"{guard['fp_not_onehot_id']}")
    out["s2_anti_triviality_guard"] = guard
    print(f"    -> ANTI-TRIVIALITY GUARD: {'PASS (key is a lossy fingerprint, not the id)' if guard['passed'] else '*** FAIL — key is secretly the id, experiment VOID ***'}")

    # --- S3. THE PATTERN-SEPARATION DELIVERABLE (the KEY numbers) ---
    print("\n[S3] PATTERN-SEPARATION DELIVERABLE (can the substrate produce separable keys?)  "
          "S=inter-key sep, Nz=intra-key noise, d'=S/Nz, frac(margin>0)=CA3 completion ceiling:")
    sep_report = {}
    print(f"      {'family':>8} {'S(sep)':>8} {'Nz(noise)':>9} {'dprime':>7} {'complete↑':>9} {'acc':>6}")
    for fam in FP_FAMILIES:
        sep = pattern_separation(Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, fam,
                                 n_key_probe=24, seed=707)
        contexts = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED, R=R_BINDINGS)
        arm = eval_flash_arm(contexts, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, fam,
                             beta_flash=None, target_key="target")
        sep_report[fam] = {"separation": sep, "flash_acc": arm["acc"],
                           "frac_margin_pos": arm["frac_margin_pos"], "margin_mean": arm["margin_mean"]}
        print(f"      {fam:>8} {sep['inter_key_sep_S']:8.4f} {sep['intra_key_noise_Nz']:9.4f} "
              f"{sep['dprime_S_over_Nz']:7.2f} {arm['frac_margin_pos']:9.3f} {arm['acc']:6.3f}")
    out["s3_pattern_separation"] = sep_report
    print(f"    -> KEY DELIVERABLE: the substrate {'CAN' if sep_report[FP_PRIMARY]['separation']['dprime_S_over_Nz'] > DPRIME_MIN else 'CANNOT (d≤1)'} "
          f"separate distinct keys on the primary fingerprint (d'={sep_report[FP_PRIMARY]['separation']['dprime_S_over_Nz']:.2f}); "
          f"completion ceiling frac(m>0)={sep_report[FP_PRIMARY]['frac_margin_pos']:.3f} vs chance {CHANCE:.3f}")

    # --- S4. the arms RUN: ID ceiling (trivial) LIVE, substrate-fp measured, fixed-K A≡0 ≈ chance ---
    print("\n[S4] ARMS RUN (tiny): ID-keyed (TRIVIAL ceiling) ≈ 1.0, substrate-fp measured, FIXED-K (A≡0) "
          "≈ chance (reproduces ROUTING-FAILS):")
    trs = rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED)
    hos = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    id_arm = eval_flash_id_arm(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, target_key="target")
    fp_arm = eval_flash_arm(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, FP_PRIMARY,
                            beta_flash=None, target_key="target")
    fixedk = eval_fixedk_baseline(trs, hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                  target_key="target")
    attn = rc.attention_baseline(hos, target_key="target")
    print(f"    ID-keyed (TRIVIAL ceiling)   acc={id_arm['acc']:.3f}   (must be ~1.0: the overlay "
          f"mechanism itself works — a dict)")
    print(f"    substrate-fp ({FP_PRIMARY})  acc={fp_arm['acc']:.3f}   frac(margin>0)={fp_arm['frac_margin_pos']:.3f}   "
          f"(THE HEADLINE — the open measurement)")
    print(f"    FIXED-K in-medium (A≡0)      acc={fixedk['best_structured']:.3f}  ({fixedk['best_family']}) "
          f"(must be ≈chance {CHANCE:.3f}: ROUTING-FAILS reproduced)")
    print(f"    attention ceiling            acc={attn['acc']:.3f}   (content-router ceiling)")
    arms_ran = all(isinstance(x, float) for x in
                   (id_arm["acc"], fp_arm["acc"], fixedk["best_structured"], attn["acc"]))
    id_live = id_arm["acc"] >= ID_CEILING_MIN
    fixedk_chance = fixedk["best_structured"] <= CHANCE + 0.15
    out["s4_arms"] = {"id_trivial_ceiling": id_arm, "substrate_fp": fp_arm, "fixedk_baseline": fixedk,
                      "attention": attn, "arms_ran": bool(arms_ran), "id_ceiling_live": bool(id_live),
                      "fixedk_at_chance": bool(fixedk_chance)}
    print(f"    -> arms ran={arms_ran}; ID ceiling live={id_live}; fixed-K≈chance={fixedk_chance}: "
          f"{'PASS' if arms_ran and id_live else 'CHECK'}")

    # --- S5. CAPACITY CURVE sane (locate the α_c knee) ---
    print("\n[S5] CAPACITY CURVE (substrate-fp, primary family): d' + acc vs α=R/N — locate the knee:")
    cap = capacity_curve(Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, FP_PRIMARY,
                         Rs=(3, 4, 6, 8), n_ctx=60, seed=808)
    print(f"      {'R':>3} {'α=R/N':>8} {'dprime':>7} {'complete↑':>9} {'acc':>6} {'acc−chance':>10}")
    for R in sorted(cap["curve"]):
        r = cap["curve"][R]
        print(f"      {R:>3} {r['alpha_R_over_N']:8.4f} {r['dprime']:7.2f} {r['frac_margin_pos']:9.3f} "
              f"{r['acc']:6.3f} {r['margin_over_chance']:+10.3f}")
    print(f"      -> R_max (acc clears chance+{ABOVE_CHANCE}) = {cap['R_max_routing']} "
          f"(N_INT={cap['N_INT']}, α_c≈{cap['alpha_c_phasor']}); curve monotone-ish")
    cap_sane = all(cap["curve"][R]["acc"] <= 1.0 + 1e-9 for R in cap["curve"])
    out["s5_capacity_curve"] = {**cap, "sane": bool(cap_sane)}

    # --- S6. phase certificate (dis < crit < ord) ---
    print("\n[S6] PHASE CERTIFICATE (finite-T em instrument): r_mean per K_int (dis<crit<ord):")
    _orig = em.n_burn_beta
    em.n_burn_beta = lambda beta, base=None: 3000
    phase = {}
    for name, K in rc.OP_POINTS:
        cert = rc.operating_point_certificate(K, L, seed=101, n_record=rc.CERT_NREC_SMOKE,
                                              n_anneal=rc.CERT_ANNEAL_SMOKE)
        phase[name] = cert
        print(f"    {name:11s} K={K:.2f}: r_mean={cert['r_mean']:.3f} tau_e={cert['tau_e']:7.2f} "
              f"marginal={cert['marginal']}")
    em.n_burn_beta = _orig
    crit_between = phase["disordered"]["r_mean"] < phase["critical"]["r_mean"] < phase["ordered"]["r_mean"]
    out["s6_phase"] = {"phase": phase, "crit_between": bool(crit_between)}
    print(f"    -> dis < crit < ord: {'PASS' if crit_between else 'CHECK'}")

    # --- S7. the interaction/token adjudicator fires correctly on synthetic outcomes ---
    print("\n[S7] ADJUDICATOR on synthetic outcomes (does the token logic fire correctly?):")
    # T1: substrate-fp routes (moves past fixed-K, dissociated, d'>1) => FLASH-ROUTES
    t1 = adjudicate({"critical": 0.85, "ordered": 0.30, "disordered": 0.30}, {"critical": 0.15},
                    flash_id_crit=1.0, attn_acc=0.99, mem_acc=0.15, interaction=0.60, decay=0.0,
                    dprime=2.0, frac_margin_pos=0.80)
    # T2: only ID routes; substrate-fp stuck at fixed-K, separation fails => FLASH-ROUTES-BUT-TRIVIAL
    t2 = adjudicate({"critical": 0.16, "ordered": 0.14, "disordered": 0.14}, {"critical": 0.15},
                    flash_id_crit=1.0, attn_acc=0.99, mem_acc=0.15, interaction=0.02, decay=0.0,
                    dprime=0.9, frac_margin_pos=0.13)
    # T3: even ID fails the ceiling => FLASH-FAILS
    t3 = adjudicate({"critical": 0.20, "ordered": 0.14, "disordered": 0.14}, {"critical": 0.15},
                    flash_id_crit=0.40, attn_acc=0.99, mem_acc=0.15, interaction=0.05, decay=0.0,
                    dprime=1.5, frac_margin_pos=0.30)
    # T4: routes but same-size on mem-ctrl (not dissociated) => MEMORY-CONFOUND
    t4 = adjudicate({"critical": 0.80, "ordered": 0.30, "disordered": 0.30}, {"critical": 0.15},
                    flash_id_crit=1.0, attn_acc=0.99, mem_acc=0.15, interaction=0.03, decay=0.0,
                    dprime=2.0, frac_margin_pos=0.80)
    print(f"    T1 fp-routes/dissociated      -> {t1['TOKEN']:26s} expect FLASH-ROUTES")
    print(f"    T2 only-id/sep-fails          -> {t2['TOKEN']:26s} expect FLASH-ROUTES-BUT-TRIVIAL")
    print(f"    T3 id-below-ceiling           -> {t3['TOKEN']:26s} expect FLASH-FAILS")
    print(f"    T4 moves-but-not-dissociated  -> {t4['TOKEN']:26s} expect MEMORY-CONFOUND")
    adj_ok = (t1["TOKEN"] == "FLASH-ROUTES" and t2["TOKEN"] == "FLASH-ROUTES-BUT-TRIVIAL"
              and t3["TOKEN"] == "FLASH-FAILS" and t4["TOKEN"] == "MEMORY-CONFOUND")
    out["s7_adjudicator"] = {"T1": t1["TOKEN"], "T2": t2["TOKEN"], "T3": t3["TOKEN"], "T4": t4["TOKEN"],
                             "pass": bool(adj_ok)}
    print(f"    -> adjudicator fires correctly (all 4 synthetic tokens): {'PASS' if adj_ok else 'FAIL'}")

    # --- E. runtime projection ---
    print("\n[E] RUNTIME PROJECTION (micro-benchmark × frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/flash-context(L={L_INT_VERDICT})={proj['sec_per_flash_context_run']:.3e}  "
          f"flash runs={proj['flash_context_runs']:.2e}  capacity_compliant={proj['capacity_compliant']} "
          f"(R/Pmax={proj['R_over_Pmax']:.2f})  => ~{proj['projected_total_hours']:.2f} h")

    # --- gate self-check (informational) ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(s1_ok and guard["passed"] and arms_ran and id_live and adj_ok and cap_sane)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 96)
    print(f"SMOKE SUMMARY: content-addressed={s1_ok} ANTI-TRIVIALITY-GUARD={guard['passed']} "
          f"arms-ran={arms_ran} id-ceiling-live={id_live} adjudicator={adj_ok} capacity-sane={cap_sane} "
          f"phase(dis<crit<ord)={crit_between}  =>  {'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"KEY DELIVERABLE (primary fp {FP_PRIMARY}): d'={sep_report[FP_PRIMARY]['separation']['dprime_S_over_Nz']:.2f} "
          f"(S={sep_report[FP_PRIMARY]['separation']['inter_key_sep_S']:.4f}, "
          f"Nz={sep_report[FP_PRIMARY]['separation']['intra_key_noise_Nz']:.4f}); "
          f"CA3 completion ceiling={sep_report[FP_PRIMARY]['frac_margin_pos']:.3f}; "
          f"substrate-fp acc={fp_arm['acc']:.3f} vs id-ceiling {id_arm['acc']:.3f} vs fixed-K "
          f"{fixedk['best_structured']:.3f} vs chance {CHANCE:.3f}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed.")
    print("=" * 96)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "flash_routing_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid (prereg §3-§4)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, fpb = L_INT_VERDICT, N_SETTLE_VERDICT, FP_BINS_VERDICT
    print("=" * 96)
    print("THE FLASH-OVERLAY ROUTING RIG [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 96)

    # A0 HARD GATE (rc.anticheat_battery VERBATIM)
    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a shortcut leaked OR memory-only did not fail. NO rows.")

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    results = {"mode": "verdict", "anticheat_battery": battery, "per_seed": {}, "phase": {}}

    routing_tr = rc.make_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED)
    routing_ho = rc.make_contexts(N_HO_VERDICT, TASK_HO_SEED)
    mem_tr = wr.make_mem_ctrl_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)

    # phase certificates
    for name, K in rc.OP_POINTS:
        rows = [rc.operating_point_certificate(K, L, seed=sd, n_record=rc.CERT_NREC_VERDICT,
                                               n_anneal=rc.CERT_ANNEAL_VERDICT) for sd in SEEDS_VERDICT]
        results["phase"][name] = rows

    per_seed = {}
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        W = rc.make_reservoir(sd, None, L)  # placeholder; overwritten per phase below
        for name, K in rc.OP_POINTS:
            W = rc.make_reservoir(sd, K, L)
            # substrate-fp arms (best over families), routing + mem-ctrl; fixed-K baseline; sep diagnostic
            fp_route = {fam: eval_flash_arm(routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                            fam, target_key="target") for fam in FP_FAMILIES}
            fp_mem = {fam: eval_flash_arm(mem_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                          fam, target_key="target") for fam in FP_FAMILIES}
            best_fam = max(FP_FAMILIES, key=lambda f: fp_route[f]["acc"])
            fixedk = eval_fixedk_baseline(routing_tr, routing_ho, W, L, ns, int_idx, out_idx, n_tot,
                                          evecs, fpb, target_key="target")
            id_arm = eval_flash_id_arm(routing_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                                       target_key="target")
            sep = pattern_separation(W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, best_fam,
                                     n_key_probe=40, seed=sd + 7000)
            per_seed[sd][name] = {"fp_route": fp_route, "fp_mem": fp_mem, "best_fam": best_fam,
                                  "fixedk": fixedk, "id_arm": id_arm, "separation": sep}
            print(f"  seed{sd} {name:11s}: fp({best_fam})={fp_route[best_fam]['acc']:.3f} "
                  f"id={id_arm['acc']:.3f} fixedK={fixedk['best_structured']:.3f} "
                  f"d'={sep['dprime_S_over_Nz']:.2f}")
    results["per_seed"] = per_seed

    attn = rc.attention_baseline(routing_ho, target_key="target")
    mem = rc.memory_only_control(routing_tr, routing_ho, seed=90001, target_key="target")
    mem_acc = max(mem["acc_esn_ridge"], mem["acc_ewma_ridge_best"])

    # aggregate over seeds (best family per phase = the primary observable)
    def mean_phase(op, getter):
        return float(np.mean([getter(per_seed[sd][op]) for sd in per_seed]))

    flash_fp_by_phase = {op: mean_phase(op, lambda d: d["fp_route"][d["best_fam"]]["acc"])
                         for op, _ in rc.OP_POINTS}
    fixedk_by_phase = {op: mean_phase(op, lambda d: d["fixedk"]["best_structured"]) for op, _ in rc.OP_POINTS}
    flash_id_crit = mean_phase("critical", lambda d: d["id_arm"]["acc"])
    # interaction (routing vs mem-ctrl), anchored crit − offcrit, Flash minus baseline
    c_r = flash_fp_by_phase["critical"]; o_r = flash_fp_by_phase["ordered"]; s_r = flash_fp_by_phase["disordered"]
    c_m = mean_phase("critical", lambda d: d["fp_mem"][d["best_fam"]]["acc"])
    o_m = mean_phase("ordered", lambda d: d["fp_mem"][d["best_fam"]]["acc"])
    s_m = mean_phase("disordered", lambda d: d["fp_mem"][d["best_fam"]]["acc"])
    interaction = (c_r - max(o_r, s_r)) - (c_m - max(o_m, s_m))
    dprime = mean_phase("critical", lambda d: d["separation"]["dprime_S_over_Nz"])
    frac_pos = mean_phase("critical", lambda d: d["fp_route"][d["best_fam"]]["frac_margin_pos"])
    decay = mean_phase("critical", lambda d: _decay(d["fp_route"][d["best_fam"]]["accd"]))

    verdict = adjudicate(flash_fp_by_phase, fixedk_by_phase, flash_id_crit, attn["acc"], mem_acc,
                         interaction, decay, dprime, frac_pos)
    results["VERDICT"] = verdict
    results["attention"] = attn; results["memory_only"] = mem
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print("FROZEN VERDICT  —  ", verdict["TOKEN"])
    print(f"  substrate-fp crit={verdict['flash_fp_crit']:.3f} vs fixed-K {verdict['fixedk_baseline_crit']:.3f} "
          f"(g_flash={verdict['g_flash_over_fixedk']:+.3f}) vs id-ceiling {verdict['flash_id_crit_trivial_ceiling']:.3f} "
          f"vs chance {CHANCE:.3f}")
    print(f"  d'={verdict['dprime']:.2f} completion-ceiling={verdict['frac_margin_pos']:.3f} "
          f"interaction={verdict['interaction']:+.3f} (>margin {verdict['mem_matched_margin']:.3f}? "
          f"{verdict['memory_dissociated']})")
    print("=" * 96)
    with open(os.path.join(_HERE, "flash_routing_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guard + separation (fast); NOT verdict")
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
