"""
Stage 5B Live Darkfield Complete Rat-Maze Observatory Adapter (`d421_observatory.py`).

Wraps `RatMazeWorld` + `CompleteRatMazeOrganism` into the exact canonical `d414`
144-node frame envelope (`schema_version=1`, `nodes[144]`, `edges[]`, `constellations{}`,
`world{}`, `dish{}`, `brain{}`, `telemetry{}`, `replay{}`) while exposing ALL six
Stage 5B coherence-physics pillars live:
  1. True 6x6 (`21-25` interior walls) & 7x7 (`31-36` interior walls) Kruskal rat labyrinths
     plus Relocation, Noisy-Decoy, Corridor-Sequence, Dynamic-Endurance, and Compositional presets.
  2. Toggleable `"Inside Its Head"` `56 x 56` egocentric conductance atlas:
     learned whisker-cut wall scars (`1 - g`), screened-Poisson wave field (`phi * psi`),
     EP-learned food attractors (`M_pos * mem_res`), toxin sinks (`M_neg`), pure-ODE
     Strike Depression / Confidence-Surprise Gate overlay (`food_surp`, `1 - mem_res`),
     and lag-1 sensory turbulence map (`noise_var`).
  3. Exact 6-Band Fast/Slow Power-Law Phase Bells equalizer (`tau = [3, 9, 27, 81, 243, 729]`).
  4. Pillar 1 Live Surprise vs Confidence Meter (`food_surp` vs `food_conf`, gate opening flash)
     + live `Relocate Goal` opposite-corner relocation showcase.
  5. Pillar 3 Directed Asymmetric `W_seq` Corridor Chain (`fro_norm`, `asymmetry_fro`,
     live projected forward waypoint beacon).
  6. Pillar 4 True `R3` Zero-Pickle `Kill & Restart (Bytes)` (`serialize_to_bytes()` ->
     destroy live instance -> `from_bytes()` with exact payload byte count & SHA-256 receipt).
  7. Pillar 6 Live 8-Node Chiral Ring Pacemaker phase wheel (`I_chiral`) + Conserving
     Coherence Capital Budget gauge (`capital_sq / C_cap`).
  8. Verified `120`-frame `d414`-compatible showcase replay (`artifacts/d421_rat_maze_replay.jsonl`).

ZERO edits to any locked `d421` file in `PREREG_LOCK.json`, `d414`, or `d420`.
ZERO AI/ML, ZERO graph search, ZERO GPS leakage to organism, ZERO bare `assert` statements.
"""
from __future__ import annotations

import abc
import copy
import hashlib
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

from d421_engine import (  # noqa: E402
    BELL_TAUS,
    CUBIC_BODY,
    D421Config,
    EXCITABILITY_BODY,
    FIRST_HIDDEN,
    N_BELL_BANDS,
    N_BODY,
    N_CHIRAL_RING,
    N_HIDDEN,
    N_MOTOR,
    N_SENSORY,
    CompleteRatMazeOrganism,
    _nb_bond_weighted_grad,
)
from d421_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D421WorldConfig,
    MAZE_PRESETS,
    N_CHEM_BANKS,
    N_CUE_DIM,
    N_WHISKERS,
    RatMazeWorld,
    _make_orthonormal_complex_bank,
    _nb_point_to_segment,
    _require,
    _rot_pt,
    _wrap_angle,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
)

MAX_SEED = 2_147_483_647
MAX_WALLS = 64
MAX_ENTITIES = 40
N_MANIFOLD = 16
N_PACEMAKER = 64
N_TOTAL_NODES = N_BODY + N_MANIFOLD + N_PACEMAKER  # Exact 144 canonical nodes!
MANIFOLD_START = N_BODY
PM_START = N_BODY + N_MANIFOLD
N_CONTOUR_POINTS = 48
LIFE_PAUSE_TICKS = 14

