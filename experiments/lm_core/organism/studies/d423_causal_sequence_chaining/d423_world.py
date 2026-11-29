"""
Stage 6B Generalized Multi-Floor Sequential Reasoning & Causal Chaining 2D Worlds (`d423_world.py`).

Pure continuous 2D geometry & physics — ZERO AI/ML, ZERO discrete graph search,
ZERO (x, y) world GPS, ZERO bare `assert` statements, and MATHEMATICALLY TUNNEL-PROOF
2-pass swept collisions (`wall_crossings_count == 0`):
  1. Strict Zero-(x,y)-GPS Position Observation Contract (`verify_egocentric_zero_gps_obs`):
     `observe()` exposes ONLY an exact 11-key whitelist of egocentric/local unlabeled channels:
       `ablation_class`, `step`, `ego_odom` (noisy body-frame displacement + turn),
       `whiskers` (8 local wall ray distances), `whisker_range`,
       `scents` (4x8 wall-occluded local chemical receptors),
       `landmarks` (32-dim complex: 16 isotropic + 16 local-orientation, wall-occluded),
       `viability`, `last_outcome`,
       `regime_sig` (8-dim unit-norm anonymous complex phase vector for current regime),
       `starved`.
     NEVER exposes `pos`, `x`, `y`, `heading`, `goal_pos`, `walls`, `door_open`, `key`,
     `bridge`, `stage`, `floor`, `regime_id`, or semantic labels!
  2. Strict Sanitized Consequence Contract (`sanitize_consequence`, `verify_sanitized_cons`):
     Passes ONLY `{"outcome_shock": float, "starved": bool}` into the organism.
  3. Zero Direct Reward on ALL Triggers / Stabilizers / Combination Pads:
     Enforced at runtime (`trigger_direct_reward_total == 0.0`).
  4. Six Generalized Sequential Reasoning Presets (`MAZE_PRESETS`, Wave 10 Theorems 1-8):
     - `starfish4_causal_hub` (`SQ1`, Theorem 8): 4-fold symmetric 6x6 walled starfish hub
       (22 interior walls locked) + sealed Reward chamber; random wing `w* in {0,1,2,3}`
       holds zero-reward Trigger (`0 -> 1`); other 3 wings are sensory-identical decoys.
     - `deep3floor_chain_maze` (`SQ2`, Theorem 6 K=2): 6x6 multi-wing labyrinth (22 interior
       walls locked) with 3 sensory-identical open wings (random `wA*` holds `Trigger A`
       `0 -> 1`), sealed Chamber 1 (`Trigger B` `1 -> 2`), and sealed Chamber 2 (`Goal`).
     - `chasm_bridge_relocation` (`SQ3`, Theorem 4 vs 7): 6x6 walled arena with Wing A
       zero-reward Stabilizer (`0 -> 1`), Hazard Chasm blocking Distal Vault, and an Open
       Lobby reachable on Floor 0; Phase 2 secretly relocates Reward to the Open Lobby!
     - `serpentine_6x6_corridor` (`SQ4`, Theorems 2 & 3): 6x6 spanning-tree serpentine rat
       labyrinth (exact 25 interior walls) with long multi-turn main corridor + dead-end
       spurs and distinct corridor landmarks for directed vs symmetrized `W_seq` testing.
     - `long_corridor_2stage` (`SQ5`, Theorem 1): 6x6 long winding Floor-0 corridor with
       branches (25 interior walls locked) -> zero-reward Trigger (`0 -> 1`) -> opened
       barrier -> Goal chamber, isolating regime-partitioned vs terminal-only `W_seq` flush.
     - `order_lock_arena` (`SQ6`): 6x6 continuous walled combination-lock arena (20-22
       interior walls locked) with symmetric wings (`Pad alpha`, `Pad beta`) and secret
       order (`alpha -> beta` OR `beta -> alpha`) mapping `0 -> 1 -> 2` (vault opens) while
       wrong-order first pad transitions into dead-end `Regime 3` (vault permanently locked).
"""
from __future__ import annotations

import copy
import math
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_PKG_ROOT = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_ROOT / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_CACHE_DIR))

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    """Runtime invariant guard immune to `python3 -O` (zero bare `assert`s)."""
    if not cond:
        raise ValueError(msg)


N_WHISKERS = 8
N_CHEM_BANKS = 4
N_LM_ISO_DIM = 16
N_LM_ORI_DIM = 16
N_LANDMARK_DIM = N_LM_ISO_DIM + N_LM_ORI_DIM  # 32: 16 iso + 16 ori (mutually orthonormal!)
N_REGIME_DIM = 8
MAX_WORLD_REGIMES = 6

# Body-frame angles: 0 = forward, +pi/2 = left, pi = rear, -pi/2 = right
BODY_RAY_ANGLES = np.array([k * (0.25 * math.pi) for k in range(N_WHISKERS)], dtype=np.float64)
BODY_RAY_DIRS = np.stack([np.cos(BODY_RAY_ANGLES), np.sin(BODY_RAY_ANGLES)], axis=1)

MAZE_PRESETS: tuple[str, ...] = (
    "starfish4_causal_hub",
    "deep3floor_chain_maze",
    "chasm_bridge_relocation",
    "serpentine_6x6_corridor",
    "long_corridor_2stage",
    "order_lock_arena",
)

ALLOWED_OBS_KEYS: frozenset[str] = frozenset({
    "ablation_class",
    "step",
    "ego_odom",
    "whiskers",
    "whisker_range",
    "scents",
    "landmarks",
    "viability",
    "last_outcome",
    "regime_sig",
    "starved",
})

ALLOWED_CONS_KEYS: frozenset[str] = frozenset({
    "outcome_shock",
    "starved",
})

FORBIDDEN_OBS_EXACT_KEYS: frozenset[str] = frozenset({
    "pos",
    "x",
    "y",
    "z",
    "px",
    "py",
    "vx",
    "vy",
    "vel",
    "heading",
    "theta",
    "angle",
    "goal_pos",
    "goal_vec",
    "walls",
    "wall_segments",
    "arm_beacons",
    "room_id",
    "true_room",
    "cued_arm",
    "color_labels",
    "landmark_ids",
    "landmark_pos",
    "door_open",
    "regime_id",
    "floor",
    "stage",
})

FORBIDDEN_OBS_SUBSTRINGS: tuple[str, ...] = (
    "goal",
    "wall",
    "segment",
    "beacon",
    "room",
    "cued_arm",
    "color",
    "label",
    "nutrient",
    "toxin",
    "oracle",
    "maze",
    "blueprint",
    "graph",
    "shortest",
    "token",
    "text",
    "prompt",
    "word",
    "sentence",
    "language_channel",
    "true_",
    "coord",
    "heading",
    "_pos",
    "pos_",
    "vel_",
    "door",
    "key",
    "bridge",
    "stage",
    "trigger",
    "pad",
    "lock",
    "floor",
    "regime_id",
)

_require(
    all(
        k.lower() not in FORBIDDEN_OBS_EXACT_KEYS
        and not any(tok in k.lower() for tok in FORBIDDEN_OBS_SUBSTRINGS)
        for k in ALLOWED_OBS_KEYS
    ),
    "ALLOWED_OBS_KEYS contains a forbidden token",
)


def verify_egocentric_zero_gps_obs(obs: dict[str, Any]) -> dict[str, Any]:
    """
    Verify observation strictly obeys the Zero-(x,y)-GPS Position, Non-Linguistic,
    Anonymous-Regime contract (exact 11-key whitelist + forbidden-key/substring checks).
    """
    _require(isinstance(obs, dict), "Observation must be a dict")
    if obs.keys() != ALLOWED_OBS_KEYS:
        keys = set(obs.keys())
        bad_keys = [
            str(k) for k in keys
            if str(k).lower() in FORBIDDEN_OBS_EXACT_KEYS
            or any(tok in str(k).lower() for tok in FORBIDDEN_OBS_SUBSTRINGS)
        ]
        if bad_keys:
            _require(False, f"Forbidden obs keys/strings: {bad_keys}")
        extra = sorted(keys - ALLOWED_OBS_KEYS)
        missing = sorted(ALLOWED_OBS_KEYS - keys)
        _require(False, f"Obs key whitelist mismatch: extra={extra}, missing={missing}")
    _require(obs.get("ablation_class") == "nonlanguage", "Missing ablation_class='nonlanguage'")

    for k, v in obs.items():
        if k != "ablation_class" and isinstance(v, str):
            _require(False, f"Forbidden obs string value at key {k!r}")

    odom = obs["ego_odom"]
    _require(isinstance(odom, (tuple, list)) and len(odom) == 3, "ego_odom must be 3-tuple")
    _require(
        math.isfinite(float(odom[0])) and math.isfinite(float(odom[1])) and math.isfinite(float(odom[2])),
        "Non-finite ego_odom",
    )

    whisk = obs["whiskers"]
    w_rng = float(obs["whisker_range"])
    _require(isinstance(whisk, (tuple, list)) and len(whisk) == N_WHISKERS, "whiskers must have length 8")
    w_hi = w_rng + 1e-9
    for v in whisk:
        fv = float(v)
        if not (-1e-9 <= fv <= w_hi):
            _require(False, "whisker distance out of bounds")

    scents = obs["scents"]
    if not isinstance(scents, np.ndarray) or scents.dtype != np.float64:
        scents = np.asarray(scents, dtype=np.float64)
    _require(scents.shape == (N_CHEM_BANKS, N_WHISKERS), f"scents shape mismatch: {scents.shape}")
    _require(bool(np.isfinite(scents).all()) and float(scents.min()) >= -1e-9, "Invalid scents values")

    lm = obs["landmarks"]
    if not isinstance(lm, np.ndarray) or lm.dtype != np.complex128:
        lm = np.asarray(lm, dtype=np.complex128)
    _require(lm.shape == (N_LANDMARK_DIM,), f"landmarks shape mismatch: {lm.shape}")
    _require(bool(np.isfinite(lm.real).all()) and bool(np.isfinite(lm.imag).all()), "Non-finite landmarks")

    rsig = obs["regime_sig"]
    if not isinstance(rsig, np.ndarray) or rsig.dtype != np.complex128:
        rsig = np.asarray(rsig, dtype=np.complex128)
    _require(rsig.shape == (N_REGIME_DIM,), f"regime_sig shape mismatch: {rsig.shape}")
    _require(bool(np.isfinite(rsig.real).all()) and bool(np.isfinite(rsig.imag).all()), "Non-finite regime_sig")
    r_nrm = float(np.linalg.norm(rsig))
    _require(abs(r_nrm - 1.0) < 1e-6, f"regime_sig must be unit-norm, got {r_nrm}")

    _require(math.isfinite(float(obs["viability"])), "Non-finite viability")
    _require(math.isfinite(float(obs["last_outcome"])), "Non-finite last_outcome")
    _require(isinstance(obs["starved"], bool), "starved must be bool")

    return {
        "verified": True,
        "ablation_class": "nonlanguage",
        "forbidden_key_count": 0,
        "n_keys": len(ALLOWED_OBS_KEYS),
    }


