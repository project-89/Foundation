"""
Stage 6 Live Darkfield Strategic Grand Rat-Maze Observatory Adapter (`d422_observatory.py`).

Wraps `StrategicMazeWorld` + `StrategicLivingMind` into the exact canonical `d414`
144-node frame envelope (`schema_version=1`, `nodes[144]`, `edges[]`, `constellations{}`,
`world{}`, `dish{}`, `brain{}`, `telemetry{}`, `replay{}`) while exposing ALL Stage 6
strategic coherence-physics organs live:
  1. Default `grand_rat_maze_7x7_gauntlet` (`33` interior walls when locked, `7x7` Kruskal
     Grand Rat Labyrinth with Locked Door + zero-reward Key Switch + nutrients/toxins +
     Goal Relocation) plus `causal_key_door_maze`, `periodic_patch_labyrinth`,
     `nonabelian_probe_labyrinth`, and `proto_language_twin_maze`.
  2. Dual-sheet (`M = 2`) `56 x 56` `"Inside Head"` egocentric conductance atlas showing
     Active Sheet (`S0: Door Locked` vs `S1: Door Open`), whisker-cut wall scars (`1 - g`),
     screened-Poisson wave field (`phi * psi`), EP food attractors (`M_pos * mem_res`),
     toxin sinks (`M_neg`), pure-ODE Surprise Gate / Strike Depression (`food_surp`,
     `1 - mem_res`), AND Causal Subgoal Bridge (`C_causal_map + C_causal_bank`).
  3. Organ 2: 8-Band `BellTransport` Time-Cell Equalizer (`BELL_RHO = 2.0`, peak maturities
     `tau* = [3, 6, 12, 24, 48, 96, 192, 384]`) + periodic refill patch maturity telemetry.
  4. Organ 3: Live `SU(2)` Spinor Bloch Vector (`<sigma_x>, <sigma_y>, <sigma_z>`) vs
     Abelian `U(1)` quotient twin, `<psi|W_pol|psi>`, Active-Questioning `q_hat` coherence
     gauge, and Clear vs Masked portal indicator.
  5. Organ 4: 4-Channel `MOUTH`/`EAR` Phase-Coded Proto-Language Phasor Dial (`64` bytes,
     zero weight copying, zero coordinates, removable severing invariance).
  6. 8-Node Non-Reciprocal Chiral Ring Pacemaker (`I_chiral`), Surprise Gate Meter,
     Conserving Squared-Coupling Capital Budget (`C_cap = 0.96`), and True `R3` Zero-Pickle
     `Kill & Restart (Bytes)` (`serialize_to_bytes()` -> destroy -> `from_bytes()`).
  7. Verified `120`-frame `d414`-compatible showcase replay (`artifacts/d422_strategic_replay.jsonl`).

ZERO edits to any locked `d422` file in `PREREG_LOCK.json`, `d414`, or `d421`.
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

from d422_engine import (  # noqa: E402
    BELL_RHO,
    CUBIC_BODY,
    D422Config,
    EXCITABILITY_BODY,
    FIRST_HIDDEN,
    N_BODY,
    N_CHIRAL_RING,
    N_HIDDEN,
    N_MOTOR,
    N_SENSORY,
    N_TIME_BANDS,
    TIME_PEAK_TAUS,
    StrategicLivingMind,
    _nb_bond_weighted_grad,
)
from d422_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D422WorldConfig,
    MAZE_PRESETS,
    N_CHEM_BANKS,
    N_CUE_DIM,
    N_EAR_CHANNELS,
    N_WHISKERS,
    StrategicMazeWorld,
    _make_orthonormal_complex_bank,
    _nb_point_to_segment,
    _require,
    _rot_pt,
    _wrap_angle,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)

MAX_SEED = 2_147_483_647
MAX_WALLS = 64
MAX_ENTITIES = 40
N_MANIFOLD = 16
N_PACEMAKER = 48     # 8-band Time Cells (40) + 8-node Chiral Ring (8)
N_EAR_NODES = 8      # 4-channel EAR resonator cluster (x2)
N_MOUTH_NODES = 8    # 4-channel MOUTH efferent cluster (x2)
N_TOTAL_NODES = N_BODY + N_MANIFOLD + N_PACEMAKER + N_EAR_NODES + N_MOUTH_NODES  # Exact 144 nodes!
MANIFOLD_START = N_BODY
PM_START = MANIFOLD_START + N_MANIFOLD
EAR_START = PM_START + N_PACEMAKER
MOUTH_START = EAR_START + N_EAR_NODES
N_CONTOUR_POINTS = 48
LIFE_PAUSE_TICKS = 14

DEFAULT_PRESET = "grand_rat_maze_7x7_gauntlet"
DEFAULT_SEED = 42211

OBSERVATORY_PRESETS: tuple[str, ...] = (
    "grand_rat_maze_7x7_gauntlet",
    "causal_key_door_maze",
    "periodic_patch_labyrinth",
    "nonabelian_probe_labyrinth",
    "proto_language_twin_maze",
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
      - Sensory   (0..15):   left-upper sensory lobe (4 banks x 4 quadrature phases)
      - Motor     (16..31):  lower thrust ring
      - Hidden    (32..63):  central Stuart-Landau ganglion (4 banks x 8 units)
      - Manifold  (64..79):  right-upper Zero-GPS SLAM, C_causal, SU(2) Spinor & Surprise crown
      - Pacemaker (80..127): upper 8-band BellTransport Time Cells (40) + 8-node Chiral Ring (8)
      - Ear       (128..135): left-lower 4-channel EAR harmonic resonator cluster
      - Mouth     (136..143): right-lower 4-channel MOUTH phase-coded broadcast cluster
    """
    coords: list[list[float]] = []
    for i in range(N_SENSORY):
        ang = 2.0 * math.pi * i / float(N_SENSORY)
        coords.append([
            round(-1.68 + 0.54 * math.cos(ang), 3),
            round(0.48 + 0.14 * math.sin(2.0 * ang), 3),
            round(0.36 + 0.54 * math.sin(ang), 3),
        ])
    for i in range(N_MOTOR):
        ang = 2.0 * math.pi * i / float(N_MOTOR)
        coords.append([
            round(0.88 * math.cos(ang), 3),
            round(-1.52 + 0.10 * math.cos(2.0 * ang), 3),
            round(0.28 + 0.88 * math.sin(ang), 3),
        ])
    for i in range(N_HIDDEN):
        y_rel = 0.52 - 1.04 * (i / float(max(1, N_HIDDEN - 1)))
        ang = i * 2.39996323
        rad = 0.72 * math.sqrt(max(0.18, 1.0 - y_rel * y_rel))
        coords.append([
            round(rad * math.cos(ang), 3),
            round(-0.14 + 0.50 * y_rel, 3),
            round(rad * math.sin(ang), 3),
        ])
    for i in range(N_MANIFOLD):
        ang = 2.0 * math.pi * i / float(N_MANIFOLD)
        coords.append([
            round(1.68 + 0.66 * math.cos(ang), 3),
            round(0.44 + 0.38 * math.sin(ang), 3),
            round(-0.18 + 0.52 * math.sin(ang + 0.7), 3),
        ])
    # 8 concentric BellTransport Time-Cell bands (40 nodes = 8 x 5) + inner 8-node Chiral Ring = 48
    for b_idx in range(N_TIME_BANDS):
        ring_r = 0.56 + 0.145 * b_idx
        ring_y = 1.62 + 0.06 * math.sin(b_idx * 0.7)
        for k in range(5):
            ang = 2.0 * math.pi * (k + 0.18 * b_idx) / 5.0
            coords.append([
                round(ring_r * math.cos(ang), 3),
                round(ring_y + 0.05 * math.cos(ang), 3),
                round(-0.32 + ring_r * math.sin(ang), 3),
            ])
    for k in range(N_CHIRAL_RING):
        ang = 2.0 * math.pi * k / float(N_CHIRAL_RING)
        coords.append([
            round(0.32 * math.cos(ang), 3),
            round(1.80 + 0.04 * math.cos(ang), 3),
            round(-0.32 + 0.32 * math.sin(ang), 3),
        ])
    # 8 EAR nodes (left-lower wing, cleanly separated)
    for k in range(N_EAR_NODES):
        ang = 2.0 * math.pi * k / float(N_EAR_NODES)
        coords.append([
            round(-1.92 + 0.36 * math.cos(ang), 3),
            round(-0.96 + 0.24 * math.sin(ang), 3),
            round(-0.62 + 0.34 * math.sin(ang + 0.6), 3),
        ])
    # 8 MOUTH nodes (right-lower wing, cleanly separated)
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


