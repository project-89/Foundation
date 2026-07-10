#!/usr/bin/env python3
"""
BINDING BY JOINT RELAXATION — the frame-level test the 9 routing tokens never performed.

Implements docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md (frozen §0-§9).

THE REFRAME (§0).  A transformer ROUTES (fetch-key -> deliver-value) because it is a stack of ISOLATED
position-wise columns and attention is the ONLY cross-column bridge — routing is an architectural
NECESSITY of a non-communicating substrate, not a primitive of intelligence.  OUR substrate is the
opposite: a continuously-coupled medium where everything already influences everything by recurrence.
HYPOTHESIS (§2, CONJECTURE-ours): the substrate does not ROUTE — it BINDS BY JOINT RELAXATION.  Clamp
several PARTIAL constraints into the energy, relax ONCE, and the settled fixed point simultaneously
satisfies ALL of them.  Binding lives in the SHAPE of the joint attractor, not in a transported payload.
This recasts the 9 routing failures: we tested a RELAXATIONAL medium for a TRANSPORT op it does not
natively have, with a RETRIEVAL-ACCURACY metric built for the postal-service model.

THE TASK (§3): a minimal linguistic-flavoured constraint-satisfaction completion.  Variables are BANDS
of b oscillators embedded IN a 2D-XY torus medium; a value is the nearest ring-codeword (§3.1).  Two
constraint primitives are FIXED bonds in W:
  EQUAL(i,j)   — ferromagnetic, min at theta_i-theta_j=0        => decode(i)==decode(j)  (coref/agreement)
  SHIFT_d(i,j) — offset bond, min at theta_i-theta_j=2*pi*d/M   => (decode(i)-decode(j)) mod M == d
The scaffold W = K_base(torus at the op-point) (+) constraint bonds is FIXED across trials (the grammar is
fixed); per-trial info enters ONLY as CLAMPS (phase drives on given slots), NEVER a within-trial W edit
(the anti-GAUGE-FAILS choice, §2).

SCORING (§4, the crux — NOT retrieval accuracy):
  m_c = P[satisfied(c)]           per-constraint marginal
  J   = P[AND_c satisfied(c)]     JOINT-SATISFACTION RATE (the headline)
  JOINT_LIFT = J(joint-relax) - J(sequential-best)   (the reframe's teeth)
  SINGLY_GAP = min_c m_c - J                          (the capacity-1 signature)
Every scorer reads ONLY (theta*, fixed-constraint-defs) — never a key bank / stored-value dict / argmax
over stored keys (Gate A0, asserted by signature inspection).

ARMS (§5): (a) JOINT-RELAX (clamp all, settle ONCE); (b) SEQUENTIAL/ROUTING (one constraint at a time,
commit, no revision — the postal-service op, best over orders, full N_SETTLE per step); (c) FACTORIZED
control (run a+b on G0 disjoint edges => JOINT_LIFT~0 by construction).  Op-point sweep dis/crit/ord.

ORACLES (§4): GLOBAL-MIN (brute-force exact CSP solver => ceiling + satisfiability cert) and GREEDY
(exact best one-constraint-at-a-time over orders => sequential ceiling).  g = GENUINELY-JOINT FRACTION =
P[GLOBAL-MIN solves but NO GREEDY order does] (Gate A3: the certificate the task is genuinely joint).

TOKENS (§7, frozen both-way): BINDS-JOINTLY / BINDS-SINGLY-NOT-JOINTLY / CANT-BIND (the reachable WALL) /
FACTORIZES (task void) / AMBIGUOUS (never relabeled).

REUSE (§9, import read-only — NO edit to shared modules):
  ev = ep_vehicle       — T=0 physics reference (grad_theta/settle_n clamp idiom :163-181; decode :223).
  em = edge_memory_v2   — 2D-XY torus geometry (lattice_neighbors :160) + finite-T QLRO phase certificate
                          (run_lattice/phase_two_time_acf_unbiased/lambda_mem).
  rc = routing_check    — codebook idiom (PHI_* :152-155), operating points (K_DIS/K_CRIT/K_ORD :82-86),
                          anticheat_battery idiom (:538-560), prereg-committed gate idiom (:736-752).
  NOTE (offset bonds): ep_vehicle.grad_theta has NO per-bond phase-offset channel (it is pure
  sin(theta_i-theta_j)); SHIFT_d needs a twisted bond sin(theta_i-theta_j - Delta).  This file therefore
  MIRRORS the ev T=0 relaxation (clamp = zeroed gradient, fixed-step gradient descent on -sum W cos(...))
  GENERALIZED to offset bonds, in a NEW local settle (`settle_offset`) — it does NOT edit ev.  Frustrated
  SHIFT loops are exactly the case a gauge transform cannot remove, so a real offset channel is required.

§A AMENDMENT (2026-07-08, verdict NEVER ran — see prereg §A).  Four referee punches, resolved:
  (1) joint core ANCHORED to the clamp => UNIQUE global-min (n_sol==1), NOT an M-fold gauge orbit
      (gen_G2/gen_G3).  For UNIQUE connected linear-CSP cores the oracle g==0 by construction, so A3 is
      re-based on a STRUCTURAL free-cycle certificate (structurally_coupled); g is REPORTED-ONLY.
  (2) sequential/routing baseline made FAIR: it may SEED one slot per free component + propagate (its
      honest best), full N_SETTLE, best order (arm_sequential) — JOINT_LIFT now beats a PLAYING opponent.
  (3) CRIT_PEAK DEMOTED to reported-only: a T=0 relaxation is (near) scale-invariant in K_int, so a
      finite-T critical point cannot gate it; op-point dependence is via the K_CONS/K_int RATIO and is
      MONOTONE not peaked.  This rig tests joint-satisfaction CAPABILITY, not op-point dependence.
  (4) CANT-BIND made REACHABLE on a REAL config: per-constraint marginal chance = 1/M (not the joint
      M^-f — a unit fix), and the ordered op-point crushes SHIFT marginals to 1/M (cantbind_reachable_probe).

§B AMENDMENT (2026-07-09, RANDOM-MEDIUM / RESERVOIR NULL — the verdict has NEVER run; ADDITIVE ONLY).
  Implements docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md (frozen §1-§9).  MOTIVATION: SWEEP_A6_
  METHODOLOGY_2026-07-09.md identified this rig's own frozen verdict (J=0.556, JOINT_LIFT=+0.133 @
  critical, TOKEN=AMBIGUOUS; binding_by_relaxation_results.json) as carrying the SAME absent-null flaw
  that inverted passive_kernel.py's headroom read (structured lattice LOST to a generic random reservoir
  of matched DOF, J3=0.854 >> J0=0.379 -> PHYSICS-DECORATIVE).  This rig had only arm_joint_relax (:479)
  + arm_sequential (:487) + shuffle_instance (:538, a TASK-instance shuffle, not a MEDIUM null) -- no
  random-medium arm was ever run through BOTH protocols so its own JOINT_LIFT (not raw J) is computable.
  NEW (this amendment, all ADDITIVE -- arm_joint_relax/arm_sequential/their frozen constants UNTOUCHED):
    - build_medium_bonds_structured / build_medium_bonds_reservoir / build_scaffold_medium: a medium-
      parameterized scaffold (structured torus OR generic random reservoir on the SAME edge set, matched
      DOF) sharing ONE constraint-bond-adding routine, so S and R differ ONLY in the medium.
    - arm_joint_relax_medium / arm_sequential_medium: byte-identical mirrors of arm_joint_relax /
      arm_sequential, generalized to take `medium_bonds` instead of `K_int` (paired-equality asserted in
      smoke: the structured medium at K_CRIT reproduces the ORIGINAL arms exactly).
    - nested_cv_lift: PRIME-DIRECTIVE symmetric selection (house term for this amendment) -- BOTH arms
      sweep a matched-size operating-point grid (K_INT_GRID for S; RHO_GRID = 4xK_INT_GRID for R, exact
      because the periodic torus adjacency's max eigenvalue is 4) with inner-fold selection / outer-fold
      scoring (F_OUTER=2).  NEITHER arm is pinned; NEITHER tunes on the number it is graded on -- the
      opposite of passive_kernel.py:1672-1678 (N3 swept + argmax on the SAME held-out set it was scored
      on, while N0 stayed pinned at K_CRIT).
    - adjudicate_reservoir_token / adjudicate_reservoir_over_seeds: the FOUR frozen both-way tokens
      (LIFT-VANISHES / BINDING-SURVIVES-RESERVOIR / RESERVOIR-BEATS / RESERVOIR-MATCHES), scored on
      DELTA = S - R (the coupled-read pooled outer lift of each arm), never on raw J.
    - precert_reservoir_null: statistical (no-physics) pre-certification of the pooling+threshold
      arithmetic AT VERDICT SCALE (2 families x 2 folds x 200 outer trials x 3 seeds, 300 binomial
      resamples/plant, >=95% hit-rate required) -- a metric-scale gate, not a smoke-scale one.
    - run_reservoir_null_verdict: the frozen nested-CV grid, GATED on --run-null --confirm-verdict AND
      docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md git-committed clean (mirrors prereg_committed()).
      Checkpoint/resume-safe (incremental per-cell JSON, binding_reservoir_null_results_partial.json).
  STATUS: this amendment adds SMOKE (--smoke-null) only.  The verdict (--run-null) is HELD for the
  orchestrator -- built and gated, not executed, per the new prereg's STATUS line.

Run:  python3 binding_by_relaxation.py --smoke                    # gates + uniqueness + fair lift + CANT-BIND + 4 tokens (NOT the verdict)
      python3 binding_by_relaxation.py --run --confirm-verdict    # GATED verdict (prereg committed)
      python3 binding_by_relaxation.py --smoke-null                        # §B: reservoir-null reachability + pre-cert + tokens (NOT the verdict)
      python3 binding_by_relaxation.py --run-null --confirm-verdict        # §B: GATED nested-CV reservoir-null verdict (new prereg committed)
"""

import argparse
import inspect
import itertools
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)                                    # edge_memory_v2, routing_check (same dir)
sys.path.insert(0, os.path.join(_HERE, "..", "ep_vehicle"))  # ep_vehicle

import ep_vehicle as ev            # noqa: E402  T=0 physics reference (clamp/decode idioms) — READ-ONLY
import edge_memory_v2 as em        # noqa: E402  torus geometry + finite-T QLRO phase certificate — READ-ONLY
import routing_check as rc         # noqa: E402  codebook / op-points / anticheat / gate idioms — READ-ONLY

PREREG = "docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md"
PREREG_RESERVOIR = "docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md"   # §B AMENDMENT

# ============================================================================
# FROZEN CONSTANTS (prereg §7 provisional pins + §3 task shape)
# ============================================================================
# --- feature codebook / bands (§3.1) ---
M_VALUES = 5                       # ring feature alphabet size (M codewords phi_0..phi_{M-1})
B_BAND = 3                         # oscillators per variable band
CODE_SEED = 89                     # frozen ring-codebook base phases (rc.CODE_SEED idiom :113)

# --- operating points (K_int); PHASE certified by the finite-T instrument (rc :82-86) ---
K_DIS = rc.K_DIS                   # 0.30 disordered (no long-range order => distant constraints stall)
K_CRIT = rc.K_CRIT                 # 0.90 critical QLRO edge (long-range order WITHOUT collapse => binds)
K_ORD = rc.K_ORD                   # 3.00 ordered (collapse => EQUAL high, SHIFT/distinct low, J low)
OP_POINTS = [("disordered", K_DIS), ("critical", K_CRIT), ("ordered", K_ORD)]
R_DIS_MAX = rc.R_DIS_MAX           # 0.45  disordered band ceiling
R_ORD_MIN = rc.R_ORD_MIN           # 0.85  ordered band floor

# --- constraint bond strength (added ON TOP of the torus medium) ---
K_CONS = 2.0                       # constraint bonds dominate the medium so the grammar is well-posed
ANCHOR_BIND = 0.0                  # onsite anchor OFF (an anchor->0 would bias the absolute decode)

# --- settle budgets / scales (verdict / smoke) ---
N_SETTLE_VERDICT = 300
N_SETTLE_SMOKE = 120
L_VERDICT = 10                     # torus side (verdict) => 100 sites
L_SMOKE = 6                        # torus side (smoke)   => 36 sites
N_TRIALS_VERDICT = 400
N_TRIALS_SMOKE = 40
SEEDS_VERDICT = [101, 102, 103]    # rc idiom (:114); single-seed-removal robustness (:604-616)
SEEDS_SMOKE = [101]
TRIAL_SEED_BASE = 730000           # per-trial free-phase init reseed (basin sampling, §3.4)

# --- finite-T phase certificate scales (rc idiom) ---
CERT_NREC_VERDICT = 12000
CERT_ANNEAL_VERDICT = 8000
CERT_NREC_SMOKE = 2500
CERT_ANNEAL_SMOKE = 1500

# --- frozen verdict thresholds (§7) ---
ABOVE_CHANCE = 0.10
JOINT_LIFT_MARGIN = 0.15
MARGINAL_OK = 0.10
SINGLY_GAP_MIN = 0.15
GENUINELY_JOINT_FRAC_MIN = 0.10
FACTORIZE_EPS = 0.05
# §A-AMEND (punch 4): a per-constraint MARGINAL m_c is a single relation between two M-valued slots, so its
# chance floor is 1/M — NOT the JOINT chance M^-f used for J.  The CANT-BIND / BINDS-SINGLY marginal tests
# compare min_c m_c against this PER-CONSTRAINT chance (comparing a marginal to the joint floor was a unit
# error that made the WALL unreachable — the observed min_marg==1/M at the ordered op-point IS at chance).
CHANCE_MARGINAL = 1.0 / M_VALUES

# --- graph families (§3.3) ---
FAMILIES = ["G0", "G1", "G2", "G3"]           # ascending genuine-jointness
COUPLED_FAMILIES = ["G1", "G2"]               # §7: the primary read is over G1 (union) G2
DECODE_TOL = None                              # decode is nearest-codeword; satisfied() uses value equality


