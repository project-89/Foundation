"""
Stage 8 Clean Grand Labyrinth Observatory Adapter (`d428_observatory.py`).

Strictly READ-ONLY layer atop the locked `d428_grand_labyrinth_gauntlet` engine
(`d428_world.py`, `d428_engine.py`) — ZERO edits to any file in `PREREG_LOCK.json`
or to read-only `d414_resonant_amoeba_observatory`!

Wraps `GrandLabyrinthWorld` + `GrandLabyrinthOrganism` into the canonical `d414`
144-node frame envelope (`schema_version=1`, `nodes[144]`, `edges[]`,
`constellations{}`, `world{}`, `dish{}`, `brain{}`, `telemetry{}`, `replay{}`)
while adding:
  1. All 6 genuinely hard procedural Kruskal union-find labyrinth presets from
     `PRESET_METADATA` (default: `rat_labyrinth_8x8` ~48 walls; `grand_gauntlet_10x10`
     78 interior walls; `causal_quest_8x8`; `tolman_rewiring_8x8`;
     `full_stack_survival_8x8`; `branching_deadend_8x8`).
  2. Fresh-seed `new_maze` generator guaranteed to produce a visibly brand-new
     procedural wall topology on every click.
  3. Plain-English Live Narrator & Mode Badge derived cleanly from read-only
     `world.get_narrator_state()` + `org.get_narrator_telemetry()`.
  4. Full Wave-12/13 telemetry (`88x88` conductance openness & wave, `52D` SLAM
     drift, `116D` SM directional novelty `|grad_ego I_t|` & log-det telescoping
     error, signed Peierls `ChiralRing` `Omega` & current, per-tick 2nd-Law thermo
     margin in nats, `R3` zero-pickle byte snapshot size & `0.0` round-trip diff)
     and all single-factor ablation controls.
  5. Verified 120-frame `d414`-compatible showcase replay (`artifacts/d428_stage8_replay.jsonl`,
     strictly `< 8 MiB`).

ZERO AI/ML, ZERO neural networks, ZERO pickle, ZERO bare `assert` statements.
"""
from __future__ import annotations

import abc
import copy
import hashlib
import importlib.util
import json
import math
import os
import secrets
import sys
import threading
from numbers import Real
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_STUDY_DIR = Path(__file__).resolve().parent
os.environ.setdefault("NUMBA_CACHE_DIR", str(_STUDY_DIR / ".numba_cache"))
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

import numpy as np  # noqa: E402

from d428_engine import (  # noqa: E402
    CUBIC_BODY,
    D428Config,
    EXCITABILITY_BODY,
    FIRST_HIDDEN,
    MAX_FLOORS,
    N_BODY,
    N_CHIRAL_RING,
    N_MOTOR,
    N_SENSORY,
    GrandLabyrinthOrganism,
    _nb_assemble_fields_d428,
    _nb_bond_weighted_grad,
    _nb_product_graph_energy,
    _nb_sor_product_graph,
    _nb_sor_single_floor,
)
from d428_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D428WorldConfig,
    MAZE_PRESETS,
    N_CHEM_BANKS,
    N_REGIME_DIM,
    N_WHISKERS,
    PRESET_METADATA,
    GrandLabyrinthWorld,
    _nb_point_to_segment,
    _require,
    _rot_pt,
    _wrap_angle,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)

MAX_SEED = 2_147_483_647
MAX_WALLS = 160  # Sized cleanly for 10x10 Grand Gauntlet (~82 walls) + user wall drawing
MAX_ENTITIES = 48
N_MANIFOLD = 16
N_PACEMAKER = 48     # 6-Floor Stack (36) + 8-Node Peierls ChiralRing (8) + 4 Multi-Scale Readouts (4)
N_EAR_NODES = 8      # 8-dim noisy regime_sig phase-lock resonator cluster
N_MOUTH_NODES = 8    # 8-ray 116D Sherman-Morrison directional novelty readout cluster
N_TOTAL_NODES = N_BODY + N_MANIFOLD + N_PACEMAKER + N_EAR_NODES + N_MOUTH_NODES  # Exact 144 nodes!
MANIFOLD_START = N_BODY
PM_START = MANIFOLD_START + N_MANIFOLD
EAR_START = PM_START + N_PACEMAKER
MOUTH_START = EAR_START + N_EAR_NODES
N_CONTOUR_POINTS = 48
LIFE_PAUSE_TICKS = 14
MAX_TRAIL_POINTS = 180

DEFAULT_PRESET = "rat_labyrinth_8x8"
DEFAULT_SEED = 42811

OBSERVATORY_PRESETS: tuple[str, ...] = (
    "rat_labyrinth_8x8",
    "grand_gauntlet_10x10",
    "causal_quest_8x8",
    "tolman_rewiring_8x8",
    "full_stack_survival_8x8",
    "branching_deadend_8x8",
)

PRESET_LABELS: dict[str, str] = {
    "rat_labyrinth_8x8": "8×8 Rat Labyrinth",
    "grand_gauntlet_10x10": "10×10 Grand Gauntlet",
    "causal_quest_8x8": "8×8 Multi-Door Causal Quest",
    "tolman_rewiring_8x8": "8×8 Shifting Tolman World",
    "full_stack_survival_8x8": "8×8 Full-Stack Survival",
    "branching_deadend_8x8": "8×8 Branching Dead-Ends",
}

W_SEQ_POOL_MODES: tuple[str, ...] = ("shared_pool", "flat_additive", "off")
NOVELTY_MODES: tuple[str, ...] = ("directional_sm", "isotropic_only")
CHIRAL_OMEGA_MODES: tuple[str, ...] = ("+0.55", "0", "-0.55")
SLAM_MODES: tuple[str, ...] = ("on", "dead_reckon")
RESONATOR_MODES: tuple[str, ...] = ("phase_lock_018", "unfiltered_100")
PORTAL_MODES: tuple[str, ...] = ("full", "depth1_only", "none")
BANK_POOL_MODES: tuple[str, ...] = ("shared_pool", "isolated_matched_headroom")

_COMPASS_LABELS: tuple[str, ...] = (
    "eastern",
    "northeastern",
    "northern",
    "northwestern",
    "western",
    "southwestern",
    "southern",
    "southeastern",
)


def _is_finite_number(val: Any) -> bool:
    if isinstance(val, bool) or not isinstance(val, Real):
        return False
    try:
        return math.isfinite(float(val))
    except (OverflowError, TypeError, ValueError):
        return False


def _reject_non_finite_json(const_str: str) -> Any:
    raise ValueError(f"Non-finite JSON constant not allowed: {const_str}")


def _clamp01(v: float) -> float:
    return max(0.0, min(1.0, float(v)))


def _require_finite(val: Any, name: str) -> float:
    if not _is_finite_number(val):
        raise ValueError(f"{name} must be finite")
    return float(val)


def _sf(val: float, ndigits: int = 4) -> float:
    fv = float(val)
    if not math.isfinite(fv):
        return 0.0
    return round(fv, ndigits)


def _z0(v: float, ndigits: int = 3) -> int | float:
    fv = float(v)
    if not math.isfinite(fv):
        return 0
    rv = round(fv, ndigits)
    return 0 if rv == 0.0 else rv


def _compass_dir(angle_rad: float) -> str:
    idx = int(round((float(angle_rad) / (2.0 * math.pi)) * 8.0)) % 8
    return _COMPASS_LABELS[idx]


def _subj_to_world(
    sx: float,
    sy: float,
    birth_x: float,
    birth_y: float,
    birth_heading: float,
) -> tuple[float, float]:
    c = math.cos(birth_heading)
    s = math.sin(birth_heading)
    return float(birth_x + sx * c - sy * s), float(birth_y + sx * s + sy * c)


def _build_brain_positions() -> list[list[float]]:
    """Exact 144-node 3D anatomical coordinates for read-only `d414` `brain3d.js`."""
    coords: list[list[float]] = []
    for i in range(N_SENSORY):
        ang = 2.0 * math.pi * i / float(N_SENSORY)
        coords.append([
            round(-1.70 + 0.54 * math.cos(ang), 3),
            round(0.42 + 0.14 * math.sin(2.0 * ang), 3),
            round(0.36 + 0.54 * math.sin(ang), 3),
        ])
    for i in range(N_MOTOR):
        ang = 2.0 * math.pi * i / float(N_MOTOR)
        coords.append([
            round(0.88 * math.cos(ang), 3),
            round(-1.54 + 0.10 * math.cos(2.0 * ang), 3),
            round(0.28 + 0.88 * math.sin(ang), 3),
        ])
    for i in range(32):
        y_rel = 0.52 - 1.04 * (i / 31.0)
        ang = i * 2.39996323
        rad = 0.72 * math.sqrt(max(0.18, 1.0 - y_rel * y_rel))
        coords.append([
            round(rad * math.cos(ang), 3),
            round(-0.16 + 0.50 * y_rel, 3),
            round(rad * math.sin(ang), 3),
        ])
    for i in range(N_MANIFOLD):
        ang = 2.0 * math.pi * i / float(N_MANIFOLD)
        coords.append([
            round(1.70 + 0.64 * math.cos(ang), 3),
            round(0.42 + 0.36 * math.sin(ang), 3),
            round(-0.18 + 0.50 * math.sin(ang + 0.7), 3),
        ])
    for f_idx in range(MAX_FLOORS):
        ring_r = 0.96 - 0.06 * f_idx
        ring_y = 1.18 + 0.24 * f_idx
        for k in range(6):
            ang = 2.0 * math.pi * (k + 0.15 * f_idx) / 6.0
            coords.append([
                round(ring_r * math.cos(ang), 3),
                round(ring_y, 3),
                round(-0.30 + ring_r * math.sin(ang), 3),
            ])
    for k in range(N_CHIRAL_RING):
        ang = 2.0 * math.pi * k / float(N_CHIRAL_RING)
        coords.append([
            round(0.36 * math.cos(ang), 3),
            round(1.88 + 0.04 * math.cos(ang), 3),
            round(-0.30 + 0.36 * math.sin(ang), 3),
        ])
    for k in range(4):
        ang = 2.0 * math.pi * k / 4.0 + 0.39
        coords.append([
            round(0.62 * math.cos(ang), 3),
            round(1.48 + 0.18 * (k % 3), 3),
            round(-0.30 + 0.62 * math.sin(ang), 3),
        ])
    for k in range(N_EAR_NODES):
        ang = 2.0 * math.pi * k / float(N_EAR_NODES)
        coords.append([
            round(-1.92 + 0.36 * math.cos(ang), 3),
            round(-0.96 + 0.24 * math.sin(ang), 3),
            round(-0.62 + 0.34 * math.sin(ang + 0.6), 3),
        ])
    for k in range(N_MOUTH_NODES):
        ang = 2.0 * math.pi * k / float(N_MOUTH_NODES)
        coords.append([
            round(1.92 + 0.36 * math.cos(ang), 3),
            round(-0.96 + 0.24 * math.sin(ang), 3),
            round(-0.62 + 0.34 * math.sin(ang + 0.6), 3),
        ])
    _require(len(coords) == N_TOTAL_NODES, f"Brain pos count mismatch: {len(coords)}")
    return coords


_BRAIN_POS3D = _build_brain_positions()


def _compute_contour_radii(
    base_radius: float,
    osc_amps: np.ndarray,
    osc_phases: np.ndarray,
    mode: str,
    speed_norm: float,
    viability: float,
    whisker_contacts: np.ndarray,
) -> list[float]:
    angles = np.linspace(0.0, 2.0 * math.pi, N_CONTOUR_POINTS, endpoint=False)
    v_scale = 0.80 + 0.20 * min(1.4, max(0.25, viability))
    r = np.full(N_CONTOUR_POINTS, base_radius * v_scale, dtype=np.float64)
    n_modes = min(6, len(osc_amps), len(osc_phases))
    for m in range(1, n_modes + 1):
        amp_m = float(osc_amps[m - 1])
        ph_m = float(osc_phases[m - 1])
        coeff = 0.06 * base_radius * min(2.0, amp_m) / float(m)
        r += coeff * np.cos(m * angles - ph_m)
    if mode == "act" and speed_norm > 1e-6:
        protrude = 0.30 * base_radius * min(1.3, speed_norm)
        cos_d = np.cos(angles)
        r += protrude * np.maximum(0.0, cos_d) ** 2 - 0.10 * protrude * np.maximum(0.0, -cos_d)
    for k in range(min(N_WHISKERS, len(whisker_contacts))):
        wc = float(whisker_contacts[k])
        if wc > 0.25:
            ang_w = float(BODY_RAY_ANGLES[k])
            indent = 0.16 * base_radius * (wc - 0.25) * np.maximum(0.0, np.cos(angles - ang_w)) ** 4
            r -= indent
    r = np.clip(r, 0.45 * base_radius, 1.85 * base_radius)
    return [round(float(val), 4) for val in r]


def _node_from_osc(osc: dict[str, Any], const_set: set[int]) -> dict[str, Any]:
    oid = int(osc["id"])
    pulses = {
        "onset": _z0(osc.get("pulse_onset", 0.0), 3),
        "wc": _z0(osc.get("pulse_wc", 0.0), 3),
        "elig": _z0(osc.get("pulse_elig", 0.0), 3),
        "rollout": _z0(osc.get("pulse_rollout", 0.0), 3),
        "memory": _z0(osc.get("pulse_memory", 0.0), 3),
    }
    return {
        "id": oid,
        "pos3d": [_z0(v, 3) for v in osc["pos"]],
        "phase": _z0(osc.get("phase", 0.0), 3),
        "amp": _z0(osc.get("amp", 0.0), 3),
        "region": str(osc.get("module", "hidden")),
        "flash": _z0(_clamp01(max(float(v) for v in pulses.values())), 3),
        "pulses": pulses,
        "in_constellation": oid in const_set,
    }


def _omega_to_mode_str(omega: float) -> str:
    if omega > 0.1:
        return "+0.55"
    if omega < -0.1:
        return "-0.55"
    return "0"


