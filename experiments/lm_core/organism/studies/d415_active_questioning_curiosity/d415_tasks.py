"""
Stage 2B (`d415_active_questioning_curiosity`):
Self-Contained Algebraic Structures (`E_- = 2^{1+4}_-`, `E_+ = 2^{1+4}_+`),
Balanced HiGHS MILP 1-Hop Splits, Active-Questioning Dish Episodes (Part A: Selective Probe
Discrimination & Act-vs-Probe Phase Boundary; Part B: Spinor vs. Quotient Hidden-Polarity
Commutator/Double-Cover Questioning; Part C: Multi-Step Noisy-Embedding Probe Horizon),
and Deterministic Cayley-Graph Planning Targets.

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)` raising `RuntimeError`, active under `-O`).
  - Strict 1-thread env vars pinned before heavy imports where applicable.
  - All task generators are purely deterministic given explicit `np.random.default_rng` seeds.
"""
from __future__ import annotations

import collections
import hashlib
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

# Generating sets (strictly non-identity elements; K = 4 minimal generators of E_-, E_+)
PLANNING_GENERATORS: dict[str, tuple[int, ...]] = {
    "E_minus": (1, 2, 4, 8),
    "E_plus":  (1, 2, 4, 8),
}

# Part A episode parameters (Selective Probe Discrimination + Act-vs-Probe Phase Boundary)
PART_A_N_EPISODES = 200
PART_A_K_PROBES = 6          # 4 uninformative + 1 coset-informative + 1 antipodal-maximal
PART_A_PLAN_DEPTH = 2        # exact depth d=2 on K=4 generators (16 words)
PART_A_NOISE_ETA = 0.85      # bounded spherical readout noise on unit sphere S^{15} (0.707 < eta < 1.0)
PART_A_HIGH_REGIME = {"R": 1.0, "L": 3.0, "c_probe": 0.40, "p0": 0.50}  # (1-p0)(R+L)=2.00 > 0.40 -> PROBE
PART_A_LOW_REGIME  = {"R": 1.0, "L": 0.2, "c_probe": 0.80, "p0": 0.50}  # (1-p0)(R+L)=0.60 < 0.80 -> ACT

# Part B episode parameters (Spinor vs. Quotient Hidden-Polarity Questioning on E_- and E_+)
PART_B_N_EPISODES = 200
PART_B_K_PROBES = 6          # 4 commuting (uninformative) + 2 anticommuting (z-flip polarity) probes
PART_B_PLAN_DEPTH = 2        # depth d=2 physical bidirectional E_plan to reach identified nutrient
PART_B_NOISE_ETA = 0.85      # bounded spherical readout noise on unit sphere S^{15}
PART_B_REGIME = {"R": 1.0, "L": 3.0, "c_probe": 0.40, "p0": 0.50}

# Part C diagnostic parameters (Multi-Step Noisy-Embedding Probe Horizon: eta + L * eps < Delta / 2)
PART_C_DEPTHS = (1, 2, 3, 4)
PART_C_ETA_GRID = (0.0, 0.15, 0.30, 0.50, 0.70, 0.85, 0.95, 1.00, 1.05, 1.25, 1.60, 2.20)
PART_C_N_TRIALS = 120


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# =============================================================================
# Order-32 Extraspecial Pair: E_+ = 2^{1+4}_+ and E_- = 2^{1+4}_-
# =============================================================================