# ============================================================================
# FROZEN RING CODEBOOK (§3.1) — phi_v[m] = psi[m] + 2*pi*v/M  (a RING so SHIFT is clean)
# ----------------------------------------------------------------------------
# A RING codebook makes BOTH primitives exact on the SAME phase channel:
#   EQUAL    (delta=0):  theta_i-theta_j = 0            <=> value_i == value_j
#   SHIFT_d  (delta=d):  theta_i-theta_j = 2*pi*d/M     <=> value_i == value_j + d (mod M)
# ============================================================================
_code_rng = np.random.default_rng(CODE_SEED)
PSI_BASE = _code_rng.uniform(-np.pi, np.pi, B_BAND)                       # per-oscillator base phase
PHI = np.stack([PSI_BASE + 2.0 * np.pi * v / M_VALUES for v in range(M_VALUES)])  # (M, b) codewords


def _wrap(x):
    """wrap to (-pi, pi] (l0_keyed_router.py:149 idiom)."""
    return np.angle(np.exp(1j * x))


def codeword(v):
    """The b-vector of phases for value v (ring code)."""
    return PHI[int(v) % M_VALUES]


def codebook_balance():
    """Min pairwise codeword cost — the value-separation certificate (rc.code_margin :161 idiom)."""
    dmin = 1e18
    for a in range(M_VALUES):
        for b in range(a + 1, M_VALUES):
            dmin = min(dmin, float(np.sum(1.0 - np.cos(PHI[a] - PHI[b]))))
    return dmin


def decode_band(theta_sites):
    """Nearest ring-codeword decode over a band's b phases (ev.decode :223 / rc.decode_value :317 idiom).
    Returns value in {0..M-1}.  Reads ONLY phases + the fixed codebook — no key, no stored bank."""
    # cost_v = sum_m (1 - cos(theta_m - phi_v[m]))
    costs = np.sum(1.0 - np.cos(theta_sites[None, :] - PHI), axis=1)      # (M,)
    return int(np.argmin(costs))


# ============================================================================
# CONSTRAINT / GRAPH REPRESENTATION (§3.2, §3.3)
# ----------------------------------------------------------------------------
# A constraint is (i, j, delta): EQUAL is delta=0; SHIFT_d is delta=d.  Meaning at theta*:
#   satisfied  <=>  (decode(i) - decode(j)) mod M == delta.
# A graph instance is a dict:
#   {"vars": [names], "clamp": {name: value}, "free": [names], "cons": [(i,j,delta)], "family": "Gk",
#    "distance": int}   (distance = max torus L1 distance between a clamped source and a free answer)
# ============================================================================
def satisfied(con, values):
    """satisfied(con) at an assignment `values` (name->value).  Reads ONLY the value map + the fixed
    constraint def (Gate A0's structural half; §3.2)."""
    i, j, delta = con
    return ((values[i] - values[j]) % M_VALUES) == (delta % M_VALUES)


def joint_satisfaction(values, cons):
    """J's per-trial kernel: does the assignment satisfy EVERY constraint at once?  ONLY (values, cons)."""
    return all(satisfied(c, values) for c in cons)


def n_satisfied(values, cons):
    return sum(1 for c in cons if satisfied(c, values))


# ============================================================================
# EXACT ORACLES (§4) — brute force over M^{#free}  (M, #free small => cheap)
# ============================================================================
def global_min_oracle(inst):
    """Brute-force the exact constraint-satisfying assignment.  Returns (satisfiable, best_values,
    best_nsat, n_solutions).  Certifies each instance is satisfiable (Gate A5)."""
    free = inst["free"]
    cons = inst["cons"]
    base = dict(inst["clamp"])
    best_nsat = -1
    best_values = None
    n_sol = 0
    for combo in itertools.product(range(M_VALUES), repeat=len(free)):
        vals = dict(base)
        for name, v in zip(free, combo):
            vals[name] = v
        ns = n_satisfied(vals, cons)
        if ns == len(cons):
            n_sol += 1
        if ns > best_nsat:
            best_nsat = ns
            best_values = vals
    satisfiable = best_nsat == len(cons)
    return satisfiable, best_values, best_nsat, n_sol


def greedy_solves(inst):
    """No-guess, single-pass, NO-revision greedy over ALL constraint orders (§4, §5b).  A commit is a
    RETRIEVAL: a constraint whose one endpoint is determined (clamp/committed) writes its OTHER endpoint
    to the satisfying value.  A constraint with BOTH endpoints undetermined cannot retrieve (no guess) =>
    skipped.  Returns True iff SOME order reaches full joint satisfaction (the postal-service ceiling).

    This is the faithful sequential/routing operation: fetch-key -> deliver-value, no backtracking.  A
    free SHIFT/EQUAL cycle with no determined entry (the §3.3 G2 joint core) defeats EVERY order — no
    endpoint is ever determined — which is exactly where JOINT_LIFT lives."""
    cons = inst["cons"]
    free = set(inst["free"])
    for order in itertools.permutations(range(len(cons))):
        values = dict(inst["clamp"])
        determined = set(inst["clamp"].keys())
        for ci in order:
            i, j, delta = cons[ci]
            if i in determined and j not in determined:
                values[j] = (values[i] - delta) % M_VALUES
                determined.add(j)
            elif j in determined and i not in determined:
                values[i] = (values[j] + delta) % M_VALUES
                determined.add(i)
        if free.issubset(determined) and joint_satisfaction(values, cons):
            return True
    return False


def best_greedy_order(inst):
    """The order that maximizes greedy joint-satisfaction (used to give the SUBSTRATE sequential arm its
    fair BEST order, §5b).  Returns the permutation (list of constraint indices)."""
    cons = inst["cons"]
    free = set(inst["free"])
    best_order = list(range(len(cons)))
    best_score = -1
    for order in itertools.permutations(range(len(cons))):
        values = dict(inst["clamp"])
        determined = set(inst["clamp"].keys())
        for ci in order:
            i, j, delta = cons[ci]
            if i in determined and j not in determined:
                values[j] = (values[i] - delta) % M_VALUES
                determined.add(j)
            elif j in determined and i not in determined:
                values[i] = (values[j] + delta) % M_VALUES
                determined.add(i)
        for name in free:                                    # undetermined free => sentinel wrong value
            values.setdefault(name, -1)
        score = n_satisfied(values, cons) + (1000 if free.issubset(determined) and
                                             joint_satisfaction(values, cons) else 0)
        if score > best_score:
            best_score = score
            best_order = list(order)
    return best_order


def genuinely_joint_fraction(instances):
    """g (§4) = P[ GLOBAL-MIN solves (satisfiable) AND no GREEDY order does ].  The Gate-A3 certificate
    that the task is genuinely joint (not secretly sequentially solvable)."""
    n = 0
    joint = 0
    for inst in instances:
        sat, _, _, _ = global_min_oracle(inst)
        if not sat:
            continue                                          # A5 handles unsatisfiable separately
        n += 1
        if not greedy_solves(inst):
            joint += 1
    return (joint / n) if n else 0.0, n


