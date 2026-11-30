"""
Stage 7 Embodied Coherence Capital, Thermodynamic Habit Pruning & Chiral Strategy 2D Worlds (`d424_world.py`).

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
       `regime_sig` (8-dim anonymous complex regime signal — supports noisy & intermittent
                     partial-observability channels!),
       `starved`.
     NEVER exposes `pos`, `x`, `y`, `heading`, `goal_pos`, `walls`, `door_open`, `key`,
     `bridge`, `stage`, `floor`, `regime_id`, or semantic labels!
  2. Strict Sanitized Consequence Contract (`sanitize_consequence`, `verify_sanitized_cons`):
     Passes ONLY `{"outcome_shock": float, "starved": bool}` into the organism.
  3. Zero Direct Reward on ALL Triggers / Combination Pads / Decoy Pads:
     Enforced at runtime (`trigger_direct_reward_total == 0.0`).
  4. Seven Stage-7 Benchmark Presets (`MAZE_PRESETS`, `CC7-1..CC7-6`):
     - `shortcut_corridor_reloc` (`CC7-1`): 6x6 walled maze with 10-cell Long Outer Loop
       (Phase-1 Goal) + 2-cell Short Inner Corner (Phase-2 relocated Goal) + symmetric spur,
       testing Thermodynamic Habit Pruning & Shortcut Efficiency (`Wave 11 Thm 6`).
     - `multidoor_habit_corridor` (`CC7-2`): 6x6 walled corridor with 3 side chambers; Phase 1
       seals side doors and crystallizes straight-ahead `W_seq` to Far Goal; Phase 2 opens one
       middle side doorway with a closer Goal (while Far Goal stays active), testing Free-Energy /
       Field-SNR Arbitration vs Unconditional `W_seq` habit-blinding.
     - `multiroom_hidden_reloc` (`CC7-3`): 6x6 4-room walled labyrinth with distinct per-room
       landmark subspaces; Goal secretly relocates sequentially across unvisited rooms, testing
       active Sherman-Morrison geometric information gain `I_t` (`Wave 11 Thm 5`).
     - `chiral_labyrinth` (`CC7-4` Primary): 6x6 dense multi-door outer-hall + 4 inner-room
       labyrinth (exact 25 interior walls) with narrow 1-cell side openings, testing emergent
       whisker-coupled chiral wall-gliding vs symmetric whiskers.
     - `open_arena_interior` (`CC7-4` Secondary `S4`): Open box (0 interior walls) with goals
       in the central interior away from outer walls, testing emergent context switching from
       chiral wall-glide back to open-field sweep vs fixed wall-hugging.
     - `shifting_banks_foraging` (`CC7-5`): Symmetric 4-chamber walled hub with all 4 anonymous
       chemical banks active (including real toxin); rewarding bank shifts across 3 phases while
       obsolete banks remain scented 0-reward decoys, testing `Wave 11 Thm 6` shared-pool
       cross-bank capital reallocation vs isolated per-bank clips (`d421 C6` resolution).
     - `noisy_order_lock_arena` (`CC7-6`): 6x6 combination-lock arena (`alpha->beta != beta->alpha`,
       dead-end Regime 3) under noisy, intermittent `regime_sig` (`sigma_reg = 0.72`,
       `dropout_prob = 0.30`), resolving `d423` Fable `N2` & `N3`.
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
N_LANDMARK_DIM = N_LM_ISO_DIM + N_LM_ORI_DIM  # 32: 16 iso + 16 ori
N_REGIME_DIM = 8
MAX_WORLD_REGIMES = 6

# Body-frame angles: 0 = forward, +pi/2 = left, pi = rear, -pi/2 = right
BODY_RAY_ANGLES = np.array([k * (0.25 * math.pi) for k in range(N_WHISKERS)], dtype=np.float64)
BODY_RAY_DIRS = np.stack([np.cos(BODY_RAY_ANGLES), np.sin(BODY_RAY_ANGLES)], axis=1)

MAZE_PRESETS: tuple[str, ...] = (
    "shortcut_corridor_reloc",
    "multidoor_habit_corridor",
    "multiroom_hidden_reloc",
    "chiral_labyrinth",
    "open_arena_interior",
    "shifting_banks_foraging",
    "noisy_order_lock_arena",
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
    "shortcut",
    "detour",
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
    _require(0.0 <= r_nrm <= 6.0, f"regime_sig norm out of physical range: {r_nrm}")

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
class D424WorldConfig:
    preset: str = "shortcut_corridor_reloc"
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
    # Noisy / partial-observability regime sensing (`d423 N2` resolution!)
    regime_noise_std: float = 0.0
    regime_dropout_prob: float = 0.0
    regime_dropout_amp: float = 0.12
    # Metabolic economics
    initial_viability: float = 1.60
    min_viability: float = 0.0
    max_viability: float = 2.00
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
        _require(self.regime_noise_std >= 0.0, "regime_noise_std must be >= 0")
        _require(0.0 <= self.regime_dropout_prob <= 0.9, "Invalid regime_dropout_prob")


class CoherenceCapitalWorld:
    """
    Strictly egocentric, zero-(x,y)-GPS, tunnel-proof continuous 2D World (`d424`).
    Supports noisy/intermittent anonymous 8D complex `regime_sig`, multi-bank shifting
    foraging with active toxins, dynamic doorway openings, and exact per-leg collision verification.
    """

    def __init__(self, seed: int, config: D424WorldConfig | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D424WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 94401, self.seed])
        self._reg_noise_rng = np.random.default_rng([20261129, 94402, self.seed])

        if self.cfg.permute_banks:
            perm_rng = np.random.default_rng([20261129, 94403, self.seed])
            perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        else:
            perm = [0, 1, 2, 3]
        self.bank_perm: tuple[int, int, int, int] = (perm[0], perm[1], perm[2], perm[3])
        self.role_to_bank: dict[str, int] = {
            "goal": perm[0],
            "nutrient": perm[1],
            "toxin": perm[2],
            "trigger": perm[3],
            "decoy_pad": perm[3],
            "pad_alpha": perm[3],
            "pad_beta": perm[3],
            "neutral_scent": perm[1],
        }

        tex_rng = np.random.default_rng([20261129, 94407, self.seed])
        self._lm_iso_bank = _make_orthonormal_complex_bank(tex_rng, 24, N_LM_ISO_DIM)
        self._lm_ori_bank = _make_orthonormal_complex_bank(tex_rng, 24, N_LM_ORI_DIM)

        reg_rng = np.random.default_rng([20261129, 94409, self.seed])
        self._regime_bank = _make_orthonormal_complex_bank(reg_rng, MAX_WORLD_REGIMES, N_REGIME_DIM)

        self.walls: list[dict[str, Any]] = []
        self._active_wall_arr: np.ndarray = np.zeros((0, 5), dtype=np.float64)
        self.entities: list[dict[str, Any]] = []
        self.landmarks: list[dict[str, Any]] = []
        self._start_local: tuple[float, float] = (0.0, 0.0)
        self._start_heading_local: float = 0.0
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
        self.energy_spent_total: float = 0.0
        self.reward_gained_total: float = 0.0
        self.starved: bool = False
        self.step_count: int = 0
        self.last_outcome: float = 0.0
        self.last_wall_contact: bool = False
        self.last_capture_kind: str | None = None
        self.last_capture_tag: str = ""
        self.wall_crossings_count: int = 0
        self.ticks_verified_zero_crossings: int = 0
        self.legs_verified_zero_crossings: int = 0

        # World-internal benchmark telemetry
        self.trigger_activations: int = 0
        self.trigger_direct_reward_total: float = 0.0
        self.goal_captures: int = 0
        self.nutrient_captures: int = 0
        self.toxin_hits: int = 0
        self.obsolete_decoy_visits: int = 0
        self.think_ticks: int = 0
        self.act_ticks: int = 0
        self.path_length_total: float = 0.0
        self.capture_steps: list[int] = []

        # Preset-specific state
        self._shortcut_target_local: tuple[float, float] = (0.0, 0.0)
        self._detour_probes_world: list[tuple[float, float]] = []
        self.detour_zone_entered: bool = False

        self._side_door_walls: list[dict[str, Any]] = []
        self._side_door_goal_locals: list[tuple[float, float]] = []
        self.chosen_side_door_idx: int = 0
        self.captured_side_door_goal: bool = False
        self.captured_far_goal: bool = False

        self._room_goal_locals: list[tuple[float, float]] = []
        self.room_order: list[int] = [0, 1, 2, 3]

        self._labyrinth_goal_locals: list[tuple[float, float]] = []
        self._open_goal_locals: list[tuple[float, float]] = []

        self.foraging_phase: int = 0
        self.foraging_bank_order: tuple[int, int, int, int] = self.bank_perm
        self._chamber_ent_ids: list[int] = []

        self.secret_order: int = 0
        self.order_lock_state: str = "init"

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
        tag: str = "",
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
            "tag": str(tag),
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
        tag: str = "",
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
            "tag": str(tag),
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
        tagged_edges: dict[tuple[str, int, int], str] | None = None,
    ) -> dict[str, dict[str, Any]]:
        cell_w = (2.0 * half) / float(n_cells)
        tag_map = tagged_edges or {}
        tagged_walls: dict[str, dict[str, Any]] = {}

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        for ci in range(n_cells - 1):
            for cj in range(n_cells):
                c1 = (ci, cj)
                c2 = (ci + 1, cj)
                if (c1 not in active_cells) and (c2 not in active_cells):
                    continue
                e = ("V", ci, cj)
                if e in open_edges:
                    continue
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                p1, p2 = _tx(u, v1), _tx(u, v2)
                tg = tag_map.get(e, "")
                seg = self._add_wall_local(
                    p1[0], p1[1], p2[0], p2[1],
                    open_regimes=barrier_edges.get(e),
                    is_interior=True,
                    tag=tg,
                )
                if tg:
                    tagged_walls[tg] = seg

        for ci in range(n_cells):
            for cj in range(n_cells - 1):
                c1 = (ci, cj)
                c2 = (ci, cj + 1)
                if (c1 not in active_cells) and (c2 not in active_cells):
                    continue
                e = ("H", ci, cj)
                if e in open_edges:
                    continue
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                p1, p2 = _tx(u1, v), _tx(u2, v)
                tg = tag_map.get(e, "")
                seg = self._add_wall_local(
                    p1[0], p1[1], p2[0], p2[1],
                    open_regimes=barrier_edges.get(e),
                    is_interior=True,
                    tag=tg,
                )
                if tg:
                    tagged_walls[tg] = seg

        return tagged_walls

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        self.order_lock_state = "init"

        if preset == "shortcut_corridor_reloc":
            self._build_shortcut_corridor_reloc()
        elif preset == "multidoor_habit_corridor":
            self._build_multidoor_habit_corridor()
        elif preset == "multiroom_hidden_reloc":
            self._build_multiroom_hidden_reloc()
        elif preset == "chiral_labyrinth":
            self._build_chiral_labyrinth()
        elif preset == "open_arena_interior":
            self._build_open_arena_interior()
        elif preset == "shifting_banks_foraging":
            self._build_shifting_banks_foraging()
        elif preset == "noisy_order_lock_arena":
            self._build_noisy_order_lock_arena()
        else:
            raise ValueError(f"Unsupported preset: {preset!r}")

    # ------------------------------------------------------------------
    # Preset 1 (CC7-1): Thermodynamic Habit Pruning / Shortcut Relocation
    # ------------------------------------------------------------------
    def _build_shortcut_corridor_reloc(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94411, self.seed])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        transpose = bool(int(maze_rng.integers(0, 2)) == 1)

        # Symmetric T-Junction at (1, 2): East is sealed!
        #   - Start (0, 2) -> Junction (1, 2)
        #   - Branch A (North, 8-cell Long Outer Detour to Phase-1 Goal (4, 1)):
        #     (1,2)->(1,3)->(1,4)->(2,4)->(3,4)->(4,4)->(4,3)->(4,2)->(4,1)
        #   - Branch B (South, 4-cell Short Inner Path to Phase-2 Relocated Goal (3, 0)):
        #     (1,2)->(1,1)->(1,0)->(2,0)->(3,0)
        #   - Short West Spur off (1, 4): (1,4)->(0,4)
        stem = [(0, 2), (1, 2)]
        long_loop = [
            (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2), (4, 1),
        ]
        short_branch = [(1, 2), (1, 1), (1, 0), (2, 0), (3, 0)]
        west_spur = [(1, 4), (0, 4)]

        active_cells: set[tuple[int, int]] = set(stem + long_loop + short_branch + west_spur)
        open_edges: set[tuple[str, int, int]] = set()
        for seq in (stem, long_loop, short_branch, west_spur):
            for k in range(len(seq) - 1):
                open_edges.add(_canon_edge(seq[k], seq[k + 1]))

        # Seal shortcut entrance ("H", 1, 1) during Phase 1 so BOTH arms crystallize the clean
        # 8-cell outer loop habit; open it together with goal relocation at Phase 2 (Tolman shortcut!).
        shortcut_door_edge = _canon_edge((1, 2), (1, 1))
        open_edges.discard(shortcut_door_edge)
        tagged = self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, {},
            flip_u=flip_u, flip_v=flip_v, transpose=transpose,
            tagged_edges={shortcut_door_edge: "shortcut_door"},
        )
        self._shortcut_door_wall = tagged.get("shortcut_door")

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return _tx(-half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w)

        su, sv = _cc((0, 2))
        ju, jv = _cc((1, 2))
        self._set_start_local(su, sv, math.atan2(jv - sv, ju - su))

        # Phase-1 Goal at far end of Long Outer Detour (4, 1)
        gu, gv = _cc((4, 1))
        self._add_entity_local("goal", gu, gv, tag="phase1_far")
        # Phase-2 secret relocation target at closer 4-cell branch tip (3, 0)
        self._shortcut_target_local = _cc((3, 0))

        ang = float(self.cfg.rotation_rad)
        self._detour_probes_world = [_rot_pt(*_cc(c), ang) for c in long_loop[2:]]

        # Perfectly symmetric 1-cell landmarks at (1, 3) (outer) and (1, 1) (short) off Junction (1, 2)!
        lm_cells = [
            (0, 2), (1, 2), (1, 3), (1, 4), (3, 4), (4, 4), (4, 2), (4, 1),
            (1, 1), (1, 0), (2, 0), (3, 0), (0, 4),
        ]
        for idx_l, c in enumerate(lm_cells):
            lu, lv = _cc(c)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.37 * idx_l)

    def relocate_goal_to_shortcut(self) -> bool:
        """Phase-2 relocation for CC7-1: open shortcut doorway and move Goal to closer inner corner."""
        if getattr(self, "_shortcut_door_wall", None) is not None:
            self._shortcut_door_wall["active"] = False
            self._rebuild_active_wall_arr()
            self._update_whiskers()
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(self._shortcut_target_local[0], self._shortcut_target_local[1], ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(self._shortcut_target_local[0])
                    e["v_local"] = float(self._shortcut_target_local[1])
                    e["active"] = True
                    e["tag"] = "phase2_shortcut"
                    moved = True
        return moved

    # ------------------------------------------------------------------
    # Preset 2 (CC7-2): Multi-Door Corridor Habit-Blinding vs SNR Arbitration
    # ------------------------------------------------------------------
    def _build_multidoor_habit_corridor(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94421, self.seed])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        transpose = bool(int(maze_rng.integers(0, 2)) == 1)
        self.chosen_side_door_idx = int(maze_rng.integers(0, 2))  # 0 -> cell (2,1)-(2,2), 1 -> (3,1)-(3,2)

        main_corr = [
            (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1),
            (5, 2), (5, 3), (5, 4), (5, 5),
        ]
        side0 = [(2, 2), (2, 3), (2, 4)]
        side1 = [(3, 2), (3, 3), (3, 4)]
        side2 = [(4, 2), (4, 3), (4, 4)]

        active_cells: set[tuple[int, int]] = set(main_corr + side0 + side1 + side2)
        open_edges: set[tuple[str, int, int]] = set()
        for seq in (main_corr, side0, side1, side2):
            for k in range(len(seq) - 1):
                open_edges.add(_canon_edge(seq[k], seq[k + 1]))

        tagged_edges = {
            _canon_edge((2, 1), (2, 2)): "side_door_0",
            _canon_edge((3, 1), (3, 2)): "side_door_1",
            _canon_edge((4, 1), (4, 2)): "side_door_2",
        }
        tagged_walls = self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, {},
            flip_u=flip_u, flip_v=flip_v, transpose=transpose,
            tagged_edges=tagged_edges,
        )
        self._side_door_walls = [
            tagged_walls["side_door_0"],
            tagged_walls["side_door_1"],
            tagged_walls["side_door_2"],
        ]

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return _tx(-half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w)

        su, sv = _cc((0, 1))
        nu, nv = _cc((1, 1))
        self._set_start_local(su, sv, math.atan2(nv - sv, nu - su))

        # Far Goal at end of main corridor (5, 5) — remains active in BOTH Phase 1 and Phase 2!
        gu, gv = _cc((5, 5))
        self._add_entity_local("goal", gu, gv, tag="far_end")

        self._side_door_goal_locals = [_cc((2, 2)), _cc((3, 2)), _cc((4, 2))]

        lm_cells = [
            (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 3), (5, 5),
            (2, 2), (3, 2), (4, 2),
        ]
        for idx_l, c in enumerate(lm_cells):
            lu, lv = _cc(c)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.41 * idx_l)

    def open_side_doorway_with_closer_goal(self) -> bool:
        """Phase-2 intervention for CC7-2: open one middle side door and place closer Goal behind it."""
        idx = int(self.chosen_side_door_idx)
        self._side_door_walls[idx]["active"] = False
        self._rebuild_active_wall_arr()
        self._update_whiskers()

        du, dv = self._side_door_goal_locals[idx]
        # Place closer Goal right inside the opened doorway with slightly boosted local scent reaching threshold
        ent = self._add_entity_local(
            "goal", du, dv, tag="side_door", scent_range_override=0.33,
        )
        self._initial_entities.append(copy.deepcopy(ent))
        return True

    # ------------------------------------------------------------------
    # Preset 3 (CC7-3): 4-Room Hidden Relocation Labyrinth (Sherman-Morrison I_t)
    # ------------------------------------------------------------------
    def _build_multiroom_hidden_reloc(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94431, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        self.room_order = [int(v) for v in maze_rng.permutation(4)]

        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        rooms_base = [
            ([(0, 4), (1, 4), (0, 5), (1, 5)], (1, 3), (2, 3), (1, 4)),  # NW
            ([(4, 4), (5, 4), (4, 5), (5, 5)], (4, 3), (3, 3), (4, 4)),  # NE
            ([(0, 0), (1, 0), (0, 1), (1, 1)], (1, 2), (2, 2), (1, 1)),  # SW
            ([(4, 0), (5, 0), (4, 1), (5, 1)], (4, 2), (3, 2), (4, 1)),  # SE
        ]

        active_cells: set[tuple[int, int]] = set(hub)
        open_edges: set[tuple[str, int, int]] = {
            _canon_edge((2, 2), (3, 2)),
            _canon_edge((3, 2), (3, 3)),
            _canon_edge((3, 3), (2, 3)),
            _canon_edge((2, 3), (2, 2)),
        }

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        self._room_goal_locals = []
        lm_idx = 1
        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)

        for r_cells_b, door_b, hub_b, entry_b in rooms_base:
            rc = [_rot90_cell(c, n_cells, rot_q) for c in r_cells_b]
            dc = _rot90_cell(door_b, n_cells, rot_q)
            hc = _rot90_cell(hub_b, n_cells, rot_q)
            ec = _rot90_cell(entry_b, n_cells, rot_q)
            active_cells.update(rc)
            active_cells.add(dc)
            open_edges.add(_canon_edge(hc, dc))
            open_edges.add(_canon_edge(dc, ec))
            # Open interior of the 2x2 room
            open_edges.add(_canon_edge(rc[0], rc[1]))
            open_edges.add(_canon_edge(rc[0], rc[2]))
            open_edges.add(_canon_edge(rc[1], rc[3]))
            open_edges.add(_canon_edge(rc[2], rc[3]))
            # Far outer corner of the room is goal target (rc[2] or rc[3] farthest from center)
            far_c = max(rc, key=lambda c: math.hypot(*_cc(c)))
            self._room_goal_locals.append(_cc(far_c))
            # 3 distinct landmarks per room (doorway + entry + far corner) -> orthogonal SM subspaces!
            for lc in (dc, ec, far_c):
                lu, lv = _cc(lc)
                self._add_landmark_local(lu, lv, lm_idx, grain_local=0.43 * lm_idx)
                lm_idx += 1

        self._build_grid_walls_from_active_cells(n_cells, half, active_cells, open_edges, {})

        start_hd = float(int(maze_rng.integers(0, 4))) * (0.5 * math.pi)
        self._set_start_local(0.0, 0.0, start_hd)

        g0u, g0v = self._room_goal_locals[self.room_order[0]]
        self._add_entity_local("goal", g0u, g0v, tag=f"room_{self.room_order[0]}")

    def relocate_goal_to_room(self, room_idx: int) -> bool:
        """Relocate Goal into specified room (`CC7-3` hidden relocation)."""
        r_i = int(room_idx) % len(self._room_goal_locals)
        ang = float(self.cfg.rotation_rad)
        u, v = self._room_goal_locals[r_i]
        nx, ny = _rot_pt(u, v, ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(u)
                    e["v_local"] = float(v)
                    e["active"] = True
                    e["tag"] = f"room_{r_i}"
                    moved = True
        return moved

    # ------------------------------------------------------------------
    # Preset 4 (CC7-4 Primary): Dense Multi-Baffle Labyrinth (Chiral Modes)
    # ------------------------------------------------------------------
    def _build_chiral_labyrinth(self) -> None:
        """
        6x6 multi-baffle & narrow-doorway labyrinth (20 interior walls):
        Alternating 5-cell-wide baffled partitions with offset 1-cell end apertures + nested
        U-baffle alcoves! Symmetric whisker repulsion stalls head-on against flat baffle walls,
        whereas chiral +/-90 deg tangential wall-glide breaks reflection symmetry immediately
        and slides cleanly around every baffle into the offset narrow openings!
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94441, self.seed])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        transpose = bool(int(maze_rng.integers(0, 2)) == 1)

        # Start with ALL interior grid edges open, then close exact 20 baffle walls!
        active_cells: set[tuple[int, int]] = {(ci, cj) for ci in range(n_cells) for cj in range(n_cells)}
        open_edges: set[tuple[str, int, int]] = set()
        for ci in range(n_cells - 1):
            for cj in range(n_cells):
                open_edges.add(("V", ci, cj))
        for ci in range(n_cells):
            for cj in range(n_cells - 1):
                open_edges.add(("H", ci, cj))

        # 4 horizontal staggered baffle walls (each 5 cells long, leaving ONLY a single 1-cell offset aperture!)
        # Row 0-1 baffle: closed on cols 0..4, 1-cell aperture at col 5!
        # Row 2-3 baffle: closed on cols 1..5, 1-cell aperture at col 0!
        # Row 4-5 baffle: closed on cols 0..4, 1-cell aperture at col 5!
        # Plus vertical inner pocket baffles creating narrow 1-cell alcoves!
        closed_baffles = [
            ("H", 0, 0), ("H", 1, 0), ("H", 2, 0), ("H", 3, 0), ("H", 4, 0),
            ("H", 1, 2), ("H", 2, 2), ("H", 3, 2), ("H", 4, 2), ("H", 5, 2),
            ("H", 0, 4), ("H", 1, 4), ("H", 2, 4), ("H", 3, 4), ("H", 4, 4),
            ("V", 2, 1), ("V", 2, 3), ("V", 3, 1), ("V", 3, 3), ("V", 1, 1),
        ]
        for e in closed_baffles:
            open_edges.discard(e)

        self._build_grid_walls_from_active_cells(
            n_cells, half, active_cells, open_edges, {},
            flip_u=flip_u, flip_v=flip_v, transpose=transpose,
        )

        def _tx(u: float, v: float) -> tuple[float, float]:
            if transpose:
                u, v = v, u
            return (-u if flip_u else u), (-v if flip_v else v)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return _tx(-half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w)

        # Start at bottom-left facing North straight toward the first flat baffle wall!
        su, sv = _cc((1, 0))
        nu, nv = _cc((1, 1))
        self._set_start_local(su, sv, math.atan2(nv - sv, nu - su))

        # 3 deep baffled goals on upper tiers behind the offset 1-cell baffle apertures
        cand_goals = [(0, 5), (2, 5), (4, 3)]
        perm_r = [int(v) for v in maze_rng.permutation(len(cand_goals))]
        self._labyrinth_goal_locals = [_cc(cand_goals[idx]) for idx in perm_r]
        gu, gv = self._labyrinth_goal_locals[0]
        self._add_entity_local("goal", gu, gv, tag="labyrinth_room_0")

        lm_cells = [
            (1, 0), (5, 0), (5, 1), (0, 2), (0, 3), (5, 4), (5, 5), (0, 5), (2, 5), (4, 3),
        ]
        for idx_l, c in enumerate(lm_cells):
            lu, lv = _cc(c)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.35 * idx_l)

    def set_labyrinth_goal_index(self, idx: int) -> bool:
        gi = int(idx) % len(self._labyrinth_goal_locals)
        u, v = self._labyrinth_goal_locals[gi]
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(u, v, ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(u)
                    e["v_local"] = float(v)
                    e["active"] = True
                    e["tag"] = f"labyrinth_room_{gi}"
                    moved = True
        return moved

    # ------------------------------------------------------------------
    # Preset 5 (CC7-4 Secondary S4): Open Arena Interior (Context Switching)
    # ------------------------------------------------------------------
    def _build_open_arena_interior(self) -> None:
        half = 0.69
        self.maze_grid_n = 6
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94445, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        ang_q = float(rot_q) * (0.5 * math.pi)
        # Start near an outer wall facing along the wall so fixed wall-hug locks onto the perimeter!
        su, sv = _rot_pt(-0.56, -0.56, ang_q)
        self._set_start_local(su, sv, _wrap_angle(ang_q))

        # Interior goals strictly in the central open field (far from outer walls > 0.50 units!)
        self._open_goal_locals = [
            _rot_pt(0.05, 0.08, ang_q),
            _rot_pt(-0.10, 0.06, ang_q),
            _rot_pt(0.06, -0.10, ang_q),
        ]
        gu, gv = self._open_goal_locals[0]
        self._add_entity_local("goal", gu, gv, tag="open_interior_0")

        lm_pts = [
            (-0.45, -0.45), (0.45, -0.45), (0.45, 0.45), (-0.45, 0.45),
            (0.0, 0.0), (0.0, 0.35), (0.35, 0.0), (-0.35, 0.0), (0.0, -0.35),
        ]
        for idx_l, (lu, lv) in enumerate(lm_pts):
            ru, rv = _rot_pt(lu, lv, ang_q)
            self._add_landmark_local(ru, rv, idx_l, grain_local=0.41 * idx_l)

    def set_open_goal_index(self, idx: int) -> bool:
        gi = int(idx) % len(self._open_goal_locals)
        u, v = self._open_goal_locals[gi]
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(u, v, ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(u)
                    e["v_local"] = float(v)
                    e["active"] = True
                    e["tag"] = f"open_interior_{gi}"
                    moved = True
        return moved

    # ------------------------------------------------------------------
    # Preset 6 (CC7-5): Shifting Multi-Bank Foraging (`Wave 11 Thm 6`, `d421 C6`)
    # ------------------------------------------------------------------
    def _build_shifting_banks_foraging(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94451, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        # 4 exact 2-cell equidistant symmetric chambers around Hub!
        chambers_base = [
            ((3, 3), [(3, 4), (3, 5)]),  # North -> bank_A (Phase 0 reward)
            ((3, 2), [(4, 2), (5, 2)]),  # East  -> bank_B (Phase 1 reward)
            ((2, 2), [(2, 1), (2, 0)]),  # South -> bank_D (Phase 2 reward)
            ((2, 3), [(1, 3), (0, 3)]),  # West  -> bank_tox (Always Toxin!)
        ]

        active_cells: set[tuple[int, int]] = set(hub)
        open_edges: set[tuple[str, int, int]] = {
            _canon_edge((2, 2), (3, 2)),
            _canon_edge((3, 2), (3, 3)),
            _canon_edge((3, 3), (2, 3)),
            _canon_edge((2, 3), (2, 2)),
        }

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        chambers_rot: list[list[tuple[int, int]]] = []
        for h_entry_b, c_list_b in chambers_base:
            he = _rot90_cell(h_entry_b, n_cells, rot_q)
            cl = [_rot90_cell(c, n_cells, rot_q) for c in c_list_b]
            chambers_rot.append(cl)
            active_cells.update(cl)
            open_edges.add(_canon_edge(he, cl[0]))
            open_edges.add(_canon_edge(cl[0], cl[1]))

        self._build_grid_walls_from_active_cells(n_cells, half, active_cells, open_edges, {})

        start_hd = float(int(maze_rng.integers(0, 4))) * (0.5 * math.pi)
        self._set_start_local(0.0, 0.0, start_hd)

        # Assign the 4 permuted unlabeled chemical banks to the 4 symmetric chambers:
        #   bank_A = perm[0], bank_B = perm[1], bank_D = perm[3], bank_tox = perm[2]
        b_a, b_b, b_tox, b_d = self.bank_perm[0], self.bank_perm[1], self.bank_perm[2], self.bank_perm[3]
        self.foraging_bank_order = (b_a, b_b, b_d, b_tox)
        self._chamber_ent_ids = []

        specs = [
            (0, "goal", b_a, float(self.cfg.goal_gain), "bank_A"),
            (1, "neutral_scent", b_b, 0.0, "bank_B"),
            (2, "neutral_scent", b_d, 0.0, "bank_D"),
            (3, "toxin", b_tox, float(self.cfg.toxin_penalty), "bank_tox"),
        ]
        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)
        for ch_idx, kind, b_id, val, tag in specs:
            cu, cv = _cc(chambers_rot[ch_idx][-1])
            ent = self._add_entity_local(
                kind, cu, cv, bank_override=b_id, value_override=val, tag=tag, scent_range_override=0.35,
            )
            self._chamber_ent_ids.append(int(ent["id"]))
            lu, lv = _cc(chambers_rot[ch_idx][0])
            self._add_landmark_local(lu, lv, ch_idx + 1, grain_local=0.52 * (ch_idx + 1))

        self.foraging_phase = 0

    def set_foraging_phase(self, phase_idx: int) -> None:
        """
        Switch active rewarding chemical bank (`CC7-5`, `Wave 11 Thm 6`):
          phase 0: bank_A = goal, bank_B/D = 0-reward neutral_scent, bank_tox = toxin
          phase 1: bank_B = goal, bank_A/D = 0-reward neutral_scent, bank_tox = toxin
          phase 2: bank_D = goal, bank_A/B = 0-reward neutral_scent, bank_tox = toxin
        Obsolete banks STILL emit their unlabeled chemical scent in their chamber (`g_obsolete = 0`)!
        """
        p = int(phase_idx)
        _require(p in (0, 1, 2), f"Invalid foraging phase: {p}")
        self.foraging_phase = p
        active_tag = ("bank_A", "bank_B", "bank_D")[p]
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                tg = str(e.get("tag", ""))
                if tg == "bank_tox":
                    e["kind"] = "toxin"
                    e["value"] = float(self.cfg.toxin_penalty)
                    e["active"] = True
                elif tg == active_tag:
                    e["kind"] = "goal"
                    e["value"] = float(self.cfg.goal_gain)
                    e["active"] = True
                elif tg in ("bank_A", "bank_B", "bank_D"):
                    e["kind"] = "neutral_scent"
                    e["value"] = 0.0
                    e["active"] = True

    # ------------------------------------------------------------------
    # Preset 7 (CC7-6): Noisy Partial-Observability Order-Lock Arena
    # ------------------------------------------------------------------
    def _build_noisy_order_lock_arena(self) -> None:
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94461, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        self.secret_order = int(maze_rng.integers(0, 2))  # 0: alpha->beta, 1: beta->alpha

        hub = [(2, 2), (3, 2), (3, 3), (2, 3)]
        wing_a = [_rot90_cell(c, n_cells, rot_q) for c in [(1, 2), (0, 2), (0, 1), (0, 0)]]
        ha_entry = _rot90_cell((2, 2), n_cells, rot_q)
        wing_b = [_rot90_cell(c, n_cells, (rot_q + 2) % 4) for c in [(1, 2), (0, 2), (0, 1), (0, 0)]]
        hb_entry = _rot90_cell((2, 2), n_cells, (rot_q + 2) % 4)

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
        self._build_grid_walls_from_active_cells(n_cells, half, active_cells, open_edges, barrier_edges)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        start_hd = float(int(maze_rng.integers(0, 4))) * (0.5 * math.pi)
        self._set_start_local(0.0, 0.0, start_hd)

        au, av = _cc(wing_a[-1])
        bu, bv = _cc(wing_b[-1])
        self._add_entity_local("pad_alpha", au, av, value_override=0.0, pad_label="alpha")
        self._add_entity_local("pad_beta", bu, bv, value_override=0.0, pad_label="beta")

        gu, gv = _cc(v_c2)
        self._add_entity_local("goal", gu, gv, tag="vault_goal")

        self._add_landmark_local(0.0, 0.0, 0, grain_local=0.0)
        lu, lv = _cc(v_c2)
        self._add_landmark_local(lu, lv, 1, grain_local=0.53)

    # ------------------------------------------------------------------
    # Respawn
    # ------------------------------------------------------------------
    def respawn_at_start(
        self,
        *,
        jitter_pos: float = 0.018,
        jitter_ang: float = 0.14,
        reset_entities: bool = True,
        reset_viability: bool = True,
        reset_regime: bool = True,
    ) -> None:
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
        self.last_capture_tag = ""
        self.detour_zone_entered = False
        self.captured_side_door_goal = False
        self.captured_far_goal = False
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

        # 2. Local unlabeled 32-dim complex landmark sensory bank (16 iso + 16 ori, wall-occluded!)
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

        # 3. Anonymous 8D complex regime signal (supports noisy & intermittent partial observability!)
        rsig = self._regime_bank[self.current_regime % MAX_WORLD_REGIMES].copy()
        sig_n = float(self.cfg.regime_noise_std)
        drop_p = float(self.cfg.regime_dropout_prob)
        if sig_n > 0.0 or drop_p > 0.0:
            amp_c = 1.0
            if drop_p > 0.0 and float(self._reg_noise_rng.uniform()) < drop_p:
                amp_c = float(self.cfg.regime_dropout_amp)
            rsig = amp_c * rsig
            if sig_n > 0.0:
                scale_c = sig_n / math.sqrt(2.0 * float(N_REGIME_DIM))
                noise_c = scale_c * (
                    self._reg_noise_rng.standard_normal(N_REGIME_DIM)
                    + 1j * self._reg_noise_rng.standard_normal(N_REGIME_DIM)
                )
                rsig = rsig + noise_c
            nrm_r = float(np.linalg.norm(rsig))
            if nrm_r > 5.0:
                rsig = rsig * (5.0 / nrm_r)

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
        self.last_capture_tag = ""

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

        # World-internal detour probe check (CC7-1)
        if not self.detour_zone_entered and self._detour_probes_world:
            for px, py in self._detour_probes_world:
                if math.hypot(self.x - px, self.y - py) < 0.115:
                    self.detour_zone_entered = True
                    break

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
                tg = str(e.get("tag", ""))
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
                elif kind == "neutral_scent":
                    _require(float(e["value"]) == 0.0, "Neutral scent MUST have strictly 0.0 direct reward!")
                    self.obsolete_decoy_visits += 1
                    self.last_capture_kind = "neutral_scent"
                    self.last_capture_tag = tg
                    e["cooldown"] = 14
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
                    self.last_capture_tag = tg
                    if tg == "side_door":
                        self.captured_side_door_goal = True
                    elif tg == "far_end":
                        self.captured_far_goal = True
                    e["active"] = False
                elif kind == "nutrient":
                    val = float(e["value"])
                    outcome_shock += val
                    self.nutrient_captures += 1
                    self.last_capture_kind = "nutrient"
                    self.last_capture_tag = tg
                    e["active"] = False
                elif kind == "toxin":
                    val = float(e["value"])
                    outcome_shock += val
                    self.toxin_hits += 1
                    self.last_capture_kind = "toxin"
                    self.last_capture_tag = tg
                    e["cooldown"] = int(self.cfg.toxin_cooldown_ticks)
                    if d_e > 1e-8:
                        kb = float(self.cfg.toxin_knockback)
                        self._move_swept(-(dx_e / d_e) * kb, -(dy_e / d_e) * kb)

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

        self.energy_spent_total += cost
        self.reward_gained_total += outcome_shock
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
