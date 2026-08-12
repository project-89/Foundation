#!/usr/bin/env python3
"""Deterministic Living Mind development harness.

This is a scaffold, not a scientific mechanism.  It supplies deterministic
streams, narrow organ-owned state ports, strict JSON, and replayable event
provenance so that mechanisms can be imported one at a time without silently
becoming evidence.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import platform
import re
import secrets
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping

import numpy as np

from adapters import u1_causal_seam, u1_substrate_seam
from adapters.u1_body import U1FormulaError


ROOT = Path(__file__).resolve().parents[2]
ARCHITECTURE_PATH = ROOT / "program" / "architecture" / "living_mind.json"
REGISTRY_PATH = Path(__file__).with_name("mechanisms.json")
EVIDENCE_LEDGER_PATH = Path(__file__).with_name("evidence_ledger.json")
ADAPTERS_DIR = Path(__file__).resolve().parent / "adapters"
U1_BODY_PATH = ADAPTERS_DIR / "u1_body.py"
U1_SUBSTRATE_SEAM_PATH = ADAPTERS_DIR / "u1_substrate_seam.py"
U1_CAUSAL_SEAM_PATH = ADAPTERS_DIR / "u1_causal_seam.py"
U1_CAUSAL_REPLAY_PATH = ADAPTERS_DIR / "u1_causal_replay.py"
ADAPTER_GENERATION = "u1_causal_seam_v2"
MANIFESTS_DIR = Path(__file__).with_name("manifests")
EXECUTION_MANIFEST_KIND = "lm_core_execution_manifest"
EXECUTION_MANIFEST_AUTHORITY = "immutable_execution_facts_no_status_or_review"

SCAFFOLD_CONTROL = "unimplemented"
SUBSTRATE_BACKEND = "u1_reciprocal_drift"
# The preregistered (SUBSTRATE_SEAM_PREREG_V2 + v2.1 + A4) online causal seam.
# It is a SEPARATE backend from the retracted transcribed seam above, which is
# kept intact as the reviewed negative boundary and as the walker's negative
# fixture: a transcribed run must FAIL the independent trace walker.
CAUSAL_BACKEND = "u1_reciprocal_drift_causal"
SEAM_BACKENDS = {SUBSTRATE_BACKEND, CAUSAL_BACKEND}
BODY_BACKENDS = {SCAFFOLD_CONTROL, *SEAM_BACKENDS}
CONNECTION_MODES = {SCAFFOLD_CONTROL}
RETENTION_CARRIERS = {SCAFFOLD_CONTROL}
HEX40 = re.compile(r"[0-9a-f]{40}")
HEX64 = re.compile(r"[0-9a-f]{64}")
STATE_KEY = re.compile(r"heartbeat/(C[0-5])")

# The architecture has no organ named SUBSTRATE.  Its substrate organ is BODY
# (claim LM-BODY-RECIPROCAL), whose adapter is bound to Foundation/Rung0_Substrate.
SUBSTRATE_ORGAN = "BODY"
SUBSTRATE_CLOCK = "C0"
SUBSTRATE_PLAN_KEY = "substrate/plan"
SUBSTRATE_STEP_KEY = "substrate/step"
# The immutable coupling-initialization cell of the causal seam.  Unlike
# `substrate/plan` it carries the coupling MATRIX and the initial phase vector
# themselves, so the trajectory is recomputable from the record alone (prereg
# v2 section 3.2), and it is what every step's `coupling` read receipt sources.
SUBSTRATE_COUPLING_KEY = "substrate/coupling"
SUBSTRATE_DISABLED = {
    "substrate_nodes": 0,
    "substrate_step_size": 0.0,
    "substrate_step_count": 0,
    "substrate_direction": "none",
    "substrate_allow_unstable_step": False,
}

SEAM_IMPLEMENTATION_STATUS = "u1_reciprocal_drift_seam"
NOOP_IMPLEMENTATION_STATUS = "noop_scaffold"
ALLOWED_IMPLEMENTATION_STATUS = {NOOP_IMPLEMENTATION_STATUS, SEAM_IMPLEMENTATION_STATUS}
ALLOWED_DEVELOPMENT_STATUS = {
    "not_imported",
    # A builder-run, UNPREREGISTERED, non-causally-traced result. Named 2026-08-05 after the
    # substrate-seam review returned FATAL for the demonstration claim and PASS for the
    # mathematics: the equation moved, but the court did not witness it move. Distinct from a
    # demonstration and it may never be promoted into one -- a replacement experiment must be
    # preregistered ALONE and causally traced.
    "post_hoc_development_diagnostic_unpreregistered",
    # Preregistered (prereg committed BEFORE any runner or result) and causally traced.
    "development_demonstration",
}
DIAGNOSTIC_DEVELOPMENT_STATUS = "post_hoc_development_diagnostic_unpreregistered"

# --- Chassis: a mechanism record carries THREE orthogonal states. ---
# The full field set of one mechanism record in the organ-adapter registry.
MECHANISM_RECORD_FIELDS = frozenset({
    "organ_id", "claim_id", "depends_on", "clocks", "rung_ids", "feature_flag",
    "implementation_status", "development_status", "independent_validation",
    "integration_status", "counts_toward_gate", "formal_nodes",
    "empirical_artifacts", "known_defects",
})
# EXECUTION-MANIFEST fields are facts ABOUT A RUN: which organ, which flag, which
# clocks/rungs it is bound to, and which implementation vocabulary was live when
# it ran. They are pure functions of the architecture and the committed adapter
# set, so they are immutable over a mechanism's life. Only these enter the digest
# that a sealed execution record binds and validates against forever.
EXECUTION_MANIFEST_MECHANISM_FIELDS = (
    "organ_id", "claim_id", "depends_on", "clocks", "rung_ids",
    "feature_flag", "implementation_status",
)
# STATUS/REVIEW fields are the mechanism's mutable lifecycle. They change lawfully
# as a mechanism is reviewed, integrated, or annotated, and they MUST NOT enter
# the immutable digest -- otherwise a later, lawful status edit would retroactively
# break every already-sealed record that hashed the whole registry file.
STATUS_REVIEW_MECHANISM_FIELDS = (
    "development_status", "independent_validation", "integration_status",
    "counts_toward_gate", "formal_nodes", "empirical_artifacts", "known_defects",
)
# The split must remain a clean partition: nothing may be both a run-fact and a
# lifecycle-fact, and every registered field must land on exactly one side.
assert set(EXECUTION_MANIFEST_MECHANISM_FIELDS).isdisjoint(STATUS_REVIEW_MECHANISM_FIELDS)
assert (
    set(EXECUTION_MANIFEST_MECHANISM_FIELDS) | set(STATUS_REVIEW_MECHANISM_FIELDS)
    == set(MECHANISM_RECORD_FIELDS)
)


class RigError(RuntimeError):
    """Base class for fail-closed harness errors."""


class OwnershipError(RigError):
    """Raised when an organ attempts to mutate another organ's state."""


class TruthAccessError(RigError):
    """Raised when an undeclared cross-organ read is attempted."""


