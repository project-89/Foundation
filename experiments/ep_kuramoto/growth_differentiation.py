#!/usr/bin/env python3
"""
GROWTH-VS-WALL — COLLISION-DRIVEN SPAWN AS THE PATTERN-SEPARATION MECHANISM (BUILD + SMOKE + GATE ONLY)

Instantiates docs/GROWTH_DIFFERENTIATION_PREREG_2026-07-08.md (the frozen prereg; it WINS on any conflict).
Does the ONE un-refuted form of the dentate-gyrus hypothesis — DEMAND-DRIVEN TOPOLOGY GROWTH — separate
HELD-OUT similar pairs that a FIXED critical lattice provably cannot (grown-encoder wall: trained 0.91,
unseen×unseen 0.136≈floor, generalizes=False, commit ef9a11d)?  THREE arms on a fixed critical lattice:
  (A) FIXED      — the baseline (no growth); reproduces the wall.
  (B) COLLISION-SPAWN — detect a collision on TRAIN pairs, spawn a node at the neighbour-consensus phase
                   arg Σ e^{iθ} wired to the top-amplitude sites of ONE member's support (sub-block A),
                   realising Growth.lean differentiation_separates dynamically (ported growth.rs /
                   bridge.rs compute_directed_spawn).
  (C) UNIFORM-GROWTH — the SAME number of nodes at RANDOM blocks (same wiring structure), same total added
                   DOF+coupling budget asserted numerically (the decisive placement-vs-DOF control;
                   MULTIBAND_PREREG matched-DOF discipline).

THE SCORED QUANTITY (prereg §3 + §A AMENDMENT 2026-07-09, load-bearing): ΔSEP_HELD =
median_{HELD}[sep_grown − sep_fixed] — HELD-OUT generalization, NOT train-pair separation (smuggling).
sep(pair) is now the deep_substrate eigvec-recovery separability (ds._low_evecs_sparse/_recovery_acc): does
the (grown) graph's low spectrum recover the pair's A|B partition?  The AMENDMENT SWAPPED the ruler roles:
the prereg's original token — cos-overlap(θ*(p),θ*(q)) over the FREE support (§1.1) — DILUTED with lattice
size and FAILED its positive control at the VERDICT grid (planted sep=0.400 < 0.60); it is RETAINED for
COLLISION DETECTION (sep_fixed ≤ COLL_TOL) and REPORTED, but is no longer the token.  The eigvec-recovery
ruler is SCALE-ROBUST (eigenvectors stay distinct as the eigengap closes), pre-certifies BOTH-SIDED at the
verdict grid, and is now (1) HARD-PRE-CERTIFIED FIRST (§4 anti-PPL: plant detected AND null rejected) AND
(2) the SCORED token.  Legal because the verdict NEVER scored — it aborted at the pre-cert gate.  See the
prereg §A AMENDMENT for the abort numbers, dilution root-cause, and frozen margins.

THE FOUR BOTH-WAY TOKENS (frozen BEFORE any run; §6):
  GROWTH-BREAKS-THE-WALL     : ΔSEP_HELD(B) beats FIXED by ≥ MARGIN_WALL AND beats UNIFORM by ≥ MARGIN_PLACE
                               AND GEN_GAP ≤ GEN_GAP_TOL AND stable-N ⇒ demand-driven PLACEMENT (not DOF)
                               separates held-out similar pairs; the dentate-gyrus hypothesis survives.
  GROWTH-HELPS-BUT-DOF-ONLY  : B beats FIXED by ≥ MARGIN_WALL but UNIFORM TIES (|B−C| < MARGIN_PLACE) ⇒
                               the win is ADDED CAPACITY, not placement (the honest middle result).
  GROWTH-DEPTH-NEUTRAL       : neither growth arm beats FIXED by MARGIN_WALL ⇒ the a-priori-favoured null,
                               echoing deep-substrate DEPTH-NEUTRAL (ef9a11d).  Adding coordinates, however
                               placed, does not buy held-out invariance-generalization at this scale.
  RUNAWAY                    : the grown topology does not stabilise (N fails to reach N*; cross-ref the
                               N-homeostat stable/runaway/collapse condition, GROWTH_DERIVATIONS §1.3) ⇒ a
                               CONVERGENCE failure, not a separation result.

BUILD + SMOKE + GATE ONLY.  The verdict is GATED: --run REFUSES until the prereg is git-committed clean
(house idiom prereg_committed(), copied from multiband_substrate.py / flash_routing.py:531).  This agent
does NOT fire the verdict.

REUSE (import-and-rebind, READ-ONLY; the shared harness modules are NEVER edited — they live as-is):
  em = edge_memory_v2   (em.lattice_neighbors torus bonds; em.grad_H_bonds XY gradient; em.DT/D_FIXED/
                         K_ANNEAL_START constants; VERBATIM)
  ds = deep_substrate   (ds._low_evecs_sparse / ds._recovery_acc — the eigvec tier-recovery ruler idiom;
                         ds.hier_labels — contiguous block tiling; READ-ONLY)
  cg = coherence_gate   (ep_vehicle/coherence_gate.py gate() — the E1 free-reaches-clamped grounding
                         certificate for a spawned node; §7.3; READ-ONLY)

ENGINE RULE PORTED (READ, not edited — parent repo lattice_engine/src/):
  growth.rs:111-124  should_spawn (I_H>0.95 across >90% alive) · :81-101 check_deaths (K_slow<0.01 for
    death_window, one survivor preserved) · :134-197 spawn_l1_node (top-4 amplitude neighbours, consensus
    phase arg Σ e^{iθ}, undirected SpawnResult edges) · cooldown=200, death_threshold=0.01, sat=0.95.
  bridge.rs:2720-2791 compute_directed_spawn (score by l1_collision_rate≥0.5 + I_H>0.95 saturation, return
    highest-demand target if score≥0.2) · :2794 record_directed_spawn (cooldown).
  T=0 clamped relaxation follows binding_by_relaxation.py:431-450 settle_offset (the binding medium;
    prereg §1.1) — Dirichlet clamp, free set relaxed by gradient DESCENT to the joint critical set.

Run:  python3 growth_differentiation.py            # SMOKE (default): machinery + guards + pre-cert + tokens
      python3 growth_differentiation.py --run --confirm-verdict   # GATED verdict (refuses until committed)
"""

import argparse
import hashlib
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

import edge_memory_v2 as em          # torus bonds + XY gradient + EM constants (VERBATIM; never edited)
import deep_substrate as ds          # eigvec tier-recovery ruler (ds._low_evecs_sparse/_recovery_acc; READ-ONLY)
import coherence_gate as cg          # E1 grounding certificate for a spawned node (§7.3; READ-ONLY)

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
PREREG = "docs/GROWTH_DIFFERENTIATION_PREREG_2026-07-08.md"

# ============================================================================
# FROZEN CONSTANTS (§8/§10 — pinned at BUILD time in this constant block, asserted against the prereg;
# all [DESIGN-CHOICE] unless noted CANON/ENGINE; any change is a disclosed amendment BEFORE the verdict).
# ============================================================================
# --- canon / engine-ported (NOT free) ---
TAU_STAR = 0.30320246                # τ* = R₀(2/π), the coherence-gate threshold (R0Interval.lean:253;
#                                      canon; == cg.TAU_STAR, asserted at build).
K_CRIT = 0.90                        # the QLRO-edge operating coupling (em/deep_substrate OP_BETA=0.90 /
#                                      multiband K_WITHIN=0.90; β=K/D on the BKT band — the fixed critical lattice).
K_SPAWN = 6.0                        # spawned-bond coupling: a new node must bite (raise its support's
#                                      internal coherence) to install a differentiating coordinate.  Pinned
#                                      from a wiring probe: on COLLIDED pairs the spawn separates 100% (min
#                                      gain +0.009, median +0.041) — the smoke sanity (§S2) re-verifies it.
SPAWN_COOLDOWN = 200                 # growth.rs:51 cooldown (engine-exact).
DEATH_THRESHOLD = 0.01               # growth.rs:52 death_threshold (engine-exact).
DEATH_WINDOW = 200                   # growth.rs:53 death_window (engine-exact).
SATURATION_THRESHOLD = 0.95          # growth.rs:54 saturation_threshold (engine-exact).

# --- collision + separability (pinned at build; PRE-CERTIFIED §4; ordering 0 < SEP_LO < COLL_TOL < SEP_HI) ---
COLL_TOL = 0.20                      # a pair COLLIDES iff sep_fixed ≤ this (near-degenerate under the medium).
SEP_LO = 0.10                        # metric NEG control: two IDENTICAL patterns ⇒ sep ≤ this (null floored).
SEP_HI = 0.60                        # metric POS control: a planted decoupled coordinate ⇒ sep ≥ this.
IDENT_EPS = 0.90                     # identity-signature phase magnitude on a member's support (small enough
#                                      that most pairs COLLIDE under the medium — sep_fixed≈0.05; verified in smoke).