def _wave_channels_to_list(wave: np.ndarray, bank_to_role: dict[int, str]) -> list[dict[str, Any]]:
    arr = np.asarray(wave, dtype=np.complex128).reshape(-1)
    out: list[dict[str, Any]] = []
    for b in range(N_EAR_CHANNELS):
        z = complex(arr[b]) if b < len(arr) else 0.0 + 0.0j
        out.append({
            "bank": int(b),
            "role": str(bank_to_role.get(b, f"B{b}")),
            "re": _sf(z.real, 4),
            "im": _sf(z.imag, 4),
            "amp": _sf(abs(z), 4),
            "phase": _sf(math.atan2(z.imag, z.real) if abs(z) > 1e-9 else 0.0, 4),
        })
    return out


class ObservatoryAdapter(abc.ABC):
    organism_id: str = "d422_causal_nonabelian_organism"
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


class D422ObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Stage 6 Strategic Grand Rat-Maze Darkfield Observatory session."""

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
        self.organism_id = "d422_causal_nonabelian_organism"
        self.source_mode = "live"
        self.paused = False
        self.speed = 1.0

        # Multi-life / R3 byte-restart / relocation / strategic trackers
        self.life_number = 1
        self._life_start_step = 0
        self._life_start_goals = 0
        self.life_first_capture_step: int | None = None
        self.life1_capture_step: int | None = None
        self.life_history: list[dict[str, Any]] = []
        self._life_end_cooldown = 0
        self._life_end_reason: str | None = None

        self.polarity_flipped: bool = False
        self.byte_restart_count: int = 0
        self.byte_restart_payload_bytes: int = 0
        self.byte_restart_sha: str = ""
        self.last_restart_kind: str = "none"
        self.goal_relocations_count: int = 0
        self._last_reloc_old_xy: tuple[float, float] | None = None
        self._reloc_flash_ticks: int = 0
        self._prev_gate_openings: int = 0
        self._gate_flash_ticks: int = 0
        self._door_flash_ticks: int = 0
        self._prev_door_open: bool = False
        self._wseq_waypoints_seen: int = 0
        self._prev_wseq_wp_xy: tuple[float, float] | None = None

        # ST3a / ST3b portal session trackers
        self._portal_trial_idx: int = 0
        self._portal_global_sign: int = 1
        self._portal_probe_side: int = 1
        self._portal_masked_override: bool | None = None
        self.portal_trials_done: int = 0
        self.portal_trials_correct: int = 0
        self.portal_probe_detours: int = 0

        # ST5 Proto-Language MOUTH -> EAR trackers
        self._active_ear_wave: np.ndarray = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)
        self._ear_source: str = "silent"
        self.captured_mouth_wave: np.ndarray = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)
        self.mouth_broadcast_count: int = 0
        self.mouth_broadcast_sha: str = ""
        self._mouth_flash_ticks: int = 0
        self._veteran_wave_cache: dict[int, np.ndarray] = {}

        self._prev_world_pos: tuple[float, float] = (0.0, 0.0)
        self._last_vel: tuple[float, float] = (0.0, 0.0)
        self._last_wave_coh: float = 0.0
        self._last_wave_angle_world: float = 0.0
        self._last_feelers: list[dict[str, Any]] = []
        self._last_whisker_max: float = 0.0
        self._last_onset_pulse: float = 0.0
        self._shared_bank_perm: tuple[int, int, int, int] = (0, 1, 2, 3)
        self._shared_lm_bank: tuple[np.ndarray, np.ndarray] | None = None
        self._shared_cue_bank: np.ndarray | None = None
        self._birth_ref: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self._think_cost_total: float = 0.0
        self._act_cost_total: float = 0.0
        self._build_session()

    def _init_shared_sensory_banks(self) -> None:
        perm_rng = np.random.default_rng([20261129, 94223, self.seed])
        perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        self._shared_bank_perm = (perm[0], perm[1], perm[2], perm[3])
        tex_rng = np.random.default_rng([20261129, 94227, self.seed])
        self._shared_lm_bank = (
            _make_orthonormal_complex_bank(tex_rng, 24, 8),
            _make_orthonormal_complex_bank(tex_rng, 24, 8),
        )
        cue_rng = np.random.default_rng([20261129, 94229, self.seed])
        self._shared_cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, N_CUE_DIM)

    def _train_or_get_veteran_wave(self) -> np.ndarray:
        """Train a quick genuine Veteran on a twin 6x6 maze (same bank_perm) to emit a real 64 B wave."""
        if self.seed in self._veteran_wave_cache:
            return self._veteran_wave_cache[self.seed].copy()
        w_cfg = D422WorldConfig(
            preset="proto_language_twin_maze",
            initial_viability=1.65,
            act_thrust_cost=0.0036,
            starvation_enabled=False,
            permute_banks=False,
            sigma_odom=0.0045,
            sigma_gyro=0.011,
        )
        vet_world = StrategicMazeWorld(
            (self.seed * 7 + 501) % (MAX_SEED - 1),
            w_cfg,
            shared_bank_perm=self._shared_bank_perm,
        )
        vet_cfg = D422Config(n_sheets=2, enable_causal_subgoal=True, mouth_enabled=True, ear_enabled=True)
        vet_org = StrategicLivingMind((self.seed * 7 + 504) % (MAX_SEED - 1), vet_cfg)
        for _ in range(360):
            if vet_world.goal_captures >= 1 or vet_world.starved:
                break
            obs = vet_world.observe()
            dec = vet_org.step(obs)
            cons = sanitize_consequence(vet_world.apply_action(dec))
            vet_org.observe_consequence(cons)
        wave = vet_org.mouth_broadcast()
        self._veteran_wave_cache[self.seed] = wave.copy()
        return wave

    def _make_world_config(self, preset: str) -> D422WorldConfig:
        is_grand7 = preset == "grand_rat_maze_7x7_gauntlet"
        is_causal = preset == "causal_key_door_maze"
        is_patch = preset == "periodic_patch_labyrinth"
        is_portal = preset == "nonabelian_probe_labyrinth"
        is_proto = preset == "proto_language_twin_maze"

        # Balanced alternating portal order and Clear/Masked schedule
        p_ord = int(self._portal_trial_idx % 2)
        if self._portal_masked_override is not None:
            p_masked = bool(self._portal_masked_override)
        else:
            p_masked = bool(((self._portal_trial_idx // 2) % 2) == 1)

        return D422WorldConfig(
            preset=preset,
            rotation_rad=0.0,
            initial_viability=2.50 if is_portal else (1.65 if (is_grand7 or is_patch or is_proto) else 1.55),
            act_thrust_cost=0.0036 if (is_grand7 or is_proto) else (0.0040 if is_patch else 0.0038),
            starvation_enabled=False if (is_patch or is_portal) else self.starvation_enabled,
            respawn_goal_on_capture=False,
            respawn_agent_on_goal=False,
            permute_banks=not is_portal,
            sigma_odom=0.0035 if is_portal else 0.0045,
            sigma_gyro=0.008 if is_portal else 0.011,
            patch_t_fast=34,
            patch_t_slow=102,
            patch_harvest_gain=0.55,
            patch_premature_cost=-0.22,
            patch_probe_cooldown=11,
            portal_order=p_ord,
            portal_masked=p_masked,
            portal_global_sign=int(self._portal_global_sign),
            probe_side=int(self._portal_probe_side),
            portal_goal_gain=1.00,
            portal_toxin_penalty=-1.40,
            probe_activation_cost=0.40,
        )

    def _build_session(self) -> None:
        self._init_shared_sensory_banks()
        rng_p = np.random.default_rng([20261129, 64223, self.seed])
        self._portal_global_sign = +1 if int(rng_p.integers(0, 2)) == 0 else -1
        self._portal_probe_side = +1 if int(rng_p.integers(0, 2)) == 0 else -1
        self._portal_trial_idx = 0
        self._portal_masked_override = None
        self.portal_trials_done = 0
        self.portal_trials_correct = 0
        self.portal_probe_detours = 0

        w_cfg = self._make_world_config(self.preset)
        self.world = StrategicMazeWorld(
            self.seed,
            w_cfg,
            shared_bank_perm=None if self.preset == "nonabelian_probe_labyrinth" else self._shared_bank_perm,
            shared_landmark_bank=self._shared_lm_bank,
            shared_cue_bank=self._shared_cue_bank,
        )
        o_cfg = D422Config(n_sheets=2)
        self.org = StrategicLivingMind(self.seed, o_cfg)

        if self.preset == "nonabelian_probe_labyrinth":
            self.org.begin_new_portal_trial(allow_probe=True)

        self._active_ear_wave = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)
        self._ear_source = "silent"
        self.captured_mouth_wave = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)
        self.mouth_broadcast_count = 0
        self.mouth_broadcast_sha = ""
        self._mouth_flash_ticks = 0

        if self.preset == "proto_language_twin_maze":
            vet_wave = self._train_or_get_veteran_wave()
            self._active_ear_wave = vet_wave.copy()
            self.captured_mouth_wave = vet_wave.copy()
            self.mouth_broadcast_sha = hashlib.sha256(vet_wave.tobytes()).hexdigest()[:12]
            self._ear_source = "veteran"
            self.world.set_ear_wave(vet_wave)

        self._birth_ref = (float(self.world.birth_x), float(self.world.birth_y), float(self.world.birth_heading))
        self.polarity_flipped = False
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
        self._door_flash_ticks = 0
        self._prev_door_open = bool(self.world.door_open)
        self._wseq_waypoints_seen = 0
        self._prev_wseq_wp_xy = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_wave_coh = 0.0
        self._last_wave_angle_world = float(self.world.heading)
        self._last_whisker_max = 0.0
        self._last_onset_pulse = 0.0
        self._think_cost_total = 0.0
        self._act_cost_total = 0.0
        self._last_feelers = self._build_feelers()

    def _bank_to_role_map(self) -> dict[int, str]:
        rtb = self.world.role_to_bank
        if self.preset == "periodic_patch_labyrinth":
            return {
                int(rtb["patch_a"]): "Patch A",
                int(rtb["patch_b"]): "Patch B",
                int(rtb["toxin"]): "Bank C",
                int(rtb["key_switch"]): "Bank D",
            }
        if self.preset == "nonabelian_probe_labyrinth":
            return {0: "Wing", 1: "B1", 2: "B2", 3: "Probe"}
        if self.polarity_flipped:
            return {
                int(rtb["goal"]): "Goal",
                int(rtb["nutrient"]): "Toxin*",
                int(rtb["toxin"]): "Nutr*",
                int(rtb["key_switch"]): "Key",
            }
        return {
            int(rtb["goal"]): "Goal",
            int(rtb["nutrient"]): "Nutr",
            int(rtb["toxin"]): "Toxin",
            int(rtb["key_switch"]): "Key",
        }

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

    def _spawn_next_portal_world(self) -> None:
        saved_step = int(self.world.step_count)
        saved_think = int(self.world.think_ticks)
        saved_act = int(self.world.act_ticks)
        saved_goals = int(self.world.goal_captures)
        saved_nuts = int(self.world.nutrient_captures)
        saved_tox = int(self.world.toxin_hits)
        saved_cross = int(self.world.wall_crossings_count)
        saved_ver = int(self.world.ticks_verified_zero_crossings)
        saved_legs = int(self.world.legs_verified_zero_crossings)

        self._portal_trial_idx += 1
        w_cfg = self._make_world_config("nonabelian_probe_labyrinth")
        self.world = StrategicMazeWorld(
            (self.seed + 1000 + self._portal_trial_idx) % (MAX_SEED - 1),
            w_cfg,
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
        self.world.legs_verified_zero_crossings = saved_legs
        self.org.begin_new_portal_trial(allow_probe=True)
        self._birth_ref = (float(self.world.birth_x), float(self.world.birth_y), float(self.world.birth_heading))

    def _start_new_life_keep_memory(self, *, reason: str = "manual") -> None:
        """
        Respawn same organism at Start keeping ALL learned couplings, dual-sheet 56x56 Atlas,
        C_causal subgoal bridge, Time Cells, SU(2) W_pol, W_seq, and custom user walls intact,
        while re-locking the Door so you watch learned Key -> Door -> Goal mastery!
        """
        self._record_life_history(reason)
        self.life_number += 1
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self.last_restart_kind = "new_trial"

        if self.preset == "nonabelian_probe_labyrinth":
            self._spawn_next_portal_world()
        else:
            self.world.respawn_at_start(
                jitter_pos=0.025,
                jitter_ang=0.16,
                reset_entities=True,
                reset_viability=True,
                relock_door=True,
            )
            self.world.set_ear_wave(self._active_ear_wave)
            self.org.begin_new_life(clear_fatigue=True)

        self._prev_door_open = bool(self.world.door_open)
        self._life_start_step = int(self.world.step_count)
        self._life_start_goals = int(self.world.goal_captures)
        self.life_first_capture_step = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_feelers = self._build_feelers()

    def _kill_and_restart_from_bytes_unlocked(self) -> dict[str, Any]:
        """
        True R3 Zero-Pickle Byte Kill-and-Restart:
          1. Serialize ONLY learned physics state (`gx, gy, M_bank, mem_res, food_conf,
             food_surp, C_grid_lm, C_hd_lm, W_seq, body_C, C_causal_map, C_causal_bank,
             w_time, b_time, w_time_shared, w_pol`) via `serialize_to_bytes()`.
          2. Destroy the live organism Python object (`del self.org`).
          3. Reconstruct a brand-new `StrategicLivingMind` via `from_bytes()`
             (discarding ALL transient dynamical states: `z_hd, z_grid, z_body, psi, phi,
             fatigue, elig_*, live spinor, live ear_z, chiral phase`).
          4. Respawn at Start with Door re-locked and ZERO GPS given!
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
        saved_causal_c = int(self.org.causal_consolidations_count)
        saved_tc_upd = int(self.org.time_cell_ep_updates)
        saved_port_upd = int(self.org.portal_ep_updates)
        saved_cut = float(self.org.total_bond_cut_l1)
        saved_grow = float(self.org.total_bond_grow_l1)

        del self.org

        self.byte_restart_count += 1
        new_org_seed = (self.seed + 7919 * self.byte_restart_count) % (MAX_SEED - 1)
        reborn = StrategicLivingMind.from_bytes(blob, new_org_seed, saved_cfg)
        _require(abs(reborn.z_hd - (1.0 + 0.0j)) < 1e-12, "Transient z_hd not reset on byte restart")
        _require(float(np.max(reborn.fatigue)) == 0.0, "Transient fatigue not reset on byte restart")
        _require(float(np.max(np.abs(reborn.ear_z))) == 0.0, "Transient ear_z not reset on byte restart")

        # Carry monotonic lifetime diagnostic counters for observatory display
        reborn.lyapunov_violations = saved_lyap
        reborn.ep_updates_count = saved_ep_upd
        reborn.surprise_gate_openings = saved_gate_op
        reborn.w_seq_updates_count = saved_wseq_upd
        reborn.causal_consolidations_count = saved_causal_c
        reborn.time_cell_ep_updates = saved_tc_upd
        reborn.portal_ep_updates = saved_port_upd
        reborn.total_bond_cut_l1 = saved_cut
        reborn.total_bond_grow_l1 = saved_grow

        self.org = reborn
        self.byte_restart_payload_bytes = int(payload_len)
        self.byte_restart_sha = str(sha_short)
        self.last_restart_kind = "byte_kill_restart"

        self.life_number += 1
        self._life_end_cooldown = 0
        self._life_end_reason = None

        if self.preset == "nonabelian_probe_labyrinth":
            self._spawn_next_portal_world()
        else:
            self.world.respawn_at_start(
                jitter_pos=0.025,
                jitter_ang=0.16,
                reset_entities=True,
                reset_viability=True,
                relock_door=True,
            )
            self.world.set_ear_wave(self._active_ear_wave)
            self.org.begin_new_life(clear_fatigue=True)

        self._prev_door_open = bool(self.world.door_open)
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
        """Secretly relocate hidden Golden Goal to opposite walled wing (zero notice to organism!)."""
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

        tu, tv = self.world._reloc_target_local
        if math.hypot(tu - old_u, tv - old_v) < 0.25:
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

    def _toggle_door_unlocked(self, force_open: bool | None = None) -> bool:
        has_door = any(w.get("is_door", False) for w in self.world.walls)
        if not has_door:
            return bool(self.world.door_open)
        target_open = (not self.world.door_open) if force_open is None else bool(force_open)
        self.world._set_door_state(opened=target_open)
        if not target_open:
            # Re-arm the Causal Key Switch when manually relocking the door!
            for e in self.world.entities:
                if e["kind"] == "key_switch":
                    e["active"] = True
        self._door_flash_ticks = 22
        self._prev_door_open = bool(self.world.door_open)
        return bool(self.world.door_open)

    def _flip_polarity_unlocked(self) -> bool:
        """Invert Green Nutrient <-> Red Toxin metabolic polarity while keeping chemical bank IDs fixed!"""
        self.polarity_flipped = not self.polarity_flipped
        for ent_list in (self.world.entities, self.world._initial_entities):
            for e in ent_list:
                if e["kind"] == "nutrient":
                    e["kind"] = "toxin"
                    e["value"] = float(self.world.cfg.toxin_penalty)
                    e["cooldown"] = 0
                elif e["kind"] == "toxin":
                    e["kind"] = "nutrient"
                    e["value"] = float(self.world.cfg.nutrient_gain)
                    e["cooldown"] = 0
        return bool(self.polarity_flipped)

    def _broadcast_mouth_unlocked(self, params: dict[str, Any]) -> dict[str, Any]:
        """Capture exact 64-byte 4-channel complex phase-coded wave from Veteran MOUTH."""
        wave = self.org.mouth_broadcast()
        _require(wave.shape == (N_EAR_CHANNELS,) and wave.nbytes == 64, "Invalid MOUTH broadcast wave")
        scramble = bool(params.get("scramble", False))
        if scramble:
            rng_s = np.random.default_rng([20261129, 75501, self.seed, self.mouth_broadcast_count + 1])
            wave = wave * np.exp(1j * rng_s.uniform(0.0, 2.0 * math.pi, size=N_EAR_CHANNELS))
        self.captured_mouth_wave = wave.copy()
        self.mouth_broadcast_count += 1
        self.mouth_broadcast_sha = hashlib.sha256(wave.tobytes()).hexdigest()[:12]
        self._mouth_flash_ticks = 26

        apply_ear = bool(params.get("apply_to_ear", False))
        if apply_ear or (self.preset == "proto_language_twin_maze" and float(np.max(np.abs(wave))) > 0.05):
            self._active_ear_wave = wave.copy()
            self._ear_source = "scrambled" if scramble else "live_mouth"
            self.world.set_ear_wave(wave)
        elif scramble and float(np.max(np.abs(self._active_ear_wave))) > 0.05:
            rng_s = np.random.default_rng([20261129, 75501, self.seed, self.mouth_broadcast_count + 1])
            scr = self._active_ear_wave * np.exp(1j * rng_s.uniform(0.0, 2.0 * math.pi, size=N_EAR_CHANNELS))
            self._active_ear_wave = scr
            self._ear_source = "scrambled"
            self.world.set_ear_wave(scr)

        return {
            "bytes": int(wave.nbytes),
            "sha256_short": self.mouth_broadcast_sha,
            "broadcast_count": int(self.mouth_broadcast_count),
            "channels": _wave_channels_to_list(wave, self._bank_to_role_map()),
        }

    # ------------------------------------------------------------------
    # Observatory Helpers: Feelers, Dual-Sheet 56x56 Atlas, Stage 6 Organs, 144-Node Brain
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
        Extract full `56 x 56` active dual-sheet Atlas (`S0: Door Locked` vs `S1: Door Open`):
          - `wall_scar` (1 - g conductance barrier on active sheet)
          - `psi` (log-compressed screened-Poisson resonance field `phi * psi`)
          - `m_pos` (EP-learned positive food attractors weighted by `mem_res`)
          - `m_neg` (EP-learned negative toxin sinks)
          - `surp_dep` (Strike Depression `1 - mem_res` + `food_surp`)
          - `causal_sub` (Organ 1 Causal Subgoal Bridge `C_causal_map + C_causal_bank * M_bank`)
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
        if self.org.cfg.ear_enabled:
            v_banks = v_banks + float(self.org.cfg.ear_val_gain) * np.real(self.org.ear_z)

        eff_causal_bank = self.org.C_causal_bank.copy()
        if self.org.cfg.ear_enabled:
            eff_causal_bank += float(self.org.cfg.ear_key_gain) * np.maximum(0.0, np.imag(self.org.ear_z))

        m_pos = np.zeros((G, G), dtype=np.float64)
        m_neg = np.zeros((G, G), dtype=np.float64)
        surp_dep = np.zeros((G, G), dtype=np.float64)
        causal_sub = np.clip(self.org.C_causal_map / 1.25, 0.0, 1.0)
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            cb = float(eff_causal_bank[b])
            if cb > 0.05:
                causal_sub = np.maximum(causal_sub, np.clip(cb * self.org.M_bank[m, b] / 1.10, 0.0, 1.0))
            if vb > 0.004:
                w_p = min(1.0, vb / 0.045)
                eff_pos = w_p * self.org.M_bank[m, b] * self.org.mem_res[m, b]
                m_pos = np.maximum(m_pos, eff_pos)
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

        bx, by, bhd = self._birth_ref
        est_x, est_y = _subj_to_world(float(self.org.x_hat), float(self.org.y_hat), bx, by, bhd)
        est_hd = _wrap_angle(bhd + float(self.org.theta_hat))
        pose_err = math.hypot(est_x - float(self.world.x), est_y - float(self.world.y))
        hd_err = abs(_wrap_angle(est_hd - float(self.world.heading)))

        cb_ang = math.cos(bhd)
        sb_ang = math.sin(bhd)
        L = float(self.org.L)
        dx = float(self.org.dx)
        r_lim = float(self.world.cfg.dish_radius) + 0.05
        cells: list[list[int | float]] = []
        n_scar = 0
        n_pos = 0
        n_neg = 0
        n_dep = 0
        n_causal = 0
        for i in range(G):
            sx = -L + (float(i) + 0.5) * dx
            for j in range(G):
                sy = -L + (float(j) + 0.5) * dx
                wx = bx + sx * cb_ang - sy * sb_ang
                wy = by + sx * sb_ang + sy * cb_ang
                if wx * wx + wy * wy > r_lim * r_lim:
                    continue
                ws = float(wall_scars[i, j])
                ps = float(psi_norm[i, j])
                mp = float(m_pos[i, j])
                mn = float(m_neg[i, j])
                sd = float(surp_dep[i, j])
                cc = float(causal_sub[i, j])
                ws_q = 0 if ws < 0.16 else round(ws, 2)
                ps_q = 0 if ps < 0.36 else round(ps, 2)
                mp_q = 0 if mp < 0.12 else round(mp, 2)
                mn_q = 0 if mn < 0.12 else round(mn, 2)
                sd_q = 0 if sd < 0.16 else round(sd, 2)
                cc_q = 0 if cc < 0.12 else round(cc, 2)
                if ws_q != 0:
                    n_scar += 1
                if mp_q != 0:
                    n_pos += 1
                if mn_q != 0:
                    n_neg += 1
                if sd_q != 0:
                    n_dep += 1
                if cc_q != 0:
                    n_causal += 1
                if ws_q != 0 or ps_q != 0 or mp_q != 0 or mn_q != 0 or sd_q != 0 or cc_q != 0:
                    cells.append([i, j, ws_q, ps_q, mp_q, mn_q, sd_q, cc_q])

        mean_open = 0.5 * (float(np.mean(self.org.gx[m])) + float(np.mean(self.org.gy[m])))

        return {
            "grid_n": G,
            "map_half_extent": _sf(L, 4),
            "birth_x": _sf(bx, 4),
            "birth_y": _sf(by, 4),
            "birth_heading": _sf(bhd, 4),
            "active_sheet": m,
            "sheet_label": "S1: Door Open" if m == 1 else "S0: Door Locked",
            "door_open": bool(self.world.door_open),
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
            "n_causal_cells": int(n_causal),
            "cells": cells,
        }

    def _compute_stage6_organs_summary(self) -> dict[str, Any]:
        """Compute live telemetry for ALL Stage 6 Strategic Physics Organs & Classic Pillars."""
        m = int(self.org.active_sheet)
        v_banks = self.org.read_learned_bank_valences()
        bank_to_role = self._bank_to_role_map()

        # --- ORGAN 1: Coupled Two-Regime Causal Subgoal Bridge (`S0 <-> S1`) ---
        c_map_max = float(np.max(self.org.C_causal_map))
        c_bank_max = float(np.max(self.org.C_causal_bank))
        ear_key_max = float(np.max(np.maximum(0.0, np.imag(self.org.ear_z)))) if self.org.cfg.ear_enabled else 0.0
        elig_c_max = max(float(np.max(self.org._elig_causal_map)), float(np.max(self.org._elig_causal_bank)))
        key_bank = int(self.world.role_to_bank["key_switch"])
        causal_bridge = {
            "enabled": bool(self.org.cfg.enable_causal_subgoal),
            "active_sheet": m,
            "sheet_label": "S1: Door Open" if m == 1 else "S0: Door Locked",
            "door_open": bool(self.world.door_open),
            "door_flashed": bool(self._door_flash_ticks > 0),
            "key_activations": int(self.world.key_activations),
            "key_direct_reward_total": _sf(float(self.world.key_direct_reward_total), 6),
            "c_map_max": _sf(c_map_max, 4),
            "c_bank_max": _sf(c_bank_max, 4),
            "c_key_bank": _sf(float(self.org.C_causal_bank[key_bank]), 4),
            "c_effective_peak": _sf(max(c_map_max, c_bank_max, float(self.org.cfg.ear_key_gain) * ear_key_max), 4),
            "elig_max": _sf(elig_c_max, 4),
            "consolidations_count": int(self.org.causal_consolidations_count),
            "sheet1_ticks": int(self.org.sheet1_ticks),
        }

        # --- ORGAN 2: 8-Band BellTransport Time Cells (`BELL_RHO = 2.0`) + Periodic Patches ---
        tc_agg = np.max(self.org._last_tc_vec, axis=0)
        comp_agg = np.max(self.org._last_tc_comp, axis=0)
        # Pick primary active bank for weight readout (most recently active periodic bank or bank 0)
        active_tc_banks = [b for b in range(N_CHEM_BANKS) if bool(self.org.tc_active[b])]
        focus_b = active_tc_banks[0] if active_tc_banks else 0
        if len(active_tc_banks) > 1:
            # Prefer highest envelope bank
            focus_b = max(active_tc_banks, key=lambda b: float(np.max(self.org._last_tc_vec[b])))
        bands: list[dict[str, Any]] = []
        for k in range(N_TIME_BANDS):
            bands.append({
                "band": int(k),
                "tau": int(round(float(TIME_PEAK_TAUS[k]))),
                "activity": _sf(_clamp01(float(tc_agg[k])), 3),
                "comp_prob": _sf(_clamp01(float(comp_agg[k])), 3),
                "weight": _sf(float(self.org.w_time[focus_b, k]), 3),
            })

        patches_info: list[dict[str, Any]] = []
        for e in self.world.entities:
            if e["kind"] == "patch":
                pid = int(e["patch_id"])
                per = max(1, int(e["refill_period"]))
                age = int(e["ticks_since_harvest"])
                bk = int(e["bank"])
                u_m = float(self.org._last_tc_u[bk])
                t_tc = float(self.org.cfg.time_t_act)
                s_g = max(-20.0, min(20.0, u_m / max(1e-6, t_tc)))
                gate_val = 1.0 / (1.0 + math.exp(-s_g))
                patches_info.append({
                    "patch_id": pid,
                    "label": "Patch A" if pid == 0 else "Patch B",
                    "bank": bk,
                    "refill_period": per,
                    "ticks_since_harvest": age,
                    "maturity": _sf(min(1.0, float(age) / float(per)), 3),
                    "ready": bool(age >= per),
                    "learned_gate": _sf(gate_val, 3),
                    "harvests": int(self.world.patch_harvests_by_id[pid]) if pid < len(self.world.patch_harvests_by_id) else 0,
                    "premature": int(self.world.premature_visits_by_id[pid]) if pid < len(self.world.premature_visits_by_id) else 0,
                })

        time_cells = {
            "enabled": bool(self.org.cfg.enable_time_cells),
            "single_band": bool(self.org.cfg.time_cell_single_band),
            "bell_rho": float(BELL_RHO),
            "bands": bands,
            "patches": patches_info,
            "patch_harvests": int(self.world.patch_harvests),
            "premature_visits": int(self.world.premature_visits),
            "ep_updates": int(self.org.time_cell_ep_updates),
            "wait_ticks": int(self.org.time_cell_wait_ticks),
            "active_banks": [int(b) for b in active_tc_banks],
        }

        # --- ORGAN 3: Non-Abelian SU(2) Spinor Register & Active Questioning `q_hat` ---
        u_pol, q_hat, bloch = self.org.read_spinor_polarity_and_coherence()
        p_seq_str = "α→β" if int(self.world.cfg.portal_order) == 0 else "β→α"
        if self.preset == "nonabelian_probe_labyrinth":
            if self.org._portal_committed:
                q_action = "COMMIT R" if self.org._portal_choose_right else "COMMIT L"
            elif q_hat < float(self.org.cfg.active_q_thresh) and self.org.cfg.probe_policy == "gate":
                q_action = "PROBE"
            else:
                q_action = "RUSH"
        else:
            q_action = "STANDBY"
        su2_spinor = {
            "mode": "U(1)" if self.org.cfg.use_abelian_u1_twin else "SU(2)",
            "use_abelian_u1_twin": bool(self.org.cfg.use_abelian_u1_twin),
            "bloch": [_sf(float(bloch[0]), 4), _sf(float(bloch[1]), 4), _sf(float(bloch[2]), 4)],
            "w_pol": [_sf(float(self.org.w_pol[0]), 4), _sf(float(self.org.w_pol[1]), 4), _sf(float(self.org.w_pol[2]), 4)],
            "u_pol": _sf(float(u_pol), 4),
            "q_hat": _sf(float(q_hat), 4),
            "q_thresh": _sf(float(self.org.cfg.active_q_thresh), 3),
            "probe_policy": str(self.org.cfg.probe_policy),
            "portal_masked": bool(self.world.cfg.portal_masked),
            "portal_order": int(self.world.cfg.portal_order),
            "portal_seq_label": p_seq_str,
            "spinor_pulses": int(self.org._spinor_pulses),
            "probe_visited": bool(self.world.probe_visited),
            "action_state": q_action,
            "portal_ep_updates": int(self.org.portal_ep_updates),
            "trials_done": int(self.portal_trials_done),
            "trials_correct": int(self.portal_trials_correct),
            "probe_detours": int(self.portal_probe_detours),
        }

        # --- ORGAN 4: 4-Channel MOUTH / EAR Phase-Coded Proto-Language (64 B) ---
        live_mouth = self.org.mouth_broadcast()
        proto_language = {
            "mouth_enabled": bool(self.org.cfg.mouth_enabled),
            "ear_enabled": bool(self.org.cfg.ear_enabled),
            "bytes_per_wave": int(live_mouth.nbytes),
            "broadcast_count": int(self.mouth_broadcast_count),
            "broadcast_sha": str(self.mouth_broadcast_sha),
            "ear_source": str(self._ear_source),
            "flash": bool(self._mouth_flash_ticks > 0),
            "mouth_norm": _sf(float(np.linalg.norm(live_mouth)), 4),
            "ear_norm": _sf(float(np.linalg.norm(self.org.ear_z)), 4),
            "mouth_channels": _wave_channels_to_list(live_mouth, bank_to_role),
            "ear_channels": _wave_channels_to_list(self.org.ear_z, bank_to_role),
            "captured_channels": _wave_channels_to_list(self.captured_mouth_wave, bank_to_role),
        }

        # --- Surprise Gate & Strike Depression (`food_surp` vs `food_conf`, `mem_res`) ---
        pos_banks = [b for b in range(N_CHEM_BANKS) if float(v_banks[b]) > 0.004]
        if not pos_banks:
            pos_banks = [int(self.world.role_to_bank["goal"])]
        max_surp = 0.0
        max_conf = 0.0
        mem_res_vals: list[float] = []
        for b in pos_banks:
            max_surp = max(max_surp, float(np.max(self.org.food_surp[m, b])))
            max_conf = max(max_conf, float(np.max(self.org.food_conf[m, b])))
            mask = self.org.M_bank[m, b] > 0.15
            if bool(np.any(mask)):
                mem_res_vals.append(float(np.mean(self.org.mem_res[m, b][mask])))
        mean_mem_res = float(np.mean(mem_res_vals)) if mem_res_vals else float(np.mean(self.org.mem_res[m]))
        surprise_gate = {
            "enabled": bool(self.org.cfg.enable_surprise_gate),
            "food_surp": _sf(max_surp, 4),
            "food_conf": _sf(max_conf, 4),
            "mean_mem_res": _sf(mean_mem_res, 4),
            "gate_thresh": _sf(max(0.45, max_conf), 4),
            "gate_openings": int(self.org.surprise_gate_openings),
            "gate_flashed": bool(self._gate_flash_ticks > 0),
            "relocations_count": int(self.goal_relocations_count),
        }

        # --- Directed Asymmetric Complex STDP Sequence Memory `W_seq` ---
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
            "waypoints_projected": int(self._wseq_waypoints_seen),
            "active_waypoint": wp_world,
            "waypoint_ttl": int(self.org._seq_waypoint_ttl),
        }

        # --- 8-Node Non-Reciprocal Chiral Ring Pacemaker (`ChiralRing.lean`) ---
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

        # --- Conserving Squared-Coupling Capital Budget (`BudgetRule.lean`, C_cap = 0.96) ---
        mh = self.org.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
        cap_sq = float(np.sum(np.abs(mh) ** 2))
        c_cap = float(self.org.cfg.capital_budget_sq)
        capital_budget = {
            "enabled": bool(self.org.cfg.enable_capital_budget),
            "capital_sq": _sf(cap_sq, 4),
            "c_cap": _sf(c_cap, 4),
            "ratio": _sf(cap_sq / max(1e-9, c_cap), 4),
            "max_observed": _sf(float(self.org.max_capital_sq_observed), 4),
        }

        return {
            "causal_bridge": causal_bridge,
            "time_cells": time_cells,
            "su2_spinor": su2_spinor,
            "proto_language": proto_language,
            "surprise_gate": surprise_gate,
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

    def _build_brain_snapshot(self, organs: dict[str, Any]) -> dict[str, Any]:
        """Exact 144-oscillator canonical `d414`-compatible brain snapshot for `brain3d.js`."""
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        cb = organs["causal_bridge"]
        tc = organs["time_cells"]
        sp = organs["su2_spinor"]
        pl = organs["proto_language"]
        sg = organs["surprise_gate"]
        ws = organs["w_seq"]
        cr = organs["chiral_ring"]

        if cb["door_flashed"] or sg["gate_flashed"]:
            active_type = "working_context"
            active_intensity = 0.96
        elif pl["flash"] or float(pl["ear_norm"]) > 0.35:
            active_type = "sensory_onset"
            active_intensity = min(1.0, 0.45 + 0.55 * float(pl["ear_norm"]))
        elif self.preset == "nonabelian_probe_labyrinth" and float(sp["q_hat"]) > 0.45:
            active_type = "projective_rollout"
            active_intensity = float(sp["q_hat"])
        elif self._last_onset_pulse > 0.26:
            active_type = "sensory_onset"
            active_intensity = self._last_onset_pulse
        elif ws["active_waypoint"] is not None or self.org.last_mode == "think":
            active_type = "projective_rollout"
            active_intensity = max(0.45, self._last_wave_coh)
        elif elig_norm > 0.18:
            active_type = "eligibility"
            active_intensity = min(1.0, elig_norm / 1.5)
        else:
            active_type = "memory"
            active_intensity = max(0.26, self._last_wave_coh * 0.68)

        # 16 manifold oscillators: z_hd(0), z_grid(1..4), W_seq(5), Surp(6), C_causal(7), SU(2) spinor(8..9), wave(10..15)
        z_manifold = np.zeros(N_MANIFOLD, dtype=np.complex128)
        z_manifold[0] = self.org.z_hd
        z_manifold[1:5] = self.org.z_grid[0:4]
        z_manifold[5] = min(1.5, 0.25 + 0.55 * float(ws["fro_norm"])) * np.exp(1j * (0.4 + 2.0 * float(ws["asymmetry_ratio"])))
        z_manifold[6] = min(1.5, 0.20 + float(sg["food_surp"]) + (0.75 if sg["gate_flashed"] else 0.0)) * np.exp(-1j * (0.6 + float(sg["food_conf"])))
        c_amp = min(1.5, 0.24 + float(cb["c_effective_peak"]) + (0.55 if cb["door_open"] else 0.0))
        z_manifold[7] = c_amp * np.exp(1j * (1.57 if cb["door_open"] else -0.4))
        z_manifold[8] = self.org.psi_spin[0] * (0.5 + 0.9 * float(sp["q_hat"]))
        z_manifold[9] = self.org.psi_spin[1] * (0.5 + 0.9 * float(sp["q_hat"]))
        for k in range(6):
            bin_a = 2.0 * math.pi * k / 6.0
            amp_k = 0.20 + 0.85 * max(0.0, math.cos(bin_a - self._last_wave_angle_world)) * (0.4 + 0.6 * self._last_wave_coh)
            z_manifold[10 + k] = amp_k * np.exp(1j * (self._last_wave_angle_world + 0.2 * math.sin(bin_a)))

        live_mouth = self.org.mouth_broadcast()
        tc_bands = tc["bands"]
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
                p_wc = min(1.0, float(sg["food_surp"])) if sg["gate_flashed"] else (0.5 if cb["door_flashed"] else 0.0)
                p_elig = min(1.0, elig_norm * 0.45)
                p_roll = 0.0
                p_mem = 0.35 * min(1.0, float(cb["c_effective_peak"]) + 0.5 * float(ws["fro_norm"]))
            elif oid < PM_START:
                mi = oid - MANIFOLD_START
                z = z_manifold[mi]
                mod = "manifold"
                p_onset = 0.0
                p_wc = 0.92 if ((mi == 6 and sg["gate_flashed"]) or (mi == 7 and cb["door_flashed"])) else 0.0
                p_elig = 0.0
                p_roll = min(1.0, float(abs(z)))
                p_mem = max(self._last_wave_coh, 0.78 if (mi in (7, 8, 9) and (cb["door_open"] or float(sp["q_hat"]) > 0.45)) else 0.0)
            elif oid < EAR_START:
                pi = oid - PM_START
                mod = "pacemaker"
                if pi < 40:
                    b_idx = pi // 5
                    k_sub = pi % 5
                    b_info = tc_bands[b_idx]
                    act_b = float(b_info["activity"])
                    cmp_b = float(b_info["comp_prob"])
                    ph_b = 2.0 * math.pi * k_sub / 5.0 + 0.45 * b_idx + 1.4 * act_b
                    amp_b = 0.16 + 0.95 * act_b + 0.40 * cmp_b
                    z = amp_b * complex(math.cos(ph_b), math.sin(ph_b))
                    p_onset = 0.0
                    p_wc = cmp_b
                    p_elig = 0.0
                    p_roll = 0.0
                    p_mem = act_b
                else:
                    c_idx = (pi - 40) % N_CHIRAL_RING
                    z = self.org.chiral_p[c_idx]
                    i_c = max(0.0, float(cr["i_chiral"]))
                    p_onset = 0.0
                    p_wc = min(1.0, i_c)
                    p_elig = 0.0
                    p_roll = min(1.0, i_c * 0.85)
                    p_mem = min(1.0, i_c)
            elif oid < MOUTH_START:
                ei = oid - EAR_START
                ch = ei // 2
                mod = "ear"
                z_raw = self.org.ear_z[ch]
                amp_e = 0.14 + 1.15 * abs(z_raw)
                ph_e = float(np.angle(z_raw)) if abs(z_raw) > 1e-8 else (0.78 * ei)
                z = amp_e * complex(math.cos(ph_e), math.sin(ph_e))
                p_onset = min(1.0, abs(z_raw))
                p_wc = min(1.0, abs(z_raw.imag))
                p_elig = 0.0
                p_roll = 0.0
                p_mem = min(1.0, abs(z_raw))
            else:
                mi = oid - MOUTH_START
                ch = mi // 2
                mod = "mouth"
                z_raw = live_mouth[ch]
                amp_m = 0.14 + 1.15 * abs(z_raw) + (0.45 if pl["flash"] else 0.0)
                ph_m = float(np.angle(z_raw)) if abs(z_raw) > 1e-8 else (0.78 * mi)
                z = amp_m * complex(math.cos(ph_m), math.sin(ph_m))
                p_onset = 0.85 if pl["flash"] else 0.0
                p_wc = min(1.0, abs(z_raw.imag))
                p_elig = 0.0
                p_roll = min(1.0, abs(z_raw))
                p_mem = min(1.0, abs(z_raw))

            in_c = (
                (active_type == "sensory_onset" and (p_onset > 0.22 or mod == "ear"))
                or (active_type == "working_context" and (p_wc > 0.35 or (mod == "manifold" and (oid - MANIFOLD_START) in (6, 7))))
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
        edges.extend(r for _, r in sh_candidates[:20])
        edges.extend(r for _, r in mh_candidates[:22])

        # Chiral Ring directed non-reciprocal cycle edges (8 links around inner pacemaker ring!)
        if self.org.cfg.enable_chiral_pacemaker:
            i_c = max(0.0, float(cr["i_chiral"]))
            for k in range(N_CHIRAL_RING):
                a = PM_START + 40 + k
                b = PM_START + 40 + ((k + 1) % N_CHIRAL_RING)
                edges.append({
                    "i": a,
                    "j": b,
                    "weight": _sf(min(0.90, 0.35 + 0.55 * i_c), 3),
                    "elig": _sf(min(0.75, i_c * 0.7), 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(cr["phases"][k]), 3),
                    "constellation_id": 4,
                })

        # Manifold -> Motor wave & SU(2) steering links
        for k in range(0, N_MANIFOLD, 2):
            amp = float(abs(z_manifold[k]))
            if amp > 0.32:
                edges.append({
                    "i": MANIFOLD_START + k,
                    "j": N_SENSORY + k,
                    "weight": _sf(min(0.85, amp * 0.75), 3),
                    "elig": _sf(self._last_wave_coh * 0.5, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(np.angle(z_manifold[k])), 3),
                    "constellation_id": 3,
                })

        # Time-Cell bands -> Manifold links
        for b_idx in range(N_TIME_BANDS):
            act_b = float(tc_bands[b_idx]["activity"])
            if act_b > 0.08:
                edges.append({
                    "i": PM_START + b_idx * 5,
                    "j": MANIFOLD_START + (b_idx % 8),
                    "weight": _sf(min(0.85, 0.25 + 0.65 * act_b), 3),
                    "elig": _sf(act_b * 0.5, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(tc_bands[b_idx]["comp_prob"]), 3),
                    "constellation_id": 4,
                })

        # EAR -> Hidden / Manifold & Hidden -> MOUTH proto-language links
        for ch in range(N_EAR_CHANNELS):
            ea = float(abs(self.org.ear_z[ch]))
            if ea > 0.06:
                edges.append({
                    "i": EAR_START + ch * 2,
                    "j": FIRST_HIDDEN + ch * 8,
                    "weight": _sf(min(0.92, 0.30 + 0.65 * ea), 3),
                    "elig": _sf(ea * 0.6, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(np.angle(self.org.ear_z[ch])), 3),
                    "constellation_id": 5,
                })
            ma = float(abs(live_mouth[ch]))
            if ma > 0.06 or pl["flash"]:
                edges.append({
                    "i": FIRST_HIDDEN + ch * 8 + 4,
                    "j": MOUTH_START + ch * 2,
                    "weight": _sf(min(0.92, 0.30 + 0.65 * ma), 3),
                    "elig": _sf(ma * 0.6, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(np.angle(live_mouth[ch])), 3),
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
        organs: dict[str, Any],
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
            kind = str(e["kind"])
            rad = 0.046 if kind == "goal" else (0.044 if kind in ("key_switch", "patch", "probe_beacon") else 0.036)
            rec: dict[str, Any] = {
                "id": int(e["id"]),
                "kind": kind,
                "bank": int(e["bank"]),
                "x": _sf(float(e["x"]), 4),
                "y": _sf(float(e["y"]), 4),
                "radius": rad,
                "active": bool(e.get("active", True)),
                "cooldown": int(e.get("cooldown", 0)),
            }
            if kind == "patch":
                per = max(1, int(e.get("refill_period", 34)))
                age = int(e.get("ticks_since_harvest", per))
                rec["patch_id"] = int(e.get("patch_id", 0))
                rec["refill_period"] = per
                rec["ticks_since_harvest"] = age
                rec["maturity"] = _sf(min(1.0, float(age) / float(per)), 3)
                rec["ready"] = bool(age >= per)
            entities_vis.append(rec)

        # Include all active walls PLUS any retractable door wall (even when open!) so petri.js renders
        # locked doors as amber/red dashed barriers and unlocked doors as emerald open portals!
        walls_vis = [
            {
                "id": int(w["id"]),
                "x1": _sf(float(w["x1"]), 4),
                "y1": _sf(float(w["y1"]), 4),
                "x2": _sf(float(w["x2"]), 4),
                "y2": _sf(float(w["y2"]), 4),
                "thickness": _sf(float(w["thickness"]), 4),
                "is_door": bool(w.get("is_door", False)),
                "is_interior": bool(w.get("is_interior", True)),
                "active": bool(w.get("active", True)),
            }
            for w in self.world.walls
            if w.get("active", True) or w.get("is_door", False)
        ]

        portals_vis: list[dict[str, Any]] = []
        if self.preset == "nonabelian_probe_labyrinth":
            ang = float(self.world.cfg.rotation_rad)
            for idx_p, v_gate in enumerate((-0.43, -0.27)):
                p1 = _rot_pt(-0.145, v_gate, ang)
                p2 = _rot_pt(+0.145, v_gate, ang)
                sym = "alpha" if int(self.world._portal_seq[idx_p]) == 0 else "beta"
                portals_vis.append({
                    "index": idx_p,
                    "symbol": sym,
                    "x1": _sf(p1[0], 4),
                    "y1": _sf(p1[1], 4),
                    "x2": _sf(p2[0], 4),
                    "y2": _sf(p2[1], 4),
                    "masked": bool(self.world.cfg.portal_masked),
                    "triggered": bool(self.world._portal_stage > idx_p),
                })

        return {
            "domain_half_extent": 1.04,
            "dish_radius": _sf(float(self.world.cfg.dish_radius), 4),
            "manifold_mode": "matched",
            "preset": str(self.preset),
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_wall_count": int(self.world.interior_wall_count),
            "door_open": bool(self.world.door_open),
            "active_sheet": int(self.org.active_sheet),
            "polarity_flipped": bool(self.polarity_flipped),
            "goal_relocated": bool(self.world.goal_relocated),
            "reloc_ghost_xy": (
                [_sf(self._last_reloc_old_xy[0], 4), _sf(self._last_reloc_old_xy[1], 4)]
                if self._last_reloc_old_xy is not None and self._reloc_flash_ticks > 0
                else None
            ),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "starved": bool(self.world.starved),
            "walls": walls_vis,
            "portals": portals_vis,
            "landmarks": landmarks_vis,
            "whisker_rays": whisker_rays,
            "w_seq_waypoint": organs["w_seq"]["active_waypoint"],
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
        }

    def _build_frame(self) -> dict[str, Any]:
        subjective_map = self._compute_subjective_map()
        organs = self._compute_stage6_organs_summary()
        dish = self._build_dish_snapshot(subjective_map, organs)
        brain = self._build_brain_snapshot(organs)
        const = brain["constellations"]
        const_set = set(int(i) for i in const.get("node_ids", []))
        nodes = [_node_from_osc(o, const_set) for o in brain["oscillators"]]
        edges = list(brain["edges"])

        v_raw = self.org.read_learned_bank_valences()
        rtb = self.world.role_to_bank
        if self.polarity_flipped:
            learned_valences = {
                "goal": _sf(float(v_raw[rtb["goal"]]), 4),
                "nutrient": _sf(float(v_raw[rtb["toxin"]]), 4),
                "toxin": _sf(float(v_raw[rtb["nutrient"]]), 4),
                "key": _sf(float(self.org.C_causal_bank[rtb["key_switch"]]), 4),
            }
        else:
            learned_valences = {
                "goal": _sf(float(v_raw[rtb["goal"]]), 4),
                "nutrient": _sf(float(v_raw[rtb["nutrient"]]), 4),
                "toxin": _sf(float(v_raw[rtb["toxin"]]), 4),
                "key": _sf(float(self.org.C_causal_bank[rtb["key_switch"]]), 4),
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
            "initial_interior_walls": int(self.world.initial_interior_wall_count),
            "total_walls": len(self.world.walls),
            "active_walls": len([w for w in self.world.walls if w.get("active", True)]),
            "door_open": bool(self.world.door_open),
            "active_sheet": int(self.org.active_sheet),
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
            "polarity_flipped": bool(self.polarity_flipped),
            "goal_relocated": bool(self.world.goal_relocated),
            "think_cost": _sf(float(self._think_cost_total), 4),
            "act_cost": _sf(float(self._act_cost_total), 4),
            "think_ticks": int(self.world.think_ticks),
            "act_ticks": int(self.world.act_ticks),
            "plan_success_rate": _sf(float(self._last_wave_coh), 4),
            "wc_norm": _sf(float(organs["causal_bridge"]["c_effective_peak"]), 4),
            "elig_norm": _sf(elig_norm, 4),
            "c4_mean_weight": _sf(float(np.mean([e["weight"] for e in edges])) if edges else 0.0, 4),
            "c4_edge_count": len(edges),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "key_activations": int(self.world.key_activations),
            "patch_harvests": int(self.world.patch_harvests),
            "premature_visits": int(self.world.premature_visits),
            "wall_crossings": int(self.world.wall_crossings_count),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "bond_cut_l1": _sf(float(self.org.total_bond_cut_l1), 2),
            "bond_grow_l1": _sf(float(self.org.total_bond_grow_l1), 2),
            "ep_updates_count": int(self.org.ep_updates_count),
            "slam_pose_err": float(subjective_map["slam_pose_err"]),
            "slam_hd_err": float(subjective_map["slam_hd_err"]),
            "learned_valences": learned_valences,
            "raw_bank_valences": [_sf(float(v), 4) for v in v_raw],
            # Stage 6 Four Strategic Organs + Classic Pillars
            "causal_bridge": organs["causal_bridge"],
            "time_cells": organs["time_cells"],
            "su2_spinor": organs["su2_spinor"],
            "proto_language": organs["proto_language"],
            "surprise_gate": organs["surprise_gate"],
            "w_seq": organs["w_seq"],
            "chiral_ring": organs["chiral_ring"],
            "capital_budget": organs["capital_budget"],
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
                "causal_subgoal": bool(self.org.cfg.enable_causal_subgoal),
                "time_cells": bool(self.org.cfg.enable_time_cells),
                "time_single_band": bool(self.org.cfg.time_cell_single_band),
                "use_abelian_u1_twin": bool(self.org.cfg.use_abelian_u1_twin),
                "portal_masked": bool(self.world.cfg.portal_masked),
                "mouth_enabled": bool(self.org.cfg.mouth_enabled),
                "ear_enabled": bool(self.org.cfg.ear_enabled),
                "landmark_slam": bool(self.org.cfg.enable_landmark_coupling),
                "ep_enabled": bool(self.org.cfg.ep_enabled),
                "surprise_gate": bool(self.org.cfg.enable_surprise_gate),
                "w_seq": bool(self.org.cfg.enable_w_seq),
                "chiral_pacemaker": bool(self.org.cfg.enable_chiral_pacemaker),
                "capital_budget": bool(self.org.cfg.enable_capital_budget),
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
        if self._door_flash_ticks > 0:
            self._door_flash_ticks -= 1
        if self._mouth_flash_ticks > 0:
            self._mouth_flash_ticks -= 1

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
        # Enforce strict Zero-GPS 14-key egocentric observation contract live!
        verify_egocentric_zero_gps_obs(obs)

        w_range = float(obs["whisker_range"])
        w_max = max(0.0, 1.0 - min(float(v) for v in obs["whiskers"]) / max(1e-6, w_range))
        self._last_onset_pulse = _clamp01(2.2 * (w_max - self._last_whisker_max))
        self._last_whisker_max = 0.65 * self._last_whisker_max + 0.35 * w_max

        dec = self.org.step(obs)
        if int(self.org.surprise_gate_openings) > self._prev_gate_openings:
            self._prev_gate_openings = int(self.org.surprise_gate_openings)
            self._gate_flash_ticks = 18

        if self.org._seq_waypoint_xy is not None and self.org._seq_waypoint_xy != self._prev_wseq_wp_xy:
            self._wseq_waypoints_seen += 1
        self._prev_wseq_wp_xy = self.org._seq_waypoint_xy

        cons_full = self.world.apply_action(dec)
        cons_san = sanitize_consequence(cons_full)
        verify_sanitized_cons(cons_san)
        self.org.observe_consequence(cons_san)

        if bool(self.world.door_open) != self._prev_door_open:
            self._prev_door_open = bool(self.world.door_open)
            self._door_flash_ticks = 24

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
        elif self.preset == "nonabelian_probe_labyrinth" and self.world.portal_choice_done:
            self.portal_trials_done += 1
            if self.world.portal_choice_correct:
                self.portal_trials_correct += 1
            if self.world.probe_visited:
                self.portal_probe_detours += 1
            self._life_end_reason = "portal_resolved"
            self._life_end_cooldown = 0
        elif self.auto_respawn_keep_memory and life_goals >= 1 and self.preset != "periodic_patch_labyrinth":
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
    # Interactive World & Stage 6 Organ Controls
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
            "is_door": False,
            "active": True,
            "is_interior": True,
        }
        self.world._next_wall_id += 1
        self.world.walls.append(seg)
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
            self.world.walls.pop(best_idx)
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

        if len(self.world.entities) >= MAX_ENTITIES:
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

        if self.polarity_flipped:
            bank_role = "toxin" if kind == "nutrient" else "nutrient"
        else:
            bank_role = kind
        bank_idx = int(self.world.role_to_bank[bank_role])
        val = float(self.world.cfg.nutrient_gain) if kind == "nutrient" else float(self.world.cfg.toxin_penalty)
        ent = self.world._add_entity_local(kind, u_loc, v_loc, bank_override=bank_idx, value_override=val)
        self.world._initial_entities.append(copy.deepcopy(ent))

    def _flip_entity_unlocked(self, eid: int | None) -> None:
        if eid is None:
            self._flip_polarity_unlocked()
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
                p_name = str(params.get("preset", DEFAULT_PRESET))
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
            elif name == "toggle_door":
                self._toggle_door_unlocked(force_open=None)
            elif name == "relock_door":
                self._toggle_door_unlocked(force_open=False)
            elif name == "flip_polarity":
                self._flip_polarity_unlocked()
            elif name == "broadcast_mouth":
                self._broadcast_mouth_unlocked(params)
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
                    self.world.viability = 1.25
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
            elif name == "set_causal_subgoal":
                en = bool(params.get("enabled", True))
                self.org.cfg.enable_causal_subgoal = en
                if not en:
                    self.org.active_sheet = 0
            elif name == "set_time_cells":
                self.org.cfg.enable_time_cells = bool(params.get("enabled", True))
            elif name == "set_time_single_band":
                self.org.cfg.time_cell_single_band = bool(params.get("enabled", False))
            elif name == "set_abelian_u1_twin":
                en = bool(params.get("enabled", False))
                self.org.cfg.use_abelian_u1_twin = en
                if self.preset == "nonabelian_probe_labyrinth":
                    self.org.begin_new_portal_trial(allow_probe=True)
            elif name == "set_portal_masked":
                mk = bool(params.get("enabled", False))
                self._portal_masked_override = mk
                self.world.cfg.portal_masked = mk
            elif name == "set_probe_policy":
                pol = str(params.get("policy", "gate"))
                _require(pol in ("gate", "always_rush", "always_detour"), f"Invalid probe_policy: {pol!r}")
                self.org.cfg.probe_policy = pol
            elif name == "set_mouth_enabled":
                self.org.cfg.mouth_enabled = bool(params.get("enabled", True))
            elif name == "set_ear_enabled":
                en = bool(params.get("enabled", True))
                self.org.cfg.ear_enabled = en
                if not en:
                    self.org.ear_z.fill(0.0 + 0.0j)
            elif name == "set_landmark_slam":
                self.org.cfg.enable_landmark_coupling = bool(params.get("enabled", True))
            elif name == "set_ep_enabled":
                en = bool(params.get("enabled", True))
                self.org.cfg.ep_enabled = en
                if not en:
                    self.org.elig_ep.fill(0.0)
            elif name == "set_surprise_gate":
                self.org.cfg.enable_surprise_gate = bool(params.get("enabled", True))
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
                "total_walls": len(self.world.walls),
                "door_open": bool(self.world.door_open),
                "active_sheet": int(self.org.active_sheet),
                "byte_restart_count": int(self.byte_restart_count),
                "byte_restart_payload_bytes": int(self.byte_restart_payload_bytes),
                "goal_relocations_count": int(self.goal_relocations_count),
                "mouth_broadcast_count": int(self.mouth_broadcast_count),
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
        self.organism_id = str(frames[0].get("organism_id", "d422_causal_nonabelian_organism"))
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


def generate_strategic_replay(
    out_path: Path | None = None,
    seed: int = DEFAULT_SEED,
) -> dict[str, Any]:
    """
    Generate the 120-frame Stage 6 Strategic Labyrinth showcase replay
    (`artifacts/d422_strategic_replay.jsonl`) and validate ALL 120/120 frames read-only
    against `d414_resonant_amoeba_observatory/observatory_adapter.py`:
      - Frames   0..29: `grand_rat_maze_7x7_gauntlet` (33 walls, Life 1 -> R3 Byte Kill & Restart -> Goal Relocation!)
      - Frames  30..54: `causal_key_door_maze` (6x6 Key Switch [0 reward] -> Locked Door S0->S1 -> Goal!)
      - Frames  55..79: `periodic_patch_labyrinth` (8-band rho=2.0 BellTransport Time Cells + T_fast=34 / T_slow=102!)
      - Frames  80..99: `nonabelian_probe_labyrinth` (SU(2) alpha/beta portals + Active-Questioning Probe Alcove!)
      - Frames 100..119: `proto_language_twin_maze` (64 B Veteran MOUTH -> Naive EAR unseen twin transfer!)
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d422_strategic_replay.jsonl"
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

    # Chapter 1: 7x7 Grand Rat-Maze Gauntlet (33 walls -> R3 Byte Kill & Restart -> Relocate Goal)
    ad_7x7 = D422ObservatoryAdapter(
        seed=seed, preset="grand_rat_maze_7x7_gauntlet", starvation_enabled=True, auto_respawn_keep_memory=True,
    )
    for _ in range(12):
        _append_frame(ad_7x7.step(4))
    ad_7x7.apply_intervention("kill_restart_bytes", {})
    byte_restart_bytes = int(ad_7x7.byte_restart_payload_bytes)
    for _ in range(10):
        _append_frame(ad_7x7.step(4))
    ad_7x7.apply_intervention("relocate_goal", {})
    for _ in range(8):
        _append_frame(ad_7x7.step(4))

    # Chapter 2: Causal Key -> Locked Door -> Goal (6x6 Kruskal Labyrinth)
    ad_kd = D422ObservatoryAdapter(
        seed=seed, preset="causal_key_door_maze", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(25):
        _append_frame(ad_kd.step(5))

    # Chapter 3: Periodic Patch Foraging (8-Band BellTransport rho=2.0 Time Cells)
    ad_tc = D422ObservatoryAdapter(
        seed=seed, preset="periodic_patch_labyrinth", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(25):
        _append_frame(ad_tc.step(6))

    # Chapter 4: Non-Abelian SU(2) Portals & Active-Questioning Probe Alcove
    ad_su2 = D422ObservatoryAdapter(
        seed=seed, preset="nonabelian_probe_labyrinth", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(20):
        _append_frame(ad_su2.step(3))

    # Chapter 5: Proto-Language Twin Maze (Veteran 64 B MOUTH -> Naive EAR)
    ad_pl = D422ObservatoryAdapter(
        seed=seed, preset="proto_language_twin_maze", starvation_enabled=True, auto_respawn_keep_memory=True,
    )
    for _ in range(20):
        _append_frame(ad_pl.step(4))

    _require(len(frames) == 120, f"Expected 120 replay frames, got {len(frames)}")
    with out_path.open("w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, separators=(",", ":"), allow_nan=False) + "\n")

    file_bytes = int(out_path.stat().st_size)
    _require(file_bytes < 8 * 1024 * 1024, f"Replay exceeds 8 MiB limit: {file_bytes} bytes")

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
            default_organism_id="d422_causal_nonabelian_organism",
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
