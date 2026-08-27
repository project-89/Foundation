"""Parallel causal work objects for the Living Mind v2 control plane.

The v2 store is deliberately additive.  Authority is carried by immutable,
content-addressed objects and derived by pure projection; mutable coordination
state is an optional overlay.  Nothing in this module mutates the legacy work
registry, event ledger, generated views, or session bus.

The repository is shipped with an inert cutover descriptor.  Public producers
fail closed until ``program/living_mind/work_activation.json`` is introduced by
the separately reviewed activation transaction.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
import contextlib
import contextvars
import datetime as dt
import functools
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import shutil
import stat
import subprocess
import tempfile
from typing import Any


SCHEMA_VERSION = 2
WORK_ID_RE = re.compile(r"^lmw2-[0-9a-f]{32}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
GIT_ID_RE = re.compile(r"^[0-9a-f]{40,64}$")
OBJECT_TYPES = (
    "work_spec",
    "candidate",
    "review",
    "run_receipt",
    "decision",
    "work_message",
)
AUTHORITY_OBJECT_TYPES = OBJECT_TYPES[:-1]
REVIEW_KINDS = ("contract", "prereg", "software", "result")
REVIEW_VERDICTS = ("PASS", "FATAL")
DECISION_DISPOSITIONS = ("complete", "blocked", "corrected", "superseded")
ACTIVITY_STATES = ("claimed", "running", "under_review")
STAGES = (
    "registered",
    "candidate_submitted",
    "execution_ready",
    "receipt_submitted",
    "decision_pending",
    *DECISION_DISPOSITIONS,
    "FORENSIC_REQUIRED",
)
OBJECT_ROOT_RELATIVE = PurePosixPath("program/living_mind/work_objects")
ACTIVATION_RELATIVE = PurePosixPath("program/living_mind/work_activation.json")
CUTOVER_RELATIVE = PurePosixPath("program/living_mind/work_cutover.json")
SCHEMA_RELATIVES = {
    object_type: PurePosixPath(f"program/living_mind/{object_type}.schema.json")
    for object_type in OBJECT_TYPES
}
SCHEMA_RELATIVES["work_activation"] = PurePosixPath(
    "program/living_mind/work_activation.schema.json"
)
SCHEMA_RELATIVES["work_cutover"] = PurePosixPath(
    "program/living_mind/work_cutover.schema.json"
)
AUTHORITY_SUCCESSOR_SCHEMA_RELATIVE = PurePosixPath(
    "program/living_mind/work_authority_successor.schema.json"
)
AUTHORITY_SUCCESSOR_ROOT_RELATIVE = PurePosixPath(
    "program/living_mind/work_authority_successors"
)
PUBLISHER_AUTHORITY_TRANSITION_ID = "scientific-result-publisher-c2946ec0-v1"
PUBLISHER_AUTHORITY_CLAIM_ID = "scientific-result-publisher-authority-cutover-v1"
PUBLISHER_DONOR_COMMIT = "c2946ec063d1c5b648d5a72056d3856a9bfaf788"
PUBLISHER_DONOR_TREE = "4125044a66243eaecc1761572410ae9bb840dd90"
PUBLISHER_DONOR_INVENTORY_SHA256 = (
    "c6f1be1e8aff8a6ffdf042b9de70bd51a540097104a8b404f9c5fef24ae2c98d"
)
PUBLISHER_SOURCE_QUALIFICATION = {
    "work_id": "lmw2-dcf5d363003954f2ae3c890a9fe24feb",
    "work_spec_sha256": (
        "8898aba4921f6105b67f50d6be60a8975b025bc0ac3f572491128a0d79ccacb8"
    ),
    "candidate_sha256": (
        "f31c76d53f5742dc23d426528e72c6b412b1804fe3b6cff3d2ff29fae5b03740"
    ),
    "review_sha256": (
        "0d06fe7c6f052f33f67a88118d541cc48abeb2089ceb9097a295586394c12f68"
    ),
    "decision_sha256": (
        "1c97e450a739e5b1df37e0a4e0d8cc9512096fd6539d0db2357cb2a916feecab"
    ),
    "donor_commit": PUBLISHER_DONOR_COMMIT,
    "donor_tree": PUBLISHER_DONOR_TREE,
    "inventory_sha256": PUBLISHER_DONOR_INVENTORY_SHA256,
}
PUBLISHER_DONOR_POSTIMAGES = {
    "experiments/lm_core/RESEARCH_RUNTIME.md": (
        "ac70852108a087ec80c4121760d5a0f4baeb576ee94eb418684429de73688b3f",
        9_770,
    ),
    "experiments/lm_core/command_center/research_executor.py": (
        "0944c4a06bbc8c8ce8f4bbffe2f7682e0a244aaf2e58cac346e0e125aebcb341",
        44_695,
    ),
    "experiments/lm_core/command_center/research_registration.py": (
        "54ff8ccaf7f21bb12649550c0b9b0bbf81c87b16093579e58c4b65c7c8454abe",
        17_469,
    ),
    "experiments/lm_core/command_center/research_runtime.py": (
        "e34c98a34801b53eb79cdcb92d21cd5fda8ff1f111aabb5c04f17c44d7188b6c",
        36_951,
    ),
    "experiments/lm_core/command_center/scientific_result_publisher.py": (
        "011c2df3fc8cabf313f3e5f274cbfb0d778f0162999c479a223085ec3960a059",
        118_404,
    ),
    "experiments/lm_core/tests/fixtures/work_objects/run_receipt.valid.json": (
        "050d17de803b58e6c4432c0cf80709409e0651a58934366ee584bcb6a75c9d53",
        2_766,
    ),
    "experiments/lm_core/tests/test_research_executor.py": (
        "a520cec52d4e012d4b46780ef486d7685626ff45446affd983960a62c84b1055",
        17_054,
    ),
    "experiments/lm_core/tests/test_research_runtime.py": (
        "64e31ab18d811589de69a2f314e2f3913dddc31addb4ed8ca8e6e594d8e227d5",
        32_931,
    ),
    "experiments/lm_core/tests/test_scientific_result_publisher.py": (
        "88508e72b695968e8838bd66fb1ae19effc84e9b130a8d4b12fb9ea329f51380",
        43_105,
    ),
    "experiments/lm_core/tests/test_work_objects.py": (
        "54a93f32ad309fcff7428e0273d856bad4593949a895636ddf1f2880f9c2e11c",
        62_244,
    ),
    "program/living_mind/run_receipt.schema.json": (
        "a228da5a34a707b1f55835e7b03949053f5afef0fb1ca09df0d233825dc11715",
        8_261,
    ),
}
PUBLISHER_AUTHORITY_DYNAMIC_PATHS = frozenset({
    "experiments/lm_core/command_center/work_objects.py",
    "experiments/lm_core/tests/test_work_authority_successor.py",
    AUTHORITY_SUCCESSOR_SCHEMA_RELATIVE.as_posix(),
})
PUBLISHER_AUTHORITY_DESTINATION_PATHS = frozenset({
    *PUBLISHER_DONOR_POSTIMAGES,
    *PUBLISHER_AUTHORITY_DYNAMIC_PATHS,
})
MESSAGE_MAX_BYTES = 65_536
MESSAGE_BODY_MAX_BYTES = 32_768
MESSAGE_MAX_ATTACHMENTS = 8
MESSAGE_MAX_ATTACHMENT_BYTES = 1_048_576
SECRET_PATTERNS = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    re.compile(r"\bgh[oprsu]_[A-Za-z0-9]{32,255}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
)
SECRET_SCANNER_ID = "living-mind-high-confidence-v1"


class WorkObjectError(ValueError):
    """A malformed or inadmissible v2 object or operation."""


class ForensicRequired(WorkObjectError):
    """The affected closure is ambiguous and must not launch work."""


_GIT_VALIDATION_SNAPSHOT: contextvars.ContextVar[dict[str, Any] | None] = (
    contextvars.ContextVar("living_mind_git_validation_snapshot", default=None)
)


def _clean_git_environment() -> dict[str, str]:
    """Remove ambient repository/config redirects from control-plane Git reads."""

    environment = dict(os.environ)
    unsafe_environment = {
        "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR",
        "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM", "GIT_CONFIG_PARAMETERS",
        "GIT_CONFIG_SYSTEM", "GIT_DIR", "GIT_INDEX_FILE", "GIT_NAMESPACE",
        "GIT_NO_REPLACE_OBJECTS", "GIT_OBJECT_DIRECTORY", "GIT_OPTIONAL_LOCKS",
        "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE", "GIT_WORK_TREE",
    }
    for name in tuple(environment):
        if (
            name in unsafe_environment
            or name == "GIT_CONFIG_COUNT"
            or name.startswith("GIT_CONFIG_KEY_")
            or name.startswith("GIT_CONFIG_VALUE_")
        ):
            environment.pop(name, None)
    environment.update({
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_OPTIONAL_LOCKS": "0",
    })
    return environment


def _git_repository_layout(root: Path) -> dict[str, str]:
    """Resolve non-authoritative repository paths needed by a frozen Git view."""

    result = subprocess.run(
        [
            "git", "rev-parse", "--path-format=absolute", "--git-path", "HEAD",
            "--git-path", "objects", "--git-path", "index", "--show-object-format",
        ],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
        env=_clean_git_environment(),
    )
    fields = result.stdout.splitlines()
    if result.returncode != 0 or len(fields) != 4 or fields[3] not in {"sha1", "sha256"}:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ForensicRequired(f"cannot locate Git validation repository: {detail}")
    head = Path(fields[0])
    objects = Path(fields[1])
    index = Path(fields[2])
    if not head.is_absolute() or not objects.is_absolute() or not index.is_absolute():
        raise ForensicRequired("Git validation repository paths are not absolute")
    return {
        "head": str(head),
        "objects": str(objects),
        "index": str(index),
        "object_format": fields[3],
    }


def _safe_git_ref_name(value: str) -> bool:
    path = PurePosixPath(value)
    return (
        value.startswith("refs/")
        and not path.is_absolute()
        and "." not in path.parts
        and ".." not in path.parts
        and all(character not in value for character in ("\0", "\n", "\r"))
    )


def _git_file_lease(path: Path, *, max_bytes: int | None) -> tuple[Any, ...]:
    """Capture mutation-sensitive identity for one Git authority file."""

    flags = os.O_RDONLY | getattr(os, "O_CLOEXEC", 0) | getattr(os, "O_NOFOLLOW", 0)
    try:
        handle = os.open(path, flags)
    except FileNotFoundError:
        return ("absent",)
    except OSError as exc:
        raise ForensicRequired(f"cannot bind Git authority file {path}: {exc}") from exc
    try:
        info = os.fstat(handle)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ForensicRequired(f"Git authority file is not singly linked: {path}")
        raw: bytes | None = None
        if max_bytes is not None:
            if info.st_size > max_bytes:
                raise ForensicRequired(f"Git authority file is too large: {path}")
            chunks: list[bytes] = []
            while True:
                chunk = os.read(handle, max_bytes + 1)
                if not chunk:
                    break
                chunks.append(chunk)
                if sum(len(value) for value in chunks) > max_bytes:
                    raise ForensicRequired(f"Git authority file is too large: {path}")
            raw = b"".join(chunks)
        return (
            "file",
            info.st_dev,
            info.st_ino,
            info.st_mode,
            info.st_nlink,
            info.st_size,
            info.st_mtime_ns,
            info.st_ctime_ns,
            raw,
        )
    finally:
        os.close(handle)


def _git_ref_storage_paths(root: Path, head_path: Path, name: str) -> tuple[Path, Path]:
    """Resolve the loose-ref and reflog paths for one exact safe ref."""

    if not _safe_git_ref_name(name):
        raise ForensicRequired("Git validation ref name is malformed")
    result = subprocess.run(
        [
            "git", "rev-parse", "--path-format=absolute",
            "--git-path", name, "--git-path", f"logs/{name}",
        ],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
        env={
            **_clean_git_environment(),
            "GIT_DIR": str(head_path.parent),
        },
    )
    fields = result.stdout.splitlines()
    if result.returncode != 0 or len(fields) != 2:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ForensicRequired(f"cannot locate relevant Git ref storage: {detail}")
    paths = tuple(Path(value) for value in fields)
    if any(not path.is_absolute() for path in paths):
        raise ForensicRequired("relevant Git ref storage path is not absolute")
    return paths[0], paths[1]


def _git_ref_storage_lease(root: Path, head_path: Path, name: str) -> tuple[Any, ...]:
    ref_path, log_path = _git_ref_storage_paths(root, head_path, name)
    return (
        str(ref_path),
        _git_file_lease(ref_path, max_bytes=4096),
        str(log_path),
        _git_file_lease(log_path, max_bytes=None),
    )


def _git_head_file_lease(head_path: Path) -> tuple[Any, ...]:
    lease = _git_file_lease(head_path, max_bytes=4096)
    if lease[0] != "file" or not lease[-1]:
        raise ForensicRequired("Git HEAD identity is empty")
    return lease


def _git_head_raw(lease: tuple[Any, ...]) -> bytes:
    raw = lease[-1]
    if not isinstance(raw, bytes) or not raw:
        raise ForensicRequired("Git HEAD identity is malformed")
    return raw


def _git_head_symbolic(raw: bytes) -> str | None:
    stripped = raw.strip()
    if not stripped.startswith(b"ref: "):
        return None
    try:
        symbolic = stripped[5:].decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ForensicRequired("symbolic Git HEAD is not UTF-8") from exc
    if not _safe_git_ref_name(symbolic):
        raise ForensicRequired("symbolic Git HEAD target is malformed")
    return symbolic


def _git_ref_snapshot_once(root: Path, head_path: Path) -> dict[str, Any]:
    """Capture a frozen namespace while holding HEAD's authority ref stable."""

    head_lease_before = _git_head_file_lease(head_path)
    head_before = _git_head_raw(head_lease_before)
    head_symbolic = _git_head_symbolic(head_before)
    head_ref_before = (
        _git_ref_storage_lease(root, head_path, head_symbolic)
        if head_symbolic is not None
        else None
    )
    result = subprocess.run(
        [
            "git", "for-each-ref", "--sort=refname",
            "--format=%(refname)%00%(objectname)%00%(symref)",
        ],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        env={
            **_clean_git_environment(),
            "GIT_DIR": str(head_path.parent),
        },
    )
    head_lease_after = _git_head_file_lease(head_path)
    head_ref_after = (
        _git_ref_storage_lease(root, head_path, head_symbolic)
        if head_symbolic is not None
        else None
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"cannot bind Git validation refs: {detail}")
    if head_lease_before != head_lease_after or head_ref_before != head_ref_after:
        raise ForensicRequired("Git HEAD authority changed while refs were captured")
    refs: list[tuple[str, str, str | None]] = []
    by_name: dict[str, tuple[str, str | None]] = {}
    for row in result.stdout.splitlines():
        fields = row.split(b"\0")
        if len(fields) != 3:
            raise ForensicRequired("Git validation ref row is malformed")
        try:
            name = fields[0].decode("utf-8", errors="strict")
            oid = fields[1].decode("ascii", errors="strict")
            symbolic = fields[2].decode("utf-8", errors="strict") or None
        except UnicodeDecodeError as exc:
            raise ForensicRequired("Git validation ref identity is not canonical text") from exc
        if (
            not _safe_git_ref_name(name)
            or GIT_ID_RE.fullmatch(oid) is None
            or (symbolic is not None and not _safe_git_ref_name(symbolic))
            or name in by_name
        ):
            raise ForensicRequired("Git validation ref identity is malformed")
        refs.append((name, oid, symbolic))
        by_name[name] = (oid, symbolic)
    for _name, _oid, symbolic in refs:
        if symbolic is not None and symbolic not in by_name:
            raise ForensicRequired("Git symbolic ref target is absent from the captured map")
    stripped_head = head_before.strip()
    if head_symbolic is not None:
        # An absent target is a valid unborn HEAD.  Keeping the symbolic bytes
        # in the frozen view preserves Git's native empty-repository behavior.
        entry = by_name.get(head_symbolic)
        head_oid = entry[0] if entry is not None else None
    else:
        try:
            head_oid = stripped_head.decode("ascii", errors="strict")
        except UnicodeDecodeError as exc:
            raise ForensicRequired("detached Git HEAD is not ASCII") from exc
        if GIT_ID_RE.fullmatch(head_oid) is None:
            raise ForensicRequired("detached Git HEAD identity is malformed")
        head_symbolic = None
    return {
        "head_oid": head_oid,
        "head_raw": head_before,
        "head_symbolic": head_symbolic,
        "refs": tuple(refs),
        "by_name": by_name,
        "relevant_refs": {
            "HEAD": {"kind": "head", "lease": head_lease_before},
        },
    }


def _git_ref_snapshot(root: Path, head_path: Path) -> dict[str, Any]:
    """Capture one immutable namespace without leasing unrelated live refs."""

    return _git_ref_snapshot_once(root, head_path)


def _git_exact_ref_value(
    root: Path, head_path: Path, name: str
) -> tuple[str, str | None] | None:
    """Read one exact live ref without making sibling refs authoritative."""

    if not _safe_git_ref_name(name):
        raise ForensicRequired("Git validation ref name is malformed")
    result = subprocess.run(
        [
            "git", "for-each-ref", "--sort=refname",
            "--format=%(refname)%00%(objectname)%00%(symref)", name,
        ],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        env={
            **_clean_git_environment(),
            "GIT_DIR": str(head_path.parent),
        },
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"cannot bind relevant Git ref {name}: {detail}")
    exact: tuple[str, str | None] | None = None
    for row in result.stdout.splitlines():
        fields = row.split(b"\0")
        if len(fields) != 3:
            raise ForensicRequired("relevant Git ref row is malformed")
        try:
            found = fields[0].decode("utf-8", errors="strict")
            oid = fields[1].decode("ascii", errors="strict")
            symbolic = fields[2].decode("utf-8", errors="strict") or None
        except UnicodeDecodeError as exc:
            raise ForensicRequired("relevant Git ref identity is not canonical text") from exc
        if (
            not _safe_git_ref_name(found)
            or GIT_ID_RE.fullmatch(oid) is None
            or (symbolic is not None and not _safe_git_ref_name(symbolic))
        ):
            raise ForensicRequired("relevant Git ref identity is malformed")
        if found == name:
            if exact is not None:
                raise ForensicRequired("relevant Git ref appears more than once")
            exact = (oid, symbolic)
    return exact


def _capture_relevant_ref_lease(
    root: Path, head_path: Path, name: str
) -> dict[str, Any]:
    """Bind one ref only when its backend exposes an ABA mutation witness."""

    storage_before = _git_ref_storage_lease(root, head_path, name)
    value = _git_exact_ref_value(root, head_path, name)
    storage_after = _git_ref_storage_lease(root, head_path, name)
    if storage_before != storage_after:
        raise ForensicRequired(f"relevant Git ref changed while it was bound: {name}")
    if storage_before[1][0] != "file" and storage_before[3][0] != "file":
        raise ForensicRequired(
            f"relevant Git ref has no backend-stable ABA witness: {name}"
        )
    return {"kind": "ref", "value": value, "storage": storage_before}


def _captured_ref_aliases(refs: Mapping[str, Any]) -> dict[str, tuple[str, ...]]:
    aliases: defaultdict[str, set[str]] = defaultdict(set)
    for name, _oid, _symbolic in refs["refs"]:
        aliases[name].add(name)
        for prefix in ("refs/heads/", "refs/tags/", "refs/remotes/"):
            if name.startswith(prefix):
                aliases[name[len(prefix):]].add(name)
    return {
        alias: tuple(sorted(names))
        for alias, names in aliases.items()
    }


def _bind_relevant_ref(
    root: Path, state: dict[str, Any], name: str, *, seen: set[str] | None = None
) -> None:
    """Lease an explicitly consumed ref and every symbolic target it carries."""

    if seen is None:
        seen = set()
    if name in seen:
        raise ForensicRequired("relevant Git symbolic-ref cycle")
    seen.add(name)
    frozen = state["refs"]["by_name"].get(name)
    leases = state["relevant_refs"]
    if name not in leases:
        current = _capture_relevant_ref_lease(
            root, Path(state["layout"]["head"]), name
        )
        if current["value"] != frozen:
            raise ForensicRequired(
                f"relevant Git ref changed before its frozen query: {name}"
            )
        leases[name] = current
    if frozen is not None and frozen[1] is not None:
        _bind_relevant_ref(root, state, frozen[1], seen=seen)
    seen.remove(name)


