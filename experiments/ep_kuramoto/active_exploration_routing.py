#!/usr/bin/env python3
"""
THE ACTIVE-EXPLORATION / ENERGY-DECODING ROUTING RIG — does routing-by-MOTION succeed where the
passive settle scored chance?  (Routing ideation swarm slate #4, docs/ROUTING_IDEATION_SWARM_2026-07-08.md.)

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until the pre-registration
docs/ACTIVE_EXPLORATION_PREREG_2026-07-08.md is git-committed clean).  This file implements the mechanism
(the ACTIVE query loop + the energy decoder), the passive within-rig baseline, the anti-smuggling guard,
the chaos certificate, the both-way adjudicator, and the runtime projection.  It does NOT fire the verdict.

------------------------------------------------------------------------------------------------
THE VERDICT THIS BUILDS ON (the 9 static in-medium routing FAILs; the N3 SUBSTRATE-NOT-READOUT wall):
  routing_check.py's ROUTING task is content-addressed associative recall on the critical 2D-XY reservoir.
  With a PASSIVE settle (clamp the query key + blank value, T=0 relax) and a LEARNED readout, the critical
  arm scored at CHANCE (ROUTING-FAILS, commit 7560544): "the routing information is NOT in the
  representation" — a better READOUT of the static settle cannot recover it (N3).  Eight further tokens
  (RESONANCE / GAUGE / FLASH-fp / DG / L0-RAW-ONLY / WINDING-no-sep) confirmed the two walls: (1) medium-
  scramble (the coupling erases any private address stored as structure); (2) cross-context invariance
  (untrained readouts cannot recover an invariant key across contexts, down to L0).

THE REFRAME THIS RIG STAGES (NOT asserts) — the swarm's UNIFYING PRINCIPLE (survival-by-renewal):
  what survives the coupling is a PROCESS continuously re-generated, never a stored value.  N3 killed
  "build a better readout of the STATIC settle."  Active exploration changes the DYNAMICS, not the
  readout.  Mechanism (slate #4; the only cited in-tree routing-flavored POSITIVE — Exp-121 active
  exploration lifted Place-QA 0%->40%; Exp-151 energy-based decode balancing phase+K at alpha~0.15):
    * replace the passive query-settle with an ACTIVE loop: the state explores under a query-CONDITIONED
      drive (the question-drive d_q = beta_q * sin(phi_kq - theta) applied to the QUERY's key-code as a
      soft PULL, + exploration noise) — a finite-temperature Langevin flow on the query-key-PINNED
      potential H_XY + V_pin (a gradient flow: provably non-chaotic; the noise SAMPLES basins the T=0
      descent cannot reach).  The query is a DRIVE re-asserted every step, never a stored clamp.
    * READOUT = the energy decoder: score each candidate VALUE-code by ENERGY (the output-band coupling
      interaction energy of imposing that code on the settled/explored state), NOT by nearest-key.  The
      retrieval = which value-BASIN the driven exploration settles into.

THE HONEST PRIOR (frozen in the prereg; this card LEANS FAILS and says so):
  Exp-106/107's own energy-after-settle retrieval (drive+settle, read global coupling energy H) measured
  33% == CHANCE (margin -18.4) on 4 stored concepts, diagnosed "the coupling energy is dominated by
  global phase alignment, not concept-specific structure."  The energy decoder here is nearly the same
  operation.  The ONE untested distinction is MOTION — active (finite-T Langevin) exploration vs the
  passive T=0 settle — attacking N3 from the DYNAMICS side, not the readout side.  BOTH-WAY frozen:
  MOTION-ROUTES / MOTION-FAILS / PARTIAL.

ANTI-SMUGGLING (the drive is the QUESTION, never the ANSWER — asserted at runtime):
  the drive PULL-code is rc.PHI_KEY[k_q] (the QUERY key = the question) and NOTHING else.  It NEVER uses
  the target value, PHI_VAL/PSI_VAL of the answer, or the query->value binding.  Enforced structurally
  (resolve_active/energy_decode never index ctx["target"]) AND asserted by anti_smuggling_check():
  (i) drive_code == PHI_KEY[k_q] (a key code, not a value code); (ii) TARGET-BLINDNESS — scrambling
  ctx["target"] leaves the prediction BIT-IDENTICAL (target is genuinely unused).  The candidate value
  codes enter ONLY the passive READOUT (scanning the full codebook, exactly as nearest-key decode does).

ARMS (both share the reservoir + the streaming; the ONLY difference is the query resolution — MOTION):
  (a) ACTIVE   : stream bindings (rc T=0 settle, VERBATIM), then the ACTIVE query loop (soft query-key
                 drive + exploration noise), 3 phases (ordered / critical / disordered K_int).
  (b) PASSIVE  : the same streaming, then the rc passive query (hard-clamp key + blank value + T=0
                 relax) == rc.run_to_query VERBATIM.  The within-rig control isolating MOTION (and the
                 external anchor is the ROUTING-FAILS null itself).  Must reproduce ~chance.
  Both arms read out with the SAME energy decoder.  A memory-control dissociation (rc TASK_MEMORY, fixed
  lag) guards MEMORY-CONFOUND: the unsupervised prediction serves both targets; the interaction isolates
  content-routing from recency.  attention (rc, content-router ceiling) + memory-only ESN (rc, must fail).

REUSE (import-and-rebind, NO fork — routing_check / ep_vehicle / edge_memory_v2 are imported READ-ONLY):
  rc = routing_check   : the task (make_contexts), reservoir (make_reservoir / patch_ev), the phase codes
                         (PHI_KEY/PHI_VAL/PSI_VAL/QUERY_CODE), the passive query (run_to_query), the
                         anti-cheat oracles, attention baseline, memory-only control, the gate idiom.
  ev = ep_vehicle      : T=0 vehicle physics (grad_theta / settle_n / step_of) — the drive rides on
                         ev.grad_theta (the SAME coupling+anchor potential the passive baseline descends).
  em = edge_memory_v2  : the finite-T QLRO instrument (operating-point PHASE certificate r / tau_e).

Run:  python3 active_exploration_routing.py            # SMOKE (default): machinery + passive-at-chance + both-way
      python3 active_exploration_routing.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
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
import routing_check as rc           # task + reservoir + phase codes + passive query + anti-cheat (VERBATIM)

ev = rc.ev                           # the ep_vehicle physics module (rebound by rc.patch_ev)

PREREG = "docs/ACTIVE_EXPLORATION_PREREG_2026-07-08.md"

# ============================================================================
# SCALES (inherit the routing/winding verdict scale VERBATIM from rc)
# ============================================================================
L_INT_SMOKE = rc.L_INT_SMOKE          # 6 => N_INT=36 (tiny; machinery only)
L_INT_VERDICT = rc.L_INT_VERDICT      # 10 => N_INT=100 (routing_check.py:79)
N_SETTLE_SMOKE = rc.N_SETTLE_SMOKE    # 30  (the rc T=0 per-event streaming settle — SHARED both arms)
N_SETTLE_VERDICT = rc.N_SETTLE_VERDICT  # 60
N_ACTIVE_SMOKE = 100                  # active exploration steps at the query (smoke)
N_ACTIVE_VERDICT = 200                # active exploration steps at the query (verdict)
N_HO_SMOKE = 120
N_HO_VERDICT = 2000
SEEDS_VERDICT = [101, 102, 103]       # rc's fresh seeds
CHANCE = rc.CHANCE                    # 1/N_VAL = 0.125
TASK_TRAIN_SEED = 84001               # (unused for fitting — energy decode is UNSUPERVISED; kept for parity)
TASK_HO_SEED = 84002

# oscillator sub-band index layout (within the rc reservoir: key band | value band | internal | output)
KEY_SLC = rc.KEY_SLC                  # [0, N_KEY_OSC)     the query-key DRIVE band (the question)
VAL_SLC = rc.VAL_SLC                  # [N_KEY_OSC, N_IN)  value INPUT band — held at QUERY_CODE (the blank)

# ============================================================================
# THE ACTIVE-EXPLORATION OPERATING POINT (the NEW ingredient) [PINNED — the exhibited exploration point]
# ----------------------------------------------------------------------------
# The active query loop is a finite-temperature Langevin flow on the query-key-PINNED XY potential:
#     theta <- theta + dt*( -grad_theta(H_XY)  +  d_q )  +  sqrt(2 D dt) * xi
#   d_q = BETA_Q * sin(PHI_KEY[k_q] - theta)   on the KEY band ONLY (a soft PULL toward the QUESTION),
#   d_q = 0 elsewhere; the value INPUT band is held at QUERY_CODE (the blank query marker) each step;
#   internal + output run FREE (coupling + anchor descent + noise).  d_q = -d/dtheta[ BETA_Q(1-cos(phi-theta)) ]
#   so the WHOLE deterministic map is a gradient flow on H_XY + V_pin => provably NON-CHAOTIC (unlike the
#   free-running omega operator of resonance_routing); the certificate is a formality here, reported anyway.
#   D>0 SAMPLES basins the passive T=0 descent (D=0, hard clamp) cannot reach — that is the MOTION.
# ============================================================================
BETA_Q = 0.30                         # PINNED: query-key soft-drive strength (a PULL, not a clamp)
D_ACTIVE = 0.10                       # PINNED: exploration temperature (noise D); 0 == passive T=0 descent
LYAP_CEIL = 0.02                      # PINNED: max two-trajectory finite-time Lyapunov (per unit time) — a
#                                       positive REQUIRES non-chaotic (chaotic "routing" = mixing, not transport)
NOISE_BASE = 84000                    # per-context noise-seed base (deterministic per context, independent)
EVAL_INIT_SEED_A = rc.EVAL_INIT_SEED  # fixed phase init (all contexts start identically — rc no-leak idiom)

# ============================================================================
# ADJUDICATION THRESHOLDS — frozen both-way tokens (PINNED; mirror rc/resonance §5 margins)
# ============================================================================
ABOVE_CHANCE = 0.10                   # PINNED: min (active_crit - chance) to count as routing at all
MOTION_MARGIN = 0.15                  # PINNED: min (active_crit - passive_crit) — MOTION is what lifts it
PEAK_MARGIN = 0.15                    # PINNED: min (active_crit - max(active_ord, active_dis)) — peaks at edge
APPROACH_GAP = 0.15                   # PINNED: max (attn - active_crit) for "approaches the content-router ceiling"
BEAT_MEM_MARGIN = 0.15                # PINNED: min (active_crit - memory-only)
PARTIAL_DECAY = 0.15                  # PINNED: range-decay (near - far) at criticality => PARTIAL
MEM_MATCHED_MARGIN = CHANCE + 0.10    # PINNED: the 2x2 interaction must clear this to dissociate memory
ORACLE_TOL = rc.ORACLE_TOL            # 0.03 (anti-cheat chance tolerance)


# ============================================================================
# THE XY ENERGY + THE ENERGY DECODER (the readout — "energy, not nearest-key")
# ============================================================================
def energy_xy(W, theta):
    """The full XY Hamiltonian the passive baseline descends (== energy_gauge at alpha=0, gauge_routing.py):
        H(theta) = -1/2 Sum_ij W_ij cos(theta_i - theta_j) - ANCHOR Sum_free cos(theta_i).
    Reported as a diagnostic; the DECODER below uses the state-dependent CROSS-interaction energy (no self-bias)."""
    c, s = np.cos(theta), np.sin(theta)
    h_couple = -0.5 * float(c @ (W @ c) + s @ (W @ s))
    h_anchor = -ev.ANCHOR * float(np.sum(np.cos(theta) * ev.FREE_MASK))
    return h_couple + h_anchor


def _out_rest_fields(W, theta, out_idx):
    """A = W[out]@c_rest, B = W[out]@s_rest over the NON-output nodes (c_rest/s_rest zeroed on out_idx).
    These are the fixed (state-dependent, candidate-INDEPENDENT) fields the output band couples INTO — so
    the candidate energies below carry NO state-independent per-candidate bias (out-out self bonds and the
    output anchor self-term are EXCLUDED by construction => a memory-free state decodes at chance; asserted)."""
    c, s = np.cos(theta), np.sin(theta)
    rest = np.ones_like(theta)
    rest[out_idx] = 0.0
    c_rest, s_rest = c * rest, s * rest
    Wo = W[out_idx]
    return Wo @ c_rest, Wo @ s_rest


def energy_candidate_scores(W, theta, out_idx):
    """E_cross(v) = -Sum_{o in OUT} [ cos(PSI_VAL[v]_o)*A_o + sin(PSI_VAL[v]_o)*B_o ]  for every value class v
    = the coupling INTERACTION energy of imposing candidate output-code PSI_VAL[v] on the OUTPUT band against
    the explored state's non-output nodes.  Purely state-dependent (zero self-bias)."""
    A, B = _out_rest_fields(W, theta, out_idx)
    return -(np.cos(rc.PSI_VAL) @ A + np.sin(rc.PSI_VAL) @ B)      # (N_VAL,)


