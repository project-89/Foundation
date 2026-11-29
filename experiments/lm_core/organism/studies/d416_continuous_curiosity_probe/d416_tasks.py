"""
Stage 3A (`d416_continuous_curiosity_probe`):
Self-Contained Task Definitions for:
  - Parts A & B: Continuous 2D Anisotropic-Noise Geometric Petri Dish (no discrete probe menu!),
    smooth harmonic sensory response fields `f_{H1}(p), f_{H2}(p) in R^2` on the unit disk `D^2`,
    spatially anisotropic log-quadratic noise field `sigma(p)`, prior 1-step exploratory
    interaction generator, and independent High-Stakes / Low-Stakes episode generators at
    strictly constant probe cost `c_probe = 0.35`.
  - Part C: Order-32 Extraspecial Groups `E_- = 2^{1+4}_-` (`FS = -1`) and `E_+ = 2^{1+4}_+`
    (`FS = +1`), balanced HiGHS MILP 1-hop splits (`k = 12` held-out / `20` held-in), and
    hidden-polarity commutator active-questioning episodes for 3-geometry capacity decomposition
    (`Sp2_ch2` 8D H vs. `SO8_ch2` 8D R vs. `SO4_ch4` 4D R).

Strict Engineering Hygiene:
  - Pure NumPy/SciPy analytical geometry & algebra (ZERO neural-network / ML libraries).
  - ZERO bare `assert` statements anywhere (`_require(...)` raises `ValueError`, active under `-O`).
  - Portable paths via `Path(__file__).resolve().parent`.
  - All task generators are strictly deterministic given explicit `np.random.default_rng` seeds.
"""
from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

# Disjoint seed sets (verified via check_seed_disjointness.py)
DEV_SEEDS: list[int] = [41601, 41602, 41603]
FRESH_SEEDS: list[int] = list(range(41611, 41631))  # n = 20 fresh confirmatory seeds

# Parts A & B: Continuous 2D Anisotropic Petri Dish parameters
DISH_OBS_DIM: int = 2
DISH_N_PRIOR_PER_HYP: int = 600       # 1200 total prior 1-step interactions (400/hyp map + 200/hyp disjoint self-cal)
DISH_N_EPISODES_HIGH: int = 1000      # High-Stakes paired evaluation episodes per seed
DISH_N_EPISODES_LOW: int = 1000       # Independent Low-Stakes paired evaluation episodes per seed
DISH_X0_MAX_RADIUS: float = 0.25      # Continuous initial dish position radius ||x_0|| <= 0.25
DISH_C_PROBE_FIXED: float = 0.35      # Strictly constant probe cost across BOTH regimes!
DISH_HIGH_REGIME: dict[str, float] = {"R": 1.0, "L": 3.0, "c_probe": DISH_C_PROBE_FIXED, "p0": 0.50}
DISH_LOW_REGIME: dict[str, float] = {"R": 1.0, "L": 0.0, "c_probe": DISH_C_PROBE_FIXED, "p0": 0.50}

# True dish physics constants (rotated by a seed-specific random angle psi_s in [0, 2*pi))
# Along noisy ridge e_1: large bare separation |Delta| (~3.0) YET severe turbulence sigma (~12) -> poor SNR (~0.12, q ~ 0.55)
# Along quiet laminar seam e_2: smaller bare separation |Delta| (~1.16) YET calm sigma (~0.80) -> peak interior SNR (~0.72, q ~ 0.76)
DISH_TRUE_SIGMA0: float = 0.59
DISH_TRUE_A1_NOISY: float = 6.20      # log(sigma^2) steep turbulent growth off the quiet seam e_2
DISH_TRUE_A2_QUIET: float = 1.65      # log(sigma^2) gentle wall growth along quiet seam e_2 -> interior optimum r* ~ 0.78
DISH_TRUE_A12_SHEAR: float = 0.30     # mild oblique shear coupling v1*v2
DISH_TRUE_B2_ASYM: float = 0.35       # breaks +/- e_2 symmetry so unique interior continuous peak exists

# Part C: Extraspecial Order-32 Commutator Active-Questioning parameters
PLANNING_GENERATORS: dict[str, tuple[int, ...]] = {
    "E_minus": (1, 2, 4, 8),
    "E_plus": (1, 2, 4, 8),
}
PART_C_N_EPISODES: int = 200
PART_C_K_PROBES: int = 6              # 4 commuting + 2 anticommuting 2-step commutator probes
PART_C_PLAN_DEPTH: int = 2            # exact depth d = 2 on K = 4 generators
PART_C_NOISE_ETA: float = 0.85        # bounded spherical readout noise on unit sphere S^{15}
PART_C_REGIME: dict[str, float] = {"R": 1.0, "L": 3.0, "c_probe": 0.40, "p0": 0.50}


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# =============================================================================
# Parts A & B: Continuous 2D Anisotropic-Noise Geometric Petri Dish
# =============================================================================

