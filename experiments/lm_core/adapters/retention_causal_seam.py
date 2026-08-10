#!/usr/bin/env python3
"""Trusted causal coordinator for RETENTION v1.4--v1.6.

The coordinator owns orchestration and provenance, not memory or inference.  It
creates the frozen inputs, mediates narrow reads, launches one-shot writer and
reader processes, advances the already-verified BODY drift, and records every
causal dependency.  It never supplies truth to a reader.

Numeric replay and the independent semantic walker are separate programs and
must not import this module.  This module therefore makes no independent-review
claim about records it constructs.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping

import numpy as np

from .retention_inputs import (
    ARM,
    ARMS,
    CUE_SITES,
    DELAY_STEPS,
    NODES,
    PATTERNS,
    TRIALS,
    construct_carriers,
    generate_inputs,
    normalized_hebbian,
    terminal_score,
)
from .retention_manifest import (
    component_registry as _component_registry,
    load_manifest as _load_bound_manifest,
)
from .retention_reader import PUBLIC_CONSTANTS
from .retention_trace import (
    HEX64,
    ReadGrant,
    TraceError,
    TraceStore,
    canonical_bytes,
    jsonable,
    sha256_bytes,
    validate_structure,
)
from .u1_body import runtime_drift
from .u1_causal_seam import gradient_lipschitz_bound


SEAM_ID = "lm-core-retention-causal-seam-v1.6"
RECORD_KIND = "lm_core_retention_static_k_v1_6_record"
AUTHORITY = "development_only_no_claim_rung_or_integration_credit"
ROOT = Path(__file__).resolve().parents[3]
LM_CORE = Path(__file__).resolve().parents[1]
BURNED_QUALIFICATION_SEED = 1729
EXECUTION_GRANT_KIND = "lm_core_retention_scoring_execution_grant_v1_7"
GLOBAL_TERMINAL_KIND = "lm_core_retention_global_terminal_v1_7"
CONSUMPTION_KIND = "lm_core_retention_seed_consumption_v1_7"
HEX_OBJECT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
ORGAN_CLOCKS = {
    "BODY": frozenset({"C0", "C2", "C4"}),
    "RETENTION": frozenset({"C2", "C4"}),
    "WORLD": frozenset({"C2", "C4", "C5"}),
}
class RetentionSeamError(RuntimeError):
    """The coordinator cannot construct a contract-valid record."""


def _reject_constant(token: str) -> None:
    raise RetentionSeamError(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RetentionSeamError(f"duplicate JSON key is forbidden: {key}")
        result[key] = value
    return result


def _strict_json_line(raw: bytes, label: str) -> dict[str, Any]:
    if not raw or not raw.endswith(b"\n") or raw.count(b"\n") != 1:
        raise RetentionSeamError(f"{label} is not one canonical JSON line")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise RetentionSeamError(f"{label} is not strict JSON: {error}") from error
    if not isinstance(value, dict) or canonical_bytes(value) + b"\n" != raw:
        raise RetentionSeamError(f"{label} is not canonical JSON")
    return value


def _git(*args: str) -> bytes:
    completed = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        raise RetentionSeamError(
            f"git {' '.join(args)} failed: {completed.stderr.decode(errors='replace')}"
        )
    return completed.stdout


def load_manifest(path: Path, *, require_committed: bool) -> dict[str, Any]:
    try:
        manifest = _load_bound_manifest(
            path,
            root=ROOT,
            require_committed_sources=require_committed,
            source_revision="HEAD",
        )
    except Exception as error:
        raise RetentionSeamError(f"execution manifest refused: {error}") from error
    if require_committed:
        try:
            relative_manifest = path.resolve().relative_to(ROOT)
        except ValueError as error:
            raise RetentionSeamError("committed manifest is outside repository") from error
        raw = path.read_bytes()
        committed = _git("show", f"HEAD:{relative_manifest.as_posix()}")
        object_type = _git(
            "cat-file", "-t", f"HEAD:{relative_manifest.as_posix()}"
        ).decode().strip()
        if object_type != "blob" or committed != raw:
            raise RetentionSeamError("execution manifest is not the exact HEAD blob")
    return manifest


def exact_read_grants() -> frozenset[ReadGrant]:
    grants = {
        ReadGrant("WORLD", "correct_bank", "RETENTION", "C2"),
        ReadGrant("WORLD", "wrong_bank", "RETENTION", "C2"),
        ReadGrant("RETENTION", "U", "BODY", "C2"),
        ReadGrant("RETENTION", "Uw", "BODY", "C2"),
        ReadGrant("BODY", "K", "RETENTION", "C4"),
        ReadGrant("BODY", "K0", "RETENTION", "C4"),
        ReadGrant("BODY", "Kw", "RETENTION", "C4"),
        ReadGrant("BODY", "phase", "RETENTION", "C4"),
    }
    for trial in range(TRIALS):
        grants.add(ReadGrant("WORLD", f"cue.{trial:03d}", "RETENTION", "C4"))
        for arm in ARMS:
            grants.add(
                ReadGrant(
                    "RETENTION", f"output.{trial:03d}.{arm}", "WORLD", "C5"
                )
            )
    return frozenset(grants)


class _ProcessLauncher:
    def __init__(self, manifest: Mapping[str, Any], run_id: str) -> None:
        self.manifest = manifest
        self.run_id = run_id
        self.counter = 0
        self.pids: set[int] = set()
        self.receipts: list[dict[str, Any]] = []

    def invoke(
        self,
        *,
        kind: str,
        request: Mapping[str, Any],
        arm: str,
        trial_index: int | None,
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        if kind not in {"writer", "reader"}:
            raise RetentionSeamError("unknown subprocess kind")
        runtime = self.manifest["runtime"]
        argv = runtime[f"{kind}_argv"]
        stdin = canonical_bytes(request) + b"\n"
        # argv is absolute, so PATH is unnecessary.  Passing exactly the
        # manifest allowlist keeps the process receipt equal to the executed
        # environment instead of quietly widening it at launch time.
        environment = dict(runtime["environment"])
        process = subprocess.Popen(
            argv,
            cwd=runtime["cwd"],
            env=environment,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, stderr = process.communicate(stdin)
        if process.pid in self.pids:
            raise RetentionSeamError("OS process identity was reused")
        self.pids.add(process.pid)
        if process.returncode != 0 or stderr != b"":
            raise RetentionSeamError(
                f"{kind} process refused input: exit={process.returncode}, "
                f"stderr={stderr.decode(errors='replace')}"
            )
        output = _strict_json_line(stdout, f"{kind} stdout")
        input_sha = sha256_bytes(stdin)
        output_sha = sha256_bytes(stdout)
        invocation_core = {
            "run_id": self.run_id,
            "ordinal": self.counter,
            "kind": kind,
            "arm": arm,
            "trial_index": trial_index,
            "stdin_sha256": input_sha,
        }
        invocation_id = sha256_bytes(canonical_bytes(invocation_core))
        receipt = {
            "invocation_id": invocation_id,
            "ordinal": self.counter,
            "kind": kind,
            "arm": arm,
            "trial_index": trial_index,
            "pid": process.pid,
            "argv": argv,
            "cwd": runtime["cwd"],
            "environment": environment,
            "stdin_utf8": stdin.decode("utf-8"),
            "stdin_sha256": input_sha,
            "stdout_utf8": stdout.decode("utf-8"),
            "stdout_sha256": output_sha,
            "stderr_utf8": "",
            "returncode": 0,
            "component_source_sha256": self.manifest["sources"][
                f"retention_{kind}"
            ]["sha256"],
            "output_event_id": None,
        }
        self.counter += 1
        return output, receipt

    def bind(self, receipt: dict[str, Any], output_event_id: str) -> None:
        if receipt["output_event_id"] is not None or HEX64.fullmatch(output_event_id) is None:
            raise RetentionSeamError("process receipt output binding is invalid")
        receipt["output_event_id"] = output_event_id
        core = dict(receipt)
        receipt["receipt_sha256"] = sha256_bytes(canonical_bytes(core))
        self.receipts.append(receipt)


def _derived_stream_id(*values: Any) -> str:
    return sha256_bytes(canonical_bytes(list(values)))


def _matrix_rows(value: Any) -> list[list[float]]:
    matrix = np.ascontiguousarray(value, dtype=np.float64)
    return [[float(item) for item in row] for row in matrix.tolist()]


def _exact_keys(value: Any, expected: set[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise RetentionSeamError(f"{label} has an unexpected shape")
    return value


def _read_capability(descriptor: int) -> bytes:
    if type(descriptor) is not int or descriptor < 3:
        raise RetentionSeamError("authorization descriptor is invalid")
    chunks: list[bytes] = []
    try:
        while True:
            chunk = os.read(descriptor, 64)
            if not chunk:
                break
            chunks.append(chunk)
            if sum(map(len, chunks)) > 32:
                raise RetentionSeamError("authorization capability has the wrong length")
    except OSError as error:
        raise RetentionSeamError("authorization capability could not be read") from error
    finally:
        try:
            os.close(descriptor)
        except OSError:
            pass
    capability = b"".join(chunks)
    if len(capability) != 32:
        raise RetentionSeamError("authorization capability has the wrong length")
    return capability


def _authorize_scoring_execution_core(
    *,
    grant_path: Path,
    authorization_fd: int,
    manifest_path: Path,
    output_path: Path,
    process_nonce: str,
) -> dict[str, Any]:
    """Consume one runner-issued ordinal before any scientific input is made.

    This is a same-host trusted-process custody boundary, not protection from a
    hostile same-UID debugger.  The capability is inherited over an anonymous
    descriptor and is never placed in argv, the environment, or a receipt.
    """

    grant_raw = grant_path.read_bytes()
    grant = _strict_json_line(grant_raw, "execution grant")
    _exact_keys(
        grant,
        {
            "schema_version",
            "kind",
            "authority",
            "purpose",
            "seed",
            "ordinal",
            "process_nonce",
            "issuer_pid",
            "head",
            "tree",
            "source_cohort_sha256",
            "cohort_id",
            "manifest_sha256",
            "manifest_path",
            "qualification_receipt_path",
            "qualification_evidence_path",
            "qualification_fixture_path",
            "built_review_receipt_path",
            "global_claim_path",
            "global_claim_sha256",
            "output_path",
            "capability_root_sha256",
            "grant_hmac_sha256",
        },
        "execution grant",
    )
    if (
        grant["schema_version"] != 1
        or grant["kind"] != EXECUTION_GRANT_KIND
        or grant["authority"] != "single_seed_execution_only_no_credit"
        or grant["purpose"] != "scoring"
        or type(grant["seed"]) is not int
        or grant["seed"] < 0
        or type(grant["ordinal"]) is not int
        or not 0 <= grant["ordinal"] < 3
        or grant["process_nonce"] != process_nonce
        or type(grant["issuer_pid"]) is not int
        or grant["issuer_pid"] != os.getppid()
        or any(
            not isinstance(grant[key], str) or HEX64.fullmatch(grant[key]) is None
            for key in (
                "source_cohort_sha256",
                "cohort_id",
                "manifest_sha256",
                "global_claim_sha256",
                "capability_root_sha256",
                "grant_hmac_sha256",
            )
        )
        or any(
            not isinstance(grant[key], str) or HEX_OBJECT.fullmatch(grant[key]) is None
            for key in ("head", "tree")
        )
        or any(
            not isinstance(grant[key], str) or not grant[key]
            for key in (
                "manifest_path",
                "qualification_receipt_path",
                "qualification_evidence_path",
                "qualification_fixture_path",
                "built_review_receipt_path",
                "global_claim_path",
                "output_path",
            )
        )
    ):
        raise RetentionSeamError("execution grant identity is invalid")
    capability = _read_capability(authorization_fd)
    if sha256_bytes(capability) != grant["capability_root_sha256"]:
        raise RetentionSeamError("execution capability does not match its grant")
    grant_substance = dict(grant)
    asserted_hmac = grant_substance.pop("grant_hmac_sha256")
    if not hmac.compare_digest(
        asserted_hmac,
        hmac.new(capability, canonical_bytes(grant_substance), hashlib.sha256).hexdigest(),
    ):
        raise RetentionSeamError("execution grant was not issued by the cohort claimant")
    if output_path.resolve(strict=False) != Path(grant["output_path"]):
        raise RetentionSeamError("execution grant output path mismatch")
    if Path(grant["manifest_path"]) != manifest_path.resolve():
        raise RetentionSeamError("execution grant manifest path mismatch")
    if sha256_bytes(manifest_path.read_bytes()) != grant["manifest_sha256"]:
        raise RetentionSeamError("execution grant manifest mismatch")

    # Re-run the exact official gate in this child.  A caller-authored grant is
    # therefore insufficient: the exact clean R→Q→M ancestry and all committed
    # qualification evidence must independently validate before seed use.
    from . import retention_cohort_runner as official

    gate = official._validate_execution_gate(
        Path(grant["manifest_path"]),
        Path(grant["qualification_receipt_path"]),
        Path(grant["qualification_evidence_path"]),
        Path(grant["qualification_fixture_path"]),
        Path(grant["built_review_receipt_path"]),
    )
    if (
        gate.head != grant["head"]
        or gate.tree != grant["tree"]
        or gate.manifest_identity["sha256"] != grant["manifest_sha256"]
        or sha256_bytes(canonical_bytes(gate.manifest["sources"]))
        != grant["source_cohort_sha256"]
        or official.SCORING_SEEDS[grant["ordinal"]] != grant["seed"]
        or official.scientific_cohort_id() != grant["cohort_id"]
    ):
        raise RetentionSeamError("execution grant disagrees with the official frozen gate")
    head = gate.head
    tree = gate.tree

    claim_path = Path(grant["global_claim_path"])
    if (
        claim_path != official._global_claim_path()
        or not claim_path.is_absolute()
        or claim_path.is_symlink()
    ):
        raise RetentionSeamError("global claim path is not canonical")
    claim_raw = claim_path.read_bytes()
    if sha256_bytes(claim_raw) != grant["global_claim_sha256"]:
        raise RetentionSeamError("global claim changed before seed consumption")
    claim = _strict_json_line(claim_raw, "global claim")
    if (
        claim.get("kind") != official.GLOBAL_CLAIM_KIND
        or claim.get("phase") != "claimed_incomplete"
        or claim.get("default_outcome_token") != "RUN_INVALID"
        or claim.get("cohort_id") != grant["cohort_id"]
        or claim.get("head") != head
        or claim.get("tree") != tree
        or claim.get("output_directory") != str(output_path.parents[1])
        or claim.get("capability_root_sha256") != grant["capability_root_sha256"]
        or claim.get("scoring_seed_tuple_sha256")
        != sha256_bytes(canonical_bytes(official.SCORING_SEEDS))
    ):
        raise RetentionSeamError("global claim does not authorize this execution")

    consumption_path = claim_path.with_name(
        f"{grant['cohort_id']}.seed-{grant['ordinal']}.consumed.json"
    )
    consumption = {
        "schema_version": 1,
        "kind": CONSUMPTION_KIND,
        "authority": "single_seed_execution_only_no_credit",
        "cohort_id": grant["cohort_id"],
        "ordinal": grant["ordinal"],
        "seed": grant["seed"],
        "grant_sha256": sha256_bytes(grant_raw),
        "capability_root_sha256": grant["capability_root_sha256"],
        "process_nonce": process_nonce,
        "consumer_pid": os.getpid(),
    }
    raw = canonical_bytes(consumption) + b"\n"
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(consumption_path, flags, 0o444)
    except OSError as error:
        raise RetentionSeamError("seed ordinal was already consumed or cannot be claimed") from error
    with os.fdopen(descriptor, "wb") as handle:
        os.fchmod(handle.fileno(), 0o444)
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    consumption_mode = consumption_path.stat(follow_symlinks=False).st_mode
    if (
        not stat.S_ISREG(consumption_mode)
        or stat.S_IMODE(consumption_mode) != 0o444
    ):
        raise RetentionSeamError("seed consumption receipt is not a regular file")
    return {
        "seed": grant["seed"],
        "ordinal": grant["ordinal"],
        "process_nonce": process_nonce,
        "manifest_path": manifest_path.resolve(),
        "grant_path": grant_path.resolve(),
        "grant_sha256": sha256_bytes(grant_raw),
        "consumption_path": consumption_path,
        "consumption_sha256": sha256_bytes(raw),
        "cohort_id": grant["cohort_id"],
        "capability_root_sha256": grant["capability_root_sha256"],
    }


def _make_execution_authorization_boundary():
    """Create an opaque, identity-bound, single-use authorization boundary.

    Ordinary callers can invoke the validating issuer, but cannot construct or
    register its lexical token type.  Hostile interpreter introspection or
    monkeypatching remains explicitly outside the trusted-process boundary.
    """

    constructor_token = object()
    issued: dict[int, tuple[object, dict[str, Any]]] = {}

    class Authorization:
        __slots__ = ("_seed",)

        def __new__(cls, token: object, seed: int):
            if token is not constructor_token:
                raise TypeError("execution authorization is not constructible")
            instance = object.__new__(cls)
            instance._seed = seed
            return instance

        @property
        def seed(self) -> int:
            return self._seed

    def authorize(**kwargs: Any) -> object:
        issuance = _authorize_scoring_execution_core(**kwargs)
        authorization = Authorization(constructor_token, issuance["seed"])
        issued[id(authorization)] = (authorization, issuance)
        return authorization

    def consume(
        authorization: object,
        *,
        root_seed: int,
        process_nonce: str,
        manifest_path: Path,
    ) -> None:
        registered = issued.pop(id(authorization), None)
        if registered is None or registered[0] is not authorization:
            raise RetentionSeamError(
                "execution authorization was not issued by this process or was already consumed"
            )
        issuance = registered[1]
        if (
            issuance["seed"] != root_seed
            or issuance["process_nonce"] != process_nonce
            or issuance["manifest_path"] != manifest_path.resolve()
            or issuance["ordinal"] not in range(3)
            or not issuance["grant_path"].is_absolute()
            or issuance["grant_path"].is_symlink()
            or not issuance["consumption_path"].is_absolute()
            or issuance["consumption_path"].is_symlink()
        ):
            raise RetentionSeamError("execution authorization identity mismatch")

        try:
            grant_raw = issuance["grant_path"].read_bytes()
            consumption_raw = issuance["consumption_path"].read_bytes()
            grant_mode = issuance["grant_path"].stat(follow_symlinks=False).st_mode
            consumption_mode = issuance["consumption_path"].stat(
                follow_symlinks=False
            ).st_mode
        except OSError as error:
            raise RetentionSeamError(
                "execution authorization receipts are unavailable"
            ) from error
        if (
            not stat.S_ISREG(grant_mode)
            or not stat.S_ISREG(consumption_mode)
            or stat.S_IMODE(consumption_mode) != 0o444
            or sha256_bytes(grant_raw) != issuance["grant_sha256"]
            or sha256_bytes(consumption_raw) != issuance["consumption_sha256"]
        ):
            raise RetentionSeamError("execution authorization receipt identity mismatch")
        grant = _strict_json_line(grant_raw, "execution grant")
        consumption = _strict_json_line(consumption_raw, "seed consumption receipt")
        if (
            grant.get("kind") != EXECUTION_GRANT_KIND
            or grant.get("purpose") != "scoring"
            or grant.get("seed") != root_seed
            or grant.get("ordinal") != issuance["ordinal"]
            or grant.get("process_nonce") != process_nonce
            or grant.get("cohort_id") != issuance["cohort_id"]
            or grant.get("capability_root_sha256")
            != issuance["capability_root_sha256"]
            or Path(grant.get("manifest_path", "")) != issuance["manifest_path"]
            or Path(grant.get("global_claim_path", "")).with_name(
                f"{issuance['cohort_id']}.seed-{issuance['ordinal']}.consumed.json"
            )
            != issuance["consumption_path"]
            or consumption
            != {
                "schema_version": 1,
                "kind": CONSUMPTION_KIND,
                "authority": "single_seed_execution_only_no_credit",
                "cohort_id": issuance["cohort_id"],
                "ordinal": issuance["ordinal"],
                "seed": root_seed,
                "grant_sha256": issuance["grant_sha256"],
                "capability_root_sha256": issuance["capability_root_sha256"],
                "process_nonce": process_nonce,
                "consumer_pid": os.getpid(),
            }
        ):
            raise RetentionSeamError("execution authorization receipts disagree")

    return authorize, consume


(
    _authorize_scoring_execution,
    _consume_execution_authorization,
) = _make_execution_authorization_boundary()


def _build_seed_record(
    *,
    root_seed: int,
    process_nonce: str,
    manifest_path: Path,
    require_committed_manifest: bool = True,
    execution_authorization: object | None = None,
) -> dict[str, Any]:
    """Build one exact 120-trial seed record.  No optional or pilot mode exists."""

    if type(root_seed) is not int or root_seed < 0:
        raise RetentionSeamError("root seed must be a non-negative integer")
    if root_seed != BURNED_QUALIFICATION_SEED:
        if execution_authorization is None:
            raise RetentionSeamError(
                "non-qualification seeds require a consumed runner authorization"
            )
        _consume_execution_authorization(
            execution_authorization,
            root_seed=root_seed,
            process_nonce=process_nonce,
            manifest_path=manifest_path,
        )
    if type(process_nonce) is not str or HEX64.fullmatch(process_nonce) is None:
        raise RetentionSeamError("process nonce must be a lowercase SHA-256 digest")
    manifest = load_manifest(manifest_path, require_committed=require_committed_manifest)
    manifest_raw = manifest_path.read_bytes()
    manifest_sha = sha256_bytes(manifest_raw)
    run_id = sha256_bytes(
        canonical_bytes(
            {
                "kind": RECORD_KIND,
                "root_seed": root_seed,
                "manifest_sha256": manifest_sha,
                "arm": ARM,
            }
        )
    )
    grants = exact_read_grants()
    store = TraceStore(
        run_id=run_id,
        process_nonce=process_nonce,
        organ_clocks=ORGAN_CLOCKS,
        read_grants=grants,
    )
    launcher = _ProcessLauncher(manifest, run_id)
    inputs = generate_inputs(root_seed)
    descriptors = inputs["descriptors"]

    # C2/C4 sealed WORLD objects.  No aggregate schedule or cue object exists.
    store.write(
        actor="WORLD",
        owner="WORLD",
        key="correct_bank",
        value={"patterns": _matrix_rows(inputs["correct_bank"])},
        clock="C2",
        stream_id=descriptors["correct_bank"]["stream_id"],
    )
    store.write(
        actor="WORLD",
        owner="WORLD",
        key="wrong_bank",
        value={"patterns": _matrix_rows(inputs["wrong_bank"])},
        clock="C2",
        stream_id=descriptors["wrong_bank"]["stream_id"],
    )
    for trial in range(TRIALS):
        store.write(
            actor="WORLD",
            owner="WORLD",
            key=f"cue.{trial:03d}",
            value=inputs["cue_objects"][trial],
            clock="C4",
            stream_id=descriptors["cue_masks"]["stream_id"],
        )
        store.write(
            actor="WORLD",
            owner="WORLD",
            key=f"unseen.{trial:03d}",
            value=inputs["unseen_objects"][trial],
            clock="C4",
            stream_id=descriptors["cue_masks"]["stream_id"],
        )
        store.write(
            actor="WORLD",
            owner="WORLD",
            key=f"class.{trial:03d}",
            value=inputs["class_objects"][trial],
            clock="C4",
            stream_id=descriptors["class_schedule"]["stream_id"],
        )

    store.write(
        actor="BODY",
        owner="BODY",
        key="K0",
        value={"matrix": _matrix_rows(inputs["K0"])},
        clock="C0",
        stream_id=descriptors["coupling"]["stream_id"],
    )
    store.write(
        actor="RETENTION",
        owner="RETENTION",
        key="pair_mask",
        value={"pairs": [list(pair) for pair in inputs["pair_mask"]]},
        clock="C2",
        stream_id=descriptors["pair_mask"]["stream_id"],
    )
    registry = _component_registry(manifest)
    store.write(
        actor="RETENTION",
        owner="RETENTION",
        key="component_registry",
        value=registry,
        clock="C2",
        stream_id=manifest["component_registry_sha256"],
    )

    # Two proposal processes.  The component registry is a causal parent but is
    # deliberately not passed on stdin.
    for label, bank_key, output_key, arm_label in (
        ("correct", "correct_bank", "U", "proposal_correct"),
        ("wrong", "wrong_bank", "Uw", "proposal_wrong"),
    ):
        bank_observation = store.read(
            requester="RETENTION", owner="WORLD", key=bank_key, clock="C2"
        )
        mask_observation = store.read(
            requester="RETENTION", owner="RETENTION", key="pair_mask", clock="C2"
        )
        registry_observation = store.read(
            requester="RETENTION",
            owner="RETENTION",
            key="component_registry",
            clock="C2",
        )
        request = {
            "bank": bank_observation.value["patterns"],
            "dimensions": {"nodes": NODES, "patterns": PATTERNS},
            "mask": mask_observation.value["pairs"],
        }
        output, receipt = launcher.invoke(
            kind="writer", request=request, arm=arm_label, trial_index=None
        )
        if set(output) != {"proposal"}:
            raise RetentionSeamError("writer output has unexpected fields")
        proposal = np.ascontiguousarray(output["proposal"], dtype=np.float64)
        expected = normalized_hebbian(
            bank_observation.value["patterns"], mask_observation.value["pairs"]
        )
        if not np.array_equal(proposal, expected):
            raise RetentionSeamError(f"{label} writer proposal disagrees with frozen equation")
        event_id = store.write(
            actor="RETENTION",
            owner="RETENTION",
            key=output_key,
            value={"proposal": _matrix_rows(proposal)},
            clock="C2",
            stream_id=receipt["invocation_id"],
            data_receipts={
                "bank" if label == "correct" else "wrong_bank": bank_observation.receipt,
                "mask": mask_observation.receipt,
                "component_registry": registry_observation.receipt,
            },
        )
        launcher.bind(receipt, event_id)

    # Each carrier has its own three reads because a read receipt is one-use.
    carriers: dict[str, Any] | None = None
    for carrier_key in ("K", "Kw"):
        k0_observation = store.read(
            requester="BODY", owner="BODY", key="K0", clock="C2"
        )
        u_observation = store.read(
            requester="BODY", owner="RETENTION", key="U", clock="C2"
        )
        uw_observation = store.read(
            requester="BODY", owner="RETENTION", key="Uw", clock="C2"
        )
        computed = construct_carriers(
            k0_observation.value["matrix"],
            u_observation.value["proposal"],
            uw_observation.value["proposal"],
            inputs["pair_mask"],
        )
        if carriers is None:
            carriers = computed
        elif not all(
            np.array_equal(computed[key], carriers[key]) for key in ("K", "Kw")
        ) or computed["a"] != carriers["a"]:
            raise RetentionSeamError("carrier construction is not byte deterministic")
        store.write(
            actor="BODY",
            owner="BODY",
            key=carrier_key,
            value={
                "matrix": _matrix_rows(computed[carrier_key]),
                "common_dose": computed["a"],
            },
            clock="C2",
            stream_id=_derived_stream_id(
                "carrier", carrier_key, k0_observation.receipt.value_sha256,
                u_observation.receipt.value_sha256, uw_observation.receipt.value_sha256,
            ),
            data_receipts={
                "base_coupling": k0_observation.receipt,
                "correct_proposal": u_observation.receipt,
                "wrong_proposal": uw_observation.receipt,
            },
        )
    if carriers is None:
        raise RetentionSeamError("carrier construction produced no carrier set")

    # The only physical delay trajectory: correct K, descending Foundation drift.
    store.write(
        actor="BODY",
        owner="BODY",
        key="phase",
        value={"step_index": 0, "phase": [float(item) for item in inputs["initial_phase"]]},
        clock="C0",
        stream_id=descriptors["initial_phase"]["stream_id"],
    )
    K = np.ascontiguousarray(carriers["K"], dtype=np.float64)
    step_size = 0.5 / gradient_lipschitz_bound(K, NODES)
    for step_index in range(1, DELAY_STEPS + 1):
        phase_observation = store.read(
            requester="BODY", owner="BODY", key="phase", clock="C4"
        )
        coupling_observation = store.read(
            requester="BODY", owner="BODY", key="K", clock="C4"
        )
        phase = np.ascontiguousarray(phase_observation.value["phase"], dtype=np.float64)
        coupling = np.ascontiguousarray(
            coupling_observation.value["matrix"], dtype=np.float64
        )
        with np.errstate(over="raise", invalid="raise"):
            successor = np.ascontiguousarray(
                phase + step_size * runtime_drift(phase, coupling), dtype=np.float64
            )
        if not np.all(np.isfinite(successor)):
            raise RetentionSeamError("BODY delay produced a non-finite phase")
        store.write(
            actor="BODY",
            owner="BODY",
            key="phase",
            value={
                "step_index": step_index,
                "phase": [float(item) for item in successor],
            },
            clock="C4",
            stream_id=_derived_stream_id(
                "body_step", step_index, phase_observation.receipt.value_sha256,
                coupling_observation.receipt.value_sha256,
            ),
            data_receipts={
                "previous_state": phase_observation.receipt,
                "coupling": coupling_observation.receipt,
            },
        )

    output_keys: list[tuple[int, str, str]] = []
    for trial in range(TRIALS):
        for arm in ARMS:
            registry_observation = store.read(
                requester="RETENTION",
                owner="RETENTION",
                key="component_registry",
                clock="C4",
            )
            if arm == "theta_snapshot":
                phase_observation = store.read(
                    requester="RETENTION", owner="BODY", key="phase", clock="C4"
                )
                decoder = "theta"
                request = {
                    "constants": PUBLIC_CONSTANTS,
                    "decoder": decoder,
                    "payload": {"theta": phase_observation.value["phase"]},
                }
                parents = {
                    "final_phase": phase_observation.receipt,
                    "component_registry": registry_observation.receipt,
                }
            else:
                carrier_key = {
                    "correct_functional": "K",
                    "correct_direct": "K",
                    "no_write_functional": "K0",
                    "wrong_content_functional": "Kw",
                }[arm]
                decoder = "direct" if arm == "correct_direct" else "functional"
                coupling_observation = store.read(
                    requester="RETENTION",
                    owner="BODY",
                    key=carrier_key,
                    clock="C4",
                )
                cue_observation = store.read(
                    requester="RETENTION",
                    owner="WORLD",
                    key=f"cue.{trial:03d}",
                    clock="C4",
                )
                request = {
                    "constants": PUBLIC_CONSTANTS,
                    "decoder": decoder,
                    "payload": {
                        "coupling": coupling_observation.value["matrix"],
                        "cue": {
                            "indices": cue_observation.value["indices"],
                            "phases": cue_observation.value["phases"],
                        },
                    },
                }
                parents = {
                    "coupling": coupling_observation.receipt,
                    "cue": cue_observation.receipt,
                    "component_registry": registry_observation.receipt,
                }
            output, receipt = launcher.invoke(
                kind="reader", request=request, arm=arm, trial_index=trial
            )
            if set(output) != {"prediction", "converged", "applied_steps"}:
                raise RetentionSeamError("reader output has unexpected fields")
            output_key = f"output.{trial:03d}.{arm}"
            event_id = store.write(
                actor="RETENTION",
                owner="RETENTION",
                key=output_key,
                value=output,
                clock="C4",
                stream_id=receipt["invocation_id"],
                data_receipts=parents,
            )
            launcher.bind(receipt, event_id)
            output_keys.append((trial, arm, output_key))

    # Terminal scoring happens only after the last reader output.  Nothing
    # mechanism-shaped follows a score in sequence or data ancestry.
    for trial, arm, output_key in output_keys:
        output_observation = store.read(
            requester="WORLD", owner="RETENTION", key=output_key, clock="C5"
        )
        bank_observation = store.read(
            requester="WORLD", owner="WORLD", key="correct_bank", clock="C5"
        )
        class_observation = store.read(
            requester="WORLD", owner="WORLD", key=f"class.{trial:03d}", clock="C5"
        )
        unseen_observation = store.read(
            requester="WORLD", owner="WORLD", key=f"unseen.{trial:03d}", clock="C5"
        )
        score = terminal_score(
            reader_output=output_observation.value,
            correct_bank=bank_observation.value["patterns"],
            class_entry=class_observation.value,
            unseen_mask=unseen_observation.value,
            functional=arm.endswith("functional"),
        )
        store.write(
            actor="WORLD",
            owner="WORLD",
            key=f"score.{trial:03d}.{arm}",
            value={"arm": arm, **score},
            clock="C5",
            stream_id=_derived_stream_id(
                "score", arm, trial, output_observation.receipt.value_sha256,
                bank_observation.receipt.value_sha256,
                class_observation.receipt.value_sha256,
                unseen_observation.receipt.value_sha256,
            ),
            data_receipts={
                "reader_output": output_observation.receipt,
                "truth_bank": bank_observation.receipt,
                "class_entry": class_observation.receipt,
                "unseen_mask": unseen_observation.receipt,
            },
        )

    store.assert_all_reads_consumed()
    events = store.events
    validate_structure(
        events,
        run_id=run_id,
        process_nonce=process_nonce,
        organ_clocks=ORGAN_CLOCKS,
        read_grants=grants,
    )
    if len(events) != 6262 or launcher.counter != 602 or len(launcher.receipts) != 602:
        raise RetentionSeamError("frozen event or process count mismatch")
    snapshot = store.snapshot()
    try:
        manifest_record_path = manifest_path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        if require_committed_manifest:
            raise RetentionSeamError("committed manifest is outside repository")
        manifest_record_path = str(manifest_path.resolve())
    record = {
        "schema_version": 1,
        "kind": RECORD_KIND,
        "authority": AUTHORITY,
        "seam_id": SEAM_ID,
        "run_id": run_id,
        "root_seed": root_seed,
        "process_nonce": process_nonce,
        "protocol": {
            "arm": ARM,
            "nodes": NODES,
            "patterns": PATTERNS,
            "trials": TRIALS,
            "delay_steps": DELAY_STEPS,
            "body_direction": "descend",
            "body_allow_unstable_step": False,
            "body_step_size": step_size,
        },
        "implementation_manifest": {
            "path": manifest_record_path,
            "sha256": manifest_sha,
            "bytes": len(manifest_raw),
            "component_registry_sha256": manifest["component_registry_sha256"],
        },
        "rng_descriptors": jsonable(descriptors),
        "organ_clocks": {key: sorted(value) for key, value in ORGAN_CLOCKS.items()},
        "read_grants": [
            {
                "owner": grant.owner,
                "key": grant.key,
                "requester": grant.requester,
                "clock": grant.clock,
            }
            for grant in sorted(
                grants, key=lambda item: (item.requester, item.owner, item.key, item.clock)
            )
        ],
        "events": events,
        "process_receipts": launcher.receipts,
        "state": snapshot,
        "counts": {
            "events": len(events),
            "writes": sum(event["kind"] == "state_write" for event in events),
            "reads": sum(event["kind"] == "state_read" for event in events),
            "writer_processes": 2,
            "reader_processes": 600,
        },
        "trace_sha256": sha256_bytes(canonical_bytes(events)),
    }
    record["record_sha256"] = sha256_bytes(canonical_bytes(record))
    return record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--process-nonce", required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--qualification-fixture", action="store_true")
    mode.add_argument("--execution-grant", type=Path)
    parser.add_argument("--authorization-fd", type=int)
    parser.add_argument("--allow-uncommitted-fixture-manifest", action="store_true")
    args = parser.parse_args(argv)
    if args.output.exists():
        raise RetentionSeamError("output path must be absent")
    authorization = None
    if args.qualification_fixture:
        if args.authorization_fd is not None:
            raise RetentionSeamError("qualification fixture cannot receive a scoring capability")
        root_seed = BURNED_QUALIFICATION_SEED
    else:
        if args.authorization_fd is None:
            raise RetentionSeamError("scoring execution requires an inherited capability")
        if args.allow_uncommitted_fixture_manifest:
            raise RetentionSeamError("scoring execution requires the exact committed manifest")
        authorization = _authorize_scoring_execution(
            grant_path=args.execution_grant,
            authorization_fd=args.authorization_fd,
            manifest_path=args.manifest,
            output_path=args.output,
            process_nonce=args.process_nonce,
        )
        root_seed = authorization.seed
    record = _build_seed_record(
        root_seed=root_seed,
        process_nonce=args.process_nonce,
        manifest_path=args.manifest,
        require_committed_manifest=not args.allow_uncommitted_fixture_manifest,
        execution_authorization=authorization,
    )
    raw = canonical_bytes(record) + b"\n"
    # Exclusive creation: a partial record is never overwritten or resumed.
    descriptor = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            os.fchmod(handle.fileno(), 0o444)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        # Preserve any partial output as a custody scar; never delete or replace.
        raise
    print(
        json.dumps(
            {
                "kind": record["kind"],
                "run_id": record["run_id"],
                "record_sha256": record["record_sha256"],
                "events": record["counts"]["events"],
            },
            separators=(",", ":"),
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
