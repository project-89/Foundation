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

Run:  python3 binding_by_relaxation.py --smoke                    # machinery + gates + oracle g + 4 tokens on synthetics (NOT the verdict)
      python3 binding_by_relaxation.py --run --confirm-verdict    # GATED verdict (prereg committed)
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
    """(b) SEQUENTIAL / ROUTING baseline — the refused op, ONE constraint at a time (§5b).  Per step:
    the current constraint's bond ONLY (plus the torus medium) is active; determined endpoints are
    clamped; settle FULL N_SETTLE; read ONLY this constraint's free endpoint; COMMIT it (freeze as a new
    clamp); no revision, no backtracking.  Faithfully the postal-service op (rc.run_to_query :329-340)."""
    committed = dict(inst["clamp"])
    determined = set(inst["clamp"].keys())
    for ci in order:
        i, j, delta = inst["cons"][ci]
        # identify the free endpoint retrievable at this step
        if i in determined and j not in determined:
            free_end = j
        elif j in determined and i not in determined:
            free_end = i
        else:
            continue                                          # cannot retrieve (both determined or none)
        # scaffold with ONLY this constraint's bond (postal-service isolation)
        one = {"cons": [inst["cons"][ci]], "clamp": committed,
               "free": [free_end], "vars": inst["vars"]}
        bonds = build_scaffold(one, L, K_int, smap)
        theta0, clamp_idx = _init_theta({"clamp": committed}, L, smap, trial_seed + 17 * ci)
        theta = settle_offset(theta0, bonds, bonds[4], clamp_idx, n_settle)
        committed[free_end] = decode_band(theta[smap[free_end]])
        determined.add(free_end)
    for name in inst["free"]:
        committed.setdefault(name, -1)                        # never retrieved => sentinel (wrong)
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
    """NON-ORDERABLE joint core: a clamped E -EQUAL- Q orderable rider PLUS a frustration-free SHIFT
    CYCLE over three free slots (P_ent, P_num, V_num) with NO determined entry — no greedy order can
    commit the cycle (every constraint has two undetermined endpoints), so g>0, while ONE joint
    relaxation satisfies all relative offsets.  This is the minimal genuinely-joint unit (§3.3)."""
    e = int(rng.integers(M_VALUES))
    a = int(rng.integers(1, M_VALUES))
    b = int(rng.integers(1, M_VALUES))
    c = (-a - b) % M_VALUES                                   # frozen frustration-free (a+b+c==0)
    vars_ = ["E", "Q", "P_ent", "P_num", "V_num"]
    cons = [("Q", "E", 0),                                    # orderable rider (clamp-anchored)
            ("P_ent", "P_num", a),                            # ---- the free SHIFT cycle ----
            ("P_num", "V_num", b),
            ("V_num", "P_ent", c)]
    return {"vars": vars_, "clamp": {"E": e}, "free": ["Q", "P_ent", "P_num", "V_num"],
            "cons": cons, "family": "G2", "distance": 1}