class ObservatoryAdapter(abc.ABC):
    organism_id: str = "d428_grand_labyrinth_observatory"
    source_mode: str = "live"
    paused: bool = False
    speed: float = 1.0

    @abc.abstractmethod
    def step(self, n: int = 1) -> dict[str, Any]:
        raise NotImplementedError

    @abc.abstractmethod
    def get_observatory_frame(self) -> dict[str, Any]:
        raise NotImplementedError

    @abc.abstractmethod
    def apply_intervention(self, name: str, params: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError

    @abc.abstractmethod
    def get_health(self) -> dict[str, Any]:
        raise NotImplementedError


class D428ObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Stage 8 Clean Grand Labyrinth Observatory adapter."""

    def __init__(
        self,
        seed: int = DEFAULT_SEED,
        preset: str = DEFAULT_PRESET,
        starvation_enabled: bool = True,
        auto_respawn_keep_memory: bool = True,
    ) -> None:
        _require(0 <= int(seed) <= MAX_SEED, f"seed out of bounds: {seed}")
        _require(preset in MAZE_PRESETS, f"Unknown preset: {preset!r}")
        self.lock = threading.Lock()
        self.seed = int(seed)
        self.preset = str(preset)
        self.starvation_enabled = bool(starvation_enabled)
        self.auto_respawn_keep_memory = bool(auto_respawn_keep_memory)
        self.organism_id = "d428_grand_labyrinth_observatory"
        self.source_mode = "live"
        self.paused = False
        self.speed = 1.0
        self.view_floor: int | None = None

        self.life_number = 1
        self._life_start_step = 0
        self._life_start_goals = 0
        self.life_first_capture_step: int | None = None
        self.life1_capture_step: int | None = None
        self.life_history: list[dict[str, Any]] = []
        self._life_end_cooldown = 0
        self._life_end_reason: str | None = None

        self.byte_restart_count: int = 0
        self.byte_restart_payload_bytes: int = 0
        self.byte_restart_sha: str = ""
        self.byte_restart_roundtrip_err: float = 0.0
        self.last_restart_kind: str = "none"
        self._byte_restart_flash_ticks: int = 0

        self.goal_relocations_count: int = 0
        self._reloc_cycle_idx: int = 0
        self._last_reloc_old_xy: tuple[float, float] | None = None
        self._reloc_flash_ticks: int = 0
        self._tolman_flash_ticks: int = 0
        self._prev_gate_openings: int = 0
        self._gate_flash_ticks: int = 0
        self._regime_flash_ticks: int = 0
        self._prev_regime: int = 0
        self._prev_n_carved: int = 1
        self._floor_carve_flash_ticks: int = 0
        self._goal_flash_ticks: int = 0
        self._toxin_flash_ticks: int = 0
        self._nutrient_flash_ticks: int = 0
        self._switch_flash_ticks: int = 0
        self._last_switch_kind: str = ""
        self._prev_e_prod: float = 0.0
        self._last_e_prod: float = 0.0
        self._last_delta_neg_e: float = 0.0
        self._last_regime_sig_raw: np.ndarray = np.zeros(N_REGIME_DIM, dtype=np.complex128)
        self._last_regime_sig_raw[0] = 1.0 + 0.0j

        self._prev_world_pos: tuple[float, float] = (0.0, 0.0)
        self._last_vel: tuple[float, float] = (0.0, 0.0)
        self._last_wave_coh: float = 0.0
        self._last_wave_angle_world: float = 0.0
        self._last_feelers: list[dict[str, Any]] = []
        self._last_whisker_max: float = 0.0
        self._last_onset_pulse: float = 0.0
        self._birth_ref: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self._trail: list[list[float]] = []
        self._build_session()

    def _make_world_config(self, preset: str) -> D428WorldConfig:
        meta = PRESET_METADATA[preset]
        dish_r = float(meta["dish_radius"])
        if preset == "causal_quest_8x8":
            return D428WorldConfig(
                preset=preset,
                dish_radius=dish_r,
                initial_viability=2.20,
                act_thrust_cost=0.0032,
                sigma_odom=0.0038,
                sigma_gyro=0.009,
                regime_noise_std=0.38,
                regime_dropout_prob=0.16,
                regime_dropout_amp=0.12,
                starvation_enabled=self.starvation_enabled,
                permute_banks=True,
            )
        if preset == "grand_gauntlet_10x10":
            return D428WorldConfig(
                preset=preset,
                dish_radius=dish_r,
                initial_viability=2.20,
                act_thrust_cost=0.0028,
                sigma_odom=0.0085,
                sigma_gyro=0.020,
                starvation_enabled=self.starvation_enabled,
                permute_banks=True,
            )
        if preset == "full_stack_survival_8x8":
            return D428WorldConfig(
                preset=preset,
                dish_radius=dish_r,
                initial_viability=2.20,
                act_thrust_cost=0.0030,
                sigma_odom=0.0060,
                sigma_gyro=0.015,
                regime_noise_std=0.18,
                regime_dropout_prob=0.08,
                starvation_enabled=self.starvation_enabled,
                permute_banks=True,
            )
        return D428WorldConfig(
            preset=preset,
            dish_radius=dish_r,
            initial_viability=2.00,
            act_thrust_cost=0.0032,
            sigma_odom=0.0042,
            sigma_gyro=0.010,
            starvation_enabled=self.starvation_enabled,
            permute_banks=True,
        )

    def _make_org_config(self, preset: str) -> D428Config:
        cfg = D428Config()
        if preset == "full_stack_survival_8x8":
            cfg.capital_budget_sq = 0.08
            cfg.ep_lr = 38.0
            cfg.ep_budget_substeps = 14
        return cfg

    def _wall_signature(self) -> str:
        coords = [
            (
                round(float(w["x1"]), 4),
                round(float(w["y1"]), 4),
                round(float(w["x2"]), 4),
                round(float(w["y2"]), 4),
            )
            for w in self.world.walls
            if w.get("is_interior", True) and w.get("active", True)
        ]
        coords.sort()
        return hashlib.sha256(json.dumps(coords).encode("utf-8")).hexdigest()[:16]

    def _build_session(self) -> None:
        w_cfg = self._make_world_config(self.preset)
        o_cfg = self._make_org_config(self.preset)
        self.world = GrandLabyrinthWorld(self.seed, w_cfg)
        self.org = GrandLabyrinthOrganism(self.seed, o_cfg)
        if self.preset == "full_stack_survival_8x8":
            self.world.set_foraging_phase(0)
        self.view_floor = None
        self._birth_ref = (float(self.world.x), float(self.world.y), float(self.world.heading))
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._trail = [[_sf(self.world.x, 4), _sf(self.world.y, 4)]]
        self._last_vel = (0.0, 0.0)
        self._last_wave_coh = 0.0
        self._last_wave_angle_world = float(self.world.heading)
        self._last_whisker_max = 0.0
        self._last_onset_pulse = 0.0
        self.life_number = 1
        self._life_start_step = 0
        self._life_start_goals = 0
        self.life_first_capture_step = None
        self.life1_capture_step = None
        self.life_history = []
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self.byte_restart_count = 0
        self.byte_restart_payload_bytes = 0
        self.byte_restart_sha = ""
        self.byte_restart_roundtrip_err = 0.0
        self.last_restart_kind = "none"
        self._byte_restart_flash_ticks = 0
        self.goal_relocations_count = 0
        self._reloc_cycle_idx = 0
        self._last_reloc_old_xy = None
        self._reloc_flash_ticks = 0
        self._tolman_flash_ticks = 0
        self._prev_gate_openings = 0
        self._gate_flash_ticks = 0
        self._regime_flash_ticks = 0
        self._prev_regime = int(self.world.current_regime)
        self._prev_n_carved = int(self.org.n_carved)
        self._floor_carve_flash_ticks = 0
        self._goal_flash_ticks = 0
        self._toxin_flash_ticks = 0
        self._nutrient_flash_ticks = 0
        self._switch_flash_ticks = 0
        self._last_switch_kind = ""
        self._prev_e_prod = 0.0
        self._last_e_prod = 0.0
        self._last_delta_neg_e = 0.0
        self._last_regime_sig_raw = self.world._regime_bank[self.world.current_regime % MAX_FLOORS].copy()
        self._last_feelers = self._build_feelers()

    def _start_new_life_keep_memory(self, reason: str = "manual") -> None:
        life_steps = max(0, int(self.world.step_count) - self._life_start_step)
        life_goals = int(self.world.goal_captures) - self._life_start_goals
        self.life_history.append({
            "life": int(self.life_number),
            "reason": str(reason),
            "steps": int(life_steps),
            "goal_captures": int(life_goals),
            "first_capture_step": self.life_first_capture_step,
            "n_carved": int(self.org.n_carved),
        })
        if len(self.life_history) > 12:
            self.life_history = self.life_history[-12:]
        self.world.respawn_at_start(
            jitter_pos=0.014,
            jitter_ang=0.10,
            reset_entities=True,
            reset_viability=True,
            reset_regime=True,
        )
        self.org.begin_new_life(clear_fatigue=True)
        self.life_number += 1
        self._life_start_step = int(self.world.step_count)
        self._life_start_goals = int(self.world.goal_captures)
        self.life_first_capture_step = None
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._trail = [[_sf(self.world.x, 4), _sf(self.world.y, 4)]]
        self._last_vel = (0.0, 0.0)
        self._prev_regime = int(self.world.current_regime)
        self._last_regime_sig_raw = self.world._regime_bank[self.world.current_regime % MAX_FLOORS].copy()
        self.last_restart_kind = str(reason)
        self._last_feelers = self._build_feelers()

    def _kill_and_restart_from_bytes_unlocked(self) -> dict[str, Any]:
        """True R3 zero-pickle full-state byte kill-and-restart with exact 0.0 round-trip verification."""
        blob = self.org.serialize_to_bytes()
        sha_short = hashlib.sha256(blob).hexdigest()[:12]
        n_bytes = len(blob)

        old_cfg = copy.deepcopy(self.org.cfg)
        old_lyap_viol = int(self.org.lyapunov_violations)
        old_lyap_chk = int(self.org.lyapunov_substeps_checked)
        old_ep_unconv = int(self.org.ep_unconverged_count)
        old_ep_upd = int(self.org.ep_updates_count)
        old_surp_open = int(self.org.surprise_gate_openings)
        old_dep = int(self.org.local_wseq_depressions)
        old_cut = float(self.org.total_bond_cut_l1)
        old_grow = float(self.org.total_bond_grow_l1)
        old_portals_n = int(self.org.portals_learned_count)
        old_carved_n = int(self.org.floors_carved_count)

        reborn_seed = (self.seed + 7919 * (self.byte_restart_count + 1)) % MAX_SEED
        reborn = GrandLabyrinthOrganism.from_bytes(blob, seed=reborn_seed, config=old_cfg)
        rt_err = self.org.verify_byte_roundtrip_against(reborn)
        _require(rt_err == 0.0, f"R3 byte round-trip error nonzero: {rt_err}")

        reborn.lyapunov_violations = old_lyap_viol
        reborn.lyapunov_substeps_checked = old_lyap_chk
        reborn.ep_unconverged_count = old_ep_unconv
        reborn.ep_updates_count = old_ep_upd
        reborn.surprise_gate_openings = old_surp_open
        reborn.local_wseq_depressions = old_dep
        reborn.total_bond_cut_l1 = old_cut
        reborn.total_bond_grow_l1 = old_grow
        reborn.portals_learned_count = old_portals_n
        reborn.floors_carved_count = old_carved_n
        self.org = reborn

        self.byte_restart_count += 1
        self.byte_restart_payload_bytes = int(n_bytes)
        self.byte_restart_sha = sha_short
        self.byte_restart_roundtrip_err = float(rt_err)
        self._byte_restart_flash_ticks = 45
        self._start_new_life_keep_memory(reason="kill_restart_bytes")
        return {
            "byte_restart_payload_bytes": int(n_bytes),
            "byte_restart_count": int(self.byte_restart_count),
            "byte_restart_sha": sha_short,
            "roundtrip_err": float(rt_err),
        }

    def _relocate_goal_unlocked(self) -> dict[str, Any]:
        """Trigger the native Stage 8 goal relocation / Tolman shift / bank shift for the active preset."""
        old_x, old_y = 0.0, 0.0
        for e in self.world.entities:
            if e["kind"] == "goal" and e.get("active", True):
                old_x, old_y = float(e["x"]), float(e["y"])
                break

        self._reloc_cycle_idx += 1
        moved = False
        if self.preset == "rat_labyrinth_8x8":
            moved = bool(self.world.relocate_goal_phase2())
        elif self.preset == "branching_deadend_8x8":
            moved = bool(self.world.set_branch_goal_index(self._reloc_cycle_idx))
        elif self.preset == "tolman_rewiring_8x8":
            if not self.world.tolman_rewired:
                moved = bool(self.world.apply_tolman_rewiring())
                self._tolman_flash_ticks = 50
            else:
                # Toggle Tolman walls back or relocate goal cleanly
                moved = self._relocate_goal_to_farthest_open_cell(old_x, old_y)
        elif self.preset == "full_stack_survival_8x8":
            self.world.set_foraging_phase(self._reloc_cycle_idx % 3)
            moved = True
        else:
            if len(self.world._reloc_targets_local) >= 2:
                u, v = self.world._reloc_targets_local[self._reloc_cycle_idx % len(self.world._reloc_targets_local)]
                nx, ny = _rot_pt(u, v, float(self.world.cfg.rotation_rad))
                self._move_goal_unlocked(nx, ny)
                moved = True
            else:
                moved = self._relocate_goal_to_farthest_open_cell(old_x, old_y)

        if moved:
            self._last_reloc_old_xy = (old_x, old_y)
            self._reloc_flash_ticks = 45
            self.goal_relocations_count += 1

        new_x, new_y = old_x, old_y
        for e in self.world.entities:
            if e["kind"] == "goal" and e.get("active", True):
                new_x, new_y = float(e["x"]), float(e["y"])
                break
        return {
            "moved": bool(moved),
            "old_xy": [_sf(old_x, 4), _sf(old_y, 4)],
            "new_xy": [_sf(new_x, 4), _sf(new_y, 4)],
            "relocations_count": int(self.goal_relocations_count),
            "tolman_rewired": bool(self.world.tolman_rewired),
        }

    def _relocate_goal_to_farthest_open_cell(self, old_x: float, old_y: float) -> bool:
        n_cells = int(self.world.maze_grid_n)
        half = float(self.world.maze_half)
        cell_w = float(self.world.maze_cell_w)
        ang = float(self.world.cfg.rotation_rad)
        best_pt: tuple[float, float] | None = None
        best_d = -1.0
        for ci in range(n_cells):
            for cj in range(n_cells):
                cu = -half + (float(ci) + 0.5) * cell_w
                cv = -half + (float(cj) + 0.5) * cell_w
                wx, wy = _rot_pt(cu, cv, ang)
                d_old = math.hypot(wx - old_x, wy - old_y)
                if d_old < 0.40:
                    continue
                clear = True
                for wi in range(self.world._active_wall_arr.shape[0]):
                    dw, _, _ = _nb_point_to_segment(
                        wx, wy,
                        float(self.world._active_wall_arr[wi, 0]),
                        float(self.world._active_wall_arr[wi, 1]),
                        float(self.world._active_wall_arr[wi, 2]),
                        float(self.world._active_wall_arr[wi, 3]),
                    )
                    if dw < 0.045:
                        clear = False
                        break
                if clear and d_old > best_d:
                    best_d = d_old
                    best_pt = (wx, wy)
        if best_pt is not None:
            self._move_goal_unlocked(best_pt[0], best_pt[1])
            return True
        return False

    def _re_equilibrate_product_wave_unlocked(self, n_sweeps: int = 36) -> None:
        v_banks = self.org.read_learned_bank_valences()
        self.org._build_effective_gamma(v_banks)
        m = int(self.org.active_floor)
        has_wp = bool(self.org.cfg.w_seq_capital_mode != "off" and self.org._seq_waypoint_xy is not None)
        wp_x = float(self.org._seq_waypoint_xy[0]) if has_wp else 0.0
        wp_y = float(self.org._seq_waypoint_xy[1]) if has_wp else 0.0
        pos_src, p_flux = _nb_assemble_fields_d428(
            self.org._source_all, self.org._kappa_slow_all, self.org._kappa_fast_act,
            self.org._source_hab, self.org._kappa_hab,
            self.org._source_cur, self.org._kappa_cur,
            self.org._eff_repel_buf,
            self.org.M_bank, self.org.mem_res, self.org.fatigue, self.org.exposure,
            self.org.phi, self.org.psi_slow, self.org._eff_gamma_buf, v_banks,
            int(self.org.n_carved), m,
            float(self.org.cfg.fatigue_satiety_rate),
            float(self.org.cfg.curiosity_source_gain),
            float(self.org.cfg.wave_kappa_slow),
            float(self.org.cfg.wave_kappa_fast),
            float(self.org.cfg.wave_kappa_h),
            float(self.org.cfg.wave_kappa_tox),
            float(self.org.cfg.fatigue_beta_grad),
            has_wp, wp_x, wp_y, float(self.org.cfg.w_seq_waypoint_gain),
            self.org.L, self.org._grid_x, self.org._grid_y,
        )
        self.org.psi_slow.fill(0.0)
        self.org.psi_fast.fill(0.0)
        _, rel_res, viol_slow, e_end = _nb_sor_product_graph(
            self.org.psi_slow, self.org.gx, self.org.gy, self.org._eff_gamma_buf,
            float(self.org.cfg.wave_diff_D), self.org._kappa_slow_all, self.org._source_all,
            int(self.org.n_carved), float(self.org.cfg.sor_omega_slow), int(n_sweeps), True,
        )
        viol_fast = 0
        if pos_src > 1e-9:
            viol_fast, _ = _nb_sor_single_floor(
                self.org.psi_fast, self.org.gx[m], self.org.gy[m],
                float(self.org.cfg.wave_diff_D), self.org._kappa_fast_act, self.org._source_all[m],
                float(self.org.cfg.sor_omega_fast), max(4, n_sweeps // 2), True,
            )
        self.org.psi_eff = self.org.psi_fast + self.org.psi_slow[m]
        K = int(self.org.n_carved)
        flux_fresh = 0.0
        if K > 1:
            for sp in range(K):
                if sp != m:
                    diff = np.maximum(0.0, self.org.psi_slow[sp] - self.org.psi_slow[m])
                    flux_fresh += float(np.sum(self.org._eff_gamma_buf[m, sp] * diff))
        self.org.last_portal_flux_in = float(flux_fresh if flux_fresh > 0.0 else p_flux)
        self.org.total_pde_substeps += int(n_sweeps)
        self.org.lyapunov_violations += int(viol_slow + viol_fast)
        self.org.lyapunov_substeps_checked += int(n_sweeps)
        self.org.last_wave_rel_res = float(rel_res)
        self._last_e_prod = float(e_end)
        self._prev_e_prod = float(e_end)
        self._last_delta_neg_e = 0.0
        self._last_feelers = self._build_feelers()

    def _build_feelers(self) -> list[dict[str, Any]]:
        m = int(self.org.active_floor)
        v_banks = self.org.read_learned_bank_valences()
        tox_field = np.zeros((self.org.G, self.org.G), dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            if vb < -0.004:
                mag_neg = min(1.0, abs(vb) / 0.045)
                tox_field = np.maximum(tox_field, mag_neg * self.org.M_bank[m, b])
        eff_repel = float(self.org.cfg.fatigue_beta_grad) * self.org.fatigue[m] + 1.85 * tox_field

        use_val = float(np.max(self.org.psi_eff)) > 1e-8
        nav_field = self.org.psi_eff if use_val else self.org.psi_cur
        beta_r = 0.60 if use_val else 1.0
        eps_log = float(self.org.cfg.grad_eps_log)

        ang_align = float(self.world.heading) - float(self.org.theta_hat)
        ca = math.cos(ang_align)
        sa = math.sin(ang_align)
        wx0, wy0 = float(self.world.x), float(self.world.y)

        feelers: list[dict[str, Any]] = []
        primary_coh = 0.0
        for f_idx, bias_ang in enumerate((0.0, +0.26, -0.26)):
            sx = float(self.org.x_hat)
            sy = float(self.org.y_hat)
            pts: list[list[float]] = []
            n_pts = 10 if f_idx == 0 else 6
            step_len = 0.048
            for s_k in range(n_pts):
                gx_w, gy_w = _nb_bond_weighted_grad(
                    nav_field, eff_repel, self.org.gx[m], self.org.gy[m],
                    beta_r, sx, sy, self.org.L, eps_log,
                )
                g_mag = math.hypot(gx_w, gy_w)
                if s_k == 0 and f_idx == 0:
                    primary_coh = min(1.0, math.tanh(1.15 * g_mag))
                    if g_mag > 1e-8:
                        self._last_wave_angle_world = _wrap_angle(math.atan2(gy_w, gx_w) + ang_align)
                if g_mag > 1e-9:
                    ux, uy = gx_w / g_mag, gy_w / g_mag
                else:
                    ux, uy = math.cos(self.org.theta_hat), math.sin(self.org.theta_hat)
                if bias_ang != 0.0:
                    cb = math.cos(bias_ang)
                    sb = math.sin(bias_ang)
                    ux, uy = ux * cb - uy * sb, ux * sb + uy * cb
                sx = max(-self.org.L + 0.05, min(self.org.L - 0.05, sx + step_len * ux))
                sy = max(-self.org.L + 0.05, min(self.org.L - 0.05, sy + step_len * uy))
                dsx = sx - float(self.org.x_hat)
                dsy = sy - float(self.org.y_hat)
                px = wx0 + dsx * ca - dsy * sa
                py = wy0 + dsx * sa + dsy * ca
                if math.hypot(px, py) > float(self.world.cfg.dish_radius) - 0.02:
                    break
                pts.append([_sf(px, 4), _sf(py, 4)])
            feelers.append({
                "id": f_idx,
                "selected": (f_idx == 0),
                "energy": _sf(-primary_coh if f_idx == 0 else -0.4 * primary_coh, 3),
                "points": pts,
            })
        self._last_wave_coh = float(primary_coh)
        return feelers

    def _extract_learned_portals(self) -> list[dict[str, Any]]:
        K = int(self.org.n_carved)
        if K <= 1:
            return []
        bx, by, bhd = self._birth_ref
        portals: list[dict[str, Any]] = []
        for s1 in range(K):
            for s2 in range(s1 + 1, K):
                raw_g = self.org.gamma_portal[s1, s2]
                g_max = float(np.max(raw_g))
                if g_max <= 0.05:
                    continue
                eff_g = self.org._eff_gamma_buf[s1, s2]
                eff_max = float(np.max(eff_g))
                w_mask = raw_g > (0.25 * g_max)
                w_sum = float(np.sum(raw_g[w_mask]))
                if w_sum > 1e-12:
                    sx = float(np.sum(self.org._grid_x[w_mask] * raw_g[w_mask])) / w_sum
                    sy = float(np.sum(self.org._grid_y[w_mask] * raw_g[w_mask])) / w_sum
                else:
                    idx = int(np.argmax(raw_g))
                    ci, cj = divmod(idx, self.org.G)
                    sx = float(self.org._grid_x[ci, 0])
                    sy = float(self.org._grid_y[0, cj])
                wx, wy = _subj_to_world(sx, sy, bx, by, bhd)
                flux_down = float(np.sum(eff_g * (self.org.psi_slow[s2] - self.org.psi_slow[s1])))
                portals.append({
                    "s_from": int(s1),
                    "s_to": int(s2),
                    "label": f"F{s1}↔F{s2}",
                    "x": _sf(wx, 4),
                    "y": _sf(wy, 4),
                    "gamma_max": _sf(g_max, 3),
                    "eff_gamma_max": _sf(eff_max, 3),
                    "active": bool(eff_max > 0.05),
                    "flux_down": _sf(flux_down, 4),
                })
        return portals

    def _compute_subjective_map(self, learned_portals: list[dict[str, Any]]) -> dict[str, Any]:
        """Compute full 88x88 physics stats and 2x2 max-pooled 44x44 visual overlay cells (< 8 MiB replay safe)."""
        active_fl = int(self.org.active_floor)
        K = int(self.org.n_carved)
        req_fl = active_fl if self.view_floor is None else int(self.view_floor)
        df = max(0, min(MAX_FLOORS - 1, req_fl))
        is_carved = df < K
        G = int(self.org.G)
        vis_stride = 2 if G >= 80 else 1
        G_vis = G // vis_stride

        wall_scars = np.zeros((G, G), dtype=np.float64)
        psi_norm = np.zeros((G, G), dtype=np.float64)
        m_pos = np.zeros((G, G), dtype=np.float64)
        m_neg = np.zeros((G, G), dtype=np.float64)
        surp_dep = np.zeros((G, G), dtype=np.float64)
        portal_g = np.zeros((G, G), dtype=np.float64)
        showing_value_wave = False

        if is_carved:
            dx_dep = 1.0 - self.org.gx[df]
            dy_dep = 1.0 - self.org.gy[df]
            wall_scars[:-1, :] = np.maximum(wall_scars[:-1, :], dx_dep)
            wall_scars[1:, :] = np.maximum(wall_scars[1:, :], dx_dep)
            wall_scars[:, :-1] = np.maximum(wall_scars[:, :-1], dy_dep)
            wall_scars[:, 1:] = np.maximum(wall_scars[:, 1:], dy_dep)

            psi_floor = self.org.psi_eff if df == active_fl else self.org.psi_slow[df]
            global_psi_max = max(
                float(np.max(self.org.psi_slow[:K])) if K > 0 else 0.0,
                float(np.max(self.org.psi_eff)),
            )
            floor_psi_max = float(np.max(psi_floor))
            if global_psi_max > 1e-7:
                showing_value_wave = True
                if floor_psi_max > 1e-13:
                    lo_log = math.log(max(1e-14, global_psi_max * 1e-7))
                    hi_log = math.log(global_psi_max + 1e-14)
                    psi_norm = np.clip(
                        (np.log(psi_floor + 1e-15) - lo_log) / max(1e-6, hi_log - lo_log),
                        0.0,
                        1.0,
                    )
            else:
                res_cur = self.org.phi * self.org.psi_cur
                rmax = float(np.max(res_cur))
                if rmax > 1e-24:
                    psi_norm = np.clip(
                        (np.log(res_cur + 1e-28) - math.log(rmax * 1e-4 + 1e-28)) / (math.log(1e4) + 1e-9),
                        0.0,
                        1.0,
                    )

            if K > 1:
                for sp in range(K):
                    if sp != df:
                        eff_p = self.org._eff_gamma_buf[df, sp]
                        raw_p = self.org.gamma_portal[df, sp]
                        p_vis = np.maximum(
                            eff_p / max(0.25, float(self.org.cfg.gamma_portal_max)),
                            0.35 * raw_p / max(0.25, float(self.org.cfg.gamma_portal_max)),
                        )
                        portal_g = np.maximum(portal_g, np.clip(p_vis, 0.0, 1.0))

            v_banks = self.org.read_learned_bank_valences()
            for b in range(N_CHEM_BANKS):
                vb = float(v_banks[b])
                if vb > 0.004:
                    w_p = min(1.0, vb / 0.045)
                    eff_pos = w_p * self.org.M_bank[df, b] * self.org.mem_res[df, b]
                    m_pos = np.maximum(m_pos, eff_pos)
                    dep_patch = np.where(
                        self.org.M_bank[df, b] > 0.14,
                        np.maximum(
                            (1.0 - self.org.mem_res[df, b]) * self.org.M_bank[df, b],
                            np.minimum(1.0, self.org.food_surp[df, b] / 0.90),
                        ),
                        0.0,
                    )
                    surp_dep = np.maximum(surp_dep, dep_patch)
                elif vb < -0.004:
                    w_n = min(1.0, abs(vb) / 0.045)
                    m_neg = np.maximum(m_neg, w_n * self.org.M_bank[df, b])

        # Exact 88x88 scar count
        n_scar_88 = int(np.sum(wall_scars >= 0.16))

        def _pool2d(arr: np.ndarray) -> np.ndarray:
            if vis_stride == 1:
                return arr
            trimmed = arr[: G_vis * vis_stride, : G_vis * vis_stride]
            return trimmed.reshape(G_vis, vis_stride, G_vis, vis_stride).max(axis=(1, 3))

        ws_p = _pool2d(wall_scars)
        ps_p = _pool2d(psi_norm)
        mp_p = _pool2d(m_pos)
        mn_p = _pool2d(m_neg)
        sd_p = _pool2d(surp_dep)
        pg_p = _pool2d(portal_g)

        bx, by, bhd = self._birth_ref
        est_x, est_y = _subj_to_world(float(self.org.x_hat), float(self.org.y_hat), bx, by, bhd)
        est_hd = _wrap_angle(bhd + float(self.org.theta_hat))
        pose_err = math.hypot(est_x - float(self.world.x), est_y - float(self.world.y))
        hd_err = abs(_wrap_angle(est_hd - float(self.world.heading)))

        cb_ang = math.cos(bhd)
        sb_ang = math.sin(bhd)
        L = float(self.org.L)
        dx_vis = (2.0 * L) / float(G_vis)
        r_lim = float(self.world.maze_half) * 1.48
        cells: list[list[int | float]] = []
        n_pos = 0
        n_neg = 0
        n_dep = 0
        n_portal_cells = 0
        psi_thr = 0.24 if showing_value_wave else 0.56
        for i in range(G_vis):
            sx = -L + (float(i) + 0.5) * dx_vis
            for j in range(G_vis):
                sy = -L + (float(j) + 0.5) * dx_vis
                wx = bx + sx * cb_ang - sy * sb_ang
                wy = by + sx * sb_ang + sy * cb_ang
                if wx * wx + wy * wy > r_lim * r_lim:
                    continue
                ws = float(ws_p[i, j])
                ps = float(ps_p[i, j])
                mp = float(mp_p[i, j])
                mn = float(mn_p[i, j])
                sd = float(sd_p[i, j])
                pg = float(pg_p[i, j])
                ws_q = 0 if ws < 0.24 else round(ws, 2)
                ps_q = 0 if ps < psi_thr else round(ps, 2)
                mp_q = 0 if mp < 0.14 else round(mp, 2)
                mn_q = 0 if mn < 0.14 else round(mn, 2)
                sd_q = 0 if sd < 0.18 else round(sd, 2)
                pg_q = 0 if pg < 0.14 else round(pg, 2)
                if mp_q != 0:
                    n_pos += 1
                if mn_q != 0:
                    n_neg += 1
                if sd_q != 0:
                    n_dep += 1
                if pg_q != 0:
                    n_portal_cells += 1
                if ws_q != 0 or ps_q != 0 or mp_q != 0 or mn_q != 0 or sd_q != 0 or pg_q != 0:
                    cells.append([i, j, ws_q, ps_q, mp_q, mn_q, sd_q, pg_q])

        mean_open = 0.5 * (float(np.mean(self.org.gx[df])) + float(np.mean(self.org.gy[df]))) if is_carved else 1.0
        return {
            "grid_n": G_vis,
            "engine_grid_n": G,
            "map_half_extent": _sf(L, 4),
            "birth_x": _sf(bx, 4),
            "birth_y": _sf(by, 4),
            "birth_heading": _sf(bhd, 4),
            "active_floor": active_fl,
            "display_floor": df,
            "view_floor_mode": "auto" if self.view_floor is None else f"F{df}",
            "display_floor_carved": bool(is_carved),
            "n_carved": K,
            "max_floors": int(self.org.cfg.max_floors_allowed),
            "showing_value_wave": bool(showing_value_wave),
            "est_x": _sf(est_x, 4),
            "est_y": _sf(est_y, 4),
            "est_hd": _sf(est_hd, 4),
            "est_x_subj": _sf(float(self.org.x_hat), 4),
            "est_y_subj": _sf(float(self.org.y_hat), 4),
            "est_hd_subj": _sf(float(self.org.theta_hat), 4),
            "slam_pose_err": _sf(pose_err, 4),
            "slam_hd_err": _sf(hd_err, 4),
            "mean_bond_open": _sf(mean_open, 4),
            "n_scar_cells": int(n_scar_88),
            "n_pos_cells": int(n_pos),
            "n_neg_cells": int(n_neg),
            "n_dep_cells": int(n_dep),
            "n_portal_cells": int(n_portal_cells),
            "learned_portals": learned_portals,
            "cells": cells,
        }

    def _compute_narrator(
        self,
        world_state: dict[str, Any],
        org_tel: dict[str, Any],
        in_wall_contact: bool,
        sm_grad_mag: float,
        psi_peak: float,
    ) -> dict[str, str]:
        """Plain-English narrator text + human-readable mode badge from read-only narrator hooks."""
        heading_dir = _compass_dir(float(self.world.heading))
        quest_stage = str(world_state.get("quest_stage", "init"))
        preset = str(world_state.get("preset", self.preset))
        active_fl = int(org_tel.get("active_floor", 0))
        grid_n = int(world_state.get("maze_grid_n", 8))
        viab = float(world_state.get("viability", self.world.viability))
        chiral_cur = float(org_tel.get("chiral_current", 0.0))

        # Floor badge label (human-readable)
        if preset == "causal_quest_8x8":
            floor_names = {0: "Base", 1: "Door A Open", 2: "Vault Open"}
            floor_badge = f"Floor {active_fl} · {floor_names.get(active_fl, f'Regime {active_fl}')}"
        elif preset == "full_stack_survival_8x8":
            floor_names = {0: "Foraging", 1: "Vault Open"}
            floor_badge = f"Floor {active_fl} · {floor_names.get(active_fl, f'Regime {active_fl}')}"
        else:
            floor_badge = f"Floor {active_fl} · {'Base' if active_fl == 0 else f'Sheet {active_fl}'}"

        if bool(world_state.get("starved", False)):
            return {
                "mode_badge": "Starved",
                "mode_tone": "danger",
                "headline": "Energy depleted — preparing memory-preserving respawn.",
                "floor_badge": floor_badge,
            }

        if self._byte_restart_flash_ticks > 0 and self.byte_restart_payload_bytes > 0:
            kb = round(self.byte_restart_payload_bytes / 1024.0)
            return {
                "mode_badge": "Rerouting",
                "mode_tone": "violet",
                "headline": f"Respawned from {kb} KB memory snapshot (0.0 diff) — resuming goal pursuit.",
                "floor_badge": floor_badge,
            }

        if self._goal_flash_ticks > 0:
            return {
                "mode_badge": "Goal Lock",
                "mode_tone": "gold",
                "headline": f"Goal reached! Energy restored to {viab:.2f} — consolidating labyrinth map.",
                "floor_badge": floor_badge,
            }

        if self._switch_flash_ticks > 0:
            if self._last_switch_kind == "switch_a":
                return {
                    "mode_badge": "Quest Unlocking",
                    "mode_tone": "cyan",
                    "headline": "Switch A triggered → Door A unlocked! Searching for Switch B.",
                    "floor_badge": floor_badge,
                }
            if self._last_switch_kind == "switch_b":
                return {
                    "mode_badge": "Quest Unlocking",
                    "mode_tone": "gold",
                    "headline": "Switch B triggered → Vault unlocked! Heading toward the hidden Vault.",
                    "floor_badge": floor_badge,
                }

        if self._tolman_flash_ticks > 0:
            return {
                "mode_badge": "Rerouting",
                "mode_tone": "amber",
                "headline": "Corridor sealed! Rerouting via live 88×88 conductance map.",
                "floor_badge": floor_badge,
            }

        if self._reloc_flash_ticks > 0:
            return {
                "mode_badge": "Rerouting",
                "mode_tone": "amber",
                "headline": "Goal relocated — adapting memory and searching for the new target.",
                "floor_badge": floor_badge,
            }

        if self._gate_flash_ticks > 0:
            return {
                "mode_badge": "Rerouting",
                "mode_tone": "amber",
                "headline": "Expected goal missing! Clearing stale memory and searching fresh corridors.",
                "floor_badge": floor_badge,
            }

        if self._toxin_flash_ticks > 0:
            return {
                "mode_badge": "Avoiding Toxin",
                "mode_tone": "danger",
                "headline": "Toxin hazard encountered! Recoiling and marking corridor to avoid.",
                "floor_badge": floor_badge,
            }

        if self._floor_carve_flash_ticks > 0:
            return {
                "mode_badge": "Quest Unlocking",
                "mode_tone": "cyan",
                "headline": f"World shifted — carved Floor {active_fl} and linked inter-floor portal.",
                "floor_badge": floor_badge,
            }

        if self._nutrient_flash_ticks > 0:
            return {
                "mode_badge": "Goal Lock",
                "mode_tone": "emerald",
                "headline": f"Nutrient absorbed (+energy to {viab:.2f}) — updating chemical preferences.",
                "floor_badge": floor_badge,
            }

        # Check active toxin scent repulsion
        v_banks = self.org.read_learned_bank_valences()
        tox_near = False
        goal_near = False
        for b in range(N_CHEM_BANKS):
            sm = float(self.org._last_scents_max[b])
            if sm > 0.25 and float(v_banks[b]) < -0.004:
                tox_near = True
            if sm > 0.22 and float(v_banks[b]) > 0.004:
                goal_near = True

        if tox_near:
            return {
                "mode_badge": "Avoiding Toxin",
                "mode_tone": "danger",
                "headline": f"Sensing toxin hazard nearby — steering away along {heading_dir} passage.",
                "floor_badge": floor_badge,
            }

        if goal_near or (psi_peak > 0.08 and self._last_wave_coh > 0.35):
            if preset == "causal_quest_8x8" and quest_stage == "vault_open":
                return {
                    "mode_badge": "Goal Lock",
                    "mode_tone": "gold",
                    "headline": f"Vault unlocked — following 88×88 conductance wave through {heading_dir} corridor.",
                    "floor_badge": floor_badge,
                }
            return {
                "mode_badge": "Goal Lock",
                "mode_tone": "gold",
                "headline": f"Goal signal locked — navigating {heading_dir} passage via 88×88 conductance wave.",
                "floor_badge": floor_badge,
            }

        if preset == "causal_quest_8x8" and quest_stage == "door_a_open":
            return {
                "mode_badge": "Quest Unlocking",
                "mode_tone": "cyan",
                "headline": f"Door A unlocked — exploring {heading_dir} corridors in search of Switch B.",
                "floor_badge": floor_badge,
            }

        if preset == "causal_quest_8x8" and quest_stage == "vault_open":
            return {
                "mode_badge": "Quest Unlocking",
                "mode_tone": "gold",
                "headline": f"Door B & Vault open — navigating {heading_dir} branch to claim the Vault.",
                "floor_badge": floor_badge,
            }

        if in_wall_contact and abs(chiral_cur) > 0.04:
            hand = "left-wall" if chiral_cur > 0.0 else "right-wall"
            return {
                "mode_badge": "Following Wall",
                "mode_tone": "cyan",
                "headline": f"Following {heading_dir} corridor ({hand} Hall drift) — mapping walls with whiskers.",
                "floor_badge": floor_badge,
            }

        if sm_grad_mag > 0.14 and self.org.cfg.sm_directional_grad_enabled:
            return {
                "mode_badge": "Exploring",
                "mode_tone": "emerald",
                "headline": f"Exploring deep {heading_dir} branch — following fresh novelty gradient.",
                "floor_badge": floor_badge,
            }

        if bool(world_state.get("tolman_rewired", False)):
            return {
                "mode_badge": "Rerouting",
                "mode_tone": "amber",
                "headline": f"Navigating shifted Tolman maze — updating {heading_dir} detour on 88×88 map.",
                "floor_badge": floor_badge,
            }

        return {
            "mode_badge": "Exploring",
            "mode_tone": "emerald",
            "headline": f"Exploring {grid_n}×{grid_n} labyrinth ({heading_dir} corridor) — building zero-GPS spatial map.",
            "floor_badge": floor_badge,
        }

    def _compute_physics_summary(
        self,
        subjective_map: dict[str, Any],
        learned_portals: list[dict[str, Any]],
    ) -> dict[str, Any]:
        K = int(self.org.n_carved)
        m = int(self.org.active_floor)
        # Prevent pre-tick-1 read-only snapshots from prematurely locking C_0 = 0.0
        # before Tick 1 runs `org.step(obs)` (matching `d428_tasks.py`'s Tick-1 C_0 anchor).
        preserve_uninit_c0 = bool(int(self.org.step_count) == 0 and not bool(self.org._thermo_c0_initialized))
        saved_c0 = float(self.org.initial_coherence_capital_nats)
        saved_ord = float(self.org.last_coherence_order)
        saved_cap = float(self.org.last_coherence_capital_nats)
        saved_margin = float(self.org.last_thermo_margin_nats)
        org_tel = self.org.get_narrator_telemetry()
        if preserve_uninit_c0:
            self.org._thermo_c0_initialized = False
            self.org.initial_coherence_capital_nats = saved_c0
            self.org.last_coherence_order = saved_ord
            self.org.last_coherence_capital_nats = saved_cap
            self.org.last_thermo_margin_nats = saved_margin

        floors_info: list[dict[str, Any]] = []
        for s in range(MAX_FLOORS):
            carved = s < K
            psi_max_s = float(np.max(self.org.psi_slow[s])) if carved else 0.0
            scars_s = int(np.sum((1.0 - self.org.gx[s]) > 0.16) + np.sum((1.0 - self.org.gy[s]) > 0.16)) if carved else 0
            w_fro_s = float(np.linalg.norm(self.org.W_seq[s])) if carved else 0.0
            floors_info.append({
                "floor": int(s),
                "carved": bool(carved),
                "active": bool(s == m),
                "psi_max": _sf(psi_max_s, 4),
                "scars": int(scars_s),
                "w_seq_fro": _sf(w_fro_s, 4),
            })

        rsig_raw = self._last_regime_sig_raw
        z_reg = self.org.z_reg
        active_portals = [p for p in learned_portals if p["active"]]
        total_portal_flux = sum(float(p["flux_down"]) for p in active_portals)

        multifloor = {
            "n_carved": K,
            "max_floors": int(self.org.cfg.max_floors_allowed),
            "active_floor": m,
            "world_regime": int(self.world.current_regime),
            "display_floor": int(subjective_map["display_floor"]),
            "view_floor_mode": str(subjective_map["view_floor_mode"]),
            "portal_coupling_mode": str(self.org.cfg.portal_coupling_mode),
            "resonator_alpha": _sf(float(self.org.cfg.regime_resonator_alpha), 2),
            "resonator_mode": "phase_lock_018" if float(self.org.cfg.regime_resonator_alpha) < 0.50 else "unfiltered_100",
            "resonator_coherence": _sf(float(np.linalg.norm(z_reg)), 3),
            "raw_regime_norm": _sf(float(np.linalg.norm(rsig_raw)), 3),
            "regime_noise_std": _sf(float(self.world.cfg.regime_noise_std), 2),
            "portals_learned_count": int(self.org.portals_learned_count),
            "n_distinct_portals": len(learned_portals),
            "n_active_portals": len(active_portals),
            "portal_flux_in": _sf(float(self.org.last_portal_flux_in), 4),
            "portal_flux_down_total": _sf(float(total_portal_flux), 4),
            "trigger_activations": int(self.world.trigger_activations),
            "quest_stage": str(self.world.quest_stage),
            "regime_flashed": bool(self._regime_flash_ticks > 0),
            "carve_flashed": bool(self._floor_carve_flash_ticks > 0),
            "floors": floors_info,
            "portals": learned_portals,
        }

        w_fros = [float(f["w_seq_fro"]) for f in floors_info[:4]]
        w_tot_fro = float(np.linalg.norm(self.org.W_seq[:K]))
        w_cap_fro = math.sqrt(float(self.org.cfg.w_seq_capital_sq))
        w_pool_fill = min(1.0, (float(np.linalg.norm(self.org.W_seq[m])) ** 2) / max(1e-9, float(self.org.cfg.w_seq_capital_sq)))
        wp_world: list[float] | None = None
        if self.org._seq_waypoint_xy is not None and self.org._seq_waypoint_ttl > 0:
            bx, by, bhd = self._birth_ref
            wx, wy = _subj_to_world(float(self.org._seq_waypoint_xy[0]), float(self.org._seq_waypoint_xy[1]), bx, by, bhd)
            wp_world = [_sf(wx, 4), _sf(wy, 4)]

        w_seq = {
            "capital_mode": str(self.org.cfg.w_seq_capital_mode),
            "enabled": bool(self.org.cfg.w_seq_capital_mode != "off"),
            "floor_fros": [_sf(v, 4) for v in w_fros],
            "total_fro": _sf(w_tot_fro, 4),
            "cap_fro": _sf(w_cap_fro, 3),
            "pool_fill_ratio": _sf(w_pool_fill, 4),
            "pruning_events": int(self.org.w_seq_pruning_events),
            "lambda_sum": _sf(float(self.org.w_seq_lambda_sum), 4),
            "updates_count": int(self.org.w_seq_updates_count),
            "local_depressions": int(self.org.local_wseq_depressions),
            "hill_g_nov": _sf(float(self.org.last_hill_g_nov), 4),
            "snr_suppressions": int(self.org.snr_habit_suppressions),
            "active_waypoint": wp_world,
            "waypoint_ttl": int(self.org._seq_waypoint_ttl),
            "waypoint_conf": _sf(float(self.org._seq_waypoint_conf), 3),
        }

        sm_err = self.org.sm_logdet_telescoping_error()
        gx_e, gy_e = self.org.last_sm_grad_ego
        hd_w = float(self.world.heading)
        ch_w, sh_w = math.cos(hd_w), math.sin(hd_w)
        sm_gx_w = gx_e * ch_w - gy_e * sh_w
        sm_gy_w = gx_e * sh_w + gy_e * ch_w
        ray_gains = [float(v) for v in self.org.last_sm_ray_gains]
        directional_novelty = {
            "enabled": bool(self.org.cfg.sm_directional_grad_enabled),
            "mode": "directional_sm" if self.org.cfg.sm_directional_grad_enabled else "isotropic_only",
            "last_info_gain": _sf(float(self.org.last_info_gain), 4),
            "total_info_gain": _sf(float(self.org.sm_total_info_gain), 4),
            "sm_logdet_err": float(f"{sm_err:.2e}"),
            "ray_gains": [_sf(v, 4) for v in ray_gains],
            "grad_ego": [_sf(gx_e, 4), _sf(gy_e, 4)],
            "grad_world": [_sf(sm_gx_w, 4), _sf(sm_gy_w, 4)],
            "grad_mag": _sf(math.hypot(gx_e, gy_e), 4),
            "dir_engaged_ticks": int(self.org.sm_dir_engaged_ticks),
            "dir_eligible_ticks": int(self.org.sm_dir_eligible_ticks),
        }

        w_dists = np.asarray(self.world._whisker_dists, dtype=np.float64)
        in_wall_contact = bool(float(np.min(w_dists)) < float(self.org.cfg.chiral_contact_gate_dist))
        cp = self.org.chiral_p
        chiral_ring = {
            "omega_flux": _sf(float(self.org.cfg.chiral_omega_flux), 3),
            "omega_mode": _omega_to_mode_str(float(self.org.cfg.chiral_omega_flux)),
            "in_wall_contact": bool(in_wall_contact),
            "i_chiral": _sf(float(self.org.last_chiral_current), 4),
            "alpha_hall": _sf(float(self.org.last_chiral_sigma), 4),
            "contact_ticks": int(self.org.chiral_contact_ticks),
            "phases": [_sf(math.atan2(float(z.imag), float(z.real)), 3) for z in cp],
            "amps": [_sf(min(2.5, abs(z)), 3) for z in cp],
        }

        bank_caps = [float(v) for v in self.org.get_bank_squared_capitals()]
        cap_sq = float(sum(bank_caps))
        c_cap = float(self.org.cfg.capital_budget_sq)
        capital_budget = {
            "budget_mode": str(self.org.cfg.ep_budget_mode),
            "capital_sq": _sf(cap_sq, 5),
            "c_cap": _sf(c_cap, 4),
            "ratio": _sf(cap_sq / max(1e-9, c_cap), 4),
            "bank_caps_sq": [_sf(v, 5) for v in bank_caps],
            "ep_lambda_sum": _sf(float(self.org.ep_lambda_sum), 4),
            "max_observed": _sf(float(self.org.max_capital_sq_observed), 5),
        }

        ledger = self.org.compute_calibrated_thermo_ledger()
        if preserve_uninit_c0:
            self.org._thermo_c0_initialized = False
            self.org.initial_coherence_capital_nats = saved_c0
            self.org.last_coherence_order = saved_ord
            self.org.last_coherence_capital_nats = saved_cap
            self.org.last_thermo_margin_nats = saved_margin
        e_prod = float(
            _nb_product_graph_energy(
                self.org.psi_slow, self.org.gx, self.org.gy, self.org._eff_gamma_buf,
                float(self.org.cfg.wave_diff_D), self.org._kappa_slow_all, self.org._source_all, K,
            )
        )
        self._last_e_prod = e_prod
        min_margin = (
            float(self.org.min_per_tick_thermo_margin_nats)
            if self.org.min_per_tick_thermo_margin_nats < 1e8
            else float(ledger["thermo_ledger_margin_nats"])
        )
        thermo_healthy = bool(
            int(self.org.per_tick_thermo_violations) == 0
            and int(self.org.lyapunov_violations) == 0
            and float(ledger["thermo_ledger_margin_nats"]) >= -1e-9
        )
        coherence_capital = {
            "i_phi": _sf(float(ledger["coherence_order_I_phi"]), 4),
            "rho_nats": _sf(float(ledger["richness_rho_nats"]), 4),
            "capital_c_nats": _sf(float(ledger["coherence_capital_C_nats"]), 4),
            "beta_work_nats": _sf(float(ledger["beta_work_nats"]), 4),
            "info_gain_nats": _sf(float(ledger["info_gain_nats"]), 4),
            "thermo_margin_nats": _sf(float(ledger["thermo_ledger_margin_nats"]), 4),
            "min_per_tick_margin_nats": _sf(min_margin, 4),
            "per_tick_thermo_violations": int(self.org.per_tick_thermo_violations),
            "thermo_healthy": thermo_healthy,
            "e_prod": _sf(e_prod, 4),
            "psi_slow_max": _sf(float(np.max(self.org.psi_slow[m])), 4),
            "psi_fast_max": _sf(float(np.max(self.org.psi_fast)), 4),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "lyapunov_ok": bool(self.org.lyapunov_violations == 0),
        }

        v_banks = self.org.read_learned_bank_valences()
        pos_banks = [b for b in range(N_CHEM_BANKS) if float(v_banks[b]) > 0.004]
        if not pos_banks:
            pos_banks = [int(self.world.role_to_bank["goal"])]
        max_surp = max(float(np.max(self.org.food_surp[m, b])) for b in pos_banks)
        max_conf = max(float(np.max(self.org.food_conf[m, b])) for b in pos_banks)
        surprise_gate = {
            "enabled": bool(self.org.cfg.enable_surprise_gate),
            "food_surp": _sf(max_surp, 4),
            "food_conf": _sf(max_conf, 4),
            "gate_openings": int(self.org.surprise_gate_openings),
            "gate_flashed": bool(self._gate_flash_ticks > 0),
            "relocations_count": int(self.goal_relocations_count),
        }

        slam = {
            "enabled": bool(self.org.cfg.enable_landmark_coupling),
            "mode": "on" if self.org.cfg.enable_landmark_coupling else "dead_reckon",
            "pose_err": float(subjective_map["slam_pose_err"]),
            "hd_err": float(subjective_map["slam_hd_err"]),
            "n_landmarks": int(len(self.world.landmarks)),
            "x_hat": _sf(float(self.org.x_hat), 3),
            "y_hat": _sf(float(self.org.y_hat), 3),
        }

        return {
            "multifloor": multifloor,
            "coherence_capital": coherence_capital,
            "w_seq": w_seq,
            "directional_novelty": directional_novelty,
            "chiral_ring": chiral_ring,
            "capital_budget": capital_budget,
            "surprise_gate": surprise_gate,
            "slam": slam,
            "org_tel": org_tel,
            "in_wall_contact": in_wall_contact,
        }

    def _compute_energy(self) -> float:
        z = self.org.z_body
        a2 = np.abs(z) ** 2
        e_pot = -0.5 * float(np.sum(EXCITABILITY_BODY * a2)) - 0.25 * float(np.sum(CUBIC_BODY * a2 * a2))
        e_coup = -0.5 * float(np.real(np.vdot(z, self.org.body_C @ z)))
        e_drv = -float(np.real(np.vdot(z, self.org._last_drive)))
        return float(e_pot + e_coup + e_drv)

    def _build_brain_snapshot(self, physics: dict[str, Any]) -> dict[str, Any]:
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        mf = physics["multifloor"]
        cc = physics["coherence_capital"]
        ws = physics["w_seq"]
        sg = physics["surprise_gate"]
        cr = physics["chiral_ring"]
        dn = physics["directional_novelty"]

        if mf["carve_flashed"] or mf["regime_flashed"] or sg["gate_flashed"]:
            active_type = "working_context"
            active_intensity = 0.96
        elif self._last_onset_pulse > 0.26 or float(dn["grad_mag"]) > 0.20:
            active_type = "sensory_onset"
            active_intensity = max(self._last_onset_pulse, min(1.0, float(dn["grad_mag"]) * 1.4))
        elif ws["active_waypoint"] is not None or self.org.last_mode == "think" or float(mf["portal_flux_in"]) > 0.02:
            active_type = "projective_rollout"
            active_intensity = max(0.45, self._last_wave_coh, min(1.0, float(mf["portal_flux_in"]) * 2.0))
        elif elig_norm > 0.18:
            active_type = "eligibility"
            active_intensity = min(1.0, elig_norm / 1.5)
        else:
            active_type = "memory"
            active_intensity = max(0.28, float(cc["i_phi"]) * 0.85)

        z_manifold = np.zeros(N_MANIFOLD, dtype=np.complex128)
        z_manifold[0] = self.org.z_hd
        z_manifold[1:5] = self.org.z_grid[0:4]
        z_manifold[5] = min(1.5, 0.25 + 0.35 * float(ws["total_fro"])) * np.exp(1j * (0.4 + 2.5 * float(ws["hill_g_nov"])))
        z_manifold[6] = min(1.5, 0.20 + float(sg["food_surp"]) + (0.75 if sg["gate_flashed"] else 0.0)) * np.exp(-1j * (0.6 + float(sg["food_conf"])))
        pf_amp = min(1.5, 0.24 + 0.95 * math.tanh(2.5 * max(0.0, float(mf["portal_flux_in"]))) + (0.55 if mf["regime_flashed"] else 0.0))
        z_manifold[7] = pf_amp * np.exp(1j * (0.8 + 0.9 * float(mf["active_floor"])))
        z_manifold[8] = min(1.5, 0.25 + float(cc["i_phi"])) * np.exp(1j * (float(cc["i_phi"]) * math.pi))
        z_manifold[9] = min(1.5, 0.20 + 0.18 * math.tanh(float(cc["capital_c_nats"]) / 6.0)) * np.exp(-1j * (0.4 * float(mf["n_carved"])))
        for k in range(6):
            bin_a = 2.0 * math.pi * k / 6.0
            amp_k = 0.20 + 0.85 * max(0.0, math.cos(bin_a - self._last_wave_angle_world)) * (0.4 + 0.6 * self._last_wave_coh)
            z_manifold[10 + k] = amp_k * np.exp(1j * (self._last_wave_angle_world + 0.2 * math.sin(bin_a)))

        floors_info = mf["floors"]
        ray_gains = dn["ray_gains"]
        scale_readouts = [
            math.tanh(float(cc["psi_slow_max"]) * 0.5),
            math.tanh(float(cc["psi_fast_max"]) * 0.8),
            max(0.0, 1.0 - float(physics["slam"]["pose_err"])),
            min(1.0, float(dn["grad_mag"]) * 1.4),
        ]

        oscillators: list[dict[str, Any]] = []
        active_ids: list[int] = []

        for oid in range(N_TOTAL_NODES):
            if oid < N_SENSORY:
                z = self.org.z_body[oid]
                mod = "sensory"
                p_onset = self._last_onset_pulse if oid >= 12 else 0.0
                p_wc = p_elig = p_roll = p_mem = 0.0
            elif oid < FIRST_HIDDEN:
                z = self.org.z_body[oid]
                mod = "motor"
                p_onset = p_wc = p_mem = 0.0
                p_elig = min(1.0, elig_norm * 0.55)
                p_roll = self._last_wave_coh if self.org.last_mode == "act" else 0.35 * self._last_wave_coh
            elif oid < N_BODY:
                z = self.org.z_body[oid]
                mod = "hidden"
                h_rel = oid - FIRST_HIDDEN
                p_onset = self._last_onset_pulse if h_rel >= 24 else 0.0
                p_wc = min(1.0, float(sg["food_surp"])) if sg["gate_flashed"] else (0.6 if mf["regime_flashed"] else 0.0)
                p_elig = min(1.0, elig_norm * 0.45)
                p_roll = 0.0
                p_mem = 0.35 * min(1.0, 0.25 * float(ws["total_fro"]) + 0.30 * float(mf["n_carved"]) / 3.0)
            elif oid < PM_START:
                mi = oid - MANIFOLD_START
                z = z_manifold[mi]
                mod = "manifold"
                p_onset = p_elig = 0.0
                p_wc = 0.92 if ((mi == 6 and sg["gate_flashed"]) or (mi == 7 and mf["regime_flashed"])) else 0.0
                p_roll = min(1.0, float(abs(z)))
                p_mem = max(self._last_wave_coh, 0.78 if (mi in (7, 8, 9) and float(mf["n_carved"]) >= 2) else 0.0)
            elif oid < EAR_START:
                pi = oid - PM_START
                mod = "pacemaker"
                if pi < 36:
                    f_idx = pi // 6
                    k_sub = pi % 6
                    f_inf = floors_info[f_idx]
                    carved = bool(f_inf["carved"])
                    is_act = bool(f_inf["active"])
                    psi_m = float(f_inf["psi_max"])
                    ph_f = 2.0 * math.pi * k_sub / 6.0 + 0.52 * f_idx + (0.8 * math.tanh(psi_m) if carved else 0.0)
                    amp_f = (0.48 if is_act else 0.28) + 0.72 * math.tanh(psi_m * 0.25) if carved else 0.08
                    z = amp_f * complex(math.cos(ph_f), math.sin(ph_f))
                    p_onset = p_elig = 0.0
                    p_wc = 0.90 if (is_act and (mf["regime_flashed"] or mf["carve_flashed"])) else (0.55 if is_act else 0.0)
                    p_roll = min(1.0, math.tanh(psi_m * 0.4)) if carved else 0.0
                    p_mem = 0.80 if is_act else (0.42 if carved else 0.0)
                elif pi < 44:
                    c_idx = (pi - 36) % N_CHIRAL_RING
                    z = self.org.chiral_p[c_idx]
                    i_c = abs(float(cr["i_chiral"]))
                    p_onset = p_elig = 0.0
                    p_wc = min(1.0, i_c * 1.4) if cr["in_wall_contact"] else 0.25 * min(1.0, i_c)
                    p_roll = min(1.0, i_c * 1.1)
                    p_mem = min(1.0, i_c * 1.2)
                else:
                    s_idx = (pi - 44) % 4
                    sv = float(scale_readouts[s_idx])
                    amp_m = 0.22 + 1.05 * sv
                    ph_m = 0.5 * math.pi * s_idx + float(cr["alpha_hall"])
                    z = amp_m * complex(math.cos(ph_m), math.sin(ph_m))
                    p_onset = p_elig = 0.0
                    p_wc = min(1.0, sv) if cr["in_wall_contact"] else 0.0
                    p_roll = min(1.0, sv)
                    p_mem = min(1.0, sv)
            elif oid < MOUTH_START:
                ei = oid - EAR_START
                mod = "ear"
                z_res = self.org.z_reg[ei % N_REGIME_DIM]
                amp_e = 0.20 + 1.15 * abs(z_res)
                ph_e = float(np.angle(z_res)) if abs(z_res) > 1e-8 else (0.78 * ei)
                z = amp_e * complex(math.cos(ph_e), math.sin(ph_e))
                p_onset = 0.82 if mf["regime_flashed"] else min(0.55, abs(z_res))
                p_wc = min(1.0, abs(z_res) * 1.2)
                p_elig = p_roll = 0.0
                p_mem = min(1.0, abs(z_res))
            else:
                mi = oid - MOUTH_START
                mod = "mouth"
                rg = float(ray_gains[mi % N_WHISKERS]) if mi < len(ray_gains) else 0.0
                amp_m = 0.16 + 1.10 * math.tanh(rg * 1.6)
                ph_m = float(BODY_RAY_ANGLES[mi % N_WHISKERS]) + float(self.world.heading)
                z = amp_m * complex(math.cos(ph_m), math.sin(ph_m))
                p_onset = min(1.0, rg * 1.4)
                p_wc = p_elig = 0.0
                p_roll = min(1.0, math.tanh(rg * 1.5))
                p_mem = min(1.0, float(ws["pool_fill_ratio"]))

            in_c = (
                (active_type == "sensory_onset" and (p_onset > 0.22 or mod in ("ear", "mouth")))
                or (active_type == "working_context" and (p_wc > 0.35 or (mod == "manifold" and (oid - MANIFOLD_START) in (6, 7))))
                or (active_type == "projective_rollout" and (mod == "manifold" or (mod == "pacemaker" and p_roll > 0.4)))
                or (active_type == "eligibility" and mod == "motor")
            )
            if in_c:
                active_ids.append(oid)

            oscillators.append({
                "id": oid,
                "module": mod,
                "pos": _BRAIN_POS3D[oid],
                "phase": _sf(float(np.angle(z)), 3),
                "amp": _sf(float(min(2.0, abs(z))), 3),
                "pulse_onset": _sf(float(p_onset), 3),
                "pulse_wc": _sf(float(p_wc), 3),
                "pulse_elig": _sf(float(p_elig), 3),
                "pulse_rollout": _sf(float(p_roll), 3),
                "pulse_memory": _sf(float(p_mem), 3),
            })

        edges: list[dict[str, Any]] = []
        mh_cands: list[tuple[float, dict[str, Any]]] = []
        sh_cands: list[tuple[float, dict[str, Any]]] = []
        for i in range(N_BODY):
            for j in range(i + 1, N_BODY):
                w = float(abs(self.org.body_C[i, j]))
                if w > 0.03:
                    el = float(abs(self.org.elig_ep[i, j]))
                    is_mh = (N_SENSORY <= i < FIRST_HIDDEN and j >= FIRST_HIDDEN)
                    c_real = float(self.org.body_C[i, j].real)
                    c4d = _sf(max(-0.008, min(0.008, c_real * 0.025)), 4) if is_mh else 0.0
                    rec = {
                        "i": i, "j": j,
                        "weight": _sf(min(0.95, w * (1.25 if is_mh else 0.75)), 3),
                        "elig": _sf(min(0.65, el * 0.45), 3),
                        "c4_delta": c4d,
                        "torque": _sf(float(np.angle(self.org.body_C[i, j])), 3),
                        "constellation_id": 2 if is_mh else 1,
                    }
                    (mh_cands if is_mh else sh_cands).append((w, rec))
        sh_cands.sort(key=lambda item: item[0], reverse=True)
        mh_cands.sort(key=lambda item: item[0], reverse=True)
        edges.extend(r for _, r in sh_cands[:18])
        edges.extend(r for _, r in mh_cands[:18])

        i_c = abs(float(cr["i_chiral"]))
        for k in range(N_CHIRAL_RING):
            edges.append({
                "i": PM_START + 36 + k,
                "j": PM_START + 36 + ((k + 1) % N_CHIRAL_RING),
                "weight": _sf(min(0.90, 0.30 + 0.65 * i_c), 3),
                "elig": _sf(min(0.75, i_c * 0.8), 3),
                "c4_delta": 0.0,
                "torque": _sf(float(cr["phases"][k]), 3),
                "constellation_id": 4,
            })

        for pt in mf["portals"]:
            s1, s2 = int(pt["s_from"]), int(pt["s_to"])
            if s1 < MAX_FLOORS and s2 < MAX_FLOORS and bool(pt["active"]):
                flx = math.tanh(abs(float(pt["flux_down"])) * 1.5)
                for k in (0, 2, 4):
                    edges.append({
                        "i": PM_START + s1 * 6 + k,
                        "j": PM_START + s2 * 6 + k,
                        "weight": _sf(min(0.95, 0.42 + 0.52 * flx), 3),
                        "elig": _sf(0.45 + 0.45 * flx, 3),
                        "c4_delta": 0.0,
                        "torque": _sf(float(pt["gamma_max"]), 3),
                        "constellation_id": 3,
                    })

        for k in range(N_WHISKERS):
            rg = float(ray_gains[k])
            if rg > 0.05:
                edges.append({
                    "i": MOUTH_START + k,
                    "j": MANIFOLD_START + (k % N_MANIFOLD),
                    "weight": _sf(min(0.92, 0.30 + 0.65 * math.tanh(rg * 1.5)), 3),
                    "elig": _sf(min(0.80, rg), 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(BODY_RAY_ANGLES[k]), 3),
                    "constellation_id": 5,
                })

        edges = edges[:76]
        return {
            "oscillators": oscillators,
            "edges": edges,
            "constellations": {
                "active_type": active_type,
                "node_ids": active_ids,
                "intensity": _sf(float(active_intensity), 3),
            },
        }

    def _build_dish_snapshot(
        self,
        subjective_map: dict[str, Any],
        physics: dict[str, Any],
    ) -> dict[str, Any]:
        w_range = float(self.world.cfg.whisker_range)
        w_dists = np.asarray(self.world._whisker_dists, dtype=np.float64)
        w_contacts = np.clip(1.0 - w_dists / max(1e-6, w_range), 0.0, 1.0)
        motor_amps = np.abs(self.org.z_body[N_SENSORY:FIRST_HIDDEN])
        motor_phases = np.angle(self.org.z_body[N_SENSORY:FIRST_HIDDEN])
        spd = math.hypot(self._last_vel[0], self._last_vel[1])
        mode_str = "starved" if self.world.starved else str(self.org.last_mode)

        contour = _compute_contour_radii(
            float(self.world.cfg.amoeba_radius),
            motor_amps, motor_phases, mode_str,
            spd / max(1e-6, float(self.world.cfg.thrust_step_speed)),
            float(self.world.viability), w_contacts,
        )

        ox, oy = float(self.world.x), float(self.world.y)
        hd = float(self.world.heading)
        whisker_rays = []
        dn_rays = physics["directional_novelty"]["ray_gains"]
        novelty_rays = []
        for k in range(N_WHISKERS):
            ang = hd + float(BODY_RAY_ANGLES[k])
            dk = float(w_dists[k])
            ca, sa = math.cos(ang), math.sin(ang)
            whisker_rays.append({
                "x1": _sf(ox, 4), "y1": _sf(oy, 4),
                "x2": _sf(ox + dk * ca, 4), "y2": _sf(oy + dk * sa, 4),
                "contact": _sf(float(w_contacts[k]), 3),
            })
            ig_k = float(dn_rays[k]) if k < len(dn_rays) else 0.0
            if ig_k > 0.03:
                rlen = min(0.28, 0.07 + 0.20 * math.tanh(ig_k * 1.4))
                novelty_rays.append({
                    "x1": _sf(ox, 4), "y1": _sf(oy, 4),
                    "x2": _sf(ox + rlen * ca, 4), "y2": _sf(oy + rlen * sa, 4),
                    "gain": _sf(ig_k, 4),
                })

        r_lm = float(self.world.cfg.landmark_range)
        landmarks_vis = []
        for lm in self.world.landmarks:
            lx, ly = float(lm["x"]), float(lm["y"])
            dist = math.hypot(lx - ox, ly - oy)
            sensed = 0.0
            if dist <= r_lm and not self.world._line_blocked_by_walls(ox, oy, lx, ly):
                sensed = math.exp(-(dist * dist) / (2.0 * 0.115 * 0.115))
            landmarks_vis.append({
                "id": int(lm["id"]),
                "x": _sf(lx, 4), "y": _sf(ly, 4),
                "sensed": _sf(float(sensed), 3),
            })

        entities_vis = []
        for e in self.world.entities:
            kind = str(e["kind"])
            rad = 0.044 if kind == "goal" else (0.040 if kind in ("pad_alpha", "pad_beta") else 0.034)
            entities_vis.append({
                "id": int(e["id"]),
                "kind": kind,
                "bank": int(e["bank"]),
                "x": _sf(float(e["x"]), 4), "y": _sf(float(e["y"]), 4),
                "radius": rad,
                "active": bool(e.get("active", True)),
                "cooldown": int(e.get("cooldown", 0)),
                "pad_label": str(e.get("pad_label", "")),
                "tag": str(e.get("tag", "")),
            })

        walls_vis = [
            {
                "id": int(w["id"]),
                "x1": _sf(float(w["x1"]), 4), "y1": _sf(float(w["y1"]), 4),
                "x2": _sf(float(w["x2"]), 4), "y2": _sf(float(w["y2"]), 4),
                "thickness": _sf(float(w["thickness"]), 4),
                "is_barrier": bool(w.get("open_regimes") is not None or bool(w.get("tag"))),
                "open_regimes": [int(r) for r in w["open_regimes"]] if w.get("open_regimes") is not None else None,
                "is_interior": bool(w.get("is_interior", True)),
                "active": bool(w.get("active", True)),
                "tag": str(w.get("tag", "")),
            }
            for w in self.world.walls
            if w.get("active", True) or (w.get("open_regimes") is not None) or bool(w.get("tag"))
        ]

        return {
            "domain_half_extent": _sf(float(self.world.maze_half) * 1.12, 4),
            "maze_half": _sf(float(self.world.maze_half), 4),
            "dish_radius": _sf(float(self.world.cfg.dish_radius), 4),
            "preset": str(self.preset),
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_wall_count": int(self.world.interior_wall_count),
            "wall_signature": self._wall_signature(),
            "current_regime": int(self.world.current_regime),
            "active_floor": int(self.org.active_floor),
            "display_floor": int(subjective_map["display_floor"]),
            "n_carved": int(self.org.n_carved),
            "goal_relocated": bool(self.goal_relocations_count > 0),
            "tolman_rewired": bool(self.world.tolman_rewired),
            "reloc_ghost_xy": (
                [_sf(self._last_reloc_old_xy[0], 4), _sf(self._last_reloc_old_xy[1], 4)]
                if self._last_reloc_old_xy is not None and self._reloc_flash_ticks > 0
                else None
            ),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "starved": bool(self.world.starved),
            "walls": walls_vis,
            "learned_portals": physics["multifloor"]["portals"],
            "landmarks": landmarks_vis,
            "whisker_rays": whisker_rays,
            "novelty_rays": novelty_rays,
            "novelty_grad_world": physics["directional_novelty"]["grad_world"],
            "novelty_grad_enabled": bool(physics["directional_novelty"]["enabled"]),
            "w_seq_waypoint": physics["w_seq"]["active_waypoint"],
            "trail": list(self._trail),
            "amoeba": {
                "x": _sf(ox, 4), "y": _sf(oy, 4),
                "vx": _sf(float(self._last_vel[0]), 4), "vy": _sf(float(self._last_vel[1]), 4),
                "heading": _sf(hd, 4), "speed": _sf(spd, 4),
                "radius": _sf(float(self.world.cfg.amoeba_radius), 4),
                "mode": mode_str,
                "viability": _sf(float(self.world.viability), 4),
                "max_viability": _sf(float(self.world.cfg.max_viability), 4),
                "starved": bool(self.world.starved),
                "contour_radii": contour,
            },
            "entities": entities_vis,
            "feelers": self._last_feelers,
            "subjective_map": subjective_map,
        }

    def _build_frame(self) -> dict[str, Any]:
        world_state = self.world.get_narrator_state()
        learned_portals = self._extract_learned_portals()
        subjective_map = self._compute_subjective_map(learned_portals)
        physics = self._compute_physics_summary(subjective_map, learned_portals)
        narrator = self._compute_narrator(
            world_state,
            physics["org_tel"],
            bool(physics["in_wall_contact"]),
            float(physics["directional_novelty"]["grad_mag"]),
            max(float(physics["coherence_capital"]["psi_slow_max"]), float(physics["coherence_capital"]["psi_fast_max"])),
        )
        dish = self._build_dish_snapshot(subjective_map, physics)
        brain = self._build_brain_snapshot(physics)
        const = brain["constellations"]
        const_set = set(int(i) for i in const.get("node_ids", []))
        nodes = [_node_from_osc(o, const_set) for o in brain["oscillators"]]
        edges = list(brain["edges"])

        v_raw = self.org.read_learned_bank_valences()
        rtb = self.world.role_to_bank
        learned_valences = {
            "goal": _sf(float(v_raw[rtb["goal"]]), 4),
            "nutrient": _sf(float(v_raw[rtb["nutrient"]]), 4),
            "toxin": _sf(float(v_raw[rtb["toxin"]]), 4),
            "switch": _sf(float(v_raw[rtb["pad_alpha"]]), 4),
        }

        life_step = max(0, int(self.world.step_count) - self._life_start_step)
        replay = {"active": False, "index": 0, "total": 0}

        telemetry: dict[str, Any] = {
            "organism_id": self.organism_id,
            "source_mode": self.source_mode,
            "seed": int(self.seed),
            "preset": str(self.preset),
            "preset_label": str(PRESET_LABELS.get(self.preset, self.preset)),
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_walls": int(self.world.interior_wall_count),
            "total_walls": len(self.world.walls),
            "wall_signature": str(dish["wall_signature"]),
            "current_regime": int(self.world.current_regime),
            "active_floor": int(self.org.active_floor),
            "display_floor": int(subjective_map["display_floor"]),
            "view_floor_mode": str(subjective_map["view_floor_mode"]),
            "n_carved": int(self.org.n_carved),
            "step": int(self.world.step_count),
            "life_step": int(life_step),
            "t": _sf(float(self.world.step_count) * float(self.world.cfg.dt_world), 4),
            "mode": "starved" if self.world.starved else str(self.org.last_mode),
            "paused": bool(self.paused),
            "speed": _sf(float(self.speed), 3),
            "coherence": _sf(float(physics["coherence_capital"]["i_phi"]), 4),
            "energy": _sf(float(self._compute_energy()), 4),
            "viability": _sf(float(self.world.viability), 4),
            "max_viability": _sf(float(self.world.cfg.max_viability), 4),
            "starved": bool(self.world.starved),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "auto_respawn_keep_memory": bool(self.auto_respawn_keep_memory),
            "goal_relocated": bool(self.goal_relocations_count > 0),
            "tolman_rewired": bool(self.world.tolman_rewired),
            "quest_stage": str(self.world.quest_stage),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "trigger_activations": int(self.world.trigger_activations),
            "wall_crossings": int(self.world.wall_crossings_count),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "bond_cut_l1": _sf(float(self.org.total_bond_cut_l1), 2),
            "ep_updates_count": int(self.org.ep_updates_count),
            "slam_pose_err": float(subjective_map["slam_pose_err"]),
            "learned_valences": learned_valences,
            "raw_bank_valences": [_sf(float(v), 4) for v in v_raw],
            "narrator": narrator,
            "world_narrator_state": world_state,
            "multifloor": physics["multifloor"],
            "coherence_capital": physics["coherence_capital"],
            "w_seq": physics["w_seq"],
            "directional_novelty": physics["directional_novelty"],
            "chiral_ring": physics["chiral_ring"],
            "capital_budget": physics["capital_budget"],
            "surprise_gate": physics["surprise_gate"],
            "slam": physics["slam"],
            "byte_restart_payload_bytes": int(self.byte_restart_payload_bytes),
            "byte_restart_count": int(self.byte_restart_count),
            "byte_restart_sha": str(self.byte_restart_sha),
            "byte_restart_roundtrip_err": float(self.byte_restart_roundtrip_err),
            "life_number": int(self.life_number),
            "life_first_capture_step": self.life_first_capture_step,
            "life1_capture_step": self.life1_capture_step,
            "interventions": {
                "w_seq_capital_mode": str(self.org.cfg.w_seq_capital_mode),
                "novelty_mode": str(physics["directional_novelty"]["mode"]),
                "chiral_omega_mode": str(physics["chiral_ring"]["omega_mode"]),
                "slam_mode": str(physics["slam"]["mode"]),
                "resonator_mode": str(physics["multifloor"]["resonator_mode"]),
                "portal_coupling_mode": str(self.org.cfg.portal_coupling_mode),
                "ep_budget_mode": str(self.org.cfg.ep_budget_mode),
                "view_floor_mode": str(subjective_map["view_floor_mode"]),
            },
            "node_count": len(nodes),
            "edge_count": len(edges),
            "replay": replay,
        }
        return {
            "schema_version": 1,
            "organism_id": self.organism_id,
            "source_mode": self.source_mode,
            "nodes": nodes,
            "edges": edges,
            "constellations": const,
            "world": dish,
            "dish": dish,
            "brain": brain,
            "telemetry": telemetry,
            "replay": replay,
        }

    def _step_one_unlocked(self) -> None:
        for attr in (
            "_reloc_flash_ticks",
            "_tolman_flash_ticks",
            "_gate_flash_ticks",
            "_regime_flash_ticks",
            "_floor_carve_flash_ticks",
            "_byte_restart_flash_ticks",
            "_goal_flash_ticks",
            "_toxin_flash_ticks",
            "_nutrient_flash_ticks",
            "_switch_flash_ticks",
        ):
            val = int(getattr(self, attr))
            if val > 0:
                setattr(self, attr, val - 1)

        if self._life_end_reason is not None:
            self._life_end_cooldown += 1
            if self.auto_respawn_keep_memory and self._life_end_cooldown >= LIFE_PAUSE_TICKS:
                self._start_new_life_keep_memory(reason=self._life_end_reason)
            return

        if self.world.starved:
            self._life_end_reason = "starved"
            self._life_end_cooldown = 1
            return

        prev_x, prev_y = float(self.world.x), float(self.world.y)
        obs = self.world.observe()
        verify_egocentric_zero_gps_obs(obs)
        self._last_regime_sig_raw = np.asarray(obs["regime_sig"], dtype=np.complex128).copy()

        w_range = float(obs["whisker_range"])
        w_max = max(0.0, 1.0 - min(float(v) for v in obs["whiskers"]) / max(1e-6, w_range))
        self._last_onset_pulse = _clamp01(2.2 * (w_max - self._last_whisker_max))
        self._last_whisker_max = 0.65 * self._last_whisker_max + 0.35 * w_max

        e_before = float(self._last_e_prod)
        dec = self.org.step(obs)
        e_after = float(
            _nb_product_graph_energy(
                self.org.psi_slow, self.org.gx, self.org.gy, self.org._eff_gamma_buf,
                float(self.org.cfg.wave_diff_D), self.org._kappa_slow_all, self.org._source_all, int(self.org.n_carved),
            )
        )
        self._prev_e_prod = e_before
        self._last_e_prod = e_after
        self._last_delta_neg_e = (-e_after) - (-e_before)

        if int(self.org.n_carved) > self._prev_n_carved:
            self._prev_n_carved = int(self.org.n_carved)
            self._floor_carve_flash_ticks = 28
        if int(self.org.surprise_gate_openings) > self._prev_gate_openings:
            self._prev_gate_openings = int(self.org.surprise_gate_openings)
            self._gate_flash_ticks = 28

        cons_full = self.world.apply_action(dec)
        cons_san = sanitize_consequence(cons_full)
        verify_sanitized_cons(cons_san)
        self.org.observe_consequence(cons_san)

        cap_kind = cons_full.get("captured_kind")
        if cap_kind == "goal":
            self._goal_flash_ticks = 30
        elif cap_kind == "toxin":
            self._toxin_flash_ticks = 26
        elif cap_kind == "nutrient":
            self._nutrient_flash_ticks = 22
        elif cap_kind in ("switch_a", "switch_b"):
            self._switch_flash_ticks = 36
            self._last_switch_kind = str(cap_kind)

        if int(self.world.current_regime) != self._prev_regime:
            self._prev_regime = int(self.world.current_regime)
            self._regime_flash_ticks = 26

        dt = max(1e-6, float(self.world.cfg.dt_world))
        wx_now, wy_now = float(self.world.x), float(self.world.y)
        self._last_vel = ((wx_now - prev_x) / dt, (wy_now - prev_y) / dt)
        self._prev_world_pos = (wx_now, wy_now)
        if not self._trail or math.hypot(wx_now - self._trail[-1][0], wy_now - self._trail[-1][1]) >= 0.018:
            self._trail.append([_sf(wx_now, 4), _sf(wy_now, 4)])
            if len(self._trail) > MAX_TRAIL_POINTS:
                self._trail = self._trail[-MAX_TRAIL_POINTS:]

        life_goals = int(self.world.goal_captures) - self._life_start_goals
        if self.life_first_capture_step is None and life_goals >= 1:
            self.life_first_capture_step = max(1, int(self.world.step_count) - self._life_start_step)
            if self.life_number == 1 and self.life1_capture_step is None:
                self.life1_capture_step = int(self.life_first_capture_step)

        if self.world.starved:
            self._life_end_reason = "starved"
            self._life_end_cooldown = 0
        elif self.auto_respawn_keep_memory and life_goals >= 1:
            # In Full-Stack Survival there are 2 goals (open + vault); respawn when all goals captured or single goal captured
            active_goals = sum(1 for e in self.world.entities if e["kind"] == "goal" and e.get("active", True))
            if active_goals == 0:
                self._life_end_reason = "goal_captured"
                self._life_end_cooldown = 0

        self._last_feelers = self._build_feelers()

    def step(self, n: int = 1) -> dict[str, Any]:
        steps = max(1, min(32, int(n)))
        with self.lock:
            for _ in range(steps):
                self._step_one_unlocked()
            return self._build_frame()

    def get_observatory_frame(self) -> dict[str, Any]:
        with self.lock:
            return self._build_frame()

    def _clamp_maze_xy(self, x: float, y: float, margin: float = 0.04) -> tuple[float, float]:
        lim = max(0.20, float(self.world.maze_half) - margin)
        cx = max(-lim, min(lim, float(x)))
        cy = max(-lim, min(lim, float(y)))
        return cx, cy

    def _add_wall_unlocked(self, x1: float, y1: float, x2: float, y2: float) -> None:
        if len(self.world.walls) >= MAX_WALLS:
            raise ValueError(f"Maximum wall limit ({MAX_WALLS}) reached")
        lim = float(self.world.maze_half) - 0.01
        cx1 = max(-lim, min(lim, x1))
        cy1 = max(-lim, min(lim, y1))
        cx2 = max(-lim, min(lim, x2))
        cy2 = max(-lim, min(lim, y2))
        if math.hypot(cx2 - cx1, cy2 - cy1) < 0.04:
            raise ValueError("Wall segment too short")
        self.world.walls.append({
            "id": int(self.world._next_wall_id),
            "x1": cx1, "y1": cy1, "x2": cx2, "y2": cy2,
            "thickness": float(self.world.cfg.wall_half_thickness),
            "open_regimes": None, "is_interior": True, "active": True, "tag": "",
        })
        self.world._next_wall_id += 1
        self.world._rebuild_active_wall_arr()
        self.world._update_whiskers()

    def _erase_wall_unlocked(self, x: float, y: float, radius: float = 0.14) -> None:
        best_idx = -1
        best_d = float(radius)
        for idx, w in enumerate(self.world.walls):
            if not w.get("is_interior", True) or not w.get("active", True):
                continue
            d, _, _ = _nb_point_to_segment(x, y, float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]))
            if d < best_d:
                best_d = d
                best_idx = idx
        if best_idx >= 0:
            self.world.walls.pop(best_idx)
            self.world._rebuild_active_wall_arr()
            self.world._update_whiskers()

    def _move_goal_unlocked(self, x: float, y: float) -> None:
        cx, cy = self._clamp_maze_xy(x, y, 0.04)
        for lst in (self.world.entities, self.world._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = cx
                    e["y"] = cy
                    e["active"] = True
                    break

    def _place_colony_unlocked(self, kind: str, x: float, y: float) -> None:
        if len(self.world.entities) >= MAX_ENTITIES:
            raise ValueError(f"Maximum entity limit ({MAX_ENTITIES}) reached")
        cx, cy = self._clamp_maze_xy(x, y, 0.04)
        bank = int(self.world.role_to_bank[kind])
        val = float(self.world.cfg.nutrient_gain if kind == "nutrient" else self.world.cfg.toxin_penalty)
        ent = {
            "id": int(self.world._next_ent_id),
            "kind": kind, "bank": bank, "x": cx, "y": cy,
            "u_local": cx, "v_local": cy, "value": val,
            "active": True, "cooldown": 0, "pad_label": "", "tag": "user",
        }
        self.world._next_ent_id += 1
        self.world.entities.append(ent)
        self.world._initial_entities.append(copy.deepcopy(ent))

    def _new_maze_unlocked(self) -> None:
        old_sig = self._wall_signature()
        old_seed = int(self.seed)
        for attempt in range(8):
            cand = 10000 + secrets.randbelow(900000)
            if cand == old_seed:
                cand = (old_seed + 137 + attempt) % (MAX_SEED - 1) + 1
            self.seed = cand
            self._build_session()
            if self._wall_signature() != old_sig:
                return

    def apply_intervention(self, name: str, params: dict[str, Any]) -> dict[str, Any]:
        with self.lock:
            if name == "pause":
                self.paused = True
            elif name == "resume":
                self.paused = False
            elif name == "step":
                n_s = max(1, min(16, int(params.get("n", 1))))
                self.paused = True
                for _ in range(n_s):
                    self._step_one_unlocked()
            elif name == "set_speed":
                sp = _require_finite(params.get("speed", 1.0), "speed")
                self.speed = max(0.25, min(6.0, sp))
            elif name == "set_preset":
                p_name = str(params.get("preset", DEFAULT_PRESET))
                if p_name not in MAZE_PRESETS:
                    raise ValueError(f"Unknown preset: {p_name!r}")
                self.preset = p_name
                self._build_session()
            elif name == "new_maze":
                self._new_maze_unlocked()
            elif name == "new_trial":
                self._start_new_life_keep_memory(reason="manual")
            elif name == "kill_restart_bytes":
                self._kill_and_restart_from_bytes_unlocked()
            elif name == "relocate_goal":
                self._relocate_goal_unlocked()
            elif name == "reset":
                if "seed" in params and params["seed"] is not None:
                    s_val = int(params["seed"])
                    if not (0 <= s_val <= MAX_SEED):
                        raise ValueError("seed out of range")
                    self.seed = s_val
                self._build_session()
            elif name == "set_view_floor":
                fl = params.get("floor", "auto")
                if fl is None or str(fl).lower() == "auto":
                    self.view_floor = None
                else:
                    fi = int(fl)
                    if not (0 <= fi < MAX_FLOORS):
                        raise ValueError(f"Floor index out of range: {fi}")
                    self.view_floor = fi
            elif name == "set_w_seq_pool_mode":
                mode = str(params.get("mode", "shared_pool"))
                if mode not in W_SEQ_POOL_MODES:
                    raise ValueError(f"Invalid w_seq_capital_mode: {mode!r}")
                self.org.cfg.w_seq_capital_mode = mode
                if mode == "off":
                    self.org._seq_waypoint_xy = None
                    self.org._seq_waypoint_ttl = 0
                    self.org.psi_hab.fill(0.0)
            elif name == "set_novelty_mode":
                mode = str(params.get("mode", "directional_sm"))
                if mode not in NOVELTY_MODES:
                    raise ValueError(f"Invalid novelty_mode: {mode!r}")
                self.org.cfg.sm_directional_grad_enabled = (mode == "directional_sm")
            elif name == "set_chiral_omega":
                raw_m = params.get("mode", params.get("omega", "+0.55"))
                s_m = str(raw_m).strip()
                if s_m in ("+0.55", "0.55"):
                    val = 0.55
                elif s_m in ("0", "0.0", "0.00"):
                    val = 0.0
                elif s_m == "-0.55":
                    val = -0.55
                else:
                    raise ValueError(f"Invalid chiral_omega mode: {raw_m!r}")
                self.org.cfg.chiral_omega_flux = val
                self.org.chiral_p = np.ones(N_CHIRAL_RING, dtype=np.complex128)
                self.org.last_chiral_current = 0.0
                self.org.last_chiral_sigma = 0.0
            elif name == "set_slam_mode":
                mode = str(params.get("mode", "on"))
                if mode not in SLAM_MODES:
                    raise ValueError(f"Invalid slam_mode: {mode!r}")
                self.org.cfg.enable_landmark_coupling = (mode == "on")
            elif name == "set_resonator_mode":
                mode = str(params.get("mode", "phase_lock_018"))
                if mode not in RESONATOR_MODES:
                    raise ValueError(f"Invalid resonator_mode: {mode!r}")
                self.org.cfg.regime_resonator_alpha = 0.18 if mode == "phase_lock_018" else 1.00
            elif name == "set_portal_mode":
                mode = str(params.get("mode", "full"))
                if mode not in PORTAL_MODES:
                    raise ValueError(f"Invalid portal_coupling_mode: {mode!r}")
                self.org.cfg.portal_coupling_mode = mode
                if self.org.step_count > 0:
                    self._re_equilibrate_product_wave_unlocked(n_sweeps=36)
            elif name == "set_bank_pool_mode":
                mode = str(params.get("mode", "shared_pool"))
                if mode not in BANK_POOL_MODES:
                    raise ValueError(f"Invalid ep_budget_mode: {mode!r}")
                self.org.cfg.ep_budget_mode = mode
            elif name == "set_auto_respawn":
                self.auto_respawn_keep_memory = bool(params.get("enabled", True))
                if not self.auto_respawn_keep_memory and self._life_end_reason == "goal_captured":
                    self._life_end_reason = None
                    self._life_end_cooldown = 0
            elif name == "set_starvation_mode":
                en = bool(params.get("enabled", True))
                self.starvation_enabled = en
                self.world.cfg.starvation_enabled = en
                if not en and self.world.starved:
                    self.world.starved = False
                    self.world.viability = 1.40
                    if self._life_end_reason == "starved":
                        self._life_end_reason = None
                        self._life_end_cooldown = 0
            elif name == "add_wall":
                self._add_wall_unlocked(
                    _require_finite(params.get("x1"), "x1"),
                    _require_finite(params.get("y1"), "y1"),
                    _require_finite(params.get("x2"), "x2"),
                    _require_finite(params.get("y2"), "y2"),
                )
            elif name == "erase_wall":
                self._erase_wall_unlocked(
                    _require_finite(params.get("x"), "x"),
                    _require_finite(params.get("y"), "y"),
                    max(0.05, min(0.32, _require_finite(params.get("radius", 0.14), "radius"))),
                )
            elif name == "move_goal":
                self._move_goal_unlocked(
                    _require_finite(params.get("x"), "x"),
                    _require_finite(params.get("y"), "y"),
                )
            elif name == "place_nutrient":
                self._place_colony_unlocked(
                    "nutrient",
                    _require_finite(params.get("x"), "x"),
                    _require_finite(params.get("y"), "y"),
                )
            elif name == "place_toxin":
                self._place_colony_unlocked(
                    "toxin",
                    _require_finite(params.get("x"), "x"),
                    _require_finite(params.get("y"), "y"),
                )
            else:
                raise ValueError(f"Unsupported command: {name!r}")
            return self._build_frame()

    def get_health(self) -> dict[str, Any]:
        with self.lock:
            return {
                "ok": True,
                "organism_id": self.organism_id,
                "source_mode": self.source_mode,
                "seed": int(self.seed),
                "preset": str(self.preset),
                "step": int(self.world.step_count),
                "life_number": int(self.life_number),
                "maze_grid_n": int(self.world.maze_grid_n),
                "interior_walls": int(self.world.interior_wall_count),
                "total_walls": len(self.world.walls),
                "wall_signature": self._wall_signature(),
                "current_regime": int(self.world.current_regime),
                "active_floor": int(self.org.active_floor),
                "n_carved": int(self.org.n_carved),
                "byte_restart_count": int(self.byte_restart_count),
                "byte_restart_payload_bytes": int(self.byte_restart_payload_bytes),
                "byte_restart_roundtrip_err": float(self.byte_restart_roundtrip_err),
                "goal_relocations_count": int(self.goal_relocations_count),
                "paused": bool(self.paused),
                "speed": _sf(float(self.speed), 3),
                "lyapunov_violations": int(self.org.lyapunov_violations),
                "wall_crossings": int(self.world.wall_crossings_count),
                "replay": {"active": False, "index": 0, "total": 0},
            }


class JsonlReplayAdapter(ObservatoryAdapter):
    """Deterministic scrubber over recorded `.jsonl` Stage 8 Grand Labyrinth trajectories."""

    def __init__(self, frames: list[dict[str, Any]], label: str = "replay.jsonl") -> None:
        if len(frames) == 0:
            raise ValueError("Replay must contain at least 1 frame")
        self.frames = frames
        self.label = str(label)
        self.index = 0
        self.organism_id = str(frames[0].get("organism_id", "d428_grand_labyrinth_observatory"))
        self.source_mode = "replay"
        self.paused = True
        self.speed = 1.0

    @classmethod
    def from_jsonl_text(cls, text: str, label: str = "replay.jsonl") -> "JsonlReplayAdapter":
        frames: list[dict[str, Any]] = []
        for idx, line in enumerate(text.splitlines()):
            s = line.strip()
            if not s:
                continue
            obj = json.loads(s, parse_constant=_reject_non_finite_json)
            if not isinstance(obj, dict):
                raise ValueError(f"Replay line {idx} is not a JSON object")
            frames.append(obj)
            if len(frames) >= 2000:
                break
        return cls(frames, label=label)

    def _current(self) -> dict[str, Any]:
        fr = copy.deepcopy(self.frames[self.index])
        rep = {"active": True, "index": int(self.index), "total": len(self.frames), "label": self.label}
        fr["source_mode"] = "replay"
        fr["replay"] = rep
        if "dish" not in fr and "world" in fr:
            fr["dish"] = fr["world"]
        if isinstance(fr.get("telemetry"), dict):
            fr["telemetry"]["source_mode"] = "replay"
            fr["telemetry"]["paused"] = bool(self.paused)
            fr["telemetry"]["speed"] = _sf(float(self.speed), 3)
            fr["telemetry"]["replay"] = rep
        return fr

    def step(self, n: int = 1) -> dict[str, Any]:
        self.index = (self.index + max(1, int(n))) % len(self.frames)
        return self._current()

    def get_observatory_frame(self) -> dict[str, Any]:
        return self._current()

    def apply_intervention(self, name: str, params: dict[str, Any]) -> dict[str, Any]:
        if name == "pause":
            self.paused = True
        elif name == "resume":
            self.paused = False
        elif name == "step":
            self.paused = True
            self.index = (self.index + max(1, int(params.get("n", 1)))) % len(self.frames)
        elif name == "scrub":
            idx = int(params.get("index", 0))
            self.index = max(0, min(len(self.frames) - 1, idx))
        elif name == "set_speed":
            sp = _require_finite(params.get("speed", 1.0), "speed")
            self.speed = max(0.25, min(6.0, sp))
        elif name == "reset":
            self.index = 0
        return self._current()

    def get_health(self) -> dict[str, Any]:
        return {
            "ok": True,
            "organism_id": self.organism_id,
            "source_mode": "replay",
            "paused": bool(self.paused),
            "speed": _sf(float(self.speed), 3),
            "replay": {"active": True, "index": int(self.index), "total": len(self.frames), "label": self.label},
        }


def generate_stage8_replay(
    out_path: Path | None = None,
    seed: int = DEFAULT_SEED,
) -> dict[str, Any]:
    """
    Generate the 120-frame Stage 8 Grand Labyrinth showcase replay
    (`artifacts/d428_stage8_replay.jsonl`, `< 8 MiB`) covering all 6 procedural
    labyrinth presets (`GL1..GL6`) and validate ALL 120/120 frames strictly read-only
    against `d414_resonant_amoeba_observatory/observatory_adapter.py` (`144` nodes).
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d428_stage8_replay.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    frames: list[dict[str, Any]] = []
    global_step = 0

    def _append_frame(fr: dict[str, Any]) -> None:
        nonlocal global_step
        fr["telemetry"]["step"] = int(global_step)
        fr["telemetry"]["t"] = round(global_step * 0.05, 4)
        compact_fr = {
            "schema_version": fr["schema_version"],
            "organism_id": fr["organism_id"],
            "source_mode": "replay",
            "nodes": fr["nodes"],
            "edges": fr["edges"],
            "constellations": fr["constellations"],
            "world": fr["world"],
            "telemetry": fr["telemetry"],
            "replay": fr["replay"],
        }
        frames.append(compact_fr)
        global_step += 1

    # Chapter 1 (24 frames): 8x8 Rat Labyrinth + Secret Relocation + R3 Byte Restart
    ad_1 = D428ObservatoryAdapter(seed=seed, preset="rat_labyrinth_8x8", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(10):
        _append_frame(ad_1.step(6))
    ad_1.apply_intervention("relocate_goal", {})
    for _ in range(6):
        _append_frame(ad_1.step(6))
    ad_1.apply_intervention("kill_restart_bytes", {})
    byte_restart_bytes = int(ad_1.byte_restart_payload_bytes)
    for _ in range(8):
        _append_frame(ad_1.step(6))

    # Chapter 2 (24 frames): 10x10 Grand Gauntlet (78 interior walls, 52D SLAM)
    ad_2 = D428ObservatoryAdapter(seed=seed, preset="grand_gauntlet_10x10", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(24):
        _append_frame(ad_2.step(6))

    # Chapter 3 (20 frames): 8x8 Multi-Door Causal Quest
    ad_3 = D428ObservatoryAdapter(seed=seed, preset="causal_quest_8x8", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(20):
        _append_frame(ad_3.step(6))

    # Chapter 4 (18 frames): 8x8 Shifting Tolman World + Live Wall Rewiring
    ad_4 = D428ObservatoryAdapter(seed=seed, preset="tolman_rewiring_8x8", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(9):
        _append_frame(ad_4.step(6))
    ad_4.apply_intervention("relocate_goal", {})
    for _ in range(9):
        _append_frame(ad_4.step(6))

    # Chapter 5 (18 frames): 8x8 Full-Stack Survival + Bank Shift
    ad_5 = D428ObservatoryAdapter(seed=seed, preset="full_stack_survival_8x8", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(9):
        _append_frame(ad_5.step(6))
    ad_5.apply_intervention("relocate_goal", {})
    for _ in range(9):
        _append_frame(ad_5.step(6))

    # Chapter 6 (16 frames): 8x8 Branching Dead-Ends
    ad_6 = D428ObservatoryAdapter(seed=seed, preset="branching_deadend_8x8", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(16):
        _append_frame(ad_6.step(6))

    _require(len(frames) == 120, f"Expected 120 replay frames, got {len(frames)}")
    with out_path.open("w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, separators=(",", ":"), allow_nan=False) + "\n")

    file_bytes = int(out_path.stat().st_size)
    _require(file_bytes < 8 * 1024 * 1024, f"Replay exceeds 8 MiB limit: {file_bytes} bytes")

    d414_dir = (_STUDY_DIR.parent / "d414_resonant_amoeba_observatory").resolve()
    if str(d414_dir) not in sys.path:
        sys.path.append(str(d414_dir))
    spec = importlib.util.spec_from_file_location("d414_obs_readonly", d414_dir / "observatory_adapter.py")
    _require(spec is not None and spec.loader is not None, "Could not locate d414 observatory_adapter.py")
    d414_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(d414_mod)

    n_valid = 0
    for idx, line in enumerate(out_path.read_text(encoding="utf-8").splitlines()):
        raw = json.loads(line, parse_constant=_reject_non_finite_json)
        norm = d414_mod.normalize_frame_record(
            raw,
            idx=idx,
            default_organism_id="d428_grand_labyrinth_observatory",
            source_mode="replay",
        )
        _require(len(norm["nodes"]) == 144, f"Frame {idx} node count != 144")
        n_valid += 1
    _require(n_valid == 120, f"Expected 120 valid d414 frames, got {n_valid}")

    return {
        "replay_path": str(out_path),
        "n_frames": int(n_valid),
        "file_bytes": file_bytes,
        "byte_restart_payload_bytes": int(byte_restart_bytes),
        "d414_schema_valid": True,
    }
