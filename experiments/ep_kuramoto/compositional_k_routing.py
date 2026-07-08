#!/usr/bin/env python3
"""
THE COMPOSITIONAL-K DOOR-STATUS CONTROL — was ROUTING-FAILS a fact about the GENERIC/random K?

BUILD + SMOKE + GATE ONLY.  This rig does NOT fire the verdict.  It reports the launch command +
projected runtime.  The verdict grid is GATED (`--run` refuses until docs/COMPOSITIONAL_K_PREREG_2026-
07-08.md is committed clean AND the A0 anti-cheat battery passes).  Implements that prereg (frozen §1-§8).

------------------------------------------------------------------------------------------------
THE QUESTION (the ONLY thing this decides — prereg §0):
  All nine frozen in-medium routing FAILs ran on a GENERIC coupling matrix — a uniform-critical 2D-XY
  torus (K_int on every bond) + a per-seed RANDOM input projection.  The medium had NO addressing
  structure keyed to the task's symbol vocabulary.  resonance_model Exp-151 built a COMPOSITIONAL
  K-field (K_total = K_base + K_pos + K_word) and got semantic structure a uniform K did not
  (POS_WORD gap +0.080) — but never ran the adversarial cross-context controls that killed the nine.
  Was ROUTING-FAILS a fact about the TASK under the in-medium constraint, or about the GENERIC K?

THE MANIPULATION (prereg §1): the ONLY thing that changes is the reservoir coupling W.
  generic-K       = routing_check.make_reservoir  VERBATIM   (random W_in + uniform torus K_int).
  compositional-K = the SAME object + an ADDITIVE field  ΔK = K_pos + K_word  (K = K_base+K_pos+K_word,
                    faithful to Exp-151), same seed => byte-identical W_in + readout init + torus base.
  Everything else — task, anti-cheat A0, the §11 2x2 dissociation adjudicator, attention, memory-only —
  is routing_check, VERBATIM (imported, never edited; make_reservoir rebound via save/restore only).

*** ANTI-SMUGGLING (prereg §2, PARAMOUNT) ***
  The K may know the VOCABULARY (PHI_KEY / PHI_VAL code tables); it may NEVER know a per-context
  KEY->VALUE binding.  It structurally cannot (bindings are per-context i.i.d. random; W is fixed).
  Enforced: A-i no-binding signature; A-ii binding-invariance (byte-identical W across disjoint corpora);
  A-iii band cross-independence (key term = f(PHI_KEY) only, val term = f(PHI_VAL) only, no pairing);
  A-iv fake-binding null.  A breach => CONTROL-VOID, never a routing claim.

FROZEN both-way door-status tokens (prereg §4), layered on rc's VERBATIM inner dissociation verdict:
  CONTROL-VOID           : generic baseline did NOT reproduce ROUTING-FAILS, or anti-smuggling breached.
  COMPOSITIONAL-K-ROUTES : compositional inner verdict = ROUTING-AT-CRITICALITY where generic FAILS =>
                           the in-medium door REOPENS (the addressing structure was load-bearing).
  DOOR-STAYS-CLOSED      : compositional crit still at chance (base in {ROUTING-FAILS, ROUTING-FLAT}) =>
                           the closure is airtight; generic K was not the issue.
  PARTIAL                : compositional clears chance but not the full ROUTING-AT-CRITICALITY bar.

Run:  python3 compositional_k_routing.py                     # SMOKE (default): builds + anti-smuggling +
                                                             #   baseline-reproduces + arm + adjudicator
      python3 compositional_k_routing.py --run --confirm-verdict   # GATED verdict (refuses until committed)
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
for _p in (_HERE, _EP_VEHICLE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import edge_memory_v2 as em          # finite-T QLRO instrument (torus indexing + direct-r sanity)
import routing_check as rc           # task + reservoir + anti-cheat + attention + memory + adjudicator (VERBATIM)

ev = rc.ev                           # the ep_vehicle T=0 physics module (rebound by rc.patch_ev)

# The captured ORIGINAL generic-K builder.  build_compositional_reservoir calls THIS (never rc.make_reservoir,
# which may be rebound to the compositional builder during an arm eval => would recurse).
_ORIG_MAKE_RESERVOIR = rc.make_reservoir

PREREG = "docs/COMPOSITIONAL_K_PREREG_2026-07-08.md"

# ============================================================================
# SCALES (task VERBATIM from rc; smoke tiny — machinery only)
# ============================================================================
L_INT_SMOKE = 6                      # N_INT=36 (tiny; machinery only, NOT a verdict)
N_SETTLE_SMOKE = 30
N_TRAIN_SMOKE = 200
N_HO_SMOKE = 120
EP_EPOCHS_SMOKE = 2

L_INT_VERDICT = rc.L_INT_VERDICT     # 10 => N_INT=100 (VERBATIM)
N_SETTLE_VERDICT = rc.N_SETTLE_VERDICT
N_TRAIN_VERDICT = rc.N_TRAIN_CTX_VERDICT
N_HO_VERDICT = rc.N_HO_CTX_VERDICT
EP_EPOCHS_VERDICT = rc.EP_EPOCHS_VERDICT
SEEDS_VERDICT = rc.SEEDS_VERDICT     # [101, 102, 103]
OP_POINTS = rc.OP_POINTS
CHANCE = rc.CHANCE
TASK_ROUTING = rc.TASK_ROUTING
TASK_MEMORY = rc.TASK_MEMORY
TASKS = rc.TASKS

TASK_TRAIN_SEED = 88001              # fresh (NOT rc's 71001/71002)
TASK_HO_SEED = 88002

# ============================================================================
# COMPOSITIONAL FIELD CONSTANTS (FROZEN — prereg §7)
# ============================================================================
KPOS_AMP = 0.15                      # zero-mean torus positional field, fraction of K_int (mean preserved)
KWORD_AMP = 0.30                     # per-vocabulary addressing amplitude (== rc.W_IN_SCALE)
GEOM_SEED = 8908                     # anchor/partition placement — GEOMETRY ONLY, never a binding

# adjudicator thresholds VERBATIM from rc (NO new magic numbers) — prereg §4
ABOVE_CHANCE = rc.ABOVE_CHANCE       # 0.10
MEM_MATCHED_MARGIN = rc.MEM_MATCHED_MARGIN   # chance + 0.10 = 0.225

# task layout (VERBATIM from rc)
N_KEY_OSC = rc.N_KEY_OSC             # 6
N_VAL_OSC = rc.N_VAL_OSC             # 6
N_IN = rc.N_IN                       # 12
N_KEY_CLASSES = rc.N_KEY_CLASSES     # 24
N_VAL_CLASSES = rc.N_VAL_CLASSES     # 8
KEY_SLC = rc.KEY_SLC                 # slice(0, 6)
VAL_SLC = rc.VAL_SLC                 # slice(6, 12)


# ============================================================================
# THE COMPOSITIONAL FIELD  ΔK = K_pos + K_word  (pure fn of vocabulary + geometry; NO binding)
# ============================================================================
def _grid_coords(L):
    """Torus site s -> (row, col), matching em.lattice_neighbors idx = r*L + c (:160-169)."""
    s = np.arange(L * L)
    return s // L, s % L


def _pos_field(L):
    """K_pos site field f(s) = cos(2 pi r / L) + cos(2 pi c / L), forced EXACTLY zero-mean (so the
    torus-bond modulation preserves the mean torus coupling => the phase certificate is unmoved)."""
    r, c = _grid_coords(L)
    f = np.cos(2.0 * np.pi * r / L) + np.cos(2.0 * np.pi * c / L)
    return f - f.mean()              # exact zero-mean over the torus


def _toroidal_nearest_anchor(L, n_classes, geom_seed):
    """Partition the L x L torus into n_classes contiguous TERRITORIES (positional structure): place
    n_classes anchor sites (fixed, from geom_seed) and label each site by its toroidal-nearest anchor.
    Pure fn of (L, n_classes, geom_seed) — geometry only, NEVER a binding."""
    rng = np.random.default_rng(geom_seed)
    ar = rng.integers(0, L, size=n_classes)
    ac = rng.integers(0, L, size=n_classes)
    r, c = _grid_coords(L)
    dr = np.abs(r[:, None] - ar[None, :]); dr = np.minimum(dr, L - dr)     # toroidal wrap
    dc = np.abs(c[:, None] - ac[None, :]); dc = np.minimum(dc, L - dc)
    d2 = dr * dr + dc * dc
    return np.argmin(d2, axis=1)     # site -> class label in {0..n_classes-1}


def _key_addr(L, key_codes, geom_seed):
    """K_word IDENTITY band: (N_KEY_OSC, N_INT) addressing, key_addr[o,s] = cos(key_codes[a(s)][o]),
    a(s) = key-territory anchor.  DEPENDS ON key_codes ONLY (never PHI_VAL, never any binding)."""
    a = _toroidal_nearest_anchor(L, key_codes.shape[0], geom_seed)         # key anchors: geom_seed
    return np.cos(key_codes[a]).T                                          # (N_KEY_OSC, N_INT)


def _val_addr(L, val_codes, geom_seed):
    """K_word VALUE band: (N_VAL_OSC, N_INT) addressing, val_addr[o',s] = cos(val_codes[b(s)][o']),
    b(s) = value-territory anchor from an INDEPENDENT stream (geom_seed+1).  DEPENDS ON val_codes ONLY."""
    b = _toroidal_nearest_anchor(L, val_codes.shape[0], geom_seed + 1)     # value anchors: geom_seed+1
    return np.cos(val_codes[b]).T                                          # (N_VAL_OSC, N_INT)


def compositional_delta(K_int, L, key_codes=None, val_codes=None, geom_seed=GEOM_SEED):
    """The ADDITIVE compositional field ΔK = K_pos + K_word on the full (N_tot x N_tot) coupling.
    PURE function of (K_int, L, key_codes, val_codes, geom_seed) — the VOCABULARY + geometry.  Takes NO
    context / binding (anti-smuggling A-i).  Symmetric; zero on the diagonal and on all bonds it does
    not touch (readout / input-input)."""
    if key_codes is None:
        key_codes = rc.PHI_KEY
    if val_codes is None:
        val_codes = rc.PHI_VAL
    n_int = L * L
    n_tot = N_IN + n_int + rc.N_OUT
    int_idx = np.arange(N_IN, N_IN + n_int)
    dW = np.zeros((n_tot, n_tot))

    # --- K_pos: zero-mean positional field on the TORUS bonds (a K-field on the medium) ---
    f = _pos_field(L)                                                      # (n_int,), exact zero-mean
    for gi, gj in rc._internal_bonds_global(L):                           # global torus bond list (VERBATIM)
        si, sj = gi - N_IN, gj - N_IN
        d = KPOS_AMP * K_int * 0.5 * (f[si] + f[sj])
        dW[gi, gj] += d; dW[gj, gi] += d

    # --- K_word: per-vocabulary ADDRESSING added to input->torus (identity band + value band) ---
    kaddr = _key_addr(L, key_codes, geom_seed)                            # (N_KEY_OSC, n_int)
    vaddr = _val_addr(L, val_codes, geom_seed)                            # (N_VAL_OSC, n_int)
    for o in range(N_KEY_OSC):                                            # key-band osc idx 0..5
        gi = o
        for k in range(n_int):
            w = KWORD_AMP * kaddr[o, k]
            dW[gi, int_idx[k]] += w; dW[int_idx[k], gi] += w
    for oo in range(N_VAL_OSC):                                           # value-band osc idx 6..11
        gi = N_KEY_OSC + oo
        for k in range(n_int):
            w = KWORD_AMP * vaddr[oo, k]
            dW[gi, int_idx[k]] += w; dW[int_idx[k], gi] += w
    np.fill_diagonal(dW, 0.0)
    return dW


def build_compositional_reservoir(seed, K_int, L):
    """The compositional-K reservoir: generic-K baseline (VERBATIM) + ΔK = K_pos + K_word.  Signature
    matches rc.make_reservoir(seed, K_int, L) so rc.eval_substrate_arm runs on it UNCHANGED.  Takes NO
    context/binding (anti-smuggling A-i).  Calls the CAPTURED original builder (never the possibly-
    rebound rc.make_reservoir)."""
    W = _ORIG_MAKE_RESERVOIR(seed, K_int, L)                              # random W_in + uniform torus K_int
    W = W + compositional_delta(K_int, L)                                 # + K_pos + K_word (vocabulary+geom)
    np.fill_diagonal(W, 0.0)
    return W


def _build_with_fake_binding(binding, seed, K_int, L):
    """PARANOID anti-smuggling probe (A-iv): a wrapper that WOULD accept a key->value binding table.
    The real builder discards it => identical W for any `binding`.  Proves no binding path exists."""
    _ = binding                                                          # deliberately unused
    return build_compositional_reservoir(seed, K_int, L)


# ============================================================================
# ANTI-SMUGGLING BATTERY (prereg §2) — A-ii / A-iii / A-iv (+ A0 via rc)
# ============================================================================
def _int_block(W, L):
    idx = np.arange(N_IN, N_IN + L * L)
    return W[np.ix_(idx, idx)]


def _keyband_to_int(W, L):
    return W[np.ix_(np.arange(0, N_KEY_OSC), np.arange(N_IN, N_IN + L * L))]


def _valband_to_int(W, L):
    return W[np.ix_(np.arange(N_KEY_OSC, N_IN), np.arange(N_IN, N_IN + L * L))]


def anti_smuggling_battery(L, verbose=True):
    K = rc.K_CRIT
    rng = np.random.default_rng(9)

    # A-ii: byte-identical W across two DISJOINT context corpora drawn between the builds
    corpus_a = rc.make_contexts(500, seed=int(rng.integers(1, 1 << 30)))
    W1 = build_compositional_reservoir(101, K, L)
    corpus_b = rc.make_contexts(500, seed=int(rng.integers(1, 1 << 30)))
    W2 = build_compositional_reservoir(101, K, L)
    binding_invariant = bool(np.array_equal(W1, W2))
    corpora_disjoint = bool(any(not np.array_equal(a["vals"], b["vals"])
                                for a, b in zip(corpus_a, corpus_b)))     # the corpora really differ

    # ΔK is genuinely nonzero (the manipulation is real)
    d = compositional_delta(K, L)
    delta_nonzero = bool(np.any(np.abs(d) > 1e-12))

    # A-iii: band cross-independence.  Permute PHI_VAL rows -> KEY band unchanged, VAL band changes;
    #        permute PHI_KEY rows -> VAL band unchanged, KEY band changes.
    perm_val = np.random.default_rng(1).permutation(N_VAL_CLASSES)
    perm_key = np.random.default_rng(2).permutation(N_KEY_CLASSES)
    d_valperm = compositional_delta(K, L, key_codes=rc.PHI_KEY, val_codes=rc.PHI_VAL[perm_val])
    d_keyperm = compositional_delta(K, L, key_codes=rc.PHI_KEY[perm_key], val_codes=rc.PHI_VAL)
    Wref = build_compositional_reservoir(101, K, L)
    Wvp = _ORIG_MAKE_RESERVOIR(101, K, L) + d_valperm
    Wkp = _ORIG_MAKE_RESERVOIR(101, K, L) + d_keyperm
    key_indep_of_val = bool(np.array_equal(_keyband_to_int(Wref, L), _keyband_to_int(Wvp, L))
                            and not np.array_equal(_valband_to_int(Wref, L), _valband_to_int(Wvp, L)))
    val_indep_of_key = bool(np.array_equal(_valband_to_int(Wref, L), _valband_to_int(Wkp, L))
                            and not np.array_equal(_keyband_to_int(Wref, L), _keyband_to_int(Wkp, L)))

    # A-iv: fake-binding null — two DIFFERENT key->value tables produce identical W
    b1 = {int(k): int(v) for k, v in enumerate(np.random.default_rng(3).integers(0, N_VAL_CLASSES, N_KEY_CLASSES))}
    b2 = {int(k): int(v) for k, v in enumerate(np.random.default_rng(4).integers(0, N_VAL_CLASSES, N_KEY_CLASSES))}
    fake_binding_null = bool(b1 != b2
                             and np.array_equal(_build_with_fake_binding(b1, 101, K, L),
                                                _build_with_fake_binding(b2, 101, K, L)))

    passed = bool(binding_invariant and corpora_disjoint and delta_nonzero
                  and key_indep_of_val and val_indep_of_key and fake_binding_null)
    rep = {"A_ii_binding_invariant": binding_invariant, "corpora_actually_disjoint": corpora_disjoint,
           "delta_nonzero": delta_nonzero, "delta_max_abs": float(np.max(np.abs(d))),
           "A_iii_key_indep_of_val": key_indep_of_val, "A_iii_val_indep_of_key": val_indep_of_key,
           "A_iv_fake_binding_null": fake_binding_null, "passed": passed}
    if verbose:
        print("\n[AS] ANTI-SMUGGLING BATTERY (the K knows VOCABULARY, never a per-context binding):")
        print(f"    A-ii  binding-invariant (byte-identical W across disjoint corpora) : {binding_invariant} "
              f"(corpora differ: {corpora_disjoint})")
        print(f"    ΔK nonzero (max|ΔK|={rep['delta_max_abs']:.3f})                          : {delta_nonzero}")
        print(f"    A-iii key band f(PHI_KEY) only (val-perm leaves key band fixed)     : {key_indep_of_val}")
        print(f"    A-iii val band f(PHI_VAL) only (key-perm leaves val band fixed)     : {val_indep_of_key}")
        print(f"    A-iv  fake-binding null (2 different key->value tables => same W)    : {fake_binding_null}")
        print(f"  [AS] => {'PASS' if passed else 'FAIL (a positive would be smuggled => CONTROL-VOID)'}")
    return passed, rep


# ============================================================================
# PHASE PRESERVATION (prereg §6.1) — mean torus coupling exact + direct-r sanity
# ============================================================================
def phase_preservation(L, verbose=True):
    K = rc.K_CRIT
    Wc = build_compositional_reservoir(101, K, L)
    Wu = _ORIG_MAKE_RESERVOIR(101, K, L)
    Tc = _int_block(Wc, L); Tu = _int_block(Wu, L)
    PI, PJ, _n = em.lattice_neighbors(L)
    mean_comp = float(np.mean([Tc[i, j] for i, j in zip(PI, PJ)]))
    mean_unif = float(np.mean([Tu[i, j] for i, j in zip(PI, PJ)]))
    mean_exact = bool(abs(mean_comp - K) < 1e-9 and abs(mean_unif - K) < 1e-9)

    # direct r (informational): em.run_generic on the torus block (absolute weights => beta=1.0)
    rc_comp = em.run_generic(Tc, beta=1.0, seed=101, n_record=400)
    rc_unif = em.run_generic(Tu, beta=1.0, seed=101, n_record=400)
    dr = abs(rc_comp["r_mean"] - rc_unif["r_mean"])
    r_close = bool(dr < 0.15)
    passed = bool(mean_exact)                                             # the HARD gate = exact mean coupling
    rep = {"mean_torus_coupling_comp": mean_comp, "mean_torus_coupling_unif": mean_unif,
           "K_int": K, "mean_exact_equal_Kint": mean_exact,
           "direct_r_comp": rc_comp["r_mean"], "direct_r_unif": rc_unif["r_mean"],
           "direct_r_abs_diff": dr, "direct_r_close": r_close, "passed": passed}
    if verbose:
        print("\n[PP] PHASE PRESERVATION (K_pos is zero-mean => operating point unmoved):")
        print(f"    mean torus coupling: comp={mean_comp:.6f} unif={mean_unif:.6f} (K_int={K}) "
              f"-> exact== {mean_exact}")
        print(f"    direct torus r (em.run_generic): comp={rc_comp['r_mean']:.3f} unif={rc_unif['r_mean']:.3f} "
              f"(|Δ|={dr:.3f} < 0.15 -> {r_close}) [informational]")
        print(f"  [PP] => {'PASS (phase preserved)' if passed else 'FAIL (mean coupling moved!)'}")
    return passed, rep


# ============================================================================
# ARM RUNNER — rc.eval_substrate_arm + rc.adjudicate_dissociation, VERBATIM, per builder
# ============================================================================
class _reservoir_builder:
    """Save/restore rebind of rc.make_reservoir (the patch_ev / critical-carry idiom).  rc is UNCHANGED
    on disk; the swap lasts only for the duration of the arm eval.  `None` builder => the ORIGINAL."""
    def __init__(self, builder):
        self.builder = builder if builder is not None else _ORIG_MAKE_RESERVOIR

    def __enter__(self):
        self._saved = rc.make_reservoir
        rc.make_reservoir = self.builder
        return self

    def __exit__(self, *exc):
        rc.make_reservoir = self._saved
        return False


def run_arm_dissociation(builder, L, n_settle, train_ctx, ho_ctx, ep_epochs, seeds, attn, mem, verbose=True,
                         tag=""):
    """One ARM (generic OR compositional): rc.eval_substrate_arm VERBATIM over op-points x seeds x both
    tasks (ridge + EP), then rc.adjudicate_dissociation VERBATIM.  Reservoir injected via the save/restore
    rebind.  attn/mem are task-only comparators (identical for both arms) computed once and passed in."""
    per_seed = {}
    with _reservoir_builder(builder):
        for sd in seeds:
            per_seed[sd] = {}
            for name, K in OP_POINTS:
                r = rc.eval_substrate_arm(sd, K, L, n_settle, train_ctx, ho_ctx,
                                          ep_epochs=ep_epochs, do_ep=True, tasks=TASKS)
                per_seed[sd][name] = r
                if verbose:
                    print(f"    [{tag}] seed{sd} {name:11s}: ROUT EP={r[TASK_ROUTING]['acc_ep']:.3f} "
                          f"ridge={r[TASK_ROUTING]['acc_ridge']:.3f} | MEM EP={r[TASK_MEMORY]['acc_ep']:.3f}")
    per_seed_routing = {sd: {op: per_seed[sd][op][TASK_ROUTING] for op, _ in OP_POINTS} for sd in per_seed}
    per_seed_mem = {sd: {op: per_seed[sd][op][TASK_MEMORY] for op, _ in OP_POINTS} for sd in per_seed}
    dissoc = rc.adjudicate_dissociation(per_seed_routing, per_seed_mem, attn, mem)
    return dissoc, per_seed


# ============================================================================
# DOOR-STATUS ADJUDICATOR (prereg §4) — frozen both-way tokens, layered on rc's inner verdict
# ============================================================================
def _base_token(dissoc):
    """The rc inner base routing token, stripped of any seed-removal-flip annotation."""
    return str(dissoc["base_routing_token"]).split(" (seed-removal")[0]


def _inner_token(dissoc):
    return str(dissoc["DISSOCIATION_VERDICT"]).split(" (seed-removal")[0]


def door_status(comp_dissoc, gen_dissoc, antismuggling_ok):
    """FROZEN both-way outer token comparing the two arms.  Inner tokens are rc's VERBATIM dissociation
    verdicts.  Thresholds = rc's frozen constants (ABOVE_CHANCE=0.10; the ROUTING-AT-CRITICALITY bar
    already folds in peak/approach/beat-memory/interaction)."""
    gen_base = _base_token(gen_dissoc)
    gen_crit = gen_dissoc["routing_task"]["crit_ep"]
    gen_reproduces_fails = bool(gen_base == "ROUTING-FAILS"
                                and (gen_crit - CHANCE) < ABOVE_CHANCE)

    comp_inner = _inner_token(comp_dissoc)
    comp_base = _base_token(comp_dissoc)
    comp_crit = comp_dissoc["routing_task"]["crit_ep"]
    comp_above = (comp_crit - CHANCE) >= ABOVE_CHANCE
    comp_routes = bool(comp_inner == "ROUTING-AT-CRITICALITY")            # the full bar (rc-folded)

    if (not antismuggling_ok) or (not gen_reproduces_fails):
        reason = ("anti-smuggling breached" if not antismuggling_ok
                  else f"generic baseline did NOT reproduce ROUTING-FAILS (base={gen_base}, crit={gen_crit:.3f})")
        token = "CONTROL-VOID"
    elif comp_routes:
        token = "COMPOSITIONAL-K-ROUTES"
        reason = "compositional inner verdict = ROUTING-AT-CRITICALITY where generic FAILS"
    elif (not comp_above) and comp_base in ("ROUTING-FAILS", "ROUTING-FLAT"):
        token = "DOOR-STAYS-CLOSED"
        reason = f"compositional crit at chance ({comp_crit:.3f}); base={comp_base}"
    else:
        token = "PARTIAL"
        reason = (f"compositional above chance ({comp_crit:.3f}) but inner={comp_inner} "
                  f"(not full ROUTING-AT-CRITICALITY)")
    return {"DOOR_STATUS": token, "reason": reason,
            "generic_reproduces_ROUTING_FAILS": gen_reproduces_fails,
            "generic_base_token": gen_base, "generic_crit_ep": gen_crit,
            "compositional_inner_token": comp_inner, "compositional_base_token": comp_base,
            "compositional_crit_ep": comp_crit, "compositional_above_chance": comp_above,
            "anti_smuggling_ok": bool(antismuggling_ok), "chance": CHANCE, "above_chance_margin": ABOVE_CHANCE}


def _door_from_synthetic(comp_inner, comp_base, comp_crit, gen_base, gen_crit, antismuggling_ok):
    """Feed a synthetic minimal (comp, gen) pair through door_status (for the both-way adjudicator smoke)."""
    comp = {"DISSOCIATION_VERDICT": comp_inner, "base_routing_token": comp_base,
            "routing_task": {"crit_ep": comp_crit}}
    gen = {"DISSOCIATION_VERDICT": gen_base, "base_routing_token": gen_base,
           "routing_task": {"crit_ep": gen_crit}}
    return door_status(comp, gen, antismuggling_ok)["DOOR_STATUS"]


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark x the frozen verdict grid — TWO full arms)
# ============================================================================
def project_runtime():
    L = L_INT_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    free_idx = ev.FREE_IDX
    Wc = build_compositional_reservoir(101, rc.K_CRIT, L)
    ctx = rc.make_context(np.random.default_rng(1))
    for _ in range(2):
        rc.run_to_query(Wc, ctx, N_SETTLE_VERDICT, n_tot, free_idx)      # warm
    t0 = time.time(); nb = 6
    for _ in range(nb):
        rc.run_to_query(Wc, ctx, N_SETTLE_VERDICT, n_tot, free_idx)
    sec_per_ctxrun = (time.time() - t0) / nb

    n_op, n_seed, n_task, n_arm = len(OP_POINTS), len(SEEDS_VERDICT), len(TASKS), 2
    ridge_feature_runs = (N_TRAIN_VERDICT + N_HO_VERDICT) * n_op * n_seed * n_arm
    ep_runs = EP_EPOCHS_VERDICT * N_TRAIN_VERDICT * 3 * n_op * n_seed * n_task * n_arm
    ep_eval_runs = N_HO_VERDICT * n_op * n_seed * n_task * n_arm
    total_runs = ridge_feature_runs + ep_runs + ep_eval_runs
    sec = total_runs * sec_per_ctxrun
    return {"sec_per_context_run": sec_per_ctxrun, "substrate_context_runs": int(total_runs),
            "n_arms": n_arm, "ridge_feature_runs": int(ridge_feature_runs),
            "ep_runs": int(ep_runs), "ep_eval_runs": int(ep_eval_runs),
            "projected_substrate_sec": float(sec), "projected_substrate_hours": float(sec / 3600.0),
            "note": "TWO full arms (generic + compositional), each the rc §11 dissociation grid "
                    "(3 op-points x 3 seeds x 2 tasks, ridge features shared across tasks per arm)."}


# ============================================================================
# GATE — the prereg must be git-committed clean BEFORE a verdict launch
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))              # foundation/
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


def frozen_constants():
    return {"KPOS_AMP": KPOS_AMP, "KWORD_AMP": KWORD_AMP, "GEOM_SEED": GEOM_SEED,
            "ABOVE_CHANCE": ABOVE_CHANCE, "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN,
            "L_INT_VERDICT": L_INT_VERDICT, "N_SETTLE_VERDICT": N_SETTLE_VERDICT,
            "N_TRAIN_VERDICT": N_TRAIN_VERDICT, "N_HO_VERDICT": N_HO_VERDICT,
            "EP_EPOCHS_VERDICT": EP_EPOCHS_VERDICT, "SEEDS_VERDICT": SEEDS_VERDICT,
            "chance": CHANCE, "K_DIS": rc.K_DIS, "K_CRIT": rc.K_CRIT, "K_ORD": rc.K_ORD,
            "TASK_TRAIN_SEED": TASK_TRAIN_SEED, "TASK_HO_SEED": TASK_HO_SEED}


# ============================================================================
# SMOKE — builds + anti-smuggling + baseline-reproduces + arm + adjudicator (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns = L_INT_SMOKE, N_SETTLE_SMOKE
    print("=" * 96)
    print("THE COMPOSITIONAL-K DOOR-STATUS CONTROL [SMOKE] — builds + anti-smuggling + baseline-reproduces"
          " + arm + adjudicator (NOT the verdict)")
    print("=" * 96)
    out = {"mode": "smoke", "frozen_constants": frozen_constants(),
           "mechanism": "ΔK = K_pos(zero-mean torus field) + K_word(per-key/per-value input addressing); "
                        "generic-K baseline VERBATIM; the ONLY change is the reservoir coupling",
           "recorded_generic_baseline": {"crit_ep": 0.1332, "ord_ep": 0.1262, "dis_ep": 0.126,
                                          "interaction": 0.0148, "token": "ROUTING-FAILS",
                                          "source": "routing_check_results.json §VERDICT"}}

    # --- S1. the compositional K BUILDS at all 3 op-points ---
    print("\n[S1] COMPOSITIONAL K builds at all 3 op-points (ΔK = K_pos + K_word):")
    builds = {}
    for name, K in OP_POINTS:
        W = build_compositional_reservoir(101, K, L)
        d = compositional_delta(K, L)
        builds[name] = {"shape": list(W.shape), "delta_max_abs": float(np.max(np.abs(d))),
                        "symmetric": bool(np.allclose(W, W.T)), "finite": bool(np.all(np.isfinite(W)))}
        print(f"    {name:11s} K={K:.2f}: W{W.shape} max|ΔK|={builds[name]['delta_max_abs']:.3f} "
              f"symmetric={builds[name]['symmetric']} finite={builds[name]['finite']}")
    builds_ok = all(b["symmetric"] and b["finite"] and b["delta_max_abs"] > 1e-9 for b in builds.values())
    out["builds"] = {"per_op": builds, "pass": bool(builds_ok)}
    print(f"    -> compositional K builds (symmetric, finite, ΔK nonzero): {'PASS' if builds_ok else 'FAIL'}")

    # --- S2. PHASE PRESERVATION (mean torus coupling exact; direct r in band) ---
    pp_ok, pp = phase_preservation(L, verbose=True)
    out["phase_preservation"] = pp

    # --- S3. ANTI-SMUGGLING battery (A-ii/A-iii/A-iv) + A0 (rc VERBATIM) ---
    as_ok, asrep = anti_smuggling_battery(L, verbose=True)
    out["anti_smuggling"] = asrep
    print("\n[A0] rc anti-cheat battery (task VERBATIM — oracles at chance AND memory-only fails):")
    a0_ok, a0 = rc.anticheat_battery(verbose=True)
    out["anticheat_A0"] = a0

    # --- S4. arms run mechanically (tiny): BOTH arms through the VERBATIM protocol ---
    print("\n[S4] ARMS run mechanically (tiny): generic-K baseline + compositional-K through the VERBATIM "
          "rc §11 dissociation:")
    train_ctx = rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED)
    ho_ctx = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    attn = rc.attention_baseline(ho_ctx, target_key=TASK_ROUTING)
    mem = rc.memory_only_control(train_ctx, ho_ctx, seed=90001, target_key=TASK_ROUTING)
    print("  generic-K baseline arm:")
    gen_dissoc, _gps = run_arm_dissociation(None, L, ns, train_ctx, ho_ctx, EP_EPOCHS_SMOKE,
                                            SEEDS_VERDICT, attn, mem, verbose=True, tag="gen")
    print("  compositional-K arm:")
    comp_dissoc, _cps = run_arm_dissociation(build_compositional_reservoir, L, ns, train_ctx, ho_ctx,
                                             EP_EPOCHS_SMOKE, SEEDS_VERDICT, attn, mem, verbose=True, tag="comp")
    gen_base = _base_token(gen_dissoc); comp_base = _base_token(comp_dissoc)
    gen_crit = gen_dissoc["routing_task"]["crit_ep"]; comp_crit = comp_dissoc["routing_task"]["crit_ep"]
    # baseline-reproduces-ROUTING-FAILS: generic base token FAILS + crit at chance (the recorded regime).
    # (tiny smoke sizes => crit is noisy; the check is 'at-chance regime + token', not the exact 0.1332.)
    baseline_reproduces = bool(gen_base == "ROUTING-FAILS" and (gen_crit - CHANCE) < ABOVE_CHANCE)
    arms_ran = bool(isinstance(gen_crit, float) and isinstance(comp_crit, float))
    print(f"    generic base token = {gen_base}  crit_ep={gen_crit:.3f} (chance={CHANCE:.3f}) "
          f"-> reproduces ROUTING-FAILS regime: {baseline_reproduces}")
    print(f"    compositional inner = {_inner_token(comp_dissoc)}  base={comp_base}  crit_ep={comp_crit:.3f}")
    out["arms_smoke"] = {"generic_dissociation": gen_dissoc, "compositional_dissociation": comp_dissoc,
                         "attention": attn, "memory_only": mem,
                         "baseline_reproduces_ROUTING_FAILS": baseline_reproduces, "arms_ran": arms_ran}

    # live door-status on the (tiny, non-verdict) smoke arms — reported, NOT a claim
    live_door = door_status(comp_dissoc, gen_dissoc, as_ok)
    out["arms_smoke"]["live_door_status_NONVERDICT"] = live_door
    print(f"    [tiny, NON-VERDICT] live door status = {live_door['DOOR_STATUS']} ({live_door['reason']})")

    # --- S5. DOOR-STATUS ADJUDICATOR fires BOTH WAYS on synthetic outcomes ---
    print("\n[S5] DOOR-STATUS ADJUDICATOR on synthetic outcomes (does it fire all four ways?):")
    scen = {
        "ROUTES":   _door_from_synthetic("ROUTING-AT-CRITICALITY", "ROUTING-AT-CRITICALITY", 0.62,
                                         "ROUTING-FAILS", 0.133, True),
        "CLOSED":   _door_from_synthetic("ROUTING-FAILS", "ROUTING-FAILS", 0.131,
                                         "ROUTING-FAILS", 0.133, True),
        "PARTIAL":  _door_from_synthetic("MEMORY-CONFOUND", "ROUTING-AT-CRITICALITY", 0.34,
                                         "ROUTING-FAILS", 0.133, True),
        "VOID_smug": _door_from_synthetic("ROUTING-AT-CRITICALITY", "ROUTING-AT-CRITICALITY", 0.62,
                                          "ROUTING-FAILS", 0.133, False),
        "VOID_base": _door_from_synthetic("ROUTING-AT-CRITICALITY", "ROUTING-AT-CRITICALITY", 0.62,
                                          "ROUTING-AT-CRITICALITY", 0.62, True),
    }
    exp = {"ROUTES": "COMPOSITIONAL-K-ROUTES", "CLOSED": "DOOR-STAYS-CLOSED", "PARTIAL": "PARTIAL",
           "VOID_smug": "CONTROL-VOID", "VOID_base": "CONTROL-VOID"}
    for k in ("ROUTES", "CLOSED", "PARTIAL", "VOID_smug", "VOID_base"):
        print(f"    {k:10s}: token={scen[k]:24s} expect {exp[k]}")
    adj_ok = all(scen[k] == exp[k] for k in exp)
    out["door_adjudicator_smoke"] = {"scenarios": scen, "expected": exp, "pass": bool(adj_ok)}
    print(f"    -> door-status adjudicator fires all ways (ROUTES/CLOSED/PARTIAL/VOID x2): "
          f"{'PASS' if adj_ok else 'FAIL'}")

    # --- S6. runtime projection (two full arms) ---
    print("\n[S6] RUNTIME PROJECTION (micro-benchmark x frozen verdict grid, TWO arms):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/context-run(L={L_INT_VERDICT})={proj['sec_per_context_run']:.3e}  "
          f"substrate runs={proj['substrate_context_runs']:.2e}  => ~{proj['projected_substrate_hours']:.2f} h")

    # --- gate self-check ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    out["smoke_pass"] = bool(builds_ok and pp_ok and as_ok and a0_ok and arms_ran
                             and baseline_reproduces and adj_ok)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"SMOKE SUMMARY: builds={builds_ok} phase-preserved={pp_ok} anti-smuggling={as_ok} "
          f"A0={a0_ok} arms-ran={arms_ran} baseline-reproduces-FAILS={baseline_reproduces} "
          f"door-adjudicator={adj_ok}  =>  {'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  — SMOKE proves machinery only; the VERDICT is GATED on {PREREG} "
          f"committed AND the A0 battery passing at run start.  THIS RIG DOES NOT FIRE.")
    print("=" * 96)
    with open(os.path.join(_HERE, "compositional_k_routing_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT RUN (GATED — prereg committed clean BEFORE launch AND the A0 + anti-smuggling batteries pass)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    print("=" * 96)
    print("THE COMPOSITIONAL-K DOOR-STATUS CONTROL [VERDICT] — the frozen grid (two arms)")
    print("=" * 96)

    # A0 HARD GATE (rc VERBATIM) + anti-smuggling HARD GATE
    a0_ok, a0 = rc.anticheat_battery(verbose=True)
    if not a0_ok:
        sys.exit("VERDICT ABORTED (A0): a shortcut leaked OR memory-only did not fail. NO rows.")
    as_ok, asrep = anti_smuggling_battery(L, verbose=True)
    if not as_ok:
        sys.exit("VERDICT ABORTED (anti-smuggling): the compositional K would smuggle a binding. NO rows.")

    results = {"mode": "verdict", "frozen_constants": frozen_constants(),
               "anticheat_A0": a0, "anti_smuggling": asrep}

    train_ctx = rc.make_contexts(N_TRAIN_VERDICT, seed=TASK_TRAIN_SEED)
    ho_ctx = rc.make_contexts(N_HO_VERDICT, seed=TASK_HO_SEED)
    attn = rc.attention_baseline(ho_ctx, target_key=TASK_ROUTING)
    mem = rc.memory_only_control(train_ctx, ho_ctx, seed=90001, target_key=TASK_ROUTING)

    print("\n[arm] generic-K baseline:")
    gen_dissoc, gen_ps = run_arm_dissociation(None, L, ns, train_ctx, ho_ctx, EP_EPOCHS_VERDICT,
                                              SEEDS_VERDICT, attn, mem, verbose=True, tag="gen")
    print("\n[arm] compositional-K:")
    comp_dissoc, comp_ps = run_arm_dissociation(build_compositional_reservoir, L, ns, train_ctx, ho_ctx,
                                                EP_EPOCHS_VERDICT, SEEDS_VERDICT, attn, mem, verbose=True,
                                                tag="comp")

    door = door_status(comp_dissoc, gen_dissoc, as_ok)
    results["generic_dissociation"] = gen_dissoc
    results["compositional_dissociation"] = comp_dissoc
    results["DOOR_STATUS"] = door
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"FROZEN DOOR-STATUS VERDICT  —  {door['DOOR_STATUS']}  ({door['reason']})")
    print(f"  generic-K     : inner={_inner_token(gen_dissoc)}  crit_ep={gen_dissoc['routing_task']['crit_ep']:.3f}")
    print(f"  compositional : inner={_inner_token(comp_dissoc)}  crit_ep={comp_dissoc['routing_task']['crit_ep']:.3f}")
    print("=" * 96)
    with open(os.path.join(_HERE, "compositional_k_routing_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND the prereg ({PREREG}) committed clean.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
