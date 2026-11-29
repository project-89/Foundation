"""
Stage 5A Live Darkfield Particle-Life SLAM & Phase Bells Observatory Adapter (`d420_observatory.py`).

Wraps `EgocentricBellsOrganism` + `EgocentricMazeWorld` into the exact canonical `d414`
frame envelope (`schema_version=1`, `nodes[144]`, `edges[]`, `constellations{}`, `world{}`,
`dish{}`, `brain{}`, `telemetry{}`, `replay{}`) while exposing rich Stage 5A live physics:
  - Toggleable `subjective_map` ("Inside Its Head"): full `44 x 44` active Atlas sheet
    (`gx, gy` discovered wall scars + `psi` field + learned positive food memory `M_pos`
    + learned negative toxin sinks `M_neg` + active sheet `0=A / 1=B` + internal grid-
    oscillator pose estimate `(est_x, est_y, est_hd)` vs true pose).
  - Live `6`-Band Fast/Slow Power-Law Phase Bells telemetry (`tau = [3, 9, 27, 81, 243, 729]`,
    still-row energy, phase-row coherence, strike-depression resource, and context gains).
  - Learned `body_C` blank-slate chemical bank valences climbing from `0.000`.
  - Iterative Multi-Life Mastery (`auto_respawn_keep_memory=True` by default) + live
    `Room A <-> Room B` switching keeping Atlas & Bells intact + live causal ablations.
  - Exports a verified `120`-frame showcase replay (`artifacts/d420_slam_bells_replay.jsonl`)
    validated read-only against `d414_resonant_amoeba_observatory/observatory_adapter.py`.

Zero edits to any locked `d420` file, `d414`, `d418`, or `d419`. Zero bare `assert` statements.
"""
from __future__ import annotations

import abc
import copy
import importlib.util
import json
import math
import os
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

from d420_engine import (  # noqa: E402
    BELL_TAUS,
    CUBIC_BODY,
    D420Config,
    EXCITABILITY_BODY,
    FIRST_HIDDEN,
    N_BELL_BANDS,
    N_BODY,
    N_HIDDEN,
    N_MOTOR,
    N_SENSORY,
    EgocentricBellsOrganism,
    _nb_bond_weighted_grad,
)
from d420_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D420WorldConfig,
    MAZE_PRESETS,
    N_CHEM_BANKS,
    N_CUE_DIM,
    N_WHISKERS,
    EgocentricMazeWorld,
    _make_orthonormal_complex_bank,
    _point_to_segment,
    _require,
    _wrap_angle,
)

MAX_SEED = 2_147_483_647
MAX_WALLS = 64
N_MANIFOLD = 16
N_PACEMAKER = 64
N_TOTAL_NODES = N_BODY + N_MANIFOLD + N_PACEMAKER  # Exact 144 canonical nodes!
MANIFOLD_START = N_BODY
PM_START = N_BODY + N_MANIFOLD
N_CONTOUR_POINTS = 48
LIFE_PAUSE_TICKS = 16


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
    _require(_is_finite_number(val), f"{name} must be finite")
    return float(val)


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
    """
    144-node 3D anatomical coordinates for `brain3d.js` with clean label separation:
      - Sensory   (0..15):  left-upper sensory lobe
      - Motor     (16..31): lower thrust ring
      - Hidden    (32..63): central Stuart-Landau ganglion
      - Manifold  (64..79): right-upper Zero-GPS SLAM & wave readout crown
      - Pacemaker (80..143): upper 6-band Fast/Slow Power-Law Phase Bells orbital crown
    """
    coords: list[list[float]] = []
    # Sensory (0..15): left-upper ring
    for i in range(N_SENSORY):
        ang = 2.0 * math.pi * i / float(N_SENSORY)
        coords.append([
            round(-1.55 + 0.56 * math.cos(ang), 3),
            round(0.42 + 0.14 * math.sin(2.0 * ang), 3),
            round(0.32 + 0.56 * math.sin(ang), 3),
        ])
    # Motor (16..31): lower ring
    for i in range(N_MOTOR):
        ang = 2.0 * math.pi * i / float(N_MOTOR)
        coords.append([
            round(0.92 * math.cos(ang), 3),
            round(-1.42 + 0.10 * math.cos(2.0 * ang), 3),
            round(0.24 + 0.92 * math.sin(ang), 3),
        ])
    # Hidden (32..63): central ganglion
    for i in range(N_HIDDEN):
        y_rel = 0.52 - 1.04 * (i / float(max(1, N_HIDDEN - 1)))
        ang = i * 2.39996323
        rad = 0.74 * math.sqrt(max(0.18, 1.0 - y_rel * y_rel))
        coords.append([
            round(rad * math.cos(ang), 3),
            round(-0.18 + 0.52 * y_rel, 3),
            round(rad * math.sin(ang), 3),
        ])
    # Manifold / SLAM & Wave Readout (64..79): right-upper tilted crown
    for i in range(N_MANIFOLD):
        ang = 2.0 * math.pi * i / float(N_MANIFOLD)
        coords.append([
            round(1.65 + 0.72 * math.cos(ang), 3),
            round(0.35 + 0.42 * math.sin(ang), 3),
            round(-0.28 + 0.56 * math.sin(ang + 0.7), 3),
        ])
    # Pacemaker / 6-Band Fast/Slow Phase Bells (80..143): 6 concentric upper rings
    band_sizes = (11, 11, 11, 11, 10, 10)
    for b_idx, b_cnt in enumerate(band_sizes):
        ring_r = 0.52 + 0.22 * b_idx
        ring_y = 1.56 + 0.08 * math.sin(b_idx * 0.65)
        for k in range(b_cnt):
            ang = 2.0 * math.pi * (k + 0.25 * b_idx) / float(b_cnt)
            coords.append([
                round(ring_r * math.cos(ang), 3),
                round(ring_y + 0.08 * math.cos(ang), 3),
                round(-0.36 + ring_r * math.sin(ang), 3),
            ])
    _require(len(coords) == N_TOTAL_NODES, f"Brain pos count mismatch: {len(coords)}")
    return coords


_BRAIN_POS3D = _build_brain_positions()
_BELL_NODE_BAND: list[int] = []
for _b_i, _b_n in enumerate((11, 11, 11, 11, 10, 10)):
    _BELL_NODE_BAND.extend([_b_i] * _b_n)


def _compute_contour_radii(
    base_radius: float,
    osc_amps: np.ndarray,
    osc_phases: np.ndarray,
    mode: str,
    speed_norm: float,
    viability: float,
    whisker_contacts: np.ndarray,
) -> list[float]:
    """Compute living amoeba membrane contour in body-relative angles."""
    angles = np.linspace(0.0, 2.0 * math.pi, N_CONTOUR_POINTS, endpoint=False)
    v_scale = 0.78 + 0.22 * min(1.5, max(0.20, viability))
    r = np.full(N_CONTOUR_POINTS, base_radius * v_scale, dtype=np.float64)

    n_modes = min(6, len(osc_amps), len(osc_phases))
    for m in range(1, n_modes + 1):
        amp_m = float(osc_amps[m - 1])
        ph_m = float(osc_phases[m - 1])
        coeff = 0.065 * base_radius * min(2.0, amp_m) / float(m)
        r += coeff * np.cos(m * angles - ph_m)

    if mode == "act" and speed_norm > 1e-6:
        protrude = 0.34 * base_radius * min(1.3, speed_norm)
        cos_d = np.cos(angles)
        r += protrude * np.maximum(0.0, cos_d) ** 2 - 0.10 * protrude * np.maximum(0.0, -cos_d)

    for k in range(min(N_WHISKERS, len(whisker_contacts))):
        wc = float(whisker_contacts[k])
        if wc > 0.25:
            ang_w = float(BODY_RAY_ANGLES[k])
            indent = 0.18 * base_radius * (wc - 0.25) * np.maximum(0.0, np.cos(angles - ang_w)) ** 4
            r -= indent

    r = np.clip(r, 0.45 * base_radius, 1.85 * base_radius)
    return [round(float(val), 4) for val in r]