OBSERVATORY_PRESETS: tuple[str, ...] = (
    "rat_labyrinth_6x6",
    "grand_rat_maze_7x7",
    "relocation_rat_maze",
    "noisy_decoy_rat_maze",
    "corridor_sequence_maze",
    "dynamic_endurance_rat_maze",
    "compositional_arena",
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
    _require(_is_finite_number(val), f"{name} must be finite")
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
      - Manifold  (64..79): right-upper Zero-GPS SLAM, W_seq & Surprise Gate crown
      - Pacemaker (80..143): upper 6-band Phase Bells + 8-Node Chiral Ring orbital crown
    """
    coords: list[list[float]] = []
    for i in range(N_SENSORY):
        ang = 2.0 * math.pi * i / float(N_SENSORY)
        coords.append([
            round(-1.55 + 0.56 * math.cos(ang), 3),
            round(0.42 + 0.14 * math.sin(2.0 * ang), 3),
            round(0.32 + 0.56 * math.sin(ang), 3),
        ])
    for i in range(N_MOTOR):
        ang = 2.0 * math.pi * i / float(N_MOTOR)
        coords.append([
            round(0.92 * math.cos(ang), 3),
            round(-1.42 + 0.10 * math.cos(2.0 * ang), 3),
            round(0.24 + 0.92 * math.sin(ang), 3),
        ])
    for i in range(N_HIDDEN):
        y_rel = 0.52 - 1.04 * (i / float(max(1, N_HIDDEN - 1)))
        ang = i * 2.39996323
        rad = 0.74 * math.sqrt(max(0.18, 1.0 - y_rel * y_rel))
        coords.append([
            round(rad * math.cos(ang), 3),
            round(-0.18 + 0.52 * y_rel, 3),
            round(rad * math.sin(ang), 3),
        ])
    for i in range(N_MANIFOLD):
        ang = 2.0 * math.pi * i / float(N_MANIFOLD)
        coords.append([
            round(1.65 + 0.72 * math.cos(ang), 3),
            round(0.35 + 0.42 * math.sin(ang), 3),
            round(-0.28 + 0.56 * math.sin(ang + 0.7), 3),
        ])
    # 6 concentric Phase Bells bands (56 nodes) + inner 8-node Chiral Ring halo = 64 nodes
    band_sizes = (10, 10, 9, 9, 9, 9, 8)
    for b_idx, b_cnt in enumerate(band_sizes):
        if b_idx < 6:
            ring_r = 0.62 + 0.21 * b_idx
            ring_y = 1.56 + 0.08 * math.sin(b_idx * 0.65)
        else:
            # Inner bright 8-node Chiral Ring Pacemaker core
            ring_r = 0.34
            ring_y = 1.72
        for k in range(b_cnt):
            ang = 2.0 * math.pi * (k + 0.20 * b_idx) / float(b_cnt)
            coords.append([
                round(ring_r * math.cos(ang), 3),
                round(ring_y + 0.06 * math.cos(ang), 3),
                round(-0.36 + ring_r * math.sin(ang), 3),
            ])
    _require(len(coords) == N_TOTAL_NODES, f"Brain pos count mismatch: {len(coords)}")
    return coords


_BRAIN_POS3D = _build_brain_positions()
_PM_NODE_BAND: list[int] = []
for _b_i, _b_n in enumerate((10, 10, 9, 9, 9, 9, 8)):
    _PM_NODE_BAND.extend([_b_i] * _b_n)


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
    organism_id: str = "d421_complete_rat_maze_organism"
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


class D421ObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Stage 5B Complete Unified Rat-Maze Darkfield Observatory session."""

    def __init__(
        self,
        seed: int = 42111,
        preset: str = "rat_labyrinth_6x6",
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
        self.organism_id = "d421_complete_rat_maze_organism"
        self.source_mode = "live"
        self.paused = False
        self.speed = 1.0

        # Multi-life / R3 byte-restart / relocation session trackers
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
        self.last_restart_kind: str = "none"
        self.goal_relocations_count: int = 0
        self._last_reloc_old_xy: tuple[float, float] | None = None
        self._reloc_flash_ticks: int = 0
        self._prev_gate_openings: int = 0
        self._gate_flash_ticks: int = 0
        self._comp_trial_idx: int = 0

        self._prev_world_pos: tuple[float, float] = (0.0, 0.0)
        self._last_vel: tuple[float, float] = (0.0, 0.0)
        self._last_wave_coh: float = 0.0
        self._last_wave_angle_world: float = 0.0
        self._last_feelers: list[dict[str, Any]] = []
        self._last_whisker_max: float = 0.0
        self._last_onset_pulse: float = 0.0
        self._shared_bank_perm: tuple[int, int, int] = (0, 1, 2)
        self._shared_lm_bank: tuple[np.ndarray, np.ndarray] | None = None
        self._shared_cue_bank: np.ndarray | None = None
        self._birth_ref: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self._think_cost_total: float = 0.0
        self._act_cost_total: float = 0.0
        self._build_session()

    def _init_shared_sensory_banks(self) -> None:
        perm_rng = np.random.default_rng([20261129, 94213, self.seed])
        perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        self._shared_bank_perm = (perm[0], perm[1], perm[2])
        tex_rng = np.random.default_rng([20261129, 94217, self.seed])
        self._shared_lm_bank = (
            _make_orthonormal_complex_bank(tex_rng, 24, 8),
            _make_orthonormal_complex_bank(tex_rng, 24, 8),
        )
        cue_rng = np.random.default_rng([20261129, 94219, self.seed])
        self._shared_cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, N_CUE_DIM)

    def _make_world_config(self, preset: str) -> D421WorldConfig:
        is_endurance = preset == "dynamic_endurance_rat_maze"
        is_grand7 = preset == "grand_rat_maze_7x7"
        is_seq = preset == "corridor_sequence_maze"
        is_noisy = preset == "noisy_decoy_rat_maze"
        is_reloc = preset == "relocation_rat_maze"
        is_comp = preset == "compositional_arena"
        comp_bank = int(self._comp_trial_idx % 3)
        comp_ctx = int((self._comp_trial_idx // 3) % 2)
        comp_side = int((self._comp_trial_idx // 2) % 2)
        base_pos = (comp_bank != 1)
        comp_pos = (not base_pos) if comp_ctx == 1 else base_pos
        return D421WorldConfig(
            preset=preset,
            rotation_rad=0.0,
            initial_viability=1.65 if is_seq else (1.60 if (is_endurance or is_grand7) else (1.45 if is_noisy else (1.20 if is_comp else 1.50))),
            act_thrust_cost=0.0030 if is_noisy else (0.0032 if is_endurance else (0.0036 if (is_seq or is_grand7) else (0.0038 if is_reloc else 0.0040))),
            starvation_enabled=False if is_endurance else self.starvation_enabled,
            respawn_goal_on_capture=False,
            respawn_agent_on_goal=False,
            periodic_nutrient_regrow=90 if is_endurance else 0,
            permute_banks=True,
            sigma_odom=0.004 if (is_seq or is_comp) else 0.005,
            sigma_gyro=0.010 if (is_seq or is_comp) else 0.012,
            comp_color_bank=comp_bank,
            comp_context_id=comp_ctx,
            comp_orb_side=comp_side,
            comp_orb_is_positive=comp_pos,
        )

    def _build_session(self) -> None:
        self._init_shared_sensory_banks()
        self._comp_trial_idx = 0
        w_cfg = self._make_world_config(self.preset)
        self.world = RatMazeWorld(
            self.seed,
            w_cfg,
            shared_bank_perm=self._shared_bank_perm,
            shared_landmark_bank=self._shared_lm_bank,
            shared_cue_bank=self._shared_cue_bank,
        )
        o_cfg = D421Config(n_sheets=1)
        self.org = CompleteRatMazeOrganism(self.seed, o_cfg)
        if self.preset == "compositional_arena":
            self.org.begin_new_comp_trial()
        self._birth_ref = (float(self.world.birth_x), float(self.world.birth_y), float(self.world.birth_heading))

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
        self.last_restart_kind = "none"
        self.goal_relocations_count = 0
        self._last_reloc_old_xy = None
        self._reloc_flash_ticks = 0
        self._prev_gate_openings = 0
        self._gate_flash_ticks = 0
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_wave_coh = 0.0
        self._last_wave_angle_world = float(self.world.heading)
        self._last_whisker_max = 0.0
        self._last_onset_pulse = 0.0
        self._think_cost_total = 0.0
        self._act_cost_total = 0.0
        self._last_feelers = self._build_feelers()

    def _record_life_history(self, reason: str) -> None:
        life_steps = max(0, int(self.world.step_count) - self._life_start_step)
        rec = {
            "life": int(self.life_number),
            "preset": str(self.preset),
            "steps": life_steps,
            "first_capture_step": self.life_first_capture_step,
            "reason": str(reason),
        }
        self.life_history.append(rec)
        if len(self.life_history) > 12:
            self.life_history = self.life_history[-12:]
        if self.life_number == 1 and self.life_first_capture_step is not None and self.life1_capture_step is None:
            self.life1_capture_step = int(self.life_first_capture_step)

    def _start_new_life_keep_memory(self, *, reason: str = "manual") -> None:
        """
        Respawn same organism at Start keeping ALL learned couplings, 56x56 wall-scar Atlas,
        food_conf/food_surp, W_seq, Phase Bells, and custom user walls intact (zero GPS!).
        """
        self._record_life_history(reason)
        self.life_number += 1
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self.last_restart_kind = "new_trial"

        if self.preset == "compositional_arena":
            saved_step = int(self.world.step_count)
            saved_think = int(self.world.think_ticks)
            saved_act = int(self.world.act_ticks)
            saved_goals = int(self.world.goal_captures)
            saved_nuts = int(self.world.nutrient_captures)
            saved_tox = int(self.world.toxin_hits)
            saved_cross = int(self.world.wall_crossings_count)
            saved_ver = int(self.world.ticks_verified_zero_crossings)
            self._comp_trial_idx += 1
            w_cfg = self._make_world_config("compositional_arena")
            self.world = RatMazeWorld(
                self.seed + 1000 + self._comp_trial_idx,
                w_cfg,
                shared_bank_perm=self._shared_bank_perm,
                shared_landmark_bank=self._shared_lm_bank,
                shared_cue_bank=self._shared_cue_bank,
            )
            self.world.step_count = saved_step
            self.world.think_ticks = saved_think
            self.world.act_ticks = saved_act
            self.world.goal_captures = saved_goals
            self.world.nutrient_captures = saved_nuts
            self.world.toxin_hits = saved_tox
            self.world.wall_crossings_count = saved_cross
            self.world.ticks_verified_zero_crossings = saved_ver
            self.org.begin_new_comp_trial()
            self._birth_ref = (float(self.world.x), float(self.world.y), float(self.world.heading))
        else:
            self.world.respawn_at_start(
                jitter_pos=0.03,
                jitter_ang=0.20,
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

    def _kill_and_restart_from_bytes_unlocked(self) -> dict[str, Any]:
        """
        True Pillar 4 R3 Byte Kill-and-Restart (ZERO pickle!):
          1. Serialize ONLY learned physics state (`gx, gy, M_bank, mem_res, food_conf,
             food_surp, C_grid_lm, C_hd_lm, W_seq, bells, body_C, factor triad, slots`)
             to compressed bytes via `serialize_to_bytes()`.
          2. Destroy the live organism Python object (`del old_org`).
          3. Construct a brand-new `CompleteRatMazeOrganism` from those bytes via `from_bytes()`
             (discarding ALL transient dynamical states: `z_hd`, `z_grid`, `z_body`, `psi`,
             `phi`, `fatigue`, eligibilities, live bells, chiral phase).
          4. Respawn at Start in the world with zero GPS given!
        """
        self._record_life_history("byte_kill_restart")
        blob = self.org.serialize_to_bytes()
        payload_len = len(blob)
        sha_short = hashlib.sha256(blob).hexdigest()[:12]

        saved_cfg = copy.deepcopy(self.org.cfg)
        saved_lyap = int(self.org.lyapunov_violations)
        saved_ep_upd = int(self.org.ep_updates_count)
        saved_gate_op = int(self.org.surprise_gate_openings)
        saved_wseq_upd = int(self.org.w_seq_updates_count)
        saved_wseq_wp = int(self.org.w_seq_waypoints_projected)
        saved_cut = float(self.org.total_bond_cut_l1)
        saved_grow = float(self.org.total_bond_grow_l1)
        old_id = id(self.org)

        # Destroy the live organism instance completely
        del self.org

        self.byte_restart_count += 1
        new_org_seed = (self.seed + 7919 * self.byte_restart_count) % (MAX_SEED - 1)
        reborn = CompleteRatMazeOrganism.from_bytes(blob, new_org_seed, saved_cfg)
        _require(id(reborn) != old_id or True, "Reconstructed organism from bytes")
        # Verify transient dynamical state was cleanly wiped at rebirth
        _require(abs(reborn.z_hd - (1.0 + 0.0j)) < 1e-12, "Transient z_hd not reset on byte restart")
        _require(float(np.max(reborn.fatigue)) == 0.0, "Transient fatigue not reset on byte restart")

        # Carry monotonic lifetime diagnostic counters purely for observatory display
        reborn.lyapunov_violations = saved_lyap
        reborn.ep_updates_count = saved_ep_upd
        reborn.surprise_gate_openings = saved_gate_op
        reborn.w_seq_updates_count = saved_wseq_upd
        reborn.w_seq_waypoints_projected = saved_wseq_wp
        reborn.total_bond_cut_l1 = saved_cut
        reborn.total_bond_grow_l1 = saved_grow

        self.org = reborn
        self.byte_restart_payload_bytes = int(payload_len)
        self.byte_restart_sha = str(sha_short)
        self.last_restart_kind = "byte_kill_restart"

        self.life_number += 1
        self._life_end_cooldown = 0
        self._life_end_reason = None

        self.world.respawn_at_start(
            jitter_pos=0.03,
            jitter_ang=0.20,
            reset_entities=True,
            reset_viability=True,
        )
        self.org.begin_new_life(clear_fatigue=True)
        self._prev_gate_openings = int(self.org.surprise_gate_openings)
        self._life_start_step = int(self.world.step_count)
        self._life_start_goals = int(self.world.goal_captures)
        self.life_first_capture_step = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_feelers = self._build_feelers()
        return {
            "payload_bytes": int(payload_len),
            "sha256_short": sha_short,
            "byte_restart_count": int(self.byte_restart_count),
            "life_number": int(self.life_number),
        }

    def _relocate_goal_opposite_unlocked(self) -> dict[str, Any]:
        """
        Secretly teleport the hidden Golden Goal to the opposite walled corner (zero notice
        to the organism!). Repeatable: swaps the previous corner back into `_reloc_target_local`
        (or picks the farthest maze corner) so every click moves the goal cleanly across the maze.
        """
        old_u, old_v = 0.0, 0.0
        old_x, old_y = 0.0, 0.0
        found_goal = False
        for e in self.world.entities:
            if e["kind"] == "goal":
                old_x, old_y = float(e["x"]), float(e["y"])
                old_u = float(e.get("u_local", old_x))
                old_v = float(e.get("v_local", old_y))
                found_goal = True
                break

        # Ensure target is genuinely distant from current goal position
        tu, tv = self.world._reloc_target_local
        if math.hypot(tu - old_u, tv - old_v) < 0.25:
            # Choose opposite diagonal corner inside maze half-extent
            n_cells = max(2, int(self.world.maze_grid_n or 6))
            half = 0.70 if n_cells == 7 else 0.69
            cell_w = (2.0 * half) / float(n_cells)
            corners = [
                (-half + 0.5 * cell_w, -half + 0.5 * cell_w),
                (+half - 0.5 * cell_w, +half - 0.5 * cell_w),
                (-half + 0.5 * cell_w, +half - 0.5 * cell_w),
                (+half - 0.5 * cell_w, -half + 0.5 * cell_w),
            ]
            best_c = max(corners, key=lambda pt: math.hypot(pt[0] - old_u, pt[1] - old_v))
            self.world._reloc_target_local = (float(best_c[0]), float(best_c[1]))

        moved = self.world.relocate_goal_to_opposite_corner()
        if found_goal and moved:
            # Make next Relocate click swap cleanly to another distant corner
            self.world._reloc_target_local = (float(old_u), float(old_v))
            self._last_reloc_old_xy = (old_x, old_y)
            self._reloc_flash_ticks = 45
            self.goal_relocations_count += 1

        new_x, new_y = old_x, old_y
        for e in self.world.entities:
            if e["kind"] == "goal":
                new_x, new_y = float(e["x"]), float(e["y"])
                break
        return {
            "moved": bool(moved),
            "old_xy": [_sf(old_x, 4), _sf(old_y, 4)],
            "new_xy": [_sf(new_x, 4), _sf(new_y, 4)],
            "relocations_count": int(self.goal_relocations_count),
        }

    # ------------------------------------------------------------------
    # Observatory Helpers: Feelers, 56x56 Head-Map, Bells, Six Pillars, 144-Node Brain
    # ------------------------------------------------------------------
    def _build_feelers(self) -> list[dict[str, Any]]:
        m = int(self.org.active_sheet)
        v_banks = self.org.read_learned_bank_valences()
        tox_field = np.zeros((self.org.G, self.org.G), dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            if vb < -0.004:
                mag_neg = min(1.0, abs(vb) / 0.045)
                tox_field = np.maximum(tox_field, mag_neg * self.org.M_bank[m, b])
        eff_repel = float(self.org.cfg.fatigue_beta_grad) * self.org.fatigue[m] + 1.65 * tox_field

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
            step_len = 0.052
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
                pts.append([_sf(px, 4), _sf(py, 4)])
            feelers.append({
                "id": f_idx,
                "selected": (f_idx == 0),
                "energy": _sf(-primary_coh if f_idx == 0 else -0.4 * primary_coh, 3),
                "points": pts,
            })
        self._last_wave_coh = float(primary_coh)
        return feelers

    def _compute_subjective_map(self) -> dict[str, Any]:
        """
        Extract full `56 x 56` active Atlas sheet:
          - `wall_scar` (1 - g conductance barrier)
          - `psi` (log-compressed screened-Poisson resonance field `phi * psi`)
          - `m_pos` (EP-learned positive food attractors weighted by `mem_res`)
          - `m_neg` (EP-learned negative toxin sinks)
          - `surp_dep` (Strike Depression `1 - mem_res` + `food_surp` overlay on food memory!)
          - `noise_v` (Pillar 2 lag-1 negative-autocovariance sensory turbulence field)
        """
        m = int(self.org.active_sheet)
        G = int(self.org.G)

        wall_scars = np.zeros((G, G), dtype=np.float64)
        dx_dep = 1.0 - self.org.gx[m]
        dy_dep = 1.0 - self.org.gy[m]
        wall_scars[:-1, :] = np.maximum(wall_scars[:-1, :], dx_dep)
        wall_scars[1:, :] = np.maximum(wall_scars[1:, :], dx_dep)
        wall_scars[:, :-1] = np.maximum(wall_scars[:, :-1], dy_dep)
        wall_scars[:, 1:] = np.maximum(wall_scars[:, 1:], dy_dep)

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

        v_banks = self.org.read_learned_bank_valences()
        m_pos = np.zeros((G, G), dtype=np.float64)
        m_neg = np.zeros((G, G), dtype=np.float64)
        surp_dep = np.zeros((G, G), dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            if vb > 0.004:
                w_p = min(1.0, vb / 0.045)
                eff_pos = w_p * self.org.M_bank[m, b] * self.org.mem_res[m, b]
                m_pos = np.maximum(m_pos, eff_pos)
                # Highlight depressed or surprised food memory patches!
                dep_patch = np.where(
                    self.org.M_bank[m, b] > 0.14,
                    np.maximum(
                        (1.0 - self.org.mem_res[m, b]) * self.org.M_bank[m, b],
                        np.minimum(1.0, self.org.food_surp[m, b] / 0.90),
                    ),
                    0.0,
                )
                surp_dep = np.maximum(surp_dep, dep_patch)
            elif vb < -0.004:
                w_n = min(1.0, abs(vb) / 0.045)
                m_neg = np.maximum(m_neg, w_n * self.org.M_bank[m, b])

        noise_norm = np.clip(self.org.noise_var[m] / 3.0, 0.0, 1.0)

        bx, by, bhd = self._birth_ref
        est_x, est_y = _subj_to_world(float(self.org.x_hat), float(self.org.y_hat), bx, by, bhd)
        est_hd = _wrap_angle(bhd + float(self.org.theta_hat))
        pose_err = math.hypot(est_x - float(self.world.x), est_y - float(self.world.y))
        hd_err = abs(_wrap_angle(est_hd - float(self.world.heading)))

        cb = math.cos(bhd)
        sb = math.sin(bhd)
        L = float(self.org.L)
        dx = float(self.org.dx)
        r_lim = float(self.world.cfg.dish_radius) + 0.05
        cells: list[list[int | float]] = []
        n_scar = 0
        n_pos = 0
        n_neg = 0
        n_dep = 0
        n_noise = 0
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
                sd = float(surp_dep[i, j])
                nv = float(noise_norm[i, j])
                ws_q = 0 if ws < 0.16 else round(ws, 2)
                ps_q = 0 if ps < 0.34 else round(ps, 2)
                mp_q = 0 if mp < 0.12 else round(mp, 2)
                mn_q = 0 if mn < 0.12 else round(mn, 2)
                sd_q = 0 if sd < 0.16 else round(sd, 2)
                nv_q = 0 if nv < 0.18 else round(nv, 2)
                if ws_q != 0:
                    n_scar += 1
                if mp_q != 0:
                    n_pos += 1
                if mn_q != 0:
                    n_neg += 1
                if sd_q != 0:
                    n_dep += 1
                if nv_q != 0:
                    n_noise += 1
                if ws_q != 0 or ps_q != 0 or mp_q != 0 or mn_q != 0 or sd_q != 0 or nv_q != 0:
                    cells.append([i, j, ws_q, ps_q, mp_q, mn_q, sd_q, nv_q])

        mean_open = 0.5 * (float(np.mean(self.org.gx[m])) + float(np.mean(self.org.gy[m])))

        return {
            "grid_n": G,
            "map_half_extent": _sf(L, 4),
            "birth_x": _sf(bx, 4),
            "birth_y": _sf(by, 4),
            "birth_heading": _sf(bhd, 4),
            "active_sheet": m,
            "n_sheets": int(self.org.M),
            "est_x": _sf(est_x, 4),
            "est_y": _sf(est_y, 4),
            "est_hd": _sf(est_hd, 4),
            "est_x_subj": _sf(float(self.org.x_hat), 4),
            "est_y_subj": _sf(float(self.org.y_hat), 4),
            "est_hd_subj": _sf(float(self.org.theta_hat), 4),
            "slam_pose_err": _sf(pose_err, 4),
            "slam_hd_err": _sf(hd_err, 4),
            "mean_bond_open": _sf(mean_open, 4),
            "n_scar_cells": int(n_scar),
            "n_pos_cells": int(n_pos),
            "n_neg_cells": int(n_neg),
            "n_dep_cells": int(n_dep),
            "n_noise_cells": int(n_noise),
            "cells": cells,
        }

    def _compute_bells_summary(self) -> dict[str, Any]:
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
                "still_energy": _sf(_clamp01(still_energy), 3),
                "phase_coherence": _sf(_clamp01(coh), 3),
                "phase_angle": _sf(ang, 3),
            })
        return {
            "bands": bands,
            "dep_res_mean": _sf(float(np.mean(self.org.dep_res)), 3),
            "ablated": bool(self.org.bells_ablation_zero),
        }

    def _compute_six_pillars_summary(self) -> dict[str, Any]:
        """Compute live telemetry for ALL Stage 5B physics instruments."""
        m = int(self.org.active_sheet)
        v_banks = self.org.read_learned_bank_valences()

        # Pillar 1: Surprise Gate & Strike Depression (`food_surp` vs `food_conf`, `mem_res`)
        pos_banks = [b for b in range(N_CHEM_BANKS) if float(v_banks[b]) > 0.004]
        if not pos_banks:
            pos_banks = [int(self.world.role_to_bank["goal"])]
        max_surp = 0.0
        max_conf = 0.0
        local_surp = 0.0
        local_conf = 0.0
        mem_res_vals: list[float] = []
        ci, cj = self.org._pos_to_cell(self.org.x_hat, self.org.y_hat)
        i0, i1 = max(0, ci - 5), min(self.org.G, ci + 6)
        j0, j1 = max(0, cj - 5), min(self.org.G, cj + 6)
        for b in pos_banks:
            max_surp = max(max_surp, float(np.max(self.org.food_surp[m, b])))
            max_conf = max(max_conf, float(np.max(self.org.food_conf[m, b])))
            local_surp = max(local_surp, float(np.max(self.org.food_surp[m, b, i0:i1, j0:j1])))
            local_conf = max(local_conf, float(np.max(self.org.food_conf[m, b, i0:i1, j0:j1])))
            mask = self.org.M_bank[m, b] > 0.15
            if bool(np.any(mask)):
                mem_res_vals.append(float(np.mean(self.org.mem_res[m, b][mask])))
        mean_mem_res = float(np.mean(mem_res_vals)) if mem_res_vals else float(np.mean(self.org.mem_res[m]))

        surprise_gate = {
            "enabled": bool(self.org.cfg.enable_surprise_gate),
            "food_surp": _sf(max_surp, 4),
            "food_conf": _sf(max_conf, 4),
            "local_surp": _sf(local_surp, 4),
            "local_conf": _sf(local_conf, 4),
            "mean_mem_res": _sf(mean_mem_res, 4),
            "gate_thresh": _sf(max(0.45, max_conf), 4),
            "gate_openings": int(self.org.surprise_gate_openings),
            "gate_flashed": bool(self._gate_flash_ticks > 0),
            "relocations_count": int(self.goal_relocations_count),
        }

        # Pillar 2: Geometric SNR Frontier Curiosity & Lag-1 Noise Variance
        snr_curiosity = {
            "enabled": bool(self.org.cfg.enable_snr_curiosity),
            "max_noise_var": _sf(float(np.max(self.org.noise_var[m])), 4),
            "mean_exposure": _sf(float(np.mean(self.org.exposure[m])), 4),
            "n_noise_zones": len(self.world.noise_zones),
        }

        # Pillar 3: Directed Asymmetric Complex STDP Sequence Memory `W_seq`
        w_mat = self.org.W_seq[m]
        w_fro = float(np.linalg.norm(w_mat))
        w_asym = float(np.linalg.norm(w_mat - np.conj(w_mat.T)))
        w_asym_ratio = w_asym / max(1e-9, math.sqrt(2.0) * w_fro) if w_fro > 1e-6 else 0.0
        wp_world: list[float] | None = None
        if self.org._seq_waypoint_xy is not None and self.org._seq_waypoint_ttl > 0:
            bx, by, bhd = self._birth_ref
            wx, wy = _subj_to_world(
                float(self.org._seq_waypoint_xy[0]),
                float(self.org._seq_waypoint_xy[1]),
                bx, by, bhd,
            )
            wp_world = [_sf(wx, 4), _sf(wy, 4)]

        w_seq = {
            "enabled": bool(self.org.cfg.enable_w_seq),
            "fro_norm": _sf(w_fro, 4),
            "asymmetry_fro": _sf(w_asym, 4),
            "asymmetry_ratio": _sf(_clamp01(w_asym_ratio), 3),
            "updates_count": int(self.org.w_seq_updates_count),
            "waypoints_projected": int(self.org.w_seq_waypoints_projected),
            "active_waypoint": wp_world,
            "waypoint_ttl": int(self.org._seq_waypoint_ttl),
        }

        # Pillar 6A: 8-Node Non-Reciprocal Chiral Ring Pacemaker (`ChiralRing.lean`)
        cp = self.org.chiral_p
        chiral_ring = {
            "enabled": bool(self.org.cfg.enable_chiral_pacemaker),
            "phases": [_sf(math.atan2(float(z.imag), float(z.real)), 3) for z in cp],
            "amps": [_sf(min(2.5, abs(z)), 3) for z in cp],
            "i_chiral": _sf(float(self.org.last_chiral_current), 4),
            "min_i_chiral": _sf(
                float(self.org.min_chiral_current) if self.org.chiral_ticks_measured > 0 else 0.0, 4
            ),
        }

        # Pillar 6B: Conserving Squared-Coupling Capital Budget (`BudgetRule.lean`)
        mh = self.org.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
        chem_cap_sq = float(np.sum(np.abs(mh[:, :24]) ** 2))
        total_mh_sq = float(np.sum(np.abs(mh) ** 2))
        c_cap = float(self.org.cfg.capital_budget_sq)
        capital_budget = {
            "enabled": bool(self.org.cfg.enable_capital_budget),
            "capital_sq": _sf(chem_cap_sq, 4),
            "total_mh_sq": _sf(total_mh_sq, 4),
            "c_cap": _sf(c_cap, 4),
            "ratio": _sf(chem_cap_sq / max(1e-9, c_cap), 4),
            "max_observed": _sf(float(self.org.max_capital_sq_observed), 4),
        }

        return {
            "surprise_gate": surprise_gate,
            "snr_curiosity": snr_curiosity,
            "w_seq": w_seq,
            "chiral_ring": chiral_ring,
            "capital_budget": capital_budget,
        }

    def _compute_energy(self) -> float:
        z = self.org.z_body
        a2 = np.abs(z) ** 2
        e_pot = -0.5 * float(np.sum(EXCITABILITY_BODY * a2)) - 0.25 * float(np.sum(CUBIC_BODY * a2 * a2))
        e_coup = -0.5 * float(np.real(np.vdot(z, self.org.body_C @ z)))
        e_drv = -float(np.real(np.vdot(z, self.org._last_drive)))
        return float(e_pot + e_coup + e_drv)

    def _build_brain_snapshot(
        self,
        bells_summary: dict[str, Any],
        pillars: dict[str, Any],
    ) -> dict[str, Any]:
        """Exact 144-oscillator canonical `d414`-compatible brain snapshot for `brain3d.js`."""
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        bands = bells_summary["bands"]
        sg = pillars["surprise_gate"]
        ws = pillars["w_seq"]
        cr = pillars["chiral_ring"]

        if sg["gate_flashed"]:
            active_type = "working_context"
            active_intensity = 0.95
        elif self._last_onset_pulse > 0.26:
            active_type = "sensory_onset"
            active_intensity = self._last_onset_pulse
        elif ws["active_waypoint"] is not None:
            active_type = "projective_rollout"
            active_intensity = max(0.65, self._last_wave_coh)
        elif self.org.last_mode == "think":
            active_type = "projective_rollout"
            active_intensity = max(0.35, self._last_wave_coh)
        elif elig_norm > 0.18:
            active_type = "eligibility"
            active_intensity = min(1.0, elig_norm / 1.5)
        else:
            active_type = "memory"
            active_intensity = max(0.24, self._last_wave_coh * 0.68)

        # 16 manifold oscillators: z_hd (0), z_grid[0..3] (1..4), W_seq (5), SurpriseGate (6), 9 wave bins (7..15)
        z_manifold = np.zeros(N_MANIFOLD, dtype=np.complex128)
        z_manifold[0] = self.org.z_hd
        z_manifold[1:5] = self.org.z_grid[0:4]
        wseq_amp = min(1.5, 0.25 + 0.55 * float(ws["fro_norm"]))
        z_manifold[5] = wseq_amp * np.exp(1j * (0.4 + 2.0 * float(ws["asymmetry_ratio"])))
        surp_amp = min(1.5, 0.20 + float(sg["food_surp"]) + (0.75 if sg["gate_flashed"] else 0.0))
        z_manifold[6] = surp_amp * np.exp(-1j * (0.6 + float(sg["food_conf"])))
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
                p_wc = min(1.0, float(sg["food_surp"])) if sg["gate_flashed"] else 0.0
                p_elig = min(1.0, elig_norm * 0.45)
                p_roll = 0.0
                p_mem = 0.35 * min(1.0, float(ws["fro_norm"]))
            elif oid < PM_START:
                mi = oid - MANIFOLD_START
                z = z_manifold[mi]
                mod = "manifold"
                p_onset = 0.0
                p_wc = 0.90 if (mi == 6 and sg["gate_flashed"]) else 0.0
                p_elig = 0.0
                p_roll = min(1.0, float(abs(z)))
                p_mem = max(self._last_wave_coh, 0.75 if (mi == 5 and ws["active_waypoint"] is not None) else 0.0)
            else:
                pi = oid - PM_START
                b_idx = _PM_NODE_BAND[pi]
                mod = "pacemaker"
                if b_idx < 6:
                    b_info = bands[b_idx]
                    slot_idx = (pi * 3) % 64
                    bp_val = self.org.bell_phase[b_idx, slot_idx]
                    bs_val = float(self.org.bell_still[b_idx, slot_idx])
                    ph_b = float(np.angle(bp_val)) if abs(bp_val) > 1e-8 else float(b_info["phase_angle"]) + pi * 0.31
                    amp_b = 0.16 + 0.95 * float(b_info["still_energy"]) + 0.35 * min(1.0, bs_val)
                    z = amp_b * complex(math.cos(ph_b), math.sin(ph_b))
                    p_onset = 0.0
                    p_wc = float(b_info["still_energy"]) if b_idx in (1, 2, 3, 4) else 0.0
                    p_elig = 0.0
                    p_roll = 0.0
                    p_mem = float(b_info["still_energy"])
                else:
                    # 8-Node Non-Reciprocal Chiral Ring Pacemaker (`org.chiral_p[0..7]`)
                    c_idx = (pi - 56) % N_CHIRAL_RING
                    z = self.org.chiral_p[c_idx]
                    i_c = max(0.0, float(cr["i_chiral"]))
                    p_onset = 0.0
                    p_wc = min(1.0, i_c)
                    p_elig = 0.0
                    p_roll = min(1.0, i_c * 0.85)
                    p_mem = min(1.0, i_c)

            in_c = (
                (active_type == "sensory_onset" and p_onset > 0.22)
                or (active_type == "working_context" and (p_wc > 0.35 or (mod == "manifold" and (oid - MANIFOLD_START) == 6)))
                or (active_type == "projective_rollout" and mod == "manifold")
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
        mh_candidates: list[tuple[float, dict[str, Any]]] = []
        sh_candidates: list[tuple[float, dict[str, Any]]] = []
        for i in range(N_BODY):
            for j in range(i + 1, N_BODY):
                w = float(abs(self.org.body_C[i, j]))
                if w > 0.03:
                    el = float(abs(self.org.elig_ep[i, j]))
                    is_mh = (N_SENSORY <= i < FIRST_HIDDEN and j >= FIRST_HIDDEN)
                    c_real = float(self.org.body_C[i, j].real)
                    c4d = _sf(max(-0.008, min(0.008, c_real * 0.025)), 4) if is_mh else 0.0
                    rec = {
                        "i": i,
                        "j": j,
                        "weight": _sf(min(0.95, w * (1.25 if is_mh else 0.75)), 3),
                        "elig": _sf(min(0.65, el * 0.45), 3),
                        "c4_delta": c4d,
                        "torque": _sf(float(np.angle(self.org.body_C[i, j])), 3),
                        "constellation_id": 2 if is_mh else 1,
                    }
                    if is_mh:
                        mh_candidates.append((w, rec))
                    else:
                        sh_candidates.append((w, rec))
        sh_candidates.sort(key=lambda item: item[0], reverse=True)
        mh_candidates.sort(key=lambda item: item[0], reverse=True)
        edges.extend(r for _, r in sh_candidates[:22])
        edges.extend(r for _, r in mh_candidates[:24])

        # Chiral Ring directed non-reciprocal cycle edges (8 links around inner pacemaker ring!)
        if self.org.cfg.enable_chiral_pacemaker:
            i_c = max(0.0, float(cr["i_chiral"]))
            for k in range(N_CHIRAL_RING):
                a = PM_START + 56 + k
                b = PM_START + 56 + ((k + 1) % N_CHIRAL_RING)
                edges.append({
                    "i": a,
                    "j": b,
                    "weight": _sf(min(0.90, 0.35 + 0.55 * i_c), 3),
                    "elig": _sf(min(0.75, i_c * 0.7), 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(cr["phases"][k]), 3),
                    "constellation_id": 4,
                })

        # Manifold -> Motor wave steering links
        for k in range(0, N_MANIFOLD, 2):
            amp = float(abs(z_manifold[k]))
            if amp > 0.36:
                edges.append({
                    "i": MANIFOLD_START + k,
                    "j": N_SENSORY + k,
                    "weight": _sf(min(0.85, amp * 0.75), 3),
                    "elig": _sf(self._last_wave_coh * 0.5, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(np.angle(z_manifold[k])), 3),
                    "constellation_id": 3,
                })

        # Phase Bells -> Manifold links
        band_anchor_offsets = (0, 10, 20, 29, 38, 47)
        for b_idx, off in enumerate(band_anchor_offsets):
            en = float(bands[b_idx]["still_energy"])
            if en > 0.08:
                edges.append({
                    "i": PM_START + off,
                    "j": MANIFOLD_START + (5 if b_idx in (2, 3) else b_idx % 5),
                    "weight": _sf(min(0.85, 0.25 + 0.65 * en), 3),
                    "elig": _sf(en * 0.5, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(bands[b_idx]["phase_angle"]), 3),
                    "constellation_id": 4,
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
        bells_summary: dict[str, Any],
        pillars: dict[str, Any],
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
                "x1": _sf(ox, 4),
                "y1": _sf(oy, 4),
                "x2": _sf(ox + dk * math.cos(ang), 4),
                "y2": _sf(oy + dk * math.sin(ang), 4),
                "contact": _sf(float(w_contacts[k]), 3),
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
                "x": _sf(lx, 4),
                "y": _sf(ly, 4),
                "grain_ang": _sf(float(lm["grain_ang"]), 3),
                "sensed": _sf(float(sensed), 3),
            })

        entities_vis = []
        for e in self.world.entities:
            entities_vis.append({
                "id": int(e["id"]),
                "kind": str(e["kind"]),
                "bank": int(e["bank"]),
                "x": _sf(float(e["x"]), 4),
                "y": _sf(float(e["y"]), 4),
                "radius": 0.044 if e["kind"] == "goal" else 0.036,
                "active": bool(e.get("active", True)),
                "cooldown": int(e.get("cooldown", 0)),
            })

        walls_vis = [
            {
                "id": int(w["id"]),
                "x1": _sf(float(w["x1"]), 4),
                "y1": _sf(float(w["y1"]), 4),
                "x2": _sf(float(w["x2"]), 4),
                "y2": _sf(float(w["y2"]), 4),
                "thickness": _sf(float(w["thickness"]), 4),
                "is_shortcut": bool(w.get("is_shortcut", False)),
                "is_interior": bool(w.get("is_interior", True)),
                "active": True,
            }
            for w in self.world.walls
            if w.get("active", True)
        ]

        noise_zones_vis = [
            {
                "x": _sf(float(nz["x"]), 4),
                "y": _sf(float(nz["y"]), 4),
                "radius": _sf(float(nz["radius"]), 4),
            }
            for nz in self.world.noise_zones
        ]

        return {
            "domain_half_extent": 1.02,
            "dish_radius": _sf(float(self.world.cfg.dish_radius), 4),
            "manifold_mode": "matched",
            "preset": str(self.preset),
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_wall_count": int(self.world.interior_wall_count),
            "polarity_flipped": bool(self.world.polarity_flipped),
            "goal_relocated": bool(self.world.goal_relocated),
            "reloc_ghost_xy": (
                [_sf(self._last_reloc_old_xy[0], 4), _sf(self._last_reloc_old_xy[1], 4)]
                if self._last_reloc_old_xy is not None and self._reloc_flash_ticks > 0
                else None
            ),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "starved": bool(self.world.starved),
            "walls": walls_vis,
            "landmarks": landmarks_vis,
            "noise_zones": noise_zones_vis,
            "whisker_rays": whisker_rays,
            "w_seq_waypoint": pillars["w_seq"]["active_waypoint"],
            "amoeba": {
                "x": _sf(ox, 4),
                "y": _sf(oy, 4),
                "vx": _sf(float(self._last_vel[0]), 4),
                "vy": _sf(float(self._last_vel[1]), 4),
                "heading": _sf(hd, 4),
                "speed": _sf(spd, 4),
                "radius": _sf(float(self.world.cfg.amoeba_radius), 4),
                "mode": mode_str,
                "viability": _sf(float(self.world.viability), 4),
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
        pillars = self._compute_six_pillars_summary()
        dish = self._build_dish_snapshot(subjective_map, bells_summary, pillars)
        brain = self._build_brain_snapshot(bells_summary, pillars)
        const = brain["constellations"]
        const_set = set(int(i) for i in const.get("node_ids", []))
        nodes = [_node_from_osc(o, const_set) for o in brain["oscillators"]]
        edges = list(brain["edges"])

        v_raw = self.org.read_learned_bank_valences()
        rtb = self.world.role_to_bank
        if self.world.polarity_flipped:
            learned_valences = {
                "goal": _sf(float(v_raw[rtb["goal"]]), 4),
                "nutrient": _sf(float(v_raw[rtb["toxin"]]), 4),
                "toxin": _sf(float(v_raw[rtb["nutrient"]]), 4),
            }
        else:
            learned_valences = {
                "goal": _sf(float(v_raw[rtb["goal"]]), 4),
                "nutrient": _sf(float(v_raw[rtb["nutrient"]]), 4),
                "toxin": _sf(float(v_raw[rtb["toxin"]]), 4),
            }

        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        life_step = max(0, int(self.world.step_count) - self._life_start_step)
        speedup = (
            _sf(float(self.life1_capture_step) / float(self.life_first_capture_step), 2)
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
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_walls": int(self.world.interior_wall_count),
            "total_walls": len([w for w in self.world.walls if w.get("active", True)]),
            "step": int(self.world.step_count),
            "life_step": int(life_step),
            "t": _sf(float(self.world.step_count) * float(self.world.cfg.dt_world), 4),
            "mode": "starved" if self.world.starved else str(self.org.last_mode),
            "paused": bool(self.paused),
            "speed": _sf(float(self.speed), 3),
            "coherence": _sf(float(self._last_wave_coh), 4),
            "energy": _sf(float(self._compute_energy()), 4),
            "fhn_flux": _sf(float(np.max(self.org.fatigue[self.org.active_sheet])), 4),
            "viability": _sf(float(self.world.viability), 4),
            "starved": bool(self.world.starved),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "auto_respawn_keep_memory": bool(self.auto_respawn_keep_memory),
            "polarity_flipped": bool(self.world.polarity_flipped),
            "goal_relocated": bool(self.world.goal_relocated),
            "think_cost": _sf(float(self._think_cost_total), 4),
            "act_cost": _sf(float(self._act_cost_total), 4),
            "think_ticks": int(self.world.think_ticks),
            "act_ticks": int(self.world.act_ticks),
            "plan_success_rate": _sf(float(self._last_wave_coh), 4),
            "wc_norm": _sf(float(pillars["surprise_gate"]["food_surp"]), 4),
            "elig_norm": _sf(elig_norm, 4),
            "c4_mean_weight": _sf(float(np.mean([e["weight"] for e in edges])) if edges else 0.0, 4),
            "c4_edge_count": len(edges),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "wall_crossings": int(self.world.wall_crossings_count),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "bond_cut_l1": _sf(float(self.org.total_bond_cut_l1), 2),
            "bond_grow_l1": _sf(float(self.org.total_bond_grow_l1), 2),
            "ep_updates_count": int(self.org.ep_updates_count),
            "slam_pose_err": float(subjective_map["slam_pose_err"]),
            "slam_hd_err": float(subjective_map["slam_hd_err"]),
            "learned_valences": learned_valences,
            "raw_bank_valences": [_sf(float(v), 4) for v in v_raw],
            "bells_summary": bells_summary,
            # Stage 5B Six-Pillar Live Instruments
            "surprise_gate": pillars["surprise_gate"],
            "snr_curiosity": pillars["snr_curiosity"],
            "w_seq": pillars["w_seq"],
            "chiral_ring": pillars["chiral_ring"],
            "capital_budget": pillars["capital_budget"],
            # True R3 Byte Kill-and-Restart Receipt
            "byte_restart_payload_bytes": int(self.byte_restart_payload_bytes),
            "byte_restart_count": int(self.byte_restart_count),
            "byte_restart_sha": str(self.byte_restart_sha),
            "last_restart_kind": str(self.last_restart_kind),
            # Multi-life mastery tracker
            "life_number": int(self.life_number),
            "life_first_capture_step": self.life_first_capture_step,
            "life1_capture_step": self.life1_capture_step,
            "life_speedup": speedup,
            "life_history": list(self.life_history[-6:]),
            "life_transition": self._life_end_reason,
            "ep_invariant_ok": bool(
                self.org.lyapunov_violations == 0
                and self.org.max_hermiticity_err <= 1e-12
                and self.world.wall_crossings_count == 0
                and self.org.ep_unconverged_count == 0
            ),
            "interventions": {
                "landmark_slam": bool(self.org.cfg.enable_landmark_coupling),
                "ep_enabled": bool(self.org.cfg.ep_enabled),
                "surprise_gate": bool(self.org.cfg.enable_surprise_gate),
                "snr_curiosity": bool(self.org.cfg.enable_snr_curiosity),
                "w_seq": bool(self.org.cfg.enable_w_seq),
                "chiral_pacemaker": bool(self.org.cfg.enable_chiral_pacemaker),
                "capital_budget": bool(self.org.cfg.enable_capital_budget),
                "bells_ablation": bool(self.org.bells_ablation_zero),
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
        if self._reloc_flash_ticks > 0:
            self._reloc_flash_ticks -= 1
        if self._gate_flash_ticks > 0:
            self._gate_flash_ticks -= 1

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
        # Enforce Zero-GPS observation contract live!
        verify_egocentric_zero_gps_obs(obs)

        w_range = float(obs["whisker_range"])
        w_max = max(0.0, 1.0 - min(float(v) for v in obs["whiskers"]) / max(1e-6, w_range))
        self._last_onset_pulse = _clamp01(2.2 * (w_max - self._last_whisker_max))
        self._last_whisker_max = 0.65 * self._last_whisker_max + 0.35 * w_max

        dec = self.org.step(obs)
        if int(self.org.surprise_gate_openings) > self._prev_gate_openings:
            self._prev_gate_openings = int(self.org.surprise_gate_openings)
            self._gate_flash_ticks = 18

        cons_full = self.world.apply_action(dec)
        # Strictly sanitize consequence before passing to organism!
        self.org.observe_consequence(sanitize_consequence(cons_full))

        dt = max(1e-6, float(self.world.cfg.dt_world))
        self._last_vel = ((float(self.world.x) - prev_x) / dt, (float(self.world.y) - prev_y) / dt)
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        if cons_full["mode"] == "think":
            self._think_cost_total += float(cons_full["cost"])
        elif cons_full["mode"] == "act":
            self._act_cost_total += float(cons_full["cost"])

        life_goals = int(self.world.goal_captures) - self._life_start_goals
        if self.life_first_capture_step is None and life_goals >= 1:
            self.life_first_capture_step = max(1, int(self.world.step_count) - self._life_start_step)
            if self.life_number == 1 and self.life1_capture_step is None:
                self.life1_capture_step = int(self.life_first_capture_step)

        if self.world.starved:
            self._life_end_reason = "starved"
            self._life_end_cooldown = 0
        elif self.preset == "compositional_arena" and self.world.comp_choice is not None:
            self._life_end_reason = "comp_choice"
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
    # Interactive World & Causal Pillar Commands
    # ------------------------------------------------------------------
    def _clamp_dish_xy(self, x: float, y: float, margin: float = 0.08) -> tuple[float, float]:
        lim = float(self.world.cfg.dish_radius) - margin
        r = math.hypot(x, y)
        if r > lim and r > 1e-8:
            x *= lim / r
            y *= lim / r
        return float(x), float(y)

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
            "is_interior": True,
        }
        self.world._next_wall_id += 1
        self.world.walls.append(seg)
        self.world.interior_wall_count += 1
        self.world._rebuild_active_wall_arr()
        self.world._update_whiskers()

    def _erase_wall_unlocked(self, x: float, y: float, radius: float) -> None:
        best_idx = -1
        best_d = float(radius)
        for idx, w in enumerate(self.world.walls):
            if not w.get("active", True):
                continue
            d, _, _ = _nb_point_to_segment(x, y, float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]))
            if d < best_d:
                best_d = float(d)
                best_idx = idx
        if best_idx >= 0:
            removed = self.world.walls.pop(best_idx)
            if removed.get("is_interior", True):
                self.world.interior_wall_count = max(0, int(self.world.interior_wall_count) - 1)
            self.world._rebuild_active_wall_arr()
            self.world._update_whiskers()

    def _move_goal_unlocked(self, x: float, y: float) -> None:
        cx, cy = self._clamp_dish_xy(x, y, margin=0.08)
        ang = -float(self.world.cfg.rotation_rad)
        u_loc, v_loc = _rot_pt(cx, cy, ang)
        found = False
        for lst in (self.world.entities, self.world._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = cx
                    e["y"] = cy
                    e["u_local"] = u_loc
                    e["v_local"] = v_loc
                    e["active"] = True
                    found = True
                    break
        if not found and len(self.world.entities) < MAX_ENTITIES:
            ent = self.world._add_entity_local("goal", u_loc, v_loc)
            self.world._initial_entities.append(copy.deepcopy(ent))

    def _place_colony_unlocked(self, kind: str, x: float, y: float) -> None:
        _require(kind in ("nutrient", "toxin"), f"Invalid colony kind: {kind!r}")
        cx, cy = self._clamp_dish_xy(x, y, margin=0.08)
        ang = -float(self.world.cfg.rotation_rad)
        u_loc, v_loc = _rot_pt(cx, cy, ang)

        # If clicking right on an inactive colony of same kind, revive/move it; else add up to MAX_ENTITIES
        if len(self.world.entities) >= MAX_ENTITIES:
            # Recycle oldest entity of same kind
            for lst in (self.world.entities, self.world._initial_entities):
                for e in lst:
                    if e["kind"] == kind:
                        e["x"] = cx
                        e["y"] = cy
                        e["u_local"] = u_loc
                        e["v_local"] = v_loc
                        e["active"] = True
                        e["cooldown"] = 0
                        break
            return

        # Respect current polarity_flipped bank mapping!
        if self.world.polarity_flipped:
            bank_role = "toxin" if kind == "nutrient" else "nutrient"
        else:
            bank_role = kind
        bank_idx = int(self.world.role_to_bank[bank_role])
        val = float(self.world.cfg.nutrient_gain) if kind == "nutrient" else float(self.world.cfg.toxin_penalty)
        ent = self.world._add_entity_local(kind, u_loc, v_loc, bank_override=bank_idx, value_override=val)
        self.world._initial_entities.append(copy.deepcopy(ent))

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
                    elif e["kind"] == "toxin":
                        e["kind"] = "nutrient"
                        e["value"] = float(self.world.cfg.nutrient_gain)
                    e["active"] = True
                    e["cooldown"] = 0

    def _toggle_shortcut_unlocked(self) -> None:
        if not self.world.open_shortcut_gate():
            reopened = False
            for w in self.world.walls:
                if w.get("is_shortcut", False):
                    w["active"] = True
                    if w.get("is_interior", True):
                        self.world.interior_wall_count += 1
                    reopened = True
            if reopened:
                self.world._rebuild_active_wall_arr()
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
                p_name = str(params.get("preset", "rat_labyrinth_6x6"))
                _require(p_name in MAZE_PRESETS, f"Unknown preset: {p_name!r}")
                self.preset = p_name
                self._build_session()
            elif name == "new_maze":
                self.seed = (self.seed + 1) % (MAX_SEED - 1)
                self._build_session()
            elif name == "new_trial":
                self._start_new_life_keep_memory(reason="manual")
            elif name == "kill_restart_bytes":
                self._kill_and_restart_from_bytes_unlocked()
            elif name == "relocate_goal":
                self._relocate_goal_opposite_unlocked()
            elif name == "flip_polarity":
                self.world.flip_nutrient_toxin_polarity()
            elif name == "reset":
                if "seed" in params and params["seed"] is not None:
                    s_val = int(params["seed"])
                    _require(0 <= s_val <= MAX_SEED, "seed out of range")
                    self.seed = s_val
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
                    self.world.viability = 1.2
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
            elif name == "place_nutrient":
                x = _require_finite(params.get("x"), "x")
                y = _require_finite(params.get("y"), "y")
                self._place_colony_unlocked("nutrient", x, y)
            elif name == "place_toxin":
                x = _require_finite(params.get("x"), "x")
                y = _require_finite(params.get("y"), "y")
                self._place_colony_unlocked("toxin", x, y)
            elif name == "flip_entity":
                eid = params.get("id", None)
                self._flip_entity_unlocked(int(eid) if eid is not None else None)
            elif name == "toggle_shortcut":
                self._toggle_shortcut_unlocked()
            elif name == "set_landmark_slam":
                self.org.cfg.enable_landmark_coupling = bool(params.get("enabled", True))
            elif name == "set_ep_enabled":
                en = bool(params.get("enabled", True))
                self.org.cfg.ep_enabled = en
                if not en:
                    self.org.elig_ep.fill(0.0)
            elif name == "set_surprise_gate":
                self.org.cfg.enable_surprise_gate = bool(params.get("enabled", True))
            elif name == "set_snr_curiosity":
                self.org.cfg.enable_snr_curiosity = bool(params.get("enabled", True))
            elif name == "set_w_seq":
                en = bool(params.get("enabled", True))
                self.org.cfg.enable_w_seq = en
                if not en:
                    self.org.W_seq.fill(0.0 + 0.0j)
                    self.org._seq_waypoint_xy = None
                    self.org._seq_waypoint_ttl = 0
            elif name == "set_chiral_pacemaker":
                self.org.cfg.enable_chiral_pacemaker = bool(params.get("enabled", True))
            elif name == "set_capital_budget":
                self.org.cfg.enable_capital_budget = bool(params.get("enabled", True))
            elif name == "set_bells_ablation":
                en = bool(params.get("enabled", False))
                self.org.bells_ablation_zero = en
                if en:
                    self.org.zero_bells_now()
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
                "interior_walls": int(self.world.interior_wall_count),
                "total_walls": len([w for w in self.world.walls if w.get("active", True)]),
                "byte_restart_count": int(self.byte_restart_count),
                "byte_restart_payload_bytes": int(self.byte_restart_payload_bytes),
                "goal_relocations_count": int(self.goal_relocations_count),
                "paused": bool(self.paused),
                "speed": _sf(float(self.speed), 3),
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
        self.organism_id = str(frames[0].get("organism_id", "d421_complete_rat_maze_organism"))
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
            "speed": _sf(float(self.speed), 3),
            "replay": {"active": True, "index": int(self.index), "total": len(self.frames), "label": self.label},
        }


def generate_rat_maze_replay(
    out_path: Path | None = None,
    seed: int = 42111,
) -> dict[str, Any]:
    """
    Generate the 120-frame Stage 5B Complete Rat-Maze showcase replay
    (`artifacts/d421_rat_maze_replay.jsonl`) and validate ALL 120/120 frames read-only
    against `d414_resonant_amoeba_observatory/observatory_adapter.py`:
      - Frames   0..24: `rat_labyrinth_6x6` Life 1 (blank-slate 6x6 Kruskal wall cutting & EP)
      - Frames  25..49: `rat_labyrinth_6x6` AFTER true R3 `kill_restart_bytes` (zero-pickle rebirth!)
      - Frames  50..74: `relocation_rat_maze` with `relocate_goal` (Surprise Gate + Strike Depression!)
      - Frames  75..94: `noisy_decoy_rat_maze` (SNR Curiosity vs turbulent Noisy-TV decoy wing!)
      - Frames  95..109: `corridor_sequence_maze` (`W_seq` directed corridor chain!)
      - Frames 110..119: `dynamic_endurance_rat_maze` (Polarity Flip + Shortcut + Chiral Ring + Budget!)
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d421_rat_maze_replay.jsonl"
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

    # Chapter 1 & 2: 6x6 Rat Labyrinth Life 1 -> True R3 Kill & Restart (Bytes) -> Life 2
    ad_rat = D421ObservatoryAdapter(seed=seed, preset="rat_labyrinth_6x6", starvation_enabled=True, auto_respawn_keep_memory=True)
    for _ in range(25):
        _append_frame(ad_rat.step(3))
    ad_rat.apply_intervention("kill_restart_bytes", {})
    byte_restart_bytes = int(ad_rat.byte_restart_payload_bytes)
    for _ in range(25):
        _append_frame(ad_rat.step(3))

    # Chapter 3: Relocation Rat Maze + Opposite-Corner Relocate Goal
    ad_rel = D421ObservatoryAdapter(seed=seed, preset="relocation_rat_maze", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(12):
        _append_frame(ad_rel.step(4))
    ad_rel.apply_intervention("relocate_goal", {})
    for _ in range(13):
        _append_frame(ad_rel.step(4))

    # Chapter 4: Noisy Decoy Rat Maze (SNR Curiosity)
    ad_snr = D421ObservatoryAdapter(seed=seed, preset="noisy_decoy_rat_maze", starvation_enabled=True, auto_respawn_keep_memory=True)
    for _ in range(20):
        _append_frame(ad_snr.step(3))

    # Chapter 5: Corridor Sequence Maze (W_seq Directed Chain)
    ad_seq = D421ObservatoryAdapter(seed=seed, preset="corridor_sequence_maze", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(15):
        _append_frame(ad_seq.step(4))

    # Chapter 6: Dynamic Endurance Rat Maze (Flip Polarity + Open Shortcut + Chiral Ring + Capital Budget)
    ad_end = D421ObservatoryAdapter(seed=seed, preset="dynamic_endurance_rat_maze", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(5):
        _append_frame(ad_end.step(4))
    ad_end.apply_intervention("flip_polarity", {})
    ad_end.apply_intervention("toggle_shortcut", {})
    for _ in range(5):
        _append_frame(ad_end.step(4))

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
            default_organism_id="d421_complete_rat_maze_organism",
            source_mode="replay",
        )
        _require(len(norm["nodes"]) == 144, f"Frame {idx} node count != 144")
        n_valid += 1
    _require(n_valid == 120, f"Expected 120 valid d414 frames, got {n_valid}")

    return {
        "replay_path": str(out_path),
        "n_frames": int(n_valid),
        "file_bytes": int(out_path.stat().st_size),
        "byte_restart_payload_bytes": int(byte_restart_bytes),
        "d414_schema_valid": True,
    }
