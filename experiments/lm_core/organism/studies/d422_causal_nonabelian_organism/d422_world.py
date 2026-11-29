"""
Stage 6 Strategic, Causal, Temporal & Non-Abelian Continuous 2D Worlds (`d422_world.py`).

Pure continuous 2D geometry & physics — ZERO AI/ML, ZERO discrete graph search,
ZERO GPS, ZERO bare `assert` statements, and MATHEMATICALLY TUNNEL-PROOF swept collisions:
  1. Strict Zero-GPS Egocentric Observation Boundary (`verify_egocentric_zero_gps_obs`):
     `observe()` exposes ONLY an exact 14-key whitelist of egocentric, unlabeled local channels:
     `ablation_class`, `step`, `ego_odom`, `whiskers`, `whisker_range`,
     `scents` (4x8, wall-occluded, `r_scent = 0.28`), `landmarks` (16-dim complex, wall-occluded),
     `viability`, `last_outcome`, `cued_sig` (8-dim complex), `starved`,
     `door_open` (local mechanical latch chime in {0.0, 1.0}),
     `portal_pulse` (strictly local 2-tuple resonance pulse in [0.0, 1.0]^2),
     `ear_wave` (4-dim complex oscillatory wave from Veteran MOUTH, zeros unless ST5).
     NEVER exposes `pos`, `x`, `y`, `heading`, `goal_pos`, `walls`, `room_id`, or `color_labels`.
  2. Strict Sanitized Consequence Boundary (`sanitize_consequence`, `verify_sanitized_cons`):
     Passes ONLY `{"outcome_shock": float, "starved": bool}` into the organism.
  3. Tunnel-Proof 2-Pass Swept Collision (`t_hit * 0.96`) verified on EVERY individual movement leg
     AND net tick chord via exact 2D `segments_intersect` (`wall_crossings_count == 0`).
  4. Five Strategic Presets (`MAZE_PRESETS`):
     - `causal_key_door_maze`: 6x6 Kruskal Rat Labyrinth (21-25 interior walls) with topologically
       sealed Locked Door Goal Chamber + opposite-wing zero-reward Causal Key Switch (`ST1`).
     - `periodic_patch_labyrinth`: 6x6 Kruskal Rat Labyrinth (21-25 interior walls) with 2 spatially
       separated foraging patches having hidden deterministic refill periods (`T_fast=34`, `T_slow=102`)
       and strictly positive premature-visit & travel cost (`ST2`).
     - `nonabelian_probe_labyrinth`: Walled 2-wing arena with central stem containing 2 sequential
       non-commuting resonance portals (`alpha`, `beta`), walled Diagnostic Probe side alcove at
       STRICTLY CONSTANT physical detour + coil cost, and high-stakes Left/Right fork (`ST3a`, `ST3b`).
     - `grand_rat_maze_7x7_gauntlet`: 7x7 Kruskal Grand Rat Labyrinth (31-35 interior walls)
       combining Locked Door Key->Door->Goal + Nutrients/Toxins + Mid-Gauntlet Goal Relocation (`ST4`).
     - `proto_language_twin_maze`: 6x6 Kruskal Rat Labyrinth (21-25 interior walls) for Veteran
       MOUTH -> Naive EAR 4-channel phase-coded transfer onto unseen twin mazes (`ST5`).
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
N_LANDMARK_DIM = 16
N_CUE_DIM = 8
N_EAR_CHANNELS = 4

# Body-frame angles: 0 = forward, +pi/2 = left, pi = rear, -pi/2 = right
BODY_RAY_ANGLES = np.array([k * (0.25 * math.pi) for k in range(N_WHISKERS)], dtype=np.float64)
BODY_RAY_DIRS = np.stack([np.cos(BODY_RAY_ANGLES), np.sin(BODY_RAY_ANGLES)], axis=1)

MAZE_PRESETS: tuple[str, ...] = (
    "causal_key_door_maze",
    "periodic_patch_labyrinth",
    "nonabelian_probe_labyrinth",
    "grand_rat_maze_7x7_gauntlet",
    "proto_language_twin_maze",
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
    "door_open",
    "portal_pulse",
    "ear_wave",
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

    d_open = float(obs["door_open"])
    _require(d_open in (0.0, 1.0), f"door_open must be 0.0 or 1.0, got {d_open}")

    pp = obs["portal_pulse"]
    _require(isinstance(pp, (tuple, list)) and len(pp) == 2, "portal_pulse must be 2-tuple")
    _require(
        0.0 <= float(pp[0]) <= 1.0 + 1e-9 and 0.0 <= float(pp[1]) <= 1.0 + 1e-9,
        f"portal_pulse out of range: {pp}",
    )

    ew = obs["ear_wave"]
    if not isinstance(ew, np.ndarray) or ew.dtype != np.complex128:
        ew = np.asarray(ew, dtype=np.complex128)
    _require(ew.shape == (N_EAR_CHANNELS,), f"ear_wave shape mismatch: {ew.shape}")
    _require(bool(np.isfinite(ew.real).all()) and bool(np.isfinite(ew.imag).all()), "Non-finite ear_wave")
    _require(float(np.max(np.abs(ew))) <= 1.0 + 1e-6, "ear_wave amplitude exceeded unit bound")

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
    """Exact ray-circle intersection at rim (`c == 0`): outward hits 0.0, inward traverses chord."""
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
    """Generate unit-norm mutually orthogonal unlabeled complex textures."""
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
    *,
    excluded_cell: tuple[int, int] | None = None,
) -> tuple[list[tuple[str, int, int, int, int]], set[tuple[str, int, int]]]:
    """
    Carve a genuine spanning-tree rat maze via iterative randomized Kruskal union-find
    on a flat NumPy int32 array (ZERO graph-search tokens or queues!).
    If `excluded_cell` is set (e.g. locked Goal chamber `(n-1, n-1)`), carves a complete
    connected maze on the other `n^2 - 1` cells without touching edges incident to `excluded_cell`.
    """
    edges: list[tuple[str, int, int, int, int]] = []
    for ci in range(n_cells):
        for cj in range(n_cells):
            a = ci * n_cells + cj
            if ci + 1 < n_cells:
                if excluded_cell is None or ((ci, cj) != excluded_cell and (ci + 1, cj) != excluded_cell):
                    b = (ci + 1) * n_cells + cj
                    edges.append(("V", ci, cj, a, b))
            if cj + 1 < n_cells:
                if excluded_cell is None or ((ci, cj) != excluded_cell and (ci, cj + 1) != excluded_cell):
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
class D422WorldConfig:
    preset: str = "causal_key_door_maze"
    rotation_rad: float = 0.0
    dish_radius: float = 1.04
    dt_world: float = 0.05
    amoeba_radius: float = 0.036
    wall_half_thickness: float = 0.010
    whisker_range: float = 0.20
    scent_range: float = 0.28
    landmark_range: float = 0.30
    # Physical odometry & gyroscope drift noise (strictly > 0!)
    sigma_odom: float = 0.0050
    sigma_gyro: float = 0.012
    # Metabolic economics
    initial_viability: float = 1.55
    min_viability: float = 0.0
    max_viability: float = 1.85
    think_wait_cost: float = 0.0012
    act_thrust_cost: float = 0.0040
    goal_gain: float = 0.62
    nutrient_gain: float = 0.36
    toxin_penalty: float = -0.36
    toxin_knockback: float = 0.10
    toxin_cooldown_ticks: int = 10
    entity_capture_radius: float = 0.080
    thrust_step_speed: float = 1.46
    max_turn_rad: float = 0.40
    starvation_enabled: bool = True
    respawn_goal_on_capture: bool = False
    respawn_agent_on_goal: bool = False
    permute_banks: bool = True
    # ST2 periodic patch foraging parameters
    patch_t_fast: int = 34
    patch_t_slow: int = 102
    patch_harvest_gain: float = 0.55
    patch_premature_cost: float = -0.22
    patch_probe_cooldown: int = 11
    # ST3a / ST3b non-Abelian SU(2) portal + Diagnostic Probe Alcove parameters
    portal_order: int = 0          # 0 = alpha -> beta, 1 = beta -> alpha
    portal_masked: bool = False    # True = dimmed stem portals (Masked trial)
    portal_global_sign: int = 1    # +1: alpha->beta => Right (+1); -1: alpha->beta => Left (-1)
    probe_side: int = 1            # +1 = Right side alcove, -1 = Left side alcove
    portal_goal_gain: float = 1.00
    portal_toxin_penalty: float = -1.40
    probe_activation_cost: float = 0.40  # Strictly constant coil activation cost (zero shifted null!)

    def __post_init__(self) -> None:
        _require(self.preset in MAZE_PRESETS, f"Unknown maze preset: {self.preset!r}")
        _require(self.dish_radius > 0.3, "Invalid dish_radius")
        _require(0.01 <= self.amoeba_radius <= 0.10, "Invalid amoeba_radius")
        _require(0.004 <= self.wall_half_thickness <= 0.04, "Invalid wall_half_thickness")
        _require(self.sigma_odom > 0.0 and self.sigma_gyro > 0.0, "Odometry and gyro noise must be > 0")
        _require(self.portal_order in (0, 1), "portal_order must be 0 or 1")
        _require(self.portal_global_sign in (-1, 1), "portal_global_sign must be -1 or +1")
        _require(self.probe_side in (-1, 1), "probe_side must be -1 or +1")
        _require(self.patch_t_fast > 0 and self.patch_t_slow > self.patch_t_fast, "Invalid patch periods")
        _require(self.probe_activation_cost >= 0.0, "probe_activation_cost must be >= 0")


class StrategicMazeWorld:
    """
    Strictly egocentric, zero-GPS, tunnel-proof continuous 2D Strategic World (`d422`).
    """

    def __init__(
        self,
        seed: int,
        config: D422WorldConfig | None = None,
        *,
        shared_bank_perm: tuple[int, int, int, int] | None = None,
        shared_landmark_bank: tuple[np.ndarray, np.ndarray] | None = None,
        shared_cue_bank: np.ndarray | None = None,
    ):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D422WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 94221, self.seed])

        # Unlabeled 4-bank chemical permutation: semantic role -> bank index {0, 1, 2, 3}
        if shared_bank_perm is not None:
            perm = [int(v) for v in shared_bank_perm]
            _require(len(perm) == N_CHEM_BANKS and set(perm) == {0, 1, 2, 3}, "Invalid shared_bank_perm")
        elif self.cfg.permute_banks and self.cfg.preset != "nonabelian_probe_labyrinth":
            perm_rng = np.random.default_rng([20261129, 94223, self.seed])
            perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        else:
            perm = [0, 1, 2, 3]
        self.bank_perm: tuple[int, int, int, int] = (perm[0], perm[1], perm[2], perm[3])
        self.role_to_bank: dict[str, int] = {
            "goal": perm[0],
            "nutrient": perm[1],
            "toxin": perm[2],
            "key_switch": perm[3],
            "patch_a": perm[0],
            "patch_b": perm[1],
            "probe_beacon": 3,
        }

        if shared_landmark_bank is not None:
            self._lm_iso_bank = np.array(shared_landmark_bank[0], dtype=np.complex128, copy=True)
            self._lm_ori_bank = np.array(shared_landmark_bank[1], dtype=np.complex128, copy=True)
        else:
            tex_rng = np.random.default_rng([20261129, 94227, self.seed])
            self._lm_iso_bank = _make_orthonormal_complex_bank(tex_rng, 24, 8)
            self._lm_ori_bank = _make_orthonormal_complex_bank(tex_rng, 24, 8)

        if shared_cue_bank is not None:
            self._cue_bank = np.array(shared_cue_bank, dtype=np.complex128, copy=True)
        else:
            cue_rng = np.random.default_rng([20261129, 94229, self.seed])
            self._cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, N_CUE_DIM)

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

        # Strategic world state & diagnostics
        self.door_open: bool = False
        self.key_activations: int = 0
        self.key_direct_reward_total: float = 0.0
        self.goal_captures: int = 0
        self.nutrient_captures: int = 0
        self.toxin_hits: int = 0
        self.think_ticks: int = 0
        self.act_ticks: int = 0
        self.path_length_total: float = 0.0
        self.capture_steps: list[int] = []
        self.goal_relocated: bool = False

        # ST2 periodic patch metrics
        self.patch_periods: tuple[int, int] = (int(self.cfg.patch_t_fast), int(self.cfg.patch_t_slow))
        self.patch_harvests: int = 0
        self.premature_visits: int = 0
        self.patch_harvests_by_id: list[int] = [0, 0]
        self.premature_visits_by_id: list[int] = [0, 0]

        # ST3a / ST3b non-Abelian portal + probe alcove state
        self._portal_stage: int = 0
        self._probe_echo_stage: int = 0
        self._pending_portal_pulse: tuple[float, float] = (0.0, 0.0)
        self._portal_seq: tuple[int, int] = (0, 1) if int(self.cfg.portal_order) == 0 else (1, 0)
        self.safe_wing_side: int = int(self.cfg.portal_global_sign) * (+1 if int(self.cfg.portal_order) == 0 else -1)
        self.probe_visited: bool = False
        self.probe_cost_paid: float = 0.0
        self.portal_choice_done: bool = False
        self.portal_choice_correct: bool | None = None
        self.portal_outcome_sum: float = 0.0

        # ST5 external 4-channel oscillatory broadcast (zeros unless ST5)
        self._ear_wave: np.ndarray = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)

        self._whisker_dists = np.full(N_WHISKERS, float(self.cfg.whisker_range), dtype=np.float64)
        self._setup_preset(self.cfg.preset)
        self._rebuild_active_wall_arr()
        self.initial_interior_wall_count = int(self.interior_wall_count)
        self._initial_entities = copy.deepcopy(self.entities)
        self.birth_x = float(self.x)
        self.birth_y = float(self.y)
        self.birth_heading = float(self.heading)
        self._update_whiskers()

    def set_ear_wave(self, wave: np.ndarray | None) -> None:
        """Set strictly 4-channel complex oscillatory ear wave (ST5 MOUTH -> EAR broadcast)."""
        if wave is None:
            self._ear_wave = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)
            return
        arr = np.asarray(wave, dtype=np.complex128).reshape(-1)
        _require(arr.shape == (N_EAR_CHANNELS,), f"ear_wave must have length {N_EAR_CHANNELS}")
        mags = np.abs(arr)
        arr = np.where(mags > 1.0, arr / np.maximum(1e-12, mags), arr)
        self._ear_wave = arr.copy()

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

    def _add_wall_local(
        self,
        u1: float,
        v1: float,
        u2: float,
        v2: float,
        *,
        is_door: bool = False,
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
            "is_door": bool(is_door),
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
        patch_id: int = -1,
        refill_period: int = 0,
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
        elif kind in ("key_switch", "probe_beacon"):
            val = 0.0
        elif kind == "patch":
            val = float(self.cfg.patch_harvest_gain)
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
            "patch_id": int(patch_id),
            "refill_period": int(refill_period),
            "ticks_since_harvest": int(refill_period),  # Ready on first discovery!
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

    def _open_corridor_heading_from_cell(
        self,
        ci: int,
        cj: int,
        n_cells: int,
        open_passages: set[tuple[str, int, int]],
        maze_rng: np.random.Generator,
        flip_u: bool = False,
        flip_v: bool = False,
    ) -> float:
        """Choose a start heading strictly pointing down an OPEN corridor from (ci, cj)."""
        opts: list[tuple[float, float]] = []
        if ci + 1 < n_cells and ("V", ci, cj) in open_passages:
            opts.append((+1.0, 0.0))
        if cj + 1 < n_cells and ("H", ci, cj) in open_passages:
            opts.append((0.0, +1.0))
        if ci - 1 >= 0 and ("V", ci - 1, cj) in open_passages:
            opts.append((-1.0, 0.0))
        if cj - 1 >= 0 and ("H", ci, cj - 1) in open_passages:
            opts.append((0.0, -1.0))
        _require(len(opts) > 0, f"Cell ({ci}, {cj}) has no open exit corridor!")
        du, dv = opts[int(maze_rng.integers(0, len(opts)))]
        if flip_u:
            du = -du
        if flip_v:
            dv = -dv
        return float(math.atan2(dv, du))

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        self.door_open = False

        if preset == "causal_key_door_maze":
            self._build_key_door_kruskal_maze(n_cells=6, half=0.69, n_braid=3, mode="st1")
        elif preset == "proto_language_twin_maze":
            self._build_key_door_kruskal_maze(n_cells=6, half=0.69, n_braid=4, mode="st5")
        elif preset == "grand_rat_maze_7x7_gauntlet":
            self._build_key_door_kruskal_maze(n_cells=7, half=0.70, n_braid=4, mode="st4")
        elif preset == "periodic_patch_labyrinth":
            self._build_periodic_patch_labyrinth()
        elif preset == "nonabelian_probe_labyrinth":
            self._build_nonabelian_probe_labyrinth()
        else:
            raise ValueError(f"Unsupported preset: {preset!r}")

    def _build_key_door_kruskal_maze(self, *, n_cells: int, half: float, n_braid: int, mode: str) -> None:
        """
        Genuine n_cells x n_cells Kruskal rat labyrinth with a topologically sealed 1-entrance
        Locked Door Goal Chamber at corner (n-1, n-1) and a ZERO-REWARD Causal Key Switch in
        an opposite wing:
          - 6x6 (n_braid=3): 21 + 1 permanent + 1 locked door = 23 interior walls (locked)
          - 7x7 (n_braid=4): 31 + 1 permanent + 1 locked door = 33 interior walls (locked)
        """
        self.maze_grid_n = int(n_cells)
        cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94233, self.seed, n_cells])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        last = n_cells - 1
        goal_cell = (last, last)

        final_walls, open_passages = _kruskal_carve_maze(
            n_cells, maze_rng, n_braid, excluded_cell=goal_cell,
        )

        # Choose which of the 2 edges of corner (last, last) is the retractable Locked Door
        # and which is a permanent solid wall (guaranteeing exact 1-entrance sealed chamber!).
        door_is_vert = bool(int(maze_rng.integers(0, 2)) == 0)
        door_edge = ("V", last - 1, last) if door_is_vert else ("H", last, last - 1)
        solid_edge = ("H", last, last - 1) if door_is_vert else ("V", last - 1, last)

        def _tx(u: float, v: float) -> tuple[float, float]:
            return (-u if flip_u else u), (-v if flip_v else v)

        def _add_grid_wall(kind: str, ci: int, cj: int, *, is_door: bool = False) -> None:
            if kind == "V":
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                p1 = _tx(u, v1)
                p2 = _tx(u, v2)
                self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_door=is_door, active=True, is_interior=True)
            else:
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                p1 = _tx(u1, v)
                p2 = _tx(u2, v)
                self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_door=is_door, active=True, is_interior=True)

        for kind, ci, cj, _, _ in final_walls:
            _add_grid_wall(kind, ci, cj, is_door=False)
        _add_grid_wall(solid_edge[0], solid_edge[1], solid_edge[2], is_door=False)
        _add_grid_wall(door_edge[0], door_edge[1], door_edge[2], is_door=True)

        def _cc(ci: int, cj: int) -> tuple[float, float]:
            u = -half + (float(ci) + 0.5) * cell_w
            v = -half + (float(cj) + 0.5) * cell_w
            return _tx(u, v)

        if n_cells == 6:
            if mode == "st5":
                start_cell = (2, 1)
                key_cell = (0, 5) if int(maze_rng.integers(0, 2)) == 0 else (5, 0)
                reloc_cell = (0, 0)
                nut_cells = [(1, 0), (4, 1), (1, 3), (3, 3), (4, 4)]
                tox_cells = [(0, 2), (3, 0), (2, 4), (5, 2)]
            else:
                # ST1: Start at (0, 0); Goal sealed behind Locked Door at (5, 5);
                # Zero-reward Causal Key Switch in orthogonal wing (0, 5) or (5, 0) (random per seed)!
                start_cell = (0, 0)
                key_cell = (0, 5) if int(maze_rng.integers(0, 2)) == 0 else (5, 0)
                reloc_cell = (5, 0) if key_cell == (0, 5) else (0, 5)
                nut_cells = [(2, 2)]
                tox_cells = [(3, 3)]
            lm_cells = [start_cell, key_cell, goal_cell, (2, 2), (0, 3), (3, 0), (4, 4), (2, 5)]
        else:
            # 7x7 Grand Rat-Maze Gauntlet (`ST4`, 33 interior walls when locked!)
            start_cell = (3, 3)
            key_cell = (0, 0)
            reloc_cell = (0, 6) if int(maze_rng.integers(0, 2)) == 0 else (6, 0)
            nut_cells = [(1, 2), (4, 1), (2, 5), (5, 4)]
            tox_cells = [(0, 3), (3, 0), (5, 2), (3, 5)]
            lm_cells = [(3, 3), (0, 0), (6, 6), (0, 6), (6, 0), (2, 2), (4, 4), (1, 4), (5, 2)]

        su, sv = _cc(start_cell[0], start_cell[1])
        start_hd = self._open_corridor_heading_from_cell(
            start_cell[0], start_cell[1], n_cells, open_passages, maze_rng, flip_u=flip_u, flip_v=flip_v,
        )
        self._set_start_local(su, sv, start_hd)

        # Golden Goal sealed inside the Locked Chamber (last, last)
        gu, gv = _cc(goal_cell[0], goal_cell[1])
        self._add_entity_local("goal", gu, gv)
        self._reloc_target_local = _cc(reloc_cell[0], reloc_cell[1])

        # ZERO-REWARD Causal Key Switch in opposite wing!
        ku, kv = _cc(key_cell[0], key_cell[1])
        self._add_entity_local("key_switch", ku, kv, value_override=0.0)

        occupied = {start_cell, key_cell, goal_cell, reloc_cell}
        for ci, cj in nut_cells:
            if (ci, cj) not in occupied:
                nu, nv = _cc(ci, cj)
                self._add_entity_local("nutrient", nu, nv)
                occupied.add((ci, cj))

        for idx_t, (ci, cj) in enumerate(tox_cells):
            if (ci, cj) not in occupied:
                tu, tv = _cc(ci, cj)
                du = 0.024 if (idx_t % 2 == 0) else -0.024
                dv = -0.022 if ((idx_t // 2) % 2 == 0) else 0.022
                self._add_entity_local("toxin", tu + du, tv + dv)
                occupied.add((ci, cj))

        seen_lm: set[tuple[int, int]] = set()
        for idx_l, (ci, cj) in enumerate(lm_cells):
            if (ci, cj) not in seen_lm:
                lu, lv = _cc(ci, cj)
                self._add_landmark_local(lu, lv, idx_l, grain_local=0.41 * idx_l)
                seen_lm.add((ci, cj))

    def _build_periodic_patch_labyrinth(self) -> None:
        """
        Genuine 6x6 Kruskal rat labyrinth (22 interior walls) for `ST2` Periodic Patch Refill:
          - Start at center (2, 2).
          - Patch A and Patch B in opposite walled wings, each with a hidden deterministic refill
            period randomly permuted between `(T_fast=34, T_slow=102)` per seed!
        """
        n_cells = 6
        half = 0.69
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261129, 94243, self.seed])

        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)
        flip_v = bool(int(maze_rng.integers(0, 2)) == 1)
        final_walls, open_passages = _kruskal_carve_maze(n_cells, maze_rng, n_braid=3)

        def _tx(u: float, v: float) -> tuple[float, float]:
            return (-u if flip_u else u), (-v if flip_v else v)

        for kind, ci, cj, _, _ in final_walls:
            if kind == "V":
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                p1, p2 = _tx(u, v1), _tx(u, v2)
                self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)
            else:
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                p1, p2 = _tx(u1, v), _tx(u2, v)
                self._add_wall_local(p1[0], p1[1], p2[0], p2[1], is_interior=True)

        def _cc(ci: int, cj: int) -> tuple[float, float]:
            return _tx(-half + (float(ci) + 0.5) * cell_w, -half + (float(cj) + 0.5) * cell_w)

        su, sv = _cc(2, 2)
        start_hd = self._open_corridor_heading_from_cell(
            2, 2, n_cells, open_passages, maze_rng, flip_u=flip_u, flip_v=flip_v,
        )
        self._set_start_local(su, sv, start_hd)

        # Randomly assign T_fast vs T_slow between Patch A and Patch B per seed!
        swap_p = bool(int(maze_rng.integers(0, 2)) == 1)
        t_a = int(self.cfg.patch_t_slow) if swap_p else int(self.cfg.patch_t_fast)
        t_b = int(self.cfg.patch_t_fast) if swap_p else int(self.cfg.patch_t_slow)
        self.patch_periods = (t_a, t_b)

        # Separated by walled corridors (~3-4 cells from center) so fast patch is harvestable every ~34-48 ticks!
        pa_u, pa_v = _cc(1, 4)
        pb_u, pb_v = _cc(4, 1)
        self._add_entity_local(
            "patch", pa_u, pa_v,
            bank_override=int(self.role_to_bank["patch_a"]),
            patch_id=0, refill_period=t_a,
        )
        self._add_entity_local(
            "patch", pb_u, pb_v,
            bank_override=int(self.role_to_bank["patch_b"]),
            patch_id=1, refill_period=t_b,
        )

        lm_cells = [(2, 2), (1, 4), (4, 1), (1, 3), (2, 4), (4, 2), (3, 1), (3, 3)]
        for idx_l, (ci, cj) in enumerate(lm_cells):
            lu, lv = _cc(ci, cj)
            self._add_landmark_local(lu, lv, idx_l, grain_local=0.45 * idx_l)

    def _build_nonabelian_probe_labyrinth(self) -> None:
        """
        Walled 2-wing arena with central stem (2 sequential non-commuting portals `alpha`, `beta`),
        walled Diagnostic Probe Side Alcove (`probe_side in {-1, +1}`), and Left/Right high-stakes
        fork where BOTH Safe Goal (+1.00) and Lethal Toxin (-1.40) share the EXACT SAME unlabeled
        scent bank 0 (making scent-only discrimination impossible!).
        """
        self.maze_grid_n = 3
        ps = float(self.cfg.probe_side)

        # Entrance stem + walled probe alcove + upper Left/Right fork
        self._add_wall_local(-0.15, -0.62, +0.15, -0.62, is_interior=False)                  # Stem bottom
        self._add_wall_local(-ps * 0.15, -0.62, -ps * 0.15, +0.10, is_interior=True)         # Non-probe stem side
        self._add_wall_local(+ps * 0.15, -0.62, +ps * 0.15, -0.09, is_interior=True)         # Probe-side lower stem
        self._add_wall_local(+ps * 0.15, -0.09, +ps * 0.44, -0.09, is_interior=True)         # Probe alcove bottom
        self._add_wall_local(+ps * 0.44, -0.09, +ps * 0.44, +0.10, is_interior=False)        # Probe alcove cap
        self._add_wall_local(+ps * 0.15, +0.10, +ps * 0.50, +0.10, is_interior=True)         # Probe top / fork floor
        self._add_wall_local(-ps * 0.50, +0.10, -ps * 0.15, +0.10, is_interior=True)         # Non-probe fork floor
        self._add_wall_local(-0.50, +0.10, -0.50, +0.48, is_interior=False)                  # Left fork outer
        self._add_wall_local(+0.50, +0.10, +0.50, +0.48, is_interior=False)                  # Right fork outer
        self._add_wall_local(-0.50, +0.48, +0.50, +0.48, is_interior=False)                  # Fork top
        self._add_wall_local(0.00, +0.28, 0.00, +0.48, is_interior=True)                     # Central wing divider

        self._set_start_local(0.0, -0.53, 0.5 * math.pi)

        # Shared unlabeled landmarks along stem, junction, and probe alcove
        self._add_landmark_local(0.0, -0.40, 0, grain_local=0.0)
        self._add_landmark_local(0.0, -0.18, 1, grain_local=0.4)
        self._add_landmark_local(0.0, +0.02, 2, grain_local=0.8)
        self._add_landmark_local(+ps * 0.30, +0.005, 3, grain_local=1.2)

        # Diagnostic Probe Beacon inside walled side alcove (bank 3, smellable from central junction!)
        self._add_entity_local(
            "probe_beacon", +ps * 0.30, +0.005,
            bank_override=3, value_override=0.0, scent_range_override=0.38,
        )

        # Safe Goal (+1.00) and Lethal Toxin (-1.40) in opposite upper wings — IDENTICAL bank 0!
        safe_u = float(self.safe_wing_side) * 0.30
        tox_u = -safe_u
        self._add_entity_local(
            "goal", safe_u, +0.30,
            bank_override=0, value_override=float(self.cfg.portal_goal_gain),
        )
        self._add_entity_local(
            "toxin", tox_u, +0.30,
            bank_override=0, value_override=float(self.cfg.portal_toxin_penalty),
        )

    # ------------------------------------------------------------------
    # Dynamic Interventions (Relock Door, Goal Relocation, Respawn)
    # ------------------------------------------------------------------
    def _set_door_state(self, *, opened: bool) -> None:
        self.door_open = bool(opened)
        for w in self.walls:
            if w.get("is_door", False):
                w["active"] = (not self.door_open)
        self._rebuild_active_wall_arr()
        self._update_whiskers()

    def relocate_goal_to_opposite_corner(self) -> bool:
        """Secretly relocate hidden Golden Goal to opposite wing (ST4 Life 4!)."""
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

    def respawn_at_start(
        self,
        *,
        jitter_pos: float = 0.025,
        jitter_ang: float = 0.16,
        reset_entities: bool = True,
        reset_viability: bool = True,
        relock_door: bool = True,
    ) -> None:
        """Respawn organism near Start (re-locking Door if requested, ZERO GPS given!)."""
        if relock_door and any(w.get("is_door", False) for w in self.walls):
            self._set_door_state(opened=False)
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
        ang = float(self.cfg.rotation_rad)
        c = math.cos(ang)
        s = math.sin(ang)
        return float(self.x * c + self.y * s), float(-self.x * s + self.y * c)

    def world_to_birth_frame(self, wx: float, wy: float) -> tuple[float, float]:
        dx = float(wx) - self.birth_x
        dy = float(wy) - self.birth_y
        c = math.cos(-self.birth_heading)
        s = math.sin(-self.birth_heading)
        return float(dx * c - dy * s), float(dx * s + dy * c)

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
        """Return strictly egocentric, zero-GPS, unlabeled local sensory observation (14 keys)."""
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

        # 2. Local unlabeled 16-dim complex landmark sensory bank (wall-occluded!)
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

        cued_sig = np.zeros(N_CUE_DIM, dtype=np.complex128)
        pp = (float(self._pending_portal_pulse[0]), float(self._pending_portal_pulse[1]))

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
            "door_open": 1.0 if self.door_open else 0.0,
            "portal_pulse": pp,
            "ear_wave": self._ear_wave.copy(),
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
        self._pending_portal_pulse = (0.0, 0.0)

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

        # Advance periodic patch refill timers (ST2)
        for e in self.entities:
            if e["kind"] == "patch":
                e["ticks_since_harvest"] = int(e["ticks_since_harvest"]) + 1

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

        # ST3a / ST3b: Local resonance portal & Diagnostic Probe Beacon echo physics
        if self.cfg.preset == "nonabelian_probe_labyrinth":
            u_loc, v_loc = self.local_coords()
            if self._probe_echo_stage == 1:
                sym2 = int(self._portal_seq[1])
                self._pending_portal_pulse = (1.0, 0.0) if sym2 == 0 else (0.0, 1.0)
                self._probe_echo_stage = 2
            elif not self.cfg.portal_masked:
                if self._portal_stage == 0 and v_loc >= -0.43:
                    sym1 = int(self._portal_seq[0])
                    self._pending_portal_pulse = (1.0, 0.0) if sym1 == 0 else (0.0, 1.0)
                    self._portal_stage = 1
                elif self._portal_stage == 1 and v_loc >= -0.27:
                    sym2 = int(self._portal_seq[1])
                    self._pending_portal_pulse = (1.0, 0.0) if sym2 == 0 else (0.0, 1.0)
                    self._portal_stage = 2

        # Entity capture / metabolic shock / causal key / periodic patch checks
        outcome_shock = 0.0
        extra_probe_cost = 0.0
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
            if e["kind"] == "probe_beacon":
                eff_cap = 0.105
            elif e["kind"] == "toxin":
                eff_cap = 0.066
            elif e["kind"] == "goal":
                eff_cap = 0.082
            else:
                eff_cap = cap_r
            if d_e <= eff_cap:
                kind = str(e["kind"])
                if kind == "key_switch":
                    # STRICTLY ZERO DIRECT REWARD (`0.0`) — physically opens Locked Door!
                    _require(float(e["value"]) == 0.0, "Causal Key Switch MUST have strictly 0.0 direct reward!")
                    self.key_direct_reward_total += float(e["value"])
                    self.key_activations += 1
                    self.last_capture_kind = "key_switch"
                    e["active"] = False
                    self._set_door_state(opened=True)
                elif kind == "probe_beacon":
                    if self._probe_echo_stage == 0:
                        # Strictly constant physical coil activation cost (zero shifted null!)
                        extra_probe_cost += float(self.cfg.probe_activation_cost)
                        self.probe_cost_paid += float(self.cfg.probe_activation_cost)
                        self.probe_visited = True
                        self.last_capture_kind = "probe_beacon"
                        sym1 = int(self._portal_seq[0])
                        self._pending_portal_pulse = (1.0, 0.0) if sym1 == 0 else (0.0, 1.0)
                        self._probe_echo_stage = 1
                        e["active"] = False
                elif kind == "patch":
                    # Harvesting/probing a patch requires an active foraging action (`mode == "act"`),
                    # never triggering accidentally while resting in `mode == "think"`!
                    if mode != "act":
                        continue
                    pid = int(e["patch_id"])
                    if int(e["ticks_since_harvest"]) >= int(e["refill_period"]):
                        val = float(self.cfg.patch_harvest_gain)
                        outcome_shock += val
                        self.patch_harvests += 1
                        self.patch_harvests_by_id[pid] += 1
                        e["ticks_since_harvest"] = 0
                        e["cooldown"] = int(self.cfg.patch_probe_cooldown)
                        self.last_capture_kind = "patch_harvest"
                    else:
                        val = float(self.cfg.patch_premature_cost)
                        outcome_shock += val
                        self.premature_visits += 1
                        self.premature_visits_by_id[pid] += 1
                        e["cooldown"] = int(self.cfg.patch_probe_cooldown)
                        self.last_capture_kind = "patch_premature"
                        if d_e > 1e-8:
                            self._move_swept(-(dx_e / d_e) * 0.07, -(dy_e / d_e) * 0.07)
                elif kind == "goal":
                    val = float(e["value"])
                    outcome_shock += val
                    self.goal_captures += 1
                    self.capture_steps.append(int(self.step_count))
                    self.last_capture_kind = "goal"
                    captured_goal = True
                    if self.cfg.preset == "nonabelian_probe_labyrinth":
                        self.portal_choice_done = True
                        self.portal_choice_correct = True
                        self.portal_outcome_sum += val
                        e["active"] = False
                    elif not self.cfg.respawn_goal_on_capture:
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
                    if self.cfg.preset == "nonabelian_probe_labyrinth":
                        self.portal_choice_done = True
                        self.portal_choice_correct = False
                        self.portal_outcome_sum += val
                        e["active"] = False
                    else:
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

        net_delta = outcome_shock - cost - extra_probe_cost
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

        if captured_goal and self.cfg.respawn_agent_on_goal and not self.starved:
            self.respawn_at_start(jitter_pos=0.025, jitter_ang=0.16, reset_entities=True, reset_viability=False, relock_door=True)
            self.last_outcome = float(outcome_shock)

        return {
            "step": int(self.step_count),
            "mode": mode,
            "net_delta": float(net_delta),
            "outcome_shock": float(outcome_shock),
            "cost": float(cost + extra_probe_cost),
            "viability": float(self.viability),
            "starved": bool(self.starved),
            "wall_contact": bool(wall_hit),
            "captured_kind": self.last_capture_kind,
            "step_disp": float(step_disp),
        }