def _reject_json_constant(token: str) -> None:
    raise RigError(f"non-finite JSON constant is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise RigError(f"duplicate JSON key is forbidden: {key}")
        value[key] = item
    return value


def jsonable(value: Any) -> Any:
    """Return strict-JSON data or reject before it reaches state or trace."""

    if isinstance(value, np.ndarray):
        return [jsonable(item) for item in value.tolist()]
    if isinstance(value, np.generic):
        return jsonable(value.item())
    if isinstance(value, dict):
        if any(not isinstance(key, str) for key in value):
            raise RigError("trace mappings require string keys")
        return {key: jsonable(item) for key, item in sorted(value.items())}
    if isinstance(value, (list, tuple)):
        return [jsonable(item) for item in value]
    if value is None or isinstance(value, (bool, int, str)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise RigError("non-finite floating-point values are forbidden")
        return value
    raise RigError(f"value is not trace-serializable: {type(value).__name__}")


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        jsonable(value),
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def git_blob_id(value: bytes) -> str:
    header = f"blob {len(value)}\0".encode("ascii")
    return hashlib.sha1(header + value, usedforsecurity=False).hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_json_constant,
        )
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise RigError(f"invalid JSON object {path}: {error}") from error
    if not isinstance(value, dict):
        raise RigError(f"expected JSON object: {path}")
    return value


def load_architecture() -> tuple[dict[str, Any], dict[str, Any]]:
    raw = ARCHITECTURE_PATH.read_bytes()
    architecture = json.loads(
        raw,
        object_pairs_hook=_unique_object,
        parse_constant=_reject_json_constant,
    )
    identity = {
        "path": str(ARCHITECTURE_PATH.relative_to(ROOT)),
        "blob": git_blob_id(raw),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
        "id": architecture["id"],
        "version": architecture["version"],
    }
    return architecture, identity


def _git_bytes(*args: str) -> bytes:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise RigError(f"git provenance check failed: git {' '.join(args)}: {detail}")
    return result.stdout


def validate_architecture_binding(
    architecture_identity: dict[str, Any], bound: dict[str, Any]
) -> None:
    expected_keys = {"path", "id", "version", "commit", "blob", "bytes", "sha256"}
    if set(bound) != expected_keys:
        raise RigError("mechanism registry architecture binding has unexpected fields")
    for key in ("path", "id", "version", "blob", "bytes", "sha256"):
        if bound.get(key) != architecture_identity.get(key):
            raise RigError(f"mechanism registry architecture {key} mismatch")
    commit = bound.get("commit")
    if not isinstance(commit, str) or HEX40.fullmatch(commit) is None:
        raise RigError("architecture commit must be a full lowercase Git object ID")
    _git_bytes("cat-file", "-e", f"{commit}^{{commit}}")
    if subprocess.run(
        ["git", "merge-base", "--is-ancestor", commit, "HEAD"],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    ).returncode != 0:
        raise RigError("architecture binding commit is not an ancestor of HEAD")
    resolved_blob = _git_bytes("rev-parse", f"{commit}:{bound['path']}").decode().strip()
    if resolved_blob != bound["blob"]:
        raise RigError("architecture commit/path does not resolve to the bound blob")
    if _git_bytes("show", f"{commit}:{bound['path']}") != ARCHITECTURE_PATH.read_bytes():
        raise RigError("architecture binding bytes differ from the working artifact")


@dataclass(frozen=True)
class RigConfig:
    root_seed: int
    enabled_organs: tuple[str, ...]
    steps: int = 1
    replicate: int = 0
    arm: str = "scaffold"
    body_backend: str = SCAFFOLD_CONTROL
    connection_mode: str = SCAFFOLD_CONTROL
    retention_carrier: str = SCAFFOLD_CONTROL
    teacher_enabled: bool = False
    oracle_enabled: bool = False
    substrate_nodes: int = 0
    substrate_step_size: float = 0.0
    substrate_step_count: int = 0
    substrate_direction: str = "none"
    substrate_allow_unstable_step: bool = False

    def _normalized_substrate(self, enabled: tuple[str, ...]) -> None:
        """Fail closed on every substrate-seam configuration mistake."""

        declared = {name: getattr(self, name) for name in SUBSTRATE_DISABLED}
        if self.body_backend not in SEAM_BACKENDS:
            for name, sentinel in SUBSTRATE_DISABLED.items():
                if type(declared[name]) is not type(sentinel) or declared[name] != sentinel:
                    raise RigError(
                        f"substrate parameter {name} requires body_backend={SUBSTRATE_BACKEND}"
                    )
            return
        if enabled != (SUBSTRATE_ORGAN,):
            raise RigError(
                f"ISOLATED_UNIT_REQUIRED: body_backend={self.body_backend} runs with "
                f"{SUBSTRATE_ORGAN} as the only enabled organ"
            )
        if self.body_backend == CAUSAL_BACKEND and self.steps != 1:
            # The frozen A4 trace grammar is stated per run; a second episode
            # would append a second grammar to the same event log.
            raise RigError("SINGLE_EPISODE_REQUIRED: the causal seam runs exactly one episode")
        _strict_int(self.substrate_nodes, label="substrate_nodes", minimum=2)
        if _strict_float(self.substrate_step_size, label="substrate_step_size") <= 0.0:
            raise RigError("substrate_step_size must be strictly positive")
        _strict_int(self.substrate_step_count, label="substrate_step_count", minimum=1)
        if self.substrate_direction not in u1_substrate_seam.DIRECTIONS:
            raise RigError(
                f"substrate_direction must be one of {list(u1_substrate_seam.DIRECTIONS)}"
            )
        if (
            self.substrate_allow_unstable_step is not True
            and self.substrate_allow_unstable_step is not False
        ):
            raise RigError("substrate_allow_unstable_step must be a boolean")

    def normalized(self, known_organs: Iterable[str]) -> "RigConfig":
        known = set(known_organs)
        enabled = tuple(sorted(set(self.enabled_organs)))
        unknown = sorted(set(enabled) - known)
        if unknown:
            raise RigError(f"unknown enabled organs: {unknown}")
        if isinstance(self.root_seed, bool) or not isinstance(self.root_seed, int) or self.root_seed < 0:
            raise RigError("root_seed must be a non-negative integer")
        if not isinstance(self.steps, int) or self.steps < 1:
            raise RigError("steps must be positive")
        if not isinstance(self.replicate, int) or self.replicate < 0:
            raise RigError("replicate must be non-negative")
        if not isinstance(self.arm, str) or not self.arm:
            raise RigError("arm must be a non-empty string")
        controls = {
            "body_backend": (self.body_backend, BODY_BACKENDS),
            "connection_mode": (self.connection_mode, CONNECTION_MODES),
            "retention_carrier": (self.retention_carrier, RETENTION_CARRIERS),
        }
        for name, (value, allowed) in controls.items():
            if value not in allowed:
                raise RigError(f"UNIMPLEMENTED_CONTROL: {name}={value}")
        if self.teacher_enabled:
            raise RigError("UNIMPLEMENTED_CONTROL: teacher_enabled")
        if self.oracle_enabled:
            raise RigError("UNIMPLEMENTED_CONTROL: oracle_enabled")
        self._normalized_substrate(enabled)
        return RigConfig(
            root_seed=self.root_seed,
            enabled_organs=enabled,
            steps=self.steps,
            replicate=self.replicate,
            arm=self.arm,
            body_backend=self.body_backend,
            connection_mode=self.connection_mode,
            retention_carrier=self.retention_carrier,
            teacher_enabled=False,
            oracle_enabled=False,
            substrate_nodes=self.substrate_nodes,
            substrate_step_size=self.substrate_step_size,
            substrate_step_count=self.substrate_step_count,
            substrate_direction=self.substrate_direction,
            substrate_allow_unstable_step=self.substrate_allow_unstable_step,
        )

    def as_dict(self) -> dict[str, Any]:
        return {
            "root_seed": self.root_seed,
            "enabled_organs": list(self.enabled_organs),
            "steps": self.steps,
            "replicate": self.replicate,
            "arm": self.arm,
            "body_backend": self.body_backend,
            "connection_mode": self.connection_mode,
            "retention_carrier": self.retention_carrier,
            "teacher_enabled": self.teacher_enabled,
            "oracle_enabled": self.oracle_enabled,
            "substrate_nodes": self.substrate_nodes,
            "substrate_step_size": self.substrate_step_size,
            "substrate_step_count": self.substrate_step_count,
            "substrate_direction": self.substrate_direction,
            "substrate_allow_unstable_step": self.substrate_allow_unstable_step,
        }


class KeyedRNGFactory:
    """Derive draw-role-specific PCG64DXSM streams without Python hash()."""

    algorithm_id = "lm-core-sha256-seedsequence-pcg64dxsm-v2"

    def __init__(self, root_seed: int):
        if isinstance(root_seed, bool) or not isinstance(root_seed, int) or root_seed < 0:
            raise RigError("root_seed must be a non-negative integer")
        self.root_seed = root_seed

    def descriptor(
        self,
        organ: str,
        arm: str,
        episode: int,
        replicate: int,
        *,
        component: str,
        operation: str,
        sample: int,
    ) -> dict[str, Any]:
        key = {
            "algorithm_id": self.algorithm_id,
            "root_seed": self.root_seed,
            "organ": organ,
            "arm": arm,
            "episode": episode,
            "replicate": replicate,
            "component": component,
            "operation": operation,
            "sample": sample,
        }
        digest = sha256_bytes(canonical_bytes(key))
        entropy = [
            int.from_bytes(bytes.fromhex(digest)[offset : offset + 4], "big")
            for offset in range(0, 32, 4)
        ]
        return {"key": key, "stream_id": digest, "entropy_u32": entropy}

    def stream(self, *args: Any, **kwargs: Any) -> tuple[dict[str, Any], np.random.Generator]:
        descriptor = self.descriptor(*args, **kwargs)
        seed_sequence = np.random.SeedSequence(descriptor["entropy_u32"])
        generator = np.random.Generator(np.random.PCG64DXSM(seed_sequence))
        return descriptor, generator


@dataclass(frozen=True)
class ReadGrant:
    owner: str
    key: str
    requester: str
    clock: str


@dataclass(frozen=True)
class ReadReceipt:
    run_id: str
    requester: str
    owner: str
    key: str
    version: int
    value_sha256: str
    source_write_event_id: str
    read_event_id: str


@dataclass(frozen=True)
class Observation:
    value: Any
    receipt: ReadReceipt


@dataclass(frozen=True)
class StateCell:
    value_bytes: bytes
    value_sha256: str
    version: int
    write_event_id: str
    previous_write_event_id: str | None


@dataclass(frozen=True)
class StoreSnapshot:
    cells: dict[str, dict[str, StateCell]]
    events: tuple[dict[str, Any], ...]


def _strict_int(value: Any, *, label: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise RigError(f"{label} must be an integer >= {minimum}")
    return value


def _strict_float(value: Any, *, label: str, minimum: float | None = None) -> float:
    if isinstance(value, bool) or not isinstance(value, float):
        raise RigError(f"{label} must be a float")
    if not math.isfinite(value):
        raise RigError(f"{label} must be finite")
    if minimum is not None and value < minimum:
        raise RigError(f"{label} must be >= {minimum}")
    return value


def state_key_clock(key: str) -> str:
    """Return the single clock a registered state key may be written on."""

    match = STATE_KEY.fullmatch(key)
    if match is not None:
        return match.group(1)
    if key in (SUBSTRATE_PLAN_KEY, SUBSTRATE_STEP_KEY, SUBSTRATE_COUPLING_KEY):
        return SUBSTRATE_CLOCK
    raise RigError(f"unregistered scaffold state key: {key}")


def _validate_heartbeat(key: str, value: Any, clock: str) -> dict[str, Any]:
    match = STATE_KEY.fullmatch(key)
    if match is None or match.group(1) != clock:
        raise RigError(f"unregistered scaffold state key: {key}")
    clean = jsonable(value)
    if not isinstance(clean, dict) or set(clean) != {"episode", "clock", "nonce_u64"}:
        raise RigError("heartbeat value has an invalid schema")
    if isinstance(clean["episode"], bool) or not isinstance(clean["episode"], int) or clean["episode"] < 0:
        raise RigError("heartbeat episode must be a non-negative integer")
    if clean["clock"] != clock:
        raise RigError("heartbeat clock/value mismatch")
    nonce = clean["nonce_u64"]
    if isinstance(nonce, bool) or not isinstance(nonce, int) or not 0 <= nonce < 2**64:
        raise RigError("heartbeat nonce_u64 is out of range")
    return clean


def _validate_substrate_plan(value: Any, clock: str) -> dict[str, Any]:
    clean = jsonable(value)
    expected = {
        "episode", "clock", "node_count", "step_size", "step_count", "direction",
        "allow_unstable_step", "gradient_lipschitz_bound", "max_stable_step",
        "runtime_coupling_sha256", "initial_phase_sha256",
    }
    if not isinstance(clean, dict) or set(clean) != expected:
        raise RigError("substrate plan value has an invalid schema")
    if clean["clock"] != clock or clock != SUBSTRATE_CLOCK:
        raise RigError("substrate plan clock mismatch")
    _strict_int(clean["episode"], label="substrate plan episode", minimum=0)
    _strict_int(clean["node_count"], label="substrate plan node_count", minimum=1)
    _strict_int(clean["step_count"], label="substrate plan step_count", minimum=1)
    for name in ("step_size", "gradient_lipschitz_bound", "max_stable_step"):
        if _strict_float(clean[name], label=f"substrate plan {name}") <= 0.0:
            raise RigError(f"substrate plan {name} must be strictly positive")
    if clean["direction"] not in u1_substrate_seam.DIRECTIONS:
        raise RigError("substrate plan direction is unregistered")
    if clean["allow_unstable_step"] is not True and clean["allow_unstable_step"] is not False:
        raise RigError("substrate plan allow_unstable_step must be a boolean")
    if clean["step_size"] > clean["max_stable_step"] and clean["allow_unstable_step"] is not True:
        raise RigError("substrate plan step exceeds its own recorded stability bound")
    for name in ("runtime_coupling_sha256", "initial_phase_sha256"):
        digest = clean[name]
        if not isinstance(digest, str) or HEX64.fullmatch(digest) is None:
            raise RigError(f"substrate plan {name} must be a SHA-256 digest")
    return clean


def _validate_substrate_coupling(value: Any, clock: str) -> dict[str, Any]:
    """The immutable causal-seam instance cell: exact inputs, not digests alone."""

    clean = jsonable(value)
    expected = {
        "episode", "clock", "node_count", "step_size", "step_count", "direction",
        "allow_unstable_step", "gradient_lipschitz_bound", "max_stable_step",
        "runtime_coupling", "runtime_coupling_sha256",
        "initial_phase", "initial_phase_sha256",
    }
    if not isinstance(clean, dict) or set(clean) != expected:
        raise RigError("substrate coupling value has an invalid schema")
    if clean["clock"] != clock or clock != SUBSTRATE_CLOCK:
        raise RigError("substrate coupling clock mismatch")
    _strict_int(clean["episode"], label="substrate coupling episode", minimum=0)
    nodes = _strict_int(clean["node_count"], label="substrate coupling node_count", minimum=2)
    _strict_int(clean["step_count"], label="substrate coupling step_count", minimum=1)
    for name in ("step_size", "gradient_lipschitz_bound", "max_stable_step"):
        if _strict_float(clean[name], label=f"substrate coupling {name}") <= 0.0:
            raise RigError(f"substrate coupling {name} must be strictly positive")
    if clean["direction"] not in u1_substrate_seam.DIRECTIONS:
        raise RigError("substrate coupling direction is unregistered")
    if clean["allow_unstable_step"] is not True and clean["allow_unstable_step"] is not False:
        raise RigError("substrate coupling allow_unstable_step must be a boolean")
    if clean["step_size"] > clean["max_stable_step"] and clean["allow_unstable_step"] is not True:
        raise RigError("substrate coupling step exceeds its own recorded stability bound")
    matrix = clean["runtime_coupling"]
    if not isinstance(matrix, list) or len(matrix) != nodes:
        raise RigError("substrate coupling matrix must be a square row list")
    for row in matrix:
        if not isinstance(row, list) or len(row) != nodes:
            raise RigError("substrate coupling matrix must be a square row list")
        for item in row:
            if _strict_float(item, label="substrate coupling entry") < 0.0:
                raise RigError("substrate coupling entries must be non-negative")
    for i in range(nodes):
        if matrix[i][i] != 0.0:
            raise RigError("substrate coupling diagonal must be exactly zero")
        for j in range(nodes):
            if matrix[i][j] != matrix[j][i]:
                raise RigError("substrate coupling must be exactly reciprocal")
    phase = clean["initial_phase"]
    if not isinstance(phase, list) or len(phase) != nodes:
        raise RigError("substrate coupling initial phase must match the node count")
    for item in phase:
        _strict_float(item, label="substrate coupling initial phase entry")
    for name in ("runtime_coupling_sha256", "initial_phase_sha256"):
        digest = clean[name]
        if not isinstance(digest, str) or HEX64.fullmatch(digest) is None:
            raise RigError(f"substrate coupling {name} must be a SHA-256 digest")
    if clean["runtime_coupling_sha256"] != u1_causal_seam.float_matrix_sha256(matrix):
        raise RigError("substrate coupling matrix digest mismatch")
    if clean["initial_phase_sha256"] != u1_causal_seam.float_vector_sha256(phase):
        raise RigError("substrate coupling initial phase digest mismatch")
    return clean


def _validate_substrate_step(value: Any, clock: str) -> dict[str, Any]:
    clean = jsonable(value)
    expected = {"episode", "clock", "step_index", "energy", "gradient_norm", "phase"}
    if not isinstance(clean, dict) or set(clean) != expected:
        raise RigError("substrate step value has an invalid schema")
    if clean["clock"] != clock or clock != SUBSTRATE_CLOCK:
        raise RigError("substrate step clock mismatch")
    _strict_int(clean["episode"], label="substrate step episode", minimum=0)
    _strict_int(clean["step_index"], label="substrate step_index", minimum=0)
    _strict_float(clean["energy"], label="substrate step energy")
    _strict_float(clean["gradient_norm"], label="substrate step gradient_norm", minimum=0.0)
    phase = clean["phase"]
    if not isinstance(phase, list) or not phase:
        raise RigError("substrate step phase must be a non-empty list")
    for item in phase:
        _strict_float(item, label="substrate step phase entry")
    return clean


def _validate_state_value(key: str, value: Any, clock: str, owner: str) -> dict[str, Any]:
    if clock != state_key_clock(key):
        raise RigError(f"state key {key} is not registered on {clock}")
    if (
        key in (SUBSTRATE_PLAN_KEY, SUBSTRATE_STEP_KEY, SUBSTRATE_COUPLING_KEY)
        and owner != SUBSTRATE_ORGAN
    ):
        raise RigError(f"only {SUBSTRATE_ORGAN} may own {key}")
    if key == SUBSTRATE_PLAN_KEY:
        return _validate_substrate_plan(value, clock)
    if key == SUBSTRATE_COUPLING_KEY:
        return _validate_substrate_coupling(value, clock)
    if key == SUBSTRATE_STEP_KEY:
        return _validate_substrate_step(value, clock)
    return _validate_heartbeat(key, value, clock)


class OrganPort:
    """Narrow adapter-facing capability; it exposes no raw state enumeration.

    This is scientific instrumentation, not a hostile-code sandbox.  Imported
    same-process Python must remain reviewed/trusted; hostile adapters require a
    separately governed process boundary.
    """

    __slots__ = ("__organ_id", "__store")

    def __init__(self, organ_id: str, store: "OwnedState"):
        self.__organ_id = organ_id
        self.__store = store

    @property
    def organ_id(self) -> str:
        return self.__organ_id

    def write(
        self,
        *,
        key: str,
        value: Any,
        clock: str,
        stream_id: str,
        data_receipts: Mapping[str, ReadReceipt] | None = None,
    ) -> None:
        self.__store.write(
            actor=self.__organ_id,
            owner=self.__organ_id,
            key=key,
            value=value,
            clock=clock,
            stream_id=stream_id,
            data_receipts=data_receipts,
        )

    def read(self, *, owner: str, key: str, clock: str) -> Observation:
        return self.__store.read(requester=self.__organ_id, owner=owner, key=key, clock=clock)


class OwnedState:
    """Coordinator-owned immutable state snapshots and typed event provenance."""

    def __init__(
        self,
        organs: Iterable[str],
        *,
        run_id: str,
        allowed_clocks: set[str],
        organ_clocks: dict[str, set[str]],
        read_grants: Iterable[ReadGrant] = (),
        process_nonce: str | None = None,
    ):
        organ_ids = tuple(organs)
        self.__run_id = run_id
        if process_nonce is not None and (
            not isinstance(process_nonce, str) or HEX64.fullmatch(process_nonce) is None
        ):
            raise RigError("process nonce must be a 64-character lowercase hex string")
        # A2: the nonce IDENTIFIES the owning process in every event.  It
        # enforces nothing on its own -- exclusivity is the ownership claim.
        self.__nonce_field: dict[str, str] = (
            {} if process_nonce is None else {"process_nonce": process_nonce}
        )
        self.__allowed_clocks = set(allowed_clocks)
        self.__organ_clocks = {key: set(value) for key, value in organ_clocks.items()}
        self.__grants = frozenset(read_grants)
        for grant in self.__grants:
            if grant.owner not in organ_ids or grant.requester not in organ_ids:
                raise RigError("read grant references an unknown organ")
            if grant.clock not in self.__allowed_clocks:
                raise RigError("read grant references an unknown clock")
        self.__snapshot = StoreSnapshot(
            cells={organ: {} for organ in organ_ids},
            events=(),
        )

    def port(self, organ: str) -> OrganPort:
        if organ not in self.__snapshot.cells:
            raise RigError(f"unknown organ port: {organ}")
        return OrganPort(organ, self)

    def _validate_schedule(self, organ: str, clock: str) -> None:
        if clock not in self.__allowed_clocks:
            raise RigError(f"unknown architecture clock: {clock}")
        if organ not in self.__organ_clocks:
            raise RigError(f"unknown organ in trace: {organ}")
        if clock not in self.__organ_clocks[organ]:
            raise RigError(f"organ {organ} is not scheduled on {clock}")

    def _prepare_event(self, core: dict[str, Any]) -> dict[str, Any]:
        clean = jsonable(core)
        return {**clean, "event_id": sha256_bytes(canonical_bytes(clean))}

    def write(
        self,
        *,
        actor: str,
        owner: str,
        key: str,
        value: Any,
        clock: str,
        stream_id: str,
        data_receipts: Mapping[str, ReadReceipt] | None = None,
    ) -> None:
        if actor != owner:
            raise OwnershipError(f"{actor} cannot write {owner}.{key}")
        if owner not in self.__snapshot.cells:
            raise RigError(f"unknown state owner: {owner}")
        self._validate_schedule(owner, clock)
        clean = _validate_state_value(key, value, clock, owner)
        value_bytes = canonical_bytes(clean)
        value_sha = sha256_bytes(value_bytes)
        previous = self.__snapshot.cells[owner].get(key)
        version = 1 if previous is None else previous.version + 1
        receipts = data_receipts or {}
        data_parents: list[dict[str, str]] = []
        event_ids = {event["event_id"]: event for event in self.__snapshot.events}
        for role, receipt in sorted(receipts.items()):
            if not isinstance(role, str) or not role:
                raise RigError("data receipt roles must be non-empty strings")
            if receipt.run_id != self.__run_id or receipt.requester != actor:
                raise RigError("foreign or wrong-requester read receipt")
            event = event_ids.get(receipt.read_event_id)
            if event is None or event.get("kind") != "state_read":
                raise RigError("read receipt does not resolve in this run")
            if event["payload"]["source_write_event_id"] != receipt.source_write_event_id:
                raise RigError("read receipt source mismatch")
            data_parents.append({"role": role, "read_event_id": receipt.read_event_id})
        index = len(self.__snapshot.events)
        sequence_parent = self.__snapshot.events[-1]["event_id"] if self.__snapshot.events else None
        core = {
            **self.__nonce_field,
            "schema_version": 1,
            "run_id": self.__run_id,
            "index": index,
            "kind": "state_write",
            "clock": clock,
            "organ": owner,
            "state_key": key,
            "sequence_parent": sequence_parent,
            "state_parent": None if previous is None else previous.write_event_id,
            "data_parents": data_parents,
            "payload": {
                "value": clean,
                "value_sha256": value_sha,
                "version": version,
                "stream_id": stream_id,
            },
        }
        event = self._prepare_event(core)
        cell = StateCell(
            value_bytes=value_bytes,
            value_sha256=value_sha,
            version=version,
            write_event_id=event["event_id"],
            previous_write_event_id=None if previous is None else previous.write_event_id,
        )
        next_cells = {organ: dict(cells) for organ, cells in self.__snapshot.cells.items()}
        next_cells[owner][key] = cell
        self.__snapshot = StoreSnapshot(
            cells=next_cells,
            events=(*self.__snapshot.events, event),
        )

    def read(self, *, requester: str, owner: str, key: str, clock: str) -> Observation:
        if owner not in self.__snapshot.cells or requester not in self.__snapshot.cells:
            raise RigError("state read references an unknown organ")
        self._validate_schedule(requester, clock)
        if requester != owner and ReadGrant(owner, key, requester, clock) not in self.__grants:
            raise TruthAccessError(f"undeclared cross-organ read: {requester} <- {owner}.{key}")
        cell = self.__snapshot.cells[owner].get(key)
        if cell is None:
            raise RigError(f"missing state: {owner}.{key}")
        value = json.loads(cell.value_bytes)
        index = len(self.__snapshot.events)
        sequence_parent = self.__snapshot.events[-1]["event_id"] if self.__snapshot.events else None
        core = {
            **self.__nonce_field,
            "schema_version": 1,
            "run_id": self.__run_id,
            "index": index,
            "kind": "state_read",
            "clock": clock,
            "organ": requester,
            "state_key": f"{owner}.{key}",
            "sequence_parent": sequence_parent,
            "state_parent": None,
            "data_parents": [{"role": "source", "write_event_id": cell.write_event_id}],
            "payload": {
                "owner": owner,
                "key": key,
                "value": value,
                "value_sha256": cell.value_sha256,
                "version": cell.version,
                "source_write_event_id": cell.write_event_id,
            },
        }
        event = self._prepare_event(core)
        self.__snapshot = StoreSnapshot(
            cells=self.__snapshot.cells,
            events=(*self.__snapshot.events, event),
        )
        receipt = ReadReceipt(
            run_id=self.__run_id,
            requester=requester,
            owner=owner,
            key=key,
            version=cell.version,
            value_sha256=cell.value_sha256,
            source_write_event_id=cell.write_event_id,
            read_event_id=event["event_id"],
        )
        return Observation(value=copy.deepcopy(value), receipt=receipt)

    def grants_for_record(self) -> list[dict[str, str]]:
        return [
            {
                "owner": grant.owner,
                "key": grant.key,
                "requester": grant.requester,
                "clock": grant.clock,
            }
            for grant in sorted(
                self.__grants,
                key=lambda item: (item.owner, item.key, item.requester, item.clock),
            )
        ]

    def _audit_snapshot(self) -> dict[str, Any]:
        """Trusted-coordinator output; never part of an adapter context."""

        output: dict[str, Any] = {}
        for organ in sorted(self.__snapshot.cells):
            output[organ] = {}
            for key, cell in sorted(self.__snapshot.cells[organ].items()):
                output[organ][key] = {
                    "value": json.loads(cell.value_bytes),
                    "value_sha256": cell.value_sha256,
                    "version": cell.version,
                    "write_event_id": cell.write_event_id,
                    "previous_write_event_id": cell.previous_write_event_id,
                }
        return output

    def _events_for_record(self) -> list[dict[str, Any]]:
        return copy.deepcopy(list(self.__snapshot.events))


def validate_mechanism_registry(
    architecture: dict[str, Any],
    architecture_identity: dict[str, Any],
    registry: dict[str, Any],
) -> None:
    expected_top = {
        "schema_version", "kind", "authority", "packet", "architecture", "mechanisms"
    }
    if set(registry) != expected_top:
        raise RigError("organ adapter registry has unexpected top-level fields")
    if registry.get("schema_version") != 1 or registry.get("kind") != "organ_adapter_registry":
        raise RigError("organ adapter registry must use scaffold schema version 1")
    if registry.get("authority") != "development_registry_no_claim_or_rung_credit":
        raise RigError("organ adapter registry authority mismatch")
    if registry.get("packet") != "LM-CORE-RIG":
        raise RigError("organ adapter registry packet mismatch")
    bound = registry.get("architecture")
    if not isinstance(bound, dict):
        raise RigError("organ adapter registry lacks an architecture binding")
    validate_architecture_binding(architecture_identity, bound)
    organs = {organ["id"]: organ for organ in architecture["organs"]}
    records = registry.get("mechanisms")
    if not isinstance(records, list):
        raise RigError("organ adapter registry mechanisms must be a list")
    expected_record_keys = set(MECHANISM_RECORD_FIELDS)
    by_organ: dict[str, dict[str, Any]] = {}
    flags: set[str] = set()
    for record in records:
        if not isinstance(record, dict) or set(record) != expected_record_keys:
            raise RigError("organ adapter record has unexpected fields")
        organ_id = record.get("organ_id")
        if organ_id in by_organ:
            raise RigError(f"duplicate mechanism organ: {organ_id}")
        by_organ[organ_id] = record
        flag = record.get("feature_flag")
        if flag in flags:
            raise RigError(f"duplicate mechanism feature flag: {flag}")
        flags.add(flag)
        implementation_status = record.get("implementation_status")
        development_status = record.get("development_status")
        if implementation_status not in ALLOWED_IMPLEMENTATION_STATUS:
            raise RigError(f"unregistered implementation status for {organ_id}")
        if development_status not in ALLOWED_DEVELOPMENT_STATUS:
            raise RigError(f"unregistered development status for {organ_id}")
        if implementation_status == SEAM_IMPLEMENTATION_STATUS and organ_id != SUBSTRATE_ORGAN:
            raise RigError(
                f"only {SUBSTRATE_ORGAN} may declare the U(1) reciprocal drift seam: {organ_id}"
            )
        if development_status != "not_imported" and implementation_status == NOOP_IMPLEMENTATION_STATUS:
            raise RigError(f"a no-op scaffold cannot claim a development demonstration: {organ_id}")
        # A diagnostic is not a demonstration: it may not be reported as one, and the organ
        # carrying it must disclose why (prereg-first violated, or not causally traced).
        if development_status == DIAGNOSTIC_DEVELOPMENT_STATUS and not record.get("known_defects"):
            raise RigError(
                f"a post-hoc diagnostic must disclose the defects that bar it from being a "
                f"demonstration: {organ_id}"
            )
        # The three states stay orthogonal: wiring an organ never reviews or
        # integrates it, and never earns evidence or gate credit.
        if record.get("independent_validation") != "not_reviewed":
            raise RigError(f"schema v1 forbids self-granted independent validation: {organ_id}")
        if record.get("integration_status") != "not_integrated":
            raise RigError(f"schema v1 forbids integration promotion: {organ_id}")
        if record.get("counts_toward_gate") is not False:
            raise RigError(f"schema v1 forbids gate credit: {organ_id}")
        for key in ("formal_nodes", "empirical_artifacts"):
            if record.get(key) != [] or not isinstance(record.get(key), list):
                raise RigError(f"schema v1 forbids evidence promotion for {organ_id}: {key}")
        defects = record.get("known_defects")
        if not isinstance(defects, list) or not defects or any(
            not isinstance(item, str) or not item.strip() for item in defects
        ):
            raise RigError(f"known defects must be non-empty for {organ_id}")
    if set(by_organ) != set(organs):
        raise RigError("organ adapter registry must cover exactly the architecture organs")
    for organ_id, organ in organs.items():
        record = by_organ[organ_id]
        expected_rungs = [item["id"] for item in organ["experiment_ladder"]]
        if record.get("claim_id") != organ["claim_id"]:
            raise RigError(f"claim mismatch for {organ_id}")
        if record.get("depends_on") != organ["depends_on"]:
            raise RigError(f"dependency mismatch for {organ_id}")
        if record.get("clocks") != organ["clock"]:
            raise RigError(f"clock mismatch for {organ_id}")
        if record.get("rung_ids") != expected_rungs:
            raise RigError(f"rung mismatch for {organ_id}")
        if record.get("feature_flag") != f"organ.{organ_id.lower()}":
            raise RigError(f"feature flag mismatch for {organ_id}")


def validate_evidence_ledger(ledger: dict[str, Any]) -> None:
    if set(ledger) != {"schema_version", "kind", "authority", "records"}:
        raise RigError("mechanism evidence ledger has unexpected fields")
    if ledger.get("schema_version") != 1 or ledger.get("kind") != "mechanism_evidence_ledger":
        raise RigError("mechanism evidence ledger schema mismatch")
    if ledger.get("authority") != "empty_until_content_bound_import_v2":
        raise RigError("mechanism evidence ledger authority mismatch")
    if ledger.get("records") != []:
        raise RigError("schema v1 evidence ledger must remain empty; use reviewed schema v2")


def registry_execution_projection(registry: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Return the immutable, status-stripped projection of the organ-adapter registry.

    Every field kept here is a fact about a RUN (which organ, flag, clocks, rungs,
    and which implementation vocabulary was live), and is a pure function of the
    architecture and the committed adapter set. None of the mutable status/review
    lifecycle survives, so re-projecting the registry after ANY lawful status edit
    yields a byte-identical object -- and therefore an identical digest. This is
    what breaks the old coupling between a status transition and run identity.
    """

    mechanisms = registry.get("mechanisms")
    if not isinstance(mechanisms, list):
        raise RigError("registry mechanisms must be a list to project")
    projection: list[dict[str, Any]] = []
    for mechanism in mechanisms:
        if not isinstance(mechanism, dict):
            raise RigError("registry mechanism must be an object to project")
        missing = [f for f in EXECUTION_MANIFEST_MECHANISM_FIELDS if f not in mechanism]
        if missing:
            raise RigError(f"registry mechanism missing execution-manifest fields: {missing}")
        projection.append({f: mechanism[f] for f in EXECUTION_MANIFEST_MECHANISM_FIELDS})
    projection.sort(key=lambda item: item["organ_id"])
    return projection


def execution_manifest_digest(registry: Mapping[str, Any] | None = None) -> str:
    """Digest of the immutable execution-manifest projection (never of mutable status)."""

    if registry is None:
        registry = load_json(REGISTRY_PATH)
    return sha256_bytes(canonical_bytes(registry_execution_projection(registry)))


def current_implementation_identity() -> dict[str, str]:
    return {
        "rig_sha256": sha256_bytes(Path(__file__).read_bytes()),
        # The digest of the IMMUTABLE execution-manifest projection of the registry,
        # NOT of mechanisms.json itself. A lawful status/review/known-defects edit
        # leaves this value unchanged, so a sealed record never stops validating
        # because its mechanism was later reviewed. See CHASSIS_MANIFEST_SEPARATION.md.
        "execution_manifest_sha256": execution_manifest_digest(),
        "mechanism_evidence_ledger_sha256": sha256_bytes(EVIDENCE_LEDGER_PATH.read_bytes()),
        "u1_body_adapter_sha256": sha256_bytes(U1_BODY_PATH.read_bytes()),
        "u1_substrate_seam_sha256": sha256_bytes(U1_SUBSTRATE_SEAM_PATH.read_bytes()),
        "u1_causal_seam_sha256": sha256_bytes(U1_CAUSAL_SEAM_PATH.read_bytes()),
        "u1_causal_replay_sha256": sha256_bytes(U1_CAUSAL_REPLAY_PATH.read_bytes()),
        "adapter_generation": ADAPTER_GENERATION,
    }


# The source-digest fields of an implementation identity: everything that is a
# committed source artifact, independent of any registry digest scheme. They are
# what a historical record must match against its bound manifest byte-for-byte.
IMPLEMENTATION_SOURCE_FIELDS = (
    "rig_sha256",
    "mechanism_evidence_ledger_sha256",
    "u1_body_adapter_sha256",
    "u1_substrate_seam_sha256",
    "u1_causal_seam_sha256",
    "u1_causal_replay_sha256",
    "adapter_generation",
)
# The registry-derived digest keys, keyed by scheme. A record carries exactly one.
# The pre-chassis scheme hashed the whole registry FILE (mutable status included);
# the current scheme hashes only the immutable execution-manifest projection.
LEGACY_REGISTRY_DIGEST_KEY = "organ_adapter_registry_sha256"
EXECUTION_MANIFEST_DIGEST_KEY = "execution_manifest_sha256"


def build_execution_manifest(
    *,
    run_label: str,
    packet: str,
    source_registry_bytes: bytes,
    implementation_source_digests: Mapping[str, str],
    architecture: Mapping[str, Any] | None = None,
    source_commit: str | None = None,
    source_registry_snapshot: str | None = None,
) -> dict[str, Any]:
    """Construct a self-verifying immutable execution manifest for one run.

    ``source_registry_bytes`` are the EXACT bytes of the organ-adapter registry as
    it existed when the run executed. Its whole-file SHA-256 is recorded as
    ``source_registry_sha256`` -- the digest a pre-chassis sealed record carries --
    while the manifest's own ``execution_manifest_sha256`` is taken over the
    status-stripped projection of those same bytes. The manifest thus binds the
    legacy digest to the immutable projection without ever letting mutable status
    into the projection digest.
    """

    registry = json.loads(
        source_registry_bytes.decode("utf-8"),
        object_pairs_hook=_unique_object,
        parse_constant=_reject_json_constant,
    )
    projection = registry_execution_projection(registry)
    for field in IMPLEMENTATION_SOURCE_FIELDS:
        if field not in implementation_source_digests:
            raise RigError(f"execution manifest missing implementation source digest: {field}")
    manifest: dict[str, Any] = {
        "schema_version": 1,
        "kind": EXECUTION_MANIFEST_KIND,
        "authority": EXECUTION_MANIFEST_AUTHORITY,
        "run_label": run_label,
        "packet": packet,
        "source_registry_sha256": sha256_bytes(source_registry_bytes),
        "execution_manifest_sha256": sha256_bytes(canonical_bytes(projection)),
        "registry_execution_projection": projection,
        "implementation_source_digests": {
            field: implementation_source_digests[field] for field in IMPLEMENTATION_SOURCE_FIELDS
        },
    }
    if source_registry_snapshot is not None:
        manifest["source_registry_snapshot"] = source_registry_snapshot
    if source_commit is not None:
        manifest["source_commit"] = source_commit
    if architecture is not None:
        manifest["architecture"] = dict(architecture)
    return manifest


def validate_execution_manifest(
    manifest: Mapping[str, Any], *, snapshot_bytes: bytes | None = None
) -> None:
    """Fail closed unless the manifest is a faithful projection of its snapshot.

    When ``snapshot_bytes`` are supplied (the committed byte-exact registry), this
    re-derives the projection and both digests from them and requires an exact
    match, so a manifest cannot claim a projection or a legacy digest that its
    snapshot does not produce. This never reads today's mechanisms.json.
    """

    required = {
        "schema_version", "kind", "authority", "run_label", "packet",
        "source_registry_sha256", "execution_manifest_sha256",
        "registry_execution_projection", "implementation_source_digests",
    }
    optional = {"source_registry_snapshot", "source_commit", "architecture"}
    keys = set(manifest)
    if not required <= keys or not keys <= (required | optional):
        raise RigError("execution manifest has unexpected fields")
    if manifest["schema_version"] != 1:
        raise RigError("execution manifest schema version mismatch")
    if manifest["kind"] != EXECUTION_MANIFEST_KIND:
        raise RigError("execution manifest kind mismatch")
    if manifest["authority"] != EXECUTION_MANIFEST_AUTHORITY:
        raise RigError("execution manifest authority mismatch")
    for key in ("source_registry_sha256", "execution_manifest_sha256"):
        if not isinstance(manifest[key], str) or HEX64.fullmatch(manifest[key]) is None:
            raise RigError(f"execution manifest {key} must be a lowercase sha-256 digest")
    projection = manifest["registry_execution_projection"]
    if not isinstance(projection, list):
        raise RigError("execution manifest projection must be a list")
    if manifest["execution_manifest_sha256"] != sha256_bytes(canonical_bytes(projection)):
        raise RigError("execution manifest digest does not match its projection")
    digests = manifest["implementation_source_digests"]
    if not isinstance(digests, dict) or set(digests) != set(IMPLEMENTATION_SOURCE_FIELDS):
        raise RigError("execution manifest implementation source digests are malformed")
    for field in IMPLEMENTATION_SOURCE_FIELDS:
        value = digests[field]
        if field == "adapter_generation":
            if not isinstance(value, str) or not value:
                raise RigError("execution manifest adapter_generation must be a non-empty string")
        elif not isinstance(value, str) or HEX64.fullmatch(value) is None:
            raise RigError(f"execution manifest {field} must be a lowercase sha-256 digest")
    if snapshot_bytes is not None:
        if sha256_bytes(snapshot_bytes) != manifest["source_registry_sha256"]:
            raise RigError("execution manifest source_registry_sha256 does not match its snapshot")
        registry = json.loads(
            snapshot_bytes.decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_json_constant,
        )
        if registry_execution_projection(registry) != projection:
            raise RigError("execution manifest projection is not the snapshot's projection")


def _record_registry_digest(implementation: Mapping[str, Any]) -> tuple[str, str]:
    """Return (scheme_key, digest) for whichever registry digest a record carries."""

    present = [
        key for key in (EXECUTION_MANIFEST_DIGEST_KEY, LEGACY_REGISTRY_DIGEST_KEY)
        if key in implementation
    ]
    if len(present) != 1:
        raise RigError(
            "a record implementation must carry exactly one registry digest "
            f"(one of {EXECUTION_MANIFEST_DIGEST_KEY}, {LEGACY_REGISTRY_DIGEST_KEY})"
        )
    key = present[0]
    value = implementation[key]
    if not isinstance(value, str) or HEX64.fullmatch(value) is None:
        raise RigError(f"record {key} must be a lowercase sha-256 digest")
    return key, value


def implementation_matches_manifest(
    implementation: Mapping[str, Any], manifest: Mapping[str, Any]
) -> bool:
    """True iff a record's implementation identity is the run bound to this manifest.

    Matches whichever registry-digest scheme the record uses -- the legacy whole-file
    digest against ``source_registry_sha256``, or the current projection digest
    against ``execution_manifest_sha256`` -- and then requires every committed
    source digest to equal the manifest's pinned value. mechanisms.json is never
    consulted, so a later status transition cannot change the verdict.
    """

    key, digest = _record_registry_digest(implementation)
    bound = (
        manifest["source_registry_sha256"]
        if key == LEGACY_REGISTRY_DIGEST_KEY
        else manifest["execution_manifest_sha256"]
    )
    if digest != bound:
        return False
    pinned = manifest["implementation_source_digests"]
    for field in IMPLEMENTATION_SOURCE_FIELDS:
        if implementation.get(field) != pinned[field]:
            return False
    # The record must carry the source digests and its one registry digest, nothing more.
    if set(implementation) != set(IMPLEMENTATION_SOURCE_FIELDS) | {key}:
        return False
    return True


def load_execution_manifests(manifests_dir: Path = MANIFESTS_DIR) -> list[dict[str, Any]]:
    """Load and self-verify every committed chassis execution manifest.

    ``manifests_dir`` is a shared namespace: other lm_core subsystems may own
    manifest kinds with independent validators.  Dispatch by the explicit kind
    before applying the chassis schema so that one valid foreign manifest cannot
    make every historical BODY record unreadable.  Chassis manifests are still
    validated against their committed byte-exact registry snapshot when one is
    referenced, so a tampered projection or lying legacy digest fails closed
    before it can vouch for any record.
    """

    manifests: list[dict[str, Any]] = []
    if not manifests_dir.exists():
        return manifests
    for path in sorted(manifests_dir.glob("*/manifest.json")):
        manifest = load_json(path)
        if manifest.get("kind") != EXECUTION_MANIFEST_KIND:
            continue
        snapshot_bytes: bytes | None = None
        snapshot_name = manifest.get("source_registry_snapshot")
        if snapshot_name is not None:
            snapshot_path = path.with_name(str(snapshot_name))
            snapshot_bytes = snapshot_path.read_bytes()
        validate_execution_manifest(manifest, snapshot_bytes=snapshot_bytes)
        manifests.append(manifest)
    return manifests


def validate_record_identity_against_manifests(
    record: Mapping[str, Any], manifests_dir: Path = MANIFESTS_DIR
) -> dict[str, Any]:
    """Validate a historical record's identity against its BOUND execution manifest.

    This is the path for already-sealed records: it resolves the manifest the
    record's implementation digest binds -- never today's mechanisms.json -- and
    returns that manifest. Raises RigError if no committed manifest matches, which
    is a fail-closed refusal, not a silent pass.
    """

    implementation = record.get("implementation")
    if not isinstance(implementation, dict):
        raise RigError("record has no implementation identity to validate")
    _record_registry_digest(implementation)  # shape check, fail closed early
    for manifest in load_execution_manifests(manifests_dir):
        if implementation_matches_manifest(implementation, manifest):
            return dict(manifest)
    raise RigError("no committed execution manifest binds this record's implementation identity")


def current_runtime_identity(rng_algorithm_id: str) -> dict[str, str]:
    return {
        "python": sys.version.split()[0],
        "implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "numpy": np.__version__,
        "bit_generator": "PCG64DXSM",
        "rng_algorithm_id": rng_algorithm_id,
    }


def _parse_record_config(raw: Any, organ_ids: Iterable[str]) -> RigConfig:
    expected_keys = {
        "root_seed", "enabled_organs", "steps", "replicate", "arm",
        "body_backend", "connection_mode", "retention_carrier",
        "teacher_enabled", "oracle_enabled", "substrate_nodes",
        "substrate_step_size", "substrate_step_count", "substrate_direction",
        "substrate_allow_unstable_step",
    }
    if not isinstance(raw, dict) or set(raw) != expected_keys:
        raise RigError("record config has unexpected fields")
    if not isinstance(raw["enabled_organs"], list) or any(
        not isinstance(item, str) for item in raw["enabled_organs"]
    ):
        raise RigError("record enabled_organs must be a string list")
    config = RigConfig(
        root_seed=raw["root_seed"],
        enabled_organs=tuple(raw["enabled_organs"]),
        steps=raw["steps"],
        replicate=raw["replicate"],
        arm=raw["arm"],
        body_backend=raw["body_backend"],
        connection_mode=raw["connection_mode"],
        retention_carrier=raw["retention_carrier"],
        teacher_enabled=raw["teacher_enabled"],
        oracle_enabled=raw["oracle_enabled"],
        substrate_nodes=raw["substrate_nodes"],
        substrate_step_size=raw["substrate_step_size"],
        substrate_step_count=raw["substrate_step_count"],
        substrate_direction=raw["substrate_direction"],
        substrate_allow_unstable_step=raw["substrate_allow_unstable_step"],
    ).normalized(organ_ids)
    if config.as_dict() != raw:
        raise RigError("record config is not in canonical normalized form")
    return config


def _parse_record_grants(
    raw: Any,
    *,
    organ_clocks: dict[str, set[str]],
    allowed_clocks: set[str],
) -> frozenset[ReadGrant]:
    if not isinstance(raw, list):
        raise RigError("record read_grants must be a list")
    grants: list[ReadGrant] = []
    for item in raw:
        if not isinstance(item, dict) or set(item) != {"owner", "key", "requester", "clock"}:
            raise RigError("record read grant has unexpected fields")
        grant = ReadGrant(**item)
        if grant.owner not in organ_clocks or grant.requester not in organ_clocks:
            raise RigError("record read grant references an unknown organ")
        if grant.clock not in allowed_clocks or grant.clock not in organ_clocks[grant.requester]:
            raise RigError("record read grant uses an invalid requester clock")
        if state_key_clock(grant.key) not in organ_clocks[grant.owner]:
            raise RigError("record read grant names an unregistered owner state key")
        grants.append(grant)
    if len(set(grants)) != len(grants):
        raise RigError("record read grants contain duplicates")
    return frozenset(grants)


def replay_state_from_events(
    *,
    organs: Iterable[str],
    organ_clocks: dict[str, set[str]],
    allowed_clocks: set[str],
    enabled_organs: set[str],
    read_grants: frozenset[ReadGrant],
    run_id: str,
    events: list[dict[str, Any]],
    process_nonce: str | None = None,
) -> dict[str, Any]:
    organ_ids = tuple(organs)
    cells: dict[str, dict[str, dict[str, Any]]] = {organ: {} for organ in organ_ids}
    seen: dict[str, dict[str, Any]] = {}
    previous_event_id: str | None = None
    expected_event_keys = {
        "schema_version", "run_id", "index", "kind", "clock", "organ",
        "state_key", "sequence_parent", "state_parent", "data_parents",
        "payload", "event_id",
    }
    if process_nonce is not None:
        expected_event_keys = expected_event_keys | {"process_nonce"}
    for index, event in enumerate(events):
        if not isinstance(event, dict) or set(event) != expected_event_keys:
            raise RigError("event has unexpected fields")
        if process_nonce is not None and event.get("process_nonce") != process_nonce:
            raise RigError("event process nonce mismatch")
        if event.get("schema_version") != 1:
            raise RigError("event schema version mismatch")
        if event.get("index") != index or event.get("run_id") != run_id:
            raise RigError("event index/run identity mismatch")
        if event.get("sequence_parent") != previous_event_id:
            raise RigError("event sequence parent mismatch")
        organ = event.get("organ")
        clock = event.get("clock")
        if organ not in organ_clocks or clock not in allowed_clocks or clock not in organ_clocks[organ]:
            raise RigError("event organ/clock schedule mismatch")
        if organ not in enabled_organs:
            raise RigError("disabled organ emitted an event")
        core = {key: value for key, value in event.items() if key != "event_id"}
        if event.get("event_id") != sha256_bytes(canonical_bytes(core)):
            raise RigError("event ID mismatch")
        if not isinstance(event.get("data_parents"), list):
            raise RigError("event data_parents must be a list")
        for parent in event["data_parents"]:
            if not isinstance(parent, dict):
                raise RigError("event data parent must be an object")
            parent_id = parent.get("write_event_id") or parent.get("read_event_id")
            if parent_id not in seen:
                raise RigError("event has a dangling or forward data parent")
        kind = event.get("kind")
        payload = event.get("payload", {})
        if kind == "state_write":
            if set(payload) != {"value", "value_sha256", "version", "stream_id"}:
                raise RigError("write payload has unexpected fields")
            key = event.get("state_key")
            clean_value = _validate_state_value(key, payload.get("value"), clock, organ)
            if payload.get("value") != clean_value:
                raise RigError("write payload is not canonical")
            if not isinstance(payload.get("stream_id"), str) or HEX64.fullmatch(payload["stream_id"]) is None:
                raise RigError("write stream ID must be a SHA-256 digest")
            prior = cells[organ].get(key)
            expected_version = 1 if prior is None else prior["version"] + 1
            expected_parent = None if prior is None else prior["write_event_id"]
            if payload.get("version") != expected_version or event.get("state_parent") != expected_parent:
                raise RigError("write state lineage mismatch")
            if payload.get("value_sha256") != sha256_bytes(canonical_bytes(payload.get("value"))):
                raise RigError("write value digest mismatch")
            roles: set[str] = set()
            for parent in event["data_parents"]:
                if set(parent) != {"role", "read_event_id"}:
                    raise RigError("write data parent has an invalid schema")
                if not isinstance(parent["role"], str) or not parent["role"] or parent["role"] in roles:
                    raise RigError("write data-parent roles must be unique non-empty strings")
                roles.add(parent["role"])
                source = seen[parent["read_event_id"]]
                if source.get("kind") != "state_read" or source.get("organ") != organ:
                    raise RigError("write data parent is not this organ's read receipt")
            cells[organ][key] = {
                "value": copy.deepcopy(payload["value"]),
                "value_sha256": payload["value_sha256"],
                "version": payload["version"],
                "write_event_id": event["event_id"],
                "previous_write_event_id": expected_parent,
            }
        elif kind == "state_read":
            if set(payload) != {
                "owner", "key", "value", "value_sha256", "version", "source_write_event_id"
            }:
                raise RigError("read payload has unexpected fields")
            owner = payload.get("owner")
            key = payload.get("key")
            cell = cells.get(owner, {}).get(key)
            if cell is None:
                raise RigError("read event has no preceding source state")
            if event.get("state_key") != f"{owner}.{key}":
                raise RigError("read state key mismatch")
            if organ != owner and ReadGrant(owner, key, organ, clock) not in read_grants:
                raise RigError("read event lacks an exact immutable grant")
            if (
                payload.get("source_write_event_id") != cell["write_event_id"]
                or payload.get("version") != cell["version"]
                or payload.get("value_sha256") != cell["value_sha256"]
                or payload.get("value") != cell["value"]
            ):
                raise RigError("read-from provenance mismatch")
            expected_parent = [{"role": "source", "write_event_id": cell["write_event_id"]}]
            if event.get("data_parents") != expected_parent or event.get("state_parent") is not None:
                raise RigError("read data-parent mismatch")
            if seen[cell["write_event_id"]].get("kind") != "state_write":
                raise RigError("read source is not a write event")
        else:
            raise RigError(f"unknown event kind: {kind}")
        seen[event["event_id"]] = event
        previous_event_id = event["event_id"]
    return {organ: dict(sorted(values.items())) for organ, values in sorted(cells.items())}


def validate_record(record: dict[str, Any]) -> None:
    clean = jsonable(record)
    expected_keys = {
        "schema_version", "kind", "authority", "run_id", "architecture",
        "implementation", "config", "runtime", "state", "read_grants",
        "events", "process_nonce", "trace_sha256", "record_sha256",
    }
    if set(clean) != expected_keys:
        raise RigError("record has unexpected top-level fields")
    process_nonce = clean.get("process_nonce")
    if process_nonce is not None and (
        not isinstance(process_nonce, str) or HEX64.fullmatch(process_nonce) is None
    ):
        raise RigError("record process nonce must be null or a lowercase hex digest")
    if clean.get("schema_version") != 1:
        raise RigError("record schema version mismatch")
    if clean.get("kind") != "lm_core_development_trace":
        raise RigError("record kind mismatch")
    if clean.get("authority") != "development_only_no_claim_or_rung_credit":
        raise RigError("record authority mismatch")
    architecture, architecture_identity = load_architecture()
    organ_records = {organ["id"]: organ for organ in architecture["organs"]}
    registry = load_json(REGISTRY_PATH)
    ledger = load_json(EVIDENCE_LEDGER_PATH)
    validate_mechanism_registry(architecture, architecture_identity, registry)
    validate_evidence_ledger(ledger)
    expected_architecture = {
        **architecture_identity,
        "commit": registry["architecture"]["commit"],
    }
    if clean["architecture"] != expected_architecture:
        raise RigError("record architecture identity mismatch")
    expected_implementation = current_implementation_identity()
    if clean["implementation"] != expected_implementation:
        raise RigError("record implementation identity mismatch")
    config = _parse_record_config(clean["config"], organ_records)
    if config.body_backend == CAUSAL_BACKEND and process_nonce is None:
        raise RigError("the causal seam requires a process nonce in every event")
    expected_run_id = sha256_bytes(
        canonical_bytes(
            {
                "architecture": expected_architecture,
                "config": config.as_dict(),
                "implementation": expected_implementation,
            }
        )
    )
    if clean["run_id"] != expected_run_id:
        raise RigError("record run identity mismatch")
    expected_runtime = current_runtime_identity(KeyedRNGFactory.algorithm_id)
    if clean["runtime"] != expected_runtime:
        raise RigError("record runtime identity mismatch")
    if not isinstance(clean["state"], dict) or set(clean["state"]) != set(organ_records):
        raise RigError("record state namespaces mismatch the architecture")
    organ_clocks = {organ_id: set(organ["clock"]) for organ_id, organ in organ_records.items()}
    allowed_clocks = {clock["id"] for clock in architecture["clocks"]}
    grants = _parse_record_grants(
        clean["read_grants"], organ_clocks=organ_clocks, allowed_clocks=allowed_clocks
    )
    if grants:
        raise RigError(
            "no reviewed adapter generation may declare cross-organ read grants"
        )
    expected_record_sha = clean.get("record_sha256")
    envelope = {key: value for key, value in clean.items() if key != "record_sha256"}
    if expected_record_sha != sha256_bytes(canonical_bytes(envelope)):
        raise RigError("record SHA-256 mismatch")
    trace_core = {
        "run_id": clean["run_id"],
        "architecture": clean["architecture"],
        "config": clean["config"],
        "implementation": clean["implementation"],
        "state": clean["state"],
        "read_grants": clean["read_grants"],
        "events": clean["events"],
    }
    if clean.get("trace_sha256") != sha256_bytes(canonical_bytes(trace_core)):
        raise RigError("trace SHA-256 mismatch")
    replayed = replay_state_from_events(
        organs=clean["state"],
        organ_clocks=organ_clocks,
        allowed_clocks=allowed_clocks,
        enabled_organs=set(config.enabled_organs),
        read_grants=grants,
        run_id=clean["run_id"],
        events=clean["events"],
        process_nonce=process_nonce,
    )
    if replayed != clean["state"]:
        raise RigError("record state does not equal event replay")


class LivingMindRig:
    def __init__(self, config: RigConfig, *, process_nonce: str | None = None):
        self.process_nonce = process_nonce
        self.architecture, architecture_identity = load_architecture()
        self.organs = {organ["id"]: organ for organ in self.architecture["organs"]}
        self.clocks = {
            clock["id"]: clock
            for clock in sorted(self.architecture["clocks"], key=lambda item: item["order"])
        }
        self.config = config.normalized(self.organs)
        if self.config.body_backend == CAUSAL_BACKEND and self.process_nonce is None:
            raise RigError(
                "the causal seam requires an explicit process nonce; the run owner "
                "must be identifiable in every event"
            )
        self.registry = load_json(REGISTRY_PATH)
        self.evidence_ledger = load_json(EVIDENCE_LEDGER_PATH)
        validate_mechanism_registry(self.architecture, architecture_identity, self.registry)
        validate_evidence_ledger(self.evidence_ledger)
        self.architecture_identity = {
            **architecture_identity,
            "commit": self.registry["architecture"]["commit"],
        }
        self.implementation = current_implementation_identity()
        self.run_id = sha256_bytes(
            canonical_bytes(
                {
                    "architecture": self.architecture_identity,
                    "config": self.config.as_dict(),
                    "implementation": self.implementation,
                }
            )
        )
        organ_clocks = {organ_id: set(organ["clock"]) for organ_id, organ in self.organs.items()}
        self.__state = OwnedState(
            self.organs,
            run_id=self.run_id,
            allowed_clocks=set(self.clocks),
            organ_clocks=organ_clocks,
            read_grants=(),
            process_nonce=self.process_nonce,
        )
        self.rng = KeyedRNGFactory(self.config.root_seed)

    def _substrate_instance(self, episode: int) -> tuple[dict[str, Any], dict[str, Any], Any, Any]:
        """Deterministic keyed instance: reciprocal coupling and initial phase.

        The derivation itself lives in ``u1_causal_seam.derive_instance`` so the
        rig and the two-stage replay cannot drift apart: A3 requires replay to
        regenerate this instance from the seed alone via the frozen derivation.
        """

        instance = u1_causal_seam.derive_instance(
            rng_factory=self.rng,
            organ=SUBSTRATE_ORGAN,
            arm=self.config.arm,
            episode=episode,
            replicate=self.config.replicate,
            component=SUBSTRATE_CLOCK,
            nodes=self.config.substrate_nodes,
        )
        return (
            instance["coupling_descriptor"],
            instance["phase_descriptor"],
            instance["runtime_coupling"],
            instance["initial_phase"],
        )

    def _run_substrate_seam(self, port: OrganPort, episode: int) -> None:
        coupling_descriptor, phase_descriptor, coupling, phase = self._substrate_instance(episode)
        try:
            run = u1_substrate_seam.integrate(
                phase=phase,
                runtime_coupling=coupling,
                step_size=self.config.substrate_step_size,
                step_count=self.config.substrate_step_count,
                direction=self.config.substrate_direction,
                allow_unstable_step=self.config.substrate_allow_unstable_step,
            )
        except U1FormulaError as error:
            raise RigError(f"SUBSTRATE_SEAM_REFUSED: {error}") from error
        port.write(
            key=SUBSTRATE_PLAN_KEY,
            value={
                "episode": episode,
                "clock": SUBSTRATE_CLOCK,
                "node_count": run["node_count"],
                "step_size": run["step_size"],
                "step_count": run["step_count"],
                "direction": run["direction"],
                "allow_unstable_step": run["allow_unstable_step"],
                "gradient_lipschitz_bound": run["gradient_lipschitz_bound"],
                "max_stable_step": run["max_stable_step"],
                "runtime_coupling_sha256": run["runtime_coupling_sha256"],
                "initial_phase_sha256": run["initial_phase_sha256"],
            },
            clock=SUBSTRATE_CLOCK,
            stream_id=coupling_descriptor["stream_id"],
        )
        for step in run["steps"]:
            port.write(
                key=SUBSTRATE_STEP_KEY,
                value={
                    "episode": episode,
                    "clock": SUBSTRATE_CLOCK,
                    "step_index": step["step_index"],
                    "energy": step["energy"],
                    "gradient_norm": step["gradient_norm"],
                    "phase": step["phase"],
                },
                clock=SUBSTRATE_CLOCK,
                stream_id=phase_descriptor["stream_id"],
            )

    def _run_causal_seam(self, port: OrganPort, episode: int) -> None:
        """Online causal stepping: read predecessor + coupling, then write.

        The frozen A4 grammar is produced here and nowhere else: one
        coupling-initialization write, one initial-state write, then per step
        one predecessor-state read, one coupling read, and one successor write
        whose data parents are exactly those two read receipts.
        """

        coupling_descriptor, phase_descriptor, coupling, phase = self._substrate_instance(episode)
        try:
            u1_causal_seam.step_causal_trajectory(
                port=port,
                coupling_key=SUBSTRATE_COUPLING_KEY,
                step_key=SUBSTRATE_STEP_KEY,
                clock=SUBSTRATE_CLOCK,
                episode=episode,
                runtime_coupling=coupling,
                initial_phase=phase,
                step_size=self.config.substrate_step_size,
                step_count=self.config.substrate_step_count,
                direction=self.config.substrate_direction,
                allow_unstable_step=self.config.substrate_allow_unstable_step,
                coupling_stream_id=coupling_descriptor["stream_id"],
                phase_stream_id=phase_descriptor["stream_id"],
            )
        except U1FormulaError as error:
            raise RigError(f"SUBSTRATE_SEAM_REFUSED: {error}") from error

    def run(self) -> dict[str, Any]:
        ports = {organ: self.__state.port(organ) for organ in self.organs}
        if self.config.body_backend == CAUSAL_BACKEND:
            # A4 freezes the whole event log of a scoring run: nothing but the
            # causal grammar may appear in it, so no heartbeat is emitted.
            self._run_causal_seam(ports[SUBSTRATE_ORGAN], 0)
            return self._sealed_record()
        for episode in range(self.config.steps):
            for clock_id in self.clocks:
                for organ_id in self.organs:
                    if organ_id not in self.config.enabled_organs:
                        continue
                    if clock_id not in self.organs[organ_id]["clock"]:
                        continue
                    descriptor, stream = self.rng.stream(
                        organ_id,
                        self.config.arm,
                        episode,
                        self.config.replicate,
                        component=clock_id,
                        operation="heartbeat",
                        sample=0,
                    )
                    value = {
                        "episode": episode,
                        "clock": clock_id,
                        "nonce_u64": int(stream.integers(0, 2**64, dtype=np.uint64)),
                    }
                    ports[organ_id].write(
                        key=f"heartbeat/{clock_id}",
                        value=value,
                        clock=clock_id,
                        stream_id=descriptor["stream_id"],
                    )
                    if (
                        organ_id == SUBSTRATE_ORGAN
                        and clock_id == SUBSTRATE_CLOCK
                        and self.config.body_backend == SUBSTRATE_BACKEND
                    ):
                        self._run_substrate_seam(ports[organ_id], episode)
        return self._sealed_record()

    def _sealed_record(self) -> dict[str, Any]:
        record: dict[str, Any] = {
            "schema_version": 1,
            "kind": "lm_core_development_trace",
            "authority": "development_only_no_claim_or_rung_credit",
            "run_id": self.run_id,
            "architecture": self.architecture_identity,
            "implementation": self.implementation,
            "config": self.config.as_dict(),
            "runtime": current_runtime_identity(self.rng.algorithm_id),
            "state": self.__state._audit_snapshot(),
            "read_grants": self.__state.grants_for_record(),
            "events": self.__state._events_for_record(),
            "process_nonce": self.process_nonce,
        }
        trace_core = {
            "run_id": record["run_id"],
            "architecture": record["architecture"],
            "config": record["config"],
            "implementation": record["implementation"],
            "state": record["state"],
            "read_grants": record["read_grants"],
            "events": record["events"],
        }
        record["trace_sha256"] = sha256_bytes(canonical_bytes(trace_core))
        record["record_sha256"] = sha256_bytes(canonical_bytes(record))
        validate_record(record)
        return record


def scaffold_self_test() -> dict[str, Any]:
    architecture, _ = load_architecture()
    organ_ids = [organ["id"] for organ in architecture["organs"]]
    base = RigConfig(root_seed=1729, enabled_organs=("BODY", "RETENTION"), steps=2)
    first = LivingMindRig(base).run()
    second = LivingMindRig(base).run()
    if first != second:
        raise RigError("bit replay failed")
    expanded = LivingMindRig(
        RigConfig(root_seed=1729, enabled_organs=("BODY", "RETENTION", "LANGUAGE"), steps=2)
    ).run()
    for organ_id in ("BODY", "RETENTION"):
        first_semantics = {
            key: {
                "value": cell["value"],
                "value_sha256": cell["value_sha256"],
                "version": cell["version"],
            }
            for key, cell in first["state"][organ_id].items()
        }
        expanded_semantics = {
            key: {
                "value": cell["value"],
                "value_sha256": cell["value_sha256"],
                "version": cell["version"],
            }
            for key, cell in expanded["state"][organ_id].items()
        }
        if first_semantics != expanded_semantics:
            raise RigError(f"RNG namespace drift after enabling LANGUAGE: {organ_id}")
    if set(first["state"]) != set(organ_ids):
        raise RigError("state namespaces do not cover the architecture")
    return {
        "token": "LM-CORE-RIG-SCAFFOLD-PASS",
        "trace_sha256": first["trace_sha256"],
        "events": len(first["events"]),
        "organs": len(organ_ids),
        "rungs": sum(len(organ["experiment_ladder"]) for organ in architecture["organs"]),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root-seed", type=int, default=1729)
    parser.add_argument("--enable", action="append", default=[], metavar="ORGAN")
    parser.add_argument("--steps", type=int, default=1)
    parser.add_argument("--replicate", type=int, default=0)
    parser.add_argument("--arm", default="scaffold")
    parser.add_argument("--body-backend", default=SCAFFOLD_CONTROL)
    parser.add_argument("--connection-mode", default=SCAFFOLD_CONTROL)
    parser.add_argument("--retention-carrier", default=SCAFFOLD_CONTROL)
    parser.add_argument("--teacher-enabled", action="store_true")
    parser.add_argument("--oracle-enabled", action="store_true")
    parser.add_argument("--substrate-nodes", type=int, default=0)
    parser.add_argument("--substrate-step-size", type=float, default=0.0)
    parser.add_argument("--substrate-step-count", type=int, default=0)
    parser.add_argument("--substrate-direction", default="none")
    parser.add_argument("--substrate-allow-unstable-step", action="store_true")
    parser.add_argument("--process-nonce", default=None)
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.self_test:
        print(json.dumps(scaffold_self_test(), allow_nan=False, indent=2, sort_keys=True))
        return 0
    architecture, _ = load_architecture()
    known = {organ["id"] for organ in architecture["organs"]}
    config = RigConfig(
        root_seed=args.root_seed,
        enabled_organs=tuple(args.enable),
        steps=args.steps,
        replicate=args.replicate,
        arm=args.arm,
        body_backend=args.body_backend,
        connection_mode=args.connection_mode,
        retention_carrier=args.retention_carrier,
        teacher_enabled=args.teacher_enabled,
        oracle_enabled=args.oracle_enabled,
        substrate_nodes=args.substrate_nodes,
        substrate_step_size=args.substrate_step_size,
        substrate_step_count=args.substrate_step_count,
        substrate_direction=args.substrate_direction,
        substrate_allow_unstable_step=args.substrate_allow_unstable_step,
    ).normalized(known)
    process_nonce = args.process_nonce
    if process_nonce is None and config.body_backend == CAUSAL_BACKEND:
        process_nonce = secrets.token_hex(32)
    record = LivingMindRig(config, process_nonce=process_nonce).run()
    sys.stdout.write(json.dumps(record, allow_nan=False, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