def gen_G3(rng, L):
    """FRUSTRATED / DISTANT: the G2 joint cycle deepened to FOUR free slots (longer loop) AND placed at
    long torus distance from the clamp, with an extra competing SHIFT — even joint-relax may land in a
    metastable subset => THE REACHABLE WALL (Gate A4)."""
    e = int(rng.integers(M_VALUES))
    a = int(rng.integers(1, M_VALUES))
    b = int(rng.integers(1, M_VALUES))
    c = int(rng.integers(1, M_VALUES))
    d = (-a - b - c) % M_VALUES                               # frozen frustration-free 4-cycle
    vars_ = ["E", "Q", "W", "X", "Y", "Z"]                    # Y,Z far from clamp (rows => torus dist)
    cons = [("Q", "E", 0),
            ("W", "X", a), ("X", "Y", b), ("Y", "Z", c), ("Z", "W", d)]
    # distance: clamp E (row0) to farthest free answer Z (row5) => torus L1 distance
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
def adjudicate_token(J, chance, joint_lift, min_marg, g, n_constraints,
                     g0_coupled_indistinct):
    """The frozen §7 decision.  Order: A1 -> A3(FACTORIZES) -> CANT-BIND -> BINDS-JOINTLY ->
    BINDS-SINGLY-NOT-JOINTLY -> AMBIGUOUS.  (A0/A2/A5 are hard-gated upstream; a failure aborts.)"""
    if n_constraints < 2:
        return "VOID-A1(<2 constraints)"
    # A3: genuinely-joint certificate
    if g < GENUINELY_JOINT_FRAC_MIN:
        return "FACTORIZES"
    if joint_lift <= FACTORIZE_EPS and g0_coupled_indistinct:
        return "FACTORIZES"
    # CANT-BIND: marginals at chance (the reachable WALL)
    if (min_marg - chance) < MARGINAL_OK:
        return "CANT-BIND"
    # BINDS-JOINTLY
    if (J - chance) >= ABOVE_CHANCE and joint_lift >= JOINT_LIFT_MARGIN and g >= GENUINELY_JOINT_FRAC_MIN:
        return "BINDS-JOINTLY"
    # BINDS-SINGLY-NOT-JOINTLY
    singly_gap = min_marg - J
    if ((min_marg - chance) >= MARGINAL_OK
            and (joint_lift < JOINT_LIFT_MARGIN or (J - chance) < ABOVE_CHANCE)
            and singly_gap >= SINGLY_GAP_MIN):
        return "BINDS-SINGLY-NOT-JOINTLY"
    return "AMBIGUOUS"


def adjudicate_over_seeds(per_seed_metrics, g, g0_coupled_indistinct, n_constraints):
    """Pool the coupled-family read across seeds (mean), emit the token, then single-seed-removal
    robustness (rc idiom :604-616).  per_seed_metrics[seed] = merged coupled-family score dict."""
    def mean(key):
        return float(np.mean([per_seed_metrics[s][key] for s in per_seed_metrics]))
    J = mean("J_joint_relax")
    chance = mean("chance")
    joint_lift = mean("JOINT_LIFT")
    min_marg = mean("min_marginal")
    token = adjudicate_token(J, chance, joint_lift, min_marg, g, n_constraints, g0_coupled_indistinct)

    flips = []
    seeds = list(per_seed_metrics)
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [s for s in seeds if s != drop]
            J2 = float(np.mean([per_seed_metrics[s]["J_joint_relax"] for s in sub]))
            ch2 = float(np.mean([per_seed_metrics[s]["chance"] for s in sub]))
            jl2 = float(np.mean([per_seed_metrics[s]["JOINT_LIFT"] for s in sub]))
            mm2 = float(np.mean([per_seed_metrics[s]["min_marginal"] for s in sub]))
            flips.append(adjudicate_token(J2, ch2, jl2, mm2, g, n_constraints, g0_coupled_indistinct))
        if any(f != token for f in flips):
            token = token + " (seed-removal flip: " + ",".join(flips) + ")"
    return {"TOKEN": token, "J": J, "chance": chance, "JOINT_LIFT": joint_lift,
            "min_marginal": min_marg, "SINGLY_GAP": min_marg - J, "g": g,
            "n_constraints": n_constraints, "leave_one_out": flips}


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