def _git_revision_atoms(
    argv: Sequence[str], input_value: bytes | str | None
) -> set[str]:
    """Extract explicit ref-like revision atoms from internal Git queries."""

    values: list[str] = []
    for argument in argv[2:]:
        if argument == "--":
            break
        if not argument.startswith("-"):
            values.append(argument)
    if input_value is not None:
        if isinstance(input_value, bytes):
            try:
                input_text = input_value.decode("utf-8", errors="strict")
            except UnicodeDecodeError as exc:
                raise ForensicRequired("Git authority query input is not UTF-8") from exc
        else:
            input_text = input_value
        values.extend(input_text.splitlines())

    atoms: set[str] = set()
    for value in values:
        for part in re.split(r"\.{2,3}", value):
            part = part.lstrip("^")
            if not part:
                continue
            cut = len(part)
            for marker in ("@{", "^", "~", ":"):
                position = part.find(marker)
                if position >= 0:
                    cut = min(cut, position)
            atom = part[:cut]
            if atom:
                atoms.add(atom)
    return atoms


def _record_git_query_refs(
    snapshot: dict[str, Any],
    root_key: str,
    argv: Sequence[str],
    input_value: bytes | str | None,
) -> None:
    """Lease only explicit names that an authority query actually consumes."""

    state = snapshot["roots"][root_key]
    root = Path(root_key)
    for atom in _git_revision_atoms(argv, input_value):
        if atom in {"HEAD", "@"}:
            symbolic = state["refs"]["head_symbolic"]
            if symbolic is not None:
                _bind_relevant_ref(root, state, symbolic)
            continue
        names = state["ref_aliases"].get(atom, ())
        if not names and atom.startswith("refs/"):
            if not _safe_git_ref_name(atom):
                raise ForensicRequired("Git authority query contains a malformed ref")
            names = (atom,)
        for name in names:
            _bind_relevant_ref(root, state, name)


def _validate_relevant_git_refs(root: Path, state: dict[str, Any]) -> None:
    """Reject endpoint drift and ABA only for refs carrying queried authority."""

    head_path = Path(state["layout"]["head"])
    for name, expected in tuple(state["relevant_refs"].items()):
        if name == "HEAD":
            current = {"kind": "head", "lease": _git_head_file_lease(head_path)}
        else:
            current = _capture_relevant_ref_lease(root, head_path, name)
        if current != expected:
            raise ForensicRequired(
                f"Git relevant refs changed during validation snapshot: {name}"
            )


def _create_git_validation_view(
    root: Path, layout: Mapping[str, str], refs: Mapping[str, Any]
) -> tuple[str, dict[str, str]]:
    """Materialize immutable captured names over the repository's object store."""

    view = Path(tempfile.mkdtemp(prefix="living-mind-git-view-"))
    try:
        (view / "objects").mkdir()
        (view / "refs").mkdir()
        config = "[core]\n\trepositoryformatversion = 0\n\tbare = false\n"
        if layout["object_format"] == "sha256":
            config = (
                "[core]\n\trepositoryformatversion = 1\n\tbare = false\n"
                "[extensions]\n\tobjectformat = sha256\n"
            )
        (view / "config").write_text(config, encoding="utf-8")
        (view / "HEAD").write_bytes(bytes(refs["head_raw"]))
        packed = [b"# pack-refs with: sorted\n"]
        for name, oid, symbolic in refs["refs"]:
            if symbolic is None:
                packed.append(f"{oid} {name}\n".encode("utf-8"))
                continue
            target = view / PurePosixPath(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"ref: {symbolic}\n", encoding="utf-8")
        (view / "packed-refs").write_bytes(b"".join(packed))
    except BaseException:
        shutil.rmtree(view, ignore_errors=True)
        raise
    environment = _clean_git_environment()
    environment.update({
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_DIR": str(view),
        "GIT_INDEX_FILE": layout["index"],
        "GIT_OBJECT_DIRECTORY": layout["objects"],
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_WORK_TREE": str(root),
    })
    return str(view), environment


def _capture_unbound_git_root(root: Path) -> tuple[str, dict[str, Any]] | None:
    """Hold an absent ``.git`` marker as an operation-terminal sentinel."""

    root_key = str(root.resolve(strict=True))
    flags = os.O_RDONLY | os.O_DIRECTORY | getattr(os, "O_CLOEXEC", 0)
    flags |= getattr(os, "O_NOFOLLOW", 0)
    try:
        directory_fd = os.open(root_key, flags)
    except OSError as exc:
        raise ForensicRequired(f"cannot bind unbound Git root: {exc}") from exc
    try:
        before = os.fstat(directory_fd)
        if not stat.S_ISDIR(before.st_mode):
            raise ForensicRequired("unbound Git root is not a directory")
        try:
            os.stat(".git", dir_fd=directory_fd, follow_symlinks=False)
        except FileNotFoundError:
            pass
        except OSError as exc:
            raise ForensicRequired(f"cannot inspect Git repository marker: {exc}") from exc
        else:
            os.close(directory_fd)
            return None
        return root_key, {
            "directory_fd": directory_fd,
            "directory_identity": (
                before.st_dev, before.st_ino, before.st_mode, before.st_nlink,
                before.st_mtime_ns, before.st_ctime_ns,
            ),
        }
    except BaseException:
        os.close(directory_fd)
        raise


def _validate_unbound_git_roots(snapshot: dict[str, Any]) -> None:
    """Require every sentinel marker and containing directory to stay unchanged."""

    for state in snapshot["unbound_roots"].values():
        directory_fd = state["directory_fd"]
        try:
            os.stat(".git", dir_fd=directory_fd, follow_symlinks=False)
        except FileNotFoundError:
            pass
        except OSError as exc:
            raise ForensicRequired(f"cannot recheck Git repository marker: {exc}") from exc
        else:
            raise ForensicRequired(
                "Git repository marker changed during terminally unbound validation snapshot"
            )
        after = os.fstat(directory_fd)
        identity = (
            after.st_dev, after.st_ino, after.st_mode, after.st_nlink,
            after.st_mtime_ns, after.st_ctime_ns,
        )
        if identity != state["directory_identity"]:
            raise ForensicRequired(
                "Git repository marker changed during terminally unbound validation snapshot"
            )


def _remember_git_root(snapshot: dict[str, Any], root: Path) -> str:
    root_key = str(root.resolve(strict=True))
    if snapshot["unbound_roots"]:
        raise ForensicRequired(
            "Git authority query attempted under a terminally unbound validation snapshot"
        )
    roots = snapshot["roots"]
    if root_key not in roots:
        layout = _git_repository_layout(Path(root_key))
        refs = _git_ref_snapshot(Path(root_key), Path(layout["head"]))
        if _git_repository_layout(Path(root_key)) != layout:
            raise ForensicRequired(
                "Git repository identity changed while validation view was captured"
            )
        view, environment = _create_git_validation_view(
            Path(root_key), layout, refs
        )
        roots[root_key] = {
            "environment": environment,
            "layout": layout,
            "refs": refs,
            "ref_aliases": _captured_ref_aliases(refs),
            "relevant_refs": dict(refs["relevant_refs"]),
            "view": view,
        }
        try:
            if refs["head_symbolic"] is not None and refs["head_oid"] is not None:
                _bind_relevant_ref(
                    Path(root_key), roots[root_key], refs["head_symbolic"]
                )
        except BaseException:
            roots.pop(root_key, None)
            shutil.rmtree(view, ignore_errors=True)
            raise
    return root_key


def _close_git_batch_workers(snapshot: dict[str, Any], *, strict: bool) -> None:
    """Close operation-local ``cat-file`` readers without leaking subprocesses."""

    errors: list[str] = []
    for root_key, worker in snapshot["workers"].items():
        try:
            if worker.stdin is not None:
                worker.stdin.close()
            returncode = worker.wait(timeout=5)
            detail = (
                worker.stderr.read().decode("utf-8", errors="replace").strip()
                if worker.stderr is not None
                else ""
            )
            if returncode != 0:
                errors.append(f"{root_key}: {detail or f'exit {returncode}'}")
        except (BrokenPipeError, OSError, subprocess.SubprocessError) as exc:
            try:
                worker.kill()
                worker.wait(timeout=5)
            except (OSError, subprocess.SubprocessError):
                pass
            errors.append(f"{root_key}: {exc}")
        finally:
            for stream in (worker.stdout, worker.stderr):
                if stream is not None:
                    stream.close()
    snapshot["workers"].clear()
    if strict and errors:
        raise ForensicRequired("Git object reader failed: " + "; ".join(errors))


def _close_git_validation_views(snapshot: dict[str, Any]) -> None:
    for state in snapshot["roots"].values():
        shutil.rmtree(state["view"], ignore_errors=True)


def _discard_git_validation_snapshot(snapshot: dict[str, Any]) -> None:
    """Release every operation-local view, sentinel, worker cache, and memo."""

    _close_git_validation_views(snapshot)
    for state in snapshot["unbound_roots"].values():
        try:
            os.close(state["directory_fd"])
        except OSError:
            pass
    for name in (
        "queries", "roots", "unbound_roots", "validations", "workers", "blobs",
        "commit_parents", "ancestry",
    ):
        snapshot[name].clear()


@contextlib.contextmanager
def git_validation_snapshot(root: Path) -> Iterable[None]:
    """Deduplicate Git reads inside one captured immutable authority view.

    Historical validation used to launch the same exact Git command hundreds of
    times while recursively checking activation and dependency closures.  A
    snapshot materializes a frozen namespace over the immutable object store and
    directs every authority query to that view.  HEAD and any explicit ref a
    query consumes receive mutation-sensitive leases; unrelated names remain
    available for frozen ``--all`` history but cannot abort the operation merely
    because another worker advances them.  Live S-to-T-to-S movement of a leased
    ref therefore cannot mix results or hide behind equal endpoint OIDs.  A ref
    whose backend exposes neither a loose-ref identity nor a reflog identity is
    rejected before its frozen query runs; absence is never mistaken for an ABA
    witness.  Mutable filesystem reads are never cached.  An initially absent
    repository installs an active terminal sentinel, so later marker restoration
    cannot reopen live Git.  Nested callers share the bounded state; relevant
    drift is rejected and all temporary names, sentinels, and caches are discarded
    at the boundary.
    """

    active = _GIT_VALIDATION_SNAPSHOT.get()
    if active is not None:
        _remember_git_root(active, root)
        yield
        return
    snapshot: dict[str, Any] = {
        "queries": {},
        "roots": {},
        "unbound_roots": {},
        "validations": {},
        "workers": {},
        "blobs": {},
        "commit_parents": {},
        "ancestry": {},
    }
    try:
        _remember_git_root(snapshot, root)
    except ForensicRequired:
        sentinel = _capture_unbound_git_root(root)
        if sentinel is None:
            raise
        root_key, state = sentinel
        snapshot["unbound_roots"][root_key] = state
    token = _GIT_VALIDATION_SNAPSHOT.set(snapshot)
    try:
        yield
    except BaseException:
        _close_git_batch_workers(snapshot, strict=False)
        raise
    else:
        _close_git_batch_workers(snapshot, strict=True)
        for root_key, state in snapshot["roots"].items():
            if _git_repository_layout(Path(root_key)) != state["layout"]:
                raise ForensicRequired(
                    "Git refs changed during validation snapshot (repository identity drift)"
                )
            _validate_relevant_git_refs(Path(root_key), state)
        _validate_unbound_git_roots(snapshot)
    finally:
        _discard_git_validation_snapshot(snapshot)
        _GIT_VALIDATION_SNAPSHOT.reset(token)


def _run_git_query(
    argv: Sequence[str],
    *,
    cwd: Path,
    input: bytes | str | None = None,
    stdout: int | None = subprocess.PIPE,
    stderr: int | None = subprocess.PIPE,
    text: bool = False,
    check: bool = False,
) -> subprocess.CompletedProcess[Any]:
    """Run or reuse one exact Git query in the active validation snapshot."""

    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    cache_key: tuple[Any, ...] | None = None
    environment: Mapping[str, str] | None = None
    if snapshot is not None:
        root_key = _remember_git_root(snapshot, cwd)
        _record_git_query_refs(snapshot, root_key, argv, input)
        environment = snapshot["roots"][root_key]["environment"]
        cache_key = (
            root_key,
            tuple(argv),
            input,
            stdout,
            stderr,
            text,
            check,
        )
        cached = snapshot["queries"].get(cache_key)
        if cached is not None:
            return cached
    result = subprocess.run(
        list(argv),
        cwd=cwd,
        input=input,
        stdout=stdout,
        stderr=stderr,
        text=text,
        check=check,
        env=environment,
    )
    if cache_key is not None:
        snapshot["queries"][cache_key] = result
    return result


