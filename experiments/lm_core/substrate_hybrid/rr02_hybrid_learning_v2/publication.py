"""Closed RR02 corpus validator with a fixed reviewed production binding.

FrozenBinding is a fixed trusted adapter constant, NEVER an executor-supplied
configuration or authorization. Native governance, operational-receipt checks,
source qualification, result interpretation, fences and publication remain in
the existing publisher. This module writes nothing and executes no result code.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import stat

from experiments.lm_core.command_center import scientific_result_publisher as P

PROTOCOL = "RR02_QWEN_HYBRID_LEARNING_V2"
SOURCE = "experiments/lm_core/substrate_hybrid/rr02_hybrid_learning_v2"
OUTPUT = "experiments/lm_core/results/rr02_qwen_hybrid_learning_v2/governed-v1"
CLAIM = "experiments/lm_core/execution_leases/rr02_qwen_hybrid_learning_v2/governed-v1.json"
PREREG = SOURCE + "/scientific_preregistration.json"
RUNNER = SOURCE + "/runner.py"
COMMAND_ID = "RUN_RR02_QWEN_HYBRID_LEARNING_V2"
ARGV = ("experiments/lm_core/run_exact_python.sh", RUNNER, "--mode", "governed",
        "--out-dir", OUTPUT, "--lease-claim", CLAIM)
RESERVED = {"result.json", "output-manifest.json", "COMPLETE.json"}
HEX64 = re.compile(r"^[0-9a-f]{64}$")
REUSED_SOURCE = "experiments/lm_core/substrate_hybrid/rr02_hybrid_learning_v1"
REQUIRED_SOURCES = {PREREG, RUNNER, SOURCE + "/execution.py",
                    REUSED_SOURCE + "/metrics.py", REUSED_SOURCE + "/memory.py",
                    REUSED_SOURCE + "/replay.py", REUSED_SOURCE + "/model_worker.py"}


def require(condition, message):
    if not condition:
        raise P.PublicationError("RR02: " + message)


def stable(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       allow_nan=False, ensure_ascii=False) + "\n").encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def exact(left, right):
    # Python container equality conflates False/0 and True/1; custody must not.
    return stable(left) == stable(right)


@dataclass(frozen=True)
class SourceSeal:
    path: str
    sha256: str
    bytes: int


@dataclass(frozen=True)
class Dependency:
    stage: str
    work_id: str
    work_spec_sha256: str
    decision_sha256: str


@dataclass(frozen=True)
class FrozenBinding:
    sources: tuple[SourceSeal, ...]
    dependencies: tuple[Dependency, ...]
    payloads: tuple[str, ...]
    max_file_bytes: int
    max_corpus_bytes: int
    claim_id: str
    claim_statement: str

    def check(self):
        require(type(self.sources) is tuple and 7 <= len(self.sources) <= 96, "source inventory size")
        require(all(type(s) is SourceSeal for s in self.sources), "source seal type")
        paths = [s.path for s in self.sources]
        require(paths == sorted(set(paths)) and REQUIRED_SOURCES <= set(paths), "source closure inventory")
        for seal in self.sources:
            require(type(seal) is SourceSeal, "source seal type")
            P._safe_relative(seal.path, "RR02 source")
            require(HEX64.fullmatch(seal.sha256) is not None, "source digest")
            require(type(seal.bytes) is int and 0 < seal.bytes <= 8 * 1024**2, "source byte ceiling")
        require(type(self.dependencies) is tuple and len(self.dependencies) == 4, "dependency inventory")
        require(all(type(d) is Dependency and type(d.stage) is str for d in self.dependencies), "dependency type")
        stages = [d.stage for d in self.dependencies]
        require(stages == sorted(set(stages)) and
                {"formal", "learner", "process", "qwen"} == set(stages),
                "missing serial/implementation dependency roles")
        require(len({d.work_id for d in self.dependencies}) == len(self.dependencies), "reused dependency identity")
        for dep in self.dependencies:
            require(type(dep) is Dependency and re.fullmatch(r"lmw2-[0-9a-f]{32}", dep.work_id) is not None,
                    "dependency identity")
            require(HEX64.fullmatch(dep.work_spec_sha256) is not None and
                    HEX64.fullmatch(dep.decision_sha256) is not None, "dependency digest")
        require(type(self.payloads) is tuple and 1 <= len(self.payloads) <= 32 and
                list(self.payloads) == sorted(set(self.payloads)), "payload inventory")
        for name in self.payloads:
            require(type(name) is str and re.fullmatch(r"[a-z][a-z0-9_-]*\.(json|jsonl)", name) is not None
                    and name not in RESERVED, "payload filename")
        require(type(self.max_file_bytes) is int and 1 <= self.max_file_bytes <= 64 * 1024**2,
                "per-file bound")
        require(type(self.max_corpus_bytes) is int and
                self.max_file_bytes <= self.max_corpus_bytes <= 64 * 1024**2, "corpus bound")
        require(type(self.claim_id) is str and
                re.fullmatch(r"rr02-[a-z0-9-]{1,100}", self.claim_id) is not None, "claim identity")
        require(type(self.claim_statement) is str and 1 <= len(self.claim_statement) <= 8000, "claim statement")


def sealed_bytes(root, relative, maximum):
    """Size check before content read; no links, writable files, or special files."""
    path = P._repo_path(root, relative, "RR02 artifact")
    before = P._sealed_regular(path, "RR02 artifact")
    require(before.st_size <= maximum, "artifact exceeds byte ceiling")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        opened = os.fstat(fd)
        require(stat.S_ISREG(opened.st_mode) and opened.st_nlink == 1 and
                not opened.st_mode & 0o222 and
                (opened.st_dev, opened.st_ino, opened.st_size, opened.st_mtime_ns) ==
                (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns), "artifact changed before read")
        with os.fdopen(fd, "rb", closefd=False) as stream:
            raw = stream.read(maximum + 1)
        after = os.fstat(fd)
        require(len(raw) == before.st_size and len(raw) <= maximum and
                (after.st_size, after.st_mtime_ns, after.st_ctime_ns, after.st_nlink, after.st_mode) ==
                (opened.st_size, opened.st_mtime_ns, opened.st_ctime_ns, opened.st_nlink, opened.st_mode),
                "artifact changed during read")
        return raw
    finally:
        os.close(fd)


def json_record(raw):
    value = P._strict_json_bytes(raw, "RR02 JSON")
    require(type(value) is dict and stable(value) == raw, "noncanonical JSON object")
    return value


def validate_bound_corpus(root: Path, binding: FrozenBinding, spec, candidate, receipt, command):
    """Structural validation only, AFTER the common native custody checks.

    Calling this helper with a made-up binding cannot publish anything and does
    not grant acceptance or authority. The production entry uses code constants.
    """
    binding.check()
    require(spec.get("question", {}).get("protocol_evidence_id") == PROTOCOL, "protocol mismatch")
    require(command.get("command_id") == COMMAND_ID and command.get("cwd") == "." and
            command.get("argv") == list(ARGV), "command drift")
    require(receipt.get("command_id") == COMMAND_ID and receipt.get("argv") == list(ARGV) and
            receipt.get("cwd") == ".", "receipt command drift")
    dependencies = sorted(
        [{"work_id": d.work_id, "work_spec_sha256": d.work_spec_sha256,
          "decision_sha256": d.decision_sha256} for d in binding.dependencies],
        key=lambda row: row["work_id"])
    require(spec.get("dependencies") == dependencies, "dependency binding drift")
    require(exact(spec.get("claim_ceiling"), [{"claim_id": binding.claim_id, "max_rung": 0,
                                             "statement": binding.claim_statement}]), "claim ceiling drift")
    for obj in (spec, candidate):
        require(HEX64.fullmatch(str(obj.get("object_sha256"))) is not None, "native object digest")
    require(receipt.get("work_id") == spec.get("work_id") and
            receipt.get("work_spec_sha256") == spec["object_sha256"], "receipt work identity")
    require(type(receipt.get("run_id")) is str and 1 <= len(receipt["run_id"]) <= 256,
            "run identity")
    require(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", str(receipt.get("authority_commit"))) is not None,
            "authority Git identity")
    source_rows = []
    for seal in binding.sources:
        size = P._git(root, "cat-file", "-s", receipt["authority_commit"] + ":" + seal.path)
        require(size == str(seal.bytes), "authority source size drift")
        blob = P._git_blob_artifact(root, receipt["authority_commit"], seal.path)
        require((blob["sha256"], blob["bytes"]) == (seal.sha256, seal.bytes), "authority source drift")
        current = P._repo_path(root, seal.path, "RR02 source")
        info = current.lstat()
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size == seal.bytes,
                "worktree source size/type drift")
        require(digest(current.read_bytes()) == seal.sha256, "worktree source drift")
        source_rows.append({"path": seal.path, "sha256": seal.sha256, "bytes": seal.bytes})
    identity = {"protocol_id": PROTOCOL, "work_id": spec["work_id"],
                "work_spec_sha256": spec["object_sha256"], "candidate_sha256": candidate["object_sha256"],
                "run_id": receipt["run_id"], "sources_sha256": digest(stable(source_rows))}
    claim_raw = sealed_bytes(root, CLAIM, 16384)
    require(exact(json_record(claim_raw), {"schema": "rr02-execution-claim-v1", "credit": False,
                                     "identity": identity, "output_directory": OUTPUT}), "lease claim drift")
    output = P._repo_path(root, OUTPUT, "RR02 output")
    require(output.is_dir() and not output.is_symlink(), "output directory absent")
    expected_names = set(binding.payloads) | RESERVED
    # Bound the directory census before reading/hashing any payload.
    names = set()
    with os.scandir(output) as entries:
        for entry in entries:
            require(entry.name in expected_names and entry.name not in names, "unexpected corpus entry")
            names.add(entry.name)
    require(names == expected_names, "partial corpus")
    total = 0
    for name in sorted(names):
        info = P._sealed_regular(output / name, "RR02 corpus entry")
        require(info.st_size <= binding.max_file_bytes, "artifact exceeds byte ceiling")
        total += info.st_size
    require(total <= binding.max_corpus_bytes, "corpus exceeds byte ceiling")
    rows, metadata = [], {}
    for name in sorted(names):
        raw = sealed_bytes(root, OUTPUT + "/" + name, binding.max_file_bytes)
        rows.append({"path": OUTPUT + "/" + name, "relative_path": name,
                     "bytes": len(raw), "sha256": digest(raw)})
        if name in RESERVED:
            metadata[name] = json_record(raw)
    by_name = {row["relative_path"]: row for row in rows}
    result = metadata["result.json"]
    require(exact(result, {"schema": "rr02-result-custody-v1", "credit": False, "identity": identity,
                       "status": "execution_complete_unadjudicated", "payloads": list(binding.payloads)}),
            "result envelope drift or premature credit")
    covered = [{"path": r["relative_path"], "sha256": r["sha256"], "bytes": r["bytes"]}
               for r in rows if r["relative_path"] not in {"output-manifest.json", "COMPLETE.json"}]
    require(exact(metadata["output-manifest.json"], {
        "schema": "rr02-output-manifest-v1", "credit": False, "identity": identity,
        "files": covered, "result_sha256": by_name["result.json"]["sha256"]}), "manifest mismatch")
    require(exact(metadata["COMPLETE.json"], {
        "schema": "rr02-complete-v1", "credit": False, "identity": identity,
        "result_sha256": by_name["result.json"]["sha256"],
        "output_manifest_sha256": by_name["output-manifest.json"]["sha256"]}), "completion chain mismatch")
    def artifact(name):
        row = by_name[name]
        return {"path": row["path"], "bytes": row["bytes"], "sha256": row["sha256"],
                "media_type": P._media_type(name)}
    return P.ProtocolResult(OUTPUT,
        {"path": CLAIM, "bytes": len(claim_raw), "sha256": digest(claim_raw), "media_type": "application/json"},
        artifact("output-manifest.json"), artifact("result.json"), artifact("COMPLETE.json"),
        tuple(rows), total, binding.max_corpus_bytes,
        {"protocol_id": PROTOCOL, "sources": source_rows, "dependencies": dependencies,
         "scientific_interpretation": "not_performed"})


def validate_for_publication(root, spec, candidate, receipt, command):
    """Only the fixed source binding is accepted; executor configuration is not."""
    from .production_binding import BINDING
    return validate_bound_corpus(root, BINDING, spec, candidate, receipt, command)