def energy_decode(W, theta, out_idx):
    """The energy readout: which value-BASIN the state sits in = argmin candidate coupling-interaction energy.
    'Score candidate value-codes by ENERGY not by nearest-key' (slate #4).  The K-field balance term of
    Exp-151 (alpha~0.15) is ABSENT here: this substrate has a FIXED W (no per-value K-field) => pure phase-
    energy (alpha->0); the compositional-K variant is a SEPARATE track (slate #3).  Disclosed in the prereg."""
    return int(np.argmin(energy_candidate_scores(W, theta, out_idx)))


def nearest_key_decode(W, theta, out_idx):
    """The CONTRAST readout (rc.decode_value VERBATIM idiom): nearest output code by cosine cost on the OUT
    band alone.  Reported alongside energy decode for the diagnostic A/B (energy vs nearest-key)."""
    return rc.decode_value(theta, out_idx)


# ============================================================================
# STREAMING (rc.run_to_query's streaming loop, VERBATIM — SHARED by both arms) + the two query resolutions
# ============================================================================
def _dt_guard(W, dt=em.DT):
    """Euler step guard for the dense reservoir spectral scale (em/resonance idiom)."""
    row = float(np.max(np.sum(np.abs(W), axis=1)))
    return min(dt, 0.9 / (row + 1e-9))