def _make_d4_table() -> tuple[np.ndarray, int]:
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_q8_table() -> tuple[np.ndarray, int]:
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((2 if (f1 == 1 and f2 == 1) else 0) + (-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_central_product(
    T1: np.ndarray, z1: int, T2: np.ndarray, z2: int,
) -> tuple[np.ndarray, int, list[tuple[int, int]]]:
    _require(T1.shape == (8, 8) and T2.shape == (8, 8), "Expected 8x8 factor tables")
    reps1 = [0, 1, 4, 5]
    reps2 = [0, 1, 4, 5]
    elem_to_pair: list[tuple[int, int]] = []
    pair_to_elem: dict[tuple[int, int], int] = {}
    for s in range(2):
        for i1, r1 in enumerate(reps1):
            a1 = int(T1[z1, r1]) if s == 1 else r1
            for i2, r2 in enumerate(reps2):
                idx = s * 16 + i1 * 4 + i2
                elem_to_pair.append((a1, r2))
                pair_to_elem[(a1, r2)] = idx
                pair_to_elem[(int(T1[z1, a1]), int(T2[z2, r2]))] = idx
    _require(len(elem_to_pair) == 32 and len(pair_to_elem) == 64, "Central product size mismatch")
    T = np.zeros((32, 32), dtype=np.int64)
    for g in range(32):
        a1, a2 = elem_to_pair[g]
        for h in range(32):
            b1, b2 = elem_to_pair[h]
            T[g, h] = pair_to_elem[(int(T1[a1, b1]), int(T2[a2, b2]))]
    z_idx = 16
    _require(int(T[z_idx, 0]) == z_idx and int(T[z_idx, z_idx]) == 0, "Invalid z in central product")
    for y in range(32):
        _require(int(T[z_idx, y]) == (y ^ 16), "Central involution XOR indexing violated")
    return T, z_idx, elem_to_pair


def _d4_rep_o2(x: int) -> np.ndarray:
    f, k = x // 4, x % 4
    a = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=np.float64)
    b = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.float64)
    M = np.eye(2, dtype=np.float64)
    for _ in range(k):
        M = M @ a
    if f == 1:
        M = b @ M
    return M


def _q8_rep_su2(x: int) -> np.ndarray:
    f, k = x // 4, x % 4
    im = np.array([[1j, 0.0], [0.0, -1j]], dtype=np.complex128)
    jm = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.complex128)
    M = np.eye(2, dtype=np.complex128)
    for _ in range(k):
        M = M @ im
    if f == 1:
        M = jm @ M
    return M


def verify_extraspecial32_algebra(
    T: np.ndarray,
    group_name: str,
    elem_to_pair: list[tuple[int, int]],
    expected_fs: float,
    expected_order2: int,
    expected_order4: int,
) -> dict:
    N = T.shape[0]
    _require(N == 32 and T.shape == (32, 32), f"Bad shape for {group_name}")
    _require(bool(np.all(T[0, :] == np.arange(N)) and np.all(T[:, 0] == np.arange(N))), "Identity axiom failed")
    for i in range(N):
        _require(set(T[i, :].tolist()) == set(range(N)) and set(T[:, i].tolist()) == set(range(N)), "Latin axiom failed")
    for a in range(N):
        for b in range(N):
            ab = int(T[a, b])
            for c in range(N):
                _require(int(T[ab, c]) == int(T[a, int(T[b, c])]), "Associativity failed")

    inv = np.array([int(np.where(T[g] == 0)[0][0]) for g in range(N)], dtype=np.int64)
    center = [z for z in range(N) if bool(np.all(T[z, :] == T[:, z]))]
    _require(center == [0, 16], f"Expected center [0,16], got {center}")
    z_idx = 16
    comms = sorted({int(T[T[a, b], inv[T[b, a]]]) for a in range(N) for b in range(N)})
    _require(comms == [0, 16], f"Expected G'=[0,16], got {comms}")

    orders: dict[int, int] = {}
    for g in range(N):
        cur, k = g, 1
        while cur != 0:
            cur = int(T[cur, g])
            k += 1
        orders[k] = orders.get(k, 0) + 1
    _require(orders == {1: 1, 2: expected_order2, 4: expected_order4}, f"Unexpected orders: {orders}")

    rho4 = np.zeros((N, 4, 4), dtype=np.complex128)
    for g, (a1, a2) in enumerate(elem_to_pair):
        rho4[g] = (
            np.kron(_d4_rep_o2(a1), _d4_rep_o2(a2))
            if group_name == "E_plus"
            else np.kron(_q8_rep_su2(a1), _d4_rep_o2(a2))
        )
    for g in range(N):
        _require(bool(np.allclose(rho4[g].conj().T @ rho4[g], np.eye(4), atol=1e-12)), "rho4 non-unitary")
        for h in range(N):
            _require(bool(np.allclose(rho4[g] @ rho4[h], rho4[int(T[g, h])], atol=1e-12)), "rho4 non-hom")
    _require(bool(np.allclose(rho4[z_idx], -np.eye(4), atol=1e-12)), "rho4(z) != -I")
    chi = np.array([np.trace(rho4[g]) for g in range(N)], dtype=np.complex128)
    _require(abs(float(np.mean(np.abs(chi) ** 2)) - 1.0) < 1e-12, "rho4 not irreducible")
    fs_val = float(np.real(np.mean([chi[int(T[g, g])] for g in range(N)])))
    _require(abs(fs_val - expected_fs) < 1e-12, f"Expected FS={expected_fs}, got {fs_val}")

    return {
        "group": group_name,
        "order": N,
        "center": center,
        "z_idx": z_idx,
        "element_orders": orders,
        "frobenius_schur_indicator": round(fs_val, 6),
        "faithful_embeddings": {"Sp2": bool(group_name == "E_minus"), "SO4": bool(group_name == "E_plus")},
        "table_sha256": hashlib.sha256(T.tobytes()).hexdigest(),
    }


