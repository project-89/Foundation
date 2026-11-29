"""
Stage 4 Continuous Non-Abelian Petri-Dish World & Session (`d418_world.py`).

Upgrades `d414_world.py` for genuine tabula-rasa online learning, mid-life global
polarity reversal without oracle shortcuts, rim-proximity proprioception, and exact
unclamped metabolic accounting:
  - Every entity carries an immutable physical sensory `channel` in
    {"gold", "green", "red", "distractor"} separate from its metabolic `value`
    and `polarity`.
  - Sensory observations expose strictly non-linguistic quadrature bank arrays:
      Bank 0 (0..3): Closest Gold entity (angle & amplitude 1 / (1 + dist))
      Bank 1 (4..7): Closest Green entity (angle & amplitude 1 / (1 + dist))
      Bank 2 (8..11): Closest Red entity (angle & amplitude 1 / (1 + dist))
      Bank 3 (12..15): Physical Rim-Proximity Proprioception (inward normal when
        r > 0.65, smoothstep amplitude -> 1.0 at rim) + holonomy/distractor phase
  - ZERO hardcoded goal label handed to the organism (`bank_sectors[0..2]` and
    `bank_vecs[0..2]` are unlabeled bank-indexed geometry!).
  - Full `d414` dish snapshot schema compatibility so `d414_resonant_amoeba_observatory/web/`
    renders `d418` live and in replay without touching a single file in `d414`.

Zero AI, zero neural networks, zero bare `assert` statements.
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

from d418_engine import (  # noqa: E402
    N_SENSORY,
    SENSORY_QUAD_PHASES,
    D418Config,
    LivingAmoebaOrganism,
    SharedFrameLieTransportSystem,
    _require,
    make_group_table,
)


def _build_sp2_generators() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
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


@dataclass
class D418WorldConfig:
    domain_half_extent: float = 1.0
    dish_radius: float = 0.96
    dt_world: float = 0.05
    n_actions: int = 4
    n_contour_points: int = 48
    amoeba_radius: float = 0.065
    n_nutrients: int = 4
    n_toxins: int = 4
    n_distractors: int = 1
    initial_viability: float = 1.0
    min_viability: float = 0.0
    max_viability: float = 1.5
    think_wait_cost: float = 0.0025
    act_thrust_cost: float = 0.0120
    nutrient_gain: float = 0.28
    goal_gain: float = 0.40
    toxin_penalty: float = -0.35
    entity_capture_radius: float = 0.095
    rim_sense_start_r: float = 0.65
    wall_stuck_r_thresh: float = 0.88
    wall_stuck_disp_thresh: float = 0.018
    manifold_mode: str = "matched"
    holonomy_coupling: float = 0.65
    base_group: str = "E_minus"
    respawn_entities: bool = True
    thrust_step_speed: float = 1.40

    def __post_init__(self) -> None:
        _require(math.isfinite(self.dish_radius) and self.dish_radius > 0.0, "dish_radius must be > 0")
        _require(math.isfinite(self.amoeba_radius) and 0.0 < self.amoeba_radius < self.dish_radius, "Invalid amoeba_radius")
        _require(math.isfinite(self.dt_world) and self.dt_world > 0.0, "dt_world must be > 0")
        _require(self.n_nutrients >= 0 and self.n_toxins >= 0 and self.n_distractors >= 0, "Negative entity count")
        _require(self.manifold_mode in ("matched", "wrong"), f"Invalid manifold_mode: {self.manifold_mode!r}")
        _require(self.base_group in ("E_minus", "E_plus"), f"Invalid base_group: {self.base_group!r}")
        _require(math.isfinite(self.thrust_step_speed) and self.thrust_step_speed > 0.0, "Invalid thrust_step_speed")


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
    angles = np.linspace(0.0, 2.0 * math.pi, n_points, endpoint=False)
    v_scale = 0.78 + 0.22 * min(1.5, max(0.2, viability))
    r = np.full(n_points, base_radius * v_scale, dtype=np.float64)

    n_modes = min(6, len(osc_amps), len(osc_phases))
    for m in range(1, n_modes + 1):
        amp_m = float(osc_amps[m - 1])
        ph_m = float(osc_phases[m - 1])
        coeff = 0.065 * base_radius * min(2.0, amp_m) / float(m)
        r += coeff * np.cos(m * angles - ph_m - 0.25 * holonomy_phase)

    if mode == "act" and thrust_mag > 1e-6:
        protrude = 0.38 * base_radius * min(1.5, thrust_mag)
        cos_d = np.cos(angles - heading)
        r += protrude * np.maximum(0.0, cos_d) ** 2 - 0.12 * protrude * np.maximum(0.0, -cos_d)

    r = np.clip(r, 0.45 * base_radius, 1.85 * base_radius)
    return [round(float(val), 6) for val in r]


class LivingPetriDishWorld:
    """Continuous 2D non-abelian petri-dish world with immutable sensory color channels."""

    def __init__(self, seed: int, config: D418WorldConfig | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D418WorldConfig()
        self.cfg.__post_init__()

        self.group_table = make_group_table(self.cfg.base_group)
        self._curvature_grids: dict[str, list[list[float]]] = {
            "matched": self._compute_curvature_grid("matched"),
            "wrong": self._compute_curvature_grid("wrong"),
        }
        self.rng = np.random.default_rng([20261128, 41802, self.seed])
        self.entities: list[dict[str, Any]] = []
        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.heading = 0.0
        self.speed = 0.0
        self.mode = "think"
        self.viability = float(self.cfg.initial_viability)
        self.unclamped_net_viability = 0.0
        self.think_cost_total = 0.0
        self.act_cost_total = 0.0
        self.step_count = 0
        self.t = 0.0
        self.intervention_epoch = 0

        # Capture counters (by sensory channel AND by metabolic sign)
        self.goal_captures = 0      # Gold captures (channel=="gold")
        self.nutrient_captures = 0  # Positive non-gold captures (UI + metabolism)
        self.toxin_hits = 0         # Negative hits (value < 0)
        self.green_captures = 0
        self.red_captures = 0
        self.positive_captures = 0
        self.negative_hits = 0
        self.green_red_flipped = False

        self._holonomy_parity = 0
        self._holonomy_phase = 0.0
        self._holonomy_mismatch_rad = 0.0
        self._distractor_pulse = 0.0
        self._last_outcome = 0.0
        self._last_wall_collision = False
        self._last_wall_stuck = False
        self._last_step_disp = 0.0
        self._contour_radii = [float(self.cfg.amoeba_radius)] * self.cfg.n_contour_points
        self._feelers: list[dict[str, Any]] = []

        self.reset(self.seed)

    def gauge_connection(self, x: float, y: float, manifold_mode: str | None = None) -> tuple[np.ndarray, np.ndarray]:
        mm = self.cfg.manifold_mode if manifold_mode is None else manifold_mode
        G1, G2, G3 = _SP2_GENS if mm == "matched" else _SO4_GENS
        k = self.cfg.holonomy_coupling
        return k * (-y * G1 + 0.5 * x * G3), k * (x * G2 + 0.5 * y * G3)

    def curvature_scalar(self, x: float, y: float, manifold_mode: str | None = None) -> float:
        mm = self.cfg.manifold_mode if manifold_mode is None else manifold_mode
        G1, G2, _ = _SP2_GENS if mm == "matched" else _SO4_GENS
        k = self.cfg.holonomy_coupling
        Ax, Ay = self.gauge_connection(x, y, mm)
        F_xy = k * (G2 + G1) + (Ax @ Ay - Ay @ Ax)
        return float(np.linalg.norm(F_xy, ord="fro"))

    def _compute_curvature_grid(self, manifold_mode: str, size: int = 16) -> list[list[float]]:
        coords = np.linspace(-self.cfg.domain_half_extent, self.cfg.domain_half_extent, size)
        return [
            [round(self.curvature_scalar(float(x), float(y), manifold_mode), 5) for x in coords]
            for y in coords
        ]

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
            if ent["channel"] == "gold" and ent.get("active", True):
                return ent
        return self.entities[0]

    def _sample_free_pos(self, min_dist_origin: float = 0.24, min_dist_entities: float = 0.22) -> tuple[float, float]:
        lim = self.cfg.dish_radius * 0.84
        for _ in range(128):
            r = lim * math.sqrt(float(self.rng.uniform(0.06, 1.0)))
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
        return float(0.55 * lim * math.cos(ang)), float(0.55 * lim * math.sin(ang))

    def reset(self, seed: int | None = None) -> dict[str, Any]:
        if seed is not None:
            self.seed = int(seed)
        self.rng = np.random.default_rng([20261128, 41802, self.seed])

        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.heading = 0.0
        self.speed = 0.0
        self.mode = "think"
        self.viability = float(self.cfg.initial_viability)
        self.unclamped_net_viability = 0.0
        self.think_cost_total = 0.0
        self.act_cost_total = 0.0
        self.step_count = 0
        self.t = 0.0
        self.goal_captures = 0
        self.nutrient_captures = 0
        self.toxin_hits = 0
        self.green_captures = 0
        self.red_captures = 0
        self.positive_captures = 0
        self.negative_hits = 0
        self.green_red_flipped = False
        self._holonomy_parity = 0
        self._holonomy_phase = 0.0
        self._holonomy_mismatch_rad = 0.0
        self._distractor_pulse = 0.0
        self._last_outcome = 0.0
        self._last_wall_collision = False
        self._last_wall_stuck = False
        self._last_step_disp = 0.0
        self._feelers = []

        self.entities = []
        gx, gy = self._sample_free_pos(min_dist_origin=0.22, min_dist_entities=0.20)
        self.entities.append({
            "id": 0,
            "kind": "goal",
            "channel": "gold",
            "x": gx,
            "y": gy,
            "value": float(self.cfg.goal_gain),
            "radius": 0.055,
            "active": True,
            "polarity": 1,
        })
        eid = 1
        for _ in range(self.cfg.n_nutrients):
            nx, ny = self._sample_free_pos(min_dist_origin=0.22, min_dist_entities=0.20)
            self.entities.append({
                "id": eid,
                "kind": "nutrient",
                "channel": "green",
                "x": nx,
                "y": ny,
                "value": float(self.cfg.nutrient_gain),
                "radius": 0.042,
                "active": True,
                "polarity": 1,
            })
            eid += 1
        for _ in range(self.cfg.n_toxins):
            tx, ty = self._sample_free_pos(min_dist_origin=0.24, min_dist_entities=0.20)
            self.entities.append({
                "id": eid,
                "kind": "toxin",
                "channel": "red",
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
                "channel": "distractor",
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

    def _clamp_inside_dish(self, x: float, y: float) -> tuple[float, float]:
        r = math.hypot(x, y)
        lim = self.cfg.dish_radius * 0.90
        if r > lim and r > 1e-12:
            s = lim / r
            return float(x * s), float(y * s)
        return float(x), float(y)

    def move_goal(self, x: float, y: float) -> dict[str, Any]:
        fx, fy = float(x), float(y)
        _require(math.isfinite(fx) and math.isfinite(fy), f"Invalid move_goal coords: ({x!r}, {y!r})")
        cx, cy = self._clamp_inside_dish(fx, fy)
        g = self._goal_entity()
        g["x"] = cx
        g["y"] = cy
        g["active"] = True
        self.intervention_epoch += 1
        return dict(g)

    def flip_all_green_red(self) -> dict[str, Any]:
        """
        Flip ALL Green <-> Red metabolic polarities simultaneously WITHOUT changing
        their sensory channels (`green` stays Bank 1, `red` stays Bank 2) and with
        ZERO oracle notification to the organism!
        """
        self.green_red_flipped = not self.green_red_flipped
        n_flipped = 0
        for ent in self.entities:
            ch = ent["channel"]
            if ch == "green":
                if self.green_red_flipped:
                    ent["value"] = float(self.cfg.toxin_penalty)
                    ent["polarity"] = -1
                else:
                    ent["value"] = float(self.cfg.nutrient_gain)
                    ent["polarity"] = 1
                ent["flipped"] = bool(self.green_red_flipped)
                n_flipped += 1
            elif ch == "red":
                if self.green_red_flipped:
                    ent["value"] = float(self.cfg.nutrient_gain)
                    ent["polarity"] = 1
                else:
                    ent["value"] = float(self.cfg.toxin_penalty)
                    ent["polarity"] = -1
                ent["flipped"] = bool(self.green_red_flipped)
                n_flipped += 1
        self.intervention_epoch += 1
        return {"green_red_flipped": bool(self.green_red_flipped), "n_flipped": int(n_flipped)}

    def flip_entity(self, entity_id: int | None = None) -> dict[str, Any]:
        """Interactive Observatory hook: flip one nutrient/toxin entity (or global if id==-1)."""
        if entity_id == -1:
            return self.flip_all_green_red()
        target: dict[str, Any] | None = None
        if entity_id is not None:
            eid = int(entity_id)
            for ent in self.entities:
                if ent["id"] == eid and ent["channel"] in ("green", "red"):
                    target = ent
                    break
            _require(target is not None, f"Entity id {eid} not found or not flippable")
        else:
            cands = [e for e in self.entities if e.get("active", True) and e["channel"] in ("green", "red")]
            _require(len(cands) > 0, "No flippable entity available")
            target = min(cands, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y))

        if target["value"] > 0.0:
            target["kind"] = "toxin"
            target["channel"] = "red"
            target["value"] = float(self.cfg.toxin_penalty)
            target["polarity"] = -1
        else:
            target["kind"] = "nutrient"
            target["channel"] = "green"
            target["value"] = float(self.cfg.nutrient_gain)
            target["polarity"] = 1
        target["flipped"] = True
        self.intervention_epoch += 1
        return dict(target)

    def drop_distractor(self, x: float | None = None, y: float | None = None) -> dict[str, Any]:
        if x is None or y is None:
            _require(x is None and y is None, "drop_distractor requires both x and y or neither")
            px = self.x + 0.25 * math.cos(self.heading)
            py = self.y + 0.25 * math.sin(self.heading)
        else:
            px, py = float(x), float(y)
            _require(math.isfinite(px) and math.isfinite(py), "drop_distractor coordinates must be finite")
        cx, cy = self._clamp_inside_dish(px, py)
        dist_ent = None
        for ent in self.entities:
            if ent["channel"] == "distractor":
                dist_ent = ent
                break
        if dist_ent is None:
            new_id = max((e["id"] for e in self.entities), default=0) + 1
            dist_ent = {
                "id": new_id,
                "kind": "distractor",
                "channel": "distractor",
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
    # Strictly Non-Linguistic 4-Bank Quadrature Sensory Encoding
    # -----------------------------------------------------------------------
    def _compute_sensory_arrays(self) -> tuple[np.ndarray, np.ndarray, list[int], list[list[float]]]:
        amps = np.zeros(N_SENSORY, dtype=np.float64)
        phases = np.zeros(N_SENSORY, dtype=np.float64)
        bank_sectors: list[int] = []
        bank_vecs: list[list[float]] = []

        channels = ("gold", "green", "red")
        for b, ch in enumerate(channels):
            cands = [e for e in self.entities if e.get("active", True) and e["channel"] == ch]
            if cands:
                nearest = min(cands, key=lambda e: math.hypot(e["x"] - self.x, e["y"] - self.y))
                dx = float(nearest["x"] - self.x)
                dy = float(nearest["y"] - self.y)
                dist = math.hypot(dx, dy)
                ang = math.atan2(dy, dx)
                prox = 1.0 / (1.0 + dist)
                sec = self.pos_to_coset(float(nearest["x"]), float(nearest["y"]))
                bank_sectors.append(sec)
                bank_vecs.append([dx, dy])
                for k in range(4):
                    amps[4 * b + k] = prox
                    phases[4 * b + k] = ang + SENSORY_QUAD_PHASES[k]
            else:
                bank_sectors.append(self.pos_to_coset(self.x, self.y))
                bank_vecs.append([0.0, 0.0])

        # Bank 3 (12..15): Physical Rim-Proximity Proprioception + holonomy/distractor phase
        r_pos = math.hypot(self.x, self.y)
        max_r = self.cfg.dish_radius - self.cfg.amoeba_radius
        r0 = self.cfg.rim_sense_start_r
        if r_pos > r0 and max_r > r0:
            u = min(1.0, max(0.0, (r_pos - r0) / (max_r - r0)))
            rim_amp = (u ** 5)  # Near-zero inside foraging zone (r<=0.76), steep full 1.0 at glass rim
            ang_in = math.atan2(-self.y, -self.x)
            for k in range(4):
                amps[12 + k] = rim_amp
                phases[12 + k] = ang_in + SENSORY_QUAD_PHASES[k] + 0.04 * self._holonomy_phase
        elif self._distractor_pulse > 1e-4:
            for k in range(4):
                amps[12 + k] = 0.25 * self._distractor_pulse
                phases[12 + k] = self._holonomy_phase + 1.4 * (k + 1)

        phases = (phases + math.pi) % (2.0 * math.pi) - math.pi
        return amps, phases, bank_sectors, bank_vecs

    def observe(self) -> dict[str, Any]:
        """Strictly non-linguistic, unlabeled sensory observation."""
        amps, phases, bank_sectors, bank_vecs = self._compute_sensory_arrays()
        self._distractor_pulse *= 0.45
        if self._distractor_pulse < 1e-4:
            self._distractor_pulse = 0.0
        return {
            "ablation_class": "nonlanguage",
            "sensory_amps": amps,
            "sensory_phases": phases,
            "sector_id": self.current_sector_id(),
            "bank_sectors": bank_sectors,
            "bank_vecs": bank_vecs,
            "viability": float(self.viability),
            "step": int(self.step_count),
            "t": float(self.t),
            "manifold_mode": str(self.cfg.manifold_mode),
        }

    def goal_vector(self) -> tuple[float, float]:
        """External evaluation helper ONLY (never passed as a labeled goal to the organism)."""
        g = self._goal_entity()
        return float(g["x"] - self.x), float(g["y"] - self.y)

    def apply_action(self, decision: dict[str, Any]) -> dict[str, Any]:
        _require(isinstance(decision, dict), "decision must be a dict")
        mode = str(decision.get("mode", "think"))
        _require(mode in ("think", "act"), f"Invalid mode: {mode!r}")

        raw_tv = decision.get("thrust_vec", [0.0, 0.0])
        _require(isinstance(raw_tv, (list, tuple, np.ndarray)) and len(raw_tv) == 2, "Invalid thrust_vec")
        dx, dy = float(raw_tv[0]), float(raw_tv[1])
        _require(math.isfinite(dx) and math.isfinite(dy), "Non-finite thrust_vec")

        osc_amps = np.asarray(decision.get("osc_amps", np.ones(6)), dtype=np.float64)
        osc_phases = np.asarray(decision.get("osc_phases", np.zeros(6)), dtype=np.float64)
        thrust_mag = math.hypot(dx, dy)

        cfg = self.cfg
        self.step_count += 1
        self.t = round(self.step_count * cfg.dt_world, 6)
        self.mode = mode

        prev_x, prev_y = self.x, self.y
        cur_coset_before = self.pos_to_coset(self.x, self.y)

        if mode == "think":
            cost_paid = cfg.think_wait_cost
            self.viability -= cost_paid
            self.think_cost_total += cost_paid
            self.vx *= 0.65
            self.vy *= 0.65
            self.x += self.vx * cfg.dt_world
            self.y += self.vy * cfg.dt_world
        else:
            cost_paid = cfg.act_thrust_cost
            self.viability -= cost_paid
            self.act_cost_total += cost_paid

            curv = self.curvature_scalar(self.x, self.y, cfg.manifold_mode)
            if cfg.manifold_mode == "matched":
                delta_hol = 0.0
                self._holonomy_mismatch_rad = 0.0
            else:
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

        # Dish boundary containment & physical wall collision detection
        r_pos = math.hypot(self.x, self.y)
        max_r = cfg.dish_radius - cfg.amoeba_radius
        wall_collision = False
        if r_pos > max_r and r_pos > 1e-12:
            wall_collision = True
            nx, ny = self.x / r_pos, self.y / r_pos
            self.x = max_r * nx
            self.y = max_r * ny
            vn = self.vx * nx + self.vy * ny
            if vn > 0.0:
                self.vx -= 1.4 * vn * nx
                self.vy -= 1.4 * vn * ny

        self.speed = math.hypot(self.vx, self.vy)
        step_disp = math.hypot(self.x - prev_x, self.y - prev_y)
        r_after = math.hypot(self.x, self.y)
        wall_stuck = bool(r_after > cfg.wall_stuck_r_thresh and step_disp < cfg.wall_stuck_disp_thresh)
        self._last_wall_collision = wall_collision
        self._last_wall_stuck = wall_stuck
        self._last_step_disp = step_disp

        cur_coset_after = self.pos_to_coset(self.x, self.y)
        if cur_coset_after != cur_coset_before:
            act_id = int(decision.get("action_id", 0)) % 4
            gen = (1, 2, 4, 8)[act_id]
            next_elem = int(self.group_table[16 * self._holonomy_parity + cur_coset_before, gen])
            self._holonomy_parity = (next_elem >> 4) & 1

        # Resolve entity captures
        outcome = 0.0
        captured_channel: str | None = None
        goal_reached = False
        for ent in self.entities:
            if not ent.get("active", True):
                continue
            if ent["channel"] == "distractor":
                continue
            d_ent = math.hypot(self.x - ent["x"], self.y - ent["y"])
            if d_ent <= cfg.entity_capture_radius:
                val = float(ent["value"])
                ch = str(ent["channel"])
                outcome += val
                captured_channel = ch
                if val > 0.0:
                    self.positive_captures += 1
                elif val < 0.0:
                    self.negative_hits += 1

                if ch == "gold":
                    goal_reached = True
                    self.goal_captures += 1
                    if cfg.respawn_entities:
                        gx, gy = self._sample_free_pos(min_dist_origin=0.45, min_dist_entities=0.22)
                        ent["x"], ent["y"] = gx, gy
                    else:
                        ent["active"] = False
                elif ch == "green":
                    self.green_captures += 1
                    if val > 0.0:
                        self.nutrient_captures += 1
                    else:
                        self.toxin_hits += 1
                    if cfg.respawn_entities:
                        nx, ny = self._sample_free_pos(min_dist_origin=0.32, min_dist_entities=0.20)
                        ent["x"], ent["y"] = nx, ny
                    else:
                        ent["active"] = False
                elif ch == "red":
                    self.red_captures += 1
                    if val > 0.0:
                        self.nutrient_captures += 1
                    else:
                        self.toxin_hits += 1
                    if cfg.respawn_entities:
                        tx, ty = self._sample_free_pos(min_dist_origin=0.32, min_dist_entities=0.20)
                        ent["x"], ent["y"] = tx, ty
                    else:
                        ent["active"] = False

        self.unclamped_net_viability += (outcome - cost_paid)
        self.viability = float(min(cfg.max_viability, max(cfg.min_viability, self.viability + outcome)))
        self._last_outcome = float(outcome)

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

        next_amps, next_phases, _, _ = self._compute_sensory_arrays()
        return {
            "outcome": float(outcome),
            "cost_paid": float(cost_paid),
            "net_delta": float(outcome - cost_paid),
            "viability": float(self.viability),
            "unclamped_net_viability": float(self.unclamped_net_viability),
            "captured_channel": captured_channel,
            "goal_reached": bool(goal_reached),
            "wall_collision": bool(wall_collision),
            "wall_stuck": bool(wall_stuck),
            "r_pos": float(r_after),
            "step_disp": float(step_disp),
            "mode": self.mode,
            "x": float(self.x),
            "y": float(self.y),
            "step": int(self.step_count),
            "sensory_amps": next_amps,
            "sensory_phases": next_phases,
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


class LivingAmoebaSession:
    """Authoritative closed-loop session binding ONE LivingAmoebaOrganism and ONE LivingPetriDishWorld."""

    def __init__(
        self,
        seed: int = 41801,
        amoeba_cfg: D418Config | None = None,
        world_cfg: D418WorldConfig | None = None,
        shared_lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem] | None = None,
    ):
        self.seed = int(seed)
        self.amoeba_cfg = copy.deepcopy(amoeba_cfg) if amoeba_cfg is not None else D418Config()
        self.world_cfg = copy.deepcopy(world_cfg) if world_cfg is not None else D418WorldConfig()
        self.amoeba = LivingAmoebaOrganism(self.seed, self.amoeba_cfg, shared_lie_pair=shared_lie_pair)
        self.world = LivingPetriDishWorld(self.seed, self.world_cfg)
        self.paused = False
        self.speed = 1.0

    def step(self, n: int = 1) -> dict[str, Any]:
        _require(not isinstance(n, bool) and int(n) >= 1, f"step(n) requires int >= 1, got {n!r}")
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
        elif cmd == "flip_all_green_red":
            self.world.flip_all_green_red()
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
            _require(not isinstance(raw_n, bool) and int(raw_n) >= 1, f"step 'n' must be int >= 1, got {raw_n!r}")
            return self.step(int(raw_n))
        elif cmd == "set_speed":
            sp = float(payload["speed"])
            _require(0.1 <= sp <= 8.0, f"speed out of range [0.1, 8.0]: {sp}")
            self.speed = sp
        elif cmd == "reset":
            new_seed = payload.get("seed", None)
            if new_seed is not None:
                self.seed = int(new_seed)
            self.world.cfg.manifold_mode = self.world_cfg.manifold_mode
            self.amoeba = LivingAmoebaOrganism(self.seed, self.amoeba_cfg)
            self.world.reset(self.seed)
        else:
            raise ValueError(f"Unknown observatory command: {cmd!r}")
        return self.snapshot()

    def snapshot(self) -> dict[str, Any]:
        dish_snap = self.world.get_dish_snapshot()
        brain_snap = self.amoeba.get_brain_snapshot()
        world_tel = {
            "viability": round(float(self.world.viability), 5),
            "unclamped_net_viability": round(float(self.world.unclamped_net_viability), 5),
            "think_cost": round(float(self.world.think_cost_total), 5),
            "act_cost": round(float(self.world.act_cost_total), 5),
            "mode": str(self.world.mode),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "green_captures": int(self.world.green_captures),
            "red_captures": int(self.world.red_captures),
            "positive_captures": int(self.world.positive_captures),
            "negative_hits": int(self.world.negative_hits),
            "green_red_flipped": bool(self.world.green_red_flipped),
            "wall_stuck": bool(self.world._last_wall_stuck),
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
