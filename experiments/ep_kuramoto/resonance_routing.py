#!/usr/bin/env python3
"""
THE RESONANCE-ROUTING RIG — does FREQUENCY/RESONANCE routing content-route AT CRITICALITY,
where fixed-omega (phase-key) routing did NOT and where GENERIC omega CHAOSED?

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until the pre-registration is
git-committed).  This file implements the mechanism (the FREE-RUNNING operator — AMENDED 2026-07-06,
see the operator-fix banner in the prereg), the locking sweep, the 3-phase arms, the controls, the
free-running chaos guard, and the Arnold-tongue locking check.  Adjudication thresholds are PINNED at
the exhibited locking point (frac_locked>=0.5 AND FTLE<=0.02 at critical); the machinery is smoked.

------------------------------------------------------------------------------------------------
THE VERDICT THIS BUILDS ON (winding_readout_proto_results.json + commit 9b9b6d9):
  ROUTING = SUBSTRATE-NOT-READOUT.  On the FIXED-K critical lattice with PHASE-coded keys, even the
  best structured readout (windings/PLM/Fiedler) did NOT recover content-routing (0.155 vs flat-MLP
  0.119, under the 0.15 kill margin).  The routing info is NOT IN THE REPRESENTATION.  Memory was
  PARTIAL.  So: fixed-topology symmetric-cosine Kuramoto REMEMBERS (EDGE_MEMORY_V2 / T-MEM, at
  criticality) but does NOT content-route.

THE PHYSICS REFRAME (the hypothesis this rig stages, NOT asserts):
  memory = state on a FIXED graph;  ROUTING = the graph becoming a FUNCTION OF CONTENT.  A native
  candidate: FREQUENCY/RESONANCE routing.  Encode the KEY in natural frequency omega_i, the VALUE in
  phase.  Frequency-matched oscillators PHASE-LOCK (Arnold tongue / frequency clustering — standard
  Kuramoto); unmatched DRIFT.  At query, the query-frequency resonates ONLY with the matching stored
  key; the value (phase) transports along the formed coherence.  This is communication-through-
  coherence (Fries; neuroscience): routing = SELECTIVE COHERENCE.

THE CRITICAL CAVEAT (why this is not a re-run of a known negative):
  OMEGA_VEHICLE_TEST found omega!=0 CHAOSES on GENERIC / spin-glass coupling with RANDOM frequencies
  (harmonic-memory REFUTED: "PINNED -> chaos", the Adler racetrack band does not exist on dense-random
  W).  HERE the coupling is STRUCTURED (the critical 2D-XY lattice) and omega is a SMALL DISCRETE
  content-ADDRESS channel, NOT random drive.  The sharp question: does frequency-channel routing work
  AT CRITICALITY (the edge), where GENERIC omega failed?  The CHAOS GUARD (finite-time Lyapunov) is
  the load-bearing both-way falsifier: if the critical arm is CHAOTIC (FTLE > 0), any measured
  "routing" is chaotic mixing, not coherent transport => VOID (the OMEGA_VEHICLE refutation
  reproduced at criticality).  A positive REQUIRES the substrate sit critical-not-chaotic.

------------------------------------------------------------------------------------------------
ARMS (§ below):
  (a) FREQUENCY-CHANNEL : key -> omega (discrete freq address), value -> phase; omega-restored settle
                          (theta_dot = omega + coupling) on the STRUCTURED lattice, at 3 phases
                          (ordered / critical / disordered K_int).
  (b) FIXED-OMEGA       : key -> PHASE code (PHI_KEY), value -> phase, omega = 0 (== the fixed-K
                          baseline the winding verdict ran, rc.run_to_query VERBATIM), 3 phases.
                          The contrast (a)-(b) isolates the FREQUENCY CHANNEL.
  (c) MEMORY-ONLY       : contractive fading-memory ESN + recency oracles (rc) — must FAIL (recency).
  (d) ATTENTION         : single induction head (rc) — the content-router ceiling to approach.

READOUT: the winding_readout feature grid (F0..F5 / Fall, winding_readout_proto.py) on the PHASE
  STATE ONLY.  SAME-WORD GUARD (paramount — routing is the thing we WANT, max skepticism): the
  readout has NO access to the frequency labels omega.  Enforced structurally (features are a pure
  function of the settled phase theta) AND asserted at runtime by same_word_guard_check(): permuting
  the frequency LABELS leaves the phase-only features BIT-IDENTICAL.

MEASURE per arm: order parameter r  +  finite-time Lyapunov (CHAOS GUARD — must sit critical NOT
  chaotic)  +  the Arnold-tongue locking check (frequency clustering of the query cluster).

CONTROLS PROVABLY FAIL (smoke): the frequency-channel task is content-addressed and unsolvable by
  (1) RECENCY (interior query; rc oracles at chance; ESN fails) and (2) PHASE-SIMILARITY (the key is
  carried ONLY by frequency; the query PHASE drive is a constant QUERY_CODE independent of the key,
  and the key-band phase is not a static key code, so a phase-only reader is EXACTLY chance).

REUSE (import-and-rebind, NO fork):
  rc = routing_check      : task generator, reservoir topology, phase certificate, ridge, attention
                            baseline, memory-only control, gate idiom, 2x2 dissociation adjudicator.
  wr = winding_readout_proto : the F0..F5/Fall FEATURE GRID (VERBATIM), the frozen-random MLP baseline,
                            the torus Laplacian soft modes, the memory-control task.
  em = edge_memory_v2     : the finite-T QLRO instrument (operating-point PHASE certificate r/tau_e).
  ev = ep_vehicle         : T=0 vehicle physics (step_of/grad_theta/hess_vec) — the omega-restored
                            settle is the OMEGA_VEHICLE_TEST idiom (theta <- theta - step*(g - omega))
                            rebound onto the routing lattice layout.
  fast_settle             : imported; the fast-certified settle does NOT drop into a FIXED-N
                            omega-restored settle (§ reuse ledger) — noted, not forced.

Run:  python3 resonance_routing.py            # SMOKE (default): machinery + Arnold + controls + guard
      python3 resonance_routing.py --run --confirm-verdict   # GATED verdict (refuses until T1 committed)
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
import routing_check as rc           # task + reservoir + ridge + attention + memory-only (VERBATIM)
import winding_readout_proto as wr   # the F0..F5/Fall feature grid (VERBATIM)
try:
    import fast_settle as fs         # reuse ledger (import); non-applicability noted below
    _HAVE_FAST_SETTLE = True
except Exception:                    # pragma: no cover
    _HAVE_FAST_SETTLE = False

ev = rc.ev                           # the ep_vehicle physics module (rebound by rc.patch_ev)

# The T1 pre-registration this rig instantiates (the GATE TARGET).  T1 (the design/prereg task) may
# still be converging; until it is committed clean, --run REFUSES (as designed).  The frozen tokens
# and the exact dissociation thresholds are pinned in this doc at the gate commit.
PREREG = "docs/RESONANCE_ROUTING_PREREG_2026-07-06.md"

# ============================================================================
# SCALES (inherit the winding/routing verdict scale VERBATIM — rc/wr)
# ============================================================================
L_INT_SMOKE = 6                      # N_INT=36 (tiny; machinery only)
N_SETTLE_SMOKE = 150                 # AMENDED 2026-07-06: free-running window (was 30; the free operator
#                                      needs a limit-cycle window, not a relaxation-to-fixed-point count)
N_TRAIN_SMOKE = 200
N_HO_SMOKE = 120

L_INT_VERDICT = wr.L_INT_VERDICT     # 10 => N_INT=100 (routing_check.py:79)
N_SETTLE_VERDICT = 600               # AMENDED 2026-07-06: the EXHIBITED locking window (was wr's 60).
#                                      Critical key band locks (frac_locked ~0.79-0.88) at 400-600 free-
#                                      running steps; 60 is far too short to form the running cluster.
N_TRAIN_VERDICT = wr.N_TRAIN_VERDICT     # 4000
N_HO_VERDICT = wr.N_HO_VERDICT           # 2000
KCUT_VERDICT = wr.KCUT_VERDICT
N_FIEDLER_VERDICT = wr.N_FIEDLER_VERDICT
FP_BINS_VERDICT = wr.FP_BINS_VERDICT
MEM_CTRL_LAG_VERDICT = wr.MEM_CTRL_LAG_VERDICT
SEEDS_VERDICT = wr.SEEDS_VERDICT     # [101, 102, 103]

CHANCE = rc.CHANCE                   # 1/N_VAL = 0.125
TASK_TRAIN_SEED = 82001
TASK_HO_SEED = 82002

# oscillator sub-band index layout (within the rc reservoir: key band | value band | internal | output)
KEY_IDX = np.arange(0, rc.N_KEY_OSC)                 # [0, 6)   FREE with natural frequency (the CHANNEL)
VAL_IDX = np.arange(rc.N_KEY_OSC, rc.N_IN)           # [6, 12)  clamped value PHASE drive
CODE_SEED = 89                       # frozen (matches rc/ev CODE_SEED)

# ============================================================================
# THE FREQUENCY-ADDRESS CHANNEL  (the NEW ingredient)  [DESIGN-CHOICE; PINNED 2026-07-06 from the sweep]
# ============================================================================
# A DISCRETE set of natural-frequency addresses, one per key class.  The KEY selects the key-band's
# natural frequency omega (broadcast scalar across the N_KEY_OSC key oscillators); the value selects the
# value-band PHASE (rc.PHI_VAL).  On the FREE-RUNNING operator (below) the query key's frequency
# entrains (Arnold-tongue locks) the key-band cluster into a running limit cycle; the value phase
# transports to output.
#
# AMENDED 2026-07-06 (referee operator fix).  The addresses are a TWO-BAND RESOLVABLE set: magnitudes in
# [OMEGA_MIN, OMEGA_MAX], symmetric +/-, permuted.  Symmetric-about-0 linspace (the old design) put half
# the addresses near 0 where the key band CANNOT form a running cycle (unresolvable) -> they neither lock
# nor route.  Excluding the near-0 band makes EVERY address a resolvable running frequency (the locking
# sweep exhibits frac_locked ~0.79-0.88 at criticality for |omega| in [2.5,3.5]).  OMEGA_SCALE is the
# swept scale axis (prereg §2.3); the magnitudes carry the base scale, OMEGA_SCALE=1.0 is the pinned point.
OMEGA_MIN = 2.5                      # PINNED: min address magnitude (below this the key band pins, no cycle)
OMEGA_MAX = 3.5                      # PINNED: max address magnitude (above ~D=0.3's non-chaotic ceiling risk)
OMEGA_SCALE = 1.0                    # PINNED: multiplies the address magnitudes (the swept axis; 1.0 = point)
D_NOISE = 0.3                        # PINNED: EM noise D (=temperature). Critical arm NON-chaotic at 0.3
#                                      (FTLE ~ -0.011); CHAOTIC at D=1.0 (FTLE ~ +0.08) — the guard is real.
CYCLE_FLOOR = 0.05                   # PINNED: |median key-band frequency| must exceed this = a SUSTAINED
#                                      running limit cycle (not pinned/contracted — the old anchored failure)
EVAL_INIT_SEED_R = rc.EVAL_INIT_SEED # fixed phase init (all contexts start identically — rc no-leak idiom)
NOISE_BASE = 89000                   # per-context noise-seed base (deterministic per context, independent)


def _make_addresses(n_classes, omin, omax, seed):
    """Two-band resolvable address set: distinct magnitudes in [omin, omax], half +, half -, permuted.
    Every address is a resolvable running frequency (|omega| >= omin) so every key CAN lock."""
    half = n_classes // 2
    mags = np.linspace(omin, omax, half)
    addr = np.concatenate([mags, -mags])
    if len(addr) < n_classes:                        # odd n_classes: pad with the top magnitude
        addr = np.concatenate([addr, [omax]])
    rng = np.random.default_rng(seed + 424201)
    return addr[rng.permutation(n_classes)]


OMEGA_KEY = _make_addresses(rc.N_KEY_CLASSES, OMEGA_MIN, OMEGA_MAX, CODE_SEED)


def omega_min_gap():
    """Minimum pairwise natural-frequency-address separation (the resolvability margin)."""
    s = np.sort(OMEGA_KEY)
    return float(np.min(np.diff(s))) if len(s) > 1 else 0.0


# ============================================================================
# ADJUDICATION MARGINS  (PINNED 2026-07-06 — inherit rc/wr shapes; the amendment opens the gate)
# ============================================================================
ABOVE_CHANCE = 0.10                  # PINNED: min (acc - chance) to count as routing at all
FREQ_CHANNEL_MARGIN = 0.15           # PINNED: min (freq-channel_crit - fixed-omega_crit) — the frequency
#                                      channel must ADD routing over the phase-key baseline
PEAK_MARGIN = 0.15                   # PINNED: min (crit - max(ord,dis)) — peaks at the edge
APPROACH_GAP = 0.15                  # PINNED: max (attn - crit) for "approaches ceiling"
BEAT_MEM_MARGIN = 0.15               # PINNED: min (crit - memory-only)
PARTIAL_DECAY = 0.15                 # PINNED: far-range accuracy drop flagging PARTIAL
LYAP_CHAOS_CEIL = 0.02               # PINNED: max FREE-RUNNING finite-time Lyapunov (per unit time) at the
#                                      edge; FTLE_crit > this => CHAOS (the OMEGA_VEHICLE refutation on the
#                                      free operator), any routing signal is VOID.  Exhibited: critical
#                                      FTLE ~ -0.011 (edge) at D=0.3; +0.08 (CHAOTIC) at D=1.0 — real guard.
LOCK_SPREAD_CEIL = 0.25              # PINNED: max normalized key-band frequency spread for a key oscillator
#                                      to count IN the locked cluster (Arnold-tongue coherence formed)
ORACLE_TOL = 0.03                    # phase-similarity / channel-off oracle chance tolerance
MEM_MATCHED_MARGIN = CHANCE + 0.10   # PINNED: the 2x2 interaction must clear this (§ dissociation)

STRUCTURED = wr.STRUCTURED
ALL_RIDGE_FAMILIES = wr.ALL_RIDGE_FAMILIES


# ============================================================================
# THE FREE-RUNNING RESONANCE OPERATOR  (theta_dot = omega + coupling + noise; NO ANCHOR)
# ----------------------------------------------------------------------------
# [AMENDED 2026-07-06 — the referee-caught operator fix; the CORE of the rig.]  The frequency channel is
# injected into the FREE-RUNNING finite-T noisy-Kuramoto dynamics — the SAME operator (em.run_lattice /
# em.grad_H_dense) that certified the memory edge (tau_e=60):
#     theta <- theta + dt*( omega - grad_coupling(W, theta) ) + sqrt(2 D dt) * xi     (NO onsite anchor).
# The OLD anchored T=0 settle (theta <- theta - step*(grad_theta - omega), grad_theta = coupling +
# ANCHOR*s*FREE_MASK) was a CONTRACTION map (FTLE ~ -1.3 at every OMEGA_SCALE) that damped omega and
# PINNED the state at a shifted fixed point — it CANNOT sustain the running limit cycle Arnold-locking
# requires, so frac_locked = 0.00 everywhere and the positive token was unreachable.  The free-running
# operator CAN sustain a running limit cycle (the key band locks to its address — sweep-exhibited,
# frac_locked ~0.79-0.88 at criticality) AND CAN go chaotic (FTLE > 0 off the edge / at D=1.0) — so the
# chaos guard is a REAL certification, not guaranteed contraction.  VALUE band CLAMPED (value phase held);
# key band carries the natural-frequency ADDRESS; internal+output run FREE (omega=0).  NEVER anchor the
# key band; the readout reads the running PHASE directly (F2-F5 are rotation/co-rotation invariant).
# ============================================================================
def _resonance_layout(L_int):
    """The routing layout (rc.patch_ev; sets ev globals incl ev.FREE_IDX used by the wr features).  NO
    FREE_MASK/anchor manipulation — the free-running operator uses grad_coupling (no anchor)."""
    return rc.patch_ev(L_int)                                 # (n_int, int_idx, out_idx, n_tot)


def _dt_guard(W, dt=em.DT):
    """Euler-Maruyama step guard for the dense reservoir spectral scale (em.run_generic:273 idiom)."""
    row = float(np.max(np.sum(np.abs(W), axis=1)))
    return min(dt, 0.9 / (row + 1e-9))


def _grad_coupling(W, theta):
    """Pure XY coupling gradient dH/dtheta, NO anchor: em.grad_H_dense(theta, W, K=1) VERBATIM
    (K folded into W). = s*(W@c) - c*(W@s).  This is ev.grad_theta MINUS the ANCHOR*s*FREE_MASK term."""
    return em.grad_H_dense(theta, W, 1.0)


def _coupling_hess_vec(W, theta, v):
    """Coupling Hessian-vector product H(theta) v, NO anchor (ev.hess_vec:210 algebra minus the anchor
    term).  omega is CONSTANT so it drops out of the free-running map's linearization I - dt*H."""
    c, s = np.cos(theta), np.sin(theta)
    hdiag = c * (W @ c) + s * (W @ s)
    off = c * (W @ (c * v)) + s * (W @ (s * v))
    return hdiag * v - off