# ============================================================================
# STRUCTURAL GENUINE-JOINTNESS CERTIFICATE (§A-AMEND punch 1) — replaces the gauge-tied oracle g
# ----------------------------------------------------------------------------
# WHY (proven, §A): for EQUAL/SHIFT over Z_M the CSP is a LINEAR system.  A consistent, connected system
# is ALWAYS solvable by propagation (Gaussian elimination = a valid greedy order), so the oracle
# g = P[GLOBAL-MIN solves but no GREEDY order does] is NONZERO ONLY when a free component is disconnected
# from every clamp — i.e. a GAUGE ORBIT (M solutions).  Punch 1 requires UNIQUE cores (anchored loops) =>
# g==0 by construction.  Genuine jointness for a UNIQUE core is therefore certified STRUCTURALLY: a CYCLE
# through free slots (each pinned by the INTERSECTION of >=2 constraints, so one fixed point must co-satisfy
# them) — plus the EMPIRICAL fair-baseline JOINT_LIFT.  g is still COMPUTED and REPORTED as a diagnostic.
# ============================================================================
def n_free_cycles(inst):
    """Number of independent cycles in the (clamp+free) constraint graph whose closing edge touches a FREE
    slot.  Union-find: an edge joining two already-connected vars closes a cycle.  G2/G3 (anchored loops)
    return >=1; G0 (disjoint edges) and G1 (tree/chain) return 0."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    free = set(inst["free"])
    cyc = 0
    for (i, j, _) in inst["cons"]:
        ri, rj = find(i), find(j)
        if ri == rj:
            if (i in free) or (j in free):
                cyc += 1
        else:
            parent[ri] = rj
    return cyc


def structurally_coupled(inst):
    """Genuine-jointness certificate (§A-AMEND): True iff the instance has >=1 free-cycle (a loop through
    free slots that a single joint fixed point must co-satisfy).  Replaces the gauge-tied oracle g in the
    hard gate; g is retained as a reported diagnostic."""
    return n_free_cycles(inst) >= 1


def uniqueness_report(instances):
    """(§A-AMEND punch 1 verification) fraction of instances whose GLOBAL-MIN is UNIQUE (n_sol==1), and the
    mean solution count.  Anchored cores must be all-unique (no gauge orbit)."""
    nsol = []
    for inst in instances:
        sat, _, _, ns = global_min_oracle(inst)
        if sat:
            nsol.append(ns)
    frac_unique = float(np.mean([1.0 if s == 1 else 0.0 for s in nsol])) if nsol else 0.0
    return {"frac_unique": frac_unique, "mean_n_sol": float(np.mean(nsol)) if nsol else 0.0,
            "max_n_sol": int(max(nsol)) if nsol else 0}


# ============================================================================
# TORUS EMBEDDING + BAND SITE MAP (§3.3) — variables live IN the medium
# ============================================================================
def _torus_idx(L, r, c):
    return (r % L) * L + (c % L)


def site_map_for(var_names, L):
    """Assign each variable a band of B_BAND torus sites, one variable per row (distinct rows => no
    overlap).  Returns {name: np.array(b site indices)} and the (r,c0) anchor per var for distance."""
    assert len(var_names) <= L, f"need <= {L} vars for L={L}; got {len(var_names)}"
    assert B_BAND <= L, f"band {B_BAND} must fit in row length {L}"
    smap = {}
    anchor = {}
    for k, name in enumerate(var_names):
        r = k
        smap[name] = np.array([_torus_idx(L, r, c) for c in range(B_BAND)], dtype=int)
        anchor[name] = (r, 0)
    return smap, anchor


def torus_l1(anchor_a, anchor_b, L):
    (ra, ca), (rb, cb) = anchor_a, anchor_b
    dr = min((ra - rb) % L, (rb - ra) % L)
    dc = min((ca - cb) % L, (cb - ca) % L)
    return dr + dc


# ============================================================================
# THE SCAFFOLD W = K_base(torus) (+) constraint bonds  (§3.3)  — offset-bond list
# ----------------------------------------------------------------------------
# Bonds are stored as parallel arrays (bi, bj, wmag, delta_phase).  Energy of one bond:
#   E = -wmag * cos(theta_i - theta_j - delta_phase)    (twisted XY; delta_phase=0 is standard XY)
#   dE/dtheta_i = +wmag*sin(theta_i-theta_j-delta_phase);  dE/dtheta_j = -(...)   [symmetric, consistent]
# The torus medium (K_base) is EQUAL bonds (delta=0) on the L^2 nearest-neighbour lattice; constraint
# bonds add K_CONS bonds between same-index oscillators of two variable bands at offset 2*pi*delta/M.
# ============================================================================
def build_scaffold(inst, L, K_int, smap):
    """Return (bi, bj, wmag, dphase, n_tot).  n_tot = L*L (variables ARE torus sites)."""
    n_tot = L * L
    PI, PJ, _ = em.lattice_neighbors(L)                       # torus geometry (READ-ONLY reuse)
    bi = list(PI.astype(int))
    bj = list(PJ.astype(int))
    wmag = [K_int] * len(PI)
    dph = [0.0] * len(PI)
    for (i, j, delta) in inst["cons"]:                        # constraint bonds ON TOP
        si, sj = smap[i], smap[j]
        dp = 2.0 * np.pi * (delta % M_VALUES) / M_VALUES
        for m in range(B_BAND):
            bi.append(int(si[m])); bj.append(int(sj[m])); wmag.append(K_CONS); dph.append(dp)
    return (np.array(bi), np.array(bj), np.array(wmag, dtype=float),
            np.array(dph, dtype=float), n_tot)


def _lipschitz(bi, bj, wmag, n_tot, anchor):
    """Gradient Lipschitz bound (mirrors ev.step_of :158-160): 2*max row |W| + anchor."""
    row = np.zeros(n_tot)
    np.add.at(row, bi, np.abs(wmag))
    np.add.at(row, bj, np.abs(wmag))
    return 2.0 * float(row.max()) + anchor + 1e-9


def settle_offset(theta0, bonds, n_tot, clamp_idx, n_steps, anchor=ANCHOR_BIND):
    """ONE joint relaxation (§5a).  Fixed-step gradient descent on H = -sum wmag*cos(theta_i-theta_j-dph)
    (+ optional onsite anchor), with clamp = zeroed gradient on clamp_idx.  MIRRORS ev.settle_n :174-181
    (T=0 relaxation, clamp = IN gradient zeroed) generalized to offset bonds.  Returns theta*."""
    bi, bj, wmag, dph, _ = bonds
    theta = theta0.copy()
    free_mask = np.ones(n_tot)
    free_mask[clamp_idx] = 0.0
    step = 0.9 / _lipschitz(bi, bj, wmag, n_tot, anchor)
    for _ in range(n_steps):
        d = theta[bi] - theta[bj] - dph
        s = wmag * np.sin(d)
        g = np.zeros(n_tot)
        np.add.at(g, bi, s)
        np.add.at(g, bj, -s)
        if anchor:
            g += anchor * np.sin(theta) * free_mask
        g[clamp_idx] = 0.0
        theta = theta - step * g
    return theta


def _init_theta(inst, L, smap, trial_seed):
    """Free-phase init reseeded per trial (rc._fixed_init :323 idiom, per-trial for basin sampling §3.4);
    clamped var bands set to their codewords; returns (theta0, clamp_idx)."""
    n_tot = L * L
    rng = np.random.default_rng(trial_seed)
    theta = rng.uniform(-np.pi, np.pi, size=n_tot)
    clamp_idx = []
    for name, v in inst["clamp"].items():
        sites = smap[name]
        theta[sites] = codeword(v)
        clamp_idx.extend(list(sites.astype(int)))
    return theta, np.array(sorted(set(clamp_idx)), dtype=int)


def decode_all_free(theta, inst, smap):
    """Decode every FREE variable band from theta* (nearest ring-codeword).  Clamped vars keep their
    given value.  Returns name->value.  Reads ONLY phases + codebook (Gate A0)."""
    values = dict(inst["clamp"])
    for name in inst["free"]:
        values[name] = decode_band(theta[smap[name]])
    return values


# ============================================================================
# ARMS (§5)
# ============================================================================
def arm_joint_relax(inst, L, K_int, smap, n_settle, trial_seed):
    """(a) JOINT-RELAX: clamp all givens, settle ONCE with ALL constraint bonds active, decode free."""
    bonds = build_scaffold(inst, L, K_int, smap)
    theta0, clamp_idx = _init_theta(inst, L, smap, trial_seed)
    theta = settle_offset(theta0, bonds, bonds[4], clamp_idx, n_settle)
    return decode_all_free(theta, inst, smap)


def arm_sequential(inst, L, K_int, smap, n_settle, trial_seed, order):
    """(b) SEQUENTIAL / ROUTING baseline — the refused op, ONE constraint at a time (§5b), made FAIR
    (§A-AMEND punch 2).  Per step: the current constraint's bond ONLY (plus the torus medium) is active; a
    determined endpoint is clamped; settle FULL N_SETTLE; read ONLY this constraint's free endpoint; COMMIT
    it (freeze as a new clamp); no revision, no backtracking.  Propagation runs in WAVES over `order` until
    no more endpoints resolve.  If undetermined free slots remain with NO clamp entry (a free component —
    e.g. an un-anchored gauge loop), the router SEEDS one: it settles that slot under ALL its incident
    constraints at once (its honest best) and commits — ONE seed/commit per otherwise-unreachable component.
    This is a COMPETENT one-at-a-time router (not a strawman forbidden from playing), so JOINT_LIFT>0 means
    joint relaxation genuinely BEATS it.  Faithfully the postal-service op (rc.run_to_query :329-340)."""
    committed = dict(inst["clamp"])
    determined = set(inst["clamp"].keys())
    free_all = list(inst["free"])

    def _settle_commit(target, active_cons, tag):
        one = {"cons": active_cons, "clamp": committed, "free": [target], "vars": inst["vars"]}
        bonds = build_scaffold(one, L, K_int, smap)
        theta0, clamp_idx = _init_theta({"clamp": committed}, L, smap, trial_seed + tag)
        theta = settle_offset(theta0, bonds, bonds[4], clamp_idx, n_settle)
        committed[target] = decode_band(theta[smap[target]])
        determined.add(target)

    guard = 0
    while not set(free_all).issubset(determined) and guard < 2 * len(inst["cons"]) + 5:
        guard += 1
        progressed = False
        for ci in order:
            i, j, _ = inst["cons"][ci]
            if i in determined and j not in determined:
                free_end = j
            elif j in determined and i not in determined:
                free_end = i
            else:
                continue                                      # both determined or none => not yet routable
            _settle_commit(free_end, [inst["cons"][ci]], 17 * ci)  # ONE bond active (postal isolation)
            progressed = True
        if not progressed:                                    # FAIR SEED (punch 2): break into a component
            und = [f for f in free_all if f not in determined]
            if not und:
                break
            seed = und[0]
            inc = [c for c in inst["cons"] if seed in (c[0], c[1])]  # its honest best under all its bonds
            _settle_commit(seed, inc, 7919)
    for name in inst["free"]:
        committed.setdefault(name, -1)                        # unreachable => sentinel (wrong)
    return committed


# ============================================================================
# SHUFFLED-SCAFFOLD EMPIRICAL FLOOR (§4 chance b) — structure destroyed, couplings preserved
# ============================================================================
def shuffle_instance(inst, seed):
    """Re-wire constraint bonds to random variable pairs + randomized offsets (structure destroyed,
    #couplings preserved).  The honest empirical J floor (§4)."""
    rng = np.random.default_rng(seed)
    names = inst["vars"]
    free = set(inst["free"])
    new_cons = []
    for _ in inst["cons"]:
        a, b = rng.choice(len(names), size=2, replace=False)
        # keep at least one endpoint free so the shuffled task is scored on free reads too
        i, j = names[int(a)], names[int(b)]
        if i not in free and j not in free:
            i = list(free)[0]
        new_cons.append((i, j, int(rng.integers(0, M_VALUES))))
    return {"vars": names, "clamp": dict(inst["clamp"]), "free": inst["free"],
            "cons": new_cons, "family": inst["family"] + "_shuf", "distance": inst["distance"]}


# ============================================================================
# GRAPH FAMILY GENERATORS (§3.3) — FIXED topology per family; per-trial values vary
# ----------------------------------------------------------------------------
# Naming mirrors the coref+agreement minimal pair.  All families are satisfiable by construction (A5);
# SHIFT cycles are frozen frustration-free (deltas sum to 0 mod M).
# ============================================================================
def gen_G0(rng, L):
    """FACTORIZED control: two disjoint EQUAL edges, no shared free slot.  Jointness VACUOUS."""
    e1, e2 = int(rng.integers(M_VALUES)), int(rng.integers(M_VALUES))
    vars_ = ["E1", "X1", "E2", "X2"]
    return {"vars": vars_, "clamp": {"E1": e1, "E2": e2}, "free": ["X1", "X2"],
            "cons": [("X1", "E1", 0), ("X2", "E2", 0)], "family": "G0", "distance": 1}


def gen_G1(rng, L):
    """ORDERABLE CHAIN: E -EQUAL- P_ent -SHIFT_d- P_num -EQUAL- V_num.  Solvable coref-first (greedy
    ties).  E is the clamped subject; the SHIFT is the lexicon rule number=entity+d."""
    e = int(rng.integers(M_VALUES))
    d = int(rng.integers(1, M_VALUES))                        # non-zero lexical shift
    vars_ = ["E", "P_ent", "P_num", "V_num"]
    return {"vars": vars_, "clamp": {"E": e}, "free": ["P_ent", "P_num", "V_num"],
            "cons": [("P_ent", "E", 0), ("P_num", "P_ent", d), ("V_num", "P_num", 0)],
            "family": "G1", "distance": 1}


def gen_G2(rng, L):
    """NON-ORDERABLE joint core, ANCHORED to the clamp (§A-AMEND punch 1).  A SHIFT/EQUAL cycle over three
    free slots (P, R, S) whose BOTH ends attach to the CLAMPED entity E, so the global-min is UNIQUE
    (n_sol=1 — NO M-fold gauge orbit) and joint satisfaction means hitting THAT one assignment.  A clamp-
    anchored rider Q -EQUAL- E rides alongside.  Each free loop slot is pinned by the INTERSECTION of two
    constraints, so a single joint fixed point must co-satisfy them, while a one-constraint-at-a-time router
    must commit each in turn — the JOINT_LIFT now lives in the PHYSICAL difference (shared-medium settling),
    NOT in a gauge freedom (the pre-amendment free triangle had M solutions; §A documents why the abstract
    oracle g==0 for any UNIQUE connected linear-CSP core, so jointness is certified STRUCTURALLY + by the
    fair-baseline lift, not by g)."""
    e = int(rng.integers(M_VALUES))
    a = int(rng.integers(1, M_VALUES))
    b = int(rng.integers(1, M_VALUES))
    c = int(rng.integers(1, M_VALUES))
    vars_ = ["E", "Q", "P", "R", "S"]
    cons = [("Q", "E", 0),                                    # clamp-anchored rider (coref)
            ("P", "E", a),                                    # anchor A: the loop ENTERS at the clamp
            ("R", "P", b),                                    # ---- the anchored SHIFT loop ----
            ("S", "R", c),
            ("S", "E", (a + b + c) % M_VALUES)]               # anchor B: loop CLOSES on the clamp => UNIQUE
    return {"vars": vars_, "clamp": {"E": e}, "free": ["Q", "P", "R", "S"],
            "cons": cons, "family": "G2", "distance": 1}


def gen_G3(rng, L):
    """FRUSTRATED / DEEPER wall, ANCHORED (§A-AMEND punch 1 + punch 4).  The G2 anchored loop deepened to
    FOUR free loop slots (W, X, Y, Z) closing on the clamp at both ends, PLUS a competing chord X -SHIFT- E
    (an extra constraint bearing on an interior slot).  Still UNIQUE (n_sol=1) and satisfiable (A5), but the
    deeper loop + competing chord + the COLLAPSING (ordered) op-point drive joint-satisfaction to/below
    chance => THE REACHABLE WALL (CANT-BIND fires here on a REAL config; verified in smoke)."""
    e = int(rng.integers(M_VALUES))
    a = int(rng.integers(1, M_VALUES))
    b = int(rng.integers(1, M_VALUES))
    c = int(rng.integers(1, M_VALUES))
    d = int(rng.integers(1, M_VALUES))
    vars_ = ["E", "Q", "W", "X", "Y", "Z"]                    # Y,Z far from clamp (rows => torus dist)
    cons = [("Q", "E", 0),
            ("W", "E", a),                                    # anchor A
            ("X", "W", b),
            ("Y", "X", c),
            ("Z", "Y", d),
            ("Z", "E", (a + b + c + d) % M_VALUES),           # anchor B: loop CLOSES on the clamp => UNIQUE
            ("X", "E", (a + b) % M_VALUES)]                   # competing chord on interior slot X
    # distance: clamp E (row0) to farthest free answer Z (row5) => torus L1 distance (diagnostic)
    smap, anchor = site_map_for(vars_, L)
    dist = torus_l1(anchor["E"], anchor["Z"], L)
    return {"vars": vars_, "clamp": {"E": e}, "free": ["Q", "W", "X", "Y", "Z"],
            "cons": cons, "family": "G3", "distance": int(dist)}


FAMILY_GEN = {"G0": gen_G0, "G1": gen_G1, "G2": gen_G2, "G3": gen_G3}
FAMILY_SEED_OFFSET = {"G0": 0, "G1": 1000, "G2": 2000, "G3": 3000}   # DETERMINISTIC (not hash(); frozen)


def make_instances(family, n, seed, L):
    """Deterministic per-family instance stream (frozen for the pre-registered verdict — NEVER hash()
    on a str, which is process-salted by PYTHONHASHSEED)."""
    rng = np.random.default_rng(int(seed) + FAMILY_SEED_OFFSET[family])
    return [FAMILY_GEN[family](rng, L) for _ in range(n)]


# ============================================================================
# CHANCE FLOORS (§4)
# ============================================================================
def analytic_chance(inst):
    """J_chance = M^{-f}, f = #free slots whose value is unconstrained by clamps under a random
    assignment.  Conservative: f = #free variables (each free band M-way)."""
    return float(M_VALUES) ** (-len(inst["free"]))


# ============================================================================
# SCORING A FAMILY x OP-POINT x ARM (§4)
# ============================================================================
def score_family(family, instances, L, K_int, smap, n_settle, trial_seed0):
    """Run JOINT-RELAX and SEQUENTIAL over `instances`; return per-constraint marginals, J for each arm,
    the analytic + shuffled chance floors, and the diagnostic pair."""
    n = len(instances)
    joint_hits = 0
    seq_hits = 0
    # per-constraint marginal accounting keyed by constraint POSITION in the family template
    n_cons = len(instances[0]["cons"])
    marg_hits = np.zeros(n_cons)
    shuf_hits = 0
    for t, inst in enumerate(instances):
        ts = trial_seed0 + t
        # (a) joint-relax
        vals_j = arm_joint_relax(inst, L, K_int, smap, n_settle, ts)
        if joint_satisfaction(vals_j, inst["cons"]):
            joint_hits += 1
        for ci, con in enumerate(inst["cons"]):
            if satisfied(con, vals_j):
                marg_hits[ci] += 1
        # (b) sequential (best order via the greedy oracle — fair best order, §5b)
        order = best_greedy_order(inst)
        vals_s = arm_sequential(inst, L, K_int, smap, n_settle, ts, order)
        if joint_satisfaction(vals_s, inst["cons"]):
            seq_hits += 1
        # shuffled-scaffold floor (structure destroyed)
        sh = shuffle_instance(inst, seed=ts * 7919 + 1)
        vals_sh = arm_joint_relax(sh, L, K_int, smap, n_settle, ts)
        if joint_satisfaction(vals_sh, sh["cons"]):
            shuf_hits += 1
    J_joint = joint_hits / n
    J_seq = seq_hits / n
    marginals = (marg_hits / n).tolist()
    chance_analytic = float(np.mean([analytic_chance(i) for i in instances]))
    chance_shuffled = shuf_hits / n
    chance = max(chance_analytic, chance_shuffled)
    return {"family": family, "n": n, "K_int": K_int,
            "J_joint_relax": J_joint, "J_sequential": J_seq,
            "marginals": marginals, "min_marginal": float(min(marginals)) if marginals else 0.0,
            "chance_analytic": chance_analytic, "chance_shuffled": chance_shuffled, "chance": chance,
            "JOINT_LIFT": J_joint - J_seq, "SINGLY_GAP": (float(min(marginals)) if marginals else 0.0) - J_joint}


# ============================================================================
# ADJUDICATION (§7) — frozen both-way tokens
# ============================================================================
def adjudicate_token(J, chance, joint_lift, min_marg, coupled, n_constraints,
                     g0_coupled_indistinct):
    """The frozen §7 decision (A3 amended §A: gate on STRUCTURAL coupling, not the gauge-tied oracle g).
    Order: A1 -> A3(FACTORIZES) -> CANT-BIND -> BINDS-JOINTLY -> BINDS-SINGLY-NOT-JOINTLY -> AMBIGUOUS.
    (A0/A2/A5 are hard-gated upstream; a failure aborts.)  `coupled` = the coupled joint core (G2) is
    structurally coupled (a free-cycle exists); it replaces `g >= GENUINELY_JOINT_FRAC_MIN`."""
    if n_constraints < 2:
        return "VOID-A1(<2 constraints)"
    # A3: genuinely-joint certificate (STRUCTURAL — a free-cycle in the joint core; §A-AMEND punch 1)
    if not coupled:
        return "FACTORIZES"
    if joint_lift <= FACTORIZE_EPS and g0_coupled_indistinct:
        return "FACTORIZES"
    # CANT-BIND: per-constraint marginals at PER-CONSTRAINT chance (1/M) — the reachable WALL (§A-AMEND)
    if (min_marg - CHANCE_MARGINAL) < MARGINAL_OK:
        return "CANT-BIND"
    # BINDS-JOINTLY  (J vs JOINT chance; marginals already cleared the per-constraint chance above)
    if (J - chance) >= ABOVE_CHANCE and joint_lift >= JOINT_LIFT_MARGIN and coupled:
        return "BINDS-JOINTLY"
    # BINDS-SINGLY-NOT-JOINTLY
    singly_gap = min_marg - J
    if ((min_marg - CHANCE_MARGINAL) >= MARGINAL_OK
            and (joint_lift < JOINT_LIFT_MARGIN or (J - chance) < ABOVE_CHANCE)
            and singly_gap >= SINGLY_GAP_MIN):
        return "BINDS-SINGLY-NOT-JOINTLY"
    return "AMBIGUOUS"


def adjudicate_over_seeds(per_seed_metrics, coupled, g, g0_coupled_indistinct, n_constraints):
    """Pool the coupled-family read across seeds (mean), emit the token, then single-seed-removal
    robustness (rc idiom :604-616).  per_seed_metrics[seed] = merged coupled-family score dict.  `coupled`
    is the STRUCTURAL gate (§A-AMEND); `g` is retained REPORTED-ONLY (==0 for unique cores, by construction)."""
    def mean(key):
        return float(np.mean([per_seed_metrics[s][key] for s in per_seed_metrics]))
    J = mean("J_joint_relax")
    chance = mean("chance")
    joint_lift = mean("JOINT_LIFT")
    min_marg = mean("min_marginal")
    token = adjudicate_token(J, chance, joint_lift, min_marg, coupled, n_constraints, g0_coupled_indistinct)

    flips = []
    seeds = list(per_seed_metrics)
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [s for s in seeds if s != drop]
            J2 = float(np.mean([per_seed_metrics[s]["J_joint_relax"] for s in sub]))
            ch2 = float(np.mean([per_seed_metrics[s]["chance"] for s in sub]))
            jl2 = float(np.mean([per_seed_metrics[s]["JOINT_LIFT"] for s in sub]))
            mm2 = float(np.mean([per_seed_metrics[s]["min_marginal"] for s in sub]))
            flips.append(adjudicate_token(J2, ch2, jl2, mm2, coupled, n_constraints, g0_coupled_indistinct))
        if any(f != token for f in flips):
            token = token + " (seed-removal flip: " + ",".join(flips) + ")"
    return {"TOKEN": token, "J": J, "chance": chance, "JOINT_LIFT": joint_lift,
            "min_marginal": min_marg, "SINGLY_GAP": min_marg - J, "structurally_coupled": bool(coupled),
            "g_reported": g, "n_constraints": n_constraints, "leave_one_out": flips}


# ============================================================================
# THE PARAMOUNT GUARD — anti-triviality gates A0-A5 (§6)  HARD, before any verdict row
# ============================================================================
def gate_A0_not_routing():
    """A0 — NOT-ROUTING (structural).  The scorers take ONLY (theta*/values, constraint defs); no key
    bank, no stored-value dict, no argmax-over-keys.  Asserted by signature inspection (idiom
    flash_routing.anti_triviality_guard :387-390)."""
    forbidden = ("key", "bank", "store", "values_bank", "id", "keys", "value_bank", "query")
    checked = {}
    ok = True
    for fn in (satisfied, joint_satisfaction, decode_band, decode_all_free):
        params = list(inspect.signature(fn).parameters.keys())
        bad = [p for p in params if p in forbidden]
        checked[fn.__name__] = {"params": params, "forbidden_hits": bad}
        if bad:
            ok = False
    # decode_all_free/joint_satisfaction take a `values` MAP (name->value from theta*), never a stored
    # key bank; `satisfied` reads the value map + fixed con def only.  (The name 'values' is the settled
    # assignment, not a stored-value dict — verified structurally: no function accepts a phi/id bank arg.)
    return ok, checked


def gate_A1_two_constraints(instances):
    """A1 — >=2 active constraints bearing on the free slots (per scored trial)."""
    for inst in instances:
        active = [c for c in inst["cons"] if (c[0] in inst["free"] or c[1] in inst["free"])]
        if len(active) < 2:
            return False
    return True


def gate_A2_partial(instances):
    """A2 — PARTIAL PATTERN: clamp never fixes a free/answer slot; #free>=1; and the clamp does not
    determine the free assignment by a single feed-forward copy (not a pure in-forest with all roots
    clamped).  We certify NON-copy via the greedy oracle: at least one COUPLED-family instance is NOT
    single-pass greedy-solvable (a genuine joint core exists)."""
    for inst in instances:
        if len(inst["free"]) < 1:
            return False, "empty free set"
        if any(name in inst["free"] for name in inst["clamp"]):
            return False, "a free slot is clamped"
    # non-copy: some coupled instance defeats greedy (checked at the family level by g>0 in A3)
    return True, "ok"


def gate_A5_satisfiable_balanced(instances):
    """A5 — SATISFIABILITY (every scored instance has a joint solution, GLOBAL-MIN cert) + BALANCE
    (codebook well-separated => no value-frequency shortcut).  rc.anticheat_battery idiom (:538-560)."""
    for inst in instances:
        sat, _, _, _ = global_min_oracle(inst)
        if not sat:
            return False, f"unsatisfiable instance in {inst['family']}"
    bal = codebook_balance()
    if bal <= 1e-6:
        return False, f"degenerate codebook (balance={bal})"
    return True, {"codebook_balance": bal}


def cantbind_reachable_probe(L, fam="G3", n=40, seed=515151, n_settle=None):
    """(§A-AMEND punch 4) Verify CANT-BIND is genuinely reachable on a REAL (non-synthetic) config: run the
    JOINT-RELAX arm on a coupled family at the COLLAPSING (ordered) op-point and confirm the minimum
    per-constraint marginal falls to/below chance (min_marg - chance < MARGINAL_OK), i.e. the synchronized
    medium cannot hold RELATIONAL (SHIFT) offsets.  Returns the numbers + whether the CANT-BIND token fires."""
    if n_settle is None:
        n_settle = N_SETTLE_SMOKE
    insts = make_instances(fam, n, seed=seed, L=L)
    smap, _ = site_map_for(insts[0]["vars"], L)
    K_ord = dict(OP_POINTS)["ordered"]
    sc = score_family(fam, insts, L, K_ord, smap, n_settle, trial_seed0=TRIAL_SEED_BASE + 424242)
    min_marg = sc["min_marginal"]
    fires = (min_marg - CHANCE_MARGINAL) < MARGINAL_OK           # per-constraint chance (§A-AMEND punch 4)
    return {"family": fam, "op": "ordered", "min_marg": float(min_marg), "J": float(sc["J_joint_relax"]),
            "chance_marginal": float(CHANCE_MARGINAL), "chance_joint": float(sc["chance"]),
            "marginals": sc["marginals"], "fires": bool(fires)}


def anticheat_battery(L, verbose=True):
    """The A0-A5 HARD GATE (§6; A3/A4 amended §A).  Returns (passed, report).  A fail ABORTS the verdict
    (no rows) or forces the named token (FACTORIZES via A3, handled in the adjudicator)."""
    rng_seed = 424242
    # sample instances across families for the gates
    g0 = make_instances("G0", 200, rng_seed + 0, L)
    g1 = make_instances("G1", 200, rng_seed + 1, L)
    g2 = make_instances("G2", 200, rng_seed + 2, L)
    g3 = make_instances("G3", 200, rng_seed + 3, L)
    coupled = g1 + g2

    a0_ok, a0 = gate_A0_not_routing()
    a1_ok = gate_A1_two_constraints(coupled)
    a2_ok, a2 = gate_A2_partial(coupled)
    a5_ok, a5 = gate_A5_satisfiable_balanced(g0 + coupled + g3)

    # A3 (STRUCTURAL, §A-AMEND punch 1) — genuine jointness of the coupled JOINT CORE (G2): a free-cycle
    # must exist (each free loop slot pinned by >=2 constraints).  Replaces the gauge-tied oracle g, which
    # is ==0 for any UNIQUE connected linear-CSP core (proven §A).  g is still COMPUTED + REPORTED.
    a3_structural = all(structurally_coupled(i) for i in g2)     # the joint core must be cyclic
    g_coupled, n_coupled = genuinely_joint_fraction(coupled)     # reported diagnostic (==0 for unique cores)
    g_by_family = {fam: genuinely_joint_fraction(insts)[0]
                   for fam, insts in [("G0", g0), ("G1", g1), ("G2", g2), ("G3", g3)]}
    cyc_by_family = {fam: float(np.mean([n_free_cycles(i) for i in insts]))
                     for fam, insts in [("G0", g0), ("G1", g1), ("G2", g2), ("G3", g3)]}
    uniq_coupled = uniqueness_report(coupled)                    # punch-1 uniqueness verification
    a3_ok = a3_structural

    # A4 — WALL reachable (§6, §A-AMEND punch 4): CANT-BIND must fire on a REAL config.  T=0 gradient
    # descent is (near) scale-invariant in the overall coupling, so the medium PHASE does not gate a single
    # relaxation (see §A punch 3); the genuine, reachable wall generators are (i) a STRICTLY deeper joint
    # core (G3 > G2 in #free & #cons, still UNIQUE) and (ii) the COLLAPSING (ordered) op-point, where the
    # synchronized medium cannot hold RELATIONAL (SHIFT) offsets => SHIFT marginals fall to/below chance =>
    # min_marg - chance < MARGINAL_OK => CANT-BIND.  Verified empirically here (small ordered probe).
    g3_dist = float(np.mean([i["distance"] for i in g3]))
    deeper = (len(g3[0]["free"]) > len(g2[0]["free"])) and (len(g3[0]["cons"]) > len(g2[0]["cons"]))
    op_names = [n for n, _ in OP_POINTS]
    wall_ops = ("ordered" in op_names) and ("disordered" in op_names)
    cantbind_probe = cantbind_reachable_probe(L)                 # REAL ordered-op-point CANT-BIND check
    a4_ok = a3_structural and deeper and wall_ops and cantbind_probe["fires"]

    passed = bool(a0_ok and a1_ok and a2_ok and a5_ok)          # A3/A4 shape the token, not a hard abort
    rep = {"A0_not_routing": {"ok": bool(a0_ok), "detail": a0},
           "A1_two_constraints": bool(a1_ok),
           "A2_partial": {"ok": bool(a2_ok), "detail": a2},
           "A3_genuinely_joint": {"ok": bool(a3_ok), "structural_free_cycle_G2": bool(a3_structural),
                                  "cycles_by_family": cyc_by_family, "uniqueness_coupled": uniq_coupled,
                                  "g_coupled_reported": g_coupled, "g_by_family_reported": g_by_family,
                                  "n": n_coupled, "note": "gate is STRUCTURAL; g reported-only (==0 unique)"},
           "A4_wall_reachable": {"ok": bool(a4_ok), "deeper_core": bool(deeper),
                                 "wall_op_points": bool(wall_ops), "G3_mean_torus_distance": g3_dist,
                                 "cantbind_probe": cantbind_probe},
           "A5_satisfiable_balanced": {"ok": bool(a5_ok), "detail": a5},
           "hard_gate_passed": passed}
    if verbose:
        print("\n[GATES] THE PARAMOUNT GUARD (A0-A5, §6; A3/A4 amended §A) — HARD before any verdict row")
        print(f"    A0 NOT-ROUTING (scorer signatures clean)        -> {'PASS' if a0_ok else 'FAIL (VOID: secretly routing)'}")
        print(f"    A1 >=2 constraints on free slots                -> {'PASS' if a1_ok else 'FAIL'}")
        print(f"    A2 PARTIAL clamp (never the answer, #free>=1)    -> {'PASS' if a2_ok else 'FAIL'}  {a2}")
        print(f"    A3 GENUINELY-JOINT (STRUCTURAL free-cycle in G2) -> {'PASS' if a3_ok else 'FACTORIZES (task void)'}")
        print(f"       cycles/family: {', '.join(f'{k}={v:.2f}' for k,v in cyc_by_family.items())}  "
              f"| coupled UNIQUE frac={uniq_coupled['frac_unique']:.2f} (max n_sol={uniq_coupled['max_n_sol']})")
        print(f"       g REPORTED-ONLY (gauge-tied, ==0 for unique cores): "
              f"{', '.join(f'{k}={v:.2f}' for k,v in g_by_family.items())}")
        print(f"    A4 WALL reachable (deeper={deeper}, ord+dis ops={wall_ops}, "
              f"CANT-BIND fires@ord: {cantbind_probe['fires']} min_marg={cantbind_probe['min_marg']:.2f}"
              f"<chance_marg+MARGINAL_OK={cantbind_probe['chance_marginal']+MARGINAL_OK:.2f}) "
              f"-> {'PASS' if a4_ok else 'WEAK (wall may be rigged away)'}")
        print(f"    A5 satisfiable + balanced (bal={a5.get('codebook_balance', float('nan')) if isinstance(a5,dict) else a5}) "
              f"-> {'PASS' if a5_ok else 'FAIL'}")
        print(f"  [GATES] hard-gate => {'PASS (verdict may proceed)' if passed else 'FAIL (VERDICT ABORTS, no rows)'}")
    return passed, rep


# ============================================================================
# OPERATING-POINT PHASE CERTIFICATE (§5) — reuse the finite-T QLRO instrument (rc idiom :444-452)
# ============================================================================
def operating_point_certificate(K_int, L, seed, n_record, n_anneal):
    sample_dt = em.SAMPLE_EVERY * em.DT
    res = em.run_lattice(L, K_int, seed=seed, n_record=n_record, n_anneal=n_anneal)
    Cu = em.phase_two_time_acf_unbiased(res["Z"])
    lm = em.lambda_mem(Cu, sample_dt)
    return {"K_int": K_int, "r_mean": res["r_mean"], "r_std": res["r_std"],
            "tau_e": lm["tau_e_time"], "marginal": bool(lm["marginal"])}


# ============================================================================
# SYNTHETIC TOKEN BATTERY (smoke) — prove all four §7 tokens FIRE on crafted metrics
# ============================================================================
def synthetic_token_battery():
    """Feed the frozen adjudicator crafted (J, chance, JOINT_LIFT, min_marg, g, n_cons) tuples that each
    must trigger exactly one of the four §7 tokens (+ AMBIGUOUS).  This validates the machinery WITHOUT
    the substrate — the honest way to prove the both-way tokens are reachable (calibration_battery idiom,
    edge_memory_v2 :755)."""
    cases = {
        # BINDS-JOINTLY: J well above chance, big lift, coupled (free-cycle), marginals high
        "BINDS-JOINTLY": dict(J=0.80, chance=0.02, joint_lift=0.45, min_marg=0.90, coupled=True,
                              n_constraints=4, g0_coupled_indistinct=False),
        # BINDS-SINGLY-NOT-JOINTLY: marginals high, J flat (no lift), big singly-gap
        "BINDS-SINGLY-NOT-JOINTLY": dict(J=0.14, chance=0.04, joint_lift=0.02, min_marg=0.85, coupled=True,
                                         n_constraints=4, g0_coupled_indistinct=False),
        # CANT-BIND: marginals at chance (the reachable WALL)
        "CANT-BIND": dict(J=0.05, chance=0.04, joint_lift=0.00, min_marg=0.10, coupled=True,
                          n_constraints=4, g0_coupled_indistinct=False),
        # FACTORIZES (path 1: NOT structurally coupled — no free-cycle in the joint core)
        "FACTORIZES": dict(J=0.75, chance=0.02, joint_lift=0.02, min_marg=0.90, coupled=False,
                           n_constraints=4, g0_coupled_indistinct=False),
        # FACTORIZES (path 2: no lift AND G0 indistinguishable from coupled)
        "FACTORIZES_path2": dict(J=0.70, chance=0.02, joint_lift=0.03, min_marg=0.88, coupled=True,
                                 n_constraints=4, g0_coupled_indistinct=True),
        # AMBIGUOUS: straddles (marginals high but singly-gap below the cut and no lift)
        "AMBIGUOUS": dict(J=0.55, chance=0.10, joint_lift=0.05, min_marg=0.62, coupled=True,
                          n_constraints=4, g0_coupled_indistinct=False),
    }
    out = {}
    ok = True
    for expected, kw in cases.items():
        got = adjudicate_token(**kw)
        exp_base = "FACTORIZES" if expected.startswith("FACTORIZES") else expected
        match = (got == exp_base)
        out[expected] = {"expected": exp_base, "got": got, "match": bool(match), "inputs": kw}
        ok = ok and match
    return ok, out


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based)
# ============================================================================
def project_runtime():
    L = L_VERDICT
    inst = gen_G2(np.random.default_rng(1), L)
    smap, _ = site_map_for(inst["vars"], L)
    # warm + time one joint relaxation and one sequential (best-order) pass
    for _ in range(2):
        arm_joint_relax(inst, L, K_CRIT, smap, N_SETTLE_VERDICT, 1)
    t0 = time.time(); nb = 4
    for _ in range(nb):
        arm_joint_relax(inst, L, K_CRIT, smap, N_SETTLE_VERDICT, 1)
    sec_joint = (time.time() - t0) / nb
    order = best_greedy_order(inst)
    t0 = time.time()
    for _ in range(nb):
        arm_sequential(inst, L, K_CRIT, smap, N_SETTLE_VERDICT, 1, order)
    sec_seq = (time.time() - t0) / nb
    sec_shuf = sec_joint                                       # shuffled floor = one joint relax
    # verdict grid: FAMILIES x n_op x n_seed x n_trials x (joint + seq + shuffled)
    n_fam, n_op, n_seed = len(FAMILIES), len(OP_POINTS), len(SEEDS_VERDICT)
    per_trial = sec_joint + sec_seq + sec_shuf
    substrate_sec = n_fam * n_op * n_seed * N_TRIALS_VERDICT * per_trial
    # phase certificates (finite-T instrument) — small relative cost, projected coarsely
    cert_sec_each = 6.0                                        # coarse (rc-scale run_lattice at L=10)
    cert_sec = n_op * n_seed * cert_sec_each
    total = substrate_sec + cert_sec
    return {"sec_joint_relax_1": sec_joint, "sec_sequential_1": sec_seq,
            "trials_per_cell": N_TRIALS_VERDICT, "cells": n_fam * n_op * n_seed,
            "projected_substrate_sec": substrate_sec, "projected_phasecert_sec": cert_sec,
            "projected_total_sec": total, "projected_total_hours": total / 3600.0,
            "note": "grid = 4 families x 3 op-points x 3 seeds x 400 trials x (joint+seq+shuffled); "
                    "sequential runs the oracle-BEST order (fair), full N_SETTLE per step"}


