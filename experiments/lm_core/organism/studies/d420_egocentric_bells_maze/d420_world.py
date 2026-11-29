"""
Stage 5A Strictly Egocentric Zero-GPS Continuous 2D Maze World (`d420_world.py`).

Pure continuous 2D geometry & physics — ZERO AI/ML, ZERO graph search, ZERO GPS,
ZERO bare `assert` statements, and MATHEMATICALLY TUNNEL-PROOF swept collisions:
  1. Strict Zero-GPS Egocentric Observation Boundary (`verify_egocentric_zero_gps_obs`):
     `observe()` exposes ONLY an exact whitelist of egocentric, unlabeled local channels:
       - `ego_odom`: noisy body-frame displacement `(ds_fwd, ds_lat)` + noisy gyro `dtheta`
       - `whiskers`: 8 body-frame tactile ray-hit distances in `[0, whisker_range]`
       - `scents`: `(3, 8)` unlabeled chemical banks x 8 body-frame directional membrane
         sensors, strictly short-range (`r_scent = 0.34`) and wall-occluded!
       - `landmarks`: `(16,)` unlabeled complex sensory vector (`8` isotropic + `8`
         body-frame grain-oriented texture channels) within `r_lm = 0.36`, wall-occluded,
         modulated smoothly by egocentric distance & bearing — ZERO landmark IDs or coords!
       - `viability`, `last_outcome`, `cued_sig` (unlabeled 8-dim complex cue), `starved`.
     NEVER exposes `pos`, `x`, `y`, `heading`, `goal_pos`, `walls`, `arm_beacons`,
     `room_id`, `cued_arm`, or `color_labels`.
  2. Mathematically Tunnel-Proof Swept Collision Clamping (`_move_swept`):
     Every displacement (both normal swimming thrust AND Red toxin knock-back!) sweeps
     analytically against all active wall capsules (`r_eff = amoeba_radius + wall_half_thickness`,
     clamping at `t_hit * 0.96`), followed by an independent exact 2D segment-segment
     wall-centreline crossing checker on every tick (`wall_crossings_count == 0`).
  3. Deterministic Seeded Pre-Generated Complex Mazes:
     - `foraging_labyrinth`: 4x4 seeded braided labyrinth (component-relabeling spanning
       tree + loops, zero graph-search tokens!), Green refuel alcoves, Red toxin hazards,
       hidden Golden Goal far from Start, per-seed bank permutation, and multi-life respawn.
     - `slam_drift_arena`: multi-baffle hidden-goal arena under elevated odometry & gyro drift.
     - `two_room_atlas_A` / `two_room_atlas_B`: conflicting walled rooms sharing common
       corridor filler landmarks plus distinct room-identifying unlabeled landmarks.
     - `history_t_maze`: walled T-maze with unlabeled entrance cue, shared stem fillers,
       opposite mid-corridor distractor, and acquisition -> reversal reward rules.
     - `dynamic_shortcut_maze`: Tolman shortcut gate opening + simultaneous bank polarity flip.
"""
from __future__ import annotations

import copy
import math
import os
import sys
from dataclasses import dataclass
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
    "foraging_labyrinth",
    "slam_drift_arena",
    "two_room_atlas_A",
    "two_room_atlas_B",
    "history_t_maze",
    "dynamic_shortcut_maze",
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


def verify_egocentric_zero_gps_obs(obs: dict[str, Any]) -> dict[str, Any]:
    """
    Verify observation strictly obeys the Zero-GPS, Non-Linguistic, Egocentric contract.
    Uses BOTH an exact key whitelist AND forbidden-key/substring checks.
    """
    _require(isinstance(obs, dict), "Observation must be a dict")
    keys = set(obs.keys())
    extra = sorted(keys - ALLOWED_OBS_KEYS)
    missing = sorted(ALLOWED_OBS_KEYS - keys)
    _require(len(extra) == 0 and len(missing) == 0, f"Obs key whitelist mismatch: extra={extra}, missing={missing}")
    _require(obs.get("ablation_class") == "nonlanguage", "Missing ablation_class='nonlanguage'")

    bad_keys: list[str] = []
    for k in keys:
        kl = str(k).lower()
        if kl in FORBIDDEN_OBS_EXACT_KEYS or any(tok in kl for tok in FORBIDDEN_OBS_SUBSTRINGS):
            bad_keys.append(str(k))
    bad_strs = [str(k) for k, v in obs.items() if k != "ablation_class" and isinstance(v, str)]
    _require(len(bad_keys) == 0 and len(bad_strs) == 0, f"Forbidden obs keys/strings: {bad_keys + bad_strs}")

    odom = obs["ego_odom"]
    _require(isinstance(odom, (tuple, list)) and len(odom) == 3, "ego_odom must be 3-tuple")
    _require(all(math.isfinite(float(v)) for v in odom), "Non-finite ego_odom")

    whisk = obs["whiskers"]
    w_rng = float(obs["whisker_range"])
    _require(isinstance(whisk, (tuple, list)) and len(whisk) == N_WHISKERS, "whiskers must have length 8")
    _require(all(0.0 - 1e-9 <= float(v) <= w_rng + 1e-9 for v in whisk), "whisker distance out of bounds")

    scents = np.asarray(obs["scents"], dtype=np.float64)
    _require(scents.shape == (N_CHEM_BANKS, N_WHISKERS), f"scents shape mismatch: {scents.shape}")
    _require(bool(np.all(np.isfinite(scents))) and float(np.min(scents)) >= -1e-9, "Invalid scents values")

    lm = np.asarray(obs["landmarks"], dtype=np.complex128)
    _require(lm.shape == (N_LANDMARK_DIM,), f"landmarks shape mismatch: {lm.shape}")
    _require(bool(np.all(np.isfinite(lm.real))) and bool(np.all(np.isfinite(lm.imag))), "Non-finite landmarks")

    cue = np.asarray(obs["cued_sig"], dtype=np.complex128)
    _require(cue.shape == (N_CUE_DIM,), f"cued_sig shape mismatch: {cue.shape}")
    _require(bool(np.all(np.isfinite(cue.real))) and bool(np.all(np.isfinite(cue.imag))), "Non-finite cued_sig")

    return {
        "verified": True,
        "ablation_class": "nonlanguage",
        "forbidden_key_count": 0,
        "n_keys": len(keys),
        "whisker_count": N_WHISKERS,
        "scent_shape": [int(scents.shape[0]), int(scents.shape[1])],
        "landmark_dim": N_LANDMARK_DIM,
        "cue_dim": N_CUE_DIM,
    }


