"""
Task generators, physical phase encodings, and held-out evaluation splits for
Wave 6 Track 6C (`d411_delayed_temporal_credit` — Claim `LM-TEMPORAL-CREDIT`,
Rungs `TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`).

Core Philosophy:
  Pure physics, mathematics, and geometry — coupled U(1) oscillators discovering
  causal delayed credit via strictly forward-in-time bond-local eligibility and
  successor traces, with ZERO reverse-time traversal in any organism arm.

Tasks:
  - Task A (`TEMPORAL-2`, Single-Commit Distractor-Overwritten Delayed Credit):
      * K = 8 cue prototypes in T^6 (6 clamped sensory oscillators), mapped 2-to-1
        onto A = 4 actions (non-trivial many-to-one phase-space geometry; chance = 0.25).
      * Continuous sensory phase perturbations (sigma_in = 0.25 rad) with strictly
        disjoint train episodes and held-out test episodes (N_EVAL_A = 200).
      * t = 0: Commit slot (sensory cue x_0 -> settle -> commit action a_0).
      * t = 1..Delta-1: Random uniform distractor phase patterns in (-pi, pi]^6
        overwrite the fast oscillator phases via free relaxation (passive carry
        erasure explicitly measured via linear-probe decodability).
      * t = Delta: Neutral blank input + single scalar delayed outcome r in {-1, +1}
        depending ONLY on (x_0, a_0).
      * Supports delay ladder Delta in {2, 4, 6} (primary) and extended failure-
        boundary horizon probes Delta in {16, 32, 64}.

  - Task B (`TEMPORAL-3`, Two-Hop Composed Delayed Credit Without Reverse Traversal):
      * Hop 1 (t = 0): Cue x_0 in {0, 1, 2, 3} (noisy sensory phase pattern on
        channels 0..3 + Hop-1 slot signature [0, 0] on channels 4..5).
        Organism commits intermediate route u_1 in {0, 1, 2, 3}.
        World transitions deterministically to intermediate state:
          m_1 = (x_0 + u_1) mod 4  (Latin square: NO cue-blind u_1 beats 50% viability).
        ZERO immediate reward at Hop 1!
      * Gap 1 (t = 1..Delta_1): Random distractors overwrite fast oscillator phases.
      * Hop 2 (t = Delta_1 + 1): Organism observes (m_1, x_1) where x_1 in {0, 1}
        is a fresh Hop-2 cue (channels 0..2 encode m_1, channel 3 encodes x_1,
        channels 4..5 encode Hop-2 slot signature [pi, pi]). Cue x_0 is ABSENT!
        Organism commits final action a_2 in {0, 1, 2, 3}.
        ZERO immediate reward at Hop 2!
      * Gap 2 (t = Delta_1 + 2..Delta_1 + Delta_2 + 1): Random distractors overwrite
        fast oscillator phases (exactly Delta_2 distractor settles).
      * Outcome (t = Delta_1 + Delta_2 + 2): Neutral blank input + SINGLE scalar
        delayed consequence:
          r = +1 if (m_1 in {0, 1} AND a_2 == 2 * m_1 + x_1) else -1.
      * Chance joint accuracy = 0.50 * 0.25 = 0.125.
      * Hop-2-only ceiling (random Hop 1) = 0.500.
      * Optimal joint accuracy = 1.000.

Zero bare `assert` statements: all invariants use explicit `_require(cond, msg)`
raising `RuntimeError` so `python3` and `python3 -O` behave identically.
"""
from __future__ import annotations

import hashlib
import math
import numpy as np

# ---------------------------------------------------------------------------
# Frozen Physical Geometry Constants
# ---------------------------------------------------------------------------
N_IN = 6
N_HID = 12
N_OUT = 4
N_OSC = N_IN + N_HID + N_OUT  # 22 oscillators
N_FREE = N_HID + N_OUT        # 16 free oscillators
N_ACTIONS = 4                 # 4 discrete physical actions

