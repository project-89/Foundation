"""Compact content-addressed checkpoint transaction used by the V1 experiment.

This is an executable refinement target for the pure Lean transaction model.  The
learner may propose bytes, but only this store owns commit, abort, restart, and the
single in-flight consequence owner.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import stat
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping


class TransactionError(RuntimeError):
    """A transaction invariant or durable checkpoint seal failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise TransactionError(message)


def stable_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _write_exclusive_closed(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        try:
            path.unlink()
        except FileNotFoundError:
            pass
        raise


def _read_closed(path: Path, label: str) -> tuple[dict[str, Any], bytes]:
    info = path.stat(follow_symlinks=False)
    require(stat.S_ISREG(info.st_mode), f"{label} is not a regular file")
    require(info.st_nlink == 1, f"{label} is not singly linked")
    require(info.st_mode & 0o222 == 0, f"{label} is writable")
    raw = path.read_bytes()
    try:
        value = json.loads(raw)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise TransactionError(f"{label} is invalid JSON: {exc}") from exc
    require(isinstance(value, dict), f"{label} is not an object")
    require(stable_bytes(value) == raw, f"{label} is not stable JSON")
    return value, raw


def encode_matrix(matrix: Any) -> dict[str, Any]:
    import numpy as np

    value = np.asarray(matrix, dtype="<f8", order="C")
    require(value.shape == (32, 32), "association matrix is not 32x32")
    require(value.flags.c_contiguous, "association matrix is not contiguous")
    require(np.isfinite(value).all(), "association matrix is not finite")
    raw = value.tobytes(order="C")
    return {
        "dtype": "float64-le",
        "shape": [32, 32],
        "sha256": sha256_bytes(raw),
        "base64": base64.b64encode(raw).decode("ascii"),
    }


def decode_matrix(record: Mapping[str, Any]) -> Any:
    import numpy as np

    require(set(record) == {"base64", "dtype", "sha256", "shape"}, "matrix record shape drift")
    require(record["dtype"] == "float64-le" and record["shape"] == [32, 32], "matrix encoding drift")
    try:
        raw = base64.b64decode(record["base64"], validate=True)
    except (ValueError, TypeError) as exc:
        raise TransactionError(f"matrix base64 is invalid: {exc}") from exc
    require(len(raw) == 32 * 32 * 8, "matrix byte count drift")
    require(sha256_bytes(raw) == record["sha256"], "matrix digest drift")
    return np.frombuffer(raw, dtype="<f8").reshape((32, 32)).copy()


@dataclass(frozen=True)
class ActiveTransaction:
    owner: str
    address: str
    base_checkpoint_sha256: str
    base_version: int


class CheckpointStore:
    """One-lineage, one-owner, content-addressed transaction store."""

    SCHEMA = "nursery-ep-associative-checkpoint-v1"

    def __init__(self, root: Path, *, experiment_id: str, lineage_id: str):
        self.root = root.resolve()
        self.experiment_id = experiment_id
        self.lineage_id = lineage_id
        self.checkpoints = self.root / "checkpoints"
        self.head_path = self.root / "HEAD.json"
        self.journal_path = self.root / "journal.jsonl"
        self.active: ActiveTransaction | None = None

    def initialize(self) -> str:
        require(not self.root.exists(), "transaction store already exists")
        self.checkpoints.mkdir(parents=True)
        checkpoint = self._checkpoint_record(version=0, associations={})
        digest = self._install_checkpoint(checkpoint)
        self._replace_head(digest, 0)
        self._append_event("initialize", checkpoint_sha256=digest, version=0)
        return digest

    def _checkpoint_record(self, *, version: int, associations: Mapping[str, Any]) -> dict[str, Any]:
        encoded = {address: encode_matrix(matrix) for address, matrix in sorted(associations.items())}
        return {
            "schema": self.SCHEMA,
            "experiment_id": self.experiment_id,
            "lineage_id": self.lineage_id,
            "version": version,
            "consequence_owner": None,
            "associations": encoded,
        }

    def _install_checkpoint(self, checkpoint: dict[str, Any]) -> str:
        raw = stable_bytes(checkpoint)
        digest = sha256_bytes(raw)
        path = self.checkpoints / f"{digest}.json"
        if path.exists():
            existing, existing_raw = _read_closed(path, "existing checkpoint")
            require(existing == checkpoint and existing_raw == raw, "checkpoint digest collision")
        else:
            _write_exclusive_closed(path, raw)
        return digest

    def _replace_head(self, checkpoint_sha256: str, version: int) -> None:
        record = {
            "schema": "nursery-ep-associative-head-v1",
            "experiment_id": self.experiment_id,
            "lineage_id": self.lineage_id,
            "checkpoint_sha256": checkpoint_sha256,
            "version": version,
        }
        raw = stable_bytes(record)
        self.root.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(prefix=".HEAD.", dir=self.root)
        temporary = Path(temporary_name)
        try:
            with os.fdopen(descriptor, "wb", closefd=True) as handle:
                handle.write(raw)
                handle.flush()
                os.fsync(handle.fileno())
            os.chmod(temporary, 0o444)
            os.replace(temporary, self.head_path)
        finally:
            if temporary.exists():
                temporary.unlink()

    def _append_event(self, event: str, **fields: Any) -> None:
        record = {
            "schema": "nursery-ep-associative-journal-event-v1",
            "ordinal": self.event_count(),
            "event": event,
            "experiment_id": self.experiment_id,
            "lineage_id": self.lineage_id,
            **fields,
        }
        raw = stable_bytes(record)
        self.root.mkdir(parents=True, exist_ok=True)
        descriptor = os.open(self.journal_path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
        with os.fdopen(descriptor, "ab", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())

    def event_count(self) -> int:
        if not self.journal_path.exists():
            return 0
        return len(self.journal_path.read_bytes().splitlines())

    def load(self) -> tuple[dict[str, Any], dict[str, Any]]:
        head, _ = _read_closed(self.head_path, "Nursery HEAD")
        require(
            head.get("schema") == "nursery-ep-associative-head-v1"
            and head.get("experiment_id") == self.experiment_id
            and head.get("lineage_id") == self.lineage_id,
            "Nursery HEAD identity drift",
        )
        digest = head.get("checkpoint_sha256")
        require(isinstance(digest, str) and len(digest) == 64, "Nursery HEAD digest drift")
        checkpoint, raw = _read_closed(self.checkpoints / f"{digest}.json", "Nursery checkpoint")
        require(sha256_bytes(raw) == digest, "Nursery checkpoint content address drift")
        require(
            checkpoint.get("schema") == self.SCHEMA
            and checkpoint.get("experiment_id") == self.experiment_id
            and checkpoint.get("lineage_id") == self.lineage_id
            and checkpoint.get("consequence_owner") is None
            and checkpoint.get("version") == head.get("version"),
            "Nursery checkpoint identity/version drift",
        )
        return head, checkpoint

    def association_matrices(self) -> dict[str, Any]:
        _, checkpoint = self.load()
        associations = checkpoint.get("associations")
        require(isinstance(associations, dict), "checkpoint associations are malformed")
        return {address: decode_matrix(record) for address, record in associations.items()}

    def begin(self, *, owner: str, address: str) -> ActiveTransaction:
        require(self.active is None, "a consequence owner is already active")
        head, _ = self.load()
        transaction = ActiveTransaction(owner, address, head["checkpoint_sha256"], head["version"])
        self.active = transaction
        self._append_event(
            "begin",
            owner=owner,
            address=address,
            base_checkpoint_sha256=transaction.base_checkpoint_sha256,
            base_version=transaction.base_version,
        )
        return transaction

    def abort(self, transaction: ActiveTransaction, *, reason: str) -> str:
        require(self.active == transaction, "abort owner/ticket mismatch")
        head, _ = self.load()
        require(
            head["checkpoint_sha256"] == transaction.base_checkpoint_sha256
            and head["version"] == transaction.base_version,
            "abort base checkpoint changed",
        )
        self._append_event(
            "abort",
            owner=transaction.owner,
            address=transaction.address,
            base_checkpoint_sha256=transaction.base_checkpoint_sha256,
            base_version=transaction.base_version,
            reason=reason,
        )
        self.active = None
        return head["checkpoint_sha256"]

    def commit(self, transaction: ActiveTransaction, proposal: Any) -> str:
        require(self.active == transaction, "commit owner/ticket mismatch")
        head, checkpoint = self.load()
        require(
            head["checkpoint_sha256"] == transaction.base_checkpoint_sha256
            and head["version"] == transaction.base_version,
            "commit ticket is stale",
        )
        associations = self.association_matrices()
        outside = {
            address: sha256_bytes(matrix.astype("<f8", copy=False).tobytes(order="C"))
            for address, matrix in associations.items()
            if address != transaction.address
        }
        associations[transaction.address] = proposal
        next_version = checkpoint["version"] + 1
        next_checkpoint = self._checkpoint_record(version=next_version, associations=associations)
        digest = self._install_checkpoint(next_checkpoint)
        self._replace_head(digest, next_version)
        reloaded = self.association_matrices()
        after_outside = {
            address: sha256_bytes(matrix.astype("<f8", copy=False).tobytes(order="C"))
            for address, matrix in reloaded.items()
            if address != transaction.address
        }
        require(after_outside == outside, "commit changed an association outside declared scope")
        self._append_event(
            "commit",
            owner=transaction.owner,
            address=transaction.address,
            base_checkpoint_sha256=transaction.base_checkpoint_sha256,
            checkpoint_sha256=digest,
            base_version=transaction.base_version,
            version=next_version,
        )
        self.active = None
        return digest

    def durable_fingerprint(self) -> dict[str, Any]:
        head, checkpoint = self.load()
        head_raw = self.head_path.read_bytes()
        checkpoint_raw = (self.checkpoints / f"{head['checkpoint_sha256']}.json").read_bytes()
        return {
            "head_sha256": sha256_bytes(head_raw),
            "checkpoint_sha256": head["checkpoint_sha256"],
            "checkpoint_file_sha256": sha256_bytes(checkpoint_raw),
            "version": checkpoint["version"],
        }