def _ctx_seed(ctx, base=0):
    """Deterministic per-context noise seed (reproducible AND independent across contexts; TARGET-BLIND —
    a function of keys/vals/q only, NEVER ctx['target'])."""
    return int((np.sum(ctx["keys"] * 7 + ctx["vals"] * 13) + int(ctx["q"]) * 101 + base) % (2 ** 31 - 1))


def _stream_to_query(W, ctx, n_settle, n_tot, free_idx):
    """Stream the R bindings (carry state), STOP just before the query.  Identical to rc.run_to_query's
    streaming loop (routing_check.py:332-336): key+value clamped per binding, internal+output T=0-relaxed.
    SHARED by both arms so the memory write is bit-identical and MOTION is the only difference at the query."""
    th = rc._fixed_init(n_tot, free_idx)
    for p in range(ctx["R"]):
        th[KEY_SLC] = rc.PHI_KEY[ctx["keys"][p]]
        th[VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]]
        th = ev.settle_n(W, th, 0.0, None, n_settle)
    return th


def resolve_passive(W, th_streamed, k_q, n_settle):
    """PASSIVE query (rc.run_to_query's query step VERBATIM): hard-clamp the query key + blank value, T=0
    relax (ev.settle_n holds the input band; internal+output descend).  The within-rig MOTION-off control."""
    th = th_streamed.copy()
    th[KEY_SLC] = rc.PHI_KEY[k_q]
    th[VAL_SLC] = rc.QUERY_CODE
    return ev.settle_n(W, th, 0.0, None, n_settle)


def resolve_active(W, th_streamed, k_q, n_active, dt, D, beta_q, rng):
    """ACTIVE query loop: finite-T Langevin on the query-key-PINNED XY potential.  The key band is FREE with
    a SOFT PULL d_q toward the QUERY key-code (the question); value band held at QUERY_CODE; internal+output
    free.  theta <- theta + dt*(-grad_theta(H) + d_q) + sqrt(2 D dt)*xi.  ANTI-SMUGGLING: phi_q is the QUERY
    key code ONLY (never the target value / binding); this function never indexes ctx['target']."""
    th = th_streamed.copy()
    phi_q = rc.PHI_KEY[k_q]                                   # the QUESTION (query key code) — the ONLY external pull
    th[VAL_SLC] = rc.QUERY_CODE                               # blank the value band (the query provides no value)
    noise = math.sqrt(2.0 * D * dt)
    for _ in range(n_active):
        g = ev.grad_theta(W, th, 0.0, None)                  # coupling force + anchor(on FREE_MASK) — same potential as passive
        d = np.zeros_like(th)
        d[KEY_SLC] = beta_q * np.sin(phi_q - th[KEY_SLC])     # the query-DRIVE (soft pull toward the question)
        th = th + dt * (-g + d) + noise * rng.standard_normal(th.shape[0])
        th[VAL_SLC] = rc.QUERY_CODE                           # re-assert the blank each step (survival-by-renewal)
    return th


# ============================================================================
# THE CHAOS CERTIFICATE — two-trajectory finite-time Lyapunov of the active operator
# ----------------------------------------------------------------------------
# The active map is a GRADIENT FLOW on H_XY + V_pin (V_pin = BETA_Q Sum_key (1-cos(phi_q-theta))) plus
# SHARED-noise Langevin.  Two nearby seeds evolved under the SAME noise realization separate at the
# deterministic tangent rate (noise cancels): FTLE <= 0 by construction near minima (dt small).  Reported as
# a certificate; a POSITIVE token requires FTLE <= LYAP_CEIL (a chaotic "route" would be mixing, not transport).
# ============================================================================
def two_traj_ftle(W, th_streamed, k_q, n_active, dt, D, beta_q, seed, eps=1e-6, renorm_every=20):
    phi_q = rc.PHI_KEY[k_q]
    tha = th_streamed.copy(); tha[VAL_SLC] = rc.QUERY_CODE
    thb = tha.copy()
    pert = np.random.default_rng(seed + 313).standard_normal(tha.shape[0])
    pert[VAL_SLC] = 0.0
    pert = eps * pert / (np.linalg.norm(pert) + 1e-300)
    thb = thb + pert
    d0 = np.linalg.norm(thb - tha)
    noise = math.sqrt(2.0 * D * dt)
    lyap_sum, n_re = 0.0, 0
    for k in range(n_active):
        rng = np.random.default_rng(seed * 100003 + k)       # SHARED noise realization across both trajectories
        xi = rng.standard_normal(tha.shape[0])
        for th in (tha, thb):
            g = ev.grad_theta(W, th, 0.0, None)
            d = np.zeros_like(th); d[KEY_SLC] = beta_q * np.sin(phi_q - th[KEY_SLC])
            th += dt * (-g + d) + noise * xi
            th[VAL_SLC] = rc.QUERY_CODE
        if (k + 1) % renorm_every == 0:
            dk = np.linalg.norm(thb - tha)
            if dk < 1e-300:
                break
            lyap_sum += math.log(dk / d0); n_re += 1
            thb = tha + (thb - tha) * (d0 / dk)               # renormalize the separation (Benettin)
    if n_re == 0:
        return 0.0
    return float(lyap_sum / (n_re * renorm_every * dt))


def arm_ftle(W, ctx_list, n_settle, n_active, n_tot, free_idx, dt, D, beta_q, seed, n_probe=6):
    vals = []
    for c in ctx_list[:n_probe]:
        ths = _stream_to_query(W, c, n_settle, n_tot, free_idx)
        vals.append(two_traj_ftle(W, ths, int(c["keys"][c["q"]]), n_active, dt, D, beta_q, seed=_ctx_seed(c, seed)))
    return float(np.mean(vals)), float(np.std(vals))


