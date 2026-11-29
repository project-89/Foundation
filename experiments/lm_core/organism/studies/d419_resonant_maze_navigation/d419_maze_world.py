"""
Stage 4B Continuous 2D Biofilm Maze Petri-Dish World (`d419_maze_world.py`).

Pure continuous 2D geometry & physics (zero AI/ML libraries, zero graph-search algorithms,
zero bare `assert` statements, ZERO oracle wall blueprints passed to the organism):
  - Continuous biofilm wall segments inside the circular Petri Dish (`R = 0.96`) with
    sub-stepped capsule-segment collision & frictionless tangential wall sliding.
  - 8 radial physical sensory whiskers (`r_whisk = 0.22`) returning exact local ray-hit
    distances & contact intensities (`0.0` = clear fluid, `1.0` = flush contact).
  - Strict Zero-Oracle Observation Boundary (`verify_zero_oracle_obs`): `observe()`
    NEVER exposes `world.walls`, wall coordinates, maze IDs, or hidden T-maze reward labels.
  - Six continuous maze presets: `u_cup`, `labyrinth`, `shortcut_arena`, `memory_t_maze`,
    `s_corridor`, and `open_dish` (all supporting per-seed orientation rotation & live
    wall drawing/erasing in the Darkfield Particle-Life Observatory).
  - Real metabolic viability economics (`Think = -0.0025`, `Act = -0.0120`, `Goal = +0.40`,
    `Nutrient = +0.28`, `Toxin = -0.35`) with genuine metabolic starvation (`viability <= 0`).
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
WHISKER_ANGLES = np.array([k * (0.25 * math.pi) for k in range(N_WHISKERS)], dtype=np.float64)
WHISKER_DIRS = np.stack([np.cos(WHISKER_ANGLES), np.sin(WHISKER_ANGLES)], axis=1)
SENSORY_QUAD_PHASES = np.array([(k % 4) * 0.5 * math.pi for k in range(4)], dtype=np.float64)
MAZE_PRESETS: tuple[str, ...] = (
    "u_cup",
    "s_corridor",
    "labyrinth",
    "shortcut_arena",
    "memory_t_maze",
    "open_dish",
)

FORBIDDEN_OBS_TOKENS: tuple[str, ...] = (
    "wall",
    "segment",
    "maze",
    "blueprint",
    "graph",
    "shortest",
    "oracle",
    "true_arm",
    "correct_arm",
    "label",
    "token",
    "text",
    "prompt",
    "word",
    "sentence",
    "language_channel",
)


def verify_zero_oracle_obs(obs: dict[str, Any]) -> dict[str, Any]:
    """Verify observation obeys strict non-linguistic & zero-oracle-wall contract."""
    _require(isinstance(obs, dict), "Observation must be a dict")
    _require(obs.get("ablation_class") == "nonlanguage", "Missing ablation_class='nonlanguage'")
    bad_keys: list[str] = []
    for k in obs.keys():
        kl = str(k).lower()
        if any(tok in kl for tok in FORBIDDEN_OBS_TOKENS):
            bad_keys.append(str(k))
    allowed_str_keys = {"ablation_class", "manifold_mode"}
    bad_strs = [str(k) for k, v in obs.items() if k not in allowed_str_keys and isinstance(v, str)]
    _require(len(bad_keys) == 0 and len(bad_strs) == 0, f"Forbidden obs keys/strings: {bad_keys + bad_strs}")
    _require("whiskers" in obs and len(obs["whiskers"]) == N_WHISKERS, "obs.whiskers must have length 8")
    _require("whisker_dists" in obs and len(obs["whisker_dists"]) == N_WHISKERS, "obs.whisker_dists must have length 8")
    return {
        "verified": True,
        "ablation_class": "nonlanguage",
        "forbidden_key_count": 0,
        "whisker_count": N_WHISKERS,
    }


def _rot_pt(u: float, v: float, ang: float) -> tuple[float, float]:
    c = math.cos(ang)
    s = math.sin(ang)
    return float(u * c - v * s), float(u * s + v * c)


def _point_to_segment(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> tuple[float, float, float]:
    """Return (dist, closest_x, closest_y) from point (px, py) to segment (x1, y1)-(x2, y2)."""
    dx = x2 - x1
    dy = y2 - y1
    l2 = dx * dx + dy * dy
    if l2 <= 1e-12:
        return math.hypot(px - x1, py - y1), x1, y1
    t = ((px - x1) * dx + (py - y1) * dy) / l2
    if t < 0.0:
        t = 0.0
    elif t > 1.0:
        t = 1.0
    cx = x1 + t * dx
    cy = y1 + t * dy
    return math.hypot(px - cx, py - cy), cx, cy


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
    Exact continuous ray-capsule intersection distance t in [0, max_t] for ray O + t*D
    against capsule of radius `rad` around segment (x1, y1)-(x2, y2). Returns max_t if no hit.
    """
    best = max_t
    # 1. Check both circular endcaps
    for ex, ey in ((x1, y1), (x2, y2)):
        fx = ox - ex
        fy = oy - ey
        b = 2.0 * (fx * dx + fy * dy)
        c = fx * fx + fy * fy - rad * rad
        if c <= 0.0:
            return 0.0
        disc = b * b - 4.0 * c
        if disc >= 0.0:
            sq = math.sqrt(disc)
            t0 = 0.5 * (-b - sq)
            if 0.0 <= t0 < best:
                best = t0

    # 2. Check infinite slab bounded by segment span
    sx = x2 - x1
    sy = y2 - y1
    slen = math.hypot(sx, sy)
    if slen > 1e-10:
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
            return 0.0
        if abs(d_n) > 1e-10:
            for side in (-rad, rad):
                t_hit = (side - p_n) / d_n
                if 0.0 <= t_hit < best:
                    u_hit = p_u + t_hit * d_u
                    if 0.0 <= u_hit <= slen:
                        best = t_hit
    return best


