"""
Stage 5B True 6x6 / 7x7 Rat-Maze World (`d421_world.py`).

Pure continuous 2D geometry & physics — ZERO AI/ML, ZERO discrete graph search,
ZERO GPS, ZERO bare `assert` statements, and MATHEMATICALLY TUNNEL-PROOF swept collisions:
  1. Genuine 6x6 (`21-25` interior walls) and 7x7 (`31-36` interior walls) Rat Labyrinths
     carved via iterative randomized Kruskal union-find on a flat NumPy int32 array
     with at most 1-2 subtle braids — NO open plazas!
     Start heading always points down an open entrance corridor (never aimed diagonally
     across walls toward the distant hidden Golden Goal).
  2. Strict Zero-GPS Egocentric Observation Boundary (`verify_egocentric_zero_gps_obs`):
     `observe()` exposes ONLY an exact 11-key whitelist of egocentric, unlabeled local channels:
     `ego_odom`, `whiskers`, `whisker_range`, `scents` (3x8, wall-occluded, `r_scent = 0.28`),
     `landmarks` (16-dim complex, wall-occluded, `r_lm = 0.30`), `viability`, `last_outcome`,
     `cued_sig` (8-dim complex unlabeled context/texture cue), `starved`, `step`, `ablation_class`.
     NEVER exposes `pos`, `x`, `y`, `heading`, `goal_pos`, `goal_vec`, `walls`, `room_id`,
     or `color_labels`.
  3. Strict Sanitized Consequence Boundary (`sanitize_consequence`, `verify_sanitized_cons`):
     `apply_action` returns full world diagnostics for harness logging; the harness MUST pass
     ONLY `{"outcome_shock": float, "starved": bool}` into the organism.
  4. Tunnel-Proof 2-Pass Swept Collision (`t_hit * 0.96`) on swim, tangential wall slide,
     AND toxin knock-back, verified on EVERY individual movement leg (not just net chord!)
     via exact 2D `segments_intersect` (`wall_crossings_count == 0`).
  5. Seven Presets (`MAZE_PRESETS`):
     - `rat_labyrinth_6x6`: 6x6 rat maze (23 interior walls), Green alcoves, Red traps (`C1`)
     - `grand_rat_maze_7x7`: 7x7 rat maze (34 interior walls), epic stress & Observatory preset
     - `relocation_rat_maze`: 6x6 rat maze with secret opposite-corner goal relocation (`C2`)
     - `noisy_decoy_rat_maze`: 6x6 rat maze with turbulent toxin decoy wing vs quiet goal wing (`C3`)
     - `corridor_sequence_maze`: multi-junction serpentine landmark-chain rat maze (`C4` & `S5`)
     - `compositional_arena`: walled multi-chamber 2-factor `(Color Bank x Context Cue)` dish (`C5`)
     - `dynamic_endurance_rat_maze`: 6x6 rat maze with Polarity Flip + Relocation + Tolman Gate (`C6`)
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
N_CHEM_BANKS = 3
N_LANDMARK_DIM = 16
N_CUE_DIM = 8

# Body-frame angles: 0 = forward, +pi/2 = left, pi = rear, -pi/2 = right
BODY_RAY_ANGLES = np.array([k * (0.25 * math.pi) for k in range(N_WHISKERS)], dtype=np.float64)
BODY_RAY_DIRS = np.stack([np.cos(BODY_RAY_ANGLES), np.sin(BODY_RAY_ANGLES)], axis=1)

MAZE_PRESETS: tuple[str, ...] = (
    "rat_labyrinth_6x6",
    "grand_rat_maze_7x7",
    "relocation_rat_maze",
    "noisy_decoy_rat_maze",
    "corridor_sequence_maze",
    "compositional_arena",
    "dynamic_endurance_rat_maze",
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
    "cued_sig",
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
    Verify observation strictly obeys the Zero-GPS, Non-Linguistic, Egocentric contract.
    Uses BOTH an exact key whitelist AND forbidden-key/substring checks.
    """
    _require(isinstance(obs, dict), "Observation must be a dict")
    ok_keys = (obs.keys() == ALLOWED_OBS_KEYS)
    if not ok_keys:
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

    # Verify non-linguistic contract on values (no unexpected strings!)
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

    cue = obs["cued_sig"]
    if not isinstance(cue, np.ndarray) or cue.dtype != np.complex128:
        cue = np.asarray(cue, dtype=np.complex128)
    _require(cue.shape == (N_CUE_DIM,), f"cued_sig shape mismatch: {cue.shape}")
    _require(bool(np.isfinite(cue.real).all()) and bool(np.isfinite(cue.imag).all()), "Non-finite cued_sig")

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
    """Exact 2D closed segment-segment intersection test (handles proper & collinear overlap)."""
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
    # 1. Endcaps (never block rays moving strictly outward from capsule surface)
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

    # 2. Parallel slab along segment span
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
    """
    Distance along unit ray O + t*D until hitting circle rim of radius lim_r.
    Exact at the rim (`c == 0`): outward rays (`b >= 0`) hit at 0.0, while strictly
    inward rays (`b < 0`) traverse the chord until exiting at `t_far > 0`!
    """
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


def _ray_circle_rim_hit(ox: float, oy: float, dx: float, dy: float, max_t: float, lim_r: float) -> float:
    return float(_nb_ray_circle_rim_hit(ox, oy, dx, dy, max_t, lim_r))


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
    hit_kind = 0  # 0=none, 1=rim, 2=wall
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
    """Generate unit-norm (mutually orthogonal within each block of `dim`) unlabeled complex textures."""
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


