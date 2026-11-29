"""
Continuous Geometric / Non-Abelian Petri-Dish World & Observatory Session (`d414_world.py`).

Implements:
  - `WorldConfig`: continuous dish geometry, metabolic Think/Wait vs Act costs,
    nutrient/toxin/goal rewards, and non-abelian holonomy coupling.
  - `PetriDishWorld`: continuous 2D dish coupled to an Sp(2)/SO(4) gauge connection
    (A_x, A_y) with curvature F_xy, physics-driven Fourier amoeba contour,
    projective E_plan feelers, and live causal intervention hooks.
  - `AmoebaObservatorySession`: unified closed-loop session binding ONE
    `UnifiedResonantAmoeba` and ONE `PetriDishWorld` for both headless evaluation
    and live FastAPI/WebSocket observatory streaming.

Zero AI, zero neural networks, zero fake animations, zero bare `assert` statements.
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

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d414_amoeba_engine import (  # noqa: E402
    N_SENSORY,
    AmoebaConfig,
    UnifiedResonantAmoeba,
    _require,
    make_group_table,
)


# ---------------------------------------------------------------------------
# Non-Abelian Lie Algebra Generators (sp(2) vs so(4)) for Gauge Field (A_x, A_y)
# ---------------------------------------------------------------------------
def _build_sp2_generators() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Three non-commuting skew-Hermitian sp(2) generators in C^{4x4}."""
    g1 = np.array([
        [0.0,  1.0,  0.0,  0.0],
        [-1.0, 0.0,  0.0,  0.0],
        [0.0,  0.0,  0.0, -1.0],
        [0.0,  0.0,  1.0,  0.0],
    ], dtype=np.complex128)
    g2 = np.array([
        [1j,   0.0,  0.0,  0.0],
        [0.0, -1j,   0.0,  0.0],
        [0.0,  0.0,  0.0,  1j],
        [0.0,  0.0,  1j,   0.0],
    ], dtype=np.complex128)
    g3 = np.array([
        [0.0,  0.0,  1.0,  0.0],
        [0.0,  0.0,  0.0,  1.0],
        [-1.0, 0.0,  0.0,  0.0],
        [0.0, -1.0,  0.0,  0.0],
    ], dtype=np.complex128)
    return g1, g2, g3