def _ray_circle_rim_hit(ox: float, oy: float, dx: float, dy: float, max_t: float, dish_r: float) -> float:
    """Distance along unit ray O + t*D from inside dish until hitting circular dish wall r = dish_r."""
    b = 2.0 * (ox * dx + oy * dy)
    c = ox * ox + oy * oy - dish_r * dish_r
    if c >= 0.0:
        return 0.0
    disc = b * b - 4.0 * c
    if disc < 0.0:
        return max_t
    t_hit = 0.5 * (-b + math.sqrt(disc))
    if 0.0 <= t_hit < max_t:
        return t_hit
    return max_t


def compute_contour_radii(
    n_points: int,
    base_radius: float,
    osc_amps: np.ndarray,
    osc_phases: np.ndarray,
    mode: str,
    thrust_mag: float,
    heading: float,
    viability: float,
    whisker_contacts: np.ndarray,
) -> list[float]:
    """Compute living amoeba membrane contour modulated by internal oscillators & tactile whiskers."""
    angles = np.linspace(0.0, 2.0 * math.pi, n_points, endpoint=False)
    v_scale = 0.78 + 0.22 * min(1.5, max(0.18, viability))
    r = np.full(n_points, base_radius * v_scale, dtype=np.float64)

    n_modes = min(6, len(osc_amps), len(osc_phases))
    for m in range(1, n_modes + 1):
        amp_m = float(osc_amps[m - 1])
        ph_m = float(osc_phases[m - 1])
        coeff = 0.060 * base_radius * min(2.0, amp_m) / float(m)
        r += coeff * np.cos(m * angles - ph_m)

    if mode == "act" and thrust_mag > 1e-6:
        protrude = 0.34 * base_radius * min(1.4, thrust_mag)
        cos_d = np.cos(angles - heading)
        r += protrude * np.maximum(0.0, cos_d) ** 2 - 0.10 * protrude * np.maximum(0.0, -cos_d)

    # Subtle physical membrane indentation where whiskers touch biofilm walls
    for k in range(min(N_WHISKERS, len(whisker_contacts))):
        wc = float(whisker_contacts[k])
        if wc > 0.25:
            ang_w = float(WHISKER_ANGLES[k]) - heading
            indent = 0.16 * base_radius * (wc - 0.25) * np.maximum(0.0, np.cos(angles - ang_w)) ** 4
            r -= indent

    r = np.clip(r, 0.45 * base_radius, 1.80 * base_radius)
    return [round(float(val), 6) for val in r]


@dataclass
class D419WorldConfig:
    preset: str = "u_cup"
    rotation_rad: float = 0.0
    domain_half_extent: float = 1.0
    dish_radius: float = 0.96
    dt_world: float = 0.05
    n_contour_points: int = 48
    amoeba_radius: float = 0.052
    wall_half_thickness: float = 0.022
    whisker_range: float = 0.22
    chem_sense_range: float = 0.26
    initial_viability: float = 1.0
    min_viability: float = 0.0
    max_viability: float = 1.5
    think_wait_cost: float = 0.0025
    act_thrust_cost: float = 0.0120
    goal_gain: float = 0.40
    nutrient_gain: float = 0.28
    toxin_penalty: float = -0.35
    entity_capture_radius: float = 0.095
    thrust_step_speed: float = 1.58
    starvation_enabled: bool = True
    respawn_goal_on_capture: bool = True
    respawn_nutrients_on_goal: bool = True
    t_maze_cued_arm: int = 0        # 0 = Left (Arm A), 1 = Right (Arm B)
    t_maze_cue_ticks: int = 6       # Entrance cue flash duration
    t_maze_distractor_start: int = 7
    t_maze_distractor_end: int = 10
    manifold_mode: str = "matched"

    def __post_init__(self) -> None:
        _require(self.preset in MAZE_PRESETS, f"Unknown maze preset: {self.preset!r}")
        _require(math.isfinite(self.dish_radius) and self.dish_radius > 0.0, "dish_radius must be > 0")
        _require(0.0 < self.amoeba_radius < self.dish_radius, "Invalid amoeba_radius")
        _require(0.0 < self.wall_half_thickness < 0.15, "Invalid wall_half_thickness")
        _require(0.05 <= self.whisker_range <= 0.45, "Invalid whisker_range")
        _require(self.t_maze_cued_arm in (0, 1), "t_maze_cued_arm must be 0 or 1")
        _require(self.manifold_mode in ("matched", "wrong"), f"Invalid manifold_mode: {self.manifold_mode!r}")