def sanitize_consequence(cons: dict[str, Any]) -> dict[str, Any]:
    """Strip ALL harness diagnostics so ONLY `outcome_shock` and `starved` reach the organism."""
    return {
        "outcome_shock": float(cons.get("outcome_shock", 0.0)),
        "starved": bool(cons.get("starved", False)),
    }


def verify_sanitized_cons(cons: dict[str, Any]) -> dict[str, Any]:
    """Verify sanitized consequence dict contains ZERO labels, kinds, or step displacements."""
    _require(isinstance(cons, dict), "Sanitized cons must be a dict")
    keys = set(cons.keys())
    _require(keys == ALLOWED_CONS_KEYS, f"Sanitized cons key mismatch: got {sorted(keys)}, expected {sorted(ALLOWED_CONS_KEYS)}")
    _require(math.isfinite(float(cons["outcome_shock"])), "Non-finite outcome_shock")
    _require(isinstance(cons["starved"], bool), "starved must be bool")
    return {"verified": True, "n_keys": len(keys)}


def _wrap_angle(ang: float) -> float:
    return float(math.atan2(math.sin(ang), math.cos(ang)))


def _rot_pt(u: float, v: float, ang: float) -> tuple[float, float]:
    c = math.cos(ang)
    s = math.sin(ang)
    return float(u * c - v * s), float(u * s + v * c)


