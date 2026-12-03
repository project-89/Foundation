"""
Stage S12 (`d448_world_agency_and_detachment_integration`) Pure-Physics Core Body (`d448_body.py`).

Directly realizes Wave 22 Lean 4 Theorem 4 `(b, c)`
(`Foundation/Rung0_Substrate/UnifiedOrganIntegrationAndGroundingLaws.lean`,
`autonomous_freeroll_thought_threeway_agency_and_detached_world_viability`) onto a unified
continuous-time coupled-oscillator spine:
  1. Exact continuous-time RK4 `loheRHS` sphere competition on `S^{K-1}` (specializing to
     `twoOscAmpQuat` on `S^1 subset S^3 subset H` for `AGENCY-1`, `threeOscAmpQuat` on
     `S^2 subset S^3 subset H` for 3-way `AGENCY-2`, `S^5` for `S_3` world actions, `S^7` for
     `AGENCY-1` perception, and `S^{17}` for `AGENCY-2` 3-domain probe readout).
  2. Faithful non-Abelian `S_3` left/right regular representation lifted into proper rotations
     `SO(12)` (`M oplus M`, orthogonal, proper orientation), plus real non-identity commuting
     `Z_6 subset SO(12)` Abelian comparator operators (`[A(g), A(h)] = 0`, `A(g) != I` for `g != e`).
  3. Single-writer `S3WorldCore` (`CoreSys`) obeying `ACTUATOR-ROUTE-V1` (Global Invariant #6):
     `step_core(obs_vec)` takes strictly sensory observations with ZERO language input, performing
     continuous `SO(12)` efference-copy group transport + smooth PoE observation fusion + RK4
     `loheRHS` action competition.
  4. `Agency1OscillatorCore` (`AGENCY-1` continuous-SNR Speak-vs-Wait via smooth Herfindahl
     coherence `H(a) = sum(a_k^4)` -> dev-calibrated utility drives -> `twoOscAmpQuat` RK4).
  5. `Agency2ThreeWayCore` (`AGENCY-2` bounded-budget 3-way `{Learn, Replay, Skip}` competition
     from purely local coherence, archive novelty, and self-probe drift -> `threeOscAmpQuat` RK4).

Strict Purity Guarantees of `d448_body.py` (Python stdlib + NumPy ONLY):
  - ZERO `scipy`, ML/autograd libraries, `pickle`, or bare assertion statements.
  - ZERO matrix factorizations (`svd`, `eigh`, `eig`, `qr`, `cholesky`, `pinv`, `lstsq`, `solve`,
    `det`) and ZERO discrete ranking/sorting or discrete maximum index selection operators.
  - ZERO arm/regime/condition shortcuts in core dynamics.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    """Assertion-free invariant check identical under `python3` and `python3 -O`."""
    if not cond:
        raise ValueError(msg)


def unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    """Normalize a 1D float64 vector to exact unit Euclidean norm."""
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = float(np.linalg.norm(arr))
    if n <= eps:
        return np.zeros_like(arr)
    return np.ascontiguousarray(arr / n, dtype=np.float64)


def make_givens_so_d(dim: int, rng: np.random.Generator, n_sweeps: int = 4) -> np.ndarray:
    """Pure Givens 2x2 plane-rotation `Q in SO(dim)` (`Q^T Q = I`, proper rotation by construction)."""
    _require(dim >= 2, f"dim must be >= 2, got {dim}")
    Q = np.eye(dim, dtype=np.float64)
    for _ in range(int(n_sweeps)):
        perm = rng.permutation(dim)
        for idx in range(0, dim - 1, 2):
            i = int(perm[idx])
            j = int(perm[idx + 1])
            theta = float(rng.uniform(-math.pi, math.pi))
            c = math.cos(theta)
            s = math.sin(theta)
            ri = Q[i].copy()
            rj = Q[j].copy()
            Q[i] = c * ri - s * rj
            Q[j] = s * ri + c * rj
    return np.ascontiguousarray(Q, dtype=np.float64)


def smooth_boltzmann(scores: np.ndarray, beta: float) -> np.ndarray:
    """Numerically stabilized smooth exponential probability normalization (zero ranking ops)."""
    s = np.asarray(scores, dtype=np.float64).ravel()
    shifted = float(beta) * (s - float(np.max(s)))
    w = np.exp(np.clip(shifted, -60.0, 0.0))
    total = float(np.sum(w))
    if total <= 1e-15:
        return np.full(s.shape[0], 1.0 / float(s.shape[0]), dtype=np.float64)
    return np.ascontiguousarray(w / total, dtype=np.float64)


# =============================================================================
# 1. Exact Continuous-Time RK4 `loheRHS` Sphere Competition (Wave 22 Thm 4)
# =============================================================================

def lohe_rhs_sphere(a: np.ndarray, drives: np.ndarray) -> np.ndarray:
    """
    Exact hollow-inhibited Lohe vector field on `S^{K-1}` (`Foundation.Rung0.loheRHS`):
        da_i/dt = (g_i - (<g, a^2> / <a, a>)) a_i
    Strictly orthogonal to `a` (`<f(a), a> = 0` identically for all `a != 0`).
    """
    a_sq = a * a
    aa = float(np.sum(a_sq))
    mean_g = float(np.dot(drives, a_sq)) / (aa if aa > 1e-15 else 1.0)
    return (drives - mean_g) * a


def integrate_lohe_rk4(
    a0: np.ndarray,
    drives: np.ndarray,
    *,
    dt: float = 0.04,
    n_steps: int = 55,
) -> np.ndarray:
    """
    Pure 4th-order Runge-Kutta (RK4) integration of `lohe_rhs_sphere` on `S^{K-1}`.
    Zero post-step renormalization: chooses Lipschitz-safe RK4 sub-steps (`h_sub * max|g_c| <= 0.018`)
    so raw RK4 preserves `||a(tau)|| = 1` directly from tangent flow.
    """
    a_arr = np.asarray(a0, dtype=np.float64).ravel()
    g_arr = np.asarray(drives, dtype=np.float64).ravel()
    K = int(a_arr.shape[0])
    _require(a_arr.shape == g_arr.shape and K >= 2, f"Shape mismatch: {a_arr.shape} vs {g_arr.shape}")
    g_c = g_arr - float(np.mean(g_arr))
    max_g = float(np.max(np.abs(g_c)))
    n_sub = max(1, int(math.ceil((float(dt) * max_g) / 0.015))) if max_g > 1e-12 else 1
    total_steps = int(n_steps) * n_sub
    h = float(dt) / float(n_sub)
    half_h = 0.5 * h
    sixth_h = h / 6.0

    # Pure float inner loop avoids small-array dispatch overhead while remaining bit-identical RK4.
    a = [float(v) for v in a_arr]
    gc = [float(v) for v in g_c]
    for _ in range(total_steps):
        aa = 0.0
        ga = 0.0
        for i in range(K):
            ai = a[i]
            s = ai * ai
            aa += s
            ga += gc[i] * s
        m1 = ga / aa if aa > 1e-15 else 0.0
        k1 = [(gc[i] - m1) * a[i] for i in range(K)]

        b = [a[i] + half_h * k1[i] for i in range(K)]
        aa = 0.0
        ga = 0.0
        for i in range(K):
            bi = b[i]
            s = bi * bi
            aa += s
            ga += gc[i] * s
        m2 = ga / aa if aa > 1e-15 else 0.0
        k2 = [(gc[i] - m2) * b[i] for i in range(K)]

        b = [a[i] + half_h * k2[i] for i in range(K)]
        aa = 0.0
        ga = 0.0
        for i in range(K):
            bi = b[i]
            s = bi * bi
            aa += s
            ga += gc[i] * s
        m3 = ga / aa if aa > 1e-15 else 0.0
        k3 = [(gc[i] - m3) * b[i] for i in range(K)]

        b = [a[i] + h * k3[i] for i in range(K)]
        aa = 0.0
        ga = 0.0
        for i in range(K):
            bi = b[i]
            s = bi * bi
            aa += s
            ga += gc[i] * s
        m4 = ga / aa if aa > 1e-15 else 0.0
        for i in range(K):
            a[i] += sixth_h * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + (gc[i] - m4) * b[i])
    return np.ascontiguousarray(a, dtype=np.float64)


def integrate_lohe_rk4_batch(
    a0_batch: np.ndarray,
    drives_batch: np.ndarray,
    *,
    dt: float = 0.04,
    n_steps: int = 55,
) -> np.ndarray:
    """Vectorized batch RK4 integration of `lohe_rhs_sphere` on `(B, K)` sphere trajectories."""
    a = np.asarray(a0_batch, dtype=np.float64).copy()
    g = np.asarray(drives_batch, dtype=np.float64)
    _require(a.ndim == 2 and a.shape == g.shape and a.shape[1] >= 2, f"Batch shape error: {a.shape} vs {g.shape}")
    gc = g - np.mean(g, axis=1, keepdims=True)
    max_g = float(np.max(np.abs(gc)))
    n_sub = max(1, int(math.ceil((float(dt) * max_g) / 0.015))) if max_g > 1e-12 else 1
    total_steps = int(n_steps) * n_sub
    h = float(dt) / float(n_sub)
    half_h = 0.5 * h
    sixth_h = h / 6.0
    for _ in range(total_steps):
        a2 = a * a
        k1 = (gc - np.sum(gc * a2, axis=1, keepdims=True) / np.sum(a2, axis=1, keepdims=True)) * a
        b = a + half_h * k1
        b2 = b * b
        k2 = (gc - np.sum(gc * b2, axis=1, keepdims=True) / np.sum(b2, axis=1, keepdims=True)) * b
        b = a + half_h * k2
        b2 = b * b
        k3 = (gc - np.sum(gc * b2, axis=1, keepdims=True) / np.sum(b2, axis=1, keepdims=True)) * b
        b = a + h * k3
        b2 = b * b
        k4 = (gc - np.sum(gc * b2, axis=1, keepdims=True) / np.sum(b2, axis=1, keepdims=True)) * b
        a = a + sixth_h * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return np.ascontiguousarray(a, dtype=np.float64)


def herfindahl_coherence(amps: np.ndarray) -> float:
    """Smooth differentiable Herfindahl concentration `sum_k a_k^4 / (sum_k a_k^2)^2` on `S^{K-1}`."""
    a = np.asarray(amps, dtype=np.float64).ravel()
    a2 = a * a
    denom = float(np.sum(a2))
    if denom <= 1e-15:
        return 0.0
    return float(np.sum(a2 * a2) / (denom * denom))


def log_herfindahl_margin(amps: np.ndarray, eps: float = 1e-4) -> float:
    """
    Smooth monotone log-concentration observable `-0.5 * log(1 - H(a) + eps)`.
    Linearizes the exponential `loheRHS` settling rate `1 - H(a) ~ 2 exp(-2 Delta tau)`
    directly into physical drive separation without any ranking or sorting operations.
    """
    h = herfindahl_coherence(amps)
    return float(-0.5 * math.log(max(float(eps), 1.0 - h + float(eps))))


def two_osc_mother_energy(g1: float, g2: float, q: np.ndarray) -> float:
    """Wave 22 `twoOscMotherEnergy`: `-(1/2) * (g1 * q.re^2 + g2 * q.imI^2)`."""
    return -0.5 * (float(g1) * float(q[0]) * float(q[0]) + float(g2) * float(q[1]) * float(q[1]))


def three_osc_mother_energy(g1: float, g2: float, g3: float, q: np.ndarray) -> float:
    """Wave 22 `threeOscMotherEnergy`: `-(1/2) * (g1*q.re^2 + g2*q.imI^2 + g3*q.imJ^2)`."""
    return -0.5 * (
        float(g1) * float(q[0]) * float(q[0])
        + float(g2) * float(q[1]) * float(q[1])
        + float(g3) * float(q[2]) * float(q[2])
    )


def two_osc_amp_quat_exact(r1: float, r2: float, g1: float, g2: float, tau: float) -> np.ndarray:
    """Exact analytical Wave 22 `twoOscAmpQuat` trajectory `<a1(tau), a2(tau), 0, 0>` on `S^1 subset S^3`."""
    g_shift = max(float(g1), float(g2))
    e1 = float(r1) * math.exp(float(tau) * (float(g1) - g_shift))
    e2 = float(r2) * math.exp(float(tau) * (float(g2) - g_shift))
    z = math.sqrt(e1 * e1 + e2 * e2)
    return np.array([e1 / z, e2 / z, 0.0, 0.0], dtype=np.float64)


def three_osc_amp_quat_exact(
    r1: float, r2: float, r3: float, g1: float, g2: float, g3: float, tau: float
) -> np.ndarray:
    """Exact analytical Wave 22 `threeOscAmpQuat` trajectory `<a1, a2, a3, 0>` on `S^2 subset S^3`."""
    g_shift = max(float(g1), float(g2), float(g3))
    e1 = float(r1) * math.exp(float(tau) * (float(g1) - g_shift))
    e2 = float(r2) * math.exp(float(tau) * (float(g2) - g_shift))
    e3 = float(r3) * math.exp(float(tau) * (float(g3) - g_shift))
    z = math.sqrt(e1 * e1 + e2 * e2 + e3 * e3)
    return np.array([e1 / z, e2 / z, e3 / z, 0.0], dtype=np.float64)


def settle_two_osc_lohe_rk4(
    g1: float,
    g2: float,
    *,
    gain: float = 4.0,
    dt: float = 0.04,
    n_steps: int = 80,
) -> dict[str, Any]:
    """
    RK4 integration of Wave 22 Thm 4 `(b1)` `twoOscAmpQuat` `loheRHS` on `S^1 subset S^3 subset H`
    starting from symmetric `(1/sqrt(2), 1/sqrt(2), 0, 0)`.
    """
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    a0 = np.array([inv_sqrt2, inv_sqrt2], dtype=np.float64)
    drives = np.array([float(gain) * float(g1), float(gain) * float(g2)], dtype=np.float64)
    q0 = np.array([a0[0], a0[1], 0.0, 0.0], dtype=np.float64)
    e0 = two_osc_mother_energy(drives[0], drives[1], q0)
    a_fin = integrate_lohe_rk4(a0, drives, dt=dt, n_steps=n_steps)
    q_fin = np.array([a_fin[0], a_fin[1], 0.0, 0.0], dtype=np.float64)
    e_fin = two_osc_mother_energy(drives[0], drives[1], q_fin)
    return {
        "q": q_fin,
        "amps": a_fin,
        "first_wins": bool(q_fin[0] > q_fin[1]),
        "energy_init": float(e0),
        "energy_final": float(e_fin),
        "norm_err": abs(float(np.linalg.norm(q_fin)) - 1.0),
        "winner_mass": float(max(float(a_fin[0] * a_fin[0]), float(a_fin[1] * a_fin[1]))),
    }


def settle_three_osc_lohe_rk4(
    u_l: float,
    u_r: float,
    u_s: float = 0.0,
    *,
    gain: float = 4.5,
    dt: float = 0.04,
    n_steps: int = 90,
) -> dict[str, Any]:
    """
    RK4 integration of Wave 22 Thm 4 `(b2)` `threeOscAmpQuat` `loheRHS` on `S^2 subset S^3 subset H`
    starting from symmetric `(1/sqrt(3), 1/sqrt(3), 1/sqrt(3), 0)`.
    """
    inv_sqrt3 = 1.0 / math.sqrt(3.0)
    a0 = np.array([inv_sqrt3, inv_sqrt3, inv_sqrt3], dtype=np.float64)
    drives = np.array(
        [float(gain) * float(u_l), float(gain) * float(u_r), float(gain) * float(u_s)],
        dtype=np.float64,
    )
    q0 = np.array([a0[0], a0[1], a0[2], 0.0], dtype=np.float64)
    e0 = three_osc_mother_energy(drives[0], drives[1], drives[2], q0)
    a_fin = integrate_lohe_rk4(a0, drives, dt=dt, n_steps=n_steps)
    q_fin = np.array([a_fin[0], a_fin[1], a_fin[2], 0.0], dtype=np.float64)
    e_fin = three_osc_mother_energy(drives[0], drives[1], drives[2], q_fin)
    if q_fin[0] > q_fin[1] and q_fin[0] > q_fin[2]:
        mode = "learn"
    elif q_fin[1] > q_fin[0] and q_fin[1] > q_fin[2]:
        mode = "replay"
    else:
        mode = "skip"
    return {
        "q": q_fin,
        "amps": a_fin,
        "mode": mode,
        "energy_init": float(e0),
        "energy_final": float(e_fin),
        "norm_err": abs(float(np.linalg.norm(q_fin)) - 1.0),
        "winner_mass": float(
            max(float(a_fin[0] * a_fin[0]), float(a_fin[1] * a_fin[1]), float(a_fin[2] * a_fin[2]))
        ),
    }


# =============================================================================
# 2. Exact Non-Abelian `S_3` & Real Non-Identity Commuting `Z_6` SO(12) Algebras
# =============================================================================

# Canonical permutations of (0, 1, 2) under function composition (p * q)(x) = p[q[x]].
S3_PERMS: tuple[tuple[int, int, int], ...] = (
    (0, 1, 2),  # 0: e (identity)
    (1, 0, 2),  # 1: s_a = swap(0, 1)
    (0, 2, 1),  # 2: s_b = swap(1, 2)
    (2, 1, 0),  # 3: s_c = swap(0, 2)
    (1, 2, 0),  # 4: r = s_a * s_b
    (2, 0, 1),  # 5: r^2 = s_b * s_a
)

S3_NAMES: tuple[str, ...] = ("e", "s_a", "s_b", "s_c", "r", "r2")

_PERM_TO_IDX: dict[tuple[int, int, int], int] = {p: i for i, p in enumerate(S3_PERMS)}


def s3_mul(a: int, b: int) -> int:
    """Group product `a * b` in `S_3` where `(p * q)(x) = p[q[x]]`."""
    pa = S3_PERMS[int(a)]
    pb = S3_PERMS[int(b)]
    prod = (pa[pb[0]], pa[pb[1]], pa[pb[2]])
    return int(_PERM_TO_IDX[prod])


def s3_inv(a: int) -> int:
    """Group inverse `a^{-1}` in `S_3`."""
    pa = S3_PERMS[int(a)]
    inv = [0, 0, 0]
    inv[pa[0]] = 0
    inv[pa[1]] = 1
    inv[pa[2]] = 2
    return int(_PERM_TO_IDX[(inv[0], inv[1], inv[2])])


def s3_coset_face(g: int) -> int:
    """Partial 2-to-1 coset observation `g(0) in {0, 1, 2}` (cannot determine `g` in 1 step)."""
    return int(S3_PERMS[int(g)][0])


def s3_commutes(g: int, d: int) -> bool:
    """True iff `g * d == d * g` in `S_3` (18 commuting vs 18 non-commuting pairs)."""
    return bool(s3_mul(g, d) == s3_mul(d, g))


def build_s3_regular_so12() -> tuple[np.ndarray, np.ndarray]:
    """
    Faithful left/right regular representation of `S_3` lifted into proper rotations `SO(12)`
    via `M oplus M` (`M^T M = I_12`, `det = +1` identically):
      - `L[a]` maps `e_g -> e_{a*g}` in both 6D blocks
      - `R[d]` maps `e_g -> e_{g*d}` in both 6D blocks
    """
    L = np.zeros((6, 12, 12), dtype=np.float64)
    R = np.zeros((6, 12, 12), dtype=np.float64)
    for a in range(6):
        for g in range(6):
            ag = s3_mul(a, g)
            L[a, ag, g] = 1.0
            L[a, 6 + ag, 6 + g] = 1.0
            ga = s3_mul(g, a)
            R[a, ga, g] = 1.0
            R[a, 6 + ga, 6 + g] = 1.0
    return np.ascontiguousarray(L, dtype=np.float64), np.ascontiguousarray(R, dtype=np.float64)


def build_abelian_z6_so12(phi_map: tuple[int, ...]) -> np.ndarray:
    """
    Real non-identity commuting `Z_6 subset SO(12)` operator family for a bijection
    `phi_map: S_3 -> Z_6` fixing `phi_map[0] = 0`:
      `A[a]` shifts `phi_map[g] -> (phi_map[g] + phi_map[a]) mod 6` (lifted via `M oplus M`
      so `A[a] in SO(12)`, `[A[a], A[b]] = 0`, and `A[a] != I_12` for all `a != 0`).
    """
    _require(len(phi_map) == 6 and phi_map[0] == 0, f"Invalid Z_6 bijection: {phi_map}")
    inv_phi = [0] * 6
    for idx, val in enumerate(phi_map):
        inv_phi[int(val)] = int(idx)
    A = np.zeros((6, 12, 12), dtype=np.float64)
    for a in range(6):
        shift = int(phi_map[a])
        for g in range(6):
            tgt = inv_phi[(int(phi_map[g]) + shift) % 6]
            A[a, tgt, g] = 1.0
            A[a, 6 + tgt, 6 + g] = 1.0
    return np.ascontiguousarray(A, dtype=np.float64)


# =============================================================================
# 3. Single-Writer `S3WorldCore` (`CoreSys` — ZERO `LangState`, ZERO `if arm`)
# =============================================================================

@dataclass(frozen=True)
class S3CoreConfig:
    obs_beta: float = 5.5
    lohe_gain: float = 5.0
    lohe_dt: float = 0.04
    lohe_steps: int = 55
    prior_mix: float = 0.02


@dataclass(frozen=True)
class CoreSnapshot:
    """Immutable read-only snapshot exposed to `LangInterface` (ZERO mutable array references)."""
    step_idx: int
    belief: tuple[float, ...]
    dist_probs: tuple[float, ...]
    action_amps: tuple[float, ...]
    belief_coherence: float


class S3WorldCore:
    """
    Single-writer `CoreSys` for the multi-step `S_3` consequence world.
    Parameterized purely by its `SO(12)` left/right transport operators `(left_ops, right_ops)`.
    `step_core(obs_vec)` accepts STRICTLY `obs_vec` (ZERO `LangState`, ZERO `Utterance`).
    """

    def __init__(
        self,
        left_ops: np.ndarray,
        right_ops: np.ndarray,
        coset_protos: np.ndarray,
        dist_protos: np.ndarray,
        cfg: S3CoreConfig | None = None,
    ) -> None:
        self.cfg = S3CoreConfig() if cfg is None else cfg
        self.left_ops = np.ascontiguousarray(left_ops, dtype=np.float64)
        self.right_ops = np.ascontiguousarray(right_ops, dtype=np.float64)
        self.coset_protos = np.ascontiguousarray(coset_protos, dtype=np.float64)  # (3, 8)
        self.dist_protos = np.ascontiguousarray(dist_protos, dtype=np.float64)    # (6, 8)
        _require(self.left_ops.shape == (6, 12, 12), f"Invalid left_ops: {self.left_ops.shape}")
        _require(self.right_ops.shape == (6, 12, 12), f"Invalid right_ops: {self.right_ops.shape}")
        _require(self.coset_protos.shape == (3, 8), f"Invalid coset_protos: {self.coset_protos.shape}")
        _require(self.dist_protos.shape == (6, 8), f"Invalid dist_protos: {self.dist_protos.shape}")
        # Coset membership lift matrix: C_lift[g, c] = 1 iff g(0) == c.
        self._coset_lift = np.zeros((6, 3), dtype=np.float64)
        for g in range(6):
            self._coset_lift[g, s3_coset_face(g)] = 1.0
        # Target origin state vector in doubled SO(12) space: e_0 in block 0, zero in block 1.
        self._goal_vec12 = np.zeros(12, dtype=np.float64)
        self._goal_vec12[0] = 1.0
        self.reset()

    def reset(self) -> None:
        self.step_idx: int = 0
        self.state12: np.ndarray = np.full(12, 1.0 / 6.0, dtype=np.float64)
        self.last_action_weights: np.ndarray | None = None
        self.last_dist_probs: np.ndarray | None = None
        self.last_amps: np.ndarray = np.full(6, 1.0 / math.sqrt(6.0), dtype=np.float64)

    def snapshot_readonly(self) -> CoreSnapshot:
        """Create an immutable value-copy snapshot for read-only language observation."""
        b = self.state12[:6]
        d = self.last_dist_probs if self.last_dist_probs is not None else np.full(6, 1.0 / 6.0)
        b_unit = unit_vec(b)
        return CoreSnapshot(
            step_idx=int(self.step_idx),
            belief=tuple(float(v) for v in b),
            dist_probs=tuple(float(v) for v in d),
            action_amps=tuple(float(v) for v in self.last_amps),
            belief_coherence=herfindahl_coherence(b_unit),
        )

    def core_state_vector(self) -> np.ndarray:
        """Return a detached copy of internal continuous core state for invariance verification."""
        return np.ascontiguousarray(
            np.concatenate([self.state12[:6], self.last_amps]),
            dtype=np.float64,
        )

    def _predict_state12(self) -> np.ndarray:
        """Continuous `SO(12)` group transport using previous efference-copy weights and disturbance."""
        if self.last_action_weights is None or self.last_dist_probs is None:
            return np.full(12, 1.0 / 6.0, dtype=np.float64)
        # Right-transport by previous disturbance distribution, then left-transport by efference copy.
        R_eff = np.tensordot(self.last_dist_probs, self.right_ops, axes=(0, 0))
        L_eff = np.tensordot(self.last_action_weights, self.left_ops, axes=(0, 0))
        pred = L_eff @ (R_eff @ self.state12)
        # Mild uniform smoothing prevents numerical zero-lock after rare high-noise misreads.
        eps = float(self.cfg.prior_mix)
        pred = (1.0 - eps) * pred + eps * (1.0 / 6.0)
        s0 = float(np.sum(pred[:6]))
        if s0 > 1e-15:
            pred[:6] /= s0
            pred[6:] = pred[:6]
        return np.ascontiguousarray(pred, dtype=np.float64)

    def step_core(self, obs_vec: np.ndarray) -> dict[str, Any]:
        """
        Pure closed-loop core tick (`CoreSys`: takes ONLY `obs_vec` in `S^{15}`).
        1. Transports internal state via `SO(12)` group operators `(L_eff, R_eff)`.
        2. Smoothly fuses live partial coset observation via multiplicative PoE.
        3. Evaluates continuous expected goal alignment `h(a) = <e_0, L(a) R_d b_t>`.
        4. Integrates 6-oscillator hollow `loheRHS` RK4 on `S^5` from symmetric `1/sqrt(6)`.
        """
        obs = np.asarray(obs_vec, dtype=np.float64).ravel()
        _require(obs.shape == (16,), f"Expected 16D observation, got {obs.shape}")
        o_coset = obs[:8]
        o_dist = obs[8:16]

        # 1. Group-transport prediction from previous continuous efference copy.
        pred12 = self._predict_state12()

        # 2. Smooth PoE likelihood fusion of live partial coset observation (dims 0..7).
        coset_scores = self.coset_protos @ o_coset
        coset_like = smooth_boltzmann(coset_scores, float(self.cfg.obs_beta))
        g_like = self._coset_lift @ coset_like
        post6 = pred12[:6] * g_like
        post_sum = float(np.sum(post6))
        if post_sum <= 1e-15:
            post6 = np.full(6, 1.0 / 6.0, dtype=np.float64)
        else:
            post6 = post6 / post_sum
        self.state12[:6] = post6
        self.state12[6:] = post6

        # 3. Smooth disturbance distribution from live clue subspace (dims 8..15).
        dist_scores = self.dist_protos @ o_dist
        dist_probs = smooth_boltzmann(dist_scores, float(self.cfg.obs_beta))
        self.last_dist_probs = dist_probs

        # 4. Expected post-disturbance state under `right_ops` and action viability drives.
        R_now = np.tensordot(dist_probs, self.right_ops, axes=(0, 0))
        post_dist12 = R_now @ self.state12
        # Candidate action drive `h[a] = <goal_vec12, left_ops[a] @ post_dist12>`.
        drives = np.empty(6, dtype=np.float64)
        for a in range(6):
            drives[a] = float(np.dot(self._goal_vec12, self.left_ops[a] @ post_dist12))

        # 5. Pure continuous-time 6-oscillator hollow `loheRHS` RK4 competition on `S^5`.
        a0 = np.full(6, 1.0 / math.sqrt(6.0), dtype=np.float64)
        amps = integrate_lohe_rk4(
            a0,
            float(self.cfg.lohe_gain) * drives,
            dt=float(self.cfg.lohe_dt),
            n_steps=int(self.cfg.lohe_steps),
        )
        self.last_amps = amps
        self.last_action_weights = np.ascontiguousarray(amps * amps, dtype=np.float64)
        self.step_idx += 1
        return {
            "amps": amps.copy(),
            "drives": drives.copy(),
            "norm_err": abs(float(np.linalg.norm(amps)) - 1.0),
            "winner_mass": float(np.max(amps * amps)),
        }


# =============================================================================
# 4. `Agency1OscillatorCore` (Wave 22 Thm 4 `(b1)` Speak-vs-Wait)
# =============================================================================

@dataclass(frozen=True)
class Agency1CalibParams:
    p0_slope: float = 2.5
    p0_mid: float = 0.60
    pa_slope: float = 5.0
    pa_mid: float = 0.0
    percept_gain: float = 2.6
    percept_dt: float = 0.04
    percept_steps: int = 50
    gate_gain: float = 8.0
    gate_dt: float = 0.04
    gate_steps: int = 60


def _sigmoid(z: float) -> float:
    zc = max(-40.0, min(40.0, float(z)))
    return 1.0 / (1.0 + math.exp(-zc))


class Agency1OscillatorCore:
    """
    Pure-oscillator `AGENCY-1` perception + `twoOscAmpQuat` Speak-vs-Wait core.
    Zero pre-oscillator threshold branches; zero discrete ranking inside the body.
    """

    def __init__(
        self,
        protos: np.ndarray,
        params: Agency1CalibParams,
        *,
        R: float = 1.0,
        L: float = 1.6,
        c_wait: float = 0.24,
    ) -> None:
        self.protos = np.ascontiguousarray(protos, dtype=np.float64)  # (K, D)
        self.K = int(self.protos.shape[0])
        self.params = params
        self.R = float(R)
        self.L = float(L)
        self.c_wait = float(c_wait)

    def perceive_rk4(self, obs_vec: np.ndarray) -> dict[str, Any]:
        """Settle K-oscillator hollow `loheRHS` RK4 on `S^{K-1}` from symmetric `1/sqrt(K)`."""
        x = np.asarray(obs_vec, dtype=np.float64).ravel()
        drives = float(self.params.percept_gain) * (self.protos @ x)
        a0 = np.full(self.K, 1.0 / math.sqrt(float(self.K)), dtype=np.float64)
        amps = integrate_lohe_rk4(
            a0,
            drives,
            dt=float(self.params.percept_dt),
            n_steps=int(self.params.percept_steps),
        )
        coh = herfindahl_coherence(amps)
        lmar = log_herfindahl_margin(amps)
        return {
            "amps": amps,
            "coherence": float(coh),
            "log_margin": float(lmar),
            "norm_err": abs(float(np.linalg.norm(amps)) - 1.0),
            "winner_mass": float(np.max(amps * amps)),
        }

    def estimate_utility_drives(self, log_margin: float) -> tuple[float, float, float, float]:
        """Smooth monotone dev-calibrated `(p0_hat, p_after_hat, g_wait, g_speak)`."""
        base = 1.0 / float(self.K)
        span = 1.0 - base
        p0_hat = base + span * _sigmoid(float(self.params.p0_slope) * (float(log_margin) - float(self.params.p0_mid)))
        pa_hat = base + span * _sigmoid(float(self.params.pa_slope) * (float(log_margin) - float(self.params.pa_mid)))
        g_speak = p0_hat * (self.R + self.L) - self.L
        g_wait = pa_hat * (self.R + self.L) - self.L - self.c_wait
        return float(p0_hat), float(pa_hat), float(g_wait), float(g_speak)

    def decide_speak_or_wait_rk4(self, g_wait: float, g_speak: float) -> dict[str, Any]:
        """Feed `(g_wait, g_speak)` directly into `twoOscAmpQuat` `loheRHS` RK4 on `S^1 subset S^3`."""
        res = settle_two_osc_lohe_rk4(
            g_wait,
            g_speak,
            gain=float(self.params.gate_gain),
            dt=float(self.params.gate_dt),
            n_steps=int(self.params.gate_steps),
        )
        return {
            "wait": bool(res["first_wins"]),
            "q": res["q"],
            "norm_err": float(res["norm_err"]),
            "winner_mass": float(res["winner_mass"]),
            "energy_init": float(res["energy_init"]),
            "energy_final": float(res["energy_final"]),
        }

    def integrate_second_obs_rk4(self, x0: np.ndarray, x1: np.ndarray) -> dict[str, Any]:
        """Resonant normalized vector integration of `(x0, x1)` followed by identical RK4 settle."""
        x_int = unit_vec(np.asarray(x0, dtype=np.float64) + np.asarray(x1, dtype=np.float64))
        return self.perceive_rk4(x_int)


# =============================================================================
# 5. `Agency2ThreeWayCore` (Wave 22 Thm 4 `(b2)` 3-Way `{Learn, Replay, Skip}`)
# =============================================================================

@dataclass(frozen=True)
class Agency2Config:
    n_classes: int = 18
    dim: int = 32
    e_max: float = 24.0
    m_max: int = 20
    c_learn: float = 1.0
    c_replay: float = 0.45
    eta_learn: float = 1.0
    interf_decay: float = 0.17
    eta_replay: float = 0.85
    eval_lohe_gain: float = 5.0
    eval_lohe_dt: float = 0.04
    eval_lohe_steps: int = 55
    osc3_gain: float = 4.0
    osc3_dt: float = 0.04
    osc3_steps: int = 60


@dataclass(frozen=True)
class Agency2DriveParams:
    alpha_l: float = 2.4
    c_l_eff: float = 0.55
    alpha_r: float = 1.8
    c_r_eff: float = 0.35
    coh_power: float = 2.0


class Agency2ThreeWayCore:
    """
    Bounded-budget 3-way `{Learn, Replay, Skip}` continual plasticity core.
    Enforces strict hard energy conservation (`energy_used <= e_max`) and bounded FIFO archive
    capacity (`archive_slots <= m_max`) identically for every policy.
    """

    def __init__(self, cfg: Agency2Config, drive_params: Agency2DriveParams | None = None) -> None:
        self.cfg = cfg
        self.drive_params = Agency2DriveParams() if drive_params is None else drive_params
        self.reset()

    def reset(self) -> None:
        cfg = self.cfg
        self.W = np.zeros((cfg.n_classes, cfg.dim), dtype=np.float64)
        self.arch_keys = np.zeros((cfg.m_max, cfg.dim), dtype=np.float64)
        self.arch_vals = np.zeros((cfg.m_max, cfg.n_classes), dtype=np.float64)
        self.arch_count: int = 0
        self.arch_ptr: int = 0
        self.energy_used: float = 0.0
        self.n_learn: int = 0
        self.n_replay: int = 0
        self.n_skip: int = 0

    def local_observables(self, x1: np.ndarray, x2: np.ndarray) -> dict[str, Any]:
        """Purely local physical observables `(coh, nov, drift)` with zero oracle tags."""
        u1 = np.asarray(x1, dtype=np.float64).ravel()
        u2 = np.asarray(x2, dtype=np.float64).ravel()
        x_bar = unit_vec(u1 + u2)
        coh = max(0.0, float(np.dot(u1, u2)))

        if self.arch_count == 0:
            nov = 1.0
            drift = 0.0
        else:
            active_k = self.arch_keys[: self.arch_count]
            active_v = self.arch_vals[: self.arch_count]
            sims = np.maximum(0.0, active_k @ x_bar)
            # Smooth L8-norm resonance match (zero ranking/sorting ops).
            match_smooth = float(np.sum(sims ** 8) ** (1.0 / 8.0))
            nov = max(0.0, 1.0 - min(1.0, match_smooth))
            # Local self-probe readout drift on own archived slots.
            preds = active_k @ self.W.T  # (n_arch, n_classes)
            fids = np.sum(preds * active_v, axis=1)
            deficits = np.maximum(0.0, 1.0 - fids)
            rms_def = math.sqrt(float(np.mean(deficits * deficits)))
            occ_factor = float(self.arch_count) / float(self.arch_count + 2)
            drift = rms_def * occ_factor

        return {
            "x_bar": x_bar,
            "coh": float(coh),
            "nov": float(nov),
            "drift": float(drift),
            "energy_ratio": max(0.0, (float(self.cfg.e_max) - self.energy_used) / float(self.cfg.e_max)),
        }

    def decide_threeway_rk4(self, obs_stats: dict[str, Any]) -> dict[str, Any]:
        """Compute smooth utility drives `(u_l, u_r, 0)` and settle `threeOscAmpQuat` RK4."""
        p = self.drive_params
        cfg = self.cfg
        e_rem = float(cfg.e_max) - self.energy_used
        coh_eff = float(obs_stats["coh"]) ** float(p.coh_power)
        if e_rem >= float(cfg.c_learn) - 1e-12:
            u_l = float(p.alpha_l) * coh_eff * float(obs_stats["nov"]) - float(p.c_l_eff)
        else:
            u_l = -2.0
        if e_rem >= float(cfg.c_replay) - 1e-12 and self.arch_count > 0:
            u_r = float(p.alpha_r) * float(obs_stats["drift"]) - float(p.c_r_eff)
        else:
            u_r = -2.0
        res = settle_three_osc_lohe_rk4(
            u_l,
            u_r,
            0.0,
            gain=float(cfg.osc3_gain),
            dt=float(cfg.osc3_dt),
            n_steps=int(cfg.osc3_steps),
        )
        res["u_l"] = float(u_l)
        res["u_r"] = float(u_r)
        return res

    def apply_mode(self, mode: str, x_bar: np.ndarray, target_vec: np.ndarray) -> str:
        """
        Execute `{learn, replay, skip}` under strict physical energy and FIFO slot conservation.
        If requested mode exceeds remaining energy, falls back cleanly to `skip` (conservation law).
        """
        cfg = self.cfg
        e_rem = float(cfg.e_max) - self.energy_used
        if mode == "learn" and e_rem >= float(cfg.c_learn) - 1e-12:
            self.energy_used += float(cfg.c_learn)
            self.n_learn += 1
            # Write to FIFO ring archive (hard capacity M_max).
            slot = self.arch_ptr % cfg.m_max
            self.arch_keys[slot] = x_bar
            self.arch_vals[slot] = target_vec
            self.arch_ptr += 1
            if self.arch_count < cfg.m_max:
                self.arch_count += 1
            # Online plasticity with global interference decay on fast readout W.
            y = np.asarray(target_vec, dtype=np.float64).ravel()
            err = y - (self.W @ x_bar)
            self.W = (1.0 - float(cfg.interf_decay)) * self.W + float(cfg.eta_learn) * np.outer(err, x_bar)
            return "learn"

        if mode == "replay" and e_rem >= float(cfg.c_replay) - 1e-12 and self.arch_count > 0:
            self.energy_used += float(cfg.c_replay)
            self.n_replay += 1
            # Zero new archive slots consumed; smooth deficit-weighted restoration across archive.
            active_k = self.arch_keys[: self.arch_count]
            active_v = self.arch_vals[: self.arch_count]
            preds = active_k @ self.W.T  # (n_arch, n_classes)
            fids = np.sum(preds * active_v, axis=1)
            deficits = np.maximum(0.0, 1.0 - fids)
            w_sum = float(np.sum(deficits))
            if w_sum > 1e-12:
                # Heal drifted archived slots smoothly without overshooting orthogonal prototypes.
                scale = min(1.0, 4.5 / w_sum)
                delta_W = np.zeros_like(self.W)
                for j in range(self.arch_count):
                    kj = active_k[j]
                    vj = active_v[j]
                    ej = vj - (self.W @ kj)
                    delta_W += (scale * float(deficits[j])) * np.outer(ej, kj)
                self.W = self.W + float(cfg.eta_replay) * delta_W
            return "replay"

        self.n_skip += 1
        return "skip"

    def evaluate_probe_rk4(self, x_probe: np.ndarray) -> dict[str, Any]:
        """Settle 18-oscillator hollow `loheRHS` RK4 readout on a held-out unit-norm probe."""
        x = np.asarray(x_probe, dtype=np.float64).ravel()
        drives = float(self.cfg.eval_lohe_gain) * (self.W @ x)
        a0 = np.full(self.cfg.n_classes, 1.0 / math.sqrt(float(self.cfg.n_classes)), dtype=np.float64)
        amps = integrate_lohe_rk4(
            a0,
            drives,
            dt=float(self.cfg.eval_lohe_dt),
            n_steps=int(self.cfg.eval_lohe_steps),
        )
        return {
            "amps": amps,
            "norm_err": abs(float(np.linalg.norm(amps)) - 1.0),
            "winner_mass": float(np.max(amps * amps)),
        }

    def evaluate_probes_batch_rk4(self, X_probes: np.ndarray) -> dict[str, Any]:
        """Batch-vectorized 18-oscillator hollow `loheRHS` RK4 readout across held-out probes."""
        X = np.asarray(X_probes, dtype=np.float64)
        B = int(X.shape[0])
        drives = float(self.cfg.eval_lohe_gain) * (X @ self.W.T)
        a0 = np.full((B, self.cfg.n_classes), 1.0 / math.sqrt(float(self.cfg.n_classes)), dtype=np.float64)
        amps = integrate_lohe_rk4_batch(
            a0,
            drives,
            dt=float(self.cfg.eval_lohe_dt),
            n_steps=int(self.cfg.eval_lohe_steps),
        )
        norms = np.linalg.norm(amps, axis=1)
        return {
            "amps": amps,
            "max_norm_err": float(np.max(np.abs(norms - 1.0))),
            "mean_winner_mass": float(np.mean(np.max(amps * amps, axis=1))),
        }


__all__ = [
    "Agency1CalibParams",
    "Agency1OscillatorCore",
    "Agency2Config",
    "Agency2DriveParams",
    "Agency2ThreeWayCore",
    "CoreSnapshot",
    "S3CoreConfig",
    "S3WorldCore",
    "S3_NAMES",
    "S3_PERMS",
    "_require",
    "build_abelian_z6_so12",
    "build_s3_regular_so12",
    "herfindahl_coherence",
    "integrate_lohe_rk4",
    "integrate_lohe_rk4_batch",
    "log_herfindahl_margin",
    "lohe_rhs_sphere",
    "make_givens_so_d",
    "s3_commutes",
    "s3_coset_face",
    "s3_inv",
    "s3_mul",
    "settle_three_osc_lohe_rk4",
    "settle_two_osc_lohe_rk4",
    "smooth_boltzmann",
    "three_osc_amp_quat_exact",
    "three_osc_mother_energy",
    "two_osc_amp_quat_exact",
    "two_osc_mother_energy",
    "unit_vec",
]