def _git_blob_bytes(root: Path, expression: str) -> bytes | None:
    """Read one blob, sharing a persistent Git object reader per snapshot/root."""

    if any(character in expression for character in ("\0", "\n", "\r")):
        raise ForensicRequired("Git object expression contains a control character")
    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    if snapshot is None:
        result = _run_git_query(
            ["git", "show", expression],
            cwd=root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        return result.stdout if result.returncode == 0 else None
    root_key = _remember_git_root(snapshot, root)
    _record_git_query_refs(
        snapshot, root_key, ("git", "cat-file", "--batch"), expression + "\n"
    )

    cache_key = (root_key, expression)
    if cache_key in snapshot["blobs"]:
        return snapshot["blobs"][cache_key]
    worker = snapshot["workers"].get(root_key)
    if worker is None:
        worker = subprocess.Popen(
            ["git", "cat-file", "--batch"],
            cwd=Path(root_key),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=snapshot["roots"][root_key]["environment"],
        )
        snapshot["workers"][root_key] = worker
    if worker.stdin is None or worker.stdout is None:
        raise ForensicRequired("Git object reader has no pipe")
    try:
        worker.stdin.write(expression.encode("utf-8") + b"\n")
        worker.stdin.flush()
        header = worker.stdout.readline()
    except (BrokenPipeError, OSError) as exc:
        raise ForensicRequired(f"Git object reader failed: {exc}") from exc
    if header.endswith(b" missing\n"):
        value: bytes | None = None
    else:
        fields = header.rstrip(b"\n").split()
        if (
            len(fields) != 3
            or GIT_ID_RE.fullmatch(fields[0].decode("ascii", errors="ignore")) is None
            or fields[1] != b"blob"
            or not fields[2].isdigit()
        ):
            raise ForensicRequired("Git object reader returned a malformed header")
        size = int(fields[2])
        value = worker.stdout.read(size)
        terminator = worker.stdout.read(1)
        if len(value) != size or terminator != b"\n":
            raise ForensicRequired("Git object reader returned a truncated blob")
    snapshot["blobs"][cache_key] = value
    return value


def _git_snapshot_operation(function: Any) -> Any:
    """Give direct library callers the same bounded query snapshot as the CLI."""

    @functools.wraps(function)
    def wrapped(root: Path, *args: Any, **kwargs: Any) -> Any:
        with git_validation_snapshot(root):
            return function(root, *args, **kwargs)

    return wrapped


def _validation_memo_key(
    root: Path, namespace: str, records: Sequence[Mapping[str, Any]]
) -> tuple[Any, ...] | None:
    """Bind a semantic-validation memo to exact canonical record bytes."""

    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    if snapshot is None:
        return None
    root_key = _remember_git_root(snapshot, root)
    record_digests = tuple(
        sha256_bytes(stable_json_bytes(dict(record))) for record in records
    )
    return root_key, namespace, record_digests


def stable_json(value: Any) -> str:
    """Return the exact Foundation stable-JSON representation."""

    try:
        return json.dumps(
            value,
            indent=2,
            sort_keys=True,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n"
    except (TypeError, ValueError) as exc:
        raise WorkObjectError(f"value is not finite JSON: {exc}") from exc


def stable_json_bytes(value: Any) -> bytes:
    return stable_json(value).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _reject_constant(value: str) -> None:
    raise WorkObjectError(f"non-finite JSON value is forbidden: {value}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise WorkObjectError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


def parse_json_bytes(raw: bytes, *, require_stable: bool = True) -> Any:
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise WorkObjectError("JSON is not strict UTF-8") from exc
    try:
        value = json.loads(
            text,
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (json.JSONDecodeError, TypeError) as exc:
        raise WorkObjectError(f"invalid JSON: {exc}") from exc
    if require_stable and stable_json_bytes(value) != raw:
        raise WorkObjectError("bytes are not exact Foundation stable_json")
    return value


def read_stable_json(path: Path) -> Any:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise WorkObjectError(f"cannot read {path}: {exc}") from exc
    return parse_json_bytes(raw)


def object_sha256(record: Mapping[str, Any]) -> str:
    preimage = dict(record)
    preimage.pop("object_sha256", None)
    return sha256_bytes(stable_json_bytes(preimage))


def seal_object(record: Mapping[str, Any]) -> dict[str, Any]:
    sealed = dict(record)
    sealed["object_sha256"] = object_sha256(sealed)
    return sealed


def payload_sha256(payload: Mapping[str, Any]) -> str:
    return sha256_bytes(stable_json_bytes(dict(payload)))


def _schema_type_matches(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    raise WorkObjectError(f"unsupported schema type {expected!r}")


def _resolve_schema_ref(root: Mapping[str, Any], reference: str) -> Mapping[str, Any]:
    if not reference.startswith("#/"):
        raise WorkObjectError(f"external schema reference is forbidden: {reference!r}")
    value: Any = root
    for encoded in reference[2:].split("/"):
        key = encoded.replace("~1", "/").replace("~0", "~")
        if not isinstance(value, Mapping) or key not in value:
            raise WorkObjectError(f"unresolved schema reference: {reference!r}")
        value = value[key]
    if not isinstance(value, Mapping):
        raise WorkObjectError(f"schema reference is not an object: {reference!r}")
    return value


def schema_errors(
    value: Any,
    schema: Mapping[str, Any],
    label: str = "$",
    _root: Mapping[str, Any] | None = None,
) -> list[str]:
    """Validate the closed schema subset used by the v2 records.

    Keeping this validator in the authority kernel avoids a third-party runtime
    dependency.  Unknown schema keywords fail closed instead of being silently
    ignored when they could change validation semantics.
    """

    errors: list[str] = []
    root = schema if _root is None else _root
    supported = {
        "$schema", "$id", "title", "description", "type", "const", "enum",
        "pattern", "minLength", "maxLength", "minimum", "maximum", "required",
        "properties", "additionalProperties", "items", "minItems", "maxItems",
        "uniqueItems", "minProperties", "maxProperties", "$defs", "$ref", "allOf",
        "oneOf", "anyOf", "if", "then", "else", "contains", "format",
    }
    unknown = sorted(set(schema) - supported)
    if unknown:
        return [f"{label}: unsupported schema keywords {unknown}"]
    if "$ref" in schema:
        try:
            resolved = _resolve_schema_ref(root, str(schema["$ref"]))
        except WorkObjectError as exc:
            errors.append(f"{label}: {exc}")
        else:
            errors.extend(schema_errors(value, resolved, label, root))
    for index, child in enumerate(schema.get("allOf", [])):
        if not isinstance(child, Mapping):
            errors.append(f"{label}: allOf[{index}] is not a schema object")
        else:
            errors.extend(schema_errors(value, child, label, root))
    if "oneOf" in schema:
        choices = schema["oneOf"]
        if not isinstance(choices, list):
            errors.append(f"{label}: oneOf is not an array")
        else:
            matches = sum(
                not schema_errors(value, choice, label, root)
                for choice in choices
                if isinstance(choice, Mapping)
            )
            if matches != 1:
                errors.append(f"{label}: expected exactly one oneOf branch, found {matches}")
    if "anyOf" in schema:
        choices = schema["anyOf"]
        if not isinstance(choices, list) or not any(
            isinstance(choice, Mapping) and not schema_errors(value, choice, label, root)
            for choice in choices
        ):
            errors.append(f"{label}: no anyOf branch matched")
    if "if" in schema:
        condition = schema["if"]
        if not isinstance(condition, Mapping):
            errors.append(f"{label}: if is not a schema object")
        else:
            branch_name = "then" if not schema_errors(value, condition, label, root) else "else"
            branch = schema.get(branch_name)
            if branch is not None:
                if not isinstance(branch, Mapping):
                    errors.append(f"{label}: {branch_name} is not a schema object")
                else:
                    errors.extend(schema_errors(value, branch, label, root))
    expected = schema.get("type")
    if expected is not None:
        choices = expected if isinstance(expected, list) else [expected]
        if not all(isinstance(choice, str) for choice in choices):
            return [f"{label}: invalid schema type declaration"]
        if not any(_schema_type_matches(value, choice) for choice in choices):
            return [f"{label}: expected {'|'.join(choices)}"]
    if "const" in schema and value != schema["const"]:
        errors.append(f"{label}: expected constant {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{label}: value {value!r} is not in enum")
    if isinstance(value, str):
        if "pattern" in schema and re.fullmatch(str(schema["pattern"]), value) is None:
            errors.append(f"{label}: string does not match {schema['pattern']!r}")
        if len(value) < int(schema.get("minLength", 0)):
            errors.append(f"{label}: string is too short")
        if "maxLength" in schema and len(value) > int(schema["maxLength"]):
            errors.append(f"{label}: string is too long")
        if schema.get("format") == "date-time":
            try:
                parse_time(value)
            except WorkObjectError:
                errors.append(f"{label}: string is not an RFC3339 date-time")
        elif "format" in schema:
            errors.append(f"{label}: unsupported string format {schema['format']!r}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{label}: number is below minimum")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{label}: number is above maximum")
    if isinstance(value, list):
        if len(value) < int(schema.get("minItems", 0)):
            errors.append(f"{label}: array has too few items")
        if "maxItems" in schema and len(value) > int(schema["maxItems"]):
            errors.append(f"{label}: array has too many items")
        if schema.get("uniqueItems"):
            encoded = [stable_json_bytes(item) for item in value]
            if len(encoded) != len(set(encoded)):
                errors.append(f"{label}: array items are not unique")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(value):
                errors.extend(schema_errors(item, item_schema, f"{label}[{index}]", root))
        if "contains" in schema:
            contains = schema["contains"]
            if not isinstance(contains, Mapping) or not any(
                not schema_errors(item, contains, f"{label}[{index}]", root)
                for index, item in enumerate(value)
            ):
                errors.append(f"{label}: array has no item matching contains")
    if isinstance(value, dict):
        required = schema.get("required", [])
        for key in required:
            if key not in value:
                errors.append(f"{label}: missing required property {key!r}")
        properties = schema.get("properties", {})
        if not isinstance(properties, dict):
            errors.append(f"{label}: schema properties is not an object")
            properties = {}
        if schema.get("additionalProperties") is False:
            for key in sorted(set(value) - set(properties)):
                errors.append(f"{label}: unexpected property {key!r}")
        elif "additionalProperties" in schema and schema["additionalProperties"] is not False:
            errors.append(f"{label}: authority schemas must close additionalProperties")
        if len(value) < int(schema.get("minProperties", 0)):
            errors.append(f"{label}: object has too few properties")
        if "maxProperties" in schema and len(value) > int(schema["maxProperties"]):
            errors.append(f"{label}: object has too many properties")
        for key, item in value.items():
            child = properties.get(key)
            if isinstance(child, dict):
                errors.extend(schema_errors(item, child, f"{label}.{key}", root))
    return errors


def schema_path(root: Path, object_type: str) -> Path:
    try:
        relative = SCHEMA_RELATIVES[object_type]
    except KeyError as exc:
        raise WorkObjectError(f"unknown v2 object type {object_type!r}") from exc
    return root / relative


def load_schema(root: Path, object_type: str) -> dict[str, Any]:
    relative = SCHEMA_RELATIVES.get(object_type)
    if relative is None:
        raise WorkObjectError(f"unknown v2 object type {object_type!r}")
    value = read_stable_json_no_follow(root, relative)
    if not isinstance(value, dict):
        raise WorkObjectError(f"schema for {object_type} is not an object")
    return value


def validate_record(root: Path, record: Any) -> dict[str, Any]:
    if not isinstance(record, dict):
        raise WorkObjectError("work object is not a JSON object")
    object_type = record.get("object_type")
    if object_type not in OBJECT_TYPES:
        raise WorkObjectError(f"unknown v2 object_type {object_type!r}")
    errors = schema_errors(record, load_schema(root, object_type))
    if errors:
        raise WorkObjectError("; ".join(errors))
    if record.get("schema_version") != SCHEMA_VERSION:
        raise WorkObjectError("work object schema_version is not 2")
    if WORK_ID_RE.fullmatch(str(record.get("work_id", ""))) is None:
        raise WorkObjectError("invalid v2 work_id")
    actual = object_sha256(record)
    if record.get("object_sha256") != actual:
        raise WorkObjectError(
            f"object_sha256 mismatch: expected {actual}, found {record.get('object_sha256')!r}"
        )
    return dict(record)


def object_relative_path(record: Mapping[str, Any]) -> PurePosixPath:
    object_type = str(record.get("object_type", ""))
    work_id = str(record.get("work_id", ""))
    digest = str(record.get("object_sha256", ""))
    if object_type not in OBJECT_TYPES:
        raise WorkObjectError(f"unknown v2 object_type {object_type!r}")
    if WORK_ID_RE.fullmatch(work_id) is None or SHA256_RE.fullmatch(digest) is None:
        raise WorkObjectError("cannot derive path from malformed work_id/object_sha256")
    return OBJECT_ROOT_RELATIVE / work_id / object_type / f"{digest}.json"


def activation_path(root: Path) -> Path:
    return root / ACTIVATION_RELATIVE


def _path_introductions(root: Path, relative: str) -> list[str]:
    return [
        line
        for line in _git(
            root,
            "log",
            "HEAD",
            "--full-history",
            "--format=%H",
            "--diff-filter=A",
            "--",
            relative,
        ).splitlines()
        if line
    ]


def _validate_blob_binding(
    root: Path,
    binding: Mapping[str, Any],
    *,
    expected_path: str,
    revision: str,
    require_current: bool = True,
) -> None:
    relative = binding.get("path")
    if relative != expected_path:
        raise ForensicRequired(f"activation blob binding path differs from {expected_path}")
    if _git(root, "rev-parse", f"{revision}:{relative}") != binding.get("git_blob"):
        raise ForensicRequired(f"activation-bound Git blob drifted: {relative}")
    parent_raw = _git_show_bytes(root, revision, str(relative))
    if (
        len(parent_raw) != binding.get("bytes")
        or sha256_bytes(parent_raw) != binding.get("sha256")
    ):
        raise ForensicRequired(f"activation-bound parent bytes drifted: {relative}")
    if require_current:
        path = root / str(relative)
        try:
            info = path.lstat()
            current_raw = read_bytes_no_follow(root, PurePosixPath(str(relative)))
        except (OSError, WorkObjectError) as exc:
            raise ForensicRequired(
                f"activation-bound file is unavailable: {relative}: {exc}"
            ) from exc
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ForensicRequired(f"activation-bound file is not singly linked: {relative}")
        if current_raw != parent_raw:
            raise ForensicRequired(f"activation-bound authority file drifted: {relative}")


def _validate_current_head_blob(root: Path, relative: str) -> None:
    """Require current bytes to be one regular blob exactly bound by HEAD.

    Activation certificates retain the historical code identity that enacted
    the cutover.  Evolving implementation files are then held to the current
    reviewed Git revision instead of being frozen forever at that cutover.
    """

    identity = _git_blob_identity_at(root, "HEAD", relative)
    if identity is None:
        raise ForensicRequired(f"current authority path is absent from HEAD: {relative}")
    path = root / relative
    try:
        info = path.lstat()
        raw = read_bytes_no_follow(root, PurePosixPath(relative))
    except (OSError, WorkObjectError) as exc:
        raise ForensicRequired(
            f"current authority file is unavailable: {relative}: {exc}"
        ) from exc
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ForensicRequired(f"current authority file is not singly linked: {relative}")
    if len(raw) != identity["bytes"] or sha256_bytes(raw) != identity["sha256"]:
        raise ForensicRequired(f"current authority file differs from HEAD: {relative}")


def _load_authority_successor_schema(root: Path) -> dict[str, Any]:
    value = read_stable_json_no_follow(root, AUTHORITY_SUCCESSOR_SCHEMA_RELATIVE)
    if not isinstance(value, dict):
        raise ForensicRequired("authority-successor schema is not an object")
    return value


def _head_path_history(root: Path, relative: str) -> list[str]:
    return [
        line
        for line in _git(
            root,
            "log",
            "HEAD",
            "--full-history",
            "--format=%H",
            "--",
            relative,
        ).splitlines()
        if line
    ]


def _load_authority_successor_file(root: Path) -> dict[str, Any] | None:
    directory = root / AUTHORITY_SUCCESSOR_ROOT_RELATIVE
    try:
        info = directory.lstat()
    except FileNotFoundError:
        if _head_path_history(root, AUTHORITY_SUCCESSOR_ROOT_RELATIVE.as_posix()):
            raise ForensicRequired(
                "authority-successor certificate is missing after its HEAD-ancestral introduction"
            )
        return None
    except OSError as exc:
        raise ForensicRequired(f"cannot inspect authority-successor root: {exc}") from exc
    if not stat.S_ISDIR(info.st_mode) or directory.is_symlink():
        raise ForensicRequired("authority-successor root is not a regular directory")
    try:
        paths = sorted(directory.iterdir())
    except OSError as exc:
        raise ForensicRequired(f"cannot enumerate authority-successor root: {exc}") from exc
    if len(paths) != 1:
        raise ForensicRequired(
            f"authority-successor root contains {len(paths)} certificates instead of one"
        )
    path = paths[0]
    try:
        info = path.lstat()
    except OSError as exc:
        raise ForensicRequired(f"cannot inspect authority-successor certificate: {exc}") from exc
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ForensicRequired(
            "authority-successor certificate is not a singly linked regular file"
        )
    value = read_stable_json_no_follow(
        root, PurePosixPath(path.relative_to(root).as_posix())
    )
    if not isinstance(value, dict):
        raise ForensicRequired("authority-successor certificate is not an object")
    digest = value.get("object_sha256")
    if SHA256_RE.fullmatch(str(digest)) is None or path.name != f"{digest}.json":
        raise ForensicRequired("authority-successor filename is not its claimed digest")
    return value


def _git_blob_identity_at(
    root: Path, revision: str, relative: str
) -> dict[str, Any] | None:
    listed = _run_git_query(
        ["git", "ls-tree", revision, "--", relative],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if listed.returncode != 0:
        detail = listed.stderr.strip() or listed.stdout.strip()
        raise ForensicRequired(
            f"cannot inspect authority-transition blob {relative}: {detail}"
        )
    if not listed.stdout.strip():
        return None
    match = re.fullmatch(
        r"([0-7]{6}) blob ([0-9a-f]{40,64})\t(.+)\n?", listed.stdout
    )
    if match is None or match.group(3) != relative:
        raise ForensicRequired(
            f"authority-transition path is not one regular blob: {relative}"
        )
    raw = _git_show_bytes(root, revision, relative)
    return {
        "mode": match.group(1),
        "git_blob": match.group(2),
        "sha256": sha256_bytes(raw),
        "bytes": len(raw),
    }


def _blob_identity(value: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "mode": value.get("mode"),
        "git_blob": value.get("git_blob"),
        "sha256": value.get("sha256"),
        "bytes": value.get("bytes"),
    }


def _validate_current_transition_blob(
    root: Path, relative: str, expected: Mapping[str, Any]
) -> None:
    if _git_blob_identity_at(root, "HEAD", relative) != _blob_identity(expected):
        raise ForensicRequired(f"authority-transition HEAD blob drifted: {relative}")
    path = root / relative
    try:
        info = path.lstat()
        raw = read_bytes_no_follow(root, PurePosixPath(relative))
    except (OSError, WorkObjectError) as exc:
        raise ForensicRequired(
            f"authority-transition current file is unavailable: {relative}: {exc}"
        ) from exc
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ForensicRequired(
            f"authority-transition current file is not singly linked: {relative}"
        )
    if len(raw) != expected.get("bytes") or sha256_bytes(raw) != expected.get("sha256"):
        raise ForensicRequired(f"authority-transition current bytes drifted: {relative}")


def _validate_no_head_deletion(root: Path, relative: str, label: str) -> None:
    deleted = _git(
        root,
        "log",
        "HEAD",
        "--full-history",
        "--format=%H",
        "--diff-filter=D",
        "--",
        relative,
    )
    if deleted:
        raise ForensicRequired(f"{label} was deleted or replaced: {relative}")


def _complete_work_binding(
    root: Path, binding: Mapping[str, Any]
) -> dict[str, Any]:
    identity_keys = {
        "work_id",
        "work_spec_sha256",
        "candidate_sha256",
        "review_sha256",
        "decision_sha256",
    }
    if not identity_keys.issubset(binding):
        raise ForensicRequired("authority-transition Work binding is incomplete")
    work_id = str(binding["work_id"])
    records = load_affected_objects(
        root, work_id, verify_git=True, require_active=False
    )
    closures = validate_dependency_closure(records, work_id)
    validate_git_causality(root, records)
    closure = closures[work_id]
    candidate = closure.get("candidate")
    decision = closure.get("decision")
    reviews = list(closure.get("reviews", []))
    actual = {
        "work_id": work_id,
        "work_spec_sha256": closure["work_spec"].get("object_sha256"),
        "candidate_sha256": None if candidate is None else candidate.get("object_sha256"),
        "review_sha256": (
            reviews[0].get("object_sha256") if len(reviews) == 1 else None
        ),
        "decision_sha256": None if decision is None else decision.get("object_sha256"),
    }
    expected = {key: binding.get(key) for key in identity_keys}
    if actual != expected:
        raise ForensicRequired("authority-transition Work binding differs from active closure")
    projection = project_work(records, work_id)
    if (
        projection.get("stage") != "complete"
        or projection.get("blockers") != []
        or decision is None
        or decision.get("disposition") != "complete"
    ):
        raise ForensicRequired("authority-transition Work is not unblocked and complete")
    return closure


def _validate_transition_envelope(
    root: Path,
    certificate: Mapping[str, Any],
    cutover: Mapping[str, Any],
    parent: str,
) -> None:
    envelope_identity = certificate.get("cutover_envelope", {})
    envelope_path = str(envelope_identity.get("path", ""))
    candidate = cutover["candidate"]
    candidate_commit = str(candidate["candidate_commit"])
    expected_prefix = (
        "experiments/lm_core/reconciliation/work_authority_successor_staging/"
        f"{cutover['work_id']}"
    )
    if envelope_path != f"{expected_prefix}/envelope.json":
        raise ForensicRequired("authority-transition envelope path is not the fixed staging path")
    candidate_envelope = _git_blob_identity_at(root, candidate_commit, envelope_path)
    if candidate_envelope != _blob_identity(envelope_identity):
        raise ForensicRequired("authority-transition envelope differs from Candidate Git")
    if _git_blob_identity_at(root, parent, envelope_path) != candidate_envelope:
        raise ForensicRequired("authority-transition envelope is absent or changed at cutover parent")
    _validate_current_transition_blob(root, envelope_path, envelope_identity)
    _validate_no_head_deletion(root, envelope_path, "authority-transition envelope")
    raw = _git_show_bytes(root, candidate_commit, envelope_path)
    envelope = parse_json_bytes(raw)
    if not isinstance(envelope, dict):
        raise ForensicRequired("authority-transition envelope is not an object")
    exact_keys = {
        "schema_version",
        "object_type",
        "transition_id",
        "source_qualification",
        "destinations",
        "credit",
        "object_sha256",
    }
    if set(envelope) != exact_keys:
        raise ForensicRequired("authority-transition envelope has a non-closed shape")
    if (
        envelope.get("schema_version") != 1
        or envelope.get("object_type") != "work_authority_transition_envelope"
        or envelope.get("transition_id") != PUBLISHER_AUTHORITY_TRANSITION_ID
        or envelope.get("source_qualification") != PUBLISHER_SOURCE_QUALIFICATION
        or envelope.get("destinations") != certificate.get("destinations")
        or envelope.get("credit")
        != {
            "activation_only": True,
            "capability": False,
            "empirical": False,
            "scientific": False,
        }
        or envelope.get("object_sha256") != object_sha256(envelope)
    ):
        raise ForensicRequired("authority-transition envelope semantics are invalid")
    inventory = list(candidate.get("content_inventory", []))
    by_path = {str(row.get("path")): row for row in inventory}
    sources = [dict(row.get("source", {})) for row in certificate["destinations"]]
    staged_paths = [str(row.get("path", "")) for row in sources]
    receipt_paths = sorted(
        str(row.get("receipt_path", ""))
        for row in candidate.get("focused_receipts", [])
    )
    if len(receipt_paths) != len(set(receipt_paths)) or any(not path for path in receipt_paths):
        raise ForensicRequired("authority-transition focused receipt paths are invalid")
    expected_paths = sorted([envelope_path, *staged_paths, *receipt_paths])
    if candidate.get("changed_paths") != expected_paths or sorted(by_path) != expected_paths:
        raise ForensicRequired(
            "authority-transition Candidate must contain only receipts, envelope, and staged payload"
        )
    if len(by_path) != len(inventory):
        raise ForensicRequired("authority-transition Candidate inventory paths are duplicated")
    expected_candidate_identities = [dict(envelope_identity), *sources]
    for identity in expected_candidate_identities:
        relative = str(identity.get("path", ""))
        item = by_path.get(relative)
        if (
            item is None
            or item.get("change") != "added"
            or _blob_identity(item) != _blob_identity(identity)
        ):
            raise ForensicRequired(
                f"authority-transition staged identity differs from Candidate: {relative}"
            )
        if relative != envelope_path and not relative.startswith(f"{expected_prefix}/payload/"):
            raise ForensicRequired(
                f"authority-transition payload escapes fixed staging root: {relative}"
            )
        candidate_identity = _git_blob_identity_at(root, candidate_commit, relative)
        if candidate_identity != _blob_identity(identity):
            raise ForensicRequired(
                f"authority-transition staged blob differs from Candidate Git: {relative}"
            )
        if _git_blob_identity_at(root, parent, relative) != candidate_identity:
            raise ForensicRequired(
                f"authority-transition staged blob is absent or changed at parent: {relative}"
            )
        _validate_current_transition_blob(root, relative, identity)
        _validate_no_head_deletion(root, relative, "authority-transition evidence")


def validate_authority_successor(
    root: Path,
    certificate: Mapping[str, Any],
    root_activation: Mapping[str, Any],
) -> dict[str, Any]:
    value = dict(certificate)
    errors = schema_errors(value, _load_authority_successor_schema(root))
    if errors:
        raise ForensicRequired(
            "invalid authority-successor certificate: " + "; ".join(errors)
        )
    if (
        value.get("object_sha256") != object_sha256(value)
        or value.get("transition_id") != PUBLISHER_AUTHORITY_TRANSITION_ID
        or value.get("source_qualification") != PUBLISHER_SOURCE_QUALIFICATION
    ):
        raise ForensicRequired("authority-successor identity or digest is invalid")
    root_raw = stable_json_bytes(dict(root_activation))
    root_binding = value.get("root_activation", {})
    if root_binding != {
        "path": ACTIVATION_RELATIVE.as_posix(),
        "object_sha256": root_activation.get("object_sha256"),
        "sha256": sha256_bytes(root_raw),
        "bytes": len(root_raw),
    }:
        raise ForensicRequired("authority-successor does not preserve the root activation")
    relative = (
        AUTHORITY_SUCCESSOR_ROOT_RELATIVE / f"{value['object_sha256']}.json"
    ).as_posix()
    introductions = _path_introductions(root, relative)
    if len(introductions) != 1:
        raise ForensicRequired(
            f"authority-successor certificate has {len(introductions)} Git introductions"
        )
    introduction = introductions[0]
    if not _is_ancestor(root, introduction, "HEAD"):
        raise ForensicRequired("authority-successor introduction is outside HEAD ancestry")
    parent = str(value["pre_transition_commit"])
    ancestry = _git(root, "rev-list", "--parents", "-n", "1", introduction).split()
    if len(ancestry) != 2 or ancestry[1] != parent:
        raise ForensicRequired(
            "authority-successor introduction is not a sole-parent child of its bound parent"
        )
    if _git(root, "rev-parse", f"{parent}^{{tree}}") != value.get("pre_transition_tree"):
        raise ForensicRequired("authority-successor parent tree differs from its binding")
    if _git_show_bytes(root, introduction, relative) != stable_json_bytes(value):
        raise ForensicRequired("authority-successor introduction bytes differ")
    _validate_no_head_deletion(root, relative, "authority-successor certificate")

    source_binding = dict(value["source_qualification"])
    source_closure = _complete_work_binding(root, source_binding)
    cutover_binding = dict(value["cutover_authority"])
    cutover = _complete_work_binding(root, cutover_binding)
    source_spec = source_closure["work_spec"]
    source_decision = source_closure["decision"]
    cutover_spec = cutover["work_spec"]
    cutover_candidate = cutover["candidate"]
    cutover_review = cutover["reviews"][0]
    cutover_decision = cutover["decision"]
    expected_dependency = {
        "work_id": source_binding["work_id"],
        "work_spec_sha256": source_binding["work_spec_sha256"],
        "decision_sha256": source_binding["decision_sha256"],
    }
    if (
        source_spec.get("gate") != "engineering"
        or cutover_spec.get("gate") != "engineering"
        or cutover_spec.get("dependencies") != [expected_dependency]
        or cutover_spec.get("controls", {}).get("required_review_kinds")
        != ["software"]
        or cutover_review.get("review_kind") != "software"
        or cutover_review.get("verdict") != "PASS"
        or cutover_review.get("target_sha256")
        != cutover_candidate.get("object_sha256")
    ):
        raise ForensicRequired(
            "authority-successor lacks the exact qualification dependency and software gate"
        )
    claims = list(cutover_spec.get("claim_ceiling", []))
    if (
        len(claims) != 1
        or claims[0].get("claim_id") != PUBLISHER_AUTHORITY_CLAIM_ID
        or claims[0].get("max_rung") != 0
        or any(
            effect.get("claim_id") != PUBLISHER_AUTHORITY_CLAIM_ID
            for effect in cutover_decision.get("credit_effects", [])
        )
    ):
        raise ForensicRequired("authority-successor exceeds its rung-0 activation claim")
    for record in (source_decision, cutover_decision):
        object_path = object_relative_path(record).as_posix()
        if _git_show_bytes(root, parent, object_path) != stable_json_bytes(record):
            raise ForensicRequired(
                "authority-successor Decision was not immutable before the transition"
            )
    _require_ancestor(
        root,
        str(cutover_candidate["candidate_commit"]),
        parent,
        "authority-transition Candidate to cutover parent",
    )
    _validate_transition_envelope(root, value, cutover, parent)

    destinations = list(value.get("destinations", []))
    destination_paths = [str(row.get("path", "")) for row in destinations]
    if (
        destination_paths != sorted(PUBLISHER_AUTHORITY_DESTINATION_PATHS)
        or len(destination_paths) != len(set(destination_paths))
    ):
        raise ForensicRequired("authority-successor destination set is not the frozen set")
    actual_diff: dict[str, str] = {}
    diff = _git(root, "diff", "--name-status", "--no-renames", parent, introduction)
    for line in diff.splitlines() if diff else []:
        try:
            status_code, path = line.split("\t", 1)
        except ValueError as exc:
            raise ForensicRequired("authority-successor transition diff is malformed") from exc
        if status_code not in {"A", "M"} or path in actual_diff:
            raise ForensicRequired("authority-successor transition diff is not add/modify exact")
        actual_diff[path] = status_code
    expected_diff = {relative: "A"}
    for row in destinations:
        destination = str(row["path"])
        before = _git_blob_identity_at(root, parent, destination)
        after = _git_blob_identity_at(root, introduction, destination)
        expected_before = row.get("preimage")
        expected_after = _blob_identity(row["postimage"])
        if before != expected_before or after != expected_after:
            raise ForensicRequired(
                f"authority-successor pre/postimage differs: {destination}"
            )
        expected_change = "A" if before is None else "M"
        if row.get("change") != ("added" if before is None else "modified"):
            raise ForensicRequired(
                f"authority-successor change label differs: {destination}"
            )
        expected_diff[destination] = expected_change
        _validate_current_head_blob(root, destination)
        source_raw = _git_show_bytes(
            root, str(cutover_candidate["candidate_commit"]), str(row["source"]["path"])
        )
        destination_raw = _git_show_bytes(root, introduction, destination)
        if source_raw != destination_raw:
            raise ForensicRequired(
                f"authority-successor destination differs from reviewed source: {destination}"
            )
    if actual_diff != expected_diff:
        raise ForensicRequired("authority-successor transition diff has extra or missing paths")
    return value


def validate_activation(root: Path, certificate: Mapping[str, Any]) -> dict[str, Any]:
    successor = _load_authority_successor_file(root)
    value = dict(certificate)
    errors = schema_errors(value, load_schema(root, "work_activation"))
    if errors:
        raise ForensicRequired("invalid activation certificate: " + "; ".join(errors))
    if (
        value.get("state") != "active"
        or value.get("object_type") != "work_activation"
        or value.get("object_sha256") != object_sha256(value)
    ):
        raise ForensicRequired("activation certificate state/type/digest is invalid")
    parent = value.get("pre_activation_head")
    parent_tree = value.get("pre_activation_tree")
    if value.get("prepublication_commit") != parent or value.get("prepublication_tree") != parent_tree:
        raise ForensicRequired("activation prepublication identity differs from last-legacy parent")
    relative = ACTIVATION_RELATIVE.as_posix()
    introductions = _path_introductions(root, relative)
    if len(introductions) != 1:
        raise ForensicRequired(
            f"activation certificate has {len(introductions)} HEAD-ancestral introductions"
        )
    introduction = introductions[0]
    if not _is_ancestor(root, introduction, "HEAD"):
        raise ForensicRequired("activation introduction is not in HEAD ancestry")
    ancestry = _git(root, "rev-list", "--parents", "-n", "1", introduction).split()
    if len(ancestry) != 2 or ancestry[1] != parent:
        raise ForensicRequired("activation introduction is not a sole-parent child of bound HEAD")
    if _git(root, "rev-parse", f"{parent}^{{tree}}") != parent_tree:
        raise ForensicRequired("activation parent tree differs from bound pre-activation tree")
    if _git(
        root,
        "log",
        "--all",
        "--full-history",
        "--format=%H",
        "--diff-filter=D",
        "--",
        relative,
    ):
        raise ForensicRequired("activation certificate was deleted or reintroduced")
    raw = stable_json_bytes(value)
    shown = _git_blob_bytes(root, f"{introduction}:{relative}")
    if shown != raw:
        raise ForensicRequired("activation introduction bytes differ from working certificate")
    bindings = value.get("bindings", {})
    if not isinstance(bindings, Mapping):
        raise ForensicRequired("activation bindings are absent")
    exact_bindings = {
        "authority_module": "experiments/lm_core/command_center/work_objects.py",
        "command_router": "foundationctl",
        "scheduler_module": "experiments/lm_core/command_center/work_slots.py",
        "cutover_descriptor": CUTOVER_RELATIVE.as_posix(),
        "packet": "program/packets/LM-CORE-RIG.json",
        "policy": "program/policy.json",
        "registry": "program/living_mind/work_registry.json",
    }
    evolving_code_bindings = {
        "authority_module", "command_router", "scheduler_module"
    }
    for name, expected_path in exact_bindings.items():
        binding = bindings.get(name)
        if not isinstance(binding, Mapping):
            raise ForensicRequired(f"activation binding {name} is absent")
        _validate_blob_binding(
            root,
            binding,
            expected_path=expected_path,
            revision=str(parent),
            require_current=(
                name not in {"packet", "policy", "registry"}
                and name not in evolving_code_bindings
            ),
        )
        if name in evolving_code_bindings:
            _validate_current_head_blob(root, expected_path)
    descriptor = read_stable_json_no_follow(root, CUTOVER_RELATIVE)
    if (
        not isinstance(descriptor, dict)
        or schema_errors(descriptor, load_schema(root, "work_cutover"))
        or descriptor.get("state") != "inactive"
        or descriptor.get("object_sha256") != object_sha256(descriptor)
    ):
        raise ForensicRequired("activation-bound cutover descriptor is invalid")
    schemas = bindings.get("schemas")
    if not isinstance(schemas, Mapping):
        raise ForensicRequired("activation schema bindings are absent")
    for name in sorted(SCHEMA_RELATIVES):
        if name == "work_activation":
            key = name
        elif name == "work_cutover" or name in OBJECT_TYPES:
            key = name
        else:  # pragma: no cover - constant-map guard
            continue
        binding = schemas.get(key)
        if not isinstance(binding, Mapping):
            raise ForensicRequired(f"activation schema binding {key} is absent")
        _validate_blob_binding(
            root,
            binding,
            expected_path=SCHEMA_RELATIVES[key].as_posix(),
            revision=str(parent),
            require_current=not (successor is not None and key == "run_receipt"),
        )
    grandfathers = value.get("grandfathered_legacy_rows", [])
    if not isinstance(grandfathers, list):  # pragma: no cover - schema guard
        raise ForensicRequired("activation grandfather snapshot is absent")
    grandfather_ids = [str(row.get("work_id")) for row in grandfathers]
    if grandfather_ids != sorted(set(grandfather_ids)):
        raise ForensicRequired("activation grandfather snapshot is not sorted/unique")
    expected_grandfathers = legacy_grandfather_snapshot(root, str(parent))
    if grandfathers != expected_grandfathers:
        raise ForensicRequired(
            "activation grandfather snapshot is incomplete or differs from bound parent"
        )
    expected_roots = activation_roots(root, str(parent), grandfathers)
    if value.get("roots") != expected_roots:
        raise ForensicRequired("activation Merkle roots differ from bound parent tree")
    if successor is not None:
        validate_authority_successor(root, successor, value)
    return value


@_git_snapshot_operation
def load_activation(root: Path) -> dict[str, Any] | None:
    """Read and validate one exact activation-certificate snapshot."""

    path = activation_path(root)
    try:
        info = path.lstat()
    except FileNotFoundError:
        introductions = _path_introductions(root, ACTIVATION_RELATIVE.as_posix())
        if introductions:
            raise ForensicRequired(
                "activation certificate is missing after its Git introduction"
            )
        return None
    except OSError as exc:
        raise ForensicRequired(f"cannot inspect activation certificate: {exc}") from exc
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ForensicRequired("activation certificate is not a singly linked regular file")
    value = read_stable_json_no_follow(root, ACTIVATION_RELATIVE)
    if not isinstance(value, dict):
        raise ForensicRequired("activation certificate is not an object")
    return validate_activation(root, value)


def activation_available(root: Path) -> bool:
    return load_activation(root) is not None


def require_activation(root: Path) -> None:
    if not activation_available(root):
        raise WorkObjectError("Living Mind v2 is inactive; activation certificate is absent")


def _open_directory_chain(root: Path, relative: PurePosixPath, *, create: bool) -> int:
    """Open a trusted directory chain without following symlinks."""

    root = root.resolve(strict=True)
    flags = os.O_RDONLY | os.O_DIRECTORY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    current = os.open(root, flags)
    try:
        for component in relative.parts:
            if component in {"", ".", ".."}:
                raise WorkObjectError("unsafe directory component")
            try:
                child = os.open(component, flags, dir_fd=current)
            except FileNotFoundError:
                if not create:
                    raise
                os.mkdir(component, mode=0o700, dir_fd=current)
                os.fsync(current)
                child = os.open(component, flags, dir_fd=current)
            info = os.fstat(child)
            if not stat.S_ISDIR(info.st_mode):
                os.close(child)
                raise WorkObjectError(f"non-directory ancestor {component!r}")
            os.close(current)
            current = child
        result = current
        current = -1
        return result
    except OSError as exc:
        raise WorkObjectError(f"cannot open trusted object directory: {exc}") from exc
    finally:
        if current >= 0:
            os.close(current)


def _read_regular_at(directory_fd: int, name: str) -> bytes:
    flags = os.O_RDONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        handle = os.open(name, flags, dir_fd=directory_fd)
    except OSError as exc:
        raise WorkObjectError(f"cannot open destination {name!r}: {exc}") from exc
    try:
        info = os.fstat(handle)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise WorkObjectError("destination is not a singly linked regular file")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(handle, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        os.close(handle)


def read_bytes_no_follow(root: Path, relative: PurePosixPath) -> bytes:
    """Read a singly linked regular file through trusted no-follow handles."""

    if relative.is_absolute() or ".." in relative.parts or not relative.name:
        raise WorkObjectError("read path must be safe and Foundation-relative")
    directory_fd = _open_directory_chain(root, relative.parent, create=False)
    try:
        return _read_regular_at(directory_fd, relative.name)
    finally:
        os.close(directory_fd)


def read_stable_json_no_follow(root: Path, relative: PurePosixPath) -> Any:
    return parse_json_bytes(read_bytes_no_follow(root, relative))


def mutation_census_v1(root: Path) -> dict[str, Any]:
    """Return an exact file census for enforcing one-path repository mutations."""

    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if listed.returncode != 0:
        raise ForensicRequired(
            "mutation census Git inventory failed: "
            + listed.stderr.decode("utf-8", errors="replace").strip()
        )
    tree = _run_git_query(
        ["git", "ls-tree", "-rz", "HEAD"],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if tree.returncode != 0:
        raise ForensicRequired(
            "mutation census HEAD inventory failed: "
            + tree.stderr.decode("utf-8", errors="replace").strip()
        )
    committed: dict[str, str] = {}
    for entry in tree.stdout.split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        _mode, object_type, object_id = metadata.decode("ascii").split(" ")
        if object_type == "blob":
            committed[raw_path.decode("utf-8", errors="surrogateescape")] = object_id
    paths = sorted(
        {
            raw.decode("utf-8", errors="surrogateescape")
            for raw in listed.stdout.split(b"\0")
            if raw
        }
    )
    rows: list[dict[str, Any]] = []
    untracked: list[str] = []
    for path_text in paths:
        path = root / path_text
        try:
            info = path.lstat()
        except FileNotFoundError:
            kind, mode, raw = "missing", None, None
        else:
            mode = f"{stat.S_IMODE(info.st_mode):04o}"
            if stat.S_ISREG(info.st_mode):
                kind, raw = "file", path.read_bytes()
            elif stat.S_ISLNK(info.st_mode):
                kind, raw = "symlink", os.fsencode(os.readlink(path))
            else:
                kind, raw = "other", None
        blob = committed.get(path_text)
        if blob is None:
            untracked.append(path_text)
        rows.append({
            "path": path_text,
            "type": kind,
            "mode": mode,
            "git_blob": blob,
            "sha256": sha256_bytes(raw) if raw is not None else None,
            "bytes": len(raw) if raw is not None else None,
        })
    return {
        "schema": "mutation_census_v1",
        "paths": rows,
        "untracked": untracked,
    }


def enforce_publication_mutation_v1(
    before: Mapping[str, Any],
    after: Mapping[str, Any],
    expected_relative: PurePosixPath,
    *,
    idempotent: bool,
) -> dict[str, Any]:
    """Fail unless publication changes only its singular content-addressed leaf."""

    before_by_path = {row["path"]: row for row in before["paths"]}
    after_by_path = {row["path"]: row for row in after["paths"]}
    changed = sorted(
        path
        for path in set(before_by_path) | set(after_by_path)
        if before_by_path.get(path) != after_by_path.get(path)
    )
    expected = expected_relative.as_posix()
    required = [] if idempotent else [expected]
    if changed != required:
        raise ForensicRequired(
            f"mutation_census_v1 expected {required}, observed {changed}"
        )
    if not idempotent:
        row = after_by_path.get(expected)
        if (
            row is None
            or row["type"] != "file"
            or row["git_blob"] is not None
            or expected not in after["untracked"]
        ):
            raise ForensicRequired("published leaf has invalid mutation census identity")
    return {
        "schema": "mutation_census_v1",
        "before": before,
        "after": after,
        "changed_paths": changed,
    }


def publish_bytes_no_replace(root: Path, relative: PurePosixPath, raw: bytes) -> Path:
    """Publish exact bytes using a same-directory hard-link no-replace commit."""

    if relative.is_absolute() or ".." in relative.parts or len(relative.parts) < 2:
        raise WorkObjectError("publication path must be a safe Foundation-relative path")
    name = relative.name
    directory_fd = _open_directory_chain(root, relative.parent, create=True)
    temporary = f".publish-{os.getpid()}-{secrets.token_hex(16)}.tmp"
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        for entry in os.listdir(directory_fd):
            if entry.startswith(".publish-"):
                raise WorkObjectError(f"crash residue blocks publication: {entry}")
        try:
            existing = _read_regular_at(directory_fd, name)
        except WorkObjectError as exc:
            try:
                os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
            except FileNotFoundError:
                existing = None
            else:
                raise exc
        if existing is not None:
            if existing != raw:
                raise WorkObjectError("content-addressed destination exists with unequal bytes")
            return root / relative
        handle = os.open(temporary, flags, 0o600, dir_fd=directory_fd)
        try:
            written = 0
            while written < len(raw):
                count = os.write(handle, raw[written:])
                if count <= 0:
                    raise WorkObjectError("short write during publication")
                written += count
            os.fsync(handle)
        finally:
            os.close(handle)
        try:
            os.link(
                temporary,
                name,
                src_dir_fd=directory_fd,
                dst_dir_fd=directory_fd,
                follow_symlinks=False,
            )
        except FileExistsError:
            existing = _read_regular_at(directory_fd, name)
            if existing != raw:
                raise WorkObjectError("publication raced unequal destination bytes")
        os.fsync(directory_fd)
        os.unlink(temporary, dir_fd=directory_fd)
        os.fsync(directory_fd)
        temporary = ""
        published = _read_regular_at(directory_fd, name)
        if published != raw:
            raise WorkObjectError("post-publication byte verification failed")
        return root / relative
    except OSError as exc:
        raise WorkObjectError(f"atomic no-replace publication failed: {exc}") from exc
    finally:
        if temporary:
            try:
                os.unlink(temporary, dir_fd=directory_fd)
            except FileNotFoundError:
                pass
        os.close(directory_fd)


@_git_snapshot_operation
def publish_object(root: Path, record: Mapping[str, Any]) -> Path:
    require_activation(root)
    validated = validate_record(root, dict(record))
    validate_proposed_object(root, validated)
    raw = stable_json_bytes(validated)
    relative = object_relative_path(validated)
    before = mutation_census_v1(root)
    idempotent = any(row["path"] == relative.as_posix() for row in before["paths"])
    path = publish_bytes_no_replace(root, relative, raw)
    enforce_publication_mutation_v1(
        before, mutation_census_v1(root), relative, idempotent=idempotent
    )
    if path.name != f"{object_sha256(validated)}.json":
        raise WorkObjectError("published path does not match recomputed digest")
    return path


@_git_snapshot_operation
def validate_proposed_object(
    root: Path, record: Mapping[str, Any]
) -> dict[str, Any]:
    """Validate a prospective append without consulting legacy/global authority."""

    proposed = validate_record(root, dict(record))
    relative = object_relative_path(proposed)
    try:
        existing = read_bytes_no_follow(root, relative)
    except WorkObjectError:
        existing = None
    if existing is not None:
        if existing != stable_json_bytes(proposed):
            raise ForensicRequired("existing content-addressed object has unequal bytes")
        validate_introductions(root, proposed)
        return {"status": "idempotent", "object_sha256": proposed["object_sha256"]}
    prepublication = str(proposed["prepublication_commit"])
    if _git(root, "rev-parse", "HEAD") != prepublication:
        raise ForensicRequired("proposed object prepublication commit is not exact HEAD")
    if _git(root, "rev-parse", "HEAD^{tree}") != proposed["prepublication_tree"]:
        raise ForensicRequired("proposed object prepublication tree is not exact HEAD tree")
    work_id = str(proposed["work_id"])
    authority = load_objects(
        root,
        work_id=work_id,
        verify_git=True,
        require_active=False,
        authority_only=True,
    )
    if proposed["object_type"] == "work_message":
        messages = load_messages(
            root, work_id, verify_git=True, require_active=False
        )
        combined = [*authority, *messages, proposed]
        validate_message_closure(combined, work_id)
        validate_git_causality(root, combined)
        return {"status": "admissible", "object_sha256": proposed["object_sha256"]}

    combined = [*authority, proposed]
    try:
        local_closure = validate_closure(combined, work_id)
    except ForensicRequired as exc:
        # A later immutable Review is allowed to challenge an existing
        # Decision.  The work becomes FORENSIC_REQUIRED until a replacement
        # Decision consumes the now-complete visible Review set.
        if (
            proposed["object_type"] != "review"
            or "active Decision omits" not in str(exc)
        ):
            raise
        without_decisions = [
            row for row in combined if row.get("object_type") != "decision"
        ]
        local_closure = validate_closure(without_decisions, work_id)
    dependency_ids = [
        str(dependency["work_id"])
        for dependency in local_closure["work_spec"].get("dependencies", [])
    ]
    dependency_records = (
        _load_affected_objects_for_roots(
            root,
            dependency_ids,
            verify_git=True,
            require_active=False,
        )
        if dependency_ids
        else []
    )
    all_records_by_digest = {
        str(row["object_sha256"]): row
        for row in [*combined, *dependency_records]
    }
    affected = list(all_records_by_digest.values())
    if not (
        proposed["object_type"] == "review"
        and any(row.get("object_type") == "decision" for row in combined)
    ):
        validate_dependency_closure(affected, work_id)
    validate_git_causality(root, affected)
    conflicts = display_id_conflicts(
        root,
        work_id,
        str(local_closure["work_spec"]["display_id"]),
        verify_git=True,
    )
    if conflicts:
        raise ForensicRequired(f"proposed object collides with display_id in {conflicts}")
    return {"status": "admissible", "object_sha256": proposed["object_sha256"]}


def _git(root: Path, *args: str, check: bool = True) -> str:
    result = _run_git_query(
        ["git", *args],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if check and result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ForensicRequired(f"Git query failed: git {' '.join(args)}: {detail}")
    return result.stdout.strip()


def validate_introductions(root: Path, record: Mapping[str, Any]) -> list[str]:
    relative = object_relative_path(record).as_posix()
    introductions = _path_introductions(root, relative)
    if not introductions:
        raise ForensicRequired(f"zero Git introductions for {relative}")
    deletions = _git(
        root,
        "log",
        "HEAD",
        "--full-history",
        "--format=%H",
        "--diff-filter=D",
        "--",
        relative,
    ).splitlines()
    if deletions:
        raise ForensicRequired(f"deletion/re-add history for {relative}")
    expected_parent = str(record["prepublication_commit"])
    expected_tree = str(record["prepublication_tree"])
    expected_raw = stable_json_bytes(dict(record))
    for introduction in introductions:
        ancestry = _git(root, "rev-list", "--parents", "-n", "1", introduction).split()
        if len(ancestry) != 2 or ancestry[1] != expected_parent:
            raise ForensicRequired(
                f"introduction {introduction} is not a sole-parent child of {expected_parent}"
            )
        if _git(root, "rev-parse", f"{expected_parent}^{{tree}}") != expected_tree:
            raise ForensicRequired("prepublication parent tree mismatch")
        blob = _git_blob_bytes(root, f"{introduction}:{relative}")
        if blob != expected_raw:
            raise ForensicRequired(f"introduction {introduction} has unequal object bytes")
        if not _is_ancestor(root, introduction, "HEAD"):
            raise ForensicRequired(f"introduction {introduction} is not in HEAD ancestry")
    return sorted(set(introductions))


def _batched_path_history(
    root: Path, *, diff_filter: str
) -> dict[str, list[str]]:
    """Return object-store path changes with one NUL-framed Git history walk."""

    result = _run_git_query(
        [
            "git", "log", "HEAD", "--full-history", "--format=C:%H",
            "--name-only", "-z", f"--diff-filter={diff_filter}", "--",
            OBJECT_ROOT_RELATIVE.as_posix(),
        ],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"cannot census work-object Git history: {detail}")
    current: str | None = None
    paths: dict[str, list[str]] = defaultdict(list)
    for raw in result.stdout.split(b"\0"):
        token = raw.lstrip(b"\n")
        if not token:
            continue
        if token.startswith(b"C:"):
            try:
                commit = token[2:].decode("ascii", errors="strict")
            except UnicodeDecodeError as exc:
                raise ForensicRequired("work-object history has a non-ASCII commit") from exc
            if GIT_ID_RE.fullmatch(commit) is None:
                raise ForensicRequired("work-object history has a malformed commit")
            current = commit
            continue
        if current is None:
            raise ForensicRequired("work-object history path precedes its commit")
        try:
            relative = token.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise ForensicRequired("work-object history has a non-UTF-8 path") from exc
        if not relative.startswith(f"{OBJECT_ROOT_RELATIVE.as_posix()}/"):
            raise ForensicRequired("work-object history path escapes the object store")
        paths[relative].append(current)
    return paths


def _batch_commit_parents(root: Path) -> dict[str, list[str]]:
    rows = _git(root, "rev-list", "--parents", "HEAD").splitlines()
    parents: dict[str, list[str]] = {}
    for row in rows:
        fields = row.split()
        if not fields or any(GIT_ID_RE.fullmatch(field) is None for field in fields):
            raise ForensicRequired("Git parent census is malformed")
        parents[fields[0]] = fields[1:]
    return parents


def _is_ancestor(root: Path, ancestor: str, descendant: str) -> bool:
    """Answer ancestry from one operation-local commit graph when possible."""

    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    if snapshot is None:
        return _run_git_query(
            ["git", "merge-base", "--is-ancestor", ancestor, descendant],
            cwd=root,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        ).returncode == 0
    root_key = _remember_git_root(snapshot, root)

    def resolve(revision: str) -> str:
        if GIT_ID_RE.fullmatch(revision) is not None:
            return revision
        return _git(root, "rev-parse", "--verify", f"{revision}^{{commit}}")

    ancestor_commit = resolve(ancestor)
    descendant_commit = resolve(descendant)
    cache_key = (root_key, ancestor_commit, descendant_commit)
    if cache_key in snapshot["ancestry"]:
        return snapshot["ancestry"][cache_key]
    parents = snapshot["commit_parents"].get(root_key)
    if parents is None:
        parents = _batch_commit_parents(root)
        snapshot["commit_parents"][root_key] = parents
    if ancestor_commit not in parents or descendant_commit not in parents:
        result = _run_git_query(
            [
                "git", "merge-base", "--is-ancestor", ancestor_commit,
                descendant_commit,
            ],
            cwd=root,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        ).returncode == 0
    else:
        pending = [descendant_commit]
        visited: set[str] = set()
        result = False
        while pending:
            current = pending.pop()
            if current == ancestor_commit:
                result = True
                break
            if current not in visited:
                visited.add(current)
                pending.extend(parents[current])
    snapshot["ancestry"][cache_key] = result
    return result


def _batch_check_expressions(root: Path, expressions: Sequence[str]) -> list[tuple[str, str]]:
    if not expressions:
        return []
    result = _run_git_query(
        ["git", "cat-file", "--batch-check=%(objectname) %(objecttype)"],
        cwd=root,
        input="".join(f"{expression}\n" for expression in expressions).encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"Git batch identity check failed: {detail}")
    rows = result.stdout.decode("ascii", errors="strict").splitlines()
    if len(rows) != len(expressions):
        raise ForensicRequired("Git batch identity count differs")
    identities: list[tuple[str, str]] = []
    for row in rows:
        fields = row.split()
        if len(fields) != 2 or GIT_ID_RE.fullmatch(fields[0]) is None:
            raise ForensicRequired("Git batch identity is malformed or absent")
        identities.append((fields[0], fields[1]))
    return identities


def _batch_blob_expressions(root: Path, expressions: Sequence[str]) -> list[bytes]:
    if not expressions:
        return []
    result = _run_git_query(
        ["git", "cat-file", "--batch"],
        cwd=root,
        input="".join(f"{expression}\n" for expression in expressions).encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"Git batch blob read failed: {detail}")
    cursor = 0
    blobs: list[bytes] = []
    for _ in expressions:
        newline = result.stdout.find(b"\n", cursor)
        if newline < 0:
            raise ForensicRequired("truncated Git batch blob header")
        fields = result.stdout[cursor:newline].split()
        if len(fields) != 3 or GIT_ID_RE.fullmatch(fields[0].decode("ascii")) is None:
            raise ForensicRequired("Git batch blob header is malformed or absent")
        if fields[1] != b"blob":
            raise ForensicRequired("Git batch expression does not resolve to a blob")
        try:
            size = int(fields[2])
        except ValueError as exc:
            raise ForensicRequired("Git batch blob size is malformed") from exc
        start = newline + 1
        end = start + size
        if end >= len(result.stdout) or result.stdout[end] != 10:
            raise ForensicRequired("Git batch blob framing differs")
        blobs.append(result.stdout[start:end])
        cursor = end + 1
    if cursor != len(result.stdout):
        raise ForensicRequired("unexpected trailing Git batch blob bytes")
    return blobs


def validate_introductions_batch(
    root: Path, records: Sequence[Mapping[str, Any]]
) -> dict[str, list[str]]:
    """Validate every immutable object introduction with a bounded Git census.

    This preserves the single-path validator's byte, ancestry, parent, tree,
    deletion, and re-add checks while replacing thousands of Git subprocesses
    with six batch queries.
    """

    if not records:
        return {}
    memo_key = _validation_memo_key(root, "introductions", records)
    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    if memo_key is not None and memo_key in snapshot["validations"]:
        return {
            path: list(introductions)
            for path, introductions in snapshot["validations"][memo_key].items()
        }
    expected: dict[str, Mapping[str, Any]] = {}
    for record in records:
        relative = object_relative_path(record).as_posix()
        if relative in expected:
            raise ForensicRequired(f"duplicate object path in Git census: {relative}")
        expected[relative] = record
    additions = _batched_path_history(root, diff_filter="A")
    deletions = _batched_path_history(root, diff_filter="D")
    parents = _batch_commit_parents(root)
    head_ancestry = set(_git(root, "rev-list", "HEAD").splitlines())

    parent_expressions: list[str] = []
    blob_expressions: list[str] = []
    checks: list[tuple[str, str, Mapping[str, Any]]] = []
    introductions_by_path: dict[str, list[str]] = {}
    for relative, record in expected.items():
        introductions = sorted(set(additions.get(relative, [])))
        if not introductions:
            raise ForensicRequired(f"zero Git introductions for {relative}")
        if deletions.get(relative):
            raise ForensicRequired(f"deletion/re-add history for {relative}")
        expected_parent = str(record["prepublication_commit"])
        for introduction in introductions:
            if parents.get(introduction) != [expected_parent]:
                raise ForensicRequired(
                    f"introduction {introduction} is not a sole-parent child of {expected_parent}"
                )
            if introduction not in head_ancestry:
                raise ForensicRequired(
                    f"introduction {introduction} is not in HEAD ancestry"
                )
            parent_expressions.append(f"{expected_parent}^{{tree}}")
            blob_expressions.append(f"{introduction}:{relative}")
            checks.append((relative, introduction, record))
        introductions_by_path[relative] = introductions

    tree_identities = _batch_check_expressions(root, parent_expressions)
    blobs = _batch_blob_expressions(root, blob_expressions)
    if len(tree_identities) != len(checks) or len(blobs) != len(checks):
        raise ForensicRequired("batched introduction result count differs")
    for (relative, introduction, record), (tree_oid, kind), blob in zip(
        checks,
        tree_identities,
        blobs,
        strict=True,
    ):
        if kind != "tree" or tree_oid != str(record["prepublication_tree"]):
            raise ForensicRequired("prepublication parent tree mismatch")
        if blob != stable_json_bytes(dict(record)):
            raise ForensicRequired(f"introduction {introduction} has unequal object bytes")
    if memo_key is not None:
        snapshot["validations"][memo_key] = {
            path: list(introductions)
            for path, introductions in introductions_by_path.items()
        }
    return introductions_by_path


def _iter_store_paths(
    root: Path,
    work_id: str | None = None,
    *,
    object_types: frozenset[str] | None = None,
) -> Iterable[Path]:
    store = root / OBJECT_ROOT_RELATIVE
    if not store.exists():
        return ()
    if store.is_symlink() or not store.is_dir():
        raise ForensicRequired("v2 object root is not a regular directory")
    work_dirs = [store / work_id] if work_id else sorted(store.iterdir())
    paths: list[Path] = []
    for work_dir in work_dirs:
        if not work_dir.exists():
            continue
        if work_dir.is_symlink() or not work_dir.is_dir() or WORK_ID_RE.fullmatch(work_dir.name) is None:
            raise ForensicRequired(f"invalid work-object namespace {work_dir.name!r}")
        for type_dir in sorted(work_dir.iterdir()):
            if object_types is not None and type_dir.name not in object_types:
                # In particular, authority-only reads ignore the complete
                # WorkMessage subtree even when that non-authority subtree is
                # absent, malformed, or a hostile symlink.
                if type_dir.name == "work_message":
                    continue
            if type_dir.is_symlink() or not type_dir.is_dir() or type_dir.name not in OBJECT_TYPES:
                raise ForensicRequired(
                    f"unknown or unsafe object-type directory {type_dir.relative_to(store)}"
                )
            # Messages are deliberately outside the epistemic authority kernel.
            # An authority-only read therefore does not even parse their
            # descendants: a malformed, absent, or unmerged message can never
            # change a work stage.
            if object_types is not None and type_dir.name not in object_types:
                continue
            for path in sorted(type_dir.iterdir()):
                info = path.lstat()
                if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                    raise ForensicRequired(f"unsafe object path {path.relative_to(root)}")
                if re.fullmatch(r"[0-9a-f]{64}\.json", path.name) is None:
                    raise ForensicRequired(f"invalid object filename {path.relative_to(root)}")
                paths.append(path)
    return paths


def load_objects(
    root: Path,
    *,
    work_id: str | None = None,
    verify_git: bool = True,
    require_active: bool = True,
    authority_only: bool = False,
) -> list[dict[str, Any]]:
    if require_active:
        require_activation(root)
    if work_id is not None and WORK_ID_RE.fullmatch(work_id) is None:
        raise WorkObjectError(f"invalid v2 work_id {work_id!r}")
    records: list[dict[str, Any]] = []
    seen: set[str] = set()
    selected_types = frozenset(AUTHORITY_OBJECT_TYPES) if authority_only else None
    for path in _iter_store_paths(root, work_id, object_types=selected_types):
        value = validate_record(
            root, read_stable_json_no_follow(root, PurePosixPath(path.relative_to(root).as_posix()))
        )
        expected = root / object_relative_path(value)
        if path != expected:
            raise ForensicRequired(f"object transplant/path mismatch at {path.relative_to(root)}")
        digest = value["object_sha256"]
        if digest in seen:
            raise ForensicRequired(f"duplicate object digest {digest}")
        seen.add(digest)
        records.append(value)
    if verify_git:
        validate_introductions_batch(root, records)
    return records


def load_messages(
    root: Path,
    work_id: str,
    *,
    verify_git: bool = True,
    require_active: bool = True,
) -> list[dict[str, Any]]:
    """Load and validate the non-authoritative message shard for one work."""

    if require_active:
        require_activation(root)
    if WORK_ID_RE.fullmatch(work_id) is None:
        raise WorkObjectError(f"invalid v2 work_id {work_id!r}")
    records: list[dict[str, Any]] = []
    for path in _iter_store_paths(
        root, work_id, object_types=frozenset({"work_message"})
    ):
        value = validate_record(
            root, read_stable_json_no_follow(root, PurePosixPath(path.relative_to(root).as_posix()))
        )
        if value["object_type"] != "work_message":  # pragma: no cover - path guard
            continue
        if path != root / object_relative_path(value):
            raise ForensicRequired(f"message transplant at {path.relative_to(root)}")
        validate_message_semantics(value)
        records.append(value)
    if verify_git:
        validate_introductions_batch(root, records)
    validate_message_dag(records)
    return records


def _load_affected_objects_for_roots(
    root: Path,
    work_ids: Sequence[str],
    *,
    verify_git: bool = True,
    require_active: bool = True,
) -> list[dict[str, Any]]:
    """Load the union of dependency closures with one Git introduction census.

    Local shards are parsed and structurally validated first.  A shared
    ``visited`` set prevents common transitive dependencies from being loaded
    once per root.  Only after the complete union is known do we authenticate
    every immutable object in one fail-closed batched Git validation.
    """

    if require_active:
        require_activation(root)
    pending = list(reversed(work_ids))
    visited: set[str] = set()
    record_digests: set[str] = set()
    records: list[dict[str, Any]] = []
    while pending:
        current = pending.pop()
        if current in visited:
            continue
        visited.add(current)
        local = load_objects(
            root,
            work_id=current,
            verify_git=False,
            require_active=False,
            authority_only=True,
        )
        closure = validate_closure(local, current)
        for record in local:
            digest = str(record["object_sha256"])
            if digest in record_digests:
                raise ForensicRequired(
                    f"duplicate object digest across dependency shards: {digest}"
                )
            record_digests.add(digest)
            records.append(record)
        for dependency in closure["work_spec"].get("dependencies", []):
            dependency_id = dependency.get("work_id")
            if not isinstance(dependency_id, str):
                raise ForensicRequired("WorkSpec dependency has no work_id")
            if dependency_id not in visited:
                pending.append(dependency_id)
    if verify_git:
        validate_introductions_batch(root, records)
    return records


@_git_snapshot_operation
def load_affected_objects(
    root: Path,
    work_id: str,
    *,
    verify_git: bool = True,
    require_active: bool = True,
) -> list[dict[str, Any]]:
    """Load only one work and its exact transitive dependency closure.

    This intentionally never walks unrelated authority namespaces.  Dependency
    ids are discovered from the unique active WorkSpec after each local shard
    has passed its own structural validation.
    """

    return _load_affected_objects_for_roots(
        root,
        [work_id],
        verify_git=verify_git,
        require_active=require_active,
    )


def _record_actor(record: Mapping[str, Any]) -> str | None:
    for key in (
        "author", "producer", "reviewer", "executor", "decision_maker", "sender",
    ):
        value = record.get(key)
        if isinstance(value, dict) and isinstance(value.get("actor_id"), str):
            return value["actor_id"]
    return None


def _record_principal(record: Mapping[str, Any]) -> tuple[str, str, str] | None:
    for key in (
        "author", "producer", "reviewer", "executor", "decision_maker", "sender",
    ):
        value = record.get(key)
        if isinstance(value, Mapping):
            actor = value.get("actor_id")
            session = value.get("session_id")
            role = value.get("role")
            if all(isinstance(item, str) and item for item in (actor, session, role)):
                return str(actor), str(session), str(role)
    return None


def _review_target_allowed(review: Mapping[str, Any]) -> bool:
    matrix = {
        "contract": {"work_spec", "candidate"},
        "prereg": {"work_spec", "candidate"},
        "software": {"candidate"},
        "result": {"run_receipt"},
    }
    return review.get("target_type") in matrix.get(str(review.get("review_kind")), set())


def _active_decision(decisions: Sequence[Mapping[str, Any]]) -> Mapping[str, Any] | None:
    if not decisions:
        return None
    digests = {str(row["object_sha256"]) for row in decisions}
    referenced = {
        value
        for row in decisions
        for value in row.get("causal_inputs", [])
        if value in digests
    }
    heads = [row for row in decisions if row["object_sha256"] not in referenced]
    if len(heads) != 1:
        raise ForensicRequired("incomparable Decision heads")
    return heads[0]


def _candidate_head(
    candidates: Sequence[dict[str, Any]],
    by_digest: Mapping[str, Mapping[str, Any]],
    active_spec: Mapping[str, Any],
) -> dict[str, Any] | None:
    if not candidates:
        return None
    candidate_digests = {str(row["object_sha256"]) for row in candidates}
    referenced_candidates: set[str] = set()
    for row in candidates:
        predecessors = list(row.get("predecessor_digests", []))
        if predecessors != sorted(set(predecessors)):
            raise ForensicRequired("Candidate predecessor digests are not sorted/unique")
        if not predecessors:
            raise ForensicRequired("Candidate does not causally descend from its WorkSpec")
        for digest in predecessors:
            predecessor = by_digest.get(str(digest))
            if predecessor is None:
                raise ForensicRequired("Candidate predecessor is absent from affected closure")
            if predecessor.get("object_type") == "candidate":
                if (
                    predecessor.get("work_spec_sha256") != active_spec["object_sha256"]
                    or predecessor.get("work_spec_generation") != active_spec["generation"]
                ):
                    raise ForensicRequired("Candidate predecessor crosses WorkSpec generation")
                referenced_candidates.add(str(digest))
            elif predecessor.get("object_type") != "work_spec" or digest != active_spec["object_sha256"]:
                raise ForensicRequired("Candidate predecessor is neither active WorkSpec nor Candidate")
    heads = [row for row in candidates if row["object_sha256"] not in referenced_candidates]
    if len(heads) != 1:
        raise ForensicRequired("incomparable Candidate heads")
    head = heads[0]
    visiting: set[str] = set()
    reachable: set[str] = set()

    def visit(digest: str) -> None:
        if digest == active_spec["object_sha256"]:
            return
        if digest in visiting:
            raise ForensicRequired("Candidate predecessor cycle")
        if digest in reachable:
            return
        row = by_digest.get(digest)
        if row is None or row.get("object_type") != "candidate":
            raise ForensicRequired("Candidate chain does not reach active WorkSpec")
        visiting.add(digest)
        for predecessor in row.get("predecessor_digests", []):
            visit(str(predecessor))
        visiting.remove(digest)
        reachable.add(digest)

    visit(str(head["object_sha256"]))
    if reachable != candidate_digests:
        raise ForensicRequired("Candidate history contains a disconnected shard")
    return head


def _validate_role_separations(
    spec: Mapping[str, Any], records: Sequence[Mapping[str, Any]]
) -> None:
    principals = [value for row in records if (value := _record_principal(row)) is not None]
    allowed = set(spec.get("roles", {}).get("allowed_roles", []))
    for _, _, role in principals:
        if role not in allowed:
            raise ForensicRequired(f"actor uses role outside WorkSpec allowance: {role}")
    for separation in spec.get("roles", {}).get("required_separations", []):
        left_role = separation.get("left_role")
        right_role = separation.get("right_role")
        left = [value for value in principals if value[2] == left_role]
        right = [value for value in principals if value[2] == right_role]
        for left_actor, left_session, _ in left:
            for right_actor, right_session, _ in right:
                if left_actor == right_actor or left_session == right_session:
                    raise ForensicRequired(
                        f"required role separation failed: {left_role}/{right_role}"
                    )


def _path_within(path: str, roots: Sequence[str]) -> bool:
    value = PurePosixPath(path)
    for raw_root in roots:
        root = PurePosixPath(str(raw_root))
        if value == root or root in value.parents:
            return True
    return False


def _validate_candidate_semantics(
    candidate: Mapping[str, Any], spec: Mapping[str, Any]
) -> None:
    changed_paths = list(candidate.get("changed_paths", []))
    if changed_paths != sorted(set(changed_paths)):
        raise ForensicRequired("Candidate changed_paths are not sorted/unique")
    inventory = list(candidate.get("content_inventory", []))
    inventory_paths = [row.get("path") for row in inventory if isinstance(row, Mapping)]
    if inventory_paths != changed_paths:
        raise ForensicRequired("Candidate content_inventory does not exactly cover changed_paths")
    write_roots = list(spec.get("scope", {}).get("write_paths", []))
    escaped = [path for path in changed_paths if not _path_within(str(path), write_roots)]
    if escaped:
        raise ForensicRequired(f"Candidate changed paths escape WorkSpec scope: {escaped}")
    commands = {
        str(row.get("command_id")): row for row in spec.get("exact_commands", [])
    }
    if len(commands) != len(spec.get("exact_commands", [])):
        raise ForensicRequired("WorkSpec exact command ids are duplicated")
    focused = list(candidate.get("focused_receipts", []))
    focused_ids = [str(row.get("command_id")) for row in focused]
    if focused_ids != sorted(commands) or len(focused_ids) != len(set(focused_ids)):
        raise ForensicRequired("Candidate focused receipts do not exactly cover WorkSpec commands")
    receipt_paths: list[str] = []
    for receipt in focused:
        command = commands[str(receipt["command_id"])]
        if receipt.get("argv_sha256") != sha256_bytes(
            stable_json_bytes(command["argv"])
        ):
            raise ForensicRequired("Candidate focused receipt argv digest is stale")
        if receipt.get("environment_sha256") != command.get("environment_sha256"):
            raise ForensicRequired("Candidate focused receipt environment is stale")
        if receipt.get("passed") is not (receipt.get("exit_code") == 0):
            raise ForensicRequired("Candidate focused receipt pass/exit fields disagree")
        receipt_paths.append(str(receipt.get("receipt_path")))
    if receipt_paths != sorted(set(receipt_paths)):
        raise ForensicRequired("Candidate focused receipt paths are not sorted/unique")


def _validate_run_receipt_semantics(
    receipt: Mapping[str, Any], spec: Mapping[str, Any]
) -> None:
    controls = spec.get("controls", {})
    if (
        spec.get("gate") != "scientific"
        or controls.get("require_immutable_run_receipt") is not True
        or controls.get("require_separate_executor") is not True
        or "result" not in controls.get("required_review_kinds", [])
    ):
        raise ForensicRequired("RunReceipt is inadmissible for this WorkSpec gate")
    execution = receipt.get("execution", {})
    executor = receipt.get("executor", {})
    if execution.get("execution_id") != executor.get("execution_id"):
        raise ForensicRequired("RunReceipt execution identity mismatch")
    if parse_time(str(execution.get("completed_at"))) < parse_time(
        str(execution.get("started_at"))
    ):
        raise ForensicRequired("RunReceipt completion precedes start")
    environment = list(receipt.get("environment", []))
    if environment != sorted(environment, key=lambda row: str(row.get("name"))):
        raise ForensicRequired("RunReceipt environment is not deterministically ordered")
    names = [str(row.get("name")) for row in environment]
    if names != sorted(set(names)):
        raise ForensicRequired("RunReceipt environment names are not sorted/unique")
    public_environment: dict[str, str] = {}
    for row in environment:
        value = row.get("value")
        if not isinstance(value, str):
            raise ForensicRequired("RunReceipt environment value is absent")
        if row.get("value_sha256") != sha256_bytes(value.encode("utf-8")):
            raise ForensicRequired("RunReceipt environment value digest mismatch")
        public_environment[str(row["name"])] = value
    environment_sha = sha256_bytes(stable_json_bytes(public_environment))
    if execution.get("environment_sha256") != environment_sha:
        raise ForensicRequired("RunReceipt environment digest mismatch")
    matches = [
        command
        for command in spec.get("exact_commands", [])
        if command.get("argv") == receipt.get("argv")
        and command.get("cwd") == receipt.get("cwd")
        and command.get("environment_sha256") == environment_sha
    ]
    if len(matches) != 1:
        raise ForensicRequired("RunReceipt does not bind one preregistered exact command")
    if execution.get("command_sha256") != sha256_bytes(stable_json_bytes(matches[0])):
        raise ForensicRequired("RunReceipt exact-command digest mismatch")
    for field, roots in (
        ("inputs", spec.get("scope", {}).get("read_paths", [])),
        ("outputs", spec.get("scope", {}).get("write_paths", [])),
    ):
        artifacts = list(receipt.get(field, []))
        paths = [str(row.get("path")) for row in artifacts]
        if paths != sorted(set(paths)):
            raise ForensicRequired(f"RunReceipt {field} paths are not sorted/unique")
        if any(not _path_within(path, roots) for path in paths):
            raise ForensicRequired(f"RunReceipt {field} escape WorkSpec scope")
    manifest_path = str(receipt.get("sealed_manifest", {}).get("path"))
    if not _path_within(manifest_path, spec.get("scope", {}).get("write_paths", [])):
        raise ForensicRequired("RunReceipt sealed manifest escapes WorkSpec write scope")


def _validate_terminal_decision(
    decision: Mapping[str, Any], closure: Mapping[str, Any]
) -> None:
    spec = closure["work_spec"]
    candidate = closure["candidate"]
    receipts = closure["run_receipts"]
    reviews = closure["reviews"]
    disposition = decision.get("disposition")
    reviews_by_kind: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for review in reviews:
        reviews_by_kind[str(review["review_kind"])].append(review)

    def all_pass(kind: str) -> bool:
        values = reviews_by_kind.get(kind, [])
        return bool(values) and all(row.get("verdict") == "PASS" for row in values)

    if disposition == "complete":
        if decision.get("integration_commit") is None or decision.get("integration_tree") is None:
            raise ForensicRequired("complete Decision lacks an integration commit/tree")
        if candidate is None:
            raise ForensicRequired("complete Decision has no Candidate")
        if any(row.get("verdict") == "FATAL" for row in reviews):
            raise ForensicRequired("complete Decision includes an applicable FATAL Review")
        if spec.get("gate") == "engineering":
            if not all_pass("software"):
                raise ForensicRequired("engineering complete Decision lacks software PASS")
        elif spec.get("gate") == "scientific":
            if not all(all_pass(kind) for kind in ("contract", "prereg", "software")):
                raise ForensicRequired("scientific complete Decision lacks preregistration gates")
            if not receipts:
                raise ForensicRequired("scientific complete Decision lacks RunReceipt")
            if any(
                row.get("exit", {}).get("exit_code") != 0
                or row.get("exit", {}).get("signal") is not None
                or row.get("exit", {}).get("timed_out") is not False
                for row in receipts
            ):
                raise ForensicRequired("scientific complete Decision includes a failed execution")
            passed_receipts = {
                str(row["target_sha256"])
                for row in reviews_by_kind.get("result", [])
                if row.get("verdict") == "PASS"
            }
            if passed_receipts != {str(row["object_sha256"]) for row in receipts}:
                raise ForensicRequired("scientific complete Decision lacks result PASS per RunReceipt")
        else:  # pragma: no cover - schema guard
            raise ForensicRequired("Decision uses unknown gate")
    elif not reviews:
        raise ForensicRequired(f"{disposition} Decision has no terminal Review evidence")
    for field in ("read_paths", "write_paths"):
        allowed = list(spec.get("scope", {}).get(field, []))
        narrowed = list(decision.get("narrowed_scope", {}).get(field, []))
        if any(not _path_within(str(path), allowed) for path in narrowed):
            raise ForensicRequired("Decision narrowed scope escapes WorkSpec scope")
    claim_ids = {str(row.get("claim_id")) for row in spec.get("claim_ceiling", [])}
    for effect in decision.get("credit_effects", []):
        if effect.get("effect") == "grant" and effect.get("claim_id") not in claim_ids:
            raise ForensicRequired("Decision grants credit outside WorkSpec claim ceiling")


def _validate_decision_independence(
    decision: Mapping[str, Any], causal_records: Sequence[Mapping[str, Any]]
) -> None:
    principal = _record_principal(decision)
    if principal is None or principal[2] != "decision_maker":
        raise ForensicRequired("Decision lacks decision_maker custody")
    causal_principals = [
        value for row in causal_records if (value := _record_principal(row)) is not None
    ]
    actors = sorted({value[0] for value in causal_principals})
    sessions = sorted({value[1] for value in causal_principals})
    independence = decision.get("independence", {})
    if independence.get("causal_actor_ids") != actors:
        raise ForensicRequired("Decision independence omits or invents causal actors")
    if independence.get("causal_session_ids") != sessions:
        raise ForensicRequired("Decision independence omits or invents causal sessions")
    if principal[0] in actors or principal[1] in sessions:
        raise ForensicRequired("Decision maker is not independent of causal custody")


def validate_closure(records: Sequence[Mapping[str, Any]], work_id: str) -> dict[str, Any]:
    """Validate one affected causal closure and return indexed active records."""

    if WORK_ID_RE.fullmatch(work_id) is None:
        raise WorkObjectError(f"invalid v2 work_id {work_id!r}")
    # WorkMessage is a separately validated coordination shard.  It never enters
    # authority indexing, fork detection, review selection, or stage projection.
    local = [
        dict(row)
        for row in records
        if row.get("work_id") == work_id and row.get("object_type") != "work_message"
    ]
    if not local:
        raise WorkObjectError(f"unknown v2 work {work_id}")
    for row in local:
        if row.get("object_type") not in AUTHORITY_OBJECT_TYPES:
            raise ForensicRequired("unknown authority object type in affected closure")
        if row.get("object_sha256") != object_sha256(row):
            raise ForensicRequired("authority object digest mismatch")
    by_digest = {row["object_sha256"]: row for row in local}
    if len(by_digest) != len(local):
        raise ForensicRequired("duplicate digest in affected closure")
    specs_by_generation: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in local:
        if row["object_type"] == "work_spec":
            specs_by_generation[int(row["generation"])].append(row)
    if not specs_by_generation:
        raise ForensicRequired("affected closure has no WorkSpec")
    generations = sorted(specs_by_generation)
    if generations != list(range(generations[-1] + 1)):
        raise ForensicRequired("WorkSpec generation gap")
    if any(len(rows) != 1 for rows in specs_by_generation.values()):
        raise ForensicRequired("same-generation WorkSpec fork")
    specs = [specs_by_generation[generation][0] for generation in generations]
    display_ids = {str(row.get("display_id")) for row in local}
    if len(display_ids) != 1:
        raise ForensicRequired("display_id mismatch inside work namespace")
    for generation, spec in enumerate(specs):
        predecessor = spec.get("predecessor_work_spec_sha256")
        authorizer = spec.get("authorizing_decision_sha256")
        if generation == 0:
            if predecessor is not None or authorizer is not None:
                raise ForensicRequired("generation zero WorkSpec has predecessor authority")
            continue
        if predecessor != specs[generation - 1]["object_sha256"]:
            raise ForensicRequired("WorkSpec predecessor generation mismatch")
        decision = by_digest.get(authorizer)
        if (
            not decision
            or decision.get("object_type") != "decision"
            or decision.get("disposition") not in {"corrected", "superseded"}
            or decision.get("work_spec_sha256") != predecessor
        ):
            raise ForensicRequired("WorkSpec successor lacks correcting/superseding Decision")
        causal = set(decision.get("causal_inputs", []))
        review_digests = list(decision.get("review_sha256s", []))
        if (
            predecessor not in causal
            or not review_digests
            or review_digests != sorted(set(review_digests))
            or not set(review_digests).issubset(causal)
        ):
            raise ForensicRequired("WorkSpec successor authorizer lacks terminal causal review")
        for review_digest in review_digests:
            review = by_digest.get(review_digest)
            if (
                review is None
                or review.get("object_type") != "review"
                or review.get("work_spec_sha256") != predecessor
                or review.get("work_spec_generation") != generation - 1
            ):
                raise ForensicRequired("WorkSpec successor authorizer names stale Review")
        if decision.get("disposition") == "corrected":
            if not any(
                edge.get("predecessor_work_spec_sha256") == predecessor
                and edge.get("authorized_successor_generation") == generation
                for edge in decision.get("correction_edges", [])
            ):
                raise ForensicRequired("corrected Decision does not authorize successor generation")
        elif not any(
            edge.get("superseded_object_type") == "work_spec"
            and edge.get("superseded_sha256") == predecessor
            for edge in decision.get("supersession_edges", [])
        ):
            raise ForensicRequired("superseding Decision does not bind predecessor WorkSpec")
    active_spec = specs[-1]
    generation = int(active_spec["generation"])
    bound = [
        row for row in local
        if row is active_spec
        or (
            row["object_type"] != "work_spec"
            and
            row.get("work_spec_sha256") == active_spec["object_sha256"]
            and row.get("work_spec_generation") == generation
        )
    ]
    candidates = [row for row in bound if row["object_type"] == "candidate"]
    candidate = _candidate_head(candidates, by_digest, active_spec)
    for candidate_record in candidates:
        _validate_candidate_semantics(candidate_record, active_spec)
    receipts = [row for row in bound if row["object_type"] == "run_receipt"]
    decisions = [row for row in bound if row["object_type"] == "decision"]
    reviews = [row for row in bound if row["object_type"] == "review"]
    for row in (*candidates, *receipts, *decisions, *reviews):
        if row.get("work_spec_sha256") != active_spec["object_sha256"]:
            raise ForensicRequired("cross-generation object transplant")
    targets = {
        row["object_sha256"]: row
        for row in (active_spec, *((candidate,) if candidate else ()), *receipts)
    }
    for review in reviews:
        target = targets.get(review.get("target_sha256"))
        if (
            not target
            or target.get("object_type") != review.get("target_type")
            or not _review_target_allowed(review)
        ):
            raise ForensicRequired("stale or mistyped Review target")
        review_principal = _record_principal(review)
        target_principal = _record_principal(target)
        expected_role = f"{review['review_kind']}_reviewer"
        independence = review.get("independence", {})
        if review_principal is None or review_principal[2] != expected_role:
            raise ForensicRequired("Review custody role does not match review kind")
        if target_principal is None:
            raise ForensicRequired("Review target has no producer custody")
        if (
            independence.get("target_actor_id") != target_principal[0]
            or independence.get("target_session_id") != target_principal[1]
        ):
            raise ForensicRequired("Review independence does not bind target custody")
        if review_principal[0] == target_principal[0] or review_principal[1] == target_principal[1]:
            raise ForensicRequired("reviewer is not independent of target producer")
    for receipt in receipts:
        if candidate is None or receipt.get("candidate_sha256") != candidate["object_sha256"]:
            raise ForensicRequired("RunReceipt is transplanted from another Candidate")
        executor = _record_principal(receipt)
        producer = _record_principal(candidate)
        custody = receipt.get("custody_separation", {})
        if executor is None or executor[2] != "executor" or producer is None:
            raise ForensicRequired("RunReceipt lacks executor/producer custody")
        if (
            custody.get("candidate_producer_actor_id") != producer[0]
            or custody.get("candidate_producer_session_id") != producer[1]
        ):
            raise ForensicRequired("RunReceipt custody does not bind Candidate producer")
        if executor[0] == producer[0] or executor[1] == producer[1]:
            raise ForensicRequired("RunReceipt executor is not separate from Candidate producer")
        _validate_run_receipt_semantics(receipt, active_spec)
    applicable_review_digests = sorted(row["object_sha256"] for row in reviews)
    for decision in decisions:
        causal_values = list(decision.get("causal_inputs", []))
        review_values = list(decision.get("review_sha256s", []))
        if causal_values != sorted(set(causal_values)):
            raise ForensicRequired("Decision causal inputs are not sorted/unique")
        if review_values != sorted(set(review_values)):
            raise ForensicRequired("Decision Review set is not sorted/unique")
        missing = sorted(set(causal_values) - set(by_digest))
        if missing:
            raise ForensicRequired("Decision causal inputs are absent from affected closure")
        named_reviews = [by_digest[digest] for digest in review_values if digest in by_digest]
        if (
            len(named_reviews) != len(review_values)
            or any(row.get("object_type") != "review" for row in named_reviews)
            or not set(review_values).issubset(set(causal_values))
        ):
            raise ForensicRequired("Decision review_sha256s do not name causal Reviews")
        for edge in decision.get("supersession_edges", []):
            superseded = by_digest.get(edge.get("superseded_sha256"))
            if (
                superseded is None
                or superseded.get("object_type") != edge.get("superseded_object_type")
                or edge.get("superseded_sha256") not in causal_values
            ):
                raise ForensicRequired("Decision supersession edge is stale or mistyped")
        for edge in decision.get("correction_edges", []):
            if (
                edge.get("predecessor_work_spec_sha256") != active_spec["object_sha256"]
                or edge.get("authorized_successor_generation") != generation + 1
            ):
                raise ForensicRequired("Decision correction edge does not authorize next generation")
        _validate_decision_independence(
            decision, [by_digest[digest] for digest in causal_values]
        )
        causal_records = [by_digest[digest] for digest in causal_values]
        causal_candidates = [
            row for row in causal_records if row.get("object_type") == "candidate"
        ]
        referenced_candidates = {
            str(digest)
            for row in causal_candidates
            for digest in row.get("predecessor_digests", [])
            if digest in {item["object_sha256"] for item in causal_candidates}
        }
        candidate_heads = [
            row
            for row in causal_candidates
            if row["object_sha256"] not in referenced_candidates
        ]
        if len(candidate_heads) > 1:
            raise ForensicRequired("Decision names incomparable Candidate inputs")
        _validate_terminal_decision(
            decision,
            {
                "work_spec": active_spec,
                "candidate": candidate_heads[0] if candidate_heads else None,
                "run_receipts": [
                    row
                    for row in causal_records
                    if row.get("object_type") == "run_receipt"
                ],
                "reviews": named_reviews,
            },
        )
    active_decision = _active_decision(decisions)
    if active_decision is not None:
        if active_decision.get("review_sha256s") != applicable_review_digests:
            raise ForensicRequired("active Decision omits or reorders applicable terminal Reviews")
        required_causal = {
            active_spec["object_sha256"],
            *(row["object_sha256"] for row in reviews),
            *(row["object_sha256"] for row in receipts),
        }
        if candidate is not None:
            required_causal.add(candidate["object_sha256"])
        if not required_causal.issubset(set(active_decision.get("causal_inputs", []))):
            raise ForensicRequired("active Decision omits required causal objects")
    _validate_role_separations(active_spec, [active_spec, *candidates, *reviews, *receipts, *decisions])
    return {
        "work_id": work_id,
        "records": bound,
        "all_records": local,
        "by_digest": by_digest,
        "work_spec": active_spec,
        "generation": generation,
        "candidate": candidate,
        "reviews": reviews,
        "run_receipts": receipts,
        "decisions": decisions,
        "decision": active_decision,
        "merge_state": "clean",
    }


def validate_dependency_closure(
    records: Sequence[Mapping[str, Any]], work_id: str
) -> dict[str, dict[str, Any]]:
    """Validate exact WorkSpec/Decision dependency bindings transitively."""

    closures: dict[str, dict[str, Any]] = {}
    visiting: set[str] = set()

    def visit(current: str) -> dict[str, Any]:
        if current in closures:
            return closures[current]
        if current in visiting:
            raise ForensicRequired("WorkSpec dependency cycle")
        visiting.add(current)
        closure = validate_closure(records, current)
        seen_ids: set[str] = set()
        for dependency in closure["work_spec"].get("dependencies", []):
            dependency_id = dependency.get("work_id")
            if not isinstance(dependency_id, str) or dependency_id in seen_ids:
                raise ForensicRequired("WorkSpec dependency ids are invalid or duplicated")
            seen_ids.add(dependency_id)
            dependency_closure = visit(dependency_id)
            dependency_decision = dependency_closure["decision"]
            if (
                dependency_closure["work_spec"]["object_sha256"]
                != dependency.get("work_spec_sha256")
                or dependency_decision is None
                or dependency_decision.get("object_sha256") != dependency.get("decision_sha256")
                or dependency_decision.get("disposition") != "complete"
            ):
                raise ForensicRequired(
                    f"dependency {dependency_id} does not bind its active complete Decision"
                )
        visiting.remove(current)
        closures[current] = closure
        return closure

    visit(work_id)
    return closures


def _git_show_bytes(root: Path, revision: str, relative: str) -> bytes:
    result = _git_blob_bytes(root, f"{revision}:{relative}")
    if result is None:
        raise ForensicRequired(
            f"causal object {relative} is absent at prepublication commit {revision}"
        )
    return result


def _tree_blobs_at(
    root: Path, revision: str, paths: Sequence[str]
) -> list[tuple[str, str, str, bytes]]:
    """Read a bound tree slice with one ls-tree and one cat-file batch."""

    listed = _run_git_query(
        ["git", "ls-tree", "-r", "-z", revision, "--", *paths],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if listed.returncode != 0:
        detail = listed.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"cannot enumerate activation tree: {detail}")
    metadata: list[tuple[str, str, str]] = []
    for entry in listed.stdout.split(b"\0"):
        if not entry:
            continue
        header, separator, raw_path = entry.partition(b"\t")
        fields = header.split()
        if separator != b"\t" or len(fields) != 3 or fields[1] != b"blob":
            raise ForensicRequired(f"non-blob activation root entry: {entry!r}")
        try:
            mode = fields[0].decode("ascii", errors="strict")
            oid = fields[2].decode("ascii", errors="strict")
            path = raw_path.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise ForensicRequired("activation tree contains a non-UTF-8 path") from exc
        if (
            re.fullmatch(r"[0-7]{6}", mode) is None
            or re.fullmatch(r"[0-9a-f]{40,64}", oid) is None
        ):
            raise ForensicRequired(f"malformed activation root entry: {entry!r}")
        metadata.append((mode, oid, path))
    if not metadata:
        return []
    batch = _run_git_query(
        ["git", "cat-file", "--batch"],
        cwd=root,
        input="".join(f"{oid}\n" for _, oid, _ in metadata).encode("ascii"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if batch.returncode != 0:
        detail = batch.stderr.decode("utf-8", errors="replace").strip()
        raise ForensicRequired(f"cannot read activation tree blobs: {detail}")
    cursor = 0
    result: list[tuple[str, str, str, bytes]] = []
    for mode, expected_oid, path in metadata:
        newline = batch.stdout.find(b"\n", cursor)
        if newline < 0:
            raise ForensicRequired("truncated git cat-file batch header")
        fields = batch.stdout[cursor:newline].split()
        if len(fields) != 3 or fields[1] != b"blob":
            raise ForensicRequired(f"unexpected git cat-file batch header: {fields!r}")
        try:
            returned_oid = fields[0].decode("ascii", errors="strict")
            size = int(fields[2])
        except (UnicodeDecodeError, ValueError) as exc:
            raise ForensicRequired("malformed git cat-file batch header") from exc
        start = newline + 1
        end = start + size
        if returned_oid != expected_oid or end >= len(batch.stdout) or batch.stdout[end] != 10:
            raise ForensicRequired("git cat-file batch identity or framing mismatch")
        result.append((mode, expected_oid, path, batch.stdout[start:end]))
        cursor = end + 1
    if cursor != len(batch.stdout):
        raise ForensicRequired("unexpected trailing bytes in git cat-file batch")
    return result


def merkle_binding(entries: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Bind a sorted leaf list with the v2 stable-JSON Merkle convention.

    The v1 tree has one deliberately boring level: leaves are closed records,
    sorted by their canonical bytes, and the root is SHA-256 of the Foundation
    stable-JSON array.  This makes the complete leaf set independently
    reproducible without an order-sensitive filesystem walk.
    """

    normalized = sorted((dict(entry) for entry in entries), key=stable_json_bytes)
    return {
        "algorithm": "foundation-stable-json-merkle-v1",
        "sha256": sha256_bytes(stable_json_bytes(normalized)),
        "entry_count": len(normalized),
    }


def _tree_blob_entries(
    root: Path, revision: str, paths: Sequence[str]
) -> list[dict[str, Any]]:
    entries = [
        {
            "path": path,
            "mode": mode,
            "git_blob": oid,
            "sha256": sha256_bytes(raw),
            "bytes": len(raw),
        }
        for mode, oid, path, raw in _tree_blobs_at(root, revision, paths)
    ]
    paths_seen = [entry["path"] for entry in entries]
    if len(paths_seen) != len(set(paths_seen)):
        raise ForensicRequired("activation root path set overlaps")
    return entries


def _legacy_registry_at(root: Path, revision: str) -> dict[str, Any]:
    value = parse_json_bytes(
        _git_show_bytes(root, revision, "program/living_mind/work_registry.json")
    )
    if not isinstance(value, dict) or not isinstance(value.get("work_items"), list):
        raise ForensicRequired("bound legacy registry is malformed")
    return value


def _legacy_terminal_dispositions_at(
    root: Path,
    revision: str,
    registry: Mapping[str, Any],
) -> dict[str, str]:
    """Derive terminal legacy state only from the exact bound parent tree.

    The registry remains queue authority.  A ``complete`` or ``retired`` row
    is terminal by that authority; a ``blocked`` row is terminal only when its
    latest typed LMWORK-0051 adjudication is the matching FATAL transition.
    Older administratively blocked rows remain grandfathered.  The mandatory
    activation replay validates the event graph; this projector accepts no
    caller-authored release labels.
    """

    adjudications: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for _, _, path, raw in _tree_blobs_at(root, revision, ["program/events"]):
        if not path.endswith(".json"):
            continue
        event = parse_json_bytes(raw)
        if not isinstance(event, dict):
            raise ForensicRequired(f"legacy event is not an object: {path}")
        payload = event.get("payload")
        if (
            event.get("kind") == "decision"
            and isinstance(payload, dict)
            and payload.get("decision") == "adjudicate_living_mind_work"
            and isinstance(payload.get("work_id"), str)
        ):
            adjudications[str(payload["work_id"])].append(event)
    dispositions: dict[str, str] = {}
    rows = registry.get("work_items")
    if not isinstance(rows, list):  # pragma: no cover - guarded by registry loader
        raise ForensicRequired("bound legacy work rows are absent")
    for raw in rows:
        if not isinstance(raw, Mapping) or not isinstance(raw.get("id"), str):
            raise ForensicRequired("bound legacy work row is malformed")
        work_id = str(raw["id"])
        queue_state = raw.get("queue_state")
        ordered = sorted(
            adjudications.get(work_id, []),
            key=lambda event: (str(event.get("at", "")), str(event.get("id", ""))),
        )
        latest_payload = ordered[-1].get("payload", {}) if ordered else {}
        if queue_state == "complete":
            if ordered and (
                latest_payload.get("queue_state") != "complete"
                or latest_payload.get("verdict") != "PASS"
            ):
                raise ForensicRequired(
                    f"legacy complete row disagrees with typed adjudication: {work_id}"
                )
            dispositions[work_id] = "complete"
        elif queue_state == "retired":
            dispositions[work_id] = "superseded"
        elif queue_state == "blocked" and ordered:
            if (
                latest_payload.get("queue_state") != "blocked"
                or latest_payload.get("verdict") != "FATAL"
            ):
                raise ForensicRequired(
                    f"legacy blocked row disagrees with typed adjudication: {work_id}"
                )
            dispositions[work_id] = "blocked"
    return dispositions


def legacy_grandfather_snapshot(
    root: Path,
    revision: str,
) -> list[dict[str, Any]]:
    """Freeze every nonterminal row in the exact bound legacy parent tree."""

    registry = _legacy_registry_at(root, revision)
    terminal_dispositions = _legacy_terminal_dispositions_at(root, revision, registry)
    resource_limits = registry.get("resource_limits", {})
    concurrency_limits = registry.get("concurrency_limits", {})
    if not isinstance(resource_limits, Mapping) or not isinstance(concurrency_limits, Mapping):
        raise ForensicRequired("legacy registry limits are malformed")
    result: list[dict[str, Any]] = []
    for raw in registry["work_items"]:
        if not isinstance(raw, dict):
            raise ForensicRequired("legacy registry row is malformed")
        terminal = terminal_dispositions.get(str(raw.get("id")))
        if terminal is not None:
            continue
        group = raw.get("concurrency_group")
        resource = raw.get("resource_class")
        limits: list[dict[str, Any]] = []
        if isinstance(group, str) and group in concurrency_limits:
            limits.append({
                "resource": f"concurrency_group:{group}",
                "limit": concurrency_limits[group],
                "unit": "parallel_claims",
            })
        if isinstance(resource, str) and resource in resource_limits:
            limits.append({
                "resource": f"resource_class:{resource}",
                "limit": resource_limits[resource],
                "unit": "parallel_claims",
            })
        result.append({
            "work_id": raw.get("id"),
            "row_sha256": sha256_bytes(stable_json_bytes(raw)),
            "queue_state": raw.get("queue_state"),
            "read_scope": list(raw.get("read_scope", [])),
            "write_scope": list(raw.get("write_scope", [])),
            "concurrency_group": group,
            "resource_class": resource,
            "resource_limits": sorted(limits, key=lambda item: item["resource"]),
            "conflicts_with": list(raw.get("conflicts_with", [])),
            "depends_on": list(raw.get("depends_on", [])),
            "packet_id": raw.get("packet_id"),
            "terminal_at_activation": False,
        })
    return sorted(result, key=lambda row: str(row["work_id"]))


def activation_roots(
    root: Path,
    revision: str,
    grandfathers: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    registry = _legacy_registry_at(root, revision)
    registry_entries = [
        {
            "work_id": row.get("id"),
            "row_sha256": sha256_bytes(stable_json_bytes(row)),
        }
        for row in registry["work_items"]
    ]
    return {
        "legacy_event_root": merkle_binding(
            _tree_blob_entries(root, revision, ["program/events"])
        ),
        "legacy_registry_root": merkle_binding(registry_entries),
        "schema_root": merkle_binding(
            _tree_blob_entries(
                root,
                revision,
                sorted(relative.as_posix() for relative in SCHEMA_RELATIVES.values()),
            )
        ),
        "object_store_root": merkle_binding(
            _tree_blob_entries(root, revision, [OBJECT_ROOT_RELATIVE.as_posix()])
        ),
        "compatibility_projection_root": merkle_binding(grandfathers),
    }


def _require_ancestor(root: Path, ancestor: str, descendant: str, label: str) -> None:
    if not _is_ancestor(root, ancestor, descendant):
        raise ForensicRequired(f"non-ancestral Git binding: {label}")


def _causal_digests(record: Mapping[str, Any]) -> list[str]:
    object_type = record.get("object_type")
    values: list[Any] = []
    if object_type == "work_spec":
        values.extend(
            value
            for value in (
                record.get("predecessor_work_spec_sha256"),
                record.get("authorizing_decision_sha256"),
            )
            if value is not None
        )
        for dependency in record.get("dependencies", []):
            values.extend(
                (dependency.get("work_spec_sha256"), dependency.get("decision_sha256"))
            )
    elif object_type == "candidate":
        values.append(record.get("work_spec_sha256"))
        values.extend(record.get("predecessor_digests", []))
    elif object_type == "review":
        values.extend((record.get("work_spec_sha256"), record.get("target_sha256")))
    elif object_type == "run_receipt":
        values.extend((record.get("work_spec_sha256"), record.get("candidate_sha256")))
    elif object_type == "decision":
        values.append(record.get("work_spec_sha256"))
        values.extend(record.get("causal_inputs", []))
        values.extend(record.get("review_sha256s", []))
    elif object_type == "work_message":
        values.append(record.get("work_spec_sha256"))
        values.extend(
            value
            for value in (
                record.get("target_object_sha256"),
                record.get("reply_to_work_message_sha256"),
            )
            if value is not None
        )
    return sorted({str(value) for value in values if value is not None})


def validate_git_causality(root: Path, records: Sequence[Mapping[str, Any]]) -> None:
    """Require every declared causal parent to exist byte-exact before its child."""

    memo_key = _validation_memo_key(root, "git_causality", records)
    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    if memo_key is not None and memo_key in snapshot["validations"]:
        return
    report_introductions = (
        _batched_path_history(root, diff_filter="A")
        if any(row.get("object_type") in {"review", "decision"} for row in records)
        else {}
    )
    by_digest = {str(row["object_sha256"]): row for row in records}
    for child in records:
        prepublication = str(child["prepublication_commit"])
        _require_ancestor(root, prepublication, "HEAD", "prepublication commit to HEAD")
        for digest in _causal_digests(child):
            parent = by_digest.get(digest)
            if parent is None:
                raise ForensicRequired(
                    f"causal digest {digest} is absent from the affected closure"
                )
            relative = object_relative_path(parent).as_posix()
            if _git_show_bytes(root, prepublication, relative) != stable_json_bytes(dict(parent)):
                raise ForensicRequired(
                    f"causal object {digest} has unequal bytes at child prepublication"
                )
        if child.get("object_type") == "candidate":
            validate_candidate_git_seal(root, child)
        if child.get("object_type") == "review":
            _validate_report_identity_for_object(
                root, child, report_introductions, "Review report"
            )
        if child.get("object_type") == "run_receipt":
            _validate_file_identity_at(
                root, prepublication, child.get("sealed_manifest", {}), "RunReceipt manifest"
            )
            for index, artifact in enumerate(
                [*child.get("inputs", []), *child.get("outputs", [])]
            ):
                _validate_file_identity_at(
                    root, prepublication, artifact, f"RunReceipt artifact[{index}]"
                )
        if child.get("object_type") == "decision":
            _validate_report_identity_for_object(
                root, child, report_introductions, "Decision report"
            )
            causal = set(child.get("causal_inputs", []))
            visible_reviews: list[str] = []
            for review in records:
                if (
                    review.get("object_type") != "review"
                    or review.get("work_id") != child.get("work_id")
                    or review.get("work_spec_sha256") != child.get("work_spec_sha256")
                    or review.get("work_spec_generation")
                    != child.get("work_spec_generation")
                    or (
                        review.get("target_sha256") != child.get("work_spec_sha256")
                        and review.get("target_sha256") not in causal
                    )
                ):
                    continue
                relative = object_relative_path(review).as_posix()
                shown = _git_blob_bytes(root, f"{prepublication}:{relative}")
                if shown == stable_json_bytes(dict(review)):
                    visible_reviews.append(str(review["object_sha256"]))
            if child.get("review_sha256s") != sorted(visible_reviews):
                raise ForensicRequired(
                    "Decision Review set differs from applicable Reviews visible at prepublication"
                )
            commit = child.get("integration_commit")
            tree = child.get("integration_tree")
            if commit is not None:
                if _git(root, "rev-parse", f"{commit}^{{tree}}") != tree:
                    raise ForensicRequired("Decision integration tree mismatch")
                _require_ancestor(root, str(commit), prepublication, "integration to Decision")
                for digest in child.get("causal_inputs", []):
                    candidate = by_digest.get(str(digest))
                    if candidate is not None and candidate.get("object_type") == "candidate":
                        _require_ancestor(
                            root,
                            str(candidate["candidate_commit"]),
                            str(commit),
                            "Candidate to Decision integration",
                        )
    if memo_key is not None:
        snapshot["validations"][memo_key] = True


def _validate_file_identity_at(
    root: Path,
    revision: str,
    identity: Mapping[str, Any],
    label: str,
) -> None:
    path = identity.get("path")
    if not isinstance(path, str):
        raise ForensicRequired(f"{label} path is absent")
    raw = _git_show_bytes(root, revision, path)
    if len(raw) != identity.get("bytes") or sha256_bytes(raw) != identity.get("sha256"):
        raise ForensicRequired(f"{label} bytes differ from bound identity")


def _validate_report_identity_for_object(
    root: Path,
    record: Mapping[str, Any],
    introductions_by_path: Mapping[str, Sequence[str]],
    label: str,
) -> None:
    """Bind a report to the immutable object that names it, not its parent.

    New objects still require their report at prepublication so the prospective
    publisher path is unchanged.  For an already introduced Review or Decision,
    the report may instead have arrived in the same commit as the object.  Exact
    bytes must be visible both at every object introduction and at the current
    HEAD, so an unrelated later report cannot retroactively satisfy the binding.
    """

    relative = object_relative_path(record).as_posix()
    introductions = sorted(set(introductions_by_path.get(relative, [])))
    identity = record.get("report", {})
    if not introductions:
        if _git_blob_bytes(root, f"HEAD:{relative}") is not None:
            raise ForensicRequired(f"zero Git introductions for {relative}")
        _validate_file_identity_at(
            root,
            str(record["prepublication_commit"]),
            identity,
            label,
        )
        return
    for introduction in introductions:
        _validate_file_identity_at(
            root,
            introduction,
            identity,
            f"{label} at object introduction {introduction}",
        )
    _validate_file_identity_at(
        root,
        "HEAD",
        identity,
        f"{label} at current closure",
    )


def _candidate_inventory(root: Path, parent: str, commit: str) -> tuple[list[str], list[dict[str, Any]]]:
    changed_paths: list[str] = []
    inventory: list[dict[str, Any]] = []
    output = _git(root, "diff", "--name-status", "--no-renames", parent, commit)
    for line in output.splitlines() if output else []:
        try:
            status_code, path = line.split("\t", 1)
        except ValueError as exc:
            raise ForensicRequired("Candidate changed-path diff is malformed") from exc
        change = {"A": "added", "M": "modified", "D": "deleted"}.get(status_code)
        if change is None:
            raise ForensicRequired(f"unsupported Candidate change kind {status_code!r}")
        if PurePosixPath(path).is_absolute() or ".." in PurePosixPath(path).parts:
            raise ForensicRequired("Candidate changed path escapes repository")
        changed_paths.append(path)
        item: dict[str, Any] = {
            "path": path,
            "change": change,
            "mode": None,
            "git_blob": None,
            "sha256": None,
            "bytes": None,
        }
        if change != "deleted":
            entry = _git(root, "ls-tree", commit, "--", path)
            match = re.fullmatch(r"([0-7]{6}) blob ([0-9a-f]{40,64})\t(.+)", entry)
            if match is None or match.group(3) != path:
                raise ForensicRequired(f"Candidate inventory path is not a regular blob: {path}")
            raw = _git_show_bytes(root, commit, path)
            item.update({
                "mode": match.group(1),
                "git_blob": match.group(2),
                "sha256": sha256_bytes(raw),
                "bytes": len(raw),
            })
        inventory.append(item)
    return sorted(changed_paths), sorted(inventory, key=lambda item: item["path"])


def validate_candidate_git_seal(root: Path, candidate: Mapping[str, Any]) -> None:
    memo_key = _validation_memo_key(root, "candidate_git_seal", [candidate])
    snapshot = _GIT_VALIDATION_SNAPSHOT.get()
    if memo_key is not None and memo_key in snapshot["validations"]:
        return
    commit = str(candidate["candidate_commit"])
    tree = str(candidate["candidate_tree"])
    seal = candidate.get("clean_main_seal", {})
    parent = str(seal.get("candidate_parent_commit"))
    parent_tree = str(seal.get("candidate_parent_tree"))
    ancestry = _git(root, "rev-list", "--parents", "-n", "1", commit).split()
    if len(ancestry) != 2 or ancestry[1] != parent:
        raise ForensicRequired("Candidate is not a sole-parent child of clean main")
    if _git(root, "rev-parse", f"{commit}^{{tree}}") != tree:
        raise ForensicRequired("Candidate tree mismatch")
    if _git(root, "rev-parse", f"{parent}^{{tree}}") != parent_tree:
        raise ForensicRequired("Candidate parent tree mismatch")
    if seal.get("main_commit") != parent or seal.get("main_tree") != parent_tree:
        raise ForensicRequired("Candidate clean-main seal does not bind its sole parent")
    if (
        seal.get("is_clean") is not True
        or seal.get("status_porcelain_bytes") != 0
        or seal.get("status_porcelain_sha256") != sha256_bytes(b"")
    ):
        raise ForensicRequired("Candidate clean-main status seal is not empty")
    _require_ancestor(
        root, commit, str(candidate["prepublication_commit"]), "Candidate to publication"
    )
    changed_paths, inventory = _candidate_inventory(root, parent, commit)
    if candidate.get("changed_paths") != changed_paths:
        raise ForensicRequired("Candidate changed_paths differ from Git")
    if candidate.get("content_inventory") != inventory:
        raise ForensicRequired("Candidate content_inventory differs from Git")
    for index, receipt in enumerate(candidate.get("focused_receipts", [])):
        _validate_file_identity_at(
            root,
            commit,
            {
                "path": receipt.get("receipt_path"),
                "sha256": receipt.get("receipt_sha256"),
                "bytes": receipt.get("receipt_bytes"),
            },
            f"Candidate focused receipt[{index}]",
        )
    if memo_key is not None:
        snapshot["validations"][memo_key] = True


def _reviews_by_kind(closure: Mapping[str, Any]) -> dict[str, list[dict[str, Any]]]:
    result: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for review in closure["reviews"]:
        result[str(review["review_kind"])].append(review)
    return result


def _next_role_action(stage: str, closure: Mapping[str, Any], blockers: list[str]) -> tuple[str, str]:
    if stage == "registered":
        return "producer", "publish_candidate"
    if stage == "candidate_submitted":
        required = closure["work_spec"].get("controls", {}).get("required_review_kinds", [])
        missing = next((kind for kind in required if f"missing_review:{kind}" in blockers), None)
        if missing:
            return f"{missing}_reviewer", f"review_{missing}"
        return "software_reviewer", "review_candidate"
    if stage == "execution_ready":
        return "executor", "execute_candidate"
    if stage == "receipt_submitted":
        return "result_reviewer", "review_result"
    if stage == "decision_pending":
        return "decision_maker", "publish_decision"
    return "none", "none"


def project_work(records: Sequence[Mapping[str, Any]], work_id: str) -> dict[str, Any]:
    try:
        dependency_closures = validate_dependency_closure(records, work_id)
        closure = dependency_closures[work_id]
        spec = closure["work_spec"]
        reviews = _reviews_by_kind(closure)
        required = list(spec.get("controls", {}).get("required_review_kinds", []))
        candidate_required = [kind for kind in required if kind != "result"]
        blockers: list[str] = []
        for kind in candidate_required:
            applicable = reviews.get(kind, [])
            if not applicable:
                blockers.append(f"missing_review:{kind}")
            elif any(row["verdict"] == "FATAL" for row in applicable):
                blockers.append(f"fatal_review:{kind}")
        decision = closure["decision"]
        if decision is not None:
            stage = str(decision["disposition"])
        elif any(value.startswith("fatal_review:") for value in blockers):
            stage = "decision_pending"
        elif closure["run_receipts"]:
            result_reviews = reviews.get("result", [])
            receipt_digests = {
                str(row["object_sha256"]) for row in closure["run_receipts"]
            }
            reviewed_digests = {
                str(row["target_sha256"]) for row in result_reviews
            }
            if any(row["verdict"] == "FATAL" for row in result_reviews):
                blockers.append("fatal_review:result")
            stage = (
                "decision_pending"
                if result_reviews and reviewed_digests == receipt_digests
                else "receipt_submitted"
            )
            if reviewed_digests != receipt_digests:
                blockers.append("missing_review:result")
        elif closure["candidate"] is not None:
            work_type = spec.get("gate")
            all_pass = all(
                reviews.get(kind)
                and all(row["verdict"] == "PASS" for row in reviews[kind])
                for kind in candidate_required
            )
            if work_type == "scientific" and all_pass:
                stage = "execution_ready"
            elif work_type == "engineering" and reviews.get("software") and all(
                row["verdict"] == "PASS" for row in reviews["software"]
            ):
                stage = "decision_pending"
            else:
                stage = "candidate_submitted"
        else:
            stage = "registered"
        role, action = _next_role_action(stage, closure, blockers)
        value = {
            "schema_version": SCHEMA_VERSION,
            "work_id": work_id,
            "display_id": spec["display_id"],
            "generation": closure["generation"],
            "work_spec_sha256": spec["object_sha256"],
            "stage": stage,
            "merge_state": closure["merge_state"],
            "blockers": sorted(set(blockers)),
            "next_role": role,
            "next_action": action,
            "scope": dict(spec.get("scope", {})),
            "dependencies": sorted(
                dependency["work_id"]
                for dependency in spec.get("dependencies", [])
                if isinstance(dependency, dict) and isinstance(dependency.get("work_id"), str)
            ),
            "dependency_bindings": sorted(
                (dict(dependency) for dependency in spec.get("dependencies", [])),
                key=lambda dependency: dependency["work_id"],
            ),
            "scheduling": dict(spec.get("controls", {}).get("scheduling", {})),
            "causal_digests": sorted(row["object_sha256"] for row in closure["records"]),
            "launch_context": {
                "candidate_sha256": (
                    closure["candidate"]["object_sha256"] if closure["candidate"] else None
                ),
                "run_receipt_sha256s": sorted(
                    row["object_sha256"] for row in closure["run_receipts"]
                ),
                "decision_sha256": decision["object_sha256"] if decision else None,
            },
        }
        value["projection_sha256"] = sha256_bytes(stable_json_bytes(value))
        return value
    except (WorkObjectError, KeyError, TypeError, ValueError) as exc:
        value = {
            "schema_version": SCHEMA_VERSION,
            "work_id": work_id,
            "stage": "FORENSIC_REQUIRED",
            "merge_state": "forked_or_invalid",
            "blockers": [str(exc)],
            "next_role": "forensic_integrator",
            "next_action": "expand_affected_closure",
            "causal_digests": sorted(
                str(row.get("object_sha256"))
                for row in records
                if row.get("work_id") == work_id and row.get("object_sha256")
            ),
            "launch_context": None,
        }
        value["projection_sha256"] = sha256_bytes(stable_json_bytes(value))
        return value


def parse_time(value: str) -> dt.datetime:
    try:
        parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError) as exc:
        raise WorkObjectError(f"invalid RFC3339 timestamp {value!r}") from exc
    if parsed.tzinfo is None:
        raise WorkObjectError("timestamp lacks timezone")
    return parsed.astimezone(dt.timezone.utc)


def project_activity(
    records: Sequence[Mapping[str, Any]],
    *,
    now: dt.datetime,
    known: Mapping[str, set[str]],
) -> dict[str, Any]:
    """Purely filter an expirable, non-authoritative activity overlay."""

    active: list[dict[str, Any]] = []
    diagnostics: list[dict[str, str]] = []
    now = now.astimezone(dt.timezone.utc)
    for raw in records:
        try:
            record = dict(raw)
            work_id = str(record["work_id"])
            digest = str(record["object_sha256"])
            if work_id not in known or digest not in known[work_id]:
                diagnostics.append({
                    "kind": "unknown_foreign_activity",
                    "work_id": work_id,
                    "object_sha256": digest,
                })
                continue
            if record.get("schema_version") != SCHEMA_VERSION:
                raise WorkObjectError("activity schema_version")
            if record.get("state") not in ACTIVITY_STATES:
                raise WorkObjectError("activity state")
            if not isinstance(record.get("actor"), str) or not record["actor"]:
                raise WorkObjectError("activity actor")
            if not isinstance(record.get("session"), str) or not record["session"]:
                raise WorkObjectError("activity session")
            if parse_time(str(record["expires_at"])) <= now:
                continue
            parse_time(str(record["started_at"]))
            active.append(record)
        except (KeyError, TypeError, WorkObjectError) as exc:
            diagnostics.append({"kind": "malformed_activity", "detail": str(exc)})
    active.sort(key=lambda row: (row["work_id"], row["object_sha256"], row["actor"], row["session"]))
    diagnostics.sort(key=lambda row: stable_json_bytes(row))
    return {"active": active, "diagnostics": diagnostics}


def overlay_activity(projection: Mapping[str, Any], activities: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    value = dict(projection)
    local = [row for row in activities if row.get("work_id") == projection.get("work_id")]
    value["activity"] = sorted(
        (dict(row) for row in local),
        key=lambda row: (str(row.get("object_sha256")), str(row.get("actor")), str(row.get("session"))),
    )
    return value


def scanner_rules_sha256() -> str:
    return sha256_bytes(stable_json_bytes([pattern.pattern for pattern in SECRET_PATTERNS]))


def scan_message(body: str, attachment_metadata: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    material = body + "\n" + stable_json([dict(item) for item in attachment_metadata])
    matches = sorted({pattern.pattern for pattern in SECRET_PATTERNS if pattern.search(material)})
    return {
        "scanner_id": SECRET_SCANNER_ID,
        "scanner_version": 1,
        "rules_sha256": scanner_rules_sha256(),
        "verdict": "FATAL" if matches else "PASS",
        "matched_rule_ids": matches,
    }


def validate_message_semantics(record: Mapping[str, Any]) -> None:
    if len(stable_json_bytes(dict(record))) > MESSAGE_MAX_BYTES:
        raise WorkObjectError("WorkMessage exceeds canonical byte limit")
    payload = record.get("payload")
    if not isinstance(payload, dict):
        raise WorkObjectError("WorkMessage payload is not an object")
    body = payload.get("body")
    if not isinstance(body, str) or len(body.encode("utf-8")) > MESSAGE_BODY_MAX_BYTES:
        raise WorkObjectError("WorkMessage body exceeds UTF-8 byte limit")
    attachments = record.get("attachments", [])
    if not isinstance(attachments, list) or len(attachments) > MESSAGE_MAX_ATTACHMENTS:
        raise WorkObjectError("WorkMessage attachment count exceeds limit")
    total = sum(int(item.get("bytes", -1)) for item in attachments if isinstance(item, dict))
    if total < 0 or total > MESSAGE_MAX_ATTACHMENT_BYTES:
        raise WorkObjectError("WorkMessage declared attachment bytes exceed limit")
    scanner = record.get("scanner")
    expected = scan_message(body, attachments)
    expected_scanned_payload = sha256_bytes(
        stable_json_bytes({"payload": dict(payload), "attachments": attachments})
    )
    if (
        not isinstance(scanner, dict)
        or scanner.get("scanner_id") != expected["scanner_id"]
        or str(scanner.get("scanner_version")) != str(expected["scanner_version"])
        or scanner.get("rules_sha256") != expected["rules_sha256"]
        or scanner.get("scanned_payload_sha256") != expected_scanned_payload
        or scanner.get("verdict") != "PASS"
        or expected["verdict"] != "PASS"
    ):
        raise WorkObjectError("WorkMessage high-confidence secret scan did not PASS")
    attestation = record.get("sender_attestation")
    expected_payload = payload_sha256(payload)
    sender = record.get("sender", {})
    if (
        not isinstance(attestation, dict)
        or attestation.get("payload_sha256") != expected_payload
        or attestation.get("sender_actor_id") != sender.get("actor_id")
        or attestation.get("session_id") != sender.get("session_id")
        or attestation.get("context_sha256") != sender.get("context_sha256")
        or attestation.get("assertion")
        != "bounded_message_metadata_scanned_no_raw_attachments"
    ):
        raise WorkObjectError("WorkMessage sender attestation does not bind payload")


def validate_message_dag(messages: Sequence[Mapping[str, Any]]) -> None:
    by_digest = {str(row["object_sha256"]): row for row in messages}
    depths: dict[str, int] = {}
    visiting: set[str] = set()

    def depth(digest: str) -> int:
        if digest in depths:
            return depths[digest]
        if digest in visiting:
            raise ForensicRequired("WorkMessage reply cycle")
        visiting.add(digest)
        row = by_digest[digest]
        reply = row.get("reply_to_work_message_sha256")
        if reply is None:
            value = 0
        else:
            parent = by_digest.get(str(reply))
            if parent is None or parent.get("work_id") != row.get("work_id"):
                raise ForensicRequired("missing or cross-work WorkMessage reply")
            value = depth(str(reply)) + 1
        visiting.remove(digest)
        depths[digest] = value
        return value

    for digest in by_digest:
        depth(digest)


def validate_message_closure(
    records: Sequence[Mapping[str, Any]], work_id: str
) -> list[dict[str, Any]]:
    messages = [
        dict(row)
        for row in records
        if row.get("work_id") == work_id and row.get("object_type") == "work_message"
    ]
    authority = {
        str(row.get("object_sha256")): row
        for row in records
        if row.get("work_id") == work_id
        and row.get("object_type") in AUTHORITY_OBJECT_TYPES
    }
    message_index = {str(row.get("object_sha256")): row for row in messages}
    if len(message_index) != len(messages):
        raise ForensicRequired("duplicate WorkMessage digest")
    for message in messages:
        if message.get("object_sha256") != object_sha256(message):
            raise WorkObjectError("WorkMessage object digest mismatch")
        validate_message_semantics(message)
        spec = authority.get(str(message.get("work_spec_sha256")))
        if (
            spec is None
            or spec.get("object_type") != "work_spec"
            or spec.get("generation") != message.get("work_spec_generation")
            or spec.get("display_id") != message.get("display_id")
        ):
            raise WorkObjectError("WorkMessage has stale or cross-work WorkSpec binding")
        target_digest = message.get("target_object_sha256")
        if target_digest is not None:
            target = authority.get(str(target_digest)) or message_index.get(str(target_digest))
            if target is None or target.get("work_id") != work_id:
                raise WorkObjectError("WorkMessage target is absent or cross-work")
    validate_message_dag(messages)
    return messages


def list_messages(
    records: Sequence[Mapping[str, Any]],
    work_id: str,
    *,
    after: str | None = None,
) -> list[dict[str, Any]]:
    messages = validate_message_closure(records, work_id)
    by_digest = {row["object_sha256"]: row for row in messages}
    depths: dict[str, int] = {}

    def depth(row: Mapping[str, Any]) -> int:
        digest = str(row["object_sha256"])
        if digest not in depths:
            reply = row.get("reply_to_work_message_sha256")
            depths[digest] = 0 if reply is None else depth(by_digest[str(reply)]) + 1
        return depths[digest]

    messages.sort(key=lambda row: (depth(row), row["object_sha256"]))
    if after is None:
        return messages
    positions = {row["object_sha256"]: index for index, row in enumerate(messages)}
    if after not in positions:
        raise WorkObjectError("--after does not name a WorkMessage in this work-local DAG")
    return messages[positions[after] + 1 :]


def project_all(records: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    work_ids = sorted({str(row["work_id"]) for row in records if row.get("object_type") == "work_spec"})
    projections = [project_work(records, work_id) for work_id in work_ids]
    by_display: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for projection in projections:
        display_id = projection.get("display_id")
        if isinstance(display_id, str):
            by_display[display_id].append(projection)
    for display_id, duplicates in by_display.items():
        if len(duplicates) <= 1:
            continue
        for projection in duplicates:
            projection.update({
                "stage": "FORENSIC_REQUIRED",
                "merge_state": "duplicate_display_id",
                "blockers": [f"duplicate display_id: {display_id}"],
                "next_role": "forensic_integrator",
                "next_action": "expand_affected_closure",
                "launch_context": None,
            })
            projection.pop("projection_sha256", None)
            projection["projection_sha256"] = sha256_bytes(stable_json_bytes(projection))
    return projections


def display_id_conflicts(
    root: Path,
    work_id: str,
    display_id: str,
    *,
    verify_git: bool = True,
) -> list[str]:
    """Fail-closed scan of every WorkSpec leaf for the global display namespace."""

    store = root / OBJECT_ROOT_RELATIVE
    try:
        store_info = store.lstat()
    except FileNotFoundError:
        return []
    except OSError as exc:
        raise ForensicRequired(f"cannot inspect v2 object root: {exc}") from exc
    if not stat.S_ISDIR(store_info.st_mode):
        raise ForensicRequired("v2 object root is not a regular directory")
    conflicts: set[str] = set()
    try:
        work_dirs = sorted(store.iterdir())
    except OSError as exc:
        raise ForensicRequired(f"cannot enumerate v2 object root: {exc}") from exc
    work_specs: list[dict[str, Any]] = []
    for work_dir in work_dirs:
        try:
            work_info = work_dir.lstat()
        except OSError as exc:
            raise ForensicRequired(
                f"cannot inspect work-object namespace {work_dir.name!r}: {exc}"
            ) from exc
        if (
            WORK_ID_RE.fullmatch(work_dir.name) is None
            or not stat.S_ISDIR(work_info.st_mode)
        ):
            raise ForensicRequired(f"invalid work-object namespace {work_dir.name!r}")
        spec_dir = work_dir / "work_spec"
        try:
            spec_info = spec_dir.lstat()
        except FileNotFoundError:
            continue
        except OSError as exc:
            raise ForensicRequired(
                f"cannot inspect WorkSpec namespace for {work_dir.name}: {exc}"
            ) from exc
        if not stat.S_ISDIR(spec_info.st_mode):
            raise ForensicRequired(f"unsafe WorkSpec namespace for {work_dir.name}")
        try:
            spec_paths = sorted(spec_dir.iterdir())
        except OSError as exc:
            raise ForensicRequired(
                f"cannot enumerate WorkSpec namespace for {work_dir.name}: {exc}"
            ) from exc
        for path in spec_paths:
            try:
                info = path.lstat()
            except OSError as exc:
                raise ForensicRequired(
                    f"cannot inspect WorkSpec leaf {path.relative_to(root)}: {exc}"
                ) from exc
            if (
                not stat.S_ISREG(info.st_mode)
                or info.st_nlink != 1
                or re.fullmatch(r"[0-9a-f]{64}\.json", path.name) is None
            ):
                raise ForensicRequired(f"unsafe WorkSpec leaf {path.relative_to(root)}")
            try:
                value = validate_record(
                    root,
                    read_stable_json_no_follow(
                        root, PurePosixPath(path.relative_to(root).as_posix())
                    ),
                )
            except WorkObjectError as exc:
                raise ForensicRequired(
                    f"invalid WorkSpec shard {path.relative_to(root)}: {exc}"
                ) from exc
            if (
                value.get("object_type") != "work_spec"
                or value.get("work_id") != work_dir.name
                or root / object_relative_path(value) != path
            ):
                raise ForensicRequired(f"WorkSpec transplant at {path.relative_to(root)}")
            work_specs.append(value)
            if work_dir.name != work_id and value.get("display_id") == display_id:
                conflicts.add(str(value["work_id"]))
    if verify_git:
        validate_introductions_batch(root, work_specs)
    return sorted(conflicts)


def work_context(records: Sequence[Mapping[str, Any]], work_id: str) -> dict[str, Any]:
    projection = project_work(records, work_id)
    if projection["stage"] == "FORENSIC_REQUIRED":
        raise ForensicRequired("cannot build launch context from forensic-required closure")
    closure = validate_dependency_closure(records, work_id)[work_id]
    bundle = {
        "schema_version": SCHEMA_VERSION,
        "work_id": work_id,
        "projection": projection,
        "work_spec": closure["work_spec"],
        "candidate": closure["candidate"],
        "run_receipts": closure["run_receipts"],
        "reviews": closure["reviews"],
        "decision": closure["decision"],
    }
    bundle["context_sha256"] = sha256_bytes(stable_json_bytes(bundle))
    return bundle


@_git_snapshot_operation
def check_work(
    root: Path,
    work_id: str,
    *,
    object_sha: str | None = None,
    verify_git: bool = True,
) -> dict[str, Any]:
    records = load_affected_objects(root, work_id, verify_git=verify_git)
    checked_records = list(records)
    if object_sha is not None:
        selected = [row for row in checked_records if row["object_sha256"] == object_sha]
        if not selected:
            messages = load_messages(
                root, work_id, verify_git=verify_git, require_active=False
            )
            validate_message_closure([*records, *messages], work_id)
            checked_records.extend(messages)
            selected = [
                row for row in messages if row["object_sha256"] == object_sha
            ]
        if len(selected) != 1:
            raise WorkObjectError(f"object {object_sha} is absent or ambiguous")
    if verify_git:
        validate_git_causality(root, records)
    projection = project_work(records, work_id)
    if projection.get("stage") != "FORENSIC_REQUIRED":
        conflicts = display_id_conflicts(
            root,
            work_id,
            str(projection.get("display_id")),
            verify_git=verify_git,
        )
        if conflicts:
            projection.update({
                "stage": "FORENSIC_REQUIRED",
                "merge_state": "duplicate_display_id",
                "blockers": [f"duplicate display_id in work ids: {conflicts}"],
                "next_role": "forensic_integrator",
                "next_action": "expand_affected_closure",
                "launch_context": None,
            })
            projection.pop("projection_sha256", None)
            projection["projection_sha256"] = sha256_bytes(
                stable_json_bytes(projection)
            )
    return {
        "schema_version": SCHEMA_VERSION,
        "work_id": work_id,
        "object_sha256": object_sha,
        "object_count": len(checked_records),
        "projection": projection,
        "verdict": "FORENSIC_REQUIRED" if projection["stage"] == "FORENSIC_REQUIRED" else "PASS",
    }


__all__ = [
    "ACTIVITY_STATES",
    "AUTHORITY_OBJECT_TYPES",
    "DECISION_DISPOSITIONS",
    "ForensicRequired",
    "MESSAGE_BODY_MAX_BYTES",
    "MESSAGE_MAX_BYTES",
    "OBJECT_TYPES",
    "REVIEW_KINDS",
    "REVIEW_VERDICTS",
    "SCHEMA_VERSION",
    "STAGES",
    "WorkObjectError",
    "activation_available",
    "check_work",
    "list_messages",
    "load_activation",
    "load_objects",
    "object_relative_path",
    "mutation_census_v1",
    "enforce_publication_mutation_v1",
    "git_validation_snapshot",
    "object_sha256",
    "overlay_activity",
    "parse_json_bytes",
    "project_activity",
    "project_all",
    "project_work",
    "publish_bytes_no_replace",
    "publish_object",
    "scan_message",
    "schema_errors",
    "seal_object",
    "stable_json",
    "stable_json_bytes",
    "validate_closure",
    "validate_introductions",
    "validate_message_dag",
    "validate_message_semantics",
    "validate_record",
    "work_context",
]