def _z0(v: float, ndigits: int = 3) -> int | float:
    rv = round(float(v), ndigits)
    return 0 if rv == 0.0 else rv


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


class ObservatoryAdapter(abc.ABC):
    organism_id: str = "d420_egocentric_bells_maze"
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


class D420ObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Stage 5A Darkfield Particle-Life SLAM & Phase Bells Observatory session."""

    def __init__(
        self,
        seed: int = 42011,
        preset: str = "foraging_labyrinth",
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
        self.organism_id = "d420_egocentric_bells_maze"
        self.source_mode = "live"
        self.paused = False
        self.speed = 1.0

        # Multi-life / T-maze / room-atlas session trackers
        self.life_number = 1
        self._life_start_step = 0
        self._life_start_goals = 0
        self.life_first_capture_step: int | None = None
        self.life1_capture_step: int | None = None
        self.life_history: list[dict[str, Any]] = []
        self._life_end_cooldown = 0
        self._life_end_reason: str | None = None
        self._t_maze_trial_idx = 0
        self._prev_world_pos: tuple[float, float] = (0.0, 0.0)
        self._last_vel: tuple[float, float] = (0.0, 0.0)
        self._last_wave_coh: float = 0.0
        self._last_wave_angle_world: float = 0.0
        self._last_feelers: list[dict[str, Any]] = []
        self._last_whisker_max: float = 0.0
        self._last_onset_pulse: float = 0.0
        self._single_sheet_forced: bool = False
        self._shared_bank_perm: tuple[int, int, int] = (0, 1, 2)
        self._shared_lm_bank: tuple[np.ndarray, np.ndarray] | None = None
        self._shared_cue_bank: np.ndarray | None = None
        self._birth_ref: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self._think_cost_total: float = 0.0
        self._act_cost_total: float = 0.0
        self._total_goals_accum: int = 0
        self._total_nutrients_accum: int = 0
        self._total_toxins_accum: int = 0
        self._build_session()

    def _init_shared_sensory_banks(self) -> None:
        perm_rng = np.random.default_rng([20261129, 94301, self.seed])
        perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        self._shared_bank_perm = (perm[0], perm[1], perm[2])
        tex_rng = np.random.default_rng([20261129, 94307, self.seed])
        self._shared_lm_bank = (
            _make_orthonormal_complex_bank(tex_rng, 24, 8),
            _make_orthonormal_complex_bank(tex_rng, 24, 8),
        )
        cue_rng = np.random.default_rng([20261129, 94407, self.seed])
        self._shared_cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, N_CUE_DIM)

    def _make_world_config(self, preset: str) -> D420WorldConfig:
        is_forage = preset == "foraging_labyrinth"
        is_drift = preset == "slam_drift_arena"
        is_two_room = preset in ("two_room_atlas_A", "two_room_atlas_B")
        is_tmaze = preset == "history_t_maze"
        cue_id = int(self._t_maze_trial_idx % 2)
        is_rev = (self._t_maze_trial_idx // 8) % 2 == 1
        correct_arm = (1 - cue_id) if is_rev else cue_id
        return D420WorldConfig(
            preset=preset,
            rotation_rad=0.0,
            initial_viability=1.35 if is_forage or is_drift else (1.20 if preset == "dynamic_shortcut_maze" else 1.15),
            act_thrust_cost=0.0046 if is_forage else 0.0054,
            starvation_enabled=self.starvation_enabled,
            respawn_goal_on_capture=False,
            respawn_agent_on_goal=False,
            permute_banks=True,
            sigma_odom=0.018 if is_drift else (0.004 if is_tmaze else 0.005),
            sigma_gyro=0.052 if is_drift else (0.010 if is_tmaze else 0.012),
            t_maze_cue_id=cue_id,
            t_maze_correct_arm=correct_arm,
        )

    def _build_session(self) -> None:
        self._init_shared_sensory_banks()
        self._t_maze_trial_idx = 0
        w_cfg = self._make_world_config(self.preset)
        self.world = EgocentricMazeWorld(
            self.seed,
            w_cfg,
            shared_bank_perm=self._shared_bank_perm,
            shared_landmark_bank=self._shared_lm_bank,
            shared_cue_bank=self._shared_cue_bank,
        )
        o_cfg = D420Config(n_sheets=1 if self._single_sheet_forced else 2)
        self.org = EgocentricBellsOrganism(self.seed, o_cfg)
        self._birth_ref = (float(self.world.birth_x), float(self.world.birth_y), float(self.world.birth_heading))

        self.life_number = 1
        self._life_start_step = 0
        self._life_start_goals = 0
        self.life_first_capture_step = None
        self.life1_capture_step = None
        self.life_history = []
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_wave_coh = 0.0
        self._last_wave_angle_world = float(self.world.heading)
        self._last_whisker_max = 0.0
        self._last_onset_pulse = 0.0
        self._think_cost_total = 0.0
        self._act_cost_total = 0.0
        self._total_goals_accum = 0
        self._total_nutrients_accum = 0
        self._total_toxins_accum = 0
        self._last_feelers = self._build_feelers()

    def _record_life_history(self, reason: str) -> None:
        life_steps = max(0, int(self.world.step_count) - self._life_start_step)
        rec = {
            "life": int(self.life_number),
            "preset": str(self.preset),
            "steps": life_steps,
            "first_capture_step": self.life_first_capture_step,
            "reason": str(reason),
            "sheet": int(self.org.active_sheet),
        }
        self.life_history.append(rec)
        if len(self.life_history) > 12:
            self.life_history = self.life_history[-12:]
        if self.life_number == 1 and self.life_first_capture_step is not None and self.life1_capture_step is None:
            self.life1_capture_step = int(self.life_first_capture_step)

    def _start_new_life_keep_memory(self, *, reason: str = "manual") -> None:
        """
        Respawn same organism at Start while KEEPING its learned `body_C`, Hermitian
        landmark bonds (`C_grid_lm`, `C_hd_lm`), 44x44 Atlas (`gx, gy`, `M_bank`),
        Fast/Slow Phase Bells, `W_bell_arm`, and custom user walls intact!
        """
        self._record_life_history(reason)
        self.life_number += 1
        self._life_end_cooldown = 0
        self._life_end_reason = None

        if self.preset == "history_t_maze":
            # Build next T-maze trial with alternating cue, keeping W_bell_arm & bells!
            saved_step = int(self.world.step_count)
            saved_think = int(self.world.think_ticks)
            saved_act = int(self.world.act_ticks)
            saved_goals = int(self.world.goal_captures)
            saved_nuts = int(self.world.nutrient_captures)
            saved_tox = int(self.world.toxin_hits)
            saved_walls = copy.deepcopy(self.world.walls)
            saved_next_wid = int(self.world._next_wall_id)
            self._t_maze_trial_idx += 1
            w_cfg = self._make_world_config("history_t_maze")
            self.world = EgocentricMazeWorld(
                self.seed + 1000 + self._t_maze_trial_idx,
                w_cfg,
                shared_bank_perm=self._shared_bank_perm,
                shared_landmark_bank=self._shared_lm_bank,
                shared_cue_bank=self._shared_cue_bank,
            )
            self.world.walls = saved_walls
            self.world._next_wall_id = saved_next_wid
            self.world.step_count = saved_step
            self.world.think_ticks = saved_think
            self.world.act_ticks = saved_act
            self.world.goal_captures = saved_goals
            self.world.nutrient_captures = saved_nuts
            self.world.toxin_hits = saved_tox
            self.world._update_whiskers()
            self.org.begin_new_t_maze_trial()
            self.org.z_hd = 1.0 + 0.0j
            self.org.z_grid = np.ones(4, dtype=np.complex128)
            self.org._decode_grid_pose()
            self._birth_ref = (float(self.world.x), float(self.world.y), float(self.world.heading))
        else:
            jitter_p = 0.06 if self.preset == "slam_drift_arena" else 0.035
            jitter_a = 0.32 if self.preset == "slam_drift_arena" else 0.18
            self.world.respawn_at_start(
                jitter_pos=jitter_p,
                jitter_ang=jitter_a,
                reset_entities=True,
                reset_viability=True,
            )
            self.org.begin_new_life(clear_fatigue=True)

        self._life_start_step = int(self.world.step_count)
        self._life_start_goals = int(self.world.goal_captures)
        self.life_first_capture_step = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_feelers = self._build_feelers()

    def _switch_two_room(self) -> None:
        """
        Switch `two_room_atlas_A <-> two_room_atlas_B` while KEEPING the organism's
        Multi-Room Atlas (`M=2` sheets), Fast/Slow Phase Bells, Hermitian landmark bonds,
        and learned `body_C` memory 100% intact!
        If currently on a different preset, initializes cleanly into `two_room_atlas_A`.
        """
        if self.preset not in ("two_room_atlas_A", "two_room_atlas_B"):
            self.preset = "two_room_atlas_A"
            self._build_session()
            return

        target_preset = "two_room_atlas_B" if self.preset == "two_room_atlas_A" else "two_room_atlas_A"
        self._record_life_history(f"room_switch->{target_preset[-1]}")
        saved_step = int(self.world.step_count)
        saved_think = int(self.world.think_ticks)
        saved_act = int(self.world.act_ticks)
        saved_goals = int(self.world.goal_captures)
        saved_nuts = int(self.world.nutrient_captures)
        saved_tox = int(self.world.toxin_hits)
        saved_cross = int(self.world.wall_crossings_count)
        saved_ver = int(self.world.ticks_verified_zero_crossings)

        self.preset = target_preset
        w_cfg = self._make_world_config(target_preset)
        room_seed = self.seed * 10 + (32 if target_preset == "two_room_atlas_B" else 31)
        self.world = EgocentricMazeWorld(
            room_seed,
            w_cfg,
            shared_bank_perm=self._shared_bank_perm,
            shared_landmark_bank=self._shared_lm_bank,
            shared_cue_bank=self._shared_cue_bank,
        )
        # Preserve monotonic global counters while placing organism cleanly at Room Start
        self.world.step_count = saved_step
        self.world.think_ticks = saved_think
        self.world.act_ticks = saved_act
        self.world.goal_captures = saved_goals
        self.world.nutrient_captures = saved_nuts
        self.world.toxin_hits = saved_tox
        self.world.wall_crossings_count = saved_cross
        self.world.ticks_verified_zero_crossings = saved_ver
        self.world.respawn_at_start(jitter_pos=0.025, jitter_ang=0.12, reset_entities=True, reset_viability=True)
        # Preserve original Trial-1 birth frame reference (both rooms share Start (0, -0.52, pi/2))
        self.world.birth_x, self.world.birth_y, self.world.birth_heading = self._birth_ref

        self.org.begin_new_life(clear_fatigue=True)
        self.life_number += 1
        self._life_start_step = int(self.world.step_count)
        self._life_start_goals = int(self.world.goal_captures)
        self.life_first_capture_step = None
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_feelers = self._build_feelers()

    # ------------------------------------------------------------------
    # Observatory Helpers: Feelers, Subjective Map, Bells, 144-Node Brain
    # ------------------------------------------------------------------
    def _build_feelers(self) -> list[dict[str, Any]]:
        """
        Trace 3 wave-gradient streamline feelers from the organism's OWN active subjective
        Atlas sheet `m` and anchor them in egocentric world coordinates around the amoeba.
        """
        m = int(self.org.active_sheet)
        v_banks = self.org.read_learned_bank_valences()
        tox_field = np.zeros((self.org.G, self.org.G), dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            if vb < -0.004:
                mag_neg = min(1.0, abs(vb) / 0.045)
                tox_field = np.maximum(tox_field, mag_neg * self.org.M_bank[m, b])
        eff_repel = float(self.org.cfg.fatigue_beta_grad) * self.org.fatigue[m] + 1.65 * tox_field

        # Subjective -> world heading alignment so feelers project out of the amoeba cleanly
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
            n_pts = 11 if f_idx == 0 else 7
            step_len = 0.055
            for s_k in range(n_pts):
                gx_w, gy_w = _nb_bond_weighted_grad(
                    self.org.psi[m], eff_repel, self.org.gx[m], self.org.gy[m],
                    1.0, sx, sy, self.org.L,
                )
                g_mag = math.hypot(gx_w, gy_w)
                if s_k == 0 and f_idx == 0:
                    primary_coh = min(1.0, math.tanh(0.85 * g_mag))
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
                pts.append([round(px, 4), round(py, 4)])
            feelers.append({
                "id": f_idx,
                "selected": (f_idx == 0),
                "energy": round(-primary_coh if f_idx == 0 else -0.4 * primary_coh, 3),
                "points": pts,
            })
        self._last_wave_coh = float(primary_coh)
        return feelers

    def _compute_subjective_map(self) -> dict[str, Any]:
        """
        Extract full `44 x 44` active Atlas sheet (`gx, gy` wall scars, `psi` wave field,
        learned positive food memory `M_pos`, learned negative toxin sinks `M_neg`) plus
        the organism's internal grid-oscillator pose estimate vs true world pose.
        """
        m = int(self.org.active_sheet)
        G = int(self.org.G)

        # 1. Discovered wall scars: max bond depression (1 - g) incident on each cell
        wall_scars = np.zeros((G, G), dtype=np.float64)
        dx_dep = 1.0 - self.org.gx[m]
        dy_dep = 1.0 - self.org.gy[m]
        wall_scars[:-1, :] = np.maximum(wall_scars[:-1, :], dx_dep)
        wall_scars[1:, :] = np.maximum(wall_scars[1:, :], dx_dep)
        wall_scars[:, :-1] = np.maximum(wall_scars[:, :-1], dy_dep)
        wall_scars[:, 1:] = np.maximum(wall_scars[:, 1:], dy_dep)

        # 2. Log-compressed screened-Helmholtz wave resonance field (phi * psi)
        res = self.org.phi[m] * self.org.psi[m]
        rmax = float(np.max(res))
        if rmax > 1e-28:
            psi_norm = np.clip(
                (np.log(res + 1e-30) - math.log(rmax * 1e-5 + 1e-30)) / (math.log(1e5) + 1e-9),
                0.0,
                1.0,
            )
        else:
            psi_norm = np.zeros((G, G), dtype=np.float64)

        # 3. Learned Positive Food Memory (M_pos) & Learned Negative Toxin Sinks (M_neg)
        #    Strictly gated by the organism's OWN EP-learned `body_C` bank valences!
        v_banks = self.org.read_learned_bank_valences()
        m_pos = np.zeros((G, G), dtype=np.float64)
        m_neg = np.zeros((G, G), dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            if vb > 0.004:
                w_p = min(1.0, vb / 0.045)
                m_pos = np.maximum(m_pos, w_p * self.org.M_bank[m, b])
            elif vb < -0.004:
                w_n = min(1.0, abs(vb) / 0.045)
                m_neg = np.maximum(m_neg, w_n * self.org.M_bank[m, b])

        bx, by, bhd = self._birth_ref
        est_x, est_y = _subj_to_world(float(self.org.x_hat), float(self.org.y_hat), bx, by, bhd)
        est_hd = _wrap_angle(bhd + float(self.org.theta_hat))
        pose_err = math.hypot(est_x - float(self.world.x), est_y - float(self.world.y))
        hd_err = abs(_wrap_angle(est_hd - float(self.world.heading)))

        # Sparse full-resolution 44x44 active cells inside visible dish:
        # Each entry: [i, j, wall_scar, psi, m_pos, m_neg]
        cb = math.cos(bhd)
        sb = math.sin(bhd)
        L = float(self.org.L)
        dx = float(self.org.dx)
        r_lim = float(self.world.cfg.dish_radius) + 0.05
        cells: list[list[int | float]] = []
        n_scar = 0
        n_pos = 0
        n_neg = 0
        for i in range(G):
            sx = -L + (float(i) + 0.5) * dx
            for j in range(G):
                sy = -L + (float(j) + 0.5) * dx
                wx = bx + sx * cb - sy * sb
                wy = by + sx * sb + sy * cb
                if wx * wx + wy * wy > r_lim * r_lim:
                    continue
                ws = float(wall_scars[i, j])
                ps = float(psi_norm[i, j])
                mp = float(m_pos[i, j])
                mn = float(m_neg[i, j])
                ws_q = 0 if ws < 0.16 else round(ws, 2)
                ps_q = 0 if ps < 0.28 else round(ps, 2)
                mp_q = 0 if mp < 0.12 else round(mp, 2)
                mn_q = 0 if mn < 0.12 else round(mn, 2)
                if ws_q != 0:
                    n_scar += 1
                if mp_q != 0:
                    n_pos += 1
                if mn_q != 0:
                    n_neg += 1
                if ws_q != 0 or ps_q != 0 or mp_q != 0 or mn_q != 0:
                    cells.append([i, j, ws_q, ps_q, mp_q, mn_q])

        mean_open = 0.5 * (float(np.mean(self.org.gx[m])) + float(np.mean(self.org.gy[m])))

        return {
            "grid_n": G,
            "map_half_extent": round(L, 4),
            "birth_x": round(bx, 4),
            "birth_y": round(by, 4),
            "birth_heading": round(bhd, 4),
            "active_sheet": m,
            "n_sheets": int(self.org.M),
            "est_x": round(est_x, 4),
            "est_y": round(est_y, 4),
            "est_hd": round(est_hd, 4),
            "est_x_subj": round(float(self.org.x_hat), 4),
            "est_y_subj": round(float(self.org.y_hat), 4),
            "est_hd_subj": round(float(self.org.theta_hat), 4),
            "slam_pose_err": round(pose_err, 4),
            "slam_hd_err": round(hd_err, 4),
            "mean_bond_open": round(mean_open, 4),
            "n_scar_cells": int(n_scar),
            "n_pos_cells": int(n_pos),
            "n_neg_cells": int(n_neg),
            "cells": cells,
        }

    def _compute_bells_summary(self) -> dict[str, Any]:
        """Summarize 6-Band Fast/Slow Power-Law Phase Bells (`tau = 3..729`) & context gains."""
        bands: list[dict[str, Any]] = []
        for b in range(N_BELL_BANDS):
            still_norm = float(np.linalg.norm(self.org.bell_still[b]))
            still_energy = math.tanh(still_norm / (0.85 * (1.0 + 0.38 * b)))
            bp = self.org.bell_phase[b]
            abs_sum = float(np.sum(np.abs(bp)))
            if abs_sum > 1e-12:
                vec_sum = complex(np.sum(bp))
                coh = (abs(vec_sum) / abs_sum) * min(1.0, abs_sum / 0.12)
                ang = math.atan2(vec_sum.imag, vec_sum.real)
            else:
                coh = 0.0
                ang = 0.0
            bands.append({
                "band": b,
                "tau": int(BELL_TAUS[b]),
                "still_energy": round(_clamp01(still_energy), 3),
                "phase_coherence": round(_clamp01(coh), 3),
                "phase_angle": round(ang, 3),
            })
        gain_a = float(self.org.last_sheet_gains[0])
        gain_b = float(self.org.last_sheet_gains[1]) if len(self.org.last_sheet_gains) > 1 else 1.0
        act_a = float(self.org.sheet_act[0])
        act_b = float(self.org.sheet_act[1]) if len(self.org.sheet_act) > 1 else 0.0
        imp_a = float(self.org.sheet_imprint_energy[0])
        imp_b = float(self.org.sheet_imprint_energy[1]) if len(self.org.sheet_imprint_energy) > 1 else 0.0
        return {
            "bands": bands,
            "dep_res_mean": round(float(np.mean(self.org.dep_res)), 3),
            "context_gains": [round(gain_a, 3), round(gain_b, 3)],
            "sheet_act": [round(act_a, 3), round(act_b, 3)],
            "sheet_imprint": [round(imp_a, 3), round(imp_b, 3)],
            "active_sheet": int(self.org.active_sheet),
            "n_sheets": int(self.org.M),
            "sheet_switches": int(self.org.sheet_switch_count),
            "wc_norm": round(float(np.linalg.norm(self.org.z_wc)), 3),
            "ablated": bool(self.org.bells_ablation_zero),
        }

    def _compute_energy(self) -> float:
        z = self.org.z_body
        a2 = np.abs(z) ** 2
        e_pot = -0.5 * float(np.sum(EXCITABILITY_BODY * a2)) - 0.25 * float(np.sum(CUBIC_BODY * a2 * a2))
        e_coup = -0.5 * float(np.real(np.vdot(z, self.org.body_C @ z)))
        e_drv = -float(np.real(np.vdot(z, self.org._last_drive)))
        return float(e_pot + e_coup + e_drv)

    def _build_brain_snapshot(self, bells_summary: dict[str, Any]) -> dict[str, Any]:
        """Exact 144-oscillator canonical `d414`-compatible brain snapshot for `brain3d.js`."""
        wc_norm = float(np.linalg.norm(self.org.z_wc))
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        m_act = int(self.org.active_sheet)
        bands = bells_summary["bands"]

        # Choose live constellation highlight type
        if self._last_onset_pulse > 0.26:
            active_type = "sensory_onset"
            active_intensity = self._last_onset_pulse
        elif wc_norm > 0.32 or (self.org.M > 1 and m_act == 1):
            active_type = "working_context"
            active_intensity = max(min(1.0, wc_norm), 0.55 if m_act == 1 else 0.0)
        elif self.org.last_mode == "think":
            active_type = "projective_rollout"
            active_intensity = max(0.35, self._last_wave_coh)
        elif elig_norm > 0.18:
            active_type = "eligibility"
            active_intensity = min(1.0, elig_norm / 1.5)
        else:
            active_type = "memory"
            active_intensity = max(0.22, self._last_wave_coh * 0.65)

        # Build 16 manifold oscillators: z_hd (0), z_grid[0..3] (1..4), sheets (5..6), directional wave (7..15)
        z_manifold = np.zeros(N_MANIFOLD, dtype=np.complex128)
        z_manifold[0] = self.org.z_hd
        z_manifold[1:5] = self.org.z_grid[0:4]
        z_manifold[5] = float(self.org.sheet_act[0]) * np.exp(1j * 0.5)
        z_manifold[6] = (float(self.org.sheet_act[1]) if self.org.M > 1 else 0.0) * np.exp(-1j * 0.5)
        for k in range(9):
            bin_a = 2.0 * math.pi * k / 9.0
            amp_k = 0.20 + 0.85 * max(0.0, math.cos(bin_a - self._last_wave_angle_world)) * (0.4 + 0.6 * self._last_wave_coh)
            z_manifold[7 + k] = amp_k * np.exp(1j * (self._last_wave_angle_world + 0.2 * math.sin(bin_a)))

        oscillators: list[dict[str, Any]] = []
        active_ids: list[int] = []
        for oid in range(N_TOTAL_NODES):
            if oid < N_SENSORY:
                z = self.org.z_body[oid]
                mod = "sensory"
                p_onset = self._last_onset_pulse if oid >= 12 else 0.0
                p_wc = 0.0
                p_elig = 0.0
                p_roll = 0.0
                p_mem = 0.0
            elif oid < FIRST_HIDDEN:
                z = self.org.z_body[oid]
                mod = "motor"
                p_onset = 0.0
                p_wc = 0.0
                p_elig = min(1.0, elig_norm * 0.55)
                p_roll = self._last_wave_coh if self.org.last_mode == "act" else 0.35 * self._last_wave_coh
                p_mem = 0.0
            elif oid < N_BODY:
                z = self.org.z_body[oid]
                mod = "hidden"
                h_rel = oid - FIRST_HIDDEN
                p_onset = self._last_onset_pulse if h_rel >= 24 else 0.0
                p_wc = float(self.org.z_wc[h_rel]) if h_rel < len(self.org.z_wc) else 0.0
                p_elig = min(1.0, elig_norm * 0.45)
                p_roll = 0.0
                p_mem = 0.45 * p_wc
            elif oid < PM_START:
                mi = oid - MANIFOLD_START
                z = z_manifold[mi]
                mod = "manifold"
                p_onset = 0.0
                p_wc = float(self.org.sheet_act[m_act]) if mi in (5, 6) else 0.0
                p_elig = 0.0
                p_roll = min(1.0, float(abs(z)))
                p_mem = self._last_wave_coh
            else:
                pi = oid - PM_START
                b_idx = _BELL_NODE_BAND[pi]
                b_info = bands[b_idx]
                slot_idx = (pi * 3) % 64
                bp_val = self.org.bell_phase[b_idx, slot_idx]
                bs_val = float(self.org.bell_still[b_idx, slot_idx])
                ph_b = float(np.angle(bp_val)) if abs(bp_val) > 1e-8 else float(b_info["phase_angle"]) + pi * 0.31
                amp_b = 0.16 + 0.95 * float(b_info["still_energy"]) + 0.35 * min(1.0, bs_val)
                z = amp_b * complex(math.cos(ph_b), math.sin(ph_b))
                mod = "pacemaker"
                p_onset = 0.0
                p_wc = float(b_info["still_energy"]) if b_idx in (1, 2, 3, 4) else 0.0
                p_elig = 0.0
                p_roll = 0.0
                p_mem = float(b_info["still_energy"])

            in_c = (
                (active_type == "sensory_onset" and p_onset > 0.22)
                or (active_type == "working_context" and (p_wc > 0.30 or (mod == "manifold" and (oid - MANIFOLD_START) in (5, 6))))
                or (active_type == "projective_rollout" and mod == "manifold")
                or (active_type == "eligibility" and mod == "motor")
            )
            if in_c:
                active_ids.append(oid)

            oscillators.append({
                "id": oid,
                "module": mod,
                "pos": _BRAIN_POS3D[oid],
                "phase": round(float(np.angle(z)), 3),
                "amp": round(float(min(2.0, abs(z))), 3),
                "pulse_onset": round(float(p_onset), 3),
                "pulse_wc": round(float(p_wc), 3),
                "pulse_elig": round(float(p_elig), 3),
                "pulse_rollout": round(float(p_roll), 3),
                "pulse_memory": round(float(p_mem), 3),
            })

        # Build live structural & learned EP edges (crisp non-saturating filament density!)
        edges: list[dict[str, Any]] = []
        mh_candidates: list[tuple[float, dict[str, Any]]] = []
        sh_candidates: list[tuple[float, dict[str, Any]]] = []
        for i in range(N_BODY):
            for j in range(i + 1, N_BODY):
                w = float(abs(self.org.body_C[i, j]))
                if w > 0.03:
                    el = float(abs(self.org.elig_ep[i, j]))
                    is_mh = (N_SENSORY <= i < FIRST_HIDDEN and j >= FIRST_HIDDEN)
                    c_real = float(self.org.body_C[i, j].real)
                    c4d = round(max(-0.008, min(0.008, c_real * 0.025)), 4) if is_mh else 0.0
                    rec = {
                        "i": i,
                        "j": j,
                        "weight": round(min(0.95, w * (1.25 if is_mh else 0.75)), 3),
                        "elig": round(min(0.65, el * 0.45), 3),
                        "c4_delta": c4d,
                        "torque": round(float(np.angle(self.org.body_C[i, j])), 3),
                        "constellation_id": 2 if is_mh else 1,
                    }
                    if is_mh:
                        mh_candidates.append((w, rec))
                    else:
                        sh_candidates.append((w, rec))
        sh_candidates.sort(key=lambda item: item[0], reverse=True)
        mh_candidates.sort(key=lambda item: item[0], reverse=True)
        edges.extend(r for _, r in sh_candidates[:24])
        edges.extend(r for _, r in mh_candidates[:28])
        # SLAM / Wave Manifold -> Motor live steering links (every 2nd node for airy spacing)
        for k in range(0, N_MANIFOLD, 2):
            amp = float(abs(z_manifold[k]))
            if amp > 0.36:
                edges.append({
                    "i": MANIFOLD_START + k,
                    "j": N_SENSORY + k,
                    "weight": round(min(0.85, amp * 0.75), 3),
                    "elig": round(self._last_wave_coh * 0.5, 3),
                    "c4_delta": 0.0,
                    "torque": round(float(np.angle(z_manifold[k])), 3),
                    "constellation_id": 3,
                })
        # Phase Bells -> SLAM/Sheet Manifold context links (6 representative band anchors)
        band_anchor_offsets = (0, 11, 22, 33, 44, 54)
        for b_idx, off in enumerate(band_anchor_offsets):
            en = float(bands[b_idx]["still_energy"])
            if en > 0.08:
                target_m = MANIFOLD_START + (5 + m_act if b_idx in (1, 2, 3, 4) else b_idx % 5)
                edges.append({
                    "i": PM_START + off,
                    "j": target_m,
                    "weight": round(min(0.85, 0.25 + 0.65 * en), 3),
                    "elig": round(en * 0.5, 3),
                    "c4_delta": 0.0,
                    "torque": round(float(bands[b_idx]["phase_angle"]), 3),
                    "constellation_id": 4,
                })

        edges = edges[:72]
        return {
            "oscillators": oscillators,
            "edges": edges,
            "constellations": {
                "active_type": active_type,
                "node_ids": active_ids,
                "intensity": round(float(active_intensity), 3),
            },
        }

    def _build_dish_snapshot(
        self,
        subjective_map: dict[str, Any],
        bells_summary: dict[str, Any],
    ) -> dict[str, Any]:
        """Build complete `d414`-compatible dish snapshot with Stage 5A walls, landmarks & head-map."""
        w_range = float(self.world.cfg.whisker_range)
        w_dists = np.asarray(self.world._whisker_dists, dtype=np.float64)
        w_contacts = np.clip(1.0 - w_dists / max(1e-6, w_range), 0.0, 1.0)
        motor_amps = np.abs(self.org.z_body[N_SENSORY:FIRST_HIDDEN])
        motor_phases = np.angle(self.org.z_body[N_SENSORY:FIRST_HIDDEN])
        spd = math.hypot(self._last_vel[0], self._last_vel[1])
        mode_str = "starved" if self.world.starved else str(self.org.last_mode)

        contour = _compute_contour_radii(
            float(self.world.cfg.amoeba_radius),
            motor_amps,
            motor_phases,
            mode_str,
            spd / max(1e-6, float(self.world.cfg.thrust_step_speed)),
            float(self.world.viability),
            w_contacts,
        )

        ox, oy = float(self.world.x), float(self.world.y)
        hd = float(self.world.heading)
        whisker_rays = []
        for k in range(N_WHISKERS):
            ang = hd + float(BODY_RAY_ANGLES[k])
            dk = float(w_dists[k])
            whisker_rays.append({
                "x1": round(ox, 4),
                "y1": round(oy, 4),
                "x2": round(ox + dk * math.cos(ang), 4),
                "y2": round(oy + dk * math.sin(ang), 4),
                "contact": round(float(w_contacts[k]), 3),
            })

        # Unlabeled local landmark anchors (with subtle grain angle & active sensing intensity!)
        r_lm = float(self.world.cfg.landmark_range)
        landmarks_vis = []
        for lm in self.world.landmarks:
            lx, ly = float(lm["x"]), float(lm["y"])
            dist = math.hypot(lx - ox, ly - oy)
            sensed = 0.0
            if dist <= r_lm and not self.world._line_blocked_by_walls(ox, oy, lx, ly):
                sensed = math.exp(-(dist * dist) / (2.0 * 0.13 * 0.13))
            landmarks_vis.append({
                "id": int(lm["id"]),
                "x": round(lx, 4),
                "y": round(ly, 4),
                "grain_ang": round(float(lm["grain_ang"]), 3),
                "sensed": round(float(sensed), 3),
            })

        entities_vis = []
        for e in self.world.entities:
            entities_vis.append({
                "id": int(e["id"]),
                "kind": str(e["kind"]),
                "bank": int(e["bank"]),
                "x": round(float(e["x"]), 4),
                "y": round(float(e["y"]), 4),
                "radius": 0.048 if e["kind"] == "goal" else 0.042,
                "active": bool(e.get("active", True)),
                "cooldown": int(e.get("cooldown", 0)),
            })

        walls_vis = [
            {
                "id": int(w["id"]),
                "x1": round(float(w["x1"]), 4),
                "y1": round(float(w["y1"]), 4),
                "x2": round(float(w["x2"]), 4),
                "y2": round(float(w["y2"]), 4),
                "thickness": round(float(w["thickness"]), 4),
                "is_shortcut": bool(w.get("is_shortcut", False)),
                "active": True,
            }
            for w in self.world.walls
            if w.get("active", True)
        ]

        return {
            "domain_half_extent": 1.0,
            "dish_radius": float(self.world.cfg.dish_radius),
            "manifold_mode": "matched",
            "preset": str(self.preset),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "starved": bool(self.world.starved),
            "walls": walls_vis,
            "landmarks": landmarks_vis,
            "whisker_rays": whisker_rays,
            "amoeba": {
                "x": round(ox, 4),
                "y": round(oy, 4),
                "vx": round(float(self._last_vel[0]), 4),
                "vy": round(float(self._last_vel[1]), 4),
                "heading": round(hd, 4),
                "speed": round(spd, 4),
                "radius": float(self.world.cfg.amoeba_radius),
                "mode": mode_str,
                "viability": round(float(self.world.viability), 4),
                "starved": bool(self.world.starved),
                "contour_radii": contour,
            },
            "entities": entities_vis,
            "feelers": self._last_feelers,
            "subjective_map": subjective_map,
            "bells_summary": bells_summary,
        }

    def _build_frame(self) -> dict[str, Any]:
        subjective_map = self._compute_subjective_map()
        bells_summary = self._compute_bells_summary()
        dish = self._build_dish_snapshot(subjective_map, bells_summary)
        brain = self._build_brain_snapshot(bells_summary)
        const = brain["constellations"]
        const_set = set(int(i) for i in const.get("node_ids", []))
        nodes = [_node_from_osc(o, const_set) for o in brain["oscillators"]]
        edges = list(brain["edges"])

        v_raw = self.org.read_learned_bank_valences()
        rtb = self.world.role_to_bank
        learned_valences = {
            "goal": round(float(v_raw[rtb["goal"]]), 4),
            "nutrient": round(float(v_raw[rtb["nutrient"]]), 4),
            "toxin": round(float(v_raw[rtb["toxin"]]), 4),
        }
        wc_norm = float(np.linalg.norm(self.org.z_wc))
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        life_step = max(0, int(self.world.step_count) - self._life_start_step)
        speedup = (
            round(float(self.life1_capture_step) / float(self.life_first_capture_step), 2)
            if self.life1_capture_step is not None
            and self.life_first_capture_step is not None
            and self.life_first_capture_step > 0
            and self.life_number >= 2
            else None
        )
        replay = {"active": False, "index": 0, "total": 0}
        telemetry: dict[str, Any] = {
            "organism_id": self.organism_id,
            "source_mode": self.source_mode,
            "seed": int(self.seed),
            "preset": str(self.preset),
            "step": int(self.world.step_count),
            "life_step": int(life_step),
            "t": round(float(self.world.step_count) * float(self.world.cfg.dt_world), 4),
            "mode": "starved" if self.world.starved else str(self.org.last_mode),
            "paused": bool(self.paused),
            "speed": round(float(self.speed), 3),
            "coherence": round(float(self._last_wave_coh), 4),
            "energy": round(float(self._compute_energy()), 4),
            "fhn_flux": round(float(np.max(self.org.fatigue[self.org.active_sheet])), 4),
            "viability": round(float(self.world.viability), 4),
            "starved": bool(self.world.starved),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "auto_respawn_keep_memory": bool(self.auto_respawn_keep_memory),
            "think_cost": round(float(self._think_cost_total), 4),
            "act_cost": round(float(self._act_cost_total), 4),
            "think_ticks": int(self.world.think_ticks),
            "act_ticks": int(self.world.act_ticks),
            "plan_success_rate": round(float(self._last_wave_coh), 4),
            "wc_norm": round(wc_norm, 4),
            "elig_norm": round(elig_norm, 4),
            "c4_mean_weight": round(float(np.mean([e["weight"] for e in edges])) if edges else 0.0, 4),
            "c4_edge_count": len(edges),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "wall_crossings": int(self.world.wall_crossings_count),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "bond_cut_l1": round(float(self.org.total_bond_cut_l1), 2),
            "bond_grow_l1": round(float(self.org.total_bond_grow_l1), 2),
            "ep_updates_count": int(self.org.ep_updates_count),
            "arm_ep_updates_count": int(self.org.arm_ep_updates_count),
            "active_sheet": int(self.org.active_sheet),
            "n_sheets": int(self.org.M),
            "sheet_switches": int(self.org.sheet_switch_count),
            "slam_pose_err": float(subjective_map["slam_pose_err"]),
            "slam_hd_err": float(subjective_map["slam_hd_err"]),
            "learned_valences": learned_valences,
            "raw_bank_valences": [round(float(v), 4) for v in v_raw],
            "bells_summary": bells_summary,
            "life_number": int(self.life_number),
            "life_first_capture_step": self.life_first_capture_step,
            "life1_capture_step": self.life1_capture_step,
            "life_speedup": speedup,
            "life_history": list(self.life_history[-6:]),
            "life_transition": self._life_end_reason,
            "t_maze_trial": int(self._t_maze_trial_idx + 1) if self.preset == "history_t_maze" else 0,
            "t_maze_cue_id": int(self.world.cfg.t_maze_cue_id) if self.preset == "history_t_maze" else -1,
            "t_maze_correct": self.world.t_maze_correct,
            "ep_invariant_ok": bool(
                self.org.lyapunov_violations == 0
                and self.org.max_hermiticity_err <= 1e-12
                and self.world.wall_crossings_count == 0
            ),
            "interventions": {
                "wc_zero": bool(self.org.bells_ablation_zero),
                "manifold_mode": "matched",
                "elig_zero": bool(not self.org.cfg.ep_enabled),
                "landmark_slam": bool(self.org.cfg.enable_landmark_coupling),
                "ep_enabled": bool(self.org.cfg.ep_enabled),
                "bells_ablation": bool(self.org.bells_ablation_zero),
                "single_sheet": bool(self.org.M == 1),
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
        # Handle short visual pause after Goal Capture, T-Maze Choice, or Starvation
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
        w_range = float(obs["whisker_range"])
        w_max = max(0.0, 1.0 - min(float(v) for v in obs["whiskers"]) / max(1e-6, w_range))
        self._last_onset_pulse = _clamp01(2.2 * (w_max - self._last_whisker_max))
        self._last_whisker_max = 0.65 * self._last_whisker_max + 0.35 * w_max

        dec = self.org.step(obs)
        cons = self.world.apply_action(dec)
        self.org.observe_consequence(cons)

        dt = max(1e-6, float(self.world.cfg.dt_world))
        self._last_vel = ((float(self.world.x) - prev_x) / dt, (float(self.world.y) - prev_y) / dt)
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        if cons["mode"] == "think":
            self._think_cost_total += float(cons["cost"])
        elif cons["mode"] == "act":
            self._act_cost_total += float(cons["cost"])

        # Track first goal capture within current life
        life_goals = int(self.world.goal_captures) - self._life_start_goals
        if self.life_first_capture_step is None and life_goals >= 1:
            self.life_first_capture_step = max(1, int(self.world.step_count) - self._life_start_step)
            if self.life_number == 1 and self.life1_capture_step is None:
                self.life1_capture_step = int(self.life_first_capture_step)

        # Trigger short celebration/starvation pause for multi-life auto-respawn
        if self.world.starved:
            self._life_end_reason = "starved"
            self._life_end_cooldown = 0
        elif self.preset == "history_t_maze" and self.world.t_maze_choice is not None:
            self._life_end_reason = "t_maze_choice"
            self._life_end_cooldown = 0
        elif self.auto_respawn_keep_memory and life_goals >= 1:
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

    # ------------------------------------------------------------------
    # Interactive World & Causal Ablation Commands
    # ------------------------------------------------------------------
    def _add_wall_unlocked(self, x1: float, y1: float, x2: float, y2: float) -> None:
        _require(len(self.world.walls) < MAX_WALLS, f"Maximum wall limit ({MAX_WALLS}) reached")
        lim = float(self.world.cfg.dish_radius) - 0.03
        cx1 = max(-lim, min(lim, x1))
        cy1 = max(-lim, min(lim, y1))
        cx2 = max(-lim, min(lim, x2))
        cy2 = max(-lim, min(lim, y2))
        _require(math.hypot(cx2 - cx1, cy2 - cy1) >= 0.04, "Wall segment too short")
        seg = {
            "id": int(self.world._next_wall_id),
            "x1": float(cx1),
            "y1": float(cy1),
            "x2": float(cx2),
            "y2": float(cy2),
            "thickness": float(self.world.cfg.wall_half_thickness),
            "is_shortcut": False,
            "active": True,
        }
        self.world._next_wall_id += 1
        self.world.walls.append(seg)
        self.world._update_whiskers()

    def _erase_wall_unlocked(self, x: float, y: float, radius: float) -> None:
        best_idx = -1
        best_d = float(radius)
        for idx, w in enumerate(self.world.walls):
            if not w.get("active", True):
                continue
            d, _, _ = _point_to_segment(x, y, float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]))
            if d < best_d:
                best_d = d
                best_idx = idx
        if best_idx >= 0:
            self.world.walls.pop(best_idx)
            self.world._update_whiskers()

    def _move_goal_unlocked(self, x: float, y: float) -> None:
        lim = float(self.world.cfg.dish_radius) - 0.08
        r = math.hypot(x, y)
        if r > lim and r > 1e-8:
            x *= lim / r
            y *= lim / r
        for e in self.world.entities:
            if e["kind"] == "goal":
                e["x"] = float(x)
                e["y"] = float(y)
                e["active"] = True
                break
        for e in self.world._initial_entities:
            if e["kind"] == "goal":
                e["x"] = float(x)
                e["y"] = float(y)
                e["active"] = True
                break

    def _flip_entity_unlocked(self, eid: int | None) -> None:
        if eid is None:
            self.world.flip_nutrient_toxin_polarity()
            return
        for ent_list in (self.world.entities, self.world._initial_entities):
            for e in ent_list:
                if int(e["id"]) == int(eid):
                    if e["kind"] == "nutrient":
                        e["kind"] = "toxin"
                        e["value"] = float(self.world.cfg.toxin_penalty)
                        e["bank"] = int(self.world.role_to_bank["toxin"])
                    elif e["kind"] == "toxin":
                        e["kind"] = "nutrient"
                        e["value"] = float(self.world.cfg.nutrient_gain)
                        e["bank"] = int(self.world.role_to_bank["nutrient"])
                    e["active"] = True
                    e["cooldown"] = 0

    def _toggle_shortcut_unlocked(self) -> None:
        if not self.world.open_shortcut_gate():
            for w in self.world.walls:
                if w.get("is_shortcut", False):
                    w["active"] = True
        self.world._update_whiskers()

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
                self.speed = max(0.1, min(8.0, sp))
            elif name == "set_preset":
                p_name = str(params.get("preset", "foraging_labyrinth"))
                _require(p_name in MAZE_PRESETS, f"Unknown preset: {p_name!r}")
                self.preset = p_name
                self._build_session()
            elif name == "new_maze":
                self.seed = (self.seed + 1) % (MAX_SEED - 1)
                self._build_session()
            elif name == "switch_room":
                self._switch_two_room()
            elif name == "new_trial":
                self._start_new_life_keep_memory(reason="manual")
            elif name == "reset":
                if "seed" in params and params["seed"] is not None:
                    s_val = int(params["seed"])
                    _require(0 <= s_val <= MAX_SEED, "seed out of range")
                    self.seed = s_val
                self._single_sheet_forced = False
                self._build_session()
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
                    self.world.viability = 1.0
                    if self._life_end_reason == "starved":
                        self._life_end_reason = None
                        self._life_end_cooldown = 0
            elif name == "add_wall":
                x1 = _require_finite(params.get("x1"), "x1")
                y1 = _require_finite(params.get("y1"), "y1")
                x2 = _require_finite(params.get("x2"), "x2")
                y2 = _require_finite(params.get("y2"), "y2")
                self._add_wall_unlocked(x1, y1, x2, y2)
            elif name == "erase_wall":
                x = _require_finite(params.get("x"), "x")
                y = _require_finite(params.get("y"), "y")
                rad = _require_finite(params.get("radius", 0.14), "radius")
                self._erase_wall_unlocked(x, y, max(0.05, min(0.32, rad)))
            elif name == "move_goal":
                x = _require_finite(params.get("x"), "x")
                y = _require_finite(params.get("y"), "y")
                self._move_goal_unlocked(x, y)
            elif name == "flip_entity":
                eid = params.get("id", None)
                self._flip_entity_unlocked(int(eid) if eid is not None else None)
            elif name == "toggle_shortcut":
                self._toggle_shortcut_unlocked()
            elif name == "set_landmark_slam":
                en = bool(params.get("enabled", True))
                self.org.cfg.enable_landmark_coupling = en
            elif name == "set_ep_enabled":
                en = bool(params.get("enabled", True))
                self.org.cfg.ep_enabled = en
                if not en:
                    self.org.elig_ep.fill(0.0)
                    self.org.elig_arm.fill(0.0)
            elif name == "set_bells_ablation":
                en = bool(params.get("enabled", False))
                self.org.bells_ablation_zero = en
                if en:
                    self.org.zero_bells_and_wc_now()
            elif name == "set_single_sheet":
                en = bool(params.get("enabled", False))
                self._single_sheet_forced = en
                if en:
                    self.org.M = 1
                    self.org.cfg.n_sheets = 1
                    self.org.active_sheet = 0
                    self.org.sheet_act[0] = 1.0
                    if len(self.org.sheet_act) > 1:
                        self.org.sheet_act[1] = 0.0
                else:
                    if self.org.gx.shape[0] >= 2:
                        self.org.M = 2
                        self.org.cfg.n_sheets = 2
                    else:
                        # Rebuild cleanly with 2 sheets if initialized with 1
                        self._build_session()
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
                "active_sheet": int(self.org.active_sheet),
                "paused": bool(self.paused),
                "speed": round(float(self.speed), 3),
                "lyapunov_violations": int(self.org.lyapunov_violations),
                "wall_crossings": int(self.world.wall_crossings_count),
                "replay": {"active": False, "index": 0, "total": 0},
            }


class JsonlReplayAdapter(ObservatoryAdapter):
    """Deterministic scrubber over recorded `.jsonl` observatory trajectories."""

    def __init__(self, frames: list[dict[str, Any]], label: str = "replay.jsonl") -> None:
        _require(len(frames) > 0, "Replay must contain at least 1 frame")
        self.frames = frames
        self.label = str(label)
        self.index = 0
        self.organism_id = str(frames[0].get("organism_id", "d420_egocentric_bells_maze"))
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
            _require(isinstance(obj, dict), f"Replay line {idx} is not a JSON object")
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
            fr["telemetry"]["speed"] = round(float(self.speed), 3)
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
            self.speed = max(0.1, min(8.0, sp))
        elif name == "reset":
            self.index = 0
        return self._current()

    def get_health(self) -> dict[str, Any]:
        return {
            "ok": True,
            "organism_id": self.organism_id,
            "source_mode": "replay",
            "paused": bool(self.paused),
            "speed": round(float(self.speed), 3),
            "replay": {"active": True, "index": int(self.index), "total": len(self.frames), "label": self.label},
        }


def generate_slam_bells_replay(
    out_path: Path | None = None,
    seed: int = 42011,
) -> dict[str, Any]:
    """
    Generate the 120-frame Stage 5A showcase replay (`artifacts/d420_slam_bells_replay.jsonl`):
      - Frames   0..24: `foraging_labyrinth` Life 1 (blank-slate wall cutting & EP learning)
      - Frames  25..49: `foraging_labyrinth` Life 2 (Keep-Memory respawn mastery!)
      - Frames  50..69: `two_room_atlas_A` (imprinting Room A Sheet 0 landmarks & bells)
      - Frames  70..89: `two_room_atlas_B` (`switch_room` keep memory -> recruits Sheet 1!)
      - Frames  90..104: `two_room_atlas_A` Return (`switch_room` -> slow bells snap back to Sheet 0!)
      - Frames 105..119: `history_t_maze` (transient entrance cue -> Phase Bells + `z_wc` -> cued arm!)
    Validates ALL 120 frames read-only against `d414_resonant_amoeba_observatory/observatory_adapter.py`.
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d420_slam_bells_replay.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    frames: list[dict[str, Any]] = []
    global_step = 0

    def _append_frame(fr: dict[str, Any]) -> None:
        nonlocal global_step
        fr["telemetry"]["step"] = int(global_step)
        fr["telemetry"]["t"] = round(global_step * 0.05, 4)
        # Compact canonical JSONL envelope (eliminates duplicate `dish`/`brain` copies while
        # remaining 100% natively valid against `d414::normalize_frame_record` AND < 8 MiB!)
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

    # Chapter 1 & 2: Foraging Labyrinth Life 1 -> Auto-Respawn Keep Memory Life 2
    ad_forage = D420ObservatoryAdapter(seed=seed, preset="foraging_labyrinth", starvation_enabled=True, auto_respawn_keep_memory=True)
    for _ in range(25):
        _append_frame(ad_forage.step(2))
    if ad_forage.life_number < 2:
        ad_forage.apply_intervention("new_trial", {})
    for _ in range(25):
        _append_frame(ad_forage.step(2))

    # Chapter 3, 4, 5: Multi-Room Atlas (Room A -> Room B -> Room A Return) keeping memory!
    ad_rooms = D420ObservatoryAdapter(seed=seed, preset="two_room_atlas_A", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(20):
        _append_frame(ad_rooms.step(8))
    ad_rooms.apply_intervention("switch_room", {})
    for _ in range(20):
        _append_frame(ad_rooms.step(8))
    ad_rooms.apply_intervention("switch_room", {})
    for _ in range(15):
        _append_frame(ad_rooms.step(3))

    # Chapter 6: History-Fork Memory T-Maze
    ad_tmaze = D420ObservatoryAdapter(seed=seed, preset="history_t_maze", starvation_enabled=True, auto_respawn_keep_memory=True)
    for _ in range(15):
        _append_frame(ad_tmaze.step(2))

    _require(len(frames) == 120, f"Expected 120 replay frames, got {len(frames)}")
    with out_path.open("w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, separators=(",", ":"), allow_nan=False) + "\n")

    # Strict read-only schema validation against d414_resonant_amoeba_observatory/observatory_adapter.py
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
            default_organism_id="d420_egocentric_bells_maze",
            source_mode="replay",
        )
        _require(len(norm["nodes"]) == 144, f"Frame {idx} node count != 144")
        n_valid += 1

    return {
        "replay_path": str(out_path),
        "n_frames": len(frames),
        "replay_bytes": int(out_path.stat().st_size),
        "d414_schema_valid": bool(n_valid == 120),
        "seed": int(seed),
    }


if __name__ == "__main__":
    print(json.dumps(generate_slam_bells_replay(), indent=2))
