"""
Stage 4 Live 3D Observatory Adapter & Replay Engine (`d418_observatory.py`).

Wraps `LivingAmoebaSession` (d418_world.py + d418_engine.py) into the exact generic
`d414_resonant_amoeba_observatory` frame envelope (`schema_version=1`, `nodes[144]`,
`edges[]`, `constellations{}`, `world{}`, `telemetry{}`, plus `dish`/`brain` compatibility
keys) with ZERO edits to `d414_resonant_amoeba_observatory/`.

Also provides `JsonlReplayAdapter`, `TrajectoryRecorder`, `build_sample_trajectory`,
and `generate_learning_replay` (120-frame developmental + move_goal + polarity-reversal
`.jsonl` trajectory verified read-only against `d414`'s `normalize_frame_record`).

Zero AI, zero neural networks, zero bare `assert` statements.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

from pathlib import Path

_STUDY_DIR = Path(__file__).resolve().parent
os.environ.setdefault("NUMBA_CACHE_DIR", str(_STUDY_DIR / ".numba_cache"))
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

import abc
from collections import OrderedDict, deque
import copy
import dataclasses
import fcntl
import hashlib
import json
import logging
import math
from numbers import Real
import threading
from typing import Any

import numpy as np

from d418_engine import (
    D418Config,
    LivingAmoebaOrganism,
    SharedFrameLieTransportSystem,
    _require,
)
from d418_world import D418WorldConfig, LivingAmoebaSession, LivingPetriDishWorld

_LOGGER = logging.getLogger(__name__)
RECORDINGS_DIR = (_STUDY_DIR / "recordings").resolve()
_MAX_PRISTINE_CACHE = 8
MAX_SEED = 2_147_483_647


def _safe_repr(val: Any) -> str:
    try:
        text = repr(val)
    except Exception:
        return f"<{type(val).__name__}>"
    return (text[:117] + "...") if len(text) > 120 else text


def _is_finite_number(val: Any) -> bool:
    if isinstance(val, bool) or not isinstance(val, Real):
        return False
    try:
        return math.isfinite(float(val))
    except (OverflowError, TypeError, ValueError):
        return False


def _is_non_bool_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool) and _is_finite_number(val)


def _reject_non_finite_json(const_str: str) -> Any:
    raise ValueError(f"Non-finite JSON constant is not allowed: {const_str}")


def _require_finite_float(val: Any, field: str) -> float:
    _require(_is_finite_number(val), f"{field} must be a finite number, got {_safe_repr(val)}")
    return float(val)


def _require_int_value(val: Any, field: str) -> int:
    _require(_is_non_bool_int(val), f"{field} must be a finite integer, got {_safe_repr(val)}")
    return int(val)


def _coerce_int_or_default(val: Any, default: int) -> int:
    if isinstance(val, bool) or val is None:
        return int(default)
    if isinstance(val, int):
        return int(val) if _is_finite_number(val) else int(default)
    if isinstance(val, Real):
        try:
            fv = float(val)
            return int(fv) if math.isfinite(fv) else int(default)
        except (OverflowError, TypeError, ValueError):
            return int(default)
    if isinstance(val, str):
        try:
            iv = int(val.strip())
        except (ValueError, OverflowError):
            return int(default)
        return iv if _is_finite_number(iv) else int(default)
    return int(default)


def _validate_finite_values(val: Any, path: str = "frame") -> None:
    if isinstance(val, (bool, str)) or val is None:
        return
    if isinstance(val, Real):
        if not _is_finite_number(val):
            raise ValueError(f"Non-finite or overflowing number in {path}: {_safe_repr(val)}")
        return
    if isinstance(val, dict):
        for k, v in val.items():
            _validate_finite_values(v, f"{path}.{k}")
        return
    if isinstance(val, (list, tuple)):
        for i, item in enumerate(val):
            _validate_finite_values(item, f"{path}[{i}]")


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def _fibonacci_pos3d(idx: int, total: int) -> list[float]:
    n = max(1, int(total))
    y = 1.0 - ((float(idx) + 0.5) / float(n)) * 2.0
    rad = math.sqrt(max(0.0, 1.0 - y * y))
    theta = float(idx) * 2.39996323
    return [
        round(math.cos(theta) * rad * 1.4, 5),
        round(y * 1.4, 5),
        round(math.sin(theta) * rad * 1.4, 5),
    ]


def _node_from_oscillator(osc: dict[str, Any], constellation_set: set[int]) -> dict[str, Any]:
    _require(isinstance(osc, dict), "Oscillator entry must be a dict")
    _require("id" in osc, "Oscillator entry missing required 'id'")
    oid = _require_int_value(osc["id"], "oscillator.id")
    pulses = {
        "onset": _require_finite_float(osc.get("pulse_onset", 0.0), "oscillator.pulse_onset"),
        "wc": _require_finite_float(osc.get("pulse_wc", 0.0), "oscillator.pulse_wc"),
        "elig": _require_finite_float(osc.get("pulse_elig", 0.0), "oscillator.pulse_elig"),
        "rollout": _require_finite_float(osc.get("pulse_rollout", 0.0), "oscillator.pulse_rollout"),
        "memory": _require_finite_float(osc.get("pulse_memory", 0.0), "oscillator.pulse_memory"),
    }
    flash = _clamp01(max(pulses.values()))
    pos_raw = osc.get("pos", (0.0, 0.0, 0.0))
    _require(isinstance(pos_raw, (list, tuple)) and len(pos_raw) == 3, "oscillator.pos must have length 3")
    pos = [_require_finite_float(v, "oscillator.pos") for v in pos_raw]
    return {
        "id": oid,
        "pos3d": pos,
        "phase": _require_finite_float(osc.get("phase", 0.0), "oscillator.phase"),
        "amp": _require_finite_float(osc.get("amp", 0.0), "oscillator.amp"),
        "region": str(osc.get("module", "hidden")),
        "flash": round(flash, 5),
        "pulses": pulses,
        "in_constellation": oid in constellation_set,
    }


def _edge_from_brain_edge(edge: dict[str, Any], node_elig: dict[int, float]) -> dict[str, Any]:
    _require(isinstance(edge, dict) and "i" in edge and "j" in edge, "Edge entry must be a dict with 'i' and 'j'")
    i = _require_int_value(edge["i"], "edge.i")
    j = _require_int_value(edge["j"], "edge.j")
    elig = edge.get("elig", None)
    elig_val = 0.5 * (node_elig.get(i, 0.0) + node_elig.get(j, 0.0)) if elig is None else _require_finite_float(elig, "edge.elig")
    return {
        "i": i,
        "j": j,
        "weight": _require_finite_float(edge.get("weight", 0.0), "edge.weight"),
        "elig": round(float(elig_val), 5),
        "c4_delta": _require_finite_float(edge.get("c4_delta", 0.0), "edge.c4_delta"),
        "torque": _require_finite_float(edge.get("torque", 0.0), "edge.torque"),
        "constellation_id": _require_int_value(edge.get("constellation_id", 0), "edge.constellation_id"),
    }


def _oscillator_from_generic_node(node: dict[str, Any], idx: int, total_nodes: int = 1) -> dict[str, Any]:
    pulses = node.get("pulses") if isinstance(node.get("pulses"), dict) else {}
    flash = _clamp01(float(node.get("flash", 0.0)))
    pulse_sum = sum(abs(float(v)) for v in pulses.values()) if pulses else 0.0
    if not pulses or (pulse_sum == 0.0 and flash > 0.0):
        p_onset, p_wc, p_elig, p_rollout, p_memory = round(flash * 0.5, 5), 0.0, 0.0, 0.0, round(flash, 5)
    else:
        p_onset = float(pulses.get("onset", flash * 0.5))
        p_wc = float(pulses.get("wc", 0.0))
        p_elig = float(pulses.get("elig", 0.0))
        p_rollout = float(pulses.get("rollout", 0.0))
        p_memory = float(pulses.get("memory", flash))
    pos_raw = node.get("pos3d", node.get("pos"))
    pos = (
        [float(pos_raw[0]), float(pos_raw[1]), float(pos_raw[2])]
        if isinstance(pos_raw, (list, tuple)) and len(pos_raw) >= 3
        else _fibonacci_pos3d(idx, total_nodes)
    )
    return {
        "id": int(node.get("id", idx)),
        "module": str(node.get("region", node.get("module", "hidden"))),
        "pos": pos,
        "phase": float(node.get("phase", 0.0)),
        "amp": float(node.get("amp", 0.5)),
        "pulse_onset": p_onset,
        "pulse_wc": p_wc,
        "pulse_elig": p_elig,
        "pulse_rollout": p_rollout,
        "pulse_memory": p_memory,
    }


def _default_telemetry(base: dict[str, Any] | None, idx: int, node_count: int, edge_count: int) -> dict[str, Any]:
    _require(base is None or isinstance(base, dict), f"Frame {idx}.telemetry must be a JSON object")
    tel = dict(base) if isinstance(base, dict) else {}
    _validate_finite_values(tel, f"Frame {idx}.telemetry")
    tel.setdefault("step", idx)
    step_val = _require_finite_float(tel["step"], f"Frame {idx}.telemetry.step")
    if "seed" in tel:
        tel["seed"] = _require_int_value(tel["seed"], f"Frame {idx}.telemetry.seed")
    for float_key, default_val in (
        ("t", round(step_val * 1.1, 4)),
        ("coherence", 0.0),
        ("energy", 0.0),
        ("fhn_flux", 0.0),
        ("viability", 1.0),
        ("think_cost", 0.0),
        ("act_cost", 0.0),
        ("plan_success_rate", 0.0),
        ("wc_norm", 0.0),
        ("elig_norm", 0.0),
        ("c4_mean_weight", 0.0),
    ):
        tel.setdefault(float_key, default_val)
        tel[float_key] = _require_finite_float(tel[float_key], f"Frame {idx}.telemetry.{float_key}")
    for int_key in ("c4_edge_count", "goal_captures", "nutrient_captures", "toxin_hits"):
        if int_key in tel:
            tel[int_key] = _require_int_value(tel[int_key], f"Frame {idx}.telemetry.{int_key}")
    tel.setdefault("c4_edge_count", edge_count)
    tel.setdefault("mode", "think")
    _require(isinstance(tel["mode"], str), f"Frame {idx}.telemetry.mode must be a string")
    tel.setdefault("ep_invariant_ok", True)
    iv = tel.get("interventions")
    if not isinstance(iv, dict):
        iv = {"wc_zero": False, "manifold_mode": "matched", "elig_zero": False}
    else:
        iv = {
            "wc_zero": bool(iv.get("wc_zero", False)),
            "manifold_mode": str(iv.get("manifold_mode", "matched")),
            "elig_zero": bool(iv.get("elig_zero", False)),
        }
    tel["interventions"] = iv
    tel["node_count"] = int(node_count)
    tel["edge_count"] = int(edge_count)
    return tel


def normalize_frame_record(
    raw: dict[str, Any],
    idx: int = 0,
    default_organism_id: str = "d418_living_amoeba",
    source_mode: str = "replay",
) -> dict[str, Any]:
    _require(isinstance(raw, dict), f"Frame {idx} must be a JSON object")
    raw_brain = raw.get("brain") if isinstance(raw.get("brain"), dict) else None
    raw_dish = raw.get("dish") if isinstance(raw.get("dish"), dict) else None
    if raw_brain is not None:
        _validate_finite_values(raw_brain, f"Frame {idx}.brain")
    if raw_dish is not None:
        _validate_finite_values(raw_dish, f"Frame {idx}.dish")

    if "world" in raw:
        world = copy.deepcopy(raw["world"]) if isinstance(raw["world"], dict) else None
    elif raw_dish is not None:
        world = copy.deepcopy(raw_dish)
    else:
        world = None
    if world is not None:
        _validate_finite_values(world, f"Frame {idx}.world")

    raw_const = raw.get("constellations")
    if not isinstance(raw_const, dict) and raw_brain is not None:
        raw_const = raw_brain.get("constellations")
    if isinstance(raw_const, dict):
        _validate_finite_values(raw_const, f"Frame {idx}.constellations")
        raw_nids = raw_const.get("node_ids", [])
        _require(isinstance(raw_nids, list), f"Frame {idx}.constellations.node_ids must be a list")
        raw_fe = raw_const.get("flash_events", [])
        _require(isinstance(raw_fe, (list, tuple)), f"Frame {idx}.constellations.flash_events must be a list")
        constellations = {
            "active_type": str(raw_const.get("active_type", "none")),
            "node_ids": [_require_int_value(nid, f"Frame {idx}.constellations.node_ids") for nid in raw_nids],
            "intensity": _require_finite_float(raw_const.get("intensity", 0.0), f"Frame {idx}.constellations.intensity"),
            "flash_events": list(raw_fe),
        }
    else:
        constellations = {"active_type": "none", "node_ids": [], "intensity": 0.0, "flash_events": []}
    const_set = set(constellations["node_ids"])

    if isinstance(raw.get("nodes"), list):
        _validate_finite_values(raw["nodes"], f"Frame {idx}.nodes")
        total_nodes = len(raw["nodes"])
        nodes: list[dict[str, Any]] = []
        for n_idx, rn in enumerate(raw["nodes"]):
            _require(isinstance(rn, dict), f"Frame {idx} node[{n_idx}] must be a dict")
            pulses_raw = rn.get("pulses") if isinstance(rn.get("pulses"), dict) else {}
            pulses = {
                "onset": _require_finite_float(pulses_raw.get("onset", rn.get("pulse_onset", 0.0)), f"Frame {idx} node[{n_idx}].pulses.onset"),
                "wc": _require_finite_float(pulses_raw.get("wc", rn.get("pulse_wc", 0.0)), f"Frame {idx} node[{n_idx}].pulses.wc"),
                "elig": _require_finite_float(pulses_raw.get("elig", rn.get("pulse_elig", 0.0)), f"Frame {idx} node[{n_idx}].pulses.elig"),
                "rollout": _require_finite_float(pulses_raw.get("rollout", rn.get("pulse_rollout", 0.0)), f"Frame {idx} node[{n_idx}].pulses.rollout"),
                "memory": _require_finite_float(pulses_raw.get("memory", rn.get("pulse_memory", 0.0)), f"Frame {idx} node[{n_idx}].pulses.memory"),
            }
            flash_val = rn.get("flash")
            flash_clamped = _clamp01(max(pulses.values()) if flash_val is None else _require_finite_float(flash_val, f"Frame {idx} node[{n_idx}].flash"))
            if sum(abs(v) for v in pulses.values()) == 0.0 and flash_clamped > 0.0:
                pulses["memory"] = round(flash_clamped, 5)
                pulses["onset"] = round(flash_clamped * 0.5, 5)
            pos_raw = rn.get("pos3d", rn.get("pos"))
            if pos_raw is None:
                pos3d = _fibonacci_pos3d(n_idx, total_nodes)
            else:
                _require(isinstance(pos_raw, (list, tuple)), f"Frame {idx} node[{n_idx}].pos3d must be a sequence")
                pos_vals = [_require_finite_float(v, f"Frame {idx} node[{n_idx}].pos3d") for v in pos_raw]
                pos3d = [pos_vals[0], pos_vals[1], pos_vals[2]] if len(pos_vals) >= 3 else _fibonacci_pos3d(n_idx, total_nodes)
            nid = _require_int_value(rn.get("id", n_idx), f"Frame {idx} node[{n_idx}].id")
            nodes.append({
                "id": nid,
                "pos3d": pos3d,
                "phase": _require_finite_float(rn.get("phase", 0.0), f"Frame {idx} node[{n_idx}].phase"),
                "amp": _require_finite_float(rn.get("amp", 0.5), f"Frame {idx} node[{n_idx}].amp"),
                "region": str(rn.get("region", rn.get("module", "hidden"))),
                "flash": round(flash_clamped, 5),
                "pulses": pulses,
                "in_constellation": bool(rn.get("in_constellation", nid in const_set)),
            })
    elif raw_brain is not None and isinstance(raw_brain.get("oscillators"), list):
        nodes = [_node_from_oscillator(osc, const_set) for osc in raw_brain["oscillators"]]
    else:
        raise ValueError(f"Frame {idx} missing both 'nodes' and 'brain.oscillators'")

    node_elig = {int(n["id"]): float(n["pulses"]["elig"]) for n in nodes}
    if isinstance(raw.get("edges"), list):
        _validate_finite_values(raw["edges"], f"Frame {idx}.edges")
        edges = [_edge_from_brain_edge(ed, node_elig) for ed in raw["edges"]]
    elif raw_brain is not None and isinstance(raw_brain.get("edges"), list):
        edges = [_edge_from_brain_edge(ed, node_elig) for ed in raw_brain["edges"]]
    else:
        edges = []

    raw_tel = raw.get("telemetry")
    if raw_tel is None and raw_brain is not None:
        raw_tel = raw_brain.get("telemetry")
    telemetry = _default_telemetry(raw_tel, idx, len(nodes), len(edges))

    organism_id = str(raw.get("organism_id", default_organism_id))
    telemetry["source_mode"] = str(source_mode)
    telemetry["organism_id"] = organism_id

    if raw_brain is not None:
        brain = copy.deepcopy(raw_brain)
        brain["telemetry"] = dict(telemetry)
    else:
        total_nodes = len(nodes)
        brain = {
            "oscillators": [_oscillator_from_generic_node(n, k, total_nodes=total_nodes) for k, n in enumerate(nodes)],
            "edges": [
                {
                    "i": int(e["i"]),
                    "j": int(e["j"]),
                    "weight": float(e["weight"]),
                    "c4_delta": float(e["c4_delta"]),
                    "torque": float(e["torque"]),
                    "constellation_id": int(e["constellation_id"]),
                }
                for e in edges
            ],
            "constellations": copy.deepcopy(constellations),
            "telemetry": dict(telemetry),
        }

    out: dict[str, Any] = {
        "schema_version": 1,
        "organism_id": organism_id,
        "source_mode": str(source_mode),
        "nodes": nodes,
        "edges": edges,
        "constellations": constellations,
        "world": world,
        "telemetry": telemetry,
        "brain": brain,
    }
    if world is not None:
        out["dish"] = world
    elif raw_dish is not None:
        out["dish"] = copy.deepcopy(raw_dish)
    return out


class ObservatoryAdapter(abc.ABC):
    """Organism-adapter contract matching d414_resonant_amoeba_observatory."""

    organism_id: str = "d418_living_amoeba"
    source_mode: str = "live"

    @property
    @abc.abstractmethod
    def paused(self) -> bool:
        ...

    @property
    @abc.abstractmethod
    def speed(self) -> float:
        ...

    @property
    @abc.abstractmethod
    def seed(self) -> int:
        ...

    @abc.abstractmethod
    def step(self, n: int = 1) -> dict[str, Any]:
        ...

    @abc.abstractmethod
    def get_observatory_frame(self) -> dict[str, Any]:
        ...

    @abc.abstractmethod
    def apply_intervention(self, cmd: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        ...

    @abc.abstractmethod
    def reset(self, seed: int | None = None) -> dict[str, Any]:
        ...

    def get_replay_meta(self) -> dict[str, Any]:
        return {
            "active": self.source_mode == "replay",
            "index": 0,
            "total": 0,
            "path": None,
            "recording": False,
            "recorded_frames": 0,
        }

    def get_health(self) -> dict[str, Any]:
        frame = self.get_observatory_frame()
        raw_tel = frame.get("telemetry") if isinstance(frame, dict) else None
        tel = raw_tel if isinstance(raw_tel, dict) else {}
        nodes = frame.get("nodes") if isinstance(frame, dict) and isinstance(frame.get("nodes"), list) else []
        edges = frame.get("edges") if isinstance(frame, dict) and isinstance(frame.get("edges"), list) else []
        raw_mode = tel.get("mode", "think")
        raw_replay = (
            frame.get("replay")
            if isinstance(frame, dict) and isinstance(frame.get("replay"), dict)
            else self.get_replay_meta()
        )
        return {
            "status": "ok",
            "step": _coerce_int_or_default(tel.get("step", 0), 0),
            "seed": _coerce_int_or_default(tel.get("seed", self.seed), int(self.seed)),
            "mode": str(raw_mode) if raw_mode is not None else "think",
            "source_mode": str(self.source_mode),
            "paused": bool(self.paused),
            "speed": float(self.speed),
            "organism_id": str(self.organism_id),
            "node_count": len(nodes),
            "edge_count": len(edges),
            "replay": raw_replay,
        }


def resolve_recording_path(raw_path: str | Path) -> Path:
    """Resolve and confine `.jsonl`/`.ndjson` paths strictly inside `RECORDINGS_DIR`."""
    if isinstance(raw_path, Path):
        raw_str = str(raw_path)
    elif isinstance(raw_path, str):
        raw_str = raw_path
    else:
        raise ValueError("Recording path must be a string or Path")
    _require(bool(raw_str.strip()) and "\x00" not in raw_str, "Invalid empty or null-byte path")
    p = Path(raw_str).expanduser()
    candidate = p if p.is_absolute() else (RECORDINGS_DIR / p)
    resolved = candidate.resolve(strict=False)
    _require(
        resolved.is_relative_to(RECORDINGS_DIR) and resolved != RECORDINGS_DIR,
        f"Path must reside inside recordings directory ({RECORDINGS_DIR}): {raw_str}",
    )
    _require(
        resolved.suffix.lower() in {".jsonl", ".ndjson"},
        f"Recording path must have .jsonl or .ndjson suffix, got {resolved.suffix!r}",
    )
    return resolved


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _rng_from_state(state: dict[str, Any]) -> np.random.Generator:
    bg = np.random.PCG64()
    bg.state = state
    return np.random.Generator(bg)


def _pack_obj_state(
    obj_dict: dict[str, Any],
    arrays: dict[str, np.ndarray],
    prefix: str,
    *,
    skip_keys: frozenset[str] = frozenset(),
) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, val in obj_dict.items():
        if k in skip_keys:
            continue
        if isinstance(val, np.ndarray):
            arr_key = f"{prefix}__{k}"
            arrays[arr_key] = val
            out[k] = {"__type__": "ndarray", "key": arr_key}
        elif isinstance(val, np.random.Generator):
            out[k] = {"__type__": "rng", "state": val.bit_generator.state}
        elif isinstance(val, np.generic):
            out[k] = val.item()
        elif k == "_c4_edges":
            out[k] = {"__type__": "c4_edges", "items": [[int(a), int(b), int(c)] for a, b, c in val]}
        else:
            out[k] = val
    return out


def _unpack_obj_state(target: Any, state_dict: dict[str, Any], arrays: Any) -> None:
    for k, val in state_dict.items():
        if isinstance(val, dict) and "__type__" in val:
            t = val["__type__"]
            if t == "ndarray":
                setattr(target, k, np.array(arrays[val["key"]], copy=True))
            elif t == "rng":
                setattr(target, k, _rng_from_state(val["state"]))
            elif t == "c4_edges":
                setattr(target, k, [(int(a), int(b), int(c)) for a, b, c in val["items"]])
            else:
                raise ValueError(f"Unknown serialized state type: {t!r}")
        else:
            setattr(target, k, val)


def _save_session_cache(
    npz_path: Path,
    json_path: Path,
    sess: LivingAmoebaSession,
    key_hex: str,
    seed_tag: str,
) -> None:
    arrays: dict[str, np.ndarray] = {}
    amoeba = sess.amoeba
    world = sess.world
    meta = {
        "cache_format": "d418_session_npz_json_v1",
        "seed": int(sess.seed),
        "paused": bool(sess.paused),
        "speed": float(sess.speed),
        "amoeba": _pack_obj_state(
            amoeba.__dict__,
            arrays,
            "amoeba",
            skip_keys=frozenset({"cfg", "lie_sp2", "lie_so4", "_active_lie"}),
        ),
        "lie_sp2": _pack_obj_state(amoeba.lie_sp2.__dict__, arrays, "lie_sp2"),
        "lie_so4": _pack_obj_state(amoeba.lie_so4.__dict__, arrays, "lie_so4"),
        "world": _pack_obj_state(world.__dict__, arrays, "world", skip_keys=frozenset({"cfg"})),
    }
    pid = os.getpid()
    tmp_npz = npz_path.parent / f"d418_session_{seed_tag}_{key_hex}.{pid}.tmp.npz"
    tmp_json = json_path.parent / f"d418_session_{seed_tag}_{key_hex}.{pid}.tmp.json"
    np.savez(tmp_npz, **arrays)
    tmp_json.write_text(json.dumps(meta, allow_nan=False, separators=(",", ":")), encoding="utf-8")
    os.replace(tmp_npz, npz_path)
    os.replace(tmp_json, json_path)


def _load_session_cache(
    npz_path: Path,
    json_path: Path,
    expected_seed: int,
    eff_ac: D418Config,
    eff_wc: D418WorldConfig,
) -> LivingAmoebaSession:
    meta = json.loads(json_path.read_text(encoding="utf-8"), parse_constant=_reject_non_finite_json)
    _require(isinstance(meta, dict) and meta.get("cache_format") == "d418_session_npz_json_v1", "Invalid cache metadata")
    _require(int(meta["seed"]) == int(expected_seed), "Seed mismatch in session cache")
    with np.load(npz_path, allow_pickle=False) as arrays:
        lie_sp2 = object.__new__(SharedFrameLieTransportSystem)
        _unpack_obj_state(lie_sp2, meta["lie_sp2"], arrays)
        lie_so4 = object.__new__(SharedFrameLieTransportSystem)
        _unpack_obj_state(lie_so4, meta["lie_so4"], arrays)

        amoeba = object.__new__(LivingAmoebaOrganism)
        amoeba.cfg = copy.deepcopy(eff_ac)
        amoeba.lie_sp2 = lie_sp2
        amoeba.lie_so4 = lie_so4
        _unpack_obj_state(amoeba, meta["amoeba"], arrays)
        amoeba._active_lie = amoeba._select_lie_system(str(amoeba._interventions["manifold_mode"]))

        world = object.__new__(LivingPetriDishWorld)
        world.cfg = copy.deepcopy(eff_wc)
        _unpack_obj_state(world, meta["world"], arrays)

    sess = object.__new__(LivingAmoebaSession)
    sess.seed = int(meta["seed"])
    sess.amoeba_cfg = copy.deepcopy(eff_ac)
    sess.world_cfg = copy.deepcopy(eff_wc)
    sess.paused = bool(meta["paused"])
    sess.speed = float(meta["speed"])
    sess.amoeba = amoeba
    sess.world = world
    return sess


def _load_or_build_session(
    seed: int,
    amoeba_cfg: D418Config | None,
    world_cfg: D418WorldConfig | None,
) -> LivingAmoebaSession:
    eff_ac = copy.deepcopy(amoeba_cfg) if amoeba_cfg is not None else D418Config()
    eff_wc = copy.deepcopy(world_cfg) if world_cfg is not None else D418WorldConfig()
    cache_dir = _STUDY_DIR / ".numba_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    key_obj = {
        "seed": int(seed),
        "amoeba_cfg": dataclasses.asdict(eff_ac),
        "world_cfg": dataclasses.asdict(eff_wc),
        "engine_sha256": _file_sha256(_STUDY_DIR / "d418_engine.py"),
        "world_sha256": _file_sha256(_STUDY_DIR / "d418_world.py"),
    }
    key_hex = hashlib.sha256(json.dumps(key_obj, sort_keys=True, allow_nan=False).encode("utf-8")).hexdigest()[:16]
    seed_str = str(int(seed))
    seed_tag = seed_str if len(seed_str) <= 32 else f"h{hashlib.sha256(seed_str.encode('utf-8')).hexdigest()[:16]}"
    npz_path = cache_dir / f"d418_session_{seed_tag}_{key_hex}.npz"
    json_path = cache_dir / f"d418_session_{seed_tag}_{key_hex}.json"
    lock_path = cache_dir / f"d418_session_{seed_tag}_{key_hex}.lock"

    with lock_path.open("a+", encoding="utf-8") as lock_fh:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
        try:
            if npz_path.is_file() and json_path.is_file():
                try:
                    return _load_session_cache(npz_path, json_path, int(seed), eff_ac, eff_wc)
                except Exception as exc:
                    _LOGGER.warning("Rebuilding d418 session cache %s after load failure: %s", json_path.name, exc)
            sess = LivingAmoebaSession(seed=int(seed), amoeba_cfg=amoeba_cfg, world_cfg=world_cfg)
            _save_session_cache(npz_path, json_path, sess, key_hex=key_hex, seed_tag=seed_tag)
            return sess
        finally:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)


class D418ObservatoryAdapter(ObservatoryAdapter):
    """
    Live adapter wrapping Stage 4 `LivingAmoebaSession`.
    Emits exact generic `d414` Observatory frame schema (`schema_version=1`, `nodes[144]`,
    `edges[]`, `constellations{}`, `world{}`, `telemetry{}`) plus `dish`/`brain` keys,
    exposing live tabula-rasa online `±β` EP plasticity, learned bank valences, and
    homeostasis metrics cleanly inside the existing `d414` 3D Observatory UI.

    Design note: `set_manifold_mode` keeps `world.cfg.manifold_mode == "matched"` and
    switches only the organism's internal `Sp(2)` vs `SO(4)` Lie transport (matching
    `d414_resonant_amoeba_observatory`'s `D414ObservatoryAdapter`), whereas calling
    `LivingAmoebaSession.apply_command` directly also toggles `world.set_manifold_mode`.
    """

    organism_id = "d418_living_amoeba"
    source_mode = "live"

    def __init__(
        self,
        seed: int = 41811,
        amoeba_cfg: D418Config | None = None,
        world_cfg: D418WorldConfig | None = None,
    ) -> None:
        _require(
            _is_non_bool_int(seed) and 0 <= int(seed) <= MAX_SEED,
            f"seed must be int in [0, {MAX_SEED}], got {seed!r}",
        )
        self._initial_seed = int(seed)
        self.session = _load_or_build_session(int(seed), amoeba_cfg=amoeba_cfg, world_cfg=world_cfg)
        self.session.world.cfg.manifold_mode = "matched"
        self._pristine_lock = threading.Lock()
        self._pristine_amoebas: OrderedDict[int, LivingAmoebaOrganism] = OrderedDict()
        self._cache_pristine_amoeba(int(seed), self.session.amoeba)

    def _cache_pristine_amoeba(self, seed: int, amoeba: LivingAmoebaOrganism) -> None:
        key = int(seed)
        with self._pristine_lock:
            if key in self._pristine_amoebas:
                self._pristine_amoebas.move_to_end(key)
            else:
                self._pristine_amoebas[key] = copy.deepcopy(amoeba)
                while len(self._pristine_amoebas) > _MAX_PRISTINE_CACHE:
                    self._pristine_amoebas.popitem(last=False)

    @property
    def paused(self) -> bool:
        return bool(self.session.paused)

    @property
    def speed(self) -> float:
        return float(self.session.speed)

    @property
    def seed(self) -> int:
        return int(self.session.seed)

    def _compute_holonomy_mismatch_rad(self) -> float:
        amoeba = self.session.amoeba
        if str(amoeba._interventions.get("manifold_mode", "matched")) != "wrong":
            return 0.0
        sector_id = int(self.session.world.current_sector_id()) % 32
        lie_matched = amoeba._select_lie_system("matched")
        lie_wrong = amoeba._select_lie_system("wrong")

        def _probs_32(lie_sys: SharedFrameLieTransportSystem, x_flat: np.ndarray) -> np.ndarray:
            u_flat = lie_sys.U.reshape(lie_sys.n_symbols, 16)
            logits = float(lie_sys.tau) * (u_flat @ x_flat)
            logits -= float(np.max(logits))
            p32 = np.exp(logits)
            p32 /= float(np.sum(p32))
            return p32

        best_r = int(np.argmin(amoeba._plan_energies))
        alpha_0 = np.asarray(amoeba._alpha_plan[best_r, 0], dtype=np.float64)
        a_sum = float(np.sum(alpha_0))
        n_gen = len(amoeba.generators)
        weights = (alpha_0 / a_sum) if a_sum > 1e-12 else np.full(n_gen, 1.0 / float(max(n_gen, 1)))
        m_sp_all = lie_matched.materialize_R_real(lie_matched.R[amoeba.generators])
        m_wr_all = lie_wrong.materialize_R_real(lie_wrong.R[amoeba.generators])
        u_sp_s = lie_matched.U[sector_id]
        u_wr_s = lie_wrong.U[sector_id]

        weighted_angle = 0.0
        for k in range(n_gen):
            x_sp = np.einsum("cij,cj->ci", m_sp_all[k], u_sp_s).reshape(16)
            x_wr = np.einsum("cij,cj->ci", m_wr_all[k], u_wr_s).reshape(16)
            p_sp = _probs_32(lie_matched, x_sp)
            p_wr = _probs_32(lie_wrong, x_wr)
            bc = min(1.0, max(0.0, float(np.sum(np.sqrt(p_sp * p_wr)))))
            weighted_angle += float(weights[k]) * (2.0 * float(math.acos(bc)))
        return float(weighted_angle)

    def _step_once(self) -> None:
        self.session.world.cfg.manifold_mode = "matched"
        obs = self.session.world.observe()
        obs["manifold_mode"] = str(self.session.amoeba._interventions["manifold_mode"])
        dec = self.session.amoeba.step(obs)
        cons = self.session.world.apply_action(dec)
        self.session.amoeba.observe_consequence(cons)

    def _format_session_snapshot(self, snap: dict[str, Any]) -> dict[str, Any]:
        dish = snap["dish"]
        brain = snap["brain"]
        raw_tel = snap["telemetry"]
        constellations = brain["constellations"]
        const_set = set(int(nid) for nid in constellations.get("node_ids", []))
        nodes = [_node_from_oscillator(osc, const_set) for osc in brain["oscillators"]]
        node_elig = {int(n["id"]): float(n["pulses"]["elig"]) for n in nodes}
        edges = [_edge_from_brain_edge(ed, node_elig) for ed in brain["edges"]]

        mismatch_rad = round(self._compute_holonomy_mismatch_rad(), 5)
        telemetry = dict(raw_tel)
        telemetry["holonomy_mismatch_rad"] = mismatch_rad
        telemetry["node_count"] = len(nodes)
        telemetry["edge_count"] = len(edges)
        telemetry["source_mode"] = self.source_mode
        telemetry["organism_id"] = self.organism_id
        if isinstance(brain.get("telemetry"), dict):
            brain["telemetry"]["holonomy_mismatch_rad"] = mismatch_rad

        replay_meta = self.get_replay_meta()
        return {
            "schema_version": 1,
            "organism_id": self.organism_id,
            "source_mode": self.source_mode,
            "nodes": nodes,
            "edges": edges,
            "constellations": constellations,
            "world": dish,
            "telemetry": telemetry,
            "replay": replay_meta,
            "dish": dish,
            "brain": brain,
        }

    def step(self, n: int = 1) -> dict[str, Any]:
        _require(_is_non_bool_int(n) and 1 <= int(n) <= 1000, f"step(n) requires int in [1, 1000], got {n!r}")
        for _ in range(int(n)):
            self._step_once()
        return self._format_session_snapshot(self.session.snapshot())

    def get_observatory_frame(self) -> dict[str, Any]:
        return self._format_session_snapshot(self.session.snapshot())

    def _validate_and_build_command(self, cmd: str, payload: dict[str, Any]) -> dict[str, Any]:
        _require(isinstance(cmd, str) and len(cmd) > 0, "cmd must be non-empty string")
        if cmd == "move_goal":
            _require("x" in payload and "y" in payload, "move_goal requires 'x' and 'y'")
            _require(_is_finite_number(payload["x"]) and _is_finite_number(payload["y"]), "move_goal coordinates must be finite numbers")
            return {"cmd": "move_goal", "x": float(payload["x"]), "y": float(payload["y"])}
        if cmd == "flip_entity":
            eid = payload.get("id", None)
            if eid is not None:
                _require(_is_non_bool_int(eid), f"flip_entity 'id' must be int or null, got {eid!r}")
                valid_ids = {int(e["id"]) for e in self.session.world.entities if e["channel"] in ("green", "red")}
                _require(int(eid) in valid_ids, f"flip_entity 'id' {eid} is not a flippable green/red entity")
            return {"cmd": "flip_entity", "id": None if eid is None else int(eid)}
        if cmd == "flip_all_green_red":
            return {"cmd": "flip_all_green_red"}
        if cmd == "drop_distractor":
            px = payload.get("x", None)
            py = payload.get("y", None)
            if px is None and py is None:
                return {"cmd": "drop_distractor", "x": None, "y": None}
            _require(_is_finite_number(px) and _is_finite_number(py), "drop_distractor requires both 'x' and 'y' finite or both null")
            return {"cmd": "drop_distractor", "x": float(px), "y": float(py)}
        if cmd == "set_wc_ablation":
            _require("enabled" in payload and isinstance(payload["enabled"], bool), "set_wc_ablation requires boolean 'enabled'")
            return {"cmd": "set_wc_ablation", "enabled": bool(payload["enabled"])}
        if cmd == "set_elig_ablation":
            _require("enabled" in payload and isinstance(payload["enabled"], bool), "set_elig_ablation requires boolean 'enabled'")
            return {"cmd": "set_elig_ablation", "enabled": bool(payload["enabled"])}
        if cmd == "set_manifold_mode":
            _require("mode" in payload and payload["mode"] in ("matched", "wrong"), "set_manifold_mode requires mode in {'matched', 'wrong'}")
            return {"cmd": "set_manifold_mode", "mode": str(payload["mode"])}
        if cmd == "pause":
            return {"cmd": "pause"}
        if cmd == "resume":
            return {"cmd": "resume"}
        if cmd == "step":
            raw_n = payload.get("n", 1)
            _require(_is_non_bool_int(raw_n) and 1 <= int(raw_n) <= 1000, f"step 'n' must be int in [1, 1000], got {raw_n!r}")
            return {"cmd": "step", "n": int(raw_n)}
        if cmd == "set_speed":
            _require("speed" in payload and _is_finite_number(payload["speed"]), "set_speed requires finite numeric 'speed'")
            sp = float(payload["speed"])
            _require(0.1 <= sp <= 8.0, f"speed out of range [0.1, 8.0]: {sp}")
            return {"cmd": "set_speed", "speed": sp}
        if cmd == "reset":
            new_seed = payload.get("seed", None)
            if new_seed is not None:
                _require(
                    _is_non_bool_int(new_seed) and 0 <= int(new_seed) <= MAX_SEED,
                    f"reset 'seed' must be int in [0, {MAX_SEED}] or null, got {new_seed!r}",
                )
                return {"cmd": "reset", "seed": int(new_seed)}
            return {"cmd": "reset", "seed": None}
        raise ValueError(f"Unknown command: {cmd!r}")

    def prepare_intervention(self, cmd: str, payload: dict[str, Any] | None = None) -> None:
        if cmd != "reset":
            return
        body = dict(payload) if isinstance(payload, dict) else {}
        validated = self._validate_and_build_command(cmd, body)
        new_seed = validated.get("seed", None)
        target_seed = int(new_seed) if new_seed is not None else int(self.session.seed)
        with self._pristine_lock:
            hit = target_seed in self._pristine_amoebas
            if hit:
                self._pristine_amoebas.move_to_end(target_seed)
        if not hit:
            fresh_sess = _load_or_build_session(target_seed, amoeba_cfg=self.session.amoeba_cfg, world_cfg=self.session.world_cfg)
            self._cache_pristine_amoeba(target_seed, fresh_sess.amoeba)

    def apply_intervention(self, cmd: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        body = dict(payload) if isinstance(payload, dict) else {}
        validated = self._validate_and_build_command(cmd, body)
        if validated["cmd"] == "step":
            return self.step(int(validated["n"]))
        if validated["cmd"] == "set_manifold_mode":
            self.session.world.cfg.manifold_mode = "matched"
            self.session.amoeba.intervene("manifold_mode", validated["mode"])
            return self.get_observatory_frame()
        if validated["cmd"] == "reset":
            new_seed = validated.get("seed", None)
            target_seed = int(new_seed) if new_seed is not None else int(self.session.seed)
            with self._pristine_lock:
                cached = self._pristine_amoebas.get(target_seed)
                if cached is not None:
                    self._pristine_amoebas.move_to_end(target_seed)
                    amoeba_copy = copy.deepcopy(cached)
                else:
                    amoeba_copy = None
            if amoeba_copy is None:
                fresh_sess = _load_or_build_session(target_seed, amoeba_cfg=self.session.amoeba_cfg, world_cfg=self.session.world_cfg)
                self._cache_pristine_amoeba(target_seed, fresh_sess.amoeba)
                amoeba_copy = copy.deepcopy(fresh_sess.amoeba)
            self.session.seed = target_seed
            self.session.world.cfg.manifold_mode = "matched"
            self.session.amoeba = amoeba_copy
            self.session.world.reset(target_seed)
            return self.get_observatory_frame()
        snap = self.session.apply_command(validated)
        return self._format_session_snapshot(snap)

    def reset(self, seed: int | None = None) -> dict[str, Any]:
        return self.apply_intervention("reset", {"seed": seed})


class JsonlReplayAdapter(ObservatoryAdapter):
    source_mode = "replay"

    def __init__(self, frames: list[dict[str, Any]], path_label: str | None = None) -> None:
        _require(isinstance(frames, list) and len(frames) > 0, "Replay requires at least 1 frame")
        self.frames: list[dict[str, Any]] = [
            normalize_frame_record(raw, idx=i, source_mode="replay") for i, raw in enumerate(frames)
        ]
        self.path_label = str(path_label) if path_label else None
        self.organism_id = str(self.frames[0].get("organism_id", "d418_living_amoeba"))
        self.index = 0
        self._paused = False
        self._speed = 1.0
        self._seed = _coerce_int_or_default(self.frames[0]["telemetry"].get("seed", 0), 0)

    @classmethod
    def from_frames(cls, frames: list[dict[str, Any]], path_label: str | None = None) -> JsonlReplayAdapter:
        return cls(frames=frames, path_label=path_label)

    @classmethod
    def from_jsonl_text(cls, text: str, path_label: str | None = None) -> JsonlReplayAdapter:
        _require(isinstance(text, str) and len(text.strip()) > 0, "JSONL replay text is empty")
        parsed: list[dict[str, Any]] = []
        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                obj = json.loads(stripped, parse_constant=_reject_non_finite_json)
            except (json.JSONDecodeError, ValueError) as exc:
                raise ValueError(f"Invalid JSON on line {lineno}: {exc}") from exc
            _require(isinstance(obj, dict), f"JSONL line {lineno} must be an object")
            parsed.append(obj)
        return cls(frames=parsed, path_label=path_label)

    @classmethod
    def from_jsonl_path(cls, path: str | Path) -> JsonlReplayAdapter:
        p = Path(path).expanduser()
        _require(p.is_file(), f"Replay JSONL file not found: {p}")
        return cls.from_jsonl_text(text=p.read_text(encoding="utf-8"), path_label=str(p))

    @property
    def paused(self) -> bool:
        return bool(self._paused)

    @property
    def speed(self) -> float:
        return float(self._speed)

    @property
    def seed(self) -> int:
        return int(self._seed)

    def get_replay_meta(self) -> dict[str, Any]:
        return {
            "active": True,
            "index": int(self.index),
            "total": len(self.frames),
            "path": self.path_label,
            "recording": False,
            "recorded_frames": 0,
        }

    def step(self, n: int = 1) -> dict[str, Any]:
        _require(_is_non_bool_int(n) and 1 <= int(n) <= 1000, f"step(n) requires int in [1, 1000], got {n!r}")
        if self.index < len(self.frames) - 1:
            self.index = min(len(self.frames) - 1, self.index + int(n))
        else:
            self._paused = True
        return self.get_observatory_frame()

    def get_observatory_frame(self) -> dict[str, Any]:
        base = copy.deepcopy(self.frames[self.index])
        replay_meta = self.get_replay_meta()
        base["source_mode"] = "replay"
        base["replay"] = replay_meta
        tel = base["telemetry"]
        tel["paused"] = bool(self._paused)
        tel["speed"] = float(self._speed)
        tel["source_mode"] = "replay"
        tel["replay"] = replay_meta
        if isinstance(base.get("brain"), dict) and isinstance(base["brain"].get("telemetry"), dict):
            base["brain"]["telemetry"]["paused"] = bool(self._paused)
            base["brain"]["telemetry"]["speed"] = float(self._speed)
            base["brain"]["telemetry"]["source_mode"] = "replay"
        return base

    def apply_intervention(self, cmd: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        body = dict(payload) if isinstance(payload, dict) else {}
        if cmd == "pause":
            self._paused = True
            return self.get_observatory_frame()
        if cmd == "resume":
            if self.index >= len(self.frames) - 1:
                self.index = 0
            self._paused = False
            return self.get_observatory_frame()
        if cmd == "step":
            raw_n = body.get("n", 1)
            _require(_is_non_bool_int(raw_n) and 1 <= int(raw_n) <= 1000, f"step 'n' must be int in [1, 1000], got {raw_n!r}")
            self.index = min(len(self.frames) - 1, self.index + int(raw_n))
            return self.get_observatory_frame()
        if cmd == "set_speed":
            _require("speed" in body and _is_finite_number(body["speed"]), "set_speed requires finite numeric 'speed'")
            sp = float(body["speed"])
            _require(0.1 <= sp <= 8.0, f"speed out of range [0.1, 8.0]: {sp}")
            self._speed = sp
            return self.get_observatory_frame()
        if cmd == "scrub":
            _require("index" in body and _is_non_bool_int(body["index"]), "scrub requires integer 'index'")
            idx = int(body["index"])
            _require(0 <= idx < len(self.frames), f"scrub index out of bounds [0, {len(self.frames) - 1}]: {idx}")
            self.index = idx
            return self.get_observatory_frame()
        if cmd == "reset":
            new_seed = body.get("seed", None)
            if new_seed is not None:
                seed_val = _require_int_value(new_seed, "reset 'seed'")
                _require(seed_val >= 0, f"reset 'seed' must be non-negative int or null, got {new_seed!r}")
            self.index = 0
            return self.get_observatory_frame()
        if cmd in (
            "move_goal",
            "flip_entity",
            "flip_all_green_red",
            "drop_distractor",
            "set_wc_ablation",
            "set_manifold_mode",
            "set_elig_ablation",
        ):
            raise ValueError("Live physics interventions are disabled in replay mode; exit_replay first")
        raise ValueError(f"Unknown command: {cmd!r}")

    def reset(self, seed: int | None = None) -> dict[str, Any]:
        return self.apply_intervention("reset", {"seed": seed})


class TrajectoryRecorder:
    def __init__(self, maxlen: int = 600, out_path: str | Path | None = None) -> None:
        _require(_is_non_bool_int(maxlen) and int(maxlen) >= 1, "maxlen must be int >= 1")
        self.buffer: deque[dict[str, Any]] = deque(maxlen=int(maxlen))
        self.out_path: Path | None = None
        self.recording: bool = False
        self.last_disk_error: str | None = None
        if out_path is not None:
            if isinstance(out_path, str):
                _require(bool(out_path.strip()), "out_path must be a non-empty string or null")
            candidate = Path(out_path).expanduser()
            if candidate.is_dir():
                raise IsADirectoryError(f"Recording path is a directory: {candidate}")
            candidate.parent.mkdir(parents=True, exist_ok=True)
            with candidate.open("a", encoding="utf-8"):
                pass
            self.out_path = candidate
            self.recording = True

    @staticmethod
    def compact_record(frame: dict[str, Any]) -> dict[str, Any]:
        return {
            "schema_version": int(frame.get("schema_version", 1)),
            "organism_id": str(frame.get("organism_id", "d418_living_amoeba")),
            "nodes": copy.deepcopy(frame["nodes"]),
            "edges": copy.deepcopy(frame["edges"]),
            "constellations": copy.deepcopy(frame["constellations"]),
            "world": copy.deepcopy(frame.get("world")),
            "telemetry": copy.deepcopy(frame["telemetry"]),
        }

    def record_frame(self, frame: dict[str, Any]) -> None:
        if not self.recording:
            return
        compact = self.compact_record(frame)
        self.buffer.append(compact)
        if self.out_path is not None:
            line = json.dumps(compact, separators=(",", ":"), allow_nan=False) + "\n"
            try:
                with self.out_path.open("a", encoding="utf-8") as fh:
                    fh.write(line)
            except OSError as exc:
                _LOGGER.warning("TrajectoryRecorder disk write failed for %s: %s", self.out_path, exc)
                self.last_disk_error = str(exc)
                self.out_path = None

    def start(self, out_path: str | Path | None = None) -> None:
        if out_path is not None:
            if isinstance(out_path, str):
                _require(bool(out_path.strip()), "out_path must be a non-empty string or null")
            candidate = Path(out_path).expanduser()
        else:
            candidate = self.out_path
        if candidate is not None:
            if candidate.is_dir():
                raise IsADirectoryError(f"Recording path is a directory: {candidate}")
            candidate.parent.mkdir(parents=True, exist_ok=True)
            with candidate.open("a", encoding="utf-8"):
                pass
        self.out_path = candidate
        self.last_disk_error = None
        self.recording = True

    def stop(self) -> None:
        self.recording = False

    def clear(self) -> None:
        self.buffer.clear()

    def to_jsonl_text(self) -> str:
        return "\n".join(json.dumps(rec, separators=(",", ":"), allow_nan=False) for rec in self.buffer) + ("\n" if self.buffer else "")

    def status(self) -> dict[str, Any]:
        return {
            "recording": bool(self.recording),
            "recorded_frames": len(self.buffer),
            "out_path": str(self.out_path) if self.out_path is not None else None,
        }


def build_sample_trajectory(seed: int = 41811, steps: int = 40) -> list[dict[str, Any]]:
    _require(_is_non_bool_int(seed) and 0 <= int(seed) <= MAX_SEED, f"seed must be int in [0, {MAX_SEED}], got {seed!r}")
    _require(_is_non_bool_int(steps) and 1 <= int(steps) <= 500, f"steps must be int in [1, 500], got {steps!r}")
    tmp_adapter = D418ObservatoryAdapter(seed=int(seed))
    records: list[dict[str, Any]] = [TrajectoryRecorder.compact_record(tmp_adapter.get_observatory_frame())]
    mid = max(2, int(steps) // 2)
    for k in range(int(steps)):
        if k == mid:
            tmp_adapter.apply_intervention("move_goal", {"x": -0.62, "y": 0.54})
        frame = tmp_adapter.step(1)
        records.append(TrajectoryRecorder.compact_record(frame))
    return records


def generate_learning_replay(
    out_path: Path | str | None = None,
    *,
    seed: int = 41816,
    n_frames: int = 120,
    stride: int = 8,
) -> dict[str, Any]:
    """
    Generate an illustrative 120-frame Stage 4 developmental replay (.jsonl) on
    post-unblinding demonstration seed `41816` (stride=8 ticks, total 952 ticks):
      - Frame 0 (t=0): Strict tabula rasa newborn (body_c_drift == 0.0, learned_valences == [0,0,0,0])
      - Frames 1..49 (t=8..392): Live online +/-beta Boltzmann EP acquisition
      - Frame 50 (move_goal applied at t=392, stepped to t=400): Live `move_goal` teleport + pursuit
      - Frame 65 (flip_all_green_red applied at t=512, stepped to t=520): Mid-life global Green<->Red flip
      - Frames 66..119 (t=528..952): Online unlearning & valence inversion under homeostasis
    """
    _require(_is_non_bool_int(n_frames) and n_frames >= 80, f"n_frames must be >= 80, got {n_frames}")
    _require(_is_non_bool_int(stride) and stride >= 1, f"stride must be >= 1, got {stride}")
    target = Path(out_path) if out_path is not None else (_STUDY_DIR / "artifacts" / "d418_learning_replay.jsonl")
    target.parent.mkdir(parents=True, exist_ok=True)

    adapter = D418ObservatoryAdapter(seed=int(seed))
    frames: list[dict[str, Any]] = [TrajectoryRecorder.compact_record(adapter.get_observatory_frame())]
    move_goal_frame = 50
    flip_frame = 65
    for f_idx in range(1, int(n_frames)):
        if f_idx == move_goal_frame:
            adapter.apply_intervention("move_goal", {"x": -0.60, "y": 0.55})
        elif f_idx == flip_frame:
            adapter.apply_intervention("flip_all_green_red", {})
        frame = adapter.step(int(stride))
        frames.append(TrajectoryRecorder.compact_record(frame))

    text = "\n".join(json.dumps(rec, separators=(",", ":"), allow_nan=False) for rec in frames) + "\n"
    target.write_text(text, encoding="utf-8")

    return {
        "replay_path": str(target),
        "seed": int(seed),
        "n_frames": len(frames),
        "stride_ticks": int(stride),
        "total_sim_ticks": int(frames[-1]["telemetry"]["step"]),
        "frame0_body_c_drift": float(frames[0]["telemetry"]["body_c_drift"]),
        "frame0_valences": list(frames[0]["telemetry"]["learned_valences"]),
        "pre_flip_frame": flip_frame - 1,
        "pre_flip_valences": list(frames[flip_frame - 1]["telemetry"]["learned_valences"]),
        "final_body_c_drift": float(frames[-1]["telemetry"]["body_c_drift"]),
        "final_valences": list(frames[-1]["telemetry"]["learned_valences"]),
        "final_energy": float(frames[-1]["telemetry"]["energy"]),
        "final_body_c_norm": float(frames[-1]["telemetry"]["body_c_norm"]),
    }
