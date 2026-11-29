"""
Stage 6B Multi-Story Darkfield Sequential Reasoning Observatory Adapter (`d423_observatory.py`).

Wraps `SequentialReasoningWorld` + `GeneralizedSequentialMind` into the exact canonical `d414`
144-node frame envelope (`schema_version=1`, `nodes[144]`, `edges[]`, `constellations{}`,
`world{}`, `dish{}`, `brain{}`, `telemetry{}`, `replay{}`) while exposing ALL Stage 6B
Multi-Story Product-Graph Causal Wave & Coherence Capital physics live:
  1. All 6 Stage 6B presets (`MAZE_PRESETS`, Wave 10 Theorems 1-8):
     - Default: `deep3floor_chain_maze` (`SQ2`, 3-Floor Deep Sequential Chain: 2 zero-reward
       causal triggers, 2 sealed chambers, dynamic carving of Floors 0, 1, 2, live warmth
       pouring down Floor 2 -> Staircase B -> Floor 1 -> Staircase A -> Floor 0!).
     - `starfish4_causal_hub` (`SQ1`), `chasm_bridge_relocation` (`SQ3`),
       `serpentine_6x6_corridor` (`SQ4`), `long_corridor_2stage` (`SQ5`),
       `order_lock_arena` (`SQ6`).
  2. Live Floor View Selector (`Auto Active`, `Floor 0..3`) over the `MAX_FLOORS = 6` `56x56`
     multi-story conductance atlas, overlaying wave field `psi[s]`, wall scars `gx[s], gy[s]`,
     EP food/toxin maps, surprise depression, and glowing cyan/gold inter-floor portal
     staircases (`gamma_portal[s1, s2]`).
  3. Live Wave-10 Ablation Switches:
     - `portal_coupling_mode` (`full` | `none` | `depth1_only` | `decoupled_maxpeak`)
     - `w_seq_mode` (`directed_partitioned` | `symmetrized` | `terminal_only` | `off`)
  4. Live Coherence Capital Ledger (`C = I_phi * rho`), exact multi-floor Product-Graph
     Dirichlet Free Energy `E_prod` + per-tick `Delta(-E) >= 0` Lyapunov verification badge,
     Per-Floor `W_seq[s]` Frobenius & asymmetry bars, 8-node Chiral Ring (`I_chiral`),
     Surprise Gate + Local Rank-1 `W_seq` Depression counter, EP Valences + Capital Budget,
     True `R3` Zero-Pickle Multi-Floor Byte Kill-and-Restart, and 144-node 3D Oscillator Brain!
  5. Verified 120-frame `d414`-compatible showcase replay (`artifacts/d423_multifloor_replay.jsonl`).

ZERO edits to any locked `d423` file in `PREREG_LOCK.json`, `d414`, or `d422`.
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

from d423_engine import (  # noqa: E402
    CUBIC_BODY,
    D423Config,
    EXCITABILITY_BODY,
    FIRST_HIDDEN,
    MAX_FLOORS,
    N_BODY,
    N_CHIRAL_RING,
    N_HIDDEN,
    N_MOTOR,
    N_SENSORY,
    GeneralizedSequentialMind,
    _nb_assemble_product_sources,
    _nb_bond_weighted_grad,
    _nb_product_graph_energy,
    _nb_relax_product_graph_field,
)
from d423_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D423WorldConfig,
    MAZE_PRESETS,
    N_CHEM_BANKS,
    N_REGIME_DIM,
    N_WHISKERS,
    SequentialReasoningWorld,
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
N_PACEMAKER = 48     # 6-Floor Multi-Story Stack (36 = 6x6) + 8-Node Chiral Ring (8) + 4 Portal Couplers (4)
N_EAR_NODES = 8      # 8-dim anonymous regime_sig complex sensor cluster
N_MOUTH_NODES = 8    # Per-floor W_seq directed sequence repeater readout cluster (4 floors x 2)
N_TOTAL_NODES = N_BODY + N_MANIFOLD + N_PACEMAKER + N_EAR_NODES + N_MOUTH_NODES  # Exact 144 nodes!
MANIFOLD_START = N_BODY
PM_START = MANIFOLD_START + N_MANIFOLD
EAR_START = PM_START + N_PACEMAKER
MOUTH_START = EAR_START + N_EAR_NODES
N_CONTOUR_POINTS = 48
LIFE_PAUSE_TICKS = 14

DEFAULT_PRESET = "deep3floor_chain_maze"
DEFAULT_SEED = 42311

PORTAL_MODES: tuple[str, ...] = ("full", "none", "depth1_only", "decoupled_maxpeak")
W_SEQ_MODES: tuple[str, ...] = ("directed_partitioned", "symmetrized", "terminal_only", "off")

OBSERVATORY_PRESETS: tuple[str, ...] = (
    "deep3floor_chain_maze",
    "starfish4_causal_hub",
    "chasm_bridge_relocation",
    "serpentine_6x6_corridor",
    "long_corridor_2stage",
    "order_lock_arena",
)

PRESET_LABELS: dict[str, str] = {
    "deep3floor_chain_maze": "3-Floor Deep Chain (SQ2)",
    "starfish4_causal_hub": "4-Wing Starfish Hub (SQ1)",
    "chasm_bridge_relocation": "Hazard/Bridge + Reloc (SQ3)",
    "serpentine_6x6_corridor": "Long Serpentine W_seq (SQ4)",
    "long_corridor_2stage": "Cross-Regime Corridor (SQ5)",
    "order_lock_arena": "Order-Dependent Lock α→β (SQ6)",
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
    """
    144-node 3D anatomical coordinates for `brain3d.js` with clean spatial separation:
      - Sensory   (0..15):   left-upper sensory lobe (4 unlabeled banks x 4 quadrature phases)
      - Motor     (16..31):  lower thrust ring
      - Hidden    (32..63):  central Stuart-Landau ganglion (4 banks x 8 units)
      - Manifold  (64..79):  right-upper Zero-GPS SLAM, Surprise Gate & Coherence Capital crown
      - Pacemaker (80..127): upper 6-Floor Multi-Story Stack (36 = 6x6 stacked fiber rings)
                             + inner 8-node Chiral Ring (8) + 4 Portal Staircase couplers (4)
      - Ear       (128..135): left-lower 8D anonymous `regime_sig` phasor sensor ring
      - Mouth     (136..143): right-lower Per-Floor `W_seq[0..3]` directed repeater cluster
    """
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
    for i in range(N_HIDDEN):
        y_rel = 0.52 - 1.04 * (i / float(max(1, N_HIDDEN - 1)))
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
    # 6 stacked Multi-Story Fiber-Sheet Rings (36 nodes = 6 floors x 6 nodes)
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
    # Inner 8-node Chiral Ring Pacemaker (8 nodes)
    for k in range(N_CHIRAL_RING):
        ang = 2.0 * math.pi * k / float(N_CHIRAL_RING)
        coords.append([
            round(0.36 * math.cos(ang), 3),
            round(1.88 + 0.04 * math.cos(ang), 3),
            round(-0.30 + 0.36 * math.sin(ang), 3),
        ])
    # 4 Inter-Floor Portal Coupler Staircase Columns (4 nodes)
    for k in range(4):
        ang = 2.0 * math.pi * k / 4.0 + 0.39
        coords.append([
            round(0.62 * math.cos(ang), 3),
            round(1.48 + 0.18 * (k % 3), 3),
            round(-0.30 + 0.62 * math.sin(ang), 3),
        ])
    # 8 regime_sig sensor nodes ("ear" slot, left-lower wing)
    for k in range(N_EAR_NODES):
        ang = 2.0 * math.pi * k / float(N_EAR_NODES)
        coords.append([
            round(-1.92 + 0.36 * math.cos(ang), 3),
            round(-0.96 + 0.24 * math.sin(ang), 3),
            round(-0.62 + 0.34 * math.sin(ang + 0.6), 3),
        ])
    # 8 W_seq repeater nodes ("mouth" slot, right-lower wing)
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
    organism_id: str = "d423_causal_sequence_chaining"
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


class D423ObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Stage 6B Multi-Story Product-Graph Darkfield Observatory session."""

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
        self.organism_id = "d423_causal_sequence_chaining"
        self.source_mode = "live"
        self.paused = False
        self.speed = 1.0

        # Live floor inspection selector: None => Auto Active floor, else 0..3
        self.view_floor: int | None = None

        # Multi-life / R3 byte-restart / relocation / causal trackers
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
        self._regime_flash_ticks: int = 0
        self._prev_regime: int = 0
        self._prev_n_carved: int = 1
        self._floor_carve_flash_ticks: int = 0
        self._wseq_waypoints_seen: int = 0
        self._prev_wseq_wp_xy: tuple[float, float] | None = None
        self._prev_e_prod: float = 0.0
        self._last_e_prod: float = 0.0
        self._last_delta_neg_e: float = 0.0
        self._last_regime_sig: np.ndarray = np.zeros(N_REGIME_DIM, dtype=np.complex128)
        self._last_regime_sig[0] = 1.0 + 0.0j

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

    def _make_world_config(self, preset: str) -> D423WorldConfig:
        is_deep = preset == "deep3floor_chain_maze"
        is_serp = preset in ("serpentine_6x6_corridor", "long_corridor_2stage")
        return D423WorldConfig(
            preset=preset,
            rotation_rad=0.0,
            initial_viability=1.70 if (is_deep or is_serp) else 1.60,
            act_thrust_cost=0.0036 if (is_deep or is_serp) else 0.0038,
            starvation_enabled=self.starvation_enabled,
            permute_banks=True,
            sigma_odom=0.0040,
            sigma_gyro=0.010,
        )

    def _build_session(self) -> None:
        w_cfg = self._make_world_config(self.preset)
        self.world = SequentialReasoningWorld(self.seed, w_cfg)
        o_cfg = D423Config(
            portal_coupling_mode="full",
            w_seq_mode="directed_partitioned",
        )
        self.org = GeneralizedSequentialMind(self.seed, o_cfg)
        self.view_floor = None

        self._birth_ref = (float(self.world.x), float(self.world.y), float(self.world.heading))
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
        self._regime_flash_ticks = 0
        self._prev_regime = int(self.world.current_regime)
        self._prev_n_carved = int(self.org.n_carved)
        self._floor_carve_flash_ticks = 0
        self._wseq_waypoints_seen = 0
        self._prev_wseq_wp_xy = None
        self._prev_e_prod = 0.0
        self._last_e_prod = 0.0
        self._last_delta_neg_e = 0.0
        self._last_regime_sig = self.world._regime_bank[0].copy()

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
            "n_carved": int(self.org.n_carved),
            "reason": str(reason),
        }
        self.life_history.append(rec)
        if len(self.life_history) > 12:
            self.life_history = self.life_history[-12:]
        if self.life_number == 1 and self.life_first_capture_step is not None and self.life1_capture_step is None:
            self.life1_capture_step = int(self.life_first_capture_step)

    def _start_new_life_keep_memory(self, *, reason: str = "manual") -> None:
        """
        Respawn same organism at Start in Regime 0 while preserving ALL dynamically carved
        floors (`0..n_carved-1`), learned symmetric inter-floor staircases (`gamma_portal`),
        `56x56` zero-bleed wall scars, EP valences, and regime-partitioned `W_seq[s]`!
        """
        self._record_life_history(reason)
        self.life_number += 1
        self._life_end_cooldown = 0
        self._life_end_reason = None
        self.last_restart_kind = "new_trial"

        self.world.respawn_at_start(
            jitter_pos=0.020,
            jitter_ang=0.14,
            reset_entities=True,
            reset_viability=True,
            reset_regime=True,
        )
        self.org.begin_new_life(clear_fatigue=True)

        self._prev_regime = int(self.world.current_regime)
        self._last_regime_sig = self.world._regime_bank[self.world.current_regime % MAX_FLOORS].copy()
        self._life_start_step = int(self.world.step_count)
        self._life_start_goals = int(self.world.goal_captures)
        self.life_first_capture_step = None
        self._prev_world_pos = (float(self.world.x), float(self.world.y))
        self._last_vel = (0.0, 0.0)
        self._last_feelers = self._build_feelers()

    def _kill_and_restart_from_bytes_unlocked(self) -> dict[str, Any]:
        """
        True R3 Zero-Pickle Multi-Floor Byte Kill-and-Restart:
          1. Serialize ONLY persistent multi-floor physics parameters (`n_carved`, `floor_sigs`,
             `gx`, `gy`, `gamma_portal`, `decoupled_portal_map`, `M_bank`, `mem_res`,
             `food_conf`, `food_surp`, `exposure`, `W_seq`, `C_grid_lm`, `C_hd_lm`, `body_C`).
          2. Destroy the live Python organism object (`del self.org`).
          3. Reconstruct a brand-new `GeneralizedSequentialMind` via `from_bytes()`
             (discarding ALL transient dynamical state: `z_hd`, `z_grid`, `z_body`, `psi`,
             `phi`, `fatigue`, `elig_ep`, `_seq_elig`, `chiral_p`, `active_floor`).
          4. Respawn at Start in Regime 0 with ZERO GPS given!
        """
        self._record_life_history("byte_kill_restart")
        blob = self.org.serialize_to_bytes()
        payload_len = len(blob)
        sha_short = hashlib.sha256(blob).hexdigest()[:12]

        saved_cfg = copy.deepcopy(self.org.cfg)
        saved_lyap = int(self.org.lyapunov_violations)
        saved_lyap_sub = int(self.org.lyapunov_substeps_checked)
        saved_pg_sub = int(self.org.product_graph_substeps)
        saved_ep_upd = int(self.org.ep_updates_count)
        saved_gate_op = int(self.org.surprise_gate_openings)
        saved_wseq_upd = int(self.org.w_seq_updates_count)
        saved_wseq_fl = list(self.org.w_seq_floor_updates)
        saved_wseq_dep = int(self.org.local_wseq_depressions)
        saved_fl_carved = int(self.org.floors_carved_count)
        saved_port_cnt = int(self.org.portals_learned_count)
        saved_cut = float(self.org.total_bond_cut_l1)
        saved_grow = float(self.org.total_bond_grow_l1)

        del self.org

        self.byte_restart_count += 1
        new_org_seed = (self.seed + 7919 * self.byte_restart_count) % (MAX_SEED - 1)
        reborn = GeneralizedSequentialMind.from_bytes(blob, new_org_seed, saved_cfg)
        _require(abs(reborn.z_hd - (1.0 + 0.0j)) < 1e-12, "Transient z_hd not reset on byte restart")
        _require(float(np.max(reborn.fatigue)) == 0.0, "Transient fatigue not reset on byte restart")
        _require(int(reborn.active_floor) == 0, "Transient active_floor not reset on byte restart")

        # Carry monotonic lifetime diagnostic counters for observatory display
        reborn.lyapunov_violations = saved_lyap
        reborn.lyapunov_substeps_checked = saved_lyap_sub
        reborn.product_graph_substeps = saved_pg_sub
        reborn.ep_updates_count = saved_ep_upd
        reborn.surprise_gate_openings = saved_gate_op
        reborn.w_seq_updates_count = saved_wseq_upd
        reborn.w_seq_floor_updates = saved_wseq_fl
        reborn.local_wseq_depressions = saved_wseq_dep
        reborn.floors_carved_count = saved_fl_carved
        reborn.portals_learned_count = saved_port_cnt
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
            jitter_pos=0.020,
            jitter_ang=0.14,
            reset_entities=True,
            reset_viability=True,
            reset_regime=True,
        )
        self.org.begin_new_life(clear_fatigue=True)

        self._prev_regime = int(self.world.current_regime)
        self._last_regime_sig = self.world._regime_bank[self.world.current_regime % MAX_FLOORS].copy()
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
            "n_carved": int(self.org.n_carved),
        }

    def _relocate_goal_unlocked(self) -> dict[str, Any]:
        """
        Secretly relocate Golden Goal with zero notice to organism:
          - On `chasm_bridge_relocation` (`SQ3`): relocates to Open Lobby (Floor 0) and
            toggles back to Distal Vault on subsequent calls (Wave 10 Theorem 7!).
          - On all other presets: relocates to an open clear opposite corner / wing tip!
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

        tu, tv = self.world._reloc_target_local
        if math.hypot(tu - old_u, tv - old_v) < 0.25:
            # Find farthest clear 6x6 cell center in local coords
            n_cells = max(2, int(self.world.maze_grid_n or 6))
            half = 0.69
            cell_w = (2.0 * half) / float(n_cells)
            ang = float(self.world.cfg.rotation_rad)
            best_pt: tuple[float, float] | None = None
            best_dist = -1.0
            for ci in range(n_cells):
                for cj in range(n_cells):
                    cu = -half + (float(ci) + 0.5) * cell_w
                    cv = -half + (float(cj) + 0.5) * cell_w
                    d_old = math.hypot(cu - old_u, cv - old_v)
                    if d_old < 0.45:
                        continue
                    wx, wy = _rot_pt(cu, cv, ang)
                    clear = True
                    for wi in range(self.world._active_wall_arr.shape[0]):
                        dw, _, _ = _nb_point_to_segment(
                            wx, wy,
                            float(self.world._active_wall_arr[wi, 0]),
                            float(self.world._active_wall_arr[wi, 1]),
                            float(self.world._active_wall_arr[wi, 2]),
                            float(self.world._active_wall_arr[wi, 3]),
                        )
                        if dw < 0.048:
                            clear = False
                            break
                    if clear and d_old > best_dist:
                        best_dist = d_old
                        best_pt = (cu, cv)
            if best_pt is not None:
                self.world._reloc_target_local = best_pt

        moved = self.world.relocate_goal_to_open_lobby()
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

    def _re_equilibrate_product_wave_unlocked(self, n_substeps: int = 48) -> None:
        """
        Immediately re-solve the coupled multi-floor Product-Graph PDE after a live
        `portal_coupling_mode` switch so Michael sees warmth appear or vanish across floors
        in real time (even while paused!), with exact Lyapunov verification (`0 viol`).
        """
        v_banks = self.org.read_learned_bank_valences()
        has_dec, dec_scale = self.org._build_effective_gamma_and_decoupled(v_banks)
        m = int(self.org.active_floor)
        has_wp = bool(self.org.cfg.w_seq_mode != "off" and self.org._seq_waypoint_xy is not None)
        wp_x = float(self.org._seq_waypoint_xy[0]) if has_wp else 0.0
        wp_y = float(self.org._seq_waypoint_xy[1]) if has_wp else 0.0
        _, p_flux = _nb_assemble_product_sources(
            self.org._source_all,
            self.org._kappa_all,
            self.org._source_cur,
            self.org._kappa_cur,
            self.org._eff_repel_buf,
            self.org.M_bank,
            self.org.mem_res,
            self.org.fatigue,
            self.org.exposure,
            self.org.phi[m],
            self.org.psi,
            self.org._eff_gamma_buf,
            v_banks,
            int(self.org.n_carved),
            m,
            float(self.org.cfg.fatigue_satiety_rate),
            float(self.org.cfg.curiosity_source_gain),
            1.0,
            float(self.org.cfg.wave_kappa0),
            float(self.org.cfg.wave_kappa_h),
            float(self.org.cfg.wave_kappa_tox),
            float(self.org.cfg.fatigue_beta_grad),
            has_dec,
            float(dec_scale),
            self.org.decoupled_portal_map,
            has_wp,
            wp_x,
            wp_y,
            float(self.org.cfg.w_seq_waypoint_gain),
            self.org._grid_x,
            self.org._grid_y,
        )
        self.org.psi.fill(0.0)
        _, rel_res, viol_psi, e_end, _ = _nb_relax_product_graph_field(
            self.org.psi,
            self.org._nxt_all,
            self.org.gx,
            self.org.gy,
            self.org._eff_gamma_buf,
            float(self.org.cfg.wave_diff_D),
            self.org._kappa_all,
            self.org._source_all,
            int(self.org.n_carved),
            float(self.org.cfg.wave_dt_max),
            int(n_substeps),
            True,
        )
        # Recompute portal inward flux on freshly equilibrated multi-floor psi
        K = int(self.org.n_carved)
        flux_fresh = 0.0
        if K > 1:
            for sp in range(K):
                if sp != m:
                    diff = np.maximum(0.0, self.org.psi[sp] - self.org.psi[m])
                    flux_fresh += float(np.sum(self.org._eff_gamma_buf[m, sp] * diff))
        self.org.last_portal_flux_in = float(flux_fresh if flux_fresh > 0.0 else p_flux)
        self.org.product_graph_substeps += int(n_substeps)
        self.org.lyapunov_violations += int(viol_psi)
        self.org.lyapunov_substeps_checked += int(n_substeps)
        self.org.last_wave_rel_res = float(rel_res)
        self._last_e_prod = float(e_end)
        self._prev_e_prod = float(e_end)
        self._last_delta_neg_e = 0.0
        self._last_feelers = self._build_feelers()

    # ------------------------------------------------------------------
    # Observatory Helpers: Feelers, Multi-Story 56x56 Atlas, Coherence Capital, 144-Node Brain
    # ------------------------------------------------------------------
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

        # Blend pure multi-floor value field psi[m] vs local exploration field psi_cur[m]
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
        """Extract learned inter-floor portal staircases (`gamma_portal[s1, s2]`) in world coords."""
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
                # Weighted centroid in subjective atlas frame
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
                # Flux pouring from higher floor s2 -> lower floor s1: gamma * (psi[s2] - psi[s1])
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
        """
        Extract full `56 x 56` Multi-Story Floor Atlas for the selected floor (`display_floor`):
          - `wall_scar` (`1 - g[df]` conductance barrier on displayed floor)
          - `psi` (log-compressed multi-floor product-graph value wave `psi[df]` — or subtle
            frontier exploration `psi_cur[df]` when no value wave exists yet!)
          - `m_pos` (EP-learned positive food attractors `M_bank * mem_res` on floor `df`)
          - `m_neg` (EP-learned negative toxin sinks on floor `df`)
          - `surp_dep` (Strike Depression `1 - mem_res` + `food_surp` on floor `df`)
          - `portal_g` (Learned inter-floor portal staircase conductance `gamma_portal[df, *]`)
        """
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
                    # Global log-scale across floors (8 decades) so Floor 2 -> Floor 1 -> Floor 0
                    # warmth pouring down staircases is vividly visible, AND Floor 0 goes dark when uncoupled!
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

            # Inter-floor portal staircases incident to floor `df`
            if K > 1:
                for sp in range(K):
                    if sp != df:
                        eff_p = self.org._eff_gamma_buf[df, sp]
                        raw_p = self.org.gamma_portal[df, sp]
                        # Active coupled portals glow 100%; dormant uncoupled portals glow softly at 35%
                        p_vis = np.maximum(eff_p / max(0.25, float(self.org.cfg.gamma_portal_max)), 0.35 * raw_p / max(0.25, float(self.org.cfg.gamma_portal_max)))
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

    def _compute_stage6b_physics_summary(
        self,
        subjective_map: dict[str, Any],
        learned_portals: list[dict[str, Any]],
    ) -> dict[str, Any]:
        """Compute live Stage 6B Multi-Story Product-Graph, Coherence Capital, W_seq & Pillar telemetry."""
        K = int(self.org.n_carved)
        m = int(self.org.active_floor)
        v_banks = self.org.read_learned_bank_valences()

        # 1. Multi-Story Floor Stack & Inter-Floor Portal Conductances
        floors_info: list[dict[str, Any]] = []
        total_scar_cells = 0
        for s in range(MAX_FLOORS):
            carved = s < K
            psi_max_s = float(np.max(self.org.psi[s])) if carved else 0.0
            src_max_s = float(np.max(self.org._source_all[s])) if carved else 0.0
            scars_s = int(np.sum((1.0 - self.org.gx[s]) > 0.16) + np.sum((1.0 - self.org.gy[s]) > 0.16)) if carved else 0
            total_scar_cells += scars_s
            w_fro_s = float(np.linalg.norm(self.org.W_seq[s])) if carved else 0.0
            w_asym_s = float(np.linalg.norm(self.org.W_seq[s] - np.conj(self.org.W_seq[s].T))) if carved else 0.0
            w_asym_r = (w_asym_s / max(1e-9, math.sqrt(2.0) * w_fro_s)) if w_fro_s > 1e-6 else 0.0
            floors_info.append({
                "floor": int(s),
                "carved": bool(carved),
                "active": bool(s == m),
                "psi_max": _sf(psi_max_s, 4),
                "src_max": _sf(src_max_s, 4),
                "scars": int(scars_s),
                "w_seq_fro": _sf(w_fro_s, 4),
                "w_seq_asym": _sf(w_asym_s, 4),
                "w_seq_asym_ratio": _sf(_clamp01(w_asym_r), 3),
                "w_seq_updates": int(self.org.w_seq_floor_updates[s]),
            })

        # Anonymous 8D complex regime_sig phasor readout
        rsig = self._last_regime_sig
        rsig_phases = [_sf(math.atan2(float(z.imag), float(z.real)), 3) for z in rsig]
        rsig_amps = [_sf(abs(z), 3) for z in rsig]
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
            "portals_learned_count": int(self.org.portals_learned_count),
            "n_distinct_portals": len(learned_portals),
            "n_active_portals": len(active_portals),
            "portal_flux_in": _sf(float(self.org.last_portal_flux_in), 4),
            "portal_flux_down_total": _sf(float(total_portal_flux), 4),
            "floors_carved_count": int(self.org.floors_carved_count),
            "regime_transitions_count": int(self.org.regime_transitions_count),
            "trigger_activations": int(self.world.trigger_activations),
            "trigger_direct_reward_total": _sf(float(self.world.trigger_direct_reward_total), 6),
            "order_lock_state": str(self.world.order_lock_state),
            "regime_flashed": bool(self._regime_flash_ticks > 0),
            "carve_flashed": bool(self._floor_carve_flash_ticks > 0),
            "regime_sig_phases": rsig_phases,
            "regime_sig_amps": rsig_amps,
            "floors": floors_info,
            "portals": learned_portals,
        }

        # 2. Per-Floor W_seq Repeater Matrix Telemetry (`Wave 10 Theorems 1 & 3`)
        w_fros = [float(f["w_seq_fro"]) for f in floors_info[:4]]
        w_tot_fro = float(np.linalg.norm(self.org.W_seq[:K]))
        w_tot_asym = float(np.linalg.norm(self.org.W_seq[:K] - np.conj(np.swapaxes(self.org.W_seq[:K], 1, 2))))
        w_tot_asym_ratio = (w_tot_asym / max(1e-9, math.sqrt(2.0) * w_tot_fro)) if w_tot_fro > 1e-6 else 0.0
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
            "mode": str(self.org.cfg.w_seq_mode),
            "enabled": bool(self.org.cfg.w_seq_mode != "off"),
            "floor_fros": [_sf(v, 4) for v in w_fros],
            "floor0_fro": _sf(w_fros[0], 4),
            "floor1_fro": _sf(w_fros[1], 4),
            "floor2_fro": _sf(w_fros[2], 4),
            "floor3_fro": _sf(w_fros[3], 4),
            "total_fro": _sf(w_tot_fro, 4),
            "asymmetry_fro": _sf(w_tot_asym, 4),
            "asymmetry_ratio": _sf(_clamp01(w_tot_asym_ratio), 3),
            "updates_count": int(self.org.w_seq_updates_count),
            "local_depressions": int(self.org.local_wseq_depressions),
            "waypoints_projected": int(self._wseq_waypoints_seen),
            "active_waypoint": wp_world,
            "waypoint_ttl": int(self.org._seq_waypoint_ttl),
        }

        # 3. Surprise Gate & Local Rank-1 W_seq Depression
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
            "local_wseq_depressions": int(self.org.local_wseq_depressions),
            "gate_flashed": bool(self._gate_flash_ticks > 0),
            "relocations_count": int(self.goal_relocations_count),
        }

        # 4. 8-Node Chiral Ring Pacemaker (`ChiralRing.lean`)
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

        # 5. Conserving Squared-Coupling Capital Budget (`BudgetRule.lean`, C_cap = 0.96)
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

        # 6. Live Coherence Capital Ledger (`C = I_phi * rho`) & Exact Lyapunov Verification!
        pose_err = float(subjective_map["slam_pose_err"])
        hd_err = float(subjective_map["slam_hd_err"])
        a_slam = math.exp(-2.0 * pose_err) * (0.5 + 0.5 * math.cos(hd_err))
        a_portal = math.tanh(2.5 * max(0.0, float(self.org.last_portal_flux_in)))
        a_wave = float(self._last_wave_coh)
        a_chiral = min(1.0, max(0.0, float(self.org.last_chiral_current) / 0.85))
        i_phi = _clamp01(0.45 * a_slam + 0.30 * max(a_wave, a_portal) + 0.25 * a_chiral)

        bond_struct = min(1.5, float(total_scar_cells) / 260.0)
        ep_struct = min(1.0, cap_sq / max(1e-6, c_cap))
        wseq_struct = min(1.2, w_tot_fro / 3.5)
        rho = float(K) + 0.85 * float(len(active_portals)) + bond_struct + ep_struct + wseq_struct
        c_capital = i_phi * rho

        e_prod = float(
            _nb_product_graph_energy(
                self.org.psi,
                self.org.gx,
                self.org.gy,
                self.org._eff_gamma_buf,
                float(self.org.cfg.wave_diff_D),
                self.org._kappa_all,
                self.org._source_all,
                K,
            )
        )
        self._last_e_prod = e_prod
        coherence_capital = {
            "i_phi": _sf(i_phi, 4),
            "rho": _sf(rho, 4),
            "capital_c": _sf(c_capital, 4),
            "slam_align": _sf(a_slam, 3),
            "wave_align": _sf(max(a_wave, a_portal), 3),
            "e_prod": _sf(e_prod, 4),
            "neg_e_prod": _sf(-e_prod, 4),
            "delta_neg_e": _sf(float(self._last_delta_neg_e), 5),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "lyapunov_substeps_checked": int(self.org.lyapunov_substeps_checked),
            "lyapunov_ok": bool(self.org.lyapunov_violations == 0),
        }

        return {
            "multifloor": multifloor,
            "coherence_capital": coherence_capital,
            "w_seq": w_seq,
            "surprise_gate": surprise_gate,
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

    def _build_brain_snapshot(self, physics: dict[str, Any]) -> dict[str, Any]:
        """Exact 144-oscillator canonical `d414`-compatible brain snapshot for `brain3d.js`."""
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        mf = physics["multifloor"]
        cc = physics["coherence_capital"]
        ws = physics["w_seq"]
        sg = physics["surprise_gate"]
        cr = physics["chiral_ring"]

        if mf["carve_flashed"] or mf["regime_flashed"] or sg["gate_flashed"]:
            active_type = "working_context"
            active_intensity = 0.96
        elif self._last_onset_pulse > 0.26:
            active_type = "sensory_onset"
            active_intensity = self._last_onset_pulse
        elif ws["active_waypoint"] is not None or self.org.last_mode == "think" or float(mf["portal_flux_in"]) > 0.02:
            active_type = "projective_rollout"
            active_intensity = max(0.45, self._last_wave_coh, min(1.0, float(mf["portal_flux_in"]) * 2.0))
        elif elig_norm > 0.18:
            active_type = "eligibility"
            active_intensity = min(1.0, elig_norm / 1.5)
        else:
            active_type = "memory"
            active_intensity = max(0.28, float(cc["i_phi"]) * 0.85)

        # 16 manifold oscillators: z_hd(0), z_grid(1..4), W_seq(5), Surp(6), PortalFlux(7), CapC(8..9), wave(10..15)
        z_manifold = np.zeros(N_MANIFOLD, dtype=np.complex128)
        z_manifold[0] = self.org.z_hd
        z_manifold[1:5] = self.org.z_grid[0:4]
        z_manifold[5] = min(1.5, 0.25 + 0.55 * float(ws["total_fro"])) * np.exp(1j * (0.4 + 2.0 * float(ws["asymmetry_ratio"])))
        z_manifold[6] = min(1.5, 0.20 + float(sg["food_surp"]) + (0.75 if sg["gate_flashed"] else 0.0)) * np.exp(-1j * (0.6 + float(sg["food_conf"])))
        pf_amp = min(1.5, 0.24 + 0.95 * math.tanh(2.5 * max(0.0, float(mf["portal_flux_in"]))) + (0.55 if mf["regime_flashed"] else 0.0))
        z_manifold[7] = pf_amp * np.exp(1j * (0.8 + 0.9 * float(mf["active_floor"])))
        z_manifold[8] = min(1.5, 0.25 + float(cc["i_phi"])) * np.exp(1j * (float(cc["i_phi"]) * math.pi))
        z_manifold[9] = min(1.5, 0.20 + 0.22 * float(cc["rho"])) * np.exp(-1j * (0.4 * float(mf["n_carved"])))
        for k in range(6):
            bin_a = 2.0 * math.pi * k / 6.0
            amp_k = 0.20 + 0.85 * max(0.0, math.cos(bin_a - self._last_wave_angle_world)) * (0.4 + 0.6 * self._last_wave_coh)
            z_manifold[10 + k] = amp_k * np.exp(1j * (self._last_wave_angle_world + 0.2 * math.sin(bin_a)))

        floors_info = mf["floors"]
        portals_list = mf["portals"]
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
                p_wc = min(1.0, float(sg["food_surp"])) if sg["gate_flashed"] else (0.6 if mf["regime_flashed"] else 0.0)
                p_elig = min(1.0, elig_norm * 0.45)
                p_roll = 0.0
                p_mem = 0.35 * min(1.0, 0.35 * float(ws["total_fro"]) + 0.30 * float(mf["n_carved"]) / 3.0)
            elif oid < PM_START:
                mi = oid - MANIFOLD_START
                z = z_manifold[mi]
                mod = "manifold"
                p_onset = 0.0
                p_wc = 0.92 if ((mi == 6 and sg["gate_flashed"]) or (mi == 7 and mf["regime_flashed"])) else 0.0
                p_elig = 0.0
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
                    w_m = float(f_inf["w_seq_fro"])
                    ph_f = 2.0 * math.pi * k_sub / 6.0 + 0.52 * f_idx + (0.8 * math.tanh(psi_m) if carved else 0.0)
                    amp_f = (0.48 if is_act else 0.28) + 0.72 * math.tanh(psi_m * 0.25) + 0.20 * math.tanh(w_m) if carved else 0.08
                    z = amp_f * complex(math.cos(ph_f), math.sin(ph_f))
                    p_onset = 0.0
                    p_wc = 0.90 if (is_act and (mf["regime_flashed"] or mf["carve_flashed"])) else (0.55 if is_act else 0.0)
                    p_elig = 0.0
                    p_roll = min(1.0, math.tanh(psi_m * 0.4)) if carved else 0.0
                    p_mem = 0.80 if is_act else (0.42 if carved else 0.0)
                elif pi < 44:
                    c_idx = (pi - 36) % N_CHIRAL_RING
                    z = self.org.chiral_p[c_idx]
                    i_c = max(0.0, float(cr["i_chiral"]))
                    p_onset = 0.0
                    p_wc = min(1.0, i_c)
                    p_elig = 0.0
                    p_roll = min(1.0, i_c * 0.85)
                    p_mem = min(1.0, i_c)
                else:
                    p_idx = pi - 44
                    if p_idx < len(portals_list):
                        pt = portals_list[p_idx]
                        flx = abs(float(pt["flux_down"]))
                        act_p = bool(pt["active"])
                        amp_p = (0.45 + 0.85 * math.tanh(flx * 1.5)) if act_p else 0.16
                        ph_p = 1.2 * p_idx + math.tanh(flx)
                        z = amp_p * complex(math.cos(ph_p), math.sin(ph_p))
                        p_onset = 0.0
                        p_wc = 0.75 if act_p else 0.0
                        p_elig = 0.0
                        p_roll = min(1.0, 0.4 + math.tanh(flx * 2.0)) if act_p else 0.0
                        p_mem = 0.72 if act_p else 0.15
                    else:
                        z = 0.08 * complex(math.cos(p_idx), math.sin(p_idx))
                        p_onset = p_wc = p_elig = p_roll = p_mem = 0.0
            elif oid < MOUTH_START:
                ei = oid - EAR_START
                mod = "ear"
                z_raw = self._last_regime_sig[ei % N_REGIME_DIM]
                amp_e = 0.20 + 1.15 * abs(z_raw)
                ph_e = float(np.angle(z_raw)) if abs(z_raw) > 1e-8 else (0.78 * ei)
                z = amp_e * complex(math.cos(ph_e), math.sin(ph_e))
                p_onset = 0.82 if mf["regime_flashed"] else min(0.55, abs(z_raw))
                p_wc = min(1.0, abs(z_raw) * 1.2)
                p_elig = 0.0
                p_roll = 0.0
                p_mem = min(1.0, abs(z_raw))
            else:
                mi = oid - MOUTH_START
                fl_w = mi // 2
                mod = "mouth"
                wf = float(ws["floor_fros"][fl_w]) if fl_w < len(ws["floor_fros"]) else 0.0
                as_r = float(floors_info[fl_w]["w_seq_asym_ratio"]) if fl_w < len(floors_info) else 0.0
                amp_m = 0.14 + 0.85 * math.tanh(wf * 0.7)
                ph_m = 0.8 * mi + 2.2 * as_r
                z = amp_m * complex(math.cos(ph_m), math.sin(ph_m))
                p_onset = 0.0
                p_wc = 0.0
                p_elig = 0.0
                p_roll = min(1.0, math.tanh(wf * 0.8))
                p_mem = min(1.0, math.tanh(wf * 0.8))

            in_c = (
                (active_type == "sensory_onset" and (p_onset > 0.22 or mod == "ear"))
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
        edges.extend(r for _, r in sh_candidates[:18])
        edges.extend(r for _, r in mh_candidates[:18])

        # Chiral Ring directed non-reciprocal cycle edges (8 links)
        if self.org.cfg.enable_chiral_pacemaker:
            i_c = max(0.0, float(cr["i_chiral"]))
            for k in range(N_CHIRAL_RING):
                a = PM_START + 36 + k
                b = PM_START + 36 + ((k + 1) % N_CHIRAL_RING)
                edges.append({
                    "i": a,
                    "j": b,
                    "weight": _sf(min(0.90, 0.35 + 0.55 * i_c), 3),
                    "elig": _sf(min(0.75, i_c * 0.7), 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(cr["phases"][k]), 3),
                    "constellation_id": 4,
                })

        # Inter-Floor Portal Staircase Vertical Edges between Carved Floor Rings!
        for pt in portals_list:
            s1 = int(pt["s_from"])
            s2 = int(pt["s_to"])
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

        # Manifold -> Motor wave steering links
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

        # Regime-sig ("ear") -> Active Floor Ring & W_seq ("mouth") -> Manifold links
        act_fl = int(mf["active_floor"])
        for k in range(0, N_EAR_NODES, 2):
            ea = abs(self._last_regime_sig[k])
            if ea > 0.12:
                edges.append({
                    "i": EAR_START + k,
                    "j": PM_START + act_fl * 6 + (k // 2),
                    "weight": _sf(min(0.90, 0.32 + 0.60 * ea), 3),
                    "elig": _sf(ea * 0.6, 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(np.angle(self._last_regime_sig[k])), 3),
                    "constellation_id": 5,
                })
        for fl_w in range(min(4, int(mf["n_carved"]))):
            wf = float(ws["floor_fros"][fl_w])
            if wf > 0.08:
                edges.append({
                    "i": PM_START + fl_w * 6 + 1,
                    "j": MOUTH_START + fl_w * 2,
                    "weight": _sf(min(0.92, 0.35 + 0.55 * math.tanh(wf * 0.6)), 3),
                    "elig": _sf(min(0.75, wf * 0.4), 3),
                    "c4_delta": 0.0,
                    "torque": _sf(float(floors_info[fl_w]["w_seq_asym_ratio"]), 3),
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
            rad = 0.046 if kind == "goal" else (0.042 if kind in ("trigger", "decoy_pad", "pad_alpha", "pad_beta") else 0.036)
            entities_vis.append({
                "id": int(e["id"]),
                "kind": kind,
                "bank": int(e["bank"]),
                "x": _sf(float(e["x"]), 4),
                "y": _sf(float(e["y"]), 4),
                "radius": rad,
                "active": bool(e.get("active", True)),
                "cooldown": int(e.get("cooldown", 0)),
                "from_regime": int(e.get("from_regime", -1)),
                "to_regime": int(e.get("to_regime", -1)),
                "pad_label": str(e.get("pad_label", "")),
            })

        # Include all active walls PLUS any regime-gated retractable barriers (even when opened!)
        walls_vis = [
            {
                "id": int(w["id"]),
                "x1": _sf(float(w["x1"]), 4),
                "y1": _sf(float(w["y1"]), 4),
                "x2": _sf(float(w["x2"]), 4),
                "y2": _sf(float(w["y2"]), 4),
                "thickness": _sf(float(w["thickness"]), 4),
                "is_barrier": bool(w.get("open_regimes") is not None),
                "open_regimes": [int(r) for r in w["open_regimes"]] if w.get("open_regimes") is not None else None,
                "is_interior": bool(w.get("is_interior", True)),
                "active": bool(w.get("active", True)),
            }
            for w in self.world.walls
            if w.get("active", True) or (w.get("open_regimes") is not None)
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
            "goal_relocated": bool(self.world.goal_relocated),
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
            "w_seq_waypoint": physics["w_seq"]["active_waypoint"],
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
        learned_portals = self._extract_learned_portals()
        subjective_map = self._compute_subjective_map(learned_portals)
        physics = self._compute_stage6b_physics_summary(subjective_map, learned_portals)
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
            "trigger": _sf(float(v_raw[rtb["trigger"]]), 4),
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
            "preset_label": str(PRESET_LABELS.get(self.preset, self.preset)),
            "maze_grid_n": int(self.world.maze_grid_n),
            "interior_walls": int(self.world.interior_wall_count),
            "initial_interior_walls": int(self.world.initial_interior_wall_count),
            "total_walls": len(self.world.walls),
            "active_walls": len([w for w in self.world.walls if w.get("active", True)]),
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
            "fhn_flux": _sf(float(np.max(self.org.fatigue[self.org.active_floor])), 4),
            "viability": _sf(float(self.world.viability), 4),
            "starved": bool(self.world.starved),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "auto_respawn_keep_memory": bool(self.auto_respawn_keep_memory),
            "goal_relocated": bool(self.world.goal_relocated),
            "think_cost": _sf(float(self._think_cost_total), 4),
            "act_cost": _sf(float(self._act_cost_total), 4),
            "think_ticks": int(self.world.think_ticks),
            "act_ticks": int(self.world.act_ticks),
            "plan_success_rate": _sf(float(self._last_wave_coh), 4),
            "wc_norm": _sf(float(physics["multifloor"]["portal_flux_in"]), 4),
            "elig_norm": _sf(elig_norm, 4),
            "c4_mean_weight": _sf(float(np.mean([e["weight"] for e in edges])) if edges else 0.0, 4),
            "c4_edge_count": len(edges),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "trigger_activations": int(self.world.trigger_activations),
            "wall_crossings": int(self.world.wall_crossings_count),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "lyapunov_substeps_checked": int(self.org.lyapunov_substeps_checked),
            "bond_cut_l1": _sf(float(self.org.total_bond_cut_l1), 2),
            "bond_grow_l1": _sf(float(self.org.total_bond_grow_l1), 2),
            "ep_updates_count": int(self.org.ep_updates_count),
            "slam_pose_err": float(subjective_map["slam_pose_err"]),
            "slam_hd_err": float(subjective_map["slam_hd_err"]),
            "learned_valences": learned_valences,
            "raw_bank_valences": [_sf(float(v), 4) for v in v_raw],
            # Stage 6B Multi-Story Product-Graph, Coherence Capital & Core Pillars
            "multifloor": physics["multifloor"],
            "coherence_capital": physics["coherence_capital"],
            "w_seq": physics["w_seq"],
            "surprise_gate": physics["surprise_gate"],
            "chiral_ring": physics["chiral_ring"],
            "capital_budget": physics["capital_budget"],
            # True R3 Multi-Floor Byte Kill-and-Restart Receipt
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
                "portal_coupling_mode": str(self.org.cfg.portal_coupling_mode),
                "w_seq_mode": str(self.org.cfg.w_seq_mode),
                "view_floor_mode": str(subjective_map["view_floor_mode"]),
                "landmark_slam": bool(self.org.cfg.enable_landmark_coupling),
                "ep_enabled": bool(self.org.cfg.ep_enabled),
                "surprise_gate": bool(self.org.cfg.enable_surprise_gate),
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
        # Enforce strict Zero-GPS 11-key egocentric observation contract live!
        verify_egocentric_zero_gps_obs(obs)
        self._last_regime_sig = np.asarray(obs["regime_sig"], dtype=np.complex128).copy()

        w_range = float(obs["whisker_range"])
        w_max = max(0.0, 1.0 - min(float(v) for v in obs["whiskers"]) / max(1e-6, w_range))
        self._last_onset_pulse = _clamp01(2.2 * (w_max - self._last_whisker_max))
        self._last_whisker_max = 0.65 * self._last_whisker_max + 0.35 * w_max

        e_before = float(self._last_e_prod)
        dec = self.org.step(obs)
        e_after = float(
            _nb_product_graph_energy(
                self.org.psi,
                self.org.gx,
                self.org.gy,
                self.org._eff_gamma_buf,
                float(self.org.cfg.wave_diff_D),
                self.org._kappa_all,
                self.org._source_all,
                int(self.org.n_carved),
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
            self._last_regime_sig = self.world._regime_bank[self.world.current_regime % MAX_FLOORS].copy()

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
        elif self.preset == "order_lock_arena" and self.world.order_lock_state == "wrong_deadend":
            # Give a short moment to observe dead-end Regime 3 before auto-respawn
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

    # ------------------------------------------------------------------
    # Interactive World, Multi-Story Floor & Wave-10 Ablation Controls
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
            "open_regimes": None,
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

        bank_idx = int(self.world.role_to_bank[kind])
        val = float(self.world.cfg.nutrient_gain) if kind == "nutrient" else float(self.world.cfg.toxin_penalty)
        ent = self.world._add_entity_local(kind, u_loc, v_loc, bank_override=bank_idx, value_override=val)
        self.world._initial_entities.append(copy.deepcopy(ent))

    def _flip_entity_unlocked(self, eid: int | None) -> None:
        if eid is None:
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

    def _set_w_seq_mode_unlocked(self, mode: str) -> None:
        _require(mode in W_SEQ_MODES, f"Invalid w_seq_mode: {mode!r}")
        self.org.cfg.w_seq_mode = mode
        if mode == "symmetrized":
            # Immediately project existing W_seq[s] onto Hermitian subspace (0.0 asymmetry!)
            for s in range(self.org.n_carved):
                orig_fro = float(np.linalg.norm(self.org.W_seq[s]))
                w_sym = 0.5 * (self.org.W_seq[s] + np.conj(self.org.W_seq[s].T))
                sym_fro = float(np.linalg.norm(w_sym))
                if sym_fro > 1e-12:
                    self.org.W_seq[s] = w_sym * (orig_fro / sym_fro)
                else:
                    self.org.W_seq[s] = w_sym
        elif mode == "terminal_only":
            # Reproduces exact d422 Theorem-1 obstruction: clears non-terminal floor 0!
            term_fl = max(1, int(self.org.n_carved) - 1)
            for s in range(term_fl):
                self.org.W_seq[s].fill(0.0 + 0.0j)
            self.org._seq_waypoint_xy = None
            self.org._seq_waypoint_ttl = 0
        elif mode == "off":
            self.org.W_seq.fill(0.0 + 0.0j)
            self.org._seq_waypoint_xy = None
            self.org._seq_waypoint_ttl = 0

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
            elif name == "set_portal_mode":
                mode = str(params.get("mode", "full"))
                _require(mode in PORTAL_MODES, f"Invalid portal_coupling_mode: {mode!r}")
                self.org.cfg.portal_coupling_mode = mode
                if self.org.step_count > 0:
                    self._re_equilibrate_product_wave_unlocked(n_substeps=280)
            elif name == "set_w_seq_mode":
                mode = str(params.get("mode", "directed_partitioned"))
                self._set_w_seq_mode_unlocked(mode)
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
            elif name == "set_landmark_slam":
                self.org.cfg.enable_landmark_coupling = bool(params.get("enabled", True))
            elif name == "set_ep_enabled":
                en = bool(params.get("enabled", True))
                self.org.cfg.ep_enabled = en
                if not en:
                    self.org.elig_ep.fill(0.0)
            elif name == "set_surprise_gate":
                self.org.cfg.enable_surprise_gate = bool(params.get("enabled", True))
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
                "current_regime": int(self.world.current_regime),
                "active_floor": int(self.org.active_floor),
                "n_carved": int(self.org.n_carved),
                "portal_coupling_mode": str(self.org.cfg.portal_coupling_mode),
                "w_seq_mode": str(self.org.cfg.w_seq_mode),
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
    """Deterministic scrubber over recorded `.jsonl` Stage 6B observatory trajectories."""

    def __init__(self, frames: list[dict[str, Any]], label: str = "replay.jsonl") -> None:
        _require(len(frames) > 0, "Replay must contain at least 1 frame")
        self.frames = frames
        self.label = str(label)
        self.index = 0
        self.organism_id = str(frames[0].get("organism_id", "d423_causal_sequence_chaining"))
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


def generate_multifloor_replay(
    out_path: Path | None = None,
    seed: int = DEFAULT_SEED,
) -> dict[str, Any]:
    """
    Generate the 120-frame Stage 6B Multi-Story Sequential Reasoning showcase replay
    (`artifacts/d423_multifloor_replay.jsonl`) and validate ALL 120/120 frames read-only
    against `d414_resonant_amoeba_observatory/observatory_adapter.py`:
      - Frames   0..29 (30): `deep3floor_chain_maze` (SQ2: 3-Floor Deep Chain + R3 Byte Restart!)
      - Frames  30..47 (18): `starfish4_causal_hub` (SQ1: 4-Wing Starfish Hub)
      - Frames  48..67 (20): `chasm_bridge_relocation` (SQ3: Hazard Chasm + Open Lobby Relocation)
      - Frames  68..85 (18): `serpentine_6x6_corridor` (SQ4: 25-Wall Serpentine W_seq)
      - Frames  86..101 (16): `long_corridor_2stage` (SQ5: Cross-Regime 2-Stage Corridor)
      - Frames 102..119 (18): `order_lock_arena` (SQ6: Order-Dependent Lock alpha->beta)
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d423_multifloor_replay.jsonl"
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

    # Chapter 1 (30 frames): SQ2 3-Floor Deep Sequential Chain + R3 Multi-Floor Byte Restart
    ad_sq2 = D423ObservatoryAdapter(
        seed=seed, preset="deep3floor_chain_maze", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(18):
        _append_frame(ad_sq2.step(8))
    ad_sq2.apply_intervention("kill_restart_bytes", {})
    byte_restart_bytes = int(ad_sq2.byte_restart_payload_bytes)
    for _ in range(12):
        _append_frame(ad_sq2.step(6))

    # Chapter 2 (18 frames): SQ1 4-Wing Starfish Causal Hub
    ad_sq1 = D423ObservatoryAdapter(
        seed=seed, preset="starfish4_causal_hub", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(18):
        _append_frame(ad_sq1.step(6))

    # Chapter 3 (20 frames): SQ3 Hazard/Chasm Bridge + Secret Open Lobby Goal Relocation
    ad_sq3 = D423ObservatoryAdapter(
        seed=seed, preset="chasm_bridge_relocation", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(11):
        _append_frame(ad_sq3.step(6))
    ad_sq3.apply_intervention("relocate_goal", {})
    for _ in range(9):
        _append_frame(ad_sq3.step(6))

    # Chapter 4 (18 frames): SQ4 6x6 25-Wall Serpentine Corridor (Directed W_seq)
    ad_sq4 = D423ObservatoryAdapter(
        seed=seed, preset="serpentine_6x6_corridor", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(18):
        _append_frame(ad_sq4.step(6))

    # Chapter 5 (16 frames): SQ5 Cross-Regime 2-Stage Corridor
    ad_sq5 = D423ObservatoryAdapter(
        seed=seed, preset="long_corridor_2stage", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(16):
        _append_frame(ad_sq5.step(6))

    # Chapter 6 (18 frames): SQ6 Order-Dependent Combination Lock (alpha -> beta)
    ad_sq6 = D423ObservatoryAdapter(
        seed=seed, preset="order_lock_arena", starvation_enabled=False, auto_respawn_keep_memory=True,
    )
    for _ in range(18):
        _append_frame(ad_sq6.step(6))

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
            default_organism_id="d423_causal_sequence_chaining",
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