def make_continuous_dish_spec(seed: int) -> dict[str, Any]:
    """
    Construct a seed-specific rotated 2D continuous geometric petri dish on D^2 = {p : ||p|| <= 1}.
    Each seed receives an independent dish frame orientation psi in [0, 2*pi) and chirality flip
    s_asym in {-1, +1}, so no fixed laboratory direction or discrete menu leaks the quiet seam.
    """
    rng = np.random.default_rng([20261128, 41610, int(seed)])
    psi = float(rng.uniform(0.0, 2.0 * math.pi))
    s_asym = float(rng.choice([-1.0, 1.0]))
    c_psi = math.cos(psi)
    s_psi = math.sin(psi)
    # Orthonormal rotated dish basis: e1 = turbulent high-amplitude ridge, e2 = quiet laminar seam
    e1 = np.array([c_psi, s_psi], dtype=np.float64)
    e2 = np.array([-s_psi, c_psi], dtype=np.float64)
    # Mild random baseline field offset (common to H1 and H2, so Delta = f_H1 - f_H2 is unaffected)
    b_shift = rng.uniform(-0.25, 0.25, size=2).astype(np.float64)
    return {
        "seed": int(seed),
        "psi_rad": psi,
        "s_asym": s_asym,
        "e1": e1,
        "e2": e2,
        "b_shift": b_shift,
        "sigma0": DISH_TRUE_SIGMA0,
        "a1": DISH_TRUE_A1_NOISY,
        "a2": DISH_TRUE_A2_QUIET,
        "a12": DISH_TRUE_A12_SHEAR * s_asym,
        "b2": DISH_TRUE_B2_ASYM * s_asym,
    }


