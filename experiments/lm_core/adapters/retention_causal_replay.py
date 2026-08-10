#!/usr/bin/env python3
"""Independent numeric replay for RETENTION v1.4--v1.6.

The coordinator's summaries and final-state snapshot are display copies.  This
replay never uses them.  It starts from the recorded root seed and the exact
execution manifest, regenerates all seven keyed streams, reconstructs both
write proposals and both carriers, advances the frozen BODY map, independently
executes all three reader equations, and recomputes every WORLD score.  The
recomputed values are compared directly with the append-only event writes and
with each one-shot process receipt.

This module deliberately imports neither ``retention_causal_seam``,
``retention_trace``, ``retention_writer``, nor ``retention_reader``.  The
critical formulas are repeated here so agreement is not circular.  It imports
only the already-frozen keyed-RNG primitive from :mod:`rig`.

As with the BODY replay, exact replay proves numerical consistency and recorded
causation.  It cannot distinguish a genuinely online execution from an exact
offline reenactment of the same frozen map; execution custody owns that A6
residual.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import math
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping

import numpy as np


LM_CORE = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[3]
if str(LM_CORE) not in sys.path:
    sys.path.insert(0, str(LM_CORE))

from rig import KeyedRNGFactory  # noqa: E402


REPLAY_ID = "lm-core-retention-causal-replay-v1.6"
RECORD_KIND = "lm_core_retention_static_k_v1_6_record"
MANIFEST_KIND = "lm_core_retention_execution_manifest_v1_6"
SEAM_ID = "lm-core-retention-causal-seam-v1.6"
AUTHORITY = "development_only_no_claim_rung_or_integration_credit"
ARM = "retention_static_k_v1_4_common"
RNG_ID = "lm-core-sha256-seedsequence-pcg64dxsm-v2"
WRITER_ID = "lm-core-retention-static-k-writer-v1.6"
READER_ID = "lm-core-retention-static-k-reader-v1.6"
NODES = 24
PATTERNS = 6
TRIALS = 120
CUE_SITES = 8
MASK_PAIRS = 55
DELAY_STEPS = 200
TOUCH_TOLERANCE = 1e-12
MAX_WRITE_FRACTION = 0.25
MAX_ENTRY_WRITE = 0.10
FUNCTIONAL_MAX_STEPS = 5000
FUNCTIONAL_TOLERANCE = 1e-10
STEP_MULTIPLIER = 0.5
ARMS = (
    "correct_functional",
    "correct_direct",
    "no_write_functional",
    "theta_snapshot",
    "wrong_content_functional",
)
FROZEN_PROTOCOL_PATHS = (
    "experiments/lm_core/dev/RETENTION_PREREG_V1_4_EXECUTABLE_CLOSURE.md",
    "experiments/lm_core/dev/RETENTION_PREREG_V1_5_CAUSAL_REPAIR.md",
    "experiments/lm_core/dev/RETENTION_PREREG_V1_6_BODY_DIRECTION.md",
)
PROTOCOL_PINS = (
    (FROZEN_PROTOCOL_PATHS[0], "92f24840c4b87d629575da5ac398723c257e6da8"),
    (FROZEN_PROTOCOL_PATHS[1], "f5a60907714ae47df06576e2b7ddf3f2b4d6cfc3"),
    (FROZEN_PROTOCOL_PATHS[2], "e01629adb5c3971f779afe137d0e8afe9d329c26"),
)
# This is deliberately an equality contract, not a minimum set.  When the
# qualification runner, independent walker, and cohort adjudicator freeze,
# their final paths must be added here and to the manifest in the same build
# generation; an unbound helper is a build defect.
EXPECTED_SOURCE_PATHS = {
    "retention_manifest": "experiments/lm_core/adapters/retention_manifest.py",
    "retention_writer": "experiments/lm_core/adapters/retention_writer.py",
    "retention_reader": "experiments/lm_core/adapters/retention_reader.py",
    "retention_inputs": "experiments/lm_core/adapters/retention_inputs.py",
    "retention_trace": "experiments/lm_core/adapters/retention_trace.py",
    "retention_causal_seam": "experiments/lm_core/adapters/retention_causal_seam.py",
    "retention_causal_replay": "experiments/lm_core/adapters/retention_causal_replay.py",
    "retention_qualification": "experiments/lm_core/adapters/retention_qualification.py",
    "retention_cohort_runner": "experiments/lm_core/adapters/retention_cohort_runner.py",
    "retention_trace_walker": "experiments/lm_core/tests/retention_trace_walker.py",
    "rig": "experiments/lm_core/rig.py",
    "u1_body": "experiments/lm_core/adapters/u1_body.py",
    "u1_causal_seam": "experiments/lm_core/adapters/u1_causal_seam.py",
}
SANITIZED_ENVIRONMENT = {
    "LANG": "C",
    "LC_ALL": "C",
    "PYTHONHASHSEED": "0",
    "PYTHONNOUSERSITE": "1",
    "TZ": "UTC",
}
PUBLIC_CONSTANTS = {
    "cue_sites": CUE_SITES,
    "functional_max_steps": FUNCTIONAL_MAX_STEPS,
    "functional_tolerance": FUNCTIONAL_TOLERANCE,
    "nodes": NODES,
    "step_multiplier": STEP_MULTIPLIER,
}
HEX64 = re.compile(r"[0-9a-f]{64}")


class RetentionReplayRejection(Exception):
    """An event record failed independent replay."""

    def __init__(
        self, stage: int, reason: str, *, detail: Mapping[str, Any] | None = None
    ) -> None:
        super().__init__(f"stage {stage}: {reason}")
        self.stage = stage
        self.reason = reason
        self.detail = dict(detail or {})


def _reject(stage: int, reason: str, **detail: Any) -> None:
    raise RetentionReplayRejection(stage, reason, detail=detail)


def _jsonable(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return [_jsonable(item) for item in value.tolist()]
    if isinstance(value, np.generic):
        return _jsonable(value.item())
    if isinstance(value, dict):
        if any(type(key) is not str for key in value):
            raise TypeError("JSON object keys must be strings")
        return {key: _jsonable(item) for key, item in sorted(value.items())}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    if value is None or type(value) in {bool, int, str}:
        return value
    if isinstance(value, (float, np.floating)):
        result = float(value)
        if not math.isfinite(result):
            raise ValueError("non-finite JSON number")
        return result
    raise TypeError(f"not JSON serializable: {type(value).__name__}")


def _canonical(value: Any) -> bytes:
    return json.dumps(
        _jsonable(value),
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def _sha(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _derived_stream_id(*values: Any) -> str:
    return _sha(_canonical(list(values)))


def _matrix_rows(value: Any) -> list[list[float]]:
    matrix = np.ascontiguousarray(value, dtype=np.float64)
    return [[float(item) for item in row] for row in matrix.tolist()]


def _strict_json(raw: bytes, label: str) -> dict[str, Any]:
    def reject_constant(token: str) -> None:
        raise ValueError(f"non-finite JSON token: {token}")

    def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    try:
        value = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=unique_object,
            parse_constant=reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError, ValueError) as error:
        _reject(1, f"{label} is not strict JSON", error=str(error))
    if not isinstance(value, dict):
        _reject(1, f"{label} is not a JSON object")
    return value


def _git(*args: str, stdin: bytes | None = None) -> bytes:
    completed = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        input=stdin,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        _reject(
            1,
            "Git binding check failed",
            argv=["git", *args],
            stderr=completed.stderr.decode(errors="replace"),
        )
    return completed.stdout


def _file_identity(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    return {"bytes": len(raw), "sha256": _sha(raw)}


def _numpy_closure_identity() -> dict[str, Any]:
    distribution = importlib.metadata.distribution("numpy")
    records: list[dict[str, Any]] = []
    total = 0
    for entry in sorted(distribution.files or (), key=lambda item: str(item)):
        relative = str(entry)
        if "__pycache__" in relative or relative.endswith((".pyc", ".pyo")):
            continue
        path = Path(distribution.locate_file(entry))
        if not path.is_file() or path.is_symlink():
            continue
        raw = path.read_bytes()
        total += len(raw)
        records.append(
            {"path": relative, "bytes": len(raw), "sha256": _sha(raw)}
        )
    return {
        "version": np.__version__,
        "file_count": len(records),
        "bytes": total,
        "closure_sha256": _sha(_canonical(records)),
    }


def _component_registry(manifest: Mapping[str, Any]) -> dict[str, Any]:
    sources = manifest["sources"]
    runtime = manifest["runtime"]
    return {
        "writer": {
            "id": WRITER_ID,
            "source_sha256": sources["retention_writer"]["sha256"],
            "stdin_schema_id": "retention-writer-request-v1.6",
            "stdout_schema_id": "retention-writer-proposal-v1.6",
        },
        "readers": {
            decoder: {
                "id": READER_ID,
                "decoder": decoder,
                "source_sha256": sources["retention_reader"]["sha256"],
                "stdin_schema_id": "retention-reader-request-v1.6",
                "stdout_schema_id": "retention-reader-output-v1.6",
            }
            for decoder in ("functional", "direct", "theta")
        },
        "interpreter": runtime["interpreter"],
        "numpy": runtime["numpy"],
        "protocols": manifest["protocols"],
        "decoder_constants": PUBLIC_CONSTANTS,
    }


def _load_manifest(
    path: Path, record: Mapping[str, Any], *, require_committed: bool
) -> dict[str, Any]:
    try:
        raw = path.read_bytes()
    except OSError as error:
        _reject(1, "execution manifest cannot be read", error=str(error))
    manifest = _strict_json(raw, "execution manifest")
    if _canonical(manifest) + b"\n" != raw:
        _reject(1, "execution manifest is not one canonical JSON line")
    binding = record.get("implementation_manifest")
    if not isinstance(binding, dict):
        _reject(1, "record has no implementation-manifest binding")
    if (
        binding.get("sha256") != _sha(raw)
        or binding.get("bytes") != len(raw)
        or binding.get("component_registry_sha256")
        != manifest.get("component_registry_sha256")
    ):
        _reject(1, "record does not bind the supplied execution manifest")
    try:
        expected_manifest_path = path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        expected_manifest_path = str(path.resolve())
    if binding.get("path") != expected_manifest_path:
        _reject(1, "recorded manifest path does not identify the supplied manifest")
    if set(manifest) != {
        "schema_version",
        "kind",
        "sources",
        "protocols",
        "runtime",
        "component_registry_sha256",
    }:
        _reject(1, "execution manifest has unexpected fields")
    if manifest["schema_version"] != 1 or manifest["kind"] != MANIFEST_KIND:
        _reject(1, "execution manifest identity mismatch")
    sources = manifest["sources"]
    if (
        not isinstance(sources, dict)
        or set(sources) != set(EXPECTED_SOURCE_PATHS)
        or any(
            not isinstance(sources[key], dict)
            or sources[key].get("path") != path
            for key, path in EXPECTED_SOURCE_PATHS.items()
        )
    ):
        _reject(1, "execution manifest source key-to-path map drifted")
    for name, identity in sources.items():
        if not isinstance(identity, dict) or set(identity) != {
            "path",
            "blob",
            "bytes",
            "sha256",
        }:
            _reject(1, "source identity has an invalid shape", source=name)
        relative = Path(identity["path"])
        if relative.is_absolute() or ".." in relative.parts:
            _reject(1, "source path is not repository-relative", source=name)
        try:
            measured = _file_identity(ROOT / relative)
        except OSError as error:
            _reject(1, "bound source cannot be read", source=name, error=str(error))
        measured_blob = _git(
            "hash-object", "--stdin", stdin=(ROOT / relative).read_bytes()
        ).decode().strip()
        if (
            measured != {"bytes": identity["bytes"], "sha256": identity["sha256"]}
            or measured_blob != identity["blob"]
        ):
            _reject(1, "bound source bytes drifted", source=name)
    protocols = manifest["protocols"]
    if not isinstance(protocols, list) or [
        (item.get("path"), item.get("commit")) for item in protocols
    ] != list(PROTOCOL_PINS):
        _reject(1, "protocol path, commit pin, or order drifted")
    for item in protocols:
        if not isinstance(item, dict) or set(item) != {
            "path",
            "commit",
            "blob",
            "bytes",
            "sha256",
        }:
            _reject(1, "protocol identity has an invalid shape")
        committed = _git("show", f"{item['commit']}:{item['path']}")
        blob = _git("rev-parse", f"{item['commit']}:{item['path']}").decode().strip()
        if (
            blob != item["blob"]
            or len(committed) != item["bytes"]
            or _sha(committed) != item["sha256"]
            or (ROOT / item["path"]).read_bytes() != committed
        ):
            _reject(1, "protocol byte identity drifted", path=item["path"])
    runtime = manifest["runtime"]
    if not isinstance(runtime, dict) or set(runtime) != {
        "interpreter",
        "numpy",
        "writer_argv",
        "reader_argv",
        "cwd",
        "environment",
        "canonical_io",
        "network_policy",
    }:
        _reject(1, "execution runtime has unexpected fields")
    interpreter = runtime["interpreter"]
    if not isinstance(interpreter, dict) or set(interpreter) != {
        "executable",
        "realpath",
        "version",
        "bytes",
        "sha256",
    }:
        _reject(1, "interpreter identity has an invalid shape")
    executable = Path(interpreter["executable"])
    realpath = executable.resolve()
    if (
        str(realpath) != interpreter["realpath"]
        or _file_identity(realpath)
        != {"bytes": interpreter["bytes"], "sha256": interpreter["sha256"]}
        or sys.version != interpreter["version"]
        or Path(sys.executable).resolve() != realpath
    ):
        _reject(1, "interpreter identity drifted")
    if runtime["numpy"] != _numpy_closure_identity():
        _reject(1, "NumPy closure identity drifted")
    expected_writer = str(Path(__file__).resolve().with_name("retention_writer.py"))
    expected_reader = str(Path(__file__).resolve().with_name("retention_reader.py"))
    if (
        runtime["writer_argv"] != [interpreter["executable"], expected_writer]
        or runtime["reader_argv"] != [interpreter["executable"], expected_reader]
        or runtime["cwd"] != str(LM_CORE)
        or runtime["environment"] != SANITIZED_ENVIRONMENT
        or runtime["canonical_io"] != "sorted-strict-json-one-line-utf8-v1"
        or runtime["network_policy"]
        != "empty-network-no-service-intent-not-os-enforced"
    ):
        _reject(1, "execution runtime policy drifted")
    registry = _component_registry(manifest)
    if manifest["component_registry_sha256"] != _sha(_canonical(registry)):
        _reject(1, "component-registry digest is not reproducible")
    if require_committed:
        try:
            relative = path.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            _reject(1, "committed execution manifest is outside the repository")
        if _git("cat-file", "-t", f"HEAD:{relative}").decode().strip() != "blob":
            _reject(1, "execution manifest is not a HEAD blob")
        if _git("show", f"HEAD:{relative}") != raw:
            _reject(1, "execution manifest differs from the HEAD blob")
        for name, identity in sources.items():
            committed_blob = _git("rev-parse", f"HEAD:{identity['path']}").decode().strip()
            if committed_blob != identity["blob"]:
                _reject(
                    1,
                    "manifest source is not the exact HEAD blob",
                    source=name,
                )
    return manifest


def _stream(
    factory: KeyedRNGFactory, *, organ: str, component: str, operation: str
) -> tuple[dict[str, Any], np.random.Generator]:
    descriptor, generator = factory.stream(
        organ,
        ARM,
        0,
        0,
        component=component,
        operation=operation,
        sample=0,
    )
    if descriptor["key"]["algorithm_id"] != RNG_ID:
        _reject(1, "keyed RNG algorithm identity drifted")
    return descriptor, generator


def _regenerate(root_seed: int) -> dict[str, Any]:
    factory = KeyedRNGFactory(root_seed)
    coupling_descriptor, coupling_rng = _stream(
        factory,
        organ="BODY",
        component="C0",
        operation="substrate_runtime_coupling",
    )
    raw = coupling_rng.random((NODES, NODES))
    K0 = np.ascontiguousarray((raw + raw.T) / 2.0, dtype=np.float64)
    np.fill_diagonal(K0, 0.0)
    phase_descriptor, phase_rng = _stream(
        factory,
        organ="BODY",
        component="C0",
        operation="substrate_initial_phase",
    )
    initial_phase = np.ascontiguousarray(
        phase_rng.uniform(-math.pi, math.pi, size=NODES), dtype=np.float64
    )
    correct_descriptor, correct_rng = _stream(
        factory,
        organ="WORLD",
        component="C2",
        operation="retention_v1_4_correct_pattern_bank",
    )
    wrong_descriptor, wrong_rng = _stream(
        factory,
        organ="WORLD",
        component="C2",
        operation="retention_v1_4_wrong_pattern_bank",
    )
    mask_descriptor, mask_rng = _stream(
        factory,
        organ="RETENTION",
        component="C2",
        operation="retention_v1_4_write_mask_55",
    )
    cue_descriptor, cue_rng = _stream(
        factory,
        organ="WORLD",
        component="C4",
        operation="retention_v1_4_cue_masks_120",
    )
    schedule_descriptor, schedule_rng = _stream(
        factory,
        organ="WORLD",
        component="C4",
        operation="retention_v1_4_class_schedule_120",
    )
    correct_bank = np.ascontiguousarray(
        correct_rng.uniform(-np.pi, np.pi, size=(PATTERNS, NODES)),
        dtype=np.float64,
    )
    wrong_bank = np.ascontiguousarray(
        wrong_rng.uniform(-np.pi, np.pi, size=(PATTERNS, NODES)),
        dtype=np.float64,
    )
    universe = tuple((i, j) for i in range(NODES) for j in range(i + 1, NODES))
    selected = np.ascontiguousarray(
        mask_rng.choice(276, size=MASK_PAIRS, replace=False, shuffle=True),
        dtype=np.int64,
    )
    pair_mask = tuple(sorted(universe[int(index)] for index in selected))
    cues = tuple(
        tuple(
            int(index)
            for index in np.sort(
                np.ascontiguousarray(
                    cue_rng.choice(
                        NODES, size=CUE_SITES, replace=False, shuffle=True
                    ),
                    dtype=np.int64,
                )
            )
        )
        for _ in range(TRIALS)
    )
    schedule = np.ascontiguousarray(
        schedule_rng.permutation(
            np.repeat(np.arange(PATTERNS, dtype=np.int64), 20)
        ),
        dtype=np.int64,
    )
    cue_objects = []
    unseen_objects = []
    class_objects = []
    for trial, (indices, raw_class) in enumerate(zip(cues, schedule)):
        class_id = int(raw_class)
        unseen = [index for index in range(NODES) if index not in indices]
        cue_objects.append(
            {
                "trial_index": trial,
                "indices": list(indices),
                "phases": [float(correct_bank[class_id, index]) for index in indices],
            }
        )
        unseen_objects.append({"trial_index": trial, "indices": unseen})
        class_objects.append({"trial_index": trial, "class_id": class_id})
    descriptors = {
        "coupling": coupling_descriptor,
        "initial_phase": phase_descriptor,
        "correct_bank": correct_descriptor,
        "wrong_bank": wrong_descriptor,
        "pair_mask": mask_descriptor,
        "cue_masks": cue_descriptor,
        "class_schedule": schedule_descriptor,
    }
    if len({descriptor["stream_id"] for descriptor in descriptors.values()}) != 7:
        _reject(1, "the seven regenerated stream identifiers are not distinct")
    return {
        "descriptors": descriptors,
        "K0": K0,
        "initial_phase": initial_phase,
        "correct_bank": correct_bank,
        "wrong_bank": wrong_bank,
        "pair_mask": pair_mask,
        "cue_objects": cue_objects,
        "unseen_objects": unseen_objects,
        "class_objects": class_objects,
    }


def _normalized_hebbian(bank: np.ndarray, pair_mask: tuple[tuple[int, int], ...]) -> np.ndarray:
    raw = np.zeros((NODES, NODES), dtype=np.float64)
    with np.errstate(over="raise", invalid="raise"):
        for i, j in pair_mask:
            value = float(
                np.sum(np.cos(bank[:, i] - bank[:, j]), dtype=np.float64)
                / PATTERNS
            )
            raw[i, j] = value
            raw[j, i] = value
        norm = float(np.linalg.norm(raw, ord="fro"))
    if not math.isfinite(norm) or norm == 0.0:
        _reject(1, "regenerated Hebbian proposal has no finite norm")
    return np.ascontiguousarray(raw / norm, dtype=np.float64)


def _capacity(base: np.ndarray, proposal: np.ndarray) -> float:
    norm_cap = MAX_WRITE_FRACTION * float(np.linalg.norm(base, ord="fro"))
    entry_cap = MAX_ENTRY_WRITE / float(np.max(np.abs(proposal)))
    negative = proposal < 0.0
    nonnegative_cap = (
        float(np.min(base[negative] / (-proposal[negative])))
        if np.any(negative)
        else math.inf
    )
    result = min(norm_cap, entry_cap, nonnegative_cap)
    if not math.isfinite(result) or result <= 0.0:
        _reject(1, "regenerated proposal has no finite positive dose")
    return result


def _construct_carriers(K0: np.ndarray, U: np.ndarray, Uw: np.ndarray) -> dict[str, Any]:
    a_max = min(_capacity(K0, U), _capacity(K0, Uw))
    a = float(np.nextafter(np.float64(a_max), np.float64(0.0)))
    K = np.ascontiguousarray(K0 + a * U, dtype=np.float64)
    Kw = np.ascontiguousarray(K0 + a * Uw, dtype=np.float64)
    for label, carrier in (("K", K), ("Kw", Kw)):
        if (
            not np.all(np.isfinite(carrier))
            or np.any(carrier < 0.0)
            or not np.array_equal(carrier, carrier.T)
            or np.any(np.diag(carrier) != 0.0)
        ):
            _reject(1, "regenerated carrier violates reciprocal geometry", carrier=label)
    return {"a_max": a_max, "a": a, "K": K, "Kw": Kw}


def _lipschitz(coupling: np.ndarray) -> float:
    off_diagonal = np.array(coupling, dtype=np.float64, copy=True)
    np.fill_diagonal(off_diagonal, 0.0)
    bound = math.sqrt(2.0) * float(
        np.sum(np.abs(off_diagonal), dtype=np.float64)
    )
    if not math.isfinite(bound) or bound <= 0.0:
        _reject(2, "regenerated coupling has no finite positive Lipschitz bound")
    return bound


def _runtime_drift(phase: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    with np.errstate(over="raise", invalid="raise"):
        result = np.sum(
            coupling * np.sin(phase[np.newaxis, :] - phase[:, np.newaxis]),
            axis=1,
            dtype=np.float64,
        )
    if not np.all(np.isfinite(result)):
        _reject(2, "regenerated BODY drift is non-finite")
    return np.ascontiguousarray(result, dtype=np.float64)


def _functional(coupling: np.ndarray, cue: Mapping[str, Any]) -> dict[str, Any]:
    indices = np.asarray(cue["indices"], dtype=np.int64)
    phases = np.asarray(cue["phases"], dtype=np.float64)
    phase = np.zeros(NODES, dtype=np.float64)
    phase[indices] = phases
    unseen = np.setdiff1d(
        np.arange(NODES, dtype=np.int64), indices, assume_unique=True
    )
    step_size = STEP_MULTIPLIER / _lipschitz(coupling)
    converged = False
    applied_steps = 0
    for applied_steps in range(1, FUNCTIONAL_MAX_STEPS + 1):
        differences = phase[np.newaxis, :] - phase[:, np.newaxis]
        drift = np.sum(
            coupling * np.sin(differences), axis=1, dtype=np.float64
        )
        update = step_size * drift[unseen]
        nxt = np.array(phase, copy=True)
        nxt[unseen] = phase[unseen] + update
        nxt[indices] = phases
        if not np.all(np.isfinite(nxt)):
            _reject(2, "regenerated functional read is non-finite")
        phase = nxt
        if float(np.max(np.abs(update))) < FUNCTIONAL_TOLERANCE:
            converged = True
            break
    return {
        "applied_steps": applied_steps,
        "converged": converged,
        "prediction": [float(item) for item in phase.tolist()],
    }


def _direct(coupling: np.ndarray, cue: Mapping[str, Any]) -> dict[str, Any]:
    indices = np.asarray(cue["indices"], dtype=np.int64)
    phases = np.asarray(cue["phases"], dtype=np.float64)
    prediction = np.zeros(NODES, dtype=np.float64)
    prediction[indices] = phases
    phasors = np.exp(1j * phases)
    for site in range(NODES):
        if site in indices:
            continue
        z = np.sum(coupling[site, indices] * phasors)
        prediction[site] = math.atan2(float(np.imag(z)), float(np.real(z)))
    return {
        "applied_steps": 0,
        "converged": True,
        "prediction": [float(item) for item in prediction.tolist()],
    }


def _theta(phase: np.ndarray) -> dict[str, Any]:
    return {
        "applied_steps": 0,
        "converged": True,
        "prediction": [float(item) for item in phase.tolist()],
    }


def _terminal_score(
    output: Mapping[str, Any],
    bank: np.ndarray,
    class_entry: Mapping[str, Any],
    unseen: Mapping[str, Any],
    *,
    functional: bool,
) -> dict[str, Any]:
    prediction = np.ascontiguousarray(output["prediction"], dtype=np.float64)
    indices = np.asarray(unseen["indices"], dtype=np.int64)
    similarities = np.mean(
        np.cos(prediction[indices] - bank[:, indices]),
        axis=1,
        dtype=np.float64,
    )
    predicted = int(np.argmax(similarities))
    converged = bool(output["converged"])
    return {
        "trial_index": unseen["trial_index"],
        "true_class": class_entry["class_id"],
        "predicted_class": predicted,
        "success": bool(
            predicted == class_entry["class_id"] and (converged or not functional)
        ),
        "reader_converged": converged,
    }


class _Events:
    """Independent structural walk plus exact grammar cursor."""

    def __init__(self, record: Mapping[str, Any]) -> None:
        events = record.get("events")
        run_id = record.get("run_id")
        nonce = record.get("process_nonce")
        if not isinstance(events, list) or len(events) != 6262:
            _reject(1, "record does not contain exactly 6262 events")
        if type(run_id) is not str or HEX64.fullmatch(run_id) is None:
            _reject(1, "record run identity is malformed")
        if type(nonce) is not str or HEX64.fullmatch(nonce) is None:
            _reject(1, "record process nonce is malformed")
        self.events = events
        self.run_id = run_id
        self.nonce = nonce
        self.cursor = 0
        self.by_id: dict[str, dict[str, Any]] = {}
        cells: dict[tuple[str, str], dict[str, Any]] = {}
        consumed: set[str] = set()
        previous: str | None = None
        for index, event in enumerate(events):
            if not isinstance(event, dict):
                _reject(1, "event is not an object", index=index)
            event_id = event.get("event_id")
            if type(event_id) is not str or event_id in self.by_id:
                _reject(1, "event ID is missing or duplicated", index=index)
            core = {key: value for key, value in event.items() if key != "event_id"}
            if event_id != _sha(_canonical(core)):
                _reject(1, "event ID does not reseal its content", index=index)
            if (
                event.get("schema_version") != 1
                or event.get("run_id") != run_id
                or event.get("process_nonce") != nonce
                or event.get("index") != index
                or event.get("sequence_parent") != previous
            ):
                _reject(1, "event sequence identity is invalid", index=index)
            organ = event.get("organ")
            key = event.get("state_key")
            payload = event.get("payload")
            parents = event.get("data_parents")
            if not isinstance(payload, dict) or not isinstance(parents, list):
                _reject(1, "event payload or parents are malformed", index=index)
            if event.get("kind") == "state_write":
                if set(payload) != {"value", "value_sha256", "version", "stream_id"}:
                    _reject(1, "write payload has unexpected fields", index=index)
                if payload["value_sha256"] != _sha(_canonical(payload["value"])):
                    _reject(1, "write value digest mismatch", index=index)
                if HEX64.fullmatch(str(payload.get("stream_id"))) is None:
                    _reject(1, "write stream ID is malformed", index=index)
                prior = cells.get((organ, key))
                expected_version = 1 if prior is None else prior["version"] + 1
                expected_parent = None if prior is None else prior["event_id"]
                if (
                    payload.get("version") != expected_version
                    or event.get("state_parent") != expected_parent
                ):
                    _reject(1, "write state lineage mismatch", index=index)
                roles: set[str] = set()
                for parent in parents:
                    if not isinstance(parent, dict) or set(parent) != {
                        "role",
                        "read_event_id",
                    }:
                        _reject(1, "write parent schema is malformed", index=index)
                    role = parent["role"]
                    read_id = parent["read_event_id"]
                    source = self.by_id.get(read_id)
                    if (
                        type(role) is not str
                        or not role
                        or role in roles
                        or read_id in consumed
                        or source is None
                        or source.get("kind") != "state_read"
                        or source.get("organ") != organ
                    ):
                        _reject(1, "write does not consume one unique local read", index=index)
                    roles.add(role)
                    consumed.add(read_id)
                cells[(organ, key)] = {
                    "value": payload["value"],
                    "value_sha256": payload["value_sha256"],
                    "version": payload["version"],
                    "event_id": event_id,
                }
            elif event.get("kind") == "state_read":
                if set(payload) != {
                    "owner",
                    "key",
                    "value",
                    "value_sha256",
                    "version",
                    "source_write_event_id",
                }:
                    _reject(1, "read payload has unexpected fields", index=index)
                cell = cells.get((payload["owner"], payload["key"]))
                if cell is None or (
                    key != f"{payload['owner']}.{payload['key']}"
                    or event.get("state_parent") is not None
                    or parents
                    != [{"role": "source", "write_event_id": cell["event_id"]}]
                    or payload["source_write_event_id"] != cell["event_id"]
                    or payload["version"] != cell["version"]
                    or payload["value_sha256"] != cell["value_sha256"]
                    or payload["value"] != cell["value"]
                ):
                    _reject(1, "read-from provenance mismatch", index=index)
            else:
                _reject(1, "unknown event kind", index=index)
            self.by_id[event_id] = event
            previous = event_id
        read_ids = {
            event_id
            for event_id, event in self.by_id.items()
            if event["kind"] == "state_read"
        }
        if consumed != read_ids:
            _reject(1, "not every read is consumed exactly once")
        snapshot = {
            owner: {
                key: {
                    "value": cell["value"],
                    "value_sha256": cell["value_sha256"],
                    "version": cell["version"],
                    "write_event_id": cell["event_id"],
                }
                for (cell_owner, key), cell in sorted(cells.items())
                if cell_owner == owner
            }
            for owner in ("BODY", "RETENTION", "WORLD")
        }
        if record.get("state") != snapshot:
            _reject(1, "display state is not the exact terminal event projection")

    def write(
        self,
        owner: str,
        key: str,
        clock: str,
        value: Any,
        stream_id: str,
        parents: Mapping[str, dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        event = self._next("state_write", owner, key, clock)
        expected_parents = [
            {"role": role, "read_event_id": read["event_id"]}
            for role, read in sorted((parents or {}).items())
        ]
        if (
            event["payload"]["value"] != _jsonable(value)
            or event["payload"]["stream_id"] != stream_id
            or event["data_parents"] != expected_parents
        ):
            _reject(2, "write disagrees with regeneration or exact parents", key=key)
        return event

    def read(
        self, requester: str, owner: str, key: str, clock: str
    ) -> dict[str, Any]:
        return self._next("state_read", requester, f"{owner}.{key}", clock)

    def _next(self, kind: str, organ: str, key: str, clock: str) -> dict[str, Any]:
        if self.cursor >= len(self.events):
            _reject(2, "event trace ended before the frozen grammar")
        event = self.events[self.cursor]
        if (
            event.get("kind") != kind
            or event.get("organ") != organ
            or event.get("state_key") != key
            or event.get("clock") != clock
        ):
            _reject(
                2,
                "event does not occupy its frozen grammar position",
                index=self.cursor,
                expected=[kind, organ, key, clock],
                actual=[
                    event.get("kind"),
                    event.get("organ"),
                    event.get("state_key"),
                    event.get("clock"),
                ],
            )
        self.cursor += 1
        return event


class _Receipts:
    def __init__(self, record: Mapping[str, Any], manifest: Mapping[str, Any]) -> None:
        receipts = record.get("process_receipts")
        if not isinstance(receipts, list) or len(receipts) != 602:
            _reject(1, "record does not contain exactly 602 process receipts")
        self.receipts = receipts
        self.cursor = 0
        self.run_id = record["run_id"]
        self.manifest = manifest
        self.pids: set[int] = set()

    def expect(
        self,
        *,
        kind: str,
        arm: str,
        trial_index: int | None,
        request: Mapping[str, Any],
        output: Mapping[str, Any],
        output_event_id: str,
    ) -> None:
        if self.cursor >= len(self.receipts):
            _reject(2, "process receipt sequence ended early")
        receipt = self.receipts[self.cursor]
        if not isinstance(receipt, dict):
            _reject(2, "process receipt is not an object", ordinal=self.cursor)
        required = {
            "invocation_id",
            "ordinal",
            "kind",
            "arm",
            "trial_index",
            "pid",
            "argv",
            "cwd",
            "environment",
            "stdin_utf8",
            "stdin_sha256",
            "stdout_utf8",
            "stdout_sha256",
            "stderr_utf8",
            "returncode",
            "component_source_sha256",
            "output_event_id",
            "receipt_sha256",
        }
        if set(receipt) != required:
            _reject(2, "process receipt has unexpected fields", ordinal=self.cursor)
        stdin = _canonical(request) + b"\n"
        stdout = _canonical(output) + b"\n"
        input_sha = _sha(stdin)
        invocation_id = _sha(
            _canonical(
                {
                    "run_id": self.run_id,
                    "ordinal": self.cursor,
                    "kind": kind,
                    "arm": arm,
                    "trial_index": trial_index,
                    "stdin_sha256": input_sha,
                }
            )
        )
        runtime = self.manifest["runtime"]
        pid = receipt["pid"]
        expected = {
            "invocation_id": invocation_id,
            "ordinal": self.cursor,
            "kind": kind,
            "arm": arm,
            "trial_index": trial_index,
            "argv": runtime[f"{kind}_argv"],
            "cwd": runtime["cwd"],
            "environment": runtime["environment"],
            "stdin_utf8": stdin.decode("utf-8"),
            "stdin_sha256": input_sha,
            "stdout_utf8": stdout.decode("utf-8"),
            "stdout_sha256": _sha(stdout),
            "stderr_utf8": "",
            "returncode": 0,
            "component_source_sha256": self.manifest["sources"][
                f"retention_{kind}"
            ]["sha256"],
            "output_event_id": output_event_id,
        }
        for key, value in expected.items():
            if receipt.get(key) != value:
                _reject(
                    2,
                    "process receipt disagrees with independent recomputation",
                    ordinal=self.cursor,
                    field=key,
                )
        if type(pid) is not int or pid <= 0 or pid in self.pids:
            _reject(2, "process identity is malformed or reused", ordinal=self.cursor)
        self.pids.add(pid)
        core = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
        if receipt["receipt_sha256"] != _sha(_canonical(core)):
            _reject(2, "process receipt digest mismatch", ordinal=self.cursor)
        self.cursor += 1


def _validate_record_envelope(record: Mapping[str, Any], manifest: Mapping[str, Any]) -> None:
    root_seed = record.get("root_seed")
    if type(root_seed) is not int or root_seed < 0:
        _reject(1, "record root seed is malformed")
    binding_sha = record["implementation_manifest"]["sha256"]
    expected_run = _sha(
        _canonical(
            {
                "kind": RECORD_KIND,
                "root_seed": root_seed,
                "manifest_sha256": binding_sha,
                "arm": ARM,
            }
        )
    )
    if (
        record.get("schema_version") != 1
        or record.get("kind") != RECORD_KIND
        or record.get("seam_id") != SEAM_ID
        or record.get("authority") != AUTHORITY
        or record.get("run_id") != expected_run
    ):
        _reject(1, "record kind or run identity is not reproducible")
    protocol = record.get("protocol")
    expected_protocol = {
        "arm": ARM,
        "nodes": NODES,
        "patterns": PATTERNS,
        "trials": TRIALS,
        "delay_steps": DELAY_STEPS,
        "body_direction": "descend",
        "body_allow_unstable_step": False,
    }
    if not isinstance(protocol, dict) or any(
        protocol.get(key) != value for key, value in expected_protocol.items()
    ):
        _reject(1, "record protocol identity drifted")
    if record.get("rng_descriptors") is None:
        _reject(1, "record omits RNG descriptors")
    expected_clocks = {
        "BODY": ["C0", "C2", "C4"],
        "RETENTION": ["C2", "C4"],
        "WORLD": ["C2", "C4", "C5"],
    }
    if record.get("organ_clocks") != expected_clocks:
        _reject(1, "record organ-clock schedule drifted")
    expected_grants = [
        {"owner": "WORLD", "key": "correct_bank", "requester": "RETENTION", "clock": "C2"},
        {"owner": "WORLD", "key": "wrong_bank", "requester": "RETENTION", "clock": "C2"},
        {"owner": "RETENTION", "key": "U", "requester": "BODY", "clock": "C2"},
        {"owner": "RETENTION", "key": "Uw", "requester": "BODY", "clock": "C2"},
        {"owner": "BODY", "key": "K", "requester": "RETENTION", "clock": "C4"},
        {"owner": "BODY", "key": "K0", "requester": "RETENTION", "clock": "C4"},
        {"owner": "BODY", "key": "Kw", "requester": "RETENTION", "clock": "C4"},
        {"owner": "BODY", "key": "phase", "requester": "RETENTION", "clock": "C4"},
    ]
    for trial in range(TRIALS):
        expected_grants.append(
            {
                "owner": "WORLD",
                "key": f"cue.{trial:03d}",
                "requester": "RETENTION",
                "clock": "C4",
            }
        )
        for arm in ARMS:
            expected_grants.append(
                {
                    "owner": "RETENTION",
                    "key": f"output.{trial:03d}.{arm}",
                    "requester": "WORLD",
                    "clock": "C5",
                }
            )
    expected_grants.sort(
        key=lambda item: (
            item["requester"], item["owner"], item["key"], item["clock"]
        )
    )
    if record.get("read_grants") != expected_grants:
        _reject(1, "record cross-organ grant set drifted")
    if record.get("counts") != {
        "events": 6262,
        "writes": 1770,
        "reads": 4492,
        "writer_processes": 2,
        "reader_processes": 600,
    }:
        _reject(1, "record count declaration drifted")
    events = record.get("events")
    if record.get("trace_sha256") != _sha(_canonical(events)):
        _reject(1, "record trace digest mismatch")
    record_sha = record.get("record_sha256")
    core = {key: value for key, value in record.items() if key != "record_sha256"}
    if record_sha != _sha(_canonical(core)):
        _reject(1, "record digest mismatch")
    if record["implementation_manifest"].get("component_registry_sha256") != manifest.get(
        "component_registry_sha256"
    ):
        _reject(1, "record and manifest component registry identities disagree")


def _replay(record: Mapping[str, Any], manifest: Mapping[str, Any]) -> dict[str, Any]:
    _validate_record_envelope(record, manifest)
    inputs = _regenerate(record["root_seed"])
    if record["rng_descriptors"] != _jsonable(inputs["descriptors"]):
        _reject(1, "recorded RNG descriptors do not regenerate from the root seed")
    events = _Events(record)
    receipts = _Receipts(record, manifest)
    descriptors = inputs["descriptors"]

    events.write(
        "WORLD",
        "correct_bank",
        "C2",
        {"patterns": _matrix_rows(inputs["correct_bank"])},
        descriptors["correct_bank"]["stream_id"],
    )
    events.write(
        "WORLD",
        "wrong_bank",
        "C2",
        {"patterns": _matrix_rows(inputs["wrong_bank"])},
        descriptors["wrong_bank"]["stream_id"],
    )
    for trial in range(TRIALS):
        events.write(
            "WORLD",
            f"cue.{trial:03d}",
            "C4",
            inputs["cue_objects"][trial],
            descriptors["cue_masks"]["stream_id"],
        )
        events.write(
            "WORLD",
            f"unseen.{trial:03d}",
            "C4",
            inputs["unseen_objects"][trial],
            descriptors["cue_masks"]["stream_id"],
        )
        events.write(
            "WORLD",
            f"class.{trial:03d}",
            "C4",
            inputs["class_objects"][trial],
            descriptors["class_schedule"]["stream_id"],
        )
    events.write(
        "BODY",
        "K0",
        "C0",
        {"matrix": _matrix_rows(inputs["K0"])},
        descriptors["coupling"]["stream_id"],
    )
    events.write(
        "RETENTION",
        "pair_mask",
        "C2",
        {"pairs": [list(pair) for pair in inputs["pair_mask"]]},
        descriptors["pair_mask"]["stream_id"],
    )
    registry = _component_registry(manifest)
    events.write(
        "RETENTION",
        "component_registry",
        "C2",
        registry,
        manifest["component_registry_sha256"],
    )

    U = _normalized_hebbian(inputs["correct_bank"], inputs["pair_mask"])
    Uw = _normalized_hebbian(inputs["wrong_bank"], inputs["pair_mask"])
    for label, bank_key, proposal_key, proposal, bank in (
        ("correct", "correct_bank", "U", U, inputs["correct_bank"]),
        ("wrong", "wrong_bank", "Uw", Uw, inputs["wrong_bank"]),
    ):
        bank_read = events.read("RETENTION", "WORLD", bank_key, "C2")
        mask_read = events.read("RETENTION", "RETENTION", "pair_mask", "C2")
        registry_read = events.read(
            "RETENTION", "RETENTION", "component_registry", "C2"
        )
        request = {
            "bank": _matrix_rows(bank),
            "dimensions": {"nodes": NODES, "patterns": PATTERNS},
            "mask": [list(pair) for pair in inputs["pair_mask"]],
        }
        output = {"proposal": _matrix_rows(proposal)}
        ordinal = receipts.cursor
        invocation = _sha(
            _canonical(
                {
                    "run_id": record["run_id"],
                    "ordinal": ordinal,
                    "kind": "writer",
                    "arm": f"proposal_{label}",
                    "trial_index": None,
                    "stdin_sha256": _sha(_canonical(request) + b"\n"),
                }
            )
        )
        write = events.write(
            "RETENTION",
            proposal_key,
            "C2",
            output,
            invocation,
            {
                "bank" if label == "correct" else "wrong_bank": bank_read,
                "mask": mask_read,
                "component_registry": registry_read,
            },
        )
        receipts.expect(
            kind="writer",
            arm=f"proposal_{label}",
            trial_index=None,
            request=request,
            output=output,
            output_event_id=write["event_id"],
        )

    carriers = _construct_carriers(inputs["K0"], U, Uw)
    for carrier_key in ("K", "Kw"):
        k0_read = events.read("BODY", "BODY", "K0", "C2")
        u_read = events.read("BODY", "RETENTION", "U", "C2")
        uw_read = events.read("BODY", "RETENTION", "Uw", "C2")
        events.write(
            "BODY",
            carrier_key,
            "C2",
            {
                "matrix": _matrix_rows(carriers[carrier_key]),
                "common_dose": carriers["a"],
            },
            _derived_stream_id(
                "carrier",
                carrier_key,
                k0_read["payload"]["value_sha256"],
                u_read["payload"]["value_sha256"],
                uw_read["payload"]["value_sha256"],
            ),
            {
                "base_coupling": k0_read,
                "correct_proposal": u_read,
                "wrong_proposal": uw_read,
            },
        )

    phase = np.array(inputs["initial_phase"], dtype=np.float64, copy=True)
    events.write(
        "BODY",
        "phase",
        "C0",
        {"step_index": 0, "phase": [float(item) for item in phase.tolist()]},
        descriptors["initial_phase"]["stream_id"],
    )
    K = carriers["K"]
    step_size = 0.5 / _lipschitz(K)
    if record["protocol"].get("body_step_size") != step_size:
        _reject(2, "recorded BODY step size does not regenerate")
    for step in range(1, DELAY_STEPS + 1):
        phase_read = events.read("BODY", "BODY", "phase", "C4")
        coupling_read = events.read("BODY", "BODY", "K", "C4")
        phase = np.ascontiguousarray(
            phase + step_size * _runtime_drift(phase, K), dtype=np.float64
        )
        events.write(
            "BODY",
            "phase",
            "C4",
            {"step_index": step, "phase": [float(item) for item in phase.tolist()]},
            _derived_stream_id(
                "body_step",
                step,
                phase_read["payload"]["value_sha256"],
                coupling_read["payload"]["value_sha256"],
            ),
            {"previous_state": phase_read, "coupling": coupling_read},
        )

    outputs: list[tuple[int, str, dict[str, Any], dict[str, Any]]] = []
    for trial in range(TRIALS):
        cue = inputs["cue_objects"][trial]
        for arm in ARMS:
            registry_read = events.read(
                "RETENTION", "RETENTION", "component_registry", "C4"
            )
            if arm == "theta_snapshot":
                phase_read = events.read("RETENTION", "BODY", "phase", "C4")
                request = {
                    "constants": PUBLIC_CONSTANTS,
                    "decoder": "theta",
                    "payload": {"theta": [float(item) for item in phase.tolist()]},
                }
                output = _theta(phase)
                parents = {
                    "final_phase": phase_read,
                    "component_registry": registry_read,
                }
            else:
                carrier_key = {
                    "correct_functional": "K",
                    "correct_direct": "K",
                    "no_write_functional": "K0",
                    "wrong_content_functional": "Kw",
                }[arm]
                coupling_read = events.read(
                    "RETENTION", "BODY", carrier_key, "C4"
                )
                cue_read = events.read(
                    "RETENTION", "WORLD", f"cue.{trial:03d}", "C4"
                )
                decoder = "direct" if arm == "correct_direct" else "functional"
                coupling = {"K": K, "K0": inputs["K0"], "Kw": carriers["Kw"]}[
                    carrier_key
                ]
                request = {
                    "constants": PUBLIC_CONSTANTS,
                    "decoder": decoder,
                    "payload": {
                        "coupling": _matrix_rows(coupling),
                        "cue": {"indices": cue["indices"], "phases": cue["phases"]},
                    },
                }
                output = (
                    _direct(coupling, cue)
                    if decoder == "direct"
                    else _functional(coupling, cue)
                )
                parents = {
                    "coupling": coupling_read,
                    "cue": cue_read,
                    "component_registry": registry_read,
                }
            ordinal = receipts.cursor
            invocation = _sha(
                _canonical(
                    {
                        "run_id": record["run_id"],
                        "ordinal": ordinal,
                        "kind": "reader",
                        "arm": arm,
                        "trial_index": trial,
                        "stdin_sha256": _sha(_canonical(request) + b"\n"),
                    }
                )
            )
            write = events.write(
                "RETENTION",
                f"output.{trial:03d}.{arm}",
                "C4",
                output,
                invocation,
                parents,
            )
            receipts.expect(
                kind="reader",
                arm=arm,
                trial_index=trial,
                request=request,
                output=output,
                output_event_id=write["event_id"],
            )
            outputs.append((trial, arm, output, write))

    successes = {arm: 0 for arm in ARMS}
    nonconverged = {arm: 0 for arm in ARMS}
    for trial, arm, output, _write in outputs:
        output_read = events.read(
            "WORLD", "RETENTION", f"output.{trial:03d}.{arm}", "C5"
        )
        bank_read = events.read("WORLD", "WORLD", "correct_bank", "C5")
        class_read = events.read(
            "WORLD", "WORLD", f"class.{trial:03d}", "C5"
        )
        unseen_read = events.read(
            "WORLD", "WORLD", f"unseen.{trial:03d}", "C5"
        )
        score = _terminal_score(
            output,
            inputs["correct_bank"],
            inputs["class_objects"][trial],
            inputs["unseen_objects"][trial],
            functional=arm.endswith("functional"),
        )
        if score["success"]:
            successes[arm] += 1
        if arm.endswith("functional") and not output["converged"]:
            nonconverged[arm] += 1
        events.write(
            "WORLD",
            f"score.{trial:03d}.{arm}",
            "C5",
            {"arm": arm, **score},
            _derived_stream_id(
                "score",
                arm,
                trial,
                output_read["payload"]["value_sha256"],
                bank_read["payload"]["value_sha256"],
                class_read["payload"]["value_sha256"],
                unseen_read["payload"]["value_sha256"],
            ),
            {
                "reader_output": output_read,
                "truth_bank": bank_read,
                "class_entry": class_read,
                "unseen_mask": unseen_read,
            },
        )
    if events.cursor != len(events.events) or receipts.cursor != len(receipts.receipts):
        _reject(2, "record contains data outside the frozen event/process grammar")
    return {
        "events_replayed": events.cursor,
        "processes_replayed": receipts.cursor,
        "successes": successes,
        "nonconverged": nonconverged,
        "body_final_phase_sha256": _sha(np.ascontiguousarray(phase).tobytes()),
    }


def two_stage_replay(
    record: Mapping[str, Any],
    manifest_path: Path,
    *,
    require_committed_manifest: bool = True,
) -> dict[str, Any]:
    """Return an explicit acceptance/rejection object; never raise on mismatch."""

    try:
        manifest = _load_manifest(
            manifest_path, record, require_committed=require_committed_manifest
        )
        detail = _replay(record, manifest)
    except RetentionReplayRejection as rejection:
        return {
            "replay_id": REPLAY_ID,
            "accepted": False,
            "rejected_at_stage": rejection.stage,
            "reason": rejection.reason,
            "detail": rejection.detail,
        }
    except (FloatingPointError, OverflowError, ValueError, TypeError, KeyError) as error:
        return {
            "replay_id": REPLAY_ID,
            "accepted": False,
            "rejected_at_stage": 2,
            "reason": "replay computation refused malformed or non-finite input",
            "detail": {"error": str(error), "type": type(error).__name__},
        }
    return {
        "replay_id": REPLAY_ID,
        "accepted": True,
        "rejected_at_stage": None,
        "reason": "",
        "detail": detail,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--allow-uncommitted-fixture-manifest", action="store_true")
    arguments = parser.parse_args(argv)
    record = _strict_json(arguments.record.read_bytes(), "retention record")
    verdict = two_stage_replay(
        record,
        arguments.manifest,
        require_committed_manifest=not arguments.allow_uncommitted_fixture_manifest,
    )
    print(json.dumps(verdict, allow_nan=False, indent=2, sort_keys=True))
    return 0 if verdict["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