def _ctx_seed(ctx, base=0):
    """Deterministic per-context noise seed (reproducible AND independent across distinct contexts)."""
    return int((np.sum(ctx["keys"] * 7 + ctx["vals"] * 13) + int(ctx["q"]) * 101 + base) % (2 ** 31 - 1))


def _omega_vector(k_class, n_tot):
    """Natural-frequency address vector: OMEGA_KEY[k]*OMEGA_SCALE on the key band, 0 elsewhere."""
    om = np.zeros(n_tot)
    om[KEY_IDX] = OMEGA_KEY[int(k_class)] * OMEGA_SCALE
    return om


def _free_init(n_tot):
    """Fixed phase init on all coords (rc no-leak idiom); value band is overwritten by its clamp."""
    return rc._fixed_init(n_tot, np.arange(n_tot))           # all coords drawn from EVAL_INIT_SEED


def freerun_omega(W, theta0, omega, n, dt, rng, D=None, clamp_idx=None, clamp_val=None, track_from=None):
    """The free-running resonance operator (NO anchor):
        theta <- theta + dt*(omega - grad_coupling(W, theta)) + sqrt(2 D dt) * xi.
    Optionally CLAMP a band (the value phase) and MARK the state at step `track_from` (for the running-
    frequency locking measurement).  Returns (theta, theta_marked)."""
    if D is None:
        D = D_NOISE
    th = theta0.copy()
    noise = math.sqrt(2.0 * D * dt)
    mark = None
    for k in range(n):
        th = th + dt * (omega - _grad_coupling(W, th)) + noise * rng.standard_normal(th.shape[0])
        if clamp_idx is not None:
            th[clamp_idx] = clamp_val
        if track_from is not None and k == track_from:
            mark = th.copy()
    return th, mark