def eval_true_dish_fields(
    spec: dict[str, Any],
    pts: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Evaluate exact ground-truth continuous sensory response fields `f_H1(p), f_H2(p) in R^2`
    and spatially anisotropic noise scale `sigma(p) > 0` for points `pts` of shape `(..., 2)`.

    In rotated dish coordinates `(v1, v2) = (p . e1, p . e2)`:
      - Common carrier field: `b0(v1, v2) = b_shift + [0.30*v1 - 0.15*v2^2, 0.25*v2 + 0.15*v1*v2]`
      - Polarity-flipping signal field `g(v1, v2)` (`f_H1 = b0 + g`, `f_H2 = b0 - g`, so `Delta = 2g`):
          `g1 = 1.60*v1 + 0.18*v1*v2 - 0.22*v1^3`  (large bare amplitude along noisy ridge `e1`)
          `g2 = 0.78*v2 + 0.14*v1*v2 - 0.14*v2^3`  (smaller bare amplitude along quiet seam `e2`)
      - Anisotropic log-variance field:
          `log(sigma^2(p)) = 2*log(sigma0) + b2*v2 + a1*v1^2 + a2*v2^2 + a12*v1*v2`
        Notice `log(sigma^2)` is an exact degree-2 polynomial in `(p_x, p_y)` and `f_H` is an exact
        degree-3 polynomial in `(p_x, p_y)`, so a pure harmonic polynomial oscillator estimator can
        identify both fields cleanly from prior 1-step interactions without neural networks or oracles!
    """
    p = np.asarray(pts, dtype=np.float64)
    _require(p.shape[-1] == 2, f"Expected last dim 2, got {p.shape}")
    e1 = spec["e1"]
    e2 = spec["e2"]
    v1 = p[..., 0] * e1[0] + p[..., 1] * e1[1]
    v2 = p[..., 0] * e2[0] + p[..., 1] * e2[1]

    b0_x = spec["b_shift"][0] + 0.30 * v1 - 0.15 * (v2 ** 2)
    b0_y = spec["b_shift"][1] + 0.25 * v2 + 0.15 * (v1 * v2)

    g_x = 1.75 * v1 + 0.16 * (v1 * v2) - 0.22 * (v1 ** 3)
    g_y = 0.84 * v2 + 0.14 * (v1 * v2) - 0.14 * (v2 ** 3)

    f1 = np.stack([b0_x + g_x, b0_y + g_y], axis=-1)
    f2 = np.stack([b0_x - g_x, b0_y - g_y], axis=-1)

    log_sig2 = (
        2.0 * math.log(float(spec["sigma0"]))
        + float(spec["b2"]) * v2
        + float(spec["a1"]) * (v1 ** 2)
        + float(spec["a2"]) * (v2 ** 2)
        + float(spec["a12"]) * (v1 * v2)
    )
    sigma = np.exp(0.5 * log_sig2)
    return f1, f2, sigma


def sample_uniform_disk(rng: np.random.Generator, n: int, max_radius: float = 1.0) -> np.ndarray:
    """Sample `n` points uniformly by area inside the 2D disk of radius `max_radius`."""
    r = float(max_radius) * np.sqrt(rng.uniform(0.0, 1.0, size=n))
    theta = rng.uniform(0.0, 2.0 * math.pi, size=n)
    return np.stack([r * np.cos(theta), r * np.sin(theta)], axis=-1).astype(np.float64)


def make_prior_interactions(
    spec: dict[str, Any],
    seed: int,
    n_per_hyp: int = DISH_N_PRIOR_PER_HYP,
) -> dict[str, np.ndarray]:
    """
    Generate the organism's own prior 1-step exploratory interactions `(p_n, H_n, y_n)` inside `D^2`
    (uniformly covering the continuous dish under H1 and H2). The organism observes ONLY these noisy
    samples `(pts, hyps, obs)` — ZERO access to ground-truth `spec`, `f_H`, or `sigma`!
    """
    rng = np.random.default_rng([20261128, 41620, int(seed)])
    n_tot = 2 * int(n_per_hyp)
    pts = sample_uniform_disk(rng, n_tot, max_radius=1.0)
    hyps = np.array([0] * int(n_per_hyp) + [1] * int(n_per_hyp), dtype=np.int64)
    rng.shuffle(hyps)

    f1, f2, sigma = eval_true_dish_fields(spec, pts)
    f_true = np.where((hyps == 0)[:, None], f1, f2)
    eps = rng.standard_normal((n_tot, DISH_OBS_DIM))
    obs = f_true + sigma[:, None] * eps
    return {
        "pts": pts,
        "hyps": hyps,
        "obs": obs,
    }


def make_continuous_dish_episodes(
    seed: int,
    regime_tag: str,
    n_episodes: int,
) -> dict[str, Any]:
    """
    Generate paired common-random-number continuous-dish episodes for either `'high'` or `'low'` stakes.
    CRITICAL: `'high'` and `'low'` use completely disjoint RNG substream tags so High-Stakes and
    Low-Stakes episodes are statistically INDEPENDENT draws (not rescored copies of the same trials!).
    Within each regime, all policies (`Cont_SNR`, `Cont_BareDelta`, `Cont_Random`, `Blind_Rush`, `Gate`)
    share the exact same `(x0, true_hyp, eps_readout, rand_theta, blind_choice)` per episode.
    """
    _require(regime_tag in ("high", "low"), f"Invalid regime_tag: {regime_tag}")
    sub_tag = 41631 if regime_tag == "high" else 41632
    rng = np.random.default_rng([20261128, sub_tag, int(seed)])

    n_ep = int(n_episodes)
    true_hyp = np.array([0] * (n_ep // 2) + [1] * (n_ep - n_ep // 2), dtype=np.int64)
    rng.shuffle(true_hyp)

    x0 = sample_uniform_disk(rng, n_ep, max_radius=DISH_X0_MAX_RADIUS)
    eps_readout = rng.standard_normal((n_ep, DISH_OBS_DIM)).astype(np.float64)
    rand_theta = rng.uniform(0.0, 2.0 * math.pi, size=n_ep).astype(np.float64)
    blind_choice = rng.integers(0, 2, size=n_ep, dtype=np.int64)

    return {
        "regime_tag": regime_tag,
        "n_episodes": n_ep,
        "x0": x0,
        "true_hyp": true_hyp,
        "eps_readout": eps_readout,
        "rand_theta": rand_theta,
        "blind_choice": blind_choice,
    }


# =============================================================================
# Part C: Order-32 Extraspecial Pair `E_+ = 2^{1+4}_+` & `E_- = 2^{1+4}_-`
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
) -> dict[str, Any]:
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
        "faithful_embeddings": {
            "Sp2_8D_H": bool(group_name == "E_minus"),
            "SO8_8D_R": True,
            "SO4_4D_R": bool(group_name == "E_plus"),
        },
        "table_sha256": hashlib.sha256(T.tobytes()).hexdigest(),
    }


def make_e_plus_table() -> tuple[np.ndarray, dict[str, Any]]:
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Td4, zd4, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_plus", e2p, expected_fs=+1.0, expected_order2=19, expected_order4=12)
    return T, meta


def make_e_minus_table() -> tuple[np.ndarray, dict[str, Any]]:
    Tq8, zq8 = _make_q8_table()
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Tq8, zq8, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_minus", e2p, expected_fs=-1.0, expected_order2=11, expected_order4=20)
    return T, meta


def group_z_idx(group_name: str) -> int:
    _require(group_name in ("E_plus", "E_minus"), f"Unknown group: {group_name}")
    return 16


def encode_mask_hex(mask: np.ndarray) -> str:
    flat = np.asarray(mask, dtype=bool).reshape(-1)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    width = (len(flat) + 3) // 4
    return f"{val:0{width}x}"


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


def make_task_split(table: np.ndarray, group_name: str, seed: int) -> dict[str, Any]:
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261128, 41640, g_tag, int(seed)])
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


def reachable_at_depth(table: np.ndarray, gens: tuple[int, ...], d: int) -> dict[int, list[int]]:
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


def make_part_c_polarity_episodes(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_episodes: int = PART_C_N_EPISODES,
    plan_depth: int = PART_C_PLAN_DEPTH,
) -> dict[str, Any]:
    """
    Generate `n_episodes` hidden-polarity commutator active-questioning episodes on `E_-` or `E_+`
    for the 3-geometry capacity decomposition (`Sp2_ch2` 8D H vs. `SO8_ch2` 8D R vs. `SO4_ch4` 4D R).
    Competing hypotheses differ purely by operator order (`(a, s_star)` vs `(s_star, a)`):
      - Commuting probes (`4/6`): `y_1 == y_2` (`Q(a) = 0` for any homomorphism).
      - Anticommuting probes (`2/6`): `y_1 == z * y_2` (differ purely by central involution `z`,
        giving unique sphere-maximal `Q(a) = 4.0` on unit sphere `S^{15}` when all channels lift faithfully).
    Candidate goals `(G_1, G_2 = z * G_1)` are antipodal pairs both reachable at exact depth `d = 2`.
    """
    N = table.shape[0]
    z_idx = group_z_idx(group_name)
    gens = PLANNING_GENERATORS[group_name]
    reach = reachable_at_depth(table, gens, plan_depth)
    non_central = [g for g in range(N) if g not in (0, z_idx)]

    comm_pool: dict[int, list[int]] = {}
    anti_pool: dict[int, list[int]] = {}
    for s in non_central:
        comm_pool[s] = [a for a in range(1, N) if int(table[a, s]) == int(table[s, a])]
        anti_pool[s] = [a for a in range(1, N) if int(table[a, s]) == int(table[z_idx, int(table[s, a])])]
        _require(len(comm_pool[s]) >= 4 and len(anti_pool[s]) >= 2, f"Pool too small for s={s}")

    antipodal_reach: dict[int, list[int]] = {}
    for x in range(N):
        rset = set(reach[x])
        ap = [g for g in reach[x] if int(table[z_idx, g]) in rset]
        _require(len(ap) >= 2, f"No antipodal depth-{plan_depth} reachable goals from x={x} in {group_name}")
        antipodal_reach[x] = ap

    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261128, 41650, g_tag, int(seed)])

    true_hyps = np.array([0] * (n_episodes // 2) + [1] * (n_episodes - n_episodes // 2), dtype=np.int64)
    rng.shuffle(true_hyps)

    x0 = np.empty(n_episodes, dtype=np.int64)
    s_star = np.empty(n_episodes, dtype=np.int64)
    goal_1 = np.empty(n_episodes, dtype=np.int64)
    goal_2 = np.empty(n_episodes, dtype=np.int64)
    probe_a = np.empty((n_episodes, PART_C_K_PROBES), dtype=np.int64)
    is_anticomm = np.empty((n_episodes, PART_C_K_PROBES), dtype=np.int64)
    y_1 = np.empty((n_episodes, PART_C_K_PROBES), dtype=np.int64)
    y_2 = np.empty((n_episodes, PART_C_K_PROBES), dtype=np.int64)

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
        perm = rng.permutation(PART_C_K_PROBES)
        ops = ops[perm]
        flags = flags[perm]

        probe_a[ep] = ops
        is_anticomm[ep] = flags
        for k in range(PART_C_K_PROBES):
            ak = int(ops[k])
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
    rand_probe_choice = rng.integers(0, PART_C_K_PROBES, size=n_episodes, dtype=np.int64)
    blind_hyp_choice = rng.integers(0, 2, size=n_episodes, dtype=np.int64)

    return {
        "group_name": group_name,
        "n_episodes": int(n_episodes),
        "k_probes": int(PART_C_K_PROBES),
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