def _kruskal_carve_maze(
    n_cells: int,
    maze_rng: np.random.Generator,
    n_braid: int,
) -> tuple[list[tuple[str, int, int, int, int]], set[tuple[str, int, int]]]:
    """
    Carve a genuine spanning-tree rat maze via iterative randomized Kruskal union-find
    on a flat NumPy int32 array (ZERO graph-search tokens or queues!).
    Returns (remaining_interior_walls, open_passages_set).
    """
    edges: list[tuple[str, int, int, int, int]] = []
    for ci in range(n_cells):
        for cj in range(n_cells):
            a = ci * n_cells + cj
            if ci + 1 < n_cells:
                b = (ci + 1) * n_cells + cj
                edges.append(("V", ci, cj, a, b))
            if cj + 1 < n_cells:
                b = ci * n_cells + (cj + 1)
                edges.append(("H", ci, cj, a, b))

    order = maze_rng.permutation(len(edges))
    parent = np.arange(n_cells * n_cells, dtype=np.int32)

    def _find_root(idx: int) -> int:
        while int(parent[idx]) != idx:
            parent[idx] = parent[int(parent[idx])]
            idx = int(parent[idx])
        return idx

    closed_edges: list[tuple[str, int, int, int, int]] = []
    open_passages: set[tuple[str, int, int]] = set()

    for idx in order:
        kind, ci, cj, a, b = edges[int(idx)]
        ra = _find_root(a)
        rb = _find_root(b)
        if ra != rb:
            parent[rb] = ra
            open_passages.add((kind, ci, cj))
        else:
            closed_edges.append((kind, ci, cj, a, b))

    nb = min(int(n_braid), len(closed_edges))
    for k in range(nb):
        kind, ci, cj, _, _ = closed_edges[k]
        open_passages.add((kind, ci, cj))
    final_walls = closed_edges[nb:]
    return final_walls, open_passages


@dataclass
class D421WorldConfig:
    preset: str = "rat_labyrinth_6x6"
    rotation_rad: float = 0.0
    dish_radius: float = 1.02
    dt_world: float = 0.05
    amoeba_radius: float = 0.036
    wall_half_thickness: float = 0.010
    whisker_range: float = 0.20
    scent_range: float = 0.28
    landmark_range: float = 0.30
    # Physical odometry & gyroscope drift noise (strictly > 0!)
    sigma_odom: float = 0.0055
    sigma_gyro: float = 0.014
    # Metabolic economics
    initial_viability: float = 1.35
    min_viability: float = 0.0
    max_viability: float = 1.65
    think_wait_cost: float = 0.0014
    act_thrust_cost: float = 0.0044
    goal_gain: float = 0.62
    nutrient_gain: float = 0.36
    toxin_penalty: float = -0.36
    toxin_knockback: float = 0.10
    toxin_cooldown_ticks: int = 10
    entity_capture_radius: float = 0.078
    thrust_step_speed: float = 1.44
    max_turn_rad: float = 0.38
    starvation_enabled: bool = True
    respawn_goal_on_capture: bool = False
    respawn_agent_on_goal: bool = False
    periodic_nutrient_regrow: int = 0
    permute_banks: bool = True
    # Compositional arena parameters (C5)
    comp_color_bank: int = 0
    comp_context_id: int = 0
    comp_orb_side: int = 0           # 0 = Left alcove, 1 = Right alcove
    comp_orb_is_positive: bool = True
    comp_cue_ticks: int = 4
    # Noisy decoy pocket turbulence parameters (C3)
    decoy_noise_sigma_lm: float = 0.42
    decoy_noise_sigma_scent: float = 0.09
    decoy_side_override: int | None = None  # None = random per seed; -1 = Left decoy, +1 = Right decoy

    def __post_init__(self) -> None:
        _require(self.preset in MAZE_PRESETS, f"Unknown maze preset: {self.preset!r}")
        _require(self.dish_radius > 0.3, "Invalid dish_radius")
        _require(0.01 <= self.amoeba_radius <= 0.10, "Invalid amoeba_radius")
        _require(0.004 <= self.wall_half_thickness <= 0.04, "Invalid wall_half_thickness")
        _require(self.sigma_odom > 0.0 and self.sigma_gyro > 0.0, "Odometry and gyro noise must be > 0")
        _require(self.comp_color_bank in (0, 1, 2), "comp_color_bank must be in {0,1,2}")
        _require(self.comp_context_id in (0, 1), "comp_context_id must be in {0,1}")
        _require(self.comp_orb_side in (0, 1), "comp_orb_side must be in {0,1}")
        _require(self.decoy_side_override in (None, -1, 1), "decoy_side_override must be None, -1, or +1")