# --- both-way token margins (frozen BEFORE any run; §6) — RECALIBRATED to the eigvec-recovery scored
# quantity (§A AMENDMENT 2026-07-09; the cos-overlap token DILUTED with L and FAILED its verdict-scale
# positive control — see the prereg §A amendment).  The eigvec-recovery separability is quantised in units
# of one recovered site: Δ_quant = 1/(|A|+|B|) = 1/(L²/NB) = 1/16 = 0.0625 at the verdict grid.  Margins are
# pinned at ONE quantum (a full site's worth of installed A|B cut) — CONSERVATIVELY WIDER than the old
# cos-overlap 0.03/0.02, never narrower; all four tokens stay reachable, DEPTH-NEUTRAL a-priori favoured. ---
MARGIN_WALL = 0.0625                 # held-out eigvec-sep gain of B over FIXED to clear the wall (1 quantum).
MARGIN_PLACE = 0.0625                # B must beat UNIFORM (C) by ≥ 1 quantum (the PLACEMENT claim).
GEN_GAP_TOL = 0.0625                 # GEN_GAP = ΔSEP_TRAIN − ΔSEP_HELD ≤ 1 quantum ⇒ generalises (not memorises).
EIGVEC_TAU_REC = ds.NPD_EIGVEC_TAU_REC   # 0.85 — the deep-substrate eigvec-recovery gate threshold (reused).

# --- seeds (fresh, deterministic; seeded default_rng ONLY, NO raw hash()) ---
SEEDS = [101, 102, 103]
CLAMP_SEED = 424242                  # the FIXED address-boundary clamp mask (same across all patterns).

# --- scales (smoke tiny <2 min; verdict frozen, NOT fired here) ---
L_SMOKE, L_VERDICT = 8, 16           # torus side (L%NB_SIDE==0 required for integer tiles; asserted).
NB_SIDE_SMOKE, NB_SIDE_VERDICT = 2, 4   # coarse blocks per axis (NB = NB_SIDE² blocks; each block splits A|B).
N_TRAIN_SMOKE, N_HELD_SMOKE = 8, 8
N_TRAIN_VERDICT, N_HELD_VERDICT = 24, 24
CLAMP_FRAC = 0.50                    # fraction of sites clamped (the Dirichlet address boundary).
N_STEPS_SMOKE, N_STEPS_VERDICT = 500, 700   # T=0 relaxation steps (deterministic gradient descent).
N_SPAWN_NEIGH = 6                    # a spawned node wires to the top-N_SPAWN_NEIGH amplitude sites of a
#                                      member's support A (engine top-4 generalised; naturally spans the
#                                      identity clamp SA — high coherence — and free broadcast sites).
N_MAX_FACTOR = 4                     # RUNAWAY guard: N_spawned ≤ N_MAX_FACTOR × NB (bounded topology).

ARMS = ("FIXED", "SPAWN", "UNIFORM")

DT = em.DT                           # 0.01 (carried for provenance; T=0 relaxation uses a Lipschitz step)
D_FIXED = em.D_FIXED                 # 1.0
K_ANNEAL_START = em.K_ANNEAL_START   # 0.30


# ============================================================================
# §A GEOMETRY — the fixed critical lattice, coarse blocks, and A|B sub-block supports
# ============================================================================
def _wrap(x):
    return (np.asarray(x) + math.pi) % (2.0 * math.pi) - math.pi


def build_lattice(L):
    """The fixed critical binding medium: an L×L XY torus (em.lattice_neighbors, VERBATIM) at coupling
    K_CRIT (the QLRO edge).  Returns (PI, PJ, N)."""
    PI, PJ, N = em.lattice_neighbors(L)
    return PI, PJ, N