# ============================================================================
# ANTI-SMUGGLING GUARD — the drive is the QUESTION, the decode is target-BLIND (asserted at runtime)
# ============================================================================
def anti_smuggling_check(W, ctx, n_settle, n_active, n_tot, free_idx, out_idx, dt):
    """(i) the drive code IS the query key code (a KEY code — the question), not a value code; (ii) TARGET-
    BLINDNESS: scrambling ctx['target'] leaves BOTH the active and passive predictions BIT-IDENTICAL (the
    whole retrieval path is provably blind to the answer).  Streaming/drive/decode use keys/vals/q only."""
    k_q = int(ctx["keys"][ctx["q"]])
    drive_code = rc.PHI_KEY[k_q]
    is_key_code = bool(np.allclose(drive_code, rc.PHI_KEY[k_q]))
    not_value_code = not any(np.allclose(drive_code, rc.PSI_VAL[v]) for v in range(rc.N_VAL_CLASSES)) \
        and not any(np.allclose(drive_code, rc.PHI_VAL[v]) for v in range(rc.N_VAL_CLASSES))

    def _predict(c):
        ths = _stream_to_query(W, c, n_settle, n_tot, free_idx)
        rng = np.random.default_rng(NOISE_BASE + _ctx_seed(c))
        th_a = resolve_active(W, ths, int(c["keys"][c["q"]]), n_active, dt, D_ACTIVE, BETA_Q, rng)
        th_p = resolve_passive(W, ths, int(c["keys"][c["q"]]), n_settle)
        return energy_decode(W, th_a, out_idx), energy_decode(W, th_p, out_idx)

    pa_a, pp_a = _predict(ctx)
    ctx2 = dict(ctx)
    ctx2["target"] = int((ctx["target"] + 3) % rc.N_VAL_CLASSES)      # scramble the ANSWER label only
    ctx2["target_mem"] = int((ctx["target_mem"] + 5) % rc.N_VAL_CLASSES)
    pa_b, pp_b = _predict(ctx2)
    target_blind = bool(pa_a == pa_b and pp_a == pp_b)
    return {"drive_is_query_key_code": is_key_code, "drive_not_a_value_code": bool(not_value_code),
            "target_blind_active": bool(pa_a == pa_b), "target_blind_passive": bool(pp_a == pp_b),
            "target_blind_prediction": target_blind, "pred_active": int(pa_a), "pred_active_scrambled": int(pa_b),
            "pass": bool(is_key_code and not_value_code and target_blind)}


# ============================================================================
# ARMS — one operating point; ACTIVE + PASSIVE; energy + nearest-key readouts; BOTH targets (dissociation)
# ============================================================================
def _partial_decay(accd):
    if not accd:
        return 0.0
    ds = sorted(accd)
    return float(accd[ds[0]] - accd[ds[-1]])                 # near (small dist) - far (large dist)


def eval_arm(mode, K, L, n_settle, n_active, ho_ctx, seed, dt=None, D=D_ACTIVE, beta_q=BETA_Q):
    """One operating point, one arm.  Returns energy-decode + nearest-key accuracies on BOTH the routing
    target and the memory-control (fixed-lag) target (the SAME unsupervised prediction scores both — only
    the LABEL differs, the §11 dissociation).  Plus the per-distance decay for the PARTIAL check."""
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    free_idx = ev.FREE_IDX
    W = rc.make_reservoir(seed, K, L)
    if dt is None:
        dt = _dt_guard(W)
    preds_e, preds_nk = [], []
    for c in ho_ctx:
        ths = _stream_to_query(W, c, n_settle, n_tot, free_idx)
        k_q = int(c["keys"][c["q"]])
        if mode == "active":
            rng = np.random.default_rng(NOISE_BASE + _ctx_seed(c))
            th = resolve_active(W, ths, k_q, n_active, dt, D, beta_q, rng)
        else:
            th = resolve_passive(W, ths, k_q, n_settle)
        preds_e.append(energy_decode(W, th, out_idx))
        preds_nk.append(nearest_key_decode(W, th, out_idx))
    preds_e, preds_nk = np.array(preds_e), np.array(preds_nk)
    tgt = np.array([c["target"] for c in ho_ctx])
    tgt_mem = np.array([c["target_mem"] for c in ho_ctx])
    accd = {}
    for c, p in zip(ho_ctx, preds_e):
        accd.setdefault(int(c["dist"]), []).append(int(p == c["target"]))
    accd = {d: float(np.mean(v)) for d, v in sorted(accd.items())}
    return {"K_int": K, "mode": mode,
            "acc_route_energy": float(np.mean(preds_e == tgt)),
            "acc_mem_energy": float(np.mean(preds_e == tgt_mem)),
            "acc_route_nearest": float(np.mean(preds_nk == tgt)),
            "acc_mem_nearest": float(np.mean(preds_nk == tgt_mem)),
            "accd_route_energy": accd}


# ============================================================================
# THE BOTH-WAY ADJUDICATOR — frozen tokens MOTION-ROUTES / MOTION-FAILS / PARTIAL
# ============================================================================
def adjudicate(active_by_phase, passive_by_phase, attn_acc, mem_acc, interaction, ftle_crit, decay):
    """Primary = energy-decode ROUTING accuracy per phase.  The claim rests on MOTION (active vs passive at
    criticality) AND the memory dissociation (interaction).  Frozen both-way tokens:

    MOTION-FAILS  : active_crit at CHANCE (active_crit - chance < ABOVE_CHANCE) => motion per se is not the
                    missing ingredient at this scale (the honest expected outcome; extends Exp-107's null to
                    active exploration + candidate energy-rerank).
    MOTION-ROUTES : active_crit clears chance, BEATS the passive baseline by MOTION_MARGIN (MOTION is what
                    lifts it — not a better readout of the same settle), PEAKS at criticality vs off-crit,
                    beats memory-only, approaches the attention ceiling, dissociates memory (interaction >
                    MEM_MATCHED_MARGIN), sits NON-CHAOTIC (FTLE <= LYAP_CEIL), and does not decay with range.
    PARTIAL       : above chance but not a clean, memory-dissociated, motion-driven route (e.g. lifts but
                    does not beat passive by margin / peaks but MEMORY-CONFOUND [interaction <= margin] /
                    decays with range / chaotic).  The partial_reason field records which conjunct failed."""
    c = active_by_phase["critical"]; o = active_by_phase["ordered"]; s = active_by_phase["disordered"]
    p_crit = passive_by_phase["critical"]
    above = (c - CHANCE) >= ABOVE_CHANCE
    beats_passive = (c - p_crit) >= MOTION_MARGIN
    peaked = (c - max(o, s)) >= PEAK_MARGIN
    approaches = (attn_acc is None) or ((attn_acc - c) <= APPROACH_GAP)
    beats_mem = (c - mem_acc) >= BEAT_MEM_MARGIN
    dissociates = (interaction is None) or (interaction > MEM_MATCHED_MARGIN)
    non_chaotic = (ftle_crit is None) or (ftle_crit <= LYAP_CEIL)
    decayed = decay >= PARTIAL_DECAY

    reasons = []
    if not above:
        token = "MOTION-FAILS"
    elif beats_passive and peaked and approaches and beats_mem and dissociates and non_chaotic and not decayed:
        token = "MOTION-ROUTES"
    else:
        token = "PARTIAL"
        if not beats_passive:
            reasons.append("does_not_beat_passive_by_margin")
        if not peaked:
            reasons.append("not_peaked_at_criticality")
        if not beats_mem:
            reasons.append("does_not_beat_memory_only")
        if not dissociates:
            reasons.append("MEMORY-CONFOUND")
        if not non_chaotic:
            reasons.append("chaotic")
        if decayed:
            reasons.append("range_decay")
    return {"TOKEN": token, "partial_reason": reasons,
            "active_crit": c, "active_ord": o, "active_dis": s, "passive_crit": p_crit,
            "active_minus_passive_crit": c - p_crit, "above_chance": bool(above),
            "beats_passive_by_margin": bool(beats_passive), "peaked": bool(peaked),
            "approaches_attn": bool(approaches), "beats_memory_only": bool(beats_mem),
            "interaction": interaction, "dissociates_memory": bool(dissociates),
            "ftle_crit": ftle_crit, "non_chaotic": bool(non_chaotic),
            "range_decay_at_crit": decay, "decayed": bool(decayed),
            "attn_ceiling": attn_acc, "memory_only": mem_acc, "chance": CHANCE,
            "thresholds": {"ABOVE_CHANCE": ABOVE_CHANCE, "MOTION_MARGIN": MOTION_MARGIN,
                           "PEAK_MARGIN": PEAK_MARGIN, "APPROACH_GAP": APPROACH_GAP,
                           "BEAT_MEM_MARGIN": BEAT_MEM_MARGIN, "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN,
                           "LYAP_CEIL": LYAP_CEIL, "PARTIAL_DECAY": PARTIAL_DECAY}}


