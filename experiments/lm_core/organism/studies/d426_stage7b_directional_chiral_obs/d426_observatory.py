"""
Stage 7B Darkfield Coherence-Capital & Chiral-Strategy Observatory Adapter (`d426_observatory.py`).

Strictly READ-ONLY layer atop the locked `d426` study (`d426_engine.py`, `d426_world.py`) —
ZERO edits to any file in `PREREG_LOCK.json`, `d414`, `d423`, or `d424`!

Wraps `Stage7BWorld` + `DirectionalChiralOrganism` into the canonical `d414` 144-node frame
envelope (`schema_version=1`, `nodes[144]`, `edges[]`, `constellations{}`, `world{}`, `dish{}`,
`brain{}`, `telemetry{}`, `replay{}`) while streaming live Stage 7B Wave 12 physics:
  1. All 7 Stage 7B presets covering all 6 confirmatory tasks (`S7B-1..S7B-6`):
     - Default: `chiral_labyrinth` (`S7B-4`, 20-Wall Contact-Gated Chiral Labyrinth, Wave 12 Thm 3)
     - `shortcut_corridor_reloc` (`S7B-1`, Logistic Shared-Pool Habit Pruning, Wave 12 Thm 1)
     - `multidoor_habit_corridor` (`S7B-2`, Zero-Confound SNR / Hill-Novelty Doorway Arbitration, Wave 12 Thm 2)
     - `multiroom_hidden_reloc` (`S7B-3`, 4-Room + Blank Galleries Directional `grad_ego I_t`, Wave 11 Thm 5)
     - `open_arena_interior` (`S7B-4` Open-Arena Contact-Gate Release Transfer)
     - `shifting_banks_foraging` (`S7B-5`, Shared-Pool Cross-Bank EP Capital Reallocation, Wave 11 Thm 6)
     - `noisy_order_lock_arena` (`S7B-6`, Noisy Local Regime Phase-Resonator `alpha->beta` Lock + Sym R3 Bytes)
  2. Live Stage 7B Instrumentation:
     - Shared-Pool Coherence Capital Ledger (`C = I_phi * rho`, calibrated dimensionless 2nd-Law margin in nats),
     - Logistic Habit `W_seq` Pool vs Hill Novelty Gate `g_nov` & SNR arbitration (`w_psi`, `alpha_hab`),
     - Contact-Gated Chiral Strategy Modes (`c_0^2 CCW`, `c_1^2 CW`, `c_2^2 Open`, `c_3^2 Ascent`, live `in_wall_contact` & signed `sigma`),
     - 44D Pure-Sensory Sherman-Morrison 8-ray Directional Novelty Probing (`I_t(z_dir_k)`, `grad_ego I_t` vector overlay on subjective atlas, exact telescoping error `< 1e-10`),
     - Cross-Bank EP Capital Reallocation (`||MH_b||_F^2` across banks `0..3` under `capital_budget_sq`),
     - Noisy Local Regime Phase-Resonator Dial (raw noisy `regime_sig` vs phase-locked `z_reg` & carved floors `F0..F5`).
  3. Live Wave 12 Ablation Switches (6 Stage 7B controls + Portal Coupling + interactive Relocate Goal + R3 Kill & Restart from Bytes).
  4. Verified 120-frame `d414`-compatible showcase replay (`artifacts/d426_stage7b_replay.jsonl`).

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

from d426_engine import (  # noqa: E402
    CUBIC_BODY,
    D426Config,
    EXCITABILITY_BODY,
    FIRST_HIDDEN,
    MAX_FLOORS,
    N_BODY,
    N_CHIRAL_RING,
    N_MOTOR,
    N_SENSORY,
    N_STRATEGY_MODES,
    DirectionalChiralOrganism,
    _nb_assemble_fields_d426,
    _nb_bond_weighted_grad,
    _nb_product_graph_energy,
    _nb_relax_product_graph_field,
)
from d426_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D426WorldConfig,
    MAZE_PRESETS,
    N_CHEM_BANKS,
    N_REGIME_DIM,
    N_WHISKERS,
    Stage7BWorld,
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
N_PACEMAKER = 48     # 6-Floor Stack (36) + 8-Node Chiral Ring (8) + 4 Strategy Mode / Portal Couplers (4)
N_EAR_NODES = 8      # 8-dim noisy local regime_sig complex resonator cluster
N_MOUTH_NODES = 8    # 8-ray Sherman-Morrison directional novelty & W_seq readout cluster
N_TOTAL_NODES = N_BODY + N_MANIFOLD + N_PACEMAKER + N_EAR_NODES + N_MOUTH_NODES  # Exact 144 nodes!
MANIFOLD_START = N_BODY
PM_START = MANIFOLD_START + N_MANIFOLD
EAR_START = PM_START + N_PACEMAKER
MOUTH_START = EAR_START + N_EAR_NODES
N_CONTOUR_POINTS = 48
LIFE_PAUSE_TICKS = 14

DEFAULT_PRESET = "chiral_labyrinth"
DEFAULT_SEED = 42611

W_SEQ_POOL_MODES: tuple[str, ...] = ("shared_pool_efficiency", "flat_additive", "off")
ARBITRATION_MODES: tuple[str, ...] = ("snr_free_energy", "unconditional_wseq")
NOVELTY_MODES: tuple[str, ...] = ("directional_sm", "isotropic_only")
CHIRAL_MODES: tuple[str, ...] = ("contact_gated_chiral", "symmetric_only", "fixed_boundary_glide")
BANK_POOL_MODES: tuple[str, ...] = ("shared_pool", "isolated_per_bank")
PORTAL_MODES: tuple[str, ...] = ("full", "none", "depth1_only")
RESONATOR_MODES: tuple[str, ...] = ("phase_lock_018", "unfiltered_100")

OBSERVATORY_PRESETS: tuple[str, ...] = (
    "chiral_labyrinth",
    "shortcut_corridor_reloc",
    "multidoor_habit_corridor",
    "multiroom_hidden_reloc",
    "open_arena_interior",
    "shifting_banks_foraging",
    "noisy_order_lock_arena",
)

PRESET_LABELS: dict[str, str] = {
    "chiral_labyrinth": "S7B-4 Dense Chiral Labyrinth (20w)",
    "shortcut_corridor_reloc": "S7B-1 Logistic Habit Pruning",
    "multidoor_habit_corridor": "S7B-2 SNR/Hill Doorway Arb.",
    "multiroom_hidden_reloc": "S7B-3 Directional ∇I_t Rooms",
    "open_arena_interior": "S7B-4 Open Arena Release",
    "shifting_banks_foraging": "S7B-5 Shared-Pool Cross-Bank",
    "noisy_order_lock_arena": "S7B-6 Noisy Regime Lock α→β",
}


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
    organism_id: str = "d426_stage7b_directional_chiral_obs"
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


class D426ObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Stage 7B Darkfield Coherence-Capital & Chiral-Strategy Observatory."""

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
        self.organism_id = "d426_stage7b_directional_chiral_obs"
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
        self.last_restart_kind: str = "none"
        self.goal_relocations_count: int = 0
        self._reloc_cycle_idx: int = 0
        self._last_reloc_old_xy: tuple[float, float] | None = None
        self._reloc_flash_ticks: int = 0
        self._prev_gate_openings: int = 0
        self._gate_flash_ticks: int = 0
        self._regime_flash_ticks: int = 0
        self._prev_regime: int = 0
        self._prev_n_carved: int = 1
        self._floor_carve_flash_ticks: int = 0
        self._wseq_waypoints_seen: int = 0
        self._prev_wseq_wp_xy: tuple[float, float] | None = None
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
        self._think_cost_total: float = 0.0
        self._act_cost_total: float = 0.0
        self._build_session()

    def _make_world_config(self, preset: str) -> D426WorldConfig:
        is_noisy = preset == "noisy_order_lock_arena"
        is_dense = preset in ("chiral_labyrinth", "multiroom_hidden_reloc")
        return D426WorldConfig(
            preset=preset,
            rotation_rad=0.0,
            initial_viability=1.85 if is_dense else (1.75 if is_noisy else 1.65),
            act_thrust_cost=0.0035 if is_dense else 0.0038,
            starvation_enabled=self.starvation_enabled,
            permute_banks=True,
            sigma_odom=0.0040,
            sigma_gyro=0.010,
            regime_noise_std=0.58 if is_noisy else 0.0,
            regime_dropout_prob=0.25 if is_noisy else 0.0,
            regime_dropout_amp=0.12,
        )

    def _make_org_config(self, preset: str) -> D426Config:
        cfg = D426Config()
        if preset == "shortcut_corridor_reloc":
            cfg.wave_kappa0 = 0.65
            cfg.grad_eps_log = 1e-3
        elif preset == "multidoor_habit_corridor":
            cfg.wave_kappa0 = 0.40
            cfg.grad_eps_log = 1e-3
        elif preset == "shifting_banks_foraging":
            cfg.capital_budget_sq = 0.06
            cfg.ep_lr = 44.0
            cfg.ep_budget_substeps = 16
        return cfg

    def _build_session(self) -> None:
        w_cfg = self._make_world_config(self.preset)
        o_cfg = self._make_org_config(self.preset)
        self.world = Stage7BWorld(self.seed, w_cfg)
        self.org = DirectionalChiralOrganism(self.seed, o_cfg)
        if self.preset == "shifting_banks_foraging":
            self.world.set_foraging_phase(0)
        self.view_floor = None
        self._birth_ref = (float(self.world.x), float(self.world.y), float(self.world.heading))
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_wave_coh = 0.0
        self._last_wave_angle_world = float(self.world.heading)
        self._last_whisker_max = 0.0
        self._last_onset_pulse = 0.0
        self._think_cost_total = 0.0
        self._act_cost_total = 0.0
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
        self._reloc_cycle_idx = 0
        self._last_reloc_old_xy = None
        self._reloc_flash_ticks = 0
        self._prev_gate_openings = 0
        self._gate_flash_ticks = 0
        self._regime_flash_ticks = 0
        self._prev_regime = int(self.world.current_regime)
        self._prev_n_carved = int(self.org.n_carved)
        self._floor_carve_flash_ticks = 0
        self._wseq_waypoints_seen = 0
        self._prev_wseq_wp_xy = None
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
        self._last_vel = (0.0, 0.0)
        self._prev_regime = int(self.world.current_regime)
        self._last_regime_sig_raw = self.world._regime_bank[self.world.current_regime % MAX_FLOORS].copy()
        self.last_restart_kind = str(reason)
        self._last_feelers = self._build_feelers()

    def _kill_and_restart_from_bytes_unlocked(self) -> dict[str, Any]:
        """True R3 zero-pickle multi-floor + coherence-capital byte kill-and-restart!"""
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
        reborn = DirectionalChiralOrganism.from_bytes(blob, seed=reborn_seed, config=old_cfg)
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
        self._start_new_life_keep_memory(reason="kill_restart_bytes")
        return {
            "byte_restart_payload_bytes": int(n_bytes),
            "byte_restart_count": int(self.byte_restart_count),
            "byte_restart_sha": sha_short,
            "roundtrip_err": float(rt_err),
        }

    def _relocate_goal_unlocked(self) -> dict[str, Any]:
        """Trigger the native Stage 7B goal/doorway/bank relocation for the active preset."""
        old_x, old_y = 0.0, 0.0
        for e in self.world.entities:
            if e["kind"] == "goal" and e.get("active", True):
                old_x, old_y = float(e["x"]), float(e["y"])
                break

        self._reloc_cycle_idx += 1
        moved = False
        if self.preset == "shortcut_corridor_reloc":
            moved = bool(self.world.relocate_goal_to_shortcut())
        elif self.preset == "multidoor_habit_corridor":
            moved = bool(self.world.open_side_doorway_with_closer_goal())
        elif self.preset == "multiroom_hidden_reloc":
            rm = self.world.room_order[self._reloc_cycle_idx % max(1, len(self.world.room_order))]
            moved = bool(self.world.relocate_goal_to_room(rm))
        elif self.preset == "chiral_labyrinth":
            moved = bool(self.world.set_labyrinth_goal_index(self._reloc_cycle_idx))
        elif self.preset == "open_arena_interior":
            moved = bool(self.world.set_open_goal_index(self._reloc_cycle_idx))
        elif self.preset == "shifting_banks_foraging":
            self.world.set_foraging_phase(self._reloc_cycle_idx % 3)
            moved = True
        else:
            # Generic safe relocation to farthest open cell
            n_cells = int(self.world.maze_grid_n)
            half = 0.69
            cell_w = (2.0 * half) / float(n_cells)
            ang = float(self.world.cfg.rotation_rad)
            best_pt: tuple[float, float] | None = None
            best_d = -1.0
            for ci in range(n_cells):
                for cj in range(n_cells):
                    cu = -half + (float(ci) + 0.5) * cell_w
                    cv = -half + (float(cj) + 0.5) * cell_w
                    wx, wy = _rot_pt(cu, cv, ang)
                    d_old = math.hypot(wx - old_x, wy - old_y)
                    if d_old < 0.42:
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
                        if dw < 0.05:
                            clear = False
                            break
                    if clear and d_old > best_d:
                        best_d = d_old
                        best_pt = (wx, wy)
            if best_pt is not None:
                self._move_goal_unlocked(best_pt[0], best_pt[1])
                moved = True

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
        }

    def _re_equilibrate_product_wave_unlocked(self, n_substeps: int = 48) -> None:
        v_banks = self.org.read_learned_bank_valences()
        self.org._build_effective_gamma(v_banks)
        m = int(self.org.active_floor)
        has_wp = bool(self.org.cfg.w_seq_capital_mode != "off" and self.org._seq_waypoint_xy is not None)
        wp_x = float(self.org._seq_waypoint_xy[0]) if has_wp else 0.0
        wp_y = float(self.org._seq_waypoint_xy[1]) if has_wp else 0.0
        _, p_flux = _nb_assemble_fields_d426(
            self.org._source_all, self.org._kappa_all,
            self.org._source_hab, self.org._kappa_hab,
            self.org._source_cur, self.org._kappa_cur,
            self.org._eff_repel_buf,
            self.org.M_bank, self.org.mem_res, self.org.fatigue, self.org.exposure,
            self.org.phi[m], self.org.psi, self.org._eff_gamma_buf, v_banks,
            int(self.org.n_carved), m,
            float(self.org.cfg.fatigue_satiety_rate),
            float(self.org.cfg.curiosity_source_gain),
            1.0,
            float(self.org.cfg.wave_kappa0),
            float(self.org.cfg.wave_kappa_h),
            float(self.org.cfg.wave_kappa_tox),
            float(self.org.cfg.fatigue_beta_grad),
            has_wp, wp_x, wp_y, float(self.org.cfg.w_seq_waypoint_gain),
            self.org._grid_x, self.org._grid_y,
        )
        self.org.psi.fill(0.0)
        _, rel_res, viol_psi, e_end, _ = _nb_relax_product_graph_field(
            self.org.psi, self.org._nxt_all, self.org.gx, self.org.gy, self.org._eff_gamma_buf,
            float(self.org.cfg.wave_diff_D), self.org._kappa_all, self.org._source_all,
            int(self.org.n_carved), float(self.org.cfg.wave_dt_max), int(n_substeps), True,
        )
        K = int(self.org.n_carved)
        flux_fresh = 0.0
        if K > 1:
            for sp in range(K):
                if sp != m:
                    diff = np.maximum(0.0, self.org.psi[sp] - self.org.psi[m])
                    flux_fresh += float(np.sum(self.org._eff_gamma_buf[m, sp] * diff))
        self.org.last_portal_flux_in = float(flux_fresh if flux_fresh > 0.0 else p_flux)
        self.org.total_pde_substeps += int(n_substeps)
        self.org.lyapunov_violations += int(viol_psi)
        self.org.lyapunov_substeps_checked += int(n_substeps)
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
        eff_repel = float(self.org.cfg.fatigue_beta_grad) * self.org.fatigue[m] + 1.65 * tox_field

        use_val = float(np.max(self.org.psi[m])) > 1e-8
        nav_field = self.org.psi[m] if use_val else self.org.psi_cur[m]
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
            n_pts = 11 if f_idx == 0 else 7
            step_len = 0.052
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
                flux_down = float(np.sum(eff_g * (self.org.psi[s2] - self.org.psi[s1])))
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
        active_fl = int(self.org.active_floor)
        K = int(self.org.n_carved)
        req_fl = active_fl if self.view_floor is None else int(self.view_floor)
        df = max(0, min(MAX_FLOORS - 1, req_fl))
        is_carved = df < K
        G = int(self.org.G)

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

            global_psi_max = float(np.max(self.org.psi[:K])) if K > 0 else 0.0
            floor_psi_max = float(np.max(self.org.psi[df]))
            if global_psi_max > 1e-7:
                showing_value_wave = True
                if floor_psi_max > 1e-13:
                    lo_log = math.log(max(1e-14, global_psi_max * 1e-8))
                    hi_log = math.log(global_psi_max + 1e-14)
                    psi_norm = np.clip(
                        (np.log(self.org.psi[df] + 1e-15) - lo_log) / max(1e-6, hi_log - lo_log),
                        0.0,
                        1.0,
                    )
            else:
                res_cur = self.org.phi[df] * self.org.psi_cur[df]
                rmax = float(np.max(res_cur))
                if rmax > 1e-24:
                    psi_norm = np.clip(
                        (np.log(res_cur + 1e-28) - math.log(rmax * 1e-5 + 1e-28)) / (math.log(1e5) + 1e-9),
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
        n_portal_cells = 0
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
                pg = float(portal_g[i, j])
                ws_q = 0 if ws < 0.16 else round(ws, 2)
                ps_q = 0 if ps < (0.14 if showing_value_wave else 0.36) else round(ps, 2)
                mp_q = 0 if mp < 0.12 else round(mp, 2)
                mn_q = 0 if mn < 0.12 else round(mn, 2)
                sd_q = 0 if sd < 0.16 else round(sd, 2)
                pg_q = 0 if pg < 0.12 else round(pg, 2)
                if ws_q != 0:
                    n_scar += 1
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
            "grid_n": G,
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
            "floor_label": f"F{df} {'(ACTIVE)' if df == active_fl else ('(CARVED)' if is_carved else '(UNCARVED)')}",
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
            "n_portal_cells": int(n_portal_cells),
            "learned_portals": learned_portals,
            "cells": cells,
        }

    def _compute_stage7b_physics_summary(
        self,
        subjective_map: dict[str, Any],
        learned_portals: list[dict[str, Any]],
    ) -> dict[str, Any]:
        K = int(self.org.n_carved)
        m = int(self.org.active_floor)
        v_banks = self.org.read_learned_bank_valences()

        # 1. Multi-Story Floor Stack + Noisy Regime Phase-Resonator
        floors_info: list[dict[str, Any]] = []
        for s in range(MAX_FLOORS):
            carved = s < K
            psi_max_s = float(np.max(self.org.psi[s])) if carved else 0.0
            scars_s = int(np.sum((1.0 - self.org.gx[s]) > 0.16) + np.sum((1.0 - self.org.gy[s]) > 0.16)) if carved else 0
            w_fro_s = float(np.linalg.norm(self.org.W_seq[s])) if carved else 0.0
            w_asym_s = float(np.linalg.norm(self.org.W_seq[s] - np.conj(self.org.W_seq[s].T))) if carved else 0.0
            w_asym_r = (w_asym_s / max(1e-9, math.sqrt(2.0) * w_fro_s)) if w_fro_s > 1e-6 else 0.0
            floors_info.append({
                "floor": int(s),
                "carved": bool(carved),
                "active": bool(s == m),
                "psi_max": _sf(psi_max_s, 4),
                "scars": int(scars_s),
                "w_seq_fro": _sf(w_fro_s, 4),
                "w_seq_asym_ratio": _sf(_clamp01(w_asym_r), 3),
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
            "order_lock_state": str(self.world.order_lock_state),
            "regime_flashed": bool(self._regime_flash_ticks > 0),
            "carve_flashed": bool(self._floor_carve_flash_ticks > 0),
            "regime_sig_phases": [_sf(math.atan2(float(z.imag), float(z.real)), 3) for z in rsig_raw],
            "regime_sig_amps": [_sf(abs(z), 3) for z in rsig_raw],
            "z_reg_phases": [_sf(math.atan2(float(z.imag), float(z.real)), 3) for z in z_reg],
            "z_reg_amps": [_sf(abs(z), 3) for z in z_reg],
            "floors": floors_info,
            "portals": learned_portals,
        }

        # 2. Logistic Shared-Pool `W_seq` Habit Pruning & Wave 12 Thm 2 Arbitration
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
            "arbitration_mode": str(self.org.cfg.habit_arbitration_mode),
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
            "alpha_mb": _sf(float(self.org._last_alpha_mb), 4),
            "alpha_hab": _sf(float(self.org._last_alpha_hab), 4),
            "snr_suppressions": int(self.org.snr_habit_suppressions),
            "active_waypoint": wp_world,
            "waypoint_ttl": int(self.org._seq_waypoint_ttl),
            "waypoint_conf": _sf(float(self.org._seq_waypoint_conf), 3),
        }

        # 3. Exact 44D Sherman-Morrison Directional Novelty `grad_ego I_t`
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
        }

        # 4. Whisker-Contact-Gated Chiral Strategy Modes + 8-Node ChiralRing (`Wave 12 Thm 3`)
        cp = self.org.chiral_p
        c2 = [float(self.org.c_modes[i] ** 2) for i in range(N_STRATEGY_MODES)]
        chiral_strategy = {
            "enabled": bool(self.org.cfg.enable_chiral_pacemaker),
            "mode": str(self.org.cfg.chiral_strategy_mode),
            "in_wall_contact": bool(self.org._last_in_wall_contact),
            "front_open_release": bool(self.org._last_front_open_release),
            "mode_caps_sq": [_sf(v, 4) for v in c2],  # [CCW, CW, Open, Ascent]
            "chiral_pool_sq": _sf(c2[0] + c2[1], 4),
            "open_pool_sq": _sf(c2[2] + c2[3], 4),
            "sigma_applied": _sf(float(self.org.last_chiral_sigma), 4),
            "i_chiral": _sf(float(self.org.last_chiral_current), 4),
            "min_i_chiral": _sf(float(self.org.min_chiral_current) if self.org.chiral_ticks_measured > 0 else 0.0, 4),
            "mode_updates": int(self.org.mode_updates_count),
            "contact_ticks": int(self.org.mode_contact_ticks),
            "phases": [_sf(math.atan2(float(z.imag), float(z.real)), 3) for z in cp],
            "amps": [_sf(min(2.5, abs(z)), 3) for z in cp],
        }

        # 5. Cross-Bank Shared-Pool Capital Reallocation (`Wave 11 Thm 6`)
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

        # 6. Calibrated Dimensionless Thermodynamic Coherence Capital Ledger (`C = I_phi * rho`, nats)
        ledger = self.org.compute_calibrated_thermo_ledger()
        e_prod = float(
            _nb_product_graph_energy(
                self.org.psi, self.org.gx, self.org.gy, self.org._eff_gamma_buf,
                float(self.org.cfg.wave_diff_D), self.org._kappa_all, self.org._source_all, K,
            )
        )
        self._last_e_prod = e_prod
        coherence_capital = {
            "i_phi": _sf(float(ledger["coherence_order_I_phi"]), 4),
            "rho_nats": _sf(float(ledger["richness_rho_nats"]), 4),
            "capital_c_nats": _sf(float(ledger["coherence_capital_C_nats"]), 4),
            "beta_work_nats": _sf(float(ledger["beta_work_nats"]), 4),
            "info_gain_nats": _sf(float(ledger["info_gain_nats"]), 4),
            "thermo_margin_nats": _sf(float(ledger["thermo_ledger_margin_nats"]), 4),
            "e_prod": _sf(e_prod, 4),
            "neg_e_prod": _sf(-e_prod, 4),
            "delta_neg_e": _sf(float(self._last_delta_neg_e), 5),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "lyapunov_ok": bool(self.org.lyapunov_violations == 0),
        }

        # 7. Surprise Gate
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
            "local_wseq_depressions": int(self.org.local_wseq_depressions),
            "gate_flashed": bool(self._gate_flash_ticks > 0),
            "relocations_count": int(self.goal_relocations_count),
        }

        return {
            "multifloor": multifloor,
            "coherence_capital": coherence_capital,
            "w_seq": w_seq,
            "directional_novelty": directional_novelty,
            "chiral_strategy": chiral_strategy,
            "capital_budget": capital_budget,
            "surprise_gate": surprise_gate,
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
        cs = physics["chiral_strategy"]
        dn = physics["directional_novelty"]

        if mf["carve_flashed"] or mf["regime_flashed"] or sg["gate_flashed"]:
            active_type = "working_context"
            active_intensity = 0.96
        elif self._last_onset_pulse > 0.26 or float(dn["grad_mag"]) > 0.22:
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
        mode_caps = cs["mode_caps_sq"]
        ray_gains = dn["ray_gains"]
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
                    i_c = max(0.0, float(cs["i_chiral"]))
                    p_onset = p_elig = 0.0
                    p_wc = min(1.0, i_c) if cs["in_wall_contact"] else 0.25 * min(1.0, i_c)
                    p_roll = min(1.0, i_c * 0.85)
                    p_mem = min(1.0, i_c)
                else:
                    m_idx = (pi - 44) % N_STRATEGY_MODES
                    mc = float(mode_caps[m_idx])
                    amp_m = 0.22 + 1.15 * mc
                    ph_m = 0.5 * math.pi * m_idx + float(cs["sigma_applied"])
                    z = amp_m * complex(math.cos(ph_m), math.sin(ph_m))
                    p_onset = p_elig = 0.0
                    p_wc = min(1.0, mc * 1.4) if cs["in_wall_contact"] else 0.0
                    p_roll = min(1.0, mc * 1.4)
                    p_mem = min(1.0, mc * 1.2)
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

        if self.org.cfg.enable_chiral_pacemaker:
            i_c = max(0.0, float(cs["i_chiral"]))
            for k in range(N_CHIRAL_RING):
                edges.append({
                    "i": PM_START + 36 + k,
                    "j": PM_START + 36 + ((k + 1) % N_CHIRAL_RING),
                    "weight": _sf(min(0.90, 0.35 + 0.55 * i_c), 3),
                    "elig": _sf(min(0.75, i_c * 0.7), 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(cs["phases"][k]), 3),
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

        # Directional SM novelty rays ("mouth") -> Manifold links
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
            if ig_k > 0.02:
                rlen = min(0.32, 0.08 + 0.24 * math.tanh(ig_k * 1.4))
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
                "grain_ang": _sf(float(lm["grain_ang"]), 3),
                "sensed": _sf(float(sensed), 3),
            })

        entities_vis = []
        for e in self.world.entities:
            kind = str(e["kind"])
            rad = 0.046 if kind == "goal" else (0.042 if kind in ("trigger", "decoy_pad", "pad_alpha", "pad_beta") else 0.036)
            entities_vis.append({
                "id": int(e["id"]),
                "kind": kind,
                "bank": int(e["bank"]),
                "x": _sf(float(e["x"]), 4), "y": _sf(float(e["y"]), 4),
                "radius": rad,
                "active": bool(e.get("active", True)),
                "cooldown": int(e.get("cooldown", 0)),
                "from_regime": int(e.get("from_regime", -1)),
                "to_regime": int(e.get("to_regime", -1)),
                "pad_label": str(e.get("pad_label", "")),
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
            }
            for w in self.world.walls
            if w.get("active", True) or (w.get("open_regimes") is not None) or bool(w.get("tag"))
        ]

        return {
            "domain_half_extent": 1.08,
            "dish_radius": _sf(float(self.world.cfg.dish_radius), 4),
            "manifold_mode": "matched",
            "preset": str(self.preset),
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_wall_count": int(self.world.interior_wall_count),
            "current_regime": int(self.world.current_regime),
            "active_floor": int(self.org.active_floor),
            "display_floor": int(subjective_map["display_floor"]),
            "n_carved": int(self.org.n_carved),
            "goal_relocated": bool(self.goal_relocations_count > 0),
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
            "amoeba": {
                "x": _sf(ox, 4), "y": _sf(oy, 4),
                "vx": _sf(float(self._last_vel[0]), 4), "vy": _sf(float(self._last_vel[1]), 4),
                "heading": _sf(hd, 4), "speed": _sf(spd, 4),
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
        learned_portals = self._extract_learned_portals()
        subjective_map = self._compute_subjective_map(learned_portals)
        physics = self._compute_stage7b_physics_summary(subjective_map, learned_portals)
        dish = self._build_dish_snapshot(subjective_map, physics)
        brain = self._build_brain_snapshot(physics)
        const = brain["constellations"]
        const_set = set(int(i) for i in const.get("node_ids", []))
        nodes = [_node_from_osc(o, const_set) for o in brain["oscillators"]]
        edges = list(brain["edges"])

        v_raw = self.org.read_learned_bank_valences()
        rtb = self.world.role_to_bank
        trig_bank = int(rtb.get("trigger", rtb.get("pad_alpha", 3)))
        learned_valences = {
            "goal": _sf(float(v_raw[rtb["goal"]]), 4),
            "nutrient": _sf(float(v_raw[rtb["nutrient"]]), 4),
            "toxin": _sf(float(v_raw[rtb["toxin"]]), 4),
            "trigger": _sf(float(v_raw[trig_bank]), 4),
        }

        elig_norm = float(np.linalg.norm(self.org.elig_ep))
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
            "starved": bool(self.world.starved),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "auto_respawn_keep_memory": bool(self.auto_respawn_keep_memory),
            "goal_relocated": bool(self.goal_relocations_count > 0),
            "think_ticks": int(self.world.think_ticks),
            "act_ticks": int(self.world.act_ticks),
            "elig_norm": _sf(elig_norm, 4),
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
            "multifloor": physics["multifloor"],
            "coherence_capital": physics["coherence_capital"],
            "w_seq": physics["w_seq"],
            "directional_novelty": physics["directional_novelty"],
            "chiral_strategy": physics["chiral_strategy"],
            "capital_budget": physics["capital_budget"],
            "surprise_gate": physics["surprise_gate"],
            "byte_restart_payload_bytes": int(self.byte_restart_payload_bytes),
            "byte_restart_count": int(self.byte_restart_count),
            "byte_restart_sha": str(self.byte_restart_sha),
            "life_number": int(self.life_number),
            "life_first_capture_step": self.life_first_capture_step,
            "life1_capture_step": self.life1_capture_step,
            "ep_invariant_ok": bool(
                self.org.lyapunov_violations == 0
                and self.org.max_hermiticity_err <= 1e-12
                and self.world.wall_crossings_count == 0
                and self.org.ep_unconverged_count == 0
            ),
            "interventions": {
                "w_seq_capital_mode": str(self.org.cfg.w_seq_capital_mode),
                "habit_arbitration_mode": str(self.org.cfg.habit_arbitration_mode),
                "novelty_mode": str(physics["directional_novelty"]["mode"]),
                "chiral_strategy_mode": str(self.org.cfg.chiral_strategy_mode),
                "ep_budget_mode": str(self.org.cfg.ep_budget_mode),
                "resonator_mode": str(physics["multifloor"]["resonator_mode"]),
                "portal_coupling_mode": str(self.org.cfg.portal_coupling_mode),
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
        if self._reloc_flash_ticks > 0:
            self._reloc_flash_ticks -= 1
        if self._gate_flash_ticks > 0:
            self._gate_flash_ticks -= 1
        if self._regime_flash_ticks > 0:
            self._regime_flash_ticks -= 1
        if self._floor_carve_flash_ticks > 0:
            self._floor_carve_flash_ticks -= 1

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
                self.org.psi, self.org.gx, self.org.gy, self.org._eff_gamma_buf,
                float(self.org.cfg.wave_diff_D), self.org._kappa_all, self.org._source_all, int(self.org.n_carved),
            )
        )
        self._prev_e_prod = e_before
        self._last_e_prod = e_after
        self._last_delta_neg_e = (-e_after) - (-e_before)

        if int(self.org.n_carved) > self._prev_n_carved:
            self._prev_n_carved = int(self.org.n_carved)
            self._floor_carve_flash_ticks = 26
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

        if int(self.world.current_regime) != self._prev_regime:
            self._prev_regime = int(self.world.current_regime)
            self._regime_flash_ticks = 24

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
        elif self.preset == "noisy_order_lock_arena" and self.world.order_lock_state == "wrong_deadend":
            if self.auto_respawn_keep_memory and (int(self.world.step_count) - self._life_start_step) >= 240:
                self._life_end_reason = "wrong_order_deadend"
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
        self.world.walls.append({
            "id": int(self.world._next_wall_id),
            "x1": cx1, "y1": cy1, "x2": cx2, "y2": cy2,
            "thickness": 0.011, "open_regimes": None, "is_interior": True, "active": True, "tag": "",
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
        cx, cy = self._clamp_dish_xy(x, y, 0.08)
        for lst in (self.world.entities, self.world._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = cx
                    e["y"] = cy
                    e["active"] = True
                    return

    def _place_colony_unlocked(self, kind: str, x: float, y: float) -> None:
        _require(len(self.world.entities) < MAX_ENTITIES, f"Maximum entity limit ({MAX_ENTITIES}) reached")
        cx, cy = self._clamp_dish_xy(x, y, 0.08)
        bank = int(self.world.role_to_bank[kind])
        ent = {
            "id": int(self.world._next_ent_id),
            "kind": kind, "bank": bank, "x": cx, "y": cy,
            "u_local": cx, "v_local": cy, "active": True, "cooldown": 0,
            "from_regime": -1, "to_regime": -1, "pad_label": "", "tag": "user", "scent_range_override": None,
        }
        self.world._next_ent_id += 1
        self.world.entities.append(ent)
        self.world._initial_entities.append(copy.deepcopy(ent))

    def _flip_entity_unlocked(self, eid: int | None) -> None:
        if eid is None:
            return
        for e in self.world.entities:
            if int(e["id"]) == eid and e["kind"] in ("nutrient", "toxin"):
                new_k = "toxin" if e["kind"] == "nutrient" else "nutrient"
                e["kind"] = new_k
                e["bank"] = int(self.world.role_to_bank[new_k])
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
                self._relocate_goal_unlocked()
            elif name == "reset":
                if "seed" in params and params["seed"] is not None:
                    s_val = int(params["seed"])
                    _require(0 <= s_val <= MAX_SEED, "seed out of range")
                    self.seed = s_val
                self._build_session()
            elif name == "set_view_floor":
                fl = params.get("floor", "auto")
                if fl is None or str(fl).lower() == "auto":
                    self.view_floor = None
                else:
                    fi = int(fl)
                    _require(0 <= fi < MAX_FLOORS, f"Floor index out of range: {fi}")
                    self.view_floor = fi
            elif name == "set_w_seq_pool_mode":
                mode = str(params.get("mode", "shared_pool_efficiency"))
                _require(mode in W_SEQ_POOL_MODES, f"Invalid w_seq_capital_mode: {mode!r}")
                self.org.cfg.w_seq_capital_mode = mode
                if mode == "off":
                    self.org._seq_waypoint_xy = None
                    self.org._seq_waypoint_ttl = 0
                    self.org.psi_hab.fill(0.0)
            elif name == "set_arbitration_mode":
                mode = str(params.get("mode", "snr_free_energy"))
                _require(mode in ARBITRATION_MODES, f"Invalid habit_arbitration_mode: {mode!r}")
                self.org.cfg.habit_arbitration_mode = mode
            elif name == "set_novelty_mode":
                mode = str(params.get("mode", "directional_sm"))
                _require(mode in NOVELTY_MODES, f"Invalid novelty_mode: {mode!r}")
                self.org.cfg.sm_directional_grad_enabled = (mode == "directional_sm")
            elif name == "set_chiral_mode":
                mode = str(params.get("mode", "contact_gated_chiral"))
                _require(mode in CHIRAL_MODES, f"Invalid chiral_strategy_mode: {mode!r}")
                self.org.cfg.chiral_strategy_mode = mode
                ks = np.arange(N_CHIRAL_RING, dtype=np.float64)
                if mode == "symmetric_only":
                    self.org.chiral_p = np.ones(N_CHIRAL_RING, dtype=np.complex128)
                else:
                    self.org.chiral_p = np.exp(-1j * (2.0 * math.pi / float(N_CHIRAL_RING)) * ks)
            elif name == "set_bank_pool_mode":
                mode = str(params.get("mode", "shared_pool"))
                _require(mode in BANK_POOL_MODES, f"Invalid ep_budget_mode: {mode!r}")
                self.org.cfg.ep_budget_mode = mode
            elif name == "set_resonator_mode":
                mode = str(params.get("mode", "phase_lock_018"))
                _require(mode in RESONATOR_MODES, f"Invalid resonator_mode: {mode!r}")
                self.org.cfg.regime_resonator_alpha = 0.18 if mode == "phase_lock_018" else 1.00
            elif name == "set_portal_mode":
                mode = str(params.get("mode", "full"))
                _require(mode in PORTAL_MODES, f"Invalid portal_coupling_mode: {mode!r}")
                self.org.cfg.portal_coupling_mode = mode
                if self.org.step_count > 0:
                    self._re_equilibrate_product_wave_unlocked(n_substeps=180)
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
            elif name == "flip_entity":
                eid = params.get("id", None)
                self._flip_entity_unlocked(int(eid) if eid is not None else None)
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
                "current_regime": int(self.world.current_regime),
                "active_floor": int(self.org.active_floor),
                "n_carved": int(self.org.n_carved),
                "w_seq_capital_mode": str(self.org.cfg.w_seq_capital_mode),
                "habit_arbitration_mode": str(self.org.cfg.habit_arbitration_mode),
                "chiral_strategy_mode": str(self.org.cfg.chiral_strategy_mode),
                "sm_directional_grad_enabled": bool(self.org.cfg.sm_directional_grad_enabled),
                "ep_budget_mode": str(self.org.cfg.ep_budget_mode),
                "regime_resonator_alpha": _sf(float(self.org.cfg.regime_resonator_alpha), 2),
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
    """Deterministic scrubber over recorded `.jsonl` Stage 7B observatory trajectories."""

    def __init__(self, frames: list[dict[str, Any]], label: str = "replay.jsonl") -> None:
        _require(len(frames) > 0, "Replay must contain at least 1 frame")
        self.frames = frames
        self.label = str(label)
        self.index = 0
        self.organism_id = str(frames[0].get("organism_id", "d426_stage7b_directional_chiral_obs"))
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


def generate_stage7b_replay(
    out_path: Path | None = None,
    seed: int = DEFAULT_SEED,
) -> dict[str, Any]:
    """
    Generate the 120-frame Stage 7B showcase replay (`artifacts/d426_stage7b_replay.jsonl`)
    covering all 6 Stage 7B tasks (`S7B-1..S7B-6`) and validate ALL 120/120 frames read-only
    against `d414_resonant_amoeba_observatory/observatory_adapter.py`.
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d426_stage7b_replay.jsonl"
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

    # Chapter 1 (24 frames): S7B-4 Dense Contact-Gated Chiral Labyrinth + R3 Byte Restart
    ad_c1 = D426ObservatoryAdapter(seed=seed, preset="chiral_labyrinth", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(14):
        _append_frame(ad_c1.step(6))
    ad_c1.apply_intervention("kill_restart_bytes", {})
    byte_restart_bytes = int(ad_c1.byte_restart_payload_bytes)
    for _ in range(10):
        _append_frame(ad_c1.step(6))

    # Chapter 2 (20 frames): S7B-1 Logistic Shared-Pool Habit Pruning + Shortcut Relocation
    ad_c2 = D426ObservatoryAdapter(seed=seed, preset="shortcut_corridor_reloc", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(10):
        _append_frame(ad_c2.step(6))
    ad_c2.apply_intervention("relocate_goal", {})
    for _ in range(10):
        _append_frame(ad_c2.step(6))

    # Chapter 3 (20 frames): S7B-2 Zero-Confound SNR / Hill-Novelty Doorway Arbitration
    ad_c3 = D426ObservatoryAdapter(seed=seed, preset="multidoor_habit_corridor", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(10):
        _append_frame(ad_c3.step(6))
    ad_c3.apply_intervention("relocate_goal", {})
    for _ in range(10):
        _append_frame(ad_c3.step(6))

    # Chapter 4 (20 frames): S7B-3 Directional Sherman-Morrison Novelty `grad_ego I_t`
    ad_c4 = D426ObservatoryAdapter(seed=seed, preset="multiroom_hidden_reloc", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(10):
        _append_frame(ad_c4.step(6))
    ad_c4.apply_intervention("relocate_goal", {})
    for _ in range(10):
        _append_frame(ad_c4.step(6))

    # Chapter 5 (18 frames): S7B-5 Shared-Pool Cross-Bank Capital Reallocation
    ad_c5 = D426ObservatoryAdapter(seed=seed, preset="shifting_banks_foraging", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(9):
        _append_frame(ad_c5.step(6))
    ad_c5.apply_intervention("relocate_goal", {})
    for _ in range(9):
        _append_frame(ad_c5.step(6))

    # Chapter 6 (18 frames): S7B-6 Noisy Local Regime Phase-Resonator Combination Lock
    ad_c6 = D426ObservatoryAdapter(seed=seed, preset="noisy_order_lock_arena", starvation_enabled=False, auto_respawn_keep_memory=True)
    for _ in range(18):
        _append_frame(ad_c6.step(6))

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
            default_organism_id="d426_stage7b_directional_chiral_obs",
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