def block_supports(L, nb_side):
    """Contiguous coarse-block tiling (ds.hier_labels, READ-ONLY) with each block split into A|B sub-blocks
    by within-tile column half.  Returns (labels, supports) where labels[site]=block-id and
    supports[b]=(A_sites, B_sites) — the differentiable supports of a collided pair in block b."""
    assert L % nb_side == 0, f"L={L} not divisible by nb_side={nb_side} (integer tiles required)"
    labels = ds.hier_labels(L, nb_side)                    # br*nb_side+bc per site (READ-ONLY idiom)
    tile_w = L // nb_side
    supports = {}
    for b in range(nb_side * nb_side):
        sites = np.nonzero(labels == b)[0]
        cols = sites % L
        bc = b % nb_side
        within_col = cols - bc * tile_w                    # 0..tile_w-1
        A = sites[within_col < tile_w // 2]
        B = sites[within_col >= tile_w // 2]
        supports[b] = (A.astype(int), B.astype(int))
    return labels, supports


def clamp_mask(N, frac=CLAMP_FRAC, seed=CLAMP_SEED):
    """The FIXED address-boundary Dirichlet clamp set S (same for every pattern; §1.1).  Deterministic
    seeded subset of ~frac·N sites."""
    rng = np.random.default_rng(seed)
    mask = np.zeros(N, dtype=bool)
    k = int(round(frac * N))
    idx = rng.choice(N, size=k, replace=False)
    mask[idx] = True
    return mask


def smooth_background(L, rng):
    """A shared per-pair low-spatial-frequency background codeword (few Fourier modes so it survives XY
    coupling; adapted from multiband _smooth_field / ds practice).  p and q of a pair SHARE this — so
    sep(p,q) isolates the IDENTITY difference, nothing else."""
    field = np.zeros((L, L))
    for _ in range(3):
        kx, ky = rng.integers(0, 2, size=2)
        ph = rng.uniform(0, 2 * math.pi)
        amp = rng.uniform(0.5, 1.5)
        rr, cc = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
        field += amp * np.cos(2 * math.pi * (kx * rr + ky * cc) / L + ph)
    return _wrap(field.ravel())


# ============================================================================
# §B COLLIDING-PAIR BANK — TRAIN / HELD disjoint split (the load-bearing split; §1.2)
# ============================================================================
def build_pair_bank(L, nb_side, n_train, n_held, S_mask):
    """A bank of SIMILAR colliding pairs, partitioned DISJOINT into TRAIN (the spawn rule may observe) and
    HELD (never observed).  Each pair lives in a coarse block b (shared block POOL so directed nodes at
    train-collision blocks CAN generalise to held pairs in those blocks — the invariance-generalization
    test) but carries a UNIQUE identity seed (train ∩ held = ∅ on identities).  Member-0 imprints its
    identity on sub-block A, member-1 on sub-block B; both share a smooth background ⇒ they collide.  The
    scored readout is the pair's FREE support sites (clamp sites carry the identity directly and are
    excluded; the collision lives where the medium relaxes)."""
    Sidx = np.nonzero(S_mask)[0]
    labels, supports = block_supports(L, nb_side)
    NB = nb_side * nb_side
    pairs = []
    for gi in range(n_train + n_held):
        split = "train" if gi < n_train else "held"
        b = gi % NB                                        # round-robin ⇒ both splits span all blocks
        A, B = supports[b]
        pair_seed = (1000 + gi) if split == "train" else (10_000 + gi)   # DISJOINT identity seeds
        rng = np.random.default_rng(pair_seed)
        c0 = smooth_background(L, rng)                     # shared background (p,q identical here)
        SA = np.intersect1d(A, Sidx)                       # clamp sites carrying member-0's identity
        SB = np.intersect1d(B, Sidx)                       # clamp sites carrying member-1's identity
        code_p = c0.copy(); code_p[SA] = _wrap(code_p[SA] + IDENT_EPS)
        code_q = c0.copy(); code_q[SB] = _wrap(code_q[SB] + IDENT_EPS)
        free_AB = np.setdiff1d(np.union1d(A, B), Sidx).astype(int)   # FREE readout (identity excluded)
        pairs.append({"gi": gi, "split": split, "block": int(b), "pair_seed": int(pair_seed),
                      "code_p": code_p, "code_q": code_q, "A": A.astype(int), "B": B.astype(int),
                      "SA": SA.astype(int), "SB": SB.astype(int), "readout": free_AB})
    return pairs, labels, supports


# ============================================================================
# §C THE SETTLE — T=0 clamped relaxation on a (possibly grown) bond graph (§1.1, §7.1)
# ============================================================================
def settle_T0(n_total, bi, bj, kb, S_idx, S_vals, init, n_steps):
    """One clamped joint relaxation of the frozen-amplitude XY energy H=−Σ K cos(θ_i−θ_j) by T=0 gradient
    DESCENT to the joint critical set (binding_by_relaxation settle_offset idiom; prereg §1.1).  S_idx
    clamped at S_vals (Dirichlet BC, gradient zeroed); spawned nodes are FREE new coordinates (§7.1).
    Deterministic given `init` ⇒ two members sharing an init differ ONLY by their clamp (the identity)."""
    n = n_total
    row = np.zeros(n)
    np.add.at(row, bi, np.abs(kb))
    np.add.at(row, bj, np.abs(kb))
    step = 0.9 / (2.0 * float(row.max()) + 1e-9)           # Lipschitz step (binding_by_relaxation _lipschitz)
    theta = init.copy()
    theta[S_idx] = S_vals
    for _ in range(n_steps):
        s = kb * np.sin(theta[bi] - theta[bj])
        g = np.zeros(n)
        np.add.at(g, bi, s)
        np.add.at(g, bj, -s)
        g[S_idx] = 0.0
        theta = theta - step * g
        theta[S_idx] = S_vals
    return theta


def _pair_init(pair, N_base, n_total, seed):
    """The SHARED per-(pair,seed) free-phase init (deterministic; padded with 0 for spawned nodes so the
    FIXED and GROWN settles share the base init ⇒ ΔSEP is clean)."""
    base = np.random.default_rng(pair["pair_seed"] + 7919 * seed).uniform(-math.pi, math.pi, N_base)
    if n_total > N_base:
        return np.concatenate([base, np.zeros(n_total - N_base)])
    return base


def sep_of(theta_p, theta_q, readout):
    """The SCORED separability (prereg §1.1): sep = 1 − cos-overlap(θ*(p), θ*(q)) over the pair's FREE
    support region.  cos-overlap = |mean_{i∈readout} exp(i(θ_i(p) − θ_i(q)))| ∈ [0,1]; sep ∈ [0,1].
    sep→0 = collision (fields aligned); sep→1 = separated (fields decorrelated on the support)."""
    if len(readout) == 0:
        return 0.0
    d = theta_p[readout] - theta_q[readout]
    return float(1.0 - abs(np.mean(np.exp(1j * d))))


def settle_pair(graph, pair, seed, n_steps, readout_theta=False):
    """Settle both members of a pair on `graph` with a SHARED init (only the clamp differs), return
    (sep, theta_p_or_None).  The readout region is the pair's own FREE support (READOUT UNCHANGED across
    arms; §5.6)."""
    S_idx = graph["S_idx"]
    init = _pair_init(pair, graph["N_base"], graph["n_total"], seed)
    tp = settle_T0(graph["n_total"], graph["bi"], graph["bj"], graph["kb"], S_idx,
                   pair["code_p"][S_idx], init, n_steps)
    tq = settle_T0(graph["n_total"], graph["bi"], graph["bj"], graph["kb"], S_idx,
                   pair["code_q"][S_idx], init, n_steps)
    s = sep_of(tp, tq, pair["readout"])
    return (s, tp) if readout_theta else (s, None)


# ============================================================================
# §D THE ENGINE PRIMITIVES — GrowthManager (growth.rs) + directed collision-spawn (bridge.rs)
# ============================================================================
def base_graph(L, S_mask):
    """The fixed critical lattice as a bond-graph dict: base torus bonds (PI,PJ) at K_CRIT, clamp S.
    Spawned bonds are appended by grow_*().  n_total starts at N (grows as nodes are added)."""
    PI, PJ, N = build_lattice(L)
    return {"L": L, "n_total": N, "N_base": N,
            "bi": PI.astype(int).copy(), "bj": PJ.astype(int).copy(),
            "kb": np.full(len(PI), float(K_CRIT)),
            "S_idx": np.nonzero(S_mask)[0].astype(int), "S_mask": S_mask.copy(),
            "spawned": []}


class GrowthManager:
    """Faithful port of lattice_engine/src/growth.rs (should_spawn / check_deaths / spawn_l1_node), used
    for the N-homeostat trajectory + the coherence-gated spawn.  cooldown/thresholds are engine-exact."""

    def __init__(self, n, cooldown=SPAWN_COOLDOWN, death_threshold=DEATH_THRESHOLD,
                 death_window=DEATH_WINDOW, saturation_threshold=SATURATION_THRESHOLD):
        self.alive = [True] * n
        self.death_counters = [0] * n
        self.last_spawn_step = 0
        self.cooldown = cooldown
        self.death_threshold = death_threshold
        self.death_window = death_window
        self.saturation_threshold = saturation_threshold

    def should_spawn(self, step, alive_ihs):                 # growth.rs:111-124
        if step < self.last_spawn_step + self.cooldown:
            return False
        if len(alive_ihs) == 0:
            return False
        n_sat = int(np.sum(np.asarray(alive_ihs) > self.saturation_threshold))
        return (n_sat / len(alive_ihs)) > 0.9

    def check_deaths(self, per_node_k_mean):                 # growth.rs:81-101 (survivor floor preserved)
        newly_dead = []
        alive_remaining = sum(1 for a in self.alive if a)
        m = min(len(self.alive), len(per_node_k_mean))
        for i in range(m):
            if not self.alive[i]:
                continue
            if per_node_k_mean[i] < self.death_threshold:
                self.death_counters[i] += 1
                if self.death_counters[i] >= self.death_window and alive_remaining > 1:
                    self.alive[i] = False
                    self.death_counters[i] = 0
                    newly_dead.append(i)
                    alive_remaining -= 1
            else:
                self.death_counters[i] = 0
        return newly_dead

    def spawn_wiring(self, phases, amplitudes, support, step, k_neigh=N_SPAWN_NEIGH):
        """growth.rs:134-197: connect a new node to the top-k_neigh highest-AMPLITUDE alive candidates
        (here restricted to a member's SUPPORT — the DIRECTED refinement, §2b), initial phase = consensus
        arg Σ e^{iθ_j}.  Returns (new_idx, initial_phase, edges) or None (cooldown / no candidates)."""
        if step < self.last_spawn_step + self.cooldown:
            return None
        cand = [int(i) for i in support if i < len(self.alive) and self.alive[i] and i < len(amplitudes)]
        if not cand:
            return None
        cand.sort(key=lambda i: float(amplitudes[i]), reverse=True)   # descending amplitude (growth.rs:161)
        neigh = cand[:min(k_neigh, len(cand))]
        sx = sum(math.sin(float(phases[j])) for j in neigh)
        sy = sum(math.cos(float(phases[j])) for j in neigh)
        initial_phase = math.atan2(sx, sy)                            # arg Σ e^{iθ_j} (growth.rs:174)
        new_idx = len(self.alive)
        edges = [(new_idx, int(j)) for j in neigh]
        self.alive.append(True)
        self.death_counters.append(0)
        self.last_spawn_step = step
        return new_idx, float(initial_phase), edges


def local_coherence(theta, PI, PJ, N):
    """Per-site local order-parameter magnitude (the frozen-amplitude analogue of growth.rs's per-node
    'amplitude'): |mean of e^{iθ} over the site + its torus neighbours|.  A site whose neighbourhood is
    phase-locked (the rigid clamp sites, and the aligned free sites near them) is a high-amplitude spawn
    anchor — so the top-amplitude wiring naturally spans the identity clamp SA + free broadcast sites."""
    acc = np.exp(1j * theta).astype(complex)
    cnt = np.ones(N)
    np.add.at(acc, PI, np.exp(1j * theta[PJ]))
    np.add.at(acc, PJ, np.exp(1j * theta[PI]))
    np.add.at(cnt, PI, 1.0)
    np.add.at(cnt, PJ, 1.0)
    return np.abs(acc / cnt)


def compute_directed_spawn(sep_fixed):
    """bridge.rs:2720-2791 scoring, substrate-native: a candidate collision scores by collision stress
    (l1_collision_rate≥0.5) + frozen-sync saturation (I_H>0.95); fire iff score ≥ 0.2.  A collided pair
    (sep_fixed ≤ COLL_TOL) reads as BOTH high L1-stress (=1.0) and frozen-sync saturated (I_H=1.0)."""
    collided = sep_fixed <= COLL_TOL
    l1_stress = 1.0 if collided else 0.0
    ih = 1.0 if collided else 0.5
    score = 0.0
    reasons = []
    if l1_stress >= 0.5:
        score += l1_stress
        reasons.append(f"L1_stress={l1_stress:.2f}")
    if ih > SATURATION_THRESHOLD:
        score += (ih - SATURATION_THRESHOLD) * 10.0
        reasons.append(f"frozen_IH={ih:.2f}")
    return {"score": float(score), "fires": bool(score >= 0.2), "reason": " ".join(reasons)}


# ============================================================================
# §E GROWTH — Arm B (directed collision-spawn) and Arm C (uniform, matched-DOF)
# ============================================================================
def _add_node(graph, new_idx, edges, k=K_SPAWN):
    """Append a spawned FREE node + its undirected edges (SpawnResult.edges, growth.rs:19) to the graph."""
    for (u, v) in edges:
        graph["bi"] = np.append(graph["bi"], int(u))
        graph["bj"] = np.append(graph["bj"], int(v))
        graph["kb"] = np.append(graph["kb"], float(k))
    graph["n_total"] = max(graph["n_total"], new_idx + 1)
    graph["spawned"].append({"idx": int(new_idx), "edges": [(int(u), int(v)) for (u, v) in edges]})


def report_grounding(graph, seed, n_steps):
    """§7.3 coherence-gate CERTIFICATE (REPORTED diagnostic — NOT the RUNAWAY gate).  Evaluated at a
    SETTLED state of the FINAL grown graph (the gate is stated 'at a settled state', cg.gate docstring):
    settle under a neutral reference clamp, then certify every free component reaches a clamped vertex via
    w>0 edges (cg.gate, READ-ONLY).  Per §7.4 an ungrounded node drives λ_min→0 and is removed by
    starvation death — so grounding feeds the birth/death balance; RUNAWAY itself is the N-homeostat
    stable-N condition (§6, check_stable_N), NOT this certificate."""
    n = graph["n_total"]
    if not graph["spawned"]:
        return {"n_spawned": 0, "components_grounded": True, "n_negative_edges": 0,
                "settled_gate_pass": True, "min_cos": None}
    init = np.random.default_rng(seed + 321).uniform(-math.pi, math.pi, n)
    S_vals = np.zeros(len(graph["S_idx"]))                  # neutral reference clamp
    th = settle_T0(n, graph["bi"], graph["bj"], graph["kb"], graph["S_idx"], S_vals, init, n_steps)
    free = np.ones(n, dtype=bool)
    free[graph["S_idx"]] = False
    adj = np.column_stack([graph["bi"], graph["bj"]]).astype(int)
    try:
        g = cg.gate(th, graph["kb"].astype(float), free, adjacency=adj)
        return {"n_spawned": len(graph["spawned"]), "components_grounded": bool(g["components_grounded"]),
                "n_negative_edges": int(g["n_negative_edges"]), "settled_gate_pass": bool(g["pass"]),
                "min_cos": g["min_cos"]}
    except Exception as e:                                  # noqa: BLE001
        return {"n_spawned": len(graph["spawned"]), "components_grounded": False,
                "n_negative_edges": -1, "settled_gate_pass": False, "error": str(e)}


def grow_collision_spawn(L, S_mask, train_pairs, seed, n_steps, verbose=False):
    """ARM B (§2b).  Over TRAIN pairs ONLY (no-peek), detect collisions and spawn a DIRECTED node on
    member-0's support A: wire to the top-amplitude A-sites at the consensus phase (growth.rs spawn_l1_node
    / bridge.rs compute_directed_spawn), which raises A's internal coherence and re-broadcasts member-0's
    washed identity onto free-A, pulling the two collided relaxations apart (Growth.lean
    differentiation_separates).  One node per collided BLOCK (saturation-relief M1; keeps N bounded).
    Returns (grown_graph, spawn_log, N_trajectory, gate_report)."""
    PI, PJ, N = build_lattice(L)
    graph = base_graph(L, S_mask)
    gm = GrowthManager(N)
    done_blocks = set()
    spawn_log = []
    N_traj = [N]
    step = 0
    for pair in train_pairs:
        assert pair["split"] == "train", "no-peek VIOLATION: a non-train pair reached the spawn rule"
        step += SPAWN_COOLDOWN + 1                          # each collision event ≥ cooldown apart (engine-faithful)
        b = pair["block"]
        sep_fixed, tp = settle_pair(base_graph(L, S_mask), pair, seed, n_steps, readout_theta=True)
        dec = compute_directed_spawn(sep_fixed)
        if not dec["fires"] or b in done_blocks:
            N_traj.append(N + len(graph["spawned"]))
            continue
        amp = local_coherence(tp, PI, PJ, N)
        res = gm.spawn_wiring(tp, amp, list(map(int, pair["A"])), step)
        if res is None:
            N_traj.append(N + len(graph["spawned"]))
            continue
        new_idx, init_phase, edges = res
        _add_node(graph, new_idx, edges)
        done_blocks.add(b)
        spawn_log.append({"src_gi": int(pair["gi"]), "src_split": pair["split"], "block": int(b),
                          "new_idx": int(new_idx), "n_edges": len(edges), "sep_fixed": float(sep_fixed),
                          "score": dec["score"]})
        N_traj.append(N + len(graph["spawned"]))
        if verbose:
            print(f"      spawn @block{b} gi{pair['gi']} sep_fixed={sep_fixed:.3f} score={dec['score']:.2f}")
    gate_report = report_grounding(graph, seed, n_steps)   # §7.3 certificate at a settled state (reported)
    gate_report["all_grounded"] = gate_report["components_grounded"]
    return graph, spawn_log, N_traj, gate_report


def grow_uniform(L, S_mask, n_add, nb_side, seed, n_steps):
    """ARM C (§2c) — the KEY matched-DOF control.  Add EXACTLY n_add nodes at RANDOM blocks (NOT
    collisions), each wired by the SAME top-amplitude rule to that random block's support A, at K_SPAWN —
    the SAME added node count + per-node edges + coupling budget as Arm B.  Isolates demand-driven
    PLACEMENT from mere added DOF.  Returns the grown graph."""
    PI, PJ, N = build_lattice(L)
    graph = base_graph(L, S_mask)
    _labels, supports = block_supports(L, nb_side)
    NB = nb_side * nb_side
    rng = np.random.default_rng(seed + 991)
    # a neutral reference settle (zero identity) defines consensus/amplitude for wiring — NO pair seen
    ref_init = np.random.default_rng(seed + 55).uniform(-math.pi, math.pi, N)
    ref = settle_T0(N, graph["bi"], graph["bj"], graph["kb"], graph["S_idx"],
                    np.zeros(len(graph["S_idx"])), ref_init, n_steps)
    amp = local_coherence(ref, PI, PJ, N)
    gm = GrowthManager(N)
    step = 0
    for _ in range(n_add):
        step += SPAWN_COOLDOWN + 1
        b = int(rng.integers(0, NB))                        # RANDOM placement (not a collision)
        A, _B = supports[b]
        res = gm.spawn_wiring(ref, amp, list(map(int, A)), step)
        if res is None:
            continue
        new_idx, _init, edges = res
        _add_node(graph, new_idx, edges)
    return graph


# ============================================================================
# §F THE N-HOMEOSTAT — stable / runaway / collapse regime (GROWTH_DERIVATIONS §1.3; the RUNAWAY gate)
# ============================================================================
def n_homeostat_regime(b, d, P_dem, s_inf=0.0, q_floor=0.05, N_grid=None):
    """Classify the birth-death fixed point r(N)=b·s(N)/(d·q(N)) per GROWTH_DERIVATIONS §1.3:
      s(N)=s_inf+(1−s_inf)/(1+(N/P_dem)²)   DECREASING (M1: capacity relieves saturation);
      q(N)=q_floor+max(0,(N−P_dem)/N)       INCREASING (M2: over-provision starves; q_floor = baseline
                                            starvation so COLLAPSE is reachable — anti-M1 at the floor).
      STABLE  : r(N_min)>1 AND r(N_max)<1   (unique decreasing crossing ⇒ attracting N*≈P_dem);
      RUNAWAY : r(N)>1 ∀N                    (saturation never relieved: b·s(∞) ≥ d·q(∞));
      COLLAPSE: r(N)<1 ∀N≥N_min             (even a minimal lattice starves faster than it saturates)."""
    if N_grid is None:
        N_grid = np.arange(1, max(4 * P_dem, 8) + 1)

    def s(N):
        return s_inf + (1.0 - s_inf) / (1.0 + (N / max(P_dem, 1)) ** 2)

    def q(N):
        return q_floor + np.maximum(0.0, (N - P_dem) / np.maximum(N, 1))

    r = (b * s(N_grid)) / (d * np.maximum(q(N_grid), 1e-9))
    above = r > 1.0
    if above.all():
        token = "RUNAWAY"
    elif (~above).all():
        token = "COLLAPSE"
    else:
        token = "STABLE"
    cross = None
    for i in range(len(N_grid) - 1):
        if r[i] >= 1.0 > r[i + 1]:
            cross = int(N_grid[i + 1])
            break
    return {"regime": token, "N_star": cross, "r_min": float(r[0]), "r_max": float(r[-1]),
            "P_dem": int(P_dem)}


def check_stable_N(N_traj, N_base, n_max):
    """Read the REAL growth loop's node-count trajectory: stable iff it settles (no births in the last
    quarter) AND stays bounded (N ≤ n_max).  A trajectory that hits n_max ⇒ RUNAWAY."""
    N_traj = np.asarray(N_traj)
    if len(N_traj) < 4:
        settled = True
    else:
        tail = N_traj[-max(1, len(N_traj) // 4):]
        settled = bool(tail.max() - tail.min() == 0)
    bounded = bool(N_traj.max() <= n_max)
    return {"settled": settled, "bounded": bounded, "N_final": int(N_traj[-1]),
            "N_base": int(N_base), "n_max": int(n_max), "stable": bool(settled and bounded)}


# ============================================================================
# §G THE EIGVEC-RECOVERY RULER — §4 pre-cert instrument + §7.2 installed-CUT corroborator (REPORTED-ONLY)
# ============================================================================
def eigvec_recovery_pair(graph, pair, q=2):
    """The deep_substrate eigvec-recovery ruler (ds._low_evecs_sparse/_recovery_acc, READ-ONLY) applied to
    a pair's supports: does the (grown) graph's low spectrum separate sub-block A from B?  recovery→1 =
    an installed CUT (§7.2 splits_of_cut); ~1/q = no cut.  REPORTED-ONLY — the token is the cos-overlap
    ΔSEP_HELD (prereg §1.1).  This is the substrate-native read of the kernel differentiation object."""
    bi, bj, kb, N = graph["bi"], graph["bj"], graph["kb"], graph["n_total"]
    try:
        _, V = ds._low_evecs_sparse(bi, bj, kb, N, q + 1)
    except Exception:                                       # noqa: BLE001
        return float("nan")
    A, B = pair["A"].astype(int), pair["B"].astype(int)
    rows = np.concatenate([A, B])
    labels = np.concatenate([np.zeros(len(A), int), np.ones(len(B), int)])
    return float(ds._recovery_acc(V[rows, :q], labels, q))


def precertify_metrics(L, nb_side, seed=101, verbose=True):
    """§4 HARD GATE, runs FIRST.  BOTH rulers must pass a POSITIVE control (a planted separation DETECTED)
    AND a NEGATIVE control (a planted null REJECTED) before any arm is scored — the anti-PPL clause.
      M1 (the SCORED eigvec-recovery separability; §A AMENDMENT 2026-07-09 — was cos-overlap, which
        DILUTED with L and FAILED its verdict-scale positive control): POS = a planted A|B cut ⇒
        eigvec_recovery_pair ≥ τ_rec ; NEG = SHUFFLED A|B labels ⇒ recovery < τ_rec (chance).
      M2 (the full-lattice eigvec-recovery RULER, corroborating): POS = a planted q-block reweight
        ⇒ recovery ≥ τ_rec ; NEG = SHUFFLED labels ⇒ recovery < τ_rec.
    ABORT if either fails EITHER control (VOID; the metric is NOT swapped to rescue the run)."""
    out = {}
    PI, PJ, N = build_lattice(L)
    S_mask = clamp_mask(N)
    Sidx = np.nonzero(S_mask)[0]
    _, supports = block_supports(L, nb_side)
    A, B = supports[0]
    free_AB = np.setdiff1d(np.union1d(A, B), Sidx).astype(int)
    freeA = np.setdiff1d(A, Sidx)
    rng = np.random.default_rng(seed + 77)

    # --- M1: the SCORED eigvec-recovery separability ruler (§A AMENDMENT 2026-07-09; SCALE-ROBUST).
    #     Replaces the cos-overlap positive control that DILUTED with L and FAILED at the verdict grid
    #     (planted sep=0.400 < SEP_HI=0.60).  This certifies the ACTUAL scored ruler (eigvec_recovery_pair).
    #     POS = a planted A|B CUT (strong intra-block, cut inter) ⇒ recovery ≥ τ_rec (plant DETECTED).
    #     NEG = SHUFFLED A|B labels on the flat-lattice low eigenvectors ⇒ recovery < τ_rec (null REJECTED). ---
    pair0 = {"A": A.astype(int), "B": B.astype(int)}
    lab_cut = np.zeros(N, int); lab_cut[B.astype(int)] = 1
    same = lab_cut[PI] == lab_cut[PJ]
    Kb_cut = np.where(same, 40.0 * K_CRIT, K_CRIT).astype(float)
    Kb_cut *= (K_CRIT / Kb_cut.mean())                     # mean-preserve (multiband planted_clusters idiom)
    g_cut = {"bi": PI.astype(int), "bj": PJ.astype(int), "kb": Kb_cut, "n_total": N}
    sep_pos = eigvec_recovery_pair(g_cut, pair0)
    g_flat = {"bi": PI.astype(int), "bj": PJ.astype(int),
              "kb": np.full(len(PI), float(K_CRIT)), "n_total": N}
    try:
        _, Vfl = ds._low_evecs_sparse(g_flat["bi"], g_flat["bj"], g_flat["kb"], N, 3)
        rows = np.concatenate([A.astype(int), B.astype(int)])
        labs = np.concatenate([np.zeros(len(A), int), np.ones(len(B), int)])
        labs_shuf = labs.copy(); rng.shuffle(labs_shuf)
        sep_neg = float(ds._recovery_acc(Vfl[rows, :2], labs_shuf, 2))
    except Exception:                                      # noqa: BLE001
        sep_neg = float("nan")
    m1_pos = sep_pos >= EIGVEC_TAU_REC
    m1_neg = sep_neg < EIGVEC_TAU_REC
    out["sep_eigvec"] = {"pos_sep": float(sep_pos), "neg_sep": float(sep_neg),
                         "pos_pass": bool(m1_pos), "neg_pass": bool(m1_neg),
                         "tau_rec": EIGVEC_TAU_REC}

    # --- M2: the eigvec-recovery ruler (planted reweight vs shuffled null; ds idiom) ---
    q = nb_side * nb_side
    lab = ds.hier_labels(L, nb_side)
    Kb_pos = np.where(lab[PI] == lab[PJ], 40.0 * K_CRIT, K_CRIT).astype(float)
    Kb_pos *= (K_CRIT / Kb_pos.mean())                     # mean-preserve (multiband planted_clusters idiom)
    try:
        _, Vp = ds._low_evecs_sparse(PI, PJ, Kb_pos, N, q)
        acc_pos = ds._recovery_acc(Vp, lab, q)
        lab_shuf = lab.copy(); rng.shuffle(lab_shuf)
        acc_neg = ds._recovery_acc(Vp, lab_shuf, q)        # scoring shuffled labels ⇒ chance
    except Exception as e:                                  # noqa: BLE001
        acc_pos, acc_neg = float("nan"), float("nan")
        out["eigvec_error"] = str(e)
    m2_pos = acc_pos >= EIGVEC_TAU_REC
    m2_neg = acc_neg < EIGVEC_TAU_REC
    out["eigvec_recovery"] = {"pos_acc": float(acc_pos), "neg_acc": float(acc_neg),
                              "pos_pass": bool(m2_pos), "neg_pass": bool(m2_neg),
                              "tau_rec": EIGVEC_TAU_REC, "chance": 1.0 / q}

    all_pass = bool(m1_pos and m1_neg and m2_pos and m2_neg)
    out["all_pass"] = all_pass
    if verbose:
        print(f"    M1 sep(eigvec-recovery,SCORED): planted-cut sep={sep_pos:.3f}(≥{EIGVEC_TAU_REC} pos={m1_pos}) | "
              f"shuffled sep={sep_neg:.3f}(<{EIGVEC_TAU_REC} neg={m1_neg})")
        print(f"    M2 eigvec-recovery : planted acc={acc_pos:.3f}(≥{EIGVEC_TAU_REC} pos={m2_pos}) | "
              f"shuffled acc={acc_neg:.3f}(<{EIGVEC_TAU_REC} neg={m2_neg})")
        print(f"    -> METRIC PRE-CERTIFICATION: "
              f"{'PASS (both rulers detect plants, reject nulls)' if all_pass else 'CHECK/VOID'}")
    return all_pass, out


# ============================================================================
# §H ANTI-SMUGGLING GUARDS (§5 — PARAMOUNT; any FAIL ⇒ VOID) + A0 anti-cheat
# ============================================================================
def assert_split_disjoint(pairs):
    tr = set(p["gi"] for p in pairs if p["split"] == "train")
    ho = set(p["gi"] for p in pairs if p["split"] == "held")
    id_tr = set(p["pair_seed"] for p in pairs if p["split"] == "train")
    id_ho = set(p["pair_seed"] for p in pairs if p["split"] == "held")
    return {"index_disjoint": bool(tr.isdisjoint(ho)), "identity_disjoint": bool(id_tr.isdisjoint(id_ho)),
            "n_train": len(tr), "n_held": len(ho)}


def assert_no_peek(spawn_log, pairs):
    """§5.1 (load-bearing): every spawn source is a TRAIN pair; no held identity ever entered a spawn
    decision."""
    held_gi = set(p["gi"] for p in pairs if p["split"] == "held")
    srcs = [s["src_gi"] for s in spawn_log]
    no_held = all((s not in held_gi) for s in srcs)
    all_train = all(s["src_split"] == "train" for s in spawn_log)
    return {"no_held_in_spawn": bool(no_held), "all_sources_train": bool(all_train), "n_spawn": len(srcs)}


def assert_matched_dof(graph_B, graph_C):
    """§5.2: |B.spawned| == |C.added| at rel-err 0 AND the added DOF + edges + coupling budget match
    exactly (the decisive placement-vs-DOF control; multiband 48==48 discipline)."""
    nB, nC = len(graph_B["spawned"]), len(graph_C["spawned"])
    dof_B = graph_B["n_total"] - graph_B["N_base"]
    dof_C = graph_C["n_total"] - graph_C["N_base"]
    eB = len(graph_B["bi"]) - 2 * graph_B["N_base"]        # added (directed-appended) edges
    eC = len(graph_C["bi"]) - 2 * graph_C["N_base"]
    budget_B = float(np.sum(graph_B["kb"][2 * graph_B["N_base"]:]))
    budget_C = float(np.sum(graph_C["kb"][2 * graph_C["N_base"]:]))
    node_ok = (nB == nC)
    dof_ok = (dof_B == dof_C)
    edge_ok = (eB == eC)
    budget_rel = abs(budget_B - budget_C) / max(budget_B, 1e-12)
    budget_ok = budget_rel < 1e-9
    return {"nodes_B": nB, "nodes_C": nC, "node_match": bool(node_ok),
            "added_dof_B": int(dof_B), "added_dof_C": int(dof_C), "dof_match": bool(dof_ok),
            "added_edges_B": int(eB), "added_edges_C": int(eC), "edge_match": bool(edge_ok),
            "budget_B": budget_B, "budget_C": budget_C, "budget_rel_err": float(budget_rel),
            "budget_match": bool(budget_ok),
            "all_pass": bool(node_ok and dof_ok and edge_ok and budget_ok)}


def assert_genuine_collision(pairs, sep_fixed_by_gi):
    """§5.4: a scored HELD pair must actually collide under the FIXED topology (sep_fixed ≤ COLL_TOL);
    pairs already separable pre-growth are EXCLUDED from the scored population."""
    held = [p for p in pairs if p["split"] == "held"]
    kept, excluded = [], []
    for p in held:
        if sep_fixed_by_gi.get(p["gi"], 1.0) <= COLL_TOL:
            kept.append(p["gi"])
        else:
            excluded.append(p["gi"])
    return {"n_held": len(held), "n_collided_kept": len(kept), "n_excluded": len(excluded),
            "kept_gi": kept, "excluded_gi": excluded}


def a0_wrong_support_control(L, S_mask, train_pairs, nb_side, seed, n_steps):
    """A0 anti-cheat: spawning on the COLLISION support (member-0's A) must separate a train pair BETTER
    than spawning on a WRONG (a different random block's) support — else the 'separation' is a
    placement-blind artifact.  The per-pair analogue of the recall-beats-cue / Arm-C control."""
    PI, PJ, N = build_lattice(L)
    _labels, supports = block_supports(L, nb_side)
    NB = nb_side * nb_side
    p = train_pairs[0]
    g0 = base_graph(L, S_mask)
    sep0, tp = settle_pair(g0, p, seed, n_steps, readout_theta=True)
    amp = local_coherence(tp, PI, PJ, N)
    # correct-support spawn (member-0's A)
    gA = base_graph(L, S_mask); gmA = GrowthManager(N)
    rA = gmA.spawn_wiring(tp, amp, list(map(int, p["A"])), SPAWN_COOLDOWN + 1)
    if rA:
        _add_node(gA, rA[0], rA[2])
    sepA, _ = settle_pair(gA, p, seed, n_steps)
    # wrong-support spawn (a DIFFERENT block's A)
    rng = np.random.default_rng(seed + 313)
    wb = int(rng.integers(0, NB))
    while wb == p["block"] and NB > 1:
        wb = int(rng.integers(0, NB))
    gW = base_graph(L, S_mask); gmW = GrowthManager(N)
    rW = gmW.spawn_wiring(tp, amp, list(map(int, supports[wb][0])), SPAWN_COOLDOWN + 1)
    if rW:
        _add_node(gW, rW[0], rW[2])
    sepW, _ = settle_pair(gW, p, seed, n_steps)
    gainA, gainW = sepA - sep0, sepW - sep0
    return {"sep_fixed": float(sep0), "sep_correct_support": float(sepA), "sep_wrong_support": float(sepW),
            "gain_correct": float(gainA), "gain_wrong": float(gainW),
            "correct_beats_wrong": bool(gainA > gainW)}


# ============================================================================
# §I ADJUDICATOR — the four frozen both-way tokens (§6)
# ============================================================================
def adjudicate_growth(dH_B, dH_C, gen_gap, stable_N, void_reasons=None):
    """VOID gate FIRST (§6): pre-cert / matched-DOF / no-peek / genuine-collision failures ⇒ abort, no
    token.  Then the four mutually-exclusive both-way tokens.  GEN_GAP≤TOL is a REQUIRED sub-condition of
    BREAKS; when B beats C by placement but GEN_GAP fails (memorised), BREAKS is conservatively withheld
    and demoted to HELPS-BUT-DOF-ONLY (the a-priori-null-favouring, over-claim-averse choice — documented)."""
    if void_reasons:
        return {"TOKEN": "VOID", "void_reasons": list(void_reasons), "dH_B": dH_B, "dH_C": dH_C,
                "gen_gap": gen_gap, "stable_N": bool(stable_N)}
    beats_wall = (dH_B >= MARGIN_WALL)
    beats_place = ((dH_B - dH_C) >= MARGIN_PLACE)
    gap_ok = (gen_gap <= GEN_GAP_TOL)
    if not stable_N:
        token = "RUNAWAY"
    elif beats_wall and beats_place and gap_ok:
        token = "GROWTH-BREAKS-THE-WALL"
    elif beats_wall:
        token = "GROWTH-HELPS-BUT-DOF-ONLY"               # placement tie OR (beats-C but GEN_GAP failed)
    else:
        token = "GROWTH-DEPTH-NEUTRAL"
    return {"TOKEN": token, "dH_B": float(dH_B), "dH_C": float(dH_C),
            "dH_B_minus_A": float(dH_B), "dH_B_minus_C": float(dH_B - dH_C), "gen_gap": float(gen_gap),
            "beats_wall": bool(beats_wall), "beats_place": bool(beats_place), "gen_gap_ok": bool(gap_ok),
            "stable_N": bool(stable_N),
            "MARGIN_WALL": MARGIN_WALL, "MARGIN_PLACE": MARGIN_PLACE, "GEN_GAP_TOL": GEN_GAP_TOL}


# ============================================================================
# §J SCORING PATH — grow on TRAIN, freeze, score HELD (the held-out generalization; §3)
# ============================================================================
def score_arm(graph, pairs, split, seed, n_steps):
    """sep per pair of the given split on `graph` (frozen at scoring; §5.3).  Returns {gi: sep}."""
    out = {}
    for p in pairs:
        if split is not None and p["split"] != split:
            continue
        s, _ = settle_pair(graph, p, seed, n_steps)
        out[p["gi"]] = float(s)
    return out


def run_scoring(L, nb_side, n_train, n_held, seed, n_steps, verbose=False):
    """The full held-out scoring path for ONE seed: build the bank, measure FIXED sep (all pairs), grow
    Arm B (train collisions) and Arm C (uniform matched-DOF), FREEZE, score HELD (and TRAIN, for GEN_GAP).
    Returns a per-seed result dict with the anti-smuggling reports."""
    _, _, N = build_lattice(L)
    S_mask = clamp_mask(N)
    pairs, _labels, _supports = build_pair_bank(L, nb_side, n_train, n_held, S_mask)
    train_pairs = [p for p in pairs if p["split"] == "train"]

    gfix = base_graph(L, S_mask)
    sep_fixed = score_arm(gfix, pairs, None, seed, n_steps)          # FIXED baseline (all pairs)

    gB, spawn_log, N_traj, gate_rep = grow_collision_spawn(L, S_mask, train_pairs, seed, n_steps,
                                                           verbose=verbose)
    n_add = len(gB["spawned"])
    gC = grow_uniform(L, S_mask, n_add, nb_side, seed, n_steps)      # matched-DOF

    sepB = score_arm(gB, pairs, "held", seed, n_steps); sepB_tr = score_arm(gB, pairs, "train", seed, n_steps)
    sepC = score_arm(gC, pairs, "held", seed, n_steps)

    split_rep = assert_split_disjoint(pairs)
    peek_rep = assert_no_peek(spawn_log, pairs)
    dof_rep = assert_matched_dof(gB, gC)
    coll_rep = assert_genuine_collision(pairs, sep_fixed)           # collision gate: cos-overlap sep_fixed
    kept = set(coll_rep["kept_gi"])                                 # score ONLY genuinely-collided held pairs

    # === SCORED QUANTITY (§A AMENDMENT 2026-07-09): eigvec-recovery separability (SCALE-ROBUST).  The
    # cos-overlap sep is retained for COLLISION DETECTION / genuine-collision gating (above) and REPORTED,
    # but ΔSEP_HELD is now the eigvec-recovery installed-CUT change — it pre-certifies at the verdict grid
    # where cos-overlap diluted.  eigvec_recovery_pair depends only on the (grown) graph + the pair's A|B
    # supports (no settle), so held pairs sharing a spawned block inherit that block's installed cut. ===
    sepFix_eig = {p["gi"]: eigvec_recovery_pair(gfix, p) for p in pairs}
    sepB_eig = {p["gi"]: eigvec_recovery_pair(gB, p) for p in pairs}
    sepC_eig = {p["gi"]: eigvec_recovery_pair(gC, p) for p in pairs if p["split"] == "held"}

    def _dmed_eig(sep_grown, gis):
        vals = [sep_grown[gi] - sepFix_eig[gi] for gi in gis
                if gi in sep_grown and not math.isnan(sepFix_eig[gi]) and not math.isnan(sep_grown[gi])]
        return float(np.median(vals)) if vals else 0.0

    train_gis = [p["gi"] for p in pairs if p["split"] == "train"]
    dH_A = 0.0                                                      # FIXED is the reference (sep − sep)
    dH_B, dH_C = _dmed_eig(sepB_eig, kept), _dmed_eig(sepC_eig, kept)
    dT_B = _dmed_eig(sepB_eig, train_gis)
    gen_gap = dT_B - dH_B                                           # §3 anti-lookup gap

    # cos-overlap ΔSEP (the FORMER token) is now a REPORTED diagnostic (roles swapped, §A amendment).
    def _dcos(sep_grown):
        vals = [sep_grown[gi] - sep_fixed[gi] for gi in kept if gi in sep_grown]
        return float(np.median(vals)) if vals else 0.0

    cos_dH_B, cos_dH_C = _dcos(sepB), _dcos(sepC)
    eig_corr = dH_B                                                 # scored quantity == the eigvec-cut change

    return {"seed": int(seed), "sep_fixed": sep_fixed, "sepB_held": sepB, "sepC_held": sepC,
            "sepB_train": sepB_tr, "dH_A": dH_A, "dH_B": dH_B, "dH_C": dH_C, "dT_B": dT_B,
            "gen_gap": gen_gap, "eigvec_cut_corr_reported": eig_corr,
            "cos_overlap_dH_B_reported": cos_dH_B, "cos_overlap_dH_C_reported": cos_dH_C,
            "spawn_log": spawn_log, "N_trajectory": N_traj, "gate_report": gate_rep,
            "split": split_rep, "no_peek": peek_rep, "matched_dof": dof_rep, "genuine_collision": coll_rep,
            "n_scored_held": len(kept)}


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


def assert_frozen_constants():
    """§8/§10: the pinned constants are asserted against canon/engine at build time; any change is a
    disclosed amendment."""
    checks = {
        "tau_star_matches_gate": abs(TAU_STAR - cg.TAU_STAR) < 1e-12,
        "cooldown_engine": SPAWN_COOLDOWN == 200,
        "death_threshold_engine": DEATH_THRESHOLD == 0.01,
        "death_window_engine": DEATH_WINDOW == 200,
        "saturation_engine": SATURATION_THRESHOLD == 0.95,
        "sep_ordering": (0.0 < SEP_LO < COLL_TOL < SEP_HI < 1.0),
        "margins_positive": (MARGIN_WALL > 0 and MARGIN_PLACE > 0 and GEN_GAP_TOL > 0),
        "seeds_fresh": SEEDS == [101, 102, 103],
        "eigvec_tau_from_ds": EIGVEC_TAU_REC == ds.NPD_EIGVEC_TAU_REC,
    }
    checks["all_pass"] = all(checks.values())
    return checks


# ============================================================================
# RUNTIME PROJECTION (honest micro-bench × the frozen verdict grid)
# ============================================================================
def project_runtime():
    L = L_SMOKE
    _, _, N = build_lattice(L)
    S_mask = clamp_mask(N)
    g = base_graph(L, S_mask)
    init = np.zeros(N)
    t0 = time.time()
    settle_T0(N, g["bi"], g["bj"], g["kb"], g["S_idx"], np.zeros(len(g["S_idx"])), init, N_STEPS_SMOKE)
    sec_one = time.time() - t0
    sec_per_step_dof = sec_one / (N_STEPS_SMOKE * N)
    _, _, N_v = build_lattice(L_VERDICT)
    sec_settle_v = sec_per_step_dof * N_STEPS_VERDICT * N_v
    n_pairs = N_TRAIN_VERDICT + N_HELD_VERDICT
    # settles/seed: FIXED (n_pairs×2) + growth-detect (n_train×2) + B-score(held+train ×2) + C-score(held×2)
    #               + Arm-C ref settle (1) + eigvec (cheap, not a settle).
    settles_per_seed = 2 * (n_pairs + N_TRAIN_VERDICT + (n_pairs + N_TRAIN_VERDICT) + n_pairs) + 1
    total_settles = len(SEEDS) * settles_per_seed
    sec_total = total_settles * sec_settle_v
    return {"sec_settle_verdict": sec_settle_v, "N_verdict": int(N_v),
            "settles_per_seed": int(settles_per_seed), "total_settles": int(total_settles),
            "projected_total_hours": sec_total / 3600.0, "projected_total_minutes": sec_total / 60.0,
            "note": "MODERATE: dominated by per-pair T=0 clamped settles at L=16 (N=256); extrapolates ONE "
                    "tiny settle (structural, NOT a run)."}


# ============================================================================
# SMOKE — machinery + guards + pre-cert (FIRST) + all 4 tokens + held-out path (NOT a verdict)
# ============================================================================
def determinism_digest(seed=101, L=L_SMOKE):
    """sha256 of a tiny settle (float bytes; NOT python hash()) — identical across PYTHONHASHSEED proves
    seeded-rng-only.  The launch diffs this line under two PYTHONHASHSEED values."""
    _, _, N = build_lattice(L)
    S_mask = clamp_mask(N)
    g = base_graph(L, S_mask)
    init = np.random.default_rng(seed).uniform(-math.pi, math.pi, N)
    theta = settle_T0(N, g["bi"], g["bj"], g["kb"], g["S_idx"], np.zeros(len(g["S_idx"])), init, 120)
    return hashlib.sha256(np.round(theta, 6).astype(np.float64).tobytes()).hexdigest()[:16]


def smoke():
    t0 = time.time()
    ns = N_STEPS_SMOKE
    L, nb = L_SMOKE, NB_SIDE_SMOKE
    out = {"mode": "smoke", "prereg": PREREG, "arms": list(ARMS), "L": L, "nb_side": nb}
    print("=" * 100)
    print("GROWTH-VS-WALL [SMOKE] — pre-cert(FIRST) + colliding pairs + 3 arms(matched-DOF) + anti-smuggling "
          "+ all 4 tokens + held-out path (NOT a verdict)")
    print("=" * 100)

    # --- S0. frozen constants asserted against canon/engine ---
    print("\n[S0] FROZEN CONSTANTS asserted vs canon/engine (§8/§10):")
    fc = assert_frozen_constants()
    for k, v in fc.items():
        if k != "all_pass":
            print(f"    {k:28s} = {v}")
    out["s0_frozen_constants"] = fc
    print(f"    -> {'PASS' if fc['all_pass'] else 'CHECK'}")

    # --- S1. METRIC PRE-CERTIFICATION (HARD GATE, runs FIRST — the anti-PPL clause) ---
    print("\n[S1] METRIC PRE-CERTIFICATION (runs FIRST; both rulers detect a plant AND reject a null):")
    precert_pass, precert = precertify_metrics(L, nb, seed=101, verbose=True)
    out["s1_precert"] = precert

    # --- S2. colliding pairs construct + are GENUINELY collided (low sep on FIXED); collision-spawn
    #         separates a TRAIN pair (sanity) ---
    print("\n[S2] COLLIDING PAIRS build + are genuinely collided (sep_fixed ≤ COLL_TOL); collision-spawn "
          "separates a train pair:")
    _, _, N = build_lattice(L)
    S_mask = clamp_mask(N)
    pairs, _lab, _sup = build_pair_bank(L, nb, N_TRAIN_SMOKE, N_HELD_SMOKE, S_mask)
    gfix = base_graph(L, S_mask)
    sep_fixed_all = score_arm(gfix, pairs, None, 101, ns)
    med_fix = float(np.median(list(sep_fixed_all.values())))
    n_coll = int(np.sum(np.array(list(sep_fixed_all.values())) <= COLL_TOL))
    collided_ok = bool(med_fix <= COLL_TOL and n_coll >= max(1, len(pairs) // 2))
    print(f"    fixed sep: median={med_fix:.3f} (≤ COLL_TOL={COLL_TOL}), collided {n_coll}/{len(pairs)} "
          f"-> {'PASS' if collided_ok else 'CHECK'}")
    train_pairs = [p for p in pairs if p["split"] == "train"]
    gB, spawn_log, N_traj, gate_rep = grow_collision_spawn(L, S_mask, train_pairs, 101, ns)
    sane = None
    for s in spawn_log:
        gi = s["src_gi"]
        p = next(pp for pp in pairs if pp["gi"] == gi)
        sg, _ = settle_pair(gB, p, 101, ns)
        sane = {"gi": gi, "sep_fixed": sep_fixed_all[gi], "sep_grown": float(sg),
                "separates": bool(sg > sep_fixed_all[gi] + 1e-6)}
        break
    spawn_sane = bool(sane and sane["separates"])
    print(f"    train-pair collision-spawn sanity: {sane} -> {'PASS' if spawn_sane else 'CHECK'}")
    out["s2_collisions"] = {"median_fixed_sep": med_fix, "n_collided": n_coll, "n_pairs": len(pairs),
                            "collided_ok": collided_ok, "spawn_sanity": sane, "spawn_separates": spawn_sane,
                            "n_spawned": len(gB["spawned"]), "gate_report": gate_rep}

    # --- S3. UNIFORM arm builds at MATCHED DOF (asserted rel-err 0) ---
    print("\n[S3] UNIFORM arm builds at MATCHED DOF (|B.spawned|==|C.added|, edges + budget rel-err 0):")
    gC = grow_uniform(L, S_mask, len(gB["spawned"]), nb, 101, ns)
    dof_rep = assert_matched_dof(gB, gC)
    print(f"    nodes B={dof_rep['nodes_B']} C={dof_rep['nodes_C']} match={dof_rep['node_match']}; "
          f"added-DOF B={dof_rep['added_dof_B']} C={dof_rep['added_dof_C']} match={dof_rep['dof_match']}; "
          f"added-edges B={dof_rep['added_edges_B']} C={dof_rep['added_edges_C']} match={dof_rep['edge_match']}; "
          f"budget rel-err={dof_rep['budget_rel_err']:.1e} match={dof_rep['budget_match']} "
          f"-> {'PASS' if dof_rep['all_pass'] else 'CHECK'}")
    out["s3_matched_dof"] = dof_rep

    # --- S4. anti-smuggling: disjoint split, no-peek, genuine-collision, A0 wrong-support ---
    print("\n[S4] ANTI-SMUGGLING: disjoint split + no-peek + genuine-collision + A0 wrong-support control:")
    split_rep = assert_split_disjoint(pairs)
    peek_rep = assert_no_peek(spawn_log, pairs)
    coll_rep = assert_genuine_collision(pairs, sep_fixed_all)
    a0 = a0_wrong_support_control(L, S_mask, train_pairs, nb, 101, ns)
    smug_ok = bool(split_rep["index_disjoint"] and split_rep["identity_disjoint"]
                   and peek_rep["no_held_in_spawn"] and peek_rep["all_sources_train"]
                   and coll_rep["n_collided_kept"] >= 1 and a0["correct_beats_wrong"])
    print(f"    split disjoint: idx={split_rep['index_disjoint']} identity={split_rep['identity_disjoint']}")
    print(f"    no-peek: no_held={peek_rep['no_held_in_spawn']} all_train={peek_rep['all_sources_train']}")
    print(f"    genuine-collision: kept {coll_rep['n_collided_kept']}/{coll_rep['n_held']} held "
          f"(excluded {coll_rep['n_excluded']})")
    print(f"    A0 wrong-support: gain_correct={a0['gain_correct']:+.3f} > gain_wrong={a0['gain_wrong']:+.3f} "
          f"= {a0['correct_beats_wrong']}")
    print(f"    -> anti-smuggling: {'PASS' if smug_ok else 'CHECK'}")
    out["s4_anti_smuggling"] = {"split": split_rep, "no_peek": peek_rep, "genuine_collision": coll_rep,
                                "a0_wrong_support": a0, "all_pass": smug_ok}

    # --- S5. N-HOMEOSTAT: stable/runaway/collapse all reachable + real-loop stable-N (RUNAWAY gate) ---
    print("\n[S5] N-HOMEOSTAT regimes (all reachable) + real growth-loop stable-N (RUNAWAY gate):")
    reg_stable = n_homeostat_regime(b=1.0, d=1.0, P_dem=6)
    reg_runaway = n_homeostat_regime(b=5.0, d=1.0, P_dem=6, s_inf=0.5)
    reg_collapse = n_homeostat_regime(b=0.02, d=5.0, P_dem=6)
    N_MAX = N_MAX_FACTOR * (nb * nb)
    real = check_stable_N(N_traj, N, N + N_MAX)
    homeo_ok = bool(reg_stable["regime"] == "STABLE" and reg_runaway["regime"] == "RUNAWAY"
                    and reg_collapse["regime"] == "COLLAPSE")
    print(f"    synthetic regimes: STABLE={reg_stable['regime']}(N*={reg_stable['N_star']}) "
          f"RUNAWAY={reg_runaway['regime']} COLLAPSE={reg_collapse['regime']} "
          f"-> {'PASS' if homeo_ok else 'CHECK'}")
    print(f"    real loop: N {real['N_base']}->{real['N_final']} settled={real['settled']} "
          f"bounded={real['bounded']} stable={real['stable']}")
    out["s5_homeostat"] = {"stable": reg_stable, "runaway": reg_runaway, "collapse": reg_collapse,
                           "real_loop": real, "reachable_ok": homeo_ok}

    # --- S6. ALL 4 TOKENS fire on synthetics (both-way reachability) ---
    print("\n[S6] ALL 4 TOKENS (+VOID) fire on synthetics (both-way reachability):")
    t_break = adjudicate_growth(dH_B=0.20, dH_C=0.05, gen_gap=0.02, stable_N=True)
    t_dof = adjudicate_growth(dH_B=0.20, dH_C=0.19, gen_gap=0.02, stable_N=True)
    t_neut = adjudicate_growth(dH_B=0.01, dH_C=0.00, gen_gap=0.00, stable_N=True)
    t_run = adjudicate_growth(dH_B=0.20, dH_C=0.05, gen_gap=0.02, stable_N=False)
    t_void = adjudicate_growth(dH_B=0.20, dH_C=0.05, gen_gap=0.02, stable_N=True,
                               void_reasons=["precert_fail"])
    toks = {"BREAK": t_break["TOKEN"], "DOF": t_dof["TOKEN"], "NEUTRAL": t_neut["TOKEN"],
            "RUNAWAY": t_run["TOKEN"], "VOID": t_void["TOKEN"]}
    tok_ok = (t_break["TOKEN"] == "GROWTH-BREAKS-THE-WALL" and t_dof["TOKEN"] == "GROWTH-HELPS-BUT-DOF-ONLY"
              and t_neut["TOKEN"] == "GROWTH-DEPTH-NEUTRAL" and t_run["TOKEN"] == "RUNAWAY"
              and t_void["TOKEN"] == "VOID")
    for k, v in toks.items():
        print(f"    {k:8s} -> {v}")
    print(f"    -> all tokens fire: {'PASS' if tok_ok else 'FAIL'}")
    out["s6_tokens"] = {"tokens": toks, "pass": bool(tok_ok)}

    # --- S7. HELD-OUT SCORING PATH runs end-to-end (one seed, tiny) ---
    print("\n[S7] HELD-OUT SCORING PATH runs end-to-end (grow on train, freeze, score held; one seed):")
    res = run_scoring(L, nb, N_TRAIN_SMOKE, N_HELD_SMOKE, 101, ns)
    stable_real = check_stable_N(res["N_trajectory"], N, N + N_MAX)["stable"]   # RUNAWAY = N-homeostat (§6)
    adj = adjudicate_growth(res["dH_B"], res["dH_C"], res["gen_gap"], stable_real)
    path_ok = bool(isinstance(res["dH_B"], float) and res["n_scored_held"] >= 1
                   and res["matched_dof"]["all_pass"] and res["no_peek"]["no_held_in_spawn"])
    print(f"    ΔSEP_HELD: A={res['dH_A']:+.3f} B={res['dH_B']:+.3f} C={res['dH_C']:+.3f}  "
          f"GEN_GAP={res['gen_gap']:+.3f}  eigvec-cut-corr(reported)={res['eigvec_cut_corr_reported']:+.3f}")
    print(f"    scored-held={res['n_scored_held']} matched-DOF={res['matched_dof']['all_pass']} "
          f"no-peek={res['no_peek']['no_held_in_spawn']} stable-N={stable_real} "
          f"-> SMOKE token(illustrative)={adj['TOKEN']}")
    print(f"    -> held-out path runs: {'PASS' if path_ok else 'CHECK'}")
    out["s7_held_path"] = {"result_summary": {k: res[k] for k in
                           ("dH_A", "dH_B", "dH_C", "dT_B", "gen_gap", "eigvec_cut_corr_reported",
                            "n_scored_held")},
                           "illustrative_token": adj["TOKEN"], "matched_dof": res["matched_dof"],
                           "no_peek": res["no_peek"], "genuine_collision": res["genuine_collision"],
                           "gate_report": res["gate_report"], "N_trajectory": res["N_trajectory"],
                           "pass": path_ok}

    # --- S8. determinism digest (PYTHONHASHSEED-invariant) ---
    dig = determinism_digest()
    print(f"\n[S8] determinism_digest(sha256, seeded-rng-only, PYTHONHASHSEED-invariant) = {dig}")
    out["determinism_digest"] = dig

    # --- E. runtime projection ---
    print("\n[E] RUNTIME PROJECTION (micro-bench × frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    ~{proj['total_settles']} settles @ L={L_VERDICT} (N={proj['N_verdict']}) => "
          f"~{proj['projected_total_minutes']:.1f} min projected verdict runtime")
    print(f"    NOTE: {proj['note']}")

    # --- GATE self-check ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(fc["all_pass"] and precert_pass and collided_ok and spawn_sane
                      and dof_rep["all_pass"] and smug_ok and homeo_ok and tok_ok and path_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 100)
    print(f"SMOKE SUMMARY: frozen-const={fc['all_pass']} precert={precert_pass} collided={collided_ok} "
          f"spawn-separates={spawn_sane} matched-DOF={dof_rep['all_pass']} anti-smuggling={smug_ok} "
          f"homeostat={homeo_ok} 4-tokens={tok_ok} held-path={path_ok}  =>  "
          f"{'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed. DO NOT FIRE.")
    print("=" * 100)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "growth_differentiation_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid.  DO NOT FIRE from this agent.
# ============================================================================
def run_verdict():
    t0 = time.time()
    print("=" * 100)
    print("GROWTH-VS-WALL [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)
    L, nb = L_VERDICT, NB_SIDE_VERDICT
    ns = N_STEPS_VERDICT

    fc = assert_frozen_constants()
    precert_pass, precert = precertify_metrics(L, nb, seed=SEEDS[0], verbose=True)
    if not (fc["all_pass"] and precert_pass):
        sys.exit("VERDICT ABORTED (§4/§8): frozen-constant or metric pre-certification failed. NO rows.")

    _, _, N = build_lattice(L)
    per_seed = [run_scoring(L, nb, N_TRAIN_VERDICT, N_HELD_VERDICT, sd, ns) for sd in SEEDS]

    dH_B = float(np.median([r["dH_B"] for r in per_seed]))
    dH_C = float(np.median([r["dH_C"] for r in per_seed]))
    gen_gap = float(np.median([r["gen_gap"] for r in per_seed]))
    # RUNAWAY (§6) = the N-homeostat stable-N condition (check_stable_N), NOT the §7.3 grounding
    # certificate (grounding feeds birth/death; ungrounded nodes die, §7.4 — reported, not the token gate).
    stable = all(
        check_stable_N(r["N_trajectory"], N, N + N_MAX_FACTOR * nb * nb)["stable"] for r in per_seed)

    void = []
    if not all(r["matched_dof"]["all_pass"] for r in per_seed):
        void.append("matched_dof_fail")
    if not all(r["no_peek"]["no_held_in_spawn"] and r["no_peek"]["all_sources_train"] for r in per_seed):
        void.append("no_peek_fail")
    if not all(r["genuine_collision"]["n_collided_kept"] >= 1 for r in per_seed):
        void.append("no_genuine_collision")
    if not precert_pass:
        void.append("precert_fail")

    verdict = adjudicate_growth(dH_B, dH_C, gen_gap, stable, void_reasons=void or None)
    results = {"mode": "verdict", "frozen_constants": fc, "precert": precert, "per_seed": per_seed,
               "dH_B_median": dH_B, "dH_C_median": dH_C, "gen_gap_median": gen_gap, "stable_N": bool(stable),
               "VERDICT": verdict, "runtime_seconds": round(time.time() - t0, 1)}
    print("\n" + "=" * 100)
    print(f"GROWTH-VS-WALL VERDICT: {verdict['TOKEN']}  (ΔSEP_HELD B={dH_B:+.3f} C={dH_C:+.3f}, "
          f"B−C={dH_B-dH_C:+.3f}, GEN_GAP={gen_gap:+.3f}, stable-N={stable})")
    print("=" * 100)
    with open(os.path.join(_HERE, "growth_differentiation_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guards + pre-cert (fast); NOT verdict")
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