def anticheat_battery(L, verbose=True):
    """The A0-A5 HARD GATE (§6).  Returns (passed, report).  A fail ABORTS the verdict (no rows) or
    forces the named token (FACTORIZES via A3, handled in the adjudicator)."""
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

    # A3 certificate g on the coupled families (also report per family)
    g_coupled, n_coupled = genuinely_joint_fraction(coupled)
    g_by_family = {fam: genuinely_joint_fraction(insts)[0]
                   for fam, insts in [("G0", g0), ("G1", g1), ("G2", g2), ("G3", g3)]}
    a3_ok = g_coupled >= GENUINELY_JOINT_FRAC_MIN                # else FACTORIZES (handled downstream)

    # A4 — WALL reachable (§6): the difficulty axis must reach settings where even a GLOBAL-MIN-matched
    #      substrate can fail, so CANT-BIND / BINDS-SINGLY-NOT-JOINTLY are reachable, not designed away.
    #      With DIRECT constraint bonds (§3.3), torus distance does NOT gate constraint propagation — the
    #      genuine wall generators are (i) a STRICTLY deeper joint core (G3 > G2 in #free & #cons) and
    #      (ii) the COLLAPSING (ordered) + DISORDERED op-points in the sweep (§5: ordered synchronizes =>
    #      SHIFT marginals low => BINDS-SINGLY; disordered => no medium help).  g_G3>0 keeps the hardest
    #      family genuinely joint (not a rigged ceiling).  (Torus distance kept only as a diagnostic.)
    g3_dist = float(np.mean([i["distance"] for i in g3]))
    deeper = (len(g3[0]["free"]) > len(g2[0]["free"])) and (len(g3[0]["cons"]) > len(g2[0]["cons"]))
    op_names = [n for n, _ in OP_POINTS]
    wall_ops = ("ordered" in op_names) and ("disordered" in op_names)
    a4_ok = (g_by_family["G3"] > 0.0) and deeper and wall_ops

    passed = bool(a0_ok and a1_ok and a2_ok and a5_ok)          # A3/A4 shape the token, not a hard abort
    rep = {"A0_not_routing": {"ok": bool(a0_ok), "detail": a0},
           "A1_two_constraints": bool(a1_ok),
           "A2_partial": {"ok": bool(a2_ok), "detail": a2},
           "A3_genuinely_joint": {"ok": bool(a3_ok), "g_coupled": g_coupled, "n": n_coupled,
                                  "g_by_family": g_by_family, "min": GENUINELY_JOINT_FRAC_MIN},
           "A4_wall_reachable": {"ok": bool(a4_ok), "g_G3": g_by_family["G3"], "deeper_core": bool(deeper),
                                 "wall_op_points": bool(wall_ops), "G3_mean_torus_distance": g3_dist},
           "A5_satisfiable_balanced": {"ok": bool(a5_ok), "detail": a5},
           "hard_gate_passed": passed}
    if verbose:
        print("\n[GATES] THE PARAMOUNT GUARD (A0-A5, §6) — HARD before any verdict row")
        print(f"    A0 NOT-ROUTING (scorer signatures clean)        -> {'PASS' if a0_ok else 'FAIL (VOID: secretly routing)'}")
        print(f"    A1 >=2 constraints on free slots                -> {'PASS' if a1_ok else 'FAIL'}")
        print(f"    A2 PARTIAL clamp (never the answer, #free>=1)    -> {'PASS' if a2_ok else 'FAIL'}  {a2}")
        print(f"    A3 GENUINELY-JOINT g(coupled)={g_coupled:.3f} (>= {GENUINELY_JOINT_FRAC_MIN}) "
              f"-> {'PASS' if a3_ok else 'FACTORIZES (task void)'}")
        print(f"       g by family: {', '.join(f'{k}={v:.2f}' for k,v in g_by_family.items())}")
        print(f"    A4 WALL reachable (G3 g={g_by_family['G3']:.2f}>0, deeper={deeper}, ord+dis ops={wall_ops}) "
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
        # BINDS-JOINTLY: J well above chance, big lift, g high, marginals high
        "BINDS-JOINTLY": dict(J=0.80, chance=0.02, joint_lift=0.45, min_marg=0.90, g=0.60,
                              n_constraints=4, g0_coupled_indistinct=False),
        # BINDS-SINGLY-NOT-JOINTLY: marginals high, J flat (no lift), big singly-gap
        "BINDS-SINGLY-NOT-JOINTLY": dict(J=0.14, chance=0.04, joint_lift=0.02, min_marg=0.85, g=0.60,
                                         n_constraints=4, g0_coupled_indistinct=False),
        # CANT-BIND: marginals at chance (the reachable WALL)
        "CANT-BIND": dict(J=0.05, chance=0.04, joint_lift=0.00, min_marg=0.10, g=0.60,
                          n_constraints=4, g0_coupled_indistinct=False),
        # FACTORIZES (path 1: g below the certificate floor)
        "FACTORIZES": dict(J=0.75, chance=0.02, joint_lift=0.02, min_marg=0.90, g=0.02,
                           n_constraints=4, g0_coupled_indistinct=False),
        # FACTORIZES (path 2: no lift AND G0 indistinguishable from coupled)
        "FACTORIZES_path2": dict(J=0.70, chance=0.02, joint_lift=0.03, min_marg=0.88, g=0.50,
                                 n_constraints=4, g0_coupled_indistinct=True),
        # AMBIGUOUS: straddles (marginals high but singly-gap below the cut and no lift)
        "AMBIGUOUS": dict(J=0.55, chance=0.10, joint_lift=0.05, min_marg=0.62, g=0.50,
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
            "FAMILIES": FAMILIES, "COUPLED_FAMILIES": COUPLED_FAMILIES,
            "R_DIS_MAX": R_DIS_MAX, "R_ORD_MIN": R_ORD_MIN, "codebook_balance": codebook_balance()}


# ============================================================================
# SMOKE — machinery + gates + oracle g + four tokens on synthetics (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L = L_SMOKE
    n_settle = N_SETTLE_SMOKE
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 96)
    print("BINDING BY JOINT RELAXATION [SMOKE] — machinery + gates + oracle g + 4 tokens (NOT the verdict)")
    print("=" * 96)

    # --- 0. codebook / decode sanity ---
    bal = codebook_balance()
    dec_ok = all(decode_band(codeword(v)) == v for v in range(M_VALUES))
    print(f"\n[0] ring codebook: balance(min pairwise cost)={bal:.3f}  decode(codeword(v))==v: {dec_ok}")
    out["codebook"] = {"balance": bal, "decode_roundtrip_ok": bool(dec_ok)}
    assert dec_ok, "codebook decode round-trip FAILED"

    # --- 1. constraints construct + are genuinely coupled (oracle g on G2), G0 factorized (g~0) ---
    print("\n[1] constraints construct + genuinely coupled?  oracle g = P[GLOBAL-MIN solves but no GREEDY order does]:")
    g_by_fam = {}
    for fam in FAMILIES:
        insts = make_instances(fam, 120, seed=11, L=L)
        g, ncoup = genuinely_joint_fraction(insts)
        sat_all = all(global_min_oracle(i)[0] for i in insts)
        g_by_fam[fam] = {"g": g, "n_satisfiable": ncoup, "all_satisfiable": bool(sat_all),
                         "n_cons": len(insts[0]["cons"]), "n_free": len(insts[0]["free"])}
        print(f"    {fam}: g={g:.3f}  (satisfiable_n={ncoup}, all_sat={sat_all}, "
              f"#cons={len(insts[0]['cons'])}, #free={len(insts[0]['free'])})")
    out["oracle_g_by_family"] = g_by_fam
    coupled_g = float(np.mean([g_by_fam[f]["g"] for f in COUPLED_FAMILIES]))
    print(f"    coupled (G1+G2 mean) g={coupled_g:.3f}  (must be >= {GENUINELY_JOINT_FRAC_MIN} to NOT be FACTORIZES)")
    assert g_by_fam["G0"]["g"] <= 0.02, "G0 (factorized control) must have g~0 by construction"
    assert g_by_fam["G2"]["g"] > 0.0, "G2 (joint core) must have g>0 (genuinely joint)"

    # --- 2. THE GATES A0-A5 ---
    battery_pass, battery = anticheat_battery(L, verbose=True)
    out["gates"] = battery

    # --- 3. the joint relaxation RUNS + scorer + marginals fire (G2 @ criticality, small) ---
    print("\n[3] joint relaxation RUNS + JOINT-SAT scorer + marginals fire (G2 @ critical, small):")
    smap, _ = site_map_for(gen_G2(np.random.default_rng(0), L)["vars"], L)
    g2 = make_instances("G2", N_TRIALS_SMOKE, seed=222, L=L)
    sc = score_family("G2", g2, L, K_CRIT, smap, n_settle, trial_seed0=TRIAL_SEED_BASE)
    print(f"    J(joint-relax)={sc['J_joint_relax']:.3f}  J(sequential)={sc['J_sequential']:.3f}  "
          f"JOINT_LIFT={sc['JOINT_LIFT']:+.3f}")
    print(f"    marginals={[round(m,3) for m in sc['marginals']]}  min_marg={sc['min_marginal']:.3f}  "
          f"SINGLY_GAP={sc['SINGLY_GAP']:+.3f}")
    print(f"    chance: analytic={sc['chance_analytic']:.4f} shuffled={sc['chance_shuffled']:.3f} "
          f"-> chance={sc['chance']:.4f}")
    out["smoke_G2_critical"] = sc

    # --- 3b. sequential baseline RUNS on G1 (orderable chain should let sequential do well) ---
    smap1, _ = site_map_for(gen_G1(np.random.default_rng(0), L)["vars"], L)
    g1 = make_instances("G1", N_TRIALS_SMOKE, seed=333, L=L)
    sc1 = score_family("G1", g1, L, K_CRIT, smap1, n_settle, trial_seed0=TRIAL_SEED_BASE + 5000)
    print(f"\n[3b] sequential baseline RUNS on G1 (orderable): J(joint)={sc1['J_joint_relax']:.3f} "
          f"J(seq)={sc1['J_sequential']:.3f} JOINT_LIFT={sc1['JOINT_LIFT']:+.3f}")
    out["smoke_G1_critical"] = sc1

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
          f"(machinery + gates + oracle g + 4 tokens; NOT the verdict)")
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
    a3_g, _ = genuinely_joint_fraction(make_instances("G1", 300, 91, L) + make_instances("G2", 300, 92, L))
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
    verdict = adjudicate_over_seeds(per_seed_crit, a3_g, g0_coupled_indistinct, n_cons_coupled)

    # CRIT_PEAK = J_crit - max(J_ord, J_dis) over coupled families (criticality rider, §5)
    def coupled_J(opname):
        return float(np.mean([np.mean([per_seed[sd][opname][f]["J_joint_relax"] for f in COUPLED_FAMILIES])
                              for sd in SEEDS_VERDICT]))
    J_crit, J_ord, J_dis = coupled_J("critical"), coupled_J("ordered"), coupled_J("disordered")
    verdict["CRIT_PEAK"] = J_crit - max(J_ord, J_dis)
    verdict["J_by_op"] = {"critical": J_crit, "ordered": J_ord, "disordered": J_dis}
    verdict["A3_g_coupled"] = a3_g
    results["VERDICT"] = verdict
    results["runtime_seconds"] = round(time.time() - t0, 1)

    print("\n" + "=" * 96)
    print("FROZEN VERDICT (§7)  —  ", verdict["TOKEN"])
    print(f"  coupled@crit: J={verdict['J']:.3f} JOINT_LIFT={verdict['JOINT_LIFT']:+.3f} "
          f"min_marg={verdict['min_marginal']:.3f} SINGLY_GAP={verdict['SINGLY_GAP']:+.3f} "
          f"chance={verdict['chance']:.3f} g={a3_g:.3f}")
    print(f"  CRIT_PEAK = J_crit({J_crit:.3f}) - max(J_ord {J_ord:.3f}, J_dis {J_dis:.3f}) = "
          f"{verdict['CRIT_PEAK']:+.3f}")
    print("=" * 96)
    with open(os.path.join(_HERE, "binding_by_relaxation_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + gates + oracle g + 4 tokens (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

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
