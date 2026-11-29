"""
Stage 4B Live Darkfield Particle-Life Maze Observatory Adapter & Replay Engine (`d419_observatory.py`).

Wraps `ResonantMazeOrganism` + `MazePetriDishWorld` into the exact canonical `d414`
frame envelope (`schema_version=1`, `nodes[144]`, `edges[]`, `constellations{}`, `world{}`,
`telemetry{}`, `replay{}`) while adding continuous biofilm maze walls, whisker rays,
`24 x 24` bidirectional wave-resonance overlay, interactive wall draw/erase, maze preset
switching, starvation mode toggle, and a `120`-frame showcase replay (`artifacts/d419_maze_replay.jsonl`)
validated read-only against `d414_resonant_amoeba_observatory/observatory_adapter.py::normalize_frame_record`.

Zero edits to `d414`. Zero AI/ML libraries, zero graph-search algorithms, zero bare `assert`s.
"""
from __future__ import annotations

import abc
import copy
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

from d419_maze_engine import D419Config, ResonantMazeOrganism  # noqa: E402
from d419_maze_world import D419WorldConfig, MAZE_PRESETS, MazePetriDishWorld, _require  # noqa: E402

MAX_SEED = 2_147_483_647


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


def _node_from_osc(osc: dict[str, Any], const_set: set[int]) -> dict[str, Any]:
    oid = int(osc["id"])
    pulses = {
        "onset": float(osc.get("pulse_onset", 0.0)),
        "wc": float(osc.get("pulse_wc", 0.0)),
        "elig": float(osc.get("pulse_elig", 0.0)),
        "rollout": float(osc.get("pulse_rollout", 0.0)),
        "memory": float(osc.get("pulse_memory", 0.0)),
    }
    return {
        "id": oid,
        "pos3d": [float(v) for v in osc["pos"]],
        "phase": float(osc.get("phase", 0.0)),
        "amp": float(osc.get("amp", 0.0)),
        "region": str(osc.get("module", "hidden")),
        "flash": round(_clamp01(max(pulses.values())), 5),
        "pulses": pulses,
        "in_constellation": oid in const_set,
    }


class ObservatoryAdapter(abc.ABC):
    organism_id: str = "d419_resonant_maze"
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