# Action readout phase codes in {-pi/2, +pi/2}^4:
#   - Every action has identical distance to onsite anchor theta=0 (zero bias).
#   - Every pair (a, b) differs by pi on EXACTLY 2 oscillators (pairwise energy = 4.0).
#   - Every output oscillator is 100% permutation-symmetric.
ACTION_CODES = np.array([
    [+0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi],
    [-0.5 * math.pi, +0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi],
    [-0.5 * math.pi, -0.5 * math.pi, +0.5 * math.pi, -0.5 * math.pi],
    [-0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi, +0.5 * math.pi],
], dtype=np.float64)

BLANK_PHASE = np.zeros(N_IN, dtype=np.float64)

# Task A geometry: 8 prototypes (2 per action, many-to-one nonlinear mapping)
TASK_A_N_CUES = 8
TASK_A_SIGMA_IN = 0.25
TASK_A_CUE_TO_ACTION = np.array([0, 1, 2, 3, 0, 1, 2, 3], dtype=np.int64)

# Task B geometry: 4 Hop-1 cues x 4 intermediate states x 2 Hop-2 cues
TASK_B_N_X0 = 4
TASK_B_N_M1 = 4
TASK_B_N_X1 = 2
TASK_B_SIGMA_IN = 0.20

# Hop-1 and Hop-2 slot signatures on input channels 4..5 (antipodal / orthogonal in phasor space)
HOP1_SIG = np.array([0.0, 0.0], dtype=np.float64)
HOP2_SIG = np.array([math.pi, math.pi], dtype=np.float64)

# Default Task B distractor gaps (Delta_1 = 4, Delta_2 = 4)
TASK_B_DELTA1 = 4
TASK_B_DELTA2 = 4


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"INVARIANT_VIOLATION: {msg}")


def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def wrap_angle(x: np.ndarray) -> np.ndarray:
    return (x + math.pi) % (2.0 * math.pi) - math.pi


def verify_action_code_geometry() -> dict:
    """Verify exact simplex symmetry and zero anchor bias of ACTION_CODES."""
    _require(ACTION_CODES.shape == (N_ACTIONS, N_OUT), "ACTION_CODES shape mismatch")
    anchor_dists = np.sum(1.0 - np.cos(ACTION_CODES), axis=1)
    max_anchor_dev = float(np.max(np.abs(anchor_dists - 4.0)))
    _require(max_anchor_dev < 1e-12, f"Non-uniform anchor distance: {anchor_dists}")
    pair_dists = []
    for a in range(N_ACTIONS):
        for b in range(a + 1, N_ACTIONS):
            d = float(np.sum(1.0 - np.cos(ACTION_CODES[a] - ACTION_CODES[b])))
            pair_dists.append(d)
    min_pair = min(pair_dists)
    max_pair = max(pair_dists)
    _require(abs(min_pair - 4.0) < 1e-12 and abs(max_pair - 4.0) < 1e-12,
             f"Non-equidistant action codes: {pair_dists}")
    return {
        "n_actions": N_ACTIONS,
        "anchor_dist": 4.0,
        "max_anchor_dev": max_anchor_dev,
        "pairwise_dist": 4.0,
        "min_pairwise_dist": min_pair,
        "max_pairwise_dist": max_pair,
    }


