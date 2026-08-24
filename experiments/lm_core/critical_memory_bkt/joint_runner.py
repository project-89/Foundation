#!/usr/bin/env python3
"""Fail-closed one-shot runner for the joint spatial-temporal BKT study.

The executable has three surfaces:

* ``project`` reports exact frozen work/storage counts and never constructs RNG;
* ``preflight`` validates external authorization and lease, but spends nothing;
* ``execute`` validates the same gate, atomically spends the one-shot lease,
  claims an absent output volume, then runs the frozen cohort.

There is intentionally no seed, pilot, resume, retry, overwrite, threshold, or
window argument.  Numerical helpers remain importable for synthetic unit tests,
but the CLI can never enter simulation without a Candidate-sealed execution
request, an external COMPLETE engineering authorization Decision, an exact
execution-ready scientific Candidate, and a matching trusted executor lease.
"""

from __future__ import annotations

import argparse
from array import array
import datetime as dt
import hashlib
import json
import math
import os
import re
import stat
import struct
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping, Sequence

try:
    from . import check_prereg
    from . import joint_analysis
except ImportError:  # direct ``python path/to/joint_runner.py`` execution
    import check_prereg  # type: ignore[no-redef]
    import joint_analysis  # type: ignore[no-redef]


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))
from experiments.lm_core.command_center import work_objects as living_mind_work_objects
RUNNER_RELATIVE = "experiments/lm_core/critical_memory_bkt/joint_runner.py"
VALIDATOR_RELATIVE = "experiments/lm_core/critical_memory_bkt/validate_result.py"
CONTRACT_RELATIVE = "experiments/lm_core/critical_memory_bkt/implementation_contract.json"
PREREG_RELATIVE = "experiments/lm_core/critical_memory_bkt/joint_prereg.json"
PREREG_SCHEMA_RELATIVE = "experiments/lm_core/critical_memory_bkt/joint_prereg.schema.json"
AUTHORIZATION_SCHEMA_RELATIVE = "experiments/lm_core/critical_memory_bkt/execution_authorization.schema.json"
CHECKER_RELATIVE = "experiments/lm_core/critical_memory_bkt/check_prereg.py"
ANALYSIS_RELATIVE = "experiments/lm_core/critical_memory_bkt/joint_analysis.py"
V2_CLOSURE_RELATIVES = (
    "experiments/lm_core/command_center/work_objects.py",
    "program/living_mind/work_spec.schema.json",
    "program/living_mind/candidate.schema.json",
    "program/living_mind/review.schema.json",
    "program/living_mind/run_receipt.schema.json",
    "program/living_mind/decision.schema.json",
    "program/living_mind/work_message.schema.json",
    "program/living_mind/work_activation.schema.json",
    "program/living_mind/work_cutover.schema.json",
    "program/living_mind/work_activation.json",
    "program/living_mind/work_cutover.json",
)

TRUSTED_AUTHORIZATION_PATH = Path("/run/foundation-executor/joint-bkt-authorization.json")
TRUSTED_CALIBRATION_RECEIPT_PATH = Path("/run/foundation-executor/joint-bkt-calibration-receipt.json")
TRUSTED_LEASE_PATH = Path("/run/foundation-executor/joint-bkt-lease.json")
TRUSTED_ENVIRONMENT_PATH = Path("/run/foundation-executor/environment.json")

AUTHORIZATION_VERSION = "critical-memory-bkt-execution-authorization-v1"
CALIBRATION_RECEIPT_VERSION = "critical-memory-bkt-pre-unblinding-calibration-receipt-v1"
LEASE_VERSION = "critical-memory-bkt-one-shot-lease-v1"
CHUNK_MAGIC = b"BKTCHUNK1\n"
ZERO_DIGEST = "0" * 64
HEX64 = re.compile(r"[0-9a-f]{64}")
WORK_ID = re.compile(r"lmw2-[0-9a-f]{32}")
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,159}")

SCIENCE_UNIT_SEEDS = (271, 277, 281, 283)
SCIENCE_ANALYSIS_SEEDS = tuple(range(99082001, 99082007))
SCIENCE_CALIBRATION_SEEDS = tuple(range(880001, 880011))
SCIENCE_TRAJECTORY_SEEDS = tuple(
    unit * 1000 + initialization * 100 + stream
    for unit in SCIENCE_UNIT_SEEDS
    for initialization in (0, 1)
    for stream in (1, 2)
)
AUTHORIZED_EXECUTION_SEEDS = frozenset(
    (*SCIENCE_TRAJECTORY_SEEDS, *SCIENCE_ANALYSIS_SEEDS[1:5])
)
FORBIDDEN_DEV_SEEDS = frozenset(
    (*SCIENCE_UNIT_SEEDS, *SCIENCE_ANALYSIS_SEEDS, *SCIENCE_CALIBRATION_SEEDS, *SCIENCE_TRAJECTORY_SEEDS)
)
PRIOR_LITERAL_SEEDS = frozenset({
    0,1,2,3,7,42,43,44,101,102,103,104,801,802,803,1001,1002,1003,
    1040,1070,1100,1160,1250,1401,1402,1403,1601,1602,1603,1604,9999,20260708,
})


class RunnerError(RuntimeError):
    """The scientific execution cannot proceed without weakening its contract."""


class PreflightRefusal(RunnerError):
    """Expected refusal before any science resource is touched."""


class _ScienceCapability:
    __slots__=("authorization_sha256",)

    def __init__(self,authorization_sha256: str) -> None:
        self.authorization_sha256=authorization_sha256


_ACTIVE_SCIENCE_CAPABILITIES: set[_ScienceCapability]=set()
_VALIDATED_EXECUTION_GATES: dict[int,tuple[object,str]]={}


def _gate_snapshot_sha256(gate: "ExecutionGate") -> str:
    return sha256_bytes(canonical_bytes({
        "authorization": gate.authorization,
        "authorization_sha256": gate.authorization_sha256,
        "lease": gate.lease,
        "authorization_work_spec": gate.authorization_work_spec,
        "scientific_work_spec": gate.scientific_work_spec,
        "authorization_candidate": gate.authorization_candidate,
        "scientific_candidate": gate.scientific_candidate,
        "decision": gate.decision,
        "calibration_receipt": gate.calibration_receipt,
        "prereg": gate.prereg,
        "contract": gate.contract,
        "output": str(gate.output),
    }))


def _issue_science_capability(gate: "ExecutionGate") -> _ScienceCapability:
    validated = _VALIDATED_EXECUTION_GATES.pop(id(gate), None)
    if (
        validated is None
        or validated[0] is not gate
        or validated[1] != _gate_snapshot_sha256(gate)
    ):
        raise PreflightRefusal(
            "science capability requires an unchanged freshly validated external execution gate"
        )
    capability=_ScienceCapability(gate.authorization_sha256)
    _ACTIVE_SCIENCE_CAPABILITIES.add(capability)
    return capability


def _revoke_science_capability(capability: _ScienceCapability) -> None:
    _ACTIVE_SCIENCE_CAPABILITIES.discard(capability)


def canonical_bytes(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=False,
            separators=(",", ":"),
            sort_keys=True,
        ).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise RunnerError(f"value is not canonical JSON: {error}") from error


def stable_v2_bytes(value: Mapping[str, Any]) -> bytes:
    try:
        return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    except (TypeError, ValueError) as error:
        raise RunnerError(f"v2 object is not stable JSON: {error}") from error


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _reject_constant(token: str) -> None:
    raise RunnerError(f"nonfinite JSON token is forbidden: {token}")


def _unique_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RunnerError(f"duplicate JSON key is forbidden: {key}")
        result[key] = value
    return result