class D419MazeObservatoryAdapter(ObservatoryAdapter):
    """Live interactive Darkfield Particle-Life Maze Observatory session."""

    def __init__(
        self,
        seed: int = 41911,
        preset: str = "u_cup",
        starvation_enabled: bool = True,
    ) -> None:
        _require(0 <= int(seed) <= MAX_SEED, f"seed out of bounds: {seed}")
        _require(preset in MAZE_PRESETS, f"Unknown preset: {preset!r}")
        self.lock = threading.Lock()
        self.seed = int(seed)
        self.preset = str(preset)
        self.starvation_enabled = bool(starvation_enabled)
        self.organism_id = "d419_resonant_maze"
        self.source_mode = "live"
        self.paused = False
        self.speed = 1.0
        self._starved_cooldown = 0
        self._t_maze_arm_cursor = 0
        self.trial_number = 1
        self.trial_first_capture_step: int | None = None
        self.trial1_capture_step: int | None = None
        self.trial_history: list[dict[str, Any]] = []
        self._build_session()

    def _build_session(self) -> None:
        w_cfg = D419WorldConfig(
            preset=self.preset,
            rotation_rad=0.0,
            initial_viability=1.15 if self.preset in ("labyrinth", "shortcut_arena") else 1.0,
            starvation_enabled=self.starvation_enabled,
            respawn_goal_on_capture=(self.preset != "memory_t_maze"),
            respawn_nutrients_on_goal=True,
            t_maze_cued_arm=int(self._t_maze_arm_cursor % 2),
        )
        self.world = MazePetriDishWorld(self.seed, w_cfg)
        self.org = ResonantMazeOrganism(self.seed, D419Config())
        self._starved_cooldown = 0
        self.trial_number = 1
        self.trial_first_capture_step = None
        self.trial1_capture_step = None
        self.trial_history = []
        # Take one initial observation so feelers/brain populate at step 0
        obs = self.world.observe()
        self.org.last_feelers = self.org._build_feelers(float(obs["pos"][0]), float(obs["pos"][1]), float(obs["heading"]))

    def _start_new_trial_keep_memory(self) -> None:
        """Reset world to Start while preserving the organism's learned map (gx, gy), body_C, and custom walls."""
        prev_record = {
            "trial": int(self.trial_number),
            "steps": int(self.world.step_count),
            "first_capture_step": self.trial_first_capture_step,
            "goals": int(self.world.goal_captures),
            "bond_cut_l1": round(float(self.org.total_bond_cut_l1), 2),
        }
        self.trial_history.append(prev_record)
        if len(self.trial_history) > 12:
            self.trial_history = self.trial_history[-12:]
        if self.trial_number == 1 and self.trial_first_capture_step is not None:
            self.trial1_capture_step = int(self.trial_first_capture_step)

        saved_walls = copy.deepcopy(self.world.walls)
        saved_next_wall_id = int(self.world._next_wall_id)
        saved_manifold = str(self.world.cfg.manifold_mode)
        if self.preset == "memory_t_maze":
            self._t_maze_arm_cursor += 1

        w_cfg = D419WorldConfig(
            preset=self.preset,
            rotation_rad=0.0,
            initial_viability=1.15 if self.preset in ("labyrinth", "shortcut_arena") else 1.0,
            starvation_enabled=self.starvation_enabled,
            respawn_goal_on_capture=(self.preset != "memory_t_maze"),
            respawn_nutrients_on_goal=True,
            t_maze_cued_arm=int(self._t_maze_arm_cursor % 2),
            manifold_mode=saved_manifold,
        )
        self.world = MazePetriDishWorld(self.seed, w_cfg)
        # Preserve any user-drawn walls or erased Tolman shortcuts on the dish
        self.world.walls = saved_walls
        self.world._next_wall_id = saved_next_wall_id
        self.world._update_whiskers()

        # Preserve learned conductance lattice (gx, gy), body_C, and bond history; clear only per-trial transients
        self.org.fatigue.fill(0.0)
        self.org.psi.fill(1e-4)
        self.org.phi.fill(1e-4)
        self.org.wc_arms.fill(0.0)
        self.org.wc_reg.fill(0.0)
        self.org.elig_ep.fill(0.0)
        self.org.think_streak = 0
        self.org.last_mode = "think"
        self.org.last_wave_rel_res = 1.0

        self.trial_number += 1
        self.trial_first_capture_step = None
        self._starved_cooldown = 0
        obs = self.world.observe()
        self.org.last_feelers = self.org._build_feelers(float(obs["pos"][0]), float(obs["pos"][1]), float(obs["heading"]))

    def _build_frame(self) -> dict[str, Any]:
        amps, phases = self.org.get_oscillator_summary()
        wave_ov = self.org.get_wave_overlay()
        dish = self.world.get_dish_snapshot(amps, phases, self.org.last_feelers, wave_overlay=wave_ov)
        brain = self.org.get_brain_snapshot()
        const = brain["constellations"]
        const_set = set(int(i) for i in const.get("node_ids", []))
        nodes = [_node_from_osc(o, const_set) for o in brain["oscillators"]]
        edges = list(brain["edges"])
        wc_norm = float(np.linalg.norm(self.org.wc_arms))
        elig_norm = float(np.linalg.norm(self.org.elig_ep))
        replay = {"active": False, "index": 0, "total": 0}
        telemetry: dict[str, Any] = {
            "organism_id": self.organism_id,
            "source_mode": self.source_mode,
            "seed": int(self.seed),
            "preset": str(self.preset),
            "step": int(self.world.step_count),
            "t": round(float(self.world.sim_time), 4),
            "mode": "starved" if self.world.starved else str(self.world.mode),
            "paused": bool(self.paused),
            "speed": round(float(self.speed), 3),
            "coherence": round(float(self.org.last_coherence), 4),
            "energy": round(float(self.org.compute_energy()), 4),
            "fhn_flux": round(float(np.max(self.org.fatigue)), 4),
            "viability": round(float(self.world.viability), 4),
            "starved": bool(self.world.starved),
            "starvation_enabled": bool(self.world.cfg.starvation_enabled),
            "think_cost": round(float(self.world.think_cost_total), 4),
            "act_cost": round(float(self.world.act_cost_total), 4),
            "think_ticks": int(self.world.think_ticks),
            "act_ticks": int(self.world.act_ticks),
            "plan_success_rate": round(float(max(0.0, self.org.last_plan_align)), 4),
            "wc_norm": round(wc_norm, 4),
            "elig_norm": round(elig_norm, 4),
            "c4_mean_weight": round(float(np.mean([e["weight"] for e in edges])) if edges else 0.0, 4),
            "c4_edge_count": len(edges),
            "goal_captures": int(self.world.goal_captures),
            "nutrient_captures": int(self.world.nutrient_captures),
            "toxin_hits": int(self.world.toxin_hits),
            "lyapunov_violations": int(self.org.lyapunov_violations),
            "bond_cut_l1": round(float(self.org.total_bond_cut_l1), 2),
            "bond_grow_l1": round(float(self.org.total_bond_grow_l1), 2),
            "trial_number": int(self.trial_number),
            "trial_first_capture_step": self.trial_first_capture_step,
            "trial1_capture_step": self.trial1_capture_step,
            "trial_history": list(self.trial_history[-6:]),
            "ep_invariant_ok": bool(self.org.lyapunov_violations == 0 and self.org.max_hermiticity_err <= 1e-12),
            "interventions": {
                "wc_zero": bool(self.org.wc_ablation_zero),
                "manifold_mode": str(self.world.cfg.manifold_mode),
                "elig_zero": bool(self.org.elig_ablation_zero),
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

    def step(self, n: int = 1) -> dict[str, Any]:
        steps = max(1, min(32, int(n)))
        with self.lock:
            for _ in range(steps):
                if self.world.starved:
                    self._starved_cooldown += 1
                    if self._starved_cooldown >= 28:
                        self._build_session()
                    continue
                if self.preset == "memory_t_maze" and self.world.t_maze_choice is not None:
                    self._starved_cooldown += 1
                    if self._starved_cooldown >= 18:
                        self._t_maze_arm_cursor += 1
                        self._build_session()
                    continue
                obs = self.world.observe()
                dec = self.org.step(obs)
                cons = self.world.apply_action(dec)
                self.org.observe_consequence(cons)
                if self.trial_first_capture_step is None and int(self.world.goal_captures) >= 1:
                    self.trial_first_capture_step = int(self.world.step_count)
                    if self.trial_number == 1 and self.trial1_capture_step is None:
                        self.trial1_capture_step = int(self.world.step_count)
            return self._build_frame()

    def get_observatory_frame(self) -> dict[str, Any]:
        with self.lock:
            return self._build_frame()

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
                    if not self.world.starved:
                        obs = self.world.observe()
                        dec = self.org.step(obs)
                        cons = self.world.apply_action(dec)
                        self.org.observe_consequence(cons)
                        if self.trial_first_capture_step is None and int(self.world.goal_captures) >= 1:
                            self.trial_first_capture_step = int(self.world.step_count)
                            if self.trial_number == 1 and self.trial1_capture_step is None:
                                self.trial1_capture_step = int(self.world.step_count)
            elif name == "set_speed":
                sp = _require_finite(params.get("speed", 1.0), "speed")
                self.speed = max(0.1, min(8.0, sp))
            elif name == "new_trial":
                self._start_new_trial_keep_memory()
            elif name == "reset":
                if "seed" in params and params["seed"] is not None:
                    s_val = int(params["seed"])
                    _require(0 <= s_val <= MAX_SEED, "seed out of range")
                    self.seed = s_val
                self._build_session()
            elif name == "set_preset":
                p_name = str(params.get("preset", "u_cup"))
                _require(p_name in MAZE_PRESETS, f"Unknown preset: {p_name!r}")
                self.preset = p_name
                self._build_session()
            elif name == "add_wall":
                x1 = _require_finite(params.get("x1"), "x1")
                y1 = _require_finite(params.get("y1"), "y1")
                x2 = _require_finite(params.get("x2"), "x2")
                y2 = _require_finite(params.get("y2"), "y2")
                self.world.add_wall_segment(x1, y1, x2, y2)
            elif name == "erase_wall":
                x = _require_finite(params.get("x"), "x")
                y = _require_finite(params.get("y"), "y")
                rad = _require_finite(params.get("radius", 0.14), "radius")
                self.world.erase_wall_near(x, y, max(0.06, min(0.30, rad)))
            elif name == "toggle_shortcut":
                if not self.world.open_shortcut_gate():
                    self.world.close_shortcut_gate()
            elif name == "set_starvation_mode":
                en = bool(params.get("enabled", True))
                self.starvation_enabled = en
                self.world.cfg.starvation_enabled = en
                if not en and self.world.starved:
                    self.world.starved = False
                    self.world.viability = 1.0
            elif name == "move_goal":
                x = _require_finite(params.get("x"), "x")
                y = _require_finite(params.get("y"), "y")
                self.world.move_goal(x, y)
            elif name == "flip_entity":
                eid = params.get("id", None)
                self.world.flip_entity(int(eid) if eid is not None else None)
            elif name == "drop_distractor":
                x = _require_finite(params.get("x", 0.0), "x")
                y = _require_finite(params.get("y", 0.0), "y")
                self.world.drop_distractor(x, y)
            elif name == "set_wc_ablation":
                en = bool(params.get("enabled", False))
                self.org.wc_ablation_zero = en
                if en:
                    self.org.zero_wc_now()
            elif name == "set_elig_ablation":
                en = bool(params.get("enabled", False))
                self.org.elig_ablation_zero = en
                if en:
                    self.org.elig_ep.fill(0.0)
            elif name == "set_manifold_mode":
                mode = str(params.get("mode", "matched"))
                _require(mode in ("matched", "wrong"), f"Invalid manifold mode: {mode!r}")
                self.world.set_manifold_mode(mode)
                self.org.manifold_mode = mode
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
                "paused": bool(self.paused),
                "speed": round(float(self.speed), 3),
                "lyapunov_violations": int(self.org.lyapunov_violations),
                "replay": {"active": False, "index": 0, "total": 0},
            }


class JsonlReplayAdapter(ObservatoryAdapter):
    """Deterministic scrubber over recorded `.jsonl` observatory trajectories."""

    def __init__(self, frames: list[dict[str, Any]], label: str = "replay.jsonl") -> None:
        _require(len(frames) > 0, "Replay must contain at least 1 frame")
        self.frames = frames
        self.label = str(label)
        self.index = 0
        self.organism_id = str(frames[0].get("organism_id", "d419_resonant_maze"))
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


def generate_maze_replay(
    out_path: Path | None = None,
    seed: int = 41911,
) -> dict[str, Any]:
    """
    Generate the 120-frame showcase replay (`artifacts/d419_maze_replay.jsonl`) covering:
      - Frames   0..29: `u_cup` dead-end trap detour & goal capture
      - Frames  30..59: `labyrinth` multi-turn S-baffle traversal
      - Frames  60..89: `shortcut_arena` Phase-1 barrier mapping -> live Tolman shortcut open!
      - Frames  90..119: `memory_t_maze` transient entrance cue -> `wc` bistable latch -> cued turn!
    Validates ALL 120 frames read-only against `d414_resonant_amoeba_observatory/observatory_adapter.py`.
    """
    if out_path is None:
        out_path = _STUDY_DIR / "artifacts" / "d419_maze_replay.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    frames: list[dict[str, Any]] = []
    global_step = 0

    def _record_segment(preset: str, n_frames: int, stride: int, *, open_shortcut_at: int | None = None) -> None:
        nonlocal global_step
        ad = D419MazeObservatoryAdapter(seed=seed, preset=preset, starvation_enabled=True)
        for f_idx in range(n_frames):
            if open_shortcut_at is not None and f_idx == open_shortcut_at:
                ad.apply_intervention("toggle_shortcut", {})
            fr = ad.step(stride)
            fr["telemetry"]["step"] = global_step
            fr["telemetry"]["t"] = round(global_step * 0.1, 4)
            frames.append(fr)
            global_step += 1

    _record_segment("u_cup", 30, 2)
    _record_segment("labyrinth", 30, 3)
    _record_segment("shortcut_arena", 30, 3, open_shortcut_at=14)
    _record_segment("memory_t_maze", 30, 1)

    _require(len(frames) == 120, f"Expected 120 replay frames, got {len(frames)}")
    with out_path.open("w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, separators=(",", ":"), allow_nan=False) + "\n")

    # Read-only validation against d414_resonant_amoeba_observatory/observatory_adapter.py
    d414_dir = (_STUDY_DIR.parent / "d414_resonant_amoeba_observatory").resolve()
    if str(d414_dir) not in sys.path:
        sys.path.append(str(d414_dir))
    import importlib.util

    spec = importlib.util.spec_from_file_location("d414_obs_readonly", d414_dir / "observatory_adapter.py")
    _require(spec is not None and spec.loader is not None, "Could not locate d414 observatory_adapter.py")
    d414_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(d414_mod)

    n_valid = 0
    for idx, line in enumerate(out_path.read_text(encoding="utf-8").splitlines()):
        raw = json.loads(line)
        norm = d414_mod.normalize_frame_record(raw, idx=idx, default_organism_id="d419_resonant_maze", source_mode="replay")
        _require(len(norm["nodes"]) == 144, f"Frame {idx} node count != 144")
        n_valid += 1

    return {
        "replay_path": str(out_path),
        "n_frames": len(frames),
        "d414_schema_valid": bool(n_valid == 120),
        "seed": int(seed),
    }


if __name__ == "__main__":
    print(json.dumps(generate_maze_replay(), indent=2))