def make_task_a_prototypes(seed: int) -> np.ndarray:
    """
    Generate K = 8 well-separated phase prototypes in (-pi, pi]^6 for Task A,
    deterministically per seed. Prototypes for the same action (c and c+4) are
    placed in distinct regions of T^6 (minimum pairwise chordal separation enforced)
    so a single linear cue-to-action hyperplane cannot collapse pairs trivially.
    """
    rng = np.random.default_rng(seed * 10007 + 17)
    # Use a deterministic max-min separation construction on T^6
    # Start from structured Hadamard-like vertices plus seed-specific orthogonal rotation
    base = np.array([
        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        [0.0, math.pi, 0.0, math.pi, 0.0, math.pi],
        [0.0, 0.0, math.pi, math.pi, 0.0, 0.0],
        [0.0, math.pi, math.pi, 0.0, 0.0, math.pi],
        [math.pi, math.pi, 0.0, 0.0, math.pi, 0.0],
        [math.pi, 0.0, 0.0, math.pi, math.pi, math.pi],
        [math.pi, math.pi, math.pi, math.pi, math.pi, 0.0],
        [math.pi, 0.0, math.pi, 0.0, math.pi, math.pi],
    ], dtype=np.float64)
    # Apply seed-specific random per-channel phase offset and cue permutation
    # (preserving exact pairwise angular geometry while ensuring fresh orientation per seed)
    offsets = rng.uniform(-math.pi, math.pi, size=(1, N_IN))
    perm = rng.permutation(TASK_A_N_CUES)
    protos = wrap_angle(base[perm] + offsets)
    # Verify minimum pairwise distance on T^6
    dmin = 1e9
    for i in range(TASK_A_N_CUES):
        for j in range(i + 1, TASK_A_N_CUES):
            d = float(np.sum(1.0 - np.cos(protos[i] - protos[j])))
            if d < dmin:
                dmin = d
    _require(dmin >= 3.9, f"Task A prototypes too close: dmin={dmin}")
    return protos


def generate_task_a_dataset(
    seed: int,
    delta: int,
    n_train: int,
    n_eval: int,
    sigma_in: float = TASK_A_SIGMA_IN,
) -> dict:
    """
    Generate strictly disjoint train and held-out episode tensors for Task A.
    Each episode has:
      - cue_id: int in {0..7}
      - target_action: int in {0..3}
      - cue_phase: (N_IN,) noisy sensory phase pattern
      - distractors: (max(delta - 1, 0), N_IN) uniform random distractor phases
    """
    _require(delta >= 0, f"delta must be >= 0, got {delta}")
    protos = make_task_a_prototypes(seed)
    n_dist = max(delta - 1, 0)

    # Strictly disjoint RNG streams for train vs held-out eval
    rng_tr = np.random.default_rng(seed * 100003 + delta * 997 + 101)
    rng_ev = np.random.default_rng(seed * 100003 + delta * 997 + 202)

    def _sample_split(rng: np.random.Generator, n_ep: int) -> dict:
        # Balanced stratified cycling + shuffling so every cue appears equally often
        reps = (n_ep + TASK_A_N_CUES - 1) // TASK_A_N_CUES
        cue_ids = np.tile(np.arange(TASK_A_N_CUES, dtype=np.int64), reps)[:n_ep]
        rng.shuffle(cue_ids)
        targets = TASK_A_CUE_TO_ACTION[cue_ids].copy()
        noise = rng.normal(0.0, sigma_in, size=(n_ep, N_IN))
        cue_phases = wrap_angle(protos[cue_ids] + noise)
        if n_dist > 0:
            distractors = rng.uniform(-math.pi, math.pi, size=(n_ep, n_dist, N_IN))
        else:
            distractors = np.empty((n_ep, 0, N_IN), dtype=np.float64)
        return {
            "cue_ids": cue_ids,
            "targets": targets,
            "cue_phases": cue_phases,
            "distractors": distractors,
        }

    train = _sample_split(rng_tr, n_train)
    heldout = _sample_split(rng_ev, n_eval)

    # Verify full train/heldout sensory disjointness across all held-out episodes
    # (disjoint continuous Gaussian noise streams guarantee zero exact collisions)
    min_l_inf = float(
        np.min(
            np.max(
                np.abs(heldout["cue_phases"][:, None, :] - train["cue_phases"][None, :, :]),
                axis=2,
            )
        )
    )
    _require(min_l_inf > 1e-6, f"Train and held-out cue patterns collided: min_l_inf={min_l_inf}")

    return {
        "seed": int(seed),
        "delta": int(delta),
        "prototypes": protos,
        "train": train,
        "heldout": heldout,
    }


