#!/usr/bin/env python3
"""Exact SEMANTIC EAR -> BODY -> MOUTH v1.4 instrument.

The default mode is a machinery-only smoke test.  Calibration and verdict modes
are deliberately locked behind committed lifecycle evidence.  This file does
not use Torch, autograd, JIT compilation, worker pools, or a GPU.  Its physical
reverse pass is the analytic sparse NumPy recurrence frozen in
``docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md``.

Scientific scope is intentionally small: a finite, synthetic, simultaneous
three-symbol, one-action sensorimotor vehicle.  A PASS is not a language,
agency, autonomy, consciousness, scaling, or complete-mind result.
"""

from __future__ import annotations

# The script is its own launcher.  These values are set before NumPy import.
import os as _os

THREAD_ENV = (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMEXPR_NUM_THREADS",
)
for _thread_name in THREAD_ENV:
    _os.environ[_thread_name] = "1"

import argparse
import contextlib
import copy
import hashlib
import io
import itertools
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from importlib.metadata import version as distribution_version
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, MutableMapping, Sequence

import jsonschema
import numpy as np

NP_SETERR_PRIOR = np.seterr(all="raise")
NP_SETERR_CURRENT = np.geterr()
JSONSCHEMA_VERSION = distribution_version("jsonschema")


# ---------------------------------------------------------------------------
# Frozen identities and constants
# ---------------------------------------------------------------------------

SCHEMA_VERSION = "semantic-ear-mouth-v1.4-artifact-1"
PACKET_ID = "LM-SEMANTIC-EAR-MOUTH"
PREREG_SHA256 = "c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109"
PREREG_BYTES = 83_175
FIXTURE_SHA256 = "052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4"
FIXTURE_BYTES = 79_520
PERM23_SHA256 = "5c2322484458ecd1d7c408a762b225dc81940767266b3ad681769e2ce0331969"
IO_SHA256 = "341aacac661ccb210720bedaa9ead5d668fe5ea41a73532fc147c71e34040df1"
IO_BYTES = 1 << 24
IO_CHUNK_BYTES = 1 << 20
CHECKPOINT_MAX_BYTES = 1 << 24
RAW_ARTIFACT_MAX_BYTES = 1 << 32
CAL_BUDGET_NS = 90 * 60 * 10**9
VERDICT_BUDGET_NS = 180 * 60 * 10**9

CALIBRATION_SEEDS = (4101, 4102, 4103)
VERDICT_SEEDS = tuple(range(5101, 5111))
MUTATION_SEED = 990099
K_VALUES = (0.30, 0.90, 1.50)
DEPTH_VALUES = (48, 96)
BETA_VALUES = (0.05,)
LR_VALUES = (0.01, 0.03)
PHYSICS_CANDIDATES = tuple(itertools.product(K_VALUES, DEPTH_VALUES, BETA_VALUES, LR_VALUES))
BASELINE_LRS = (1e-4, 3e-4, 1e-3)
BASELINE_WEIGHT_DECAYS = (0.0, 1e-4)
BASELINE_US = (0, 1)
BASELINE_CANDIDATES = tuple(itertools.product(BASELINE_LRS, BASELINE_WEIGHT_DECAYS, BASELINE_US))
BASELINE_FAMILIES = ("DIRECT", "MLP", "LINEAR-BYPASS", "BILINEAR")
EAR_PARENTS = ("LEARNED", "M1", "HASH", "UNTRAINED")
PHYSICAL_PARENTS = (*EAR_PARENTS, "LABEL-SHUFFLE")

DELTA_ACTION = np.float64(0.05)
DELTA_FLIP = np.float64(0.05)
DELTA_GEOMETRY = np.float64(0.10)
USEFUL_ACTION = np.float64(0.80)
USEFUL_FLIP = np.float64(0.75)
USEFUL_GEOMETRY = np.float64(0.15)
NONINFERIOR_M1 = np.float64(0.03)
M1_TOL = np.float64(1e-12)
SETTLE_ENERGY_TOL = np.float64(1e-10)
LITERAL_ZERO_TOL = np.float64(1e-10)
SELECT_MEDIAN_MAX = np.float64(0.002)
SELECT_P99_MAX = np.float64(0.01)
G0B_LINEAR_LO = np.float64(0.47)
G0B_LINEAR_HI = np.float64(0.53)
G0B_NONLINEAR_ACTION = np.float64(0.95)
G0B_NONLINEAR_FLIP = np.float64(0.90)
G0B_POSITIVE_GEOMETRY = np.float64(0.50)
G0B_NULL_GEOMETRY = np.float64(0.05)
G1_MEAN_ACTION = np.float64(0.90)
G1_MIN_ACTION = np.float64(0.85)
G1_MEAN_FLIP = np.float64(0.85)
G2_REFERENCE_NORM = np.float64(1e-6)
G2_BPTT_FD_COSINE = np.float64(0.99999)
G2_BPTT_FD_RELATIVE = np.float64(1e-4)
G2_BPTT_FD_SIGN = np.float64(0.99)
G2_EP_COSINE = np.float64(0.95)
G2_EP_RELATIVE = np.float64(0.25)
G2_EP_SIGN = np.float64(0.90)
FD_H = np.float64(1e-4)
SIGN_MASK_COUNT = 1024
SIGN_PERCENT_SCALE = 100
SEED_COUNT_GATE = 9

N_BODY = 22
N_TOTAL = 24
E_SITES = np.arange(0, 6, dtype=np.int64)
W_SITES = np.arange(6, 10, dtype=np.int64)
H_SITES = np.arange(10, 18, dtype=np.int64)
R_SITES = np.arange(18, 22, dtype=np.int64)
M_SITES = np.arange(22, 24, dtype=np.int64)
GEOMETRY_SITES = np.arange(10, 22, dtype=np.int64)

TOKEN_NAMES = tuple(
    [f"A{i}" for i in range(4)]
    + [f"T{i}" for i in range(4)]
    + [f"V{i}" for i in range(4)]
    + [f"S{i}" for i in range(4)]
)
TOKEN_INDEX = {name: i for i, name in enumerate(TOKEN_NAMES)}
SPLIT_RESIDUES = {"TRAIN": (0, 1, 2, 3), "SELECT": (4, 5), "VERDICT": (6, 7)}
SPLIT_IDS = {"SELECT": 1, "VERDICT": 2}
PARENT_IDS = {"LEARNED": 0, "M1": 1, "HASH": 2, "UNTRAINED": 3}
WORLD_FIELD = np.ascontiguousarray(
    np.array([[1.0, -1.0, -1.0, 1.0], [-1.0, 1.0, 1.0, -1.0]], dtype="<f8")
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PREREG_PATH = REPO_ROOT / "docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md"
FIXTURE_PATH = REPO_ROOT / "docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json"
RIG_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth.py"
SCHEMA_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth.schema.json"
REQUIREMENTS_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth.requirements.txt"
CONFIG_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth_config.json"
ADJUDICATOR_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth_adjudicator.py"
CALIBRATION_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth_calibration.json"
RESULTS_PATH = REPO_ROOT / "experiments/ep_kuramoto/semantic_ear_mouth_results.json"
PACKET_PATH = REPO_ROOT / "program/packets/LM-SEMANTIC-EAR-MOUTH.json"

FROZEN_BLOB_PATHS = {
    "prereg": PREREG_PATH,
    "fixture": FIXTURE_PATH,
    "rig": RIG_PATH,
    "schema": SCHEMA_PATH,
    "requirements": REQUIREMENTS_PATH,
    "config": CONFIG_PATH,
    "adjudicator": ADJUDICATOR_PATH,
}


class RigInvalid(RuntimeError):
    """Fail-closed instrument error carrying the first scientific token."""

    def __init__(self, token: str, message: str, *, receipt: Mapping[str, Any] | None = None):
        super().__init__(message)
        self.token = token
        self.message = message
        self.receipt = None if receipt is None else dict(receipt)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def array_le(value: Any, dtype: str) -> np.ndarray:
    return np.ascontiguousarray(value, dtype=dtype)


def array_sha256(value: Any, dtype: str) -> str:
    return sha256_bytes(array_le(value, dtype).tobytes(order="C"))


def _normalize_json(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return [_normalize_json(x) for x in value.tolist()]
    if isinstance(value, np.generic):
        return _normalize_json(value.item())
    if isinstance(value, Mapping):
        return {str(k): _normalize_json(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_normalize_json(v) for v in value]
    if isinstance(value, set):
        raise TypeError("sets are forbidden in canonical JSON")
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("NaN/inf forbidden in canonical JSON")
        return 0.0 if value == 0.0 else value
    if isinstance(value, (str, int, bool)) or value is None:
        return value
    raise TypeError(f"unsupported canonical JSON type: {type(value)!r}")


def canonical_json_bytes(value: Any) -> bytes:
    normalized = _normalize_json(value)
    text = json.dumps(
        normalized,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        allow_nan=False,
    ) + "\n"
    return text.encode("utf-8")


def load_canonical_json(path: Path) -> Any:
    raw = path.read_bytes()
    value = json.loads(raw)
    if canonical_json_bytes(value) != raw:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"non-canonical JSON: {path}")
    return value


def durable_canonical_write(path: Path, value: Any) -> None:
    data = canonical_json_bytes(value)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        with tmp.open("xb") as handle:
            view = memoryview(data)
            written = 0
            while written < len(data):
                count = handle.write(view[written:])
                if count is None or count <= 0:
                    raise OSError("short canonical artifact write")
                written += count
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
        dirfd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(dirfd)
        finally:
            os.close(dirfd)
    finally:
        if tmp.exists():
            tmp.unlink()


def run_git(*args: str, check: bool = True) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and proc.returncode != 0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"git {' '.join(args)}: {proc.stderr.strip()}")
    return proc.stdout.strip()


def git_blob(path: Path, revision: str = "HEAD") -> str | None:
    rel = path.relative_to(REPO_ROOT).as_posix()
    out = run_git("rev-parse", f"{revision}:{rel}", check=False)
    return out if len(out) == 40 else None


def git_file_bytes(revision: str, relative_path: str) -> bytes:
    proc = subprocess.run(
        ["git", "show", f"{revision}:{relative_path}"],
        cwd=REPO_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode != 0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"missing Git blob {revision}:{relative_path}")
    return proc.stdout


def blob_record(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    return {
        "path": path.relative_to(REPO_ROOT).as_posix(),
        "sha256": sha256_bytes(raw),
        "bytes": len(raw),
        "git_blob": git_blob(path),
    }


def capture_blas_configuration() -> str:
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        np.show_config()
    return stream.getvalue()


def validate_runtime(strict_blobs: bool) -> dict[str, Any]:
    failures: list[str] = []
    if platform.python_version() != "3.11.7":
        failures.append(f"CPython {platform.python_version()} != 3.11.7")
    if np.__version__ != "2.3.4":
        failures.append(f"NumPy {np.__version__} != 2.3.4")
    if JSONSCHEMA_VERSION != "4.25.1":
        failures.append(f"jsonschema {JSONSCHEMA_VERSION} != 4.25.1")
    for name in THREAD_ENV:
        if os.environ.get(name) != "1":
            failures.append(f"{name}={os.environ.get(name)!r}")
    if NP_SETERR_CURRENT != {"divide": "raise", "over": "raise", "under": "raise", "invalid": "raise"}:
        failures.append(f"np.seterr={NP_SETERR_CURRENT!r}")
    if "PRISTINE_CONTRACT" in globals():
        p_policy = production_policy("P")
        expected_policy = {
            "overlay": False,
            "verdict_baseline_source": "winner",
            "verdict_labels": "xor",
            "scientific_float_dtype": "<f8",
            "reverse_intermediate_dtype": "<f8",
            "physical_optimizer": "projected-GD",
            "baseline_optimizer": "classic-Adam",
            "dirty": False,
            "baseline_world": "w_tilde",
            "geometry_primary": "mouth-cut",
            "d0_settle_calls": 0,
            "g_joint_settle_calls": 0,
            "omp_threads": "1",
            "reverse_mode": "manual-NumPy",
            "training_gradient": "analytic",
            "python": "3.11.7",
            "numpy": "2.3.4",
            "jsonschema": "4.25.1",
            "json_separators": [",", ":"],
            "array_endian": "<f8",
            "checkpoint_accounting": "final-record-least-fixed-point",
        }
        if any(p_policy.get(key) != value for key, value in expected_policy.items()):
            failures.append("production provenance policy drift")
    if PREREG_PATH.stat().st_size != PREREG_BYTES or sha256_file(PREREG_PATH) != PREREG_SHA256:
        failures.append("prereg blob drift")
    if FIXTURE_PATH.stat().st_size != FIXTURE_BYTES or sha256_file(FIXTURE_PATH) != FIXTURE_SHA256:
        failures.append("fixture blob drift")
    fixture = load_canonical_json(FIXTURE_PATH)
    if fixture.get("runtime", {}).get("reverse_mode") != (
        "handwritten sparse NumPy analytic reverse mode; no autograd/JIT/FD training"
    ):
        failures.append("fixture reverse-mode identity drift")
    config = load_canonical_json(CONFIG_PATH)
    if config.get("implementation") != {
        "logsumexp": "two-logit max-shift float64",
        "mouth_coordinate_traversal": "action outer; Jc then Js; readout inner",
        "projection": "rowwise np.linalg.norm float64; divide by max(1,norm)",
        "relu_zero": "value 0; analytic derivative 0",
        "sparse_edge_traversal": "lexicographically sorted unique undirected pairs after offsets [1,5]",
    }:
        failures.append("implementation convention drift")
    if strict_blobs:
        for name, path in FROZEN_BLOB_PATHS.items():
            if not path.is_file() or git_blob(path) is None:
                failures.append(f"untracked built blob: {name}")
        if run_git("status", "--porcelain"):
            failures.append("dirty worktree")
    if failures:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "; ".join(failures))
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "jsonschema": JSONSCHEMA_VERSION,
        "thread_environment": {name: os.environ[name] for name in THREAD_ENV},
        "np_seterr_prior": NP_SETERR_PRIOR,
        "np_seterr_current": NP_SETERR_CURRENT,
        "cpu_only": True,
        "reverse_mode": "handwritten sparse NumPy analytic reverse mode; no autograd/JIT/FD training",
        "platform": platform.platform(),
        "blas_configuration": capture_blas_configuration(),
    }


def component_seed(model_seed: int, component: int, local_id: int = 0) -> int:
    return 1_000_000 * int(model_seed) + 10_000 * int(component) + int(local_id)


def production_policy(gate: str, override: Mapping[str, Any] | None = None) -> Mapping[str, Any]:
    """Return the reviewed declarative policy consumed by production code."""

    if override is not None:
        return override
    # PRISTINE_CONTRACT is defined below with the closed mutation apparatus;
    # lookup occurs only when a mode executes after module initialization.
    return PRISTINE_CONTRACT[gate]


# ---------------------------------------------------------------------------
# Exact data, controls, RNG streams, and geometry fixtures
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SplitData:
    name: str
    tuples: np.ndarray
    x: np.ndarray
    target: np.ndarray
    layout: np.ndarray
    label: np.ndarray
    pair_rank: np.ndarray
    global_rank: np.ndarray

    @property
    def n_pair(self) -> int:
        return int(np.max(self.pair_rank)) + 1

    @property
    def n_episode(self) -> int:
        return int(self.x.shape[0])


def global_surface_rank(c: int, v: int, s: int, q: int) -> int:
    return ((int(c) * 4 + int(v)) * 4 + int(s)) * 4 + int(q)


def residue(c: int, v: int, s: int, q: int) -> int:
    return (int(c) + int(v) + 2 * int(s) + int(q)) % 8


def phrase_tokens(target: int, c: int, v: int, s: int, q: int) -> tuple[int, int, int]:
    content = TOKEN_INDEX[("A" if target == 0 else "T") + str(c)]
    verb = TOKEN_INDEX[f"V{v}"]
    style = TOKEN_INDEX[f"S{s}"]
    if q == 0:
        return verb, content, style
    if q == 1:
        return style, verb, content
    if q == 2:
        return content, style, verb
    if q == 3:
        return verb, style, content
    raise ValueError(q)


def build_split(name: str, residues: Sequence[int] | None = None) -> SplitData:
    wanted = tuple(SPLIT_RESIDUES[name] if residues is None else residues)
    surfaces = [
        (c, v, s, q)
        for c in range(4)
        for v in range(4)
        for s in range(4)
        for q in range(4)
        if residue(c, v, s, q) in wanted
    ]
    tuples: list[tuple[int, int, int, int, int, int]] = []
    xs: list[np.ndarray] = []
    targets: list[int] = []
    layouts: list[int] = []
    labels: list[int] = []
    ranks: list[int] = []
    global_ranks: list[int] = []
    scale = np.float64(1.0 / math.sqrt(3.0))
    for pair_rank, (c, v, s, q) in enumerate(surfaces):
        for target in range(2):
            tokens = phrase_tokens(target, c, v, s, q)
            x = np.zeros((3, 16), dtype=np.float64)
            for slot, token in enumerate(tokens):
                x[slot, token] = scale
            for layout in range(2):
                tuples.append((target, c, v, s, q, layout))
                xs.append(x.reshape(48).copy())
                targets.append(target)
                layouts.append(layout)
                labels.append(target ^ layout)
                ranks.append(pair_rank)
                global_ranks.append(global_surface_rank(c, v, s, q))
    return SplitData(
        name=name,
        tuples=array_le(tuples, "<i8"),
        x=array_le(xs, "<f8"),
        target=array_le(targets, "<i8"),
        layout=array_le(layouts, "<i8"),
        label=array_le(labels, "<i8"),
        pair_rank=array_le(ranks, "<i8"),
        global_rank=array_le(global_ranks, "<i8"),
    )


def active_coordinates(data: SplitData) -> tuple[int, ...]:
    return tuple(int(i) for i in np.flatnonzero(np.any(data.x != 0.0, axis=0)))


def data_census(residue_override: Mapping[str, Sequence[int]] | None = None) -> tuple[dict[str, SplitData], dict[str, Any]]:
    override = residue_override or SPLIT_RESIDUES
    splits = {name: build_split(name, override[name]) for name in ("TRAIN", "SELECT", "VERDICT")}
    failures: list[str] = []
    expected = {"TRAIN": (128, 512), "SELECT": (64, 256), "VERDICT": (64, 256)}
    surface_sets: dict[str, set[tuple[int, int, int, int, int]]] = {}
    census: dict[str, Any] = {}
    for name, data in splits.items():
        pair_n, episode_n = expected[name]
        if data.n_pair != pair_n or data.n_episode != episode_n:
            failures.append(f"{name} count")
        surfaces = {(int(t), int(c), int(v), int(s), int(q)) for t, c, v, s, q, _ in data.tuples}
        surface_sets[name] = surfaces
        target_count = np.bincount(data.target, minlength=2)
        layout_count = np.bincount(data.layout, minlength=2)
        label_count = np.bincount(data.label, minlength=2)
        instruction_label_counts = np.stack(
            [np.bincount(data.label[data.target == target], minlength=2) for target in (0, 1)]
        ).astype(np.int64)
        world_label_counts = np.stack(
            [np.bincount(data.label[data.layout == layout], minlength=2) for layout in (0, 1)]
        ).astype(np.int64)
        if not np.array_equal(target_count, np.array([episode_n // 2] * 2)):
            failures.append(f"{name} target balance")
        if not np.array_equal(layout_count, np.array([episode_n // 2] * 2)):
            failures.append(f"{name} layout balance")
        if not np.array_equal(label_count, np.array([episode_n // 2] * 2)):
            failures.append(f"{name} action balance")
        conditional_expected = np.full((2, 2), episode_n // 4, dtype=np.int64)
        if not np.array_equal(instruction_label_counts, conditional_expected):
            failures.append(f"{name} instruction-only label balance")
        if not np.array_equal(world_label_counts, conditional_expected):
            failures.append(f"{name} world-only label balance")
        tokens = set(np.flatnonzero(np.any(data.x.reshape(-1, 3, 16) != 0.0, axis=(0, 1))).tolist())
        coords = active_coordinates(data)
        if tokens != set(range(16)) or len(coords) != 48:
            failures.append(f"{name} coverage")
        census[name] = {
            "pairs": data.n_pair,
            "episodes": data.n_episode,
            "target_counts": target_count.tolist(),
            "layout_counts": layout_count.tolist(),
            "label_counts": label_count.tolist(),
            "instruction_only_label_counts": instruction_label_counts.tolist(),
            "instruction_only_best_accuracy": float(
                np.sum(np.max(instruction_label_counts, axis=1), dtype=np.int64) / episode_n
            ),
            "world_only_label_counts": world_label_counts.tolist(),
            "world_only_best_accuracy": float(
                np.sum(np.max(world_label_counts, axis=1), dtype=np.int64) / episode_n
            ),
            "active_coordinates": list(coords),
            "x_sha256": array_sha256(data.x, "<f8"),
            "tuple_sha256": array_sha256(data.tuples, "<i8"),
        }
    for left, right in itertools.combinations(surface_sets, 2):
        if surface_sets[left] & surface_sets[right]:
            failures.append(f"split overlap {left}/{right}")
    held_coords = set(active_coordinates(splits["SELECT"])) | set(active_coordinates(splits["VERDICT"]))
    if not held_coords <= set(active_coordinates(splits["TRAIN"])):
        failures.append("held-out active coordinate outside TRAIN")
    oracle = np.mean(splits["VERDICT"].label == (splits["VERDICT"].target ^ splits["VERDICT"].layout))
    if float(oracle) != 1.0:
        failures.append("oracle")
    if failures:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "; ".join(failures))
    census["oracle_accuracy"] = float(oracle)
    return splits, census


def pair_noise(
    model_seed: int,
    splits: Mapping[str, SplitData],
    policy: Mapping[str, Any] | None = None,
    *,
    capture_raw: bool = False,
) -> tuple[dict[str, np.ndarray], dict[str, Any]]:
    policy = production_policy("G0A", policy)
    if (
        policy["component7_calls"] != "one-global"
        or policy["component7_target_local_id"]
        or policy["component7_layout_local_id"]
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "component-7 policy")
    rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 7, 0)))
    raw = array_le(rng.standard_normal(size=(256, 16), dtype=np.float64), "<f8")
    clipped = array_le(np.clip(np.float64(0.02) * raw, np.float64(-0.06), np.float64(0.06)), "<f8")
    tables: dict[str, np.ndarray] = {}
    hashes: dict[str, Any] = {
        "raw": array_sha256(raw, "<f8"),
        "clipped": array_sha256(clipped, "<f8"),
        "rng_calls": 1,
    }
    captured: dict[str, Any] = {}
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "component-7 capture without raw store")
        captured["raw"] = ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-component7-raw", raw, "<f8")
        captured["clipped"] = ACTIVE_ARRAY_STORE.write(
            f"g0a-seed-{model_seed}-component7-clipped", clipped, "<f8"
        )
    for name, data in splits.items():
        pair_global = data.global_rank[::4]
        pair_table = array_le(clipped[pair_global], "<f8")
        episode_table = array_le(pair_table[data.pair_rank], "<f8")
        if not np.array_equal(
            episode_table.reshape(data.n_pair, 4, 16), np.repeat(pair_table[:, None, :], 4, axis=1)
        ):
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", f"noise sharing {name}")
        tables[name] = episode_table
        hashes[name] = {
            "pair": array_sha256(pair_table, "<f8"),
            "episode": array_sha256(episode_table, "<f8"),
            "pair_shape": list(pair_table.shape),
            "episode_shape": list(episode_table.shape),
        }
        if capture_raw:
            captured[f"{name}-pair"] = ACTIVE_ARRAY_STORE.write(
                f"g0a-seed-{model_seed}-component7-{name}-pair", pair_table, "<f8"
            )
            captured[f"{name}-episode"] = ACTIVE_ARRAY_STORE.write(
                f"g0a-seed-{model_seed}-component7-{name}-episode", episode_table, "<f8"
            )
    if capture_raw:
        hashes["raw_arrays"] = captured
    return tables, hashes


def label_shuffle(
    model_seed: int,
    train: SplitData,
    policy: Mapping[str, Any] | None = None,
    *,
    capture_raw: bool = False,
) -> tuple[np.ndarray, dict[str, Any]]:
    policy = production_policy("G0A", policy)
    required_policy = {
        "component6_shape": [512],
        "component6_order": "ascending",
        "component6_tie_key": ["raw", "index"],
        "component6_flip_count_per_stratum": 128,
        "component6_balance_assertion": True,
        "component6_mask_hash_object": "mask",
    }
    if any(policy.get(key) != value for key, value in required_policy.items()):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "component-6 policy")
    if train.n_episode != 512:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "label shuffle requires TRAIN512")
    rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 6, 0)))
    raw = array_le(rng.bit_generator.random_raw(size=(512,)), "<u8")
    ordered: list[np.ndarray] = []
    chosen: list[np.ndarray] = []
    mask = np.zeros(512, dtype=np.uint8)
    for y in (0, 1):
        indices = np.flatnonzero(train.label == y).astype(np.int64)
        order = np.lexsort((indices, raw[indices])).astype(np.int64)
        ranked = array_le(indices[order], "<i8")
        selected = ranked[:128]
        mask[selected] = 1
        ordered.append(ranked)
        chosen.append(selected)
    flip_indices = array_le(np.sort(np.concatenate(chosen)), "<i8")
    shuffled = train.label.copy()
    shuffled[mask.astype(bool)] = 1 - shuffled[mask.astype(bool)]
    shuffled = array_le(shuffled, "<i8")
    if int(mask.sum()) != 256 or float(np.mean(shuffled == train.label)) != 0.5:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "label-shuffle agreement")
    if not np.array_equal(np.bincount(shuffled, minlength=2), np.array([256, 256])):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "label-shuffle balance")
    receipt = {
        "raw_sha256": array_sha256(raw, "<u8"),
        "ordered_stratum_sha256": [array_sha256(row, "<i8") for row in ordered],
        "flip_indices_sha256": array_sha256(flip_indices, "<i8"),
        "mask_sha256": array_sha256(mask, "|u1"),
        "labels_sha256": array_sha256(shuffled, "<i8"),
        "flip_count": int(mask.sum()),
        "agreement": float(np.mean(shuffled == train.label)),
        "rng_calls": 1,
    }
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "component-6 capture without raw store")
        receipt["raw_arrays"] = {
            "raw": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-component6-raw", raw, "<u8"),
            "ordered-label-0": ACTIVE_ARRAY_STORE.write(
                f"g0a-seed-{model_seed}-component6-ordered-label-0", ordered[0], "<i8"
            ),
            "ordered-label-1": ACTIVE_ARRAY_STORE.write(
                f"g0a-seed-{model_seed}-component6-ordered-label-1", ordered[1], "<i8"
            ),
            "flip-indices": ACTIVE_ARRAY_STORE.write(
                f"g0a-seed-{model_seed}-component6-flip-indices", flip_indices, "<i8"
            ),
            "mask": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-component6-mask", mask, "|u1"),
            "labels": ACTIVE_ARRAY_STORE.write(
                f"g0a-seed-{model_seed}-component6-labels", shuffled, "<i8"
            ),
        }
    return shuffled, receipt


def perm23() -> np.ndarray:
    perms = tuple(p for p in itertools.permutations((0, 1, 2, 3)) if p != (0, 1, 2, 3))
    value = array_le(perms, "<i8")
    if value.shape != (23, 4) or array_sha256(value, "<i8") != PERM23_SHA256:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "PERM23 drift")
    return value


def rewire_table(
    model_seed: int,
    parent: str,
    stream: int,
    split: str,
    n_pair: int = 64,
    policy: Mapping[str, Any] | None = None,
    *,
    capture_raw: bool = False,
) -> tuple[np.ndarray, dict[str, Any]]:
    policy = production_policy("G0A", policy)
    required_policy = {
        "component9_u_offset": 0,
        "component9_high": 23,
        "component9_shape": [64],
        "component9_rng_calls": 1,
        "perm23_order": "lexicographic",
        "rewire_convention": "pi",
        "perm23_identity": False,
        "component9_draw_unit": "pair",
        "rewire_expansion": "shared-four",
    }
    if any(policy.get(key) != value for key, value in required_policy.items()):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "component-9 policy")
    if parent not in PARENT_IDS or stream not in range(12) or split not in SPLIT_IDS or n_pair != 64:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "rewire identity")
    local_id = 1000 * PARENT_IDS[parent] + 10 * int(stream) + SPLIT_IDS[split]
    rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 9, local_id)))
    draws = array_le(rng.integers(0, 23, size=(n_pair,), dtype=np.int64, endpoint=False), "<i8")
    pairs = array_le(perm23()[draws], "<i8")
    episodes = array_le(np.repeat(pairs, 4, axis=0), "<i8")
    if np.any(np.all(pairs == np.arange(4, dtype=np.int64), axis=1)):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "identity rewire")
    receipt = {
        "local_id": local_id,
        "draw_sha256": array_sha256(draws, "<i8"),
        "pair_sha256": array_sha256(pairs, "<i8"),
        "episode_sha256": array_sha256(episodes, "<i8"),
        "rng_calls": 1,
    }
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "component-9 capture without raw store")
        prefix = f"g0a-seed-{model_seed}-component9-{parent}-{stream}-{split}"
        receipt["raw_arrays"] = {
            "draw": ACTIVE_ARRAY_STORE.write(f"{prefix}-draw", draws, "<i8"),
            "pair": ACTIVE_ARRAY_STORE.write(f"{prefix}-pair", pairs, "<i8"),
            "episode": ACTIVE_ARRAY_STORE.write(f"{prefix}-episode", episodes, "<i8"),
        }
    return episodes, receipt


def normalize_rows(raw: np.ndarray, target_norm: float) -> np.ndarray:
    value = array_le(raw, "<f8")
    norms = np.linalg.norm(value, axis=1, keepdims=True)
    if np.any(norms == 0.0):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "zero initialization norm")
    return array_le(value * (np.float64(target_norm) / norms), "<f8")


def initialize_physics(
    model_seed: int,
    policy: Mapping[str, Any] | None = None,
    *,
    capture_raw: bool = False,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, Any]]:
    policy = production_policy("G0A", policy)
    if policy["component2_u"] != 0:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "component-2 local id")
    theta_rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 1, 0)))
    theta0 = array_le(theta_rng.uniform(-0.05, 0.05, size=(24,)), "<f8")
    ear_rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 2, 0)))
    p_raw = array_le(ear_rng.standard_normal(size=(12, 48), dtype=np.float64), "<f8")
    p0 = normalize_rows(p_raw, 0.10)
    mouth_rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 3, 0)))
    j_raw = array_le(mouth_rng.standard_normal(size=(2, 8), dtype=np.float64), "<f8")
    j0 = normalize_rows(j_raw, 0.10)
    receipt = {
        "theta0": array_sha256(theta0, "<f8"),
        "P_raw": array_sha256(p_raw, "<f8"),
        "P0": array_sha256(p0, "<f8"),
        "J_raw": array_sha256(j_raw, "<f8"),
        "J0": array_sha256(j0, "<f8"),
    }
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "initialization capture without raw store")
        receipt["raw_arrays"] = {
            "theta0": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-theta0", theta0, "<f8"),
            "P_raw": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-P-raw", p_raw, "<f8"),
            "P0": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-P0", p0, "<f8"),
            "J_raw": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-J-raw", j_raw, "<f8"),
            "J0": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-J0", j0, "<f8"),
        }
    return theta0, p0, j0, receipt


def hash_ear(
    model_seed: int,
    policy: Mapping[str, Any] | None = None,
    *,
    capture_raw: bool = False,
) -> tuple[np.ndarray, dict[str, Any]]:
    policy = production_policy("G0A", policy)
    if policy["hash_row0_scale"] != 1.0:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "HASH policy")
    rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 5, 0)))
    raw = array_le(rng.standard_normal(size=(12, 48), dtype=np.float64), "<f8")
    matrix = normalize_rows(raw, 1.0)
    receipt = {
        "raw": array_sha256(raw, "<f8"),
        "matrix": array_sha256(matrix, "<f8"),
        "row_norms": np.linalg.norm(matrix, axis=1).tolist(),
    }
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "HASH capture without raw store")
        receipt["raw_arrays"] = {
            "raw": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-HASH-raw", raw, "<f8"),
            "matrix": ACTIVE_ARRAY_STORE.write(f"g0a-seed-{model_seed}-HASH-matrix", matrix, "<f8"),
        }
    return matrix, receipt


def m1_matrix(policy: Mapping[str, Any] | None = None) -> np.ndarray:
    policy = production_policy("G0A", policy)
    if (
        policy["m1_row0_scale"] != 1.0
        or policy["m1_a0_sign"] != "frozen"
        or policy["m1_t0_sign"] != "frozen"
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "M1 policy")
    q = np.array([1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1, 1], dtype=np.float64)
    sigma = np.zeros(16, dtype=np.float64)
    sigma[0:4] = -1.0
    sigma[4:8] = 1.0
    matrix = np.zeros((12, 48), dtype=np.float64)
    denom = np.float64(math.sqrt(24.0))
    for row in range(12):
        for slot in range(3):
            matrix[row, 16 * slot : 16 * (slot + 1)] = q[row] * sigma / denom
    return array_le(matrix, "<f8")


def validate_m1(matrix: np.ndarray, splits: Mapping[str, SplitData]) -> dict[str, Any]:
    matrix = array_le(matrix, "<f8")
    tol = M1_TOL
    norms = np.linalg.norm(matrix, axis=1)
    failures: list[str] = []
    if matrix.shape != (12, 48) or np.any(np.abs(norms - 1.0) > tol):
        failures.append("M1 row norm")
    nonzero = np.count_nonzero(matrix, axis=1)
    expected_mag = np.float64(1.0 / math.sqrt(24.0))
    nz = np.abs(matrix[matrix != 0.0])
    if np.any(nonzero != 24) or np.any(np.abs(nz - expected_mag) > tol):
        failures.append("M1 coordinate census")
    by_split: dict[str, Any] = {}
    for name, data in splits.items():
        fields = array_le(data.x @ matrix.T, "<f8")
        target0 = fields[data.target == 0]
        target1 = fields[data.target == 1]
        field_norm = np.linalg.norm(fields, axis=1)
        within = max(float(np.max(np.var(target0, axis=0))), float(np.max(np.var(target1, axis=0))))
        anti = float(np.max(np.abs(np.mean(target0, axis=0) + np.mean(target1, axis=0))))
        if abs(float(np.min(field_norm)) - 1.0 / math.sqrt(6.0)) > tol:
            failures.append(f"M1 {name} field min")
        if abs(float(np.max(field_norm)) - 1.0 / math.sqrt(6.0)) > tol:
            failures.append(f"M1 {name} field max")
        if within > tol or anti > tol:
            failures.append(f"M1 {name} invariance")
        by_split[name] = {
            "field_norm_min": float(np.min(field_norm)),
            "field_norm_max": float(np.max(field_norm)),
            "within_target_variance_max": within,
            "target_antisymmetry_max_abs": anti,
        }
    if failures:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "; ".join(failures))
    return {
        "sha256": array_sha256(matrix, "<f8"),
        "row_norms": norms.tolist(),
        "nonzero_per_row": nonzero.tolist(),
        "coordinate_abs_min_nonzero": float(np.min(nz)),
        "coordinate_abs_max": float(np.max(np.abs(matrix))),
        "splits": by_split,
    }


def geometry_pair_arrays(policy: Mapping[str, Any] | None = None) -> tuple[dict[str, np.ndarray], dict[str, Any]]:
    policy = production_policy("G0A", policy)
    if (
        policy["same_pairs"] != "unordered"
        or policy["cross_pairs"] != "all-cross"
        or policy["cross_matched_pairs"] != 64
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry policy")
    arrays: dict[str, np.ndarray] = {}
    expected = {
        "S0": "c0c9239aa10f0d51579b0c465121dcdc7a0d5d5077522d17cdad79eb4e150731",
        "S1": "d7c68273c532793f9593875d3390407c2a98b1aeb2b3ce89358d316a137b0104",
        "X0": "bf8d6b1a31673a0dccf136b8dee8c8e7ce0906bbc2b377c6e4eb12837e3f7646",
        "X1": "38bce3cd1053543c8008f677600f1ba16ca5b80aeb9f24b666c202a10c40ad26",
        "M0": "ef50243d768f62e2ab4f9a175909842d05fd70985409d04471c1d29490c9a9eb",
        "M1": "b075eff539c03b8a49704b18ac1368a49a82c1467003ce6b4f63a691959801b4",
    }
    for layout in (0, 1):
        same = [
            (4 * r + 2 * target + layout, 4 * s + 2 * target + layout)
            for target in (0, 1)
            for r in range(64)
            for s in range(r + 1, 64)
        ]
        cross = [
            (4 * r0 + layout, 4 * r1 + 2 + layout)
            for r0 in range(64)
            for r1 in range(64)
        ]
        matched = [(4 * r + layout, 4 * r + 2 + layout) for r in range(64)]
        arrays[f"S{layout}"] = array_le(same, "<i8")
        arrays[f"X{layout}"] = array_le(cross, "<i8")
        arrays[f"M{layout}"] = array_le(matched, "<i8")
    hashes = {name: array_sha256(value, "<i8") for name, value in arrays.items()}
    if hashes != expected:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry pair hashes")
    weights = {
        "wS": array_le(np.full(4032, np.float64(1.0 / 4032.0)), "<f8"),
        "wX": array_le(np.full(4096, np.float64(1.0 / 4096.0)), "<f8"),
        "wM": array_le(np.full(64, np.float64(1.0 / 64.0)), "<f8"),
        "layout": array_le([0.5, 0.5], "<f8"),
    }
    expected_weights = {
        "wS": "15eafdea1e55e6e0355c5dda566aa8ae8717dbda870e66a74819f37a49e432a4",
        "wX": "e10c380eb61db0a578df4851abb1fb37be07e34dacf8189b86eb2c171f049ea4",
        "wM": "25493ecc62734a68fad443881a595d122cb7a93ddf9d07e5ec2060baf84f03fd",
        "layout": "606e5166986dd9f186277d16e3d18bae3887a944a829487b59fd8672bbb20251",
    }
    weight_hashes = {name: array_sha256(value, "<f8") for name, value in weights.items()}
    if weight_hashes != expected_weights:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry weight hashes")
    arrays.update(weights)
    return arrays, {"pair_hashes": hashes, "weight_hashes": weight_hashes}


def _scalar_left_sum(values: np.ndarray) -> np.float64:
    total = np.float64(0.0)
    for value in values:
        total = np.float64(total + np.float64(value))
    return total


def geometry_gap(
    g: np.ndarray,
    arrays: Mapping[str, np.ndarray],
    policy: Mapping[str, Any] | None = None,
) -> tuple[np.float64, list[np.float64]]:
    """The one ordinary geometry path, including the mutation-only bad reduction.

    Production always selects ``weighted-np-sum``.  M087 selects the closed
    ``scalar-left-fold`` opcode and therefore changes the actual arithmetic
    executed here; no detached expected-value sentinel can kill that mutation.
    """

    reduction = production_policy("G0A", policy)["geometry_reduction"]
    if reduction not in ("weighted-np-sum", "scalar-left-fold"):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry reduction")
    g = array_le(g, "<f8")
    if g.shape != (256, 24) or np.any(np.linalg.norm(g, axis=1) <= 0.0):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "geometry vector")
    w_s = array_le(arrays["wS"], "<f8")
    w_x = array_le(arrays["wX"], "<f8")
    layout_weight = array_le(arrays["layout"], "<f8")
    if w_s.shape != (4032,) or w_x.shape != (4096,) or layout_weight.shape != (2,):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry weight shape")
    layout_gaps: list[np.float64] = []
    for layout in (0, 1):
        same_idx = arrays[f"S{layout}"]
        cross_idx = arrays[f"X{layout}"]
        same = np.sum(g[same_idx[:, 0]] * g[same_idx[:, 1]], axis=1, dtype=np.float64)
        cross = np.sum(g[cross_idx[:, 0]] * g[cross_idx[:, 1]], axis=1, dtype=np.float64)
        same_weighted = np.multiply(w_s, same, dtype=np.float64)
        cross_weighted = np.multiply(w_x, cross, dtype=np.float64)
        if reduction == "weighted-np-sum":
            same_sum = np.sum(same_weighted, dtype=np.float64)
            cross_sum = np.sum(cross_weighted, dtype=np.float64)
        else:
            same_sum = _scalar_left_sum(same_weighted)
            cross_sum = _scalar_left_sum(cross_weighted)
        gap = np.float64(same_sum) - np.float64(cross_sum)
        layout_gaps.append(np.float64(gap))
    gaps = array_le(layout_gaps, "<f8")
    weighted_gaps = np.multiply(layout_weight, gaps, dtype=np.float64)
    final = (
        np.sum(weighted_gaps, dtype=np.float64)
        if reduction == "weighted-np-sum"
        else _scalar_left_sum(weighted_gaps)
    )
    return np.float64(final), layout_gaps


def validate_geometry_fixtures(
    arrays: Mapping[str, np.ndarray], policy: Mapping[str, Any] | None = None
) -> dict[str, Any]:
    theta = np.zeros((256, 12), dtype=np.float64)
    for pair in range(64):
        for target in (0, 1):
            for layout in (0, 1):
                theta[4 * pair + 2 * target + layout, :] = np.float64(np.pi) * np.float64(target)
    theta = array_le(theta, "<f8")
    vector = array_le(np.concatenate((np.cos(theta), np.sin(theta)), axis=1), "<f8")
    positive = array_le(vector / np.linalg.norm(vector, axis=1, keepdims=True), "<f8")
    if array_sha256(theta, "<f8") != "3bbf3aae0c6ad9b7eebfe98411bb73d1ad12d4ffd3dd9135032e4f88ce155c96":
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "positive theta hash")
    if array_sha256(vector, "<f8") != "c0ae8229498d01138c85d692d04fe3658316dbb5fe3eb53fb9f4099405646468":
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "positive vector hash")
    if array_sha256(positive, "<f8") != "86b465ae6305428fbbfeaf23d4499eaabda26c14af873d5e36a7acb7d09f8389":
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "positive normalized hash")
    positive_gap, positive_layouts = geometry_gap(positive, arrays, policy)
    rng = np.random.Generator(np.random.PCG64(990099100000))
    raw = array_le(rng.standard_normal(size=(256, 24), dtype=np.float64), "<f8")
    null = array_le(raw / np.linalg.norm(raw, axis=1, keepdims=True), "<f8")
    if array_sha256(raw, "<f8") != "017e9bebc3b5b8c98a63c64597cc990665554e999ecdd2a34dee5be3eb939bed":
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "null raw hash")
    if array_sha256(null, "<f8") != "810d463d159ad20f85c5ba78d94800f71473e429e2ab1fa39939bd43a71c7e2d":
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "null normalized hash")
    null_gap, null_layouts = geometry_gap(null, arrays, policy)
    if positive_gap != np.float64(2.0) or any(value != np.float64(2.0) for value in positive_layouts):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "positive geometry reduction")
    if null_gap != np.float64(-0.0018927865197537722) or null_layouts != [
        np.float64(-0.0012156626369930923),
        np.float64(-0.0025699104025144522),
    ]:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "null geometry reduction")
    return {
        "positive_gap": float(positive_gap),
        "positive_layout_gaps": [float(x) for x in positive_layouts],
        "null_gap": float(null_gap),
        "null_layout_gaps": [float(x) for x in null_layouts],
    }


def validate_geometry_weight_consumption(
    arrays: Mapping[str, np.ndarray],
    policy: Mapping[str, Any] | None = None,
    *,
    capture_raw: bool = False,
) -> dict[str, Any]:
    """Exercise wS, wX, and layout bytes through the ordinary geometry path."""

    pristine = {name: array_le(arrays[name].copy(), "<f8") for name in ("wS", "wX", "layout")}
    pristine_hashes = {name: array_sha256(value, "<f8") for name, value in pristine.items()}
    expected_hashes = {
        "wS": "15eafdea1e55e6e0355c5dda566aa8ae8717dbda870e66a74819f37a49e432a4",
        "wX": "e10c380eb61db0a578df4851abb1fb37be07e34dacf8189b86eb2c171f049ea4",
        "layout": "606e5166986dd9f186277d16e3d18bae3887a944a829487b59fd8672bbb20251",
    }
    if pristine_hashes != expected_hashes:
        # This deliberately follows one production call below for M057: the
        # mutated registered weight must be observed by the ruler itself.
        pass
    rng = np.random.Generator(np.random.PCG64(123456789))
    raw = array_le(rng.standard_normal(size=(256, 24), dtype=np.float64), "<f8")
    normalized = array_le(raw / np.linalg.norm(raw, axis=1, keepdims=True), "<f8")
    if (
        array_sha256(raw, "<f8") != "c172016c5aa29b5f420acc0c8b677762f053f1d86e1feed1d33c2310ce1ed5cf"
        or array_sha256(normalized, "<f8")
        != "8d06cd0dcc83ec4b409b66722e36c94298b4f15f4d1f8b1f00111a18b1675061"
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry probe bytes")
    raw_receipts: dict[str, Any] = {}
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "geometry probe capture without raw store")
        raw_receipts = {
            "probe_raw": ACTIVE_ARRAY_STORE.write("g0a-weight-probe-raw", raw, "<f8"),
            "probe_normalized": ACTIVE_ARRAY_STORE.write(
                "g0a-weight-probe-normalized", normalized, "<f8"
            ),
            "counterfactual_targets": {},
        }
    base, base_layouts = geometry_gap(normalized, arrays, policy)
    expected_base = np.float64(float.fromhex("-0x1.13a3b97c7842fp-9"))
    expected_layouts = [
        np.float64(float.fromhex("0x1.c17bf22e6e8fep-9")),
        np.float64(float.fromhex("-0x1.f461b293af8aep-8")),
    ]
    if base == np.float64(float.fromhex("-0x1.13a3b97c78430p-9")) or base != expected_base or base_layouts != expected_layouts:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry weighted base probe")

    rows = (
        (
            "wS",
            lambda work: work["wS"].__setitem__(0, np.float64(2.0 / 4032.0)),
            "8d4e2626c11b02930b42fe14963fe5f0041f34ad73a411398d8581f872c0fe78",
            ("0x1.c178ab4de76c2p-9", "-0x1.f5fac6a583f6ap-8"),
            "-0x1.153e70fe90409p-9",
        ),
        (
            "wX",
            lambda work: work["wX"].__setitem__(0, np.float64(2.0 / 4096.0)),
            "1964c8548939091e4fa52bb7eeba6aa983d9ef24db0226bd7688318f1a16a50a",
            ("0x1.cee210e196a39p-9", "-0x1.f27320fa1a30ap-8"),
            "-0x1.0b0218894edeep-9",
        ),
        (
            "layout",
            lambda work: work.__setitem__("layout", array_le([0.75, 0.25], "<f8")),
            "611f69649af5aab4d466503d4908d2964da385785091609cf56c66cc16c3bfa7",
            ("0x1.c17bf22e6e8fep-9", "-0x1.f461b293af8aep-8"),
            "0x1.5bb07163ec99cp-11",
        ),
    )
    traces: list[dict[str, Any]] = []
    for target, mutate, expected_hash, layout_hex, final_hex in rows:
        work = dict(arrays)
        for name, value in pristine.items():
            work[name] = value.copy()
        mutate(work)
        if array_sha256(work[target], "<f8") != expected_hash:
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", f"geometry {target} counterfactual bytes")
        for name, expected in expected_hashes.items():
            if name != target and array_sha256(work[name], "<f8") != expected:
                raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry counterfactual cross-row carry")
        unchanged_hashes = {
            name: array_sha256(work[name], "<f8") for name in pristine if name != target
        }
        if capture_raw:
            raw_receipts["counterfactual_targets"][target] = ACTIVE_ARRAY_STORE.write(
                f"g0a-weight-probe-counterfactual-{target}", work[target], "<f8"
            )
        value, layouts = geometry_gap(normalized, work, policy)
        expected_row = [np.float64(float.fromhex(item)) for item in layout_hex]
        expected_value = np.float64(float.fromhex(final_hex))
        if layouts != expected_row or value != expected_value or value == base:
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", f"geometry {target} consumption")
        for name, value0 in pristine.items():
            work[name] = value0.copy()
        restored_hashes = {name: array_sha256(work[name], "<f8") for name in pristine}
        if restored_hashes != expected_hashes:
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry counterfactual restore")
        traces.append(
            {
                "target": target,
                "array_sha256": expected_hash,
                "unchanged_array_sha256": unchanged_hashes,
                "restored_array_sha256": restored_hashes,
                "layout_gaps": [float(item) for item in layouts],
                "final": float(value),
            }
        )
    if pristine_hashes != expected_hashes:
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "geometry registered weight hash")
    return {
        "raw_sha256": array_sha256(raw, "<f8"),
        "normalized_sha256": array_sha256(normalized, "<f8"),
        "weighted_final": float(base),
        "weighted_layout_gaps": [float(item) for item in base_layouts],
        "counterfactuals": traces,
        "pristine_weight_hashes": pristine_hashes,
        "raw_arrays": raw_receipts,
    }


# ---------------------------------------------------------------------------
# Reciprocal physical vehicle, settle certificates, EP, and sparse reverse mode
# ---------------------------------------------------------------------------

# The prereg leaves sparse traversal byte-unpinned.  The reviewed implementation
# freezes lexicographically sorted undirected pairs after generating offsets 1
# then 5 from i=0..21.  Every energy, gradient, HVP, and mixed product traverses
# this same tuple in this same order.
BODY_EDGES = tuple(
    sorted(
        {
            (min(i, (i + offset) % N_BODY), max(i, (i + offset) % N_BODY))
            for offset in (1, 5)
            for i in range(N_BODY)
        }
    )
)
if len(BODY_EDGES) != 44:
    raise RuntimeError("body edge construction drift")


@dataclass(frozen=True)
class BatchInput:
    split: str
    x: np.ndarray
    noise: np.ndarray
    layout: np.ndarray
    label: np.ndarray
    target: np.ndarray
    pair_rank: np.ndarray

    @property
    def size(self) -> int:
        return int(self.x.shape[0])


@dataclass
class PhysicsParams:
    P: np.ndarray
    J: np.ndarray

    def clone(self) -> "PhysicsParams":
        return PhysicsParams(array_le(self.P.copy(), "<f8"), array_le(self.J.copy(), "<f8"))

    def hashes(self) -> dict[str, str]:
        return {"P": array_sha256(self.P, "<f8"), "J": array_sha256(self.J, "<f8")}


@dataclass(frozen=True)
class Intervention:
    world_cut: bool = False
    ear_body_cut: bool = False
    mouth_cut: bool = False
    rewire: np.ndarray | None = None
    scrambled: bool = False

    def name(self) -> str:
        names: list[str] = []
        if self.world_cut:
            names.append("WORLD-CUT")
        if self.ear_body_cut:
            names.append("EAR-BODY-CUT")
        if self.mouth_cut:
            names.append("MOUTH-CUT")
        if self.rewire is not None:
            names.append("REWIRED")
        if self.scrambled:
            names.append("SCRAMBLED")
        return "+".join(names) if names else "NONE"


@dataclass
class SettleResult:
    theta: np.ndarray
    endpoint_norms: np.ndarray
    energies: np.ndarray
    tape: np.ndarray | None
    receipt: dict[str, Any]


@dataclass
class RawArrayStore:
    root: Path
    records: list[dict[str, Any]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.root.mkdir(parents=True, exist_ok=False)

    def write(self, stem: str, value: np.ndarray, dtype: str) -> dict[str, Any]:
        array = array_le(value, dtype)
        data = array.tobytes(order="C")
        safe_stem = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in stem)
        path = self.root / f"{len(self.records):07d}-{safe_stem}.bin"
        tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
        try:
            with tmp.open("xb") as handle:
                view = memoryview(data)
                offset = 0
                while offset < len(data):
                    count = handle.write(view[offset:])
                    if count is None or count <= 0:
                        raise RigInvalid("RIG-INVALID-PROVENANCE", "raw array short write")
                    offset += count
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(tmp, path)
            dirfd = os.open(self.root, os.O_RDONLY)
            try:
                os.fsync(dirfd)
            finally:
                os.close(dirfd)
        finally:
            if tmp.exists():
                tmp.unlink()
        record = {
            "path": path.relative_to(REPO_ROOT).as_posix() if path.is_relative_to(REPO_ROOT) else str(path),
            "dtype": dtype,
            "shape": list(array.shape),
            "bytes": len(data),
            "sha256": sha256_bytes(data),
        }
        self.records.append(record)
        return record


ACTIVE_ARRAY_STORE: RawArrayStore | None = None
ACTIVE_MANIFEST_CURSOR: "ManifestCursor | None" = None
ACTIVE_CALL_RECEIPTS: list[dict[str, Any]] | None = None
ACTIVE_DEFER_ARTIFACT_IO = False
DEFERRED_SETTLE_WRITES: list[
    tuple[dict[str, Any], np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]
] = []


@contextlib.contextmanager
def active_array_store(store: RawArrayStore | None) -> Iterator[None]:
    global ACTIVE_ARRAY_STORE
    prior = ACTIVE_ARRAY_STORE
    if prior is not None:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nested raw array store")
    ACTIVE_ARRAY_STORE = store
    try:
        yield
    finally:
        ACTIVE_ARRAY_STORE = prior


@dataclass
class ManifestCursor:
    entries: list[dict[str, Any]]
    index: int = 0
    selected_j: int | None = None

    def bind_selected_j(self, selected_j: int) -> None:
        if selected_j not in range(12) or self.selected_j is not None:
            raise RigInvalid("RIG-INVALID-SETTLE", "invalid j* binding")
        self.selected_j = selected_j

    def consume(self, partial: Mapping[str, Any] | None) -> dict[str, Any]:
        if self.index >= len(self.entries):
            raise RigInvalid("RIG-INVALID-SETTLE", "unmanifested settle call")
        expected = copy.deepcopy(self.entries[self.index])
        if expected["candidate"] == "j*" and self.selected_j is not None:
            expected["candidate"] = self.selected_j
        supplied = dict(partial or {})
        extra = set(supplied) - set(CALL_ID_KEYS)
        if extra or supplied.get("call_ordinal") is not None:
            raise RigInvalid("RIG-INVALID-SETTLE", f"manifest call {self.index} illegal identity keys: {sorted(extra)}")
        # The caller must supply every non-null scientific identity field.
        # Only the global ordinal is assigned by this cursor.  Missing fields
        # normalize to null, so the manifest cannot silently manufacture a
        # parent, intervention, split, checkpoint, coordinate, or nudge sign.
        normalized = {key: supplied.get(key) for key in CALL_ID_KEYS if key != "call_ordinal"}
        for key, value in normalized.items():
            if expected[key] != value:
                raise RigInvalid(
                    "RIG-INVALID-SETTLE", f"manifest call {self.index} {key}: {value!r} != {expected[key]!r}"
                )
        self.index += 1
        return expected


@contextlib.contextmanager
def active_manifest_cursor(cursor: ManifestCursor | None) -> Iterator[None]:
    global ACTIVE_MANIFEST_CURSOR
    prior = ACTIVE_MANIFEST_CURSOR
    if prior is not None:
        raise RigInvalid("RIG-INVALID-SETTLE", "nested manifest cursor")
    ACTIVE_MANIFEST_CURSOR = cursor
    try:
        yield
    finally:
        ACTIVE_MANIFEST_CURSOR = prior


@contextlib.contextmanager
def active_call_receipts(receipts: list[dict[str, Any]] | None) -> Iterator[None]:
    global ACTIVE_CALL_RECEIPTS
    prior = ACTIVE_CALL_RECEIPTS
    if prior is not None:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nested call receipt sink")
    ACTIVE_CALL_RECEIPTS = receipts
    try:
        yield
    finally:
        ACTIVE_CALL_RECEIPTS = prior


@contextlib.contextmanager
def defer_artifact_io() -> Iterator[None]:
    global ACTIVE_DEFER_ARTIFACT_IO
    if ACTIVE_DEFER_ARTIFACT_IO or DEFERRED_SETTLE_WRITES:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nested/debris deferred artifact IO")
    ACTIVE_DEFER_ARTIFACT_IO = True
    try:
        yield
    finally:
        ACTIVE_DEFER_ARTIFACT_IO = False
        if DEFERRED_SETTLE_WRITES:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "unflushed deferred settle writes")


def persist_settle_arrays(
    receipt: MutableMapping[str, Any],
    energies: np.ndarray,
    endpoint_norms: np.ndarray,
    theta: np.ndarray,
    theta_start: np.ndarray,
    p_matrix: np.ndarray,
    j_matrix: np.ndarray,
) -> None:
    if ACTIVE_ARRAY_STORE is None:
        return
    ordinal = receipt["identity"].get("call_ordinal", len(ACTIVE_ARRAY_STORE.records))
    prefix = f"settle-{ordinal}"
    refs = {
        "energies": ACTIVE_ARRAY_STORE.write(f"{prefix}-energies", energies, "<f8"),
        "endpoint_norms": ACTIVE_ARRAY_STORE.write(f"{prefix}-endpoint-norms", endpoint_norms, "<f8"),
        "theta": ACTIVE_ARRAY_STORE.write(f"{prefix}-theta", theta, "<f8"),
        "theta_start": ACTIVE_ARRAY_STORE.write(f"{prefix}-theta-start", theta_start, "<f8"),
        "P": ACTIVE_ARRAY_STORE.write(f"{prefix}-P", p_matrix, "<f8"),
        "J": ACTIVE_ARRAY_STORE.write(f"{prefix}-J", j_matrix, "<f8"),
    }
    receipt["raw_arrays"] = refs
    # The complete final-record accountant replaces this placeholder after
    # the enclosing artifact (and hence the exact record bytes) exists.
    receipt["bundle_bytes"] = 0


def flush_deferred_settle_writes() -> None:
    while DEFERRED_SETTLE_WRITES:
        receipt, energies, endpoint_norms, theta, theta_start, p_matrix, j_matrix = DEFERRED_SETTLE_WRITES.pop(0)
        persist_settle_arrays(receipt, energies, endpoint_norms, theta, theta_start, p_matrix, j_matrix)


def make_batch(data: SplitData, episode_noise: np.ndarray, labels: np.ndarray | None = None) -> BatchInput:
    noise = array_le(episode_noise, "<f8")
    if noise.shape != (data.n_episode, 16):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"noise shape for {data.name}")
    return BatchInput(
        split=data.name,
        x=array_le(data.x, "<f8"),
        noise=noise,
        layout=array_le(data.layout, "<i8"),
        label=array_le(data.label if labels is None else labels, "<i8"),
        target=array_le(data.target, "<i8"),
        pair_rank=array_le(data.pair_rank, "<i8"),
    )


def expand_theta0(theta0: np.ndarray, batch_size: int, body_only: bool = False) -> np.ndarray:
    n = N_BODY if body_only else N_TOTAL
    base = array_le(theta0, "<f8")[:n]
    if base.shape != (n,):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "theta0 shape")
    return array_le(np.broadcast_to(base, (batch_size, n)).copy(), "<f8")


def world_values(batch: BatchInput, intervention: Intervention) -> np.ndarray:
    if intervention.world_cut:
        return np.zeros((batch.size, 4), dtype=np.float64)
    return array_le(WORLD_FIELD[batch.layout] + batch.noise[:, 12:16], "<f8")


def semantic_values(params: PhysicsParams, batch: BatchInput) -> tuple[np.ndarray, np.ndarray]:
    field = array_le(batch.x @ params.P.T, "<f8")
    return array_le(field[:, :6] + batch.noise[:, :6], "<f8"), array_le(
        field[:, 6:12] + batch.noise[:, 6:12], "<f8"
    )


def allowed_body_edge(edge: tuple[int, int], intervention: Intervention) -> bool:
    if not intervention.ear_body_cut:
        return True
    i, j = edge
    return (i < 6) == (j < 6)


def mouth_readout_indices(batch_size: int, intervention: Intervention) -> np.ndarray:
    if intervention.rewire is None:
        return np.broadcast_to(R_SITES, (batch_size, 4))
    rewire = array_le(intervention.rewire, "<i8")
    if rewire.shape != (batch_size, 4):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "rewire episode shape")
    if np.any((rewire < 0) | (rewire > 3)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "rewire endpoint range")
    return array_le(18 + rewire, "<i8")


def task_logits(theta: np.ndarray) -> np.ndarray:
    if theta.shape[1] != N_TOTAL:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "task logits need mouth")
    return array_le(np.cos(theta[:, M_SITES]), "<f8")


def stable_logsumexp2(logits: np.ndarray) -> np.ndarray:
    logits = array_le(logits, "<f8")
    maximum = np.maximum(logits[:, 0], logits[:, 1])
    return array_le(maximum + np.log(np.exp(logits[:, 0] - maximum) + np.exp(logits[:, 1] - maximum)), "<f8")


def task_cost(theta: np.ndarray, labels: np.ndarray) -> np.ndarray:
    logits = task_logits(theta)
    labels = array_le(labels, "<i8")
    return array_le(stable_logsumexp2(logits) - logits[np.arange(len(labels)), labels], "<f8")


def task_cost_grad(theta: np.ndarray, labels: np.ndarray) -> np.ndarray:
    logits = task_logits(theta)
    maximum = np.max(logits, axis=1, keepdims=True)
    exp_logits = np.exp(logits - maximum)
    probs = exp_logits / np.sum(exp_logits, axis=1, keepdims=True, dtype=np.float64)
    indicator = np.zeros_like(probs)
    indicator[np.arange(len(labels)), labels] = 1.0
    grad_m = (indicator - probs) * np.sin(theta[:, M_SITES])
    grad = np.zeros_like(theta, dtype=np.float64)
    grad[:, M_SITES] = grad_m
    return array_le(grad, "<f8")


def task_cost_hvp(theta: np.ndarray, labels: np.ndarray, vector: np.ndarray) -> np.ndarray:
    logits = task_logits(theta)
    maximum = np.max(logits, axis=1, keepdims=True)
    exp_logits = np.exp(logits - maximum)
    probs = exp_logits / np.sum(exp_logits, axis=1, keepdims=True, dtype=np.float64)
    indicator = np.zeros_like(probs)
    indicator[np.arange(len(labels)), labels] = 1.0
    sin_m = np.sin(theta[:, M_SITES])
    cos_m = np.cos(theta[:, M_SITES])
    v_m = vector[:, M_SITES]
    # H_ab = pi_a(delta_ab-pi_b) sin(m_a)sin(m_b)
    #        + delta_ab(1[a=y]-pi_a)cos(m_a).
    sin_v = sin_m * v_m
    weighted = np.sum(probs * sin_v, axis=1, keepdims=True, dtype=np.float64)
    hv_m = probs * sin_m * (sin_v - weighted) + (indicator - probs) * cos_m * v_m
    out = np.zeros_like(theta, dtype=np.float64)
    out[:, M_SITES] = hv_m
    return array_le(out, "<f8")


def energy(
    theta: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    intervention: Intervention = Intervention(),
    nudge_lambda: float = 0.0,
) -> np.ndarray:
    theta = array_le(theta, "<f8")
    body_only = theta.shape[1] == N_BODY
    if theta.shape not in ((batch.size, N_BODY), (batch.size, N_TOTAL)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "theta batch shape")
    fc, fs = semantic_values(params, batch)
    wtilde = world_values(batch, intervention)
    value = np.zeros(batch.size, dtype=np.float64)
    k64 = np.float64(K)
    for i, j in BODY_EDGES:
        if allowed_body_edge((i, j), intervention):
            value -= k64 * np.cos(theta[:, i] - theta[:, j])
    for local, site in enumerate(E_SITES):
        value -= fc[:, local] * np.cos(theta[:, site])
        value -= fs[:, local] * np.sin(theta[:, site])
    for local, site in enumerate(W_SITES):
        value -= wtilde[:, local] * np.cos(theta[:, site])
    if not body_only and not intervention.mouth_cut:
        readouts = mouth_readout_indices(batch.size, intervention)
        for action in range(2):
            mouth = 22 + action
            for r in range(4):
                delta = theta[:, mouth] - theta[np.arange(batch.size), readouts[:, r]]
                value -= params.J[action, r] * np.cos(delta)
                value -= params.J[action, 4 + r] * np.sin(delta)
        if nudge_lambda != 0.0:
            value += np.float64(nudge_lambda) * task_cost(theta, batch.label)
    elif nudge_lambda != 0.0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nudge without mouth")
    if not np.all(np.isfinite(value)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nonfinite energy")
    return array_le(value, "<f8")


def grad_theta(
    theta: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    intervention: Intervention = Intervention(),
    nudge_lambda: float = 0.0,
) -> np.ndarray:
    theta = array_le(theta, "<f8")
    body_only = theta.shape[1] == N_BODY
    grad = np.zeros_like(theta, dtype=np.float64)
    fc, fs = semantic_values(params, batch)
    wtilde = world_values(batch, intervention)
    k64 = np.float64(K)
    for i, j in BODY_EDGES:
        if allowed_body_edge((i, j), intervention):
            force = k64 * np.sin(theta[:, i] - theta[:, j])
            grad[:, i] += force
            grad[:, j] -= force
    for local, site in enumerate(E_SITES):
        grad[:, site] += fc[:, local] * np.sin(theta[:, site]) - fs[:, local] * np.cos(theta[:, site])
    for local, site in enumerate(W_SITES):
        grad[:, site] += wtilde[:, local] * np.sin(theta[:, site])
    if not body_only and not intervention.mouth_cut:
        readouts = mouth_readout_indices(batch.size, intervention)
        rows = np.arange(batch.size)
        for action in range(2):
            mouth = 22 + action
            for r in range(4):
                readout = readouts[:, r]
                delta = theta[:, mouth] - theta[rows, readout]
                force = params.J[action, r] * np.sin(delta) - params.J[action, 4 + r] * np.cos(delta)
                grad[:, mouth] += force
                grad[rows, readout] -= force
        if nudge_lambda != 0.0:
            grad += np.float64(nudge_lambda) * task_cost_grad(theta, batch.label)
    elif nudge_lambda != 0.0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nudge without mouth")
    if not np.all(np.isfinite(grad)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nonfinite theta gradient")
    return array_le(grad, "<f8")


def hessian_vector(
    theta: np.ndarray,
    vector: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    intervention: Intervention = Intervention(),
    nudge_lambda: float = 0.0,
) -> np.ndarray:
    theta = array_le(theta, "<f8")
    vector = array_le(vector, "<f8")
    if theta.shape != vector.shape:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "HVP shape")
    body_only = theta.shape[1] == N_BODY
    out = np.zeros_like(theta, dtype=np.float64)
    fc, fs = semantic_values(params, batch)
    wtilde = world_values(batch, intervention)
    k64 = np.float64(K)
    for i, j in BODY_EDGES:
        if allowed_body_edge((i, j), intervention):
            delta_v = vector[:, i] - vector[:, j]
            value = k64 * np.cos(theta[:, i] - theta[:, j]) * delta_v
            out[:, i] += value
            out[:, j] -= value
    for local, site in enumerate(E_SITES):
        diag = fc[:, local] * np.cos(theta[:, site]) + fs[:, local] * np.sin(theta[:, site])
        out[:, site] += diag * vector[:, site]
    for local, site in enumerate(W_SITES):
        out[:, site] += wtilde[:, local] * np.cos(theta[:, site]) * vector[:, site]
    if not body_only and not intervention.mouth_cut:
        readouts = mouth_readout_indices(batch.size, intervention)
        rows = np.arange(batch.size)
        for action in range(2):
            mouth = 22 + action
            for r in range(4):
                readout = readouts[:, r]
                delta = theta[:, mouth] - theta[rows, readout]
                stiffness = params.J[action, r] * np.cos(delta) + params.J[action, 4 + r] * np.sin(delta)
                value = stiffness * (vector[:, mouth] - vector[rows, readout])
                out[:, mouth] += value
                out[rows, readout] -= value
        if nudge_lambda != 0.0:
            out += np.float64(nudge_lambda) * task_cost_hvp(theta, batch.label, vector)
    elif nudge_lambda != 0.0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nudge without mouth")
    if not np.all(np.isfinite(out)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nonfinite HVP")
    return array_le(out, "<f8")


def settle_step_size(K: float) -> np.float64:
    return np.float64(0.20) / (np.float64(4.0) * np.float64(K) + np.float64(5.0) + np.float64(1e-12))


def settle(
    theta_start: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    *,
    intervention: Intervention = Intervention(),
    nudge_lambda: float = 0.0,
    call_identity: Mapping[str, Any] | None = None,
    require_select_endpoint: bool = False,
    store_tape: bool = False,
) -> SettleResult:
    theta = array_le(theta_start.copy(), "<f8")
    initial_theta = theta.copy()
    final_identity = (
        ACTIVE_MANIFEST_CURSOR.consume(call_identity) if ACTIVE_MANIFEST_CURSOR is not None else dict(call_identity or {})
    )
    if depth < 0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "negative depth")
    eta = settle_step_size(K)
    energy_rows: list[np.ndarray] = [energy(theta, params, batch, K, intervention, nudge_lambda)]
    tape_rows: list[np.ndarray] | None = [theta.copy()] if store_tape else None
    first_failure: dict[str, Any] | None = None
    for step in range(depth):
        grad = grad_theta(theta, params, batch, K, intervention, nudge_lambda)
        theta_next = array_le(theta - eta * grad, "<f8")
        next_energy = energy(theta_next, params, batch, K, intervention, nudge_lambda)
        bad = np.flatnonzero(next_energy > energy_rows[-1] + SETTLE_ENERGY_TOL)
        if len(bad) and first_failure is None:
            first_failure = {"kind": "energy-ascent", "episode": int(bad[0]), "step": step}
        theta = theta_next
        energy_rows.append(next_energy)
        if tape_rows is not None:
            tape_rows.append(theta.copy())
    energies = array_le(np.stack(energy_rows, axis=1), "<f8")
    endpoint = grad_theta(theta, params, batch, K, intervention, nudge_lambda)
    endpoint_norms = array_le(np.max(np.abs(endpoint), axis=1), "<f8")
    summaries: dict[str, float] | None = None
    if require_select_endpoint:
        if batch.split != "SELECT" or batch.size != 256:
            if first_failure is None:
                first_failure = {
                    "kind": "endpoint-rule-batch",
                    "split": batch.split,
                    "episodes": batch.size,
                }
        else:
            ordered = np.sort(endpoint_norms.copy(), kind="stable")
            median = np.float64(ordered[127] + ordered[128]) / np.float64(2.0)
            p99 = ordered[253]
            summaries = {"median": float(median), "p99": float(p99)}
            if (median > SELECT_MEDIAN_MAX or p99 > SELECT_P99_MAX) and first_failure is None:
                first_failure = {
                    "kind": "endpoint-bound",
                    "median": float(median),
                    "p99": float(p99),
                }
    receipt = {
        "identity": final_identity,
        "intervention": intervention.name(),
        "K": float(K),
        "depth": int(depth),
        "nudge_lambda": float(nudge_lambda),
        "energy_shape": list(energies.shape),
        "energy_sha256": array_sha256(energies, "<f8"),
        "energy_min": float(np.min(energies)),
        "energy_max": float(np.max(energies)),
        "endpoint_norm_shape": list(endpoint_norms.shape),
        "endpoint_norm_sha256": array_sha256(endpoint_norms, "<f8"),
        "endpoint_summaries": summaries,
        "first_failure": first_failure,
        "theta_sha256": array_sha256(theta, "<f8"),
        "theta_start_sha256": array_sha256(initial_theta, "<f8"),
        "parameter_hashes": params.hashes(),
        "batch_hashes": {
            "x": array_sha256(batch.x, "<f8"),
            "noise": array_sha256(batch.noise, "<f8"),
            "layout": array_sha256(batch.layout, "<i8"),
            "label": array_sha256(batch.label, "<i8"),
            "target": array_sha256(batch.target, "<i8"),
            "pair_rank": array_sha256(batch.pair_rank, "<i8"),
        },
    }
    tape = array_le(np.stack(tape_rows, axis=0), "<f8") if tape_rows is not None else None
    if tape is not None:
        receipt["tape_shape"] = list(tape.shape)
        receipt["tape_sha256"] = array_sha256(tape, "<f8")
    if ACTIVE_ARRAY_STORE is not None:
        if ACTIVE_DEFER_ARTIFACT_IO:
            DEFERRED_SETTLE_WRITES.append(
                (receipt, energies, endpoint_norms, theta, initial_theta, params.P, params.J)
            )
        else:
            persist_settle_arrays(
                receipt, energies, endpoint_norms, theta, initial_theta, params.P, params.J
            )
    if ACTIVE_CALL_RECEIPTS is not None:
        # Keep this exact object so a GB deferred flush, performed outside the
        # timer boundary, closes the receipt already placed in call order.
        ACTIVE_CALL_RECEIPTS.append(receipt)
    if first_failure is not None:
        token = "RIG-INVALID-PROVENANCE" if first_failure["kind"] == "endpoint-rule-batch" else "RIG-INVALID-SETTLE"
        raise RigInvalid(token, f"settle failure {first_failure}", receipt=receipt)
    return SettleResult(theta, endpoint_norms, energies, tape, receipt)


def sufficient_statistics(theta: np.ndarray, batch: BatchInput) -> PhysicsParams:
    if theta.shape != (batch.size, N_TOTAL):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "sufficient-statistic shape")
    p_stats = np.empty((12, 48), dtype=np.float64)
    for row in range(6):
        p_stats[row] = np.mean(-batch.x * np.cos(theta[:, row])[:, None], axis=0, dtype=np.float64)
    for row in range(6, 12):
        p_stats[row] = np.mean(-batch.x * np.sin(theta[:, row - 6])[:, None], axis=0, dtype=np.float64)
    j_stats = np.empty((2, 8), dtype=np.float64)
    for action in range(2):
        mouth = 22 + action
        for r, readout in enumerate(R_SITES):
            delta = theta[:, mouth] - theta[:, readout]
            j_stats[action, r] = np.mean(-np.cos(delta), dtype=np.float64)
            j_stats[action, 4 + r] = np.mean(-np.sin(delta), dtype=np.float64)
    return PhysicsParams(array_le(p_stats, "<f8"), array_le(j_stats, "<f8"))


def mixed_parameter_vjp(
    theta: np.ndarray,
    adjoint: np.ndarray,
    batch: BatchInput,
) -> PhysicsParams:
    if theta.shape != (batch.size, N_TOTAL) or adjoint.shape != theta.shape:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "mixed VJP shape")
    p_grad = np.empty((12, 48), dtype=np.float64)
    for row in range(6):
        weights = adjoint[:, row] * np.sin(theta[:, row])
        p_grad[row] = np.sum(weights[:, None] * batch.x, axis=0, dtype=np.float64)
    for row in range(6, 12):
        site = row - 6
        weights = -adjoint[:, site] * np.cos(theta[:, site])
        p_grad[row] = np.sum(weights[:, None] * batch.x, axis=0, dtype=np.float64)
    j_grad = np.empty((2, 8), dtype=np.float64)
    for action in range(2):
        mouth = 22 + action
        for r, readout in enumerate(R_SITES):
            delta = theta[:, mouth] - theta[:, readout]
            a_diff = adjoint[:, mouth] - adjoint[:, readout]
            j_grad[action, r] = np.sum(a_diff * np.sin(delta), dtype=np.float64)
            j_grad[action, 4 + r] = np.sum(-a_diff * np.cos(delta), dtype=np.float64)
    return PhysicsParams(array_le(p_grad, "<f8"), array_le(j_grad, "<f8"))


def bptt_gradient_from_tape(
    tape: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    *,
    terminal_adjoint: np.ndarray | None = None,
) -> PhysicsParams:
    tape = array_le(tape, "<f8")
    if tape.ndim != 3 or tape.shape[1:] != (batch.size, N_TOTAL):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "BPTT tape")
    eta = settle_step_size(K)
    if terminal_adjoint is None:
        adjoint = task_cost_grad(tape[-1], batch.label) / np.float64(batch.size)
    else:
        adjoint = array_le(terminal_adjoint, "<f8")
        if adjoint.shape != (batch.size, N_TOTAL) or not np.all(np.isfinite(adjoint)):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "BPTT terminal adjoint")
    p_grad = np.zeros_like(params.P, dtype=np.float64)
    j_grad = np.zeros_like(params.J, dtype=np.float64)
    for step in range(tape.shape[0] - 2, -1, -1):
        theta = tape[step]
        mixed = mixed_parameter_vjp(theta, adjoint, batch)
        p_grad -= eta * mixed.P
        j_grad -= eta * mixed.J
        adjoint = array_le(adjoint - eta * hessian_vector(theta, adjoint, params, batch, K), "<f8")
    if not np.all(np.isfinite(p_grad)) or not np.all(np.isfinite(j_grad)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nonfinite BPTT gradient")
    return PhysicsParams(array_le(p_grad, "<f8"), array_le(j_grad, "<f8"))


def bptt_gradient(
    theta0: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    *,
    call_identity: Mapping[str, Any] | None = None,
    require_select_endpoint: bool = False,
) -> tuple[PhysicsParams, SettleResult]:
    result = settle(
        expand_theta0(theta0, batch.size),
        params,
        batch,
        K,
        depth,
        call_identity=call_identity,
        require_select_endpoint=require_select_endpoint,
        store_tape=True,
    )
    if result.tape is None:
        raise AssertionError("BPTT tape missing")
    return bptt_gradient_from_tape(result.tape, params, batch, K), result


def ep_gradient(
    theta0: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    beta: float,
    *,
    identity_base: Mapping[str, Any] | None = None,
    literal_zero_cost: bool = False,
    require_select_endpoint: bool = False,
) -> tuple[PhysicsParams, tuple[SettleResult, SettleResult, SettleResult]]:
    base = dict(identity_base or {})
    free = settle(
        expand_theta0(theta0, batch.size),
        params,
        batch,
        K,
        depth,
        call_identity={**base, "nudge_sign": "free"},
        require_select_endpoint=require_select_endpoint,
    )
    if literal_zero_cost:
        plus = settle(
            free.theta,
            params,
            batch,
            K,
            depth,
            call_identity={**base, "nudge_sign": "+"},
            require_select_endpoint=require_select_endpoint,
        )
        minus = settle(
            free.theta,
            params,
            batch,
            K,
            depth,
            call_identity={**base, "nudge_sign": "-"},
            require_select_endpoint=require_select_endpoint,
        )
    else:
        plus = settle(
            free.theta,
            params,
            batch,
            K,
            depth,
            nudge_lambda=float(beta),
            call_identity={**base, "nudge_sign": "+"},
            require_select_endpoint=require_select_endpoint,
        )
        minus = settle(
            free.theta,
            params,
            batch,
            K,
            depth,
            nudge_lambda=-float(beta),
            call_identity={**base, "nudge_sign": "-"},
            require_select_endpoint=require_select_endpoint,
        )
    plus_stat = sufficient_statistics(plus.theta, batch)
    minus_stat = sufficient_statistics(minus.theta, batch)
    scale = np.float64(1.0) / (np.float64(2.0) * np.float64(beta))
    gradient = PhysicsParams(
        array_le((plus_stat.P - minus_stat.P) * scale, "<f8"),
        array_le((plus_stat.J - minus_stat.J) * scale, "<f8"),
    )
    if literal_zero_cost:
        if not np.array_equal(plus.theta, minus.theta):
            raise RigInvalid("RIG-INVALID-LOCAL-GRADIENT", "literal-zero plus/minus states differ")
    return gradient, (free, plus, minus)


def project_rows_unit(value: np.ndarray) -> np.ndarray:
    value = array_le(value, "<f8")
    norms = np.linalg.norm(value, axis=1, keepdims=True)
    scales = np.maximum(np.float64(1.0), norms)
    return array_le(value / scales, "<f8")


def update_physics(
    params: PhysicsParams,
    gradient: PhysicsParams,
    lr: float,
    *,
    train_ear: bool,
    train_mouth: bool,
) -> PhysicsParams:
    p = params.P.copy()
    j = params.J.copy()
    if train_ear:
        p = project_rows_unit(p - np.float64(lr) * (gradient.P + np.float64(1e-4) * p))
    if train_mouth:
        j = project_rows_unit(j - np.float64(lr) * (gradient.J + np.float64(1e-4) * j))
    return PhysicsParams(array_le(p, "<f8"), array_le(j, "<f8"))


def persist_parameter_checkpoint(label: str, params: PhysicsParams) -> dict[str, Any]:
    record: dict[str, Any] = {"kind": "parameter-checkpoint", "label": label, "hashes": params.hashes()}
    if ACTIVE_ARRAY_STORE is not None:
        refs = {
            "P": ACTIVE_ARRAY_STORE.write(f"checkpoint-{label}-P", params.P, "<f8"),
            "J": ACTIVE_ARRAY_STORE.write(f"checkpoint-{label}-J", params.J, "<f8"),
        }
        record["raw_arrays"] = refs
        record["bundle_bytes"] = 0
    return record


def task_loss_left_fold(theta: np.ndarray, labels: np.ndarray) -> np.float64:
    costs = task_cost(theta, labels)
    total = np.float64(0.0)
    for value in costs:
        total = np.float64(total + np.float64(value))
    return np.float64(total / np.float64(len(costs)))


def actions_from_logits(
    logits: np.ndarray, pair_rank: np.ndarray, policy: Mapping[str, Any] | None = None
) -> np.ndarray:
    policy = production_policy("G0A", policy)
    if policy["nonphysical_tie"] != "pair-rank-mod-2":
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "tie policy")
    logits = array_le(logits, "<f8")
    if not np.all(np.isfinite(logits)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nonfinite logits")
    actions = np.where(logits[:, 1] > logits[:, 0], 1, 0).astype(np.int64)
    equal = logits[:, 0] == logits[:, 1]
    actions[equal] = array_le(pair_rank, "<i8")[equal] % 2
    return array_le(actions, "<i8")


def action_metrics(actions: np.ndarray, batch: BatchInput) -> dict[str, float]:
    actions = array_le(actions, "<i8")
    if actions.shape != (batch.size,) or batch.size % 4 != 0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "action metric shape")
    cube = actions.reshape(batch.size // 4, 2, 2)
    target_success = 0
    for pair in range(cube.shape[0]):
        for layout in (0, 1):
            target_success += int(cube[pair, 0, layout] == layout and cube[pair, 1, layout] == 1 - layout)
    layout_success = 0
    for pair in range(cube.shape[0]):
        for target in (0, 1):
            layout_success += int(cube[pair, target, 0] == target and cube[pair, target, 1] == 1 - target)
    denom = np.float64(2 * cube.shape[0])
    target_flip = np.float64(target_success) / denom
    layout_flip = np.float64(layout_success) / denom
    accuracy = np.float64(np.count_nonzero(actions == batch.label)) / np.float64(batch.size)
    return {
        "A": float(accuracy),
        "T": float(target_flip),
        "Q": float(layout_flip),
        "F": float(min(target_flip, layout_flip)),
    }


def score_physics(
    theta0: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    *,
    intervention: Intervention = Intervention(),
    call_identity: Mapping[str, Any] | None = None,
    require_select_endpoint: bool = False,
) -> tuple[dict[str, float], np.ndarray, SettleResult]:
    result = settle(
        expand_theta0(theta0, batch.size, body_only=intervention.mouth_cut),
        params,
        batch,
        K,
        depth,
        intervention=intervention,
        call_identity=call_identity,
        require_select_endpoint=require_select_endpoint,
    )
    if intervention.mouth_cut:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "mouth-cut has no action score")
    logits = task_logits(result.theta)
    actions = actions_from_logits(logits, batch.pair_rank)
    metrics = action_metrics(actions, batch)
    metrics["L"] = float(task_loss_left_fold(result.theta, batch.label))
    return metrics, actions, result


def d0_actions(theta0: np.ndarray, batch: BatchInput) -> np.ndarray:
    logits = np.broadcast_to(np.cos(theta0[M_SITES]), (batch.size, 2)).copy()
    return actions_from_logits(logits, batch.pair_rank)


def off_actions(batch: BatchInput) -> np.ndarray:
    return array_le(batch.pair_rank % 2, "<i8")


def validate_off_d0(theta0: np.ndarray, batch: BatchInput) -> dict[str, Any]:
    off = action_metrics(off_actions(batch), batch)
    d0 = action_metrics(d0_actions(theta0, batch), batch)
    for name, metrics in (("OFF", off), ("D0", d0)):
        if metrics["A"] != 0.5 or metrics["T"] != 0.0 or metrics["Q"] != 0.0 or metrics["F"] != 0.0:
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", f"{name} paired identity")
    return {"OFF": off, "D0": d0}


def ear_coordinate_ids() -> tuple[tuple[int, int], ...]:
    ids: list[tuple[int, int]] = []
    for row in range(12):
        slot = row % 3
        token = TOKEN_INDEX[f"A{row % 4}"]
        ids.append((row, 16 * slot + token))
        slot = (row + 1) % 3
        token = TOKEN_INDEX[f"T{(row + 1) % 4}"]
        ids.append((row, 16 * slot + token))
    for row in range(4):
        slot = (row + 2) % 3
        ids.append((row, 16 * slot + TOKEN_INDEX[f"V{row}"]))
    for row in range(4, 8):
        slot = (row + 2) % 3
        ids.append((row, 16 * slot + TOKEN_INDEX[f"S{row - 4}"]))
    if len(ids) != 32 or len(set(ids)) != 32:
        raise RigInvalid("RIG-INVALID-SCHEDULER", "ear coordinate ids")
    return tuple(ids)


def mouth_coordinate_ids() -> tuple[tuple[int, int], ...]:
    # Reviewed traversal: action outer; Jc then Js; readout site inner.
    ids = tuple((action, offset + r) for action in range(2) for offset in (0, 4) for r in range(4))
    if len(ids) != 16 or len(set(ids)) != 16:
        raise RigInvalid("RIG-INVALID-SCHEDULER", "mouth coordinate ids")
    return ids


def coordinate_id_receipt() -> dict[str, Any]:
    ear = array_le(ear_coordinate_ids(), "<i8")
    mouth = array_le(mouth_coordinate_ids(), "<i8")
    return {
        "ear": ear.tolist(),
        "ear_sha256": array_sha256(ear, "<i8"),
        "mouth": mouth.tolist(),
        "mouth_sha256": array_sha256(mouth, "<i8"),
    }


def five_point_gradient(
    theta0: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    *,
    ear_ids: Sequence[tuple[int, int]] = (),
    mouth_ids: Sequence[tuple[int, int]] = (),
    h: float = float(FD_H),
    require_select_endpoint: bool = False,
    identity_base: Mapping[str, Any] | None = None,
) -> PhysicsParams:
    if np.float64(h) != FD_H:
        raise RigInvalid("RIG-INVALID-SCHEDULER", "FD h")
    p_grad = np.zeros_like(params.P)
    j_grad = np.zeros_like(params.J)
    coefficients = (-2, -1, 1, 2)
    weights = (1.0, -8.0, 8.0, -1.0)
    pristine = params.hashes()
    base = dict(identity_base or {})
    for block, ids in (("ear", ear_ids), ("mouth", mouth_ids)):
        for coordinate_index, coordinate in enumerate(ids):
            values: list[np.float64] = []
            for coefficient in coefficients:
                trial = params.clone()
                if block == "ear":
                    trial.P[coordinate] += np.float64(coefficient) * np.float64(h)
                else:
                    trial.J[coordinate] += np.float64(coefficient) * np.float64(h)
                result = settle(
                    expand_theta0(theta0, batch.size),
                    trial,
                    batch,
                    K,
                    depth,
                    call_identity={
                        **base,
                        "coordinate": [block, *coordinate],
                        "fd_coefficient": coefficient,
                        "nudge_sign": "free",
                    },
                    require_select_endpoint=require_select_endpoint,
                )
                values.append(task_loss_left_fold(result.theta, batch.label))
            derivative = (
                np.float64(weights[0]) * values[0]
                + np.float64(weights[1]) * values[1]
                + np.float64(weights[2]) * values[2]
                + np.float64(weights[3]) * values[3]
            ) / (np.float64(12.0) * np.float64(h))
            if block == "ear":
                p_grad[coordinate] = derivative
            else:
                j_grad[coordinate] = derivative
            if params.hashes() != pristine:
                raise RigInvalid("RIG-INVALID-SCHEDULER", f"FD restore {block}/{coordinate_index}")
    return PhysicsParams(array_le(p_grad, "<f8"), array_le(j_grad, "<f8"))


def vector_norm(value: np.ndarray) -> np.float64:
    value = array_le(value, "<f8")
    return np.sqrt(np.sum(value * value, dtype=np.float64))


def sign_vector(value: np.ndarray) -> np.ndarray:
    value = array_le(value, "<f8")
    out = np.zeros(value.shape, dtype=np.int64)
    out[value < 0.0] = -1
    out[value > 0.0] = 1
    return array_le(out, "<i8")


def compare_gradient_block(candidate: np.ndarray, reference: np.ndarray) -> dict[str, float]:
    candidate = array_le(candidate, "<f8")
    reference = array_le(reference, "<f8")
    if candidate.shape != reference.shape or candidate.ndim != 1 or not np.all(np.isfinite(candidate)) or not np.all(
        np.isfinite(reference)
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "gradient comparator input")
    nc = vector_norm(candidate)
    nr = vector_norm(reference)
    if nc <= 0.0 or nr <= 0.0:
        # A zero block is an ordinary fail-closed gate result, not a JSON-
        # hostile NaN/Inf provenance failure.  The explicit norms retain the
        # reason the comparator failed.
        cosine = np.float64(0.0)
    else:
        cosine = np.sum(candidate * reference, dtype=np.float64) / (nc * nr)
    rel = vector_norm(candidate - reference) / nr if nr > 0.0 else np.float64(0.0)
    sign = np.float64(np.count_nonzero(sign_vector(candidate) == sign_vector(reference))) / np.float64(len(candidate))
    return {
        "candidate_norm": float(nc),
        "reference_norm": float(nr),
        "cosine": float(cosine),
        "relative_l2": float(rel),
        "sign_agreement": float(sign),
    }


def gradient_blocks(gradient: PhysicsParams) -> tuple[np.ndarray, np.ndarray]:
    ear = array_le([gradient.P[index] for index in ear_coordinate_ids()], "<f8")
    mouth = array_le([gradient.J[index] for index in mouth_coordinate_ids()], "<f8")
    return ear, mouth


def gradient_block_receipt(label: str, gradient: PhysicsParams) -> dict[str, Any]:
    ear, mouth = gradient_blocks(gradient)
    receipt: dict[str, Any] = {
        "coordinate_ids": coordinate_id_receipt(),
        "ear_shape": list(ear.shape),
        "mouth_shape": list(mouth.shape),
        "ear_sha256": array_sha256(ear, "<f8"),
        "mouth_sha256": array_sha256(mouth, "<f8"),
    }
    if ACTIVE_ARRAY_STORE is not None:
        receipt["raw_arrays"] = {
            "ear": ACTIVE_ARRAY_STORE.write(f"gradient-{label}-ear", ear, "<f8"),
            "mouth": ACTIVE_ARRAY_STORE.write(f"gradient-{label}-mouth", mouth, "<f8"),
        }
    return receipt


def comparator_pass(
    candidate: np.ndarray,
    reference: np.ndarray,
    kind: str,
    policy: Mapping[str, Any] | None = None,
) -> tuple[bool, dict[str, float]]:
    policy = production_policy("G2R", policy)
    if (
        policy["block_mode"] != "separate"
        or policy["relative_denominator"] != "reference"
        or not policy["mouth_block"]
        or not policy["ep_fd_comparison"]
        or policy["cosine_epsilon"] != 0.0
        or policy["drop_zero_coordinates"]
        or policy["bptt_fd_operator"] != ">="
        or policy["reference_norm_operator"] != ">"
        or policy["sign_zero"] != 0
    ):
        raise RigInvalid("RIG-INVALID-SCHEDULER", "gradient comparator policy")
    metrics = compare_gradient_block(candidate, reference)
    if kind == "BPTT-FD":
        passed = (
            metrics["reference_norm"] > G2_REFERENCE_NORM
            and metrics["candidate_norm"] > 0.0
            and metrics["cosine"] >= G2_BPTT_FD_COSINE
            and metrics["relative_l2"] <= G2_BPTT_FD_RELATIVE
            and metrics["sign_agreement"] >= G2_BPTT_FD_SIGN
        )
    elif kind in ("EP-BPTT", "EP-FD"):
        passed = (
            metrics["reference_norm"] > G2_REFERENCE_NORM
            and metrics["candidate_norm"] > 0.0
            and metrics["cosine"] >= G2_EP_COSINE
            and metrics["relative_l2"] <= G2_EP_RELATIVE
            and metrics["sign_agreement"] >= G2_EP_SIGN
        )
    else:
        raise ValueError(kind)
    return bool(passed), metrics


# ---------------------------------------------------------------------------
# Exact nonphysical baselines and one-winner selection
# ---------------------------------------------------------------------------


@dataclass
class BaselineModel:
    family: str
    params: dict[str, np.ndarray]

    def clone(self) -> "BaselineModel":
        return BaselineModel(self.family, {key: array_le(value.copy(), "<f8") for key, value in self.params.items()})

    def hashes(self) -> dict[str, str]:
        return {key: array_sha256(value, "<f8") for key, value in sorted(self.params.items())}


def glorot_uniform(rng: np.random.Generator, fan_out: int, fan_in: int) -> np.ndarray:
    limit = np.float64(math.sqrt(6.0 / float(fan_in + fan_out)))
    return array_le(rng.uniform(-limit, limit, size=(fan_out, fan_in)), "<f8")


def initialize_baseline(family: str, model_seed: int, u: int) -> tuple[BaselineModel, dict[str, Any]]:
    if family not in BASELINE_FAMILIES or u not in BASELINE_US:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline initialization identity")
    rng = np.random.Generator(np.random.PCG64(component_seed(model_seed, 8, u)))
    raw_hashes: dict[str, str] = {}
    if family == "DIRECT":
        params = {"W": glorot_uniform(rng, 2, 64), "b": np.zeros(2, dtype=np.float64)}
    elif family == "MLP":
        params = {
            "W1": glorot_uniform(rng, 64, 64),
            "b1": np.zeros(64, dtype=np.float64),
            "W2": glorot_uniform(rng, 64, 64),
            "b2": np.zeros(64, dtype=np.float64),
            "W3": glorot_uniform(rng, 2, 64),
            "b3": np.zeros(2, dtype=np.float64),
        }
    elif family == "LINEAR-BYPASS":
        raw_p = array_le(rng.standard_normal(size=(12, 48), dtype=np.float64), "<f8")
        raw_hashes["P_raw"] = array_sha256(raw_p, "<f8")
        params = {
            "P": normalize_rows(raw_p, 0.10),
            "W": glorot_uniform(rng, 2, 16),
            "b": np.zeros(2, dtype=np.float64),
        }
    else:
        params = {"W": glorot_uniform(rng, 2, 304), "b": np.zeros(2, dtype=np.float64)}
    model = BaselineModel(family, {key: array_le(value, "<f8") for key, value in params.items()})
    return model, {
        "family": family,
        "model_seed": model_seed,
        "u": u,
        "seed": component_seed(model_seed, 8, u),
        "raw_hashes": raw_hashes,
        "normalized_hashes": model.hashes(),
        "shapes": {key: list(value.shape) for key, value in sorted(model.params.items())},
    }


def baseline_features(
    batch: BatchInput,
    p_b: np.ndarray | None = None,
    policy: Mapping[str, Any] | None = None,
) -> tuple[np.ndarray, dict[str, Any]]:
    policy = production_policy("G0A", policy)
    if (
        policy["z_raw_nu_e_columns"] != 12
        or policy["z_bi_order"] != "j-fast"
        or policy["z_lb_shape"] != [256, 16]
        or not policy["baseline_feature_hash"]
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "baseline feature policy")
    nu_e = batch.noise[:, :12]
    wtilde = WORLD_FIELD[batch.layout] + batch.noise[:, 12:16]
    sensory = array_le(np.concatenate((batch.x, nu_e), axis=1), "<f8")
    z_raw = array_le(np.concatenate((sensory, wtilde), axis=1), "<f8")
    interaction = array_le((sensory[:, :, None] * wtilde[:, None, :]).reshape(batch.size, 240), "<f8")
    z_bi = array_le(np.concatenate((sensory, wtilde, interaction), axis=1), "<f8")
    outputs: dict[str, np.ndarray] = {"s": sensory, "z_raw": z_raw, "z_BI": z_bi}
    if p_b is not None:
        p_b = array_le(p_b, "<f8")
        if p_b.shape != (12, 48):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "linear-bypass P shape")
        z_lb = array_le(np.concatenate((batch.x @ p_b.T + nu_e, wtilde), axis=1), "<f8")
        outputs["z_LB"] = z_lb
    expected_shapes = {"s": (batch.size, 60), "z_raw": (batch.size, 64), "z_BI": (batch.size, 304)}
    if p_b is not None:
        expected_shapes["z_LB"] = (batch.size, 16)
    for name, shape in expected_shapes.items():
        if outputs[name].shape != shape:
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", f"feature shape {name}")
    hashes = {
        "x": array_sha256(batch.x, "<f8"),
        "pair_noise": array_sha256(batch.noise.reshape(batch.size // 4, 4, 16)[:, 0, :], "<f8"),
        "episode_noise": array_sha256(batch.noise, "<f8"),
        "w_tilde": array_sha256(wtilde, "<f8"),
        **{name: array_sha256(value, "<f8") for name, value in outputs.items()},
    }
    if p_b is not None:
        hashes["P_b"] = array_sha256(p_b, "<f8")
    return outputs.get("z_LB", z_raw), {"arrays": outputs, "hashes": hashes, "shapes": expected_shapes}


def baseline_forward(model: BaselineModel, batch: BatchInput) -> tuple[np.ndarray, dict[str, np.ndarray]]:
    if model.family == "DIRECT":
        features, _ = baseline_features(batch)
        logits = features @ model.params["W"].T + model.params["b"]
        cache = {"input": features}
    elif model.family == "MLP":
        features, _ = baseline_features(batch)
        h1_pre = features @ model.params["W1"].T + model.params["b1"]
        # Reviewed convention: ReLU(0)=0 and its analytic derivative at zero is 0.
        h1 = np.maximum(h1_pre, np.float64(0.0))
        h2_pre = h1 @ model.params["W2"].T + model.params["b2"]
        h2 = np.maximum(h2_pre, np.float64(0.0))
        logits = h2 @ model.params["W3"].T + model.params["b3"]
        cache = {"input": features, "h1_pre": h1_pre, "h1": h1, "h2_pre": h2_pre, "h2": h2}
    elif model.family == "LINEAR-BYPASS":
        features, details = baseline_features(batch, model.params["P"])
        logits = features @ model.params["W"].T + model.params["b"]
        cache = {"input": features, "z_lb": details["arrays"]["z_LB"]}
    elif model.family == "BILINEAR":
        _, details = baseline_features(batch)
        features = details["arrays"]["z_BI"]
        logits = features @ model.params["W"].T + model.params["b"]
        cache = {"input": features}
    else:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"unknown baseline {model.family}")
    logits = array_le(logits, "<f8")
    if logits.shape != (batch.size, 2) or not np.all(np.isfinite(logits)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline logits")
    return logits, {key: array_le(value, "<f8") for key, value in cache.items()}


def cross_entropy_left_fold(logits: np.ndarray, labels: np.ndarray) -> np.float64:
    losses = stable_logsumexp2(logits) - logits[np.arange(len(labels)), labels]
    total = np.float64(0.0)
    for value in losses:
        total = np.float64(total + np.float64(value))
    return np.float64(total / np.float64(len(losses)))


def baseline_loss_gradient(model: BaselineModel, batch: BatchInput) -> tuple[np.float64, dict[str, np.ndarray]]:
    logits, cache = baseline_forward(model, batch)
    maximum = np.max(logits, axis=1, keepdims=True)
    exp_logits = np.exp(logits - maximum)
    probs = exp_logits / np.sum(exp_logits, axis=1, keepdims=True, dtype=np.float64)
    probs[np.arange(batch.size), batch.label] -= 1.0
    dlogits = probs / np.float64(batch.size)
    grads: dict[str, np.ndarray]
    if model.family in ("DIRECT", "BILINEAR"):
        grads = {
            "W": dlogits.T @ cache["input"],
            "b": np.sum(dlogits, axis=0, dtype=np.float64),
        }
    elif model.family == "MLP":
        grads = {
            "W3": dlogits.T @ cache["h2"],
            "b3": np.sum(dlogits, axis=0, dtype=np.float64),
        }
        dh2 = dlogits @ model.params["W3"]
        dh2_pre = dh2 * (cache["h2_pre"] > 0.0)
        grads["W2"] = dh2_pre.T @ cache["h1"]
        grads["b2"] = np.sum(dh2_pre, axis=0, dtype=np.float64)
        dh1 = dh2_pre @ model.params["W2"]
        dh1_pre = dh1 * (cache["h1_pre"] > 0.0)
        grads["W1"] = dh1_pre.T @ cache["input"]
        grads["b1"] = np.sum(dh1_pre, axis=0, dtype=np.float64)
    elif model.family == "LINEAR-BYPASS":
        grads = {
            "W": dlogits.T @ cache["input"],
            "b": np.sum(dlogits, axis=0, dtype=np.float64),
        }
        dz = dlogits @ model.params["W"]
        # Only the first 12 z_LB coordinates depend on P_b.
        grads["P"] = dz[:, :12].T @ batch.x
    else:
        raise AssertionError(model.family)
    result = {key: array_le(value, "<f8") for key, value in grads.items()}
    if set(result) != set(model.params) or any(not np.all(np.isfinite(value)) for value in result.values()):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline gradient")
    return cross_entropy_left_fold(logits, batch.label), result


def baseline_weight_keys(family: str) -> tuple[str, ...]:
    if family == "MLP":
        return ("W1", "W2", "W3")
    if family == "LINEAR-BYPASS":
        return ("P", "W")
    return ("W",)


def train_baseline(
    initial: BaselineModel,
    batch: BatchInput,
    lr: float,
    weight_decay: float,
    epochs: int = 200,
) -> tuple[BaselineModel, dict[str, Any]]:
    if production_policy("P")["baseline_optimizer"] != "classic-Adam":
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline optimizer policy")
    model = initial.clone()
    moments_m = {key: np.zeros_like(value) for key, value in model.params.items()}
    moments_v = {key: np.zeros_like(value) for key, value in model.params.items()}
    weight_keys = set(baseline_weight_keys(model.family))
    losses: list[float] = []
    beta1 = np.float64(0.9)
    beta2 = np.float64(0.999)
    epsilon = np.float64(1e-8)
    for epoch in range(1, epochs + 1):
        loss, grads = baseline_loss_gradient(model, batch)
        losses.append(float(loss))
        for key in model.params:
            grad = grads[key]
            if key in weight_keys:
                grad = grad + np.float64(weight_decay) * model.params[key]
            moments_m[key] = beta1 * moments_m[key] + (np.float64(1.0) - beta1) * grad
            moments_v[key] = beta2 * moments_v[key] + (np.float64(1.0) - beta2) * (grad * grad)
            mhat = moments_m[key] / (np.float64(1.0) - beta1 ** epoch)
            vhat = moments_v[key] / (np.float64(1.0) - beta2 ** epoch)
            model.params[key] = array_le(
                model.params[key] - np.float64(lr) * mhat / (np.sqrt(vhat) + epsilon), "<f8"
            )
        if model.family == "LINEAR-BYPASS":
            model.params["P"] = project_rows_unit(model.params["P"])
    checkpoint_refs: dict[str, Any] = {}
    if ACTIVE_ARRAY_STORE is not None:
        for key, value in sorted(model.params.items()):
            checkpoint_refs[key] = ACTIVE_ARRAY_STORE.write(
                f"baseline-{model.family}-final-{key}", value, "<f8"
            )
    return model, {
        "epochs": epochs,
        "loss_first": losses[0] if losses else None,
        "loss_last_update_batch": losses[-1] if losses else None,
        "final_hashes": model.hashes(),
        "moment_m_hashes": {key: array_sha256(value, "<f8") for key, value in sorted(moments_m.items())},
        "moment_v_hashes": {key: array_sha256(value, "<f8") for key, value in sorted(moments_v.items())},
        "checkpoint_raw_arrays": checkpoint_refs,
        "checkpoint_bundle_bytes": 0,
    }


def score_baseline(model: BaselineModel, batch: BatchInput) -> tuple[dict[str, float], np.ndarray, dict[str, Any]]:
    logits, _ = baseline_forward(model, batch)
    actions = actions_from_logits(logits, batch.pair_rank)
    metrics = action_metrics(actions, batch)
    metrics["L"] = float(cross_entropy_left_fold(logits, batch.label))
    _, features = baseline_features(batch, model.params.get("P"))
    logits_raw = None
    if ACTIVE_ARRAY_STORE is not None and not ACTIVE_DEFER_ARTIFACT_IO:
        logits_raw = ACTIVE_ARRAY_STORE.write(f"baseline-{model.family}-score-logits", logits, "<f8")
    return metrics, actions, {
        "logits_sha256": array_sha256(logits, "<f8"),
        "logits_raw": logits_raw,
        "actions_sha256": array_sha256(actions, "<i8"),
        "feature_hashes": features["hashes"],
    }


def float64_left_mean(values: Sequence[float]) -> np.float64:
    total = np.float64(0.0)
    for value in values:
        total = np.float64(total + np.float64(value))
    return np.float64(total / np.float64(len(values)))


def selection_tuple(
    candidate_id: int,
    per_seed: Sequence[Mapping[str, float]],
    policy: Mapping[str, Any] | None = None,
) -> tuple[np.float64, np.float64, np.float64, int]:
    policy = production_policy("G3", policy)
    if (
        policy["selection_fields"] != ["A", "F", "L", "id"]
        or policy["selection_order"] != ["A", "F", "L", "id"]
        or policy["selection_f_aggregation"] != "min"
        or policy["selection_epoch"] != "final"
        or policy["selection_tie"] != "lower-id"
        or policy["selection_scope"] != "global"
        or policy["selection_metric_scope"] != "coherent"
        or policy["selection_exact_ties"] != "single"
        or policy["selection_loss"] != "task-only"
    ):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "selection policy")
    if len(per_seed) != 3:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "selection seed count")
    mean_a = float64_left_mean([row["A"] for row in per_seed])
    min_f = np.float64(min(np.float64(row["F"]) for row in per_seed))
    mean_l = float64_left_mean([row["L"] for row in per_seed])
    return mean_a, min_f, np.float64(-mean_l), -int(candidate_id)


def select_one(
    score_table: Mapping[int, Sequence[Mapping[str, float]]], policy: Mapping[str, Any] | None = None
) -> tuple[int, dict[str, Any]]:
    policy = production_policy("G3", policy)
    if not score_table:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "empty selection")
    tuples = {int(cid): selection_tuple(int(cid), rows, policy) for cid, rows in score_table.items()}
    ordered = sorted(tuples, key=lambda cid: tuples[cid], reverse=True)
    winner = int(ordered[0])
    if ordered.count(winner) != 1:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "selection winner multiplicity")
    return winner, {
        "per_candidate": {
            str(cid): {
                "per_seed": [dict(row) for row in score_table[cid]],
                "tuple": [float(tuples[cid][0]), float(tuples[cid][1]), float(tuples[cid][2]), tuples[cid][3]],
            }
            for cid in sorted(score_table)
        },
        "ordering": ordered,
        "winner": winner,
        "table_sha256": sha256_bytes(canonical_json_bytes({str(k): list(v) for k, v in sorted(tuples.items())})),
    }


def train_physical(
    method: str,
    theta0: np.ndarray,
    initial: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    beta: float,
    lr: float,
    *,
    epochs: int,
    train_ear: bool,
    train_mouth: bool,
    identity_base: Mapping[str, Any] | None = None,
) -> tuple[PhysicsParams, list[dict[str, Any]]]:
    p_policy = production_policy("P")
    if p_policy["physical_optimizer"] != "projected-GD" or p_policy["training_gradient"] != "analytic":
        raise RigInvalid("RIG-INVALID-PROVENANCE", "physical optimizer/gradient policy")
    if method == "BPTT" and p_policy["reverse_mode"] != "manual-NumPy":
        raise RigInvalid("RIG-INVALID-PROVENANCE", "reverse-mode policy")
    params = initial.clone()
    receipts: list[dict[str, Any]] = []
    for epoch in range(epochs):
        identity = {**dict(identity_base or {}), "epoch": epoch}
        if method == "EP":
            gradient, calls = ep_gradient(theta0, params, batch, K, depth, beta, identity_base=identity)
            receipts.extend(call.receipt for call in calls)
        elif method == "BPTT":
            gradient, call = bptt_gradient(theta0, params, batch, K, depth, call_identity=identity)
            receipts.append(call.receipt)
        else:
            raise ValueError(method)
        params = update_physics(params, gradient, lr, train_ear=train_ear, train_mouth=train_mouth)
        receipts.append(
            persist_parameter_checkpoint(
                f"{method}-{dict(identity_base or {}).get('parent', 'candidate')}-"
                f"{dict(identity_base or {}).get('model_seed', 'seed')}-"
                f"{dict(identity_base or {}).get('candidate', 'cell')}-epoch-{epoch + 1}",
                params,
            )
        )
    return params, receipts


def scramble_matrix(matrix: np.ndarray, permutation: Sequence[int]) -> np.ndarray:
    if tuple(sorted(permutation)) != (0, 1, 2, 3):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "scramble permutation")
    result = array_le(matrix.copy(), "<f8")
    original = result.copy()
    for slot in range(3):
        for c in range(4):
            a_col = 16 * slot + TOKEN_INDEX[f"A{c}"]
            t_col = 16 * slot + TOKEN_INDEX[f"T{permutation[c]}"]
            result[:, a_col] = original[:, t_col]
            result[:, t_col] = original[:, a_col]
    return array_le(result, "<f8")


# ---------------------------------------------------------------------------
# Exact paired inference, Holm family, and scientific token routers
# ---------------------------------------------------------------------------


def f64_vector(values: Sequence[float]) -> np.ndarray:
    value = array_le(values, "<f8")
    if value.shape != (10,) or not np.all(np.isfinite(value)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "ten-seed vector")
    return value


def left_sum(values: np.ndarray) -> np.float64:
    total = np.float64(0.0)
    for value in f64_vector(values):
        total = np.float64(total + value)
    return total


def sign_permutation_q(
    difference: Sequence[float], policy: Mapping[str, Any] | None = None
) -> tuple[int, dict[str, Any]]:
    policy = production_policy("G3", policy)
    if policy["t_obs"] != "sum":
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "sign permutation policy")
    d = f64_vector(difference)
    observed = left_sum(d)
    q = 0
    sign_sums = np.empty(1024, dtype=np.float64)
    for mask in range(1024):
        total = np.float64(0.0)
        for index in range(10):
            term = d[index] if ((mask >> index) & 1) else -d[index]
            total = np.float64(total + term)
        sign_sums[mask] = total
        q += int(total >= observed)
    return q, {
        "observed": float(observed),
        "q": q,
        "p": float(np.float64(q) / np.float64(1024.0)),
        "pos": int(np.count_nonzero(d > 0.0)),
        "sign_sums_sha256": array_sha256(sign_sums, "<f8"),
    }


def core_delta(difference: Sequence[float], delta: float) -> tuple[bool, dict[str, Any]]:
    d = f64_vector(difference)
    total = left_sum(d)
    mean = np.float64(total / np.float64(10.0))
    pos = int(np.count_nonzero(d > 0.0))
    return bool(mean >= np.float64(delta) and pos >= SEED_COUNT_GATE), {"mean": float(mean), "pos": pos}


HYPOTHESIS_IDS = {"EAR": 0, "SEPARATION": 1, "MOUTH": 2, "COMPOSITE": 3}


def holm_family(
    q_by_hypothesis: Mapping[str, int], policy: Mapping[str, Any] | None = None
) -> tuple[dict[str, bool], dict[str, Any]]:
    policy = production_policy("G3", policy)
    if (
        policy["holm_family"] != ["EAR", "SEPARATION", "MOUTH", "COMPOSITE"]
        or policy["holm_operator"] != "<="
        or policy["holm_tie"] != "lower-id"
        or policy["holm_order"] != "ascending"
    ):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "Holm policy")
    if set(q_by_hypothesis) != set(HYPOTHESIS_IDS):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "Holm family membership")
    for q in q_by_hypothesis.values():
        if not isinstance(q, int) or q < 0 or q > 1024:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "Holm q")
    ordered = sorted(q_by_hypothesis, key=lambda name: (q_by_hypothesis[name], HYPOTHESIS_IDS[name]))
    passed: dict[str, bool] = {name: False for name in HYPOTHESIS_IDS}
    trace: list[dict[str, Any]] = []
    alive = True
    for rank, name in enumerate(ordered):
        q = q_by_hypothesis[name]
        comparison = q * SIGN_PERCENT_SCALE * (4 - rank) <= SIGN_MASK_COUNT
        alive = bool(alive and comparison)
        passed[name] = alive
        trace.append(
            {
                "rank": rank,
                "hypothesis": name,
                "id": HYPOTHESIS_IDS[name],
                "q": q,
                "lhs": q * 100 * (4 - rank),
                "rhs": 1024,
                "comparison": comparison,
                "holm": alive,
            }
        )
    return passed, {"ordering": ordered, "trace": trace, "passed": passed}


def pointwise_max(arms: Mapping[str, Mapping[str, np.ndarray]], names: Sequence[str], metric: str) -> np.ndarray:
    rows = [f64_vector(arms[name][metric]) for name in names]
    return array_le(np.max(np.stack(rows, axis=0), axis=0), "<f8")


def useful(arm: Mapping[str, np.ndarray]) -> bool:
    return bool(float64_left_mean(arm["A"]) >= USEFUL_ACTION and float64_left_mean(arm["F"]) >= USEFUL_FLIP)


def strong_delta(left: Mapping[str, np.ndarray], right: Mapping[str, np.ndarray]) -> tuple[bool, dict[str, Any]]:
    action, action_detail = core_delta(f64_vector(left["A"]) - f64_vector(right["A"]), DELTA_ACTION)
    flip, flip_detail = core_delta(f64_vector(left["F"]) - f64_vector(right["F"]), DELTA_FLIP)
    return bool(action and flip), {"action": action_detail, "flip": flip_detail}


def resolved_delta(left: Mapping[str, np.ndarray], right: Mapping[str, np.ndarray]) -> tuple[bool, dict[str, Any]]:
    strong, details = strong_delta(left, right)
    qa, qa_detail = sign_permutation_q(f64_vector(left["A"]) - f64_vector(right["A"]))
    qf, qf_detail = sign_permutation_q(f64_vector(left["F"]) - f64_vector(right["F"]))
    return bool(strong and qa * SIGN_PERCENT_SCALE <= SIGN_MASK_COUNT and qf * SIGN_PERCENT_SCALE <= SIGN_MASK_COUNT), {
        **details,
        "q_action": qa_detail,
        "q_flip": qf_detail,
    }


def ear_axis(
    arms: Mapping[str, Mapping[str, np.ndarray]],
    holm_ear: bool,
    policy: Mapping[str, Any] | None = None,
) -> tuple[str, list[bool], dict[str, Any]]:
    policy = production_policy("G3", policy)
    if (
        policy["ear_random_predicate"] != "Useful(control)&Resolved(control,learned)"
        or not policy["ear_not_useful_branch"]
    ):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "EAR router policy")
    required = {"LEARNED", "M1", "HASH", "UNTRAINED", "SCRAMBLED"}
    if set(arms) != required:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "EAR arm family")
    fixed = {metric: pointwise_max(arms, ("M1", "HASH", "UNTRAINED"), metric) for metric in ("A", "F")}
    random = {metric: pointwise_max(arms, ("HASH", "UNTRAINED"), metric) for metric in ("A", "F")}
    learned = arms["LEARNED"]
    learned_fixed, _ = strong_delta(learned, fixed)
    learned_scrambled, _ = strong_delta(learned, arms["SCRAMBLED"])
    learned_random, _ = strong_delta(learned, random)
    learned_m1, _ = strong_delta(learned, arms["M1"])
    m1_learned, _ = resolved_delta(arms["M1"], learned)
    hash_learned, _ = resolved_delta(arms["HASH"], learned)
    untrained_learned, _ = resolved_delta(arms["UNTRAINED"], learned)
    noninferior_m1 = bool(
        float64_left_mean(f64_vector(learned["A"]) - f64_vector(arms["M1"]["A"])) >= -NONINFERIOR_M1
        and float64_left_mean(f64_vector(learned["F"]) - f64_vector(arms["M1"]["F"])) >= -NONINFERIOR_M1
    )
    raw_rise = bool(float64_left_mean(f64_vector(learned["A"]) - fixed["A"]) >= DELTA_ACTION)
    learned_useful = useful(learned)
    branches = [
        bool(learned_useful and learned_fixed and learned_scrambled and holm_ear),
        bool(learned_useful and noninferior_m1 and learned_random and learned_scrambled and not learned_m1),
        bool(useful(arms["M1"]) and m1_learned),
        bool(useful(arms["HASH"]) and hash_learned),
        bool(useful(arms["UNTRAINED"]) and untrained_learned),
        bool(not learned_useful),
        bool(
            learned_useful
            and raw_rise
            and (not learned_scrambled or float64_left_mean(learned["F"]) < USEFUL_FLIP)
        ),
    ]
    tokens = (
        "EAR-2-PASS",
        "EAR-2-MATCHES-LEGAL-M1",
        "EAR-2-LEGAL-M1-STANDS",
        "EAR-2-RANDOM-OR-HASH-STANDS(CONTROL=HASH)",
        "EAR-2-RANDOM-OR-HASH-STANDS(CONTROL=UNTRAINED)",
        "EAR-2-LEARNED-NOT-USEFUL",
        "EAR-2-MEANING-NOT-CAUSAL",
    )
    token = next((tokens[index] for index, value in enumerate(branches) if value), "EAR-2-UNRESOLVED")
    return token, branches, {
        "learned_useful": learned_useful,
        "noninferior_m1": noninferior_m1,
        "raw_rise": raw_rise,
        "strong": {
            "fixed": learned_fixed,
            "scrambled": learned_scrambled,
            "random": learned_random,
            "m1": learned_m1,
        },
    }


def geometry_resolved(left: np.ndarray, right: np.ndarray) -> tuple[bool, dict[str, Any]]:
    difference = f64_vector(left) - f64_vector(right)
    core, detail = core_delta(difference, DELTA_GEOMETRY)
    q, q_detail = sign_permutation_q(difference)
    return bool(core and q * SIGN_PERCENT_SCALE <= SIGN_MASK_COUNT), {"core": detail, "q": q_detail}


def separation_axis(
    geometry: Mapping[str, np.ndarray], ear_token: str, holm_separation: bool
) -> tuple[str, list[bool], dict[str, Any]]:
    if set(geometry) != set(EAR_PARENTS):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "SEPARATION arm family")
    learned = f64_vector(geometry["LEARNED"])
    fixed = np.max(np.stack([f64_vector(geometry[name]) for name in ("M1", "HASH", "UNTRAINED")]), axis=0)
    geometry_useful = bool(float64_left_mean(learned) >= USEFUL_GEOMETRY)
    geometry_strong, _ = core_delta(learned - fixed, DELTA_GEOMETRY)
    fixed_resolved, _ = geometry_resolved(fixed, learned)
    ear_pass = ear_token == "EAR-2-PASS"
    branches = [
        bool(geometry_useful and geometry_strong and ear_pass and holm_separation),
        bool(geometry_useful and geometry_strong and not ear_pass),
        bool(ear_pass and not (geometry_useful and geometry_strong)),
        bool(int(np.count_nonzero(learned <= 0.0)) >= SEED_COUNT_GATE or fixed_resolved),
    ]
    tokens = (
        "SEPARATION-2-PASS",
        "SEPARATION-2-GEOMETRY-WITHOUT-USE",
        "SEPARATION-2-USE-WITHOUT-GEOMETRY",
        "SEPARATION-2-FAIL",
    )
    token = next((tokens[index] for index, value in enumerate(branches) if value), "SEPARATION-2-UNRESOLVED")
    return token, branches, {
        "geometry_useful": geometry_useful,
        "geometry_strong": geometry_strong,
        "nonpositive_count": int(np.count_nonzero(learned <= 0.0)),
    }


def collapse_mouth_nulls(rows: Mapping[str, Mapping[str, np.ndarray]]) -> dict[str, np.ndarray]:
    return {
        metric: pointwise_max(rows, ("UNTRAINED-MOUTH", "MOUTH-OFF", "REWIRED", "D0"), metric)
        for metric in ("A", "F")
    }


def mouth_axis(
    learned: Mapping[str, Mapping[str, np.ndarray]],
    m1_trained: Mapping[str, np.ndarray],
    m1_null: Mapping[str, np.ndarray],
    holm_mouth: bool,
    g1_passed: bool,
) -> tuple[str, list[bool], dict[str, Any]]:
    expected = {"TRAINED", "UNTRAINED-MOUTH", "MOUTH-OFF", "REWIRED", "D0"}
    if set(learned) != expected:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "MOUTH arm family")
    nulls = collapse_mouth_nulls(learned)
    trained = learned["TRAINED"]
    learned_strong, _ = strong_delta(trained, nulls)
    learned_resolved, _ = resolved_delta(trained, nulls)
    m1_resolved, _ = resolved_delta(m1_trained, m1_null)
    mean_action_rise = float64_left_mean(f64_vector(trained["A"]) - nulls["A"])
    mean_flip_rise = float64_left_mean(f64_vector(trained["F"]) - nulls["F"])
    branches = [
        bool(useful(trained) and learned_strong and holm_mouth),
        bool(useful(m1_trained) and m1_resolved and not (useful(trained) and learned_resolved)),
        bool(g1_passed and (mean_action_rise <= 0.0 or mean_flip_rise <= 0.0)),
    ]
    tokens = ("MOUTH-3-PASS", "MOUTH-3-PASS-ONLY-WITH-LEGAL-M1", "MOUTH-3-INERT")
    token = next((tokens[index] for index, value in enumerate(branches) if value), "MOUTH-3-UNRESOLVED")
    return token, branches, {
        "mean_action_rise": float(mean_action_rise),
        "mean_flip_rise": float(mean_flip_rise),
    }


def composite_token(
    ear_token: str,
    separation_token: str,
    mouth_token: str,
    full: Mapping[str, np.ndarray],
    route_arms: Mapping[str, Mapping[str, np.ndarray]],
    holm_composite: bool,
) -> tuple[str, bool, dict[str, Any]]:
    expected_route = {"LINEAR-BYPASS", "DIRECT", "LABEL-SHUFFLE", "WORLD-CUT", "EAR-BODY-CUT"}
    if set(route_arms) != expected_route:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "ROUTE arm family")
    route = {metric: pointwise_max(route_arms, tuple(expected_route), metric) for metric in ("A", "F")}
    route_core, details = strong_delta(full, route)
    passed = bool(
        ear_token == "EAR-2-PASS"
        and separation_token == "SEPARATION-2-PASS"
        and mouth_token == "MOUTH-3-PASS"
        and route_core
        and holm_composite
    )
    if passed:
        token = "SEMANTIC-EAR-MOUTH-PASS"
    else:
        token = (
            "SEMANTIC-EAR-MOUTH-PARTIAL("
            f"EAR={ear_token},SEPARATION={separation_token},MOUTH={mouth_token},"
            f"ROUTE_CORE={int(route_core)},HOLM={int(holm_composite)})"
        )
    return token, route_core, details


def hypothesis_q(
    ear_arms: Mapping[str, Mapping[str, np.ndarray]],
    geometry: Mapping[str, np.ndarray],
    mouth_learned: Mapping[str, Mapping[str, np.ndarray]],
    full: Mapping[str, np.ndarray],
    route_arms: Mapping[str, Mapping[str, np.ndarray]],
) -> tuple[dict[str, int], dict[str, Any]]:
    fixed = {metric: pointwise_max(ear_arms, ("M1", "HASH", "UNTRAINED"), metric) for metric in ("A", "F")}
    q_action_fixed, d_action_fixed = sign_permutation_q(f64_vector(ear_arms["LEARNED"]["A"]) - fixed["A"])
    q_flip_fixed, d_flip_fixed = sign_permutation_q(f64_vector(ear_arms["LEARNED"]["F"]) - fixed["F"])
    q_action_scramble, d_action_scramble = sign_permutation_q(
        f64_vector(ear_arms["LEARNED"]["A"]) - f64_vector(ear_arms["SCRAMBLED"]["A"])
    )
    q_flip_scramble, d_flip_scramble = sign_permutation_q(
        f64_vector(ear_arms["LEARNED"]["F"]) - f64_vector(ear_arms["SCRAMBLED"]["F"])
    )
    q_ear = max(q_action_fixed, q_flip_fixed, q_action_scramble, q_flip_scramble)
    geometry_fixed = np.max(
        np.stack([f64_vector(geometry[name]) for name in ("M1", "HASH", "UNTRAINED")]), axis=0
    )
    q_geometry, d_geometry = sign_permutation_q(f64_vector(geometry["LEARNED"]) - geometry_fixed)
    q_separation = max(q_geometry, q_ear)
    mouth_nulls = collapse_mouth_nulls(mouth_learned)
    q_mouth_a, d_mouth_a = sign_permutation_q(
        f64_vector(mouth_learned["TRAINED"]["A"]) - mouth_nulls["A"]
    )
    q_mouth_f, d_mouth_f = sign_permutation_q(
        f64_vector(mouth_learned["TRAINED"]["F"]) - mouth_nulls["F"]
    )
    q_mouth = max(q_mouth_a, q_mouth_f)
    route = {metric: pointwise_max(route_arms, tuple(route_arms), metric) for metric in ("A", "F")}
    q_route_a, d_route_a = sign_permutation_q(f64_vector(full["A"]) - route["A"])
    q_route_f, d_route_f = sign_permutation_q(f64_vector(full["F"]) - route["F"])
    q_composite = max(q_route_a, q_route_f)
    return {
        "EAR": q_ear,
        "SEPARATION": q_separation,
        "MOUTH": q_mouth,
        "COMPOSITE": q_composite,
    }, {
        "action_fixed": d_action_fixed,
        "flip_fixed": d_flip_fixed,
        "action_scramble": d_action_scramble,
        "flip_scramble": d_flip_scramble,
        "geometry_fixed": d_geometry,
        "mouth_action": d_mouth_a,
        "mouth_flip": d_mouth_f,
        "route_action": d_route_a,
        "route_flip": d_route_f,
    }


def first_branch_token(branches: Sequence[bool], tokens: Sequence[str], residual: str) -> str:
    if len(branches) != len(tokens):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "branch/token length")
    return next((tokens[index] for index, value in enumerate(branches) if value), residual)


GATE_NAMES = ("P", "G0A", "GSETTLE", "GB", "G0B", "G1", "G2R", "G2N", "G3")
GATE_TOKENS = {
    "P": "RIG-INVALID-PROVENANCE",
    "G0A": "VEHICLE-INFEASIBLE-GENERATOR-OR-RULER",
    "GSETTLE": "RIG-INVALID-SETTLE",
    "GB": "VEHICLE-INFEASIBLE-BUDGET",
    "G0B": "VEHICLE-INFEASIBLE-GENERATOR-OR-RULER",
    "G1": "VEHICLE-INFEASIBLE-SAME-PHYSICS-BPTT",
    "G2R": "RIG-INVALID-SCHEDULER",
    "G2N": "RIG-INVALID-LOCAL-GRADIENT",
    "G3": "RIG-INVALID-G3-SELFTEST",
}


def gate_token(values: Sequence[bool], policy: Mapping[str, Any] | None = None) -> str:
    policy = production_policy("G3", policy)
    if not policy["gate_has_gsettle"]:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "gate router policy")
    if len(values) != len(GATE_NAMES):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "gate vector length")
    for name, value in zip(GATE_NAMES, values):
        if not bool(value):
            return GATE_TOKENS[name]
    return "AUTHORIZE-SCIENTIFIC-ADJUDICATION"


def arm_constant(a_hex: str, f_hex: str) -> dict[str, np.ndarray]:
    return {
        "A": array_le(np.full(10, float.fromhex(a_hex)), "<f8"),
        "F": array_le(np.full(10, float.fromhex(f_hex)), "<f8"),
    }


def materialize_ear_recipe(recipe: Mapping[str, Any]) -> dict[str, dict[str, np.ndarray]]:
    return {name: arm_constant(row["A"], row["F"]) for name, row in recipe["arms"].items()}


def evaluate_metric_recipe(recipe_id: str, fixtures: Mapping[str, Any]) -> dict[str, Any]:
    recipes = fixtures["metric_recipes"]
    expected = fixtures["metric_recipe_expectations"][recipe_id]
    recipe = recipes[recipe_id]
    favorable_q = {name: 1 for name in HYPOTHESIS_IDS}
    result: dict[str, Any]
    if recipe_id.startswith("E-"):
        ear_arms = materialize_ear_recipe(recipe)
        fixed = {metric: pointwise_max(ear_arms, ("M1", "HASH", "UNTRAINED"), metric) for metric in ("A", "F")}
        q_af, _ = sign_permutation_q(ear_arms["LEARNED"]["A"] - fixed["A"])
        q_ff, _ = sign_permutation_q(ear_arms["LEARNED"]["F"] - fixed["F"])
        q_as, _ = sign_permutation_q(ear_arms["LEARNED"]["A"] - ear_arms["SCRAMBLED"]["A"])
        q_fs, _ = sign_permutation_q(ear_arms["LEARNED"]["F"] - ear_arms["SCRAMBLED"]["F"])
        favorable_q["EAR"] = max(q_af, q_ff, q_as, q_fs)
        holm, trace = holm_family(favorable_q)
        token, branches, detail = ear_axis(ear_arms, holm["EAR"])
        result = {
            "token": token,
            "branch_predicates": branches,
            "holm_ear": holm["EAR"],
            "q": {
                "action_fixed": q_af,
                "flip_fixed": q_ff,
                "action_scramble": q_as,
                "flip_scramble": q_fs,
                "p_EAR": favorable_q["EAR"],
            },
            "holm_trace": trace,
            "detail": detail,
        }
    elif recipe_id.startswith("S-"):
        ear_recipe_id = recipe["ear_recipe"]
        ear_arms = materialize_ear_recipe(recipes[ear_recipe_id])
        fixed = {metric: pointwise_max(ear_arms, ("M1", "HASH", "UNTRAINED"), metric) for metric in ("A", "F")}
        q_af, _ = sign_permutation_q(ear_arms["LEARNED"]["A"] - fixed["A"])
        q_ff, _ = sign_permutation_q(ear_arms["LEARNED"]["F"] - fixed["F"])
        q_as, _ = sign_permutation_q(ear_arms["LEARNED"]["A"] - ear_arms["SCRAMBLED"]["A"])
        q_fs, _ = sign_permutation_q(ear_arms["LEARNED"]["F"] - ear_arms["SCRAMBLED"]["F"])
        favorable_q["EAR"] = max(q_af, q_ff, q_as, q_fs)
        geometry = {name: array_le(np.full(10, float.fromhex(value)), "<f8") for name, value in recipe["geometry"].items()}
        g_fixed = np.max(np.stack([geometry[name] for name in ("M1", "HASH", "UNTRAINED")]), axis=0)
        q_g, _ = sign_permutation_q(geometry["LEARNED"] - g_fixed)
        favorable_q["SEPARATION"] = max(q_g, favorable_q["EAR"])
        holm, trace = holm_family(favorable_q)
        ear_token, _, _ = ear_axis(ear_arms, holm["EAR"])
        token, branches, detail = separation_axis(geometry, ear_token, holm["SEPARATION"])
        result = {
            "token": token,
            "branch_predicates": branches,
            "holm_separation": holm["SEPARATION"],
            "q": {"Gcut_fixed": q_g, "p_EAR": favorable_q["EAR"], "p_SEPARATION": favorable_q["SEPARATION"]},
            "holm_trace": trace,
            "detail": detail,
        }
    elif recipe_id.startswith("M-"):
        learned = {name: arm_constant(row["A"], row["F"]) for name, row in recipe["learned"].items()}
        m1_trained = arm_constant(recipe["m1"]["TRAINED"]["A"], recipe["m1"]["TRAINED"]["F"])
        m1_null = arm_constant(recipe["m1"]["NULL"]["A"], recipe["m1"]["NULL"]["F"])
        nulls = collapse_mouth_nulls(learned)
        q_a, _ = sign_permutation_q(learned["TRAINED"]["A"] - nulls["A"])
        q_f, _ = sign_permutation_q(learned["TRAINED"]["F"] - nulls["F"])
        favorable_q["MOUTH"] = max(q_a, q_f)
        holm, trace = holm_family(favorable_q)
        token, branches, detail = mouth_axis(
            learned, m1_trained, m1_null, holm["MOUTH"], bool(recipe["g1_passed"])
        )
        result = {
            "token": token,
            "branch_predicates": branches,
            "holm_mouth": holm["MOUTH"],
            "q": {"action_mouth_nulls": q_a, "flip_mouth_nulls": q_f, "p_MOUTH": favorable_q["MOUTH"]},
            "holm_trace": trace,
            "detail": detail,
        }
    elif recipe_id.startswith("C-"):
        axis_results = {axis_id: evaluate_metric_recipe(axis_id, fixtures) for axis_id in recipe["axis_recipes"]}
        ear_token = axis_results[recipe["axis_recipes"][0]]["token"]
        separation_token = axis_results[recipe["axis_recipes"][1]]["token"]
        mouth_token = axis_results[recipe["axis_recipes"][2]]["token"]
        route = {name: arm_constant(row["A"], row["F"]) for name, row in recipe["route"].items()}
        full = route.pop("FULL")
        route_max = {metric: pointwise_max(route, tuple(route), metric) for metric in ("A", "F")}
        q_a, _ = sign_permutation_q(full["A"] - route_max["A"])
        q_f, _ = sign_permutation_q(full["F"] - route_max["F"])
        q_h = {
            "EAR": axis_results[recipe["axis_recipes"][0]]["q"]["p_EAR"],
            "SEPARATION": axis_results[recipe["axis_recipes"][1]]["q"]["p_SEPARATION"],
            "MOUTH": axis_results[recipe["axis_recipes"][2]]["q"]["p_MOUTH"],
            "COMPOSITE": max(q_a, q_f),
        }
        holm, trace = holm_family(q_h)
        token, route_core, detail = composite_token(
            ear_token, separation_token, mouth_token, full, route, holm["COMPOSITE"]
        )
        result = {
            "token": token,
            "route_core": route_core,
            "holm": holm,
            "hypothesis_q": q_h,
            "holm_trace": trace,
            "detail": detail,
        }
    else:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"unknown metric recipe {recipe_id}")
    # Compare only fields frozen in the expectation; operational traces are extra.
    for key, value in expected.items():
        if result.get(key) != value:
            raise RigInvalid(
                "RIG-INVALID-G3-SELFTEST", f"metric recipe {recipe_id} {key}: {result.get(key)!r} != {value!r}"
            )
    return result


# ---------------------------------------------------------------------------
# Exhaustive S00-S43 call census and complete integer budget ledger
# ---------------------------------------------------------------------------


CALL_ID_KEYS = (
    "row",
    "mode",
    "gate",
    "model_seed",
    "candidate",
    "epoch",
    "checkpoint",
    "parent",
    "intervention",
    "split",
    "coordinate",
    "fd_coefficient",
    "nudge_sign",
    "call_ordinal",
)
SETTLE_ROWS = ("S00", "S01", "S02", "S03", "S10", "S11", "S12", "S20", "S21", "S22", "S30", "S31", "S32", "S33", "S40", "S41", "S42", "S43")


def call_identity(row: str, ordinal: int, **values: Any) -> dict[str, Any]:
    if row not in SETTLE_ROWS:
        raise RigInvalid("RIG-INVALID-SETTLE", f"unknown settle row {row}")
    result = {key: None for key in CALL_ID_KEYS}
    result.update(values)
    result["row"] = row
    result["call_ordinal"] = ordinal
    if set(result) != set(CALL_ID_KEYS):
        raise RigInvalid("RIG-INVALID-SETTLE", "call identity key drift")
    return result


def build_settle_manifest(
    policy: Mapping[str, Any] | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Expand every frozen phase-energy call.

    ``j*`` is a content-addressed symbolic selector because its integer value is
    the output of S10/S11.  The manifest freezes that symbol before S00 and the
    executor records one immutable symbol->integer binding immediately after
    G1; every later cursor comparison applies that binding.  No row/call count
    or ordering is conditional on the selected integer.
    """

    policy = production_policy("GSETTLE", policy)
    required_policy = {
        "manifest_has_s20_plus": True,
        "manifest_has_s21_fd": True,
        "manifest_has_s12_bptt": True,
        "manifest_has_s31_scrambled": True,
        "manifest_has_s33_world_cut": True,
        "endpoint_pooling": False,
        "p99": "z[253]",
        "plus_endpoint_object": "grad(H+beta*C)",
        "plus_step_energy": "H+beta*C",
        "mouth_cut_endpoint": "grad(H_body)",
    }
    if any(policy.get(key) != value for key, value in required_policy.items()):
        raise RigInvalid("RIG-INVALID-SETTLE", "settle census policy")
    rows: list[dict[str, Any]] = []

    def add(row: str, **values: Any) -> None:
        rows.append(call_identity(row, len(rows), **values))

    # GB: one warmup plus three measured repetitions per unit.
    for repetition in range(4):
        checkpoint = "warmup" if repetition == 0 else f"measure-{repetition}"
        for sign in ("free", "+", "-"):
            add(
                "S00",
                mode="calibration",
                gate="GB",
                model_seed=4101,
                candidate=11,
                epoch=0,
                checkpoint=checkpoint,
                split="TRAIN",
                nudge_sign=sign,
            )
    for unit, split in (("F256", "SELECT"), ("F512", "TRAIN")):
        for repetition in range(4):
            add(
                "S01",
                mode="calibration",
                gate="GB",
                model_seed=4101,
                candidate=11,
                epoch=0,
                checkpoint=f"{unit}-" + ("warmup" if repetition == 0 else f"measure-{repetition}"),
                split=split,
                nudge_sign="free",
            )
    for repetition in range(4):
        add(
            "S02",
            mode="calibration",
            gate="GB",
            model_seed=4101,
            candidate=11,
            epoch=0,
            checkpoint="B512_raw-" + ("warmup" if repetition == 0 else f"measure-{repetition}"),
            split="TRAIN",
            nudge_sign="free",
        )
    for unit, coordinate in (("FD_E256", ["ear", 0, 0]), ("FD_M256", ["mouth", 0, 0])):
        for repetition in range(4):
            checkpoint = f"{unit}-" + ("warmup" if repetition == 0 else f"measure-{repetition}")
            for coefficient in (-2, -1, 1, 2):
                add(
                    "S03",
                    mode="calibration",
                    gate="GB",
                    model_seed=4101,
                    candidate=11,
                    epoch=0,
                    checkpoint=checkpoint,
                    split="SELECT",
                    coordinate=coordinate,
                    fd_coefficient=coefficient,
                    nudge_sign="free",
                )

    for model_seed in CALIBRATION_SEEDS:
        for candidate in range(12):
            for epoch in range(16):
                add(
                    "S10",
                    mode="calibration",
                    gate="G1",
                    model_seed=model_seed,
                    candidate=candidate,
                    epoch=epoch,
                    checkpoint="BPTT-TRAIN",
                    split="TRAIN",
                    nudge_sign="free",
                )
    for model_seed in CALIBRATION_SEEDS:
        for candidate in range(12):
            for split, checkpoint in (("TRAIN", "BPTT-FINAL-TIE"), ("SELECT", "BPTT-SELECT")):
                add(
                    "S11",
                    mode="calibration",
                    gate="G1",
                    model_seed=model_seed,
                    candidate=candidate,
                    epoch=16,
                    checkpoint=checkpoint,
                    split=split,
                    nudge_sign="free",
                )
    add(
        "S12",
        mode="calibration",
        gate="G1",
        model_seed=4101,
        candidate=0,
        epoch=0,
        checkpoint="epoch-zero-BPTT-reference",
        split="SELECT",
        nudge_sign="free",
    )
    for block, ids in (("ear", ear_coordinate_ids()), ("mouth", mouth_coordinate_ids())):
        for coordinate in ids:
            for coefficient in (-2, -1, 1, 2):
                add(
                    "S12",
                    mode="calibration",
                    gate="G1",
                    model_seed=4101,
                    candidate=0,
                    epoch=0,
                    checkpoint="epoch-zero-FD",
                    split="SELECT",
                    coordinate=[block, *coordinate],
                    fd_coefficient=coefficient,
                    nudge_sign="free",
                )

    for model_seed in CALIBRATION_SEEDS:
        for epoch in range(4):
            for sign in ("free", "+", "-"):
                add(
                    "S20",
                    mode="calibration",
                    gate="G2",
                    model_seed=model_seed,
                    candidate="j*",
                    epoch=epoch,
                    checkpoint="EP-EPOCH-4-construction",
                    split="TRAIN",
                    nudge_sign=sign,
                )
    for model_seed in CALIBRATION_SEEDS:
        add(
            "S21",
            mode="calibration",
            gate="G2",
            model_seed=model_seed,
            candidate="j*",
            epoch=4,
            checkpoint="EP-EPOCH-4-BPTT-reference",
            split="SELECT",
            nudge_sign="free",
        )
        for block, ids in (("ear", ear_coordinate_ids()), ("mouth", mouth_coordinate_ids())):
            for coordinate in ids:
                for coefficient in (-2, -1, 1, 2):
                    add(
                        "S21",
                        mode="calibration",
                        gate="G2",
                        model_seed=model_seed,
                        candidate="j*",
                        epoch=4,
                        checkpoint="EP-EPOCH-4-FD",
                        split="SELECT",
                        coordinate=[block, *coordinate],
                        fd_coefficient=coefficient,
                        nudge_sign="free",
                    )
        for sign in ("free", "+", "-"):
            add(
                "S21",
                mode="calibration",
                gate="G2",
                model_seed=model_seed,
                candidate="j*",
                epoch=4,
                checkpoint="EP-EPOCH-4-positive",
                split="SELECT",
                nudge_sign=sign,
            )
    sentinel_ear = (ear_coordinate_ids()[0], ear_coordinate_ids()[-1])
    sentinel_mouth = (mouth_coordinate_ids()[0], mouth_coordinate_ids()[-1])
    for model_seed in CALIBRATION_SEEDS:
        add(
            "S22",
            mode="calibration",
            gate="G2",
            model_seed=model_seed,
            candidate="j*",
            epoch=4,
            checkpoint="literal-zero-BPTT",
            split="SELECT",
            nudge_sign="free",
        )
        for block, ids in (("ear", sentinel_ear), ("mouth", sentinel_mouth)):
            for coordinate in ids:
                for coefficient in (-2, -1, 1, 2):
                    add(
                        "S22",
                        mode="calibration",
                        gate="G2",
                        model_seed=model_seed,
                        candidate="j*",
                        epoch=4,
                        checkpoint="literal-zero-FD",
                        split="SELECT",
                        coordinate=[block, *coordinate],
                        fd_coefficient=coefficient,
                        nudge_sign="free",
                    )
        for sign in ("free", "+", "-"):
            add(
                "S22",
                mode="calibration",
                gate="G2",
                model_seed=model_seed,
                candidate="j*",
                epoch=4,
                checkpoint="literal-zero-EP",
                split="SELECT",
                nudge_sign=sign,
            )

    for parent in PHYSICAL_PARENTS:
        for model_seed in CALIBRATION_SEEDS:
            for epoch in range(16):
                for sign in ("free", "+", "-"):
                    add(
                        "S30",
                        mode="calibration",
                        gate="PHYSICAL",
                        model_seed=model_seed,
                        candidate="j*",
                        epoch=epoch,
                        parent=parent,
                        split="TRAIN",
                        nudge_sign=sign,
                    )
    for parent in PHYSICAL_PARENTS:
        for model_seed in CALIBRATION_SEEDS:
            add(
                "S31",
                mode="calibration",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="PARENT",
                split="SELECT",
                nudge_sign="free",
            )
    for parent in EAR_PARENTS:
        for model_seed in CALIBRATION_SEEDS:
            add(
                "S31",
                mode="calibration",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="UNTRAINED-MOUTH",
                split="SELECT",
                nudge_sign="free",
            )
    for transform in range(12):
        for model_seed in CALIBRATION_SEEDS:
            add(
                "S31",
                mode="calibration",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent="LEARNED",
                intervention=f"SCRAMBLED-{transform}",
                split="SELECT",
                nudge_sign="free",
            )
    for parent in EAR_PARENTS:
        for stream in range(12):
            for model_seed in CALIBRATION_SEEDS:
                add(
                    "S31",
                    mode="calibration",
                    gate="PHYSICAL",
                    model_seed=model_seed,
                    candidate="j*",
                    parent=parent,
                    intervention=f"REWIRED-{stream}",
                    split="SELECT",
                    nudge_sign="free",
                )
    for parent in EAR_PARENTS:
        for model_seed in CALIBRATION_SEEDS:
            add(
                "S32",
                mode="calibration",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="MOUTH-CUT",
                split="SELECT",
                nudge_sign="free",
            )
    for intervention in ("WORLD-CUT", "EAR-BODY-CUT"):
        for model_seed in CALIBRATION_SEEDS:
            add(
                "S33",
                mode="calibration",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent="LEARNED",
                intervention=intervention,
                split="SELECT",
                nudge_sign="free",
            )

    for parent in PHYSICAL_PARENTS:
        for model_seed in VERDICT_SEEDS:
            for epoch in range(16):
                for sign in ("free", "+", "-"):
                    add(
                        "S40",
                        mode="verdict",
                        gate="PHYSICAL",
                        model_seed=model_seed,
                        candidate="j*",
                        epoch=epoch,
                        parent=parent,
                        split="TRAIN",
                        nudge_sign=sign,
                    )
    for parent in PHYSICAL_PARENTS:
        for model_seed in VERDICT_SEEDS:
            add(
                "S41",
                mode="verdict",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="PARENT",
                split="VERDICT",
                nudge_sign="free",
            )
    for parent in EAR_PARENTS:
        for model_seed in VERDICT_SEEDS:
            add(
                "S41",
                mode="verdict",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="UNTRAINED-MOUTH",
                split="VERDICT",
                nudge_sign="free",
            )
    for model_seed in VERDICT_SEEDS:
        add(
            "S41",
            mode="verdict",
            gate="PHYSICAL",
            model_seed=model_seed,
            candidate="j*",
            parent="LEARNED",
            intervention="SCRAMBLED-WINNER",
            split="VERDICT",
            nudge_sign="free",
        )
    for parent in EAR_PARENTS:
        for model_seed in VERDICT_SEEDS:
            add(
                "S41",
                mode="verdict",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="REWIRED-WINNER",
                split="VERDICT",
                nudge_sign="free",
            )
    for parent in EAR_PARENTS:
        for model_seed in VERDICT_SEEDS:
            add(
                "S42",
                mode="verdict",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent=parent,
                intervention="MOUTH-CUT",
                split="VERDICT",
                nudge_sign="free",
            )
    for intervention in ("WORLD-CUT", "EAR-BODY-CUT"):
        for model_seed in VERDICT_SEEDS:
            add(
                "S43",
                mode="verdict",
                gate="PHYSICAL",
                model_seed=model_seed,
                candidate="j*",
                parent="LEARNED",
                intervention=intervention,
                split="VERDICT",
                nudge_sign="free",
            )
    by_row = {row: sum(item["row"] == row for item in rows) for row in SETTLE_ROWS}
    return rows, {
        "sha256": sha256_bytes(canonical_json_bytes(rows)),
        "calls": len(rows),
        "by_row": by_row,
        "rows": list(SETTLE_ROWS),
        "symbolic_binding": {"symbol": "j*", "bound_after": "S11", "used_from": "S20"},
    }


EXPECTED_MANIFEST_COUNTS = {
    "S00": 12,
    "S01": 8,
    "S02": 4,
    "S03": 32,
    "S10": 576,
    "S11": 72,
    "S12": 193,
    "S20": 36,
    "S21": 588,
    "S22": 60,
    "S30": 720,
    "S31": 207,
    "S32": 12,
    "S33": 6,
    "S40": 2400,
    "S41": 140,
    "S42": 40,
    "S43": 20,
}


def validate_settle_manifest(manifest: Sequence[Mapping[str, Any]], receipt: Mapping[str, Any]) -> None:
    if list(receipt.get("rows", [])) != list(SETTLE_ROWS):
        raise RigInvalid("RIG-INVALID-SETTLE", "settle row order")
    if receipt.get("by_row") != EXPECTED_MANIFEST_COUNTS:
        raise RigInvalid("RIG-INVALID-SETTLE", f"settle row counts {receipt.get('by_row')}")
    if len(manifest) != sum(EXPECTED_MANIFEST_COUNTS.values()):
        raise RigInvalid("RIG-INVALID-SETTLE", "settle call total")
    for ordinal, item in enumerate(manifest):
        if set(item.keys()) != set(CALL_ID_KEYS) or item["call_ordinal"] != ordinal:
            raise RigInvalid("RIG-INVALID-SETTLE", f"settle identity {ordinal}")
    if sha256_bytes(canonical_json_bytes(list(manifest))) != receipt.get("sha256"):
        raise RigInvalid("RIG-INVALID-SETTLE", "settle manifest hash")


UNIT_NAMES = (
    "EP512",
    "F256",
    "F512",
    "B512_raw",
    "FD_E256",
    "FD_M256",
    "IO",
    "OPT_DIRECT",
    "SCORE512_DIRECT",
    "SCORE_DIRECT",
    "OPT_MLP",
    "SCORE512_MLP",
    "SCORE_MLP",
    "OPT_LINEARBYPASS",
    "SCORE512_LINEARBYPASS",
    "SCORE_LINEARBYPASS",
    "OPT_BILINEAR",
    "SCORE512_BILINEAR",
    "SCORE_BILINEAR",
)


def compute_budget(
    unit_ns: Mapping[str, int], policy: Mapping[str, Any] | None = None
) -> dict[str, Any]:
    policy = production_policy("GB", policy)
    required_policy = {
        "r_cal_score_direct": 36,
        "r_verdict_score_direct": 10,
        "r_cal_f512": 36,
        "r_cal_score512_mlp": 36,
        "score512_linearbypass_unit": "SCORE512_LINEARBYPASS",
    }
    if any(policy.get(key) != value for key, value in required_policy.items()):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "budget coefficient policy")
    if tuple(unit_ns.keys()) != UNIT_NAMES:
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "timing unit key/order")
    if any(not isinstance(value, int) or value < 0 for value in unit_ns.values()):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "timing unit value")
    b512 = max(unit_ns["B512_raw"], 3 * unit_ns["F512"])
    physical_cal = (
        583 * b512
        + 36 * unit_ns["F512"]
        + 258 * unit_ns["EP512"]
        + 261 * unit_ns["F256"]
        + 134 * unit_ns["FD_E256"]
        + 70 * unit_ns["FD_M256"]
    )
    baseline_cal = sum(
        7200 * unit_ns[f"OPT_{family}"]
        + 36 * unit_ns[f"SCORE512_{family}"]
        + 36 * unit_ns[f"SCORE_{family}"]
        for family in ("DIRECT", "MLP", "LINEARBYPASS", "BILINEAR")
    )
    io_cal = 256 * unit_ns["IO"]
    raw_cal = physical_cal + baseline_cal + io_cal
    cal_numerator = 5 * raw_cal + 3
    projected_cal = cal_numerator // 4
    physical_verdict = 800 * unit_ns["EP512"] + 200 * unit_ns["F256"]
    baseline_verdict = sum(
        2000 * unit_ns[f"OPT_{family}"] + 10 * unit_ns[f"SCORE_{family}"]
        for family in ("DIRECT", "MLP", "LINEARBYPASS", "BILINEAR")
    )
    io_verdict = 128 * unit_ns["IO"]
    raw_verdict = physical_verdict + baseline_verdict + io_verdict
    verdict_numerator = 5 * raw_verdict + 3
    projected_verdict = verdict_numerator // 4
    return {
        "measured_max_ns": dict(unit_ns),
        "B512": b512,
        "calibration": {
            "physical": physical_cal,
            "baseline": baseline_cal,
            "io": io_cal,
            "raw": raw_cal,
            "overhead_numerator": cal_numerator,
            "projected_ns": projected_cal,
            "limit_ns": CAL_BUDGET_NS,
            "within_budget": projected_cal <= CAL_BUDGET_NS,
        },
        "verdict": {
            "physical": physical_verdict,
            "baseline": baseline_verdict,
            "io": io_verdict,
            "raw": raw_verdict,
            "overhead_numerator": verdict_numerator,
            "projected_ns": projected_verdict,
            "limit_ns": VERDICT_BUDGET_NS,
            "within_budget": projected_verdict <= VERDICT_BUDGET_NS,
        },
    }


def validate_budget_report(report: Mapping[str, Any]) -> None:
    measured = report.get("measured_max_ns", {})
    repetitions = report.get("repetitions_ns", {})
    boundaries = report.get("unit_boundaries", {})
    expected_units = set(UNIT_NAMES)
    if set(measured) != expected_units or set(repetitions) != expected_units or set(boundaries) != expected_units:
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "GB evidence unit keys")
    expected_boundary_keys = {
        "warmup_count", "measured_count", "reduction", "scalar_materialization",
        "warmup_scalar", "measured_scalars", "io_rituals",
    }
    expected_ritual = {
        "directory_preexists": True,
        "pattern_bytes": 256,
        "payload_bytes": IO_BYTES,
        "payload_sha256": IO_SHA256,
        "open_xb": True,
        "write_complete": True,
        "flush": True,
        "file_fsync": True,
        "replace": True,
        "directory_fsync_after_replace": True,
        "read_chunk_bytes": IO_CHUNK_BYTES,
        "read_chunks": IO_BYTES // IO_CHUNK_BYTES,
        "read_compare": True,
        "unlink": True,
        "directory_fsync_after_unlink": True,
        "tmp_absent": True,
        "final_absent": True,
    }
    for name in UNIT_NAMES:
        rows = repetitions[name]
        if (
            not isinstance(rows, list)
            or len(rows) != 3
            or any(not isinstance(value, int) or value < 0 for value in rows)
            or measured[name] != max(rows)
        ):
            raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", f"GB repetition/max evidence {name}")
        boundary = boundaries[name]
        if (
            set(boundary) != expected_boundary_keys
            or boundary["warmup_count"] != 1
            or boundary["measured_count"] != 3
            or boundary["reduction"] != "max"
            or boundary["scalar_materialization"] is not True
            or not math.isfinite(float(boundary["warmup_scalar"]))
            or len(boundary["measured_scalars"]) != 3
            or any(not math.isfinite(float(value)) for value in boundary["measured_scalars"])
        ):
            raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", f"GB scalar boundary evidence {name}")
        rituals = boundary["io_rituals"]
        if name == "IO":
            if len(rituals) != 4 or any(row != expected_ritual for row in rituals):
                raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "GB IO ritual evidence")
        elif rituals != []:
            raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", f"unexpected IO evidence {name}")
    recomputed = compute_budget({name: int(measured[name]) for name in UNIT_NAMES})
    for key in ("B512", "calibration", "verdict"):
        if canonical_json_bytes(report[key]) != canonical_json_bytes(recomputed[key]):
            raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", f"GB recomputation {key}")


@dataclass(frozen=True)
class DurableIOResult:
    scalar: float
    evidence: dict[str, Any]


def durable_io_unit(
    directory: Path,
    label: str,
    policy: Mapping[str, Any] | None = None,
    *,
    pattern: bytes | None = None,
    return_evidence: bool = False,
) -> float | DurableIOResult:
    policy = production_policy("GB", policy)
    required = {
        "io_bytes": IO_BYTES,
        "io_flush": True,
        "io_file_fsync": True,
        "io_replace": True,
        "io_chunk": IO_CHUNK_BYTES,
        "io_compare": True,
        "io_unlink": True,
        "io_directory_fsync": True,
    }
    if any(policy.get(key) != value for key, value in required.items()):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO policy")
    if not directory.is_dir():
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO directory must exist before timing")
    tmp = directory / f".semantic-ear-mouth-{label}.tmp"
    final = directory / f"semantic-ear-mouth-{label}.bin"
    if tmp.exists() or final.exists():
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO name collision")
    pattern = bytes(range(256)) if pattern is None else pattern
    if pattern != bytes(range(256)):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO immutable pattern")
    payload = pattern * 65_536
    if len(payload) != IO_BYTES or sha256_bytes(payload) != IO_SHA256:
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO payload")
    scalar = 0.0
    ritual = {
        "directory_preexists": True,
        "pattern_bytes": 256,
        "payload_bytes": IO_BYTES,
        "payload_sha256": IO_SHA256,
        "open_xb": False,
        "write_complete": False,
        "flush": False,
        "file_fsync": False,
        "replace": False,
        "directory_fsync_after_replace": False,
        "read_chunk_bytes": IO_CHUNK_BYTES,
        "read_chunks": 0,
        "read_compare": False,
        "unlink": False,
        "directory_fsync_after_unlink": False,
        "tmp_absent": False,
        "final_absent": False,
    }
    try:
        with tmp.open("xb") as handle:
            ritual["open_xb"] = True
            view = memoryview(payload)
            offset = 0
            while offset < len(payload):
                count = handle.write(view[offset:])
                if count is None or count <= 0:
                    raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO short write")
                offset += count
            ritual["write_complete"] = offset == IO_BYTES
            handle.flush()
            ritual["flush"] = True
            os.fsync(handle.fileno())
            ritual["file_fsync"] = True
        os.replace(tmp, final)
        ritual["replace"] = True
        dirfd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(dirfd)
            ritual["directory_fsync_after_replace"] = True
        finally:
            os.close(dirfd)
        digest = hashlib.sha256()
        count = 0
        with final.open("rb") as handle:
            while True:
                chunk = handle.read(IO_CHUNK_BYTES)
                if not chunk:
                    break
                count += len(chunk)
                ritual["read_chunks"] += 1
                digest.update(chunk)
        if count != IO_BYTES or digest.hexdigest() != IO_SHA256:
            raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO read/hash")
        ritual["read_compare"] = True
        scalar = float(count)
        final.unlink()
        ritual["unlink"] = True
        dirfd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(dirfd)
            ritual["directory_fsync_after_unlink"] = True
        finally:
            os.close(dirfd)
    finally:
        if tmp.exists():
            tmp.unlink()
        if final.exists():
            final.unlink()
    if not math.isfinite(scalar):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "IO scalar")
    ritual["tmp_absent"] = not tmp.exists()
    ritual["final_absent"] = not final.exists()
    if return_evidence:
        return DurableIOResult(scalar, ritual)
    return scalar


def time_unit(
    operation: Callable[[], Any], policy: Mapping[str, Any] | None = None
) -> tuple[int, list[int]]:
    policy = production_policy("GB", policy)
    if (
        policy["warmups"] != 1
        or policy["repetitions"] != 3
        or policy["reduction"] != "max"
        or not policy["scalar_materialization"]
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "timing policy")
    # One exact untimed warmup.
    warm = operation()
    if isinstance(warm, np.ndarray):
        scalar = float(warm.reshape(-1)[-1])
    else:
        scalar = float(warm)
    if not math.isfinite(scalar):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "warmup scalar")
    measured: list[int] = []
    for _ in range(3):
        start = time.perf_counter_ns()
        output = operation()
        if isinstance(output, np.ndarray):
            scalar = float(output.reshape(-1)[-1])
        else:
            scalar = float(output)
        if not math.isfinite(scalar):
            raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "measured scalar")
        end = time.perf_counter_ns()
        measured.append(int(end - start))
    return max(measured), measured


# ---------------------------------------------------------------------------
# Fixture self-tests and closed mutation battery
# ---------------------------------------------------------------------------


BOUNDARY_DISPATCH: dict[str, tuple[list[str], str, float, Callable[[float], bool]]] = {
    "le-1e-12": (["M1 tolerance"], "<=", float(M1_TOL), lambda x: x <= M1_TOL),
    "le-1e-10": (["energy tolerance", "literal-zero norm"], "<=", float(LITERAL_ZERO_TOL), lambda x: x <= LITERAL_ZERO_TOL),
    "le-0.002": (["SELECT median endpoint norm"], "<=", float(SELECT_MEDIAN_MAX), lambda x: x <= SELECT_MEDIAN_MAX),
    "le-0.01": (["SELECT p99 endpoint norm"], "<=", float(SELECT_P99_MAX), lambda x: x <= SELECT_P99_MAX),
    "ge-0.47": (["G0B linear action lower"], ">=", float(G0B_LINEAR_LO), lambda x: x >= G0B_LINEAR_LO),
    "le-0.53": (["G0B linear action upper", "G0B linear target/layout flip upper"], "<=", float(G0B_LINEAR_HI), lambda x: x <= G0B_LINEAR_HI),
    "ge-0.95": (["G0B nonlinear action", "G2 EP cosine"], ">=", float(G0B_NONLINEAR_ACTION), lambda x: x >= G0B_NONLINEAR_ACTION),
    "ge-0.90": (["G0B nonlinear flip", "G1 mean action", "G2 EP sign"], ">=", float(G0B_NONLINEAR_FLIP), lambda x: x >= G0B_NONLINEAR_FLIP),
    "ge-0.50": (["G0B positive geometry"], ">=", float(G0B_POSITIVE_GEOMETRY), lambda x: x >= G0B_POSITIVE_GEOMETRY),
    "le-0.05": (["delta and absolute-gap magnitude"], "<=", float(DELTA_ACTION), lambda x: x <= DELTA_ACTION),
    "ge-0.99999": (["BPTT-FD cosine"], ">=", float(G2_BPTT_FD_COSINE), lambda x: x >= G2_BPTT_FD_COSINE),
    "le-0.0001": (["BPTT-FD relative L2"], "<=", float(G2_BPTT_FD_RELATIVE), lambda x: x <= G2_BPTT_FD_RELATIVE),
    "ge-0.99": (["BPTT-FD sign agreement"], ">=", float(G2_BPTT_FD_SIGN), lambda x: x >= G2_BPTT_FD_SIGN),
    "gt-0.000001": (["positive reference block norm"], ">", float(G2_REFERENCE_NORM), lambda x: x > G2_REFERENCE_NORM),
    "le-0.25": (["EP relative L2"], "<=", float(G2_EP_RELATIVE), lambda x: x <= G2_EP_RELATIVE),
    "ge-0.85": (["G1 min action", "G1 mean flip"], ">=", float(G1_MIN_ACTION), lambda x: x >= G1_MIN_ACTION),
    "ge-0.80": (["Useful action"], ">=", float(USEFUL_ACTION), lambda x: x >= USEFUL_ACTION),
    "ge-0.75": (["Useful flip"], ">=", float(USEFUL_FLIP), lambda x: x >= USEFUL_FLIP),
    "lt-0.75": (["meaning-not-causal flip"], "<", float(USEFUL_FLIP), lambda x: x < USEFUL_FLIP),
    "ge-0.15": (["GeometryUseful"], ">=", float(USEFUL_GEOMETRY), lambda x: x >= USEFUL_GEOMETRY),
    "ge-0.10": (["geometry Core delta"], ">=", float(DELTA_GEOMETRY), lambda x: x >= DELTA_GEOMETRY),
    "ge-0.05": (["action/flip Core delta", "RawRise"], ">=", float(DELTA_ACTION), lambda x: x >= DELTA_ACTION),
    "ge-minus-0.03": (["NoninferiorM1"], ">=", float(-NONINFERIOR_M1), lambda x: x >= -NONINFERIOR_M1),
    "le-zero": (["nonpositive geometry", "MOUTH inert"], "<=", 0.0, lambda x: x <= 0.0),
    "gt-zero": (["Pos", "candidate cosine norm"], ">", 0.0, lambda x: x > 0.0),
}

# Several frozen boundary rows intentionally cover multiple production
# consumers of the same numerical threshold.  Keep every named consumer bound
# to the row; a representative constant is not enough to detect drift in a
# different gate.
BOUNDARY_SHARED_CONSTANTS: dict[str, tuple[str, ...]] = {
    "le-1e-10": ("SETTLE_ENERGY_TOL", "LITERAL_ZERO_TOL"),
    "ge-0.95": ("G0B_NONLINEAR_ACTION", "G2_EP_COSINE"),
    "ge-0.90": ("G0B_NONLINEAR_FLIP", "G1_MEAN_ACTION", "G2_EP_SIGN"),
    "ge-0.85": ("G1_MIN_ACTION", "G1_MEAN_FLIP"),
    "le-0.05": ("DELTA_ACTION", "DELTA_FLIP"),
    "ge-0.05": ("DELTA_ACTION", "DELTA_FLIP"),
}


def apply_boundary_fixture(row: Mapping[str, Any]) -> list[bool]:
    fixture_id = str(row["id"])
    if fixture_id in BOUNDARY_DISPATCH:
        uses, op, threshold, predicate = BOUNDARY_DISPATCH[fixture_id]
        if row.get("threshold_uses") != uses or row.get("op") != op or float.fromhex(row["at_hex"]) != threshold:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"boundary dispatch drift {fixture_id}")
        consumers = BOUNDARY_SHARED_CONSTANTS.get(fixture_id, ())
        if any(float(globals()[name]) != threshold for name in consumers):
            raise RigInvalid(
                "RIG-INVALID-G3-SELFTEST",
                f"boundary shared-consumer drift {fixture_id}: {consumers}",
            )
        values = [float.fromhex(row[name]) for name in ("below_hex", "at_hex", "above_hex")]
        return [bool(predicate(value)) for value in values]
    if fixture_id == "abs-le-0.05":
        if row.get("threshold_uses") != ["G0B null geometry"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "absolute boundary dispatch")
        return [abs(float.fromhex(case["value_hex"])) <= G0B_NULL_GEOMETRY for case in row["cases"]]
    if fixture_id == "holm-integer-boundaries":
        return [
            case["q"] * SIGN_PERCENT_SCALE * (4 - case["rank"]) <= SIGN_MASK_COUNT
            for case in row["cases"]
        ]
    if fixture_id == "count-ge-9":
        if row.get("threshold_uses") != ["Pos", "nonpositive-geometry count"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "count boundary dispatch")
        return [case["value"] >= SEED_COUNT_GATE for case in row["cases"]]
    if fixture_id == "budget-calibration-integer":
        if row["threshold"] != CAL_BUDGET_NS:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "calibration budget boundary")
        return [case["projected_ns"] <= CAL_BUDGET_NS for case in row["cases"]]
    if fixture_id == "budget-verdict-integer":
        if row["threshold"] != VERDICT_BUDGET_NS:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "verdict budget boundary")
        return [case["projected_ns"] <= VERDICT_BUDGET_NS for case in row["cases"]]
    raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"boundary fixture {fixture_id}")


def validate_boundary_fixtures(fixtures: Mapping[str, Any]) -> list[dict[str, Any]]:
    rows = fixtures["boundary_fixtures"]
    if len(rows) != 30 or len({row["id"] for row in rows}) != 30:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "boundary fixture count")
    expected_ids = set(BOUNDARY_DISPATCH) | {
        "abs-le-0.05", "holm-integer-boundaries", "count-ge-9",
        "budget-calibration-integer", "budget-verdict-integer",
    }
    if {row["id"] for row in rows} != expected_ids:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "boundary dispatch coverage")
    traces: list[dict[str, Any]] = []
    for row in rows:
        actual = apply_boundary_fixture(row)
        expected = row.get("expected_below_at_above", [case["expected"] for case in row.get("cases", [])])
        if actual != expected:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"boundary {row['id']}: {actual} != {expected}")
        traces.append({"id": row["id"], "actual": actual, "passed": True})
    return traces


def _gradient_vector_case(case_id: str) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    if case_id == "block-isolation-tiny-mouth":
        return {
            "ear": (np.full(32, 2.0**20), np.full(32, 2.0**20)),
            "mouth": (np.full(16, 1e-8), np.full(16, 1.0)),
        }
    if case_id == "block-isolation-zero-mouth":
        return {
            "ear": (np.full(32, 2.0**20), np.full(32, 2.0**20)),
            "mouth": (np.full(16, 0.0), np.full(16, 1.0)),
        }
    if case_id == "reference-denominator-asymmetry":
        return {"ear": (np.full(32, 1.28), np.full(32, 1.0)), "mouth": (np.full(16, 1.28), np.full(16, 1.0))}
    if case_id == "exact-zero-sign-both-blocks":
        return {
            "ear": (np.tile(np.array([-1.0, -0.0, 0.0, -1.0]), 8), np.tile(np.array([-1.0, 0.0, 1.0, 0.0]), 8)),
            "mouth": (np.tile(np.array([-1.0, -0.0, 0.0, -1.0]), 4), np.tile(np.array([-1.0, 0.0, 1.0, 0.0]), 4)),
        }
    raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"gradient vector fixture {case_id}")


def _assert_hex(actual: float, expected_hex: str, label: str) -> None:
    if np.float64(actual) != np.float64(float.fromhex(expected_hex)):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"{label}: {actual.hex()} != {expected_hex}")


def validate_gradient_vector_fixtures(fixtures: Mapping[str, Any]) -> list[dict[str, Any]]:
    rows = fixtures["gradient_comparator"]["vector_fixtures"]
    if len(rows) != 4:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "gradient vector fixture count")
    traces: list[dict[str, Any]] = []
    for row in rows:
        vectors = _gradient_vector_case(row["id"])
        conjunction = True
        detail: dict[str, Any] = {}
        for block in ("ear", "mouth"):
            candidate, reference = vectors[block]
            metrics = compare_gradient_block(candidate, reference)
            expected = row["blocks"][block]["expected"]
            mapping = {
                "cos_hex": "cosine",
                "rel_l2_hex": "relative_l2",
                "sign_hex": "sign_agreement",
                "norm_candidate_hex": "candidate_norm",
                "norm_reference_hex": "reference_norm",
                "reference_denominator_rel_hex": "relative_l2",
            }
            for expected_key, actual_key in mapping.items():
                if expected_key in expected:
                    _assert_hex(metrics[actual_key], expected[expected_key], f"{row['id']}/{block}/{expected_key}")
            bptt_pass, _ = comparator_pass(candidate, reference, "BPTT-FD")
            ep_pass, _ = comparator_pass(candidate, reference, "EP-FD")
            if "pass_bptt_fd" in expected and bptt_pass != expected["pass_bptt_fd"]:
                raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"{row['id']}/{block}/BPTT pass")
            if "pass_ep_reference" in expected and ep_pass != expected["pass_ep_reference"]:
                raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"{row['id']}/{block}/EP pass")
            conjunction = conjunction and bptt_pass
            detail[block] = {
                key: (value if math.isfinite(value) else "undefined-zero-candidate")
                for key, value in metrics.items()
            }
        if conjunction != row["expected_blockwise_conjunction"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"{row['id']} conjunction")
        traces.append({"id": row["id"], "passed": True, "detail": detail})
    for row in fixtures["gradient_comparator"]["zero_cases"]:
        def parsed(value: str) -> np.float64:
            if value in ("0", "+0"):
                return np.float64(0.0)
            if value == "-0":
                return np.float64(-0.0)
            return np.float64(value)

        candidate = sign_vector(np.array([parsed(row["candidate"])]))[0]
        reference = sign_vector(np.array([parsed(row["reference"])]))[0]
        if bool(candidate == reference) != row["expected_agree"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "gradient zero sign")
    return traces


def validate_router_fixtures(fixtures: Mapping[str, Any]) -> dict[str, Any]:
    routers = fixtures["router_fixtures"]
    if routers["gate_order"] != list(GATE_NAMES) or len(routers["gates"]) != 10:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "gate router shape")
    for row in routers["gates"]:
        if gate_token(row["values"]) != row["expected_first_token"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"gate route {row}")
    axis_specs = {
        "ear": (
            (
                "EAR-2-PASS",
                "EAR-2-MATCHES-LEGAL-M1",
                "EAR-2-LEGAL-M1-STANDS",
                "EAR-2-RANDOM-OR-HASH-STANDS(CONTROL=HASH)",
                "EAR-2-RANDOM-OR-HASH-STANDS(CONTROL=UNTRAINED)",
                "EAR-2-LEARNED-NOT-USEFUL",
                "EAR-2-MEANING-NOT-CAUSAL",
            ),
            "EAR-2-UNRESOLVED",
        ),
        "separation": (
            (
                "SEPARATION-2-PASS",
                "SEPARATION-2-GEOMETRY-WITHOUT-USE",
                "SEPARATION-2-USE-WITHOUT-GEOMETRY",
                "SEPARATION-2-FAIL",
            ),
            "SEPARATION-2-UNRESOLVED",
        ),
        "mouth": (("MOUTH-3-PASS", "MOUTH-3-PASS-ONLY-WITH-LEGAL-M1", "MOUTH-3-INERT"), "MOUTH-3-UNRESOLVED"),
    }
    for axis, (tokens, residual) in axis_specs.items():
        for row in routers[axis]:
            actual = first_branch_token(row["branch_predicates"], tokens, residual)
            if actual != row["expected_first_token"]:
                raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"{axis} route {row}")
    for row in routers["composite"]:
        passed = bool(
            row["ear"] == "EAR-2-PASS"
            and row["separation"] == "SEPARATION-2-PASS"
            and row["mouth"] == "MOUTH-3-PASS"
            and row["route_core"]
            and row["holm"]
        )
        actual = (
            "SEMANTIC-EAR-MOUTH-PASS"
            if passed
            else (
                "SEMANTIC-EAR-MOUTH-PARTIAL("
                f"EAR={row['ear']},SEPARATION={row['separation']},MOUTH={row['mouth']},"
                f"ROUTE_CORE={int(row['route_core'])},HOLM={int(row['holm'])})"
            )
        )
        if actual != row["expected_first_token"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"composite route {row}")
    recipes = {recipe_id: evaluate_metric_recipe(recipe_id, fixtures) for recipe_id in fixtures["metric_recipes"]}
    if len(recipes) != 19:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "metric recipe count")
    return {
        "gate_routes": len(routers["gates"]),
        "ear_routes": len(routers["ear"]),
        "separation_routes": len(routers["separation"]),
        "mouth_routes": len(routers["mouth"]),
        "composite_routes": len(routers["composite"]),
        "metric_recipes": {key: value["token"] for key, value in recipes.items()},
    }


PRISTINE_CONTRACT: dict[str, dict[str, Any]] = {
    "P": {
        "candidate_aliasing": False,
        "depth_carry": False,
        "overlay": False,
        "verdict_baseline_source": "winner",
        "verdict_labels": "xor",
        "scientific_float_dtype": "<f8",
        "reverse_intermediate_dtype": "<f8",
        "physical_optimizer": "projected-GD",
        "baseline_optimizer": "classic-Adam",
        "dirty": False,
        "adjudicator_blob": "reviewed",
        "artifact_rig_sha256_present": True,
        "baseline_world": "w_tilde",
        "geometry_primary": "mouth-cut",
        "d0_settle_calls": 0,
        "g_joint_settle_calls": 0,
        "omp_threads": "1",
        "reverse_mode": "manual-NumPy",
        "training_gradient": "analytic",
        "python": "3.11.7",
        "numpy": "2.3.4",
        "jsonschema": "4.25.1",
        "json_separators": [",", ":"],
        "array_endian": "<f8",
        "requirements_blob": "reviewed",
        "checkpoint_accounting": "final-record-least-fixed-point",
    },
    "G0A": {
        "select_residues": [4, 5],
        "train_active_coordinates": 48,
        "m1_row0_scale": 1.0,
        "m1_a0_sign": "frozen",
        "m1_t0_sign": "frozen",
        "hash_row0_scale": 1.0,
        "component2_u": 0,
        "component6_shape": [512],
        "component6_order": "ascending",
        "component6_tie_key": ["raw", "index"],
        "component6_flip_count_per_stratum": 128,
        "component6_balance_assertion": True,
        "component6_mask_hash_object": "mask",
        "component7_calls": "one-global",
        "component7_target_local_id": False,
        "component7_layout_local_id": False,
        "component9_u_offset": 0,
        "component9_high": 23,
        "component9_shape": [64],
        "component9_rng_calls": 1,
        "perm23_order": "lexicographic",
        "rewire_convention": "pi",
        "perm23_identity": False,
        "component9_draw_unit": "pair",
        "rewire_expansion": "shared-four",
        "z_raw_nu_e_columns": 12,
        "z_bi_order": "j-fast",
        "z_lb_shape": [256, 16],
        "baseline_feature_hash": True,
        "same_pairs": "unordered",
        "cross_pairs": "all-cross",
        "cross_matched_pairs": 64,
        "geometry_pair_hash": "frozen",
        "off_tie_index": "pair-rank",
        "d0_tie_index": "pair-rank",
        "positive_theta_hash": "frozen",
        "component10_seed": 990099100000,
        "geometry_reduction": "weighted-np-sum",
        "nonphysical_tie": "pair-rank-mod-2",
    },
    "GSETTLE": {
        "manifest_has_s20_plus": True,
        "manifest_has_s21_fd": True,
        "manifest_has_s12_bptt": True,
        "manifest_has_s31_scrambled": True,
        "manifest_has_s33_world_cut": True,
        "endpoint_pooling": False,
        "p99": "z[253]",
        "plus_endpoint_object": "grad(H+beta*C)",
        "plus_step_energy": "H+beta*C",
        "mouth_cut_endpoint": "grad(H_body)",
    },
    "GB": {
        "r_cal_score_direct": 36,
        "r_verdict_score_direct": 10,
        "r_cal_f512": 36,
        "r_cal_score512_mlp": 36,
        "score512_linearbypass_unit": "SCORE512_LINEARBYPASS",
        "io_bytes": 16_777_216,
        "io_flush": True,
        "io_file_fsync": True,
        "io_replace": True,
        "io_chunk": 1_048_576,
        "io_compare": True,
        "io_unlink": True,
        "io_directory_fsync": True,
        "warmups": 1,
        "repetitions": 3,
        "reduction": "max",
        "scalar_materialization": True,
    },
    "G0B": {"linear_action": True, "linear_target_flip": True, "linear_layout_flip": True},
    "G1": {"enabled": True},
    "G2R": {
        "candidate": "j*",
        "checkpoint": "EP-EPOCH-4",
        "select_batch": 256,
        "first_ear_coordinate": "frozen",
        "h": 0.0001,
        "objective": "task-only-C",
        "ep_sign": 1,
        "bptt_fd_operator": ">=",
        "reference_norm_operator": ">",
        "sign_zero": 0,
        "block_mode": "separate",
        "relative_denominator": "reference",
        "mouth_block": True,
        "ep_fd_comparison": True,
        "cosine_epsilon": 0.0,
        "drop_zero_coordinates": False,
    },
    "G2N": {"literal_zero_ep_ear0": 0.0},
    "G3": {
        "scrambled_count": 12,
        "selection_fields": ["A", "F", "L", "id"],
        "selection_order": ["A", "F", "L", "id"],
        "selection_f_aggregation": "min",
        "selection_epoch": "final",
        "selection_tie": "lower-id",
        "selection_scope": "global",
        "selection_metric_scope": "coherent",
        "selection_exact_ties": "single",
        "bilinear_role": "ceiling",
        "holm_family": ["EAR", "SEPARATION", "MOUTH", "COMPOSITE"],
        "t_obs": "sum",
        "holm_operator": "<=",
        "holm_tie": "lower-id",
        "holm_order": "ascending",
        "ear_random_predicate": "Useful(control)&Resolved(control,learned)",
        "ear_not_useful_branch": True,
        "rewired_claim": "wiring-and-resettle",
        "gate_has_gsettle": True,
        "selection_loss": "task-only",
    },
}


def build_validation_state() -> dict[str, Any]:
    """Materialize the same production inputs consumed by the gate validators.

    The mutation battery never stores an expected gate or token in this object.
    It contains generated arrays, manifests, provenance/configuration, and gate
    inputs.  Calibration calls these validators on its own bundle before using
    a generated byte; G3 mutates a deep copy and calls the identical validators.
    """

    state: dict[str, Any] = copy.deepcopy(PRISTINE_CONTRACT)
    splits, _ = data_census()
    noises, _ = pair_noise(MUTATION_SEED, splits)
    theta0, p0, j0, _ = initialize_physics(MUTATION_SEED)
    hash_matrix, _ = hash_ear(MUTATION_SEED)
    shuffled, shuffle_receipt = label_shuffle(MUTATION_SEED, splits["TRAIN"])
    rewires: dict[str, np.ndarray] = {}
    for parent in EAR_PARENTS:
        for stream in range(12):
            for split_name in ("SELECT", "VERDICT"):
                episodes, _ = rewire_table(MUTATION_SEED, parent, stream, split_name)
                rewires[f"{parent}/{stream}/{split_name}"] = episodes
    geometry_arrays, _ = geometry_pair_arrays()
    theta_positive = np.zeros((256, 12), dtype=np.float64)
    for pair in range(64):
        for target in (0, 1):
            for layout in (0, 1):
                theta_positive[4 * pair + 2 * target + layout, :] = np.float64(np.pi) * np.float64(target)
    null_raw = array_le(
        np.random.Generator(np.random.PCG64(990099100000)).standard_normal((256, 24), dtype=np.float64), "<f8"
    )
    manifest, manifest_receipt = build_settle_manifest()
    select_batch = make_batch(splits["SELECT"], noises["SELECT"])
    null_batch = slice_batch(select_batch, range(8))
    null_params = PhysicsParams(project_rows_unit(p0 * 10.0), project_rows_unit(j0 * 10.0))
    null_bptt, _ = literal_zero_bptt(
        theta0,
        null_params,
        null_batch,
        0.30,
        2,
        require_select_endpoint=False,
    )
    null_ep, _ = ep_gradient(
        theta0,
        null_params,
        null_batch,
        0.30,
        2,
        0.05,
        literal_zero_cost=True,
    )
    null_bptt_ear, null_bptt_mouth = gradient_blocks(null_bptt)
    null_ep_ear, null_ep_mouth = gradient_blocks(null_ep)
    state["P"]["candidate_params"] = [PhysicsParams(p0.copy(), j0.copy()), PhysicsParams(p0.copy(), j0.copy())]
    state["P"]["depth_initializations"] = {48: theta0.copy(), 96: theta0.copy()}
    state["P"]["verdict_label_array"] = splits["VERDICT"].label.copy()
    state["P"]["scientific_array"] = splits["TRAIN"].x.copy()
    state["P"]["reverse_intermediate"] = np.zeros((8, 24), dtype=np.float64)
    state["P"]["adjudicator_bytes"] = ADJUDICATOR_PATH.read_bytes() if ADJUDICATOR_PATH.exists() else b""
    state["P"]["artifact_metadata"] = {"rig_sha256": sha256_file(RIG_PATH)}
    checkpoint_boundary = boundary_checkpoint_probe()["at_cap"]
    state["P"]["checkpoint_boundary_record"] = checkpoint_boundary["record"]
    state["P"]["checkpoint_boundary_metadata"] = checkpoint_boundary["metadata"]
    state["P"]["hashed_array"] = splits["TRAIN"].x.copy()
    state["P"]["requirements_bytes"] = REQUIREMENTS_PATH.read_bytes()
    state["P"]["call_log"] = []
    state["P"]["runtime_environment"] = {
        "python": "3.11.7",
        "numpy": "2.3.4",
        "jsonschema": "4.25.1",
        "OMP_NUM_THREADS": "1",
    }
    state["G0A"]["splits"] = splits
    state["G0A"]["ear_initializations"] = [p0.copy(), p0.copy()]
    state["G0A"]["noise_tables"] = noises
    state["G0A"]["m1_matrix"] = m1_matrix()
    state["G0A"]["hash_matrix"] = hash_matrix
    state["G0A"]["shuffle_labels"] = shuffled
    state["G0A"]["shuffle_receipt"] = shuffle_receipt
    state["G0A"]["rewire_tables"] = rewires
    state["G0A"]["geometry_arrays"] = geometry_arrays
    state["G0A"]["positive_theta"] = array_le(theta_positive, "<f8")
    state["G0A"]["null_raw"] = null_raw
    state["G0A"]["off_actions"] = off_actions(select_batch)
    state["G0A"]["d0_actions"] = d0_actions(theta0, select_batch)
    state["G0A"]["select_batch"] = select_batch
    state["GSETTLE"]["manifest"] = manifest
    state["GSETTLE"]["manifest_receipt"] = manifest_receipt
    state["GB"]["unit_ns"] = {name: 1 for name in UNIT_NAMES}
    state["G0B"]["linear_metrics"] = {
        "DIRECT": {"A": 0.5, "T": 0.5, "Q": 0.5},
        "LINEAR-BYPASS": {"A": 0.5, "T": 0.5, "Q": 0.5},
    }
    state["G0B"]["nonlinear_metrics"] = {
        "MLP": {"A": 0.95, "F": 0.90},
        "BILINEAR": {"A": 0.95, "F": 0.90},
    }
    state["G0B"]["geometry"] = {"positive": 2.0000000000000004, "null": -0.0018927865197537713}
    state["G2R"]["ear_candidate"] = np.ones(32, dtype=np.float64)
    state["G2R"]["ear_reference"] = np.ones(32, dtype=np.float64)
    state["G2R"]["mouth_candidate"] = np.ones(16, dtype=np.float64)
    state["G2R"]["mouth_reference"] = np.ones(16, dtype=np.float64)
    state["G2N"]["bptt_ear_vector"] = null_bptt_ear
    state["G2N"]["bptt_mouth_vector"] = null_bptt_mouth
    state["G2N"]["ep_ear_vector"] = null_ep_ear
    state["G2N"]["ep_mouth_vector"] = null_ep_mouth
    state["G3"]["fixtures"] = load_canonical_json(FIXTURE_PATH)
    return state


def _state_fingerprint(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        dtype = value.dtype.str if value.dtype.kind != "b" else "|u1"
        return {"array": True, "dtype": dtype, "shape": list(value.shape), "sha256": sha256_bytes(np.ascontiguousarray(value).tobytes())}
    if isinstance(value, PhysicsParams):
        return {"PhysicsParams": {"P": _state_fingerprint(value.P), "J": _state_fingerprint(value.J)}}
    if isinstance(value, SplitData):
        return {
            "SplitData": value.name,
            "tuples": _state_fingerprint(value.tuples),
            "x": _state_fingerprint(value.x),
            "target": _state_fingerprint(value.target),
            "layout": _state_fingerprint(value.layout),
            "label": _state_fingerprint(value.label),
            "pair_rank": _state_fingerprint(value.pair_rank),
            "global_rank": _state_fingerprint(value.global_rank),
        }
    if isinstance(value, BatchInput):
        return {"BatchInput": {key: _state_fingerprint(getattr(value, key)) for key in ("split", "x", "noise", "layout", "label", "target", "pair_rank")}}
    if isinstance(value, bytes):
        return {"bytes": len(value), "sha256": sha256_bytes(value)}
    if isinstance(value, Mapping):
        return {str(key): _state_fingerprint(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_state_fingerprint(item) for item in value]
    return _normalize_json(value)


def contract_hash(state: Mapping[str, Any]) -> str:
    return sha256_bytes(canonical_json_bytes(_state_fingerprint(state)))


def validate_p_state(row: Mapping[str, Any]) -> bool:
    try:
        candidates = row["candidate_params"]
        no_alias = candidates[0] is not candidates[1] and candidates[0].P is not candidates[1].P and candidates[0].J is not candidates[1].J
        common_bytes = candidates[0].hashes() == candidates[1].hashes()
        depth_init = row["depth_initializations"]
        depth_common = np.array_equal(depth_init[48], depth_init[96])
        verdict_labels = row["verdict_label_array"]
        expected_verdict = build_split("VERDICT").label
        exact = (
            no_alias
            and common_bytes
            and depth_common
            and row["overlay"] is False
            and row["verdict_baseline_source"] == "winner"
            and row["verdict_labels"] == "xor"
            and np.array_equal(verdict_labels, expected_verdict)
            and row["scientific_array"].dtype.str == "<f8"
            and row["reverse_intermediate"].dtype.str == "<f8"
            and row["physical_optimizer"] == "projected-GD"
            and row["baseline_optimizer"] == "classic-Adam"
            and row["dirty"] is False
            and row["adjudicator_blob"] == "reviewed"
            and len(row["adjudicator_bytes"]) > 0
            and row["artifact_rig_sha256_present"] is True
            and isinstance(row["artifact_metadata"].get("rig_sha256"), str)
            and len(row["artifact_metadata"]["rig_sha256"]) == 64
            and row["baseline_world"] == "w_tilde"
            and row["geometry_primary"] == "mouth-cut"
            and row["d0_settle_calls"] == 0
            and row["g_joint_settle_calls"] == 0
            and row["call_log"] == []
            and row["omp_threads"] == "1"
            and row["reverse_mode"] == "manual-NumPy"
            and row["training_gradient"] == "analytic"
            and row["python"] == "3.11.7"
            and row["numpy"] == "2.3.4"
            and row["jsonschema"] == "4.25.1"
            and row["runtime_environment"] == {
                "python": "3.11.7",
                "numpy": "2.3.4",
                "jsonschema": "4.25.1",
                "OMP_NUM_THREADS": "1",
            }
            and row["json_separators"] == [",", ":"]
            and row["array_endian"] == "<f8"
            and row["hashed_array"].dtype.str == "<f8"
            and row["requirements_blob"] == "reviewed"
            and row["requirements_bytes"] == b"jsonschema==4.25.1\nnumpy==2.3.4\n"
            and row["checkpoint_accounting"] == "final-record-least-fixed-point"
            and validate_boundary_checkpoint_state(row)
            and row["candidate_aliasing"] is False
            and row["depth_carry"] is False
            and row["scientific_float_dtype"] == "<f8"
            and row["reverse_intermediate_dtype"] == "<f8"
        )
        return bool(exact)
    except (KeyError, TypeError, ValueError, IndexError):
        return False


def _validate_existing_splits(splits: Mapping[str, SplitData]) -> bool:
    try:
        expected_counts = {"TRAIN": (128, 512), "SELECT": (64, 256), "VERDICT": (64, 256)}
        surfaces: dict[str, set[tuple[int, ...]]] = {}
        for name, data in splits.items():
            if (data.n_pair, data.n_episode) != expected_counts[name]:
                return False
            if len(active_coordinates(data)) != 48:
                return False
            if not np.array_equal(np.bincount(data.label, minlength=2), np.array([data.n_episode // 2] * 2)):
                return False
            surfaces[name] = {tuple(int(x) for x in row[:5]) for row in data.tuples}
        return all(not (surfaces[a] & surfaces[b]) for a, b in itertools.combinations(surfaces, 2))
    except (KeyError, ValueError, IndexError):
        return False


def validate_g0a_state(row: Mapping[str, Any]) -> bool:
    try:
        splits = row["splits"]
        if not _validate_existing_splits(splits):
            return False
        validate_m1(row["m1_matrix"], splits)
        if np.any(np.abs(np.linalg.norm(row["hash_matrix"], axis=1) - 1.0) > 1e-12):
            return False
        if row["select_residues"] != [4, 5] or row["train_active_coordinates"] != 48:
            return False
        if row["m1_row0_scale"] != 1.0 or row["m1_a0_sign"] != "frozen" or row["m1_t0_sign"] != "frozen":
            return False
        if row["hash_row0_scale"] != 1.0 or row["component2_u"] != 0:
            return False
        if not np.array_equal(row["ear_initializations"][0], row["ear_initializations"][1]):
            return False
        shuffled_expected, shuffle_receipt = label_shuffle(MUTATION_SEED, splits["TRAIN"], row)
        if not np.array_equal(row["shuffle_labels"], shuffled_expected) or row["shuffle_receipt"] != shuffle_receipt:
            return False
        expected_noises, _ = pair_noise(MUTATION_SEED, splits, row)
        if any(not np.array_equal(row["noise_tables"][name], expected_noises[name]) for name in splits):
            return False
        for key, value in row["rewire_tables"].items():
            parent, stream, split = key.split("/")
            expected_rewire, _ = rewire_table(MUTATION_SEED, parent, int(stream), split, policy=row)
            if not np.array_equal(value, expected_rewire):
                return False
        actual_arrays = row["geometry_arrays"]
        # Registered weights enter the ordinary production operation before
        # regeneration/hash equality.  M057 and M087 must die on their changed
        # numerical output, not on a decorative policy sentinel.
        validate_geometry_fixtures(actual_arrays, row)
        validate_geometry_weight_consumption(actual_arrays, row)
        arrays, _ = geometry_pair_arrays(row)
        for name, expected in arrays.items():
            if not np.array_equal(actual_arrays[name], expected):
                return False
        theta = row["positive_theta"]
        vector = array_le(np.concatenate((np.cos(theta), np.sin(theta)), axis=1), "<f8")
        normalized = array_le(vector / np.linalg.norm(vector, axis=1, keepdims=True), "<f8")
        if array_sha256(theta, "<f8") != "3bbf3aae0c6ad9b7eebfe98411bb73d1ad12d4ffd3dd9135032e4f88ce155c96":
            return False
        if array_sha256(normalized, "<f8") != "86b465ae6305428fbbfeaf23d4499eaabda26c14af873d5e36a7acb7d09f8389":
            return False
        if array_sha256(row["null_raw"], "<f8") != "017e9bebc3b5b8c98a63c64597cc990665554e999ecdd2a34dee5be3eb939bed":
            return False
        batch = row["select_batch"]
        if action_metrics(row["off_actions"], batch) != {"A": 0.5, "T": 0.0, "Q": 0.0, "F": 0.0}:
            return False
        if action_metrics(row["d0_actions"], batch) != {"A": 0.5, "T": 0.0, "Q": 0.0, "F": 0.0}:
            return False
        scalar_expected = {
            "component6_shape": [512], "component6_order": "ascending", "component6_tie_key": ["raw", "index"],
            "component6_flip_count_per_stratum": 128, "component6_balance_assertion": True,
            "component6_mask_hash_object": "mask", "component7_calls": "one-global",
            "component7_target_local_id": False, "component7_layout_local_id": False,
            "component9_u_offset": 0, "component9_high": 23, "component9_shape": [64], "component9_rng_calls": 1,
            "perm23_order": "lexicographic", "rewire_convention": "pi", "perm23_identity": False,
            "component9_draw_unit": "pair", "rewire_expansion": "shared-four", "z_raw_nu_e_columns": 12,
            "z_bi_order": "j-fast", "z_lb_shape": [256, 16], "baseline_feature_hash": True,
            "same_pairs": "unordered", "cross_pairs": "all-cross", "cross_matched_pairs": 64,
            "geometry_pair_hash": "frozen", "off_tie_index": "pair-rank",
            "d0_tie_index": "pair-rank", "positive_theta_hash": "frozen", "component10_seed": 990099100000,
            "geometry_reduction": "weighted-np-sum", "nonphysical_tie": "pair-rank-mod-2",
        }
        return all(row.get(key) == value for key, value in scalar_expected.items())
    except (RigInvalid, KeyError, TypeError, ValueError, IndexError, FloatingPointError):
        return False


def validate_gsettle_state(row: Mapping[str, Any]) -> bool:
    try:
        validate_settle_manifest(row["manifest"], row["manifest_receipt"])
        expected = {
            "manifest_has_s20_plus": True, "manifest_has_s21_fd": True, "manifest_has_s12_bptt": True,
            "manifest_has_s31_scrambled": True, "manifest_has_s33_world_cut": True, "endpoint_pooling": False,
            "p99": "z[253]", "plus_endpoint_object": "grad(H+beta*C)", "plus_step_energy": "H+beta*C",
            "mouth_cut_endpoint": "grad(H_body)",
        }
        return all(row.get(key) == value for key, value in expected.items())
    except (RigInvalid, KeyError, TypeError):
        return False


def validate_gb_state(row: Mapping[str, Any]) -> bool:
    expected = {
        "r_cal_score_direct": 36, "r_verdict_score_direct": 10, "r_cal_f512": 36,
        "r_cal_score512_mlp": 36, "score512_linearbypass_unit": "SCORE512_LINEARBYPASS",
        "io_bytes": IO_BYTES, "io_flush": True, "io_file_fsync": True, "io_replace": True,
        "io_chunk": IO_CHUNK_BYTES, "io_compare": True, "io_unlink": True, "io_directory_fsync": True,
        "warmups": 1, "repetitions": 3, "reduction": "max", "scalar_materialization": True,
    }
    try:
        budget = compute_budget(row["unit_ns"], row)
        return all(row.get(key) == value for key, value in expected.items()) and budget["B512"] == 3
    except (RigInvalid, KeyError, TypeError):
        return False


def validate_g0b_state(row: Mapping[str, Any]) -> bool:
    try:
        linear = row["linear_metrics"]
        nonlinear = row["nonlinear_metrics"]
        actual = all(
            0.47 <= linear[name]["A"] <= 0.53 and linear[name]["T"] <= 0.53 and linear[name]["Q"] <= 0.53
            for name in ("DIRECT", "LINEAR-BYPASS")
        ) and all(nonlinear[name]["A"] >= 0.95 and nonlinear[name]["F"] >= 0.90 for name in ("MLP", "BILINEAR"))
        actual = actual and row["geometry"]["positive"] >= 0.50 and abs(row["geometry"]["null"]) <= 0.05
        return bool(actual and row["linear_action"] and row["linear_target_flip"] and row["linear_layout_flip"])
    except (KeyError, TypeError):
        return False


def validate_g2r_state(row: Mapping[str, Any]) -> bool:
    try:
        scalar_expected = {
            "candidate": "j*", "checkpoint": "EP-EPOCH-4", "select_batch": 256,
            "first_ear_coordinate": "frozen", "h": 0.0001, "objective": "task-only-C", "ep_sign": 1,
            "bptt_fd_operator": ">=", "reference_norm_operator": ">", "sign_zero": 0,
            "block_mode": "separate", "relative_denominator": "reference", "mouth_block": True,
            "ep_fd_comparison": True, "cosine_epsilon": 0.0, "drop_zero_coordinates": False,
        }
        if not all(row.get(key) == value for key, value in scalar_expected.items()):
            return False
        ear_pass, _ = comparator_pass(row["ear_candidate"], row["ear_reference"], "BPTT-FD", row)
        mouth_pass, _ = comparator_pass(row["mouth_candidate"], row["mouth_reference"], "BPTT-FD", row)
        return bool(ear_pass and mouth_pass)
    except (RigInvalid, KeyError, TypeError, FloatingPointError):
        return False


def validate_g2n_state(row: Mapping[str, Any]) -> bool:
    try:
        return bool(
            row["literal_zero_ep_ear0"] == 0.0
            and vector_norm(row["bptt_ear_vector"]) <= 1e-10
            and vector_norm(row["bptt_mouth_vector"]) <= 1e-10
            and vector_norm(row["ep_ear_vector"]) <= 1e-10
            and vector_norm(row["ep_mouth_vector"]) <= 1e-10
        )
    except (KeyError, TypeError, FloatingPointError):
        return False


def validate_g3_state(row: Mapping[str, Any]) -> bool:
    expected = {
        "scrambled_count": 12, "selection_fields": ["A", "F", "L", "id"],
        "selection_order": ["A", "F", "L", "id"], "selection_f_aggregation": "min",
        "selection_epoch": "final", "selection_tie": "lower-id", "selection_scope": "global",
        "selection_metric_scope": "coherent", "selection_exact_ties": "single", "bilinear_role": "ceiling",
        "holm_family": ["EAR", "SEPARATION", "MOUTH", "COMPOSITE"], "t_obs": "sum",
        "holm_operator": "<=", "holm_tie": "lower-id", "holm_order": "ascending",
        "ear_random_predicate": "Useful(control)&Resolved(control,learned)", "ear_not_useful_branch": True,
        "rewired_claim": "wiring-and-resettle", "gate_has_gsettle": True, "selection_loss": "task-only",
    }
    try:
        if not all(row.get(key) == value for key, value in expected.items()):
            return False
        probe_table = {
            0: [{"A": 0.5, "F": 0.5, "L": 1.0}] * 3,
            1: [{"A": 0.5, "F": 0.5, "L": 1.0}] * 3,
        }
        winner, _ = select_one(probe_table, row)
        if winner != 0:
            return False
        sign_permutation_q(np.ones(10, dtype=np.float64), row)
        holm_family({name: 1 for name in HYPOTHESIS_IDS}, row)
        validate_boundary_fixtures(row["fixtures"])
        validate_gradient_vector_fixtures(row["fixtures"])
        validate_router_fixtures(row["fixtures"])
        return True
    except (RigInvalid, KeyError, TypeError, FloatingPointError):
        return False


def validate_contract(state: Mapping[str, Mapping[str, Any]]) -> tuple[list[bool], str | None, str]:
    validators: dict[str, Callable[[Mapping[str, Any]], bool]] = {
        "P": validate_p_state,
        "G0A": validate_g0a_state,
        "GSETTLE": validate_gsettle_state,
        "GB": validate_gb_state,
        "G0B": validate_g0b_state,
        "G1": lambda row: row.get("enabled") is True,
        "G2R": validate_g2r_state,
        "G2N": validate_g2n_state,
        "G3": validate_g3_state,
    }
    values: list[bool] = []
    first_false: str | None = None
    for gate in GATE_NAMES:
        # Mutation isolation declares all unrelated later predicates true.  The
        # production router is fail-fast, so do not execute a later gate after
        # the first ordinary validator has failed.
        valid = True if first_false is not None else (gate in state and validators[gate](state[gate]))
        values.append(valid)
        if not valid and first_false is None:
            first_false = gate
    return values, first_false, gate_token(values)


MUTATION_REGISTRY: dict[str, tuple[str, Callable[[MutableMapping[str, Any]], None]]] = {}


def closed_opcode(mutation_id: str, replacement: str) -> Callable[[Callable[[MutableMapping[str, Any]], None]], Callable[[MutableMapping[str, Any]], None]]:
    def decorate(function: Callable[[MutableMapping[str, Any]], None]) -> Callable[[MutableMapping[str, Any]], None]:
        if mutation_id in MUTATION_REGISTRY:
            raise RuntimeError(f"duplicate mutation {mutation_id}")
        MUTATION_REGISTRY[mutation_id] = (replacement, function)
        return function

    return decorate


def _set(state: MutableMapping[str, Any], gate: str, key: str, value: Any) -> None:
    state[gate][key] = value


@closed_opcode("M001", "SELECT residues [4,5] -> [3,5] (overlaps TRAIN)")
def semantic_v13_mutation_M001(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["splits"]["SELECT"] = build_split("SELECT", (3, 5))
    _set(state, "G0A", "select_residues", [3, 5])


@closed_opcode("M002", "all TRAIN S3 token coordinates -> S2 (missing active coordinate)")
def semantic_v13_mutation_M002(state: MutableMapping[str, Any]) -> None:
    train = state["G0A"]["splits"]["TRAIN"]
    x = train.x.copy()
    for slot in range(3):
        s2 = 16 * slot + TOKEN_INDEX["S2"]
        s3 = 16 * slot + TOKEN_INDEX["S3"]
        x[:, s2] += x[:, s3]
        x[:, s3] = 0.0
    state["G0A"]["splits"]["TRAIN"] = SplitData(
        train.name, train.tuples, array_le(x, "<f8"), train.target, train.layout, train.label, train.pair_rank, train.global_rank
    )
    _set(state, "G0A", "train_active_coordinates", 45)


@closed_opcode("M003", "M1 row 0 *= 0.5 (row norm)")
def semantic_v13_mutation_M003(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["m1_matrix"][0] *= 0.5
    _set(state, "G0A", "m1_row0_scale", 0.5)


@closed_opcode("M004", "M1[0,token A0] sign + -> - (gain census)")
def semantic_v13_mutation_M004(state: MutableMapping[str, Any]) -> None:
    for slot in range(3):
        column = 16 * slot + TOKEN_INDEX["A0"]
        state["G0A"]["m1_matrix"][0, column] *= -1.0
    _set(state, "G0A", "m1_a0_sign", "flipped")


@closed_opcode("M005", "M1[0,token T0] sign + -> - (target antisymmetry)")
def semantic_v13_mutation_M005(state: MutableMapping[str, Any]) -> None:
    for slot in range(3):
        column = 16 * slot + TOKEN_INDEX["T0"]
        state["G0A"]["m1_matrix"][0, column] *= -1.0
    _set(state, "G0A", "m1_t0_sign", "flipped")


@closed_opcode("M006", "HASH row 0 *= 2.0 (illegal row norm)")
def semantic_v13_mutation_M006(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["hash_matrix"][0] *= 2.0
    _set(state, "G0A", "hash_row0_scale", 2.0)


@closed_opcode("M007", "component-2 local id u=0 -> u=candidate_id")
def semantic_v13_mutation_M007(state: MutableMapping[str, Any]) -> None:
    rng = np.random.Generator(np.random.PCG64(component_seed(MUTATION_SEED, 2, 1)))
    state["G0A"]["ear_initializations"][1] = normalize_rows(
        rng.standard_normal(size=(12, 48), dtype=np.float64), 0.10
    )
    _set(state, "G0A", "component2_u", "candidate_id")


@closed_opcode("M008", "candidate 1 parameter object aliases candidate 0")
def semantic_v13_mutation_M008(state: MutableMapping[str, Any]) -> None:
    state["P"]["candidate_params"][1] = state["P"]["candidate_params"][0]
    _set(state, "P", "candidate_aliasing", True)


@closed_opcode("M009", "depth-96 initialization -> depth-48 final endpoint")
def semantic_v13_mutation_M009(state: MutableMapping[str, Any]) -> None:
    state["P"]["depth_initializations"][96] = state["P"]["depth_initializations"][48] + np.float64(1e-6)
    _set(state, "P", "depth_carry", True)


@closed_opcode("M010", "G2 selected candidate j* -> j=0 when j* differs")
def semantic_v13_mutation_M010(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "candidate", 0)


@closed_opcode("M011", "G2 checkpoint EP-EPOCH-4 -> EP-EPOCH-3")
def semantic_v13_mutation_M011(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "checkpoint", "EP-EPOCH-3")


@closed_opcode("M012", "G2 SELECT batch 256 -> first 255 episodes")
def semantic_v13_mutation_M012(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "select_batch", 255)


@closed_opcode("M013", "G2 first ear coordinate id -> next id")
def semantic_v13_mutation_M013(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "first_ear_coordinate", "next")


@closed_opcode("M014", "G2 h=1e-4 -> h=2e-4")
def semantic_v13_mutation_M014(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "h", 0.0002)


@closed_opcode("M015", "G2 task-only C -> C plus decay")
def semantic_v13_mutation_M015(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "objective", "C-plus-decay")


@closed_opcode("M016", "literal-zero EP ear[0] -> 1e-6")
def semantic_v13_mutation_M016(state: MutableMapping[str, Any]) -> None:
    # Mutate the real literal-zero EP output materialized by the production
    # null path, not a detached sentinel vector.
    state["G2N"]["ep_ear_vector"][0] = 1e-6
    _set(state, "G2N", "literal_zero_ep_ear0", 1e-6)


@closed_opcode("M017", "overlay=false -> overlay=true")
def semantic_v13_mutation_M017(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "overlay", True)


@closed_opcode("M018", "EP positive vector *= -1")
def semantic_v13_mutation_M018(state: MutableMapping[str, Any]) -> None:
    state["G2R"]["ear_candidate"] *= -1.0
    state["G2R"]["mouth_candidate"] *= -1.0
    _set(state, "G2R", "ep_sign", -1)


@closed_opcode("M019", "SCRAMBLED candidate ids 0..11 -> 0..12")
def semantic_v13_mutation_M019(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "scrambled_count", 13)


@closed_opcode("M020", "selection tuple delete -mean(L) field")
def semantic_v13_mutation_M020(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_fields", ["A", "F", "id"])


@closed_opcode("M021", "selection tuple order A,F,L,id -> F,A,L,id")
def semantic_v13_mutation_M021(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_order", ["F", "A", "L", "id"])


@closed_opcode("M022", "min_m F -> mean_m F")
def semantic_v13_mutation_M022(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_f_aggregation", "mean")


@closed_opcode("M023", "final checkpoint score -> best-epoch score")
def semantic_v13_mutation_M023(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_epoch", "best")


@closed_opcode("M024", "lower-id final tie -> higher-id")
def semantic_v13_mutation_M024(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_tie", "higher-id")


@closed_opcode("M025", "global winner -> one winner per seed")
def semantic_v13_mutation_M025(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_scope", "per-seed")


@closed_opcode("M026", "global winner -> one winner per metric")
def semantic_v13_mutation_M026(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_metric_scope", "per-metric")


@closed_opcode("M027", "single winner -> retain all exact ties")
def semantic_v13_mutation_M027(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_exact_ties", "all")


@closed_opcode("M028", "verdict baseline candidate -> calibration runner-up")
def semantic_v13_mutation_M028(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "verdict_baseline_source", "runner-up")


@closed_opcode("M029", "component-6 random_raw shape (512,) -> (511,)")
def semantic_v13_mutation_M029(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component6_shape", [511])


@closed_opcode("M030", "component-6 ascending stratum order -> descending")
def semantic_v13_mutation_M030(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component6_order", "descending")


@closed_opcode("M031", "component-6 tie key (R6[i],i) -> R6[i] only")
def semantic_v13_mutation_M031(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component6_tie_key", ["raw"])


@closed_opcode("M032", "component-6 flip ranks 0..127 -> 0..126")
def semantic_v13_mutation_M032(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component6_flip_count_per_stratum", 127)


@closed_opcode("M033", "component-6 omit balance assertion")
def semantic_v13_mutation_M033(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component6_balance_assertion", False)


@closed_opcode("M034", "component-6 mask hash -> hash of labels")
def semantic_v13_mutation_M034(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component6_mask_hash_object", "labels")


@closed_opcode("M035", "component-7 one global call -> one call per split")
def semantic_v13_mutation_M035(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component7_calls", "per-split")


@closed_opcode("M036", "component-7 row duplicated by target -> add target to local id")
def semantic_v13_mutation_M036(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component7_target_local_id", True)


@closed_opcode("M037", "component-7 row duplicated by layout -> add layout to local id")
def semantic_v13_mutation_M037(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component7_layout_local_id", True)


@closed_opcode("M038", "component-9 local id u -> u+1")
def semantic_v13_mutation_M038(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component9_u_offset", 1)


@closed_opcode("M039", "component-9 integers high 23 -> 24")
def semantic_v13_mutation_M039(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component9_high", 24)


@closed_opcode("M040", "component-9 draw shape (64,) -> (65,)")
def semantic_v13_mutation_M040(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component9_shape", [65])


@closed_opcode("M041", "component-9 one RNG call -> second RNG call")
def semantic_v13_mutation_M041(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component9_rng_calls", 2)


@closed_opcode("M042", "PERM23 lexicographic order -> reversed order")
def semantic_v13_mutation_M042(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "perm23_order", "reversed")


@closed_opcode("M043", "rewire endpoint convention pi -> inverse(pi)")
def semantic_v13_mutation_M043(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "rewire_convention", "inverse")


@closed_opcode("M044", "PERM23 append identity permutation")
def semantic_v13_mutation_M044(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "perm23_identity", True)


@closed_opcode("M045", "component-9 one draw per pair -> one draw per episode")
def semantic_v13_mutation_M045(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "component9_draw_unit", "episode")


@closed_opcode("M046", "rewire pair expansion shares four endpoints -> independent endpoint rows")
def semantic_v13_mutation_M046(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "rewire_expansion", "independent")


@closed_opcode("M047", "BILINEAR ceiling -> must-beat ROUTE member")
def semantic_v13_mutation_M047(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "bilinear_role", "route")


@closed_opcode("M048", "baseline w_tilde -> clean w(layout)")
def semantic_v13_mutation_M048(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "baseline_world", "clean")


@closed_opcode("M049", "z_raw omit nu_E[11]")
def semantic_v13_mutation_M049(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "z_raw_nu_e_columns", 11)


@closed_opcode("M050", "z_BI outer-product j-fast -> i-fast reorder")
def semantic_v13_mutation_M050(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "z_bi_order", "i-fast")


@closed_opcode("M051", "z_LB shape (256,16) -> (16,256)")
def semantic_v13_mutation_M051(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "z_lb_shape", [16, 256])


@closed_opcode("M052", "baseline feature hash omitted")
def semantic_v13_mutation_M052(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "baseline_feature_hash", False)


@closed_opcode("M053", "primary G_cut state mouth-cut -> mouth-on")
def semantic_v13_mutation_M053(state: MutableMapping[str, Any]) -> None:
    state["P"]["geometry_source"] = "mouth-on"
    _set(state, "P", "geometry_primary", "mouth-on")


@closed_opcode("M054", "S_l unordered pairs -> ordered doubled pairs")
def semantic_v13_mutation_M054(state: MutableMapping[str, Any]) -> None:
    same = state["G0A"]["geometry_arrays"]["S0"]
    state["G0A"]["geometry_arrays"]["S0"] = array_le(np.concatenate((same, same[:, ::-1]), axis=0), "<i8")
    _set(state, "G0A", "same_pairs", "ordered")


@closed_opcode("M055", "X_l all-cross -> M_l matched-only")
def semantic_v13_mutation_M055(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["geometry_arrays"]["X0"] = state["G0A"]["geometry_arrays"]["M0"].copy()
    _set(state, "G0A", "cross_pairs", "matched-only")


@closed_opcode("M056", "X_l remove 64 matched cross pairs")
def semantic_v13_mutation_M056(state: MutableMapping[str, Any]) -> None:
    cross = state["G0A"]["geometry_arrays"]["X0"]
    keep = cross[:, 0] // 4 != cross[:, 1] // 4
    state["G0A"]["geometry_arrays"]["X0"] = array_le(cross[keep], "<i8")
    _set(state, "G0A", "cross_matched_pairs", 0)


@closed_opcode("M057", "wX uniform 1/4096 -> uniform 1/4032")
def semantic_v13_mutation_M057(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["geometry_arrays"]["wX"] = array_le(np.full(4096, 1.0 / 4032.0), "<f8")


@closed_opcode("M058", "geometry expected pair hash -> all-zero digest")
def semantic_v13_mutation_M058(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["geometry_arrays"]["X0"][0, 0] = 255
    _set(state, "G0A", "geometry_pair_hash", "0" * 64)


@closed_opcode("M059", "Holm family delete COMPOSITE hypothesis")
def semantic_v13_mutation_M059(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "holm_family", ["EAR", "SEPARATION", "MOUTH"])


@closed_opcode("M060", "BPTT-FD cosine >= -> > at equality fixture")
def semantic_v13_mutation_M060(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "bptt_fd_operator", ">")


@closed_opcode("M061", "reference norm >1e-6 -> >=1e-6")
def semantic_v13_mutation_M061(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "reference_norm_operator", ">=")


@closed_opcode("M062", "sign(0)=0 -> sign(0)=+1")
def semantic_v13_mutation_M062(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "sign_zero", 1)


@closed_opcode("M063", "sign permutation T_obs=sum(d) -> mean(d)")
def semantic_v13_mutation_M063(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "t_obs", "mean")


@closed_opcode("M064", "Holm <= equality -> strict <")
def semantic_v13_mutation_M064(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "holm_operator", "<")


@closed_opcode("M065", "Holm q tie lower hypothesis id -> higher id")
def semantic_v13_mutation_M065(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "holm_tie", "higher-id")


@closed_opcode("M066", "Holm ascending (q,id) -> descending")
def semantic_v13_mutation_M066(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "holm_order", "descending")


@closed_opcode("M067", "EAR random branch predicate -> not Useful(LEARNED)")
def semantic_v13_mutation_M067(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "ear_random_predicate", "not-Useful(LEARNED)")


@closed_opcode("M068", "delete EAR-2-LEARNED-NOT-USEFUL residual branch")
def semantic_v13_mutation_M068(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "ear_not_useful_branch", False)


@closed_opcode("M069", "REWIRED label wiring-and-resettle -> phase-preserving")
def semantic_v13_mutation_M069(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "rewired_claim", "phase-preserving")


@closed_opcode("M070", "OFF pair rank -> episode rank")
def semantic_v13_mutation_M070(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["off_actions"] = array_le(np.arange(256) % 2, "<i8")
    _set(state, "G0A", "off_tie_index", "episode-rank")


@closed_opcode("M071", "D0 pair rank -> episode rank")
def semantic_v13_mutation_M071(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["d0_actions"] = array_le(np.arange(256) % 2, "<i8")
    _set(state, "G0A", "d0_tie_index", "episode-rank")


@closed_opcode("M072", "one VERDICT correct label a*=t XOR l -> 1-(t XOR l)")
def semantic_v13_mutation_M072(state: MutableMapping[str, Any]) -> None:
    state["P"]["verdict_label_array"][0] = 1 - state["P"]["verdict_label_array"][0]
    _set(state, "P", "verdict_labels", "one-flipped")


@closed_opcode("M073", "one scientific float array <f8 -> <f4")
def semantic_v13_mutation_M073(state: MutableMapping[str, Any]) -> None:
    state["P"]["scientific_array"] = state["P"]["scientific_array"].astype("<f4")
    _set(state, "P", "scientific_float_dtype", "<f4")


@closed_opcode("M074", "one reverse pass intermediate float64 -> float32")
def semantic_v13_mutation_M074(state: MutableMapping[str, Any]) -> None:
    state["P"]["reverse_intermediate"] = state["P"]["reverse_intermediate"].astype("<f4")
    _set(state, "P", "reverse_intermediate_dtype", "<f4")


@closed_opcode("M075", "physical BPTT projected GD -> Adam")
def semantic_v13_mutation_M075(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "physical_optimizer", "Adam")


@closed_opcode("M076", "baseline classic Adam -> AdamW")
def semantic_v13_mutation_M076(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "baseline_optimizer", "AdamW")


@closed_opcode("M077", "clean prereg requirement -> dirty prereg worktree")
def semantic_v13_mutation_M077(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "dirty", True)


@closed_opcode("M078", "frozen adjudicator blob -> one-byte-edited blob")
def semantic_v13_mutation_M078(state: MutableMapping[str, Any]) -> None:
    state["P"]["adjudicator_bytes"] += b"X"
    _set(state, "P", "adjudicator_blob", "edited")


@closed_opcode("M079", "required artifact field rig_sha256 -> absent")
def semantic_v13_mutation_M079(state: MutableMapping[str, Any]) -> None:
    state["P"]["artifact_metadata"].pop("rig_sha256", None)
    _set(state, "P", "artifact_rig_sha256_present", False)


@closed_opcode("M080", "R_cal omit 36*SCORE_DIRECT calibration SELECT calls")
def semantic_v13_mutation_M080(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "r_cal_score_direct", 0)


@closed_opcode("M081", "R_verdict omit 10*SCORE_DIRECT verdict calls")
def semantic_v13_mutation_M081(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "r_verdict_score_direct", 0)


@closed_opcode("M082", "R_cal omit 36*F512 BPTT TRAIN tie scores")
def semantic_v13_mutation_M082(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "r_cal_f512", 0)


@closed_opcode("M083", "R_cal omit 36*SCORE512_MLP baseline TRAIN tie scores")
def semantic_v13_mutation_M083(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "r_cal_score512_mlp", 0)


@closed_opcode("M084", "SCORE512_LINEARBYPASS timing -> SCORE_LINEARBYPASS timing")
def semantic_v13_mutation_M084(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "score512_linearbypass_unit", "SCORE_LINEARBYPASS")


@closed_opcode("M085", "positive theta[0,0] 0.0 -> nextafter(0,+inf)")
def semantic_v13_mutation_M085(state: MutableMapping[str, Any]) -> None:
    with np.errstate(under="ignore"):
        state["G0A"]["positive_theta"][0, 0] = np.nextafter(np.float64(0.0), np.float64(np.inf))
    _set(state, "G0A", "positive_theta_hash", "mutated")


@closed_opcode("M086", "component-10 seed 990099100000 -> 990099100001")
def semantic_v13_mutation_M086(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["null_raw"] = array_le(
        np.random.Generator(np.random.PCG64(990099100001)).standard_normal((256, 24), dtype=np.float64), "<f8"
    )
    _set(state, "G0A", "component10_seed", 990099100001)


@closed_opcode("M087", "production geometry weighted np.sum reduction -> scalar left fold")
def semantic_v13_mutation_M087(state: MutableMapping[str, Any]) -> None:
    _set(state, "G0A", "geometry_reduction", "scalar-left-fold")


@closed_opcode("M088", "gate summary fixture GSETTLE row -> omitted")
def semantic_v13_mutation_M088(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "gate_has_gsettle", False)


@closed_opcode("M089", "ear[32] and mouth[16] block checks -> concatenated 48 check")
def semantic_v13_mutation_M089(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "block_mode", "concatenated")


@closed_opcode("M090", "relative-L2 denominator norm(reference) -> norm(candidate)")
def semantic_v13_mutation_M090(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "relative_denominator", "candidate")


@closed_opcode("M091", "skip mouth block comparison")
def semantic_v13_mutation_M091(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "mouth_block", False)


@closed_opcode("M092", "EP-vs-FD comparison -> omitted")
def semantic_v13_mutation_M092(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "ep_fd_comparison", False)


@closed_opcode("M093", "cosine denominator -> denominator+1e-12")
def semantic_v13_mutation_M093(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "cosine_epsilon", 1e-12)


@closed_opcode("M094", "drop exact-zero coordinates before sign agreement")
def semantic_v13_mutation_M094(state: MutableMapping[str, Any]) -> None:
    _set(state, "G2R", "drop_zero_coordinates", True)


@closed_opcode("M095", "settle manifest omit S20 plus call")
def semantic_v13_mutation_M095(state: MutableMapping[str, Any]) -> None:
    state["GSETTLE"]["manifest"] = [
        row for row in state["GSETTLE"]["manifest"] if not (row["row"] == "S20" and row["nudge_sign"] == "+")
    ]
    _set(state, "GSETTLE", "manifest_has_s20_plus", False)


@closed_opcode("M096", "settle manifest omit S21 FD calls")
def semantic_v13_mutation_M096(state: MutableMapping[str, Any]) -> None:
    state["GSETTLE"]["manifest"] = [
        row for row in state["GSETTLE"]["manifest"] if not (row["row"] == "S21" and row["fd_coefficient"] is not None)
    ]
    _set(state, "GSETTLE", "manifest_has_s21_fd", False)


@closed_opcode("M097", "settle manifest omit S12 BPTT reference")
def semantic_v13_mutation_M097(state: MutableMapping[str, Any]) -> None:
    removed = False
    kept = []
    for row in state["GSETTLE"]["manifest"]:
        if row["row"] == "S12" and row["checkpoint"] == "epoch-zero-BPTT-reference" and not removed:
            removed = True
            continue
        kept.append(row)
    state["GSETTLE"]["manifest"] = kept
    _set(state, "GSETTLE", "manifest_has_s12_bptt", False)


@closed_opcode("M098", "settle manifest omit S31 SCRAMBLED calls")
def semantic_v13_mutation_M098(state: MutableMapping[str, Any]) -> None:
    state["GSETTLE"]["manifest"] = [
        row for row in state["GSETTLE"]["manifest"] if not (row["row"] == "S31" and str(row["intervention"]).startswith("SCRAMBLED"))
    ]
    _set(state, "GSETTLE", "manifest_has_s31_scrambled", False)


@closed_opcode("M099", "settle manifest omit S33 WORLD-CUT call")
def semantic_v13_mutation_M099(state: MutableMapping[str, Any]) -> None:
    state["GSETTLE"]["manifest"] = [
        row for row in state["GSETTLE"]["manifest"] if not (row["row"] == "S33" and row["intervention"] == "WORLD-CUT")
    ]
    _set(state, "GSETTLE", "manifest_has_s33_world_cut", False)


@closed_opcode("M100", "pool SELECT endpoint norms across two calls")
def semantic_v13_mutation_M100(state: MutableMapping[str, Any]) -> None:
    _set(state, "GSETTLE", "endpoint_pooling", True)


@closed_opcode("M101", "nearest-rank p99 z[253] -> interpolated np.percentile")
def semantic_v13_mutation_M101(state: MutableMapping[str, Any]) -> None:
    _set(state, "GSETTLE", "p99", "interpolated")


@closed_opcode("M102", "plus endpoint gradient grad(H_total+beta*C) -> grad(H_total)")
def semantic_v13_mutation_M102(state: MutableMapping[str, Any]) -> None:
    _set(state, "GSETTLE", "plus_endpoint_object", "grad(H)")


@closed_opcode("M103", "plus step energy H_total+beta*C -> H_total")
def semantic_v13_mutation_M103(state: MutableMapping[str, Any]) -> None:
    _set(state, "GSETTLE", "plus_step_energy", "H")


@closed_opcode("M104", "MOUTH-CUT endpoint object grad(H_body) -> grad(H_total)")
def semantic_v13_mutation_M104(state: MutableMapping[str, Any]) -> None:
    _set(state, "GSETTLE", "mouth_cut_endpoint", "grad(H_total)")


@closed_opcode("M105", "D0 no-call rule -> execute free settle")
def semantic_v13_mutation_M105(state: MutableMapping[str, Any]) -> None:
    state["P"]["call_log"].append({"intervention": "D0", "kind": "settle"})
    _set(state, "P", "d0_settle_calls", 1)


@closed_opcode("M106", "G_joint endpoint reuse -> duplicate diagnostic settle")
def semantic_v13_mutation_M106(state: MutableMapping[str, Any]) -> None:
    state["P"]["call_log"].append({"intervention": "G_joint", "kind": "duplicate-settle"})
    _set(state, "P", "g_joint_settle_calls", 1)


@closed_opcode("M107", "IO payload 16777216 bytes -> 16777215 bytes")
def semantic_v13_mutation_M107(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_bytes", 16_777_215)


@closed_opcode("M108", "IO ritual delete flush")
def semantic_v13_mutation_M108(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_flush", False)


@closed_opcode("M109", "IO ritual delete file fsync")
def semantic_v13_mutation_M109(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_file_fsync", False)


@closed_opcode("M110", "IO ritual delete os.replace")
def semantic_v13_mutation_M110(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_replace", False)


@closed_opcode("M111", "IO read chunk 1048576 -> 2097152 bytes")
def semantic_v13_mutation_M111(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_chunk", 2_097_152)


@closed_opcode("M112", "IO ritual delete SHA/count compare")
def semantic_v13_mutation_M112(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_compare", False)


@closed_opcode("M113", "IO ritual delete unlink")
def semantic_v13_mutation_M113(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_unlink", False)


@closed_opcode("M114", "IO ritual delete post-replace directory fsync")
def semantic_v13_mutation_M114(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "io_directory_fsync", False)


@closed_opcode("M115", "one warmup -> zero warmups")
def semantic_v13_mutation_M115(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "warmups", 0)


@closed_opcode("M116", "one warmup -> two warmups")
def semantic_v13_mutation_M116(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "warmups", 2)


@closed_opcode("M117", "three measured repetitions -> one")
def semantic_v13_mutation_M117(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "repetitions", 1)


@closed_opcode("M118", "measured max -> measured mean")
def semantic_v13_mutation_M118(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "reduction", "mean")


@closed_opcode("M119", "delete pre-end scalar materialization")
def semantic_v13_mutation_M119(state: MutableMapping[str, Any]) -> None:
    _set(state, "GB", "scalar_materialization", False)


@closed_opcode("M120", "OMP_NUM_THREADS 1 -> 2")
def semantic_v13_mutation_M120(state: MutableMapping[str, Any]) -> None:
    state["P"]["runtime_environment"]["OMP_NUM_THREADS"] = "2"
    _set(state, "P", "omp_threads", "2")


@closed_opcode("M121", "manual NumPy BPTT -> Torch autograd")
def semantic_v13_mutation_M121(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "reverse_mode", "Torch-autograd")


@closed_opcode("M122", "analytic training gradient -> finite-difference training")
def semantic_v13_mutation_M122(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "training_gradient", "finite-difference")


@closed_opcode("M123", "task-only L -> task loss plus weight decay")
def semantic_v13_mutation_M123(state: MutableMapping[str, Any]) -> None:
    _set(state, "G3", "selection_loss", "task-plus-weight-decay")


@closed_opcode("M124", "nonphysical exact logit tie pair_rank mod 2 -> action 0")
def semantic_v13_mutation_M124(state: MutableMapping[str, Any]) -> None:
    state["G0A"]["off_actions"][:] = 0
    _set(state, "G0A", "nonphysical_tie", "action-0")


@closed_opcode("M125", "CPython 3.11.7 -> 3.12")
def semantic_v13_mutation_M125(state: MutableMapping[str, Any]) -> None:
    state["P"]["runtime_environment"]["python"] = "3.12"
    _set(state, "P", "python", "3.12")


@closed_opcode("M126", "NumPy 2.3.4 -> another version")
def semantic_v13_mutation_M126(state: MutableMapping[str, Any]) -> None:
    state["P"]["runtime_environment"]["numpy"] = "another"
    _set(state, "P", "numpy", "another")


@closed_opcode("M127", "jsonschema 4.25.1 -> another version")
def semantic_v13_mutation_M127(state: MutableMapping[str, Any]) -> None:
    state["P"]["runtime_environment"]["jsonschema"] = "another"
    _set(state, "P", "jsonschema", "another")


@closed_opcode("M128", "canonical JSON separators compact -> spaced")
def semantic_v13_mutation_M128(state: MutableMapping[str, Any]) -> None:
    _set(state, "P", "json_separators", [", ", ": "])


@closed_opcode("M129", "one hashed <f8 array -> >f8")
def semantic_v13_mutation_M129(state: MutableMapping[str, Any]) -> None:
    state["P"]["hashed_array"] = state["P"]["hashed_array"].astype(">f8")
    _set(state, "P", "array_endian", ">f8")


@closed_opcode("M130", "built-rig requirements blob -> post-review edited blob")
def semantic_v13_mutation_M130(state: MutableMapping[str, Any]) -> None:
    state["P"]["requirements_bytes"] += b"# post-review edit\n"
    _set(state, "P", "requirements_blob", "edited")


@closed_opcode("M131", "G0B linear null checks action and flips -> action only")
def semantic_v13_mutation_M131(state: MutableMapping[str, Any]) -> None:
    for metrics in state["G0B"]["linear_metrics"].values():
        metrics.pop("T", None)
        metrics.pop("Q", None)
    _set(state, "G0B", "linear_target_flip", False)
    _set(state, "G0B", "linear_layout_flip", False)


@closed_opcode("M132", "real checkpoint raw bytes 16776984 -> 16776985; fixed-point bundle 16777216 -> 16777217")
def semantic_v13_mutation_M132(state: MutableMapping[str, Any]) -> None:
    # M132 itself performs the real durable +1/restore transaction; it never
    # passes by swapping a prewarmed shadow scalar.
    above = boundary_checkpoint_probe(force_real=True)["above_cap"]
    state["P"]["checkpoint_boundary_record"] = above["record"]
    state["P"]["checkpoint_boundary_metadata"] = above["metadata"]


def run_mutation_battery(fixtures: Mapping[str, Any]) -> list[dict[str, Any]]:
    rows = fixtures["mutations"]
    expected_ids = [f"M{index:03d}" for index in range(1, 133)]
    if [row["id"] for row in rows] != expected_ids or list(MUTATION_REGISTRY) != expected_ids:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "mutation id/order/dispatch")
    pristine = build_validation_state()
    pristine_hash = contract_hash(pristine)
    base_values, base_false, base_token = validate_contract(pristine)
    if not all(base_values) or base_false is not None or base_token != "AUTHORIZE-SCIENTIFIC-ADJUDICATION":
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "pristine mutation contract")
    traces: list[dict[str, Any]] = []
    for row in rows:
        mutation_id = row["id"]
        replacement, handler = MUTATION_REGISTRY[mutation_id]
        if replacement != row["replacement"] or replacement != row["arguments"]["replacement_utf8"]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"mutation replacement {mutation_id}")
        if handler.__name__ != row["function"] or row["operation"] != "closed_named_replacement":
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"mutation function {mutation_id}")
        state = copy.deepcopy(pristine)
        handler(state)
        mutated_hash = contract_hash(state)
        if mutated_hash == pristine_hash:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"mutation survived hash {mutation_id}")
        values, first_false, token = validate_contract(state)
        restored = copy.deepcopy(pristine)
        restored_hash = contract_hash(restored)
        if first_false != row["expected_first_false"] or token != row["expected_first_token"]:
            raise RigInvalid(
                "RIG-INVALID-G3-SELFTEST",
                f"mutation {mutation_id}: {first_false}/{token} != {row['expected_first_false']}/{row['expected_first_token']}",
            )
        if restored_hash != pristine_hash:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"mutation restore {mutation_id}")
        traces.append(
            {
                "id": mutation_id,
                "handler": handler.__name__,
                "replacement": replacement,
                "pristine_sha256": pristine_hash,
                "mutated_sha256": mutated_hash,
                "first_false": first_false,
                "first_token": token,
                "restored_sha256": restored_hash,
                "predicate_vector": values,
            }
        )
    return traces


# ---------------------------------------------------------------------------
# Production structural gate and machinery-only smoke
# ---------------------------------------------------------------------------


def slice_batch(batch: BatchInput, indices: Sequence[int]) -> BatchInput:
    idx = array_le(indices, "<i8")
    return BatchInput(
        split=batch.split,
        x=array_le(batch.x[idx], "<f8"),
        noise=array_le(batch.noise[idx], "<f8"),
        layout=array_le(batch.layout[idx], "<i8"),
        label=array_le(batch.label[idx], "<i8"),
        target=array_le(batch.target[idx], "<i8"),
        pair_rank=array_le(batch.pair_rank[idx], "<i8"),
    )


def production_g0a(model_seeds: Sequence[int], *, capture_raw: bool = False) -> dict[str, Any]:
    splits, census = data_census()
    arrays, geometry_hashes = geometry_pair_arrays()
    geometry = validate_geometry_fixtures(arrays)
    geometry_consumption = validate_geometry_weight_consumption(arrays, capture_raw=capture_raw)
    m1 = m1_matrix()
    m1_receipt = validate_m1(m1, splits)
    raw_arrays: dict[str, Any] = {}
    if capture_raw:
        if ACTIVE_ARRAY_STORE is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "G0A capture without raw store")
        raw_arrays["M1"] = ACTIVE_ARRAY_STORE.write("g0a-M1", m1, "<f8")
        raw_arrays["PERM23"] = ACTIVE_ARRAY_STORE.write("g0a-PERM23", perm23(), "<i8")
        raw_arrays["body_edges"] = ACTIVE_ARRAY_STORE.write("g0a-body-edges", BODY_EDGES, "<i8")
        raw_arrays["geometry"] = {
            name: ACTIVE_ARRAY_STORE.write(f"g0a-geometry-{name}", value, value.dtype.str)
            for name, value in arrays.items()
        }
        for split_name, data in splits.items():
            raw_arrays[f"split-{split_name}"] = {
                "tuples": ACTIVE_ARRAY_STORE.write(f"g0a-split-{split_name}-tuples", data.tuples, "<i8"),
                "x": ACTIVE_ARRAY_STORE.write(f"g0a-split-{split_name}-x", data.x, "<f8"),
                "target": ACTIVE_ARRAY_STORE.write(f"g0a-split-{split_name}-target", data.target, "<i8"),
                "layout": ACTIVE_ARRAY_STORE.write(f"g0a-split-{split_name}-layout", data.layout, "<i8"),
                "label": ACTIVE_ARRAY_STORE.write(f"g0a-split-{split_name}-label", data.label, "<i8"),
                "pair_rank": ACTIVE_ARRAY_STORE.write(
                    f"g0a-split-{split_name}-pair-rank", data.pair_rank, "<i8"
                ),
                "global_rank": ACTIVE_ARRAY_STORE.write(
                    f"g0a-split-{split_name}-global-rank", data.global_rank, "<i8"
                ),
            }
        positive_theta = np.zeros((256, 12), dtype=np.float64)
        for pair in range(64):
            for target in (0, 1):
                for layout in (0, 1):
                    positive_theta[4 * pair + 2 * target + layout, :] = np.float64(np.pi) * np.float64(target)
        positive_theta = array_le(positive_theta, "<f8")
        positive_raw = array_le(
            np.concatenate((np.cos(positive_theta), np.sin(positive_theta)), axis=1), "<f8"
        )
        positive = array_le(positive_raw / np.linalg.norm(positive_raw, axis=1, keepdims=True), "<f8")
        null_raw = array_le(
            np.random.Generator(np.random.PCG64(990099100000)).standard_normal((256, 24), dtype=np.float64),
            "<f8",
        )
        null = array_le(null_raw / np.linalg.norm(null_raw, axis=1, keepdims=True), "<f8")
        raw_arrays["geometry_fixtures"] = {
            "positive_theta": ACTIVE_ARRAY_STORE.write("g0a-positive-theta", positive_theta, "<f8"),
            "positive_raw": ACTIVE_ARRAY_STORE.write("g0a-positive-raw", positive_raw, "<f8"),
            "positive_normalized": ACTIVE_ARRAY_STORE.write("g0a-positive-normalized", positive, "<f8"),
            "null_raw": ACTIVE_ARRAY_STORE.write("g0a-null-raw", null_raw, "<f8"),
            "null_normalized": ACTIVE_ARRAY_STORE.write("g0a-null-normalized", null, "<f8"),
        }
    seed_receipts: dict[str, Any] = {}
    for model_seed in model_seeds:
        noises, noise_receipt = pair_noise(model_seed, splits, capture_raw=capture_raw)
        theta0, p0, j0, initialization = initialize_physics(model_seed, capture_raw=capture_raw)
        hash_matrix, hash_receipt = hash_ear(model_seed, capture_raw=capture_raw)
        row_norms = np.linalg.norm(hash_matrix, axis=1)
        if np.any(np.abs(row_norms - 1.0) > np.float64(1e-12)):
            raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "HASH row norm")
        shuffled, shuffle_receipt = label_shuffle(
            model_seed, splits["TRAIN"], capture_raw=capture_raw
        )
        rewire_receipts: dict[str, Any] = {}
        for parent in EAR_PARENTS:
            for stream in range(12):
                for split_name in ("SELECT", "VERDICT"):
                    _, receipt = rewire_table(
                        model_seed, parent, stream, split_name, capture_raw=capture_raw
                    )
                    rewire_receipts[f"{parent}/{stream}/{split_name}"] = receipt
        feature_receipts: dict[str, Any] = {}
        for split_name, data in splits.items():
            batch = make_batch(data, noises[split_name])
            _, base = baseline_features(batch)
            _, lb = baseline_features(batch, p0)
            feature_receipts[split_name] = {
                "source": base["hashes"],
                "shapes": {key: list(value) for key, value in base["shapes"].items()},
                "linear_bypass": lb["hashes"],
                "linear_bypass_shapes": {key: list(value) for key, value in lb["shapes"].items()},
            }
            if capture_raw:
                feature_receipts[split_name]["raw_arrays"] = {
                    "s": ACTIVE_ARRAY_STORE.write(
                        f"g0a-seed-{model_seed}-features-{split_name}-s", base["arrays"]["s"], "<f8"
                    ),
                    "z_raw": ACTIVE_ARRAY_STORE.write(
                        f"g0a-seed-{model_seed}-features-{split_name}-z-raw",
                        base["arrays"]["z_raw"],
                        "<f8",
                    ),
                    "z_BI": ACTIVE_ARRAY_STORE.write(
                        f"g0a-seed-{model_seed}-features-{split_name}-z-BI",
                        base["arrays"]["z_BI"],
                        "<f8",
                    ),
                    "z_LB": ACTIVE_ARRAY_STORE.write(
                        f"g0a-seed-{model_seed}-features-{split_name}-z-LB",
                        lb["arrays"]["z_LB"],
                        "<f8",
                    ),
                }
        select_batch = make_batch(splits["SELECT"], noises["SELECT"])
        off_d0 = validate_off_d0(theta0, select_batch)
        seed_receipts[str(model_seed)] = {
            "noise": noise_receipt,
            "initialization": initialization,
            "hash": hash_receipt,
            "label_shuffle": shuffle_receipt,
            "label_shuffle_labels_sha256": array_sha256(shuffled, "<i8"),
            "rewire": rewire_receipts,
            "features": feature_receipts,
            "off_d0": off_d0,
            "common_initial_bytes": {
                "theta0": array_sha256(theta0, "<f8"),
                "P0": array_sha256(p0, "<f8"),
                "J0": array_sha256(j0, "<f8"),
            },
        }
    return {
        "census": census,
        "m1": m1_receipt,
        "geometry_arrays": geometry_hashes,
        "geometry_fixtures": geometry,
        "geometry_weight_consumption": geometry_consumption,
        "perm23_sha256": array_sha256(perm23(), "<i8"),
        "coordinate_ids": coordinate_id_receipt(),
        "body_edges": [list(edge) for edge in BODY_EDGES],
        "body_edges_sha256": array_sha256(BODY_EDGES, "<i8"),
        "raw_arrays": raw_arrays,
        "seeds": seed_receipts,
    }


def machinery_reverse_test() -> dict[str, Any]:
    splits, _ = data_census()
    noises, _ = pair_noise(MUTATION_SEED, splits)
    theta0, p0, j0, _ = initialize_physics(MUTATION_SEED)
    full = make_batch(splits["SELECT"], noises["SELECT"])
    batch = slice_batch(full, range(8))
    # A legal unit-row fixture gives both blocks resolvable magnitude; this is
    # mutation-seed machinery, not the epoch-zero scientific G1 object.
    params = PhysicsParams(project_rows_unit(p0 * 10.0), project_rows_unit(j0 * 10.0))
    bptt, forward = bptt_gradient(theta0, params, batch, 0.3, 48, call_identity={"smoke": "BPTT"})
    fd = five_point_gradient(
        theta0,
        params,
        batch,
        0.3,
        48,
        ear_ids=ear_coordinate_ids(),
        mouth_ids=mouth_coordinate_ids(),
        identity_base={"smoke": "FD"},
    )
    bptt_ear, bptt_mouth = gradient_blocks(bptt)
    fd_ear, fd_mouth = gradient_blocks(fd)
    ear_pass, ear_metrics = comparator_pass(bptt_ear, fd_ear, "BPTT-FD")
    mouth_pass, mouth_metrics = comparator_pass(bptt_mouth, fd_mouth, "BPTT-FD")
    if not ear_pass or not mouth_pass:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"smoke reverse ruler ear={ear_metrics} mouth={mouth_metrics}")
    ep, ep_calls = ep_gradient(theta0, params, batch, 0.3, 48, 0.05, identity_base={"smoke": "EP"})
    zero, zero_calls = ep_gradient(
        theta0,
        params,
        batch,
        0.3,
        48,
        0.05,
        identity_base={"smoke": "EP-ZERO"},
        literal_zero_cost=True,
    )
    zero_ear, zero_mouth = gradient_blocks(zero)
    if vector_norm(zero_ear) > 1e-10 or vector_norm(zero_mouth) > 1e-10:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke literal-zero gradient")
    return {
        "forward": forward.receipt,
        "bptt": {"P": array_sha256(bptt.P, "<f8"), "J": array_sha256(bptt.J, "<f8")},
        "fd": {"P": array_sha256(fd.P, "<f8"), "J": array_sha256(fd.J, "<f8")},
        "ep": {"P": array_sha256(ep.P, "<f8"), "J": array_sha256(ep.J, "<f8")},
        "ear_comparator": ear_metrics,
        "mouth_comparator": mouth_metrics,
        "ep_calls": [call.receipt for call in ep_calls],
        "zero_calls": [call.receipt for call in zero_calls],
        "zero_norms": {"ear": float(vector_norm(zero_ear)), "mouth": float(vector_norm(zero_mouth))},
    }


def machinery_baseline_test() -> dict[str, Any]:
    splits, _ = data_census()
    noises, _ = pair_noise(MUTATION_SEED, splits)
    full = make_batch(splits["TRAIN"], noises["TRAIN"])
    batch = slice_batch(full, range(8))
    receipts: dict[str, Any] = {}
    for family in BASELINE_FAMILIES:
        initial, init_receipt = initialize_baseline(family, MUTATION_SEED, 0)
        trained, train_receipt = train_baseline(initial, batch, 1e-4, 0.0, epochs=1)
        metrics, actions, score_receipt = score_baseline(trained, batch)
        if not all(math.isfinite(value) for value in metrics.values()):
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", f"smoke baseline {family}")
        receipts[family] = {
            "initialization": init_receipt,
            "training": train_receipt,
            "score": score_receipt,
            "metrics": metrics,
            "actions_sha256": array_sha256(actions, "<i8"),
        }
    equal_logits = np.zeros((8, 2), dtype=np.float64)
    ties = actions_from_logits(equal_logits, batch.pair_rank)
    if not np.array_equal(ties, batch.pair_rank % 2):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "baseline exact ties")
    receipts["tie_actions_sha256"] = array_sha256(ties, "<i8")
    return receipts


def collect_provenance(
    started_at: str,
    finished_at: str,
    runtime_ns: int,
    runtime: Mapping[str, Any],
    command: Sequence[str],
    *,
    dirty_override: bool | None = None,
    built_rig_review: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    status = run_git("status", "--porcelain")
    return {
        "packet": PACKET_ID,
        "repo_commit": run_git("rev-parse", "HEAD"),
        "dirty": bool(status) if dirty_override is None else bool(dirty_override),
        "command": list(command),
        "started_at": started_at,
        "finished_at": finished_at,
        "runtime_ns": int(runtime_ns),
        **dict(runtime),
        "blobs": {name: blob_record(path) for name, path in FROZEN_BLOB_PATHS.items()},
        "built_rig_review": None if built_rig_review is None else dict(built_rig_review),
    }


def load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


RAW_RECORD_KEYS = frozenset({"path", "dtype", "shape", "bytes", "sha256"})


def require_json_int(value: Any, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} must be a JSON integer")
    return value


def require_json_number(value: Any, label: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(float(value)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} must be a finite JSON number")
    return float(value)


def read_raw_array(record: Mapping[str, Any]) -> np.ndarray:
    if set(record) != RAW_RECORD_KEYS:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "raw array record keys")
    raw_path = Path(str(record["path"]))
    if not raw_path.is_absolute():
        raw_path = REPO_ROOT / raw_path
    dtype = str(record["dtype"])
    raw_shape = record["shape"]
    if (
        not isinstance(raw_shape, list)
        or any(not isinstance(value, int) or isinstance(value, bool) for value in raw_shape)
        or not isinstance(record["bytes"], int)
        or isinstance(record["bytes"], bool)
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"raw array integer carriers: {record['path']}")
    shape = tuple(raw_shape)
    if dtype not in ("<f8", "<i8", "<u8", "|u1") or any(value < 0 for value in shape):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"raw array dtype/shape: {record['path']}")
    expected_bytes = int(np.prod(shape, dtype=np.int64)) * np.dtype(dtype).itemsize
    data = raw_path.read_bytes() if raw_path.is_file() else b""
    if (
        expected_bytes != int(record["bytes"])
        or len(data) != int(record["bytes"])
        or sha256_bytes(data) != record["sha256"]
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"raw array drift: {record['path']}")
    return np.frombuffer(data, dtype=np.dtype(dtype)).reshape(shape).copy()


def raw_array_registry(artifact: Mapping[str, Any]) -> dict[str, Mapping[str, Any]]:
    rows = artifact["ledger"]["raw_arrays"]
    registry: dict[str, Mapping[str, Any]] = {}
    for row in rows:
        path = str(row["path"])
        if path in registry:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"duplicate raw array path: {path}")
        read_raw_array(row)
        registry[path] = row
    return registry


def checkpoint_accounting_registry(
    artifact: Mapping[str, Any], local: Mapping[str, Mapping[str, Any]]
) -> dict[str, Mapping[str, Any]]:
    """Return all independently validated blobs reachable by embedded R_f.

    A verdict embeds calibration checkpoint records at new JSON pointers while
    owning only its fresh verdict raw ledger.  Those copied records remain
    fully accounted through the separately validated calibration artifact.
    """

    combined = dict(local)
    if artifact.get("mode") != "verdict":
        return combined
    calibration = validate_artifact_file(CALIBRATION_PATH)
    if calibration.get("mode") != "calibrate" or calibration.get("status") != "complete":
        raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict accounting calibration source")
    calibration_registry = raw_array_registry(calibration)
    for path, row in calibration_registry.items():
        if path in combined:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"calibration/verdict raw path collision: {path}")
        combined[path] = row
    return combined


def assert_registered_raw(record: Mapping[str, Any], registry: Mapping[str, Mapping[str, Any]]) -> np.ndarray:
    path = str(record.get("path", ""))
    if path not in registry or canonical_json_bytes(record) != canonical_json_bytes(registry[path]):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"unregistered raw array reference: {path}")
    return read_raw_array(record)


def validate_raw_reference_closure(artifact: Mapping[str, Any], registry: Mapping[str, Mapping[str, Any]]) -> None:
    referenced: set[str] = set()

    def walk(value: Any) -> None:
        if isinstance(value, Mapping):
            if set(value) == RAW_RECORD_KEYS:
                assert_registered_raw(value, registry)
                referenced.add(str(value["path"]))
                return
            for child in value.values():
                walk(child)
        elif isinstance(value, (list, tuple)):
            for child in value:
                walk(child)

    walk(artifact["ledger"]["call_receipts"])
    if artifact["mode"] == "verdict":
        # Calibration-owned bytes are bound through the separately tracked,
        # independently validated calibration artifact.  This ledger owns only
        # fresh verdict training/scoring bytes.
        for key in ("physical_training", "physical_verdict", "baseline_verdict"):
            walk(artifact["payload"][key])
    else:
        walk(artifact["payload"])
    if referenced != set(registry):
        missing = sorted(set(registry) - referenced)
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"orphan raw arrays: {missing[:3]}")


def _json_pointer_part(value: Any) -> str:
    return str(value).replace("~", "~0").replace("/", "~1")


def _checkpoint_family(value: Mapping[str, Any], *, scientific: bool) -> str | None:
    """Recognize candidates from stable record identity, not optional totals.

    This deliberately still recognizes a checkpoint after both its raw map and
    total have been deleted, so deletion cannot make the record disappear from
    the accounting inventory.
    """

    if not scientific:
        return None
    if value.get("kind") == "parameter-checkpoint":
        return "parameter"
    if "identity" in value and "energy_sha256" in value and "parameter_hashes" in value:
        return "settle"
    if "final_hashes" in value and "moment_m_hashes" in value and "moment_v_hashes" in value:
        return "baseline"
    return None


def _checkpoint_spec(record: Mapping[str, Any], family: str) -> tuple[str, str, tuple[str, ...]]:
    if family == "settle":
        return "raw_arrays", "bundle_bytes", ("energies", "endpoint_norms", "theta", "theta_start", "P", "J")
    if family == "parameter":
        return "raw_arrays", "bundle_bytes", ("P", "J")
    if family == "boundary":
        return "raw_arrays", "bundle_bytes", ("blob",)
    if family == "baseline":
        hashes = record.get("final_hashes")
        if not isinstance(hashes, Mapping) or not hashes:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline final hash map")
        return "checkpoint_raw_arrays", "checkpoint_bundle_bytes", tuple(sorted(str(key) for key in hashes))
    raise RigInvalid("RIG-INVALID-PROVENANCE", f"unknown checkpoint family {family}")


def _checkpoint_inventory(
    value: Any,
    *,
    scientific: bool,
    pointer: str = "",
) -> list[tuple[str, MutableMapping[str, Any], str]]:
    found: list[tuple[str, MutableMapping[str, Any], str]] = []
    if isinstance(value, MutableMapping):
        family = _checkpoint_family(value, scientific=scientific)
        if family is not None:
            found.append((pointer, value, family))
        for key, child in value.items():
            if pointer == "/ledger" and key == "checkpoint_metadata":
                continue
            found.extend(
                _checkpoint_inventory(
                    child,
                    scientific=scientific,
                    pointer=f"{pointer}/{_json_pointer_part(key)}",
                )
            )
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(
                _checkpoint_inventory(child, scientific=scientific, pointer=f"{pointer}/{index}")
            )
    return found


def _registered_reference(
    value: Any,
    registry: Mapping[str, Mapping[str, Any]],
    label: str,
    physical_paths: Mapping[str, Path] | None = None,
) -> tuple[str, int]:
    if not isinstance(value, Mapping) or set(value) != RAW_RECORD_KEYS:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} malformed/indirect raw reference")
    path = str(value.get("path", ""))
    registered = registry.get(path)
    if registered is None or canonical_json_bytes(value) != canonical_json_bytes(registered):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} unregistered raw reference: {path}")
    logical = Path(path)
    if physical_paths is None:
        if (
            logical.is_absolute()
            or path != logical.as_posix()
            or any(part in (".", "..", "") for part in logical.parts)
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} noncanonical raw path: {path}")
        raw_path = (REPO_ROOT / logical).resolve()
        if not raw_path.is_relative_to(REPO_ROOT.resolve()):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} raw path escape: {path}")
    else:
        if path not in physical_paths:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} missing logical raw resolver: {path}")
        raw_path = physical_paths[path].resolve()
    try:
        actual_bytes = raw_path.stat().st_size
    except OSError as exc:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} missing raw file: {path}") from exc
    dtype = str(value.get("dtype", ""))
    shape = value.get("shape")
    if (
        dtype not in ("<f8", "<i8", "<u8", "|u1")
        or not isinstance(shape, list)
        or any(not isinstance(item, int) or isinstance(item, bool) or item < 0 for item in shape)
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} dtype/shape")
    declared_bytes = require_json_int(value["bytes"], f"{label} raw bytes")
    shape_bytes = math.prod(shape) * np.dtype(dtype).itemsize
    digest = hashlib.sha256()
    counted = 0
    try:
        with raw_path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                counted += len(chunk)
                digest.update(chunk)
    except OSError as exc:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} raw reread: {path}") from exc
    if (
        actual_bytes != declared_bytes
        or counted != declared_bytes
        or shape_bytes != declared_bytes
        or digest.hexdigest() != value.get("sha256")
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} independently rechecked raw drift: {path}")
    return str(raw_path), actual_bytes


def _raw_occurrence_count(value: Any, *, inside_reference_map: bool = False) -> int:
    if isinstance(value, Mapping):
        if set(value) == RAW_RECORD_KEYS:
            if not inside_reference_map:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "checkpoint raw reference outside sanctioned map")
            return 1
        raw_like = "path" in value and bool(set(value) & {"dtype", "shape", "bytes", "sha256"})
        if raw_like:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "malformed/superset checkpoint raw reference")
        return sum(_raw_occurrence_count(child, inside_reference_map=False) for child in value.values())
    if isinstance(value, list):
        return sum(_raw_occurrence_count(child, inside_reference_map=False) for child in value)
    return 0


def _checkpoint_record_key_guard(record: Mapping[str, Any], family: str) -> None:
    def sha_map(value: Any, keys: set[str], label: str) -> None:
        if not isinstance(value, Mapping) or set(value) != keys or any(
            not isinstance(item, str)
            or len(item) != 64
            or any(char not in "0123456789abcdef" for char in item)
            for item in value.values()
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} exact SHA-256 map")

    if family == "parameter":
        expected = {"kind", "label", "hashes", "raw_arrays", "bundle_bytes"}
        if (
            set(record) != expected
            or record.get("kind") != "parameter-checkpoint"
            or not isinstance(record.get("label"), str)
            or not record["label"]
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "parameter checkpoint exact record keys")
        sha_map(record.get("hashes"), {"P", "J"}, "parameter checkpoint hashes")
        return
    if family == "baseline":
        expected = {
            "epochs", "loss_first", "loss_last_update_batch", "final_hashes",
            "moment_m_hashes", "moment_v_hashes", "checkpoint_raw_arrays",
            "checkpoint_bundle_bytes",
        }
        if set(record) != expected:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline checkpoint exact record keys")
        final_hashes = record.get("final_hashes")
        if not isinstance(final_hashes, Mapping):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline checkpoint final hashes")
        keys = set(str(key) for key in final_hashes)
        sha_map(final_hashes, keys, "baseline checkpoint final hashes")
        sha_map(record.get("moment_m_hashes"), keys, "baseline checkpoint first moments")
        sha_map(record.get("moment_v_hashes"), keys, "baseline checkpoint second moments")
        return
    if family == "boundary":
        if set(record) != {"kind", "raw_arrays", "bundle_bytes"}:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "boundary checkpoint exact record keys")
        return
    if family == "settle":
        required = {
            "identity", "intervention", "K", "depth", "nudge_lambda", "energy_shape",
            "energy_sha256", "energy_min", "energy_max", "endpoint_norm_shape",
            "endpoint_norm_sha256", "endpoint_summaries", "first_failure", "theta_sha256",
            "theta_start_sha256", "parameter_hashes", "batch_hashes", "raw_arrays", "bundle_bytes",
        }
        allowed = required | {"tape_shape", "tape_sha256"}
        if not required <= set(record) or not set(record) <= allowed or (
            ("tape_shape" in record) != ("tape_sha256" in record)
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "settle checkpoint exact record keys")
        sha_map(record.get("parameter_hashes"), {"P", "J"}, "settle parameter hashes")
        sha_map(
            record.get("batch_hashes"),
            {"x", "noise", "layout", "label", "target", "pair_rank"},
            "settle batch hashes",
        )
        return
    raise RigInvalid("RIG-INVALID-PROVENANCE", f"checkpoint key-guard family {family}")


def _checkpoint_expected_arrays(
    record: Mapping[str, Any], family: str, pointer: str | None
) -> dict[str, tuple[str, list[int]]]:
    if family == "parameter":
        return {"P": ("<f8", [12, 48]), "J": ("<f8", [2, 8])}
    if family == "settle":
        energy_shape = record.get("energy_shape")
        endpoint_shape = record.get("endpoint_norm_shape")
        if (
            not isinstance(energy_shape, list)
            or len(energy_shape) != 2
            or not isinstance(endpoint_shape, list)
            or len(endpoint_shape) != 1
            or endpoint_shape[0] != energy_shape[0]
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "settle checkpoint declared shapes")
        state_width = N_BODY if "MOUTH-CUT" in str(record.get("intervention", "")) else N_TOTAL
        return {
            "energies": ("<f8", list(energy_shape)),
            "endpoint_norms": ("<f8", list(endpoint_shape)),
            "theta": ("<f8", [energy_shape[0], state_width]),
            "theta_start": ("<f8", [energy_shape[0], state_width]),
            "P": ("<f8", [12, 48]),
            "J": ("<f8", [2, 8]),
        }
    if family == "baseline":
        if pointer is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline checkpoint pointer missing")
        if "/DIRECT/" in pointer:
            return {"W": ("<f8", [2, 64]), "b": ("<f8", [2])}
        if "/MLP/" in pointer:
            return {
                "W1": ("<f8", [64, 64]), "b1": ("<f8", [64]),
                "W2": ("<f8", [64, 64]), "b2": ("<f8", [64]),
                "W3": ("<f8", [2, 64]), "b3": ("<f8", [2]),
            }
        if "/LINEAR-BYPASS/" in pointer:
            return {"P": ("<f8", [12, 48]), "W": ("<f8", [2, 16]), "b": ("<f8", [2])}
        if "/BILINEAR/" in pointer:
            return {"W": ("<f8", [2, 304]), "b": ("<f8", [2])}
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"baseline checkpoint family pointer: {pointer}")
    if family == "boundary":
        raw = record.get("raw_arrays", {}).get("blob", {})
        size = require_json_int(raw.get("bytes"), "boundary raw bytes")
        return {"blob": ("|u1", [size])}
    raise RigInvalid("RIG-INVALID-PROVENANCE", f"checkpoint semantic family {family}")


def checkpoint_fixed_point(record: Mapping[str, Any], total_field: str, raw_bytes: int) -> tuple[int, bytes]:
    current = 0
    seen: set[int] = set()
    for _ in range(128):
        if current in seen:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "checkpoint fixed-point cycle")
        seen.add(current)
        candidate = copy.deepcopy(dict(record))
        candidate[total_field] = current
        metadata = canonical_json_bytes(candidate)
        next_value = len(metadata) + raw_bytes
        if next_value == current:
            final = copy.deepcopy(dict(record))
            final[total_field] = current
            final_bytes = canonical_json_bytes(final)
            if len(final_bytes) + raw_bytes != current:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "checkpoint fixed-point drift")
            reached = current
            break
        current = next_value
    else:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "checkpoint fixed-point nontermination")

    # JSON integer rendering changes only at decimal digit boundaries.  Check
    # every feasible digit class explicitly so a larger alternate fixed point
    # (for example 9 and 10) cannot hide behind the least-root iteration.
    roots: set[int] = set()
    for digits in range(1, 33):
        representative = 0 if digits == 1 else 10 ** (digits - 1)
        probe = copy.deepcopy(dict(record))
        probe[total_field] = representative
        candidate = len(canonical_json_bytes(probe)) + raw_bytes
        if len(str(candidate)) != digits:
            continue
        exact = copy.deepcopy(dict(record))
        exact[total_field] = candidate
        if len(canonical_json_bytes(exact)) + raw_bytes == candidate:
            roots.add(candidate)
    if roots != {reached}:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"checkpoint alternate fixed point(s): {sorted(roots)}")
    return reached, final_bytes


def validate_checkpoint_fixed_point_uniqueness_probe() -> dict[str, Any]:
    try:
        checkpoint_fixed_point({"b": 0}, "b", 1)
    except RigInvalid as exc:
        if "alternate fixed point" not in exc.message:
            raise
        return {"record": {"b": 0}, "raw_bytes": 1, "rejected_roots": [9, 10]}
    raise RigInvalid("RIG-INVALID-G3-SELFTEST", "checkpoint alternate-root probe survived")


def _checkpoint_summary(
    record: Mapping[str, Any],
    family: str,
    registry: Mapping[str, Mapping[str, Any]],
    *,
    enforce_stored: bool,
    enforce_cap: bool,
    physical_paths: Mapping[str, Path] | None = None,
    pointer: str | None = None,
) -> tuple[int, bytes]:
    _checkpoint_record_key_guard(record, family)
    raw_field, total_field, expected_keys = _checkpoint_spec(record, family)
    refs = record.get(raw_field)
    if not isinstance(refs, Mapping) or tuple(sorted(str(key) for key in refs)) != tuple(sorted(expected_keys)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family} checkpoint exact reference keys")
    paths: list[str] = []
    raw_bytes = 0
    expected_arrays = _checkpoint_expected_arrays(record, family, pointer)
    if set(expected_arrays) != set(expected_keys):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family} semantic checkpoint key schedule")
    for key in expected_keys:
        expected_dtype, expected_shape = expected_arrays[key]
        row = refs.get(key)
        if not isinstance(row, Mapping) or row.get("dtype") != expected_dtype or row.get("shape") != expected_shape:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family}/{key} semantic dtype/shape")
        path, size = _registered_reference(
            row, registry, f"{family}/{key}", physical_paths
        )
        paths.append(path)
        raw_bytes += size
    if len(paths) != len(set(paths)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family} checkpoint duplicate raw path")
    outside = {key: value for key, value in record.items() if key != raw_field}
    if _raw_occurrence_count(outside) != 0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family} checkpoint nested/outside-map raw reference")
    total, metadata = checkpoint_fixed_point(record, total_field, raw_bytes)
    if enforce_stored and require_json_int(record.get(total_field), f"{family} checkpoint total") != total:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family} checkpoint fixed-point total")
    if enforce_cap and total > CHECKPOINT_MAX_BYTES:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"{family} checkpoint {total} > {CHECKPOINT_MAX_BYTES}")
    if family == "baseline":
        for key in expected_keys:
            if record["final_hashes"].get(key) != refs[key]["sha256"]:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline checkpoint hash")
    elif family == "parameter":
        for key in expected_keys:
            if record.get("hashes", {}).get(key) != refs[key]["sha256"]:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "physical checkpoint hash")
    return total, metadata


def _checkpoint_metadata_row(pointer: str, total: int, metadata: bytes) -> dict[str, Any]:
    return {
        "json_pointer": pointer,
        "metadata_bytes": len(metadata),
        "metadata_sha256": sha256_bytes(metadata),
        "bundle_bytes": total,
    }


_BOUNDARY_CHECKPOINT_CACHE: dict[str, Any] | None = None


def boundary_checkpoint_probe(*, force_real: bool = False) -> dict[str, Any]:
    """Exercise M132 with one real file, append, restore, and shared accounting."""

    global _BOUNDARY_CHECKPOINT_CACHE
    if _BOUNDARY_CHECKPOINT_CACHE is not None and not force_real:
        return copy.deepcopy(_BOUNDARY_CHECKPOINT_CACHE)
    at_raw = {
        "bytes": 16_776_984,
        "dtype": "|u1",
        "path": "boundary.bin",
        "sha256": "f1685de03b56bdc9a14c26ffb62ebdd6639404a1c1660e7bf0282de9b499548b",
        "shape": [16_776_984],
    }
    above_raw = {
        "bytes": 16_776_985,
        "dtype": "|u1",
        "path": "boundary.bin",
        "sha256": "3c9bd082b0674456bbdff627429f877e61982fd78c129ba028744e145bd3f563",
        "shape": [16_776_985],
    }
    at_record = {"bundle_bytes": 16_777_216, "kind": "checkpoint-byte-boundary", "raw_arrays": {"blob": at_raw}}
    above_record = {"bundle_bytes": 16_777_217, "kind": "checkpoint-byte-boundary", "raw_arrays": {"blob": above_raw}}
    pointer = "/P/checkpoint_boundary_record"
    with tempfile.TemporaryDirectory(prefix="semantic-ear-mouth-m132-") as directory:
        path = Path(directory) / "boundary.bin"

        def atomic_replace_zeros(size: int, label: str) -> None:
            tmp = path.with_name(f".{label}.{uuid.uuid4().hex}.tmp")
            try:
                with tmp.open("xb") as handle:
                    handle.truncate(size)
                    handle.flush()
                    os.fsync(handle.fileno())
                os.replace(tmp, path)
                dirfd = os.open(path.parent, os.O_RDONLY)
                try:
                    os.fsync(dirfd)
                finally:
                    os.close(dirfd)
            finally:
                if tmp.exists():
                    tmp.unlink()

        def atomic_append_zero() -> None:
            tmp = path.with_name(f".append.{uuid.uuid4().hex}.tmp")
            try:
                with path.open("rb") as source, tmp.open("xb") as target:
                    for chunk in iter(lambda: source.read(1 << 20), b""):
                        if target.write(chunk) != len(chunk):
                            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "M132 copy-before-append")
                    if target.write(b"\x00") != 1:
                        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "M132 append")
                    target.flush()
                    os.fsync(target.fileno())
                os.replace(tmp, path)
                dirfd = os.open(path.parent, os.O_RDONLY)
                try:
                    os.fsync(dirfd)
                finally:
                    os.close(dirfd)
            finally:
                if tmp.exists():
                    tmp.unlink()

        atomic_replace_zeros(at_raw["bytes"], "at-cap")
        physical = {"boundary.bin": path}
        at_registry = {"boundary.bin": at_raw}
        at_total, at_metadata = _checkpoint_summary(
            at_record,
            "boundary",
            at_registry,
            enforce_stored=True,
            enforce_cap=True,
            physical_paths=physical,
        )
        if (
            at_total != 16_777_216
            or len(at_metadata) != 232
            or sha256_bytes(at_metadata) != "b2670da7e81795d5f091e035bcdf2f3bb888f87b5587b32ed73f205b920b4a4f"
        ):
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "M132 at-cap fixture")
        atomic_append_zero()
        above_registry = {"boundary.bin": above_raw}
        above_total, above_metadata = _checkpoint_summary(
            above_record,
            "boundary",
            above_registry,
            enforce_stored=True,
            enforce_cap=False,
            physical_paths=physical,
        )
        if (
            above_total != 16_777_217
            or len(above_metadata) != 232
            or sha256_bytes(above_metadata) != "7436edf57db6261156152136a7358ccb87d5e8245416f8f02f9ca5f45a8bc664"
            or above_total <= CHECKPOINT_MAX_BYTES
        ):
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "M132 above-cap fixture")
        try:
            _checkpoint_summary(
                above_record,
                "boundary",
                above_registry,
                enforce_stored=True,
                enforce_cap=True,
                physical_paths=physical,
            )
        except RigInvalid as exc:
            if exc.message != "boundary checkpoint 16777217 > 16777216":
                raise
        else:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "M132 ordinary cap branch survived")
        atomic_replace_zeros(at_raw["bytes"], "restore")
        restored_total, restored_metadata = _checkpoint_summary(
            at_record,
            "boundary",
            at_registry,
            enforce_stored=True,
            enforce_cap=True,
            physical_paths=physical,
        )
        if restored_total != at_total or restored_metadata != at_metadata:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "M132 atomic restore")
    _BOUNDARY_CHECKPOINT_CACHE = {
        "at_cap": {
            "record": at_record,
            "metadata": _checkpoint_metadata_row(pointer, at_total, at_metadata),
        },
        "above_cap": {
            "record": above_record,
            "metadata": _checkpoint_metadata_row(pointer, above_total, above_metadata),
        },
        "real_file_mutation": "atomic zero-filled 16776984 -> copy+append zero+replace -> atomic restore",
    }
    return copy.deepcopy(_BOUNDARY_CHECKPOINT_CACHE)


def validate_boundary_checkpoint_state(row: Mapping[str, Any]) -> bool:
    probe = boundary_checkpoint_probe()
    record = row.get("checkpoint_boundary_record")
    metadata = row.get("checkpoint_boundary_metadata")
    if not isinstance(record, Mapping) or not isinstance(metadata, Mapping):
        return False
    raw = record.get("raw_arrays", {}).get("blob")
    if not isinstance(raw, Mapping):
        return False
    try:
        total, encoded = checkpoint_fixed_point(record, "bundle_bytes", require_json_int(raw.get("bytes"), "M132 raw bytes"))
    except RigInvalid:
        return False
    regenerated = _checkpoint_metadata_row("/P/checkpoint_boundary_record", total, encoded)
    known = probe["at_cap"] if canonical_json_bytes(record) == canonical_json_bytes(probe["at_cap"]["record"]) else probe["above_cap"]
    return bool(
        canonical_json_bytes(metadata) == canonical_json_bytes(regenerated)
        and canonical_json_bytes(record) == canonical_json_bytes(known["record"])
        and canonical_json_bytes(metadata) == canonical_json_bytes(known["metadata"])
        and total <= CHECKPOINT_MAX_BYTES
    )


def finalize_checkpoint_accounting(artifact: MutableMapping[str, Any]) -> None:
    """Seal all embedded checkpoint copies and their enclosing receipts."""

    scientific = artifact.get("mode") in ("calibrate", "verdict")
    artifact["ledger"]["checkpoint_metadata"] = []
    if not scientific:
        return
    local_registry = raw_array_registry(artifact)
    registry = checkpoint_accounting_registry(artifact, local_registry)
    inventory = _checkpoint_inventory(artifact, scientific=True)
    rows: list[dict[str, Any]] = []
    for pointer, record, family in inventory:
        _, total_field, _ = _checkpoint_spec(record, family)
        total, _ = _checkpoint_summary(
            record, family, registry, enforce_stored=False, enforce_cap=True, pointer=pointer
        )
        record[total_field] = total
        total2, metadata = _checkpoint_summary(
            record, family, registry, enforce_stored=True, enforce_cap=True, pointer=pointer
        )
        rows.append(_checkpoint_metadata_row(pointer, total2, metadata))
    rows.sort(key=lambda row: row["json_pointer"])
    if len({row["json_pointer"] for row in rows}) != len(rows):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "duplicate checkpoint metadata pointer")
    artifact["ledger"]["checkpoint_metadata"] = rows


def validate_gate_failure_carrier(artifact: Mapping[str, Any]) -> str | None:
    if artifact.get("mode") not in ("calibrate", "verdict"):
        return None
    values = [artifact["gates"].get(name) for name in GATE_NAMES]
    if artifact.get("status") == "complete":
        if artifact.get("mode") == "calibrate" and any(value is not True for value in values):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "complete calibration gate vector")
        return None
    first_index = next((index for index, value in enumerate(values) if value is not True), None)
    if first_index is None or values[first_index] is not False:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "failed scientific gate must be explicit false")
    gate = GATE_NAMES[first_index]
    if artifact.get("token") != GATE_TOKENS[gate]:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"failed gate/token mismatch {gate}")
    # G0A and G0B intentionally share one vehicle token.  A genuine G0A stop
    # cannot have crossed GB/G0B; this prevents relabeling a later G0B stop as
    # an early G0A stop and deleting the completed baseline cohort.
    if gate == "G0A" and any(
        artifact["gates"].get(name) is not None for name in ("GB", "G0B", "G1", "G2R", "G2N", "G3")
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "G0A/G0B shared-token progression mismatch")
    return gate


def expected_checkpoint_schedule(
    artifact: Mapping[str, Any],
) -> tuple[dict[str, str], dict[str, tuple[str, ...]]]:
    """Exact scientific JSON-pointer/label schedule for non-settle checkpoints."""

    parameter: dict[str, str] = {}
    baseline: dict[str, tuple[str, ...]] = {}
    mode = str(artifact["mode"])
    payload = artifact["payload"]
    gates = artifact["gates"]
    validate_gate_failure_carrier(artifact)
    consumed = require_json_int(
        artifact["ledger"]["manifest_cursor"]["consumed"], "checkpoint schedule cursor"
    )
    if mode == "calibrate":
        require_baseline_cal = gates.get("G0B") is not None
        require_g1 = gates.get("G1") is not None
        require_g2 = gates.get("G2R") is not None or gates.get("G2N") is not None
        require_physical = artifact.get("status") == "complete"
        require_verdict_campaign = False
    else:
        # A verdict is authorized only from a complete calibration; these
        # copied completed cohorts are mandatory even on a later invalid run.
        require_baseline_cal = True
        require_g1 = True
        require_g2 = True
        require_physical = consumed == sum(EXPECTED_MANIFEST_COUNTS.values())
        require_verdict_campaign = require_physical
    g1_prefix = sum(
        EXPECTED_MANIFEST_COUNTS[row] for row in SETTLE_ROWS if row <= "S12"
    )
    g2_prefix = sum(
        EXPECTED_MANIFEST_COUNTS[row] for row in SETTLE_ROWS if row <= "S22"
    )
    if require_g1 and consumed < g1_prefix:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"completed G1 stage cursor {consumed} < {g1_prefix}")
    if require_g2 and consumed < g2_prefix:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"completed G2 stage cursor {consumed} < {g2_prefix}")
    selection = payload.get("selection") if isinstance(payload.get("selection"), Mapping) else {}
    selected_raw = selection.get("physics_j")
    selected_j = int(selected_raw) if isinstance(selected_raw, int) and not isinstance(selected_raw, bool) else None
    if (require_g1 or require_g2 or require_physical) and selected_j is None:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "completed checkpoint stage lacks selected j")
    baseline_keys = {
        "DIRECT": ("W", "b"),
        "MLP": ("W1", "W2", "W3", "b1", "b2", "b3"),
        "LINEAR-BYPASS": ("P", "W", "b"),
        "BILINEAR": ("W", "b"),
    }
    baseline_report = selection.get("baseline_report")
    if require_baseline_cal and not isinstance(baseline_report, Mapping):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "completed G0B stage lacks baseline checkpoints")
    if isinstance(baseline_report, Mapping):
        for family in BASELINE_FAMILIES:
            for candidate in range(12):
                for seed in CALIBRATION_SEEDS:
                    baseline[
                        f"/payload/selection/baseline_report/{_json_pointer_part(family)}/candidates/{candidate}/{seed}/training"
                    ] = tuple(sorted(baseline_keys[family]))
    g1 = payload.get("g1")
    if require_g1 and not isinstance(g1, Mapping):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "completed G1 stage lacks checkpoint payload")
    if isinstance(g1, Mapping):
        for seed in CALIBRATION_SEEDS:
            for candidate in range(12):
                key = _json_pointer_part(f"{seed}/{candidate}")
                for epoch in range(16):
                    pointer = f"/payload/g1/training/{key}/training_calls/{2 * epoch + 1}"
                    parameter[pointer] = f"BPTT-candidate-{seed}-{candidate}-epoch-{epoch + 1}"
    g2 = payload.get("g2")
    if require_g2 and not isinstance(g2, Mapping):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "completed G2 stage lacks checkpoint payload")
    if isinstance(g2, Mapping):
        if selected_j is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "G2 checkpoint schedule lacks selected j")
        for seed in CALIBRATION_SEEDS:
            for epoch in range(4):
                pointer = f"/payload/g2/construction/{seed}/calls/{4 * epoch + 3}"
                parameter[pointer] = f"EP-candidate-{seed}-{selected_j}-epoch-{epoch + 1}"
    if mode == "calibrate":
        physical_container = payload.get("physical_calibration")
        physical_root = "/payload/physical_calibration/training"
        physical_seeds: Sequence[int] = CALIBRATION_SEEDS
    else:
        physical_container = payload.get("physical_training")
        physical_root = "/payload/physical_training"
        physical_seeds = VERDICT_SEEDS
        baseline_verdict = payload.get("baseline_verdict")
        if require_verdict_campaign and (not isinstance(baseline_verdict, Mapping) or not baseline_verdict):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "completed verdict stage lacks baseline checkpoints")
        if isinstance(baseline_verdict, Mapping) and baseline_verdict:
            for family in BASELINE_FAMILIES:
                for seed in VERDICT_SEEDS:
                    baseline[
                        f"/payload/baseline_verdict/{_json_pointer_part(family)}/seeds/{seed}/training"
                    ] = tuple(sorted(baseline_keys[family]))
    physical_rows = (
        physical_container.get("training")
        if mode == "calibrate" and isinstance(physical_container, Mapping)
        else physical_container
    )
    if require_physical and (not isinstance(physical_rows, Mapping) or not physical_rows):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "completed physical stage lacks parameter checkpoints")
    if isinstance(physical_rows, Mapping) and physical_rows:
        if selected_j is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "physical checkpoint schedule lacks selected j")
        for parent in PHYSICAL_PARENTS:
            for seed in physical_seeds:
                for epoch in range(16):
                    pointer = f"{physical_root}/{_json_pointer_part(parent)}/{seed}/calls/{4 * epoch + 3}"
                    parameter[pointer] = f"EP-{parent}-{seed}-{selected_j}-epoch-{epoch + 1}"
    return parameter, baseline


def validate_parameter_checkpoint_links(artifact: Mapping[str, Any]) -> None:
    """Bind every parameter checkpoint to the next settle or final carrier."""

    def check(calls: Sequence[Mapping[str, Any]], stride: int, final_hashes: Mapping[str, Any], label: str) -> None:
        if len(calls) % stride:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} checkpoint cadence length")
        epochs = len(calls) // stride
        for epoch in range(epochs):
            parameter = calls[epoch * stride + stride - 1]
            successor = (
                calls[(epoch + 1) * stride]["parameter_hashes"]
                if epoch + 1 < epochs
                else final_hashes
            )
            if canonical_json_bytes(parameter.get("hashes")) != canonical_json_bytes(successor):
                raise RigInvalid("RIG-INVALID-PROVENANCE", f"{label} parameter successor link epoch {epoch}")

    g1_value = artifact["payload"].get("g1")
    if isinstance(g1_value, Mapping):
        for key, row in g1_value["training"].items():
            check(row["training_calls"], 2, row["checkpoint"], f"G1/{key}")
    g2_value = artifact["payload"].get("g2")
    if isinstance(g2_value, Mapping):
        for seed, row in g2_value["construction"].items():
            check(row["calls"], 4, row["checkpoint"], f"G2/{seed}")
    physical_value = artifact["payload"].get(
        "physical_calibration" if artifact["mode"] == "calibrate" else "physical_training"
    )
    physical = (
        physical_value.get("training")
        if artifact["mode"] == "calibrate" and isinstance(physical_value, Mapping)
        else physical_value
    )
    if isinstance(physical, Mapping):
        for parent, seeds in physical.items():
            for seed, row in seeds.items():
                check(row["calls"], 4, row["checkpoint"], f"physical/{parent}/{seed}")


def validate_baseline_checkpoint_content(
    artifact: Mapping[str, Any], rows: Mapping[str, Mapping[str, Any]]
) -> None:
    """Recompute every completed baseline training checkpoint from its path identity."""

    splits, _ = data_census()
    for pointer, record in rows.items():
        parts = pointer.split("/")
        if len(parts) == 9 and parts[2:4] == ["selection", "baseline_report"]:
            family = parts[4]
            candidate = int(parts[6])
            seed = int(parts[7])
        elif len(parts) == 7 and parts[2] == "baseline_verdict":
            family = parts[3]
            seed = int(parts[5])
            candidate = require_json_int(
                artifact["payload"]["selection"]["baselines"][family],
                f"baseline checkpoint frozen winner {family}",
            )
        else:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"baseline checkpoint identity pointer: {pointer}")
        if family not in BASELINE_FAMILIES or candidate not in range(12):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"baseline checkpoint identity: {pointer}")
        lr, weight_decay, u = BASELINE_CANDIDATES[candidate]
        train_noise = pair_noise(seed, splits)[0]["TRAIN"]
        train = make_batch(splits["TRAIN"], train_noise)
        initial, _ = initialize_baseline(family, seed, u)
        _, expected = train_baseline(initial, train, lr, weight_decay, epochs=200)
        for field in (
            "epochs", "loss_first", "loss_last_update_batch", "final_hashes",
            "moment_m_hashes", "moment_v_hashes",
        ):
            if canonical_json_bytes(record.get(field)) != canonical_json_bytes(expected[field]):
                raise RigInvalid(
                    "RIG-INVALID-PROVENANCE", f"baseline checkpoint content {pointer}/{field}"
                )


def validate_checkpoint_accounting(
    artifact: Mapping[str, Any], registry: Mapping[str, Mapping[str, Any]]
) -> None:
    scientific = artifact.get("mode") in ("calibrate", "verdict")
    inventory = _checkpoint_inventory(artifact, scientific=scientific)
    expected: list[dict[str, Any]] = []
    for pointer, record, family in inventory:
        total, metadata = _checkpoint_summary(
            record, family, registry, enforce_stored=True, enforce_cap=True, pointer=pointer
        )
        expected.append(_checkpoint_metadata_row(pointer, total, metadata))
    expected.sort(key=lambda row: row["json_pointer"])
    actual = artifact["ledger"].get("checkpoint_metadata")
    if not isinstance(actual, list) or canonical_json_bytes(actual) != canonical_json_bytes(expected):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "checkpoint metadata inventory drift")
    if scientific:
        by_family: dict[str, list[tuple[str, Mapping[str, Any]]]] = {
            name: [] for name in ("settle", "parameter", "baseline")
        }
        for pointer, record, family in inventory:
            by_family[family].append((pointer, record))
        mode = str(artifact["mode"])
        expected_parameter, expected_baseline = expected_checkpoint_schedule(artifact)
        actual_parameter = {pointer: record for pointer, record in by_family["parameter"]}
        actual_baseline = {pointer: record for pointer, record in by_family["baseline"]}
        if set(actual_parameter) != set(expected_parameter) or any(
            actual_parameter[pointer].get("label") != label
            for pointer, label in expected_parameter.items()
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "parameter checkpoint exact schedule")
        if set(actual_baseline) != set(expected_baseline) or any(
            tuple(sorted(str(key) for key in actual_baseline[pointer].get("final_hashes", {}))) != keys
            for pointer, keys in expected_baseline.items()
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline checkpoint exact schedule")
        validate_parameter_checkpoint_links(artifact)
        validate_baseline_checkpoint_content(artifact, actual_baseline)
    if artifact.get("status") == "complete" and scientific:
        mode = str(artifact["mode"])
        ledger_receipts = artifact["ledger"]["call_receipts"]
        settle_start = 0 if mode == "calibrate" else start_index_for_verdict()
        expected_ledger_settle = int(artifact["ledger"]["manifest_cursor"]["consumed"]) - settle_start
        if len(ledger_receipts) != expected_ledger_settle or any(
            _checkpoint_family(row, scientific=True) != "settle" for row in ledger_receipts
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "settle checkpoint ledger completeness")


def without_raw_references(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {
            key: without_raw_references(child)
            for key, child in value.items()
            if key != "raw_arrays"
        }
    if isinstance(value, list):
        return [without_raw_references(child) for child in value]
    return copy.deepcopy(value)


def bind_nested_call_receipt(
    receipt: Mapping[str, Any], global_receipts: Sequence[Mapping[str, Any]]
) -> Mapping[str, Any]:
    try:
        ordinal = require_json_int(receipt["identity"]["call_ordinal"], "nested call ordinal")
    except (KeyError, TypeError, ValueError) as exc:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "nested call receipt identity") from exc
    matching = [
        row for row in global_receipts
        if require_json_int(row["identity"]["call_ordinal"], "global call ordinal") == ordinal
    ]
    if len(matching) != 1 or canonical_json_bytes(receipt) != canonical_json_bytes(matching[0]):
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"nested call receipt drift: {ordinal}")
    return matching[0]


def derive_action_record(
    record: Mapping[str, Any], batch: BatchInput, expected_actions: np.ndarray | None = None
) -> tuple[np.ndarray, dict[str, float]]:
    if set(record) != {"actions", "actions_sha256", "rewards", "rewards_sha256"}:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "action record keys")
    raw_actions = record["actions"]
    raw_rewards = record["rewards"]
    if (
        not isinstance(raw_actions, list)
        or not isinstance(raw_rewards, list)
        or len(raw_actions) != batch.size
        or len(raw_rewards) != batch.size
        or any(not isinstance(value, int) or isinstance(value, bool) for value in raw_actions)
        or any(not isinstance(value, int) or isinstance(value, bool) for value in raw_rewards)
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "action/reward JSON scalar types")
    actions = array_le(raw_actions, "<i8")
    rewards = array_le(raw_rewards, "<i8")
    if actions.shape != (batch.size,) or np.any((actions != 0) & (actions != 1)):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "action record values")
    expected_rewards = array_le(np.where(actions == batch.label, 1, -1), "<i8")
    if (
        rewards.shape != (batch.size,)
        or not np.array_equal(rewards, expected_rewards)
        or record["actions_sha256"] != array_sha256(actions, "<i8")
        or record["rewards_sha256"] != array_sha256(rewards, "<i8")
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "action/reward record drift")
    if expected_actions is not None and not np.array_equal(actions, array_le(expected_actions, "<i8")):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "actions disagree with recorded state/logits")
    return actions, action_metrics(actions, batch)


def _require_exact_metrics(stored: Mapping[str, Any], derived: Mapping[str, Any], *, loss: bool) -> None:
    keys = {"A", "T", "Q", "F", "L"} if loss else {"A", "T", "Q", "F"}
    if set(stored) != keys or any(
        require_json_number(stored[key], f"metric {key}") != float(derived[key]) for key in keys
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "stored metrics disagree with raw derivation")


def derive_physics_score(
    row: Mapping[str, Any],
    batch: BatchInput,
    global_receipts: Sequence[Mapping[str, Any]],
    registry: Mapping[str, Mapping[str, Any]],
    *,
    call_key: str = "call",
    action_key: str = "action_record",
) -> dict[str, float]:
    call = bind_nested_call_receipt(row[call_key], global_receipts)
    theta = assert_registered_raw(call["raw_arrays"]["theta"], registry)
    if theta.shape != (batch.size, N_TOTAL) or call["theta_sha256"] != array_sha256(theta, "<f8"):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "physical score theta")
    logits = task_logits(theta)
    expected_actions = actions_from_logits(logits, batch.pair_rank)
    _, metrics = derive_action_record(row[action_key], batch, expected_actions)
    metrics["L"] = float(task_loss_left_fold(theta, batch.label))
    _require_exact_metrics(row["metrics"], metrics, loss=True)
    return metrics


def derive_baseline_score(
    metrics: Mapping[str, Any],
    action_record: Mapping[str, Any],
    scoring: Mapping[str, Any],
    batch: BatchInput,
    registry: Mapping[str, Mapping[str, Any]],
) -> dict[str, float]:
    if scoring.get("logits_raw") is None:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline score lacks raw logits")
    logits = assert_registered_raw(scoring["logits_raw"], registry)
    if logits.shape != (batch.size, 2) or scoring["logits_sha256"] != array_sha256(logits, "<f8"):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline logits")
    expected_actions = actions_from_logits(logits, batch.pair_rank)
    _, derived = derive_action_record(action_record, batch, expected_actions)
    derived["L"] = float(cross_entropy_left_fold(logits, batch.label))
    _require_exact_metrics(metrics, derived, loss=True)
    return derived


def derive_physical_report(
    report: Mapping[str, Any],
    seeds: Sequence[int],
    split_name: str,
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
    global_receipts: Sequence[Mapping[str, Any]],
    registry: Mapping[str, Mapping[str, Any]],
    *,
    calibration: bool,
) -> dict[str, Any]:
    if set(report) != {"parent", "untrained_mouth", "scrambled", "rewired", "geometry", "route", "off_d0"}:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "physical report keys")
    expected_seed_keys = {str(seed) for seed in seeds}
    derived = copy.deepcopy(report)

    def score_map(rows: Mapping[str, Any]) -> None:
        if set(rows) != expected_seed_keys:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "physical score seed map")
        for seed in seeds:
            batch = make_batch(splits[split_name], noise_by_seed[seed][split_name])
            rows[str(seed)]["metrics"] = derive_physics_score(
                rows[str(seed)], batch, global_receipts, registry
            )

    if set(derived["parent"]) != set(PHYSICAL_PARENTS) or set(derived["untrained_mouth"]) != set(EAR_PARENTS):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "physical parent arms")
    for rows in derived["parent"].values():
        score_map(rows)
    for rows in derived["untrained_mouth"].values():
        score_map(rows)
    expected_transforms = {str(index) for index in range(12)} if calibration else set(derived["scrambled"])
    if (calibration and set(derived["scrambled"]) != expected_transforms) or (not calibration and len(derived["scrambled"]) != 1):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "scramble arm count")
    for rows in derived["scrambled"].values():
        score_map(rows)
    if set(derived["rewired"]) != set(EAR_PARENTS):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "rewired parent arms")
    for streams in derived["rewired"].values():
        if (calibration and set(streams) != {str(index) for index in range(12)}) or (not calibration and len(streams) != 1):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "rewire stream count")
        for rows in streams.values():
            score_map(rows)
    if set(derived["route"]) != {"WORLD-CUT", "EAR-BODY-CUT"}:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "route arm keys")
    for rows in derived["route"].values():
        score_map(rows)

    arrays, _ = geometry_pair_arrays()
    if set(derived["geometry"]) != set(EAR_PARENTS):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "geometry parent arms")
    for parent in EAR_PARENTS:
        if set(derived["geometry"][parent]) != expected_seed_keys:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "geometry seed map")
        for seed in seeds:
            row = derived["geometry"][parent][str(seed)]
            call = bind_nested_call_receipt(row["call"], global_receipts)
            theta_cut = assert_registered_raw(call["raw_arrays"]["theta"], registry)
            gap, cut_receipt = mouth_cut_geometry(theta_cut, arrays)
            parent_call = derived["parent"][parent][str(seed)]["call"]
            bound_parent = bind_nested_call_receipt(parent_call, global_receipts)
            theta_joint = assert_registered_raw(bound_parent["raw_arrays"]["theta"], registry)
            joint_gap, joint_receipt = mouth_cut_geometry(theta_joint[:, :N_BODY], arrays)
            if (
                require_json_number(row["G_cut"], "G_cut") != gap
                or require_json_number(row["G_joint"], "G_joint") != joint_gap
                or row["mouth_cut"] != cut_receipt
                or row["joint"] != joint_receipt
                or row.get("joint_reused_parent_endpoint") is not True
            ):
                raise RigInvalid("RIG-INVALID-PROVENANCE", "geometry derivation drift")
            row["G_cut"] = gap
            row["G_joint"] = joint_gap

    if set(derived["off_d0"]) != expected_seed_keys:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "OFF/D0 seed map")
    for seed in seeds:
        batch = make_batch(splits[split_name], noise_by_seed[seed][split_name])
        expected = {
            "OFF": off_actions(batch),
            "D0": d0_actions(initialize_physics(seed)[0], batch),
        }
        for arm, actions in expected.items():
            row = derived["off_d0"][str(seed)][arm]
            _, metrics = derive_action_record(row["action_record"], batch, actions)
            _require_exact_metrics(row["metrics"], metrics, loss=False)
            row["metrics"] = metrics
    return derived


def derive_baseline_calibration(
    report: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
    registry: Mapping[str, Mapping[str, Any]],
) -> tuple[dict[str, int], dict[str, Any]]:
    if set(report) != set(BASELINE_FAMILIES):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline calibration families")
    derived = copy.deepcopy(report)
    winners: dict[str, int] = {}
    for family in BASELINE_FAMILIES:
        family_row = derived[family]
        if set(family_row["candidates"]) != {str(index) for index in range(12)}:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline candidate table")
        table: dict[int, list[dict[str, float]]] = {}
        for candidate in range(12):
            rows = family_row["candidates"][str(candidate)]
            if set(rows) != {str(seed) for seed in CALIBRATION_SEEDS}:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline calibration seed map")
            table[candidate] = []
            for seed in CALIBRATION_SEEDS:
                row = rows[str(seed)]
                train = make_batch(splits["TRAIN"], noise_by_seed[seed]["TRAIN"])
                select = make_batch(splits["SELECT"], noise_by_seed[seed]["SELECT"])
                train_logits = assert_registered_raw(row["train_logits_raw"], registry)
                if (
                    train_logits.shape != (train.size, 2)
                    or row["train_logits_sha256"] != array_sha256(train_logits, "<f8")
                ):
                    raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline calibration train logits")
                train_loss = float(cross_entropy_left_fold(train_logits, train.label))
                if require_json_number(row["train_loss"], "baseline calibration train loss") != train_loss:
                    raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline calibration train loss")
                select_metrics = derive_baseline_score(
                    row["select_metrics"],
                    row["select_action_record"],
                    row["score"],
                    select,
                    registry,
                )
                row["train_loss"] = train_loss
                row["select_metrics"] = select_metrics
                table[candidate].append(
                    {"A": select_metrics["A"], "F": select_metrics["F"], "L": train_loss}
                )
        winner, selection = select_one(table)
        if (
            require_json_int(family_row["winner"], f"baseline winner {family}") != winner
            or family_row["winner_hyperparameters"] != list(BASELINE_CANDIDATES[winner])
            or canonical_json_bytes(family_row["selection"]) != canonical_json_bytes(selection)
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"baseline winner drift {family}")
        winners[family] = winner
        family_row["selection"] = selection
    return winners, derived


def derive_g1_selection(
    report: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
    global_receipts: Sequence[Mapping[str, Any]],
    registry: Mapping[str, Mapping[str, Any]],
) -> tuple[int, dict[str, Any]]:
    candidates = report["candidate_scores"]
    expected_keys = {f"{seed}/{candidate}" for seed in CALIBRATION_SEEDS for candidate in range(12)}
    if set(candidates) != expected_keys:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "G1 candidate score table")
    table: dict[int, list[dict[str, float]]] = {candidate: [] for candidate in range(12)}
    for seed in CALIBRATION_SEEDS:
        train = make_batch(splits["TRAIN"], noise_by_seed[seed]["TRAIN"])
        select = make_batch(splits["SELECT"], noise_by_seed[seed]["SELECT"])
        for candidate in range(12):
            row = candidates[f"{seed}/{candidate}"]
            if len(row["calls"]) != 2:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "G1 score calls")
            train_metrics = derive_physics_score(
                {
                    "metrics": row["train"],
                    "action_record": row["train_action_record"],
                    "call": row["calls"][0],
                },
                train,
                global_receipts,
                registry,
            )
            select_metrics = derive_physics_score(
                {
                    "metrics": row["select"],
                    "action_record": row["select_action_record"],
                    "call": row["calls"][1],
                },
                select,
                global_receipts,
                registry,
            )
            table[candidate].append(
                {"A": select_metrics["A"], "F": select_metrics["F"], "L": train_metrics["L"]}
            )
    winner, selection = select_one(table)
    if (
        require_json_int(report["selected_j"], "G1 selected_j") != winner
        or report["selected_candidate"] != list(PHYSICS_CANDIDATES[winner])
        or canonical_json_bytes(report["selection"]) != canonical_json_bytes(selection)
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "G1 global winner drift")
    return winner, selection


def read_gradient_block_receipt(
    receipt: Mapping[str, Any], registry: Mapping[str, Mapping[str, Any]]
) -> tuple[np.ndarray, np.ndarray]:
    if receipt["coordinate_ids"] != coordinate_id_receipt():
        raise RigInvalid("RIG-INVALID-SCHEDULER", "gradient coordinate ids")
    ear = assert_registered_raw(receipt["raw_arrays"]["ear"], registry)
    mouth = assert_registered_raw(receipt["raw_arrays"]["mouth"], registry)
    if (
        ear.shape != (32,)
        or mouth.shape != (16,)
        or receipt["ear_shape"] != [32]
        or receipt["mouth_shape"] != [16]
        or receipt["ear_sha256"] != array_sha256(ear, "<f8")
        or receipt["mouth_sha256"] != array_sha256(mouth, "<f8")
    ):
        raise RigInvalid("RIG-INVALID-SCHEDULER", "gradient block bytes")
    return ear, mouth


def validate_g1_g2_raw(
    g1: Mapping[str, Any],
    g2: Mapping[str, Any],
    global_receipts: Sequence[Mapping[str, Any]],
    registry: Mapping[str, Mapping[str, Any]],
) -> tuple[bool, bool, bool]:
    g1_bptt = read_gradient_block_receipt(g1["ruler"]["BPTT"]["blocks"], registry)
    g1_fd = read_gradient_block_receipt(g1["ruler"]["FD"]["blocks"], registry)
    g1_pass = True
    for index, block in enumerate(("ear", "mouth")):
        passed, detail = comparator_pass(g1_bptt[index], g1_fd[index], "BPTT-FD")
        if canonical_json_bytes(detail) != canonical_json_bytes(g1["ruler"][block]):
            raise RigInvalid("RIG-INVALID-SCHEDULER", f"G1 {block} comparator drift")
        g1_pass = g1_pass and passed
    selected_j = require_json_int(g1["selected_j"], "G1 selected_j for G2")
    if (
        require_json_int(g2.get("selected_j"), "G2 selected_j") != selected_j
        or g2.get("coordinate_ids") != coordinate_id_receipt()
        or require_json_number(g2.get("h"), "G2 h") != float(FD_H)
        or g2.get("checkpoint") != "EP-EPOCH-4"
        or g2.get("batch") != "SELECT-256"
        or g2.get("objective") != "mean-free-settled-task-cost-C"
    ):
        raise RigInvalid("RIG-INVALID-SCHEDULER", "G2 frozen metadata")
    ruler_pass = True
    for seed in CALIBRATION_SEEDS:
        row = g2["positive"][str(seed)]
        bptt = read_gradient_block_receipt(row["BPTT"]["blocks"], registry)
        fd = read_gradient_block_receipt(row["FD"]["blocks"], registry)
        ep = read_gradient_block_receipt(row["EP"]["blocks"], registry)
        for index, block in enumerate(("ear", "mouth")):
            checks: dict[str, Any] = {}
            passed_bf, checks["BPTT-vs-FD"] = comparator_pass(bptt[index], fd[index], "BPTT-FD")
            passed_eb, checks["EP-vs-BPTT"] = comparator_pass(ep[index], bptt[index], "EP-BPTT")
            passed_ef, checks["EP-vs-FD"] = comparator_pass(ep[index], fd[index], "EP-FD")
            passed = bool(passed_bf and passed_eb and passed_ef)
            checks["passed"] = passed
            if canonical_json_bytes(checks) != canonical_json_bytes(row["comparisons"][block]):
                raise RigInvalid("RIG-INVALID-SCHEDULER", f"G2 positive comparator {seed}/{block}")
            ruler_pass = ruler_pass and passed
    null_pass = True
    for seed in CALIBRATION_SEEDS:
        row = g2["null"][str(seed)]
        bptt = read_gradient_block_receipt(row["BPTT"], registry)
        fd = read_gradient_block_receipt(row["FD"], registry)
        ep = read_gradient_block_receipt(row["EP"], registry)
        sentinel = [fd[0][0], fd[0][-1], fd[1][0], fd[1][-1]]
        if len(row["calls"]) != 4:
            raise RigInvalid("RIG-INVALID-LOCAL-GRADIENT", f"G2 null call count {seed}")
        plus_call = bind_nested_call_receipt(row["calls"][2], global_receipts)
        minus_call = bind_nested_call_receipt(row["calls"][3], global_receipts)
        plus_theta = assert_registered_raw(plus_call["raw_arrays"]["theta"], registry)
        minus_theta = assert_registered_raw(minus_call["raw_arrays"]["theta"], registry)
        checks = {
            "bptt_ear": vector_norm(bptt[0]) <= LITERAL_ZERO_TOL,
            "bptt_mouth": vector_norm(bptt[1]) <= LITERAL_ZERO_TOL,
            "ep_ear": vector_norm(ep[0]) <= LITERAL_ZERO_TOL,
            "ep_mouth": vector_norm(ep[1]) <= LITERAL_ZERO_TOL,
            "fd_sentinels": all(abs(float(value)) <= LITERAL_ZERO_TOL for value in sentinel),
            "plus_minus_identical": bool(np.array_equal(plus_theta, minus_theta)),
        }
        if [float(value) for value in sentinel] != row["sentinels"] or checks != row["checks"]:
            raise RigInvalid("RIG-INVALID-LOCAL-GRADIENT", f"G2 null drift {seed}")
        null_pass = null_pass and all(checks.values())
    return bool(g1_pass), bool(ruler_pass), bool(null_pass)


def derive_transform_selection(physical: Mapping[str, Any]) -> dict[str, Any]:
    scramble_table = {
        transform: [physical["scrambled"][str(transform)][str(seed)]["metrics"] for seed in CALIBRATION_SEEDS]
        for transform in range(12)
    }
    scramble_winner, scramble_selection = select_one(scramble_table)
    rewires: dict[str, int] = {}
    rewire_selections: dict[str, Any] = {}
    for parent in EAR_PARENTS:
        table = {
            stream: [physical["rewired"][parent][str(stream)][str(seed)]["metrics"] for seed in CALIBRATION_SEEDS]
            for stream in range(12)
        }
        winner, selection = select_one(table)
        rewires[parent] = winner
        rewire_selections[parent] = selection
    return {
        "scramble": scramble_winner,
        "scramble_selection": scramble_selection,
        "rewires": rewires,
        "rewire_selections": rewire_selections,
    }


def derive_baseline_verdict(
    baselines: Mapping[str, Any],
    winners: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
    registry: Mapping[str, Mapping[str, Any]],
) -> dict[str, Any]:
    if set(baselines) != set(BASELINE_FAMILIES):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict baseline families")
    derived = copy.deepcopy(baselines)
    for family in BASELINE_FAMILIES:
        winner = require_json_int(winners[family], f"frozen baseline winner {family}")
        row = derived[family]
        if (
            require_json_int(row["winner"], f"verdict baseline winner {family}") != winner
            or row["hyperparameters"] != list(BASELINE_CANDIDATES[winner])
            or set(row["seeds"]) != {str(seed) for seed in VERDICT_SEEDS}
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"verdict baseline selection {family}")
        for seed in VERDICT_SEEDS:
            batch = make_batch(splits["VERDICT"], noise_by_seed[seed]["VERDICT"])
            seed_row = row["seeds"][str(seed)]
            seed_row["metrics"] = derive_baseline_score(
                seed_row["metrics"], seed_row["action_record"], seed_row["scoring"], batch, registry
            )
    return derived


def validate_scientific_call_receipts(
    artifact: Mapping[str, Any],
    expected_manifest: Sequence[Mapping[str, Any]],
    registry: Mapping[str, Mapping[str, Any]],
) -> None:
    mode = artifact["mode"]
    receipts = artifact["ledger"]["call_receipts"]
    consumed_raw = artifact["ledger"]["manifest_cursor"]["consumed"]
    if not isinstance(consumed_raw, int) or isinstance(consumed_raw, bool):
        raise RigInvalid("RIG-INVALID-SETTLE", "manifest cursor integer type")
    consumed = consumed_raw
    selected_j = artifact["ledger"]["manifest_cursor"]["selected_j"]
    start = 0 if mode == "calibrate" else sum(
        EXPECTED_MANIFEST_COUNTS[row] for row in SETTLE_ROWS if row < "S40"
    )
    if len(receipts) != consumed - start:
        raise RigInvalid("RIG-INVALID-SETTLE", "scientific cursor/receipt count")
    symbolic_consumed = any(row["candidate"] == "j*" for row in expected_manifest[start:consumed])
    if symbolic_consumed and (not isinstance(selected_j, int) or selected_j not in range(12)):
        raise RigInvalid("RIG-INVALID-SETTLE", "missing selected j* binding")
    if mode == "calibrate" and artifact["token"] == "CALIBRATION-PASS" and consumed != start_index_for_verdict():
        raise RigInvalid("RIG-INVALID-SETTLE", "calibration manifest prefix incomplete")
    if mode == "verdict" and consumed != len(expected_manifest):
        raise RigInvalid("RIG-INVALID-SETTLE", "verdict manifest incomplete")
    splits, _ = data_census()
    noise_cache: dict[int, Mapping[str, np.ndarray]] = {}
    last_free_theta: dict[bytes, np.ndarray] = {}
    failure_ordinals: list[int] = []
    for offset, receipt in enumerate(receipts):
        ordinal = start + offset
        expected = copy.deepcopy(expected_manifest[ordinal])
        if expected["candidate"] == "j*" and selected_j is not None:
            expected["candidate"] = selected_j
        if canonical_json_bytes(receipt["identity"]) != canonical_json_bytes(expected):
            raise RigInvalid("RIG-INVALID-SETTLE", f"call identity {ordinal}")
        refs = receipt.get("raw_arrays", {})
        if set(refs) != {"energies", "endpoint_norms", "theta", "theta_start", "P", "J"}:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"call raw arrays {ordinal}")
        energies = assert_registered_raw(refs["energies"], registry)
        endpoint_norms = assert_registered_raw(refs["endpoint_norms"], registry)
        theta = assert_registered_raw(refs["theta"], registry)
        theta_start = assert_registered_raw(refs["theta_start"], registry)
        p_matrix = assert_registered_raw(refs["P"], registry)
        j_matrix = assert_registered_raw(refs["J"], registry)
        if p_matrix.shape != (12, 48) or j_matrix.shape != (2, 8):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"call parameter shapes {ordinal}")
        params = PhysicsParams(p_matrix, j_matrix)
        candidate = int(expected["candidate"])
        expected_K, expected_depth, expected_beta, _ = PHYSICS_CANDIDATES[candidate]
        sign = expected["nudge_sign"]
        literal_zero = str(expected.get("checkpoint") or "") == "literal-zero-EP"
        expected_nudge = (
            float(expected_beta) if sign == "+" and not literal_zero
            else -float(expected_beta) if sign == "-" and not literal_zero
            else 0.0
        )
        seed = int(expected["model_seed"])
        if seed not in noise_cache:
            noise_cache[seed] = pair_noise(seed, splits)[0]
        split_name = str(expected["split"])
        labels = None
        if expected["parent"] == "LABEL-SHUFFLE" and split_name == "TRAIN":
            labels = label_shuffle(seed, splits["TRAIN"])[0]
        batch = make_batch(splits[split_name], noise_cache[seed][split_name], labels=labels)
        intervention_name = expected.get("intervention")
        if intervention_name == "WORLD-CUT":
            intervention = Intervention(world_cut=True)
        elif intervention_name == "EAR-BODY-CUT":
            intervention = Intervention(ear_body_cut=True)
        elif intervention_name == "MOUTH-CUT":
            intervention = Intervention(mouth_cut=True)
        elif isinstance(intervention_name, str) and intervention_name.startswith("REWIRED"):
            if intervention_name == "REWIRED-WINNER":
                stream = require_json_int(
                    artifact["payload"]["selection"]["transforms"]["rewires"][expected["parent"]],
                    f"rewire winner {expected['parent']}",
                )
            else:
                stream = int(intervention_name.rsplit("-", 1)[1])
            rewire = rewire_table(seed, str(expected["parent"]), stream, split_name)[0]
            intervention = Intervention(rewire=rewire)
        elif isinstance(intervention_name, str) and intervention_name.startswith("SCRAMBLED"):
            intervention = Intervention(scrambled=True)
        else:
            intervention = Intervention()
        expected_start_base = initialize_physics(seed)[0]
        body_only = intervention.mouth_cut
        group_identity = {
            key: value for key, value in expected.items()
            if key not in ("nudge_sign", "call_ordinal")
        }
        group_key = canonical_json_bytes(group_identity)
        if sign in ("+", "-"):
            if group_key not in last_free_theta:
                raise RigInvalid("RIG-INVALID-SETTLE", f"nudge lacks free predecessor {ordinal}")
            expected_start = last_free_theta[group_key]
        else:
            expected_start = expand_theta0(expected_start_base, batch.size, body_only=body_only)
            last_free_theta[group_key] = theta
        expected_batch_hashes = {
            "x": array_sha256(batch.x, "<f8"),
            "noise": array_sha256(batch.noise, "<f8"),
            "layout": array_sha256(batch.layout, "<i8"),
            "label": array_sha256(batch.label, "<i8"),
            "target": array_sha256(batch.target, "<i8"),
            "pair_rank": array_sha256(batch.pair_rank, "<i8"),
        }
        initial_energy = energy(theta_start, params, batch, expected_K, intervention, expected_nudge)
        terminal_energy = energy(theta, params, batch, expected_K, intervention, expected_nudge)
        terminal_gradient = grad_theta(theta, params, batch, expected_K, intervention, expected_nudge)
        terminal_norms = array_le(np.max(np.abs(terminal_gradient), axis=1), "<f8")
        if (
            receipt["intervention"] != intervention.name()
            or require_json_number(receipt["K"], "settle K") != float(expected_K)
            or int(receipt["depth"]) != int(expected_depth)
            or require_json_number(receipt["nudge_lambda"], "settle nudge") != expected_nudge
            or receipt["energy_shape"] != list(energies.shape)
            or receipt["energy_sha256"] != array_sha256(energies, "<f8")
            or require_json_number(receipt["energy_min"], "settle energy_min") != float(np.min(energies))
            or require_json_number(receipt["energy_max"], "settle energy_max") != float(np.max(energies))
            or receipt["endpoint_norm_shape"] != list(endpoint_norms.shape)
            or receipt["endpoint_norm_sha256"] != array_sha256(endpoint_norms, "<f8")
            or receipt["theta_sha256"] != array_sha256(theta, "<f8")
            or receipt["theta_start_sha256"] != array_sha256(theta_start, "<f8")
            or receipt["parameter_hashes"] != params.hashes()
            or receipt["batch_hashes"] != expected_batch_hashes
            or not np.array_equal(theta_start, expected_start)
            or not np.array_equal(energies[:, 0], initial_energy)
            or not np.array_equal(energies[:, -1], terminal_energy)
            or not np.array_equal(endpoint_norms, terminal_norms)
            or energies.shape != (theta.shape[0], int(receipt["depth"]) + 1)
            or endpoint_norms.shape != (theta.shape[0],)
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"call raw derivation {ordinal}")
        expected_failure: dict[str, Any] | None = None
        for step in range(energies.shape[1] - 1):
            bad = np.flatnonzero(energies[:, step + 1] > energies[:, step] + SETTLE_ENERGY_TOL)
            if len(bad):
                expected_failure = {"kind": "energy-ascent", "episode": int(bad[0]), "step": step}
                break
        summaries = None
        if expected["split"] == "SELECT":
            ordered = np.sort(endpoint_norms.copy(), kind="stable")
            summaries = {
                "median": float(np.float64(ordered[127] + ordered[128]) / np.float64(2.0)),
                "p99": float(ordered[253]),
            }
            if (
                expected_failure is None
                and (summaries["median"] > SELECT_MEDIAN_MAX or summaries["p99"] > SELECT_P99_MAX)
            ):
                expected_failure = {"kind": "endpoint-bound", **summaries}
        if receipt["endpoint_summaries"] != summaries or receipt["first_failure"] != expected_failure:
            raise RigInvalid("RIG-INVALID-SETTLE", f"call failure/summary derivation {ordinal}")
        expected_tape = bool(
            expected["row"] in ("S02", "S10")
            or "BPTT" in str(expected.get("checkpoint") or "")
        )
        if expected_tape != ("tape_shape" in receipt and "tape_sha256" in receipt):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"BPTT tape receipt {ordinal}")
        if expected_failure is not None:
            failure_ordinals.append(ordinal)
    if len(failure_ordinals) > 1 or (failure_ordinals and failure_ordinals[0] != start + len(receipts) - 1):
        raise RigInvalid("RIG-INVALID-SETTLE", "first failing call was not terminal")
    if artifact["status"] == "complete" and failure_ordinals:
        raise RigInvalid("RIG-INVALID-SETTLE", "complete artifact contains failing call")


def start_index_for_verdict() -> int:
    return sum(EXPECTED_MANIFEST_COUNTS[row] for row in SETTLE_ROWS if row < "S40")


def validate_artifact_object(artifact: Mapping[str, Any]) -> None:
    jsonschema.Draft202012Validator(load_schema(), format_checker=jsonschema.FormatChecker()).validate(artifact)
    if artifact["provenance"]["packet"] != PACKET_ID:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "artifact packet")
    commit = artifact["provenance"]["repo_commit"]
    if artifact["provenance"]["dirty"]:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "artifact reports dirty source")
    for name, row in artifact["provenance"]["blobs"].items():
        committed = git_file_bytes(commit, row["path"])
        if len(committed) != require_json_int(row["bytes"], f"provenance blob bytes {name}") or sha256_bytes(committed) != row["sha256"]:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"artifact blob bytes {name}")
        committed_blob = run_git("rev-parse", f"{commit}:{row['path']}")
        if committed_blob != row["git_blob"]:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"artifact Git blob {name}")
    for name in ("prereg", "fixture"):
        expected_sha = PREREG_SHA256 if name == "prereg" else FIXTURE_SHA256
        expected_bytes = PREREG_BYTES if name == "prereg" else FIXTURE_BYTES
        row = artifact["provenance"]["blobs"][name]
        if row["sha256"] != expected_sha or row["bytes"] != expected_bytes:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"artifact {name}")
    mode = artifact["mode"]
    expected_manifest, expected_manifest_receipt = build_settle_manifest()
    manifest = artifact["ledger"]["settle_manifest"]["entries"]
    manifest_receipt = artifact["ledger"]["settle_manifest"]["receipt"]
    validate_settle_manifest(manifest, manifest_receipt)
    if (
        canonical_json_bytes(manifest) != canonical_json_bytes(expected_manifest)
        or canonical_json_bytes(manifest_receipt) != canonical_json_bytes(expected_manifest_receipt)
    ):
        raise RigInvalid("RIG-INVALID-SETTLE", "artifact manifest regeneration")
    if mode == "smoke":
        if artifact["ledger"]["manifest_cursor"] != {"consumed": 0, "selected_j": None}:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke cursor")
        registry: dict[str, Mapping[str, Any]] = {}
    else:
        review = artifact["provenance"].get("built_rig_review")
        if not isinstance(review, Mapping):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "scientific artifact lacks built review")
        candidate = str(review["candidate_commit"])
        for name in ("rig", "schema", "requirements", "config", "adjudicator"):
            reviewed = review["artifacts"][name]
            current = artifact["provenance"]["blobs"][name]
            committed = git_file_bytes(candidate, reviewed["path"])
            reviewed_bytes = require_json_int(reviewed["bytes"], f"reviewed blob bytes {name}")
            if (
                reviewed["path"] != current["path"]
                or reviewed["sha256"] != current["sha256"]
                or reviewed_bytes != current["bytes"]
                or sha256_bytes(committed) != reviewed["sha256"]
                or len(committed) != reviewed_bytes
            ):
                raise RigInvalid("RIG-INVALID-PROVENANCE", f"reviewed artifact binding {name}")
        registry = raw_array_registry(artifact)
        if sum(require_json_int(row["bytes"], "raw ledger bytes") for row in registry.values()) > RAW_ARTIFACT_MAX_BYTES:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "raw artifact exceeds 4 GiB covenant")
        validate_scientific_call_receipts(artifact, expected_manifest, registry)
        validate_raw_reference_closure(artifact, registry)
        accounting_registry = checkpoint_accounting_registry(artifact, registry)
        validate_checkpoint_accounting(artifact, accounting_registry)
    if mode == "smoke":
        validate_checkpoint_accounting(artifact, {})
        if artifact["scientific"] or artifact["status"] != "machinery_only" or artifact["token"] != "SMOKE-MACHINERY-PASS":
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke scope")
        traces = artifact["payload"]["self_tests"]["mutation_traces"]
        if len(traces) != 132 or [row["id"] for row in traces] != [f"M{i:03d}" for i in range(1, 133)]:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke mutation traces")
        if artifact["payload"]["tokens"] != {"composite": None, "ear": None, "mouth": None, "separation": None}:
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke tokens")
        if not all(artifact["checks"].values()):
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke checks")
        fixtures = load_canonical_json(FIXTURE_PATH)
        expected_g0a = production_g0a((MUTATION_SEED,))
        if canonical_json_bytes(expected_g0a) != canonical_json_bytes(artifact["payload"]["g0a"]):
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke G0A regeneration")
        expected_mutations = run_mutation_battery(fixtures)
        if canonical_json_bytes(expected_mutations) != canonical_json_bytes(traces):
            raise RigInvalid("RIG-INVALID-G3-SELFTEST", "smoke mutation regeneration")
        validate_boundary_fixtures(fixtures)
        validate_gradient_vector_fixtures(fixtures)
        validate_router_fixtures(fixtures)
    elif mode == "calibrate":
        required = {"selection", "g0a", "gb", "g0b", "g1", "g2", "g3", "tokens"}
        if not required <= set(artifact["payload"]):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration payload")
        if artifact["payload"]["tokens"] != {
            "ear": None, "separation": None, "mouth": None, "composite": None
        }:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration cannot carry verdict tokens")
        if artifact["token"] == "CALIBRATION-PASS":
            if artifact["status"] != "complete" or not all(value is True for value in artifact["gates"].values()):
                raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration PASS gate mismatch")
            if not isinstance(artifact["payload"]["selection"].get("physics_j"), int):
                raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration physics selection")
            if len(artifact["payload"]["g3"]["mutation_traces"]) != 132:
                raise RigInvalid("RIG-INVALID-G3-SELFTEST", "calibration mutation battery")
            expected_g0a = production_g0a((*CALIBRATION_SEEDS, *VERDICT_SEEDS))
            if canonical_json_bytes(without_raw_references(artifact["payload"]["g0a"])) != canonical_json_bytes(
                without_raw_references(expected_g0a)
            ):
                raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "calibration G0A regeneration")
            fixtures = load_canonical_json(FIXTURE_PATH)
            expected_mutations = run_mutation_battery(fixtures)
            if canonical_json_bytes(expected_mutations) != canonical_json_bytes(
                artifact["payload"]["g3"]["mutation_traces"]
            ):
                raise RigInvalid("RIG-INVALID-G3-SELFTEST", "calibration mutation regeneration")
            splits, _ = data_census()
            noise_by_seed = {
                seed: pair_noise(seed, splits)[0]
                for seed in (*CALIBRATION_SEEDS, *VERDICT_SEEDS)
            }
            baseline_winners, baseline_report = derive_baseline_calibration(
                artifact["payload"]["selection"]["baseline_report"],
                splits,
                noise_by_seed,
                registry,
            )
            if artifact["payload"]["selection"]["baselines"] != baseline_winners:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "baseline winner map")
            g0b_pass, g0b = g0b_from_baselines(baseline_report)
            if not g0b_pass or canonical_json_bytes(g0b) != canonical_json_bytes(artifact["payload"]["g0b"]):
                raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "G0B recomputation")
            selected_j, g1_selection = derive_g1_selection(
                artifact["payload"]["g1"], splits, noise_by_seed, artifact["ledger"]["call_receipts"], registry
            )
            if require_json_int(
                artifact["payload"]["selection"]["physics_j"], "calibration physics_j"
            ) != selected_j:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "physics winner map")
            selected_rows = g1_selection["per_candidate"][str(selected_j)]["per_seed"]
            informativeness = {
                "mean_action": float(float64_left_mean([row["A"] for row in selected_rows])),
                "min_action": min(row["A"] for row in selected_rows),
                "mean_flip": float(float64_left_mean([row["F"] for row in selected_rows])),
            }
            if informativeness != artifact["payload"]["g1"]["informativeness"]:
                raise RigInvalid("VEHICLE-INFEASIBLE-SAME-PHYSICS-BPTT", "G1 informativeness drift")
            raw_g1, raw_g2r, raw_g2n = validate_g1_g2_raw(
                artifact["payload"]["g1"],
                artifact["payload"]["g2"],
                artifact["ledger"]["call_receipts"],
                registry,
            )
            learned = bool(
                informativeness["mean_action"] >= G1_MEAN_ACTION
                and informativeness["min_action"] >= G1_MIN_ACTION
                and informativeness["mean_flip"] >= G1_MEAN_FLIP
            )
            if not (raw_g1 and learned and raw_g2r and raw_g2n):
                raise RigInvalid("RIG-INVALID-SCHEDULER", "G1/G2 raw gate mismatch")
            physical = derive_physical_report(
                artifact["payload"]["physical_calibration"]["scoring"],
                CALIBRATION_SEEDS,
                "SELECT",
                splits,
                noise_by_seed,
                artifact["ledger"]["call_receipts"],
                registry,
                calibration=True,
            )
            transforms = derive_transform_selection(physical)
            if canonical_json_bytes(transforms) != canonical_json_bytes(
                artifact["payload"]["selection"]["transforms"]
            ):
                raise RigInvalid("RIG-INVALID-PROVENANCE", "transform winner table")
        budget = artifact["payload"].get("gb")
        if budget and "measured_max_ns" in budget:
            validate_budget_report(budget)
        if artifact["status"] == "invalid":
            failure = artifact["payload"].get("failure")
            if (
                not artifact["token"].startswith("RIG-INVALID-")
                or not isinstance(failure, Mapping)
                or failure.get("token") != artifact["token"]
            ):
                raise RigInvalid("RIG-INVALID-PROVENANCE", "invalid calibration failure receipt")
        elif artifact["token"] != "CALIBRATION-PASS":
            # Ordinary feasibility stops are routed by the first non-true
            # scientific gate.  Instrument faults preserve their own named
            # RIG token above and do not pretend an unfinished gate completed.
            expected_gate_token = gate_token([artifact["gates"][name] is True for name in GATE_NAMES])
            if artifact["token"] != expected_gate_token:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration first-failure token")
    elif mode == "verdict":
        if artifact["status"] == "invalid":
            failure = artifact["payload"]["failure"]
            if (
                artifact["scientific"]
                or not str(artifact["token"]).startswith("RIG-INVALID-")
                or failure["token"] != artifact["token"]
                or artifact["payload"]["tokens"]
                != {"ear": None, "separation": None, "mouth": None, "composite": None}
                or artifact["checks"].get("no_scientific_token") is not True
            ):
                raise RigInvalid("RIG-INVALID-PROVENANCE", "invalid verdict artifact semantics")
            false_gates = [name for name in GATE_NAMES if artifact["gates"].get(name) is False]
            if len(false_gates) != 1 or GATE_TOKENS[false_gates[0]] != artifact["token"]:
                raise RigInvalid("RIG-INVALID-PROVENANCE", "invalid verdict first-failure gate")
            if failure.get("receipt") is not None:
                bind_nested_call_receipt(failure["receipt"], artifact["ledger"]["call_receipts"])
            return
        if not all(artifact["gates"].get(name) is True for name in GATE_NAMES):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict gates are not all true")
        tokens = artifact["payload"]["tokens"]
        if set(tokens) != {"ear", "separation", "mouth", "composite"}:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict tokens")
        if not str(tokens["ear"]).startswith("EAR-2-"):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "EAR token")
        if not str(tokens["separation"]).startswith("SEPARATION-2-"):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "SEPARATION token")
        if not str(tokens["mouth"]).startswith("MOUTH-3-"):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "MOUTH token")
        if tokens["composite"] != artifact["token"]:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "composite token")
        selection = artifact["payload"]["selection"]
        calibration_record = artifact["provenance"]["built_rig_review"].get("calibration")
        if not isinstance(calibration_record, Mapping) or not CALIBRATION_PATH.is_file():
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict calibration binding")
        if (
            calibration_record.get("sha256") != sha256_file(CALIBRATION_PATH)
            or calibration_record.get("bytes") != CALIBRATION_PATH.stat().st_size
            or calibration_record.get("git_blob") != git_blob(CALIBRATION_PATH)
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict calibration drift")
        calibration = validate_artifact_file(CALIBRATION_PATH)
        if calibration["token"] != "CALIBRATION-PASS":
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict calibration token")
        if canonical_json_bytes(selection) != canonical_json_bytes(calibration["payload"]["selection"]):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict selection differs from calibration")
        for key in ("g0a", "gb", "g0b", "g1", "g2", "g3"):
            if canonical_json_bytes(artifact["payload"][key]) != canonical_json_bytes(calibration["payload"][key]):
                raise RigInvalid("RIG-INVALID-PROVENANCE", f"verdict copied calibration field {key}")
        splits, _ = data_census()
        noise_by_seed = {seed: pair_noise(seed, splits)[0] for seed in VERDICT_SEEDS}
        physical = derive_physical_report(
            artifact["payload"]["physical_verdict"],
            VERDICT_SEEDS,
            "VERDICT",
            splits,
            noise_by_seed,
            artifact["ledger"]["call_receipts"],
            registry,
            calibration=False,
        )
        transform_selection = selection["transforms"]
        scramble_winner = require_json_int(transform_selection["scramble"], "scramble winner")
        if set(physical["scrambled"]) != {str(scramble_winner)}:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict scramble winner arm")
        for parent in EAR_PARENTS:
            rewire_winner = require_json_int(
                transform_selection["rewires"][parent], f"rewire winner {parent}"
            )
            if set(physical["rewired"][parent]) != {str(rewire_winner)}:
                raise RigInvalid("RIG-INVALID-PROVENANCE", f"verdict rewire winner arm {parent}")
        baselines = derive_baseline_verdict(
            artifact["payload"]["baseline_verdict"],
            selection["baselines"],
            splits,
            noise_by_seed,
            registry,
        )
        recomputed = adjudicate_verdict_metrics(
            physical,
            baselines,
            scramble_winner,
            selection["transforms"]["rewires"],
            True,
        )
        if canonical_json_bytes(recomputed) != canonical_json_bytes(artifact["payload"]["adjudication"]):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict adjudication recomputation")
    else:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"artifact mode {mode}")


def validate_artifact_file(path: Path) -> dict[str, Any]:
    artifact = load_canonical_json(path)
    validate_artifact_object(artifact)
    return artifact


def run_smoke(command: Sequence[str]) -> dict[str, Any]:
    started_at = utc_now()
    start_ns = time.perf_counter_ns()
    runtime = validate_runtime(strict_blobs=True)
    fixtures = load_canonical_json(FIXTURE_PATH)
    manifest, manifest_receipt = build_settle_manifest()
    validate_settle_manifest(manifest, manifest_receipt)
    g0a = production_g0a((MUTATION_SEED,))
    boundary_traces = validate_boundary_fixtures(fixtures)
    gradient_fixtures = validate_gradient_vector_fixtures(fixtures)
    routers = validate_router_fixtures(fixtures)
    mutations = run_mutation_battery(fixtures)
    reverse = machinery_reverse_test()
    baselines = machinery_baseline_test()
    one_ns = {name: 1 for name in UNIT_NAMES}
    budget = compute_budget(one_ns)
    if not budget["calibration"]["within_budget"] or not budget["verdict"]["within_budget"]:
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "integer ledger self-test")
    with tempfile.TemporaryDirectory(prefix="semantic-ear-mouth-smoke-io-") as directory:
        io_scalar = durable_io_unit(Path(directory), "exact")
    if io_scalar != float(IO_BYTES):
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "durable IO smoke")
    checks = {
        "runtime_exact": True,
        "canonical_fixture": True,
        "g0a_structural": True,
        "settle_manifest": True,
        "dynamics_energy": True,
        "handwritten_reverse": True,
        "centered_ep_and_zero": True,
        "analytic_baselines": True,
        "boundary_fixtures_30": True,
        "metric_recipes_19": True,
        "router_fixtures": True,
        "mutation_handlers_132": True,
        "budget_integer_ledger": True,
        "durable_io_16mib": True,
    }
    end_ns = time.perf_counter_ns()
    finished_at = utc_now()
    artifact = {
        "schema_version": SCHEMA_VERSION,
        "mode": "smoke",
        "scientific": False,
        "status": "machinery_only",
        "token": "SMOKE-MACHINERY-PASS",
        "provenance": collect_provenance(started_at, finished_at, end_ns - start_ns, runtime, command),
        "checks": checks,
        "gates": {name: None for name in GATE_NAMES},
        "ledger": {
            "settle_manifest": {"entries": manifest, "receipt": manifest_receipt},
            "manifest_cursor": {"consumed": 0, "selected_j": None},
            "budget": budget,
            # Machinery receipts live in payload.dynamics_and_reverse.  The
            # ledger is reserved for identities in the frozen S00-S43 manifest.
            "call_receipts": [],
            "raw_arrays": [],
            "checkpoint_metadata": [],
        },
        "payload": {
            "tokens": {"ear": None, "separation": None, "mouth": None, "composite": None},
            "g0a": g0a,
            "dynamics_and_reverse": reverse,
            "baselines": baselines,
            "self_tests": {
                "boundary_traces": boundary_traces,
                "gradient_vector_fixtures": gradient_fixtures,
                "routers": routers,
                "mutation_traces": mutations,
                "checkpoint_fixed_point_uniqueness": validate_checkpoint_fixed_point_uniqueness_probe(),
            },
            "scope": (
                "Machinery-only; no calibration/verdict seed optimization, gate result, scientific token, "
                "language claim, or Living Mind capability claim."
            ),
        },
    }
    finalize_checkpoint_accounting(artifact)
    validate_artifact_object(artifact)
    return artifact


# ---------------------------------------------------------------------------
# Fail-closed lifecycle guard and GB microbenchmark
# ---------------------------------------------------------------------------


def verify_lifecycle(mode: str, actor: str) -> dict[str, Any]:
    if mode not in ("calibrate", "verdict"):
        raise ValueError(mode)
    validate_runtime(strict_blobs=True)
    state = build_validation_state()
    predicates, first_false, token = validate_contract(state)
    if not all(predicates):
        raise RigInvalid(token, f"production validation bundle failed at {first_false}")
    packet = json.loads(PACKET_PATH.read_text(encoding="utf-8"))
    roles = packet["roles"]
    if actor != roles["executor"] or actor in {
        roles["author"],
        roles["builder"],
        roles["referee"],
        roles["built_rig_referee"],
        roles["adjudicator"],
    }:
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"actor {actor!r} is not the distinct executor")
    if packet["stage"] != "running":
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"packet stage {packet['stage']!r} != running")
    ready_rows = [
        row for row in packet["history"]
        if row["stage"] == "ready_to_fire" and row["actor"] == roles["built_rig_referee"]
    ]
    if len(ready_rows) != 1:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "missing built-rig ready_to_fire transition")
    ready_row = ready_rows[0]
    ready_event_path = REPO_ROOT / "program/events" / f"{ready_row['event_id']}.json"
    ready_event = load_canonical_json(ready_event_path)
    if (
        ready_event.get("id") != ready_row["event_id"]
        or ready_event.get("actor") != roles["built_rig_referee"]
        or ready_event.get("kind") != "transition"
        or ready_event.get("payload", {}).get("to") != "ready_to_fire"
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "ready_to_fire event drift")
    built_paths = {
        path.relative_to(REPO_ROOT).as_posix(): name
        for name, path in FROZEN_BLOB_PATHS.items()
        if name not in ("prereg", "fixture")
    }
    reviewed: dict[str, Any] = {}
    commits: set[str] = set()
    for artifact in packet["artifacts"]:
        path = artifact.get("path")
        if path not in built_paths:
            continue
        if artifact.get("gate_role") != "built_candidate" or artifact.get("status") not in ("verified", "frozen"):
            continue
        local = REPO_ROOT / path
        if artifact.get("sha256") != sha256_file(local) or artifact.get("bytes") != local.stat().st_size:
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"reviewed built blob drift: {path}")
        if not artifact.get("receipt_event_id") or not artifact.get("commit"):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"unreceipted built blob: {path}")
        committed = git_file_bytes(artifact["commit"], path)
        if (
            len(committed) != artifact["bytes"]
            or sha256_bytes(committed) != artifact["sha256"]
            or git_blob(local, artifact["commit"]) != run_git("hash-object", str(local))
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"reviewed commit blob drift: {path}")
        receipt_path = REPO_ROOT / "program/events" / f"{artifact['receipt_event_id']}.json"
        receipt = load_canonical_json(receipt_path)
        receipt_payload = receipt.get("payload", {})
        if (
            receipt.get("id") != artifact["receipt_event_id"]
            or receipt.get("kind") != "artifact"
            or receipt.get("packet") != PACKET_ID
            or receipt.get("commit") != artifact["commit"]
            or receipt_payload.get("path") != path
            or receipt_payload.get("sha256") != artifact["sha256"]
            or receipt_payload.get("bytes") != artifact["bytes"]
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", f"built artifact event drift: {path}")
        commits.add(artifact["commit"])
        reviewed[built_paths[path]] = artifact
    if set(reviewed) != {"rig", "schema", "requirements", "config", "adjudicator"} or len(commits) != 1:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "built blobs lack one-commit reviewed closure")
    candidate_commit = next(iter(commits))
    run_git("merge-base", "--is-ancestor", candidate_commit, "HEAD")
    evidence_id = ready_event.get("payload", {}).get("evidence_event_id")
    evidence_path = REPO_ROOT / "program/events" / f"{evidence_id}.json"
    evidence = load_canonical_json(evidence_path)
    receipt_ids = sorted(row["receipt_event_id"] for row in reviewed.values())
    if (
        evidence.get("id") != evidence_id
        or evidence.get("kind") != "referee"
        or evidence.get("actor") != roles["built_rig_referee"]
        or evidence.get("payload", {}).get("verdict") != "PASS"
        or sorted(evidence.get("payload", {}).get("artifact_receipt_ids", [])) != receipt_ids
    ):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "built-rig referee evidence drift")
    review = {
        "actor": roles["built_rig_referee"],
        "candidate_commit": candidate_commit,
        "ready_to_fire_event_id": ready_row["event_id"],
        "referee_event_id": evidence_id,
        "artifact_receipt_ids": receipt_ids,
        "artifacts": reviewed,
    }
    if mode == "verdict":
        if not CALIBRATION_PATH.is_file() or git_blob(CALIBRATION_PATH) is None:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration artifact not tracked")
        calibration = validate_artifact_file(CALIBRATION_PATH)
        if calibration["mode"] != "calibrate" or calibration["token"] != "CALIBRATION-PASS":
            raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration did not authorize verdict")
        calibration_rel = CALIBRATION_PATH.relative_to(REPO_ROOT).as_posix()
        calibration_rows = [
            row for row in packet["artifacts"]
            if row.get("path") == calibration_rel and row.get("status") == "verified"
        ]
        if len(calibration_rows) != 1:
            raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration receipt missing/drifted")
        calibration_row = calibration_rows[0]
        calibration_bytes = CALIBRATION_PATH.read_bytes()
        calibration_commit = str(calibration_row.get("commit", ""))
        receipt_id = str(calibration_row.get("receipt_event_id", ""))
        receipt_path = REPO_ROOT / "program/events" / f"{receipt_id}.json"
        receipt = load_canonical_json(receipt_path)
        receipt_payload = receipt.get("payload", {})
        event_core = {
            key: value for key, value in receipt.items()
            if key not in {"id", "content_sha256", "_path"}
        }
        event_digest = sha256_bytes(
            (json.dumps(event_core, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
        )
        if (
            len(calibration_bytes) != calibration_row.get("bytes")
            or sha256_bytes(calibration_bytes) != calibration_row.get("sha256")
            or git_file_bytes(calibration_commit, calibration_rel) != calibration_bytes
            or git_blob(CALIBRATION_PATH, calibration_commit) is None
            or receipt.get("id") != receipt_id
            or receipt.get("content_sha256") != event_digest
            or not receipt_id.endswith(event_digest[:12])
            or receipt.get("kind") != "artifact"
            or receipt.get("packet") != PACKET_ID
            or receipt.get("actor") != roles["executor"]
            or receipt.get("commit") != calibration_commit
            or receipt_payload.get("path") != calibration_rel
            or receipt_payload.get("sha256") != calibration_row.get("sha256")
            or receipt_payload.get("bytes") != calibration_row.get("bytes")
            or receipt_payload.get("role") != "executor"
            or not receipt_payload.get("session")
        ):
            raise RigInvalid("RIG-INVALID-PROVENANCE", "calibration artifact event drift")
        review["calibration"] = {
            "sha256": sha256_file(CALIBRATION_PATH),
            "bytes": CALIBRATION_PATH.stat().st_size,
            "git_blob": git_blob(CALIBRATION_PATH),
        }
    return review


def _finite_scalar(output: Any) -> float:
    if isinstance(output, DurableIOResult):
        value = float(output.scalar)
    elif isinstance(output, PhysicsParams):
        value = float(output.J.reshape(-1)[-1])
    elif isinstance(output, BaselineModel):
        key = sorted(output.params)[-1]
        value = float(output.params[key].reshape(-1)[-1])
    elif isinstance(output, np.ndarray):
        value = float(output.reshape(-1)[-1])
    else:
        value = float(output)
    if not math.isfinite(value):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "unit scalar")
    return value


def measure_cloned_unit(
    setup: Callable[[int], Any], operation: Callable[[Any], Any]
) -> tuple[int, list[int], dict[str, Any]]:
    policy = production_policy("GB")
    if (
        policy["warmups"] != 1
        or policy["repetitions"] != 3
        or policy["reduction"] != "max"
        or not policy["scalar_materialization"]
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-BUDGET", "timing process")
    warm_input = setup(0)
    try:
        warm_output = operation(warm_input)
        warm_scalar = _finite_scalar(warm_output)
    finally:
        flush_deferred_settle_writes()
    timings: list[int] = []
    measured_scalars: list[float] = []
    io_evidence: list[dict[str, Any]] = []
    if isinstance(warm_output, DurableIOResult):
        io_evidence.append(warm_output.evidence)
    for repetition in range(1, 4):
        inputs = setup(repetition)
        start = time.perf_counter_ns()
        try:
            output = operation(inputs)
            scalar = _finite_scalar(output)
            end = time.perf_counter_ns()
        finally:
            # Durable scientific receipts happen after the frozen unit end.
            flush_deferred_settle_writes()
        timings.append(int(end - start))
        measured_scalars.append(scalar)
        if isinstance(output, DurableIOResult):
            io_evidence.append(output.evidence)
    return max(timings), timings, {
        "warmup_count": 1,
        "measured_count": 3,
        "reduction": "max",
        "scalar_materialization": True,
        "warmup_scalar": warm_scalar,
        "measured_scalars": measured_scalars,
        "io_rituals": io_evidence,
    }


def baseline_one_epoch_unit(
    model: BaselineModel, batch: BatchInput, lr: float = 1e-4, weight_decay: float = 0.0
) -> BaselineModel:
    _, grads = baseline_loss_gradient(model, batch)
    weights = set(baseline_weight_keys(model.family))
    beta1, beta2, epsilon = np.float64(0.9), np.float64(0.999), np.float64(1e-8)
    for key in model.params:
        grad = grads[key] + (np.float64(weight_decay) * model.params[key] if key in weights else 0.0)
        moment = (np.float64(1.0) - beta1) * grad
        variance = (np.float64(1.0) - beta2) * grad * grad
        mhat = moment / (np.float64(1.0) - beta1)
        vhat = variance / (np.float64(1.0) - beta2)
        model.params[key] = array_le(model.params[key] - np.float64(lr) * mhat / (np.sqrt(vhat) + epsilon), "<f8")
    if model.family == "LINEAR-BYPASS":
        model.params["P"] = project_rows_unit(model.params["P"])
    return model


def run_gb() -> dict[str, Any]:
    splits, _ = data_census()
    noises, _ = pair_noise(4101, splits)
    train = make_batch(splits["TRAIN"], noises["TRAIN"])
    select = make_batch(splits["SELECT"], noises["SELECT"])
    theta0, p0, j0, _ = initialize_physics(4101)
    base_params = PhysicsParams(p0, j0)
    K, depth, beta, lr = PHYSICS_CANDIDATES[11]
    maxima: dict[str, int] = {}
    repetitions: dict[str, list[int]] = {}
    boundaries: dict[str, Any] = {}

    def record(name: str, setup: Callable[[int], Any], operation: Callable[[Any], Any]) -> None:
        with defer_artifact_io():
            maximum, rows, boundary = measure_cloned_unit(setup, operation)
        maxima[name] = maximum
        repetitions[name] = rows
        boundaries[name] = boundary

    def repetition_label(repetition: int) -> str:
        return "warmup" if repetition == 0 else f"measure-{repetition}"

    def ep_op(item: tuple[PhysicsParams, int]) -> PhysicsParams:
        params, repetition = item
        gradient, _ = ep_gradient(
            theta0,
            params,
            train,
            K,
            depth,
            beta,
            identity_base={"row": "S00", "mode": "calibration", "gate": "GB", "model_seed": 4101, "candidate": 11, "epoch": 0, "checkpoint": repetition_label(repetition), "split": "TRAIN"},
        )
        return update_physics(params, gradient, lr, train_ear=True, train_mouth=True)

    record("EP512", lambda repetition: (base_params.clone(), repetition), ep_op)

    def forward_select(item: tuple[PhysicsParams, int]) -> float:
        params, repetition = item
        metrics, _, _ = score_physics(
            theta0, params, select, K, depth,
            call_identity={"row": "S01", "mode": "calibration", "gate": "GB", "model_seed": 4101, "candidate": 11, "epoch": 0, "checkpoint": f"F256-{repetition_label(repetition)}", "split": "SELECT", "nudge_sign": "free"},
            require_select_endpoint=True,
        )
        return metrics["L"]

    record("F256", lambda repetition: (base_params.clone(), repetition), forward_select)

    def forward_train(item: tuple[PhysicsParams, int]) -> float:
        params, repetition = item
        metrics, _, _ = score_physics(
            theta0, params, train, K, depth,
            call_identity={"row": "S01", "mode": "calibration", "gate": "GB", "model_seed": 4101, "candidate": 11, "epoch": 0, "checkpoint": f"F512-{repetition_label(repetition)}", "split": "TRAIN", "nudge_sign": "free"},
        )
        return metrics["L"]

    record("F512", lambda repetition: (base_params.clone(), repetition), forward_train)

    def bptt_op(item: tuple[PhysicsParams, int]) -> PhysicsParams:
        params, repetition = item
        gradient, _ = bptt_gradient(
            theta0, params, train, K, depth,
            call_identity={"row": "S02", "mode": "calibration", "gate": "GB", "model_seed": 4101, "candidate": 11, "epoch": 0, "checkpoint": f"B512_raw-{repetition_label(repetition)}", "split": "TRAIN", "nudge_sign": "free"},
        )
        return update_physics(params, gradient, lr, train_ear=True, train_mouth=True)

    record("B512_raw", lambda repetition: (base_params.clone(), repetition), bptt_op)

    def fd_ear_op(item: tuple[PhysicsParams, int]) -> np.ndarray:
        params, repetition = item
        gradient = five_point_gradient(
            theta0, params, select, K, depth, ear_ids=(ear_coordinate_ids()[0],), require_select_endpoint=True,
            identity_base={"row": "S03", "mode": "calibration", "gate": "GB", "model_seed": 4101, "candidate": 11, "epoch": 0, "checkpoint": f"FD_E256-{repetition_label(repetition)}", "split": "SELECT"},
        )
        return gradient.P

    record("FD_E256", lambda repetition: (base_params.clone(), repetition), fd_ear_op)

    def fd_mouth_op(item: tuple[PhysicsParams, int]) -> np.ndarray:
        params, repetition = item
        gradient = five_point_gradient(
            theta0, params, select, K, depth, mouth_ids=(mouth_coordinate_ids()[0],), require_select_endpoint=True,
            identity_base={"row": "S03", "mode": "calibration", "gate": "GB", "model_seed": 4101, "candidate": 11, "epoch": 0, "checkpoint": f"FD_M256-{repetition_label(repetition)}", "split": "SELECT"},
        )
        return gradient.J

    record("FD_M256", lambda repetition: (base_params.clone(), repetition), fd_mouth_op)

    with tempfile.TemporaryDirectory(prefix="semantic-ear-mouth-gb-") as directory:
        counter = itertools.count()
        io_pattern = bytes(range(256))
        record(
            "IO",
            lambda repetition: f"io-{repetition}-{next(counter)}",
            lambda label: durable_io_unit(
                Path(directory), label, pattern=io_pattern, return_evidence=True
            ),
        )

    family_key = {"DIRECT": "DIRECT", "MLP": "MLP", "LINEAR-BYPASS": "LINEARBYPASS", "BILINEAR": "BILINEAR"}
    for family in BASELINE_FAMILIES:
        key = family_key[family]
        record(
            f"OPT_{key}",
            lambda _, f=family: initialize_baseline(f, 4101, 0)[0],
            lambda model: baseline_one_epoch_unit(model, train),
        )
        record(
            f"SCORE512_{key}",
            lambda _, f=family: baseline_one_epoch_unit(initialize_baseline(f, 4101, 0)[0], train),
            lambda model: score_baseline(model, train)[0]["L"],
        )
        record(
            f"SCORE_{key}",
            lambda _, f=family: initialize_baseline(f, 4101, 0)[0],
            lambda model: score_baseline(model, select)[0]["L"],
        )
    maxima = {name: maxima[name] for name in UNIT_NAMES}
    budget = compute_budget(maxima)
    budget["repetitions_ns"] = {name: repetitions[name] for name in UNIT_NAMES}
    budget["unit_boundaries"] = {name: boundaries[name] for name in UNIT_NAMES}
    return budget


def literal_zero_bptt(
    theta0: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    identity: Mapping[str, Any] | None = None,
    *,
    require_select_endpoint: bool = True,
) -> tuple[PhysicsParams, SettleResult]:
    result = settle(
        expand_theta0(theta0, batch.size),
        params,
        batch,
        K,
        depth,
        call_identity=identity,
        require_select_endpoint=require_select_endpoint,
        store_tape=True,
    )
    if result.tape is None:
        raise AssertionError("literal-zero BPTT tape missing")
    terminal = np.zeros((batch.size, N_TOTAL), dtype=np.float64)
    # Execute the complete handwritten reverse recurrence with the literal
    # zero objective seed.  Returning a manufactured zero vector would not
    # exercise the reverse substrate that G2N is meant to guard.
    gradient = bptt_gradient_from_tape(
        result.tape,
        params,
        batch,
        K,
        terminal_adjoint=terminal,
    )
    return gradient, result


def literal_zero_fd(
    theta0: np.ndarray,
    params: PhysicsParams,
    batch: BatchInput,
    K: float,
    depth: int,
    identity_base: Mapping[str, Any] | None = None,
) -> PhysicsParams:
    p_grad = np.zeros_like(params.P)
    j_grad = np.zeros_like(params.J)
    for block, ids in (
        ("ear", (ear_coordinate_ids()[0], ear_coordinate_ids()[-1])),
        ("mouth", (mouth_coordinate_ids()[0], mouth_coordinate_ids()[-1])),
    ):
        for coordinate in ids:
            values: list[np.float64] = []
            for coefficient in (-2, -1, 1, 2):
                trial = params.clone()
                if block == "ear":
                    trial.P[coordinate] += np.float64(coefficient) * np.float64(1e-4)
                else:
                    trial.J[coordinate] += np.float64(coefficient) * np.float64(1e-4)
                settle(
                    expand_theta0(theta0, batch.size),
                    trial,
                    batch,
                    K,
                    depth,
                    call_identity={
                        **dict(identity_base or {}),
                        "coordinate": [block, *coordinate],
                        "fd_coefficient": coefficient,
                        "nudge_sign": "free",
                    },
                    require_select_endpoint=True,
                )
                values.append(np.float64(0.0))
            derivative = (values[0] - 8.0 * values[1] + 8.0 * values[2] - values[3]) / np.float64(12e-4)
            if block == "ear":
                p_grad[coordinate] = derivative
            else:
                j_grad[coordinate] = derivative
    return PhysicsParams(array_le(p_grad, "<f8"), array_le(j_grad, "<f8"))


def mouth_cut_geometry(theta_body: np.ndarray, arrays: Mapping[str, np.ndarray]) -> tuple[float, dict[str, Any]]:
    if theta_body.shape != (256, N_BODY):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "mouth-cut geometry state")
    theta = theta_body[:, GEOMETRY_SITES]
    raw = array_le(np.concatenate((np.cos(theta), np.sin(theta)), axis=1), "<f8")
    norms = np.linalg.norm(raw, axis=1, keepdims=True)
    if np.any(norms <= 0.0):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "geometry norm")
    normalized = array_le(raw / norms, "<f8")
    gap, layouts = geometry_gap(normalized, arrays)
    return float(gap), {
        "theta_sha256": array_sha256(theta, "<f8"),
        "raw_sha256": array_sha256(raw, "<f8"),
        "normalized_sha256": array_sha256(normalized, "<f8"),
        "layout_gaps": [float(value) for value in layouts],
    }


def calibrate_baselines(
    splits: Mapping[str, SplitData], noise_by_seed: Mapping[int, Mapping[str, np.ndarray]]
) -> tuple[dict[str, int], dict[str, Any]]:
    winners: dict[str, int] = {}
    report: dict[str, Any] = {}
    for family in BASELINE_FAMILIES:
        score_table: dict[int, list[dict[str, float]]] = {candidate: [] for candidate in range(12)}
        candidate_hashes: dict[str, Any] = {}
        for candidate, (lr, weight_decay, u) in enumerate(BASELINE_CANDIDATES):
            candidate_hashes[str(candidate)] = {}
            for model_seed in CALIBRATION_SEEDS:
                train = make_batch(splits["TRAIN"], noise_by_seed[model_seed]["TRAIN"])
                select = make_batch(splits["SELECT"], noise_by_seed[model_seed]["SELECT"])
                initial, init_receipt = initialize_baseline(family, model_seed, u)
                trained, train_receipt = train_baseline(initial, train, lr, weight_decay, epochs=200)
                train_logits, _ = baseline_forward(trained, train)
                train_loss = cross_entropy_left_fold(train_logits, train.label)
                select_metrics, select_actions, score_receipt = score_baseline(trained, select)
                train_logits_raw = None
                if ACTIVE_ARRAY_STORE is not None:
                    train_logits_raw = ACTIVE_ARRAY_STORE.write(
                        f"baseline-{family}-candidate-{candidate}-seed-{model_seed}-train-logits",
                        train_logits,
                        "<f8",
                    )
                score_table[candidate].append(
                    {"A": select_metrics["A"], "F": select_metrics["F"], "L": float(train_loss)}
                )
                candidate_hashes[str(candidate)][str(model_seed)] = {
                    "initialization": init_receipt,
                    "training": train_receipt,
                    "train_logits_sha256": array_sha256(train_logits, "<f8"),
                    "train_logits_raw": train_logits_raw,
                    "train_loss": float(train_loss),
                    "score": score_receipt,
                    "select_metrics": select_metrics,
                    "select_action_record": _action_record(select_actions, select),
                }
        winner, selection = select_one(score_table)
        winners[family] = winner
        report[family] = {
            "winner": winner,
            "winner_hyperparameters": list(BASELINE_CANDIDATES[winner]),
            "selection": selection,
            "candidates": candidate_hashes,
        }
    return winners, report


def g0b_from_baselines(report: Mapping[str, Any]) -> tuple[bool, dict[str, Any]]:
    policy = production_policy("G0B")
    if not (
        policy["linear_action"]
        and policy["linear_target_flip"]
        and policy["linear_layout_flip"]
    ):
        raise RigInvalid("VEHICLE-INFEASIBLE-GENERATOR-OR-RULER", "G0B linear-null policy")
    checks: dict[str, Any] = {}
    passed = True
    for family in BASELINE_FAMILIES:
        winner = int(report[family]["winner"])
        per_seed = report[family]["selection"]["per_candidate"][str(winner)]["per_seed"]
        if family in ("DIRECT", "LINEAR-BYPASS"):
            family_checks = [
                G0B_LINEAR_LO <= row["A"] <= G0B_LINEAR_HI and row["F"] <= G0B_LINEAR_HI
                for row in per_seed
            ]
        else:
            family_checks = [
                row["A"] >= G0B_NONLINEAR_ACTION and row["F"] >= G0B_NONLINEAR_FLIP
                for row in per_seed
            ]
        # score_table carries F=min(T,Q); the per-seed candidate receipt carries
        # both literal flips and is checked below.
        if family in ("DIRECT", "LINEAR-BYPASS"):
            candidate_rows = report[family]["candidates"][str(winner)]
            flip_checks = [
                candidate_rows[str(seed)]["select_metrics"]["T"] <= G0B_LINEAR_HI
                and candidate_rows[str(seed)]["select_metrics"]["Q"] <= G0B_LINEAR_HI
                for seed in CALIBRATION_SEEDS
            ]
            family_checks = [a and b for a, b in zip(family_checks, flip_checks)]
        checks[family] = family_checks
        passed = passed and all(family_checks)
    arrays, _ = geometry_pair_arrays()
    geometry = validate_geometry_fixtures(arrays)
    geometry_checks = {
        "positive": geometry["positive_gap"] >= G0B_POSITIVE_GEOMETRY,
        "null": abs(geometry["null_gap"]) <= G0B_NULL_GEOMETRY,
    }
    passed = passed and all(geometry_checks.values())
    return bool(passed), {"baseline_checks": checks, "geometry_checks": geometry_checks, "geometry": geometry}


def run_g1(
    splits: Mapping[str, SplitData], noise_by_seed: Mapping[int, Mapping[str, np.ndarray]]
) -> tuple[bool, int, dict[str, Any]]:
    models: dict[tuple[int, int], tuple[np.ndarray, PhysicsParams]] = {}
    receipts: dict[str, Any] = {}
    for model_seed in CALIBRATION_SEEDS:
        train = make_batch(splits["TRAIN"], noise_by_seed[model_seed]["TRAIN"])
        theta0, p0, j0, _ = initialize_physics(model_seed)
        for candidate, (K, depth, beta, lr) in enumerate(PHYSICS_CANDIDATES):
            trained, calls = train_physical(
                "BPTT",
                theta0,
                PhysicsParams(p0, j0),
                train,
                K,
                depth,
                beta,
                lr,
                epochs=16,
                train_ear=True,
                train_mouth=True,
                identity_base={
                    "row": "S10",
                    "mode": "calibration",
                    "gate": "G1",
                    "model_seed": model_seed,
                    "candidate": candidate,
                    "checkpoint": "BPTT-TRAIN",
                    "split": "TRAIN",
                    "nudge_sign": "free",
                },
            )
            models[(model_seed, candidate)] = (theta0, trained)
            receipts[f"{model_seed}/{candidate}"] = {"training_calls": calls, "checkpoint": trained.hashes()}
    score_table: dict[int, list[dict[str, float]]] = {candidate: [] for candidate in range(12)}
    action_table: dict[str, Any] = {}
    for model_seed in CALIBRATION_SEEDS:
        train = make_batch(splits["TRAIN"], noise_by_seed[model_seed]["TRAIN"])
        select = make_batch(splits["SELECT"], noise_by_seed[model_seed]["SELECT"])
        for candidate, (K, depth, _, _) in enumerate(PHYSICS_CANDIDATES):
            theta0, trained = models[(model_seed, candidate)]
            train_metrics, train_actions, train_call = score_physics(
                theta0,
                trained,
                train,
                K,
                depth,
                call_identity={
                    "row": "S11", "mode": "calibration", "gate": "G1", "model_seed": model_seed,
                    "candidate": candidate, "epoch": 16, "checkpoint": "BPTT-FINAL-TIE",
                    "split": "TRAIN", "nudge_sign": "free",
                },
            )
            select_metrics, select_actions, select_call = score_physics(
                theta0,
                trained,
                select,
                K,
                depth,
                call_identity={
                    "row": "S11", "mode": "calibration", "gate": "G1", "model_seed": model_seed,
                    "candidate": candidate, "epoch": 16, "checkpoint": "BPTT-SELECT",
                    "split": "SELECT", "nudge_sign": "free",
                },
                require_select_endpoint=True,
            )
            score_table[candidate].append(
                {"A": select_metrics["A"], "F": select_metrics["F"], "L": train_metrics["L"]}
            )
            action_table[f"{model_seed}/{candidate}"] = {
                "train": train_metrics,
                "select": select_metrics,
                "train_action_record": _action_record(train_actions, train),
                "select_action_record": _action_record(select_actions, select),
                "calls": [train_call.receipt, select_call.receipt],
            }
    selected_j, selection = select_one(score_table)
    theta0, p0, j0, _ = initialize_physics(4101)
    select = make_batch(splits["SELECT"], noise_by_seed[4101]["SELECT"])
    initial = PhysicsParams(p0, j0)
    bptt, bptt_call = bptt_gradient(
        theta0,
        initial,
        select,
        0.30,
        48,
        call_identity={
            "row": "S12", "mode": "calibration", "gate": "G1", "model_seed": 4101,
            "candidate": 0, "epoch": 0, "checkpoint": "epoch-zero-BPTT-reference",
            "split": "SELECT", "nudge_sign": "free",
        },
        require_select_endpoint=True,
    )
    fd = five_point_gradient(
        theta0,
        initial,
        select,
        0.30,
        48,
        ear_ids=ear_coordinate_ids(),
        mouth_ids=mouth_coordinate_ids(),
        require_select_endpoint=True,
        identity_base={
            "row": "S12", "mode": "calibration", "gate": "G1", "model_seed": 4101,
            "candidate": 0, "epoch": 0, "checkpoint": "epoch-zero-FD", "split": "SELECT",
        },
    )
    b_ear, b_mouth = gradient_blocks(bptt)
    f_ear, f_mouth = gradient_blocks(fd)
    ear_pass, ear_cmp = comparator_pass(b_ear, f_ear, "BPTT-FD")
    mouth_pass, mouth_cmp = comparator_pass(b_mouth, f_mouth, "BPTT-FD")
    selected_rows = score_table[selected_j]
    mean_action = float(float64_left_mean([row["A"] for row in selected_rows]))
    min_action = min(row["A"] for row in selected_rows)
    mean_flip = float(float64_left_mean([row["F"] for row in selected_rows]))
    learned = (
        mean_action >= G1_MEAN_ACTION
        and min_action >= G1_MIN_ACTION
        and mean_flip >= G1_MEAN_FLIP
    )
    passed = bool(ear_pass and mouth_pass and learned)
    return passed, selected_j, {
        "selected_j": selected_j,
        "selected_candidate": list(PHYSICS_CANDIDATES[selected_j]),
        "selection": selection,
        "candidate_scores": action_table,
        "training": receipts,
        "ruler": {
            "BPTT": {
                "P": array_sha256(bptt.P, "<f8"),
                "J": array_sha256(bptt.J, "<f8"),
                "blocks": gradient_block_receipt("g1-bptt", bptt),
            },
            "FD": {
                "P": array_sha256(fd.P, "<f8"),
                "J": array_sha256(fd.J, "<f8"),
                "blocks": gradient_block_receipt("g1-fd", fd),
            },
            "ear": ear_cmp,
            "mouth": mouth_cmp,
            "call": bptt_call.receipt,
        },
        "informativeness": {"mean_action": mean_action, "min_action": min_action, "mean_flip": mean_flip},
    }


def run_g2(
    selected_j: int,
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
) -> tuple[bool, bool, dict[str, Any]]:
    policy = production_policy("G2R")
    required = {
        "candidate": "j*",
        "checkpoint": "EP-EPOCH-4",
        "select_batch": 256,
        "first_ear_coordinate": "frozen",
        "h": 0.0001,
        "objective": "task-only-C",
        "ep_sign": 1,
    }
    if any(policy.get(key) != value for key, value in required.items()):
        raise RigInvalid("RIG-INVALID-SCHEDULER", "G2 execution policy")
    K, depth, beta, lr = PHYSICS_CANDIDATES[selected_j]
    checkpoints: dict[int, tuple[np.ndarray, PhysicsParams]] = {}
    construction: dict[str, Any] = {}
    for model_seed in CALIBRATION_SEEDS:
        train = make_batch(splits["TRAIN"], noise_by_seed[model_seed]["TRAIN"])
        theta0, p0, j0, _ = initialize_physics(model_seed)
        checkpoint, calls = train_physical(
            "EP",
            theta0,
            PhysicsParams(p0, j0),
            train,
            K,
            depth,
            beta,
            lr,
            epochs=4,
            train_ear=True,
            train_mouth=True,
            identity_base={
                "row": "S20", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "split": "TRAIN", "checkpoint": "EP-EPOCH-4-construction",
            },
        )
        checkpoints[model_seed] = (theta0, checkpoint)
        construction[str(model_seed)] = {"calls": calls, "checkpoint": checkpoint.hashes()}
    positive: dict[str, Any] = {}
    ruler_pass = True
    for model_seed in CALIBRATION_SEEDS:
        theta0, checkpoint = checkpoints[model_seed]
        select = make_batch(splits["SELECT"], noise_by_seed[model_seed]["SELECT"])
        bptt, bptt_call = bptt_gradient(
            theta0,
            checkpoint,
            select,
            K,
            depth,
            call_identity={
                "row": "S21", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "epoch": 4, "checkpoint": "EP-EPOCH-4-BPTT-reference",
                "split": "SELECT", "nudge_sign": "free",
            },
            require_select_endpoint=True,
        )
        fd = five_point_gradient(
            theta0,
            checkpoint,
            select,
            K,
            depth,
            ear_ids=ear_coordinate_ids(),
            mouth_ids=mouth_coordinate_ids(),
            require_select_endpoint=True,
            identity_base={
                "row": "S21", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "epoch": 4, "checkpoint": "EP-EPOCH-4-FD", "split": "SELECT",
            },
        )
        ep, ep_calls = ep_gradient(
            theta0,
            checkpoint,
            select,
            K,
            depth,
            beta,
            identity_base={
                "row": "S21", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "epoch": 4, "checkpoint": "EP-EPOCH-4-positive", "split": "SELECT",
            },
            require_select_endpoint=True,
        )
        comparisons: dict[str, Any] = {}
        for block_index, block in enumerate(("ear", "mouth")):
            b = gradient_blocks(bptt)[block_index]
            f = gradient_blocks(fd)[block_index]
            e = gradient_blocks(ep)[block_index]
            bf, bf_detail = comparator_pass(b, f, "BPTT-FD")
            eb, eb_detail = comparator_pass(e, b, "EP-BPTT")
            ef, ef_detail = comparator_pass(e, f, "EP-FD")
            comparisons[block] = {
                "BPTT-vs-FD": bf_detail,
                "EP-vs-BPTT": eb_detail,
                "EP-vs-FD": ef_detail,
                "passed": bool(bf and eb and ef),
            }
            ruler_pass = ruler_pass and bf and eb and ef
        positive[str(model_seed)] = {
            "comparisons": comparisons,
            "BPTT": {
                "P": array_sha256(bptt.P, "<f8"),
                "J": array_sha256(bptt.J, "<f8"),
                "blocks": gradient_block_receipt(f"g2-seed-{model_seed}-bptt", bptt),
            },
            "FD": {
                "P": array_sha256(fd.P, "<f8"),
                "J": array_sha256(fd.J, "<f8"),
                "blocks": gradient_block_receipt(f"g2-seed-{model_seed}-fd", fd),
            },
            "EP": {
                "P": array_sha256(ep.P, "<f8"),
                "J": array_sha256(ep.J, "<f8"),
                "blocks": gradient_block_receipt(f"g2-seed-{model_seed}-ep", ep),
            },
            "calls": [bptt_call.receipt, *[call.receipt for call in ep_calls]],
        }
    null_report: dict[str, Any] = {}
    null_pass = True
    for model_seed in CALIBRATION_SEEDS:
        theta0, checkpoint = checkpoints[model_seed]
        select = make_batch(splits["SELECT"], noise_by_seed[model_seed]["SELECT"])
        bptt_zero, bptt_call = literal_zero_bptt(
            theta0,
            checkpoint,
            select,
            K,
            depth,
            identity={
                "row": "S22", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "epoch": 4, "checkpoint": "literal-zero-BPTT",
                "split": "SELECT", "nudge_sign": "free",
            },
        )
        fd_zero = literal_zero_fd(
            theta0,
            checkpoint,
            select,
            K,
            depth,
            identity_base={
                "row": "S22", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "epoch": 4, "checkpoint": "literal-zero-FD", "split": "SELECT",
            },
        )
        ep_zero, ep_calls = ep_gradient(
            theta0,
            checkpoint,
            select,
            K,
            depth,
            beta,
            identity_base={
                "row": "S22", "mode": "calibration", "gate": "G2", "model_seed": model_seed,
                "candidate": selected_j, "epoch": 4, "checkpoint": "literal-zero-EP", "split": "SELECT",
            },
            literal_zero_cost=True,
            require_select_endpoint=True,
        )
        b_ear, b_mouth = gradient_blocks(bptt_zero)
        e_ear, e_mouth = gradient_blocks(ep_zero)
        sentinel_values = [
            fd_zero.P[ear_coordinate_ids()[0]],
            fd_zero.P[ear_coordinate_ids()[-1]],
            fd_zero.J[mouth_coordinate_ids()[0]],
            fd_zero.J[mouth_coordinate_ids()[-1]],
        ]
        checks = {
            "bptt_ear": vector_norm(b_ear) <= LITERAL_ZERO_TOL,
            "bptt_mouth": vector_norm(b_mouth) <= LITERAL_ZERO_TOL,
            "ep_ear": vector_norm(e_ear) <= LITERAL_ZERO_TOL,
            "ep_mouth": vector_norm(e_mouth) <= LITERAL_ZERO_TOL,
            "fd_sentinels": all(abs(float(value)) <= LITERAL_ZERO_TOL for value in sentinel_values),
            "plus_minus_identical": np.array_equal(ep_calls[1].theta, ep_calls[2].theta),
        }
        null_pass = null_pass and all(checks.values())
        null_report[str(model_seed)] = {
            "checks": checks,
            "sentinels": [float(value) for value in sentinel_values],
            "BPTT": gradient_block_receipt(f"g2-null-seed-{model_seed}-bptt", bptt_zero),
            "FD": gradient_block_receipt(f"g2-null-seed-{model_seed}-fd", fd_zero),
            "EP": gradient_block_receipt(f"g2-null-seed-{model_seed}-ep", ep_zero),
            "calls": [bptt_call.receipt, *[call.receipt for call in ep_calls]],
        }
    return bool(ruler_pass), bool(null_pass), {
        "selected_j": selected_j,
        "coordinate_ids": coordinate_id_receipt(),
        "h": float(FD_H),
        "checkpoint": "EP-EPOCH-4",
        "batch": "SELECT-256",
        "objective": "mean-free-settled-task-cost-C",
        "construction": construction,
        "positive": positive,
        "null": null_report,
    }


def parent_initial_params(parent: str, model_seed: int) -> tuple[np.ndarray, PhysicsParams, bool, bool]:
    theta0, p0, j0, _ = initialize_physics(model_seed)
    if parent == "LEARNED" or parent == "LABEL-SHUFFLE":
        return theta0, PhysicsParams(p0, j0), True, True
    if parent == "M1":
        return theta0, PhysicsParams(m1_matrix(), j0), False, True
    if parent == "HASH":
        return theta0, PhysicsParams(hash_ear(model_seed)[0], j0), False, True
    if parent == "UNTRAINED":
        return theta0, PhysicsParams(p0, j0), False, True
    raise ValueError(parent)


def train_physical_parents(
    seeds: Sequence[int],
    selected_j: int,
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
) -> tuple[dict[tuple[str, int], tuple[np.ndarray, np.ndarray, PhysicsParams]], dict[str, Any]]:
    K, depth, beta, lr = PHYSICS_CANDIDATES[selected_j]
    mode = "calibration" if tuple(seeds) == CALIBRATION_SEEDS else "verdict"
    row_id = "S30" if mode == "calibration" else "S40"
    parents: dict[tuple[str, int], tuple[np.ndarray, np.ndarray, PhysicsParams]] = {}
    report: dict[str, Any] = {}
    for parent in PHYSICAL_PARENTS:
        report[parent] = {}
        for model_seed in seeds:
            theta0, initial, train_ear, train_mouth = parent_initial_params(parent, model_seed)
            labels = None
            if parent == "LABEL-SHUFFLE":
                labels, shuffle_receipt = label_shuffle(model_seed, splits["TRAIN"])
            else:
                shuffle_receipt = None
            train = make_batch(splits["TRAIN"], noise_by_seed[model_seed]["TRAIN"], labels=labels)
            trained, calls = train_physical(
                "EP",
                theta0,
                initial,
                train,
                K,
                depth,
                beta,
                lr,
                epochs=16,
                train_ear=train_ear,
                train_mouth=train_mouth,
                identity_base={
                    "row": row_id,
                    "mode": mode,
                    "gate": "PHYSICAL",
                    "model_seed": model_seed,
                    "candidate": selected_j,
                    "parent": parent,
                    "split": "TRAIN",
                },
            )
            parents[(parent, model_seed)] = (theta0, initial.J.copy(), trained)
            report[parent][str(model_seed)] = {
                "checkpoint": trained.hashes(),
                "calls": calls,
                "label_shuffle": shuffle_receipt,
                "train_ear": train_ear,
                "train_mouth": train_mouth,
            }
    return parents, report


def _action_record(actions: np.ndarray, batch: BatchInput) -> dict[str, Any]:
    rewards = array_le(np.where(actions == batch.label, 1, -1), "<i8")
    return {
        "actions": actions.tolist(),
        "actions_sha256": array_sha256(actions, "<i8"),
        "rewards": rewards.tolist(),
        "rewards_sha256": array_sha256(rewards, "<i8"),
    }


def score_physical_campaign(
    seeds: Sequence[int],
    split_name: str,
    selected_j: int,
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
    parents: Mapping[tuple[str, int], tuple[np.ndarray, np.ndarray, PhysicsParams]],
    *,
    frozen_scramble: int | None = None,
    frozen_rewires: Mapping[str, int] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    p_policy = production_policy("P")
    g3_policy = production_policy("G3")
    if p_policy["geometry_primary"] != "mouth-cut" or p_policy["baseline_world"] != "w_tilde":
        raise RigInvalid("RIG-INVALID-PROVENANCE", "physical intervention policy")
    if p_policy["d0_settle_calls"] != 0 or p_policy["g_joint_settle_calls"] != 0:
        raise RigInvalid("RIG-INVALID-PROVENANCE", "forbidden diagnostic settle policy")
    if g3_policy["scrambled_count"] != 12 or g3_policy["rewired_claim"] != "wiring-and-resettle":
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "transform policy")
    K, depth, _, _ = PHYSICS_CANDIDATES[selected_j]
    is_calibration = split_name == "SELECT"
    mode = "calibration" if is_calibration else "verdict"
    score_row = "S31" if is_calibration else "S41"
    geometry_row = "S32" if is_calibration else "S42"
    route_row = "S33" if is_calibration else "S43"
    if is_calibration != (frozen_scramble is None):
        raise RigInvalid("RIG-INVALID-PROVENANCE", "transform selection phase")
    arrays, _ = geometry_pair_arrays()
    parent_scores: dict[str, dict[str, Any]] = {parent: {} for parent in PHYSICAL_PARENTS}
    parent_endpoints: dict[tuple[str, int], np.ndarray] = {}
    for parent in PHYSICAL_PARENTS:
        for model_seed in seeds:
            theta0, _, params = parents[(parent, model_seed)]
            batch = make_batch(splits[split_name], noise_by_seed[model_seed][split_name])
            metrics, actions, call = score_physics(
                theta0,
                params,
                batch,
                K,
                depth,
                call_identity={
                    "row": score_row, "mode": mode, "gate": "PHYSICAL", "model_seed": model_seed,
                    "candidate": selected_j, "parent": parent, "intervention": "PARENT",
                    "split": split_name, "nudge_sign": "free",
                },
                require_select_endpoint=is_calibration,
            )
            parent_endpoints[(parent, model_seed)] = call.theta
            parent_scores[parent][str(model_seed)] = {
                "metrics": metrics,
                "action_record": _action_record(actions, batch),
                "call": call.receipt,
            }
    untrained_scores: dict[str, dict[str, Any]] = {parent: {} for parent in EAR_PARENTS}
    for parent in EAR_PARENTS:
        for model_seed in seeds:
            theta0, initial_j, params = parents[(parent, model_seed)]
            trial = PhysicsParams(params.P.copy(), initial_j.copy())
            batch = make_batch(splits[split_name], noise_by_seed[model_seed][split_name])
            metrics, actions, call = score_physics(
                theta0,
                trial,
                batch,
                K,
                depth,
                call_identity={
                    "row": score_row, "mode": mode, "gate": "PHYSICAL", "model_seed": model_seed,
                    "candidate": selected_j, "parent": parent, "intervention": "UNTRAINED-MOUTH",
                    "split": split_name, "nudge_sign": "free",
                },
                require_select_endpoint=is_calibration,
            )
            untrained_scores[parent][str(model_seed)] = {
                "metrics": metrics,
                "action_record": _action_record(actions, batch),
                "call": call.receipt,
            }
    permutations = tuple(itertools.permutations((0, 1, 2, 3)))[:12]
    scramble_ids = range(12) if is_calibration else (int(frozen_scramble),)
    scramble_scores: dict[str, dict[str, Any]] = {}
    for transform in scramble_ids:
        scramble_scores[str(transform)] = {}
        for model_seed in seeds:
            theta0, _, learned = parents[("LEARNED", model_seed)]
            trial = PhysicsParams(scramble_matrix(learned.P, permutations[transform]), learned.J.copy())
            batch = make_batch(splits[split_name], noise_by_seed[model_seed][split_name])
            metrics, actions, call = score_physics(
                theta0,
                trial,
                batch,
                K,
                depth,
                intervention=Intervention(scrambled=True),
                call_identity={
                    "row": score_row, "mode": mode, "gate": "PHYSICAL", "model_seed": model_seed,
                    "candidate": selected_j, "parent": "LEARNED",
                    "intervention": f"SCRAMBLED-{transform}" if is_calibration else "SCRAMBLED-WINNER",
                    "split": split_name, "nudge_sign": "free",
                },
                require_select_endpoint=is_calibration,
            )
            scramble_scores[str(transform)][str(model_seed)] = {
                "metrics": metrics,
                "action_record": _action_record(actions, batch),
                "call": call.receipt,
            }
    rewire_scores: dict[str, dict[str, dict[str, Any]]] = {parent: {} for parent in EAR_PARENTS}
    for parent in EAR_PARENTS:
        streams = range(12) if is_calibration else (int(frozen_rewires[parent]),)
        for stream in streams:
            rewire_scores[parent][str(stream)] = {}
            for model_seed in seeds:
                theta0, _, params = parents[(parent, model_seed)]
                batch = make_batch(splits[split_name], noise_by_seed[model_seed][split_name])
                rewire, rewire_receipt = rewire_table(model_seed, parent, stream, split_name)
                metrics, actions, call = score_physics(
                    theta0,
                    params,
                    batch,
                    K,
                    depth,
                    intervention=Intervention(rewire=rewire),
                    call_identity={
                        "row": score_row, "mode": mode, "gate": "PHYSICAL", "model_seed": model_seed,
                        "candidate": selected_j, "parent": parent,
                        "intervention": f"REWIRED-{stream}" if is_calibration else "REWIRED-WINNER",
                        "split": split_name, "nudge_sign": "free",
                    },
                    require_select_endpoint=is_calibration,
                )
                rewire_scores[parent][str(stream)][str(model_seed)] = {
                    "metrics": metrics,
                    "action_record": _action_record(actions, batch),
                    "rewire": rewire_receipt,
                    "call": call.receipt,
                }
    geometry_scores: dict[str, dict[str, Any]] = {parent: {} for parent in EAR_PARENTS}
    for parent in EAR_PARENTS:
        for model_seed in seeds:
            theta0, _, params = parents[(parent, model_seed)]
            batch = make_batch(splits[split_name], noise_by_seed[model_seed][split_name])
            call = settle(
                expand_theta0(theta0, batch.size, body_only=True),
                params,
                batch,
                K,
                depth,
                intervention=Intervention(mouth_cut=True),
                call_identity={
                    "row": geometry_row, "mode": mode, "gate": "PHYSICAL", "model_seed": model_seed,
                    "candidate": selected_j, "parent": parent, "intervention": "MOUTH-CUT",
                    "split": split_name, "nudge_sign": "free",
                },
                require_select_endpoint=is_calibration,
            )
            gap, geometry_receipt = mouth_cut_geometry(call.theta, arrays)
            joint_gap, joint_receipt = mouth_cut_geometry(parent_endpoints[(parent, model_seed)][:, :N_BODY], arrays)
            geometry_scores[parent][str(model_seed)] = {
                "G_cut": gap,
                "G_joint": joint_gap,
                "mouth_cut": geometry_receipt,
                "joint": joint_receipt,
                "call": call.receipt,
                "joint_reused_parent_endpoint": True,
            }
    route_scores: dict[str, dict[str, Any]] = {"WORLD-CUT": {}, "EAR-BODY-CUT": {}}
    for intervention_name, intervention in (
        ("WORLD-CUT", Intervention(world_cut=True)),
        ("EAR-BODY-CUT", Intervention(ear_body_cut=True)),
    ):
        for model_seed in seeds:
            theta0, _, params = parents[("LEARNED", model_seed)]
            batch = make_batch(splits[split_name], noise_by_seed[model_seed][split_name])
            metrics, actions, call = score_physics(
                theta0,
                params,
                batch,
                K,
                depth,
                intervention=intervention,
                call_identity={
                    "row": route_row, "mode": mode, "gate": "PHYSICAL", "model_seed": model_seed,
                    "candidate": selected_j, "parent": "LEARNED", "intervention": intervention_name,
                    "split": split_name, "nudge_sign": "free",
                },
                require_select_endpoint=is_calibration,
            )
            route_scores[intervention_name][str(model_seed)] = {
                "metrics": metrics,
                "action_record": _action_record(actions, batch),
                "call": call.receipt,
            }
    winners: dict[str, Any] = {}
    if is_calibration:
        scramble_table = {
            transform: [scramble_scores[str(transform)][str(seed)]["metrics"] for seed in seeds]
            for transform in range(12)
        }
        scramble_winner, scramble_selection = select_one(scramble_table)
        rewire_winners: dict[str, int] = {}
        rewire_selections: dict[str, Any] = {}
        for parent in EAR_PARENTS:
            table = {
                stream: [rewire_scores[parent][str(stream)][str(seed)]["metrics"] for seed in seeds]
                for stream in range(12)
            }
            winner, selection = select_one(table)
            rewire_winners[parent] = winner
            rewire_selections[parent] = selection
        winners = {
            "scramble": scramble_winner,
            "scramble_selection": scramble_selection,
            "rewires": rewire_winners,
            "rewire_selections": rewire_selections,
        }
    report = {
        "parent": parent_scores,
        "untrained_mouth": untrained_scores,
        "scrambled": scramble_scores,
        "rewired": rewire_scores,
        "geometry": geometry_scores,
        "route": route_scores,
        "off_d0": {},
    }
    for seed in seeds:
        batch = make_batch(splits[split_name], noise_by_seed[seed][split_name])
        off = off_actions(batch)
        d0 = d0_actions(parents[("LEARNED", seed)][0], batch)
        report["off_d0"][str(seed)] = {
            "OFF": {"metrics": action_metrics(off, batch), "action_record": _action_record(off, batch)},
            "D0": {"metrics": action_metrics(d0, batch), "action_record": _action_record(d0, batch)},
        }
    return winners, report


def run_calibration(actor: str, command: Sequence[str]) -> dict[str, Any]:
    started_at = utc_now()
    start_ns = time.perf_counter_ns()
    runtime = validate_runtime(strict_blobs=True)
    lifecycle = verify_lifecycle("calibrate", actor)
    manifest, manifest_receipt = build_settle_manifest()
    validate_settle_manifest(manifest, manifest_receipt)
    cursor = ManifestCursor(manifest)
    raw_root = CALIBRATION_PATH.with_name("semantic_ear_mouth_calibration_arrays")
    if raw_root.exists():
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"raw artifact path already exists: {raw_root}")
    store = RawArrayStore(raw_root)
    call_receipts: list[dict[str, Any]] = []
    gates: dict[str, bool | None] = {name: None for name in GATE_NAMES}
    gates["P"] = True
    gates["GSETTLE"] = True
    payload: dict[str, Any] = {
        "tokens": {"ear": None, "separation": None, "mouth": None, "composite": None},
        "selection": {},
        "g0a": None,
        "gb": None,
        "g0b": None,
        "g1": None,
        "g2": None,
        "g3": None,
        "physical_calibration": None,
        "scope": "Calibration and instrument gates only; no verdict claim token.",
    }
    token = "CALIBRATION-PASS"
    status = "complete"
    try:
        splits, _ = data_census()
        noise_by_seed = {seed: pair_noise(seed, splits)[0] for seed in (*CALIBRATION_SEEDS, *VERDICT_SEEDS)}
        with active_array_store(store), active_manifest_cursor(cursor), active_call_receipts(call_receipts):
            payload["g0a"] = production_g0a(
                (*CALIBRATION_SEEDS, *VERDICT_SEEDS), capture_raw=True
            )
            gates["G0A"] = True
            payload["gb"] = run_gb()
            gates["GB"] = bool(
                payload["gb"]["calibration"]["within_budget"] and payload["gb"]["verdict"]["within_budget"]
            )
            if not gates["GB"]:
                token = "VEHICLE-INFEASIBLE-BUDGET"
                status = "stopped"
                raise StopIteration
            baseline_winners, baseline_report = calibrate_baselines(splits, noise_by_seed)
            g0b_pass, g0b_report = g0b_from_baselines(baseline_report)
            payload["g0b"] = g0b_report
            gates["G0B"] = g0b_pass
            payload["selection"]["baselines"] = baseline_winners
            payload["selection"]["baseline_report"] = baseline_report
            if not g0b_pass:
                token = "VEHICLE-INFEASIBLE-GENERATOR-OR-RULER"
                status = "stopped"
                raise StopIteration
            g1_pass, selected_j, g1_report = run_g1(splits, noise_by_seed)
            payload["g1"] = g1_report
            gates["G1"] = g1_pass
            payload["selection"]["physics_j"] = selected_j
            cursor.bind_selected_j(selected_j)
            if not g1_pass:
                token = "VEHICLE-INFEASIBLE-SAME-PHYSICS-BPTT"
                status = "stopped"
                raise StopIteration
            g2r_pass, g2n_pass, g2_report = run_g2(selected_j, splits, noise_by_seed)
            payload["g2"] = g2_report
            gates["G2R"] = g2r_pass
            gates["G2N"] = g2n_pass
            if not g2r_pass:
                token = "RIG-INVALID-SCHEDULER"
                status = "invalid"
                raise StopIteration
            if not g2n_pass:
                token = "RIG-INVALID-LOCAL-GRADIENT"
                status = "invalid"
                raise StopIteration
            fixtures = load_canonical_json(FIXTURE_PATH)
            mutation_traces = run_mutation_battery(fixtures)
            payload["g3"] = {
                "boundary": validate_boundary_fixtures(fixtures),
                "gradient": validate_gradient_vector_fixtures(fixtures),
                "routers": validate_router_fixtures(fixtures),
                "mutation_traces": mutation_traces,
            }
            gates["G3"] = True
            parents, training_report = train_physical_parents(
                CALIBRATION_SEEDS, selected_j, splits, noise_by_seed
            )
            transform_winners, scoring_report = score_physical_campaign(
                CALIBRATION_SEEDS,
                "SELECT",
                selected_j,
                splits,
                noise_by_seed,
                parents,
            )
            payload["selection"]["transforms"] = transform_winners
            payload["physical_calibration"] = {"training": training_report, "scoring": scoring_report}
    except StopIteration:
        pass
    except RigInvalid as exc:
        token = exc.token
        status = "invalid" if exc.token.startswith("RIG-INVALID") else "stopped"
        failure_gate = {
            "RIG-INVALID-PROVENANCE": "P",
            "RIG-INVALID-SETTLE": "GSETTLE",
            "RIG-INVALID-SCHEDULER": "G2R",
            "RIG-INVALID-LOCAL-GRADIENT": "G2N",
            "RIG-INVALID-G3-SELFTEST": "G3",
        }.get(exc.token)
        if failure_gate is not None:
            gates[failure_gate] = False
        elif gates["G0A"] is None:
            gates["G0A"] = False
        payload["failure"] = {"token": exc.token, "message": exc.message}
    for name in GATE_NAMES:
        if gates[name] is None and status == "complete":
            gates[name] = True
    expected_calibration_calls = sum(EXPECTED_MANIFEST_COUNTS[row] for row in SETTLE_ROWS if row < "S40")
    if status == "complete" and cursor.index != expected_calibration_calls:
        token = "RIG-INVALID-SETTLE"
        status = "invalid"
        gates["GSETTLE"] = False
        payload["failure"] = {
            "token": token,
            "message": f"calibration consumed {cursor.index} calls; expected {expected_calibration_calls}",
        }
    finished_at = utc_now()
    end_ns = time.perf_counter_ns()
    checks = {
        "lifecycle": True,
        "source_clean_at_start": True,
        "canonical_prereg_fixture": True,
        "manifest_prefix_exact": gates["GSETTLE"] is not False,
        "first_failure_preserved": True,
        "no_verdict_compute": True,
    }
    artifact = {
        "schema_version": SCHEMA_VERSION,
        "mode": "calibrate",
        "scientific": False,
        "status": status,
        "token": token,
        "provenance": collect_provenance(
            started_at,
            finished_at,
            end_ns - start_ns,
            runtime,
            command,
            dirty_override=False,
            built_rig_review=lifecycle,
        ),
        "checks": checks,
        "gates": gates,
        "ledger": {
            "settle_manifest": {"entries": manifest, "receipt": manifest_receipt},
            "manifest_cursor": {"consumed": cursor.index, "selected_j": cursor.selected_j},
            "budget": payload["gb"] or {},
            "call_receipts": call_receipts,
            "raw_arrays": store.records,
            "checkpoint_metadata": [],
        },
        "payload": payload,
    }
    finalize_checkpoint_accounting(artifact)
    validate_artifact_object(artifact)
    return artifact


def run_baseline_verdict(
    baseline_winners: Mapping[str, int],
    splits: Mapping[str, SplitData],
    noise_by_seed: Mapping[int, Mapping[str, np.ndarray]],
) -> dict[str, Any]:
    if production_policy("P")["verdict_baseline_source"] != "winner":
        raise RigInvalid("RIG-INVALID-PROVENANCE", "verdict baseline source policy")
    report: dict[str, Any] = {}
    for family in BASELINE_FAMILIES:
        winner = int(baseline_winners[family])
        lr, weight_decay, u = BASELINE_CANDIDATES[winner]
        report[family] = {"winner": winner, "hyperparameters": [lr, weight_decay, u], "seeds": {}}
        for model_seed in VERDICT_SEEDS:
            train = make_batch(splits["TRAIN"], noise_by_seed[model_seed]["TRAIN"])
            verdict = make_batch(splits["VERDICT"], noise_by_seed[model_seed]["VERDICT"])
            initial, initialization = initialize_baseline(family, model_seed, u)
            trained, training = train_baseline(initial, train, lr, weight_decay, epochs=200)
            metrics, actions, scoring = score_baseline(trained, verdict)
            report[family]["seeds"][str(model_seed)] = {
                "initialization": initialization,
                "training": training,
                "metrics": metrics,
                "action_record": _action_record(actions, verdict),
                "scoring": scoring,
            }
    return report


def metric_vector(rows: Mapping[str, Any], metric: str) -> np.ndarray:
    return f64_vector([rows[str(seed)]["metrics"][metric] for seed in VERDICT_SEEDS])


def adjudicate_verdict_metrics(
    physical: Mapping[str, Any],
    baselines: Mapping[str, Any],
    scramble_winner: int,
    rewire_winners: Mapping[str, int],
    g1_passed: bool,
) -> dict[str, Any]:
    policy = production_policy("G3")
    if policy["bilinear_role"] != "ceiling":
        raise RigInvalid("RIG-INVALID-G3-SELFTEST", "BILINEAR route policy")
    ear_arms: dict[str, dict[str, np.ndarray]] = {}
    for parent in EAR_PARENTS:
        ear_arms[parent] = {
            metric: metric_vector(physical["parent"][parent], metric) for metric in ("A", "F")
        }
    ear_arms["SCRAMBLED"] = {
        metric: metric_vector(physical["scrambled"][str(scramble_winner)], metric) for metric in ("A", "F")
    }
    geometry = {
        parent: f64_vector([physical["geometry"][parent][str(seed)]["G_cut"] for seed in VERDICT_SEEDS])
        for parent in EAR_PARENTS
    }
    learned_mouth = {
        "TRAINED": ear_arms["LEARNED"],
        "UNTRAINED-MOUTH": {
            metric: metric_vector(physical["untrained_mouth"]["LEARNED"], metric) for metric in ("A", "F")
        },
        "MOUTH-OFF": {
            metric: f64_vector([physical["off_d0"][str(seed)]["OFF"]["metrics"][metric] for seed in VERDICT_SEEDS])
            for metric in ("A", "F")
        },
        "D0": {
            metric: f64_vector([physical["off_d0"][str(seed)]["D0"]["metrics"][metric] for seed in VERDICT_SEEDS])
            for metric in ("A", "F")
        },
        "REWIRED": {
            metric: metric_vector(physical["rewired"]["LEARNED"][str(rewire_winners["LEARNED"])], metric)
            for metric in ("A", "F")
        },
    }
    m1_trained = ear_arms["M1"]
    m1_null_rows = {
        "UNTRAINED-MOUTH": {
            metric: metric_vector(physical["untrained_mouth"]["M1"], metric) for metric in ("A", "F")
        },
        "MOUTH-OFF": learned_mouth["MOUTH-OFF"],
        "D0": learned_mouth["D0"],
        "REWIRED": {
            metric: metric_vector(physical["rewired"]["M1"][str(rewire_winners["M1"])], metric)
            for metric in ("A", "F")
        },
    }
    m1_null = {metric: pointwise_max(m1_null_rows, tuple(m1_null_rows), metric) for metric in ("A", "F")}
    direct = {
        metric: f64_vector([baselines["DIRECT"]["seeds"][str(seed)]["metrics"][metric] for seed in VERDICT_SEEDS])
        for metric in ("A", "F")
    }
    linear_bypass = {
        metric: f64_vector(
            [baselines["LINEAR-BYPASS"]["seeds"][str(seed)]["metrics"][metric] for seed in VERDICT_SEEDS]
        )
        for metric in ("A", "F")
    }
    route_arms = {
        "LINEAR-BYPASS": linear_bypass,
        "DIRECT": direct,
        "LABEL-SHUFFLE": {
            metric: metric_vector(physical["parent"]["LABEL-SHUFFLE"], metric) for metric in ("A", "F")
        },
        "WORLD-CUT": {
            metric: metric_vector(physical["route"]["WORLD-CUT"], metric) for metric in ("A", "F")
        },
        "EAR-BODY-CUT": {
            metric: metric_vector(physical["route"]["EAR-BODY-CUT"], metric) for metric in ("A", "F")
        },
    }
    full = ear_arms["LEARNED"]
    q_values, q_detail = hypothesis_q(ear_arms, geometry, learned_mouth, full, route_arms)
    holm, holm_trace = holm_family(q_values)
    ear_token, ear_branches, ear_detail = ear_axis(ear_arms, holm["EAR"])
    separation_token, separation_branches, separation_detail = separation_axis(
        geometry, ear_token, holm["SEPARATION"]
    )
    mouth_token, mouth_branches, mouth_detail = mouth_axis(
        learned_mouth, m1_trained, m1_null, holm["MOUTH"], g1_passed
    )
    composite, route_core, route_detail = composite_token(
        ear_token, separation_token, mouth_token, full, route_arms, holm["COMPOSITE"]
    )
    arrays = {
        "ear": {arm: {metric: values.tolist() for metric, values in metrics.items()} for arm, metrics in ear_arms.items()},
        "geometry": {arm: values.tolist() for arm, values in geometry.items()},
        "mouth": {arm: {metric: values.tolist() for metric, values in metrics.items()} for arm, metrics in learned_mouth.items()},
        "route": {arm: {metric: values.tolist() for metric, values in metrics.items()} for arm, metrics in route_arms.items()},
    }
    return {
        "tokens": {
            "ear": ear_token,
            "separation": separation_token,
            "mouth": mouth_token,
            "composite": composite,
        },
        "branch_predicates": {
            "ear": ear_branches,
            "separation": separation_branches,
            "mouth": mouth_branches,
            "route_core": route_core,
        },
        "details": {
            "ear": ear_detail,
            "separation": separation_detail,
            "mouth": mouth_detail,
            "route": route_detail,
        },
        "estimands": arrays,
        "hypothesis_q": q_values,
        "sign_tests": q_detail,
        "holm": holm,
        "holm_trace": holm_trace,
    }


def run_verdict(actor: str, command: Sequence[str]) -> dict[str, Any]:
    started_at = utc_now()
    start_ns = time.perf_counter_ns()
    runtime = validate_runtime(strict_blobs=True)
    lifecycle = verify_lifecycle("verdict", actor)
    calibration = validate_artifact_file(CALIBRATION_PATH)
    selection = calibration["payload"]["selection"]
    selected_j = int(selection["physics_j"])
    baseline_winners = selection["baselines"]
    transform_winners = selection["transforms"]
    manifest, manifest_receipt = build_settle_manifest()
    start_index = sum(EXPECTED_MANIFEST_COUNTS[row] for row in SETTLE_ROWS if row < "S40")
    cursor = ManifestCursor(manifest, index=start_index)
    cursor.bind_selected_j(selected_j)
    raw_root = RESULTS_PATH.with_name("semantic_ear_mouth_verdict_arrays")
    if raw_root.exists():
        raise RigInvalid("RIG-INVALID-PROVENANCE", f"raw artifact path already exists: {raw_root}")
    store = RawArrayStore(raw_root)
    call_receipts: list[dict[str, Any]] = []
    splits, _ = data_census()
    noise_by_seed = {seed: pair_noise(seed, splits)[0] for seed in VERDICT_SEEDS}
    training: dict[str, Any] = {}
    physical: dict[str, Any] = {}
    baselines: dict[str, Any] = {}
    adjudication: dict[str, Any] = {}
    failure: RigInvalid | None = None
    try:
        with active_array_store(store), active_manifest_cursor(cursor), active_call_receipts(call_receipts):
            parents, training = train_physical_parents(
                VERDICT_SEEDS, selected_j, splits, noise_by_seed
            )
            _, physical = score_physical_campaign(
                VERDICT_SEEDS,
                "VERDICT",
                selected_j,
                splits,
                noise_by_seed,
                parents,
                frozen_scramble=int(transform_winners["scramble"]),
                frozen_rewires=transform_winners["rewires"],
            )
            baselines = run_baseline_verdict(baseline_winners, splits, noise_by_seed)
        if cursor.index != len(manifest):
            raise RigInvalid("RIG-INVALID-SETTLE", f"verdict consumed {cursor.index}/{len(manifest)} calls")
        adjudication = adjudicate_verdict_metrics(
            physical,
            baselines,
            int(transform_winners["scramble"]),
            transform_winners["rewires"],
            bool(calibration["gates"]["G1"]),
        )
    except RigInvalid as exc:
        if not exc.token.startswith("RIG-INVALID-"):
            raise
        failure = exc
    finished_at = utc_now()
    end_ns = time.perf_counter_ns()
    if failure is not None:
        failed_gate_by_token = {
            "RIG-INVALID-PROVENANCE": "P",
            "RIG-INVALID-SETTLE": "GSETTLE",
            "RIG-INVALID-SCHEDULER": "G2R",
            "RIG-INVALID-LOCAL-GRADIENT": "G2N",
            "RIG-INVALID-G3-SELFTEST": "G3",
        }
        failed_gate = failed_gate_by_token[failure.token]
        gates: dict[str, bool | None] = {}
        seen_failure = False
        for name in GATE_NAMES:
            if name == failed_gate:
                gates[name] = False
                seen_failure = True
            else:
                gates[name] = None if seen_failure else True
        artifact = {
            "schema_version": SCHEMA_VERSION,
            "mode": "verdict",
            "scientific": False,
            "status": "invalid",
            "token": failure.token,
            "provenance": collect_provenance(
                started_at,
                finished_at,
                end_ns - start_ns,
                runtime,
                command,
                dirty_override=False,
                built_rig_review=lifecycle,
            ),
            "checks": {
                "lifecycle": True,
                "source_clean_at_start": True,
                "calibration_pass_receipted": True,
                "manifest_prefix_preserved": True,
                "first_failure_preserved": True,
                "no_scientific_token": True,
            },
            "gates": gates,
            "ledger": {
                "settle_manifest": {"entries": manifest, "receipt": manifest_receipt},
                "manifest_cursor": {"consumed": cursor.index, "selected_j": selected_j},
                "budget": calibration["payload"]["gb"],
                "call_receipts": call_receipts,
                "raw_arrays": store.records,
                "checkpoint_metadata": [],
            },
            "payload": {
                "tokens": {"ear": None, "separation": None, "mouth": None, "composite": None},
                "selection": selection,
                "g0a": calibration["payload"]["g0a"],
                "gb": calibration["payload"]["gb"],
                "g0b": calibration["payload"]["g0b"],
                "g1": calibration["payload"]["g1"],
                "g2": calibration["payload"]["g2"],
                "g3": calibration["payload"]["g3"],
                "physical_training": training,
                "physical_verdict": physical,
                "baseline_verdict": baselines,
                "adjudication": adjudication,
                "failure": {
                    "token": failure.token,
                    "message": failure.message,
                    "receipt": failure.receipt,
                },
                "scope": "Invalid verdict execution artifact only; no scientific claim or verdict token.",
            },
        }
        finalize_checkpoint_accounting(artifact)
        validate_artifact_object(artifact)
        return artifact
    token = adjudication["tokens"]["composite"]
    artifact = {
        "schema_version": SCHEMA_VERSION,
        "mode": "verdict",
        "scientific": True,
        "status": "complete",
        "token": token,
        "provenance": collect_provenance(
            started_at,
            finished_at,
            end_ns - start_ns,
            runtime,
            command,
            dirty_override=False,
            built_rig_review=lifecycle,
        ),
        "checks": {
            "lifecycle": True,
            "source_clean_at_start": True,
            "calibration_pass_receipted": True,
            "manifest_complete": True,
            "ten_seed_no_pooling": True,
            "exact_holm": True,
            "finite_one_step_scope": True,
        },
        "gates": {name: True for name in GATE_NAMES},
        "ledger": {
            "settle_manifest": {"entries": manifest, "receipt": manifest_receipt},
            "manifest_cursor": {"consumed": cursor.index, "selected_j": selected_j},
            "budget": calibration["payload"]["gb"],
            "call_receipts": call_receipts,
            "raw_arrays": store.records,
            "checkpoint_metadata": [],
        },
        "payload": {
            "tokens": adjudication["tokens"],
            "selection": selection,
            "g0a": calibration["payload"]["g0a"],
            "gb": calibration["payload"]["gb"],
            "g0b": calibration["payload"]["g0b"],
            "g1": calibration["payload"]["g1"],
            "g2": calibration["payload"]["g2"],
            "g3": calibration["payload"]["g3"],
            "physical_training": training,
            "physical_verdict": physical,
            "baseline_verdict": baselines,
            "adjudication": adjudication,
            "scope": (
                "Finite synthetic one-step sensorimotor vehicle only; no natural-language, sequence-memory, "
                "continual-learning, thought, agency, autonomy, consciousness, scaling, efficiency, or complete-mind claim."
            ),
        },
    }
    finalize_checkpoint_accounting(artifact)
    validate_artifact_object(artifact)
    return artifact


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--smoke", action="store_true", help="machinery-only self-test (default)")
    modes.add_argument("--calibrate", action="store_true", help="run frozen calibration after lifecycle authorization")
    modes.add_argument("--run", action="store_true", help="run the frozen ten-seed verdict")
    parser.add_argument("--confirm-verdict", action="store_true", help="mandatory second key for --run")
    parser.add_argument("--actor", help="packet actor identity; required outside smoke")
    parser.add_argument("--output", type=Path, help="smoke output path; scientific modes use frozen paths")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    command = [sys.executable, str(RIG_PATH), *(sys.argv[1:] if argv is None else argv)]
    mode = "verdict" if args.run else "calibrate" if args.calibrate else "smoke"
    if args.confirm_verdict and mode != "verdict":
        print("RIG-INVALID-PROVENANCE: --confirm-verdict is legal only with --run", file=sys.stderr)
        return 2
    if mode == "verdict" and not args.confirm_verdict:
        print("RIG-INVALID-PROVENANCE: --run requires --confirm-verdict", file=sys.stderr)
        return 2
    if mode != "smoke" and not args.actor:
        print("RIG-INVALID-PROVENANCE: --actor is required for scientific execution", file=sys.stderr)
        return 2
    if mode == "calibrate":
        if args.output is not None and args.output.resolve() != CALIBRATION_PATH.resolve():
            print(f"RIG-INVALID-PROVENANCE: calibration output is frozen at {CALIBRATION_PATH}", file=sys.stderr)
            return 2
        output = CALIBRATION_PATH
    elif mode == "verdict":
        if args.output is not None and args.output.resolve() != RESULTS_PATH.resolve():
            print(f"RIG-INVALID-PROVENANCE: verdict output is frozen at {RESULTS_PATH}", file=sys.stderr)
            return 2
        output = RESULTS_PATH
    else:
        output = args.output or Path(tempfile.gettempdir()) / f"semantic_ear_mouth_smoke_{os.getpid()}.json"
    if output.exists():
        print(f"RIG-INVALID-PROVENANCE: refusing to overwrite {output}", file=sys.stderr)
        return 2
    try:
        if mode == "smoke":
            artifact = run_smoke(command)
        elif mode == "calibrate":
            artifact = run_calibration(args.actor, command)
        else:
            artifact = run_verdict(args.actor, command)
        durable_canonical_write(output, artifact)
        verified = validate_artifact_file(output)
    except RigInvalid as exc:
        print(f"{exc.token}: {exc.message}", file=sys.stderr)
        return 1
    except (jsonschema.ValidationError, OSError, ValueError, FloatingPointError) as exc:
        print(f"RIG-INVALID-PROVENANCE: {exc}", file=sys.stderr)
        return 1
    summary = {
        "artifact": str(output),
        "bytes": output.stat().st_size,
        "mode": verified["mode"],
        "scientific": verified["scientific"],
        "sha256": sha256_file(output),
        "status": verified["status"],
        "token": verified["token"],
    }
    print(json.dumps(summary, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False))
    return 1 if verified["status"] == "invalid" else 0


if __name__ == "__main__":
    raise SystemExit(main())