def make_e_plus_table() -> tuple[np.ndarray, dict]:
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Td4, zd4, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_plus", e2p, expected_fs=+1.0, expected_order2=19, expected_order4=12)
    return T, meta


def make_e_minus_table() -> tuple[np.ndarray, dict]:
    Tq8, zq8 = _make_q8_table()
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Tq8, zq8, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_minus", e2p, expected_fs=-1.0, expected_order2=11, expected_order4=20)
    return T, meta


def group_z_idx(group_name: str) -> int:
    _require(group_name in ("E_plus", "E_minus"), f"Unknown group: {group_name}")
    return 16


def group_inverses(T: np.ndarray) -> np.ndarray:
    N = T.shape[0]
    inv = np.array([int(np.where(T[g] == 0)[0][0]) for g in range(N)], dtype=np.int64)
    for g in range(N):
        _require(int(T[g, inv[g]]) == 0 and int(T[inv[g], g]) == 0, "Inverse check failed")
    return inv


def encode_mask_hex(mask: np.ndarray) -> str:
    flat = np.asarray(mask, dtype=bool).reshape(-1)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    width = (len(flat) + 3) // 4
    return f"{val:0{width}x}"


# =============================================================================
# Balanced HiGHS MILP 1-Hop Split Solver (Order 32, k = 12 held-out / 20 held-in)
# =============================================================================