def _build_so4_generators() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Three non-commuting real skew-symmetric so(4) generators in R^{4x4}."""
    s1 = np.array([
        [0.0,  1.0,  0.0,  0.0],
        [-1.0, 0.0,  0.0,  0.0],
        [0.0,  0.0,  0.0,  0.5],
        [0.0,  0.0, -0.5,  0.0],
    ], dtype=np.complex128)
    s2 = np.array([
        [0.0,  0.0,  1.0,  0.0],
        [0.0,  0.0,  0.0, -0.8],
        [-1.0, 0.0,  0.0,  0.0],
        [0.0,  0.8,  0.0,  0.0],
    ], dtype=np.complex128)
    s3 = np.array([
        [0.0,  0.0,  0.0,  1.0],
        [0.0,  0.0,  0.7,  0.0],
        [0.0, -0.7,  0.0,  0.0],
        [-1.0, 0.0,  0.0,  0.0],
    ], dtype=np.complex128)
    return s1, s2, s3


_SP2_GENS = _build_sp2_generators()
_SO4_GENS = _build_so4_generators()


# ---------------------------------------------------------------------------
# WorldConfig Dataclass
# ---------------------------------------------------------------------------
@dataclass
class WorldConfig:
    domain_half_extent: float = 1.0
    dish_radius: float = 0.96
    dt_world: float = 0.05
    n_actions: int = 4
    n_contour_points: int = 48
    amoeba_radius: float = 0.065
    n_nutrients: int = 4
    n_toxins: int = 3
    n_distractors: int = 1
    initial_viability: float = 1.0
    min_viability: float = 0.0
    max_viability: float = 1.5
    think_wait_cost: float = 0.0025
    act_thrust_cost: float = 0.0120
    nutrient_gain: float = 0.28
    goal_gain: float = 0.40
    toxin_penalty: float = -0.35
    entity_capture_radius: float = 0.09
    manifold_mode: str = "matched"
    holonomy_coupling: float = 0.65
    base_group: str = "E_minus"
    respawn_entities: bool = True
    thrust_step_speed: float = 0.90

    def __post_init__(self) -> None:
        _require(
            math.isfinite(self.domain_half_extent) and self.domain_half_extent > 0.0,
            f"domain_half_extent must be finite and > 0, got {self.domain_half_extent!r}",
        )
        _require(
            math.isfinite(self.dish_radius) and self.dish_radius > 0.0,
            f"dish_radius must be finite and > 0, got {self.dish_radius!r}",
        )
        _require(
            math.isfinite(self.dt_world) and self.dt_world > 0.0,
            f"dt_world must be finite and > 0, got {self.dt_world!r}",
        )
        _require(
            not isinstance(self.n_actions, bool) and int(self.n_actions) >= 2,
            f"n_actions must be >= 2, got {self.n_actions!r}",
        )
        _require(
            not isinstance(self.n_contour_points, bool) and int(self.n_contour_points) >= 3,
            f"n_contour_points must be >= 3, got {self.n_contour_points!r}",
        )
        _require(
            math.isfinite(self.amoeba_radius) and 0.0 < self.amoeba_radius < self.dish_radius,
            f"amoeba_radius must be in (0, dish_radius), got {self.amoeba_radius!r}",
        )
        _require(
            int(self.n_nutrients) >= 0 and int(self.n_toxins) >= 0 and int(self.n_distractors) >= 0,
            "Entity counts must be >= 0",
        )
        _require(
            math.isfinite(self.min_viability) and math.isfinite(self.max_viability)
            and self.min_viability < self.max_viability,
            f"Invalid viability bounds [{self.min_viability!r}, {self.max_viability!r}]",
        )
        _require(
            math.isfinite(self.initial_viability)
            and self.min_viability <= self.initial_viability <= self.max_viability,
            f"initial_viability out of bounds: {self.initial_viability!r}",
        )
        _require(
            math.isfinite(self.think_wait_cost) and self.think_wait_cost >= 0.0
            and math.isfinite(self.act_thrust_cost) and self.act_thrust_cost >= 0.0,
            "Metabolic costs must be finite and >= 0",
        )
        _require(
            math.isfinite(self.nutrient_gain) and math.isfinite(self.goal_gain)
            and math.isfinite(self.toxin_penalty),
            "Entity reward/penalty values must be finite",
        )
        _require(
            math.isfinite(self.entity_capture_radius) and self.entity_capture_radius > 0.0,
            f"entity_capture_radius must be finite and > 0, got {self.entity_capture_radius!r}",
        )
        _require(
            math.isfinite(self.holonomy_coupling)
            and math.isfinite(self.thrust_step_speed) and self.thrust_step_speed > 0.0,
            "holonomy_coupling must be finite and thrust_step_speed > 0",
        )
        _require(self.manifold_mode in ("matched", "wrong"), f"Invalid manifold_mode: {self.manifold_mode!r}")
        _require(self.base_group in ("E_minus", "E_plus"), f"Invalid base_group: {self.base_group!r}")


# ---------------------------------------------------------------------------
# Physics-Driven Membrane Contour & Sensory Encoding
# ---------------------------------------------------------------------------
def compute_contour_radii(
    n_points: int,
    base_radius: float,
    osc_amps: np.ndarray,
    osc_phases: np.ndarray,
    mode: str,
    thrust_mag: float,
    heading: float,
    viability: float,
    holonomy_phase: float,
) -> list[float]:
    """
    Compute amoeba Fourier membrane contour purely from real oscillator state and
    motor thrust (zero time-only canned animations).
    """
    angles = np.linspace(0.0, 2.0 * math.pi, n_points, endpoint=False)
    v_scale = 0.78 + 0.22 * min(1.5, max(0.2, viability))
    r = np.full(n_points, base_radius * v_scale, dtype=np.float64)

    n_modes = min(6, len(osc_amps), len(osc_phases))
    for m in range(1, n_modes + 1):
        amp_m = float(osc_amps[m - 1])
        ph_m = float(osc_phases[m - 1])
        # Higher harmonic damping so membrane stays organic and smooth
        coeff = 0.065 * base_radius * min(2.0, amp_m) / float(m)
        r += coeff * np.cos(m * angles - ph_m - 0.25 * holonomy_phase)

    if mode == "act" and thrust_mag > 1e-6:
        # Pseudopod protrusion along motor heading driven by physical thrust magnitude
        protrude = 0.38 * base_radius * min(1.5, thrust_mag)
        cos_d = np.cos(angles - heading)
        r += protrude * np.maximum(0.0, cos_d) ** 2 - 0.12 * protrude * np.maximum(0.0, -cos_d)

    r_min = 0.45 * base_radius
    r_max = 1.85 * base_radius
    r = np.clip(r, r_min, r_max)
    return [round(float(val), 6) for val in r]


# ---------------------------------------------------------------------------
# Continuous Non-Abelian Petri-Dish World
# ---------------------------------------------------------------------------
class PetriDishWorld:
    """
    Continuous 2D geometric/non-abelian petri-dish environment with nutrients,
    toxins/hazards, distractors, movable goal beacon, and real viability costs.
    """

    def __init__(self, seed: int, config: WorldConfig | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else WorldConfig()
        self.cfg.__post_init__()

        self.group_table = make_group_table(self.cfg.base_group)
        self._curvature_grids: dict[str, list[list[float]]] = {
            "matched": self._compute_curvature_grid("matched"),
            "wrong": self._compute_curvature_grid("wrong"),
        }

        self.rng = np.random.default_rng([20261127, 41402, self.seed])
        self.entities: list[dict[str, Any]] = []
        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.heading = 0.0
        self.speed = 0.0
        self.mode = "think"
        self.viability = float(self.cfg.initial_viability)
        self.think_cost_total = 0.0
        self.act_cost_total = 0.0
        self.step_count = 0
        self.t = 0.0
        self.intervention_epoch = 0
        self.goal_captures = 0
        self.nutrient_captures = 0
        self.toxin_hits = 0

        self._holonomy_parity = 0
        self._holonomy_phase = 0.0
        self._holonomy_mismatch_rad = 0.0
        self._distractor_pulse = 0.0
        self._last_outcome = 0.0
        self._last_captured_kind: str | None = None
        self._pending_flip: tuple[np.ndarray, float] | None = None
        self._contour_radii = [float(self.cfg.amoeba_radius)] * self.cfg.n_contour_points
        self._feelers: list[dict[str, Any]] = []

        self.reset(self.seed)

    # -----------------------------------------------------------------------
    # Non-Abelian Gauge Connection & Curvature Evaluation
    # -----------------------------------------------------------------------
    def gauge_connection(self, x: float, y: float, manifold_mode: str | None = None) -> tuple[np.ndarray, np.ndarray]:
        mm = self.cfg.manifold_mode if manifold_mode is None else manifold_mode
        _require(mm in ("matched", "wrong"), f"Invalid manifold_mode: {mm!r}")
        G1, G2, G3 = _SP2_GENS if mm == "matched" else _SO4_GENS
        k = self.cfg.holonomy_coupling
        Ax = k * (-y * G1 + 0.5 * x * G3)
        Ay = k * (x * G2 + 0.5 * y * G3)
        return Ax, Ay

    def curvature_scalar(self, x: float, y: float, manifold_mode: str | None = None) -> float:
        mm = self.cfg.manifold_mode if manifold_mode is None else manifold_mode
        G1, G2, _ = _SP2_GENS if mm == "matched" else _SO4_GENS
        k = self.cfg.holonomy_coupling
        Ax, Ay = self.gauge_connection(x, y, mm)
        # F_xy = dAy/dx - dAx/dy + [Ax, Ay] = k*(G2 + G1) + Ax@Ay - Ay@Ax
        F_xy = k * (G2 + G1) + (Ax @ Ay - Ay @ Ax)
        return float(np.linalg.norm(F_xy, ord="fro"))

    def _compute_curvature_grid(self, manifold_mode: str, size: int = 16) -> list[list[float]]:
        coords = np.linspace(-self.cfg.domain_half_extent, self.cfg.domain_half_extent, size)
        grid: list[list[float]] = []
        for y in coords:
            row: list[float] = []
            for x in coords:
                row.append(round(self.curvature_scalar(float(x), float(y), manifold_mode), 5))
            grid.append(row)
        return grid

    def pos_to_coset(self, x: float, y: float) -> int:
        ext = self.cfg.domain_half_extent
        ix = min(3, max(0, int((x + ext) / (2.0 * ext) * 4.0)))
        iy = min(3, max(0, int((y + ext) / (2.0 * ext) * 4.0)))
        gx = ix ^ (ix >> 1)
        gy = iy ^ (iy >> 1)
        return gx * 4 + gy

    def current_sector_id(self) -> int:
        return 16 * int(self._holonomy_parity) + self.pos_to_coset(self.x, self.y)

    def _goal_entity(self) -> dict[str, Any]:
        for ent in self.entities:
            if ent["kind"] == "goal" and ent.get("active", True):
                return ent
        nuts = [e for e in self.entities if e["kind"] == "nutrient" and e.get("active", True)]
        if nuts:
            return min(nuts, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y))
        for ent in self.entities:
            if ent["kind"] == "goal":
                return ent
        return self.entities[0]

    def goal_sector_id(self) -> int:
        g = self._goal_entity()
        return self.pos_to_coset(float(g["x"]), float(g["y"]))

    # -----------------------------------------------------------------------
    # Entity Placement & Reset
    # -----------------------------------------------------------------------
    def _sample_free_pos(self, min_dist_origin: float = 0.24, min_dist_entities: float = 0.22) -> tuple[float, float]:
        lim = self.cfg.dish_radius * 0.85
        for _ in range(128):
            r = lim * math.sqrt(float(self.rng.uniform(0.08, 1.0)))
            ang = float(self.rng.uniform(0.0, 2.0 * math.pi))
            px, py = r * math.cos(ang), r * math.sin(ang)
            if math.hypot(px - self.x, py - self.y) < min_dist_origin:
                continue
            ok = True
            for ent in self.entities:
                if ent.get("active", True) and math.hypot(px - ent["x"], py - ent["y"]) < min_dist_entities:
                    ok = False
                    break
            if ok:
                return float(px), float(py)
        ang = float(self.rng.uniform(0.0, 2.0 * math.pi))
        return float(0.60 * lim * math.cos(ang)), float(0.60 * lim * math.sin(ang))

    def reset(self, seed: int | None = None) -> dict[str, Any]:
        if seed is not None:
            self.seed = int(seed)
        self.rng = np.random.default_rng([20261127, 41402, self.seed])

        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.heading = 0.0
        self.speed = 0.0
        self.mode = "think"
        self.viability = float(self.cfg.initial_viability)
        self.think_cost_total = 0.0
        self.act_cost_total = 0.0
        self.step_count = 0
        self.t = 0.0
        self.goal_captures = 0
        self.nutrient_captures = 0
        self.toxin_hits = 0
        self._holonomy_parity = 0
        self._holonomy_phase = 0.0
        self._holonomy_mismatch_rad = 0.0
        self._distractor_pulse = 0.0
        self._last_outcome = 0.0
        self._last_captured_kind = None
        self._pending_flip = None
        self._feelers = []

        self.entities = []
        # id=0: Goal beacon
        gx, gy = self._sample_free_pos(min_dist_origin=0.38, min_dist_entities=0.22)
        self.entities.append({
            "id": 0,
            "kind": "goal",
            "x": gx,
            "y": gy,
            "value": float(self.cfg.goal_gain),
            "radius": 0.055,
            "active": True,
            "polarity": 1,
        })
        eid = 1
        for _ in range(self.cfg.n_nutrients):
            nx, ny = self._sample_free_pos(min_dist_origin=0.24, min_dist_entities=0.22)
            self.entities.append({
                "id": eid,
                "kind": "nutrient",
                "x": nx,
                "y": ny,
                "value": float(self.cfg.nutrient_gain),
                "radius": 0.042,
                "active": True,
                "polarity": 1,
            })
            eid += 1
        for _ in range(self.cfg.n_toxins):
            tx, ty = self._sample_free_pos(min_dist_origin=0.26, min_dist_entities=0.22)
            self.entities.append({
                "id": eid,
                "kind": "toxin",
                "x": tx,
                "y": ty,
                "value": float(self.cfg.toxin_penalty),
                "radius": 0.045,
                "active": True,
                "polarity": -1,
            })
            eid += 1
        for _ in range(self.cfg.n_distractors):
            dx, dy = self._sample_free_pos(min_dist_origin=0.24, min_dist_entities=0.20)
            self.entities.append({
                "id": eid,
                "kind": "distractor",
                "x": dx,
                "y": dy,
                "value": 0.0,
                "radius": 0.036,
                "active": True,
                "polarity": 0,
            })
            eid += 1

        self._contour_radii = [float(self.cfg.amoeba_radius)] * self.cfg.n_contour_points
        return self.get_dish_snapshot()

    # -----------------------------------------------------------------------
    # Live Interactive Intervention Hooks
    # -----------------------------------------------------------------------
    def _clamp_inside_dish(self, x: float, y: float) -> tuple[float, float]:
        r = math.hypot(x, y)
        lim = self.cfg.dish_radius * 0.92
        if r > lim and r > 1e-12:
            s = lim / r
            return float(x * s), float(y * s)
        return float(x), float(y)

    def move_goal(self, x: float, y: float) -> dict[str, Any]:
        fx, fy = float(x), float(y)
        _require(math.isfinite(fx) and math.isfinite(fy), f"move_goal coordinates must be finite, got ({x!r}, {y!r})")
        cx, cy = self._clamp_inside_dish(fx, fy)
        g = self._goal_entity()
        g["x"] = cx
        g["y"] = cy
        g["active"] = True
        self.intervention_epoch += 1
        return dict(g)

    def _encode_entity_phasor(self, ex: float, ey: float, polarity: int) -> np.ndarray:
        dx = ex - self.x
        dy = ey - self.y
        ang = math.atan2(dy, dx)
        dist = math.hypot(dx, dy)
        ph = np.zeros(N_SENSORY, dtype=np.float64)
        for k in range(4):
            ph[k] = ang + 0.35 * k
            ph[4 + k] = polarity * (1.2 - min(1.0, dist))
            ph[8 + k] = -polarity * math.pi * 0.5
            ph[12 + k] = self._holonomy_phase + 0.2 * k
        return (ph + math.pi) % (2.0 * math.pi) - math.pi

    def flip_entity(self, entity_id: int | None = None) -> dict[str, Any]:
        target: dict[str, Any] | None = None
        if entity_id is not None:
            eid = int(entity_id)
            for ent in self.entities:
                if ent["id"] == eid and ent["kind"] in ("nutrient", "toxin"):
                    target = ent
                    break
            _require(target is not None, f"Entity id {eid} not found or not flippable (nutrient/toxin)")
        else:
            cands = [e for e in self.entities if e.get("active", True) and e["kind"] in ("nutrient", "toxin")]
            _require(len(cands) > 0, "No nutrient/toxin entity available to flip")
            target = min(cands, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y))

        if target["kind"] == "nutrient":
            target["kind"] = "toxin"
            target["value"] = float(self.cfg.toxin_penalty)
            target["polarity"] = -1
        else:
            target["kind"] = "nutrient"
            target["value"] = float(self.cfg.nutrient_gain)
            target["polarity"] = 1

        target["flipped"] = True
        self.intervention_epoch += 1
        flipped_phasor = self._encode_entity_phasor(target["x"], target["y"], int(target["polarity"]))
        self._pending_flip = (flipped_phasor, float(target["value"]))
        return dict(target)

    def drop_distractor(self, x: float | None = None, y: float | None = None) -> dict[str, Any]:
        if x is None or y is None:
            _require(x is None and y is None, "drop_distractor requires both x and y or neither")
            px = self.x + 0.25 * math.cos(self.heading)
            py = self.y + 0.25 * math.sin(self.heading)
        else:
            px, py = float(x), float(y)
            _require(math.isfinite(px) and math.isfinite(py), f"drop_distractor coordinates must be finite, got ({x!r}, {y!r})")
        cx, cy = self._clamp_inside_dish(px, py)
        dist_ent = None
        for ent in self.entities:
            if ent["kind"] == "distractor":
                dist_ent = ent
                break
        if dist_ent is None:
            new_id = max((e["id"] for e in self.entities), default=0) + 1
            dist_ent = {
                "id": new_id,
                "kind": "distractor",
                "x": cx,
                "y": cy,
                "value": 0.0,
                "radius": 0.036,
                "active": True,
                "polarity": 0,
            }
            self.entities.append(dist_ent)
        else:
            dist_ent["x"] = cx
            dist_ent["y"] = cy
            dist_ent["active"] = True
        self._distractor_pulse = 1.0
        self.intervention_epoch += 1
        return dict(dist_ent)

    def set_manifold_mode(self, manifold_mode: str) -> None:
        _require(manifold_mode in ("matched", "wrong"), f"Invalid manifold_mode: {manifold_mode!r}")
        self.cfg.manifold_mode = manifold_mode
        self.intervention_epoch += 1

    # -----------------------------------------------------------------------
    # Closed-Loop Observation & Action Consequence
    # -----------------------------------------------------------------------
    def _compute_sensory_phasor(self) -> tuple[np.ndarray, float, float, int]:
        active_pos = [e for e in self.entities if e.get("active", True) and e["polarity"] > 0]
        if active_pos:
            g = self._goal_entity()
            dx_g, dy_g = float(g["x"] - self.x), float(g["y"] - self.y)
            ang_g = math.atan2(dy_g, dx_g)
            dist_g = math.hypot(dx_g, dy_g)
            goal_sec = self.pos_to_coset(float(g["x"]), float(g["y"]))
        else:
            dx_g, dy_g = 0.0, 0.0
            ang_g, dist_g = self.heading, 0.0
            goal_sec = self.current_sector_id() % 16

        nuts = [e for e in self.entities if e.get("active", True) and e["kind"] == "nutrient"]
        toxs = [e for e in self.entities if e.get("active", True) and e["kind"] == "toxin"]

        if nuts:
            nn = min(nuts, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y))
            ang_n = math.atan2(nn["y"] - self.y, nn["x"] - self.x)
            dist_n = math.hypot(nn["x"] - self.x, nn["y"] - self.y)
        else:
            ang_n, dist_n = ang_g, dist_g

        if toxs:
            nt = min(toxs, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y))
            ang_t = math.atan2(nt["y"] - self.y, nt["x"] - self.x)
            dist_t = math.hypot(nt["x"] - self.x, nt["y"] - self.y)
        else:
            ang_t, dist_t = ang_g + math.pi, 1.0

        ph = np.empty(N_SENSORY, dtype=np.float64)
        for k in range(4):
            ph[k] = ang_g + 0.30 * (k - 1.5) + 0.25 * min(1.0, dist_g)
            ph[4 + k] = ang_n + 0.30 * (k - 1.5) + 0.25 * min(1.0, dist_n)
            ph[8 + k] = ang_t + 0.30 * (k - 1.5) - 0.50 * max(0.0, 0.5 - dist_t)
            ph[12 + k] = self._holonomy_phase + self._distractor_pulse * (1.4 * (k + 1))
        ph = (ph + math.pi) % (2.0 * math.pi) - math.pi
        return ph, dx_g, dy_g, goal_sec

    def observe(self) -> dict[str, Any]:
        """Strictly non-linguistic sensory observation dictionary."""
        ph, dx_g, dy_g, goal_sec = self._compute_sensory_phasor()

        polarity_flipped = False
        flipped_phasor = None
        flipped_reward = 0.0
        if self._pending_flip is not None:
            polarity_flipped = True
            flipped_phasor, flipped_reward = self._pending_flip
            self._pending_flip = None

        novelty_raw = float(self._distractor_pulse + abs(self._last_outcome) + self._holonomy_mismatch_rad)
        self._distractor_pulse *= 0.40
        if self._distractor_pulse < 1e-4:
            self._distractor_pulse = 0.0

        return {
            "ablation_class": "nonlanguage",
            "sensory_phasor": ph,
            "sector_id": self.current_sector_id(),
            "goal_sector_id": goal_sec,
            "goal_vec": [dx_g, dy_g],
            "viability": float(self.viability),
            "step": int(self.step_count),
            "t": float(self.t),
            "manifold_mode": str(self.cfg.manifold_mode),
            "last_outcome": float(self._last_outcome),
            "polarity_flipped": polarity_flipped,
            "flipped_phasor": flipped_phasor,
            "flipped_reward": float(flipped_reward),
            "novelty_hint_raw": novelty_raw,
        }

    def apply_action(self, decision: dict[str, Any]) -> dict[str, Any]:
        _require(isinstance(decision, dict), "decision must be a dict")
        mode = str(decision.get("mode", "think"))
        _require(mode in ("think", "act"), f"Invalid mode: {mode!r}")

        raw_tv = decision.get("thrust_vec", [0.0, 0.0])
        _require(
            isinstance(raw_tv, (list, tuple, np.ndarray)) and len(raw_tv) == 2,
            f"thrust_vec must be a length-2 sequence, got {raw_tv!r}",
        )
        dx, dy = float(raw_tv[0]), float(raw_tv[1])
        _require(
            math.isfinite(dx) and math.isfinite(dy),
            f"thrust_vec entries must be finite, got {raw_tv!r}",
        )

        osc_amps = np.asarray(decision.get("osc_amps", np.ones(6)), dtype=np.float64)
        osc_phases = np.asarray(decision.get("osc_phases", np.zeros(6)), dtype=np.float64)
        _require(
            bool(np.all(np.isfinite(osc_amps))) and bool(np.all(np.isfinite(osc_phases))),
            "osc_amps and osc_phases must be finite",
        )
        thrust_mag = math.hypot(dx, dy)

        cfg = self.cfg
        self.step_count += 1
        self.t = round(self.step_count * cfg.dt_world, 6)
        self.mode = mode

        cur_coset_before = self.pos_to_coset(self.x, self.y)
        cost_paid = 0.0

        if mode == "think":
            self.viability -= cfg.think_wait_cost
            self.think_cost_total += cfg.think_wait_cost
            cost_paid = cfg.think_wait_cost
            self.vx *= 0.65
            self.vy *= 0.65
            self.x += self.vx * cfg.dt_world
            self.y += self.vy * cfg.dt_world
        else:
            self.viability -= cfg.act_thrust_cost
            self.act_cost_total += cfg.act_thrust_cost
            cost_paid = cfg.act_thrust_cost

            # Non-abelian holonomy deflection from gauge connection curvature
            curv = self.curvature_scalar(self.x, self.y, cfg.manifold_mode)
            if cfg.manifold_mode == "matched":
                delta_hol = 0.0
                self._holonomy_mismatch_rad = 0.0
            else:
                # Wrong SO(4) frame fails to cancel non-abelian holonomy twist
                delta_hol = 0.55 + 0.12 * curv
                self._holonomy_mismatch_rad = abs(delta_hol)

            c_h, s_h = math.cos(delta_hol), math.sin(delta_hol)
            rx = c_h * dx - s_h * dy
            ry = s_h * dx + c_h * dy
            r_n = math.hypot(rx, ry)
            if r_n > 1e-8:
                rx /= r_n
                ry /= r_n
                self.heading = math.atan2(ry, rx)
            self.vx = cfg.thrust_step_speed * rx * min(1.5, max(0.3, thrust_mag))
            self.vy = cfg.thrust_step_speed * ry * min(1.5, max(0.3, thrust_mag))
            self.x += self.vx * cfg.dt_world
            self.y += self.vy * cfg.dt_world
            self._holonomy_phase = (self._holonomy_phase + 0.15 * curv * cfg.dt_world) % (2.0 * math.pi)

        # Dish boundary containment (soft elastic reflection inside dish_radius)
        r_pos = math.hypot(self.x, self.y)
        max_r = cfg.dish_radius - cfg.amoeba_radius
        if r_pos > max_r and r_pos > 1e-12:
            nx, ny = self.x / r_pos, self.y / r_pos
            self.x = max_r * nx
            self.y = max_r * ny
            vn = self.vx * nx + self.vy * ny
            if vn > 0.0:
                self.vx -= 1.4 * vn * nx
                self.vy -= 1.4 * vn * ny

        self.speed = math.hypot(self.vx, self.vy)

        # Update discrete E_- spinor sheet parity when crossing coset boundaries
        cur_coset_after = self.pos_to_coset(self.x, self.y)
        if cur_coset_after != cur_coset_before:
            act_id = int(decision.get("action_id", 0)) % 4
            gen = (1, 2, 4, 8)[act_id]
            next_elem = int(self.group_table[16 * self._holonomy_parity + cur_coset_before, gen])
            self._holonomy_parity = (next_elem >> 4) & 1

        # Resolve entity collisions / uptake
        outcome = 0.0
        captured_kind: str | None = None
        goal_reached = False
        for ent in self.entities:
            if not ent.get("active", True):
                continue
            d_ent = math.hypot(self.x - ent["x"], self.y - ent["y"])
            if d_ent <= cfg.entity_capture_radius:
                kind = ent["kind"]
                if kind == "distractor":
                    continue
                outcome += float(ent["value"])
                captured_kind = kind
                if kind == "goal":
                    goal_reached = True
                    self.goal_captures += 1
                    if cfg.respawn_entities:
                        gx, gy = self._sample_free_pos(min_dist_origin=0.45, min_dist_entities=0.22)
                        ent["x"], ent["y"] = gx, gy
                    else:
                        ent["active"] = False
                elif kind == "nutrient":
                    self.nutrient_captures += 1
                    if cfg.respawn_entities:
                        nx, ny = self._sample_free_pos(min_dist_origin=0.32, min_dist_entities=0.22)
                        ent["x"], ent["y"] = nx, ny
                    else:
                        ent["active"] = False
                elif kind == "toxin":
                    self.toxin_hits += 1
                    if cfg.respawn_entities:
                        tx, ty = self._sample_free_pos(min_dist_origin=0.35, min_dist_entities=0.22)
                        ent["x"], ent["y"] = tx, ty
                    else:
                        ent["active"] = False

        self.viability = float(min(cfg.max_viability, max(cfg.min_viability, self.viability + outcome)))
        self._last_outcome = float(outcome)
        self._last_captured_kind = captured_kind

        # Update physics-driven Fourier contour radii & world-projected feelers
        self._contour_radii = compute_contour_radii(
            cfg.n_contour_points, cfg.amoeba_radius,
            osc_amps, osc_phases, mode, thrust_mag, self.heading,
            self.viability, self._holonomy_phase,
        )

        raw_feelers = decision.get("feelers", [])
        world_feelers: list[dict[str, Any]] = []
        for f in raw_feelers:
            pts_w = []
            for px, py in f.get("points", []):
                wx, wy = self._clamp_inside_dish(self.x + float(px), self.y + float(py))
                pts_w.append([round(wx, 5), round(wy, 5)])
            world_feelers.append({
                "branch_id": int(f.get("branch_id", 0)),
                "points": pts_w,
                "score": round(float(f.get("score", 0.0)), 5),
                "energy": round(float(f.get("energy", 0.0)), 5),
                "selected": bool(f.get("selected", False)),
            })
        self._feelers = world_feelers

        next_ph, _, _, _ = self._compute_sensory_phasor()
        return {
            "outcome": float(outcome),
            "viability": float(self.viability),
            "captured_kind": captured_kind,
            "goal_reached": bool(goal_reached),
            "mode": self.mode,
            "cost_paid": float(cost_paid),
            "x": float(self.x),
            "y": float(self.y),
            "step": int(self.step_count),
            "sensory_phasor": next_ph,
        }

    def get_dish_snapshot(self) -> dict[str, Any]:
        return {
            "domain_half_extent": float(self.cfg.domain_half_extent),
            "dish_radius": float(self.cfg.dish_radius),
            "manifold_mode": str(self.cfg.manifold_mode),
            "amoeba": {
                "x": round(float(self.x), 5),
                "y": round(float(self.y), 5),
                "vx": round(float(self.vx), 5),
                "vy": round(float(self.vy), 5),
                "heading": round(float(self.heading), 5),
                "speed": round(float(self.speed), 5),
                "mode": str(self.mode),
                "viability": round(float(self.viability), 5),
                "radius": float(self.cfg.amoeba_radius),
                "contour_radii": list(self._contour_radii),
            },
            "entities": [dict(e) for e in self.entities],
            "feelers": list(self._feelers),
            "curvature_grid": self._curvature_grids[self.cfg.manifold_mode],
        }


# ---------------------------------------------------------------------------
# Authoritative Observatory Session
# ---------------------------------------------------------------------------
class AmoebaObservatorySession:
    """
    Single authoritative bridge binding ONE `UnifiedResonantAmoeba` and ONE
    `PetriDishWorld` for both headless studies and the live observatory server.
    """

    def __init__(
        self,
        seed: int = 14101,
        amoeba_cfg: AmoebaConfig | None = None,
        world_cfg: WorldConfig | None = None,
    ):
        self.seed = int(seed)
        self.amoeba_cfg = copy.deepcopy(amoeba_cfg) if amoeba_cfg is not None else AmoebaConfig()
        self.world_cfg = copy.deepcopy(world_cfg) if world_cfg is not None else WorldConfig()
        self.amoeba = UnifiedResonantAmoeba(self.seed, self.amoeba_cfg)
        self.world = PetriDishWorld(self.seed, self.world_cfg)
        self.paused = False
        self.speed = 1.0

    def step(self, n: int = 1) -> dict[str, Any]:
        _require(not isinstance(n, bool) and int(n) >= 1, f"step(n) requires integer n >= 1, got {n!r}")
        for _ in range(int(n)):
            obs = self.world.observe()
            dec = self.amoeba.step(obs)
            cons = self.world.apply_action(dec)
            self.amoeba.observe_consequence(cons)
        return self.snapshot()

    def apply_command(self, payload: dict[str, Any]) -> dict[str, Any]:
        _require(isinstance(payload, dict) and "cmd" in payload, "Command payload must be dict with 'cmd'")
        cmd = str(payload["cmd"])
        if cmd == "move_goal":
            self.world.move_goal(float(payload["x"]), float(payload["y"]))
        elif cmd == "flip_entity":
            eid = payload.get("id", None)
            self.world.flip_entity(None if eid is None else int(eid))
        elif cmd == "drop_distractor":
            px = payload.get("x", None)
            py = payload.get("y", None)
            self.world.drop_distractor(None if px is None else float(px), None if py is None else float(py))
        elif cmd == "set_wc_ablation":
            self.amoeba.intervene("wc_zero", bool(payload["enabled"]))
        elif cmd == "set_manifold_mode":
            mm = str(payload["mode"])
            self.amoeba.intervene("manifold_mode", mm)
            self.world.set_manifold_mode(mm)
        elif cmd == "set_elig_ablation":
            self.amoeba.intervene("elig_zero", bool(payload["enabled"]))
        elif cmd == "pause":
            self.paused = True
        elif cmd == "resume":
            self.paused = False
        elif cmd == "step":
            raw_n = payload.get("n", 1)
            _require(not isinstance(raw_n, bool), f"step 'n' must be integer >= 1, got {raw_n!r}")
            n = int(raw_n)
            _require(n >= 1, f"step(n) requires n >= 1, got {n}")
            return self.step(n)
        elif cmd == "set_speed":
            sp = float(payload["speed"])
            _require(0.1 <= sp <= 8.0, f"speed out of range [0.1, 8.0]: {sp}")
            self.speed = sp
        elif cmd == "reset":
            new_seed = payload.get("seed", None)
            if new_seed is not None:
                self.seed = int(new_seed)
            self.world.cfg.manifold_mode = self.world_cfg.manifold_mode
            self.amoeba = UnifiedResonantAmoeba(self.seed, self.amoeba_cfg)
            self.world.reset(self.seed)
        else:
            raise ValueError(f"Unknown observatory command: {cmd!r}")
        return self.snapshot()

    def snapshot(self) -> dict[str, Any]:
        dish_snap = self.world.get_dish_snapshot()
        brain_snap = self.amoeba.get_brain_snapshot()
        world_tel = {
            "viability": round(float(self.world.viability), 5),
            "think_cost": round(float(self.world.think_cost_total), 5),
            "act_cost": round(float(self.world.act_cost_total), 5),
            "mode": str(self.world.mode),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "holonomy_mismatch_rad": round(float(self.world._holonomy_mismatch_rad), 5),
            "paused": bool(self.paused),
            "speed": float(self.speed),
            "seed": int(self.seed),
        }
        merged_tel = dict(brain_snap["telemetry"])
        merged_tel.update(world_tel)
        brain_snap["telemetry"] = merged_tel
        return {
            "dish": dish_snap,
            "brain": brain_snap,
            "telemetry": merged_tel,
        }