def _interaction(a_r, o_r, s_r, a_m, o_m, s_m):
    """[active_crit(routing) - offcrit(routing)] - [active_crit(mem) - offcrit(mem)]  (offcrit = max(ord,dis)).
    The routing claim is the INTERACTION, not the main effect (rc §11 dissociation, memory held constant)."""
    adv_r = a_r - max(o_r, s_r)
    adv_m = a_m - max(o_m, s_m)
    return adv_r - adv_m, adv_r, adv_m


# ============================================================================
# SYNTHETIC UNIT TEST — the energy decoder recovers a planted value basin
# ============================================================================
def synthetic_energy_decode_check():
    """A tiny controlled reservoir: each OUTPUT osc o couples (W=1) to a dedicated 'memory' node holding
    PSI_VAL[v*]_o.  Then E_cross(v) = -Sum_o cos(PSI_VAL[v]_o - PSI_VAL[v*]_o), minimized (== -N_OUT) at
    v == v* and larger elsewhere => energy_decode returns v*.  Also: a MEMORY-FREE (all-zero-field) state
    decodes at the coincidence floor, NOT a fixed class (no state-independent per-candidate bias)."""
    n_out = rc.N_OUT
    n_tot = 2 * n_out
    out_idx = np.arange(0, n_out)
    mem_idx = np.arange(n_out, 2 * n_out)
    W = np.zeros((n_tot, n_tot))
    for o in range(n_out):
        W[o, n_out + o] = 1.0
        W[n_out + o, o] = 1.0
    recovered = []
    for vstar in range(rc.N_VAL_CLASSES):
        th = np.zeros(n_tot)
        th[out_idx] = rc.PSI_VAL[vstar]                      # (overwritten per candidate by the decoder)
        th[mem_idx] = rc.PSI_VAL[vstar]                      # the planted basin
        recovered.append(energy_decode(W, th, out_idx) == vstar)
    all_recovered = bool(all(recovered))
    # NO state-independent per-candidate bias: DISCONNECT the output band (W_out rows/cols = 0) => the
    # cross-interaction energy is identically 0 for EVERY candidate on ANY state (there is no output-self
    # anchor term and no output-output self bond in the decoder) => the class is chosen ONLY by coupling to
    # the rest, never by a fixed self-term.  A memory-free / disconnected output decodes with zero signal.
    W_noout = W.copy(); W_noout[out_idx, :] = 0.0; W_noout[:, out_idx] = 0.0
    arb = np.random.default_rng(0).uniform(-np.pi, np.pi, n_tot)
    noout_scores = energy_candidate_scores(W_noout, arb, out_idx)
    no_bias = bool(np.allclose(noout_scores, 0.0))
    return {"planted_basin_recovered_all_classes": all_recovered, "n_classes": rc.N_VAL_CLASSES,
            "recovered_per_class": [bool(x) for x in recovered],
            "no_state_independent_bias": no_bias, "pass": bool(all_recovered and no_bias)}


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark x the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns, na = L_INT_VERDICT, N_SETTLE_VERDICT, N_ACTIVE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    free_idx = ev.FREE_IDX
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    dt = _dt_guard(W)
    ctx = rc.make_context(np.random.default_rng(1))
    # warm + bench a single ACTIVE context-run (stream + active loop + energy decode)
    ths = _stream_to_query(W, ctx, ns, n_tot, free_idx)
    rng = np.random.default_rng(1)
    resolve_active(W, ths, int(ctx["keys"][ctx["q"]]), na, dt, D_ACTIVE, BETA_Q, rng)
    t0 = time.time(); nb = 3
    for _ in range(nb):
        ths = _stream_to_query(W, ctx, ns, n_tot, free_idx)
        th = resolve_active(W, ths, int(ctx["keys"][ctx["q"]]), na, dt, D_ACTIVE, BETA_Q,
                            np.random.default_rng(2))
        energy_decode(W, th, out_idx)
    sec_active = (time.time() - t0) / nb
    t0 = time.time()
    for _ in range(nb):
        ths = _stream_to_query(W, ctx, ns, n_tot, free_idx)
        th = resolve_passive(W, ths, int(ctx["keys"][ctx["q"]]), ns)
        energy_decode(W, th, out_idx)
    sec_passive = (time.time() - t0) / nb
    t0 = time.time()
    two_traj_ftle(W, ths, int(ctx["keys"][ctx["q"]]), na, dt, D_ACTIVE, BETA_Q, seed=7)
    sec_ftle = time.time() - t0

    n_phase, n_seed = 3, len(SEEDS_VERDICT)
    active_runs = n_phase * n_seed * N_HO_VERDICT             # energy decode is UNSUPERVISED — held-out only
    passive_runs = n_phase * n_seed * N_HO_VERDICT
    ftle_probes = n_phase * n_seed * 6
    sec_total = active_runs * sec_active + passive_runs * sec_passive + ftle_probes * sec_ftle
    return {"sec_per_active_context_run": sec_active, "sec_per_passive_context_run": sec_passive,
            "sec_per_ftle_probe": sec_ftle, "active_context_runs": int(active_runs),
            "passive_context_runs": int(passive_runs), "ftle_probes": int(ftle_probes),
            "projected_total_hours": sec_total / 3600.0,
            "note": "UNSUPERVISED energy decode (no EP/ridge training): active arm + passive baseline, "
                    "3 phases x seeds x held-out contexts, N_ACTIVE=200 Langevin steps + N_SETTLE=60 "
                    "streaming per event; both targets scored off the SAME prediction (dissociation is free); "
                    "phase certificate + two-trajectory FTLE small."}