def _wrap_angle(ang: float) -> float:
    return float(math.atan2(math.sin(ang), math.cos(ang)))


def _rot_pt(u: float, v: float, ang: float) -> tuple[float, float]:
    c = math.cos(ang)
    s = math.sin(ang)
    return float(u * c - v * s), float(u * s + v * c)


def _point_to_segment(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> tuple[float, float, float]:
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


def _orient2d(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


def _on_segment(ax: float, ay: float, bx: float, by: float, px: float, py: float, eps: float = 1e-11) -> bool:
    return (
        min(ax, bx) - eps <= px <= max(ax, bx) + eps
        and min(ay, by) - eps <= py <= max(ay, by) + eps
    )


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
    # Quick AABB reject
    if max(ax, bx) < min(cx, dx) - 1e-11 or max(cx, dx) < min(ax, bx) - 1e-11:
        return False
    if max(ay, by) < min(cy, dy) - 1e-11 or max(cy, dy) < min(ay, by) - 1e-11:
        return False

    o1 = _orient2d(ax, ay, bx, by, cx, cy)
    o2 = _orient2d(ax, ay, bx, by, dx, dy)
    o3 = _orient2d(cx, cy, dx, dy, ax, ay)
    o4 = _orient2d(cx, cy, dx, dy, bx, by)
    eps = 1e-12

    if (o1 > eps and o2 < -eps or o1 < -eps and o2 > eps) and (o3 > eps and o4 < -eps or o3 < -eps and o4 > eps):
        return True
    if abs(o1) <= eps and _on_segment(ax, ay, bx, by, cx, cy):
        return True
    if abs(o2) <= eps and _on_segment(ax, ay, bx, by, dx, dy):
        return True
    if abs(o3) <= eps and _on_segment(cx, cy, dx, dy, ax, ay):
        return True
    if abs(o4) <= eps and _on_segment(cx, cy, dx, dy, bx, by):
        return True
    return False


def _ray_capsule_hit(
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
    """
    Exact continuous ray-capsule intersection distance t in [0, max_t] for unit ray
    O + t*D against capsule of radius `rad` around segment (x1, y1)-(x2, y2).
    """
    best = max_t
    # 1. Circular endcaps (never block rays moving outward from surface!)
    for ex, ey in ((x1, y1), (x2, y2)):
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
            sq = math.sqrt(disc)
            t0 = 0.5 * (-b - sq)
            if 0.0 <= t0 < best:
                best = t0

    # 2. Parallel slab bounded by segment span (never block outward rays!)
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
            if p_n * d_n < 0.0 or (abs(p_n) < 1e-9):
                return 0.0
        elif abs(d_n) > 1e-12:
            for side in (-rad, rad):
                t_hit = (side - p_n) / d_n
                if 0.0 <= t_hit < best:
                    u_hit = p_u + t_hit * d_u
                    if 0.0 <= u_hit <= slen:
                        best = t_hit
    return best


def _ray_circle_rim_hit(ox: float, oy: float, dx: float, dy: float, max_t: float, lim_r: float) -> float:
    """Distance along unit ray O + t*D from inside circle until hitting radius lim_r."""
    b = 2.0 * (ox * dx + oy * dy)
    c = ox * ox + oy * oy - lim_r * lim_r
    if c >= 0.0:
        return 0.0
    disc = b * b - 4.0 * c
    if disc < 0.0:
        return max_t
    t_hit = 0.5 * (-b + math.sqrt(disc))
    if 0.0 <= t_hit < max_t:
        return t_hit
    return max_t


def _make_orthonormal_complex_bank(rng: np.random.Generator, n_patterns: int, dim: int) -> np.ndarray:
    """Generate unit-norm (and mutually orthogonal up to dim) unlabeled complex sensory textures."""
    out = np.zeros((n_patterns, dim), dtype=np.complex128)
    basis_blocks: list[np.ndarray] = []
    n_blocks = (n_patterns + dim - 1) // dim
    for _ in range(n_blocks):
        raw = rng.standard_normal((dim, dim)) + 1j * rng.standard_normal((dim, dim))
        q, _ = np.linalg.qr(raw)
        basis_blocks.append(q.T)  # rows are unit-norm & mutually orthogonal!
    stacked = np.vstack(basis_blocks)[:n_patterns]
    for i in range(n_patterns):
        nrm = float(np.linalg.norm(stacked[i]))
        out[i] = stacked[i] / max(1e-12, nrm)
    return out


@dataclass
class D420WorldConfig:
    preset: str = "foraging_labyrinth"
    rotation_rad: float = 0.0
    dish_radius: float = 0.96
    dt_world: float = 0.05
    amoeba_radius: float = 0.042
    wall_half_thickness: float = 0.015
    whisker_range: float = 0.24
    scent_range: float = 0.34
    landmark_range: float = 0.36
    # Physical odometry & gyroscope drift noise (strictly > 0!)
    sigma_odom: float = 0.0055
    sigma_gyro: float = 0.014
    # Metabolic economics
    initial_viability: float = 1.00
    min_viability: float = 0.0
    max_viability: float = 1.50
    think_wait_cost: float = 0.0015
    act_thrust_cost: float = 0.0058
    goal_gain: float = 0.60
    nutrient_gain: float = 0.34
    toxin_penalty: float = -0.32
    toxin_knockback: float = 0.13
    toxin_cooldown_ticks: int = 10
    entity_capture_radius: float = 0.088
    thrust_step_speed: float = 1.48
    max_turn_rad: float = 0.36
    starvation_enabled: bool = True
    respawn_goal_on_capture: bool = False
    respawn_agent_on_goal: bool = False
    permute_banks: bool = True
    # T-maze specific parameters
    t_maze_cue_id: int = 0             # Unlabeled sensory cue pattern 0 or 1
    t_maze_correct_arm: int = 0        # 0 = Left (+x_local < 0), 1 = Right (+x_local > 0)
    t_maze_cue_ticks: int = 4
    t_maze_distractor_start: int = 5
    t_maze_distractor_end: int = 7
    t_maze_distractor_scale: float = 0.42

    def __post_init__(self) -> None:
        _require(self.preset in MAZE_PRESETS, f"Unknown maze preset: {self.preset!r}")
        _require(self.dish_radius > 0.2, "Invalid dish_radius")
        _require(0.01 <= self.amoeba_radius <= 0.12, "Invalid amoeba_radius")
        _require(0.004 <= self.wall_half_thickness <= 0.06, "Invalid wall_half_thickness")
        _require(self.sigma_odom > 0.0 and self.sigma_gyro > 0.0, "Physical odometry & gyro noise must be > 0")
        _require(self.t_maze_cue_id in (0, 1), "t_maze_cue_id must be 0 or 1")
        _require(self.t_maze_correct_arm in (0, 1), "t_maze_correct_arm must be 0 or 1")


class EgocentricMazeWorld:
    """
    Strictly egocentric, zero-GPS, tunnel-proof continuous 2D maze world.
    """

    def __init__(
        self,
        seed: int,
        config: D420WorldConfig | None = None,
        *,
        shared_bank_perm: tuple[int, int, int] | None = None,
        shared_landmark_bank: tuple[np.ndarray, np.ndarray] | None = None,
        shared_cue_bank: np.ndarray | None = None,
    ):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D420WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 94201, self.seed])

        # Unlabeled chemical bank permutation: maps semantic role ("goal", "nutrient", "toxin") -> bank index {0,1,2}
        if shared_bank_perm is not None:
            perm = [int(shared_bank_perm[0]), int(shared_bank_perm[1]), int(shared_bank_perm[2])]
        elif self.cfg.permute_banks:
            perm_rng = np.random.default_rng([20261129, 94207, self.seed])
            perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        else:
            perm = [0, 1, 2]
        self.role_to_bank: dict[str, int] = {
            "goal": perm[0],
            "nutrient": perm[1],
            "toxin": perm[2],
        }

        # Unlabeled sensory textures (isotropic 8-dim + oriented 8-dim) and T-maze cue bank (8-dim)
        if shared_landmark_bank is not None:
            self._lm_iso_bank = np.array(shared_landmark_bank[0], dtype=np.complex128, copy=True)
            self._lm_ori_bank = np.array(shared_landmark_bank[1], dtype=np.complex128, copy=True)
        else:
            tex_rng = np.random.default_rng([20261129, 94211, self.seed])
            self._lm_iso_bank = _make_orthonormal_complex_bank(tex_rng, 24, 8)
            self._lm_ori_bank = _make_orthonormal_complex_bank(tex_rng, 24, 8)

        if shared_cue_bank is not None:
            self._cue_bank = np.array(shared_cue_bank, dtype=np.complex128, copy=True)
        else:
            cue_rng = np.random.default_rng([20261129, 94217, self.seed])
            self._cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, N_CUE_DIM)

        self.walls: list[dict[str, Any]] = []
        self.entities: list[dict[str, Any]] = []
        self.landmarks: list[dict[str, Any]] = []
        self._start_local: tuple[float, float] = (0.0, 0.0)
        self._start_heading_local: float = 0.0
        self._initial_entities: list[dict[str, Any]] = []
        self._next_wall_id: int = 1
        self._next_ent_id: int = 1
        self._next_lm_id: int = 1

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

        self.goal_captures: int = 0
        self.nutrient_captures: int = 0
        self.toxin_hits: int = 0
        self.think_ticks: int = 0
        self.act_ticks: int = 0
        self.path_length_total: float = 0.0
        self.capture_steps: list[int] = []
        self.t_maze_choice: int | None = None
        self.t_maze_correct: bool | None = None
        self.polarity_flipped: bool = False

        self._whisker_dists = np.full(N_WHISKERS, float(self.cfg.whisker_range), dtype=np.float64)
        self._setup_preset(self.cfg.preset, float(self.cfg.rotation_rad))
        self._initial_entities = copy.deepcopy(self.entities)
        self.birth_x = float(self.x)
        self.birth_y = float(self.y)
        self.birth_heading = float(self.heading)
        self._update_whiskers()

    # ------------------------------------------------------------------
    # Geometry Builders (Local Maze Coordinates -> Continuous Rotation)
    # ------------------------------------------------------------------
    def _add_wall_local(
        self,
        u1: float,
        v1: float,
        u2: float,
        v2: float,
        *,
        is_shortcut: bool = False,
        active: bool = True,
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
        arm_index: int | None = None,
        bank_override: int | None = None,
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        val = (
            float(self.cfg.goal_gain)
            if kind == "goal"
            else float(self.cfg.nutrient_gain)
            if kind == "nutrient"
            else float(self.cfg.toxin_penalty)
            if kind == "toxin"
            else 0.0
        )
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
            "arm_index": arm_index,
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

    def _add_outer_box(self, half: float = 0.66) -> None:
        self._add_wall_local(-half, -half, +half, -half)
        self._add_wall_local(+half, -half, +half, +half)
        self._add_wall_local(+half, +half, -half, +half)
        self._add_wall_local(-half, +half, -half, -half)

    def _set_start_local(self, u: float, v: float, heading_local: float) -> None:
        self._start_local = (float(u), float(v))
        self._start_heading_local = float(heading_local)
        ang = float(self.cfg.rotation_rad)
        self.x, self.y = _rot_pt(u, v, ang)
        self.heading = _wrap_angle(ang + float(heading_local))

    def _setup_preset(self, preset: str, rot: float) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()

        if preset == "foraging_labyrinth":
            self._build_foraging_labyrinth()
        elif preset == "slam_drift_arena":
            self._build_slam_drift_arena()
        elif preset == "two_room_atlas_A":
            self._build_two_room_atlas(is_room_b=False)
        elif preset == "two_room_atlas_B":
            self._build_two_room_atlas(is_room_b=True)
        elif preset == "history_t_maze":
            self._build_history_t_maze()
        elif preset == "dynamic_shortcut_maze":
            self._build_dynamic_shortcut_maze()
        else:
            raise ValueError(f"Unsupported preset: {preset!r}")

    def _build_foraging_labyrinth(self) -> None:
        """
        Seeded 4x4 braided labyrinth inside [-0.66, +0.66]^2 (16 chambers, corridor width 0.33).
        Uses simple component-relabeling spanning tree + 3 braided loops (ZERO graph search!).
        """
        half = 0.66
        n_cells = 4
        cell_w = (2.0 * half) / float(n_cells)  # 0.33
        self._add_outer_box(half)

        maze_rng = np.random.default_rng([20261129, 94231, self.seed])

        # List all 24 interior walls between adjacent (ci, cj) cells
        # Vertical interior wall: ('V', ci, cj) between (ci, cj) and (ci+1, cj)
        # Horizontal interior wall: ('H', ci, cj) between (ci, cj) and (ci, cj+1)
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
        comp = list(range(n_cells * n_cells))
        closed_edges: list[tuple[str, int, int, int, int]] = []

        for idx in order:
            kind, ci, cj, a, b = edges[int(idx)]
            ca = comp[a]
            cb = comp[b]
            if ca != cb:
                # Carve passage by relabeling all cells in component cb -> ca
                for k in range(len(comp)):
                    if comp[k] == cb:
                        comp[k] = ca
            else:
                closed_edges.append((kind, ci, cj, a, b))

        # Braid 4 extra passages so multiple routes exist (allowing toxin detour & nutrient loops)
        n_braid = min(4, len(closed_edges))
        final_walls = closed_edges[n_braid:]

        for kind, ci, cj, _, _ in final_walls:
            if kind == "V":
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                self._add_wall_local(u, v1, u, v2)
            else:
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                self._add_wall_local(u1, v, u2, v)

        def _cell_center(ci: int, cj: int) -> tuple[float, float]:
            return (
                -half + (float(ci) + 0.5) * cell_w,
                -half + (float(cj) + 0.5) * cell_w,
            )

        # Start at bottom-left (0, 0), Hidden Golden Goal at opposite corner (3, 3)
        su, sv = _cell_center(0, 0)
        self._set_start_local(su, sv, 0.25 * math.pi)
        gu, gv = _cell_center(3, 3)
        self._add_entity_local("goal", gu, gv)

        # Green nutrient refuel alcoves along intermediate zones
        for ci, cj in ((1, 1), (2, 1), (1, 2)):
            nu, nv = _cell_center(ci, cj)
            self._add_entity_local("nutrient", nu, nv)

        # Red toxin hazards placed off-center hugging corridor flanks (skirtable once learned, hazardous when blind!)
        for ci, cj, du, dv in ((0, 2, -0.095, 0.085), (2, 0, 0.095, -0.085), (3, 1, 0.095, 0.0), (1, 3, 0.0, 0.095)):
            tu, tv = _cell_center(ci, cj)
            self._add_entity_local("toxin", tu + du, tv + dv)

        # 8 mutually orthonormal local unlabeled landmarks across key junctions, Start & Goal
        lm_cells = [
            (0, 0), (1, 0), (3, 0),
            (0, 2), (1, 1), (2, 2),
            (3, 2), (3, 3),
        ]
        for idx, (ci, cj) in enumerate(lm_cells):
            lu, lv = _cell_center(ci, cj)
            self._add_landmark_local(lu, lv, idx, grain_local=0.37 * idx)

    def _build_slam_drift_arena(self) -> None:
        """
        Multi-baffle hidden-goal arena inside [-0.66, +0.66]^2 designed specifically
        to test Hermitian landmark phase-locking (`C_grid_lm`, `C_hd_lm`) against odometry drift.
        """
        half = 0.66
        self._add_outer_box(half)
        # S-shaped staggered vertical baffles creating 3 distinct walled corridors
        self._add_wall_local(-0.22, -half, -0.22, +0.26)
        self._add_wall_local(+0.22, -0.26, +0.22, +half)

        self._set_start_local(-0.44, -0.44, 0.5 * math.pi)
        self._add_entity_local("goal", +0.44, +0.44)
        self._add_entity_local("nutrient", 0.0, 0.0)
        self._add_entity_local("toxin", -0.44, +0.48)

        # 8 unlabeled local landmarks along Start, turns, corridors, and Goal
        lm_pts = [
            (-0.44, -0.44),
            (-0.44, +0.02),
            (-0.22, +0.46),
            (0.00, +0.24),
            (0.00, -0.24),
            (+0.22, -0.46),
            (+0.44, -0.02),
            (+0.44, +0.44),
        ]
        for idx, (lu, lv) in enumerate(lm_pts):
            self._add_landmark_local(lu, lv, idx, grain_local=0.55 * idx)

    def _build_two_room_atlas(self, *, is_room_b: bool) -> None:
        """
        Two mutually-conflicting walled rooms (`Room A` vs `Room B`) sharing identical
        Start vestibule and foyer fillers, where Room A's Goal/Nutrient wing is Room B's
        Toxin wing and vice versa (making 1-sheet storage catastrophically interfering!).
        Uses 8 mutually orthonormal landmark patterns in C^8:
          - Patterns 0, 1: shared vestibule & foyer fillers (identical in Room A & Room B)
          - Patterns 2, 3, 4: unique to Room A
          - Patterns 5, 6, 7: unique to Room B (exact 0 inner product with Room A)
        """
        half = 0.66
        self._add_outer_box(half)
        self._set_start_local(0.0, -0.52, 0.5 * math.pi)

        # Shared entrance vestibule funneling both rooms cleanly over the doorway (0.0, -0.24)
        self._add_wall_local(-0.15, -half, -0.15, -0.22)
        self._add_wall_local(+0.15, -half, +0.15, -0.22)
        # Central upper divider wall separating Left wing (x < 0) and Right wing (x > 0)
        self._add_wall_local(0.0, -0.02, 0.0, +half)

        if not is_room_b:
            # Room A: LEFT wing has Nutrient + Goal; RIGHT wing is a mirrored Toxin trap!
            self._add_entity_local("goal", -0.42, +0.44)
            self._add_entity_local("nutrient", -0.34, +0.04)
            self._add_entity_local("toxin", +0.34, +0.04)
            self._add_entity_local("toxin", +0.42, +0.44)
            room_pat_offset = 2  # Patterns 2, 3, 4 unique to Room A
            room_pts = [
                (0.00, -0.24),
                (-0.34, +0.04),
                (-0.42, +0.44),
            ]
        else:
            # Room B: EXACT MIRROR CONFLICT — RIGHT wing has Nutrient + Goal; LEFT wing has Toxins!
            self._add_entity_local("goal", +0.42, +0.44)
            self._add_entity_local("nutrient", +0.34, +0.04)
            self._add_entity_local("toxin", -0.34, +0.04)
            self._add_entity_local("toxin", -0.42, +0.44)
            room_pat_offset = 5  # Patterns 5, 6, 7 unique to Room B (exact 0 overlap with Room A!)
            room_pts = [
                (0.00, -0.24),
                (+0.34, +0.04),
                (+0.42, +0.44),
            ]

        # Shared Start & foyer-flank filler landmarks (patterns 0, 1 IDENTICAL in BOTH rooms!)
        self._add_landmark_local(0.0, -0.52, 0, grain_local=0.0)
        self._add_landmark_local(-0.44, -0.48, 1, grain_local=0.4)
        self._add_landmark_local(+0.44, -0.48, 1, grain_local=0.4)

        # Room-specific unlabeled landmarks at doorway (0, -0.22) + active wing
        for idx, (lu, lv) in enumerate(room_pts):
            self._add_landmark_local(lu, lv, room_pat_offset + idx, grain_local=0.5 * idx)

    def _build_history_t_maze(self) -> None:
        """
        Walled T-maze with transient unlabeled entrance cue, 3 identical shared filler
        landmarks along the stem corridor, opposite mid-corridor distractor, and
        symmetric Left/Right arms whose rewarding orb lies beyond scent range from the junction.
        """
        # Stem corridor: x in [-0.15, +0.15], y from -0.60 to +0.14
        # Crossbar arms: y in [+0.14, +0.42], x from -0.64 to +0.64
        self._add_wall_local(-0.15, -0.60, +0.15, -0.60)  # Bottom cap
        self._add_wall_local(-0.15, -0.60, -0.15, +0.14)  # Left stem wall
        self._add_wall_local(+0.15, -0.60, +0.15, +0.14)  # Right stem wall
        self._add_wall_local(-0.64, +0.14, -0.15, +0.14)  # Left arm bottom
        self._add_wall_local(+0.15, +0.14, +0.64, +0.14)  # Right arm bottom
        self._add_wall_local(-0.64, +0.42, +0.64, +0.42)  # Top crossbar wall
        self._add_wall_local(-0.64, +0.14, -0.64, +0.42)  # Left arm endwall
        self._add_wall_local(+0.64, +0.14, +0.64, +0.42)  # Right arm endwall

        self._set_start_local(0.0, -0.48, 0.5 * math.pi)

        # Shared corridor filler landmarks (ALL using identical pattern 0 on every trial!)
        self._add_landmark_local(0.0, -0.32, 0, grain_local=0.0)
        self._add_landmark_local(0.0, -0.12, 0, grain_local=0.0)
        self._add_landmark_local(0.0, +0.08, 0, grain_local=0.0)

        # Arm reward/penalty orbs strictly out of scent range from junction (dist = 0.52 > 0.34)
        correct_arm = int(self.cfg.t_maze_correct_arm)
        left_kind = "goal" if correct_arm == 0 else "toxin"
        right_kind = "goal" if correct_arm == 1 else "toxin"
        self._add_entity_local(left_kind, -0.52, +0.28, arm_index=0)
        self._add_entity_local(right_kind, +0.52, +0.28, arm_index=1)

    def _build_dynamic_shortcut_maze(self) -> None:
        """
        Dynamic world for exploratory `S_dyn`: closed central shortcut wall + two
        polarity-flippable chemical banks (Green <-> Red) that switch simultaneously in Phase 2.
        """
        half = 0.66
        self._add_outer_box(half)
        # Left & right fixed divider walls + openable central shortcut gate
        self._add_wall_local(-half, 0.0, -0.18, 0.0)
        self._add_wall_local(-0.18, 0.0, +0.18, 0.0, is_shortcut=True, active=True)
        self._add_wall_local(+0.18, 0.0, +0.34, 0.0)

        self._set_start_local(-0.08, -0.48, 0.5 * math.pi)
        self._add_entity_local("goal", -0.08, +0.48)
        self._add_entity_local("nutrient", +0.48, -0.02)
        self._add_entity_local("toxin", -0.34, -0.22)
        self._add_entity_local("nutrient", +0.02, +0.16)

        lm_pts = [
            (-0.08, -0.48),
            (+0.46, -0.36),
            (+0.46, +0.36),
            (-0.08, +0.48),
            (-0.44, -0.24),
            (-0.44, +0.24),
            (0.00, 0.00),
        ]
        for idx, (lu, lv) in enumerate(lm_pts):
            self._add_landmark_local(lu, lv, idx, grain_local=0.45 * idx)

    # ------------------------------------------------------------------
    # Dynamic World Interventions & Multi-Life Respawn
    # ------------------------------------------------------------------
    def open_shortcut_gate(self) -> bool:
        opened = False
        for w in self.walls:
            if w.get("is_shortcut", False) and w.get("active", True):
                w["active"] = False
                opened = True
        return opened

    def flip_nutrient_toxin_polarity(self) -> None:
        """Swap real metabolic polarity of nutrient <-> toxin banks (keeping bank IDs unchanged!)."""
        self.polarity_flipped = not self.polarity_flipped
        for e in self.entities:
            if e["kind"] == "nutrient":
                e["kind"] = "toxin"
                e["value"] = float(self.cfg.toxin_penalty)
            elif e["kind"] == "toxin":
                e["kind"] = "nutrient"
                e["value"] = float(self.cfg.nutrient_gain)
        for e in self._initial_entities:
            if e["kind"] == "nutrient":
                e["kind"] = "toxin"
                e["value"] = float(self.cfg.toxin_penalty)
            elif e["kind"] == "toxin":
                e["kind"] = "nutrient"
                e["value"] = float(self.cfg.nutrient_gain)

    def respawn_at_start(
        self,
        *,
        jitter_pos: float = 0.04,
        jitter_ang: float = 0.25,
        reset_entities: bool = True,
        reset_viability: bool = True,
    ) -> None:
        """
        Respawn organism near Start (keeping organism memory intact, ZERO coordinates given!).
        Rejects any jittered pose that would collide with an active wall.
        """
        ang = float(self.cfg.rotation_rad)
        sx, sy = _rot_pt(self._start_local[0], self._start_local[1], ang)
        r_eff = float(self.cfg.amoeba_radius) + float(self.cfg.wall_half_thickness) + 0.015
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
                for w in self.walls:
                    if not w.get("active", True):
                        continue
                    d, _, _ = _point_to_segment(cand_x, cand_y, w["x1"], w["y1"], w["x2"], w["y2"])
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

    def local_t_maze_coords(self) -> tuple[float, float]:
        """World-internal helper (for benchmark harness logging/mid-corridor intervention ONLY)."""
        ang = float(self.cfg.rotation_rad)
        c = math.cos(ang)
        s = math.sin(ang)
        u = self.x * c + self.y * s
        v = -self.x * s + self.y * c
        return float(u), float(v)

    def world_to_birth_frame(self, wx: float, wy: float) -> tuple[float, float]:
        """Transform true world point into the organism's Trial-1 birth coordinate frame (eval only!)."""
        dx = float(wx) - self.birth_x
        dy = float(wy) - self.birth_y
        c = math.cos(-self.birth_heading)
        s = math.sin(-self.birth_heading)
        return float(dx * c - dy * s), float(dx * s + dy * c)

    # ------------------------------------------------------------------
    # Wall Occlusion & Local Egocentric Sensors
    # ------------------------------------------------------------------
    def _line_blocked_by_walls(self, ax: float, ay: float, bx: float, by: float) -> bool:
        for w in self.walls:
            if not w.get("active", True):
                continue
            if segments_intersect(ax, ay, bx, by, w["x1"], w["y1"], w["x2"], w["y2"]):
                return True
        return False

    def _update_whiskers(self) -> None:
        r_max = float(self.cfg.whisker_range)
        dish_r = float(self.cfg.dish_radius)
        ox, oy = float(self.x), float(self.y)
        hd = float(self.heading)
        for k in range(N_WHISKERS):
            ray_ang = hd + float(BODY_RAY_ANGLES[k])
            dx = math.cos(ray_ang)
            dy = math.sin(ray_ang)
            best = _ray_circle_rim_hit(ox, oy, dx, dy, r_max, dish_r)
            for w in self.walls:
                if not w.get("active", True):
                    continue
                t_hit = _ray_capsule_hit(
                    ox, oy, dx, dy, best,
                    w["x1"], w["y1"], w["x2"], w["y2"],
                    float(w["thickness"]),
                )
                if t_hit < best:
                    best = t_hit
            self._whisker_dists[k] = max(0.0, min(r_max, best))

    def observe(self) -> dict[str, Any]:
        """
        Return strictly egocentric, zero-GPS, unlabeled local sensory observation.
        """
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

        # 2. Local unlabeled 16-dim complex landmark sensory bank (r_lm = 0.36, wall-occluded!)
        #    Channels 0..7: isotropic texture modulated by smooth distance & subtle front bearing
        #    Channels 8..15: body-frame grain-oriented texture exp(i*(heading - grain_ang))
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
            # Smooth localized Gaussian distance kernel inside r_lm = 0.36 (peaking sharply near pad center)
            g_dist = math.exp(-(dist * dist) / (2.0 * 0.13 * 0.13))
            if dist > 1e-8:
                brg_ego = _wrap_angle(math.atan2(dy, dx) - hd)
                brg_mod = 0.88 + 0.12 * math.cos(brg_ego)
            else:
                brg_mod = 1.0
            env = g_dist * brg_mod
            z_lm[0:8] += env * lm["iso_vec"]
            # Purely egocentric relative grain orientation: delta_grain = grain_ang - heading
            # Phase rotation exp(-i * delta_grain) = exp(i * (heading - grain_ang))
            ori_rot = complex(math.cos(hd - float(lm["grain_ang"])), math.sin(hd - float(lm["grain_ang"])))
            z_lm[8:16] += env * ori_rot * lm["ori_vec"]

        # 3. Unlabeled 8-dim complex transient entrance cue / mid-corridor distractor (T-maze only)
        cued_sig = np.zeros(N_CUE_DIM, dtype=np.complex128)
        if self.cfg.preset == "history_t_maze":
            cid = int(self.cfg.t_maze_cue_id)
            if self.step_count < int(self.cfg.t_maze_cue_ticks):
                cued_sig = self._cue_bank[cid].copy()
            elif int(self.cfg.t_maze_distractor_start) <= self.step_count < int(self.cfg.t_maze_distractor_end):
                cued_sig = float(self.cfg.t_maze_distractor_scale) * self._cue_bank[1 - cid]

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
    # Mathematically Tunnel-Proof Swept Motion & Physics Step
    # ------------------------------------------------------------------
    def _sweep_once(self, ox: float, oy: float, dx: float, dy: float) -> tuple[float, float, bool, float, float, float]:
        """
        Sweep point (ox, oy) along displacement (dx, dy) against ALL active wall capsules
        and the dish rim, stopping strictly at `t_hit * 0.96`.
        Returns (nx, ny, hit_any, rem_dx, rem_dy, hit_nx_ny_packed -> returns normal separately).
        """
        dist = math.hypot(dx, dy)
        if dist <= 1e-12:
            return ox, oy, False, 0.0, 0.0, 0.0
        ux = dx / dist
        uy = dy / dist
        ra = float(self.cfg.amoeba_radius)
        lim_r = float(self.cfg.dish_radius) - ra

        best_t = dist
        hit_kind = 0  # 0=none, 1=rim, 2=wall
        hit_wall: dict[str, Any] | None = None

        t_rim = _ray_circle_rim_hit(ox, oy, ux, uy, best_t, lim_r)
        if t_rim < best_t:
            best_t = t_rim
            hit_kind = 1

        for w in self.walls:
            if not w.get("active", True):
                continue
            r_eff = ra + float(w["thickness"])
            t_w = _ray_capsule_hit(ox, oy, ux, uy, best_t, w["x1"], w["y1"], w["x2"], w["y2"], r_eff)
            if t_w < best_t:
                best_t = t_w
                hit_kind = 2
                hit_wall = w

        if hit_kind == 0:
            return ox + dx, oy + dy, False, 0.0, 0.0, 0.0

        t_safe = max(0.0, best_t * 0.96)
        nx = ox + t_safe * ux
        ny = oy + t_safe * uy
        rem = max(0.0, dist - t_safe)

        # Compute inward surface normal at impact point for frictionless tangential slide
        if hit_kind == 1:
            rr = max(1e-9, math.hypot(nx, ny))
            norm_x, norm_y = -nx / rr, -ny / rr
        else:
            _require(hit_wall is not None, "Internal hit_wall missing")
            _, cx, cy = _point_to_segment(nx, ny, hit_wall["x1"], hit_wall["y1"], hit_wall["x2"], hit_wall["y2"])
            dd = math.hypot(nx - cx, ny - cy)
            if dd > 1e-9:
                norm_x, norm_y = (nx - cx) / dd, (ny - cy) / dd
            else:
                wx = hit_wall["x2"] - hit_wall["x1"]
                wy = hit_wall["y2"] - hit_wall["y1"]
                wl = max(1e-9, math.hypot(wx, wy))
                norm_x, norm_y = -wy / wl, wx / wl

        # Project remaining displacement onto tangent (remove into-wall component)
        rdx = rem * ux
        rdy = rem * uy
        vn = rdx * norm_x + rdy * norm_y
        if vn < 0.0:
            rdx -= vn * norm_x
            rdy -= vn * norm_y
        return nx, ny, True, rdx, rdy, 1.0

    def _move_swept(self, dx: float, dy: float) -> bool:
        """
        Tunnel-proof 2-pass swept move (primary + tangential slide) with exact
        post-move segment-segment centreline crossing verification.
        """
        x0, y0 = float(self.x), float(self.y)
        x1, y1, hit1, rdx, rdy, _ = self._sweep_once(x0, y0, dx, dy)
        hit_any = hit1
        if hit1 and math.hypot(rdx, rdy) > 1e-9:
            x2, y2, hit2, _, _, _ = self._sweep_once(x1, y1, rdx, rdy)
            hit_any = hit_any or hit2
        else:
            x2, y2 = x1, y1

        # Independent exact 2D segment-segment wall-centreline crossing guard
        crossed = False
        for w in self.walls:
            if not w.get("active", True):
                continue
            if segments_intersect(x0, y0, x2, y2, w["x1"], w["y1"], w["x2"], w["y2"]):
                crossed = True
                break
        if crossed:
            self.wall_crossings_count += 1
            # Reject crossing move strictly
            return True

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

            # Rotate body-frame thrust into world displacement using world-internal heading
            ch = math.cos(hd_prev)
            sh = math.sin(hd_prev)
            step_scale = float(self.cfg.thrust_step_speed) * float(self.cfg.dt_world)
            dx_cmd = step_scale * (u_fwd * ch - u_lat * sh)
            dy_cmd = step_scale * (u_fwd * sh + u_lat * ch)
            wall_hit = self._move_swept(dx_cmd, dy_cmd)

            # Natural body reorientation toward commanded egocentric thrust direction
            if "turn_cmd" in decision and decision["turn_cmd"] is not None:
                raw_turn = float(decision["turn_cmd"])
            elif u_mag > 0.08:
                raw_turn = 0.55 * math.atan2(u_lat, u_fwd)
            else:
                raw_turn = 0.0
            max_t = float(self.cfg.max_turn_rad)
            dtheta_true = max(-max_t, min(max_t, raw_turn))
            self.heading = _wrap_angle(hd_prev + dtheta_true)

        # Entity capture / metabolic shock check (with tunnel-proof toxin knock-back!)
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
                if self.cfg.preset == "history_t_maze" and e.get("arm_index") is not None:
                    self.t_maze_choice = int(e["arm_index"])
                    self.t_maze_correct = bool(self.t_maze_choice == int(self.cfg.t_maze_correct_arm))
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
                    # Tunnel-proof swept knock-back away from toxin orb!
                    if d_e > 1e-8:
                        kb = float(self.cfg.toxin_knockback)
                        self._move_swept(-(dx_e / d_e) * kb, -(dy_e / d_e) * kb)

        # Also check T-maze arm commitment if organism enters deep into Left/Right arm
        if self.cfg.preset == "history_t_maze" and self.t_maze_choice is None:
            u_loc, v_loc = self.local_t_maze_coords()
            if v_loc > 0.14 and abs(u_loc) >= 0.44:
                self.t_maze_choice = 0 if u_loc < 0.0 else 1
                self.t_maze_correct = bool(self.t_maze_choice == int(self.cfg.t_maze_correct_arm))
                outcome_shock += float(self.cfg.goal_gain) if self.t_maze_correct else float(self.cfg.toxin_penalty)
                if self.t_maze_correct:
                    self.goal_captures += 1
                else:
                    self.toxin_hits += 1

        # Verify total net tick segment (x_prev, y_prev) -> (self.x, self.y) did NOT cross any active wall
        for w in self.walls:
            if not w.get("active", True):
                continue
            if segments_intersect(x_prev, y_prev, self.x, self.y, w["x1"], w["y1"], w["x2"], w["y2"]):
                self.wall_crossings_count += 1
                self.x, self.y = x_prev, y_prev
                break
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

        # Update viability economics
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
            self.respawn_at_start(jitter_pos=0.04, jitter_ang=0.22, reset_entities=True, reset_viability=False)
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