def make_task_b_codebooks(seed: int) -> dict:
    """
    Generate orthogonal-subspace physical sensory phase encodings for Task B (2-hop):
      - Hop-1 input (t = 0): channels 0..3 encode x_0 in {0..3}, channels 4..5 = HOP1_SIG [0, 0].
      - Hop-2 input (t = Delta_1 + 1): channels 0..2 encode intermediate state m_1 in {0..3},
        channel 3 encodes Hop-2 cue x_1 in {0, 1}, channels 4..5 = HOP2_SIG [pi, pi].

    Crucially, in the 12-dim boundary phasor z = [cos(theta_in), sin(theta_in)] / sqrt(6):
      * Channels 4..5 give [+1, +1] for Hop 1 and [-1, -1] for Hop 2.
      * The 4 prototypes for m_1 in {0, 1, 2, 3} on channels 0..2 are exact Walsh-Hadamard
        corners so ANY function of m_1 (such as viable {0,1} vs trap {2,3}) is cleanly
        linearly separable in sensory phasor space z WITHOUT any oracle state IDs!
    """
    rng = np.random.default_rng(seed * 20011 + 31)

    # 4 well-separated corners in T^4 for x_0
    x0_base = np.array([
        [0.0, 0.0, 0.0, 0.0],
        [0.0, math.pi, 0.0, math.pi],
        [math.pi, 0.0, math.pi, 0.0],
        [math.pi, math.pi, 0.0, 0.0],
    ], dtype=np.float64)
    x0_off = rng.uniform(-math.pi, math.pi, size=(1, 4))
    x0_perm = rng.permutation(TASK_B_N_X0)
    x0_protos = wrap_angle(x0_base[x0_perm] + x0_off)

    # 4 exact regular-tetrahedron corners in {0, pi}^3 for intermediate state m_1 in {0..3}
    # Pairwise Hamming distance = 2 on all 6 pairs!
    m1_base = np.array([
        [0.0, 0.0, 0.0],
        [0.0, math.pi, math.pi],
        [math.pi, 0.0, math.pi],
        [math.pi, math.pi, 0.0],
    ], dtype=np.float64)
    m1_off = rng.uniform(-math.pi, math.pi, size=(1, 3))
    m1_perm = rng.permutation(TASK_B_N_M1)
    m1_protos = wrap_angle(m1_base[m1_perm] + m1_off)

    # Hop-2 cue x_1 in {0, 1}: antipodal phases on channel 3
    x1_off = float(rng.uniform(-math.pi, math.pi))
    x1_protos = wrap_angle(np.array([x1_off, x1_off + math.pi], dtype=np.float64))

    # Full 6-channel prototypes for Hop 1 (4, 6) and Hop 2 (4, 2, 6)
    hop1_protos = np.zeros((TASK_B_N_X0, N_IN), dtype=np.float64)
    hop1_protos[:, :4] = x0_protos
    hop1_protos[:, 4:] = HOP1_SIG

    hop2_protos = np.zeros((TASK_B_N_M1, TASK_B_N_X1, N_IN), dtype=np.float64)
    for m1 in range(TASK_B_N_M1):
        for x1 in range(TASK_B_N_X1):
            hop2_protos[m1, x1, :3] = m1_protos[m1]
            hop2_protos[m1, x1, 3] = x1_protos[x1]
            hop2_protos[m1, x1, 4:] = HOP2_SIG

    # Seed-specific Latin-square transition table T(x_0, u_1) -> m_1 in {0..3}:
    # Ensures every u_1 leads to viable states for exactly 2/4 cues and trap states for 2/4 cues!
    row_perm = rng.permutation(TASK_B_N_X0)
    col_perm = rng.permutation(N_ACTIONS)
    transition_table = np.zeros((TASK_B_N_X0, N_ACTIONS), dtype=np.int64)
    for x0 in range(TASK_B_N_X0):
        for u1 in range(N_ACTIONS):
            transition_table[x0, u1] = (int(row_perm[x0]) + int(col_perm[u1])) % TASK_B_N_M1

    # Verify Latin-square property (each row and each column is a permutation of {0..3})
    for r in range(TASK_B_N_X0):
        _require(set(transition_table[r].tolist()) == {0, 1, 2, 3}, "Transition row not Latin")
    for c in range(N_ACTIONS):
        _require(set(transition_table[:, c].tolist()) == {0, 1, 2, 3}, "Transition col not Latin")

    # Hop-2 optimal action map for viable m_1 in {0, 1} and x_1 in {0, 1}
    act_perm = rng.permutation(N_ACTIONS)
    hop2_targets = np.full((TASK_B_N_M1, TASK_B_N_X1), -1, dtype=np.int64)
    hop2_targets[0, 0] = int(act_perm[0])
    hop2_targets[0, 1] = int(act_perm[1])
    hop2_targets[1, 0] = int(act_perm[2])
    hop2_targets[1, 1] = int(act_perm[3])
    # m_1 in {2, 3} are barren/trap states (target = -1 -> reward = -1 for all a_2)

    return {
        "hop1_protos": hop1_protos,
        "hop2_protos": hop2_protos,
        "transition_table": transition_table,
        "hop2_targets": hop2_targets,
    }