# ============================================================================
# GATE — the prereg must be git-committed BEFORE a verdict launch
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))   # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (not yet committed)"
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
    return {"L_INT_verdict": L_INT_VERDICT, "N_SETTLE_verdict": N_SETTLE_VERDICT,
            "N_ACTIVE_verdict": N_ACTIVE_VERDICT, "N_HO_verdict": N_HO_VERDICT, "SEEDS": SEEDS_VERDICT,
            "BETA_Q": BETA_Q, "D_ACTIVE": D_ACTIVE, "LYAP_CEIL": LYAP_CEIL, "chance": CHANCE,
            "K_DIS": rc.K_DIS, "K_CRIT": rc.K_CRIT, "K_ORD": rc.K_ORD,
            "ABOVE_CHANCE": ABOVE_CHANCE, "MOTION_MARGIN": MOTION_MARGIN, "PEAK_MARGIN": PEAK_MARGIN,
            "APPROACH_GAP": APPROACH_GAP, "BEAT_MEM_MARGIN": BEAT_MEM_MARGIN,
            "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN, "PARTIAL_DECAY": PARTIAL_DECAY}


# ============================================================================
# SMOKE — machinery + passive-at-chance + energy-decoder + both-way (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, na = L_INT_SMOKE, N_SETTLE_SMOKE, N_ACTIVE_SMOKE
    print("=" * 96)
    print("THE ACTIVE-EXPLORATION / ENERGY-DECODING ROUTING RIG [SMOKE] — machinery + passive-at-chance + both-way")
    print("=" * 96)
    out = {"mode": "smoke", "frozen_constants": frozen_constants(),
           "operator": "finite-T Langevin on the query-key-PINNED XY potential (gradient flow + shared-noise)",
           "chance": CHANCE}

    # --- S1. the task is content-addressed (rc oracles at chance + memory-only ESN fails) [rc VERBATIM] ---
    print("\n[S1] TASK content-addressed?  rc recency oracles at chance + memory-only ESN fails:")
    ctx = rc.make_contexts(3000, seed=1)
    orc = rc.oracle_accuracies(ctx)
    recency_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    tr = rc.make_contexts(1200, seed=2); ho = rc.make_contexts(600, seed=3)
    memc = rc.memory_only_control(tr, ho, seed=90001, target_key=rc.TASK_ROUTING)
    mem_fails = (memc["acc_esn_ridge"] < CHANCE + 0.10) and (memc["acc_ewma_ridge_best"] < CHANCE + 0.10)
    print(f"    oracles last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
          f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} (chance={CHANCE:.3f})")
    print(f"    memory-only ESN={memc['acc_esn_ridge']:.3f} EWMA={memc['acc_ewma_ridge_best']:.3f} "
          f"(< {CHANCE + 0.10:.3f}) -> recency {'FAILS (good)' if mem_fails else 'CLEARS (leak!)'}")
    out["content_addressed"] = {"oracles": orc, "memory_only": memc,
                                "recency_at_chance": bool(recency_ok), "memory_only_fails": bool(mem_fails)}
    print(f"    -> content-addressed (recency provably fails): {'PASS' if recency_ok and mem_fails else 'FAIL'}")

    # --- S2. the ENERGY DECODER recovers a planted value basin (synthetic unit test) ---
    print("\n[S2] ENERGY DECODER on synthetics (recovers a planted value basin; empty state carries no signal):")
    syn = synthetic_energy_decode_check()
    print(f"    planted-basin recovered for all {syn['n_classes']} classes = {syn['planted_basin_recovered_all_classes']}"
          f"  | no-state-independent-bias = {syn['no_state_independent_bias']}")
    out["energy_decoder_synthetic"] = syn
    print(f"    -> energy decoder works on synthetics: {'PASS' if syn['pass'] else 'FAIL'}")

    # --- S3. faithful REUSE: passive resolution == rc.run_to_query (bit-identical) ---
    print("\n[S3] FAITHFUL REUSE: passive resolution (stream + hard-clamp query) == rc.run_to_query (bit-identical):")
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    free_idx = ev.FREE_IDX
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    c0 = rc.make_context(np.random.default_rng(9))
    th_rc = rc.run_to_query(W, c0, ns, n_tot, free_idx)
    th_mine = resolve_passive(W, _stream_to_query(W, c0, ns, n_tot, free_idx), int(c0["keys"][c0["q"]]), ns)
    reuse_ok = bool(np.allclose(th_rc, th_mine, atol=1e-12))
    print(f"    max|th_rc - th_passive| = {float(np.max(np.abs(th_rc - th_mine))):.2e} -> "
          f"{'IDENTICAL (verbatim reuse)' if reuse_ok else 'DIVERGES (bug!)'}")
    out["faithful_reuse_passive_eq_rc"] = {"max_abs_diff": float(np.max(np.abs(th_rc - th_mine))), "pass": reuse_ok}
    print(f"    -> passive query == rc.run_to_query: {'PASS' if reuse_ok else 'FAIL'}")

    # --- S4. ANTI-SMUGGLING: drive is the query key (the question), decode is target-BLIND ---
    print("\n[S4] ANTI-SMUGGLING: the drive is the QUERY KEY (the question) + the retrieval is TARGET-BLIND:")
    dt = _dt_guard(W)
    asm = anti_smuggling_check(W, c0, ns, na, n_tot, free_idx, out_idx, dt)
    print(f"    drive==PHI_KEY[k_q] (a key code, not a value code) = {asm['drive_is_query_key_code']} & "
          f"{asm['drive_not_a_value_code']}")
    print(f"    target-blind: scramble ctx['target'] -> active pred {asm['pred_active']}=={asm['pred_active_scrambled']}"
          f" (active-blind={asm['target_blind_active']}, passive-blind={asm['target_blind_passive']})")
    out["anti_smuggling"] = asm
    print(f"    -> drive uses ONLY the question AND decode never sees the answer: {'PASS' if asm['pass'] else 'FAIL'}")

    # --- S5. the PASSIVE baseline reproduces ~CHANCE (energy + nearest-key), 3 phases; the ACTIVE loop RUNS ---
    print("\n[S5] PASSIVE baseline reproduces ~chance (the MOTION-off control) + the ACTIVE loop runs, 3 phases:")
    ho_s = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    passive_by_phase, active_by_phase = {}, {}
    active_mem_by_phase, passive_mem_by_phase = {}, {}
    finite_ok = True
    for name, K in rc.OP_POINTS:
        rp = eval_arm("passive", K, L, ns, na, ho_s, seed=101)
        ra = eval_arm("active", K, L, ns, na, ho_s, seed=101)
        passive_by_phase[name] = rp["acc_route_energy"]; active_by_phase[name] = ra["acc_route_energy"]
        passive_mem_by_phase[name] = rp["acc_mem_energy"]; active_mem_by_phase[name] = ra["acc_mem_energy"]
        finite_ok = finite_ok and np.isfinite(ra["acc_route_energy"]) and np.isfinite(rp["acc_route_energy"])
        print(f"    {name:11s} K={K:.2f}: PASSIVE route(E)={rp['acc_route_energy']:.3f} nk={rp['acc_route_nearest']:.3f}"
              f" | ACTIVE route(E)={ra['acc_route_energy']:.3f} nk={ra['acc_route_nearest']:.3f}  (chance={CHANCE:.3f})")
    passive_at_chance = all(passive_by_phase[n] <= CHANCE + ABOVE_CHANCE for n, _ in rc.OP_POINTS)
    active_ran = bool(finite_ok)
    out["arms_smoke"] = {"passive_route_energy": passive_by_phase, "active_route_energy": active_by_phase,
                         "passive_at_chance": bool(passive_at_chance), "active_ran": active_ran}
    print(f"    -> passive baseline at chance (route <= {CHANCE + ABOVE_CHANCE:.3f} every phase) = {passive_at_chance}"
          f" | active loop ran (finite) = {active_ran}")

    # --- S6. the ACTIVE loop is NON-CHAOTIC (two-trajectory FTLE) + PHASE certificate per operating point ---
    print("\n[S6] CHAOS CERTIFICATE (two-trajectory FTLE — gradient flow, expected non-chaotic) + PHASE (r, tau_e):")
    _orig_nbb = em.n_burn_beta
    em.n_burn_beta = lambda beta, base=None: 2500
    probe = rc.make_contexts(6, seed=6)
    phase, ftle = {}, {}
    for name, K in rc.OP_POINTS:
        rc.patch_ev(L)
        Wk = rc.make_reservoir(101, K, L)
        dtk = _dt_guard(Wk)
        cert = rc.operating_point_certificate(K, L, seed=101, n_record=1200, n_anneal=800)
        fmean, fstd = arm_ftle(Wk, probe, ns, na, n_tot, ev.FREE_IDX, dtk, D_ACTIVE, BETA_Q, seed=101, n_probe=4)
        phase[name] = cert; ftle[name] = {"ftle_mean": fmean, "ftle_std": fstd}
        print(f"    {name:11s} K={K:.2f}: r_mean={cert['r_mean']:.3f} tau_e={cert['tau_e']:7.2f} "
              f"marginal={cert['marginal']} | active-FTLE={fmean:+.4f} (+-{fstd:.4f}) "
              f"{'CHAOTIC!' if fmean > LYAP_CEIL else 'non-chaotic'}")
    em.n_burn_beta = _orig_nbb
    dis_lt_crit_lt_ord = phase["disordered"]["r_mean"] < phase["critical"]["r_mean"] < phase["ordered"]["r_mean"]
    ftle_crit = ftle["critical"]["ftle_mean"]
    out["phase_certificate"] = phase; out["chaos_ftle"] = ftle
    out["phase_ordering_dis_lt_crit_lt_ord"] = bool(dis_lt_crit_lt_ord)
    print(f"    -> r-ordering dis<crit<ord = {dis_lt_crit_lt_ord}; critical FTLE={ftle_crit:+.4f} "
          f"(<= {LYAP_CEIL}? {ftle_crit <= LYAP_CEIL})  (FTLE is a verdict token, not a smoke gate)")

    # --- S7. the ADJUDICATOR fires all three both-way tokens on synthetic outcomes ---
    print("\n[S7] ADJUDICATOR both-way tokens on synthetic outcomes (MOTION-ROUTES / MOTION-FAILS / PARTIAL):")
    a_routes = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                          {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15,
                          interaction=0.50, ftle_crit=-0.01, decay=0.0)      # motion lifts, dissociates -> ROUTES
    a_fails = adjudicate({"critical": 0.13, "ordered": 0.12, "disordered": 0.12},
                         {"critical": 0.12}, attn_acc=0.95, mem_acc=0.15,
                         interaction=0.00, ftle_crit=-0.01, decay=0.0)       # active at chance -> FAILS
    a_confound = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                            {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15,
                            interaction=0.05, ftle_crit=-0.01, decay=0.0)    # peaks but no dissociation -> PARTIAL(confound)
    a_flat = adjudicate({"critical": 0.30, "ordered": 0.26, "disordered": 0.25},
                        {"critical": 0.28}, attn_acc=0.95, mem_acc=0.15,
                        interaction=0.50, ftle_crit=-0.01, decay=0.0)        # above chance but not beating passive -> PARTIAL
    print(f"    motion-lifts+dissociates -> {a_routes['TOKEN']:14s} expect MOTION-ROUTES")
    print(f"    active-at-chance         -> {a_fails['TOKEN']:14s} expect MOTION-FAILS")
    print(f"    peaks-but-memory-confound-> {a_confound['TOKEN']:14s} ({','.join(a_confound['partial_reason'])}) expect PARTIAL")
    print(f"    lifts-but-not-beat-passive-> {a_flat['TOKEN']:14s} ({','.join(a_flat['partial_reason'])}) expect PARTIAL")
    adj_ok = bool(a_routes["TOKEN"] == "MOTION-ROUTES" and a_fails["TOKEN"] == "MOTION-FAILS"
                  and a_confound["TOKEN"] == "PARTIAL" and "MEMORY-CONFOUND" in a_confound["partial_reason"]
                  and a_flat["TOKEN"] == "PARTIAL")
    out["adjudicator_smoke"] = {"routes": a_routes["TOKEN"], "fails": a_fails["TOKEN"],
                                "confound": a_confound, "flat": a_flat, "pass": adj_ok}
    print(f"    -> adjudicator fires all three both-way tokens correctly: {'PASS' if adj_ok else 'FAIL'}")

    # --- S8. runtime projection + gate ---
    print("\n[S8] RUNTIME PROJECTION (micro-benchmark x frozen verdict grid) + GATE:")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/active-ctxrun(L={L_INT_VERDICT})={proj['sec_per_active_context_run']:.3e}  "
          f"sec/passive-ctxrun={proj['sec_per_passive_context_run']:.3e}  => ~{proj['projected_total_hours']:.2f} h")
    committed, why = prereg_committed()
    launch = ("cd foundation/experiments/ep_kuramoto && "
              "python3 -u active_exploration_routing.py --run --confirm-verdict")
    out["gate_status"] = {"prereg_committed_clean": bool(committed), "detail": why, "prereg": PREREG}
    out["verdict_launch_command"] = launch
    print(f"    [GATE] prereg '{PREREG}' committed-clean = {committed} ({why})")
    print(f"    VERDICT LAUNCH (gated): {launch}")

    smoke_pass = bool(recency_ok and mem_fails and syn["pass"] and reuse_ok and asm["pass"]
                      and passive_at_chance and active_ran and adj_ok)
    out["smoke_pass"] = smoke_pass
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"SMOKE SUMMARY: content-addressed={recency_ok and mem_fails} energy-decoder={syn['pass']} "
          f"faithful-reuse={reuse_ok} anti-smuggling={asm['pass']} passive-at-chance={passive_at_chance} "
          f"active-ran={active_ran} adjudicator={adj_ok}  =>  {'ALL PASS' if smoke_pass else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  SMOKE proves machinery only.  The VERDICT is GATED on {PREREG} "
          f"committed.  BOTH-WAY frozen: MOTION-ROUTES / MOTION-FAILS / PARTIAL.  Honest prior: LEANS FAILS "
          f"(Exp-107 energy-after-settle == chance); the untested distinction is MOTION.")
    print("=" * 96)
    with open(os.path.join(_HERE, "active_exploration_routing_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return smoke_pass


# ============================================================================
# THE VERDICT GRID (GATED — refuses until the prereg is committed clean AND controls pass at run start)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, na = L_INT_VERDICT, N_SETTLE_VERDICT, N_ACTIVE_VERDICT
    print("=" * 96)
    print("THE ACTIVE-EXPLORATION / ENERGY-DECODING ROUTING RIG [VERDICT GRID] — the frozen grid (pre-registered)")
    print("=" * 96)

    # --- controls hard-gate at run start (mirror rc.anticheat) ---
    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a positional/frequency shortcut leaked OR memory-only did not fail. NO rows.")

    # anti-smuggling hard-gate on a probe context
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    free_idx = ev.FREE_IDX
    Wc = rc.make_reservoir(SEEDS_VERDICT[0], rc.K_CRIT, L)
    asm = anti_smuggling_check(Wc, rc.make_context(np.random.default_rng(9)), ns, na, n_tot, free_idx, out_idx,
                               _dt_guard(Wc))
    if not asm["pass"]:
        sys.exit("VERDICT ABORTED: anti-smuggling failed (the drive is not the query key OR the decode is not "
                 "target-blind). NO rows.")

    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "anticheat_battery": battery,
               "anti_smuggling": asm, "phase_certificate": {}, "per_seed": {}}

    ho_ctx = rc.make_contexts(N_HO_VERDICT, seed=TASK_HO_SEED)
    per_seed = {}
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        for name, K in rc.OP_POINTS:
            ra = eval_arm("active", K, L, ns, na, ho_ctx, seed=sd)
            rp = eval_arm("passive", K, L, ns, na, ho_ctx, seed=sd)
            per_seed[sd][name] = {"active": ra, "passive": rp}
            print(f"  [seed{sd} {name:11s}] ACTIVE route(E)={ra['acc_route_energy']:.3f} mem(E)={ra['acc_mem_energy']:.3f}"
                  f" | PASSIVE route(E)={rp['acc_route_energy']:.3f} mem(E)={rp['acc_mem_energy']:.3f}")
    results["per_seed"] = per_seed

    # phase certificates + FTLE (per phase, one seed set)
    _orig_nbb = em.n_burn_beta
    probe = rc.make_contexts(8, seed=6)
    ftle = {}
    for name, K in rc.OP_POINTS:
        rows = [rc.operating_point_certificate(K, L, seed=sd, n_record=rc.CERT_NREC_VERDICT,
                                               n_anneal=rc.CERT_ANNEAL_VERDICT) for sd in SEEDS_VERDICT]
        results["phase_certificate"][name] = rows
        rc.patch_ev(L)
        Wk = rc.make_reservoir(SEEDS_VERDICT[0], K, L)
        fmean, fstd = arm_ftle(Wk, probe, ns, na, n_tot, ev.FREE_IDX, _dt_guard(Wk), D_ACTIVE, BETA_Q,
                               seed=101, n_probe=6)
        ftle[name] = {"ftle_mean": fmean, "ftle_std": fstd}
    em.n_burn_beta = _orig_nbb
    results["chaos_ftle"] = ftle

    # comparators
    attn = rc.attention_baseline(ho_ctx, target_key=rc.TASK_ROUTING)["acc"]
    mem = rc.memory_only_control(rc.make_contexts(1500, seed=TASK_TRAIN_SEED), ho_ctx, seed=90001,
                                 target_key=rc.TASK_ROUTING)
    mem_acc = max(mem["acc_esn_ridge"], mem["acc_ewma_ridge_best"])

    def mean_phase(arm, name, key):
        return float(np.mean([per_seed[sd][name][arm][key] for sd in SEEDS_VERDICT]))

    active_route = {n: mean_phase("active", n, "acc_route_energy") for n, _ in rc.OP_POINTS}
    passive_route = {n: mean_phase("passive", n, "acc_route_energy") for n, _ in rc.OP_POINTS}
    active_mem = {n: mean_phase("active", n, "acc_mem_energy") for n, _ in rc.OP_POINTS}
    interaction, adv_r, adv_m = _interaction(active_route["critical"], active_route["ordered"],
                                             active_route["disordered"], active_mem["critical"],
                                             active_mem["ordered"], active_mem["disordered"])
    decay = float(np.mean([_partial_decay(per_seed[sd]["critical"]["active"]["accd_route_energy"])
                           for sd in SEEDS_VERDICT]))
    verdict = adjudicate(active_route, passive_route, attn, mem_acc, interaction,
                         ftle["critical"]["ftle_mean"], decay)
    verdict["interaction_detail"] = {"interaction": interaction, "adv_routing": adv_r, "adv_memory": adv_m}
    results["attention"] = attn; results["memory_only"] = mem_acc
    results["VERDICT"] = verdict
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print("FROZEN VERDICT  —  ", verdict["TOKEN"], (verdict["partial_reason"] if verdict["partial_reason"] else ""))
    print(f"  active(E) : crit={active_route['critical']:.3f} ord={active_route['ordered']:.3f} "
          f"dis={active_route['disordered']:.3f}  | passive crit={passive_route['critical']:.3f} "
          f"(active-passive={verdict['active_minus_passive_crit']:+.3f})")
    print(f"  interaction(route-vs-mem)={interaction:+.3f} (> {MEM_MATCHED_MARGIN:.3f}? {verdict['dissociates_memory']}) "
          f"| attn={attn:.3f} mem={mem_acc:.3f} FTLE_crit={ftle['critical']['ftle_mean']:+.4f} chance={CHANCE:.3f}")
    print("=" * 96)
    with open(os.path.join(_HERE, "active_exploration_routing_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + passive-at-chance + both-way (default)")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED on the prereg)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        ok = smoke()
        sys.exit(0 if ok else 1)
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}.  Commit the prereg to open the gate.")
    run_verdict()


if __name__ == "__main__":
    main()