def run_to_query_free(W, ctx, n_settle, n_tot, dt=None):
    """FREQUENCY-CHANNEL arm.  Stream the R bindings (key -> omega ADDRESS on the free operator, value ->
    clamped phase), then the query (key -> query address, value -> QUERY_CODE); read the running PHASE
    state.  The frequency-channel analogue of rc.run_to_query on the FREE-RUNNING operator."""
    if dt is None:
        dt = _dt_guard(W)
    rng = np.random.default_rng(_ctx_seed(ctx, NOISE_BASE))   # per-context thermal noise (independent)
    th = _free_init(n_tot)
    for p in range(ctx["R"]):
        om = _omega_vector(ctx["keys"][p], n_tot)             # KEY -> natural frequency ADDRESS
        th, _ = freerun_omega(W, th, om, n_settle, dt, rng, clamp_idx=VAL_IDX,
                              clamp_val=rc.PHI_VAL[ctx["vals"][p]])   # VALUE -> clamped phase
    om_q = _omega_vector(ctx["keys"][ctx["q"]], n_tot)        # QUERY -> the query address
    th, _ = freerun_omega(W, th, om_q, n_settle, dt, rng, clamp_idx=VAL_IDX, clamp_val=rc.QUERY_CODE)
    return th


def run_to_query_fixed(W, ctx, n_settle, n_tot, dt=None):
    """FIXED-OMEGA (phase-key) baseline on the SAME free-running operator (the clean A/B, prereg §3.2):
    omega=0 everywhere, KEY band CLAMPED to the phase code PHI_KEY (no frequency channel).  Isolates the
    frequency channel: (frequency arm) - (this) = the channel's contribution.  Both arms share the operator
    (both free-running noisy Kuramoto) so the ONLY difference is the frequency channel — AMENDED from the
    old anchored rc.run_to_query, which would have confounded the A/B with the operator."""
    if dt is None:
        dt = _dt_guard(W)
    rng = np.random.default_rng(_ctx_seed(ctx, NOISE_BASE))
    th = _free_init(n_tot)
    om0 = np.zeros(n_tot)
    clamp_idx = np.concatenate([KEY_IDX, VAL_IDX])            # key band clamped to a fixed PHASE (no omega)
    for p in range(ctx["R"]):
        cval = np.concatenate([rc.PHI_KEY[ctx["keys"][p]], rc.PHI_VAL[ctx["vals"][p]]])
        th, _ = freerun_omega(W, th, om0, n_settle, dt, rng, clamp_idx=clamp_idx, clamp_val=cval)
    cval = np.concatenate([rc.PHI_KEY[ctx["keys"][ctx["q"]]], rc.QUERY_CODE])
    th, _ = freerun_omega(W, th, om0, n_settle, dt, rng, clamp_idx=clamp_idx, clamp_val=cval)
    return th


# ============================================================================
# THE CHAOS GUARD — finite-time Lyapunov exponent (Benettin) of the FREE-RUNNING operator
# ----------------------------------------------------------------------------
# [AMENDED 2026-07-06.]  FTLE is measured on the FREE-RUNNING map theta <- theta + dt*(omega - grad_
# coupling) + noise, whose Jacobian is I - dt*H_coupling(theta) (omega is CONSTANT so it drops out; the
# noise does NOT enter the linearization).  This operator CAN go chaotic (the OMEGA_VEHICLE chaos lived
# on the free dynamics), so FTLE ~ 0 at the edge is a REAL certification — NOT the guaranteed -1.3
# contraction of the old anchored settle.  FTLE > LYAP_CHAOS_CEIL => CHAOS (routing = chaotic mixing, not
# coherent transport => VOID).  Uses _coupling_hess_vec (NO anchor).  Exhibited: critical FTLE ~ -0.011
# (edge) at D=0.3; +0.08 (CHAOTIC) at D=1.0.  Tangent + base clamp the value band (frozen during the query).
# ============================================================================
def finite_time_lyapunov(W, theta_start, omega, n, dt=None, D=None, seed=0, clamp_val=None):
    if dt is None:
        dt = _dt_guard(W)
    if D is None:
        D = D_NOISE
    rng = np.random.default_rng(seed + 7777)
    v = rng.standard_normal(theta_start.shape[0])
    v[VAL_IDX] = 0.0                                          # tangent lives on the free coords only
    v = v / (np.linalg.norm(v) + 1e-300)
    th = theta_start.copy()
    if clamp_val is not None:
        th[VAL_IDX] = clamp_val
    noise = math.sqrt(2.0 * D * dt)
    lyap_sum = 0.0
    for _ in range(n):
        Hv = _coupling_hess_vec(W, th, v)                    # coupling Hessian at the CURRENT state (no anchor)
        Hv[VAL_IDX] = 0.0
        v = v - dt * Hv                                       # tangent map: v <- (I - dt*H) v
        v[VAL_IDX] = 0.0
        nv = np.linalg.norm(v)
        if nv < 1e-300:
            break
        lyap_sum += math.log(nv)
        v = v / nv                                           # renormalize (Benettin)
        # advance the base state one FREE-RUNNING step (value band clamped)
        th = th + dt * (omega - _grad_coupling(W, th)) + noise * rng.standard_normal(th.shape[0])
        if clamp_val is not None:
            th[VAL_IDX] = clamp_val
    return float(lyap_sum / (n * dt))


def arm_ftle(W, ctx_list, n_settle, n_tot, dt=None, seed=0, n_probe=8):
    """Mean free-running finite-time Lyapunov over a few contexts' QUERY windows (the chaos guard)."""
    if dt is None:
        dt = _dt_guard(W)
    vals = []
    for c in ctx_list[:n_probe]:
        # run the bindings to just before the query, then measure FTLE over the query window
        rng = np.random.default_rng(_ctx_seed(c, NOISE_BASE))
        th = _free_init(n_tot)
        for p in range(c["R"]):
            om = _omega_vector(c["keys"][p], n_tot)
            th, _ = freerun_omega(W, th, om, n_settle, dt, rng, clamp_idx=VAL_IDX,
                                  clamp_val=rc.PHI_VAL[c["vals"][p]])
        om_q = _omega_vector(c["keys"][c["q"]], n_tot)
        vals.append(finite_time_lyapunov(W, th, om_q, n_settle, dt=dt, seed=seed, clamp_val=rc.QUERY_CODE))
    return float(np.mean(vals)), float(np.std(vals))


# ============================================================================
# THE ARNOLD-TONGUE LOCKING CHECK  (the mechanism-existence gate deliverable)
# ----------------------------------------------------------------------------
# (i) 2-oscillator demo (Adler): dphi/dt = dOmega - 2K sin(phi), phi = th1 - th2.  Locked iff
#     |dOmega| <= 2K (frequency difference -> 0); else DRIFT (phase slips accumulate).  [verbatim]
# (ii) per-arm on the FREE-RUNNING operator [AMENDED 2026-07-06]: does the KEY-BAND query cluster LOCK to
#      the query frequency during the query window?  Measured as the normalized spread of the key-band
#      per-oscillator RUNNING mean frequency (locked <=> spread <= LOCK_SPREAD_CEIL) AND a SUSTAINED limit
#      cycle (|median freq| > CYCLE_FLOOR — running, not pinned).  This is the exhibit the old anchored
#      operator FAILED (frac_locked=0.00) and the free operator PASSES (frac_locked ~0.79-0.88 at crit).
# ============================================================================
def arnold_two_oscillator(dOmega, K, n=20000, dt=0.01):
    """Two symmetric-coupled phase oscillators.  th_i' = omega_i - K sin(th_i - th_j).  Return the
    long-time mean frequency difference (|<dth1/dt - dth2/dt>| -> 0 iff LOCKED) and the lock flag."""
    th = np.array([0.0, 0.0])
    om = np.array([+0.5 * dOmega, -0.5 * dOmega])
    burn = n // 2
    acc = 0.0
    for k in range(n):
        d = np.array([om[0] - K * math.sin(th[0] - th[1]),
                      om[1] - K * math.sin(th[1] - th[0])])
        if k >= burn:
            acc += (d[0] - d[1])
        th = th + dt * d
    mean_freq_diff = abs(acc / (n - burn))
    locked = mean_freq_diff < 1e-3
    return {"dOmega": dOmega, "K": K, "adler_lock_halfwidth_2K": 2.0 * K,
            "mean_freq_diff": mean_freq_diff, "locked": bool(locked),
            "predicted_locked": bool(abs(dOmega) <= 2.0 * K)}