def generate_task_b_dataset(
    seed: int,
    n_train: int,
    n_eval: int,
    delta1: int = TASK_B_DELTA1,
    delta2: int = TASK_B_DELTA2,
    sigma_in: float = TASK_B_SIGMA_IN,
) -> dict:
    """
    Generate strictly disjoint train and held-out episodes for Task B (2-hop).
    Note: Because m_1 = transition_table[x_0, u_1] depends causally on the organism's
    own Hop-1 action u_1, we pre-generate the continuous sensory noise vectors
    hop2_noise (n_ep, N_IN) so every arm experiences identical sensory noise realizations
    at Hop 2 regardless of which m_1 it routes into!
    """
    _require(delta1 >= 1 and delta2 >= 1, f"delta1={delta1}, delta2={delta2} must be >= 1")
    cb = make_task_b_codebooks(seed)

    rng_tr = np.random.default_rng(seed * 200003 + delta1 * 97 + delta2 * 13 + 303)
    rng_ev = np.random.default_rng(seed * 200003 + delta1 * 97 + delta2 * 13 + 404)

    def _sample_split(rng: np.random.Generator, n_ep: int) -> dict:
        n_pairs = TASK_B_N_X0 * TASK_B_N_X1  # 8 balanced (x0, x1) pairs
        reps = (n_ep + n_pairs - 1) // n_pairs
        pair_ids = np.tile(np.arange(n_pairs, dtype=np.int64), reps)[:n_ep]
        rng.shuffle(pair_ids)
        x0 = pair_ids // TASK_B_N_X1
        x1 = pair_ids % TASK_B_N_X1
        # Keep slot signature channels 4..5 clean (zero noise on slot channel, noise on content 0..3)
        noise1 = np.zeros((n_ep, N_IN), dtype=np.float64)
        noise1[:, :4] = rng.normal(0.0, sigma_in, size=(n_ep, 4))
        hop1_phases = wrap_angle(cb["hop1_protos"][x0] + noise1)

        noise2 = np.zeros((n_ep, N_IN), dtype=np.float64)
        noise2[:, :4] = rng.normal(0.0, sigma_in, size=(n_ep, 4))

        dist1 = rng.uniform(-math.pi, math.pi, size=(n_ep, delta1, N_IN))
        dist2 = rng.uniform(-math.pi, math.pi, size=(n_ep, delta2, N_IN))
        return {
            "x0": x0,
            "x1": x1,
            "hop1_phases": hop1_phases,
            "hop2_noise": noise2,
            "dist1": dist1,
            "dist2": dist2,
        }

    return {
        "seed": int(seed),
        "delta1": int(delta1),
        "delta2": int(delta2),
        "codebooks": cb,
        "train": _sample_split(rng_tr, n_train),
        "heldout": _sample_split(rng_ev, n_eval),
    }
