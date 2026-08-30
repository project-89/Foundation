#!/usr/bin/env python3
"""Independent recomputing verifier for prepared CLR transaction candidates.

This module intentionally does not import the producer.  It reparses the raw
task and precommit, reconstructs every selector/action/CLR field transition
with its own exact-arithmetic implementation, and compares the whole receipt.
Changing trace booleans, field values, or a self-recomputed receipt hash does
not help: the independently reconstructed object must still match.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any, Mapping, Sequence


TASK_SCHEMA = "osr-prepared-clr-task-v1"
PRECOMMIT_SCHEMA = "osr-prepared-clr-precommit-v1"
MANIFEST_SCHEMA = "osr-prepared-clr-implementation-manifest-v1"
CUSTODY_SCHEMA = "osr-prepared-clr-authority-v1"
CANDIDATE_SCHEMA = "osr-prepared-clr-candidate-v1"
RECEIPT_SCHEMA = "osr-prepared-clr-receipt-v1"
ALGORITHM_ID = "phase39-z4-bare-clr-operator-split-v1"
RADIUS_RULE_ID = "8/(2*R0(2)-1)"
SELECTOR_METRIC = "abs(target-readout);max;declared-tie-order"
CLAIM_SCOPE = (
    "deterministic prospective operator-split candidate; no event occurrence, "
    "joint Markov law, cylinder probability, runtimeReceipt, or emergent target/controller claim"
)
MANIFEST_CLAIM_SCOPE = (
    "source-bound deterministic preparer and independent verifier; local git ancestry binds "
    "the task precommit before the implementation commit but supplies no external timestamp"
)
REQUIRED_BINDINGS = {
    "experiments/lm_core/runtime_prepared_transaction/README.md",
    "experiments/lm_core/runtime_prepared_transaction/__init__.py",
    "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.json",
    "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.precommit.json",
    "experiments/lm_core/runtime_prepared_transaction/prepare.py",
    "experiments/lm_core/runtime_prepared_transaction/verify.py",
    "experiments/lm_core/tests/test_runtime_prepared_transaction.py",
}
TASK_REL = "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.json"
PRECOMMIT_REL = (
    "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.precommit.json"
)
MANIFEST_REL = "experiments/lm_core/runtime_prepared_transaction/implementation_manifest.json"
AUTHORITY_REL = "experiments/lm_core/runtime_prepared_transaction/authority.json"
PREPARE_REL = "experiments/lm_core/runtime_prepared_transaction/prepare.py"
VERIFY_REL = "experiments/lm_core/runtime_prepared_transaction/verify.py"
IMPLEMENTATION_ONLY_PATHS = (REQUIRED_BINDINGS - {TASK_REL, PRECOMMIT_REL}) | {MANIFEST_REL}
INT_RE = re.compile(r"^(?:0|-?[1-9][0-9]*)$")
ID_RE = re.compile(r"^[a-z][a-z0-9_]*$")


class VerificationError(ValueError):
    pass


@dataclass(frozen=True)
class Custody:
    manifest_sha256: str
    authority_sha256: str
    precommit_commit: str
    implementation_commit: str
    repository_head: str
    task_raw: bytes
    precommit_raw: bytes


def _unique(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise VerificationError(f"duplicate JSON key: {key!r}")
        out[key] = value
    return out


def _no_float(token: str) -> object:
    raise VerificationError(f"float/exponential forbidden: {token!r}")


def _no_constant(token: str) -> object:
    raise VerificationError(f"non-finite constant forbidden: {token!r}")


def stable(value: object) -> bytes:
    try:
        return (
            json.dumps(
                value,
                allow_nan=False,
                ensure_ascii=True,
                separators=(",", ":"),
                sort_keys=True,
            )
            + "\n"
        ).encode("ascii")
    except (TypeError, ValueError) as exc:
        raise VerificationError(f"not canonical JSON data: {exc}") from exc


def load(raw: bytes, label: str) -> dict[str, Any]:
    if raw.startswith(b"\xef\xbb\xbf"):
        raise VerificationError(f"{label}: BOM forbidden")
    try:
        text = raw.decode("ascii")
        value = json.loads(
            text,
            object_pairs_hook=_unique,
            parse_float=_no_float,
            parse_constant=_no_constant,
        )
    except VerificationError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise VerificationError(f"{label}: invalid JSON: {exc}") from exc
    if not isinstance(value, dict) or stable(value) != raw:
        raise VerificationError(f"{label}: not a canonical one-line object with one final LF")
    return value


def keys(value: Mapping[str, Any], wanted: set[str], label: str) -> None:
    if set(value) != wanted:
        raise VerificationError(
            f"{label}: keys differ missing={sorted(wanted-set(value))} unknown={sorted(set(value)-wanted)}"
        )


def integer_string(value: object, label: str) -> int:
    if not isinstance(value, str) or not INT_RE.fullmatch(value):
        raise VerificationError(f"{label}: noncanonical integer string")
    return int(value)


def rat(value: object, label: str) -> Fraction:
    if not isinstance(value, dict):
        raise VerificationError(f"{label}: rational must be an object")
    keys(value, {"d", "n"}, label)
    numerator = integer_string(value["n"], f"{label}.n")
    denominator = integer_string(value["d"], f"{label}.d")
    if denominator <= 0 or math.gcd(abs(numerator), denominator) != 1:
        raise VerificationError(f"{label}: rational must be reduced with positive denominator")
    if numerator == 0 and denominator != 1:
        raise VerificationError(f"{label}: zero denominator spelling is noncanonical")
    return Fraction(numerator, denominator)


def rat_json(value: Fraction) -> dict[str, str]:
    return {"d": str(value.denominator), "n": str(value.numerator)}


def trim(poly: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    values = list(poly or (Fraction(0),))
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


def pconst(value: Fraction | int) -> tuple[Fraction, ...]:
    return (Fraction(value),)


def padd(left: tuple[Fraction, ...], right: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    size = max(len(left), len(right))
    return trim(tuple(
        (left[i] if i < len(left) else Fraction(0))
        + (right[i] if i < len(right) else Fraction(0))
        for i in range(size)
    ))


def pneg(value: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return trim(tuple(-item for item in value))


def psub(left: tuple[Fraction, ...], right: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return padd(left, pneg(right))


def pmul(left: tuple[Fraction, ...], right: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(tuple(out))


def pscale(value: tuple[Fraction, ...], scalar: Fraction | int) -> tuple[Fraction, ...]:
    return trim(tuple(Fraction(scalar) * item for item in value))


def poly_json(value: tuple[Fraction, ...]) -> dict[str, object]:
    return {"basis": "rho2", "coefficients": [rat_json(item) for item in trim(value)]}


def const_poly(value: tuple[Fraction, ...], label: str) -> Fraction:
    value = trim(value)
    if len(value) != 1:
        raise VerificationError(f"{label}: symbolic selector comparison is outside v1")
    return value[0]


def require_int(value: object, label: str, lo: int, hi: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not lo <= value <= hi:
        raise VerificationError(f"{label}: expected integer in [{lo},{hi}]")
    return value


def parse_edge(value: object, n: int, label: str) -> tuple[int, int]:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+-[0-9]+", value):
        raise VerificationError(f"{label}: invalid edge")
    left, right = (int(part) for part in value.split("-"))
    if not (0 <= left < right < n) or value != f"{left}-{right}":
        raise VerificationError(f"{label}: edge must be canonical with i<j")
    return left, right


def edge_text(edge: tuple[int, int]) -> str:
    return f"{edge[0]}-{edge[1]}"


def parse_task(value: dict[str, Any]) -> dict[str, Any]:
    keys(
        value,
        {
            "algorithm_id", "clr", "dyadic_level", "initial_coupling",
            "initial_phase", "iterations", "masks", "n", "phase_actions",
            "phase_count", "schema_id", "selector", "tasks",
        },
        "task",
    )
    if value["schema_id"] != TASK_SCHEMA or value["algorithm_id"] != ALGORITHM_ID:
        raise VerificationError("unsupported task schema/algorithm")
    n = require_int(value["n"], "task.n", 4, 4)
    require_int(value["dyadic_level"], "task.dyadic_level", 0, 0)
    phase_count = require_int(value["phase_count"], "task.phase_count", 4, 4)
    iterations = require_int(value["iterations"], "task.iterations", 2, 2)
    phase_value = value["initial_phase"]
    if not isinstance(phase_value, list) or len(phase_value) != n:
        raise VerificationError("initial_phase must have four entries")
    phase = tuple(require_int(item, f"phase[{i}]", 0, 3) for i, item in enumerate(phase_value))

    coupling = value["initial_coupling"]
    if not isinstance(coupling, list):
        raise VerificationError("initial_coupling must be a list")
    expected = [(i, j) for i in range(n) for j in range(i + 1, n)]
    field: dict[tuple[int, int], tuple[Fraction, ...]] = {}
    order: list[tuple[int, int]] = []
    for i, row in enumerate(coupling):
        if not isinstance(row, dict):
            raise VerificationError("coupling row must be object")
        keys(row, {"edge", "value"}, f"coupling[{i}]")
        edge = parse_edge(row["edge"], n, f"coupling[{i}].edge")
        if edge in field:
            raise VerificationError("duplicate coupling edge")
        field[edge] = pconst(rat(row["value"], f"coupling[{i}].value"))
        order.append(edge)
    if order != expected:
        raise VerificationError("coupling must be complete lexicographic upper triangle")

    mask_rows = value["masks"]
    if not isinstance(mask_rows, list) or len(mask_rows) != 2:
        raise VerificationError("exactly two masks required")
    masks: dict[str, tuple[tuple[int, int], ...]] = {}
    addresses: list[str] = []
    for i, row in enumerate(mask_rows):
        if not isinstance(row, dict):
            raise VerificationError("mask row must be object")
        keys(row, {"address_id", "edges"}, f"masks[{i}]")
        address = row["address_id"]
        if not isinstance(address, str) or not ID_RE.fullmatch(address) or address in masks:
            raise VerificationError("invalid/duplicate address_id")
        edge_values = row["edges"]
        if not isinstance(edge_values, list) or not edge_values:
            raise VerificationError("mask edges must be nonempty")
        parsed = tuple(parse_edge(item, n, f"masks[{i}].edges") for item in edge_values)
        if list(parsed) != sorted(set(parsed)):
            raise VerificationError("mask edges must be unique and sorted")
        masks[address] = parsed
        addresses.append(address)

    targets: dict[str, Fraction] = {}
    task_rows = value["tasks"]
    if not isinstance(task_rows, list) or len(task_rows) != 2:
        raise VerificationError("tasks must match masks")
    for i, row in enumerate(task_rows):
        if not isinstance(row, dict):
            raise VerificationError("task row must be object")
        keys(row, {"address_id", "desired_readout"}, f"tasks[{i}]")
        if row["address_id"] != addresses[i]:
            raise VerificationError("task order must match mask order")
        targets[addresses[i]] = rat(row["desired_readout"], f"tasks[{i}].desired_readout")

    actions: dict[str, tuple[int, int]] = {}
    action_rows = value["phase_actions"]
    if not isinstance(action_rows, list) or len(action_rows) != 2:
        raise VerificationError("phase actions must match masks")
    for i, row in enumerate(action_rows):
        if not isinstance(row, dict):
            raise VerificationError("action row must be object")
        keys(row, {"address_id", "destination", "site"}, f"phase_actions[{i}]")
        if row["address_id"] != addresses[i]:
            raise VerificationError("action order must match mask order")
        actions[addresses[i]] = (
            require_int(row["site"], "action.site", 0, 3),
            require_int(row["destination"], "action.destination", 0, 3),
        )

    selector = value["selector"]
    if not isinstance(selector, dict):
        raise VerificationError("selector must be object")
    keys(selector, {"metric", "tie_order"}, "selector")
    if selector["metric"] != SELECTOR_METRIC or selector["tie_order"] != addresses:
        raise VerificationError("unsupported selector/tie order")
    clr = value["clr"]
    if not isinstance(clr, dict):
        raise VerificationError("clr must be object")
    keys(clr, {"eta", "euler_step", "radius_rule"}, "clr")
    if clr["radius_rule"] != RADIUS_RULE_ID:
        raise VerificationError("unsupported radius rule")
    return {
        "actions": actions,
        "addresses": tuple(addresses),
        "eta": rat(clr["eta"], "clr.eta"),
        "field": field,
        "iterations": iterations,
        "masks": masks,
        "phase": phase,
        "step": rat(clr["euler_step"], "clr.euler_step"),
        "targets": targets,
    }


def check_precommit(value: dict[str, Any], task_raw: bytes) -> None:
    keys(value, {"artifact_id", "commitment_scope", "input_bytes", "input_sha256", "schema_id"}, "precommit")
    if value["schema_id"] != PRECOMMIT_SCHEMA:
        raise VerificationError("unsupported precommit schema")
    digest = hashlib.sha256(task_raw).hexdigest()
    artifact = hashlib.sha256(b"osr-prepared-clr-task-v1\0" + task_raw).hexdigest()
    if value["artifact_id"] != f"ptask-{artifact}" or value["input_sha256"] != digest:
        raise VerificationError("precommit does not bind task")
    if value["input_bytes"] != len(task_raw):
        raise VerificationError("precommit byte count mismatch")
    if value["commitment_scope"] != "prospective-task-controller-binding-only-no-chronology-claim":
        raise VerificationError("unsupported commitment scope")


def safe_file(root: Path, relative: object, label: str) -> Path:
    if not isinstance(relative, str) or not relative or relative.startswith("/"):
        raise VerificationError(f"{label}: path must be repository-relative")
    parts = Path(relative).parts
    if any(part in {"", ".", ".."} for part in parts):
        raise VerificationError(f"{label}: unsafe path")
    root_real = root.resolve(strict=True)
    cursor = root
    for part in parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise VerificationError(f"{label}: symlink traversal")
    try:
        result = root.joinpath(*parts).resolve(strict=True)
        result.relative_to(root_real)
    except (FileNotFoundError, ValueError) as exc:
        raise VerificationError(f"{label}: missing/escaping path") from exc
    if not result.is_file():
        raise VerificationError(f"{label}: not a regular file")
    return result


def git_run(root: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    environment = {
        key: value for key, value in os.environ.items() if not key.startswith("GIT_")
    }
    environment["GIT_NO_REPLACE_OBJECTS"] = "1"
    try:
        return subprocess.run(
            ["git", "--no-replace-objects", *args],
            cwd=root,
            check=False,
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except OSError as exc:
        raise VerificationError(f"cannot inspect git custody: {exc}") from exc


def git_tree_entry(root: Path, commit: str, path: str) -> bytes | None:
    result = git_run(root, "ls-tree", "-z", "--full-tree", commit, "--", path)
    if result.returncode != 0:
        raise VerificationError(
            f"cannot inspect committed path {path!r}; incomplete/corrupt history"
        )
    rows = [row for row in result.stdout.split(b"\0") if row]
    if not rows:
        return None
    if len(rows) != 1 or b"\t" not in rows[0] or rows[0].split(b"\t", 1)[1] != path.encode():
        raise VerificationError(f"ambiguous committed path lookup: {path!r}")
    return rows[0]


def git_show(root: Path, commit: str, path: str) -> bytes | None:
    if git_tree_entry(root, commit, path) is None:
        return None
    result = git_run(root, "show", f"{commit}:{path}")
    if result.returncode != 0:
        raise VerificationError(f"committed path exists but is unreadable: {path!r}")
    return result.stdout


def strict_ancestor(root: Path, older: str, newer: str, label: str) -> None:
    if older == newer:
        raise VerificationError(f"{label}: equality is not strict ancestry")
    result = git_run(root, "merge-base", "--is-ancestor", older, newer)
    if result.returncode != 0:
        raise VerificationError(
            f"{label}: ancestry unavailable/false; complete git history required"
        )


def verify_manifest(
    raw: bytes,
    root: Path,
    *,
    expected_entrypoint: str | None = None,
) -> str:
    value = load(raw, "implementation manifest")
    keys(value, {"algorithm_id", "bindings", "claim_scope", "precommit_commit", "schema_id"}, "implementation manifest")
    if value["schema_id"] != MANIFEST_SCHEMA or value["algorithm_id"] != ALGORITHM_ID:
        raise VerificationError("unsupported implementation manifest")
    if value["claim_scope"] != MANIFEST_CLAIM_SCOPE:
        raise VerificationError("implementation manifest claim scope drift")
    commit = value["precommit_commit"]
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise VerificationError("invalid precommit commit")
    if git_run(root, "cat-file", "-e", f"{commit}^{{commit}}").returncode != 0:
        raise VerificationError(
            "manifest precommit commit unavailable; complete git history required"
        )
    rows = value["bindings"]
    if not isinstance(rows, list):
        raise VerificationError("manifest bindings must be list")
    observed: list[str] = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise VerificationError("manifest binding must be object")
        keys(row, {"bytes", "path", "sha256"}, f"binding[{index}]")
        path = row["path"]
        candidate = safe_file(root, path, f"binding[{index}]")
        if path in observed:
            raise VerificationError("duplicate manifest binding")
        observed.append(path)
        data = candidate.read_bytes()
        if row["bytes"] != len(data) or row["sha256"] != hashlib.sha256(data).hexdigest():
            raise VerificationError(f"manifest source drift: {path}")
    if observed != sorted(REQUIRED_BINDINGS):
        raise VerificationError("manifest does not bind exact required path set")
    if expected_entrypoint is not None:
        expected = safe_file(root, expected_entrypoint, "executing entrypoint")
        if Path(__file__).resolve(strict=True) != expected:
            raise VerificationError(
                "executing verifier is not the manifest-bound repository verify.py"
            )
    return hashlib.sha256(raw).hexdigest()


def verify_custody(
    manifest_raw: bytes,
    authority_raw: bytes,
    root: Path,
    *,
    expected_entrypoint: str,
) -> Custody:
    root = root.resolve(strict=True)
    top_level = git_run(root, "rev-parse", "--show-toplevel")
    if top_level.returncode != 0 or Path(
        top_level.stdout.decode("utf-8", errors="strict").strip()
    ).resolve(strict=True) != root:
        raise VerificationError("custody root is not exact git worktree root")
    shallow = git_run(root, "rev-parse", "--is-shallow-repository")
    if shallow.returncode != 0 or shallow.stdout.strip() != b"false":
        raise VerificationError("custody requires complete non-shallow git history")
    manifest_path = safe_file(root, MANIFEST_REL, "canonical manifest")
    authority_path = safe_file(root, AUTHORITY_REL, "canonical authority")
    if manifest_raw != manifest_path.read_bytes() or authority_raw != authority_path.read_bytes():
        raise VerificationError("caller custody bytes differ from canonical repository custody")
    manifest_sha = verify_manifest(
        manifest_raw, root, expected_entrypoint=expected_entrypoint
    )
    manifest = load(manifest_raw, "implementation manifest")
    authority = load(authority_raw, "authority")
    keys(
        authority,
        {
            "algorithm_id", "implementation_commit", "implementation_manifest_bytes",
            "implementation_manifest_sha256", "precommit_commit", "schema_id",
        },
        "authority",
    )
    if authority["schema_id"] != CUSTODY_SCHEMA or authority["algorithm_id"] != ALGORITHM_ID:
        raise VerificationError("unsupported authority")
    precommit_commit = authority["precommit_commit"]
    implementation_commit = authority["implementation_commit"]
    if not isinstance(precommit_commit, str) or not re.fullmatch(r"[0-9a-f]{40}", precommit_commit):
        raise VerificationError("invalid authority precommit commit")
    if not isinstance(implementation_commit, str) or not re.fullmatch(
        r"[0-9a-f]{40}", implementation_commit
    ):
        raise VerificationError("invalid authority implementation commit")
    if precommit_commit != manifest["precommit_commit"]:
        raise VerificationError("authority/manifest precommit mismatch")
    if authority["implementation_manifest_bytes"] != len(manifest_raw) or authority[
        "implementation_manifest_sha256"
    ] != manifest_sha:
        raise VerificationError("authority does not pin manifest")
    head_result = git_run(root, "rev-parse", "HEAD")
    if head_result.returncode != 0:
        raise VerificationError("cannot resolve HEAD")
    head = head_result.stdout.decode("ascii").strip()
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        raise VerificationError("invalid full HEAD")
    strict_ancestor(root, precommit_commit, implementation_commit, "task precommit")
    strict_ancestor(root, implementation_commit, head, "implementation authority")
    task_raw = (root / TASK_REL).read_bytes()
    precommit_raw = (root / PRECOMMIT_REL).read_bytes()
    if git_show(root, precommit_commit, TASK_REL) != task_raw:
        raise VerificationError("precommit task bytes mismatch")
    if git_show(root, precommit_commit, PRECOMMIT_REL) != precommit_raw:
        raise VerificationError("precommit record bytes mismatch")
    for path in sorted(IMPLEMENTATION_ONLY_PATHS):
        if git_show(root, precommit_commit, path) is not None:
            raise VerificationError(f"implementation path existed at precommit: {path}")
    if git_show(root, implementation_commit, AUTHORITY_REL) is not None:
        raise VerificationError("authority must postdate implementation")
    if git_show(root, implementation_commit, MANIFEST_REL) != manifest_raw:
        raise VerificationError("implementation commit manifest mismatch")
    for path in sorted(REQUIRED_BINDINGS):
        current = (root / path).read_bytes()
        if git_show(root, implementation_commit, path) != current:
            raise VerificationError(f"authority implementation source mismatch: {path}")
        if git_show(root, head, path) != current:
            raise VerificationError(f"current source uncommitted at HEAD: {path}")
    if git_show(root, head, MANIFEST_REL) != manifest_raw:
        raise VerificationError("manifest uncommitted at HEAD")
    if git_show(root, head, AUTHORITY_REL) != authority_raw:
        raise VerificationError("authority uncommitted at HEAD")
    check_precommit(load(precommit_raw, "precommit"), task_raw)
    return Custody(
        manifest_sha256=manifest_sha,
        authority_sha256=hashlib.sha256(authority_raw).hexdigest(),
        precommit_commit=precommit_commit,
        implementation_commit=implementation_commit,
        repository_head=head,
        task_raw=task_raw,
        precommit_raw=precommit_raw,
    )


def field_json(field: Mapping[tuple[int, int], tuple[Fraction, ...]]) -> list[dict[str, object]]:
    return [{"edge": edge_text(edge), "value": poly_json(field[edge])} for edge in sorted(field)]


def field_hash(field: Mapping[tuple[int, int], tuple[Fraction, ...]]) -> str:
    return hashlib.sha256(stable(field_json(field))).hexdigest()


def state_json(phase: Sequence[int], field: Mapping[tuple[int, int], tuple[Fraction, ...]]) -> dict[str, object]:
    return {"coupling": field_json(field), "coupling_sha256": field_hash(field), "phase": list(phase)}


def readout(field: Mapping[tuple[int, int], tuple[Fraction, ...]], edges: Sequence[tuple[int, int]]) -> tuple[Fraction, ...]:
    result = pconst(0)
    for edge in edges:
        result = padd(result, pscale(field[edge], 2))
    return result


def choose(model: Mapping[str, Any], field: Mapping[tuple[int, int], tuple[Fraction, ...]]) -> tuple[str, dict[str, object]]:
    rows: list[dict[str, object]] = []
    scored: list[tuple[Fraction, int, str]] = []
    for rank, address in enumerate(model["addresses"]):
        seen = readout(field, model["masks"][address])
        error = psub(pconst(model["targets"][address]), seen)
        residual = abs(const_poly(error, f"selector.{address}"))
        rows.append({
            "abs_residual": rat_json(residual),
            "address_id": address,
            "error": poly_json(error),
            "readout": poly_json(seen),
            "target": rat_json(model["targets"][address]),
            "tie_rank": rank,
        })
        scored.append((residual, -rank, address))
    selected = max(scored)[2]
    top = max(item[0] for item in scored)
    tied = [address for residual, _rank, address in scored if residual == top]
    return selected, {
        "candidates": rows,
        "selected_address": selected,
        "tie_branch": len(tied) > 1,
        "tied_maxima": tied,
    }


def move(phase: Sequence[int], action: tuple[int, int]) -> tuple[tuple[int, ...], dict[str, object]]:
    site, destination = action
    source = phase[site]
    proposed = list(phase)
    proposed[site] = destination
    changed = [i for i, pair in enumerate(zip(phase, proposed)) if pair[0] != pair[1]]
    if changed != [site]:
        raise VerificationError("diagonal/wrong-site action")
    if (destination - source) % 4 == 1:
        direction = "forward"
    elif (source - destination) % 4 == 1:
        direction = "backward"
    else:
        raise VerificationError("non-neighbor action")
    return tuple(proposed), {
        "changed_site": site,
        "destination": destination,
        "direction": direction,
        "nearest_neighbor_guard": "accepted",
        "proposed_phase": proposed,
        "source": source,
    }


def alignment(phase: Sequence[int], edge: tuple[int, int]) -> int:
    return {0: 1, 1: 0, 2: -1, 3: 0}[(phase[edge[0]] - phase[edge[1]]) % 4]


def drift(model: Mapping[str, Any], c: int, k: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    inverse_radius = (Fraction(-1, 8), Fraction(1, 4))
    if c == 0:
        bessel = pconst(0)
    elif trim(k) == pconst(2):
        bessel = pscale((Fraction(0), Fraction(1)), c)
    else:
        raise VerificationError("unsupported nonzero c*R0(K)")
    return pscale(psub(bessel, pmul(pscale(k, 2), inverse_radius)), model["eta"])


def write_mask(model: Mapping[str, Any], phase: Sequence[int], field: Mapping[tuple[int, int], tuple[Fraction, ...]], address: str) -> tuple[dict[tuple[int, int], tuple[Fraction, ...]], list[dict[str, object]]]:
    out = dict(field)
    rows: list[dict[str, object]] = []
    for edge in model["masks"][address]:
        before = out[edge]
        c = alignment(phase, edge)
        delta = drift(model, c, before)
        after = padd(before, pscale(delta, model["step"]))
        out[edge] = after
        rows.append({
            "alignment": c,
            "changed": after != before,
            "drift": poly_json(delta),
            "edge": edge_text(edge),
            "post_k": poly_json(after),
            "pre_k": poly_json(before),
        })
    return out, rows


def reconstruct_candidate(task_raw: bytes, precommit_raw: bytes, manifest_sha: str) -> dict[str, Any]:
    task_value = load(task_raw, "task")
    model = parse_task(task_value)
    precommit = load(precommit_raw, "precommit")
    check_precommit(precommit, task_raw)
    if not re.fullmatch(r"[0-9a-f]{64}", manifest_sha):
        raise VerificationError("invalid implementation manifest SHA")
    phase = model["phase"]
    field = model["field"]
    stages: list[dict[str, object]] = []
    for index in range(model["iterations"]):
        address, selection = choose(model, field)
        post_phase, action = move(phase, model["actions"][address])
        post_field, writes = write_mask(model, post_phase, field, address)
        stage: dict[str, object] = {
            "action": action,
            "index": index,
            "post_state": state_json(post_phase, post_field),
            "pre_state": state_json(phase, field),
            "selection": selection,
            "writes": writes,
        }
        if index + 1 < model["iterations"]:
            _address, next_selection = choose(model, post_field)
            stage["next_selection"] = next_selection
        else:
            stage["next_selection"] = {"status": "not_evaluated_terminal"}
        stages.append(stage)
        phase, field = post_phase, post_field
    body: dict[str, Any] = {
        "algorithm_id": ALGORITHM_ID,
        "claim_scope": CLAIM_SCOPE,
        "final_state": state_json(phase, field),
        "implementation_binding": {"claimed_manifest_sha256": manifest_sha},
        "input_binding": {
            "artifact_id": precommit["artifact_id"],
            "bytes": len(task_raw),
            "precommit_sha256": hashlib.sha256(precommit_raw).hexdigest(),
            "sha256": hashlib.sha256(task_raw).hexdigest(),
        },
        "schema_id": CANDIDATE_SCHEMA,
        "stages": stages,
        "status": "candidate_unsealed",
        "symbolic_basis": {
            "atom": "rho2",
            "interpretation": "Foundation.Rung0.Bessel.R0 2",
            "no_numeric_approximation": True,
        },
    }
    return {**body, "candidate_sha256": hashlib.sha256(stable(body)).hexdigest()}


def verify_candidate(
    task_raw: bytes,
    precommit_raw: bytes,
    candidate_raw: bytes,
    manifest_sha: str,
) -> dict[str, Any]:
    candidate = load(candidate_raw, "candidate")
    if "candidate_sha256" not in candidate:
        raise VerificationError("candidate_sha256 missing")
    supplied_hash = candidate["candidate_sha256"]
    body = {key: value for key, value in candidate.items() if key != "candidate_sha256"}
    if supplied_hash != hashlib.sha256(stable(body)).hexdigest():
        raise VerificationError("candidate self-hash mismatch")
    expected = reconstruct_candidate(task_raw, precommit_raw, manifest_sha)
    if candidate != expected:
        raise VerificationError("candidate differs from independent recomputation")
    return {
        "input_sha256": hashlib.sha256(task_raw).hexdigest(),
        "candidate_sha256": supplied_hash,
        "status": "candidate_recomputed_noncertifying",
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", type=Path, required=True)
    parser.add_argument("--precommit", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--implementation-manifest", type=Path, required=True)
    parser.add_argument("--authority", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        custody = verify_custody(
            args.implementation_manifest.read_bytes(),
            args.authority.read_bytes(),
            args.root,
            expected_entrypoint=VERIFY_REL,
        )
        task_raw = args.task.read_bytes()
        precommit_raw = args.precommit.read_bytes()
        if task_raw != custody.task_raw or precommit_raw != custody.precommit_raw:
            raise VerificationError(
                "supplied task/precommit differ from immutable authority-bound fixture bytes"
            )
        receipt = load(args.receipt.read_bytes(), "receipt")
        supplied_hash = receipt.get("receipt_sha256")
        receipt_body = {
            key: value for key, value in receipt.items() if key != "receipt_sha256"
        }
        if supplied_hash != hashlib.sha256(stable(receipt_body)).hexdigest():
            raise VerificationError("receipt self-hash mismatch")
        candidate = reconstruct_candidate(
            task_raw, precommit_raw, custody.manifest_sha256
        )
        candidate_body = {
            key: value for key, value in candidate.items() if key != "candidate_sha256"
        }
        if candidate.get("candidate_sha256") != hashlib.sha256(
            stable(candidate_body)
        ).hexdigest():
            raise VerificationError("independently reconstructed candidate hash mismatch")
        expected_body = dict(candidate_body)
        expected_body["schema_id"] = RECEIPT_SCHEMA
        expected_body["status"] = "prepared"
        expected_body["implementation_binding"] = {
            "authority_sha256": custody.authority_sha256,
            "implementation_commit": custody.implementation_commit,
            "manifest_sha256": custody.manifest_sha256,
            "repository_head": custody.repository_head,
        }
        expected = {
            **expected_body,
            "receipt_sha256": hashlib.sha256(stable(expected_body)).hexdigest(),
        }
        if receipt != expected:
            raise VerificationError(
                "receipt differs from custody-aware independent recomputation"
            )
        result = {
            "input_sha256": hashlib.sha256(task_raw).hexdigest(),
            "receipt_sha256": supplied_hash,
            "status": "recomputed_under_validated_custody",
        }
    except (OSError, VerificationError) as exc:
        raise SystemExit(f"NOT VERIFIED: {exc}") from exc
    result["status"] = "verified_prepared_candidate"
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