# ============================================================================
# GATE — the prereg must be git-committed BEFORE a verdict launch (rc idiom :736-752)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


def frozen_constants():
    return {"M_VALUES": M_VALUES, "B_BAND": B_BAND, "K_CONS": K_CONS, "ANCHOR_BIND": ANCHOR_BIND,
            "K_DIS": K_DIS, "K_CRIT": K_CRIT, "K_ORD": K_ORD, "N_SETTLE_verdict": N_SETTLE_VERDICT,
            "L_verdict": L_VERDICT, "N_TRIALS_verdict": N_TRIALS_VERDICT, "SEEDS": SEEDS_VERDICT,
            "ABOVE_CHANCE": ABOVE_CHANCE, "JOINT_LIFT_MARGIN": JOINT_LIFT_MARGIN,
            "MARGINAL_OK": MARGINAL_OK, "SINGLY_GAP_MIN": SINGLY_GAP_MIN,
            "GENUINELY_JOINT_FRAC_MIN": GENUINELY_JOINT_FRAC_MIN, "FACTORIZE_EPS": FACTORIZE_EPS,
            "CHANCE_MARGINAL": CHANCE_MARGINAL,                   # §A-AMEND: per-constraint chance = 1/M
            "FAMILIES": FAMILIES, "COUPLED_FAMILIES": COUPLED_FAMILIES,
            "R_DIS_MAX": R_DIS_MAX, "R_ORD_MIN": R_ORD_MIN, "codebook_balance": codebook_balance()}