class MazePetriDishWorld:
    """Continuous 2D biofilm-walled Petri Dish world with strictly local whisker observations."""

    def __init__(self, seed: int, config: D419WorldConfig | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D419WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 91037, self.seed])

        self.walls: list[dict[str, Any]] = []
        self.entities: list[dict[str, Any]] = []
        self.goal_waypoints: list[tuple[float, float]] = []
        self.goal_wp_idx: int = 0
        self.arm_beacons: list[tuple[float, float]] = []
        self._nutrient_home_pos: list[tuple[float, float]] = []
        self._next_wall_id: int = 100
        self._next_ent_id: int = 100

        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.heading = 0.0
        self.speed = 0.0
        self.mode = "think"
        self.viability = float(self.cfg.initial_viability)
        self.unclamped_net_viability = 0.0
        self.starved = False
        self.step_count = 0
        self.sim_time = 0.0
        self.last_outcome = 0.0
        self.last_wall_contact = False
        self.last_capture_kind: str | None = None

        self.goal_captures = 0
        self.nutrient_captures = 0
        self.toxin_hits = 0
        self.think_ticks = 0
        self.act_ticks = 0
        self.think_cost_total = 0.0
        self.act_cost_total = 0.0
        self.path_length_total = 0.0
        self.path_since_last_goal = 0.0
        self.capture_path_lengths: list[float] = []
        self.capture_steps: list[int] = []
        self.t_maze_choice: int | None = None
        self.t_maze_correct: bool | None = None

        self._whisker_dists = np.full(N_WHISKERS, self.cfg.whisker_range, dtype=np.float64)
        self._whisker_contacts = np.zeros(N_WHISKERS, dtype=np.float64)
        self._curvature_grid = self._compute_curvature_grid()
        self._setup_preset(self.cfg.preset, self.cfg.rotation_rad)
        self._update_whiskers()

    def _compute_curvature_grid(self, n: int = 16) -> list[list[float]]:
        xs = np.linspace(-0.92, 0.92, n)
        grid: list[list[float]] = []
        sign = 1.0 if self.cfg.manifold_mode == "matched" else -1.0
        for yy in xs:
            row: list[float] = []
            for xx in xs:
                val = 0.5 + 0.35 * sign * math.sin(2.4 * float(xx)) * math.cos(2.4 * float(yy))
                row.append(round(float(val), 4))
            grid.append(row)
        return grid

    def _add_wall_local(
        self,
        u1: float,
        v1: float,
        u2: float,
        v2: float,
        *,
        wid: int | None = None,
        is_shortcut: bool = False,
        active: bool = True,
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x1, y1 = _rot_pt(u1, v1, ang)
        x2, y2 = _rot_pt(u2, v2, ang)
        if wid is None:
            wid = self._next_wall_id
            self._next_wall_id += 1
        seg = {
            "id": int(wid),
            "x1": round(x1, 5),
            "y1": round(y1, 5),
            "x2": round(x2, 5),
            "y2": round(y2, 5),
            "thickness": float(self.cfg.wall_half_thickness),
            "is_shortcut": bool(is_shortcut),
            "active": bool(active),
        }
        self.walls.append(seg)
        return seg

    def _add_entity_local(
        self,
        kind: str,
        u: float,
        v: float,
        *,
        eid: int | None = None,
        radius: float = 0.048,
        arm_index: int | None = None,
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        if eid is None:
            eid = self._next_ent_id
            self._next_ent_id += 1
        val = (
            float(self.cfg.goal_gain)
            if kind == "goal"
            else float(self.cfg.nutrient_gain)
            if kind == "nutrient"
            else float(self.cfg.toxin_penalty)
            if kind == "toxin"
            else 0.0
        )
        ent: dict[str, Any] = {
            "id": int(eid),
            "kind": str(kind),
            "channel": "gold" if kind == "goal" else "green" if kind == "nutrient" else "red" if kind == "toxin" else "distractor",
            "x": round(x, 5),
            "y": round(y, 5),
            "radius": float(radius),
            "value": val,
            "active": True,
        }
        if arm_index is not None:
            ent["arm_index"] = int(arm_index)
        self.entities.append(ent)
        return ent

    def _jitter(self, scale: float) -> tuple[float, float]:
        if scale <= 0.0:
            return 0.0, 0.0
        return float(self.rng.uniform(-scale, scale)), float(self.rng.uniform(-scale, scale))

    def _setup_preset(self, preset: str, rot: float) -> None:
        self.cfg.preset = preset
        self.cfg.rotation_rad = float(rot)
        self.walls = []
        self.entities = []
        self.goal_waypoints = []
        self.goal_wp_idx = 0
        self.arm_beacons = []
        self._nutrient_home_pos = []
        self._next_wall_id = 10
        self._next_ent_id = 10

        ju, jv = self._jitter(0.022)
        gju, gjv = self._jitter(0.028)

        if preset == "u_cup":
            # Deep concave U-trap opening away from Golden Goal
            self._add_wall_local(+0.10, -0.32, +0.10, +0.32, wid=1)
            self._add_wall_local(-0.36, +0.32, +0.10, +0.32, wid=2)
            self._add_wall_local(-0.36, -0.32, +0.10, -0.32, wid=3)
            sx, sy = _rot_pt(-0.18 + ju, 0.0 + jv, rot)
            self.x, self.y = sx, sy
            self.heading = float(rot)
            wp0 = _rot_pt(+0.48 + gju, 0.0 + gjv, rot)
            wp1 = _rot_pt(-0.62, +0.44, rot)
            wp2 = _rot_pt(+0.52, -0.46, rot)
            self.goal_waypoints = [wp0, wp1, wp2]
            self._add_entity_local("goal", +0.48 + gju, 0.0 + gjv, eid=1, radius=0.056)
            self._add_entity_local("nutrient", -0.56, +0.46, eid=2, radius=0.044)
            self._add_entity_local("nutrient", -0.56, -0.46, eid=3, radius=0.044)

        elif preset == "s_corridor":
            # Crisp 2-baffle S-turn corridor (visual showcase + observatory preset)
            self._add_wall_local(-0.22, -0.88, -0.22, +0.26, wid=1)
            self._add_wall_local(+0.22, -0.26, +0.22, +0.88, wid=2)
            sx, sy = _rot_pt(-0.56 + ju, -0.36 + jv, rot)
            self.x, self.y = sx, sy
            self.heading = float(rot)
            wp0 = _rot_pt(+0.56 + gju, +0.36 + gjv, rot)
            wp1 = _rot_pt(-0.56, -0.36, rot)
            self.goal_waypoints = [wp0, wp1]
            self._add_entity_local("goal", +0.56 + gju, +0.36 + gjv, eid=1, radius=0.056)
            self._add_entity_local("nutrient", -0.22, +0.52, eid=2, radius=0.044)
            self._add_entity_local("nutrient", +0.22, -0.52, eid=3, radius=0.044)
            self._add_entity_local("toxin", -0.02, -0.68, eid=4, radius=0.044)
            self._add_entity_local("toxin", +0.02, +0.68, eid=5, radius=0.044)

        elif preset == "labyrinth":
            # Multi-turn S-baffle labyrinth with dead-end pockets, toxins, and corridor nutrients
            self._add_wall_local(-0.24, -0.88, -0.24, +0.24, wid=1)
            self._add_wall_local(+0.24, -0.24, +0.24, +0.88, wid=2)
            # Dead-end pocket spurs creating side alcoves
            self._add_wall_local(-0.24, -0.46, -0.02, -0.46, wid=3)
            self._add_wall_local(+0.02, +0.46, +0.24, +0.46, wid=4)
            sx, sy = _rot_pt(-0.56 + ju, -0.34 + jv, rot)
            self.x, self.y = sx, sy
            self.heading = float(rot)
            wp0 = _rot_pt(+0.56 + gju, +0.34 + gjv, rot)
            wp1 = _rot_pt(-0.56 - gju, -0.34 - gjv, rot)
            self.goal_waypoints = [wp0, wp1]
            self._add_entity_local("goal", +0.56 + gju, +0.34 + gjv, eid=1, radius=0.056)
            nut_pts = [(-0.22, +0.52), (+0.0, 0.0), (+0.22, -0.52)]
            for idx, (nu, nv) in enumerate(nut_pts):
                self._add_entity_local("nutrient", nu, nv, eid=2 + idx, radius=0.044)
                self._nutrient_home_pos.append(_rot_pt(nu, nv, rot))
            # Toxins tucked cleanly inside the dead-end alcoves
            self._add_entity_local("toxin", -0.10, -0.74, eid=6, radius=0.044)
            self._add_entity_local("toxin", +0.10, +0.74, eid=7, radius=0.044)

        elif preset == "shortcut_arena":
            # Tolman dynamic wall-edit arena: central gate (wid=1, is_shortcut=True) can open live!
            self._add_wall_local(0.0, -0.20, 0.0, +0.20, wid=1, is_shortcut=True, active=True)
            self._add_wall_local(0.0, +0.20, 0.0, +0.62, wid=2)
            self._add_wall_local(0.0, -0.90, 0.0, -0.20, wid=3)
            sx, sy = _rot_pt(-0.24 + ju * 0.5, 0.0 + jv * 0.5, rot)
            self.x, self.y = sx, sy
            self.heading = float(rot)
            wp0 = _rot_pt(+0.24, 0.0, rot)
            wp1 = _rot_pt(-0.24, 0.0, rot)
            self.goal_waypoints = [wp0, wp1]
            self._add_entity_local("goal", +0.24, 0.0, eid=1, radius=0.055)
            self._add_entity_local("nutrient", 0.0, +0.76, eid=2, radius=0.042)
            self._nutrient_home_pos.append(_rot_pt(0.0, +0.76, rot))

        elif preset == "memory_t_maze":
            # Delayed-match-to-sample T-Maze with centered stem runway (prevents pre-junction
            # lateral leaning, matching classic rodent delay T-maze apparatuses) + symmetric arms
            self._add_wall_local(-0.108, -0.78, -0.108, +0.14, wid=1)
            self._add_wall_local(+0.108, -0.78, +0.108, +0.14, wid=2)
            self._add_wall_local(-0.108, -0.78, +0.108, -0.78, wid=3)
            self._add_wall_local(-0.74, +0.52, +0.74, +0.52, wid=4)
            self._add_wall_local(-0.74, +0.14, -0.108, +0.14, wid=5)
            self._add_wall_local(+0.108, +0.14, +0.74, +0.14, wid=6)
            self._add_wall_local(-0.74, +0.14, -0.74, +0.52, wid=7)
            self._add_wall_local(+0.74, +0.14, +0.74, +0.52, wid=8)
            sx, sy = _rot_pt(0.0 + ju * 0.15, -0.64 + jv * 0.3, rot)
            self.x, self.y = sx, sy
            self.heading = float(rot + 0.5 * math.pi)
            arm_a = _rot_pt(-0.55, +0.33, rot)
            arm_b = _rot_pt(+0.55, +0.33, rot)
            self.arm_beacons = [arm_a, arm_b]
            cued = int(self.cfg.t_maze_cued_arm)
            kind_a = "goal" if cued == 0 else "toxin"
            kind_b = "goal" if cued == 1 else "toxin"
            self._add_entity_local(kind_a, -0.55, +0.33, eid=1, radius=0.058, arm_index=0)
            self._add_entity_local(kind_b, +0.55, +0.33, eid=2, radius=0.058, arm_index=1)

        else:  # open_dish
            sx, sy = _rot_pt(-0.35 + ju, -0.20 + jv, rot)
            self.x, self.y = sx, sy
            self.heading = float(rot)
            wp0 = _rot_pt(+0.48, +0.42, rot)
            wp1 = _rot_pt(-0.50, +0.42, rot)
            wp2 = _rot_pt(+0.48, -0.45, rot)
            wp3 = _rot_pt(-0.48, -0.45, rot)
            self.goal_waypoints = [wp0, wp1, wp2, wp3]
            self._add_entity_local("goal", +0.48, +0.42, eid=1, radius=0.056)
            for idx, (nu, nv) in enumerate([(-0.45, +0.36), (+0.38, -0.42), (0.0, +0.56)]):
                self._add_entity_local("nutrient", nu, nv, eid=2 + idx, radius=0.044)
                self._nutrient_home_pos.append(_rot_pt(nu, nv, rot))
            for idx, (tu, tv) in enumerate([(0.05, -0.10), (-0.18, +0.28), (+0.28, +0.18)]):
                self._add_entity_local("toxin", tu, tv, eid=6 + idx, radius=0.044)

    # --- Dynamic World Mutations (for Tolman Shortcut & Live Interactive Observatory!) ---
    def open_shortcut_gate(self) -> bool:
        """Open (deactivate) any shortcut gate wall segment (`is_shortcut=True`)."""
        changed = False
        for w in self.walls:
            if w.get("is_shortcut") and w.get("active", True):
                w["active"] = False
                changed = True
        if changed:
            self._update_whiskers()
        return changed

    def close_shortcut_gate(self) -> bool:
        """Close (reactivate) any shortcut gate wall segment."""
        changed = False
        for w in self.walls:
            if w.get("is_shortcut") and not w.get("active", True):
                w["active"] = True
                changed = True
        if changed:
            self._update_whiskers()
        return changed

    def add_wall_segment(self, x1: float, y1: float, x2: float, y2: float) -> dict[str, Any] | None:
        """Add a user-drawn biofilm wall segment cleanly inside the dish."""
        if math.hypot(x2 - x1, y2 - y1) < 0.04:
            return None
        c1 = max(-0.92, min(0.92, float(x1)))
        d1 = max(-0.92, min(0.92, float(y1)))
        c2 = max(-0.92, min(0.92, float(x2)))
        d2 = max(-0.92, min(0.92, float(y2)))
        wid = self._next_wall_id
        self._next_wall_id += 1
        seg = {
            "id": int(wid),
            "x1": round(c1, 5),
            "y1": round(d1, 5),
            "x2": round(c2, 5),
            "y2": round(d2, 5),
            "thickness": float(self.cfg.wall_half_thickness),
            "is_shortcut": False,
            "active": True,
        }
        self.walls.append(seg)
        self._update_whiskers()
        return seg

    def erase_wall_near(self, x: float, y: float, radius: float = 0.14) -> bool:
        """Punch a Tolman shortcut gap in (or erase) any active wall near (x, y)."""
        px = float(x)
        py = float(y)
        r_hole = max(0.06, float(radius))
        new_walls: list[dict[str, Any]] = []
        changed = False
        for w in self.walls:
            if not w.get("active", True):
                new_walls.append(w)
                continue
            dist, cx, cy = _point_to_segment(px, py, float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]))
            if dist > r_hole:
                new_walls.append(w)
                continue
            changed = True
            # Split the wall cleanly around (cx, cy) leaving a crisp physical gap of width 2*r_hole!
            x1, y1, x2, y2 = float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"])
            slen = math.hypot(x2 - x1, y2 - y1)
            if slen <= 2.0 * r_hole + 0.06:
                continue  # Erase short segment completely
            ux = (x2 - x1) / slen
            uy = (y2 - y1) / slen
            t_mid = (cx - x1) * ux + (cy - y1) * uy
            t_lo = t_mid - r_hole
            t_hi = t_mid + r_hole
            if t_lo > 0.06:
                wid_a = self._next_wall_id
                self._next_wall_id += 1
                new_walls.append({
                    **w,
                    "id": wid_a,
                    "x2": round(x1 + t_lo * ux, 5),
                    "y2": round(y1 + t_lo * uy, 5),
                    "is_shortcut": False,
                })
            if slen - t_hi > 0.06:
                wid_b = self._next_wall_id
                self._next_wall_id += 1
                new_walls.append({
                    **w,
                    "id": wid_b,
                    "x1": round(x1 + t_hi * ux, 5),
                    "y1": round(y1 + t_hi * uy, 5),
                    "is_shortcut": False,
                })
        if changed:
            self.walls = new_walls
            self._update_whiskers()
        return changed

    def move_goal(self, x: float, y: float) -> bool:
        rr = math.hypot(x, y)
        lim = self.cfg.dish_radius - 0.08
        if rr > lim and rr > 1e-8:
            x *= lim / rr
            y *= lim / rr
        for e in self.entities:
            if e["kind"] == "goal":
                e["x"] = round(float(x), 5)
                e["y"] = round(float(y), 5)
                e["active"] = True
                return True
        return False

    def flip_entity(self, ent_id: int | None = None) -> bool:
        target = None
        for e in self.entities:
            if e["kind"] not in ("nutrient", "toxin") or not e.get("active", True):
                continue
            if ent_id is not None and int(e["id"]) == int(ent_id):
                target = e
                break
            if ent_id is None and target is None:
                target = e
        if target is None:
            return False
        if target["kind"] == "nutrient":
            target["kind"] = "toxin"
            target["channel"] = "red"
            target["value"] = float(self.cfg.toxin_penalty)
        else:
            target["kind"] = "nutrient"
            target["channel"] = "green"
            target["value"] = float(self.cfg.nutrient_gain)
        return True

    def drop_distractor(self, x: float, y: float) -> None:
        rr = math.hypot(x, y)
        lim = self.cfg.dish_radius - 0.10
        if rr > lim and rr > 1e-8:
            x *= lim / rr
            y *= lim / rr
        self._add_entity_local("distractor", 0.0, 0.0, radius=0.055)
        self.entities[-1]["x"] = round(float(x), 5)
        self.entities[-1]["y"] = round(float(y), 5)
        # Keep at most 3 distractors
        distrs = [e for e in self.entities if e["kind"] == "distractor"]
        if len(distrs) > 3:
            self.entities.remove(distrs[0])

    def set_manifold_mode(self, mode: str) -> None:
        _require(mode in ("matched", "wrong"), f"Invalid manifold mode: {mode!r}")
        self.cfg.manifold_mode = mode
        self._curvature_grid = self._compute_curvature_grid()

    def local_t_maze_stem_v(self) -> float:
        """Return amoeba's local longitudinal coordinate along the T-maze stem."""
        ang = float(self.cfg.rotation_rad)
        return float(-self.x * math.sin(ang) + self.y * math.cos(ang))

    # --- Local Physical Whisker Raycast ---
    def _update_whiskers(self) -> None:
        r_max = float(self.cfg.whisker_range)
        dish_r = float(self.cfg.dish_radius)
        ox, oy = float(self.x), float(self.y)
        for k in range(N_WHISKERS):
            dx = float(WHISKER_DIRS[k, 0])
            dy = float(WHISKER_DIRS[k, 1])
            best = _ray_circle_rim_hit(ox, oy, dx, dy, r_max, dish_r)
            for w in self.walls:
                if not w.get("active", True):
                    continue
                rad = float(w.get("thickness", self.cfg.wall_half_thickness))
                t_hit = _ray_capsule_hit(
                    ox, oy, dx, dy, best,
                    float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]),
                    rad,
                )
                if t_hit < best:
                    best = t_hit
            self._whisker_dists[k] = best
            self._whisker_contacts[k] = max(0.0, min(1.0, 1.0 - best / r_max))

    def _resolve_collisions(self) -> bool:
        """Sub-stepped physical projection against active walls & circular dish rim."""
        hit_any = False
        ra = float(self.cfg.amoeba_radius)
        for _ in range(3):
            for w in self.walls:
                if not w.get("active", True):
                    continue
                min_d = ra + float(w.get("thickness", self.cfg.wall_half_thickness))
                dist, cx, cy = _point_to_segment(
                    self.x, self.y, float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]),
                )
                if dist < min_d:
                    hit_any = True
                    if dist > 1e-9:
                        nx = (self.x - cx) / dist
                        ny = (self.y - cy) / dist
                    else:
                        # Perpendicular fallback
                        wx = float(w["x2"]) - float(w["x1"])
                        wy = float(w["y2"]) - float(w["y1"])
                        wl = max(1e-9, math.hypot(wx, wy))
                        nx, ny = -wy / wl, wx / wl
                    self.x = cx + nx * min_d
                    self.y = cy + ny * min_d
                    vn = self.vx * nx + self.vy * ny
                    if vn < 0.0:
                        self.vx -= vn * nx
                        self.vy -= vn * ny
            rr = math.hypot(self.x, self.y)
            lim = float(self.cfg.dish_radius) - ra
            if rr > lim and rr > 1e-9:
                hit_any = True
                nx = self.x / rr
                ny = self.y / rr
                self.x = nx * lim
                self.y = ny * lim
                vn = self.vx * nx + self.vy * ny
                if vn > 0.0:
                    self.vx -= vn * nx
                    self.vy -= vn * ny
        return hit_any

    def _active_goal_pos(self) -> tuple[float, float] | None:
        if self.cfg.preset == "memory_t_maze":
            return None  # STRICTLY HIDDEN in Memory T-Maze! Only unlabeled arm_beacons + transient cue!
        for e in self.entities:
            if e["kind"] == "goal" and e.get("active", True):
                return float(e["x"]), float(e["y"])
        return None

    def observe(self) -> dict[str, Any]:
        """
        Return strictly local, non-linguistic, ZERO-ORACLE sensory observation!
        NEVER includes walls, wall coordinates, or true hidden T-maze arm labels.
        """
        self._update_whiskers()
        sensory_banks = np.zeros(16, dtype=np.complex128)
        goal_pos = self._active_goal_pos()

        # Bank 0 (0..3): Goal beacon directional phasor (or unlabeled T-junction cue in T-maze)
        if goal_pos is not None:
            gx = goal_pos[0] - self.x
            gy = goal_pos[1] - self.y
            gd = math.hypot(gx, gy)
            if gd > 1e-8:
                ang_g = math.atan2(gy, gx)
                amp_g = 1.0 / (1.0 + 0.8 * gd)
                sensory_banks[0:4] = amp_g * np.exp(1j * (ang_g + SENSORY_QUAD_PHASES))

        # Local chemical sensing (nutrients & toxins strictly within short chemical range!)
        r_chem = float(self.cfg.chem_sense_range)
        best_nut: tuple[float, float, float] | None = None
        best_tox: tuple[float, float, float] | None = None
        if self.cfg.preset != "memory_t_maze":
            for e in self.entities:
                if not e.get("active", True):
                    continue
                dx = float(e["x"]) - self.x
                dy = float(e["y"]) - self.y
                d = math.hypot(dx, dy)
                if d > r_chem:
                    continue
                if e["kind"] == "nutrient":
                    if best_nut is None or d < best_nut[0]:
                        best_nut = (d, dx, dy)
                elif e["kind"] == "toxin":
                    if best_tox is None or d < best_tox[0]:
                        best_tox = (d, dx, dy)

        nut_local = (0.0, 0.0)
        if best_nut is not None:
            d, dx, dy = best_nut
            amp_n = max(0.0, 1.0 - d / r_chem)
            ang_n = math.atan2(dy, dx)
            sensory_banks[4:8] = amp_n * np.exp(1j * (ang_n + SENSORY_QUAD_PHASES))
            nut_local = (round(dx, 5), round(dy, 5))

        tox_local = (0.0, 0.0)
        if best_tox is not None:
            d, dx, dy = best_tox
            amp_t = max(0.0, 1.0 - d / r_chem)
            ang_t = math.atan2(dy, dx)
            sensory_banks[8:12] = amp_t * np.exp(1j * (ang_t + SENSORY_QUAD_PHASES))
            tox_local = (round(dx, 5), round(dy, 5))

        # Bank 3 (12..15): Tactile Whisker contact resultant phasor (inward safe clearance direction!)
        wx_sum = 0.0
        wy_sum = 0.0
        w_max = 0.0
        for k in range(N_WHISKERS):
            c_k = float(self._whisker_contacts[k])
            if c_k > w_max:
                w_max = c_k
            if c_k > 0.0:
                wx_sum -= c_k * float(WHISKER_DIRS[k, 0])
                wy_sum -= c_k * float(WHISKER_DIRS[k, 1])
        w_mag = math.hypot(wx_sum, wy_sum)
        if w_mag > 1e-8:
            ang_w = math.atan2(wy_sum, wx_sum)
            sensory_banks[12:16] = min(1.2, w_max) * np.exp(1j * (ang_w + SENSORY_QUAD_PHASES))

        # Memory T-Maze transient entrance cue & corridor sensory distractor
        cue_phasor = (0.0, 0.0)
        distractor_pulse = (0.0, 0.0)
        if self.cfg.preset == "memory_t_maze":
            cued = int(self.cfg.t_maze_cued_arm)
            if self.step_count < int(self.cfg.t_maze_cue_ticks):
                # Arm A -> (+1, 0) Gold cue; Arm B -> (0, +1) Emerald cue
                cue_phasor = (1.0, 0.0) if cued == 0 else (0.0, 1.0)
                if cued == 0:
                    sensory_banks[0:4] = 1.0 * np.exp(1j * SENSORY_QUAD_PHASES)
                else:
                    sensory_banks[4:8] = 1.0 * np.exp(1j * (math.pi + SENSORY_QUAD_PHASES))
            elif int(self.cfg.t_maze_distractor_start) <= self.step_count < int(self.cfg.t_maze_distractor_end):
                # Opposite-arm sensory distractor pulse along the stem corridor!
                distractor_pulse = (0.0, 0.52) if cued == 0 else (0.52, 0.0)
                sensory_banks[8:12] = 0.55 * np.exp(1j * SENSORY_QUAD_PHASES)

        return {
            "ablation_class": "nonlanguage",
            "manifold_mode": str(self.cfg.manifold_mode),
            "step": int(self.step_count),
            "pos": (float(self.x), float(self.y)),
            "vel": (float(self.vx), float(self.vy)),
            "heading": float(self.heading),
            "whiskers": [float(v) for v in self._whisker_contacts],
            "whisker_dists": [float(v) for v in self._whisker_dists],
            "whisker_range": float(self.cfg.whisker_range),
            "sensory_banks": sensory_banks,
            "goal_pos": goal_pos,
            "arm_beacons": list(self.arm_beacons) if self.cfg.preset == "memory_t_maze" else [],
            "cue_phasor": cue_phasor,
            "distractor_pulse": distractor_pulse,
            "nutrient_local": nut_local,
            "toxin_local": tox_local,
            "viability": float(self.viability),
            "last_outcome": float(self.last_outcome),
            "starved": bool(self.starved),
        }

    def apply_action(self, decision: dict[str, Any]) -> dict[str, Any]:
        """Advance continuous 2D maze physics by one tick and compute exact metabolic delta."""
        self.step_count += 1
        self.sim_time = round(self.step_count * float(self.cfg.dt_world), 6)
        self.last_capture_kind = None

        if self.starved:
            self.last_outcome = 0.0
            return {
                "step": self.step_count,
                "mode": "starved",
                "net_delta": 0.0,
                "reward": 0.0,
                "cost": 0.0,
                "viability": 0.0,
                "starved": True,
                "wall_contact": False,
                "captured_kind": None,
                "step_disp": 0.0,
            }

        mode = str(decision.get("mode", "think"))
        self.mode = mode
        tx, ty = decision.get("thrust_vec", (0.0, 0.0))
        tx = float(tx)
        ty = float(ty)
        t_mag = math.hypot(tx, ty)
        if t_mag > 1.0:
            tx /= t_mag
            ty /= t_mag
            t_mag = 1.0

        dt = float(self.cfg.dt_world)
        prev_x, prev_y = self.x, self.y
        wall_hit = False

        if mode == "act":
            self.act_ticks += 1
            cost = float(self.cfg.act_thrust_cost)
            self.act_cost_total += cost
            target_vx = tx * float(self.cfg.thrust_step_speed)
            target_vy = ty * float(self.cfg.thrust_step_speed)
            # 4 continuous sub-steps per tick prevent wall tunneling cleanly
            sub_dt = dt * 0.25
            for _ in range(4):
                self.vx = 0.55 * self.vx + 0.45 * target_vx
                self.vy = 0.55 * self.vy + 0.45 * target_vy
                self.x += self.vx * sub_dt
                self.y += self.vy * sub_dt
                if self._resolve_collisions():
                    wall_hit = True
            if t_mag > 1e-6:
                self.heading = math.atan2(ty, tx)
        else:
            self.think_ticks += 1
            cost = float(self.cfg.think_wait_cost)
            self.think_cost_total += cost
            # Gentle viscous coasting while standing wave integrates
            self.vx *= 0.45
            self.vy *= 0.45
            self.x += self.vx * dt * 0.35
            self.y += self.vy * dt * 0.35
            if self._resolve_collisions():
                wall_hit = True

        self.speed = math.hypot(self.vx, self.vy)
        step_disp = math.hypot(self.x - prev_x, self.y - prev_y)
        self.path_length_total += step_disp
        self.path_since_last_goal += step_disp
        self.last_wall_contact = wall_hit

        # Entity capture physics
        reward = 0.0
        cap_r = float(self.cfg.entity_capture_radius)
        for e in self.entities:
            if not e.get("active", True):
                continue
            if e["kind"] == "distractor":
                continue
            d = math.hypot(float(e["x"]) - self.x, float(e["y"]) - self.y)
            if d <= cap_r:
                kind = str(e["kind"])
                self.last_capture_kind = kind
                reward += float(e["value"])
                if kind == "goal":
                    self.goal_captures += 1
                    self.capture_path_lengths.append(round(self.path_since_last_goal, 5))
                    self.capture_steps.append(int(self.step_count))
                    self.path_since_last_goal = 0.0
                    if self.cfg.preset == "memory_t_maze":
                        e["active"] = False
                        self.t_maze_choice = int(e.get("arm_index", 0))
                        self.t_maze_correct = True
                    elif self.cfg.respawn_goal_on_capture and len(self.goal_waypoints) >= 2:
                        self.goal_wp_idx = (self.goal_wp_idx + 1) % len(self.goal_waypoints)
                        nx, ny = self.goal_waypoints[self.goal_wp_idx]
                        e["x"] = round(nx, 5)
                        e["y"] = round(ny, 5)
                        if self.cfg.respawn_nutrients_on_goal:
                            for ne in self.entities:
                                if ne["kind"] == "nutrient":
                                    ne["active"] = True
                    else:
                        e["active"] = False
                elif kind == "nutrient":
                    self.nutrient_captures += 1
                    e["active"] = False
                elif kind == "toxin":
                    self.toxin_hits += 1
                    if self.cfg.preset == "memory_t_maze":
                        e["active"] = False
                        self.t_maze_choice = int(e.get("arm_index", 1))
                        self.t_maze_correct = False
                    else:
                        # Repel organism gently back from toxin colony
                        dx = self.x - float(e["x"])
                        dy = self.y - float(e["y"])
                        dn = max(1e-6, math.hypot(dx, dy))
                        self.x += (dx / dn) * 0.08
                        self.y += (dy / dn) * 0.08
                        self._resolve_collisions()

        net_delta = reward - cost
        self.unclamped_net_viability += net_delta
        self.viability = max(float(self.cfg.min_viability), min(float(self.cfg.max_viability), self.viability + net_delta))
        if self.cfg.starvation_enabled and self.viability <= 1e-9:
            self.viability = 0.0
            self.starved = True

        self.last_outcome = float(net_delta)
        self._update_whiskers()

        return {
            "step": int(self.step_count),
            "mode": str(self.mode),
            "net_delta": float(net_delta),
            "reward": float(reward),
            "cost": float(cost),
            "viability": float(self.viability),
            "starved": bool(self.starved),
            "wall_contact": bool(wall_hit),
            "captured_kind": self.last_capture_kind,
            "step_disp": float(step_disp),
        }

    def get_dish_snapshot(
        self,
        osc_amps: np.ndarray,
        osc_phases: np.ndarray,
        feelers: list[dict[str, Any]],
        wave_overlay: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Build full `d414`-compatible dish snapshot extended with continuous maze walls & wave overlay."""
        contour = compute_contour_radii(
            self.cfg.n_contour_points,
            self.cfg.amoeba_radius,
            osc_amps,
            osc_phases,
            self.mode,
            self.speed / max(1e-6, self.cfg.thrust_step_speed),
            self.heading,
            self.viability,
            self._whisker_contacts,
        )
        snap: dict[str, Any] = {
            "domain_half_extent": float(self.cfg.domain_half_extent),
            "dish_radius": float(self.cfg.dish_radius),
            "manifold_mode": str(self.cfg.manifold_mode),
            "preset": str(self.cfg.preset),
            "starvation_enabled": bool(self.cfg.starvation_enabled),
            "starved": bool(self.starved),
            "curvature_grid": self._curvature_grid,
            "walls": [dict(w) for w in self.walls if w.get("active", True)],
            "whisker_rays": [
                {
                    "x1": round(float(self.x), 5),
                    "y1": round(float(self.y), 5),
                    "x2": round(float(self.x + self._whisker_dists[k] * WHISKER_DIRS[k, 0]), 5),
                    "y2": round(float(self.y + self._whisker_dists[k] * WHISKER_DIRS[k, 1]), 5),
                    "contact": round(float(self._whisker_contacts[k]), 4),
                }
                for k in range(N_WHISKERS)
            ],
            "amoeba": {
                "x": round(float(self.x), 5),
                "y": round(float(self.y), 5),
                "vx": round(float(self.vx), 5),
                "vy": round(float(self.vy), 5),
                "heading": round(float(self.heading), 5),
                "speed": round(float(self.speed), 5),
                "radius": float(self.cfg.amoeba_radius),
                "mode": "starved" if self.starved else str(self.mode),
                "viability": round(float(self.viability), 5),
                "starved": bool(self.starved),
                "contour_radii": contour,
            },
            "entities": [dict(e) for e in self.entities],
            "feelers": feelers,
        }
        if wave_overlay is not None:
            snap["wave_overlay"] = wave_overlay
        return snap