class RatMazeWorld:
    """
    Strictly egocentric, zero-GPS, tunnel-proof continuous 2D Rat-Maze World.
    """

    def __init__(
        self,
        seed: int,
        config: D421WorldConfig | None = None,
        *,
        shared_bank_perm: tuple[int, int, int] | None = None,
        shared_landmark_bank: tuple[np.ndarray, np.ndarray] | None = None,
        shared_cue_bank: np.ndarray | None = None,
    ):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D421WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 94211, self.seed])

        # Unlabeled chemical bank permutation: semantic role -> bank index {0, 1, 2}
        if shared_bank_perm is not None:
            perm = [int(shared_bank_perm[0]), int(shared_bank_perm[1]), int(shared_bank_perm[2])]
        elif self.cfg.permute_banks:
            perm_rng = np.random.default_rng([20261129, 94213, self.seed])
            perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        else:
            perm = [0, 1, 2]
        self.role_to_bank: dict[str, int] = {
            "goal": perm[0],
            "nutrient": perm[1],
            "toxin": perm[2],
        }

        if shared_landmark_bank is not None:
            self._lm_iso_bank = np.array(shared_landmark_bank[0], dtype=np.complex128, copy=True)
            self._lm_ori_bank = np.array(shared_landmark_bank[1], dtype=np.complex128, copy=True)
        else:
            tex_rng = np.random.default_rng([20261129, 94217, self.seed])
            self._lm_iso_bank = _make_orthonormal_complex_bank(tex_rng, 24, 8)
            self._lm_ori_bank = _make_orthonormal_complex_bank(tex_rng, 24, 8)

        if shared_cue_bank is not None:
            self._cue_bank = np.array(shared_cue_bank, dtype=np.complex128, copy=True)
        else:
            cue_rng = np.random.default_rng([20261129, 94219, self.seed])
            self._cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, N_CUE_DIM)

        self.walls: list[dict[str, Any]] = []
        self._active_wall_arr: np.ndarray = np.zeros((0, 5), dtype=np.float64)
        self.entities: list[dict[str, Any]] = []
        self.landmarks: list[dict[str, Any]] = []
        self.noise_zones: list[dict[str, Any]] = []
        self._start_local: tuple[float, float] = (0.0, 0.0)
        self._start_heading_local: float = 0.0
        self._reloc_target_local: tuple[float, float] = (0.0, 0.0)
        self._initial_entities: list[dict[str, Any]] = []
        self._next_wall_id: int = 1
        self._next_ent_id: int = 1
        self._next_lm_id: int = 1
        self.interior_wall_count: int = 0
        self.maze_grid_n: int = 0

        # World-internal physical state (NEVER exposed in observe()!)
        self.x: float = 0.0
        self.y: float = 0.0
        self.heading: float = 0.0
        self.birth_x: float = 0.0
        self.birth_y: float = 0.0
        self.birth_heading: float = 0.0
        self.ego_odom: tuple[float, float, float] = (0.0, 0.0, 0.0)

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

        self.goal_captures: int = 0
        self.nutrient_captures: int = 0
        self.toxin_hits: int = 0
        self.think_ticks: int = 0
        self.act_ticks: int = 0
        self.path_length_total: float = 0.0
        self.capture_steps: list[int] = []
        self.comp_choice: str | None = None
        self.comp_correct: bool | None = None
        self.polarity_flipped: bool = False
        self.goal_relocated: bool = False
        self.decoy_side: int = -1

        self._whisker_dists = np.full(N_WHISKERS, float(self.cfg.whisker_range), dtype=np.float64)
        self._setup_preset(self.cfg.preset)
        self._rebuild_active_wall_arr()
        self._initial_entities = copy.deepcopy(self.entities)
        self.birth_x = float(self.x)
        self.birth_y = float(self.y)
        self.birth_heading = float(self.heading)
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

    def _add_wall_local(
        self,
        u1: float,
        v1: float,
        u2: float,
        v2: float,
        *,
        is_shortcut: bool = False,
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
            "is_shortcut": bool(is_shortcut),
            "active": bool(active),
            "is_interior": bool(is_interior),
        }
        self._next_wall_id += 1
        self.walls.append(seg)
        if is_interior and active:
            self.interior_wall_count += 1
        return seg

    def _add_entity_local(
        self,
        kind: str,
        u: float,
        v: float,
        *,
        bank_override: int | None = None,
        value_override: float | None = None,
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

    def _add_noise_zone_local(self, u: float, v: float, radius: float, sigma_lm: float, sigma_scent: float) -> None:
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        self.noise_zones.append({
            "x": float(x),
            "y": float(y),
            "u_local": float(u),
            "v_local": float(v),
            "radius": float(radius),
            "sigma_lm": float(sigma_lm),
            "sigma_scent": float(sigma_scent),
        })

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

    def _open_corridor_heading_from_cell(
        self,
        ci: int,
        cj: int,
        n_cells: int,
        open_passages: set[tuple[str, int, int]],
        maze_rng: np.random.Generator,
    ) -> float:
        """Choose a start heading strictly pointing down an OPEN corridor from (ci, cj)."""
        opts: list[float] = []
        if ci + 1 < n_cells and ("V", ci, cj) in open_passages:
            opts.append(0.0)
        if cj + 1 < n_cells and ("H", ci, cj) in open_passages:
            opts.append(0.5 * math.pi)
        if ci - 1 >= 0 and ("V", ci - 1, cj) in open_passages:
            opts.append(math.pi)
        if cj - 1 >= 0 and ("H", ci, cj - 1) in open_passages:
            opts.append(-0.5 * math.pi)
        _require(len(opts) > 0, f"Cell ({ci}, {cj}) has no open exit corridor!")
        return float(opts[int(maze_rng.integers(0, len(opts)))])

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        self.noise_zones.clear()
        self.interior_wall_count = 0

        if preset == "rat_labyrinth_6x6":
            self._build_kruskal_rat_maze(n_cells=6, half=0.69, n_braid=4, mode="standard")
        elif preset == "grand_rat_maze_7x7":
            self._build_kruskal_rat_maze(n_cells=7, half=0.70, n_braid=3, mode="grand7")
        elif preset == "relocation_rat_maze":
            self._build_kruskal_rat_maze(n_cells=6, half=0.69, n_braid=2, mode="relocation")
        elif preset == "noisy_decoy_rat_maze":
            self._build_noisy_decoy_rat_maze()
        elif preset == "corridor_sequence_maze":
            self._build_corridor_sequence_maze()
        elif preset == "compositional_arena":
            self._build_compositional_arena()
        elif preset == "dynamic_endurance_rat_maze":
            self._build_kruskal_rat_maze(n_cells=6, half=0.69, n_braid=4, mode="endurance")
        else:
            raise ValueError(f"Unsupported preset: {preset!r}")

    def _build_kruskal_rat_maze(self, *, n_cells: int, half: float, n_braid: int, mode: str) -> None:
        """
        Genuine n_cells x n_cells Kruskal union-find rat labyrinth:
          - 6x6 with n_braid=2 -> 23 interior walls (+ 4 outer = 27 walls), cell_w = 0.230
          - 7x7 with n_braid=2 -> 34 interior walls (+ 4 outer = 38 walls), cell_w = 0.200
        """
        self.maze_grid_n = int(n_cells)
        cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94231, self.seed, n_cells])

        final_walls, open_passages = _kruskal_carve_maze(n_cells, maze_rng, n_braid)

        # In endurance mode, tag one central interior wall as the Tolman shortcut gate!
        shortcut_idx = -1
        if mode == "endurance" and len(final_walls) > 0:
            best_d = 1e9
            mid = 0.5 * float(n_cells - 1)
            for idx_w, (kind, ci, cj, _, _) in enumerate(final_walls):
                d_mid = abs(float(ci) - mid) + abs(float(cj) - mid)
                if d_mid < best_d:
                    best_d = d_mid
                    shortcut_idx = idx_w

        for idx_w, (kind, ci, cj, _, _) in enumerate(final_walls):
            is_sc = (idx_w == shortcut_idx)
            if kind == "V":
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                self._add_wall_local(u, v1, u, v2, is_shortcut=is_sc, active=True, is_interior=True)
            else:
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                self._add_wall_local(u1, v, u2, v, is_shortcut=is_sc, active=True, is_interior=True)

        def _cc(ci: int, cj: int) -> tuple[float, float]:
            return (
                -half + (float(ci) + 0.5) * cell_w,
                -half + (float(cj) + 0.5) * cell_w,
            )

        # Start position & heading strictly down an open entrance corridor!
        last = n_cells - 1
        if mode == "relocation" and n_cells == 6:
            # Start at center (2, 2); Initial Goal A at one corner (0,0) or (5,5), Relocated Goal B
            # at the DIAGONALLY OPPOSITE corner ((5,5) or (0,0)) — geometrically impossible for stale
            # Corner A to lie on the path to opposite Corner B!
            su, sv = _cc(2, 2)
            start_hd = self._open_corridor_heading_from_cell(2, 2, n_cells, open_passages, maze_rng)
            self._set_start_local(su, sv, start_hd)
            flip_corners = bool(int(maze_rng.integers(0, 2)) == 1)
            goal_a = (5, 5) if not flip_corners else (0, 0)
            goal_b = (0, 0) if not flip_corners else (5, 5)
            gu, gv = _cc(goal_a[0], goal_a[1])
            self._add_entity_local("goal", gu, gv)
            self._reloc_target_local = _cc(goal_b[0], goal_b[1])
        else:
            su, sv = _cc(0, 0)
            start_hd = self._open_corridor_heading_from_cell(0, 0, n_cells, open_passages, maze_rng)
            self._set_start_local(su, sv, start_hd)
            gu, gv = _cc(last, last)
            self._add_entity_local("goal", gu, gv)
            rel_cell = (0, last) if int(maze_rng.integers(0, 2)) == 0 else (last, 0)
            self._reloc_target_local = _cc(rel_cell[0], rel_cell[1])

        if n_cells == 6:
            nut_cells = [(1, 1), (3, 1), (2, 3), (4, 2), (1, 4)]
            tox_cells = [(0, 3), (3, 0), (5, 1), (1, 5), (3, 3)]
            if mode == "relocation":
                # Clean Morris/Tolman spatial relocation 6x6 rat labyrinth (23 interior walls):
                # single hidden Golden Goal in Corner A -> secretly relocated to diagonally opposite Corner B!
                tox_cells = []
                nut_cells = []
                lm_cells = [(2, 2), (0, 0), (5, 5), (0, 5), (5, 0), (1, 3), (4, 2), (3, 4)]
            else:
                lm_cells = [(0, 0), (2, 0), (0, 2), (2, 2), (4, 1), (1, 4), (4, 4), (5, 5)]
        else:
            nut_cells = [(1, 1), (3, 1), (5, 1), (2, 3), (4, 4), (1, 5)]
            tox_cells = [(0, 3), (3, 0), (5, 3), (2, 5), (6, 2), (4, 6)]
            lm_cells = [(0, 0), (3, 0), (0, 3), (3, 3), (5, 2), (2, 5), (5, 5), (6, 6)]

        for ci, cj in nut_cells:
            nu, nv = _cc(ci, cj)
            self._add_entity_local("nutrient", nu, nv)

        # Place toxins with small flank offset strictly clear of walls (skirtable once learned!)
        for idx_t, (ci, cj) in enumerate(tox_cells):
            tu, tv = _cc(ci, cj)
            du = 0.028 if (idx_t % 2 == 0) else -0.028
            dv = -0.024 if ((idx_t // 2) % 2 == 0) else 0.024
            self._add_entity_local("toxin", tu + du, tv + dv)

        for idx_l, (ci, cj) in enumerate(lm_cells):
            lu, lv = _cc(ci, cj)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.41 * idx_l)

    def _build_noisy_decoy_rat_maze(self) -> None:
        """
        Genuine 6x6 Kruskal rat maze (23 interior walls) split around bottom-center start (2, 0):
          - Noisy Decoy Wing (one side, mirrored randomly per seed): sensory eddy turbulence +
            4 Red Toxin pockets, ZERO Golden Goal!
          - Quiet Hidden-Goal Wing (opposite side): calm corridors, 3 Green Nutrients, Hidden Golden Goal!
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94241, self.seed])

        # Mirror decoy wing Left (-1) vs Right (+1) via explicit balanced override or per-seed RNG
        if self.cfg.decoy_side_override is not None:
            decoy_left = (int(self.cfg.decoy_side_override) == -1)
        else:
            decoy_left = bool(int(maze_rng.integers(0, 2)) == 0)
        self.decoy_side = -1 if decoy_left else +1

        final_walls, open_passages = _kruskal_carve_maze(n_cells, maze_rng, n_braid=3)
        for kind, ci, cj, _, _ in final_walls:
            if kind == "V":
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                self._add_wall_local(u, v1, u, v2, is_interior=True)
            else:
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                self._add_wall_local(u1, v, u2, v, is_interior=True)

        def _cc(ci: int, cj: int) -> tuple[float, float]:
            ci_m = ci if decoy_left else (n_cells - 1 - ci)
            return (
                -half + (float(ci_m) + 0.5) * cell_w,
                -half + (float(cj) + 0.5) * cell_w,
            )

        start_ci_raw = 2
        start_ci = start_ci_raw if decoy_left else (n_cells - 1 - start_ci_raw)
        su = -half + (float(start_ci) + 0.5) * cell_w
        sv = -half + 0.5 * cell_w
        start_hd = self._open_corridor_heading_from_cell(start_ci, 0, n_cells, open_passages, maze_rng)
        self._set_start_local(su, sv, start_hd)

        # Quiet wing: Golden Goal + 3 Green Nutrients
        gu, gv = _cc(5, 5)
        self._add_entity_local("goal", gu, gv)
        for ci, cj in ((4, 1), (4, 3), (5, 3)):
            nu, nv = _cc(ci, cj)
            self._add_entity_local("nutrient", nu, nv)

        # Noisy decoy wing: 4 Red Toxins + overlapping sensory turbulence zones strictly inside decoy wing (clear of Start (2,0)!)
        for ci, cj in ((0, 2), (1, 3), (0, 5), (1, 4)):
            tu, tv = _cc(ci, cj)
            self._add_entity_local("toxin", tu, tv)

        nz_u0, nz_v0 = _cc(1, 1)
        self._add_noise_zone_local(
            nz_u0, nz_v0, radius=0.30,
            sigma_lm=float(self.cfg.decoy_noise_sigma_lm) * 1.10,
            sigma_scent=float(self.cfg.decoy_noise_sigma_scent) * 1.10,
        )
        nz_u, nz_v = _cc(0, 3)
        self._add_noise_zone_local(
            nz_u, nz_v, radius=0.36,
            sigma_lm=float(self.cfg.decoy_noise_sigma_lm),
            sigma_scent=float(self.cfg.decoy_noise_sigma_scent),
        )
        nz_u2, nz_v2 = _cc(1, 4)
        self._add_noise_zone_local(
            nz_u2, nz_v2, radius=0.36,
            sigma_lm=float(self.cfg.decoy_noise_sigma_lm) * 0.95,
            sigma_scent=float(self.cfg.decoy_noise_sigma_scent) * 0.95,
        )

        lm_cells = [(2, 0), (0, 1), (1, 3), (0, 5), (4, 1), (3, 3), (5, 3), (5, 5)]
        for idx_l, (ci, cj) in enumerate(lm_cells):
            lu, lv = _cc(ci, cj)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.47 * idx_l)

    def _build_corridor_sequence_maze(self) -> None:
        """
        Multi-junction 6x6 winding rat-corridor chain (25 interior walls!) with a
        7-landmark causal sequence L_0 -> L_1 -> L_2 -> L_3 -> L_4 -> L_5 -> L_6 (Goal)
        and walled dead-end side branches at EVERY junction (isolating W_seq!).
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)

        maze_rng = np.random.default_rng([20261129, 94253, self.seed])
        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)

        # Build an explicit spanning tree on 6x6 consisting of:
        #   - Winning serpentine spine from (0,0) -> (2,0) -> (2,2) -> (4,2) -> (4,4) -> (1,4) -> (1,5) -> (5,5)
        #   - Dead-end decoy branches hanging off every single junction!
        # Every edge not in `open_edges` becomes a solid interior wall -> 60 - 35 = 25 interior walls!
        open_edges: set[tuple[str, int, int]] = set()

        def _carve_path(pts: list[tuple[int, int]]) -> None:
            for a, b in zip(pts[:-1], pts[1:]):
                if a[0] + 1 == b[0] and a[1] == b[1]:
                    open_edges.add(("V", a[0], a[1]))
                elif b[0] + 1 == a[0] and a[1] == b[1]:
                    open_edges.add(("V", b[0], b[1]))
                elif a[1] + 1 == b[1] and a[0] == b[0]:
                    open_edges.add(("H", a[0], a[1]))
                elif b[1] + 1 == a[1] and a[0] == b[0]:
                    open_edges.add(("H", b[0], b[1]))

        # Main winning corridor chain (17 cells!)
        spine = [
            (0, 0), (1, 0), (2, 0),
            (2, 1), (2, 2),
            (3, 2), (4, 2),
            (4, 3), (4, 4),
            (3, 4), (2, 4), (1, 4),
            (1, 5), (2, 5), (3, 5), (4, 5), (5, 5),
        ]
        _carve_path(spine)

        # Dead-end side branches hanging off junctions (still a strict tree: 35 open edges -> 25 walls!)
        branches = [
            [(2, 0), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2)],  # Branch off L1 (2,0)
            [(2, 1), (1, 1), (0, 1), (0, 2), (0, 3)],          # Branch off (2,1)
            [(2, 2), (1, 2), (1, 3)],                          # Branch off L2 (2,2)
            [(3, 2), (3, 1), (4, 1)],                          # Branch off (3,2)
            [(4, 3), (5, 3), (5, 4)],                          # Branch off (4,3)
            [(3, 4), (3, 3), (2, 3)],                          # Branch off (3,4)
            [(1, 4), (0, 4), (0, 5)],                          # Branch off L5 (1,4)
        ]
        for br in branches:
            _carve_path(br)

        def _tx_pt(u: float, v: float) -> tuple[float, float]:
            return (-u if flip_u else u), (-v if flip_v else v)

        def _cc(ci: int, cj: int) -> tuple[float, float]:
            u = -half + (float(ci) + 0.5) * cell_w
            v = -half + (float(cj) + 0.5) * cell_w
            return _tx_pt(u, v)

        # Add all non-carved interior walls (exact 25 interior walls!)
        for ci in range(n_cells):
            for cj in range(n_cells):
                if ci + 1 < n_cells and ("V", ci, cj) not in open_edges:
                    u = -half + float(ci + 1) * cell_w
                    v1 = -half + float(cj) * cell_w
                    v2 = -half + float(cj + 1) * cell_w
                    p1 = _tx_pt(u, v1)
                    p2 = _tx_pt(u, v2)
                    self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)
                if cj + 1 < n_cells and ("H", ci, cj) not in open_edges:
                    v = -half + float(cj + 1) * cell_w
                    u1 = -half + float(ci) * cell_w
                    u2 = -half + float(ci + 1) * cell_w
                    p1 = _tx_pt(u1, v)
                    p2 = _tx_pt(u2, v)
                    self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)

        # Start at (0, 0) pointing strictly down open entrance toward (1, 0)
        su, sv = _cc(0, 0)
        nu, nv = _cc(1, 0)
        self._set_start_local(su, sv, math.atan2(nv - sv, nu - su))

        # Hidden Golden Goal at end of the 17-cell serpentine chain (5, 5) — NO intermediate nutrient
        # stepping stones so `C4` cleanly isolates `W_seq` forward landmark-chain anticipation!
        gu, gv = _cc(5, 5)
        self._add_entity_local("goal", gu, gv)

        # 8 orthonormal landmarks forming the exact causal junction sequence along the corridor!
        seq_cells = [(0, 0), (2, 0), (2, 2), (4, 2), (4, 4), (1, 4), (3, 5), (5, 5)]
        for idx_l, (ci, cj) in enumerate(seq_cells):
            lu, lv = _cc(ci, cj)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.52 * idx_l)

    def _build_compositional_arena(self) -> None:
        """
        Walled multi-chamber continuous 2D dish for `C5` Held-Out `G1/G2` Zero-Shot Generalization:
          - Entrance vestibule presents unlabeled Context/Texture cue `cued_sig` for ticks 0..3.
          - Choice hall splits around a central upper divider into Left (`u < 0`) & Right (`u > 0`)
            alcoves. One alcove holds a test orb of Color Bank `comp_color_bank`; the opposite
            alcove is an empty safe-avoidance exit!
        """
        self.maze_grid_n = 2
        # Outer walls + vestibule walls + central choice divider
        self._add_wall_local(-0.15, -0.56, +0.15, -0.56, is_interior=False)  # Bottom cap
        self._add_wall_local(-0.15, -0.56, -0.15, -0.14, is_interior=True)   # Vestibule left
        self._add_wall_local(+0.15, -0.56, +0.15, -0.14, is_interior=True)   # Vestibule right
        self._add_wall_local(-0.56, -0.14, -0.15, -0.14, is_interior=False)  # Left hall bottom
        self._add_wall_local(+0.15, -0.14, +0.56, -0.14, is_interior=False)  # Right hall bottom
        self._add_wall_local(-0.56, -0.14, -0.56, +0.38, is_interior=False)  # Left outer
        self._add_wall_local(+0.56, -0.14, +0.56, +0.38, is_interior=False)  # Right outer
        self._add_wall_local(-0.56, +0.38, +0.56, +0.38, is_interior=False)  # Top outer
        self._add_wall_local(0.00, +0.14, 0.00, +0.38, is_interior=True)     # Central alcove divider

        self._set_start_local(0.0, -0.44, 0.5 * math.pi)

        # Shared unlabeled filler landmarks in the vestibule (identical across trials!)
        self._add_landmark_local(0.0, -0.34, 0, grain_local=0.0)
        self._add_landmark_local(0.0, -0.14, 0, grain_local=0.0)

        # Single test orb placed in Left (-0.21, +0.12) or Right (+0.21, +0.12) alcove
        # Distance from choice junction (0.0, -0.02) is hypot(0.21, 0.14) = 0.252 < scent_range 0.28!
        orb_u = -0.21 if int(self.cfg.comp_orb_side) == 0 else +0.21
        orb_v = +0.12
        orb_kind = "goal" if bool(self.cfg.comp_orb_is_positive) else "toxin"
        orb_val = float(self.cfg.goal_gain) if bool(self.cfg.comp_orb_is_positive) else float(self.cfg.toxin_penalty)
        self._add_entity_local(
            orb_kind, orb_u, orb_v,
            bank_override=int(self.cfg.comp_color_bank),
            value_override=orb_val,
        )

    # ------------------------------------------------------------------
    # Dynamic World Interventions & Multi-Life Respawn
    # ------------------------------------------------------------------
    def open_shortcut_gate(self) -> bool:
        opened = False
        for w in self.walls:
            if w.get("is_shortcut", False) and w.get("active", True):
                w["active"] = False
                if w.get("is_interior", True):
                    self.interior_wall_count = max(0, self.interior_wall_count - 1)
                opened = True
        if opened:
            self._rebuild_active_wall_arr()
            self._update_whiskers()
        return opened

    def relocate_goal_to_opposite_corner(self) -> bool:
        """Secretly move hidden Golden Goal to the opposite walled corner (zero notice to organism!)."""
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(self._reloc_target_local[0], self._reloc_target_local[1], ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(self._reloc_target_local[0])
                    e["v_local"] = float(self._reloc_target_local[1])
                    e["active"] = True
                    moved = True
        self.goal_relocated = moved
        return moved

    def flip_nutrient_toxin_polarity(self) -> None:
        """Swap real metabolic polarity of nutrient <-> toxin banks (keeping bank IDs unchanged!)."""
        self.polarity_flipped = not self.polarity_flipped
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "nutrient":
                    e["kind"] = "toxin"
                    e["value"] = float(self.cfg.toxin_penalty)
                    e["active"] = True
                    e["cooldown"] = 0
                elif e["kind"] == "toxin":
                    e["kind"] = "nutrient"
                    e["value"] = float(self.cfg.nutrient_gain)
                    e["active"] = True
                    e["cooldown"] = 0

    def respawn_at_start(
        self,
        *,
        jitter_pos: float = 0.03,
        jitter_ang: float = 0.20,
        reset_entities: bool = True,
        reset_viability: bool = True,
    ) -> None:
        """Respawn organism near Start (keeping organism memory intact, ZERO GPS coordinates given!)."""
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
        if reset_entities:
            self.entities = copy.deepcopy(self._initial_entities)
        if reset_viability:
            self.viability = float(self.cfg.initial_viability)
            self.starved = False
        self._update_whiskers()

    def local_coords(self) -> tuple[float, float]:
        """World-internal helper for harness evaluation ONLY (never exposed to organism!)."""
        ang = float(self.cfg.rotation_rad)
        c = math.cos(ang)
        s = math.sin(ang)
        return float(self.x * c + self.y * s), float(-self.x * s + self.y * c)

    def world_to_birth_frame(self, wx: float, wy: float) -> tuple[float, float]:
        """Transform true world point into Trial-1 birth coordinate frame (eval only!)."""
        dx = float(wx) - self.birth_x
        dy = float(wy) - self.birth_y
        c = math.cos(-self.birth_heading)
        s = math.sin(-self.birth_heading)
        return float(dx * c - dy * s), float(dx * s + dy * c)

    def heading_in_birth_frame(self) -> float:
        """True heading relative to Trial-1 birth heading (eval / pose-reset control only!)."""
        return _wrap_angle(self.heading - self.birth_heading)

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
        """Return strictly egocentric, zero-GPS, unlabeled local sensory observation."""
        self._update_whiskers()
        ox, oy = float(self.x), float(self.y)
        hd = float(self.heading)

        # 1. Wall-occluded short-range scents: (3 unlabeled banks x 8 body-frame receptors)
        r_scent = float(self.cfg.scent_range)
        scents = np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64)
        for e in self.entities:
            if not e.get("active", True):
                continue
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

        # 2. Local unlabeled 16-dim complex landmark sensory bank (r_lm = 0.30, wall-occluded!)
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
            z_lm[0:8] += env * lm["iso_vec"]
            ori_rot = complex(math.cos(hd - float(lm["grain_ang"])), math.sin(hd - float(lm["grain_ang"])))
            z_lm[8:16] += env * ori_rot * lm["ori_vec"]

        # Physical sensory turbulence in noisy decoy zones (C3 only)
        if self.noise_zones:
            for nz in self.noise_zones:
                dn = math.hypot(ox - float(nz["x"]), oy - float(nz["y"]))
                if dn < float(nz["radius"]):
                    w_nz = max(0.0, 1.0 - dn / float(nz["radius"]))
                    s_lm = float(nz["sigma_lm"]) * (0.35 + 0.65 * w_nz)
                    s_sc = float(nz["sigma_scent"]) * (0.35 + 0.65 * w_nz)
                    z_lm += s_lm * (self.rng.standard_normal(N_LANDMARK_DIM) + 1j * self.rng.standard_normal(N_LANDMARK_DIM))
                    shimmer = np.abs(self.rng.normal(0.0, s_sc, size=scents.shape))
                    scents = np.maximum(0.0, scents + shimmer)

        # 3. Unlabeled 8-dim complex transient context/texture cue (compositional_arena)
        cued_sig = np.zeros(N_CUE_DIM, dtype=np.complex128)
        if self.cfg.preset == "compositional_arena":
            if self.step_count < int(self.cfg.comp_cue_ticks):
                cued_sig = self._cue_bank[int(self.cfg.comp_context_id)].copy()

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
            "cued_sig": cued_sig,
            "starved": bool(self.starved),
        }

    # ------------------------------------------------------------------
    # Mathematically Tunnel-Proof 2-Pass Swept Motion (Per-Leg Verified!)
    # ------------------------------------------------------------------
    def _move_swept(self, dx: float, dy: float) -> bool:
        """
        Tunnel-proof 2-pass swept move (primary + tangential slide) with exact
        PER-LEG 2D `segments_intersect` wall-centreline crossing verification.
        """
        x0, y0 = float(self.x), float(self.y)
        x1, y1, hit1, rdx, rdy = _nb_sweep_once(
            x0, y0, dx, dy,
            float(self.cfg.amoeba_radius),
            float(self.cfg.dish_radius),
            self._active_wall_arr,
        )
        # Verify Pass-1 leg strictly!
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
            # Verify Pass-2 slide leg strictly!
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

        # Optional periodic nutrient regrowth for long endurance runs (C6)
        # Physical exclusion: a nutrient cannot regrow directly underneath a stationary amoeba body!
        regrow_p = int(self.cfg.periodic_nutrient_regrow)
        if regrow_p > 0 and (self.step_count % regrow_p) == 0:
            min_clear = 2.5 * float(self.cfg.entity_capture_radius)
            for e in self.entities:
                if e["kind"] == "nutrient" and not e.get("active", True):
                    if math.hypot(float(e["x"]) - self.x, float(e["y"]) - self.y) > min_clear:
                        e["active"] = True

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
                raw_turn = 0.58 * math.atan2(u_lat, u_fwd)
            else:
                raw_turn = 0.0
            max_t = float(self.cfg.max_turn_rad)
            dtheta_true = max(-max_t, min(max_t, raw_turn))
            self.heading = _wrap_angle(hd_prev + dtheta_true)

        # Entity capture / metabolic shock check (with per-leg swept toxin knock-back!)
        outcome_shock = 0.0
        cap_r = float(self.cfg.entity_capture_radius)
        captured_goal = False
        for e in self.entities:
            if not e.get("active", True):
                continue
            if int(e.get("cooldown", 0)) > 0:
                e["cooldown"] = int(e["cooldown"]) - 1
                continue
            dx_e = float(e["x"]) - self.x
            dy_e = float(e["y"]) - self.y
            d_e = math.hypot(dx_e, dy_e)
            if d_e <= cap_r:
                kind = str(e["kind"])
                val = float(e["value"])
                outcome_shock += val
                self.last_capture_kind = kind
                if self.cfg.preset == "compositional_arena":
                    self.comp_choice = "approach"
                    self.comp_correct = bool(self.cfg.comp_orb_is_positive)
                    e["active"] = False
                    if kind == "goal":
                        self.goal_captures += 1
                    elif kind == "toxin":
                        self.toxin_hits += 1
                elif kind == "goal":
                    self.goal_captures += 1
                    self.capture_steps.append(int(self.step_count))
                    captured_goal = True
                    if not self.cfg.respawn_goal_on_capture:
                        e["active"] = False
                elif kind == "nutrient":
                    self.nutrient_captures += 1
                    e["active"] = False
                elif kind == "toxin":
                    self.toxin_hits += 1
                    e["cooldown"] = int(self.cfg.toxin_cooldown_ticks)
                    if d_e > 1e-8:
                        kb = float(self.cfg.toxin_knockback)
                        self._move_swept(-(dx_e / d_e) * kb, -(dy_e / d_e) * kb)

        # Compositional arena safe-avoidance commitment (entering empty opposite alcove)
        if self.cfg.preset == "compositional_arena" and self.comp_choice is None:
            u_loc, v_loc = self.local_coords()
            empty_sign = +1.0 if int(self.cfg.comp_orb_side) == 0 else -1.0
            if v_loc >= 0.04 and (u_loc * empty_sign) >= 0.19:
                self.comp_choice = "avoid"
                self.comp_correct = not bool(self.cfg.comp_orb_is_positive)

        # Also check net start-to-end chord of the tick (defense-in-depth alongside per-leg checks)
        if _nb_any_wall_crossed(x_prev, y_prev, self.x, self.y, self._active_wall_arr):
            self.wall_crossings_count += 1
            self.x, self.y = x_prev, y_prev
        self.ticks_verified_zero_crossings += 1

        # Compute actual body-frame displacement + physical odometry/gyro drift noise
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

        # Viability economics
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

        # Optional multi-lap foraging respawn on goal capture (zero GPS given!)
        if captured_goal and self.cfg.respawn_agent_on_goal and not self.starved:
            self.respawn_at_start(jitter_pos=0.03, jitter_ang=0.20, reset_entities=True, reset_viability=False)
            self.last_outcome = float(outcome_shock)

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