def _solve_balanced_split_milp(
    table: np.ndarray,
    rng: np.random.Generator,
    k_per_row: int = 12,
    exact_rev_nc: int = 160,
    z_idx: int = 16,
    exact_cxc: int = 2,
) -> np.ndarray:
    N = table.shape[0]
    nv = N * N
    total_held = N * k_per_row
    noncomm = (table != table.T)
    center = {0, z_idx}

    rows: list[int] = []
    cols: list[int] = []
    data: list[float] = []
    lb: list[float] = []
    ub: list[float] = []
    r_idx = 0

    def add_con(idxs: list[int], lo: float, hi: float) -> None:
        nonlocal r_idx
        for i in idxs:
            rows.append(r_idx)
            cols.append(i)
            data.append(1.0)
        lb.append(float(lo))
        ub.append(float(hi))
        r_idx += 1

    for r in range(N):
        add_con([r * N + c for c in range(N)], k_per_row, k_per_row)
    for c in range(N):
        add_con([r * N + c for r in range(N)], k_per_row, k_per_row)
    for y in range(N):
        add_con([r * N + c for r in range(N) for c in range(N) if int(table[r, c]) == y], k_per_row, k_per_row)

    nc_pairs = [(a, b) for a in range(N) for b in range(a + 1, N) if noncomm[a, b]]
    nc_cells = []
    for a, b in nc_pairs:
        add_con([a * N + b, b * N + a], 0, 1)
        nc_cells.extend([a * N + b, b * N + a])
    add_con(nc_cells, exact_rev_nc, exact_rev_nc)

    cxc_cells = [r * N + c for r in (0, z_idx) for c in (0, z_idx)]
    add_con(cxc_cells, exact_cxc, exact_cxc)

    A = csc_matrix((data, (rows, cols)), shape=(r_idx, nv))
    c_obj = rng.standard_normal(nv)
    res = milp(
        c=c_obj,
        integrality=np.ones(nv, dtype=np.int64),
        bounds=Bounds(0.0, 1.0),
        constraints=LinearConstraint(A, lb, ub),
        options={"mip_rel_gap": 0.80, "time_limit": 15.0},
    )
    _require(bool(res.success), f"MILP failed: {res.message}")
    held = np.round(res.x).astype(bool).reshape(N, N)

    _require(int(np.sum(held)) == total_held, "Total held mismatch")
    _require(bool(np.all(np.sum(held, axis=1) == k_per_row)), "Row balance mismatch")
    _require(bool(np.all(np.sum(held, axis=0) == k_per_row)), "Col balance mismatch")
    for y in range(N):
        _require(int(np.sum(held & (table == y))) == k_per_row, f"Class {y} balance mismatch")
    _require(not bool(np.any(held & held.T & noncomm)), "Both orientations of NC pair held out")
    _require(int(np.sum(held & noncomm)) == exact_rev_nc, "rev_nc count mismatch")
    got_cxc = sum(1 for r in center for c in center if held[r, c])
    _require(got_cxc == exact_cxc, "cxc count mismatch")
    return held


def make_task_split(table: np.ndarray, group_name: str, seed: int) -> dict:
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261128, 41500, g_tag, int(seed)])
    mask = _solve_balanced_split_milp(table, rng, k_per_row=12, exact_rev_nc=160, z_idx=16, exact_cxc=2)
    tr = np.argwhere(~mask).astype(np.int64)
    ho = np.argwhere(mask).astype(np.int64)
    return {
        "group_name": group_name,
        "group_order": int(table.shape[0]),
        "mask": mask,
        "mask_hex": encode_mask_hex(mask),
        "train_pairs": tr,
        "heldout_pairs": ho,
    }


# =============================================================================
# Reachability Helper for Exact-Depth Physical Planning Targets
# =============================================================================

def reachable_at_depth(table: np.ndarray, gens: tuple[int, ...], d: int) -> dict[int, list[int]]:
    """Return for each start state x the sorted list of states reachable in EXACTLY d steps via gens."""
    N = table.shape[0]
    out: dict[int, list[int]] = {}
    for x in range(N):
        cur = {x}
        for _ in range(d):
            nxt: set[int] = set()
            for s in cur:
                for g in gens:
                    nxt.add(int(table[s, g]))
            cur = nxt
        out[x] = sorted(cur)
    return out


# =============================================================================
# Part A Episodes: Spatial / Relational Ambiguity + Selective Probe Discrimination
# =============================================================================