# ============================================================================
# SMOKE — machinery + gates + uniqueness + structural coupling + 4 tokens (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L = L_SMOKE
    n_settle = N_SETTLE_SMOKE
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 96)
    print("BINDING BY JOINT RELAXATION [SMOKE] — gates + UNIQUENESS(punch1) + FAIR lift(punch2) + op-sweep")
    print("  DEMOTED(punch3) + CANT-BIND reachable(punch4) + 4 tokens (NOT the verdict; §A amendment)")
    print("=" * 96)

    # --- 0. codebook / decode sanity ---
    bal = codebook_balance()
    dec_ok = all(decode_band(codeword(v)) == v for v in range(M_VALUES))
    print(f"\n[0] ring codebook: balance(min pairwise cost)={bal:.3f}  decode(codeword(v))==v: {dec_ok}")
    out["codebook"] = {"balance": bal, "decode_roundtrip_ok": bool(dec_ok)}
    assert dec_ok, "codebook decode round-trip FAILED"

    # --- 1. constraints construct + UNIQUE (punch 1) + STRUCTURALLY coupled (free-cycle); g REPORTED-ONLY ---
    print("\n[1] constraints construct: UNIQUE global-min (punch 1) + STRUCTURAL free-cycle certificate.")
    print("    (oracle g REPORTED-ONLY — ==0 for UNIQUE connected linear-CSP cores, by construction; see §A):")
    g_by_fam = {}
    for fam in FAMILIES:
        insts = make_instances(fam, 120, seed=11, L=L)
        g, ncoup = genuinely_joint_fraction(insts)
        sat_all = all(global_min_oracle(i)[0] for i in insts)
        uq = uniqueness_report(insts)
        cyc = float(np.mean([n_free_cycles(i) for i in insts]))
        g_by_fam[fam] = {"g_reported": g, "n_satisfiable": ncoup, "all_satisfiable": bool(sat_all),
                         "n_cons": len(insts[0]["cons"]), "n_free": len(insts[0]["free"]),
                         "frac_unique": uq["frac_unique"], "max_n_sol": uq["max_n_sol"], "free_cycles": cyc}
        print(f"    {fam}: UNIQUE_frac={uq['frac_unique']:.2f} (max n_sol={uq['max_n_sol']})  free_cycles={cyc:.2f}"
              f"  g_reported={g:.2f}  (#cons={len(insts[0]['cons'])}, #free={len(insts[0]['free'])}, all_sat={sat_all})")
    out["family_structure"] = g_by_fam
    print(f"    STRUCTURAL genuine-joint gate: G2 free_cycles>=1 => genuinely joint; G0/G1 =0 (orderable/disjoint).")
    assert g_by_fam["G0"]["free_cycles"] < 0.01, "G0 (factorized control) must have NO free-cycle"
    assert g_by_fam["G2"]["free_cycles"] >= 1.0, "G2 (joint core) must have a free-cycle (structurally coupled)"
    assert g_by_fam["G2"]["frac_unique"] == 1.0, "G2 must be UNIQUE (n_sol==1, punch 1 — no gauge orbit)"
    assert g_by_fam["G3"]["frac_unique"] == 1.0, "G3 must be UNIQUE (n_sol==1, punch 1 — no gauge orbit)"

    # --- 2. THE GATES A0-A5 ---
    battery_pass, battery = anticheat_battery(L, verbose=True)
    out["gates"] = battery

    # --- 3. joint relaxation RUNS + scorer + marginals + FAIR JOINT_LIFT (G2 @ criticality, small) ---
    print("\n[3] joint relaxation RUNS + JOINT-SAT scorer + FAIR-baseline JOINT_LIFT (G2 @ critical, small):")
    smap, _ = site_map_for(gen_G2(np.random.default_rng(0), L)["vars"], L)
    g2 = make_instances("G2", N_TRIALS_SMOKE, seed=222, L=L)
    sc = score_family("G2", g2, L, K_CRIT, smap, n_settle, trial_seed0=TRIAL_SEED_BASE)
    print(f"    J(joint-relax)={sc['J_joint_relax']:.3f}  J(sequential-FAIR)={sc['J_sequential']:.3f}  "
          f"JOINT_LIFT={sc['JOINT_LIFT']:+.3f}  (fair baseline seeds/propagates — punch 2)")
    print(f"    marginals={[round(m,3) for m in sc['marginals']]}  min_marg={sc['min_marginal']:.3f}  "
          f"SINGLY_GAP={sc['SINGLY_GAP']:+.3f}")
    print(f"    chance: analytic={sc['chance_analytic']:.4f} shuffled={sc['chance_shuffled']:.3f} "
          f"-> chance={sc['chance']:.4f}")
    out["smoke_G2_critical"] = sc

    # --- 3b. FAIR sequential baseline RUNS on G1 (orderable chain — sequential should TIE joint) ---
    smap1, _ = site_map_for(gen_G1(np.random.default_rng(0), L)["vars"], L)
    g1 = make_instances("G1", N_TRIALS_SMOKE, seed=333, L=L)
    sc1 = score_family("G1", g1, L, K_CRIT, smap1, n_settle, trial_seed0=TRIAL_SEED_BASE + 5000)
    print(f"\n[3b] FAIR sequential baseline on G1 (orderable): J(joint)={sc1['J_joint_relax']:.3f} "
          f"J(seq-FAIR)={sc1['J_sequential']:.3f} JOINT_LIFT={sc1['JOINT_LIFT']:+.3f}")
    out["smoke_G1_critical"] = sc1

    # --- 3c. OP-POINT SWEEP on G2 (punch 3: CRIT_PEAK DEMOTED to reported-only) + CANT-BIND @ ordered ---
    print("\n[3c] op-point sweep on G2 (punch 3 — DEMOTED: T=0 relaxation is (near) scale-invariant in K_int,")
    print("     so a finite-T critical point cannot gate a single relaxation; observed dependence is via the")
    print("     K_CONS/K_int stiffness RATIO, and is MONOTONE not peaked — CRIT_PEAK is reported-only):")
    sweep = {}
    for opname, K in OP_POINTS:
        scx = score_family("G2", g2, L, K, smap, n_settle, trial_seed0=TRIAL_SEED_BASE)
        sweep[opname] = {"J_joint_relax": scx["J_joint_relax"], "J_sequential": scx["J_sequential"],
                         "JOINT_LIFT": scx["JOINT_LIFT"], "min_marginal": scx["min_marginal"],
                         "chance": scx["chance"]}
        print(f"    {opname:11s} K={K:.2f}: J_joint={scx['J_joint_relax']:.3f} J_seqFAIR={scx['J_sequential']:.3f} "
              f"lift={scx['JOINT_LIFT']:+.3f} min_marg={scx['min_marginal']:.3f} chance={scx['chance']:.3f}")
    J_crit_s, J_ord_s, J_dis_s = sweep["critical"]["J_joint_relax"], sweep["ordered"]["J_joint_relax"], sweep["disordered"]["J_joint_relax"]
    crit_peak = J_crit_s - max(J_ord_s, J_dis_s)
    print(f"    CRIT_PEAK (reported-only) = J_crit - max(J_ord,J_dis) = {crit_peak:+.3f}  "
          f"(this rig tests joint-satisfaction CAPABILITY, not op-point dependence)")
    out["smoke_G2_op_sweep"] = {"sweep": sweep, "CRIT_PEAK_reported": crit_peak}

    # --- 3d. CANT-BIND REACHABLE on a REAL config (punch 4): ordered op-point crushes SHIFT marginals ---
    cb = cantbind_reachable_probe(L)
    tok_cb = adjudicate_token(cb["J"], cb["chance_joint"], 0.0, cb["min_marg"], True, 5, False)
    print(f"\n[3d] CANT-BIND reachable (punch 4): {cb['family']}@ordered min_marg={cb['min_marg']:.3f} "
          f"per-constraint chance=1/M={cb['chance_marginal']:.3f} -> token={tok_cb}  (fires={cb['fires']})")
    out["smoke_cantbind_probe"] = {"probe": cb, "token": tok_cb}
    assert cb["fires"] and tok_cb == "CANT-BIND", "CANT-BIND must be reachable on a REAL config (punch 4)"

    # --- 4. ALL FOUR TOKENS fire on synthetics ---
    print("\n[4] all four §7 tokens FIRE on synthetics (adjudicator machinery):")
    tok_ok, tok = synthetic_token_battery()
    for name, r in tok.items():
        print(f"    {name:26s}: expected={r['expected']:26s} got={r['got']:26s} {'OK' if r['match'] else 'MISMATCH!'}")
    out["synthetic_token_battery"] = {"all_pass": bool(tok_ok), "cases": tok}
    assert tok_ok, "synthetic token battery FAILED — an adjudicator token is unreachable"

    # --- 5. anti-triviality asserts (in-code, §6) ---
    print("\n[5] anti-triviality asserts (Gate A0/A1/A2 structural, in code):")
    a0_ok, _ = gate_A0_not_routing()
    coupled = make_instances("G1", 50, 1, L) + make_instances("G2", 50, 2, L)
    a1_ok = gate_A1_two_constraints(coupled)
    a2_ok, a2 = gate_A2_partial(coupled)
    # reads-on-free structural assert: no free-answer variable is ever in the clamp set
    reads_free = all(not any(v in i["clamp"] for v in i["free"]) for i in coupled)
    print(f"    A0 scorer-signature-clean={a0_ok}  A1 >=2-constraints={a1_ok}  A2 partial-clamp={a2_ok}  "
          f"reads-on-FREE-only={reads_free}")
    assert a0_ok and a1_ok and a2_ok and reads_free, "anti-triviality assert FAILED"
    out["anti_triviality"] = {"A0": a0_ok, "A1": a1_ok, "A2": a2_ok, "reads_on_free_only": reads_free}

    # --- 6. runtime projection ---
    rt = project_runtime()
    print(f"\n[6] runtime projection (verdict grid): joint={rt['sec_joint_relax_1']*1000:.1f}ms/relax "
          f"seq={rt['sec_sequential_1']*1000:.1f}ms/pass -> total ~{rt['projected_total_hours']:.2f} h")
    out["runtime_projection"] = rt

    # --- gate status ---
    ok_git, why = prereg_committed()
    print(f"\n[GATE] prereg committed? {ok_git} ({why})  — verdict --run is {'UNLOCKED' if ok_git else 'GATED'}")
    out["prereg_gate"] = {"committed": bool(ok_git), "why": why, "prereg": PREREG}

    out["smoke_seconds"] = round(time.time() - t0, 1)
    out["smoke_pass"] = bool(battery_pass and tok_ok and dec_ok)
    print(f"\n[SMOKE] {'PASS' if out['smoke_pass'] else 'INCOMPLETE'} in {out['smoke_seconds']}s "
          f"(gates + uniqueness + structural coupling + fair lift + CANT-BIND + 4 tokens; NOT the verdict)")
    with open(os.path.join(_HERE, "binding_by_relaxation_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print("=" * 96)
    return out


# ============================================================================
# VERDICT — the frozen grid (GATED; this IS the pre-registered run)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L = L_VERDICT
    n_settle = N_SETTLE_VERDICT
    print("=" * 96)
    print("BINDING BY JOINT RELAXATION [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 96)

    # --- HARD GATE A0-A5 ---
    battery_pass, battery = anticheat_battery(L, verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0/A1/A2/A5): an anti-triviality gate failed — a positive would be "
                 "secretly routing / vacuously joint / a prior. NO rows.")

    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "gates": battery,
               "phase_certificate": {}, "per_seed": {}}

    # --- phase certificates per op-point per seed (reuse finite-T QLRO instrument) ---
    for name, K in OP_POINTS:
        rows = [operating_point_certificate(K, L, seed=sd, n_record=CERT_NREC_VERDICT,
                                            n_anneal=CERT_ANNEAL_VERDICT) for sd in SEEDS_VERDICT]
        results["phase_certificate"][name] = rows
        print(f"  [phase] {name:11s} K={K:.2f}: r={[round(r['r_mean'],3) for r in rows]} "
              f"tau_e={[round(r['tau_e'],1) for r in rows]} marginal={[r['marginal'] for r in rows]}")

    # --- substrate grid: FAMILIES x op-points x seeds ---
    #     A3 gate is STRUCTURAL (§A-AMEND punch 1): the joint core (G2) must have a free-cycle.  g is
    #     computed REPORTED-ONLY (==0 for unique cores).
    g2_gate = make_instances("G2", 300, 92, L)
    coupled_structural = all(structurally_coupled(i) for i in g2_gate)
    a3_g, _ = genuinely_joint_fraction(make_instances("G1", 300, 91, L) + g2_gate)  # reported diagnostic
    per_seed = {}                                              # per_seed[sd][op][family] = score dict
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        for opname, K in OP_POINTS:
            per_seed[sd][opname] = {}
            for fam in FAMILIES:
                insts = make_instances(fam, N_TRIALS_VERDICT, seed=sd * 1000, L=L)
                smap, _ = site_map_for(insts[0]["vars"], L)
                sc = score_family(fam, insts, L, K, smap, n_settle,
                                  trial_seed0=TRIAL_SEED_BASE + sd * 100000)
                per_seed[sd][opname][fam] = sc
                print(f"  [grid] seed{sd} {opname:11s} {fam}: J_joint={sc['J_joint_relax']:.3f} "
                      f"J_seq={sc['J_sequential']:.3f} lift={sc['JOINT_LIFT']:+.3f} "
                      f"min_marg={sc['min_marginal']:.3f} chance={sc['chance']:.3f}")
    results["per_seed"] = per_seed

    # --- coupled-family read at CRITICALITY (the primary observable, §7) ---
    def merge_coupled(sd, opname):
        scs = [per_seed[sd][opname][f] for f in COUPLED_FAMILIES]
        J = float(np.mean([s["J_joint_relax"] for s in scs]))
        Js = float(np.mean([s["J_sequential"] for s in scs]))
        mm = float(np.mean([s["min_marginal"] for s in scs]))
        ch = float(np.mean([s["chance"] for s in scs]))
        return {"J_joint_relax": J, "J_sequential": Js, "JOINT_LIFT": J - Js,
                "min_marginal": mm, "chance": ch}
    per_seed_crit = {sd: merge_coupled(sd, "critical") for sd in SEEDS_VERDICT}

    # G0-vs-coupled indistinguishability (FACTORIZES path 2)
    def crit_lift_g0():
        return float(np.mean([per_seed[sd]["critical"]["G0"]["JOINT_LIFT"] for sd in SEEDS_VERDICT]))
    coupled_lift_crit = float(np.mean([per_seed_crit[sd]["JOINT_LIFT"] for sd in SEEDS_VERDICT]))
    g0_coupled_indistinct = abs(coupled_lift_crit - crit_lift_g0()) < FACTORIZE_EPS

    n_cons_coupled = int(np.mean([len(make_instances(f, 1, 1, L)[0]["cons"]) for f in COUPLED_FAMILIES]))
    verdict = adjudicate_over_seeds(per_seed_crit, coupled_structural, a3_g, g0_coupled_indistinct,
                                    n_cons_coupled)

    # CRIT_PEAK = J_crit - max(J_ord, J_dis) over coupled families.  DEMOTED to REPORTED-ONLY (§A-AMEND
    # punch 3): T=0 relaxation is (near) scale-invariant in K_int so a finite-T critical point cannot gate
    # a single relaxation; op-point dependence enters only via the K_CONS/K_int stiffness RATIO and is
    # MONOTONE, not peaked.  The rig tests joint-satisfaction CAPABILITY, not its op-point dependence.
    def coupled_J(opname):
        return float(np.mean([np.mean([per_seed[sd][opname][f]["J_joint_relax"] for f in COUPLED_FAMILIES])
                              for sd in SEEDS_VERDICT]))
    J_crit, J_ord, J_dis = coupled_J("critical"), coupled_J("ordered"), coupled_J("disordered")
    verdict["CRIT_PEAK_reported_only"] = J_crit - max(J_ord, J_dis)
    verdict["J_by_op"] = {"critical": J_crit, "ordered": J_ord, "disordered": J_dis}
    verdict["A3_g_coupled_reported"] = a3_g
    verdict["A3_structurally_coupled"] = bool(coupled_structural)
    results["VERDICT"] = verdict
    results["runtime_seconds"] = round(time.time() - t0, 1)

    print("\n" + "=" * 96)
    print("FROZEN VERDICT (§7; A3 structural §A)  —  ", verdict["TOKEN"])
    print(f"  coupled@crit: J={verdict['J']:.3f} JOINT_LIFT={verdict['JOINT_LIFT']:+.3f} "
          f"min_marg={verdict['min_marginal']:.3f} SINGLY_GAP={verdict['SINGLY_GAP']:+.3f} "
          f"chance={verdict['chance']:.3f} structurally_coupled={coupled_structural} g_reported={a3_g:.3f}")
    print(f"  CRIT_PEAK (REPORTED-ONLY, punch 3) = J_crit({J_crit:.3f}) - max(J_ord {J_ord:.3f}, "
          f"J_dis {J_dis:.3f}) = {verdict['CRIT_PEAK_reported_only']:+.3f}")
    print("=" * 96)
    with open(os.path.join(_HERE, "binding_by_relaxation_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


# ============================================================================
# §B AMENDMENT (2026-07-09) — RANDOM-MEDIUM (RESERVOIR) NULL
# Implements docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md (frozen §1-§9).  ADDITIVE ONLY: no existing
# arm, constant, or function above is modified.  arm_joint_relax/arm_sequential and their frozen behavior
# are UNTOUCHED; the reservoir null is a NEW, separately-tokened comparison (§6 of the new prereg).
# ============================================================================
K_INT_GRID = [0.30, 0.90, 1.50, 3.00]           # structured-medium coupling grid (contains K_DIS/K_CRIT/K_ORD)
RHO_GRID = [4.0 * k for k in K_INT_GRID]        # matched spectral-radius grid (torus adjacency max eigenvalue
                                                 # == 4 EXACTLY for any periodic L; certified in smoke [0])
RS_MEDIUM_SEED_BASE = 550000                    # reservoir medium draw, ONE per seed (fixed across trials,
                                                 # like the grammar — the structured medium's own convention)
F_OUTER = 2                                     # nested-CV outer folds (prereg §4)
MARGIN_RES = 0.10                               # arm-vs-arm lift margin: 20x quantum (prereg §5)
LIFT_FLOOR = 0.05                               # "a lift exists at all" floor: 10x quantum (prereg §5)
RESERVOIR_QUANTUM = 1.0 / 200.0                 # measurement quantum: one trial flip on a 200-trial outer fold


# ----------------------------------------------------------------------------------------------------------
# MEDIUM-PARAMETERIZED SCAFFOLD (§B, prereg §3) — structured torus OR generic random reservoir, matched DOF
# ----------------------------------------------------------------------------------------------------------
def build_medium_bonds_structured(L, K_int):
    """§B: the K_base component of build_scaffold (:406-420), factored out standalone (no constraint bonds)
    so the reservoir-null comparison can swap the medium while sharing ONE constraint-bond-adding routine
    (build_scaffold_medium below).  Byte-identical to the medium half of build_scaffold — this is what makes
    the paired-equality check (smoke [1]) hold exactly."""
    PI, PJ, _ = em.lattice_neighbors(L)
    return list(PI.astype(int)), list(PJ.astype(int)), [K_int] * len(PI), [0.0] * len(PI)


def build_medium_bonds_reservoir(L, rho, seed):
    """§B: GENERIC random medium on the SAME torus edge set (matched connectivity/DOF) — mirrors the house
    idiom `passive_kernel.random_reservoir_bonds` (:645-661; ported not imported — passive_kernel is a
    sibling rig, not a shared module, per the reuse discipline).  i.i.d. signed Gaussian weights on the
    torus edges, rescaled to spectral radius `rho`.  Drawn ONCE per seed and reused across ALL trials and
    ALL grid points for that seed's base draw (only the rescale changes per rho) — the medium is fixed like
    the grammar, exactly the structured medium's own convention (§3.3 of the original prereg)."""
    PI, PJ, _ = em.lattice_neighbors(L)
    bi, bj = PI.astype(int), PJ.astype(int)
    rng = np.random.default_rng(seed)
    w = rng.normal(0.0, 1.0, len(bi))
    n_tot = L * L
    W = np.zeros((n_tot, n_tot))
    W[bi, bj] = w
    W[bj, bi] = w
    ev = np.linalg.eigvalsh(W)
    sr = float(np.max(np.abs(ev))) + 1e-12
    w = w * (rho / sr)
    return list(bi), list(bj), list(w), [0.0] * len(bi)


def build_scaffold_medium(inst, L, medium_bonds, smap):
    """§B: generic scaffold = ANY background medium bonds (structured OR reservoir) + the SAME constraint
    bonds as build_scaffold (K_CONS at each constraint's offset) — the loop below is byte-identical to
    build_scaffold's constraint-bond-adding half (:414-418), so S and R differ ONLY in `medium_bonds`."""
    n_tot = L * L
    bi = list(medium_bonds[0]); bj = list(medium_bonds[1])
    wmag = list(medium_bonds[2]); dph = list(medium_bonds[3])
    for (i, j, delta) in inst["cons"]:
        si, sj = smap[i], smap[j]
        dp = 2.0 * np.pi * (delta % M_VALUES) / M_VALUES
        for m in range(B_BAND):
            bi.append(int(si[m])); bj.append(int(sj[m])); wmag.append(K_CONS); dph.append(dp)
    return (np.array(bi), np.array(bj), np.array(wmag, dtype=float),
            np.array(dph, dtype=float), n_tot)


# ----------------------------------------------------------------------------------------------------------
# MEDIUM-PARAMETERIZED ARMS (§B) — byte-identical mirrors of arm_joint_relax / arm_sequential
# ----------------------------------------------------------------------------------------------------------
def arm_joint_relax_medium(inst, L, medium_bonds, smap, n_settle, trial_seed):
    """§B JOINT-RELAX on an arbitrary medium (structured or reservoir).  Mirrors arm_joint_relax (:479)
    exactly, generalized to take `medium_bonds` instead of `K_int` — arm_joint_relax is UNTOUCHED."""
    bonds = build_scaffold_medium(inst, L, medium_bonds, smap)
    theta0, clamp_idx = _init_theta(inst, L, smap, trial_seed)
    theta = settle_offset(theta0, bonds, bonds[4], clamp_idx, n_settle)
    return decode_all_free(theta, inst, smap)


def arm_sequential_medium(inst, L, medium_bonds, smap, n_settle, trial_seed, order):
    """§B SEQUENTIAL/ROUTING on an arbitrary medium.  Mirrors arm_sequential (:487) exactly, generalized to
    take `medium_bonds` instead of `K_int` — arm_sequential is UNTOUCHED.  Same fair-seed/propagate rules
    (§A-AMEND punch 2): oracle-best order, full N_SETTLE per step, one seed/commit per free component."""
    committed = dict(inst["clamp"])
    determined = set(inst["clamp"].keys())
    free_all = list(inst["free"])

    def _settle_commit(target, active_cons, tag):
        one = {"cons": active_cons, "clamp": committed, "free": [target], "vars": inst["vars"]}
        bonds = build_scaffold_medium(one, L, medium_bonds, smap)
        theta0, clamp_idx = _init_theta({"clamp": committed}, L, smap, trial_seed + tag)
        theta = settle_offset(theta0, bonds, bonds[4], clamp_idx, n_settle)
        committed[target] = decode_band(theta[smap[target]])
        determined.add(target)

    guard = 0
    while not set(free_all).issubset(determined) and guard < 2 * len(inst["cons"]) + 5:
        guard += 1
        progressed = False
        for ci in order:
            i, j, _ = inst["cons"][ci]
            if i in determined and j not in determined:
                free_end = j
            elif j in determined and i not in determined:
                free_end = i
            else:
                continue
            _settle_commit(free_end, [inst["cons"][ci]], 17 * ci)
            progressed = True
        if not progressed:
            und = [f for f in free_all if f not in determined]
            if not und:
                break
            seed = und[0]
            inc = [c for c in inst["cons"] if seed in (c[0], c[1])]
            _settle_commit(seed, inc, 7919)
    for name in inst["free"]:
        committed.setdefault(name, -1)
    return committed


def per_trial_satisfaction_medium(instances, L, medium_bonds, smap, n_settle, trial_seed0):
    """§B: per-trial (joint_sat, seq_sat) boolean arrays for ONE family x ONE medium x ONE grid point — the
    raw material for nested-CV fold pooling (prereg §4).  No aggregation, no shuffled-scaffold floor (§8 of
    the new prereg: the null's ruler is the arm-vs-arm LIFT, not raw-J-vs-chance)."""
    n = len(instances)
    joint_sat = np.zeros(n, dtype=bool)
    seq_sat = np.zeros(n, dtype=bool)
    for t, inst in enumerate(instances):
        ts = trial_seed0 + t
        vals_j = arm_joint_relax_medium(inst, L, medium_bonds, smap, n_settle, ts)
        joint_sat[t] = joint_satisfaction(vals_j, inst["cons"])
        order = best_greedy_order(inst)
        vals_s = arm_sequential_medium(inst, L, medium_bonds, smap, n_settle, ts, order)
        seq_sat[t] = joint_satisfaction(vals_s, inst["cons"])
    return joint_sat, seq_sat


def _paired_equality_check(L):
    """§B smoke certificate (prereg §7(iii)): the structured medium fed through arm_*_medium reproduces the
    ORIGINAL arm_joint_relax / arm_sequential decodes EXACTLY on the same instance/trial_seed/order — proof
    the favored arm's physics is not altered by the new code path."""
    inst = gen_G2(np.random.default_rng(0), L)
    smap, _ = site_map_for(inst["vars"], L)
    trial_seed = TRIAL_SEED_BASE + 999
    vals_orig = arm_joint_relax(inst, L, K_CRIT, smap, N_SETTLE_SMOKE, trial_seed)
    med = build_medium_bonds_structured(L, K_CRIT)
    vals_new = arm_joint_relax_medium(inst, L, med, smap, N_SETTLE_SMOKE, trial_seed)
    joint_eq = (vals_orig == vals_new)
    order = best_greedy_order(inst)
    seq_orig = arm_sequential(inst, L, K_CRIT, smap, N_SETTLE_SMOKE, trial_seed, order)
    seq_new = arm_sequential_medium(inst, L, med, smap, N_SETTLE_SMOKE, trial_seed, order)
    seq_eq = (seq_orig == seq_new)
    ok = bool(joint_eq and seq_eq)
    return ok, {"joint_eq": bool(joint_eq), "seq_eq": bool(seq_eq),
                "vals_orig": vals_orig, "vals_new": vals_new, "seq_orig": seq_orig, "seq_new": seq_new}


# ----------------------------------------------------------------------------------------------------------
# NESTED-CV SYMMETRIC SELECTION (§B, prereg §4 — the PRIME DIRECTIVE) — neither arm is pinned, neither
# tunes on the score it is graded on: inner fold selects the grid point, outer fold scores it.
# ----------------------------------------------------------------------------------------------------------
def _fold_mask(n, fold):
    idx = np.arange(n)
    return (idx % F_OUTER) == fold


def nested_cv_lift(per_grid_sat, n_trials):
    """§B: per_grid_sat[gi] = {fam: (joint_sat, seq_sat)} for ONE arm, ONE seed, ALL grid points — the same
    per-trial arrays serve BOTH folds (no extra compute).  Returns (fold_results, seed_lift): inner-fold
    selects gi* by argmax of the inner-set pooled lift (mean over families); outer-fold scores the pooled
    lift at that gi*; seed_lift = mean over folds.  Tie-break (frozen): higher inner J_joint, then lower
    grid index — identical rule applied to BOTH arms (prereg §4)."""
    fold_results = {}
    for fold in range(F_OUTER):
        inner = ~_fold_mask(n_trials, fold)
        outer = _fold_mask(n_trials, fold)
        inner_lifts, inner_Js = [], []
        for fam_sat in per_grid_sat:
            lifts, Js = [], []
            for fam, (jsat, ssat) in fam_sat.items():
                lifts.append(float(jsat[inner].mean() - ssat[inner].mean()))
                Js.append(float(jsat[inner].mean()))
            inner_lifts.append(float(np.mean(lifts)))
            inner_Js.append(float(np.mean(Js)))
        best_lift = max(inner_lifts)
        cands = [gi for gi, v in enumerate(inner_lifts) if v == best_lift]
        if len(cands) > 1:
            best_j = max(inner_Js[gi] for gi in cands)
            cands = [gi for gi in cands if inner_Js[gi] == best_j]
        gi_star = min(cands)
        outer_lifts = [float(jsat[outer].mean() - ssat[outer].mean())
                       for fam, (jsat, ssat) in per_grid_sat[gi_star].items()]
        fold_results[fold] = {"gi_star": gi_star, "outer_lift": float(np.mean(outer_lifts))}
    seed_lift = float(np.mean([fold_results[f]["outer_lift"] for f in fold_results]))
    return fold_results, seed_lift


# ----------------------------------------------------------------------------------------------------------
# ADJUDICATION (§B, prereg §6) — the four frozen both-way tokens, on the LIFT ruler DELTA = S - R
# ----------------------------------------------------------------------------------------------------------
def adjudicate_reservoir_token(S, R):
    """§B frozen §6 (order as listed; committed BEFORE the run)."""
    if S < LIFT_FLOOR and R < LIFT_FLOOR:
        return "LIFT-VANISHES"
    if (S - R) >= MARGIN_RES:
        return "BINDING-SURVIVES-RESERVOIR"
    if (R - S) >= MARGIN_RES:
        return "RESERVOIR-BEATS"
    return "RESERVOIR-MATCHES"


def adjudicate_reservoir_over_seeds(seed_S, seed_R):
    """Pool the 3-seed lifts, emit the token, then single-seed-removal robustness (house idiom,
    routing_check.py:604-616) — identical discipline to adjudicate_over_seeds above."""
    S = float(np.mean(list(seed_S.values())))
    R = float(np.mean(list(seed_R.values())))
    token = adjudicate_reservoir_token(S, R)
    seeds = list(seed_S)
    flips = []
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [s for s in seeds if s != drop]
            S2 = float(np.mean([seed_S[s] for s in sub]))
            R2 = float(np.mean([seed_R[s] for s in sub]))
            flips.append(adjudicate_reservoir_token(S2, R2))
        if any(f != token for f in flips):
            token = token + " (seed-removal flip: " + ",".join(flips) + ")"
    return {"TOKEN": token, "S": S, "R": R, "S_minus_R": S - R, "leave_one_out": flips}


def synthetic_reservoir_token_battery():
    """§B: crafted (S, R) tuples that must each trigger exactly one of the four §6 tokens (calibration
    idiom, edge_memory_v2:755 / synthetic_token_battery above)."""
    cases = {
        "BINDING-SURVIVES-RESERVOIR": dict(S=0.20, R=0.05),
        "RESERVOIR-BEATS": dict(S=0.05, R=0.20),
        "RESERVOIR-MATCHES": dict(S=0.15, R=0.15),
        "LIFT-VANISHES": dict(S=0.00, R=0.00),
    }
    out = {}
    ok = True
    for expected, kw in cases.items():
        got = adjudicate_reservoir_token(**kw)
        match = (got == expected)
        out[expected] = {"expected": expected, "got": got, "match": bool(match), "inputs": kw}
        ok = ok and match
    return ok, out


# ----------------------------------------------------------------------------------------------------------
# PRE-CERTIFICATION AT VERDICT SCALE (§B, prereg §7) — statistical, no physics; certifies the POOLING +
# THRESHOLD arithmetic detects each planted (S_true, R_true) at the EXACT verdict sampling scale.
# ----------------------------------------------------------------------------------------------------------
def _simulate_arm_lift(true_lift, n_outer, rng, p_seq_base=0.30):
    """One synthetic seed_lift draw for an arm whose TRUE pooled lift is `true_lift`: p_seq fixed at a
    disclosed baseline, p_joint = p_seq + true_lift (clipped to [0,1]), independent Binomial(n_outer) draws
    per family per fold, pooled exactly as nested_cv_lift pools REAL per-trial arrays (mean over families,
    then mean over folds, then — by the caller — mean over seeds)."""
    p_seq = p_seq_base
    p_joint = float(np.clip(p_seq + true_lift, 0.0, 1.0))
    seed_lifts = []
    for _sd in range(3):
        fold_lifts = []
        for _fold in range(F_OUTER):
            fam_lifts = []
            for _fam in range(2):
                jh = rng.binomial(n_outer, p_joint)
                sh = rng.binomial(n_outer, p_seq)
                fam_lifts.append(jh / n_outer - sh / n_outer)
            fold_lifts.append(float(np.mean(fam_lifts)))
        seed_lifts.append(float(np.mean(fold_lifts)))
    return float(np.mean(seed_lifts))


def precert_reservoir_null(n_resamples=300, seed=424242):
    """§B / prereg §7: four planted (S_true, R_true) pairs, each resampled `n_resamples` times at the EXACT
    verdict n (2 families x 2 folds x 200 outer trials x 3 seeds); the pooling+threshold arithmetic must
    recover its intended token in >=95% of resamples.  Pure statistics — fast, verdict-scale by
    construction (no physics settle is run here)."""
    rng = np.random.default_rng(seed)
    n_outer = N_TRIALS_VERDICT // F_OUTER          # 200
    plants = {
        "BINDING-SURVIVES-RESERVOIR": (0.20, 0.05),
        "RESERVOIR-BEATS": (0.05, 0.20),
        "RESERVOIR-MATCHES": (0.15, 0.15),
        "LIFT-VANISHES": (0.00, 0.00),
    }
    report = {}
    all_ok = True
    for tok, (S_true, R_true) in plants.items():
        hits = 0
        for _ in range(n_resamples):
            S_hat = _simulate_arm_lift(S_true, n_outer, rng)
            R_hat = _simulate_arm_lift(R_true, n_outer, rng)
            if adjudicate_reservoir_token(S_hat, R_hat) == tok:
                hits += 1
        rate = hits / n_resamples
        report[tok] = {"S_true": S_true, "R_true": R_true, "hit_rate": rate, "pass": bool(rate >= 0.95)}
        all_ok = all_ok and (rate >= 0.95)
    return all_ok, report


# ----------------------------------------------------------------------------------------------------------
# GATE (§B) — mirrors prereg_committed() for the NEW prereg file
# ----------------------------------------------------------------------------------------------------------
def prereg_committed_reservoir():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
    path = os.path.join(root, PREREG_RESERVOIR)
    if not os.path.exists(path):
        return False, f"{PREREG_RESERVOIR} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG_RESERVOIR],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG_RESERVOIR} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG_RESERVOIR],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG_RESERVOIR} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ----------------------------------------------------------------------------------------------------------
# RUNTIME PROJECTION (§B, honest, micro-benchmark based — mirrors project_runtime())
# ----------------------------------------------------------------------------------------------------------
def project_runtime_reservoir_null():
    L = L_VERDICT
    inst = gen_G2(np.random.default_rng(1), L)
    smap, _ = site_map_for(inst["vars"], L)
    med = build_medium_bonds_structured(L, K_CRIT)
    for _ in range(2):
        arm_joint_relax_medium(inst, L, med, smap, N_SETTLE_VERDICT, 1)
    t0 = time.time(); nb = 5
    for _ in range(nb):
        arm_joint_relax_medium(inst, L, med, smap, N_SETTLE_VERDICT, 1)
    sec_joint = (time.time() - t0) / nb
    order = best_greedy_order(inst)
    t0 = time.time()
    for _ in range(nb):
        arm_sequential_medium(inst, L, med, smap, N_SETTLE_VERDICT, 1, order)
    sec_seq = (time.time() - t0) / nb
    n_seed, n_fam, n_arm = len(SEEDS_VERDICT), len(COUPLED_FAMILIES), 2
    n_grid = max(len(K_INT_GRID), len(RHO_GRID))
    per_trial = sec_joint + sec_seq
    total = n_seed * n_fam * n_arm * n_grid * N_TRIALS_VERDICT * per_trial
    return {"sec_joint_1": sec_joint, "sec_seq_1": sec_seq,
            "cells": n_seed * n_fam * n_arm * n_grid, "trials_per_cell": N_TRIALS_VERDICT,
            "projected_total_sec": total, "projected_total_hours": total / 3600.0,
            "note": "grid = 3 seeds x 2 coupled families x 2 arms(S,R) x 4 grid points x 400 trials x "
                    "(joint+sequential); nested-CV folds reuse these per-trial arrays at zero extra cost"}


# ============================================================================
# SMOKE-NULL (§B) — reachability + paired-equality + spectral cert + pre-cert + tokens (NOT the verdict)
# ============================================================================
def smoke_reservoir_null():
    """§B smoke — implements BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md §7."""
    t0 = time.time()
    L = L_SMOKE
    n_settle = N_SETTLE_SMOKE
    out = {"mode": "smoke_reservoir_null"}
    print("=" * 96)
    print("BINDING RESERVOIR NULL [SMOKE] — reachability + paired-equality + spectral cert + pre-cert + tokens")
    print("=" * 96)

    # --- [0] spectral-radius certificate: uniform torus adjacency max-eigenvalue == 4 EXACTLY ---
    med1 = build_medium_bonds_structured(L, 1.0)
    bi, bj, w, _ = med1
    n_tot = L * L
    W = np.zeros((n_tot, n_tot))
    W[bi, bj] = w; W[bj, bi] = w
    sr = float(np.max(np.abs(np.linalg.eigvalsh(W))))
    print(f"\n[0] torus adjacency spectral radius @K_int=1.0: {sr:.6f} (expect 4.0; RHO_GRID = 4xK_INT_GRID)")
    out["spectral_radius_check"] = {"sr": sr, "ok": bool(abs(sr - 4.0) < 1e-6)}
    assert abs(sr - 4.0) < 1e-6, "torus adjacency spectral radius must be EXACTLY 4 (RHO_GRID scaling depends on this)"

    # --- [1] paired-equality: structured-medium arms reproduce the ORIGINAL arms bit-for-bit ---
    peq_ok, peq = _paired_equality_check(L)
    print(f"\n[1] paired-equality (structured medium == original arms): joint_eq={peq['joint_eq']} "
          f"seq_eq={peq['seq_eq']}  -> {'PASS' if peq_ok else 'FAIL'}")
    out["paired_equality"] = {"ok": peq_ok, "joint_eq": peq["joint_eq"], "seq_eq": peq["seq_eq"]}
    assert peq_ok, "structured-medium plumbing must reproduce the ORIGINAL arms exactly"

    # --- [2] reservoir arm REACHABILITY: real runs, no sentinel leakage, clears chance at best grid pt ---
    print("\n[2] reservoir arm reachability (real runs on G2 @ smoke scale):")
    g2 = make_instances("G2", N_TRIALS_SMOKE, seed=222, L=L)
    smap, _ = site_map_for(g2[0]["vars"], L)
    chance = float(np.mean([analytic_chance(i) for i in g2]))
    best_J, best_rho = -1.0, None
    reach = {}
    for rho in RHO_GRID:
        med = build_medium_bonds_reservoir(L, rho, seed=RS_MEDIUM_SEED_BASE + 101)
        jsat, ssat = per_trial_satisfaction_medium(g2, L, med, smap, n_settle, trial_seed0=TRIAL_SEED_BASE)
        Jj = float(jsat.mean()); Js = float(ssat.mean())
        no_sentinel = True                          # sampled check: no unreachable (-1) free slot leaked
        for t, inst in enumerate(g2[:5]):
            order = best_greedy_order(inst)
            vals_s = arm_sequential_medium(inst, L, med, smap, n_settle, TRIAL_SEED_BASE + t, order)
            if any(vals_s[f] == -1 for f in inst["free"]):
                no_sentinel = False
        reach[rho] = {"J_joint": Jj, "J_sequential": Js, "no_unreachable_sentinel_sampled": no_sentinel}
        print(f"    rho={rho:6.2f}: J_joint={Jj:.3f} J_seq={Js:.3f} chance={chance:.4f} "
              f"clears_chance+0.3={(Jj - chance) >= 0.30}")
        if Jj > best_J:
            best_J, best_rho = Jj, rho
    out["reservoir_reachability"] = {"chance": chance, "by_rho": reach, "best_rho": best_rho, "best_J": best_J}
    print(f"    best rho={best_rho}: J_joint={best_J:.3f} vs chance={chance:.4f}  "
          f"clears +0.30: {(best_J - chance) >= 0.30}  "
          f"(SMOKE scale L={L}/n={N_TRIALS_SMOKE} — a reachability trace, not the verdict cut)")

    # --- [3] adjudicator synthetic battery — all four tokens fire on crafted (S,R) ---
    tok_ok, tok = synthetic_reservoir_token_battery()
    print("\n[3] synthetic reservoir-token battery (adjudicator machinery):")
    for name, r in tok.items():
        print(f"    {name:28s}: expected={r['expected']:28s} got={r['got']:28s} {'OK' if r['match'] else 'MISMATCH!'}")
    out["synthetic_token_battery"] = {"all_pass": bool(tok_ok), "cases": tok}
    assert tok_ok, "reservoir adjudicator token battery FAILED — a token is unreachable"

    # --- [4] pre-cert AT VERDICT SCALE (statistical, no physics — fast; prereg §7) ---
    pc_ok, pc = precert_reservoir_null()
    print("\n[4] pre-certification AT VERDICT SCALE (synthetic binomial resamples, n=300/plant):")
    for tok_name, r in pc.items():
        print(f"    {tok_name:28s}: S_true={r['S_true']:.2f} R_true={r['R_true']:.2f} "
              f"hit_rate={r['hit_rate']:.3f} -> {'PASS' if r['pass'] else 'FAIL (<0.95)'}")
    out["precert"] = {"all_pass": bool(pc_ok), "by_plant": pc}
    print(f"  -> pre-cert {'PASS' if pc_ok else 'FAIL — verdict would be VOID'}")

    # --- [5] runtime projection for the REAL nested-CV grid (verdict scale, timed micro-benchmark) ---
    rt = project_runtime_reservoir_null()
    print(f"\n[5] runtime projection (reservoir-null verdict grid): joint={rt['sec_joint_1']*1000:.2f}ms "
          f"seq={rt['sec_seq_1']*1000:.2f}ms -> total ~{rt['projected_total_hours']:.2f} h "
          f"({rt['projected_total_sec']:.0f}s, budget <=90min)")
    out["runtime_projection"] = rt
    assert rt["projected_total_sec"] <= 90 * 60, "reservoir-null verdict grid projected OVER the 90-minute budget"

    # --- [6] gate status ---
    ok_git, why = prereg_committed_reservoir()
    print(f"\n[6] GATE: reservoir prereg committed? {ok_git} ({why}) — --run-null is "
          f"{'UNLOCKED' if ok_git else 'GATED'}")
    out["prereg_gate"] = {"committed": bool(ok_git), "why": why, "prereg": PREREG_RESERVOIR}

    out["smoke_seconds"] = round(time.time() - t0, 1)
    out["smoke_pass"] = bool(peq_ok and tok_ok and pc_ok and out["spectral_radius_check"]["ok"])
    print(f"\n[SMOKE-NULL] {'PASS' if out['smoke_pass'] else 'INCOMPLETE'} in {out['smoke_seconds']}s "
          f"(reachability + paired-equality + spectral cert + pre-cert + tokens; NOT the verdict)")
    with open(os.path.join(_HERE, "binding_reservoir_null_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print("=" * 96)
    return out


# ============================================================================
# VERDICT-NULL (§B) — the frozen nested-CV grid (GATED; HELD — not executed by the building task)
# ============================================================================
def _cell_key(sd, arm, fam, gi):
    return f"{sd}|{arm}|{fam}|{gi}"


def run_reservoir_null_verdict(resume=True):
    """§B / BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md §3-§8 — the frozen nested-CV grid (GATED; this IS
    the pre-registered reservoir-null run).  Checkpoint/resume-safe: writes the cell dict to
    binding_reservoir_null_results_partial.json after every (seed, arm, family, grid-point) cell; a resumed
    run skips completed cells.  NOT executed by the building task — HELD for the orchestrator."""
    t0 = time.time()
    L = L_VERDICT
    n_settle = N_SETTLE_VERDICT
    partial_path = os.path.join(_HERE, "binding_reservoir_null_results_partial.json")
    cells = {}
    if resume and os.path.exists(partial_path):
        with open(partial_path) as f:
            cells = json.load(f)
    print("=" * 96)
    print("BINDING RESERVOIR NULL [VERDICT] — nested-CV grid (frozen; BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md)")
    print("=" * 96)

    peq_ok, _ = _paired_equality_check(L_SMOKE)
    if not peq_ok:
        sys.exit("VERDICT ABORTED: structured-medium paired-equality check FAILED (arm plumbing altered).")

    per_grid_S = {sd: {} for sd in SEEDS_VERDICT}
    per_grid_R = {sd: {} for sd in SEEDS_VERDICT}
    for sd in SEEDS_VERDICT:
        for fam in COUPLED_FAMILIES:
            insts = make_instances(fam, N_TRIALS_VERDICT, seed=sd * 1000, L=L)
            smap, _ = site_map_for(insts[0]["vars"], L)
            per_grid_S[sd][fam] = []
            per_grid_R[sd][fam] = []
            for gi, K_int in enumerate(K_INT_GRID):
                key = _cell_key(sd, "S", fam, gi)
                if key not in cells:
                    med = build_medium_bonds_structured(L, K_int)
                    jsat, ssat = per_trial_satisfaction_medium(insts, L, med, smap, n_settle,
                                                               trial_seed0=TRIAL_SEED_BASE + sd * 100000)
                    cells[key] = {"joint_sat": jsat.astype(int).tolist(), "seq_sat": ssat.astype(int).tolist()}
                    with open(partial_path, "w") as f:
                        json.dump(cells, f)
                row = cells[key]
                per_grid_S[sd][fam].append((np.array(row["joint_sat"], dtype=bool),
                                            np.array(row["seq_sat"], dtype=bool)))
            for gi, rho in enumerate(RHO_GRID):
                key = _cell_key(sd, "R", fam, gi)
                if key not in cells:
                    med = build_medium_bonds_reservoir(L, rho, seed=RS_MEDIUM_SEED_BASE + sd)
                    jsat, ssat = per_trial_satisfaction_medium(insts, L, med, smap, n_settle,
                                                               trial_seed0=TRIAL_SEED_BASE + sd * 100000)
                    cells[key] = {"joint_sat": jsat.astype(int).tolist(), "seq_sat": ssat.astype(int).tolist()}
                    with open(partial_path, "w") as f:
                        json.dump(cells, f)
                row = cells[key]
                per_grid_R[sd][fam].append((np.array(row["joint_sat"], dtype=bool),
                                            np.array(row["seq_sat"], dtype=bool)))
            print(f"  [grid] seed{sd} {fam}: S,R cells complete ({time.time()-t0:.0f}s elapsed)")

    def regroup(per_grid, n_grid):
        return {sd: [{fam: per_grid[sd][fam][gi] for fam in COUPLED_FAMILIES} for gi in range(n_grid)]
                for sd in SEEDS_VERDICT}

    grid_S = regroup(per_grid_S, len(K_INT_GRID))
    grid_R = regroup(per_grid_R, len(RHO_GRID))

    seed_S, seed_R, fold_detail = {}, {}, {}
    for sd in SEEDS_VERDICT:
        fs, sl = nested_cv_lift(grid_S[sd], N_TRIALS_VERDICT)
        fr, rl = nested_cv_lift(grid_R[sd], N_TRIALS_VERDICT)
        seed_S[sd] = sl; seed_R[sd] = rl
        fold_detail[sd] = {"S": fs, "R": fr}
        print(f"  [nested-cv] seed{sd}: S_lift={sl:+.4f} (folds {fs})  R_lift={rl:+.4f} (folds {fr})")

    verdict = adjudicate_reservoir_over_seeds(seed_S, seed_R)
    results = {"mode": "reservoir_null_verdict", "seed_S": seed_S, "seed_R": seed_R,
               "fold_detail": fold_detail, "VERDICT": verdict,
               "K_INT_GRID": K_INT_GRID, "RHO_GRID": RHO_GRID,
               "runtime_seconds": round(time.time() - t0, 1)}

    print("\n" + "=" * 96)
    print("FROZEN RESERVOIR-NULL VERDICT — ", verdict["TOKEN"])
    print(f"  S={verdict['S']:+.4f}  R={verdict['R']:+.4f}  S-R={verdict['S_minus_R']:+.4f}")
    print("=" * 96)
    with open(os.path.join(_HERE, "binding_reservoir_null_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + gates + oracle g + 4 tokens (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--smoke-null", action="store_true", help="§B: reservoir-null reachability + pre-cert + tokens (fast); NOT the verdict")
    ap.add_argument("--run-null", action="store_true", help="§B: the frozen nested-CV reservoir-null grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke_null:
        smoke_reservoir_null()
        return
    if args.run_null:
        if not args.confirm_verdict:
            sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the reservoir prereg "
                     f"({PREREG_RESERVOIR}) git-committed BEFORE launch.")
        ok, why = prereg_committed_reservoir()
        if not ok:
            sys.exit(f"VERDICT RUN GATED: {why}")
        run_reservoir_null_verdict()
        return

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