def strict_json(raw: bytes, label: str, *, canonical_line: bool = False) -> dict[str, Any]:
    if canonical_line and (not raw.endswith(b"\n") or raw.count(b"\n") != 1):
        raise RunnerError(f"{label} must be exactly one JSON line")
    payload = raw[:-1] if canonical_line else raw
    try:
        value = json.loads(
            payload.decode("utf-8"),
            object_pairs_hook=_unique_pairs,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise RunnerError(f"{label} is not strict JSON: {error}") from error
    if not isinstance(value, dict):
        raise RunnerError(f"{label} must be a JSON object")
    if canonical_line and canonical_bytes(value) + b"\n" != raw:
        raise RunnerError(f"{label} is not a canonical JSON line")
    return value


def _exact_keys(value: Any, expected: set[str], label: str) -> Mapping[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise RunnerError(f"{label} has unexpected fields")
    return value


def _digest(value: Any, label: str) -> str:
    if not isinstance(value, str) or HEX64.fullmatch(value) is None:
        raise RunnerError(f"{label} is not a lowercase SHA-256 digest")
    return value


def _identifier(value: Any, label: str) -> str:
    if not isinstance(value, str) or IDENTIFIER.fullmatch(value) is None:
        raise RunnerError(f"{label} is not a bounded identifier")
    return value


def _file_identity(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    return {"path": str(path), "bytes": len(raw), "sha256": sha256_bytes(raw)}


def _literal_absolute_file_bytes(path: Path, label: str) -> bytes:
    """Read an absolute regular file only through nonsymlink ancestry."""
    if not path.is_absolute():
        raise RunnerError(f"{label} must be an absolute file")
    cursor = Path(path.anchor)
    try:
        for part in path.parts[1:]:
            cursor /= part
            mode = os.lstat(cursor).st_mode
            if stat.S_ISLNK(mode):
                raise RunnerError(f"{label} traverses a symlink")
        if not stat.S_ISREG(mode) or mode & 0o022:
            raise RunnerError(f"{label} is not a non-publicly-writable regular file")
        return path.read_bytes()
    except OSError as error:
        raise RunnerError(f"{label} is unavailable: {error}") from error


def _repo_file(relative: str) -> tuple[Path, bytes]:
    if relative.startswith("/") or ".." in Path(relative).parts:
        raise RunnerError("repository path is not a bounded relative path")
    literal = ROOT / relative
    try:
        resolved = literal.resolve(strict=True)
        resolved.relative_to(ROOT)
    except (OSError, ValueError) as error:
        raise RunnerError(f"repository input is unavailable: {relative}") from error
    cursor = ROOT
    for part in Path(relative).parts:
        cursor /= part
        if cursor.is_symlink():
            raise RunnerError(f"repository input traverses a symlink: {relative}")
    if not stat.S_ISREG(resolved.stat().st_mode):
        raise RunnerError(f"repository input is not a regular file: {relative}")
    return resolved, resolved.read_bytes()


def _candidate_tree_blob(commit: str, tree: str, relative: str) -> bytes:
    """Read one bounded blob from the exact scientific Candidate tree."""
    if (
        re.fullmatch(r"[0-9a-f]{40}", commit) is None
        or re.fullmatch(r"[0-9a-f]{40}", tree) is None
        or relative.startswith("/")
        or ".." in Path(relative).parts
    ):
        raise PreflightRefusal("scientific Candidate tree identity is malformed")
    observed_tree = subprocess.run(
        ["git", "rev-parse", f"{commit}^{{tree}}"],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if (
        observed_tree.returncode != 0
        or observed_tree.stdout.decode("ascii", "strict").strip() != tree
    ):
        raise PreflightRefusal("scientific Candidate commit/tree binding is invalid")
    blob_type = subprocess.run(
        ["git", "cat-file", "-t", f"{commit}:{relative}"],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if blob_type.returncode != 0 or blob_type.stdout != b"blob\n":
        raise PreflightRefusal(
            f"scientific Candidate tree lacks a regular execution input: {relative}"
        )
    blob = subprocess.run(
        ["git", "cat-file", "blob", f"{commit}:{relative}"],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if blob.returncode != 0:
        raise PreflightRefusal(
            f"scientific Candidate blob is unavailable: {relative}"
        )
    return blob.stdout


def _validate_identity(value: Any, *, expected_path: str | None, repository: bool, label: str) -> tuple[Path, bytes]:
    identity = _exact_keys(value, {"path", "bytes", "sha256"}, label)
    path_value = identity["path"]
    if not isinstance(path_value, str) or not path_value:
        raise RunnerError(f"{label}.path is invalid")
    if expected_path is not None and path_value != expected_path:
        raise RunnerError(f"{label} does not name the frozen path")
    if repository:
        path, raw = _repo_file(path_value)
    else:
        path = Path(path_value)
        raw = _literal_absolute_file_bytes(path, label)
    if type(identity["bytes"]) is not int or identity["bytes"] != len(raw) or identity["bytes"] <= 0:
        raise RunnerError(f"{label} byte count does not bind the file")
    if _digest(identity["sha256"], f"{label}.sha256") != sha256_bytes(raw):
        raise RunnerError(f"{label} digest does not bind the file")
    return path, raw


def _validate_v2_object(data: Mapping[str, Any], expected_type: str, expected_digest: str) -> None:
    if data.get("schema_version") != 2 or data.get("object_type") != expected_type:
        raise RunnerError(f"bound {expected_type} is not a Living Mind v2 object")
    observed = data.get("object_sha256")
    if observed != expected_digest:
        raise RunnerError(f"bound {expected_type} object identity changed")
    unhashed = dict(data)
    unhashed.pop("object_sha256", None)
    if sha256_bytes(stable_v2_bytes(unhashed)) != expected_digest:
        raise RunnerError(f"bound {expected_type} self-digest is invalid")


def load_and_validate_static_contract() -> tuple[dict[str, Any], dict[str, Any]]:
    contract_path, contract_raw = _repo_file(CONTRACT_RELATIVE)
    prereg_path, prereg_raw = _repo_file(PREREG_RELATIVE)
    _, schema_raw = _repo_file(PREREG_SCHEMA_RELATIVE)
    _, authorization_schema_raw = _repo_file(AUTHORIZATION_SCHEMA_RELATIVE)
    contract = strict_json(contract_raw, "implementation contract")
    prereg = strict_json(prereg_raw, "joint preregistration")
    schema = strict_json(schema_raw, "joint preregistration schema")
    authorization_schema = strict_json(
        authorization_schema_raw, "execution authorization schema"
    )
    if contract.get("schema_version") != "critical-memory-bkt-implementation-contract-v1":
        raise RunnerError("implementation contract version changed")
    if contract.get("contract_id") != "LM-BKT-ST-JOINT-2026-08-20-V3-IMPLEMENTATION-1":
        raise RunnerError("implementation contract id changed")
    if contract.get("authority") != "implementation-and-execution-gate-only-no-scientific-result-or-claim-credit":
        raise RunnerError("implementation contract authority changed")
    frozen = contract.get("preregistration")
    if (
        not isinstance(frozen, dict)
        or frozen.get("path") != PREREG_RELATIVE
        or frozen.get(
            "external_complete_v2_engineering_authorization_decision_required"
        ) is not True
        or "external_complete_v2_decision_required" in frozen
    ):
        raise RunnerError("implementation contract does not bind the preregistration")
    execution_gate = contract.get("execution_gate")
    expected_volume_formula = (
        "lowerhex(SHA256(UTF8(authorization_work_id)+'\\0'+"
        "UTF8(scientific_work_id)+'\\0'+UTF8(scientific_work_spec_object_sha256)+"
        "'\\0'+UTF8(scientific_candidate_object_sha256)+'\\0'+UTF8(execution_id)+"
        "'\\0'+UTF8(nonce_sha256)))"
    )
    if (
        not isinstance(execution_gate, dict)
        or execution_gate.get("authorization_schema_version") != AUTHORIZATION_VERSION
        or execution_gate.get("volume_id_formula") != expected_volume_formula
        or "pre-request identities" not in str(
            execution_gate.get("noncircular_volume_rule", "")
        )
        or "authorization_decision" in execution_gate.get("volume_id_formula", "")
    ):
        raise RunnerError("successor execution gate is circular or changed")
    if (
        authorization_schema.get("$id") != AUTHORIZATION_VERSION
        or authorization_schema.get("additionalProperties") is not False
        or authorization_schema.get("properties", {}).get("authority", {}).get("const")
        != "external-complete-v2-engineering-execution-authorization"
    ):
        raise RunnerError("execution authorization schema changed")
    try:
        check_prereg.validate(prereg, schema, check_files=True)
    except (KeyError, TypeError, OSError, check_prereg.PreregError) as error:
        raise RunnerError(f"joint preregistration failed its semantic checker: {error}") from error
    if prereg.get("status") != "DRAFT_UNEXECUTED" or prereg.get("execution_authorized") is not False:
        raise RunnerError("preregistration must remain internally unexecuted and unauthorized")
    if prereg.get("schema_version") != "critical-memory-bkt-joint-prereg-v3" or prereg.get("prereg_id") != "LM-BKT-ST-JOINT-2026-08-20-V3":
        raise RunnerError("runner accepts only the prospectively corrected V3 preregistration")
    correction = prereg.get("pre_execution_design_correction")
    if not isinstance(correction, dict) or (
        correction.get("status") != "PROSPECTIVE_BEFORE_EXECUTION"
        or correction.get("science_seed_rng_initializations_before_correction") != 0
        or correction.get("scientific_outputs_examined_before_correction") is not False
    ):
        raise RunnerError("V3 prospective nested-model correction is not intact")
    time_partition = contract.get("time_partition")
    cohort = prereg["fresh_cohort"]
    if not isinstance(time_partition, dict) or (
        time_partition.get("burn_steps_by_L") != cohort["burn_steps_by_L"]
        or time_partition.get("production_samples") != cohort["production_samples"]
        or time_partition.get("sample_stride_steps") != cohort["sample_stride"]
        or contract.get("anneal", {}).get("steps") != cohort["anneal_steps"]
    ):
        raise RunnerError("successor time partition disagrees with the preregistration")
    if contract.get("numerics", {}).get("state_dtype") != "IEEE-754-binary64":
        raise RunnerError("successor dtype changed")
    if not (
        struct.calcsize("<d") == 8
        and array("d").itemsize == 8
        and sys.float_info.radix == 2
        and sys.float_info.mant_dig == 53
        and sys.float_info.max_exp == 1024
    ):
        raise RunnerError("runtime does not provide the frozen IEEE-754 binary64 substrate")
    if contract.get("rng", {}).get("engine") != "SHA256-CTR-U64-BOX-MULLER-v1":
        raise RunnerError("successor RNG engine changed")
    projected = runtime_projection(prereg)
    frozen_projection = contract.get("runtime_projection")
    projection_bindings = {
        "projection_schema_version": projected["schema_version"],
        "science_trajectories": projected["science_trajectories"],
        "science_euler_maruyama_steps": projected["science_euler_maruyama_steps"],
        "science_site_updates": projected["science_site_updates"],
        "validator_dynamics_replay_euler_maruyama_steps": projected[
            "validator_dynamics_replay_euler_maruyama_steps"
        ],
        "validator_dynamics_replay_site_updates": projected[
            "validator_dynamics_replay_site_updates"
        ],
        "execution_plus_validator_dynamics_site_updates": projected[
            "execution_plus_validator_dynamics_site_updates"
        ],
        "science_raw_chunks": projected["science_raw_chunks"],
        "minimum_phase_payload_bytes": projected["minimum_phase_payload_bytes"],
        "minimum_phase_payload_gib": projected["minimum_phase_payload_gib"],
        "largest_trajectory_phase_payload_bytes": projected[
            "largest_trajectory_phase_payload_bytes"
        ],
        "frame_observable_site_visits_per_execution": projected[
            "frame_observable_site_visits_per_execution"
        ],
        "spatial_site_pair_cosine_terms_per_trajectory_receipt_pass": projected[
            "spatial_site_pair_cosine_terms_per_trajectory_receipt_pass"
        ],
        "temporal_site_pair_cosine_terms_per_trajectory_receipt_pass": projected[
            "temporal_site_pair_cosine_terms_per_trajectory_receipt_pass"
        ],
        "analysis_spatial_feature_terms_max_if_all_cells_admitted": projected[
            "analysis_spatial_feature_terms_max_if_all_cells_admitted"
        ],
        "analysis_temporal_feature_terms_max_if_all_cells_admitted": projected[
            "analysis_temporal_feature_terms_max_if_all_cells_admitted"
        ],
        "execution_plus_validator_estimator_site_pair_terms_max_if_all_cells_admitted": projected[
            "execution_plus_validator_estimator_site_pair_terms_max_if_all_cells_admitted"
        ],
        "spatial_bootstrap_scalar_aggregations_max_if_all_cells_admitted": projected[
            "spatial_bootstrap_scalar_aggregations_max_if_all_cells_admitted"
        ],
        "temporal_bootstrap_scalar_aggregations_max_if_all_cells_admitted": projected[
            "temporal_bootstrap_scalar_aggregations_max_if_all_cells_admitted"
        ],
        "helicity_bootstrap_record_aggregations_max_if_all_cells_admitted": projected[
            "helicity_bootstrap_record_aggregations_max_if_all_cells_admitted"
        ],
        "channel_bootstrap_cell_replicates": projected[
            "channel_bootstrap_cell_replicates"
        ],
        "paired_dynamic_cell_replicates": projected[
            "paired_dynamic_cell_replicates"
        ],
        "helicity_surface_bootstrap_fits": projected[
            "helicity_surface_bootstrap_fits"
        ],
    }
    if not isinstance(frozen_projection, dict) or any(
        frozen_projection.get(name) != value
        for name, value in projection_bindings.items()
    ):
        raise RunnerError("implementation contract runtime projection is stale")
    return contract, prereg


@dataclass(frozen=True)
class ExecutionGate:
    authorization: Mapping[str, Any]
    authorization_sha256: str
    lease: Mapping[str, Any]
    authorization_work_spec: Mapping[str, Any]
    scientific_work_spec: Mapping[str, Any]
    authorization_candidate: Mapping[str, Any]
    scientific_candidate: Mapping[str, Any]
    decision: Mapping[str, Any]
    calibration_receipt: Mapping[str, Any]
    prereg: Mapping[str, Any]
    contract: Mapping[str, Any]
    output: Path


def expected_volume_id(
    authorization_work_id: str,
    scientific_work_id: str,
    scientific_work_spec_sha256: str,
    scientific_candidate_sha256: str,
    execution_id: str,
    nonce_sha256: str,
) -> str:
    fields = (
        authorization_work_id, scientific_work_id, scientific_work_spec_sha256,
        scientific_candidate_sha256, execution_id, nonce_sha256,
    )
    return sha256_bytes("\0".join(fields).encode("utf-8"))


def canonical_work_object_path(work_id: str, object_type: str, object_sha256: str) -> str:
    """Return the only repository path accepted for a bound v2 object."""
    if WORK_ID.fullmatch(work_id) is None:
        raise RunnerError("cannot derive a canonical object path from an invalid work id")
    if object_type not in {"work_spec", "candidate", "review", "decision"}:
        raise RunnerError("unsupported execution-gate object type")
    _digest(object_sha256, f"{object_type} object identity")
    return (
        f"program/living_mind/work_objects/{work_id}/{object_type}/"
        f"{object_sha256}.json"
    )


def execution_request_payload(
    authorization: Mapping[str, Any],
) -> dict[str, Any]:
    """Project the pre-Decision request that an engineering Candidate seals."""
    identity_names = (
        "authorization_schema", "scientific_work_spec", "scientific_candidate",
        "preregistration", "preregistration_schema", "preregistration_checker",
        "implementation_contract", "runner", "analysis", "result_validator",
    )
    return {
        "schema_version": "critical-memory-bkt-execution-request-v1",
        "authority": "prospective-one-shot-request-no-execution-or-scientific-credit",
        "authorization_work_id": authorization["work_id"],
        "scientific_work_id": authorization["scientific_work_id"],
        **{name: dict(authorization[name]) for name in identity_names},
        "v2_closure_inputs": [dict(item) for item in authorization["v2_closure_inputs"]],
        "calibration_receipt": dict(authorization["calibration_receipt"]),
        "environment": dict(authorization["environment"]),
        "output": dict(authorization["output"]),
        "lease": dict(authorization["lease"]),
    }


def _validate_candidate_sealed_request(
    request: Mapping[str, Any],
    authorization_candidate: Mapping[str, Any],
    request_identity: Mapping[str, Any],
    authorization: Mapping[str, Any],
) -> None:
    """Require one Git inventory row and byte-for-byte semantic projection."""
    request_path = str(request_identity["path"])
    inventory_rows = [
        item for item in authorization_candidate.get("content_inventory", [])
        if isinstance(item, dict) and item.get("path") == request_path
    ]
    if len(inventory_rows) != 1 or any(
        inventory_rows[0].get(field) != request_identity[field]
        for field in ("bytes", "sha256")
    ):
        raise PreflightRefusal(
            "authorization Candidate does not Git-bind the execution request"
        )
    if dict(request) != execution_request_payload(authorization):
        raise PreflightRefusal(
            "execution request does not exactly project the authorization inputs"
        )


def bound_code_sha256(authorization: Mapping[str, Any]) -> str:
    """Digest the exact executable/checker/closure byte identities."""
    return sha256_bytes(canonical_bytes({
        name: authorization[name]["sha256"]
        for name in (
            "authorization_schema", "preregistration_schema",
            "preregistration_checker", "implementation_contract", "runner",
            "analysis", "result_validator",
        )
    } | {
        "v2_closure_inputs": [
            identity["sha256"] for identity in authorization["v2_closure_inputs"]
        ]
    }))


def seed_census_digests(
    provenance: Mapping[str, Any], observed_all_new: Sequence[int]
) -> dict[str, str]:
    """Reconstruct both frozen seed-digest domains without conflating them."""
    prior = provenance.get("prior_seed_universe")
    if not isinstance(prior, Mapping):
        raise RunnerError("preregistered prior seed universe is missing")
    literals = prior.get("literal_values")
    ranges = prior.get("dynamic_ranges")
    if (
        not isinstance(literals, list)
        or not all(type(value) is int for value in literals)
        or not isinstance(ranges, list)
    ):
        raise RunnerError("preregistered prior seed universe is malformed")
    expanded = set(literals)
    for index, item in enumerate(ranges):
        if not isinstance(item, Mapping):
            raise RunnerError(f"prior seed range {index} is malformed")
        start = item.get("start_inclusive")
        stop = item.get("stop_exclusive")
        if type(start) is not int or type(stop) is not int or not 0 <= start < stop:
            raise RunnerError(f"prior seed range {index} has invalid bounds")
        expanded.update(range(start, stop))
    expanded_prior = sorted(expanded)
    if any(type(value) is not int for value in observed_all_new):
        raise RunnerError("observed all-new seed census contains a noninteger")
    all_new = list(observed_all_new)
    return {
        "prior_seed_universe_sha256": sha256_bytes(canonical_bytes(expanded_prior)),
        "all_new_seed_values_sha256": sha256_bytes(canonical_bytes(all_new)),
        "full_seed_census_sha256": sha256_bytes(canonical_bytes({
            "prior_seed_values": expanded_prior,
            "all_new_seed_values": all_new,
        })),
    }


def _validate_calibration_receipt(
    raw: bytes,
    authorization: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the governed synthetic-calibration receipt without constructing RNG.

    The receipt is an external prerequisite, not a result manufactured by this
    runner.  Its raw digest is sealed inside the prospective execution request;
    the engineering Candidate Git-binds that request before its COMPLETE
    Decision is published.
    """
    receipt = strict_json(raw, "pre-unblinding calibration receipt")
    expected = {
        "schema_version", "authority", "status", "preregistration_sha256",
        "preregistration_schema_sha256", "preregistration_checker_sha256",
        "implementation_contract_sha256", "authorization_schema_sha256",
        "runner_sha256", "analysis_sha256", "result_validator_sha256",
        "environment_sha256", "synthetic_calibration_seeds",
        "synthetic_calibration_seed_census_sha256", "unregistered_rng_seeds",
        "scientific_unit_or_trajectory_rng_initializations",
        "scientific_outputs_examined", "completed_before_execution_decision",
        "checks",
    }
    _exact_keys(receipt, expected, "pre-unblinding calibration receipt")
    if (
        receipt["schema_version"] != CALIBRATION_RECEIPT_VERSION
        or receipt["authority"] != "governed-synthetic-calibration-only-no-scientific-claim-credit"
        or receipt["status"] != "PASS"
    ):
        raise PreflightRefusal("pre-unblinding calibration has no passing governed authority")
    identity_fields = {
        "preregistration_sha256": "preregistration",
        "preregistration_schema_sha256": "preregistration_schema",
        "preregistration_checker_sha256": "preregistration_checker",
        "implementation_contract_sha256": "implementation_contract",
        "authorization_schema_sha256": "authorization_schema",
        "runner_sha256": "runner",
        "analysis_sha256": "analysis",
        "result_validator_sha256": "result_validator",
        "environment_sha256": "environment",
    }
    for receipt_field, authorization_field in identity_fields.items():
        if receipt[receipt_field] != authorization[authorization_field]["sha256"]:
            raise PreflightRefusal(
                f"pre-unblinding calibration does not bind {authorization_field}"
            )
    seeds = receipt["synthetic_calibration_seeds"]
    if seeds != list(SCIENCE_CALIBRATION_SEEDS):
        raise PreflightRefusal("pre-unblinding calibration seed set changed")
    if receipt["synthetic_calibration_seed_census_sha256"] != sha256_bytes(canonical_bytes(seeds)):
        raise PreflightRefusal("pre-unblinding calibration seed census digest changed")
    if receipt["unregistered_rng_seeds"] != []:
        raise PreflightRefusal("pre-unblinding calibration used an unregistered RNG seed")
    if (
        type(receipt["scientific_unit_or_trajectory_rng_initializations"]) is not int
        or receipt["scientific_unit_or_trajectory_rng_initializations"] != 0
        or receipt["scientific_outputs_examined"] is not False
        or receipt["completed_before_execution_decision"] is not True
    ):
        raise PreflightRefusal("pre-unblinding calibration crossed the scientific blind")
    checks = _exact_keys(
        receipt["checks"],
        {
            "all_passed", "exact_registered_seed_set",
            "spatial_nested_offset_bidirectional", "spatial_nested_cutoff_bidirectional",
            "spatial_site_permutation_rejects_power",
            "temporal_nested_cutoff_bidirectional", "signed_negative_values_preserved",
            "low_magnetization_gauge_failures_recovered", "temporal_correct_family_rate",
            "helicity_anti_smuggling_amplitudes_recovered",
            "temporal_power_exponent_max_absolute_error",
            "temporal_time_shuffle_false_power_rate",
        },
        "pre-unblinding calibration checks",
    )
    for name in (
        "all_passed", "exact_registered_seed_set",
        "spatial_nested_offset_bidirectional", "spatial_nested_cutoff_bidirectional",
        "spatial_site_permutation_rejects_power",
        "temporal_nested_cutoff_bidirectional", "signed_negative_values_preserved",
        "low_magnetization_gauge_failures_recovered",
        "helicity_anti_smuggling_amplitudes_recovered",
    ):
        if checks[name] is not True:
            raise PreflightRefusal(f"pre-unblinding calibration check failed: {name}")
    metric_rules = {
        "temporal_correct_family_rate": ("minimum", 0.90, lambda value: value >= 0.90),
        "temporal_power_exponent_max_absolute_error": ("maximum", 0.05, lambda value: value <= 0.05),
        "temporal_time_shuffle_false_power_rate": ("maximum", 0.10, lambda value: value <= 0.10),
    }
    for name, (bound_name, frozen_bound, predicate) in metric_rules.items():
        metric = _exact_keys(checks[name], {"value", bound_name, "passed"}, f"calibration metric {name}")
        value = metric["value"]
        if (
            type(value) not in (int, float)
            or not math.isfinite(float(value))
            or type(metric[bound_name]) not in (int, float)
            or float(metric[bound_name]) != frozen_bound
            or metric["passed"] is not True
            or not predicate(float(value))
        ):
            raise PreflightRefusal(f"pre-unblinding calibration metric failed: {name}")
    return receipt


def validate_execution_gate(
    authorization_path: Path,
    *,
    lease_path: Path = TRUSTED_LEASE_PATH,
    completed_output: Path | None = None,
) -> ExecutionGate:
    """Validate every external binding without creating output or constructing RNG.

    ``completed_output`` is used only by the independent result validator.  It
    requires the already-created path bound by the authorization and permits a
    lease whose wall-clock expiry passed while the one-shot run was executing;
    every immutable lease field is still checked exactly.
    """
    contract, prereg = load_and_validate_static_contract()
    if authorization_path != TRUSTED_AUTHORIZATION_PATH:
        raise PreflightRefusal("official execution accepts only the trusted authorization path")
    try:
        authorization_raw = _literal_absolute_file_bytes(
            authorization_path, "external execution authorization"
        )
    except RunnerError as error:
        raise PreflightRefusal(f"external execution authorization is unavailable: {error}") from error
    authorization = strict_json(authorization_raw, "execution authorization")
    top = _exact_keys(
        authorization,
        {
            "schema_version", "authority", "authorization_schema", "work_id",
            "work_spec", "candidate", "reviews", "decision", "execution_request",
            "scientific_work_id", "scientific_work_spec", "scientific_candidate",
            "preregistration", "preregistration_schema", "preregistration_checker",
            "implementation_contract", "runner", "analysis", "result_validator",
            "v2_closure_inputs", "calibration_receipt", "environment", "output", "lease",
        },
        "execution authorization",
    )
    if (
        top["schema_version"] != AUTHORIZATION_VERSION
        or top["authority"]
        != "external-complete-v2-engineering-execution-authorization"
    ):
        raise PreflightRefusal("execution authorization has no valid external authority")
    authorization_work_id = top["work_id"]
    scientific_work_id = top["scientific_work_id"]
    if (
        not isinstance(authorization_work_id, str)
        or WORK_ID.fullmatch(authorization_work_id) is None
        or not isinstance(scientific_work_id, str)
        or WORK_ID.fullmatch(scientific_work_id) is None
        or authorization_work_id == scientific_work_id
    ):
        raise PreflightRefusal("execution authorization work ids are invalid or not distinct")

    _validate_identity(top["authorization_schema"], expected_path=AUTHORIZATION_SCHEMA_RELATIVE, repository=True, label="authorization schema")
    _, authorization_work_raw = _validate_identity(top["work_spec"], expected_path=None, repository=True, label="authorization WorkSpec")
    _, authorization_candidate_raw = _validate_identity(top["candidate"], expected_path=None, repository=True, label="authorization Candidate")
    review_identities = top["reviews"]
    if (
        not isinstance(review_identities, list)
        or not review_identities
        or review_identities != sorted(review_identities, key=lambda item: str(item.get("sha256", "")) if isinstance(item, dict) else "")
    ):
        raise PreflightRefusal("authorization Reviews are absent or not deterministically ordered")
    authorization_review_raws = [
        _validate_identity(identity, expected_path=None, repository=True, label=f"authorization Review {index}")[1]
        for index, identity in enumerate(review_identities)
    ]
    _, decision_raw = _validate_identity(top["decision"], expected_path=None, repository=True, label="authorization Decision")
    _, request_raw = _validate_identity(top["execution_request"], expected_path=None, repository=True, label="execution request")
    _, scientific_work_raw = _validate_identity(top["scientific_work_spec"], expected_path=None, repository=True, label="scientific WorkSpec")
    _, scientific_candidate_raw = _validate_identity(top["scientific_candidate"], expected_path=None, repository=True, label="scientific Candidate")
    _, prereg_raw = _validate_identity(top["preregistration"], expected_path=PREREG_RELATIVE, repository=True, label="preregistration")
    _validate_identity(top["preregistration_schema"], expected_path=PREREG_SCHEMA_RELATIVE, repository=True, label="preregistration schema")
    _validate_identity(top["preregistration_checker"], expected_path=CHECKER_RELATIVE, repository=True, label="preregistration checker")
    _, contract_raw = _validate_identity(top["implementation_contract"], expected_path=CONTRACT_RELATIVE, repository=True, label="implementation contract")
    _validate_identity(top["runner"], expected_path=RUNNER_RELATIVE, repository=True, label="runner")
    _validate_identity(top["analysis"], expected_path=ANALYSIS_RELATIVE, repository=True, label="analysis")
    _validate_identity(top["result_validator"], expected_path=VALIDATOR_RELATIVE, repository=True, label="result validator")
    closure_inputs=top["v2_closure_inputs"]
    if not isinstance(closure_inputs,list) or len(closure_inputs)!=len(V2_CLOSURE_RELATIVES):
        raise PreflightRefusal("authorization does not bind the exact v2 closure-input set")
    for index,(identity,relative) in enumerate(zip(closure_inputs,V2_CLOSURE_RELATIVES,strict=True)):
        _validate_identity(identity,expected_path=relative,repository=True,label=f"v2 closure input {index}")
    _validate_identity(top["environment"], expected_path=str(TRUSTED_ENVIRONMENT_PATH), repository=False, label="environment")
    _, calibration_raw = _validate_identity(
        top["calibration_receipt"],
        expected_path=str(TRUSTED_CALIBRATION_RECEIPT_PATH),
        repository=False,
        label="pre-unblinding calibration receipt",
    )
    calibration_receipt = _validate_calibration_receipt(calibration_raw, top)
    if prereg_raw != (ROOT / PREREG_RELATIVE).read_bytes() or contract_raw != (ROOT / CONTRACT_RELATIVE).read_bytes():
        raise PreflightRefusal("authorization does not bind the validated static contracts")

    authorization_work_spec = strict_json(authorization_work_raw, "authorization WorkSpec")
    authorization_candidate = strict_json(authorization_candidate_raw, "authorization Candidate")
    authorization_reviews = [
        strict_json(raw, f"authorization Review {index}")
        for index, raw in enumerate(authorization_review_raws)
    ]
    decision = strict_json(decision_raw, "authorization Decision")
    scientific_work_spec = strict_json(scientific_work_raw, "scientific WorkSpec")
    scientific_candidate = strict_json(scientific_candidate_raw, "scientific Candidate")
    request = strict_json(request_raw, "execution request")
    authorization_work_object_digest = str(authorization_work_spec.get("object_sha256", ""))
    authorization_candidate_digest = str(authorization_candidate.get("object_sha256", ""))
    decision_object_digest = str(decision.get("object_sha256", ""))
    scientific_work_object_digest = str(scientific_work_spec.get("object_sha256", ""))
    scientific_candidate_digest = str(scientific_candidate.get("object_sha256", ""))
    _validate_v2_object(authorization_work_spec, "work_spec", authorization_work_object_digest)
    _validate_v2_object(authorization_candidate, "candidate", authorization_candidate_digest)
    for review in authorization_reviews:
        _validate_v2_object(review, "review", str(review.get("object_sha256", "")))
    _validate_v2_object(decision, "decision", decision_object_digest)
    _validate_v2_object(scientific_work_spec, "work_spec", scientific_work_object_digest)
    _validate_v2_object(scientific_candidate, "candidate", scientific_candidate_digest)
    candidate_commit = scientific_candidate.get("candidate_commit")
    candidate_tree = scientific_candidate.get("candidate_tree")
    candidate_source_inputs = [
        (top["authorization_schema"], AUTHORIZATION_SCHEMA_RELATIVE),
        (top["preregistration"], PREREG_RELATIVE),
        (top["preregistration_schema"], PREREG_SCHEMA_RELATIVE),
        (top["preregistration_checker"], CHECKER_RELATIVE),
        (top["implementation_contract"], CONTRACT_RELATIVE),
        (top["runner"], RUNNER_RELATIVE),
        (top["analysis"], ANALYSIS_RELATIVE),
        (top["result_validator"], VALIDATOR_RELATIVE),
        *zip(closure_inputs, V2_CLOSURE_RELATIVES, strict=True),
    ]
    for identity, relative in candidate_source_inputs:
        candidate_raw = _candidate_tree_blob(
            str(candidate_commit), str(candidate_tree), relative
        )
        if (
            len(candidate_raw) != identity["bytes"]
            or sha256_bytes(candidate_raw) != identity["sha256"]
        ):
            raise PreflightRefusal(
                f"execution input is not the exact scientific Candidate blob: {relative}"
            )
    object_bindings = (
        (top["work_spec"], authorization_work_id, "work_spec", authorization_work_object_digest),
        (top["candidate"], authorization_work_id, "candidate", authorization_candidate_digest),
        (top["decision"], authorization_work_id, "decision", decision_object_digest),
        (top["scientific_work_spec"], scientific_work_id, "work_spec", scientific_work_object_digest),
        (top["scientific_candidate"], scientific_work_id, "candidate", scientific_candidate_digest),
    )
    if any(
        str(identity["path"])
        != canonical_work_object_path(work_id, object_type, digest)
        for identity, work_id, object_type, digest in object_bindings
    ):
        raise PreflightRefusal("v2 object is not bound at its canonical repository path")
    review_digests: list[str] = []
    for identity, review in zip(review_identities, authorization_reviews, strict=True):
        digest = str(review["object_sha256"])
        if str(identity["path"]) != canonical_work_object_path(
            authorization_work_id, "review", digest
        ):
            raise PreflightRefusal("authorization Review is not at its canonical path")
        review_digests.append(digest)
    if (
        authorization_work_spec.get("work_id") != authorization_work_id
        or authorization_candidate.get("work_id") != authorization_work_id
        or decision.get("work_id") != authorization_work_id
        or any(review.get("work_id") != authorization_work_id for review in authorization_reviews)
        or scientific_work_spec.get("work_id") != scientific_work_id
        or scientific_candidate.get("work_id") != scientific_work_id
    ):
        raise PreflightRefusal("authorization objects cross their v2 work namespaces")
    if decision.get("disposition") != "complete":
        raise PreflightRefusal("engineering execution-authorization Decision is not COMPLETE")
    if (
        decision.get("work_spec_sha256") != authorization_work_object_digest
        or decision.get("work_spec_generation") != authorization_work_spec.get("generation")
        or authorization_candidate.get("work_spec_sha256") != authorization_work_object_digest
        or scientific_candidate.get("work_spec_sha256") != scientific_work_object_digest
        or decision.get("review_sha256s") != sorted(review_digests)
        or authorization_candidate_digest not in set(decision.get("causal_inputs", []))
    ):
        raise PreflightRefusal("engineering Decision does not bind its exact Candidate and Reviews")
    try:
        authorization_closure = living_mind_work_objects.check_work(
            ROOT, authorization_work_id, object_sha=decision_object_digest, verify_git=True
        )
        scientific_closure = living_mind_work_objects.check_work(
            ROOT, scientific_work_id, object_sha=scientific_candidate_digest, verify_git=True
        )
    except living_mind_work_objects.WorkObjectError as error:
        raise PreflightRefusal(f"v2 execution closure failed canonical validation: {error}") from error
    if (
        authorization_closure.get("verdict") != "PASS"
        or authorization_closure.get("projection", {}).get("stage") != "complete"
        or authorization_closure.get("projection", {}).get("launch_context", {}).get("candidate_sha256")
        != authorization_candidate_digest
    ):
        raise PreflightRefusal("engineering authorization closure does not project to COMPLETE")
    scientific_stage = scientific_closure.get("projection", {}).get("stage")
    allowed_scientific_stages = (
        {"execution_ready"}
        if completed_output is None
        else {"execution_ready", "receipt_submitted", "decision_pending", "complete"}
    )
    if (
        scientific_closure.get("verdict") != "PASS"
        or scientific_stage not in allowed_scientific_stages
        or scientific_closure.get("projection", {}).get("launch_context", {}).get("candidate_sha256")
        != scientific_candidate_digest
    ):
        raise PreflightRefusal("scientific closure is not on the exact execution-ready Candidate")
    _validate_candidate_sealed_request(
        request, authorization_candidate, top["execution_request"], top
    )
    authorization_controls = authorization_work_spec.get("controls")
    if (
        authorization_work_spec.get("gate") != "engineering"
        or not isinstance(authorization_controls, dict)
        or set(authorization_controls.get("required_review_kinds", [])) != {"software"}
        or authorization_controls.get("require_clean_main_candidate") is not True
    ):
        raise PreflightRefusal("engineering authorization WorkSpec is not hardened")
    controls = scientific_work_spec.get("controls")
    if not isinstance(controls, dict):
        raise PreflightRefusal("scientific WorkSpec controls are missing")
    required_reviews = set(controls.get("required_review_kinds", []))
    if scientific_work_spec.get("gate") != "scientific" or required_reviews != {"contract", "prereg", "software", "result"}:
        raise PreflightRefusal("scientific WorkSpec does not preserve all four review kinds")
    for name in (
        "require_clean_main_candidate", "require_separate_executor",
        "require_immutable_run_receipt", "require_complete_release_replay",
    ):
        if controls.get(name) is not True:
            raise PreflightRefusal(f"scientific WorkSpec control is not hardened: {name}")
    required_inputs = {
        PREREG_RELATIVE, PREREG_SCHEMA_RELATIVE, CHECKER_RELATIVE, CONTRACT_RELATIVE,
        RUNNER_RELATIVE, ANALYSIS_RELATIVE, VALIDATOR_RELATIVE, AUTHORIZATION_SCHEMA_RELATIVE,
        *V2_CLOSURE_RELATIVES,
    }
    scope = scientific_work_spec.get("scope")
    if not isinstance(scope, dict) or not required_inputs.issubset(set(scope.get("read_paths", []))):
        raise PreflightRefusal("scientific WorkSpec scope omits a bound execution input")
    exact_command = [
        "python3", "-u", RUNNER_RELATIVE, "execute", "--authorization", str(TRUSTED_AUTHORIZATION_PATH),
    ]
    commands = scientific_work_spec.get("exact_commands")
    expected_environment = top["environment"]["sha256"]
    if not isinstance(commands, list) or not any(
        command.get("command_id") == "JOINT_BKT_EXECUTE"
        and command.get("argv") == exact_command
        and command.get("cwd") == "."
        and command.get("environment_sha256") == expected_environment
        for command in commands if isinstance(command, dict)
    ):
        raise PreflightRefusal("scientific WorkSpec lacks the exact environment-bound execution command")

    output = _exact_keys(top["output"], {"absolute_path", "volume_id", "must_be_absent"}, "output binding")
    if output["must_be_absent"] is not True:
        raise PreflightRefusal("output volume is not bound absent")
    output_path = Path(str(output["absolute_path"]))
    if not output_path.is_absolute() or output_path.is_symlink():
        raise PreflightRefusal("output path must be a literal nonsymlink absolute path")
    lease_binding = _exact_keys(top["lease"], {"trusted_path", "execution_id", "nonce_sha256", "expires_utc", "executions_per_lease"}, "lease binding")
    if lease_binding["trusted_path"] != str(TRUSTED_LEASE_PATH) or lease_binding["executions_per_lease"] != 1:
        raise PreflightRefusal("authorization does not require the frozen one-shot lease")
    execution_id = _identifier(lease_binding["execution_id"], "execution id")
    nonce_digest = _digest(lease_binding["nonce_sha256"], "nonce digest")
    volume_id = expected_volume_id(
        authorization_work_id, scientific_work_id, scientific_work_object_digest,
        scientific_candidate_digest, execution_id, nonce_digest,
    )
    if output["volume_id"] != volume_id or output_path.name != volume_id:
        raise PreflightRefusal("output volume id is not derived from the authorization identities")
    expected_prefix = Path("/output") / scientific_work_id / "joint-bkt"
    if output_path.parent != expected_prefix:
        raise PreflightRefusal("output path is outside the dedicated work volume")
    for directory in (Path("/output"), Path("/output") / scientific_work_id, expected_prefix):
        try:
            directory_mode = os.lstat(directory).st_mode
            if (
                stat.S_ISLNK(directory_mode)
                or not stat.S_ISDIR(directory_mode)
                or directory_mode & 0o022
            ):
                raise PreflightRefusal(
                    "dedicated output ancestry is not a literal non-publicly-writable directory"
                )
        except OSError as error:
            raise PreflightRefusal(
                f"dedicated output ancestry is unavailable: {error}"
            ) from error

    if lease_path != TRUSTED_LEASE_PATH:
        raise PreflightRefusal("official execution accepts only the trusted lease path")
    try:
        lease_raw = _literal_absolute_file_bytes(lease_path, "trusted one-shot lease")
    except RunnerError as error:
        raise PreflightRefusal(f"trusted one-shot lease is unavailable: {error}") from error
    lease = strict_json(lease_raw, "trusted lease")
    lease_expected = {
        "schema_version", "authority", "state", "authorization_sha256",
        "authorization_work_id", "authorization_decision_object_sha256",
        "scientific_work_id", "scientific_work_spec_object_sha256",
        "scientific_candidate_object_sha256", "output_absolute_path",
        "volume_id", "execution_id", "nonce_sha256", "expires_utc", "executions_per_lease",
    }
    _exact_keys(lease, lease_expected, "trusted lease")
    authorization_sha = sha256_bytes(authorization_raw)
    expected_lease = {
        "schema_version": LEASE_VERSION,
        "authority": "trusted-foundation-v2-scheduler-executor",
        "state": "ISSUED_UNCLAIMED",
        "authorization_sha256": authorization_sha,
        "authorization_work_id": authorization_work_id,
        "authorization_decision_object_sha256": decision_object_digest,
        "scientific_work_id": scientific_work_id,
        "scientific_work_spec_object_sha256": scientific_work_object_digest,
        "scientific_candidate_object_sha256": scientific_candidate_digest,
        "output_absolute_path": str(output_path),
        "volume_id": volume_id,
        "execution_id": execution_id,
        "nonce_sha256": nonce_digest,
        "expires_utc": lease_binding["expires_utc"],
        "executions_per_lease": 1,
    }
    if dict(lease) != expected_lease:
        raise PreflightRefusal("trusted lease does not exactly match the authorization")
    try:
        expiry = dt.datetime.strptime(str(lease["expires_utc"]), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    except ValueError as error:
        raise PreflightRefusal("lease expiry is not canonical UTC") from error
    if completed_output is None and expiry <= dt.datetime.now(dt.timezone.utc):
        raise PreflightRefusal("trusted one-shot lease has expired")
    if completed_output is None:
        if output_path.exists():
            raise PreflightRefusal("dedicated output path already exists")
    else:
        if completed_output != output_path:
            raise PreflightRefusal("result validator output differs from authorization")
        if not output_path.exists() or not output_path.is_dir():
            raise PreflightRefusal("authorized completed output volume is unavailable")
    gate = ExecutionGate(
        authorization, authorization_sha, lease,
        authorization_work_spec, scientific_work_spec,
        authorization_candidate, scientific_candidate, decision,
        calibration_receipt, prereg, contract, output_path,
    )
    _VALIDATED_EXECUTION_GATES[id(gate)] = (gate, _gate_snapshot_sha256(gate))
    return gate


def _git_common_directory() -> Path:
    completed = subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        raise RunnerError("cannot resolve repository-common lease custody")
    return Path(completed.stdout.decode().strip()).resolve()


def _fsync_directory(path: Path) -> None:
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _exclusive_bytes(path: Path, raw: bytes, mode: int = 0o444) -> None:
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.fchmod(descriptor, mode)
    finally:
        os.close(descriptor)
    _fsync_directory(path.parent)


def spend_global_lease(gate: ExecutionGate) -> Path:
    custody = _git_common_directory() / "foundation_joint_bkt_one_shot_claims"
    custody_created = False
    try:
        custody.mkdir(mode=0o700, parents=False, exist_ok=False)
        custody_created = True
    except FileExistsError:
        pass
    mode = os.lstat(custody).st_mode
    if (
        stat.S_ISLNK(mode)
        or not stat.S_ISDIR(mode)
        or stat.S_IMODE(mode) != 0o700
    ):
        raise RunnerError("global one-shot custody is not a private literal directory")
    if custody_created:
        _fsync_directory(custody.parent)
    claim_path = custody / f"{gate.lease['volume_id']}.claim.json"
    claim = {
        "schema_version": "critical-memory-bkt-global-claim-v1",
        "authority": "one-shot-default-invalid",
        "authorization_sha256": gate.authorization_sha256,
        "authorization_work_id": gate.lease["authorization_work_id"],
        "authorization_decision_object_sha256": gate.lease["authorization_decision_object_sha256"],
        "scientific_work_id": gate.lease["scientific_work_id"],
        "scientific_work_spec_object_sha256": gate.lease["scientific_work_spec_object_sha256"],
        "scientific_candidate_object_sha256": gate.lease["scientific_candidate_object_sha256"],
        "volume_id": gate.lease["volume_id"],
        "execution_id": gate.lease["execution_id"],
        "nonce_sha256": gate.lease["nonce_sha256"],
        "default_terminal": "RUN_INVALID",
    }
    try:
        _exclusive_bytes(claim_path, canonical_bytes(claim) + b"\n")
    except FileExistsError as error:
        raise RunnerError("the repository-global one-shot lease was already spent") from error
    return claim_path


class CounterRNG:
    """Cross-platform SHA-256 counter stream with ordered Box-Muller normals."""

    def __init__(
        self,
        seed: int,
        domain: str,
        *,
        science_capability: _ScienceCapability | None = None,
    ) -> None:
        if type(seed) is not int or seed < 0 or seed >= 2**63:
            raise RunnerError("RNG seed must be a nonnegative signed-63-bit integer")
        science_authorized=(
            isinstance(science_capability,_ScienceCapability)
            and science_capability in _ACTIVE_SCIENCE_CAPABILITIES
        )
        if science_authorized:
            if seed not in AUTHORIZED_EXECUTION_SEEDS:
                raise RunnerError("an authorized execution requested an unregistered RNG seed")
        elif seed in FORBIDDEN_DEV_SEEDS or seed in PRIOR_LITERAL_SEEDS or 2000<=seed<3000:
            raise RunnerError("a frozen predecessor or preregistered science seed cannot initialize a development RNG")
        if not isinstance(domain, str) or not domain or len(domain.encode("utf-8")) > 256:
            raise RunnerError("RNG domain is invalid")
        self._key = hashlib.sha256(b"LM-BKT-SHA256-CTR-v1\0" + seed.to_bytes(8, "little") + domain.encode("utf-8")).digest()
        self._counter = 0
        self._buffer = b""
        self._normal_cache: float | None = None

    def _bytes(self, count: int) -> bytes:
        while len(self._buffer) < count:
            if self._counter >= 2**128:
                raise RunnerError("RNG counter exhausted")
            block = hashlib.sha256(self._key + self._counter.to_bytes(16, "little")).digest()
            self._counter += 1
            self._buffer += block
        result, self._buffer = self._buffer[:count], self._buffer[count:]
        return result

    def uint64(self) -> int:
        return int.from_bytes(self._bytes(8), "little")

    def uniform(self) -> float:
        # Map the high 52 bits to exact bin midpoints.  Unlike `(u64+0.5)/2**64`,
        # this cannot round to either 0.0 or 1.0 in binary64.
        return ((self.uint64() >> 12) + 0.5) / 2**52

    def randbelow(self, stop: int) -> int:
        if type(stop) is not int or stop <= 0:
            raise RunnerError("randbelow stop must be positive")
        limit = 2**64 - (2**64 % stop)
        while True:
            value = self.uint64()
            if value < limit:
                return value % stop

    def normal(self) -> float:
        if self._normal_cache is not None:
            result, self._normal_cache = self._normal_cache, None
            return result
        radius = math.sqrt(-2.0 * math.log(self.uniform()))
        angle = math.tau * self.uniform()
        first = radius * math.cos(angle)
        self._normal_cache = radius * math.sin(angle)
        return first


@dataclass(frozen=True)
class TrajectoryPlan:
    L: int
    beta: float
    unit_seed: int
    initialization: str
    anneal_seed: int
    production_seed: int
    dt: float
    anneal_steps: int
    burn_steps: int
    production_samples: int
    sample_stride: int
    chunk_samples: int

    def primary_key(self, prereg_sha256: str, code_sha256: str, environment_sha256: str) -> dict[str, Any]:
        return {
            "prereg_sha256": prereg_sha256,
            "code_sha256": code_sha256,
            "environment_sha256": environment_sha256,
            "L": self.L,
            "beta": self.beta,
            "unit_seed": self.unit_seed,
            "initialization": self.initialization,
            "anneal_seed": self.anneal_seed,
            "production_seed": self.production_seed,
        }


def _science_plans(prereg: Mapping[str, Any]) -> Iterator[TrajectoryPlan]:
    cohort = prereg["fresh_cohort"]
    codes = prereg["provenance_and_freshness"]["initialization_codes"]
    for L in cohort["sizes_L"]:
        for beta in cohort["betas"]:
            for unit in cohort["unit_seeds"]:
                for initialization in ("ordered", "disordered"):
                    code = codes[initialization]
                    yield TrajectoryPlan(
                        L=L,
                        beta=beta,
                        unit_seed=unit,
                        initialization=initialization,
                        anneal_seed=unit*1000 + code*100 + 1,
                        production_seed=unit*1000 + code*100 + 2,
                        dt=cohort["dt"],
                        anneal_steps=cohort["anneal_steps"],
                        burn_steps=cohort["burn_steps_by_L"][str(L)],
                        production_samples=cohort["production_samples"],
                        sample_stride=cohort["sample_stride"],
                        chunk_samples=250,
                    )


def _initial_state(plan: TrajectoryPlan, anneal_rng: CounterRNG) -> list[float]:
    if plan.initialization == "ordered":
        return [0.0] * (plan.L * plan.L)
    if plan.initialization == "disordered":
        return [-math.pi + math.tau * anneal_rng.uniform() for _ in range(plan.L * plan.L)]
    raise RunnerError("unknown initialization")


def euler_maruyama_step(
    state: Sequence[float], L: int, beta: float, dt_value: float, rng: CounterRNG
) -> list[float]:
    if len(state) != L*L or beta <= 0.0 or dt_value <= 0.0:
        raise RunnerError("invalid Euler-Maruyama state or parameters")
    noise_scale = math.sqrt(2.0 * dt_value)
    result = [0.0] * len(state)
    for y in range(L):
        ym = (y - 1) % L
        yp = (y + 1) % L
        for x in range(L):
            xm = (x - 1) % L
            xp = (x + 1) % L
            index = y*L+x
            theta = float(state[index])
            drift = beta * (
                math.sin(float(state[y*L+xp]) - theta)
                + math.sin(float(state[y*L+xm]) - theta)
                + math.sin(float(state[yp*L+x]) - theta)
                + math.sin(float(state[ym*L+x]) - theta)
            )
            result[index] = joint_analysis.wrap_phase(theta + dt_value*drift + noise_scale*rng.normal())
    return result


def replay_recorded_dynamics(
    plan: TrajectoryPlan,
    recorded_frames: Sequence[Sequence[float]],
    *,
    trajectory_key_sha256: str | None = None,
    science_capability: _ScienceCapability | None = None,
) -> dict[str, Any]:
    """Recompute the complete deterministic path and compare every sample."""
    if len(recorded_frames) != plan.production_samples:
        raise RunnerError("dynamics replay frame count changed")
    key_sha = (
        _digest(trajectory_key_sha256, "dynamics replay trajectory key")
        if trajectory_key_sha256 is not None
        else sha256_bytes(canonical_bytes(
            plan.primary_key("replay-prereg", "replay-code", "replay-environment")
        ))
    )
    anneal_rng = CounterRNG(
        plan.anneal_seed, f"trajectory:{key_sha}:anneal",
        science_capability=science_capability,
    )
    state = _initial_state(plan, anneal_rng)
    for step in range(1, plan.anneal_steps + 1):
        beta_step = 0.5 + (plan.beta - 0.5) * step / plan.anneal_steps
        state = euler_maruyama_step(state, plan.L, beta_step, plan.dt, anneal_rng)
    for _ in range(plan.burn_steps):
        state = euler_maruyama_step(state, plan.L, plan.beta, plan.dt, anneal_rng)
    production_rng = CounterRNG(
        plan.production_seed, f"trajectory:{key_sha}:production",
        science_capability=science_capability,
    )
    for sample, recorded in enumerate(recorded_frames):
        for _ in range(plan.sample_stride):
            state = euler_maruyama_step(
                state, plan.L, plan.beta, plan.dt, production_rng
            )
        if len(recorded) != len(state) or any(
            struct.pack("<d", float(left)) != struct.pack("<d", float(right))
            for left, right in zip(state, recorded)
        ):
            raise RunnerError(
                f"recorded phase history fails deterministic dynamics at sample {sample}"
            )
    return {
        "schema_version": "critical-memory-bkt-dynamics-replay-v1",
        "sample_count": len(recorded_frames),
        "final_state_sha256": sha256_bytes(
            b"".join(struct.pack("<d", value) for value in state)
        ),
        "passed": True,
    }


CHUNK_FIELDS = (
    "phase_frames", "energy", "vortex_density", "helicity_cos_x", "helicity_sin_x",
    "helicity_cos_y", "helicity_sin_y", "global_order_real", "global_order_imag",
    "magnetization_magnitude",
)


def encode_chunk(
    *,
    trajectory_key_sha256: str,
    chunk_index: int,
    sample_start: int,
    frames: Sequence[Sequence[float]],
    observables: Sequence[Mapping[str, float]],
    L: int,
) -> bytes:
    _digest(trajectory_key_sha256, "trajectory key")
    if len(frames) != len(observables) or not frames:
        raise RunnerError("chunk frames and observables disagree")
    if any(len(frame) != L*L for frame in frames):
        raise RunnerError("chunk contains a malformed phase frame")
    counts = {"phase_frames": len(frames)*L*L}
    counts.update({field: len(frames) for field in CHUNK_FIELDS[1:]})
    header = {
        "schema_version": "critical-memory-bkt-raw-chunk-v1",
        "trajectory_key_sha256": trajectory_key_sha256,
        "chunk_index": chunk_index,
        "sample_start_inclusive": sample_start,
        "sample_stop_exclusive": sample_start + len(frames),
        "L": L,
        "dtype": "float64-little-endian",
        "field_order": list(CHUNK_FIELDS),
        "element_counts": counts,
    }
    header_raw = canonical_bytes(header)
    if len(header_raw) >= 2**32:
        raise RunnerError("chunk header is too large")
    payload=array("d")
    for frame in frames:
        for value in frame:
            numeric=float(value)
            if not math.isfinite(numeric):
                raise RunnerError("chunk contains nonfinite numeric data")
            payload.append(numeric)
    for field in CHUNK_FIELDS[1:]:
        for record in observables:
            numeric=float(record[field])
            if not math.isfinite(numeric):
                raise RunnerError("chunk contains nonfinite numeric data")
            payload.append(numeric)
    if sys.byteorder!="little":
        payload.byteswap()
    return CHUNK_MAGIC + struct.pack("<I", len(header_raw)) + header_raw + payload.tobytes()


def decode_chunk(raw: bytes) -> tuple[dict[str, Any], dict[str, list[float]]]:
    if not raw.startswith(CHUNK_MAGIC) or len(raw) < len(CHUNK_MAGIC)+4:
        raise RunnerError("raw chunk magic is invalid")
    offset = len(CHUNK_MAGIC)
    header_length = struct.unpack_from("<I", raw, offset)[0]
    offset += 4
    header_raw = raw[offset:offset+header_length]
    offset += header_length
    header = strict_json(header_raw, "raw chunk header")
    if canonical_bytes(header) != header_raw:
        raise RunnerError("raw chunk header is not canonical JSON")
    expected_header = {
        "schema_version", "trajectory_key_sha256", "chunk_index", "sample_start_inclusive",
        "sample_stop_exclusive", "L", "dtype", "field_order", "element_counts",
    }
    _exact_keys(header, expected_header, "raw chunk header")
    if header["schema_version"] != "critical-memory-bkt-raw-chunk-v1" or header["dtype"] != "float64-little-endian" or header["field_order"] != list(CHUNK_FIELDS):
        raise RunnerError("raw chunk format changed")
    counts = header["element_counts"]
    if not isinstance(counts, dict) or set(counts) != set(CHUNK_FIELDS) or any(type(value) is not int or value <= 0 for value in counts.values()):
        raise RunnerError("raw chunk element counts are invalid")
    sample_start = header["sample_start_inclusive"]
    sample_stop = header["sample_stop_exclusive"]
    L = header["L"]
    if (
        type(header["chunk_index"]) is not int
        or header["chunk_index"] < 0
        or type(sample_start) is not int
        or type(sample_stop) is not int
        or not 0 <= sample_start < sample_stop
        or type(L) is not int
        or L < 2
    ):
        raise RunnerError("raw chunk dimensions are invalid")
    samples = sample_stop - sample_start
    expected_counts = {"phase_frames": samples * L * L}
    expected_counts.update({field: samples for field in CHUNK_FIELDS[1:]})
    if counts != expected_counts:
        raise RunnerError("raw chunk field counts do not match its exact sample interval")
    total = sum(counts[field] for field in CHUNK_FIELDS)
    if len(raw)-offset != total*8:
        raise RunnerError("raw chunk byte count does not match its header")
    payload=array("d")
    payload.frombytes(raw[offset:])
    if sys.byteorder!="little":
        payload.byteswap()
    if not all(math.isfinite(value) for value in payload):
        raise RunnerError("raw chunk contains nonfinite numeric data")
    arrays: dict[str, list[float]] = {}
    cursor = 0
    for field in CHUNK_FIELDS:
        count = counts[field]
        arrays[field] = list(payload[cursor:cursor+count])
        cursor += count
    return header, arrays


class ChunkChain:
    def __init__(self, trajectory_dir: Path, trajectory_key_sha256: str) -> None:
        self.directory = trajectory_dir
        self.directory.mkdir(mode=0o700, parents=False, exist_ok=False)
        _fsync_directory(self.directory.parent)
        self.chain_path = self.directory / "chunk_chain.jsonl"
        self.trajectory_key_sha256 = trajectory_key_sha256
        self.previous = ZERO_DIGEST
        self.next_index = 0

    def append(self, raw: bytes, *, sample_start: int, sample_stop: int) -> dict[str, Any]:
        index = self.next_index
        name = f"chunk-{index:04d}.bkt"
        final_path = self.directory / name
        temporary = self.directory / f".{name}.partial"
        _exclusive_bytes(temporary, raw, mode=0o400)
        try:
            os.link(temporary, final_path)
        except Exception:
            temporary.unlink(missing_ok=True)
            raise
        temporary.unlink()
        os.chmod(final_path, 0o444)
        _fsync_directory(self.directory)
        payload_sha = sha256_bytes(raw)
        body = {
            "schema_version": "critical-memory-bkt-chunk-chain-record-v1",
            "trajectory_key_sha256": self.trajectory_key_sha256,
            "chunk_index": index,
            "path": name,
            "bytes": len(raw),
            "payload_sha256": payload_sha,
            "previous_record_sha256": self.previous,
            "sample_start_inclusive": sample_start,
            "sample_stop_exclusive": sample_stop,
        }
        record_sha = sha256_bytes(canonical_bytes(body))
        record = {**body, "record_sha256": record_sha}
        line = canonical_bytes(record) + b"\n"
        descriptor = os.open(self.chain_path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        try:
            written = os.write(descriptor, line)
            if written != len(line):
                raise RunnerError("short append to chunk chain")
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        self.previous = record_sha
        self.next_index += 1
        return record

    def seal(self) -> str:
        os.chmod(self.chain_path, 0o444)
        descriptor = os.open(self.chain_path, os.O_RDONLY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        _fsync_directory(self.directory)
        return self.previous


def simulate_trajectory(
    plan: TrajectoryPlan,
    *,
    trajectory_dir: Path,
    primary_key: Mapping[str, Any],
    temporal_lags: Sequence[int],
    science_capability: _ScienceCapability | None,
) -> dict[str, Any]:
    """Run one frozen trajectory and seal its raw chunk chain."""
    key_sha = sha256_bytes(canonical_bytes(primary_key))
    anneal_rng = CounterRNG(
        plan.anneal_seed,f"trajectory:{key_sha}:anneal",
        science_capability=science_capability,
    )
    state = _initial_state(plan, anneal_rng)
    for step in range(1, plan.anneal_steps+1):
        beta_step = 0.5 + (plan.beta-0.5)*step/plan.anneal_steps
        state = euler_maruyama_step(state, plan.L, beta_step, plan.dt, anneal_rng)
    for _ in range(plan.burn_steps):
        state = euler_maruyama_step(state, plan.L, plan.beta, plan.dt, anneal_rng)
    production_rng = CounterRNG(
        plan.production_seed,f"trajectory:{key_sha}:production",
        science_capability=science_capability,
    )
    chain = ChunkChain(trajectory_dir, key_sha)
    all_frames: list[list[float]] = []
    all_observables: list[dict[str, float]] = []
    block_frames: list[list[float]] = []
    block_observables: list[dict[str, float]] = []
    for sample in range(plan.production_samples):
        for _ in range(plan.sample_stride):
            state = euler_maruyama_step(state, plan.L, plan.beta, plan.dt, production_rng)
        frame = list(state)
        observation = joint_analysis.frame_observables(frame, plan.L)
        block_frames.append(frame)
        block_observables.append(observation)
        all_frames.append(frame)
        all_observables.append(observation)
        if len(block_frames) == plan.chunk_samples:
            start = sample + 1 - len(block_frames)
            raw = encode_chunk(
                trajectory_key_sha256=key_sha,
                chunk_index=chain.next_index,
                sample_start=start,
                frames=block_frames,
                observables=block_observables,
                L=plan.L,
            )
            chain.append(raw, sample_start=start, sample_stop=sample+1)
            block_frames = []
            block_observables = []
    if block_frames:
        raise RunnerError("successor contract forbids a partial final raw chunk")
    chain_root = chain.seal()
    diagnostics = {
        name: [record[name] for record in all_observables]
        for name in ("energy", "vortex_density", "magnetization_magnitude")
    }
    helicity = joint_analysis.helicity_from_moments(all_observables, plan.L, plan.beta)
    diagnostics["helicity"] = joint_analysis.helicity_stationarity_series(
        all_observables, plan.L, plan.beta
    )
    diagnostics["global_order_r"] = [record["magnetization_magnitude"] for record in all_observables]
    stationarity = joint_analysis.trajectory_stationarity(
        diagnostics, sample_stride=plan.sample_stride
    )
    spatial_contributions = [
        joint_analysis.spatial_frame_contribution(frame, plan.L)
        for frame in all_frames
    ]
    spatial = joint_analysis.spatial_correlation_from_contributions(
        spatial_contributions, plan.L
    )
    temporal_contributions = joint_analysis.temporal_origin_contributions(
        all_frames, plan.L, lags=temporal_lags, r_gauge_min=0.1
    )
    temporal = joint_analysis.temporal_correlation_from_contributions(
        temporal_contributions, temporal_lags
    )
    temporal["site_pair_counts"] = [
        int(count) * plan.L * plan.L
        for count in temporal["gauge_valid_origins"]
    ]
    valid_fraction = [
        count / (plan.production_samples - lag)
        for lag, count in zip(
            temporal["lag_samples"], temporal["gauge_valid_origins"], strict=True
        )
    ]
    gauge_pass = all(
        fraction >= 0.8
        for lag, fraction in zip(temporal["lag_samples"], valid_fraction, strict=True)
    )
    block_size = plan.production_samples // 4
    spatial_blocks = [
        joint_analysis.spatial_correlation_from_contributions(
            spatial_contributions[index*block_size:(index+1)*block_size], plan.L
        )
        for index in range(4)
    ]
    block_lags = [lag for lag in temporal_lags if lag <= block_size // 4]
    temporal_blocks = []
    for index in range(4):
        start = index * block_size
        sliced = {
            lag: temporal_contributions[lag][start:start + block_size - lag]
            for lag in block_lags
        }
        block = joint_analysis.temporal_correlation_from_contributions(
            sliced, block_lags
        )
        block["site_pair_counts"] = [
            int(count) * plan.L * plan.L
            for count in block["gauge_valid_origins"]
        ]
        temporal_blocks.append(block)
    return {
        "schema_version": "critical-memory-bkt-trajectory-receipt-v1",
        "primary_key": dict(primary_key),
        "trajectory_key_sha256": key_sha,
        "sample_count": plan.production_samples,
        "sample_stride": plan.sample_stride,
        "chunk_count": chain.next_index,
        "sample_chunk_sha256_chain": chain_root,
        "stationarity_receipt": stationarity,
        "gauge_receipt": {"minimum_required_fraction": 0.8, "valid_origin_fraction": valid_fraction, "passed": gauge_pass},
        "coupled_censor_receipt": {"censored": not stationarity["passed"] or not gauge_pass, "all_channels_coupled": True},
        "helicity": helicity,
        "signed_spatial_correlation": spatial,
        "signed_temporal_correlation": temporal,
        "stationarity_block_spatial": spatial_blocks,
        "stationarity_block_temporal": temporal_blocks,
    }


def runtime_projection(prereg: Mapping[str, Any], site_updates_per_second: float | None = None) -> dict[str, Any]:
    cohort = prereg["fresh_cohort"]
    trajectories_per_L = len(cohort["betas"])*len(cohort["unit_seeds"])*2
    trajectories_per_beta_L = len(cohort["unit_seeds"])*2
    trajectories = trajectories_per_L*len(cohort["sizes_L"])
    em_steps = 0
    site_updates = 0
    phase_bytes = 0
    frame_observable_site_visits = 0
    spatial_pair_terms = 0
    temporal_pair_terms = 0
    critical_spatial_pair_terms = 0
    critical_temporal_pair_terms = 0
    lags = [int(value) for value in prereg["temporal_channel"]["evaluated_lag_samples"]]
    temporal_origins_per_trajectory = sum(
        cohort["production_samples"] - lag for lag in lags
    )
    critical_beta_count = len(cohort["critical_window_betas"])
    for L in cohort["sizes_L"]:
        steps = cohort["anneal_steps"] + cohort["burn_steps_by_L"][str(L)] + cohort["production_samples"]*cohort["sample_stride"]
        em_steps += trajectories_per_L*steps
        site_updates += trajectories_per_L*steps*L*L
        phase_bytes += trajectories_per_L*cohort["production_samples"]*L*L*8
        frame_observable_site_visits += (
            trajectories_per_L * cohort["production_samples"] * L * L
        )
        spatial_pair_terms += (
            trajectories_per_L * cohort["production_samples"] * L * L
            * 2 * (L // 4)
        )
        temporal_pair_terms += (
            trajectories_per_L * temporal_origins_per_trajectory * L * L
        )
        critical_spatial_pair_terms += (
            critical_beta_count * trajectories_per_beta_L
            * cohort["production_samples"] * L * L * 2 * (L // 4)
        )
        critical_temporal_pair_terms += (
            critical_beta_count * trajectories_per_beta_L
            * temporal_origins_per_trajectory * L * L
        )
    bootstrap_replicates = int(
        prereg["spatial_channel"]["classification"]["bootstrap_replicates"]
    )
    selected_trajectories_per_cell_replicate = len(cohort["unit_seeds"]) * 2
    spatial_bootstrap_scalar_aggregations = sum(
        (
            len(cohort["betas"]) + critical_beta_count
        )
        * bootstrap_replicates
        * selected_trajectories_per_cell_replicate
        * cohort["production_samples"]
        * (L // 4)
        for L in cohort["sizes_L"]
    )
    temporal_bootstrap_scalar_aggregations = (
        (len(cohort["betas"]) * len(cohort["sizes_L"]) +
         critical_beta_count * len(cohort["sizes_L"]))
        * bootstrap_replicates
        * selected_trajectories_per_cell_replicate
        * temporal_origins_per_trajectory
    )
    helicity_bootstrap_record_aggregations = (
        len(cohort["betas"]) * len(cohort["sizes_L"])
        * bootstrap_replicates * selected_trajectories_per_cell_replicate
        * cohort["production_samples"]
    )
    analysis_spatial_feature_terms_max = spatial_pair_terms + critical_spatial_pair_terms
    analysis_temporal_feature_terms_max = temporal_pair_terms + critical_temporal_pair_terms
    estimator_pair_terms_per_execution_max = (
        spatial_pair_terms + temporal_pair_terms
        + analysis_spatial_feature_terms_max + analysis_temporal_feature_terms_max
    )
    result: dict[str, Any] = {
        "schema_version": "critical-memory-bkt-runtime-projection-v2",
        "projection_only": True,
        "rng_constructed": False,
        "science_trajectories": trajectories,
        "science_euler_maruyama_steps": em_steps,
        "science_site_updates": site_updates,
        "validator_dynamics_replay_euler_maruyama_steps": em_steps,
        "validator_dynamics_replay_site_updates": site_updates,
        "execution_plus_validator_dynamics_euler_maruyama_steps": 2*em_steps,
        "execution_plus_validator_dynamics_site_updates": 2*site_updates,
        "science_raw_chunks": trajectories*(cohort["production_samples"]//250),
        "minimum_phase_payload_bytes": phase_bytes,
        "minimum_phase_payload_gib": phase_bytes/2**30,
        "largest_trajectory_phase_payload_bytes": (
            cohort["production_samples"] * max(cohort["sizes_L"])**2 * 8
        ),
        "resident_memory_is_not_inferred_from_payload_bytes": True,
        "frame_observable_site_visits_per_execution": frame_observable_site_visits,
        "spatial_site_pair_cosine_terms_per_trajectory_receipt_pass": spatial_pair_terms,
        "temporal_site_pair_cosine_terms_per_trajectory_receipt_pass": temporal_pair_terms,
        "analysis_spatial_feature_terms_max_if_all_cells_admitted": analysis_spatial_feature_terms_max,
        "analysis_temporal_feature_terms_max_if_all_cells_admitted": analysis_temporal_feature_terms_max,
        "estimator_site_pair_terms_per_execution_max_if_all_cells_admitted": estimator_pair_terms_per_execution_max,
        "execution_plus_validator_estimator_site_pair_terms_max_if_all_cells_admitted": 2*estimator_pair_terms_per_execution_max,
        "spatial_bootstrap_scalar_aggregations_max_if_all_cells_admitted": spatial_bootstrap_scalar_aggregations,
        "temporal_bootstrap_scalar_aggregations_max_if_all_cells_admitted": temporal_bootstrap_scalar_aggregations,
        "helicity_bootstrap_record_aggregations_max_if_all_cells_admitted": helicity_bootstrap_record_aggregations,
        "validator_replays_complete_analysis": True,
        "channel_bootstrap_cell_replicates": (
            len(cohort["sizes_L"]) * len(cohort["betas"])
            * bootstrap_replicates * 2
        ),
        "paired_dynamic_cell_replicates": (
            len(cohort["sizes_L"]) * critical_beta_count * bootstrap_replicates
        ),
        "helicity_surface_bootstrap_fits": bootstrap_replicates,
        "wall_clock_excludes_analysis_pipeline": True,
        "wall_clock_seconds": None,
        "wall_clock_execution_plus_validator_dynamics_seconds": None,
        "wall_clock_basis_site_updates_per_second": None,
        "official_wall_clock_requires_separate_measured_analysis_benchmark": True,
    }
    if site_updates_per_second is not None:
        if not math.isfinite(site_updates_per_second) or site_updates_per_second <= 0.0:
            raise RunnerError("projection throughput must be finite and positive")
        result["wall_clock_seconds"] = site_updates/site_updates_per_second
        result["wall_clock_execution_plus_validator_dynamics_seconds"] = (
            2*site_updates/site_updates_per_second
        )
        result["wall_clock_basis_site_updates_per_second"] = site_updates_per_second
    return result


def _append_json_line(path: Path, value: Mapping[str, Any]) -> None:
    raw = canonical_bytes(value) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    try:
        if os.write(descriptor, raw) != len(raw):
            raise RunnerError("short append to receipt ledger")
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    _fsync_directory(path.parent)


def _claim_output(gate: ExecutionGate, claim_path: Path) -> None:
    gate.output.mkdir(mode=0o700, parents=False, exist_ok=False)
    _fsync_directory(gate.output.parent)
    started = {
        "schema_version": "critical-memory-bkt-execution-started-v1",
        "authorization_sha256": gate.authorization_sha256,
        "global_claim_path_sha256": sha256_bytes(str(claim_path).encode("utf-8")),
        "work_id": gate.lease["scientific_work_id"],
        "volume_id": gate.lease["volume_id"],
        "execution_id": gate.lease["execution_id"],
        "default_terminal": "RUN_INVALID",
    }
    _exclusive_bytes(gate.output / "execution_started.json", canonical_bytes(started)+b"\n")


def execute(gate: ExecutionGate) -> dict[str, Any]:
    """Spend the lease and execute.  Any partial state remains invalid and unretryable."""
    trajectory_count = 0
    science_capability=_issue_science_capability(gate)
    try:
        claim_path = spend_global_lease(gate)
        _claim_output(gate, claim_path)
        prereg_sha = gate.authorization["preregistration"]["sha256"]
        code_sha = bound_code_sha256(gate.authorization)
        environment_sha = gate.authorization["environment"]["sha256"]
        ledger = gate.output / "trajectory_receipts.jsonl"
        trajectories_root = gate.output / "trajectories"
        trajectories_root.mkdir(mode=0o700)
        _fsync_directory(gate.output)
        for plan in _science_plans(gate.prereg):
            primary_key = plan.primary_key(prereg_sha, code_sha, environment_sha)
            key_sha = sha256_bytes(canonical_bytes(primary_key))
            receipt = simulate_trajectory(
                plan,
                trajectory_dir=trajectories_root / key_sha,
                primary_key=primary_key,
                temporal_lags=gate.prereg["temporal_channel"]["evaluated_lag_samples"],
                science_capability=science_capability,
            )
            _append_json_line(ledger, receipt)
            trajectory_count += 1
        os.chmod(ledger, 0o444)
        ledger_descriptor = os.open(ledger, os.O_RDONLY)
        try:
            os.fsync(ledger_descriptor)
        finally:
            os.close(ledger_descriptor)
        _fsync_directory(gate.output)
        # The cohort analysis consumes only these same-chain receipts.  It is
        # intentionally separate from adjudication so validator replay can
        # recompute it before any terminal token earns credit.
        analysis = build_cohort_analysis(
            ledger,
            gate.prereg,
            calibration_receipt=gate.calibration_receipt,
            calibration_receipt_sha256=gate.authorization["calibration_receipt"]["sha256"],
            science_capability=science_capability,
        )
        _exclusive_bytes(gate.output / "analysis.json", canonical_bytes(analysis)+b"\n")
        adjudication = build_adjudication(analysis)
        _exclusive_bytes(gate.output / "adjudication.json", canonical_bytes(adjudication)+b"\n")
        manifest = seal_manifest(gate.output)
        _exclusive_bytes(gate.output / "run_manifest.json", canonical_bytes(manifest)+b"\n")
        complete = {
            "schema_version": "critical-memory-bkt-run-complete-v1",
            "authorization_sha256": gate.authorization_sha256,
            "trajectory_count": trajectory_count,
            "manifest_sha256": sha256_bytes(canonical_bytes(manifest)),
            "terminal_token": adjudication["terminal_token"],
        }
        _exclusive_bytes(gate.output / "RUN_COMPLETE.json", canonical_bytes(complete)+b"\n")
        return complete
    except BaseException as error:
        failure = {
            "schema_version": "critical-memory-bkt-run-invalid-v1",
            "authorization_sha256": gate.authorization_sha256,
            "trajectory_count_before_failure": trajectory_count,
            "error_type": type(error).__name__,
            "error": str(error)[:4096],
            "terminal_token": "RUN_INVALID",
        }
        try:
            _exclusive_bytes(gate.output / "RUN_INVALID.json", canonical_bytes(failure)+b"\n")
        except Exception:
            pass
        raise
    finally:
        _revoke_science_capability(science_capability)


def _load_receipt_lines(path: Path) -> list[dict[str, Any]]:
    receipts: list[dict[str, Any]] = []
    for index, line in enumerate(path.read_bytes().splitlines(keepends=True), start=1):
        receipts.append(strict_json(line, f"trajectory receipt line {index}", canonical_line=True))
    return receipts


def _load_phase_frames(trajectory_dir: Path, L: int) -> list[list[float]]:
    frames: list[list[float]] = []
    for index in range(48):
        raw = (trajectory_dir / f"chunk-{index:04d}.bkt").read_bytes()
        header, arrays = decode_chunk(raw)
        if header["L"] != L or header["chunk_index"] != index:
            raise RunnerError("raw trajectory chunk identity changed during analysis")
        flat = arrays["phase_frames"]
        width = L*L
        if len(flat) != 250*width:
            raise RunnerError("raw trajectory chunk has an invalid phase-frame count")
        frames.extend([flat[start:start+width] for start in range(0,len(flat),width)])
    if len(frames) != 12000:
        raise RunnerError("raw trajectory does not contain exactly 12000 frames")
    return frames


def _load_observable_records(trajectory_dir: Path) -> list[dict[str,float]]:
    records: list[dict[str,float]] = []
    for index in range(48):
        _,arrays = decode_chunk((trajectory_dir/f"chunk-{index:04d}.bkt").read_bytes())
        for sample in range(250):
            records.append({field:arrays[field][sample] for field in CHUNK_FIELDS[1:]})
    if len(records)!=12000:
        raise RunnerError("raw trajectory does not contain exactly 12000 observable records")
    return records


def _bootstrap_block_length(receipt: Mapping[str, Any]) -> int:
    diagnostics = receipt["stationarity_receipt"]["diagnostics"]
    tau_max = max(float(item["tau_int"]) for item in diagnostics.values())
    stride = int(receipt["sample_stride"])
    return min(1200,max(20,math.ceil(2.0*tau_max/stride)))


def _pair_admission_receipt(
    pair: Mapping[str,Mapping[str,Any]], *, trajectory_root: Path
) -> dict[str,Any]:
    diagnostics=("energy","vortex_density","helicity","global_order_r","magnetization_magnitude")
    series: dict[str,dict[str,list[float]]]={name:{} for name in diagnostics}
    for initialization in ("ordered","disordered"):
        receipt=pair[initialization]
        records=_load_observable_records(trajectory_root/receipt["trajectory_key_sha256"])
        series["energy"][initialization]=[row["energy"] for row in records]
        series["vortex_density"][initialization]=[row["vortex_density"] for row in records]
        primary = receipt["primary_key"]
        series["helicity"][initialization] = (
            joint_analysis.helicity_stationarity_series(
                records, int(primary["L"]), float(primary["beta"])
            )
        )
        series["global_order_r"][initialization]=[row["magnetization_magnitude"] for row in records]
        series["magnetization_magnitude"][initialization]=[row["magnetization_magnitude"] for row in records]
    metrics={}
    passed=all(
        pair[name]["stationarity_receipt"]["passed"]
        and pair[name]["gauge_receipt"]["passed"]
        for name in ("ordered","disordered")
    )
    for diagnostic in diagnostics:
        ordered=series[diagnostic]["ordered"]
        disordered=series[diagnostic]["disordered"]
        rhat=joint_analysis.rank_normalized_rhat([ordered,disordered])
        pooled=math.sqrt(max(0.5*(joint_analysis.variance(ordered)+joint_analysis.variance(disordered)),1e-30))
        initialization_difference=abs(joint_analysis.mean(ordered)-joint_analysis.mean(disordered))/pooled
        diagnostic_pass=rhat<=1.05 and initialization_difference<=0.25
        passed=passed and diagnostic_pass
        metrics[diagnostic]={
            "rank_normalized_rhat":rhat,
            "initialization_pair_standardized_difference":initialization_difference,
            "passed":diagnostic_pass,
        }
    return {
        "rank_normalized_rhat_max":1.05,
        "initialization_pair_standardized_difference_max":0.25,
        "diagnostics":metrics,"passed":passed,
    }


def _paired_moving_block_vectors(
    *,
    admitted_pairs: Sequence[Mapping[str, Mapping[str, Any]]],
    trajectory_root: Path,
    L: int,
    channel: str,
    rng: CounterRNG,
    replicates: int,
) -> list[list[float]]:
    """Jointly resample unit pairs and true-origin moving blocks."""
    spatial_cache: dict[str,list[list[float]]] = {}
    temporal_cache: dict[str,dict[int,list[float|None]]] = {}
    for pair in admitted_pairs:
        for initialization in ("ordered","disordered"):
            receipt = pair[initialization]
            key = receipt["trajectory_key_sha256"]
            frames = _load_phase_frames(trajectory_root/key,L)
            if channel == "spatial":
                spatial_cache[key] = [
                    joint_analysis.spatial_frame_contribution(frame, L)
                    for frame in frames
                ]
            elif channel == "temporal":
                lags = [int(value) for value in receipt["signed_temporal_correlation"]["lag_samples"]]
                temporal_cache[key] = joint_analysis.temporal_origin_contributions(
                    frames, L, lags=lags, r_gauge_min=0.1
                )
            else:
                raise RunnerError("unknown bootstrap channel")
    vectors: list[list[float]] = []
    for _ in range(replicates):
        selected = [admitted_pairs[rng.randbelow(len(admitted_pairs))] for _ in admitted_pairs]
        member_vectors: list[list[float]] = []
        for pair in selected:
            initialization_vectors: list[list[float]] = []
            for initialization in ("ordered","disordered"):
                receipt = pair[initialization]
                key = receipt["trajectory_key_sha256"]
                sample_count = int(receipt["sample_count"])
                block_length = _bootstrap_block_length(receipt)
                block_starts = joint_analysis.moving_block_starts(
                    sample_count, block_length, rng
                )
                if channel == "spatial":
                    indices = joint_analysis.moving_block_indices_from_reference_starts(
                        sample_count,
                        block_length,
                        reference_length=sample_count,
                        reference_starts=block_starts,
                    )
                    vector = joint_analysis.spatial_correlation_from_contributions(
                        spatial_cache[key], L, resample_indices=indices
                    )["signed_G"]
                elif channel == "temporal":
                    lags = [
                        int(value)
                        for value in receipt["signed_temporal_correlation"]["lag_samples"]
                    ]
                    temporal = joint_analysis.temporal_correlation_from_contributions(
                        temporal_cache[key], lags,
                        resample_block_starts=block_starts,
                        resample_reference_length=sample_count,
                        resample_block_length=block_length,
                    )
                    if not all(
                        value is not None and math.isfinite(float(value))
                        for value in temporal["signed_C"]
                    ):
                        initialization_vectors = []
                        break
                    vector = [float(value) for value in temporal["signed_C"]]
                initialization_vectors.append(vector)
            if len(initialization_vectors) != 2:
                member_vectors = []
                break
            member_vectors.append([
                0.5*(left+right)
                for left,right in zip(initialization_vectors[0],initialization_vectors[1])
            ])
        if member_vectors:
            vectors.append([
                joint_analysis.mean([vector[index] for vector in member_vectors])
                for index in range(len(member_vectors[0]))
            ])
    return vectors


def _paired_joint_dynamic_vectors(
    *,
    admitted_pairs: Sequence[Mapping[str, Mapping[str, Any]]],
    trajectory_root: Path,
    L: int,
    rng: CounterRNG,
    replicates: int,
    include_spatial: bool = True,
) -> tuple[list[list[float] | None],list[list[float] | None]]:
    """Use identical pair/block draws without making Z depend on spatial data."""
    spatial_cache: dict[str,list[list[float]]] = {}
    temporal_cache: dict[str,dict[int,list[float|None]]] = {}
    for pair in admitted_pairs:
        for initialization in ("ordered","disordered"):
            receipt = pair[initialization]
            key = receipt["trajectory_key_sha256"]
            frames = _load_phase_frames(trajectory_root/key,L)
            if include_spatial:
                spatial_cache[key] = [
                    joint_analysis.spatial_frame_contribution(frame, L)
                    for frame in frames
                ]
            lags = [int(value) for value in receipt["signed_temporal_correlation"]["lag_samples"]]
            temporal_cache[key] = joint_analysis.temporal_origin_contributions(
                frames, L, lags=lags, r_gauge_min=0.1
            )
    spatial_vectors: list[list[float] | None] = []
    temporal_vectors: list[list[float] | None] = []
    for _ in range(replicates):
        selected = [admitted_pairs[rng.randbelow(len(admitted_pairs))] for _ in admitted_pairs]
        spatial_members: list[list[float]] = []
        temporal_members: list[list[float]] = []
        for pair in selected:
            spatial_initializations: list[list[float]] = []
            temporal_initializations: list[list[float]] = []
            for initialization in ("ordered","disordered"):
                receipt = pair[initialization]
                key = receipt["trajectory_key_sha256"]
                sample_count = int(receipt["sample_count"])
                block_length = _bootstrap_block_length(receipt)
                block_starts = joint_analysis.moving_block_starts(
                    sample_count, block_length, rng
                )
                indices = joint_analysis.moving_block_indices_from_reference_starts(
                    sample_count,
                    block_length,
                    reference_length=sample_count,
                    reference_starts=block_starts,
                )
                if include_spatial:
                    spatial_initializations.append(
                        joint_analysis.spatial_correlation_from_contributions(
                            spatial_cache[key], L, resample_indices=indices
                        )["signed_G"]
                    )
                lags = [
                    int(value)
                    for value in receipt["signed_temporal_correlation"]["lag_samples"]
                ]
                temporal = joint_analysis.temporal_correlation_from_contributions(
                    temporal_cache[key], lags,
                    resample_block_starts=block_starts,
                    resample_reference_length=sample_count,
                    resample_block_length=block_length,
                )
                if not all(
                    value is not None and math.isfinite(float(value))
                    for value in temporal["signed_C"]
                ):
                    spatial_initializations=[]
                    temporal_initializations=[]
                    break
                temporal_initializations.append([float(value) for value in temporal["signed_C"]])
            if len(temporal_initializations)!=2 or (
                include_spatial and len(spatial_initializations)!=2
            ):
                spatial_members=[]
                temporal_members=[]
                break
            if include_spatial:
                spatial_members.append([
                    0.5*(left+right)
                    for left,right in zip(spatial_initializations[0],spatial_initializations[1])
                ])
            temporal_members.append([
                0.5*(left+right)
                for left,right in zip(temporal_initializations[0],temporal_initializations[1])
            ])
        if temporal_members and (spatial_members or not include_spatial):
            if include_spatial:
                spatial_vectors.append([
                    joint_analysis.mean([vector[index] for vector in spatial_members])
                    for index in range(len(spatial_members[0]))
                ])
            temporal_vectors.append([
                joint_analysis.mean([vector[index] for vector in temporal_members])
                for index in range(len(temporal_members[0]))
            ])
        else:
            if include_spatial:
                spatial_vectors.append(None)
            temporal_vectors.append(None)
    return spatial_vectors,temporal_vectors


def _simultaneous_lower_band(
    point: Sequence[float], replicates: Sequence[Sequence[float]]
) -> list[float]:
    if len(replicates) < 2 or any(len(row) != len(point) for row in replicates):
        raise RunnerError("simultaneous-band bootstrap is malformed")
    centers = [joint_analysis.mean([row[index] for row in replicates]) for index in range(len(point))]
    scales = [
        math.sqrt(max(joint_analysis.variance([row[index] for row in replicates]),1e-30))
        for index in range(len(point))
    ]
    maxima = [
        max((centers[index]-row[index])/scales[index] for index in range(len(point)))
        for row in replicates
    ]
    critical = joint_analysis.quantile(maxima,0.95)
    return [value-critical*scale for value,scale in zip(point,scales)]


def _window_bootstrap_receipt(
    *,
    x: Sequence[float],
    point: Sequence[float],
    bootstrap_vectors: Sequence[Sequence[float]],
    indices: Sequence[int],
    channel: str,
) -> tuple[dict[str, Any],dict[str, Any]]:
    sliced = [[vector[index] for index in indices] for vector in bootstrap_vectors]
    def unresolved(
        reason: str, *, valid_replicates: int | None = None
    ) -> tuple[dict[str, Any],dict[str, Any]]:
        valid_count = len(sliced) if valid_replicates is None else valid_replicates
        nested_cutoff = {
            "model":"POWER_WITH_CUTOFF", "channel":channel,
            "passed":False, "reason":reason,
        }
        nested_offset = (
            {"model":"POWER_WITH_OFFSET", "passed":False, "reason":reason}
            if channel == "spatial" else None
        )
        return ({
            "resampling_unit":"ordered/disordered trajectory pair within unit seed",
            "within_trajectory":"circular moving-block bootstrap using the frozen tau-derived block length",
            "requested_replicates":2000,
            "valid_replicates":valid_count,
            "valid_fraction":valid_count/2000.0,
            "simultaneous_lower_band":None,
            "power_exponent_samples":[],
            "nested_cutoff_equivalence":nested_cutoff,
            "nested_offset_equivalence":nested_offset,
            "unresolved_reason":reason,
            "passed":False,
        }, {
            "channel":channel,
            "original_scale":True,
            "shared_covariance":True,
            "models":[],
            "power_margin_against_best_nonnested_alternative":None,
            "nonnested_models_all_converged":False,
            "unresolved_reason":reason,
        })
    if len(sliced) < 1800:
        return unresolved("bootstrap-valid-fraction-below-0.9")
    try:
        covariance = joint_analysis.covariance_matrix(sliced)
    except joint_analysis.AnalysisError:
        return unresolved("regularized-bootstrap-covariance-unresolved")
    x_window = [x[index] for index in indices]
    point_window = [point[index] for index in indices]
    try:
        comparison = joint_analysis.compare_models(
            x_window,point_window,covariance,channel=channel
        )
    except joint_analysis.AnalysisError:
        return unresolved("point-model-comparison-unresolved")
    power_samples: list[float] = []
    cutoff_samples: list[float] = []
    offset_samples: list[float] = []
    valid = 0
    for vector in sliced:
        try:
            power = joint_analysis.fit_named_model(x_window,vector,covariance,channel=channel,model_name="POWER")
            cutoff = joint_analysis.fit_named_model(x_window,vector,covariance,channel=channel,model_name="POWER_WITH_CUTOFF")
            offset = (
                joint_analysis.fit_named_model(x_window,vector,covariance,channel=channel,model_name="POWER_WITH_OFFSET")
                if channel == "spatial" else None
            )
        except joint_analysis.AnalysisError:
            continue
        if not power.get("converged") or not cutoff.get("converged") or (offset is not None and not offset.get("converged")):
            continue
        valid += 1
        power_samples.append(float(power["parameters"]["eta" if channel=="spatial" else "alpha"]))
        cutoff_samples.append(float(cutoff["parameters"]["kappa"]))
        if offset is not None:
            offset_samples.append(float(offset["parameters"]["c"]))
    if valid < 1800:
        return unresolved(
            "bootstrap-valid-fraction-below-0.9", valid_replicates=valid
        )
    valid_fraction = valid/2000.0
    cutoff_equivalence = joint_analysis.nested_cutoff_equivalence_receipt(
        cutoff_samples,window_max=max(x_window),channel=channel
    ) if cutoff_samples else {"passed":False}
    offset_equivalence = (
        joint_analysis.nested_offset_equivalence_receipt(offset_samples)
        if channel=="spatial" and offset_samples else None
    )
    try:
        lower_band = _simultaneous_lower_band(point_window,sliced)
    except (RunnerError, joint_analysis.AnalysisError):
        return unresolved("simultaneous-positivity-band-unresolved")
    exponent_low,exponent_high = ((0.02,0.5) if channel=="spatial" else (0.01,1.25))
    point_power = next(item for item in comparison["models"] if item["model"]=="POWER")
    exponent_name = "eta" if channel == "spatial" else "alpha"
    exponent = (
        float(point_power["parameters"][exponent_name])
        if point_power.get("converged") is True
        and isinstance(point_power.get("parameters"), dict)
        and exponent_name in point_power["parameters"]
        else None
    )
    passed = (
        exponent is not None
        and comparison["nonnested_models_all_converged"] is True
        and comparison["power_margin_against_best_nonnested_alternative"]>=6.0
        and valid_fraction>=0.9
        and all(value>0.0 for value in lower_band)
        and exponent_low<=exponent<=exponent_high
        and cutoff_equivalence.get("passed") is True
        and (offset_equivalence is None or offset_equivalence.get("passed") is True)
    )
    bootstrap = {
        "resampling_unit":"ordered/disordered trajectory pair within unit seed",
        "within_trajectory":"circular moving-block bootstrap using the frozen tau-derived block length",
        "requested_replicates":2000,
        "valid_replicates":valid,
        "valid_fraction":valid_fraction,
        "simultaneous_lower_band":lower_band,
        "power_exponent_samples":power_samples,
        "nested_cutoff_equivalence":cutoff_equivalence,
        "nested_offset_equivalence":offset_equivalence,
        "passed":passed,
    }
    return bootstrap,comparison


def _admitted_pairs_for(
    by_key: Mapping[tuple[int,float,int],Mapping[str,dict[str,Any]]],
    *,
    L: int,
    beta: float,
    unit_seeds: Sequence[int],
) -> list[dict[str,dict[str,Any]]]:
    admitted: list[dict[str,dict[str,Any]]] = []
    for unit in unit_seeds:
        raw = by_key[(L,float(beta),unit)]
        pair = {name:raw[name] for name in ("ordered","disordered")}
        if all(
            not receipt["coupled_censor_receipt"]["censored"]
            and receipt.get("_pair_admission_passed") is True
            for receipt in pair.values()
        ):
            admitted.append(pair)
    return admitted


def _helicity_surface_bootstrap(
    *,
    by_key: Mapping[tuple[int,float,int],Mapping[str,dict[str,Any]]],
    prereg: Mapping[str,Any],
    trajectory_root: Path,
    rng: CounterRNG,
) -> tuple[dict[str,Any],dict[str,Any]]:
    cohort = prereg["fresh_cohort"]
    cell_pairs: dict[tuple[int,float],list[dict[str,dict[str,Any]]]] = {}
    records_cache: dict[str,list[dict[str,float]]] = {}
    point_rows: list[dict[str,float]] = []
    for L in cohort["sizes_L"]:
        for beta in cohort["betas"]:
            pairs = _admitted_pairs_for(
                by_key,L=L,beta=float(beta),unit_seeds=cohort["unit_seeds"]
            )
            if len(pairs)<3:
                continue
            cell_pairs[(L,float(beta))]=pairs
            values=[]
            for pair in pairs:
                values.append(0.5*(float(pair["ordered"]["helicity"])+float(pair["disordered"]["helicity"])))
                for receipt in pair.values():
                    key=receipt["trajectory_key_sha256"]
                    records_cache[key]=_load_observable_records(trajectory_root/key)
            point_rows.append({"L":float(L),"beta":float(beta),"g":float(beta)*joint_analysis.mean(values)})
    admitted_sizes = sorted({int(row["L"]) for row in point_rows})
    if len(admitted_sizes) < 4 or len(point_rows) < 20:
        return ({
            "point_fit": {
                "converged": False,
                "reason": "helicity-minimum-size-or-cell-gate",
                "admitted_sizes": admitted_sizes,
                "admitted_cells": len(point_rows),
            },
            "paired_moving_block_bootstrap_replicates": 0,
            "bootstrap_valid_fraction": 0.0,
            "compatibility": {"passed": False, "reason": "minimum-data-gate"},
            "beta_c_bootstrap_ci": None,
        }, {"converged": False, "reason": "minimum-data-gate"})
    try:
        point_fit=joint_analysis.fit_helicity_surface(point_rows)
    except joint_analysis.AnalysisError as error:
        unresolved = {
            "converged":False,
            "reason":"helicity-point-fit-unresolved",
            "detail":str(error)[:512],
            "admitted_sizes":admitted_sizes,
            "admitted_cells":len(point_rows),
        }
        return ({
            "point_fit":unresolved,
            "paired_moving_block_bootstrap_replicates":0,
            "bootstrap_valid_fraction":0.0,
            "compatibility":{"passed":False,"reason":"point-fit-unresolved"},
            "beta_c_bootstrap_ci":None,
        }, unresolved)
    amplitudes: list[float]=[]
    beta_locations: list[float]=[]
    for _ in range(2000):
        rows=[]
        for (L,beta),pairs in sorted(cell_pairs.items()):
            selected=[pairs[rng.randbelow(len(pairs))] for _ in pairs]
            pair_values=[]
            for pair in selected:
                initialization_values=[]
                for initialization in ("ordered","disordered"):
                    receipt=pair[initialization]
                    records=records_cache[receipt["trajectory_key_sha256"]]
                    indices=joint_analysis.moving_block_indices(
                        len(records),_bootstrap_block_length(receipt),rng
                    )
                    resampled=[records[index] for index in indices]
                    initialization_values.append(
                        joint_analysis.helicity_from_moments(resampled,L,beta)
                    )
                pair_values.append(0.5*sum(initialization_values))
            rows.append({"L":float(L),"beta":beta,"g":beta*joint_analysis.mean(pair_values)})
        try:
            fitted=joint_analysis.fit_helicity_surface(rows)
        except joint_analysis.AnalysisError:
            continue
        amplitudes.append(float(fitted["parameters"]["Acrit"]))
        beta_locations.append(float(fitted["parameters"]["beta_c"]))
    compatibility=(
        joint_analysis.helicity_compatibility_receipt(amplitudes)
        if len(amplitudes)>=1800 else {"passed":False,"replicates":len(amplitudes)}
    )
    receipt={
        "point_fit":point_fit,
        "paired_moving_block_bootstrap_replicates":len(amplitudes),
        "bootstrap_valid_fraction":len(amplitudes)/2000.0,
        "compatibility":compatibility,
        "beta_c_bootstrap_ci":[
            joint_analysis.quantile(beta_locations,0.025),
            joint_analysis.quantile(beta_locations,0.975),
        ] if beta_locations else None,
    }
    return receipt,point_fit


def _dynamic_beta_receipt(
    *,
    beta: float,
    by_key: Mapping[tuple[int,float,int],Mapping[str,dict[str,Any]]],
    cells: Mapping[str,Mapping[str,Any]],
    prereg: Mapping[str,Any],
    trajectory_root: Path,
    rng: CounterRNG,
) -> tuple[dict[str,Any],dict[str,Any]]:
    cohort=prereg["fresh_cohort"]
    levels=[str(value) for value in prereg["relaxation_and_censoring"]["crossing_levels_q"]]
    size_data: dict[int,dict[str,Any]]={}
    for L in cohort["sizes_L"]:
        cell=cells[f"L{L}-B{beta:.2f}"]
        if not cell.get("admissible"):
            continue
        pairs=_admitted_pairs_for(by_key,L=L,beta=beta,unit_seeds=cohort["unit_seeds"])
        if len(pairs)<3:
            continue
        colocated_power = bool(cell.get("spatial_power") and cell.get("temporal_power"))
        spatial_vectors,temporal_vectors=_paired_joint_dynamic_vectors(
            admitted_pairs=pairs,trajectory_root=trajectory_root,L=L,rng=rng,
            replicates=2000,include_spatial=colocated_power,
        )
        if len(temporal_vectors)!=2000:
            continue
        spatial_indices=list(range(1,L//4))
        lag_samples = pairs[0]["ordered"]["signed_temporal_correlation"]["lag_samples"]
        temporal_indices = [
            index for index, lag in enumerate(lag_samples) if 2 <= lag <= 3000
        ]
        temporal_x=[
            lag*cohort["sample_stride"]*cohort["dt"]
            for lag in pairs[0]["ordered"]["signed_temporal_correlation"]["lag_samples"]
        ]
        eta_samples: list[float|None]=[None]*2000
        alpha_samples: list[float|None]=[None]*2000
        crossing_samples: dict[str,list[dict[str,Any]|None]]={level:[] for level in levels}
        for temporal_vector in temporal_vectors:
            if temporal_vector is None:
                for level in levels:
                    crossing_samples[level].append(None)
                continue
            for level in levels:
                try:
                    crossing=joint_analysis.crossing_interval(
                        temporal_x,temporal_vector,float(level)
                    )
                except joint_analysis.AnalysisError:
                    crossing=None
                crossing_samples[level].append(crossing)
        if colocated_power and len(spatial_vectors)==2000:
            spatial_x=pairs[0]["ordered"]["signed_spatial_correlation"]["torus_chord"]
            valid_joint_indices = [
                index for index,(spatial_vector,temporal_vector) in enumerate(
                    zip(spatial_vectors,temporal_vectors,strict=True)
                )
                if spatial_vector is not None and temporal_vector is not None
            ]
            spatial_sliced=[
                [spatial_vectors[replicate][index] for index in spatial_indices]  # type: ignore[index]
                for replicate in valid_joint_indices
            ]
            temporal_sliced=[
                [temporal_vectors[replicate][index] for index in temporal_indices]  # type: ignore[index]
                for replicate in valid_joint_indices
            ]
            spatial_cov=temporal_cov=None
            if len(valid_joint_indices) >= 1800:
                try:
                    spatial_cov=joint_analysis.covariance_matrix(spatial_sliced)
                    temporal_cov=joint_analysis.covariance_matrix(temporal_sliced)
                except joint_analysis.AnalysisError:
                    spatial_cov=temporal_cov=None
            if spatial_cov is not None and temporal_cov is not None:
                for replicate in valid_joint_indices:
                    spatial_vector=spatial_vectors[replicate]
                    temporal_vector=temporal_vectors[replicate]
                    assert spatial_vector is not None and temporal_vector is not None
                    try:
                        spatial_fit=joint_analysis.fit_named_model(
                            [spatial_x[index] for index in spatial_indices],
                            [spatial_vector[index] for index in spatial_indices],
                            spatial_cov,channel="spatial",model_name="POWER",
                        )
                        temporal_fit=joint_analysis.fit_named_model(
                            [temporal_x[index] for index in temporal_indices],
                            [temporal_vector[index] for index in temporal_indices],
                            temporal_cov,channel="temporal",model_name="POWER",
                        )
                    except joint_analysis.AnalysisError:
                        continue
                    if spatial_fit.get("converged"):
                        eta_samples[replicate]=float(spatial_fit["parameters"]["eta"])
                    if temporal_fit.get("converged"):
                        alpha_samples[replicate]=float(temporal_fit["parameters"]["alpha"])
        size_data[L]={
            "eta":eta_samples,"alpha":alpha_samples,"crossings":crossing_samples,
            "point_crossings":cell["crossings"],"colocated_power":colocated_power,
        }
    colocated_sizes = sorted(
        L for L,data in size_data.items() if data["colocated_power"]
    )
    base_receipt={
        "predicate_id":"Z_RESOLVED_V2",
        "beta":beta,
        "admissible_sizes":sorted(size_data),
        "colocated_power_sizes":colocated_sizes,
        "z_resampling":"temporal unit-pair and moving-block draws over every admissible size",
        "dynamic_resampling":"identical unit-pair and moving-block draws across G, C, and tau on colocated POWER sizes",
    }
    if len(size_data)<4:
        return ({**base_receipt,"passed":False,"reason":"fewer-than-four-admissible-sizes"},
                {"beta":beta,"passed":False,"reason":"Z_RESOLVED_V2-false"})
    point_by_level: dict[str,list[dict[str,Any]]]={level:[] for level in levels}
    for L,data in size_data.items():
        for level in levels:
            point_by_level[level].append({"L":L,**data["point_crossings"][level]})
    exact_counts={
        level:sum(row["kind"]=="interval" for row in rows)
        for level,rows in point_by_level.items()
    }
    if any(count<3 for count in exact_counts.values()):
        return ({**base_receipt,"passed":False,"reason":"insufficient-exact-crossings","exact_crossing_sizes":exact_counts},
                {"beta":beta,"passed":False,"reason":"Z_RESOLVED_V2-false"})
    try:
        point_fit=joint_analysis.fit_shared_dynamic_exponent(point_by_level)
        q_specific={
            level:joint_analysis.fit_shared_dynamic_exponent({level:rows})["shared_z"]
            for level,rows in point_by_level.items()
        }
    except joint_analysis.AnalysisError as error:
        return ({
            **base_receipt,"passed":False,
            "reason":"shared-z-point-fit-unresolved",
            "detail":str(error)[:512],
            "exact_crossing_sizes":exact_counts,
        }, {"beta":beta,"passed":False,"reason":"Z_RESOLVED_V2-false"})
    z_samples=[]
    delta_samples=[]
    for replicate in range(2000):
        by_level={level:[] for level in levels}
        valid=True
        for L,data in size_data.items():
            for level in levels:
                crossing=data["crossings"][level][replicate]
                if crossing is None:
                    valid=False
                    break
                by_level[level].append({"L":L,**crossing})
            if not valid:
                break
        if not valid or any(sum(row["kind"]=="interval" for row in rows)<3 for rows in by_level.values()):
            continue
        try:
            z=joint_analysis.fit_shared_dynamic_exponent(by_level)["shared_z"]
        except joint_analysis.AnalysisError:
            continue
        z_samples.append(float(z))
        if len(colocated_sizes) >= 4:
            etas = [size_data[L]["eta"][replicate] for L in colocated_sizes]
            alphas = [size_data[L]["alpha"][replicate] for L in colocated_sizes]
            if all(value is not None for value in etas + alphas):
                delta_samples.append(
                    joint_analysis.mean([float(value) for value in alphas])
                    - joint_analysis.mean([float(value) for value in etas]) / float(z)
                )
    valid_fraction=len(z_samples)/2000.0
    if not z_samples:
        return ({**base_receipt,"passed":False,"reason":"no-valid-paired-bootstrap"},
                {"beta":beta,"passed":False,"reason":"no-valid-paired-bootstrap"})
    z_ci=[joint_analysis.quantile(z_samples,0.025),joint_analysis.quantile(z_samples,0.975)]
    z_pass=(
        valid_fraction>=0.9
        and z_ci[0]>=0.25 and z_ci[1]<=6.0
        and z_ci[1]-z_ci[0]<=1.0
        and max(abs(value-point_fit["shared_z"]) for value in q_specific.values())<=0.35
    )
    z_receipt={
        **base_receipt,"passed":z_pass,"point_fit":point_fit,
        "q_specific_z":q_specific,"exact_crossing_sizes":exact_counts,
        "bootstrap_replicates":len(z_samples),"bootstrap_valid_fraction":valid_fraction,
        "z_bootstrap_ci":z_ci,
    }
    delta_ci=[
        joint_analysis.quantile(delta_samples,0.05),
        joint_analysis.quantile(delta_samples,0.95),
    ] if delta_samples else [None,None]
    equivalence_pass=(
        bool(delta_samples)
        and delta_ci[0]>=-0.08 and delta_ci[1]<=0.08
        and delta_ci[1]-delta_ci[0]<=0.1
    )
    dynamic={
        "relation":"alpha - eta/z",
        "beta":beta,"paired_delta_samples":delta_samples,
        "estimate":joint_analysis.mean(delta_samples) if delta_samples else None,
        "ci_level":0.9,"ci":delta_ci,"equivalence_margin":0.08,
        "maximum_ci_width":0.1,
        "bootstrap_valid_fraction":len(delta_samples)/2000.0,
        "passed":equivalence_pass and z_pass and len(delta_samples)>=1800,
    }
    return z_receipt,dynamic


def _diagonal_covariance(vectors: Sequence[Sequence[float]]) -> list[list[float]]:
    if len(vectors) < 2:
        raise RunnerError("cell covariance needs at least two admitted pair vectors")
    width = len(vectors[0])
    if any(len(vector) != width for vector in vectors):
        raise RunnerError("cell vectors have inconsistent widths")
    # The full executor supplies moving-block paired replicates.  These pair
    # vectors are themselves block-composed receipt values, so the covariance
    # is estimated across the frozen pair resampling unit.
    replicates = [list(vector) for vector in vectors]
    return joint_analysis.covariance_matrix(replicates)


def build_cohort_analysis(
    ledger: Path,
    prereg: Mapping[str, Any],
    *,
    calibration_receipt: Mapping[str, Any],
    calibration_receipt_sha256: str,
    science_capability: _ScienceCapability,
) -> dict[str, Any]:
    """Assemble same-chain admission/model receipts for every frozen cell.

    The output retains all cell fits, paired moving-block bootstrap receipts,
    crossing intervals, and nested-extension equivalence decisions. Thresholds
    are read only from the prospectively corrected V3 preregistration.
    """
    receipts = _load_receipt_lines(ledger)
    expected = len(prereg["fresh_cohort"]["sizes_L"])*len(prereg["fresh_cohort"]["betas"])*len(prereg["fresh_cohort"]["unit_seeds"])*2
    if len(receipts) != expected:
        raise RunnerError("trajectory ledger does not contain the complete frozen cohort")
    by_key: dict[tuple[int, float, int], dict[str, dict[str, Any]]] = {}
    seen_primary: set[str] = set()
    for receipt in receipts:
        primary = receipt.get("primary_key")
        if not isinstance(primary, dict):
            raise RunnerError("trajectory receipt lacks its primary key")
        digest = sha256_bytes(canonical_bytes(primary))
        if digest in seen_primary or receipt.get("trajectory_key_sha256") != digest:
            raise RunnerError("trajectory primary key is duplicate or unbound")
        seen_primary.add(digest)
        key = (int(primary["L"]), float(primary["beta"]), int(primary["unit_seed"]))
        initialization = str(primary["initialization"])
        by_key.setdefault(key, {})[initialization] = receipt
    trajectory_root = ledger.parent/"trajectories"
    pair_admissions: dict[tuple[int,float,int],dict[str,Any]]={}
    for key,raw_pair in by_key.items():
        if set(raw_pair)!={"ordered","disordered"}:
            raise RunnerError("initialization pair is incomplete")
        admission=_pair_admission_receipt(raw_pair,trajectory_root=trajectory_root)
        pair_admissions[key]=admission
        for receipt in raw_pair.values():
            receipt["_pair_admission_passed"]=admission["passed"]
    cells: dict[str, Any] = {}
    critical = {float(value) for value in prereg["fresh_cohort"]["critical_window_betas"]}
    censored_critical = 0
    spatial_by_beta = {f"{beta:.2f}": False for beta in sorted(critical)}
    temporal_by_beta = {f"{beta:.2f}": False for beta in sorted(critical)}
    z_by_beta = {f"{beta:.2f}": False for beta in sorted(critical)}
    dynamic_by_beta = {f"{beta:.2f}": False for beta in sorted(critical)}
    analysis_seeds = prereg["provenance_and_freshness"]["analysis_seeds"]
    spatial_rng = CounterRNG(
        int(analysis_seeds["spatial_block_bootstrap"]),
        "authorized-analysis:spatial-moving-block",
        science_capability=science_capability,
    )
    temporal_rng = CounterRNG(
        int(analysis_seeds["temporal_block_bootstrap"]),
        "authorized-analysis:temporal-moving-block",
        science_capability=science_capability,
    )
    for L in prereg["fresh_cohort"]["sizes_L"]:
        for beta in prereg["fresh_cohort"]["betas"]:
            admitted_pairs: list[dict[str, dict[str, Any]]] = []
            cell_pair_admissions: dict[str,Any]={}
            for unit in prereg["fresh_cohort"]["unit_seeds"]:
                pair = by_key.get((L, float(beta), unit), {})
                if set(pair) != {"ordered", "disordered"}:
                    raise RunnerError("initialization pair is incomplete")
                cell_pair_admissions[str(unit)]=pair_admissions[(L,float(beta),unit)]
                if all(
                    not item["coupled_censor_receipt"]["censored"]
                    and item.get("_pair_admission_passed") is True
                    for item in pair.values()
                ):
                    admitted_pairs.append(pair)
            admissible = len(admitted_pairs) >= 3
            if beta in critical and not admissible:
                censored_critical += 1
            cell_id = f"L{L}-B{float(beta):.2f}"
            cell: dict[str, Any] = {
                "L": L,
                "beta": beta,
                "admitted_unit_pairs": len(admitted_pairs),
                "admissible": admissible,
                "spatial_windows": {},
                "temporal_windows": {},
                "crossings": {},
                "pair_admission_receipts":cell_pair_admissions,
            }
            if admissible:
                spatial_vectors = []
                temporal_vectors = []
                for pair in admitted_pairs:
                    gs = [pair[name]["signed_spatial_correlation"]["signed_G"] for name in ("ordered", "disordered")]
                    cs = [pair[name]["signed_temporal_correlation"]["signed_C"] for name in ("ordered", "disordered")]
                    spatial_vectors.append([0.5*(a+b) for a,b in zip(*gs)])
                    temporal_vectors.append([0.5*(a+b) for a,b in zip(*cs)])
                spatial_mean = [joint_analysis.mean([vector[index] for vector in spatial_vectors]) for index in range(len(spatial_vectors[0]))]
                temporal_mean = [joint_analysis.mean([vector[index] for vector in temporal_vectors]) for index in range(len(temporal_vectors[0]))]
                spatial_x = admitted_pairs[0]["ordered"]["signed_spatial_correlation"]["torus_chord"]
                temporal_x = [lag*prereg["fresh_cohort"]["sample_stride"]*prereg["fresh_cohort"]["dt"] for lag in admitted_pairs[0]["ordered"]["signed_temporal_correlation"]["lag_samples"]]
                spatial_bootstrap_vectors = _paired_moving_block_vectors(
                    admitted_pairs=admitted_pairs,
                    trajectory_root=trajectory_root,
                    L=L,
                    channel="spatial",
                    rng=spatial_rng,
                    replicates=2000,
                )
                temporal_bootstrap_vectors = _paired_moving_block_vectors(
                    admitted_pairs=admitted_pairs,
                    trajectory_root=trajectory_root,
                    L=L,
                    channel="temporal",
                    rng=temporal_rng,
                    replicates=2000,
                )
                for window in prereg["spatial_channel"]["fit_windows"]:
                    rmin = window["r_min"]
                    rmax = L//4 if window["r_max"] == "floor(L/4)" else L//5
                    indices = list(range(rmin-1, rmax))
                    if len(indices) < window["minimum_points"]:
                        continue
                    bootstrap,comparison = _window_bootstrap_receipt(
                        x=spatial_x,
                        point=spatial_mean,
                        bootstrap_vectors=spatial_bootstrap_vectors,
                        indices=indices,
                        channel="spatial",
                    )
                    cell["spatial_windows"][window["id"]] = {
                        "comparison":comparison,"bootstrap":bootstrap,
                    }
                for window in prereg["temporal_channel"]["lag_windows"]:
                    low = window["lag_min_samples"]
                    high = int(prereg["fresh_cohort"]["production_samples"]*window["lag_max_fraction_of_record"])
                    lag_samples = admitted_pairs[0]["ordered"][
                        "signed_temporal_correlation"
                    ]["lag_samples"]
                    indices = [
                        index for index, lag in enumerate(lag_samples)
                        if low <= lag <= high
                    ]
                    bootstrap,comparison = _window_bootstrap_receipt(
                        x=temporal_x,
                        point=temporal_mean,
                        bootstrap_vectors=temporal_bootstrap_vectors,
                        indices=indices,
                        channel="temporal",
                    )
                    cell["temporal_windows"][window["id"]] = {
                        "comparison":comparison,"bootstrap":bootstrap,
                    }
                for q in prereg["relaxation_and_censoring"]["crossing_levels_q"]:
                    cell["crossings"][str(q)] = joint_analysis.crossing_interval(temporal_x, temporal_mean, q)
                spatial_power_fits = [
                    model
                    for item in cell["spatial_windows"].values()
                    for model in item["comparison"].get("models", [])
                    if model.get("model") == "POWER"
                ]
                temporal_power_fits = [
                    model
                    for item in cell["temporal_windows"].values()
                    for model in item["comparison"].get("models", [])
                    if model.get("model") == "POWER"
                ]
                spatial_exponents = [
                    float(model["parameters"]["eta"])
                    for model in spatial_power_fits
                    if model.get("converged") is True
                    and isinstance(model.get("parameters"), dict)
                    and "eta" in model["parameters"]
                ]
                temporal_exponents = [
                    float(model["parameters"]["alpha"])
                    for model in temporal_power_fits
                    if model.get("converged") is True
                    and isinstance(model.get("parameters"), dict)
                    and "alpha" in model["parameters"]
                ]
                spatial_pass = (
                    len(cell["spatial_windows"])==3
                    and len(spatial_exponents)==3
                    and all(item["bootstrap"]["passed"] for item in cell["spatial_windows"].values())
                    and max(spatial_exponents)-min(spatial_exponents)<=0.08
                )
                temporal_pass = (
                    len(cell["temporal_windows"])==3
                    and len(temporal_exponents)==3
                    and all(item["bootstrap"]["passed"] for item in cell["temporal_windows"].values())
                    and max(temporal_exponents)-min(temporal_exponents)<=0.1
                )
                cell["spatial_power"] = spatial_pass
                cell["temporal_power"] = temporal_pass
            cells[cell_id] = cell
    all_betas = [float(value) for value in prereg["fresh_cohort"]["betas"]]
    spatial_quantifier = prereg["spatial_channel"]["beta_level_classification"]
    temporal_quantifier = prereg["temporal_channel"]["beta_level_classification"]
    if (
        spatial_quantifier["total_size_cells_per_beta"]
        != len(prereg["fresh_cohort"]["sizes_L"])
        or temporal_quantifier["total_size_cells_per_beta"]
        != len(prereg["fresh_cohort"]["sizes_L"])
    ):
        raise RunnerError("beta-level channel quantifier disagrees with the size ladder")
    spatial_power_all_betas: dict[str,bool] = {}
    temporal_power_all_betas: dict[str,bool] = {}
    for beta in all_betas:
        key = f"{beta:.2f}"
        beta_cells = [cells[f"L{L}-B{beta:.2f}"] for L in prereg["fresh_cohort"]["sizes_L"]]
        spatial_power_all_betas[key] = (
            sum(bool(cell.get("spatial_power")) for cell in beta_cells)
            >= spatial_quantifier["minimum_passing_size_cells"]
        )
        temporal_power_all_betas[key] = (
            sum(bool(cell.get("temporal_power")) for cell in beta_cells)
            >= temporal_quantifier["minimum_passing_size_cells"]
        )
    for beta in sorted(critical):
        key = f"{beta:.2f}"
        spatial_by_beta[key] = spatial_power_all_betas[key]
        temporal_by_beta[key] = temporal_power_all_betas[key]
    dynamic_rng=CounterRNG(
        int(analysis_seeds["paired_dynamic_bootstrap"]),
        "authorized-analysis:paired-dynamic",
        science_capability=science_capability,
    )
    z_receipts: dict[str,Any]={}
    dynamic_receipts: dict[str,Any]={}
    for beta in sorted(critical):
        key=f"{beta:.2f}"
        z_receipt,dynamic_receipt=_dynamic_beta_receipt(
            beta=beta,by_key=by_key,cells=cells,prereg=prereg,
            trajectory_root=trajectory_root,rng=dynamic_rng,
        )
        z_receipts[key]=z_receipt
        dynamic_receipts[key]=dynamic_receipt
        z_by_beta[key]=bool(z_receipt.get("passed")) and censored_critical<=5
        dynamic_by_beta[key]=bool(dynamic_receipt.get("passed")) and z_by_beta[key]
    helicity_rng=CounterRNG(
        int(analysis_seeds["helicity_bootstrap"]),
        "authorized-analysis:helicity-surface",
        science_capability=science_capability,
    )
    helicity_receipt,helicity_point_fit=_helicity_surface_bootstrap(
        by_key=by_key,prereg=prereg,trajectory_root=trajectory_root,rng=helicity_rng,
    )
    helicity_locations=(
        [float(helicity_point_fit["parameters"]["beta_c"])]
        if helicity_receipt["compatibility"].get("passed") is True
        and helicity_receipt["bootstrap_valid_fraction"]>=0.9
        else []
    )
    off_critical: dict[str, Any] = {
        "authority": "report-only-never-enters-primary-token",
        "control_outcomes_are_reported_not_relabelled": True,
        "hot": {},
        "cold": {},
    }
    for label, beta_values in (
        ("hot", prereg["off_critical_controls"]["hot_betas"]),
        ("cold", prereg["off_critical_controls"]["cold_betas"]),
    ):
        for beta in beta_values:
            beta_cells = [
                cells[f"L{L}-B{float(beta):.2f}"]
                for L in prereg["fresh_cohort"]["sizes_L"]
            ]
            off_critical[label][f"{float(beta):.2f}"] = {
                "admissible_cells": sum(bool(cell.get("admissible")) for cell in beta_cells),
                "spatial_power_cells": sum(bool(cell.get("spatial_power")) for cell in beta_cells),
                "temporal_power_cells": sum(bool(cell.get("temporal_power")) for cell in beta_cells),
                "prediction": prereg["off_critical_controls"][f"{label}_prediction"],
            }
    calibration_checks = calibration_receipt["checks"]
    instrument_controls = {
        "authority": "governed-pre-unblinding-synthetic-controls-only",
        "calibration_receipt_sha256": calibration_receipt_sha256,
        "time_origin_block_shuffle": calibration_checks["temporal_time_shuffle_false_power_rate"],
        "site_permutation": {
            "passed": calibration_checks["spatial_site_permutation_rejects_power"]
        },
        "planted_nonnested_temporal_families": calibration_checks["temporal_correct_family_rate"],
        "planted_low_magnetization_gauge_failures": {
            "passed": calibration_checks["low_magnetization_gauge_failures_recovered"]
        },
        "helicity_anti_smuggling_amplitudes": {
            "passed": calibration_checks[
                "helicity_anti_smuggling_amplitudes_recovered"
            ]
        },
        "enters_primary_token": False,
    }
    connected_task_signal = {
        "status": "NOT_INSTANTIATED_NO_REGISTERED_TASK_ARTIFACT",
        "terminal_token": "NO-CONNECTED-TASK-SIGNAL",
        "enters_primary_token": False,
        "signed_observations_clipped_or_absolutized": False,
        "task_signal_horizon": None,
        "ceiling": prereg["connected_task_signal_optional"]["ceiling"],
    }
    secondary_observables = {
        name: "NOT_INSTANTIATED_NO_TYPED_OBSERVABLE"
        for name in prereg["secondary_only"]["optional_observables"]
        if name != "connected task signal"
    }
    secondary_observables["connected task signal"] = connected_task_signal["status"]
    primary_bindings = {
        field: sorted({str(receipt["primary_key"][field]) for receipt in receipts})
        for field in ("prereg_sha256", "code_sha256", "environment_sha256")
    }
    if any(len(values) != 1 for values in primary_bindings.values()):
        raise RunnerError("trajectory cohort crossed a provenance binding")
    provenance_receipt = {
        "trajectory_primary_keys_unique": len(seen_primary) == len(receipts),
        "complete_frozen_grid": len(receipts) == expected,
        "prereg_sha256": primary_bindings["prereg_sha256"][0],
        "code_sha256": primary_bindings["code_sha256"][0],
        "environment_sha256": primary_bindings["environment_sha256"][0],
        "calibration_receipt_sha256": calibration_receipt_sha256,
        "passed": True,
    }
    observed_unit_seeds = sorted({
        int(receipt["primary_key"]["unit_seed"]) for receipt in receipts
    })
    observed_trajectory_seeds = sorted({
        int(receipt["primary_key"][field])
        for receipt in receipts
        for field in ("anneal_seed", "production_seed")
    })
    provenance = prereg["provenance_and_freshness"]
    observed_all_new = sorted({
        *observed_unit_seeds,
        *observed_trajectory_seeds,
        *[int(value) for value in provenance["analysis_seeds"].values()],
        *[int(value) for value in calibration_receipt["synthetic_calibration_seeds"]],
    })
    census_digests = seed_census_digests(provenance, observed_all_new)
    if (
        observed_unit_seeds != [int(value) for value in provenance["fresh_unit_seeds"]]
        or observed_trajectory_seeds != [
            int(value) for value in provenance["explicit_trajectory_seeds"]
        ]
        or observed_all_new != [int(value) for value in provenance["all_new_seed_values"]]
        or census_digests["prior_seed_universe_sha256"]
        != provenance["prior_seed_universe"]["expanded_sha256"]
        or census_digests["full_seed_census_sha256"]
        != provenance["seed_census_sha256"]
        or provenance["collision_count"] != 0
    ):
        raise RunnerError("executed seed census differs from the frozen collision-free census")
    seed_census_receipt = {
        "fresh_unit_seeds": observed_unit_seeds,
        "trajectory_seeds": observed_trajectory_seeds,
        "analysis_seeds": dict(provenance["analysis_seeds"]),
        "initialized_analysis_streams": [
            "spatial_block_bootstrap",
            "temporal_block_bootstrap",
            "paired_dynamic_bootstrap",
            "helicity_bootstrap",
        ],
        "registered_but_uninstantiated_analysis_streams": [
            "stationarity",
            "connected_task_null_bootstrap",
        ],
        "synthetic_calibration_seeds": list(
            calibration_receipt["synthetic_calibration_seeds"]
        ),
        **census_digests,
        "collision_count": 0,
        "passed": True,
    }
    pair_receipts = list(pair_admissions.values())
    same_chain_receipt = {
        "trajectory_count": len(receipts),
        "unique_primary_key_count": len(seen_primary),
        "all_channels_coupled": all(
            receipt["coupled_censor_receipt"]["all_channels_coupled"] is True
            for receipt in receipts
        ),
        "all_model_inputs_come_from_embedded_trajectory_receipts": True,
        "passed": True,
    }
    stationarity_receipt = {
        "initialization_pair_count": len(pair_receipts),
        "passing_initialization_pair_count": sum(
            bool(receipt["passed"]) for receipt in pair_receipts
        ),
        "pair_receipts_embedded_in_cells": True,
    }
    gauge_receipt = {
        "trajectory_count": len(receipts),
        "passing_trajectory_count": sum(
            bool(receipt["gauge_receipt"]["passed"]) for receipt in receipts
        ),
        "minimum_valid_origin_fraction_per_lag": prereg["gauge_contract"][
            "minimum_valid_origin_fraction_per_lag"
        ],
        "signed_values_preserved": True,
    }
    coupled_censor_receipt = {
        "trajectory_local_censor_count": sum(
            bool(receipt["coupled_censor_receipt"]["censored"])
            for receipt in receipts
        ),
        "effective_trajectory_censor_count_after_pair_admission": sum(
            bool(receipt["coupled_censor_receipt"]["censored"])
            or not pair_admissions[key]["passed"]
            for key, pair in by_key.items()
            for receipt in pair.values()
        ),
        "censored_critical_cell_count": censored_critical,
        "all_channels_coupled": True,
    }
    model_comparison_receipt = {
        "cell_count": len(cells),
        "spatial_window_receipt_count": sum(
            len(cell["spatial_windows"]) for cell in cells.values()
        ),
        "temporal_window_receipt_count": sum(
            len(cell["temporal_windows"]) for cell in cells.values()
        ),
        "original_scale_correlated_gls": True,
        "nonnested_aicc_and_nested_equivalence_separated": True,
        "cell_receipts_embedded": True,
    }
    receipt_index = {
        "provenance_receipt": "#/provenance_receipt",
        "seed_census_receipt": "#/seed_census_receipt",
        "same_chain_receipt": "#/same_chain_receipt",
        "stationarity_receipt": "#/stationarity_receipt",
        "gauge_receipt": "#/gauge_receipt",
        "coupled_censor_receipt": "#/coupled_censor_receipt",
        "model_comparison_receipt": "#/model_comparison_receipt",
        "Z_RESOLVED_V2_receipt": "#/Z_RESOLVED_V2_receipts",
        "paired_dynamic_equivalence_receipt": "#/paired_dynamic_equivalence_receipts",
        "helicity_compatibility_receipt": "#/helicity_compatibility_receipt",
        "adjudication_receipt": "adjudication.json",
    }
    if set(receipt_index) != set(
        prereg["semantic_record_contract"]["required_receipts"]
    ):
        raise RunnerError("executable receipt index differs from the frozen semantic contract")
    return {
        "schema_version": "critical-memory-bkt-cohort-analysis-v1",
        "same_chain": True,
        "signed_original_scale": True,
        "trajectory_count": len(receipts),
        "required_receipt_index": receipt_index,
        "provenance_receipt": provenance_receipt,
        "seed_census_receipt": seed_census_receipt,
        "same_chain_receipt": same_chain_receipt,
        "stationarity_receipt": stationarity_receipt,
        "gauge_receipt": gauge_receipt,
        "coupled_censor_receipt": coupled_censor_receipt,
        "model_comparison_receipt": model_comparison_receipt,
        "critical_censor_count": censored_critical,
        "critical_censor_fraction": censored_critical/20.0,
        "cells": cells,
        "spatial_power_all_betas": spatial_power_all_betas,
        "temporal_power_all_betas": temporal_power_all_betas,
        "has_spatial_power_global": any(spatial_power_all_betas.values()),
        "has_temporal_power_global": any(temporal_power_all_betas.values()),
        "spatial_power_by_beta": spatial_by_beta,
        "temporal_power_by_beta": temporal_by_beta,
        "Z_RESOLVED_V2_by_beta": z_by_beta,
        "dynamic_equivalence_by_beta": dynamic_by_beta,
        "Z_RESOLVED_V2_receipts":z_receipts,
        "paired_dynamic_equivalence_receipts":dynamic_receipts,
        "helicity_compatibility_locations": helicity_locations,
        "helicity_compatibility_receipt":helicity_receipt,
        "off_critical_control_receipt": off_critical,
        "negative_instrument_control_receipt": instrument_controls,
        "connected_task_signal_receipt": connected_task_signal,
        "secondary_observables_receipt": {
            "enters_primary_token": False,
            "values": secondary_observables,
            "heterogeneous_scalar_interpretation_forbidden": True,
        },
        "analysis_pipeline_complete":True,
    }


def build_adjudication(analysis: Mapping[str, Any]) -> dict[str, Any]:
    invalid: list[str] = []
    if analysis["critical_censor_count"] > 5:
        invalid.append("INVALID-CENSOR-CAP")
    return joint_analysis.adjudicate(
        invalid_reasons=invalid,
        spatial_by_beta=analysis["spatial_power_by_beta"],
        temporal_by_beta=analysis["temporal_power_by_beta"],
        has_spatial_power_global=analysis["has_spatial_power_global"],
        has_temporal_power_global=analysis["has_temporal_power_global"],
        z_resolved_by_beta=analysis["Z_RESOLVED_V2_by_beta"],
        dynamic_by_beta=analysis["dynamic_equivalence_by_beta"],
        helicity_locations=analysis["helicity_compatibility_locations"],
        critical_censor_count=analysis["critical_censor_count"],
    )


def seal_manifest(output: Path) -> dict[str, Any]:
    files = []
    for path in sorted(output.rglob("*")):
        relative = path.relative_to(output).as_posix()
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise RunnerError(f"output contains a nonliteral entry: {relative}")
        if path.is_file() and relative not in {
            "run_manifest.json", "RUN_COMPLETE.json", "RUN_INVALID.json"
        }:
            raw = path.read_bytes()
            files.append({"path": relative, "bytes": len(raw), "sha256": sha256_bytes(raw)})
    return {
        "schema_version": "critical-memory-bkt-output-manifest-v1",
        "allow_extra": False,
        "files": files,
        "file_count": len(files),
        "total_bytes": sum(item["bytes"] for item in files),
        "inventory_sha256": sha256_bytes(canonical_bytes(files)),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    project = subparsers.add_parser("project", help="report exact frozen work counts without RNG")
    project.add_argument("--site-updates-per-second", type=float)
    preflight = subparsers.add_parser("preflight", help="validate the external gate without spending it")
    preflight.add_argument("--authorization", type=Path, required=True)
    execute_parser = subparsers.add_parser("execute", help="spend the one-shot lease and run")
    execute_parser.add_argument("--authorization", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "project":
            _, prereg = load_and_validate_static_contract()
            print(canonical_bytes(runtime_projection(prereg, args.site_updates_per_second)).decode())
            return 0
        try:
            gate = validate_execution_gate(args.authorization)
        except (PreflightRefusal, RunnerError, joint_analysis.AnalysisError) as error:
            print(canonical_bytes({
                "schema_version": "critical-memory-bkt-preflight-refusal-v1",
                "passed": False,
                "exit": 125,
                "reason": str(error)[:4096],
                "rng_constructed": False,
                "output_created": False,
                "lease_spent": False,
            }).decode(), file=sys.stderr)
            return 125
        if args.command == "preflight":
            print(canonical_bytes({
                "schema_version": "critical-memory-bkt-preflight-v1",
                "passed": True,
                "authorization_sha256": gate.authorization_sha256,
                "work_id": gate.lease["scientific_work_id"],
                "output": str(gate.output),
                "rng_constructed": False,
                "lease_spent": False,
            }).decode())
            return 0
        print(canonical_bytes(execute(gate)).decode())
        return 0
    except (RunnerError, joint_analysis.AnalysisError) as error:
        print(f"JOINT BKT RUNNER FAILED: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