def make_part_a_episodes(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_episodes: int = PART_A_N_EPISODES,
    plan_depth: int = PART_A_PLAN_DEPTH,
) -> dict:
    """
    Generate `n_episodes` hidden-hypothesis geometric dish episodes on `G` (`E_-` or `E_+`):
      - Each episode starts at `x_0 in G` with two competing hidden world-hypotheses `H_1, H_2`
        (equal prior `p_0 = 0.50`, `true_hyp in {0, 1}` balanced 50/50 and shuffled).
      - Candidate goal states `(G_1, G_2)` are distinct states reachable from `x_0` in EXACTLY
        `plan_depth` generator steps (`G_1 != G_2`, and `G_2 != z * G_1` so Part A tests spatial/relational
        goal ambiguity rather than solely central polarity).
      - Available probe actions `A_probe` (`K = 6`, randomly permuted per episode so slot index leaks nothing!):
          * 4 UNINFORMATIVE probes: `op_1[a] == op_2[a]` (identical post-probe state under H_1 and H_2, Q(a) = 0).
          * 1 COSET-INFORMATIVE probe: `op_2[a] = c * op_1[a]` with `c not in {0, z}` (distinct cosets,
            orthogonal on sphere -> intermediate Q(a) ≈ 2*n_ch = 4.0).
          * 1 ANTIPODAL-MAXIMAL probe: `op_2[a] = z * op_1[a]` (antipodal pair on faithful spinor ->
            sphere-maximal Q(a) ≈ 4*n_ch = 8.0, directly testing `max_divergence_maximizes_margin`!).
      - Also records pre-drawn unit noise directions `noise_dirs` (shape `(n_episodes, D=16)`) so
        `Curiosity_Probe`, `Random_Probe`, `Act_vs_Probe_Gate`, and `Blind_Act` are evaluated on
        paired common random numbers per episode!
    """
    N = table.shape[0]
    z_idx = group_z_idx(group_name)
    gens = PLANNING_GENERATORS[group_name]
    reach = reachable_at_depth(table, gens, plan_depth)
    non_central = [g for g in range(N) if g not in (0, z_idx)]
    non_id = [g for g in range(1, N)]

    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261128, 41510, g_tag, int(seed)])

    # Exact 50/50 balanced true_hyp per seed
    true_hyps = np.array([0] * (n_episodes // 2) + [1] * (n_episodes - n_episodes // 2), dtype=np.int64)
    rng.shuffle(true_hyps)

    x0 = np.empty(n_episodes, dtype=np.int64)
    goal_1 = np.empty(n_episodes, dtype=np.int64)
    goal_2 = np.empty(n_episodes, dtype=np.int64)
    op_1 = np.empty((n_episodes, PART_A_K_PROBES), dtype=np.int64)
    op_2 = np.empty((n_episodes, PART_A_K_PROBES), dtype=np.int64)
    probe_kind = np.empty((n_episodes, PART_A_K_PROBES), dtype=np.int64)  # 0=uninf, 1=coset, 2=antipodal
    y_1 = np.empty((n_episodes, PART_A_K_PROBES), dtype=np.int64)
    y_2 = np.empty((n_episodes, PART_A_K_PROBES), dtype=np.int64)

    for ep in range(n_episodes):
        s0 = int(rng.integers(0, N))
        x0[ep] = s0
        cands = reach[s0]
        _require(len(cands) >= 4, f"Too few reachable states from {s0} at depth {plan_depth}")
        g1 = int(cands[int(rng.integers(0, len(cands)))])
        g2_pool = [g for g in cands if g != g1 and g != int(table[z_idx, g1])]
        _require(len(g2_pool) >= 1, f"No non-antipodal distinct goal for s0={s0}, g1={g1}")
        g2 = int(g2_pool[int(rng.integers(0, len(g2_pool)))])
        goal_1[ep] = g1
        goal_2[ep] = g2

        # Draw 6 distinct base operators from non-identity elements
        base_ops = rng.choice(non_id, size=PART_A_K_PROBES, replace=False)
        a1 = base_ops.copy()
        a2 = base_ops.copy()
        kinds = np.array([0, 0, 0, 0, 1, 2], dtype=np.int64)

        # Slot 4: coset-informative shift c not in {0, z}
        c_shift = int(non_central[int(rng.integers(0, len(non_central)))])
        a2[4] = int(table[c_shift, a1[4]])
        _require(a2[4] != a1[4] and a2[4] != int(table[z_idx, a1[4]]), "Coset shift invalid")

        # Slot 5: antipodal central-sign shift z
        a2[5] = int(table[z_idx, a1[5]])
        _require(a2[5] == int(table[z_idx, a1[5]]) and a2[5] != a1[5], "Antipodal shift invalid")

        # Randomly permute the 6 action slots so slot position leaks zero information
        perm = rng.permutation(PART_A_K_PROBES)
        a1 = a1[perm]
        a2 = a2[perm]
        kinds = kinds[perm]

        op_1[ep] = a1
        op_2[ep] = a2
        probe_kind[ep] = kinds
        for k in range(PART_A_K_PROBES):
            y_1[ep, k] = int(table[s0, a1[k]])
            y_2[ep, k] = int(table[s0, a2[k]])

    # Unit spherical noise vectors (D=16) and paired random action choices / blind guesses
    raw_noise = rng.standard_normal((n_episodes, 16))
    noise_dirs = raw_noise / np.maximum(np.linalg.norm(raw_noise, axis=-1, keepdims=True), 1e-12)
    rand_probe_choice = rng.integers(0, PART_A_K_PROBES, size=n_episodes, dtype=np.int64)
    blind_hyp_choice = rng.integers(0, 2, size=n_episodes, dtype=np.int64)

    return {
        "group_name": group_name,
        "n_episodes": int(n_episodes),
        "k_probes": int(PART_A_K_PROBES),
        "plan_depth": int(plan_depth),
        "x0": x0,
        "true_hyp": true_hyps,
        "goal_1": goal_1,
        "goal_2": goal_2,
        "op_1": op_1,
        "op_2": op_2,
        "probe_kind": probe_kind,
        "y_1": y_1,
        "y_2": y_2,
        "noise_dirs": noise_dirs,
        "rand_probe_choice": rand_probe_choice,
        "blind_hyp_choice": blind_hyp_choice,
    }


# =============================================================================
# Part B Episodes: Spinor vs. Quotient Hidden-Polarity Commutator Questioning (`AQ3`)
# =============================================================================

def make_part_b_polarity_episodes(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_episodes: int = PART_B_N_EPISODES,
    plan_depth: int = PART_B_PLAN_DEPTH,
) -> dict:
    """
    Generate `n_episodes` hidden-polarity commutator questioning episodes directly testing
    `SpinorPolarityDoubleCover.lean` (`spinor_nonabelian_commutator_antipodal`) +
    `ActiveQuestioningHorizon.lean` (`extraspecial32Minus_so8_maximal_polarity_questionDiv` vs.
    `extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv`):
      - Each episode has a hidden non-central order-2/4 world twist `s_star in G \\ Z(G)` and
        starts at `x_0 in G`.
      - Two competing hidden hypotheses:
          * `H_1` (forward-order world): probe action `a` applies the 2-step sequence `(a, s_star)` ->
            `y_1(a) = (x_0 * a) * s_star`.
          * `H_2` (reversed-order world): probe action `a` applies the reversed 2-step sequence `(s_star, a)` ->
            `y_2(a) = (x_0 * s_star) * a`.
        Notice the EXACT algebra in `E_-` and `E_+` (extraspecial groups where `G' = Z = {e, z}`!):
          * If `a in C_G(s_star)` (commuting probe): `a * s_star == s_star * a`, so `y_1(a) == y_2(a)`!
            Completely UNINFORMATIVE (`Q(a) = 0`)!
          * If `a not in C_G(s_star)` (anticommuting probe): `a * s_star == z * (s_star * a)`, so
            `y_1(a) == z * y_2(a)`! The two hypotheses differ **PURELY by the hidden central sign `z`**!
            Under a faithful spinor representation (`M(z) = -I`), `M(s_star) M(a) x = -(M(a) M(s_star) x)`
            achieves unique sphere-maximal `Q(a) = 4 ||x||^2`!
            Under an obstructed real quotient (`SO(4)` on `E_-`, or `Sp(2)` on `E_+`), `M(z) = +I` collapses
            the commutator separation (`Q(a) -> 0`), blinding the organism to the hidden polarity!
      - Each episode offers `K = 6` probes (randomly permuted): `4` commuting + `2` anticommuting probes.
      - Moreover, the two candidate goals `(G_1, G_2)` are a **central-sign antipodal pair** (`G_2 = z * G_1`,
        both reachable at depth `d = 2` from `x_0`? Let's check — if `z * G_1` is reachable at depth `d=2` or
        otherwise `G_2 != G_1` reachable at depth `d=2`! Actually wait: in `E_-`/`E_+` with `K=4` generators `(1,2,4,8)`,
        `g^2 = z` for order-4 generators, and `a*b = z*(b*a)` for anticommuting generators, so EVERY pair `g_1, g_2`
        reachable via anticommuting generators has `z * G_1` ALSO reachable at depth `d=2`!! We explicitly filter
        `G_1` to states where BOTH `G_1` and `z * G_1` are reachable in exact depth `d = 2`!).
    """
    N = table.shape[0]
    z_idx = group_z_idx(group_name)
    gens = PLANNING_GENERATORS[group_name]
    reach = reachable_at_depth(table, gens, plan_depth)
    non_central = [g for g in range(N) if g not in (0, z_idx)]

    # Precompute commuting and anticommuting probe pools for every non-central s_star
    comm_pool: dict[int, list[int]] = {}
    anti_pool: dict[int, list[int]] = {}
    for s in non_central:
        comm_pool[s] = [a for a in range(1, N) if int(table[a, s]) == int(table[s, a])]
        anti_pool[s] = [a for a in range(1, N) if int(table[a, s]) == int(table[z_idx, int(table[s, a])])]
        _require(len(comm_pool[s]) >= 4 and len(anti_pool[s]) >= 2, f"Pool too small for s={s}")

    # Precompute depth-d antipodal reachable pairs (g1, z*g1) for every x0
    antipodal_reach: dict[int, list[int]] = {}
    for x in range(N):
        rset = set(reach[x])
        ap = [g for g in reach[x] if int(table[z_idx, g]) in rset]
        _require(len(ap) >= 2, f"No antipodal depth-{plan_depth} reachable goals from x={x} in {group_name}")
        antipodal_reach[x] = ap

    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261128, 41520, g_tag, int(seed)])

    true_hyps = np.array([0] * (n_episodes // 2) + [1] * (n_episodes - n_episodes // 2), dtype=np.int64)
    rng.shuffle(true_hyps)

    x0 = np.empty(n_episodes, dtype=np.int64)
    s_star = np.empty(n_episodes, dtype=np.int64)
    goal_1 = np.empty(n_episodes, dtype=np.int64)
    goal_2 = np.empty(n_episodes, dtype=np.int64)
    probe_a = np.empty((n_episodes, PART_B_K_PROBES), dtype=np.int64)
    is_anticomm = np.empty((n_episodes, PART_B_K_PROBES), dtype=np.int64)
    y_1 = np.empty((n_episodes, PART_B_K_PROBES), dtype=np.int64)
    y_2 = np.empty((n_episodes, PART_B_K_PROBES), dtype=np.int64)

    for ep in range(n_episodes):
        s0 = int(rng.integers(0, N))
        st = int(non_central[int(rng.integers(0, len(non_central)))])
        x0[ep] = s0
        s_star[ep] = st

        ap_cands = antipodal_reach[s0]
        g1 = int(ap_cands[int(rng.integers(0, len(ap_cands)))])
        g2 = int(table[z_idx, g1])
        goal_1[ep] = g1
        goal_2[ep] = g2

        c_ops = rng.choice(comm_pool[st], size=4, replace=False)
        a_ops = rng.choice(anti_pool[st], size=2, replace=False)
        ops = np.concatenate([c_ops, a_ops]).astype(np.int64)
        flags = np.array([0, 0, 0, 0, 1, 1], dtype=np.int64)
        perm = rng.permutation(PART_B_K_PROBES)
        ops = ops[perm]
        flags = flags[perm]

        probe_a[ep] = ops
        is_anticomm[ep] = flags
        for k in range(PART_B_K_PROBES):
            ak = int(ops[k])
            # H1: (x0 * a) * s_star ; H2: (x0 * s_star) * a
            y1_k = int(table[int(table[s0, ak]), st])
            y2_k = int(table[int(table[s0, st]), ak])
            if flags[k] == 0:
                _require(y1_k == y2_k, "Commuting probe must agree on H1/H2")
            else:
                _require(y1_k == int(table[z_idx, y2_k]), "Anticommuting probe must differ by z")
            y_1[ep, k] = y1_k
            y_2[ep, k] = y2_k

    raw_noise = rng.standard_normal((n_episodes, 16))
    noise_dirs = raw_noise / np.maximum(np.linalg.norm(raw_noise, axis=-1, keepdims=True), 1e-12)
    rand_probe_choice = rng.integers(0, PART_B_K_PROBES, size=n_episodes, dtype=np.int64)
    blind_hyp_choice = rng.integers(0, 2, size=n_episodes, dtype=np.int64)

    return {
        "group_name": group_name,
        "n_episodes": int(n_episodes),
        "k_probes": int(PART_B_K_PROBES),
        "plan_depth": int(plan_depth),
        "x0": x0,
        "s_star": s_star,
        "true_hyp": true_hyps,
        "goal_1": goal_1,
        "goal_2": goal_2,
        "probe_a": probe_a,
        "is_anticomm": is_anticomm,
        "y_1": y_1,
        "y_2": y_2,
        "noise_dirs": noise_dirs,
        "rand_probe_choice": rand_probe_choice,
        "blind_hyp_choice": blind_hyp_choice,
    }


# =============================================================================
# Part C Diagnostic: Multi-Step Noisy-Embedding Probe Horizon (`eta + L*eps < Delta/2`)
# =============================================================================

def make_part_c_horizon_suite(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_trials: int = PART_C_N_TRIALS,
) -> dict:
    """
    Generate multi-step probe words of depth `L in {1, 2, 3, 4}` where `H_1` applies word
    `w = (g_1, ..., g_L)` and `H_2` applies `(z * g_1, g_2, ..., g_L)` (so true final states differ by `z`,
    antipodal `Delta = 2 * sqrt(n_ch)` on faithful spinors).
    Tests `ActiveQuestioningHorizon.multihop_question_identifies_with_approx_transport` empirically across
    `(L, eta)` and directly measures `eps_1hop` and the exact horizon boundary `eta + L * eps < Delta / 2`!
    """
    N = table.shape[0]
    z_idx = group_z_idx(group_name)
    non_id = np.arange(1, N, dtype=np.int64)
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261128, 41530, g_tag, int(seed)])

    by_L: dict[int, dict] = {}
    for L in PART_C_DEPTHS:
        x0 = rng.integers(0, N, size=n_trials, dtype=np.int64)
        w1 = rng.choice(non_id, size=(n_trials, L), replace=True).astype(np.int64)
        w2 = w1.copy()
        w2[:, 0] = table[z_idx, w1[:, 0]]

        y1 = x0.copy()
        y2 = x0.copy()
        for step in range(L):
            y1 = table[y1, w1[:, step]]
            y2 = table[y2, w2[:, step]]
        _require(bool(np.all(y2 == table[z_idx, y1])), f"Part C L={L} antipodal check failed")

        true_hyps = np.array([0] * (n_trials // 2) + [1] * (n_trials - n_trials // 2), dtype=np.int64)
        rng.shuffle(true_hyps)

        raw_noise = rng.standard_normal((n_trials, 16))
        noise_dirs = raw_noise / np.maximum(np.linalg.norm(raw_noise, axis=-1, keepdims=True), 1e-12)

        by_L[int(L)] = {
            "L": int(L),
            "x0": x0,
            "w1": w1,
            "w2": w2,
            "y1": y1,
            "y2": y2,
            "true_hyp": true_hyps,
            "noise_dirs": noise_dirs,
        }
    return {"group_name": group_name, "n_trials": int(n_trials), "by_L": by_L}