# ---------------------------------------------------------------------------
# Numba-Accelerated Pure 2D Exact Geometry Kernels
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_orient2d(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


@njit(cache=True, nogil=True)
def _nb_on_segment(ax: float, ay: float, bx: float, by: float, px: float, py: float) -> bool:
    eps = 1e-11
    return (
        min(ax, bx) - eps <= px <= max(ax, bx) + eps
        and min(ay, by) - eps <= py <= max(ay, by) + eps
    )


@njit(cache=True, nogil=True)
def _nb_segments_intersect(
    ax: float,
    ay: float,
    bx: float,
    by: float,
    cx: float,
    cy: float,
    dx: float,
    dy: float,
) -> bool:
    if max(ax, bx) < min(cx, dx) - 1e-11 or max(cx, dx) < min(ax, bx) - 1e-11:
        return False
    if max(ay, by) < min(cy, dy) - 1e-11 or max(cy, dy) < min(ay, by) - 1e-11:
        return False
    o1 = _nb_orient2d(ax, ay, bx, by, cx, cy)
    o2 = _nb_orient2d(ax, ay, bx, by, dx, dy)
    o3 = _nb_orient2d(cx, cy, dx, dy, ax, ay)
    o4 = _nb_orient2d(cx, cy, dx, dy, bx, by)
    eps = 1e-12
    if ((o1 > eps and o2 < -eps) or (o1 < -eps and o2 > eps)) and (
        (o3 > eps and o4 < -eps) or (o3 < -eps and o4 > eps)
    ):
        return True
    if abs(o1) <= eps and _nb_on_segment(ax, ay, bx, by, cx, cy):
        return True
    if abs(o2) <= eps and _nb_on_segment(ax, ay, bx, by, dx, dy):
        return True
    if abs(o3) <= eps and _nb_on_segment(cx, cy, dx, dy, ax, ay):
        return True
    if abs(o4) <= eps and _nb_on_segment(cx, cy, dx, dy, bx, by):
        return True
    return False


def segments_intersect(
    ax: float,
    ay: float,
    bx: float,
    by: float,
    cx: float,
    cy: float,
    dx: float,
    dy: float,
) -> bool:
    """Exact 2D closed segment-segment intersection test."""
    return bool(_nb_segments_intersect(ax, ay, bx, by, cx, cy, dx, dy))


@njit(cache=True, nogil=True)
def _nb_any_wall_crossed(ax: float, ay: float, bx: float, by: float, wall_arr: np.ndarray) -> bool:
    n_w = wall_arr.shape[0]
    for i in range(n_w):
        if _nb_segments_intersect(ax, ay, bx, by, wall_arr[i, 0], wall_arr[i, 1], wall_arr[i, 2], wall_arr[i, 3]):
            return True
    return False


@njit(cache=True, nogil=True)
def _nb_ray_capsule_hit(
    ox: float,
    oy: float,
    dx: float,
    dy: float,
    max_t: float,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    rad: float,
) -> float:
    best = max_t
    for idx in range(2):
        ex = x1 if idx == 0 else x2
        ey = y1 if idx == 0 else y2
        fx = ox - ex
        fy = oy - ey
        b = 2.0 * (fx * dx + fy * dy)
        c = fx * fx + fy * fy - rad * rad
        if c <= 0.0:
            if b < 0.0:
                return 0.0
            continue
        disc = b * b - 4.0 * c
        if disc >= 0.0:
            t0 = 0.5 * (-b - math.sqrt(disc))
            if 0.0 <= t0 < best:
                best = t0

    sx = x2 - x1
    sy = y2 - y1
    slen = math.hypot(sx, sy)
    if slen > 1e-12:
        ux = sx / slen
        uy = sy / slen
        nx = -uy
        ny = ux
        rx = ox - x1
        ry = oy - y1
        p_n = rx * nx + ry * ny
        d_n = dx * nx + dy * ny
        p_u = rx * ux + ry * uy
        d_u = dx * ux + dy * uy
        if abs(p_n) <= rad and 0.0 <= p_u <= slen:
            if p_n * d_n < 0.0 or abs(p_n) < 1e-9:
                return 0.0
        elif abs(d_n) > 1e-12:
            for sgn in (-1.0, 1.0):
                t_hit = (sgn * rad - p_n) / d_n
                if 0.0 <= t_hit < best:
                    u_hit = p_u + t_hit * d_u
                    if 0.0 <= u_hit <= slen:
                        best = t_hit
    return best


@njit(cache=True, nogil=True)
def _nb_ray_circle_rim_hit(ox: float, oy: float, dx: float, dy: float, max_t: float, lim_r: float) -> float:
    b = 2.0 * (ox * dx + oy * dy)
    c = ox * ox + oy * oy - lim_r * lim_r
    if c >= 0.0:
        if b >= 0.0:
            return 0.0
        disc = b * b - 4.0 * c
        if disc < 0.0:
            return max_t
        t_far = 0.5 * (-b + math.sqrt(disc))
        if 0.0 < t_far < max_t:
            return t_far
        return max_t
    disc = b * b - 4.0 * c
    if disc < 0.0:
        return max_t
    t_hit = 0.5 * (-b + math.sqrt(disc))
    if 0.0 <= t_hit < max_t:
        return t_hit
    return max_t


@njit(cache=True, nogil=True)
def _nb_update_whiskers(
    out_dists: np.ndarray,
    ox: float,
    oy: float,
    hd: float,
    body_angles: np.ndarray,
    r_max: float,
    dish_r: float,
    wall_arr: np.ndarray,
) -> None:
    n_w = wall_arr.shape[0]
    for k in range(body_angles.shape[0]):
        ray_ang = hd + body_angles[k]
        dx = math.cos(ray_ang)
        dy = math.sin(ray_ang)
        best = _nb_ray_circle_rim_hit(ox, oy, dx, dy, r_max, dish_r)
        for i in range(n_w):
            t_hit = _nb_ray_capsule_hit(
                ox, oy, dx, dy, best,
                wall_arr[i, 0], wall_arr[i, 1], wall_arr[i, 2], wall_arr[i, 3], wall_arr[i, 4],
            )
            if t_hit < best:
                best = t_hit
        if best < 0.0:
            best = 0.0
        elif best > r_max:
            best = r_max
        out_dists[k] = best


@njit(cache=True, nogil=True)
def _nb_point_to_segment(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> tuple[float, float, float]:
    dx = x2 - x1
    dy = y2 - y1
    l2 = dx * dx + dy * dy
    if l2 <= 1e-14:
        return math.hypot(px - x1, py - y1), x1, y1
    t = ((px - x1) * dx + (py - y1) * dy) / l2
    if t < 0.0:
        t = 0.0
    elif t > 1.0:
        t = 1.0
    cx = x1 + t * dx
    cy = y1 + t * dy
    return math.hypot(px - cx, py - cy), cx, cy


@njit(cache=True, nogil=True)
def _nb_sweep_once(
    ox: float,
    oy: float,
    dx: float,
    dy: float,
    ra: float,
    dish_r: float,
    wall_arr: np.ndarray,
) -> tuple[float, float, bool, float, float]:
    dist = math.hypot(dx, dy)
    if dist <= 1e-12:
        return ox, oy, False, 0.0, 0.0
    ux = dx / dist
    uy = dy / dist
    lim_r = dish_r - ra

    best_t = dist
    hit_kind = 0
    hit_idx = -1

    t_rim = _nb_ray_circle_rim_hit(ox, oy, ux, uy, best_t, lim_r)
    if t_rim < best_t:
        best_t = t_rim
        hit_kind = 1

    n_w = wall_arr.shape[0]
    for i in range(n_w):
        r_eff = ra + wall_arr[i, 4]
        t_w = _nb_ray_capsule_hit(
            ox, oy, ux, uy, best_t,
            wall_arr[i, 0], wall_arr[i, 1], wall_arr[i, 2], wall_arr[i, 3], r_eff,
        )
        if t_w < best_t:
            best_t = t_w
            hit_kind = 2
            hit_idx = i

    if hit_kind == 0:
        return ox + dx, oy + dy, False, 0.0, 0.0

    t_safe = max(0.0, best_t * 0.96)
    nx = ox + t_safe * ux
    ny = oy + t_safe * uy
    rem = max(0.0, dist - t_safe)

    if hit_kind == 1:
        rr = max(1e-9, math.hypot(nx, ny))
        norm_x = -nx / rr
        norm_y = -ny / rr
    else:
        _, cx, cy = _nb_point_to_segment(
            nx, ny,
            wall_arr[hit_idx, 0], wall_arr[hit_idx, 1],
            wall_arr[hit_idx, 2], wall_arr[hit_idx, 3],
        )
        dd = math.hypot(nx - cx, ny - cy)
        if dd > 1e-9:
            norm_x = (nx - cx) / dd
            norm_y = (ny - cy) / dd
        else:
            wx = wall_arr[hit_idx, 2] - wall_arr[hit_idx, 0]
            wy = wall_arr[hit_idx, 3] - wall_arr[hit_idx, 1]
            wl = max(1e-9, math.hypot(wx, wy))
            norm_x = -wy / wl
            norm_y = wx / wl

    rdx = rem * ux
    rdy = rem * uy
    vn = rdx * norm_x + rdy * norm_y
    if vn < 0.0:
        rdx -= vn * norm_x
        rdy -= vn * norm_y
    return nx, ny, True, rdx, rdy


def _make_orthonormal_complex_bank(rng: np.random.Generator, n_patterns: int, dim: int) -> np.ndarray:
    """Generate unit-norm mutually orthogonal unlabeled complex vectors."""
    out = np.zeros((n_patterns, dim), dtype=np.complex128)
    basis_blocks: list[np.ndarray] = []
    n_blocks = (n_patterns + dim - 1) // dim
    for _ in range(n_blocks):
        raw = rng.standard_normal((dim, dim)) + 1j * rng.standard_normal((dim, dim))
        q, _ = np.linalg.qr(raw)
        basis_blocks.append(q.T)
    stacked = np.vstack(basis_blocks)[:n_patterns]
    for i in range(n_patterns):
        nrm = float(np.linalg.norm(stacked[i]))
        out[i] = stacked[i] / max(1e-12, nrm)
    return out


def _canon_edge(c1: tuple[int, int], c2: tuple[int, int]) -> tuple[str, int, int]:
    """Canonical interior grid edge between adjacent cells `c1` and `c2`."""
    i1, j1 = c1
    i2, j2 = c2
    if i1 == i2:
        _require(abs(j1 - j2) == 1, f"Non-adjacent horizontal edge {c1}-{c2}")
        return ("H", i1, min(j1, j2))
    _require(j1 == j2 and abs(i1 - i2) == 1, f"Non-adjacent vertical edge {c1}-{c2}")
    return ("V", min(i1, i2), j1)


def _rot90_cell(cell: tuple[int, int], n_cells: int, times: int) -> tuple[int, int]:
    ci, cj = cell
    for _ in range(times % 4):
        ci, cj = (n_cells - 1 - cj, ci)
    return (ci, cj)


@dataclass
class D423WorldConfig:
    preset: str = "starfish4_causal_hub"
    rotation_rad: float = 0.0
    dish_radius: float = 1.08
    dt_world: float = 0.05
    amoeba_radius: float = 0.036
    wall_half_thickness: float = 0.010
    whisker_range: float = 0.20
    scent_range: float = 0.28
    landmark_range: float = 0.30
    # Physical odometry & gyroscope drift noise (strictly > 0!)
    sigma_odom: float = 0.0040
    sigma_gyro: float = 0.010
    # Metabolic economics
    initial_viability: float = 1.60
    min_viability: float = 0.0
    max_viability: float = 1.90
    think_wait_cost: float = 0.0012
    act_thrust_cost: float = 0.0038
    goal_gain: float = 0.65
    nutrient_gain: float = 0.30
    toxin_penalty: float = -0.36
    toxin_knockback: float = 0.10
    toxin_cooldown_ticks: int = 10
    entity_capture_radius: float = 0.085
    thrust_step_speed: float = 1.48
    max_turn_rad: float = 0.42
    starvation_enabled: bool = True
    permute_banks: bool = True

    def __post_init__(self) -> None:
        _require(self.preset in MAZE_PRESETS, f"Unknown maze preset: {self.preset!r}")
        _require(self.dish_radius > 0.3, "Invalid dish_radius")
        _require(0.01 <= self.amoeba_radius <= 0.10, "Invalid amoeba_radius")
        _require(0.004 <= self.wall_half_thickness <= 0.04, "Invalid wall_half_thickness")
        _require(self.sigma_odom > 0.0 and self.sigma_gyro > 0.0, "Odometry and gyro noise must be > 0")


class SequentialReasoningWorld:
    """
    Strictly egocentric, zero-(x,y)-GPS, tunnel-proof continuous 2D Sequential Reasoning World (`d423`).
    Exposes ONLY an anonymous unit-norm 8D complex `regime_sig` for environmental regime state.
    """

    def __init__(
        self,
        seed: int,
        config: D423WorldConfig | None = None,
    ):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D423WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 94301, self.seed])

        # Unlabeled 4-bank chemical permutation: semantic role -> bank index {0, 1, 2, 3}
        if self.cfg.permute_banks:
            perm_rng = np.random.default_rng([20261129, 94303, self.seed])
            perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        else:
            perm = [0, 1, 2, 3]
        self.bank_perm: tuple[int, int, int, int] = (perm[0], perm[1], perm[2], perm[3])
        self.role_to_bank: dict[str, int] = {
            "goal": perm[0],
            "nutrient": perm[1],
            "toxin": perm[2],
            "trigger": perm[3],
            "decoy_pad": perm[3],   # IDENTICAL anonymous bank to trigger!
            "pad_alpha": perm[3],   # IDENTICAL anonymous bank to pad_beta!
            "pad_beta": perm[3],
        }

        # Mutually orthonormal 16-dim isotropic + 16-dim orientation landmark banks
        tex_rng = np.random.default_rng([20261129, 94307, self.seed])
        self._lm_iso_bank = _make_orthonormal_complex_bank(tex_rng, 24, N_LM_ISO_DIM)
        self._lm_ori_bank = _make_orthonormal_complex_bank(tex_rng, 24, N_LM_ORI_DIM)

        # Mutually orthonormal 8-dim anonymous complex regime signature bank (zero semantic labels!)
        reg_rng = np.random.default_rng([20261129, 94309, self.seed])
        self._regime_bank = _make_orthonormal_complex_bank(reg_rng, MAX_WORLD_REGIMES, N_REGIME_DIM)

        self.walls: list[dict[str, Any]] = []
        self._active_wall_arr: np.ndarray = np.zeros((0, 5), dtype=np.float64)
        self.entities: list[dict[str, Any]] = []
        self.landmarks: list[dict[str, Any]] = []
        self._start_local: tuple[float, float] = (0.0, 0.0)
        self._start_heading_local: float = 0.0
        self._reloc_target_local: tuple[float, float] = (0.0, 0.0)
        self._initial_entities: list[dict[str, Any]] = []
        self._next_wall_id: int = 1
        self._next_ent_id: int = 1
        self._next_lm_id: int = 1
        self.interior_wall_count: int = 0
        self.initial_interior_wall_count: int = 0
        self.maze_grid_n: int = 6

        # World-internal physical state (NEVER exposed in observe()!)
        self.x: float = 0.0
        self.y: float = 0.0
        self.heading: float = 0.0
        self.ego_odom: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self.current_regime: int = 0

        self.viability: float = float(self.cfg.initial_viability)
        self.unclamped_net_viability: float = 0.0
        self.starved: bool = False
        self.step_count: int = 0
        self.last_outcome: float = 0.0
        self.last_wall_contact: bool = False
        self.last_capture_kind: str | None = None
        self.wall_crossings_count: int = 0
        self.ticks_verified_zero_crossings: int = 0
        self.legs_verified_zero_crossings: int = 0

        # Benchmark telemetry (strictly world-internal, NEVER sent to organism!)
        self.trigger_activations: int = 0
        self.trigger_direct_reward_total: float = 0.0
        self.goal_captures: int = 0
        self.nutrient_captures: int = 0
        self.toxin_hits: int = 0
        self.think_ticks: int = 0
        self.act_ticks: int = 0
        self.path_length_total: float = 0.0
        self.capture_steps: list[int] = []
        self.goal_relocated: bool = False

        # SQ1 / SQ2 / SQ6 specific diagnostic trackers
        self.true_causal_wing: int = -1
        self._wing_probe_centers: dict[int, list[tuple[float, float]]] = {}
        self.first_wing_entered: int = -1
        self.secret_order: int = 0          # SQ6: 0 = alpha->beta, 1 = beta->alpha
        self.order_lock_state: str = "init" # "init" | "first_ok" | "unlocked" | "wrong_deadend"

        self._whisker_dists = np.full(N_WHISKERS, float(self.cfg.whisker_range), dtype=np.float64)
        self._setup_preset(self.cfg.preset)
        self._apply_regime_barriers(0)
        self.initial_interior_wall_count = int(self.interior_wall_count)
        self._initial_entities = copy.deepcopy(self.entities)
        self._update_whiskers()

    def _rebuild_active_wall_arr(self) -> None:
        rows = [
            [float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]), float(w["thickness"])]
            for w in self.walls
            if w.get("active", True)
        ]
        if rows:
            self._active_wall_arr = np.asarray(rows, dtype=np.float64)
        else:
            self._active_wall_arr = np.zeros((0, 5), dtype=np.float64)
        self.interior_wall_count = sum(1 for w in self.walls if w.get("is_interior", True) and w.get("active", True))

    def _apply_regime_barriers(self, new_regime: int) -> None:
        self.current_regime = int(new_regime)
        for w in self.walls:
            open_regs = w.get("open_regimes")
            if open_regs is not None:
                w["active"] = (self.current_regime not in open_regs)
        self._rebuild_active_wall_arr()
        self._update_whiskers()

    def _add_wall_local(
        self,
        u1: float,
        v1: float,
        u2: float,
        v2: float,
        *,
        open_regimes: tuple[int, ...] | None = None,
        active: bool = True,
        is_interior: bool = True,
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x1, y1 = _rot_pt(u1, v1, ang)
        x2, y2 = _rot_pt(u2, v2, ang)
        seg = {
            "id": int(self._next_wall_id),
            "x1": float(x1),
            "y1": float(y1),
            "x2": float(x2),
            "y2": float(y2),
            "thickness": float(self.cfg.wall_half_thickness),
            "open_regimes": open_regimes,
            "active": bool(active),
            "is_interior": bool(is_interior),
        }
        self._next_wall_id += 1
        self.walls.append(seg)
        return seg

    def _add_entity_local(
        self,
        kind: str,
        u: float,
        v: float,
        *,
        bank_override: int | None = None,
        value_override: float | None = None,
        from_regime: int = -1,
        to_regime: int = -1,
        pad_label: str = "",
        scent_range_override: float | None = None,
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        if value_override is not None:
            val = float(value_override)
        elif kind == "goal":
            val = float(self.cfg.goal_gain)
        elif kind == "nutrient":
            val = float(self.cfg.nutrient_gain)
        elif kind == "toxin":
            val = float(self.cfg.toxin_penalty)
        else:
            val = 0.0
        bank_idx = int(bank_override) if bank_override is not None else int(self.role_to_bank.get(kind, 0))
        ent = {
            "id": int(self._next_ent_id),
            "kind": str(kind),
            "bank": bank_idx,
            "x": float(x),
            "y": float(y),
            "u_local": float(u),
            "v_local": float(v),
            "value": float(val),
            "active": True,
            "cooldown": 0,
            "from_regime": int(from_regime),
            "to_regime": int(to_regime),
            "pad_label": str(pad_label),
            "scent_range_override": float(scent_range_override) if scent_range_override is not None else None,
        }
        self._next_ent_id += 1
        self.entities.append(ent)
        return ent

    def _add_landmark_local(
        self,
        u: float,
        v: float,
        pattern_idx: int,
        grain_local: float = 0.0,
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        p_idx = int(pattern_idx) % self._lm_iso_bank.shape[0]
        lm = {
            "id": int(self._next_lm_id),
            "x": float(x),
            "y": float(y),
            "u_local": float(u),
            "v_local": float(v),
            "iso_vec": self._lm_iso_bank[p_idx],
            "ori_vec": self._lm_ori_bank[p_idx],
            "grain_ang": _wrap_angle(ang + float(grain_local)),
        }
        self._next_lm_id += 1
        self.landmarks.append(lm)
        return lm

    def _add_outer_box(self, half: float) -> None:
        self._add_wall_local(-half, -half, +half, -half, is_interior=False)
        self._add_wall_local(+half, -half, +half, +half, is_interior=False)
        self._add_wall_local(+half, +half, -half, +half, is_interior=False)
        self._add_wall_local(-half, +half, -half, -half, is_interior=False)

    def _set_start_local(self, u: float, v: float, heading_local: float) -> None:
        self._start_local = (float(u), float(v))
        self._start_heading_local = float(heading_local)
        ang = float(self.cfg.rotation_rad)
        self.x, self.y = _rot_pt(u, v, ang)
        self.heading = _wrap_angle(ang + float(heading_local))

    def _build_grid_walls_from_active_cells(
        self,
        n_cells: int,
        half: float,
        active_cells: set[tuple[int, int]],
        open_edges: set[tuple[str, int, int]],
        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]],
        *,
        flip_u: bool = False,
        flip_v: bool = False,
        transpose: bool = False,
        merge_solid_runs: bool = False,
    ) -> None:
        """
        Zero-gap interior wall builder: every interior grid edge incident to at least one
        active cell that is NOT in `open_edges` becomes either a retractable barrier wall
        (if in `barrier_edges`) or a permanent solid wall!
        """
        cell_w = (2.0 * half) / float(n_cells)

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        v_solid: list[tuple[int, int]] = []
        h_solid: list[tuple[int, int]] = []

        # Vertical interior edges between (ci, cj) and (ci+1, cj)
        for ci in range(n_cells - 1):
            for cj in range(n_cells):
                c1 = (ci, cj)
                c2 = (ci + 1, cj)
                if (c1 not in active_cells) and (c2 not in active_cells):
                    continue
                e = ("V", ci, cj)
                if e in open_edges:
                    continue
                if e in barrier_edges:
                    u = -half + float(ci + 1) * cell_w
                    v1 = -half + float(cj) * cell_w
                    v2 = -half + float(cj + 1) * cell_w
                    p1, p2 = _tx(u, v1), _tx(u, v2)
                    self._add_wall_local(p1[0], p1[1], p2[0], p2[1], open_regimes=barrier_edges[e], is_interior=True)
                else:
                    v_solid.append((ci, cj))

        # Horizontal interior edges between (ci, cj) and (ci, cj+1)
        for ci in range(n_cells):
            for cj in range(n_cells - 1):
                c1 = (ci, cj)
                c2 = (ci, cj + 1)
                if (c1 not in active_cells) and (c2 not in active_cells):
                    continue
                e = ("H", ci, cj)
                if e in open_edges:
                    continue
                if e in barrier_edges:
                    v = -half + float(cj + 1) * cell_w
                    u1 = -half + float(ci) * cell_w
                    u2 = -half + float(ci + 1) * cell_w
                    p1, p2 = _tx(u1, v), _tx(u2, v)
                    self._add_wall_local(p1[0], p1[1], p2[0], p2[1], open_regimes=barrier_edges[e], is_interior=True)
                else:
                    h_solid.append((ci, cj))

        if not merge_solid_runs:
            for ci, cj in v_solid:
                u = -half + float(ci + 1) * cell_w
                p1, p2 = _tx(u, -half + float(cj) * cell_w), _tx(u, -half + float(cj + 1) * cell_w)
                self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)
            for ci, cj in h_solid:
                v = -half + float(cj + 1) * cell_w
                p1, p2 = _tx(-half + float(ci) * cell_w, v), _tx(-half + float(ci + 1) * cell_w, v)
                self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)
        else:
            # Merge contiguous collinear solid segments of length 2 along outer wing spines
            v_set = set(v_solid)
            for ci in range(n_cells - 1):
                cj = 0
                while cj < n_cells:
                    if (ci, cj) not in v_set:
                        cj += 1
                        continue
                    cj_end = cj
                    while (ci, cj_end + 1) in v_set and (cj_end - cj) < 1:
                        cj_end += 1
                    u = -half + float(ci + 1) * cell_w
                    p1 = _tx(u, -half + float(cj) * cell_w)
                    p2 = _tx(u, -half + float(cj_end + 1) * cell_w)
                    self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)
                    cj = cj_end + 1
            h_set = set(h_solid)
            for cj in range(n_cells - 1):
                ci = 0
                while ci < n_cells:
                    if (ci, cj) not in h_set:
                        ci += 1
                        continue
                    ci_end = ci
                    while (ci_end + 1, cj) in h_set and (ci_end - ci) < 1:
                        ci_end += 1
                    v = -half + float(cj + 1) * cell_w
                    p1 = _tx(-half + float(ci) * cell_w, v)
                    p2 = _tx(-half + float(ci_end + 1) * cell_w, v)
                    self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)
                    ci = ci_end + 1

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        self._wing_probe_centers.clear()
        self.true_causal_wing = -1
        self.first_wing_entered = -1
        self.order_lock_state = "init"

        if preset == "starfish4_causal_hub":
            self._build_starfish4_causal_hub()
        elif preset == "deep3floor_chain_maze":
            self._build_deep3floor_chain_maze()
        elif preset == "chasm_bridge_relocation":
            self._build_chasm_bridge_relocation()
        elif preset == "serpentine_6x6_corridor":
            self._build_serpentine_6x6_corridor()
        elif preset == "long_corridor_2stage":
            self._build_long_corridor_2stage()
        elif preset == "order_lock_arena":
            self._build_order_lock_arena()
        else:
            raise ValueError(f"Unsupported preset: {preset!r}")

    # ------------------------------------------------------------------
    # Preset 1 (SQ1): 4-Wing Symmetric Starfish Hub (`Wave 10 Theorem 8`)
    # ------------------------------------------------------------------
    def _build_starfish4_causal_hub(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94311, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        w_star = int(maze_rng.integers(0, 4))
        self.true_causal_wing = w_star

        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        base_wing = [(4, 3), (5, 3), (5, 4), (5, 5)]
        base_entry_hub = (3, 3)

        wings: list[list[tuple[int, int]]] = []
        active_cells: set[tuple[int, int]] = set(hub)
        open_edges: set[tuple[str, int, int]] = {
            _canon_edge((2, 2), (3, 2)),
            _canon_edge((3, 2), (3, 3)),
            _canon_edge((3, 3), (2, 3)),
            _canon_edge((2, 3), (2, 2)),
        }

        for w_idx in range(4):
            q = (w_idx + rot_q) % 4
            w_cells = [_rot90_cell(c, n_cells, q) for c in base_wing]
            h_entry = _rot90_cell(base_entry_hub, n_cells, q)
            wings.append(w_cells)
            active_cells.update(w_cells)
            open_edges.add(_canon_edge(h_entry, w_cells[0]))
            for k in range(len(w_cells) - 1):
                open_edges.add(_canon_edge(w_cells[k], w_cells[k + 1]))

        # Sealed 2x2 Reward Chamber attached to Hub face `rot_q` (shares walls with Wings 0 & 3 -> exact 24 walls!)
        v_hub = _rot90_cell((3, 2), n_cells, rot_q)
        v_c1 = _rot90_cell((4, 2), n_cells, rot_q)
        v_c2 = _rot90_cell((5, 2), n_cells, rot_q)
        v_c3 = _rot90_cell((4, 1), n_cells, rot_q)
        v_c4 = _rot90_cell((5, 1), n_cells, rot_q)
        active_cells.update([v_c1, v_c2, v_c3, v_c4])
        open_edges.add(_canon_edge(v_c1, v_c2))
        open_edges.add(_canon_edge(v_c1, v_c3))
        open_edges.add(_canon_edge(v_c2, v_c4))
        open_edges.add(_canon_edge(v_c3, v_c4))
        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]] = {
            _canon_edge(v_hub, v_c1): (1,),
        }

        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, barrier_edges, merge_solid_runs=False,
        )

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        # Start at exact center of the 2x2 hub with random cardinal heading
        start_hd = float(int(maze_rng.integers(0, 4))) * (0.5 * math.pi)
        self._set_start_local(0.0, 0.0, start_hd)

        # Sealed Goal at far end of Reward Chamber
        gu, gv = _cc(v_c2)
        self._add_entity_local("goal", gu, gv)

        # Sensory-identical zero-reward pads at ALL 4 wing tips; ONLY w* shifts 0 -> 1!
        ang = float(self.cfg.rotation_rad)
        for w_idx, w_cells in enumerate(wings):
            tu, tv = _cc(w_cells[-1])
            if w_idx == w_star:
                self._add_entity_local("trigger", tu, tv, value_override=0.0, from_regime=0, to_regime=1)
            else:
                self._add_entity_local("decoy_pad", tu, tv, value_override=0.0)
            # Record deep wing cells (>= depth 2) in world coords for S1 first-wing accuracy telemetry
            probes: list[tuple[float, float]] = []
            for wc in w_cells[1:]:
                pu, pv = _cc(wc)
                probes.append(_rot_pt(pu, pv, ang))
            self._wing_probe_centers[w_idx] = probes

        # Single central Hub landmark + Reward Chamber landmark (wings remain 100% sensory-identical, zero Hub loops!)
        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)
        lu, lv = _cc(v_c2)
        self._add_landmark_local(lu, lv, 1, grain_local=0.43)

    # ------------------------------------------------------------------
    # Preset 2 (SQ2): 3-Floor Deep Sequential Chain (`Wave 10 Theorem 6 K=2`)
    # ------------------------------------------------------------------
    def _build_deep3floor_chain_maze(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94321, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        w_a_star = int(maze_rng.integers(0, 3))
        self.true_causal_wing = w_a_star

        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        # 4-cell L-wings reaching corners (exact 24 interior walls locked with shared 2x2 Chamber 2!)
        base_wing = [(4, 3), (5, 3), (5, 4), (5, 5)]
        base_entry_hub = (3, 3)

        active_cells: set[tuple[int, int]] = set(hub)
        open_edges: set[tuple[str, int, int]] = {
            _canon_edge((2, 2), (3, 2)),
            _canon_edge((3, 2), (3, 3)),
            _canon_edge((3, 3), (2, 3)),
            _canon_edge((2, 3), (2, 2)),
        }
        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]] = {}

        # 3 sensory-identical open wings (indices 0, 1, 2)
        open_wings: list[list[tuple[int, int]]] = []
        for w_idx in range(3):
            q = (w_idx + rot_q) % 4
            w_cells = [_rot90_cell(c, n_cells, q) for c in base_wing]
            h_entry = _rot90_cell(base_entry_hub, n_cells, q)
            open_wings.append(w_cells)
            active_cells.update(w_cells)
            open_edges.add(_canon_edge(h_entry, w_cells[0]))
            for k in range(len(w_cells) - 1):
                open_edges.add(_canon_edge(w_cells[k], w_cells[k + 1]))

        # Chamber 1 (4th arm, sealed in Regime 0, OPEN in Regimes 1 & 2): holds Trigger B (1 -> 2)
        q_c1 = (3 + rot_q) % 4
        c1_hub = _rot90_cell(base_entry_hub, n_cells, q_c1)
        c1_cells = [_rot90_cell(c, n_cells, q_c1) for c in base_wing]
        active_cells.update(c1_cells)
        barrier_edges[_canon_edge(c1_hub, c1_cells[0])] = (1, 2)
        for k in range(len(c1_cells) - 1):
            open_edges.add(_canon_edge(c1_cells[k], c1_cells[k + 1]))

        # Chamber 2 (2x2 side vault, sealed in Regimes 0 & 1, OPEN ONLY in Regime 2): holds Goal
        v_hub = _rot90_cell((3, 2), n_cells, rot_q)
        v_c1 = _rot90_cell((4, 2), n_cells, rot_q)
        v_c2 = _rot90_cell((5, 2), n_cells, rot_q)
        v_c3 = _rot90_cell((4, 1), n_cells, rot_q)
        v_c4 = _rot90_cell((5, 1), n_cells, rot_q)
        active_cells.update([v_c1, v_c2, v_c3, v_c4])
        open_edges.add(_canon_edge(v_c1, v_c2))
        open_edges.add(_canon_edge(v_c1, v_c3))
        open_edges.add(_canon_edge(v_c2, v_c4))
        open_edges.add(_canon_edge(v_c3, v_c4))
        barrier_edges[_canon_edge(v_hub, v_c1)] = (2,)

        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, barrier_edges, merge_solid_runs=False,
        )

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        start_hd = float(int(maze_rng.integers(0, 4))) * (0.5 * math.pi)
        self._set_start_local(0.0, 0.0, start_hd)

        # Open wings: 1 holds Trigger A (0 -> 1), 2 are sensory-identical zero-reward decoys!
        ang = float(self.cfg.rotation_rad)
        for w_idx, w_cells in enumerate(open_wings):
            tu, tv = _cc(w_cells[-1])
            if w_idx == w_a_star:
                self._add_entity_local("trigger", tu, tv, value_override=0.0, from_regime=0, to_regime=1)
            else:
                self._add_entity_local("decoy_pad", tu, tv, value_override=0.0)
            self._wing_probe_centers[w_idx] = [_rot_pt(*_cc(wc), ang) for wc in w_cells[1:]]

        # Chamber 1 tip holds zero-reward Trigger B (1 -> 2)
        tb_u, tb_v = _cc(c1_cells[-1])
        self._add_entity_local("trigger", tb_u, tb_v, value_override=0.0, from_regime=1, to_regime=2)

        # Chamber 2 far end holds Goal
        gu, gv = _cc(v_c2)
        self._add_entity_local("goal", gu, gv)

        # Single central Hub landmark + Chamber 1 & Chamber 2 landmarks (3 open wings 100% sensory-identical!)
        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)
        for idx_l, c in enumerate([c1_cells[-1], v_c2], start=1):
            lu, lv = _cc(c)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.47 * idx_l)

    # ------------------------------------------------------------------
    # Preset 3 (SQ3): Non-Door Hazard/Chasm Neutralization + Relocation Self-Heal
    # ------------------------------------------------------------------
    def _build_chasm_bridge_relocation(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94331, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        # Stabilizer Wing A (3 cells, West->South): holds zero-reward Stabilizer (0 -> 1)
        wing_a = [_rot90_cell(c, n_cells, rot_q) for c in [(1, 2), (0, 2), (0, 1)]]
        ha_entry = _rot90_cell((2, 2), n_cells, rot_q)
        # Hazard Chasm + Distal Vault (East): barrier neutralizes when regime == 1
        chasm_hub = _rot90_cell((3, 2), n_cells, rot_q)
        vault_cells = [_rot90_cell(c, n_cells, rot_q) for c in [(4, 2), (5, 2), (5, 3)]]
        # Open Lobby Alcove (3 cells, North->West, symmetric distance to Wing A, ALWAYS open on Floor 0 & 1!)
        lobby_hub = _rot90_cell((2, 3), n_cells, rot_q)
        lobby_cells = [_rot90_cell(c, n_cells, rot_q) for c in [(2, 4), (2, 5), (1, 5)]]
        # Small South alcove to keep rich walled corridor geometry (~23-25 interior walls)
        south_hub = _rot90_cell((3, 2), n_cells, rot_q)
        south_cells = [_rot90_cell(c, n_cells, rot_q) for c in [(3, 1), (3, 0), (4, 0)]]

        active_cells: set[tuple[int, int]] = set(hub + wing_a + vault_cells + lobby_cells + south_cells)
        open_edges: set[tuple[str, int, int]] = {
            _canon_edge((2, 2), (3, 2)),
            _canon_edge((3, 2), (3, 3)),
            _canon_edge((3, 3), (2, 3)),
            _canon_edge((2, 3), (2, 2)),
            _canon_edge(ha_entry, wing_a[0]),
            _canon_edge(lobby_hub, lobby_cells[0]),
            _canon_edge(south_hub, south_cells[0]),
        }
        for seq in (wing_a, vault_cells, lobby_cells, south_cells):
            for k in range(len(seq) - 1):
                open_edges.add(_canon_edge(seq[k], seq[k + 1]))

        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]] = {
            _canon_edge(chasm_hub, vault_cells[0]): (1,),
        }

        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, barrier_edges, merge_solid_runs=False,
        )

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        # Start at Hub center facing toward Open Lobby on Life 1 so Life 1 explores Open Lobby on Floor 0!
        lu0, lv0 = _cc(lobby_cells[0])
        self._set_start_local(0.0, 0.0, math.atan2(lv0, lu0))

        # Phase 1 Goal sits inside Distal Vault behind Hazard Chasm (ZERO nutrient distractors!)
        gu, gv = _cc(vault_cells[-1])
        self._add_entity_local("goal", gu, gv)
        # Secret relocation target is Open Lobby tip (exact equal 3-cell distance to Stabilizer -> Thm 4 vs Thm 7!)
        self._reloc_target_local = _cc(lobby_cells[-1])

        # Zero-reward Stabilizer pad in Wing A (0 -> 1)
        su, sv = _cc(wing_a[-1])
        self._add_entity_local("trigger", su, sv, value_override=0.0, from_regime=0, to_regime=1)

        # Single central Hub landmark + Distal Vault landmark (no wing-tip W_seq shortcuts in Open Lobby or Wing A!)
        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)
        lu, lv = _cc(vault_cells[-1])
        self._add_landmark_local(lu, lv, 1, grain_local=0.51)

    # ------------------------------------------------------------------
    # Preset 4 (SQ4): 6x6 25-Wall Serpentine Rat Labyrinth (`Wave 10 Thms 2 & 3`)
    # ------------------------------------------------------------------
    def _build_serpentine_6x6_corridor(self) -> None:
        """
        6x6 spanning-tree labyrinth (EXACT 25 interior walls): a 24-cell winding multi-turn
        main serpentine corridor plus 4 short 3-cell dead-end branches, randomized by
        flip_u, flip_v, transpose, and branch attachment choices per seed!
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94341, self.seed])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        transpose = bool(int(maze_rng.integers(0, 2)) == 1)

        # 26-cell snaking main corridor reaching outer corner (0, 5) (never adjacent across 1 wall to row 2!)
        main_path: list[tuple[int, int]] = [
            (0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0),
            (5, 1), (4, 1), (3, 1), (2, 1), (1, 1), (0, 1),
            (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2),
            (5, 3), (4, 3), (3, 3), (2, 3), (1, 3), (0, 3),
            (0, 4), (0, 5),
        ]
        # Attach remaining 10 cells in rows 4..5 as dead-end spurs (randomized topology variant per seed, exact 35 open edges -> 25 walls!)
        spur_variant = int(maze_rng.integers(0, 2))
        if spur_variant == 0:
            spurs: list[list[tuple[int, int]]] = [
                [(5, 3), (5, 4), (5, 5), (4, 5)],
                [(4, 3), (4, 4), (3, 4), (3, 5)],
                [(2, 3), (2, 4), (2, 5), (1, 5)],
                [(1, 3), (1, 4)],
            ]
        else:
            spurs = [
                [(5, 3), (5, 4), (4, 4), (4, 5), (5, 5)],
                [(3, 3), (3, 4), (3, 5)],
                [(2, 3), (2, 4), (2, 5)],
                [(1, 3), (1, 4), (1, 5)],
            ]

        active_cells: set[tuple[int, int]] = {(ci, cj) for ci in range(n_cells) for cj in range(n_cells)}
        open_edges: set[tuple[str, int, int]] = set()
        for k in range(len(main_path) - 1):
            open_edges.add(_canon_edge(main_path[k], main_path[k + 1]))
        for sp in spurs:
            for k in range(len(sp) - 1):
                open_edges.add(_canon_edge(sp[k], sp[k + 1]))

        _require(len(open_edges) == 35, f"SQ4 spanning tree must have 35 open edges, got {len(open_edges)}")
        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, {},
            flip_u=flip_u, flip_v=flip_v, transpose=transpose, merge_solid_runs=False,
        )

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return _tx(-half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w)

        su, sv = _cc(main_path[0])
        nu, nv = _cc(main_path[1])
        self._set_start_local(su, sv, math.atan2(nv - sv, nu - su))

        gu, gv = _cc(main_path[-1])
        self._add_entity_local("goal", gu, gv)

        # Place 14 distinct mutually orthonormal landmarks every 2 cells along main corridor + branch junctions!
        lm_indices = list(range(0, len(main_path), 2))
        if (len(main_path) - 1) not in lm_indices:
            lm_indices.append(len(main_path) - 1)
        lm_indices = lm_indices[:16]
        for idx_l, p_i in enumerate(lm_indices):
            lu, lv = _cc(main_path[p_i])
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.39 * idx_l)

    # ------------------------------------------------------------------
    # Preset 5 (SQ5): Long-Corridor 2-Stage Causal Maze (`Wave 10 Theorem 1`)
    # ------------------------------------------------------------------
    def _build_long_corridor_2stage(self) -> None:
        """
        6x6 2-stage long-corridor maze (25 interior walls locked):
          Start -> 19-cell winding Floor-0 corridor (with dead-end branches!) ->
          Zero-reward Trigger (0 -> 1) -> Retractable Barrier -> 4-cell Floor-1 Goal Chamber!
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94351, self.seed])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        transpose = bool(int(maze_rng.integers(0, 2)) == 1)

        # 18-cell winding Floor-0 corridor with 5 distributed dead-end branch junctions along its length!
        floor0_path: list[tuple[int, int]] = [
            (0, 0), (1, 0), (1, 1), (2, 1), (2, 0), (3, 0),
            (3, 1), (3, 2), (2, 2), (1, 2), (1, 3), (2, 3),
            (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (5, 2),
        ]
        spurs_f0: list[list[tuple[int, int]]] = [
            [(1, 1), (0, 1), (0, 2), (0, 3)],
            [(3, 0), (4, 0), (5, 0)],
            [(1, 3), (1, 4), (0, 4), (0, 5), (1, 5)],
            [(2, 3), (2, 4), (2, 5), (3, 5)],
            [(3, 3), (3, 4)],
        ]
        # 5-cell sealed Floor-1 Goal Chamber behind barrier at (5,2)-(5,3)
        floor1_chamber: list[tuple[int, int]] = [(5, 3), (5, 4), (4, 4), (4, 5), (5, 5)]

        active_cells: set[tuple[int, int]] = {(ci, cj) for ci in range(n_cells) for cj in range(n_cells)}
        open_edges: set[tuple[str, int, int]] = set()
        for seq in (floor0_path, floor1_chamber) + tuple(spurs_f0):
            for k in range(len(seq) - 1):
                open_edges.add(_canon_edge(seq[k], seq[k + 1]))

        # Add 1 benign loop inside dead-end spur 3 so total locked interior walls = 60 - 35 = 25 exact!
        open_edges.add(_canon_edge((1, 4), (1, 5)))
        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]] = {
            _canon_edge(floor0_path[-1], floor1_chamber[0]): (1,),
        }

        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, barrier_edges,
            flip_u=flip_u, flip_v=flip_v, transpose=transpose, merge_solid_runs=False,
        )

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return _tx(-half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w)

        su, sv = _cc(floor0_path[0])
        nu, nv = _cc(floor0_path[1])
        self._set_start_local(su, sv, math.atan2(nv - sv, nu - su))

        # Zero-reward Trigger at end of Floor-0 corridor (5, 2) -> opens Barrier into Floor-1 Chamber!
        tu, tv = _cc(floor0_path[-1])
        self._add_entity_local("trigger", tu, tv, value_override=0.0, from_regime=0, to_regime=1)

        # Goal inside Floor-1 Chamber at (4, 4) (3 cells past barrier)
        gu, gv = _cc(floor1_chamber[2])
        self._add_entity_local("goal", gu, gv)

        # Distinct mutually orthonormal landmarks along Floor 0 (every 2 cells) + Floor 1 chamber!
        lm_cells: list[tuple[int, int]] = [floor0_path[i] for i in range(0, len(floor0_path), 2)]
        if floor0_path[-1] not in lm_cells:
            lm_cells.append(floor0_path[-1])
        lm_cells.extend([floor1_chamber[0], floor1_chamber[2]])
        for idx_l, c in enumerate(lm_cells[:16]):
            lu, lv = _cc(c)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.41 * idx_l)

    # ------------------------------------------------------------------
    # Preset 6 (SQ6): Generalized Order-Dependent Combination Lock (`alpha -> beta != beta -> alpha`)
    # ------------------------------------------------------------------
    def _build_order_lock_arena(self) -> None:
        """
        Continuous walled 6x6 combination-lock arena (20 interior walls locked):
          - Central 2x2 Hub `{(2,2),(3,2),(3,3),(2,3)}`
          - Wing alpha (4-cell L-wing) holding zero-reward Pad alpha
          - Wing beta (exact 180-deg symmetric 4-cell L-wing) holding zero-reward Pad beta
          - Sealed 2-cell Reward Vault opening ONLY in Regime 2!
          - Secret target order per seed (`0: alpha->beta`, `1: beta->alpha`):
              Correct 1st pad: Regime 0 -> Regime 1 (vault still locked)
              Correct 2nd pad: Regime 1 -> Regime 2 (vault OPENS!)
              Wrong 1st pad:   Regime 0 -> Regime 3 (dead-end! vault permanently locked!)
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94361, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        self.secret_order = int(maze_rng.integers(0, 2))  # 0: alpha->beta, 1: beta->alpha

        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        wing_a = [_rot90_cell(c, n_cells, rot_q) for c in [(1, 2), (0, 2), (0, 1), (0, 0)]]
        ha_entry = _rot90_cell((2, 2), n_cells, rot_q)
        wing_b = [_rot90_cell(c, n_cells, (rot_q + 2) % 4) for c in [(1, 2), (0, 2), (0, 1), (0, 0)]]
        hb_entry = _rot90_cell((2, 2), n_cells, (rot_q + 2) % 4)

        # Sealed 2-cell Vault attached to North face of Hub (symmetric wrt Wing alpha & Wing beta!)
        v_hub = _rot90_cell((2, 3), n_cells, rot_q)
        v_c1 = _rot90_cell((2, 4), n_cells, rot_q)
        v_c2 = _rot90_cell((2, 5), n_cells, rot_q)

        active_cells: set[tuple[int, int]] = set(hub + wing_a + wing_b + [v_c1, v_c2])
        open_edges: set[tuple[str, int, int]] = {
            _canon_edge((2, 2), (3, 2)),
            _canon_edge((3, 2), (3, 3)),
            _canon_edge((3, 3), (2, 3)),
            _canon_edge((2, 3), (2, 2)),
            _canon_edge(ha_entry, wing_a[0]),
            _canon_edge(hb_entry, wing_b[0]),
            _canon_edge(v_c1, v_c2),
        }
        for seq in (wing_a, wing_b):
            for k in range(len(seq) - 1):
                open_edges.add(_canon_edge(seq[k], seq[k + 1]))

        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]] = {
            _canon_edge(v_hub, v_c1): (2,),
        }

        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, barrier_edges, merge_solid_runs=False,
        )

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        # Start at exact Hub center with random cardinal heading
        start_hd = float(int(maze_rng.integers(0, 4))) * (0.5 * math.pi)
        self._set_start_local(0.0, 0.0, start_hd)

        # Two zero-reward combination pads on IDENTICAL anonymous bank
        au, av = _cc(wing_a[-1])
        bu, bv = _cc(wing_b[-1])
        self._add_entity_local("pad_alpha", au, av, value_override=0.0, pad_label="alpha")
        self._add_entity_local("pad_beta", bu, bv, value_override=0.0, pad_label="beta")

        # Sealed Goal inside Vault (opens ONLY in Regime 2!)
        gu, gv = _cc(v_c2)
        self._add_entity_local("goal", gu, gv)

        # Single central Hub landmark + Vault landmark (Wing alpha and Wing beta remain 100% sensory-identical!)
        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)
        lu, lv = _cc(v_c2)
        self._add_landmark_local(lu, lv, 1, grain_local=0.53)

    # ------------------------------------------------------------------
    # Dynamic Interventions (Relocation, Respawn)
    # ------------------------------------------------------------------
    def relocate_goal_to_open_lobby(self) -> bool:
        """Secretly relocate Goal from Distal Vault to Open Lobby reachable on Floor 0 (`SQ3` Phase 2)."""
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(self._reloc_target_local[0], self._reloc_target_local[1], ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            # Remove Phase-1 nutrient sitting at the Open Lobby target
            lst[:] = [e for e in lst if e["kind"] != "nutrient"]
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(self._reloc_target_local[0])
                    e["v_local"] = float(self._reloc_target_local[1])
                    e["active"] = True
                    moved = True
        self.goal_relocated = moved
        # Rotate start heading to point neutrally (into the center/east, equidistant between Wing A & Open Lobby)
        # so neither arm gets an artificial initial-heading bias after relocation!
        self._start_heading_local = _wrap_angle(self._start_heading_local - 0.5 * math.pi)
        return moved

    def respawn_at_start(
        self,
        *,
        jitter_pos: float = 0.020,
        jitter_ang: float = 0.14,
        reset_entities: bool = True,
        reset_viability: bool = True,
        reset_regime: bool = True,
    ) -> None:
        """Respawn organism near Start, resetting regime to 0 and re-locking all barriers."""
        if reset_regime:
            self._apply_regime_barriers(0)
        ang = float(self.cfg.rotation_rad)
        sx, sy = _rot_pt(self._start_local[0], self._start_local[1], ang)
        r_eff = float(self.cfg.amoeba_radius) + float(self.cfg.wall_half_thickness) + 0.012
        nx, ny = sx, sy
        if jitter_pos > 0.0:
            for _ in range(16):
                du = float(self.rng.uniform(-jitter_pos, jitter_pos))
                dv = float(self.rng.uniform(-jitter_pos, jitter_pos))
                cand_x = sx + du
                cand_y = sy + dv
                if math.hypot(cand_x, cand_y) > float(self.cfg.dish_radius) - float(self.cfg.amoeba_radius) - 0.02:
                    continue
                clear = True
                for i in range(self._active_wall_arr.shape[0]):
                    d, _, _ = _nb_point_to_segment(
                        cand_x, cand_y,
                        float(self._active_wall_arr[i, 0]),
                        float(self._active_wall_arr[i, 1]),
                        float(self._active_wall_arr[i, 2]),
                        float(self._active_wall_arr[i, 3]),
                    )
                    if d < r_eff:
                        clear = False
                        break
                if clear:
                    nx, ny = cand_x, cand_y
                    break
        self.x = float(nx)
        self.y = float(ny)
        d_ang = float(self.rng.uniform(-jitter_ang, jitter_ang)) if jitter_ang > 0.0 else 0.0
        self.heading = _wrap_angle(ang + self._start_heading_local + d_ang)
        self.ego_odom = (0.0, 0.0, 0.0)
        self.last_outcome = 0.0
        self.last_wall_contact = False
        self.last_capture_kind = None
        self.first_wing_entered = -1
        self.order_lock_state = "init"
        if reset_entities:
            self.entities = copy.deepcopy(self._initial_entities)
        if reset_viability:
            self.viability = float(self.cfg.initial_viability)
            self.starved = False
        self._update_whiskers()

    # ------------------------------------------------------------------
    # Wall Occlusion & Local Egocentric Sensors
    # ------------------------------------------------------------------
    def _line_blocked_by_walls(self, ax: float, ay: float, bx: float, by: float) -> bool:
        return bool(_nb_any_wall_crossed(ax, ay, bx, by, self._active_wall_arr))

    def _update_whiskers(self) -> None:
        _nb_update_whiskers(
            self._whisker_dists,
            float(self.x),
            float(self.y),
            float(self.heading),
            BODY_RAY_ANGLES,
            float(self.cfg.whisker_range),
            float(self.cfg.dish_radius),
            self._active_wall_arr,
        )

    def observe(self) -> dict[str, Any]:
        """Return strictly egocentric, zero-(x,y)-GPS, unlabeled local sensory observation (11 keys)."""
        self._update_whiskers()
        ox, oy = float(self.x), float(self.y)
        hd = float(self.heading)

        # 1. Wall-occluded short-range scents: (4 unlabeled banks x 8 body-frame receptors)
        base_r_scent = float(self.cfg.scent_range)
        scents = np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64)
        for e in self.entities:
            if not e.get("active", True):
                continue
            r_scent = float(e["scent_range_override"]) if e.get("scent_range_override") is not None else base_r_scent
            ex = float(e["x"])
            ey = float(e["y"])
            dx = ex - ox
            dy = ey - oy
            dist = math.hypot(dx, dy)
            if dist > r_scent:
                continue
            if self._line_blocked_by_walls(ox, oy, ex, ey):
                continue
            bank = int(e["bank"])
            falloff = max(0.0, 1.0 - dist / r_scent)
            falloff = falloff * (0.45 + 0.55 * falloff)
            if dist > 1e-8:
                rel_ang = _wrap_angle(math.atan2(dy, dx) - hd)
                for k in range(N_WHISKERS):
                    ang_diff = float(BODY_RAY_ANGLES[k]) - rel_ang
                    dir_w = max(0.0, math.cos(ang_diff)) ** 2
                    val = falloff * (0.15 + 0.85 * dir_w)
                    if val > scents[bank, k]:
                        scents[bank, k] = val
            else:
                scents[bank, :] = np.maximum(scents[bank, :], falloff)

        # 2. Local unlabeled 32-dim complex landmark sensory bank (16 iso + 16 local ori, wall-occluded!)
        r_lm = float(self.cfg.landmark_range)
        z_lm = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        for lm in self.landmarks:
            lx = float(lm["x"])
            ly = float(lm["y"])
            dx = lx - ox
            dy = ly - oy
            dist = math.hypot(dx, dy)
            if dist > r_lm:
                continue
            if self._line_blocked_by_walls(ox, oy, lx, ly):
                continue
            g_dist = math.exp(-(dist * dist) / (2.0 * 0.115 * 0.115))
            if dist > 1e-8:
                brg_ego = _wrap_angle(math.atan2(dy, dx) - hd)
                brg_mod = 0.88 + 0.12 * math.cos(brg_ego)
            else:
                brg_mod = 1.0
            env = g_dist * brg_mod
            z_lm[0:N_LM_ISO_DIM] += env * lm["iso_vec"]
            ori_rot = complex(math.cos(hd - float(lm["grain_ang"])), math.sin(hd - float(lm["grain_ang"])))
            z_lm[N_LM_ISO_DIM:N_LANDMARK_DIM] += env * ori_rot * lm["ori_vec"]

        # 3. Anonymous unit-norm 8D complex regime signature (ZERO labels or semantics!)
        rsig = self._regime_bank[self.current_regime % MAX_WORLD_REGIMES].copy()

        return {
            "ablation_class": "nonlanguage",
            "step": int(self.step_count),
            "ego_odom": (float(self.ego_odom[0]), float(self.ego_odom[1]), float(self.ego_odom[2])),
            "whiskers": [float(v) for v in self._whisker_dists],
            "whisker_range": float(self.cfg.whisker_range),
            "scents": scents,
            "landmarks": z_lm,
            "viability": float(self.viability),
            "last_outcome": float(self.last_outcome),
            "regime_sig": rsig,
            "starved": bool(self.starved),
        }

    # ------------------------------------------------------------------
    # Mathematically Tunnel-Proof 2-Pass Swept Motion (Per-Leg Verified!)
    # ------------------------------------------------------------------
    def _move_swept(self, dx: float, dy: float) -> bool:
        x0, y0 = float(self.x), float(self.y)
        x1, y1, hit1, rdx, rdy = _nb_sweep_once(
            x0, y0, dx, dy,
            float(self.cfg.amoeba_radius),
            float(self.cfg.dish_radius),
            self._active_wall_arr,
        )
        self.legs_verified_zero_crossings += 1
        if _nb_any_wall_crossed(x0, y0, x1, y1, self._active_wall_arr):
            self.wall_crossings_count += 1
            return True

        hit_any = bool(hit1)
        if hit1 and math.hypot(rdx, rdy) > 1e-9:
            x2, y2, hit2, _, _ = _nb_sweep_once(
                x1, y1, rdx, rdy,
                float(self.cfg.amoeba_radius),
                float(self.cfg.dish_radius),
                self._active_wall_arr,
            )
            self.legs_verified_zero_crossings += 1
            if _nb_any_wall_crossed(x1, y1, x2, y2, self._active_wall_arr):
                self.wall_crossings_count += 1
                self.x, self.y = float(x1), float(y1)
                return True
            hit_any = hit_any or bool(hit2)
        else:
            x2, y2 = x1, y1

        self.x = float(x2)
        self.y = float(y2)
        return hit_any

    def apply_action(self, decision: dict[str, Any]) -> dict[str, Any]:
        """Advance continuous 2D physics strictly from egocentric body-frame motor command."""
        self.step_count += 1
        self.last_capture_kind = None

        if self.starved:
            self.ego_odom = (0.0, 0.0, 0.0)
            self.last_outcome = 0.0
            self.ticks_verified_zero_crossings += 1
            return {
                "step": int(self.step_count),
                "mode": "starved",
                "net_delta": 0.0,
                "outcome_shock": 0.0,
                "cost": 0.0,
                "viability": 0.0,
                "starved": True,
                "wall_contact": False,
                "captured_kind": None,
                "step_disp": 0.0,
            }

        mode = str(decision.get("mode", "act"))
        _require(mode in ("think", "act"), f"Invalid mode: {mode!r}")
        x_prev, y_prev, hd_prev = float(self.x), float(self.y), float(self.heading)
        wall_hit = False

        if mode == "think":
            self.think_ticks += 1
            cost = float(self.cfg.think_wait_cost)
            dtheta_true = 0.0
        else:
            self.act_ticks += 1
            cost = float(self.cfg.act_thrust_cost)
            thrust_ego = decision.get("thrust_ego", (0.0, 0.0))
            u_fwd = float(thrust_ego[0])
            u_lat = float(thrust_ego[1])
            u_mag = math.hypot(u_fwd, u_lat)
            if u_mag > 1.0:
                u_fwd /= u_mag
                u_lat /= u_mag
                u_mag = 1.0

            ch = math.cos(hd_prev)
            sh = math.sin(hd_prev)
            step_scale = float(self.cfg.thrust_step_speed) * float(self.cfg.dt_world)
            dx_cmd = step_scale * (u_fwd * ch - u_lat * sh)
            dy_cmd = step_scale * (u_fwd * sh + u_lat * ch)
            wall_hit = self._move_swept(dx_cmd, dy_cmd)

            if "turn_cmd" in decision and decision["turn_cmd"] is not None:
                raw_turn = float(decision["turn_cmd"])
            elif u_mag > 0.08:
                raw_turn = 0.62 * math.atan2(u_lat, u_fwd)
            else:
                raw_turn = 0.0
            max_t = float(self.cfg.max_turn_rad)
            dtheta_true = max(-max_t, min(max_t, raw_turn))
            self.heading = _wrap_angle(hd_prev + dtheta_true)

        # Telemetry: track first wing entered deeply (SQ1 / SQ2)
        if self.first_wing_entered < 0 and self._wing_probe_centers:
            for w_idx, pts in self._wing_probe_centers.items():
                for px, py in pts:
                    if math.hypot(self.x - px, self.y - py) < 0.115:
                        self.first_wing_entered = int(w_idx)
                        break
                if self.first_wing_entered >= 0:
                    break

        # Entity capture / zero-reward trigger / combination lock / reward checks
        outcome_shock = 0.0
        cap_r = float(self.cfg.entity_capture_radius)

        for e in self.entities:
            if not e.get("active", True):
                continue
            if int(e.get("cooldown", 0)) > 0:
                e["cooldown"] = int(e["cooldown"]) - 1
                continue
            dx_e = float(e["x"]) - self.x
            dy_e = float(e["y"]) - self.y
            d_e = math.hypot(dx_e, dy_e)
            eff_cap = 0.068 if e["kind"] == "toxin" else cap_r
            if d_e <= eff_cap:
                kind = str(e["kind"])
                if kind == "trigger":
                    _require(float(e["value"]) == 0.0, "Trigger MUST have strictly 0.0 direct reward!")
                    self.trigger_direct_reward_total += float(e["value"])
                    if int(e["from_regime"]) == self.current_regime:
                        self.trigger_activations += 1
                        self.last_capture_kind = "trigger"
                        e["active"] = False
                        self._apply_regime_barriers(int(e["to_regime"]))
                elif kind == "decoy_pad":
                    _require(float(e["value"]) == 0.0, "Decoy pad MUST have strictly 0.0 direct reward!")
                    self.trigger_direct_reward_total += float(e["value"])
                    e["cooldown"] = 18
                elif kind in ("pad_alpha", "pad_beta"):
                    _require(float(e["value"]) == 0.0, "Combination pad MUST have strictly 0.0 direct reward!")
                    self.trigger_direct_reward_total += float(e["value"])
                    lbl = str(e["pad_label"])
                    first_req = "alpha" if self.secret_order == 0 else "beta"
                    second_req = "beta" if self.secret_order == 0 else "alpha"
                    if self.current_regime == 0:
                        self.trigger_activations += 1
                        e["cooldown"] = 20
                        if lbl == first_req:
                            self.order_lock_state = "first_ok"
                            self.last_capture_kind = "pad_first_ok"
                            self._apply_regime_barriers(1)
                        else:
                            self.order_lock_state = "wrong_deadend"
                            self.last_capture_kind = "pad_wrong_deadend"
                            self._apply_regime_barriers(3)
                    elif self.current_regime == 1 and lbl == second_req:
                        self.trigger_activations += 1
                        e["cooldown"] = 20
                        self.order_lock_state = "unlocked"
                        self.last_capture_kind = "pad_second_unlock"
                        self._apply_regime_barriers(2)
                elif kind == "goal":
                    val = float(e["value"])
                    outcome_shock += val
                    self.goal_captures += 1
                    self.capture_steps.append(int(self.step_count))
                    self.last_capture_kind = "goal"
                    e["active"] = False
                elif kind == "nutrient":
                    val = float(e["value"])
                    outcome_shock += val
                    self.nutrient_captures += 1
                    self.last_capture_kind = "nutrient"
                    e["active"] = False
                elif kind == "toxin":
                    val = float(e["value"])
                    outcome_shock += val
                    self.toxin_hits += 1
                    self.last_capture_kind = "toxin"
                    e["cooldown"] = int(self.cfg.toxin_cooldown_ticks)
                    if d_e > 1e-8:
                        kb = float(self.cfg.toxin_knockback)
                        self._move_swept(-(dx_e / d_e) * kb, -(dy_e / d_e) * kb)

        # Defense-in-depth net start-to-end chord check
        if _nb_any_wall_crossed(x_prev, y_prev, self.x, self.y, self._active_wall_arr):
            self.wall_crossings_count += 1
            self.x, self.y = x_prev, y_prev
        self.ticks_verified_zero_crossings += 1

        dx_tot = float(self.x) - x_prev
        dy_tot = float(self.y) - y_prev
        step_disp = math.hypot(dx_tot, dy_tot)
        self.path_length_total += step_disp

        ch_p = math.cos(hd_prev)
        sh_p = math.sin(hd_prev)
        ds_fwd_true = dx_tot * ch_p + dy_tot * sh_p
        ds_lat_true = -dx_tot * sh_p + dy_tot * ch_p
        dtheta_act = _wrap_angle(self.heading - hd_prev)

        if mode == "act":
            n_fwd = float(self.rng.normal(0.0, float(self.cfg.sigma_odom)))
            n_lat = float(self.rng.normal(0.0, float(self.cfg.sigma_odom)))
            n_gyr = float(self.rng.normal(0.0, float(self.cfg.sigma_gyro)))
            self.ego_odom = (ds_fwd_true + n_fwd, ds_lat_true + n_lat, dtheta_act + n_gyr)
        else:
            self.ego_odom = (0.0, 0.0, 0.0)

        net_delta = outcome_shock - cost
        self.unclamped_net_viability += net_delta
        self.viability = max(
            float(self.cfg.min_viability),
            min(float(self.cfg.max_viability), self.viability + net_delta),
        )
        if self.cfg.starvation_enabled and self.viability <= float(self.cfg.min_viability) + 1e-12:
            self.viability = 0.0
            self.starved = True

        self.last_outcome = float(outcome_shock)
        self.last_wall_contact = bool(wall_hit)

        return {
            "step": int(self.step_count),
            "mode": mode,
            "net_delta": float(net_delta),
            "outcome_shock": float(outcome_shock),
            "cost": float(cost),
            "viability": float(self.viability),
            "starved": bool(self.starved),
            "wall_contact": bool(wall_hit),
            "captured_kind": self.last_capture_kind,
            "step_disp": float(step_disp),
        }