def keyband_frequency_lock(W, ctx, n_settle, n_tot, dt=None):
    """Free-running locking diagnostic (ONE context).  Stream the bindings, then drive the KEY band at
    the query address over the query window (tracking the running phase from the window midpoint), and
    measure the key band's running mean frequency.  locked = normalized spread <= LOCK_SPREAD_CEIL AND a
    SUSTAINED limit cycle (|median freq| > CYCLE_FLOOR)."""
    if dt is None:
        dt = _dt_guard(W)
    rng = np.random.default_rng(_ctx_seed(ctx, NOISE_BASE))
    th = _free_init(n_tot)
    for p in range(ctx["R"]):
        om = _omega_vector(ctx["keys"][p], n_tot)
        th, _ = freerun_omega(W, th, om, n_settle, dt, rng, clamp_idx=VAL_IDX,
                              clamp_val=rc.PHI_VAL[ctx["vals"][p]])
    om_q = _omega_vector(ctx["keys"][ctx["q"]], n_tot)
    th, mark = freerun_omega(W, th, om_q, n_settle, dt, rng, clamp_idx=VAL_IDX,
                             clamp_val=rc.QUERY_CODE, track_from=n_settle // 2)
    T = (n_settle - n_settle // 2) * dt
    Omega = (th - mark) / T                                   # running mean frequency over the query window
    Om_key = Omega[KEY_IDX]
    med = float(np.median(Om_key))
    scale = max(abs(med), 0.05)
    spread = float(np.std(Om_key) / scale)
    frac_in = float(np.mean(np.abs(Om_key - med) / scale <= LOCK_SPREAD_CEIL))
    running = abs(med) > CYCLE_FLOOR
    assigned = float(OMEGA_KEY[int(ctx["keys"][ctx["q"]])] * OMEGA_SCALE)
    r_int = float(np.abs(np.mean(np.exp(1j * th[KEY_IDX]))))
    return {"internal_freq_spread": spread, "key_freq_median": med, "assigned_omega": assigned,
            "entrainment_gap": abs(med - assigned) / max(abs(assigned), 1e-9),
            "order_param_key": r_int, "frac_in_cluster": frac_in,
            "sustained_cycle": bool(running), "locked": bool(frac_in >= 0.5 and running)}


def arm_locking(W, ctx_list, n_settle, n_tot, dt=None, seed=0, n_probe=8):
    """Mean Arnold-tongue locking diagnostic over a few contexts' query clusters (per arm), free-running.
    frac_locked = fraction of probe contexts whose query cluster LOCKED (frac_in_cluster >= 0.5 AND a
    sustained running limit cycle) — the quantity the adjudicator gates the positive token on."""
    if dt is None:
        dt = _dt_guard(W)
    spreads, absmeds, locks, runs, fracs, gaps = [], [], [], [], [], []
    for c in ctx_list[:n_probe]:
        d = keyband_frequency_lock(W, c, n_settle, n_tot, dt=dt)
        spreads.append(d["internal_freq_spread"]); absmeds.append(abs(d["key_freq_median"]))
        locks.append(float(d["locked"])); runs.append(float(d["sustained_cycle"]))
        fracs.append(d["frac_in_cluster"]); gaps.append(d["entrainment_gap"])
    return {"mean_internal_freq_spread": float(np.mean(spreads)),
            "mean_abs_key_freq_median": float(np.mean(absmeds)),   # |running rate| (avoids +/- cancellation)
            "mean_frac_in_cluster": float(np.mean(fracs)),
            "mean_entrainment_gap": float(np.mean(gaps)),
            "frac_sustained_cycle": float(np.mean(runs)),
            "frac_locked": float(np.mean(locks))}


# ============================================================================
# THE CONTROLS THAT MUST PROVABLY FAIL (analytic + measured)
# ============================================================================
def phase_similarity_oracle(contexts, W, n_settle, n_tot, layout, n=200):
    """PHASE-SIMILARITY control.  In the frequency channel the key is carried ONLY by omega; the query
    event's PHASE drive is a CONSTANT (QUERY_CODE, key-independent), and the key-band phase is not a
    static per-key code.  So a predictor with access to the settled PHASE STATE ONLY cannot identify
    the queried key => EXACTLY chance.  Measured: nearest-PSI_VAL decode of the query-settled OUTPUT
    band, on the frequency-channel substrate, WITHOUT any readout training (an untrained phase reader).
    Must be ~chance (a trained readout is the actual arm; this proves the RAW phase carries no key).
    On the FREE-RUNNING operator the output band CO-ROTATES, so the untrained absolute-phase decode is
    doubly-chance (rotation-sensitive) — exactly the control we want.  `layout` = (n_int,int_idx,out_idx,n_tot)."""
    _n_int, _int_idx, out_idx, _n_tot = layout
    hits = 0
    for c in contexts[:n]:
        th = run_to_query_free(W, c, n_settle, n_tot)
        pred = rc.decode_value(th, out_idx)                  # nearest PSI_VAL to the output phase
        hits += int(pred == c["target"])
    return {"acc_untrained_phase_decode": hits / max(1, n), "chance": CHANCE, "n": min(n, len(contexts))}


def channel_off_oracle(contexts, W, n_settle, n_tot, out_idx, n=200):
    """CHANNEL-OFF control.  Set every key's frequency to a COMMON value (OMEGA_SCALE->0): the key band
    then carries NO natural-frequency address (it just diffuses at omega=0), and the key is NOWHERE else
    (value is phase, query drive is constant).  The task is then provably unsolvable => chance.  This is
    the frequency-channel analogue of rc's A0-i oracles and the 'all omega equal' isolation."""
    global OMEGA_SCALE
    saved = OMEGA_SCALE
    OMEGA_SCALE = 0.0                                         # all omega equal (== 0): channel OFF
    try:
        hits = 0
        for c in contexts[:n]:
            th = run_to_query_free(W, c, n_settle, n_tot)
            hits += int(rc.decode_value(th, out_idx) == c["target"])
    finally:
        OMEGA_SCALE = saved
    return {"acc_channel_off": hits / max(1, n), "chance": CHANCE, "n": min(n, len(contexts))}


# ============================================================================
# THE READOUT — the winding feature grid on the PHASE STATE ONLY (SAME-WORD GUARD)
# ============================================================================
def phase_features(th, int_idx, out_idx, L_int, evecs, W, n_tot, kcut, fp_bins):
    """Every wr feature family from the SAME settled PHASE state th (the readout-fairness invariant).
    SAME-WORD GUARD: the ONLY substrate argument is th (phase).  No omega, no key labels, no frequency
    address is passed to ANY feature extractor.  (Structurally enforced by these signatures.)"""
    f0 = wr.feat_last_phase_delta(th, W, n_tot, ev.FREE_IDX, out_idx, int_idx)
    f1 = wr.feat_raw_theta(th, int_idx, out_idx)
    f2 = wr.feat_phase_field_lowk(th, int_idx, L_int, kcut)
    f3 = wr.feat_plm_fingerprint(th, int_idx, out_idx, fp_bins)
    f4 = wr.feat_winding(th, int_idx, L_int)
    f5 = wr.feat_fiedler(th, int_idx, evecs)
    return {"F0_delta": f0, "F1_theta": f1, "F2_field": f2, "F3_fp": f3, "F4_wind": f4,
            "F5_fied": f5, "Fall": np.concatenate([f2, f3, f4, f5])}


def same_word_guard_check(W, ctx, L_int, n_settle):
    """THE SAME-WORD GUARD (paramount).  Prove the readout has NO access to the frequency labels:
    extract the phase-only features from a settled state, then PERMUTE the frequency-address labels
    OMEGA_KEY (a different key->frequency assignment) and re-extract from the SAME phase state.  The
    features must be BIT-IDENTICAL — they are a pure function of the phase field, provably blind to the
    frequency channel.  (Routing is the thing we WANT; this forbids the frequency label leaking into
    the readout as a shortcut.)"""
    n_int, int_idx, out_idx, n_tot = _resonance_layout(L_int)
    W_ = W
    evecs = wr._torus_laplacian_low_evecs(L_int, wr.N_FIEDLER)
    th = run_to_query_free(W_, ctx, n_settle, n_tot)         # free-run (uses the frequency labels)
    feats_a = phase_features(th, int_idx, out_idx, L_int, evecs, W_, n_tot, wr.KCUT, wr.FP_BINS)
    # permute the frequency LABELS (the readout must not see them): extract from the SAME phase state
    global OMEGA_KEY
    saved = OMEGA_KEY.copy()
    OMEGA_KEY = OMEGA_KEY[np.random.default_rng(999).permutation(len(OMEGA_KEY))]
    try:
        feats_b = phase_features(th, int_idx, out_idx, L_int, evecs, W_, n_tot, wr.KCUT, wr.FP_BINS)
    finally:
        OMEGA_KEY = saved
    identical = all(np.array_equal(feats_a[k], feats_b[k]) for k in feats_a)
    max_abs_diff = max(float(np.max(np.abs(feats_a[k] - feats_b[k]))) for k in feats_a)
    return {"phase_only_features_frequency_label_invariant": bool(identical),
            "max_abs_feature_diff_under_label_permutation": max_abs_diff}


# ============================================================================
# ARM EVALUATION (ridge on the winding feature grid; frequency-channel vs fixed-omega baseline)
# ============================================================================
def _extract_grid(settle_fn, W, ctx_list, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                  kcut, fp_bins, target_key="target"):
    """Run each context to its query-settled PHASE state via settle_fn, extract every feature family
    from that state (same-word guard: settle_fn owns the encoding; features see phase only)."""
    fams = ("F0_delta", "F1_theta", "F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall")
    feats = {k: [] for k in fams}
    ys, dists = [], []
    for c in ctx_list:
        th = settle_fn(W, c, n_settle, n_tot)
        pf = phase_features(th, int_idx, out_idx, L_int, evecs, W, n_tot, kcut, fp_bins)
        for k in fams:
            feats[k].append(pf[k])
        ys.append(c[target_key]); dists.append(int(c.get("dist", 0)))
    return {k: np.array(v) for k, v in feats.items()}, np.array(ys), dists


def eval_arm(encoding, K_int, L_int, n_settle, train_ctx, ho_ctx, seed,
             kcut, n_fiedler, fp_bins, target_key="target"):
    """One (encoding in {'frequency','fixed_omega'}, operating point K_int).  Builds the reservoir,
    extracts the winding feature grid from the query-run PHASE state, ridge-fits each family.  BOTH arms
    now use the FREE-RUNNING operator (clean A/B, AMENDED 2026-07-06): 'frequency' = distinct-per-key
    omega addresses (run_to_query_free); 'fixed_omega' = omega=0, key clamped to the PHI_KEY phase code
    (run_to_query_fixed) — the phase-key baseline, re-measured on the SAME operator (was the anchored
    rc.run_to_query, which would have confounded the A/B with the operator change)."""
    n_int, int_idx, out_idx, n_tot = _resonance_layout(L_int)
    if encoding == "frequency":
        settle_fn = run_to_query_free
    elif encoding == "fixed_omega":
        settle_fn = run_to_query_fixed
    else:
        raise ValueError(encoding)
    W = rc.make_reservoir(seed, K_int, L_int)
    evecs = wr._torus_laplacian_low_evecs(L_int, n_fiedler)

    Xtr, ytr, _ = _extract_grid(settle_fn, W, train_ctx, L_int, n_settle, int_idx, out_idx, n_tot,
                                evecs, kcut, fp_bins, target_key)
    Xho, yho, dho = _extract_grid(settle_fn, W, ho_ctx, L_int, n_settle, int_idx, out_idx, n_tot,
                                  evecs, kcut, fp_bins, target_key)
    res = {"encoding": encoding, "K_int": K_int, "dims": {}, "acc": {}, "accd": {}}
    for k in Xtr:
        res["dims"][k] = int(Xtr[k].shape[1])
        a, ad = wr.ridge_acc_accd(Xtr[k], ytr, Xho[k], yho, dho)
        res["acc"][k] = a; res["accd"][k] = ad
    Htr = wr._mlp_frozen_transform(Xtr["F0_delta"], seed + 777)
    Hho = wr._mlp_frozen_transform(Xho["F0_delta"], seed + 777)
    res["dims"]["F0_mlp"] = int(Htr.shape[1])
    a, ad = wr.ridge_acc_accd(Htr, ytr, Hho, yho, dho)
    res["acc"]["F0_mlp"] = a; res["accd"]["F0_mlp"] = ad
    res["best_structured"] = float(max(res["acc"][f] for f in STRUCTURED))
    return res


# ============================================================================
# ADJUDICATION — frozen both-way tokens (thresholds PINNED 2026-07-06 at the exhibited locking point)
# ============================================================================
def adjudicate(freq_by_phase, fixed_by_phase, attn_acc, mem_acc, ftle_crit, lock_crit,
               interaction=None):
    """The frozen both-way tokens.  Primary = best-structured ridge accuracy per phase.  A positive
    REQUIRES the EXHIBITED locking-point conditions on the FREE-RUNNING operator (referee fix): the
    critical query cluster LOCKED (frac_locked >= 0.5 — a sustained running limit cycle, not the old
    anchored 0.00) AND non-chaotic (FTLE <= LYAP_CHAOS_CEIL — the edge, not chaos).  All four both-way
    tokens are kept; the readout omega-blindness guard (same_word_guard_check) is untouched.

    RESONANCE-CHAOS-VOID  : the critical frequency arm's FTLE > LYAP_CHAOS_CEIL  => chaotic (the
                            OMEGA_VEHICLE refutation reproduced at criticality on the FREE operator); ANY
                            routing signal is chaotic mixing not coherent transport => VOID (kills a positive).
    RESONANCE-ROUTES-AT-CRITICALITY : freq_crit beats chance, PEAKS at criticality vs off-crit, BEATS
                            the fixed-omega (phase-key) baseline by FREQ_CHANNEL_MARGIN (the frequency
                            channel is what routes), beats memory-only, approaches attention, AND sits
                            critical-not-chaotic (FTLE ok) AND the query cluster LOCKED (Arnold tongue).
    RESONANCE-FLAT        : routes everywhere, or NOT better than the fixed-omega baseline (channel
                            adds nothing) => frequency is not the mechanism.
    RESONANCE-FAILS       : freq_crit at chance at every phase => frequency routing does not work on the
                            substrate — the honest negative (fixed topology cannot content-route even
                            with the frequency channel; break point 1 of the correspondence stands)."""
    c = freq_by_phase["critical"]; o = freq_by_phase["ordered"]; s = freq_by_phase["disordered"]
    base = fixed_by_phase["critical"]                         # the fixed-omega phase-key baseline at crit
    above = (c - CHANCE) >= ABOVE_CHANCE
    peaked = (c - max(o, s)) >= PEAK_MARGIN
    beats_baseline = (c - base) >= FREQ_CHANNEL_MARGIN
    approaches = (attn_acc is None) or ((attn_acc - c) <= APPROACH_GAP)
    beats_mem = (c - mem_acc) >= BEAT_MEM_MARGIN
    non_chaotic = ftle_crit <= LYAP_CHAOS_CEIL
    locked = lock_crit["frac_locked"] >= 0.5 if lock_crit is not None else True

    if above and not non_chaotic:
        token = "RESONANCE-CHAOS-VOID"
    elif not above and (max(o, s) - CHANCE) < ABOVE_CHANCE:
        token = "RESONANCE-FAILS"
    elif above and peaked and beats_baseline and approaches and beats_mem and non_chaotic and locked:
        token = "RESONANCE-ROUTES-AT-CRITICALITY"
    elif above and (not peaked or not beats_baseline):
        token = "RESONANCE-FLAT"
    else:
        token = "RESONANCE-PARTIAL"
    if interaction is not None and token == "RESONANCE-ROUTES-AT-CRITICALITY" \
            and interaction <= MEM_MATCHED_MARGIN:
        token = "MEMORY-CONFOUND"
    return {"TOKEN": token, "freq_crit": c, "freq_ord": o, "freq_dis": s,
            "fixed_omega_baseline_crit": base, "freq_minus_baseline": c - base,
            "above_chance": bool(above), "peaked": bool(peaked),
            "beats_baseline_by_margin": bool(beats_baseline), "approaches_attn": bool(approaches),
            "beats_memory_only": bool(beats_mem), "non_chaotic": bool(non_chaotic),
            "ftle_crit": ftle_crit, "lyap_chaos_ceil": LYAP_CHAOS_CEIL,
            "query_cluster_locked": bool(locked),
            "frac_locked_crit": (lock_crit["frac_locked"] if lock_crit is not None else None),
            "interaction": interaction,
            "exhibited_locking_point": {"K_crit": rc.K_CRIT, "OMEGA_SCALE": OMEGA_SCALE,
                                        "omega_band": [OMEGA_MIN, OMEGA_MAX], "D_NOISE": D_NOISE,
                                        "window": N_SETTLE_VERDICT, "frac_locked_ge": 0.5,
                                        "ftle_le": LYAP_CHAOS_CEIL},
            "THRESHOLDS_FROZEN_PENDING": False}


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark x the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = _resonance_layout(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    dt = _dt_guard(W)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = rc.make_context(np.random.default_rng(1))
    for _ in range(1):
        run_to_query_free(W, ctx, ns, n_tot, dt=dt)          # warm
    t0 = time.time(); nb = 2
    for _ in range(nb):
        th = run_to_query_free(W, ctx, ns, n_tot, dt=dt)
        phase_features(th, int_idx, out_idx, L, evecs, W, n_tot, KCUT_VERDICT, FP_BINS_VERDICT)
    sec_freq = (time.time() - t0) / nb
    # fixed-omega baseline context-run (free-running, key clamped to phase code + features)
    t0 = time.time()
    for _ in range(nb):
        th = run_to_query_fixed(W, ctx, ns, n_tot, dt=dt)
        phase_features(th, int_idx, out_idx, L, evecs, W, n_tot, KCUT_VERDICT, FP_BINS_VERDICT)
    sec_fixed = (time.time() - t0) / nb
    # FTLE probe cost (one query window + tangent propagation)
    t0 = time.time()
    finite_time_lyapunov(W, run_to_query_free(W, ctx, ns, n_tot, dt=dt),
                         _omega_vector(ctx["keys"][ctx["q"]], n_tot), ns, dt=dt, clamp_val=rc.QUERY_CODE)
    sec_ftle = time.time() - t0

    n_phase, n_seed, n_task = 3, len(SEEDS_VERDICT), 2       # 3 K_int, seeds, 2 tasks (route + mem-ctrl)
    ctx_total = N_TRAIN_VERDICT + N_HO_VERDICT
    # frequency arm: 3 phases; fixed-omega arm: 3 phases; both tasks (dissociation)
    freq_runs = n_phase * n_seed * n_task * ctx_total
    fixed_runs = n_phase * n_seed * n_task * ctx_total
    ftle_probes = n_phase * n_seed * 8
    lock_probes = n_phase * n_seed * 8
    sec_total = (freq_runs * sec_freq + fixed_runs * sec_fixed
                 + (ftle_probes + lock_probes) * sec_ftle)
    return {"sec_per_freq_context_run": sec_freq, "sec_per_fixed_context_run": sec_fixed,
            "sec_per_ftle_probe": sec_ftle,
            "freq_context_runs": int(freq_runs), "fixed_context_runs": int(fixed_runs),
            "ftle_probes": int(ftle_probes), "lock_probes": int(lock_probes),
            "projected_total_hours": sec_total / 3600.0,
            "note": "FREE-RUNNING operator (AMENDED): frequency arm + fixed-omega baseline arm, 3 phases x "
                    "seeds x 2 tasks (routing + memory-control dissociation), N_SETTLE=600 free-running "
                    "steps/event; ridge feature grid on the running phase; free-running FTLE + Arnold "
                    "locking + phase-certificate.  fast_settle NOT reused (the free-running map has no "
                    "fixed point to extrapolate a soft tail to — reuse ledger)."}


# ============================================================================
# THE LOCKING SWEEP — the mechanism-existence DELIVERABLE (referee punch-list item 2)
# ----------------------------------------------------------------------------
# Sweep (OMEGA_SCALE x K_int x noise D x window) on the FREE-RUNNING dynamics and report where the QUERY
# CLUSTER provably LOCKS (frac_locked > 0.5, sustained running limit cycle) AND stays NON-CHAOTIC
# (FTLE <= LYAP_CHAOS_CEIL).  If a critical-arm cell LOCKS NON-CHAOTICALLY, the mechanism EXISTS and its
# conditions become the gate the positive token requires.  If NO cell locks in a generous sweep, that is
# the honest scoping result LOCKING-IMPOSSIBLE-ON-SUBSTRATE (the frequency-routing hypothesis dies at
# mechanism-existence, cheaply — do NOT force it).
# ============================================================================
def locking_sweep(L=None, windows=None, omega_scales=None, noises=None, n_probe=4, seed=101, verbose=True):
    global OMEGA_SCALE, D_NOISE
    if L is None:
        L = L_INT_SMOKE
    if windows is None:
        windows = [150, 600]
    if omega_scales is None:
        omega_scales = [0.3, 0.6, 1.0]                       # addr mags = OMEGA_SCALE * [OMEGA_MIN, OMEGA_MAX]
    if noises is None:
        noises = [1.0, 0.3]
    saved_om, saved_D = OMEGA_SCALE, D_NOISE
    n_int, int_idx, out_idx, n_tot = _resonance_layout(L)
    probe_ctx = rc.make_contexts(n_probe, seed=606)
    rows = []
    best = None
    if verbose:
        print(f"{'phase':>10} {'OMEGA':>6} {'addr|w|':>11} {'D':>5} {'win':>5} | "
              f"{'frac_lock':>9} {'run':>5} {'spread':>7} {'|rate|':>7} {'FTLE':>8} {'verdict':>16}")
    try:
        for name, K in rc.OP_POINTS:
            for oms in omega_scales:
                for Dn in noises:
                    for win in windows:
                        OMEGA_SCALE, D_NOISE = oms, Dn
                        W = rc.make_reservoir(seed, K, L)
                        dt = _dt_guard(W)
                        lk = arm_locking(W, probe_ctx, win, n_tot, dt=dt, seed=seed, n_probe=n_probe)
                        fmean, fstd = arm_ftle(W, probe_ctx, win, n_tot, dt=dt, seed=seed, n_probe=n_probe)
                        locked = (lk["frac_locked"] >= 0.5)
                        non_chaotic = (fmean <= LYAP_CHAOS_CEIL)
                        wins = "LOCKS+EDGE" if (locked and non_chaotic) else (
                            "chaotic" if not non_chaotic else "no-lock")
                        row = {"phase": name, "K_int": K, "OMEGA_SCALE": oms,
                               "addr_mag": [round(oms * OMEGA_MIN, 2), round(oms * OMEGA_MAX, 2)],
                               "D": Dn, "window": win, "frac_locked": lk["frac_locked"],
                               "frac_sustained_cycle": lk["frac_sustained_cycle"],
                               "spread": lk["mean_internal_freq_spread"],
                               "abs_running_rate": lk["mean_abs_key_freq_median"],
                               "entrain_gap": lk["mean_entrainment_gap"], "ftle": fmean,
                               "locked": bool(locked), "non_chaotic": bool(non_chaotic),
                               "LOCKS_NONCHAOTIC": bool(locked and non_chaotic)}
                        rows.append(row)
                        if verbose:
                            print(f"{name:>10} {oms:6.2f} {str(row['addr_mag']):>11} {Dn:5.2f} {win:5d} | "
                                  f"{lk['frac_locked']:9.2f} {lk['frac_sustained_cycle']:5.2f} "
                                  f"{lk['mean_internal_freq_spread']:7.3f} {lk['mean_abs_key_freq_median']:7.3f} "
                                  f"{fmean:+8.4f} {wins:>16}")
                        if row["LOCKS_NONCHAOTIC"] and name == "critical":
                            if best is None or lk["frac_locked"] > best["frac_locked"]:
                                best = row
    finally:
        OMEGA_SCALE, D_NOISE = saved_om, saved_D
    impossible = bool(best is None and not any(r["LOCKS_NONCHAOTIC"] for r in rows))
    return {"rows": rows, "exhibited_locking_point": best,
            "LOCKING_IMPOSSIBLE_ON_SUBSTRATE": impossible,
            "any_critical_locks_nonchaotic": bool(best is not None)}


# ============================================================================
# GATE — refuse --run until the T1 prereg is git-committed clean (house idiom, rc/wr shape)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))   # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (T1 not yet committed)"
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
# SMOKE — machinery + Arnold demo + controls-fail + chaos guard + same-word guard (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns = L_INT_SMOKE, N_SETTLE_SMOKE
    print("=" * 94)
    print("THE RESONANCE-ROUTING RIG [SMOKE] — mechanism + Arnold + controls + chaos guard (NOT a verdict)")
    print("=" * 94)
    out = {"mode": "smoke", "scale": {"L_INT": L, "N_SETTLE": ns, "K_CRIT": rc.K_CRIT},
           "operator": "FREE-RUNNING noisy Kuramoto (theta_dot = omega + coupling + noise, NO anchor)",
           "frequency_channel": {"OMEGA_MIN": OMEGA_MIN, "OMEGA_MAX": OMEGA_MAX, "OMEGA_SCALE": OMEGA_SCALE,
                                 "D_NOISE": D_NOISE, "n_addresses": int(rc.N_KEY_CLASSES),
                                 "omega_min_gap": omega_min_gap(), "PINNED": True}, "chance": CHANCE}

    # --- S1. the 2-oscillator Arnold-tongue demo LOCKS (matched) / DRIFTS (mismatched) ---
    print("\n[S1] ARNOLD-TONGUE 2-osc demo (Adler: locked iff |dOmega| <= 2K):")
    K = 0.5
    matched = arnold_two_oscillator(dOmega=0.5 * 2 * K, K=K)      # inside the tongue -> LOCK
    mismatched = arnold_two_oscillator(dOmega=3.0 * 2 * K, K=K)   # outside the tongue -> DRIFT
    print(f"    matched   (dOmega={matched['dOmega']:.2f} < 2K={2*K:.2f}): "
          f"mean_freq_diff={matched['mean_freq_diff']:.2e} locked={matched['locked']}")
    print(f"    mismatched(dOmega={mismatched['dOmega']:.2f} > 2K={2*K:.2f}): "
          f"mean_freq_diff={mismatched['mean_freq_diff']:.2e} locked={mismatched['locked']}")
    arnold_ok = bool(matched["locked"] and not mismatched["locked"])
    out["arnold_demo"] = {"matched": matched, "mismatched": mismatched, "pass": arnold_ok}
    print(f"    -> matched LOCKS and mismatched DRIFTS: {'PASS' if arnold_ok else 'FAIL'}")

    # --- S2. the frequency-channel task is content-addressed (recency provably fails) ---
    print("\n[S2] TASK content-addressed?  recency oracles (rc) at chance + memory-only ESN fails:")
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
          f"(< {CHANCE+0.10:.3f}) -> recency {'FAILS (good)' if mem_fails else 'CLEARS (leak!)'}")
    out["recency_control"] = {"oracles": orc, "memory_only": memc,
                              "recency_at_chance": bool(recency_ok), "memory_only_fails": bool(mem_fails)}
    print(f"    -> content-addressed (recency provably fails): {'PASS' if recency_ok and mem_fails else 'FAIL'}")

    # --- S3. the PHASE-SIMILARITY + CHANNEL-OFF controls provably fail (frequency-specific) ---
    print("\n[S3] PHASE-SIMILARITY + CHANNEL-OFF controls (frequency-specific — must be ~chance):")
    n_int, int_idx, out_idx, n_tot = _resonance_layout(L)
    layout = (n_int, int_idx, out_idx, n_tot)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    ctrl_ctx = rc.make_contexts(200, seed=4)
    ps = phase_similarity_oracle(ctrl_ctx, W, ns, n_tot, layout, n=200)
    co = channel_off_oracle(ctrl_ctx, W, ns, n_tot, out_idx, n=200)
    ps_ok = ps["acc_untrained_phase_decode"] <= CHANCE + ORACLE_TOL + 0.05   # generous (untrained decode)
    co_ok = co["acc_channel_off"] <= CHANCE + ORACLE_TOL + 0.05
    print(f"    phase-similarity (untrained phase decode) = {ps['acc_untrained_phase_decode']:.3f} "
          f"(chance {CHANCE:.3f}) -> {'~chance (good)' if ps_ok else 'ABOVE chance (leak!)'}")
    print(f"    channel-off (all omega equal / OMEGA_SCALE=0) = {co['acc_channel_off']:.3f} "
          f"(chance {CHANCE:.3f}) -> {'~chance (good)' if co_ok else 'ABOVE chance (leak!)'}")
    out["phase_similarity_control"] = {**ps, "pass": bool(ps_ok)}
    out["channel_off_control"] = {**co, "pass": bool(co_ok)}
    print(f"    -> two frequency-specific controls provably fail: {'PASS' if ps_ok and co_ok else 'FAIL'}")

    # --- S4. the SAME-WORD GUARD: phase-only features are frequency-label-invariant (BIT-IDENTICAL) ---
    print("\n[S4] SAME-WORD GUARD (paramount): permuting frequency LABELS leaves phase-only features "
          "bit-identical:")
    sw = same_word_guard_check(W, rc.make_context(np.random.default_rng(5)), L, ns)
    sw_ok = bool(sw["phase_only_features_frequency_label_invariant"])
    print(f"    features identical under label permutation = {sw_ok}  "
          f"(max abs diff = {sw['max_abs_feature_diff_under_label_permutation']:.2e})")
    out["same_word_guard"] = {**sw, "pass": sw_ok}
    print(f"    -> readout provably has NO access to the frequency labels: {'PASS' if sw_ok else 'FAIL'}")

    # --- S5. the substrate sits at its target PHASE (r/tau_e) + CHAOS GUARD (free-running FTLE) per phase ---
    print("\n[S5] PHASE (r, tau_e — em certificate) + CHAOS GUARD (FREE-RUNNING finite-time Lyapunov):")
    _orig_nbb = em.n_burn_beta
    em.n_burn_beta = lambda beta, base=None: 2500              # smoke: short burn (verdict = full instrument)
    phase = {}
    ftle = {}
    probe_ctx = rc.make_contexts(4, seed=6)
    for name, Kk in rc.OP_POINTS:
        _resonance_layout(L)
        Warm = rc.make_reservoir(101, Kk, L)
        dt = _dt_guard(Warm)
        cert = rc.operating_point_certificate(Kk, L, seed=101, n_record=1200, n_anneal=800)
        fmean, fstd = arm_ftle(Warm, probe_ctx, ns, n_tot, dt=dt, seed=101, n_probe=4)
        phase[name] = cert; ftle[name] = {"ftle_mean": fmean, "ftle_std": fstd}
        print(f"    {name:11s} K={Kk:.2f}: r_mean={cert['r_mean']:.3f} tau_e={cert['tau_e']:7.2f} "
              f"marginal={cert['marginal']} | free-FTLE={fmean:+.4f} (+-{fstd:.4f})  "
              f"{'CHAOTIC!' if fmean > LYAP_CHAOS_CEIL else 'non-chaotic (edge)'}")
    em.n_burn_beta = _orig_nbb
    dis_lt_crit_lt_ord = phase["disordered"]["r_mean"] < phase["critical"]["r_mean"] < phase["ordered"]["r_mean"]
    out["phase_certificate"] = phase
    out["chaos_guard_ftle"] = ftle
    out["phase_ordering_dis_lt_crit_lt_ord"] = bool(dis_lt_crit_lt_ord)
    print(f"    -> r-ordering dis<crit<ord = {dis_lt_crit_lt_ord}  (free-running FTLE per phase; the CHAOS "
          f"GUARD is a verdict token, not a smoke gate)")

    # --- S5b. THE LOCKING SWEEP (the mechanism-existence DELIVERABLE) ---
    print("\n[S5b] LOCKING SWEEP (OMEGA_SCALE x K_int x D x window) on the FREE-RUNNING dynamics — the "
          "mechanism-existence deliverable (referee item 2):")
    lock_sweep = locking_sweep(L=L, windows=[150, N_SETTLE_SMOKE * 4], omega_scales=[0.3, 0.6, 1.0],
                               noises=[1.0, 0.3], n_probe=4, seed=101, verbose=True)
    out["locking_sweep"] = lock_sweep
    if lock_sweep["exhibited_locking_point"] is not None:
        elp = lock_sweep["exhibited_locking_point"]
        print(f"    -> EXHIBITED locking point (critical, non-chaotic): OMEGA_SCALE={elp['OMEGA_SCALE']} "
              f"addr|w|={elp['addr_mag']} D={elp['D']} win={elp['window']} frac_locked={elp['frac_locked']:.2f} "
              f"FTLE={elp['ftle']:+.4f}  => MECHANISM EXISTS on the free operator")
    else:
        print("    -> NO critical cell locks non-chaotically in the sweep => LOCKING-IMPOSSIBLE-ON-SUBSTRATE "
              "(honest scoping result; the frequency-routing hypothesis dies at mechanism-existence)")

    # --- S6. all ARMS run mechanically on tiny sizes (freq + fixed-omega baseline, 3 phases) ---
    print("\n[S6] ARMS run mechanically (tiny): frequency-channel + fixed-omega baseline, 3 phases:")
    tr = rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED)
    ho = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    freq_by_phase = {}; fixed_by_phase = {}
    for name, Kk in rc.OP_POINTS:
        rf = eval_arm("frequency", Kk, L, ns, tr, ho, seed=101, kcut=wr.KCUT, n_fiedler=wr.N_FIEDLER,
                      fp_bins=wr.FP_BINS)
        xf = eval_arm("fixed_omega", Kk, L, ns, tr, ho, seed=101, kcut=wr.KCUT, n_fiedler=wr.N_FIEDLER,
                      fp_bins=wr.FP_BINS)
        freq_by_phase[name] = rf["best_structured"]; fixed_by_phase[name] = xf["best_structured"]
        print(f"    {name:11s}: FREQ best-struct={rf['best_structured']:.3f} F0_mlp={rf['acc']['F0_mlp']:.3f} "
              f"| FIXED-OMEGA best-struct={xf['best_structured']:.3f} (chance={CHANCE:.3f})")
    attn = rc.attention_baseline(ho, target_key="target")["acc"]
    mem = max(memc["acc_esn_ridge"], memc["acc_ewma_ridge_best"])
    # locking + FTLE at critical for the adjudicator demonstration (free-running, at the query window)
    _resonance_layout(L); Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    lock_crit = arm_locking(Wc, probe_ctx, ns, n_tot, dt=_dt_guard(Wc), seed=101, n_probe=4)
    ftle_crit = ftle["critical"]["ftle_mean"]
    print(f"    attention ceiling={attn:.3f}  memory-only={mem:.3f}  "
          f"critical FTLE={ftle_crit:+.4f}  frac_locked={lock_crit['frac_locked']:.2f}")
    arms_ran = all(isinstance(freq_by_phase[n], float) and isinstance(fixed_by_phase[n], float)
                   for n, _ in rc.OP_POINTS)
    out["arms_smoke"] = {"frequency_best_structured": freq_by_phase,
                         "fixed_omega_best_structured": fixed_by_phase,
                         "attention_ceiling": attn, "memory_only": mem,
                         "critical_ftle": ftle_crit, "critical_locking": lock_crit, "ran": bool(arms_ran)}

    # --- S7. the adjudicator fires the both-way tokens on synthetic outcomes (incl. CHAOS-VOID) ---
    print("\n[S7] ADJUDICATOR both-way tokens on synthetic outcomes (PINNED thresholds; positive REQUIRES "
          "the exhibited locking point: frac_locked>=0.5 AND FTLE<=ceil):")
    good_lock = {"frac_locked": 1.0}
    a_routes = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                          {"critical": 0.15, "ordered": 0.14, "disordered": 0.14},
                          attn_acc=0.95, mem_acc=0.15, ftle_crit=-0.01, lock_crit=good_lock)
    a_void = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                        {"critical": 0.15, "ordered": 0.14, "disordered": 0.14},
                        attn_acc=0.95, mem_acc=0.15, ftle_crit=+0.50, lock_crit=good_lock)   # chaotic!
    a_flat = adjudicate({"critical": 0.60, "ordered": 0.55, "disordered": 0.52},
                        {"critical": 0.58, "ordered": 0.54, "disordered": 0.50},
                        attn_acc=0.95, mem_acc=0.15, ftle_crit=-0.01, lock_crit=good_lock)   # no channel gain
    a_fails = adjudicate({"critical": 0.13, "ordered": 0.12, "disordered": 0.12},
                         {"critical": 0.13, "ordered": 0.12, "disordered": 0.12},
                         attn_acc=0.95, mem_acc=0.15, ftle_crit=-0.01, lock_crit=good_lock)
    print(f"    routes(FTLE ok)   -> {a_routes['TOKEN']}   expect RESONANCE-ROUTES-AT-CRITICALITY")
    print(f"    routes(FTLE>ceil) -> {a_void['TOKEN']}   expect RESONANCE-CHAOS-VOID")
    print(f"    no-channel-gain   -> {a_flat['TOKEN']}   expect RESONANCE-FLAT")
    print(f"    at-chance         -> {a_fails['TOKEN']}   expect RESONANCE-FAILS")
    adj_ok = bool(a_routes["TOKEN"] == "RESONANCE-ROUTES-AT-CRITICALITY"
                  and a_void["TOKEN"] == "RESONANCE-CHAOS-VOID"
                  and a_flat["TOKEN"] == "RESONANCE-FLAT"
                  and a_fails["TOKEN"] == "RESONANCE-FAILS")
    out["adjudicator_smoke"] = {"routes": a_routes["TOKEN"], "chaos_void": a_void["TOKEN"],
                                "flat": a_flat["TOKEN"], "fails": a_fails["TOKEN"], "pass": adj_ok}
    print(f"    -> adjudicator fires all four both-way tokens correctly: {'PASS' if adj_ok else 'FAIL'}")

    # --- S8. runtime projection + gate ---
    print("\n[S8] RUNTIME PROJECTION (micro-benchmark x frozen verdict grid) + GATE:")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/freq-ctxrun(L={L_INT_VERDICT})={proj['sec_per_freq_context_run']:.3e}  "
          f"sec/fixed-ctxrun={proj['sec_per_fixed_context_run']:.3e}  => ~{proj['projected_total_hours']:.2f} h")
    committed, why = prereg_committed()
    launch = ("cd foundation/experiments/ep_kuramoto && "
              "python3 -u resonance_routing.py --run --confirm-verdict")
    out["gate_status"] = {"prereg_committed_clean": bool(committed), "detail": why, "prereg": PREREG}
    out["verdict_launch_command"] = launch
    print(f"    [GATE] prereg '{PREREG}' committed-clean = {committed} ({why})")
    print(f"    VERDICT LAUNCH (gated): {launch}")
    print(f"    fast_settle imported = {_HAVE_FAST_SETTLE} (reuse ledger: NOT applicable to the FREE-RUNNING "
          f"operator — no fixed point to extrapolate a soft tail to)")

    mech_exists = lock_sweep["exhibited_locking_point"] is not None
    smoke_pass = bool(arnold_ok and recency_ok and mem_fails and ps_ok and co_ok and sw_ok
                      and arms_ran and adj_ok and mech_exists)
    out["mechanism_exists_free_operator"] = bool(mech_exists)
    out["smoke_pass"] = smoke_pass
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 94)
    print(f"SMOKE SUMMARY: arnold={arnold_ok} recency-fails={recency_ok and mem_fails} "
          f"phase-sim-fails={ps_ok} channel-off-fails={co_ok} same-word-guard={sw_ok} "
          f"arms-ran={arms_ran} adjudicator={adj_ok} MECHANISM-LOCKS={mech_exists}  "
          f"=>  {'ALL PASS' if smoke_pass else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  Operator FIXED: free-running (theta_dot=omega+coupling+noise, NO "
          f"anchor) — the query cluster LOCKS (was frac_locked=0.00 on the anchored contraction).  The "
          f"VERDICT is GATED on {PREREG} committed AND controls passing at run start.  Thresholds PINNED.")
    print("=" * 94)
    with open(os.path.join(_HERE, "resonance_routing_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return smoke_pass


# ============================================================================
# THE VERDICT GRID (GATED — refuses until T1 prereg committed clean AND controls pass at run start)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    print("=" * 94)
    print("THE RESONANCE-ROUTING RIG [VERDICT GRID] — the frozen grid (this IS the pre-registered run)")
    print("=" * 94)

    # --- controls hard-gate at run start (mirror rc.anticheat) ---
    ctx = rc.make_contexts(4000, seed=424242)
    orc = rc.oracle_accuracies(ctx)
    recency_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    n_int, int_idx, out_idx, n_tot = _resonance_layout(L)
    layout = (n_int, int_idx, out_idx, n_tot)
    Wc = rc.make_reservoir(SEEDS_VERDICT[0], rc.K_CRIT, L)
    ps = phase_similarity_oracle(rc.make_contexts(1000, seed=5), Wc, ns, n_tot, layout, n=1000)
    co = channel_off_oracle(rc.make_contexts(1000, seed=6), Wc, ns, n_tot, out_idx, n=1000)
    if not (recency_ok and ps["acc_untrained_phase_decode"] <= CHANCE + ORACLE_TOL + 0.05
            and co["acc_channel_off"] <= CHANCE + ORACLE_TOL + 0.05):
        sys.exit("VERDICT ABORTED: a control leaked (recency / phase-similarity / channel-off). NO rows.")

    train_ctx = rc.make_contexts(N_TRAIN_VERDICT, seed=TASK_TRAIN_SEED)
    ho_ctx = rc.make_contexts(N_HO_VERDICT, seed=TASK_HO_SEED)
    mem_tr = wr.make_mem_ctrl_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    attn = rc.attention_baseline(ho_ctx, target_key="target")["acc"]
    memc = rc.memory_only_control(train_ctx, ho_ctx, seed=90001, target_key="target")
    mem = max(memc["acc_esn_ridge"], memc["acc_ewma_ridge_best"])

    results = {"mode": "verdict", "operator": "FREE-RUNNING (theta_dot=omega+coupling+noise, NO anchor)",
               "scale": {"L_INT": L, "N_SETTLE": ns, "N_TRAIN": N_TRAIN_VERDICT,
               "N_HO": N_HO_VERDICT, "SEEDS": SEEDS_VERDICT, "D_NOISE": D_NOISE,
               "OMEGA_SCALE": OMEGA_SCALE, "OMEGA_BAND": [OMEGA_MIN, OMEGA_MAX]}, "chance": CHANCE,
               "pinned_margins": {"ABOVE_CHANCE": ABOVE_CHANCE,
               "FREQ_CHANNEL_MARGIN": FREQ_CHANNEL_MARGIN, "PEAK_MARGIN": PEAK_MARGIN,
               "APPROACH_GAP": APPROACH_GAP, "BEAT_MEM_MARGIN": BEAT_MEM_MARGIN,
               "LYAP_CHAOS_CEIL": LYAP_CHAOS_CEIL, "LOCK_SPREAD_CEIL": LOCK_SPREAD_CEIL,
               "CYCLE_FLOOR": CYCLE_FLOOR},
               "attention_ceiling": attn, "memory_only": mem, "per_seed": {}}

    # per (seed, phase): frequency arm + fixed-omega arm, both tasks; FTLE + locking at each phase
    for tk in ("target", "target_mem"):
        results.setdefault("tasks", {})[tk] = {}
    per = {}
    for sd in SEEDS_VERDICT:
        per[sd] = {}
        for name, Kk in rc.OP_POINTS:
            per[sd][name] = {}
            for tk in ("target", "target_mem"):
                tr = train_ctx if tk == "target" else mem_tr
                ho = ho_ctx if tk == "target" else mem_ho
                rf = eval_arm("frequency", Kk, L, ns, tr, ho, sd, KCUT_VERDICT, N_FIEDLER_VERDICT,
                              FP_BINS_VERDICT, target_key=tk)
                xf = eval_arm("fixed_omega", Kk, L, ns, tr, ho, sd, KCUT_VERDICT, N_FIEDLER_VERDICT,
                              FP_BINS_VERDICT, target_key=tk)
                per[sd][name][tk] = {"freq": rf["best_structured"], "fixed": xf["best_structured"],
                                     "freq_full": rf, "fixed_full": xf}
            _resonance_layout(L); W = rc.make_reservoir(sd, Kk, L)
            dtW = _dt_guard(W)
            fmean, fstd = arm_ftle(W, ho_ctx, ns, n_tot, dt=dtW, seed=sd)
            lock = arm_locking(W, ho_ctx, ns, n_tot, dt=dtW, seed=sd)
            cert = rc.operating_point_certificate(Kk, L, seed=sd, n_record=rc.CERT_NREC_VERDICT,
                                                  n_anneal=rc.CERT_ANNEAL_VERDICT)
            per[sd][name]["ftle"] = {"mean": fmean, "std": fstd}
            per[sd][name]["locking"] = lock
            per[sd][name]["phase_certificate"] = cert
            print(f"  [seed{sd} {name:11s}] FREQ={per[sd][name]['target']['freq']:.3f} "
                  f"FIXED={per[sd][name]['target']['fixed']:.3f} FTLE={fmean:+.4f} "
                  f"lock={lock['frac_locked']:.2f} r={cert['r_mean']:.3f}")
    results["per_seed"] = per

    def mean_over_seeds(name, tk, enc):
        return float(np.mean([per[sd][name][tk][enc] for sd in SEEDS_VERDICT]))
    freq_by_phase = {n: mean_over_seeds(n, "target", "freq") for n, _ in rc.OP_POINTS}
    fixed_by_phase = {n: mean_over_seeds(n, "target", "fixed") for n, _ in rc.OP_POINTS}
    freq_mem = {n: mean_over_seeds(n, "target_mem", "freq") for n, _ in rc.OP_POINTS}
    ftle_crit = float(np.mean([per[sd]["critical"]["ftle"]["mean"] for sd in SEEDS_VERDICT]))
    lock_crit = {"frac_locked": float(np.mean([per[sd]["critical"]["locking"]["frac_locked"]
                                               for sd in SEEDS_VERDICT]))}
    # 2x2 dissociation interaction (memory held constant): [freq adv routing] - [freq adv memory-ctrl]
    adv_route = freq_by_phase["critical"] - max(freq_by_phase["ordered"], freq_by_phase["disordered"])
    adv_mem = freq_mem["critical"] - max(freq_mem["ordered"], freq_mem["disordered"])
    interaction = adv_route - adv_mem

    verdict = adjudicate(freq_by_phase, fixed_by_phase, attn, mem, ftle_crit, lock_crit,
                         interaction=interaction)
    results["VERDICT"] = verdict
    results["dissociation"] = {"adv_routing": adv_route, "adv_memory_ctrl": adv_mem,
                               "interaction": interaction, "mem_matched_margin": MEM_MATCHED_MARGIN}
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 94)
    print(f"FROZEN VERDICT (thresholds PINNED at the exhibited locking point) -> {verdict['TOKEN']}")
    print(f"  freq: crit={freq_by_phase['critical']:.3f} ord={freq_by_phase['ordered']:.3f} "
          f"dis={freq_by_phase['disordered']:.3f} | fixed-omega baseline crit={fixed_by_phase['critical']:.3f}")
    print(f"  freq-minus-baseline={verdict['freq_minus_baseline']:+.3f} (margin {FREQ_CHANNEL_MARGIN}) | "
          f"FTLE_crit={ftle_crit:+.4f} (ceil {LYAP_CHAOS_CEIL}) | locked={lock_crit['frac_locked']:.2f} | "
          f"interaction={interaction:+.3f}")
    print("=" * 94)
    with open(os.path.join(_HERE, "resonance_routing_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + Arnold + controls + guard (default)")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED on T1 prereg)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        ok = smoke()
        sys.exit(0 if ok else 1)
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the T1 prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}.  Commit the (amended) prereg to open the gate.")
    run_verdict()


if __name__ == "__main__":
    main()
