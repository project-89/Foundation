#!/usr/bin/env python3
"""Construct a deterministic, prospectively bound two-step CLR candidate.

The engine deliberately has a low claim ceiling.  It consumes a canonical
task packet whose targets, masks, controller table, and CLR parameters were
already committed; it recomputes selection, phase support, exact Z4
alignments, and bare CLR field writes.  The output says ``prepared`` rather
than ``executed``.  It is neither a stochastic-path receipt nor evidence that
the target/controller tables emerged from the substrate.

Arithmetic is exact.  A polynomial in one opaque atom ``rho2`` represents
``R0(2)``.  The engine refuses every nonzero ``c * R0(K)`` term except K=2;
it never substitutes a floating-point Bessel approximation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence


TASK_SCHEMA = "osr-prepared-clr-task-v1"
PRECOMMIT_SCHEMA = "osr-prepared-clr-precommit-v1"
MANIFEST_SCHEMA = "osr-prepared-clr-implementation-manifest-v1"
RECEIPT_SCHEMA = "osr-prepared-clr-receipt-v1"
REJECTION_SCHEMA = "osr-prepared-clr-rejection-v1"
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
REQUIRED_IMPLEMENTATION_BINDINGS = {
    "experiments/lm_core/runtime_prepared_transaction/README.md",
    "experiments/lm_core/runtime_prepared_transaction/__init__.py",
    "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.json",
    "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.precommit.json",
    "experiments/lm_core/runtime_prepared_transaction/prepare.py",
    "experiments/lm_core/runtime_prepared_transaction/verify.py",
    "experiments/lm_core/tests/test_runtime_prepared_transaction.py",
}
EDGE_RE = re.compile(r"^[0-9]+-[0-9]+$")
ID_RE = re.compile(r"^[a-z][a-z0-9_]*$")
INT_RE = re.compile(r"^(?:0|-?[1-9][0-9]*)$")


class PreparedTransactionError(ValueError):
    """Fail-closed task, commitment, or arithmetic error."""


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise PreparedTransactionError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def canonical_json_bytes(value: object) -> bytes:
    try:
        encoded = json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=True,
            separators=(",", ":"),
            sort_keys=True,
        )
    except (TypeError, ValueError) as exc:
        raise PreparedTransactionError(f"value is not canonical JSON: {exc}") from exc
    return (encoded + "\n").encode("ascii")


def _forbid_float(token: str) -> object:
    raise PreparedTransactionError(f"JSON floats/exponentials are forbidden: {token!r}")


def _forbid_constant(token: str) -> object:
    raise PreparedTransactionError(f"non-finite JSON constants are forbidden: {token!r}")


def parse_canonical_json(raw: bytes, label: str) -> dict[str, Any]:
    if raw.startswith(b"\xef\xbb\xbf"):
        raise PreparedTransactionError(f"{label} has a forbidden UTF-8 BOM")
    try:
        text = raw.decode("ascii")
    except UnicodeDecodeError as exc:
        raise PreparedTransactionError(f"{label} must use ASCII-subset UTF-8") from exc
    try:
        value = json.loads(
            text,
            object_pairs_hook=_reject_duplicate_keys,
            parse_float=_forbid_float,
            parse_constant=_forbid_constant,
        )
    except PreparedTransactionError:
        raise
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise PreparedTransactionError(f"invalid {label}: {exc}") from exc
    if not isinstance(value, dict):
        raise PreparedTransactionError(f"{label} must be a JSON object")
    if canonical_json_bytes(value) != raw:
        raise PreparedTransactionError(f"{label} is not canonical one-line JSON with one final LF")
    return value


def _exact_keys(value: Mapping[str, Any], expected: set[str], label: str) -> None:
    actual = set(value)
    missing = sorted(expected - actual)
    unknown = sorted(actual - expected)
    if missing or unknown:
        raise PreparedTransactionError(
            f"{label} keys differ: missing={missing}, unknown={unknown}"
        )


def _canonical_int(text: object, label: str) -> int:
    if not isinstance(text, str) or not INT_RE.fullmatch(text):
        raise PreparedTransactionError(f"{label} must be a canonical decimal string")
    return int(text)


@dataclass(frozen=True, order=True)
class Rat:
    n: int
    d: int = 1

    def __post_init__(self) -> None:
        if self.d <= 0:
            raise PreparedTransactionError("rational denominator must be positive")
        if math.gcd(abs(self.n), self.d) != 1:
            raise PreparedTransactionError("rational must be reduced")
        if self.n == 0 and self.d != 1:
            raise PreparedTransactionError("zero rational must have denominator one")

    @classmethod
    def parse(cls, value: object, label: str) -> "Rat":
        if not isinstance(value, dict):
            raise PreparedTransactionError(f"{label} must be a rational object")
        _exact_keys(value, {"d", "n"}, label)
        return cls(_canonical_int(value["n"], f"{label}.n"), _canonical_int(value["d"], f"{label}.d"))

    @classmethod
    def from_fraction(cls, value: Fraction) -> "Rat":
        return cls(value.numerator, value.denominator)

    def fraction(self) -> Fraction:
        return Fraction(self.n, self.d)

    def json(self) -> dict[str, str]:
        return {"d": str(self.d), "n": str(self.n)}


@dataclass(frozen=True)
class Poly:
    """A normalized polynomial in the single opaque atom rho2."""

    coeffs: tuple[Fraction, ...]

    def __post_init__(self) -> None:
        normalized = list(self.coeffs or (Fraction(0),))
        while len(normalized) > 1 and normalized[-1] == 0:
            normalized.pop()
        object.__setattr__(self, "coeffs", tuple(normalized))

    @classmethod
    def constant(cls, value: Rat | Fraction | int) -> "Poly":
        if isinstance(value, Rat):
            value = value.fraction()
        return cls((Fraction(value),))

    @classmethod
    def rho(cls) -> "Poly":
        return cls((Fraction(0), Fraction(1)))

    def __add__(self, other: "Poly") -> "Poly":
        size = max(len(self.coeffs), len(other.coeffs))
        return Poly(tuple(
            (self.coeffs[i] if i < len(self.coeffs) else Fraction(0))
            + (other.coeffs[i] if i < len(other.coeffs) else Fraction(0))
            for i in range(size)
        ))

    def __neg__(self) -> "Poly":
        return Poly(tuple(-value for value in self.coeffs))

    def __sub__(self, other: "Poly") -> "Poly":
        return self + (-other)

    def __mul__(self, other: "Poly") -> "Poly":
        values = [Fraction(0)] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i, left in enumerate(self.coeffs):
            for j, right in enumerate(other.coeffs):
                values[i + j] += left * right
        return Poly(tuple(values))

    def scale(self, value: Rat | Fraction | int) -> "Poly":
        if isinstance(value, Rat):
            value = value.fraction()
        scalar = Fraction(value)
        return Poly(tuple(scalar * item for item in self.coeffs))

    def is_constant(self) -> bool:
        return len(self.coeffs) == 1

    def constant_value(self, label: str) -> Fraction:
        if not self.is_constant():
            raise PreparedTransactionError(
                f"{label} requires an exact rational comparison, got a rho2-dependent expression"
            )
        return self.coeffs[0]

    def json(self) -> dict[str, object]:
        return {
            "basis": "rho2",
            "coefficients": [Rat.from_fraction(value).json() for value in self.coeffs],
        }


Edge = tuple[int, int]


def _parse_edge(text: object, n: int, label: str) -> Edge:
    if not isinstance(text, str) or not EDGE_RE.fullmatch(text):
        raise PreparedTransactionError(f"{label} must be a canonical i-j edge")
    left_text, right_text = text.split("-", 1)
    left, right = int(left_text), int(right_text)
    if not (0 <= left < right < n):
        raise PreparedTransactionError(f"{label} must satisfy 0 <= i < j < n")
    if text != f"{left}-{right}":
        raise PreparedTransactionError(f"{label} has noncanonical edge digits")
    return left, right


def _edge_text(edge: Edge) -> str:
    return f"{edge[0]}-{edge[1]}"


def _require_int(value: object, label: str, *, lower: int, upper: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not lower <= value <= upper:
        raise PreparedTransactionError(f"{label} must be an integer in [{lower}, {upper}]")
    return value


@dataclass(frozen=True)
class Task:
    raw: dict[str, Any]
    n: int
    phase_count: int
    initial_phase: tuple[int, ...]
    initial_field: dict[Edge, Poly]
    masks: dict[str, tuple[Edge, ...]]
    targets: dict[str, Rat]
    actions: dict[str, tuple[int, int]]
    tie_order: tuple[str, ...]
    eta: Rat
    step: Rat
    iterations: int


def validate_task(value: dict[str, Any]) -> Task:
    _exact_keys(
        value,
        {
            "algorithm_id", "clr", "dyadic_level", "initial_coupling",
            "initial_phase", "iterations", "masks", "n", "phase_actions",
            "phase_count", "schema_id", "selector", "tasks",
        },
        "task",
    )
    if value["schema_id"] != TASK_SCHEMA or value["algorithm_id"] != ALGORITHM_ID:
        raise PreparedTransactionError("unsupported task schema or algorithm")
    n = _require_int(value["n"], "task.n", lower=4, upper=4)
    _require_int(value["dyadic_level"], "task.dyadic_level", lower=0, upper=0)
    phase_count = _require_int(value["phase_count"], "task.phase_count", lower=4, upper=4)
    iterations = _require_int(value["iterations"], "task.iterations", lower=2, upper=2)

    phase_raw = value["initial_phase"]
    if not isinstance(phase_raw, list) or len(phase_raw) != n:
        raise PreparedTransactionError("task.initial_phase must have n entries")
    initial_phase = tuple(
        _require_int(item, f"task.initial_phase[{index}]", lower=0, upper=phase_count - 1)
        for index, item in enumerate(phase_raw)
    )

    coupling_raw = value["initial_coupling"]
    if not isinstance(coupling_raw, list):
        raise PreparedTransactionError("task.initial_coupling must be a list")
    expected_edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    field: dict[Edge, Poly] = {}
    observed_edges: list[Edge] = []
    for index, row in enumerate(coupling_raw):
        if not isinstance(row, dict):
            raise PreparedTransactionError(f"task.initial_coupling[{index}] must be an object")
        _exact_keys(row, {"edge", "value"}, f"task.initial_coupling[{index}]")
        edge = _parse_edge(row["edge"], n, f"task.initial_coupling[{index}].edge")
        if edge in field:
            raise PreparedTransactionError(f"duplicate coupling edge {_edge_text(edge)}")
        observed_edges.append(edge)
        field[edge] = Poly.constant(Rat.parse(row["value"], f"task.initial_coupling[{index}].value"))
    if observed_edges != expected_edges:
        raise PreparedTransactionError("task.initial_coupling must be the complete lexicographic upper triangle")

    masks_raw = value["masks"]
    if not isinstance(masks_raw, list) or len(masks_raw) != 2:
        raise PreparedTransactionError("task.masks must contain exactly two ordered addresses")
    masks: dict[str, tuple[Edge, ...]] = {}
    address_order: list[str] = []
    for index, row in enumerate(masks_raw):
        if not isinstance(row, dict):
            raise PreparedTransactionError(f"task.masks[{index}] must be an object")
        _exact_keys(row, {"address_id", "edges"}, f"task.masks[{index}]")
        address = row["address_id"]
        if not isinstance(address, str) or not ID_RE.fullmatch(address):
            raise PreparedTransactionError(f"task.masks[{index}].address_id is invalid")
        if address in masks:
            raise PreparedTransactionError(f"duplicate mask address {address!r}")
        edges_raw = row["edges"]
        if not isinstance(edges_raw, list) or not edges_raw:
            raise PreparedTransactionError(f"task.masks[{index}].edges must be nonempty")
        edges = tuple(_parse_edge(item, n, f"task.masks[{index}].edges") for item in edges_raw)
        if list(edges) != sorted(set(edges)):
            raise PreparedTransactionError(f"task.masks[{index}].edges must be unique and sorted")
        masks[address] = edges
        address_order.append(address)

    tasks_raw = value["tasks"]
    if not isinstance(tasks_raw, list) or len(tasks_raw) != len(masks):
        raise PreparedTransactionError("task.tasks must match the mask count")
    targets: dict[str, Rat] = {}
    for index, row in enumerate(tasks_raw):
        if not isinstance(row, dict):
            raise PreparedTransactionError(f"task.tasks[{index}] must be an object")
        _exact_keys(row, {"address_id", "desired_readout"}, f"task.tasks[{index}]")
        address = row["address_id"]
        if address != address_order[index]:
            raise PreparedTransactionError("task.tasks must follow task.masks address order")
        targets[address] = Rat.parse(row["desired_readout"], f"task.tasks[{index}].desired_readout")

    actions_raw = value["phase_actions"]
    if not isinstance(actions_raw, list) or len(actions_raw) != len(masks):
        raise PreparedTransactionError("task.phase_actions must match the mask count")
    actions: dict[str, tuple[int, int]] = {}
    for index, row in enumerate(actions_raw):
        if not isinstance(row, dict):
            raise PreparedTransactionError(f"task.phase_actions[{index}] must be an object")
        _exact_keys(row, {"address_id", "destination", "site"}, f"task.phase_actions[{index}]")
        address = row["address_id"]
        if address != address_order[index]:
            raise PreparedTransactionError("task.phase_actions must follow task.masks address order")
        actions[address] = (
            _require_int(row["site"], f"task.phase_actions[{index}].site", lower=0, upper=n - 1),
            _require_int(
                row["destination"],
                f"task.phase_actions[{index}].destination",
                lower=0,
                upper=phase_count - 1,
            ),
        )

    selector = value["selector"]
    if not isinstance(selector, dict):
        raise PreparedTransactionError("task.selector must be an object")
    _exact_keys(selector, {"metric", "tie_order"}, "task.selector")
    if selector["metric"] != SELECTOR_METRIC:
        raise PreparedTransactionError("unsupported selector metric")
    tie_order_raw = selector["tie_order"]
    if not isinstance(tie_order_raw, list) or tuple(tie_order_raw) != tuple(address_order):
        raise PreparedTransactionError("selector tie_order must equal mask order exactly")

    clr = value["clr"]
    if not isinstance(clr, dict):
        raise PreparedTransactionError("task.clr must be an object")
    _exact_keys(clr, {"eta", "euler_step", "radius_rule"}, "task.clr")
    if clr["radius_rule"] != RADIUS_RULE_ID:
        raise PreparedTransactionError("unsupported CLR radius rule")
    eta = Rat.parse(clr["eta"], "task.clr.eta")
    step = Rat.parse(clr["euler_step"], "task.clr.euler_step")

    return Task(
        raw=value,
        n=n,
        phase_count=phase_count,
        initial_phase=initial_phase,
        initial_field=field,
        masks=masks,
        targets=targets,
        actions=actions,
        tie_order=tuple(address_order),
        eta=eta,
        step=step,
        iterations=iterations,
    )


def validate_precommit(value: dict[str, Any], task_raw: bytes) -> dict[str, Any]:
    _exact_keys(
        value,
        {"artifact_id", "commitment_scope", "input_bytes", "input_sha256", "schema_id"},
        "precommit",
    )
    if value["schema_id"] != PRECOMMIT_SCHEMA:
        raise PreparedTransactionError("unsupported precommit schema")
    digest = hashlib.sha256(task_raw).hexdigest()
    expected_artifact = hashlib.sha256(
        b"osr-prepared-clr-task-v1\0" + task_raw
    ).hexdigest()
    if value["artifact_id"] != f"ptask-{expected_artifact}":
        raise PreparedTransactionError("precommit artifact_id does not bind the task bytes")
    if value["input_sha256"] != digest or value["input_bytes"] != len(task_raw):
        raise PreparedTransactionError("precommit input identity does not match the task bytes")
    if value["commitment_scope"] != "prospective-task-controller-binding-only-no-chronology-claim":
        raise PreparedTransactionError("unsupported precommit commitment_scope")
    return value


def _safe_bound_file(root: Path, relative: object, label: str) -> Path:
    if not isinstance(relative, str) or not relative or relative.startswith("/"):
        raise PreparedTransactionError(f"{label}.path must be repository-relative")
    pieces = Path(relative).parts
    if any(piece in {"", ".", ".."} for piece in pieces):
        raise PreparedTransactionError(f"{label}.path is unsafe")
    root_resolved = root.resolve(strict=True)
    candidate = root.joinpath(*pieces)
    cursor = root
    for piece in pieces:
        cursor = cursor / piece
        if cursor.is_symlink():
            raise PreparedTransactionError(f"{label}.path traverses a symlink")
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root_resolved)
    except (FileNotFoundError, ValueError) as exc:
        raise PreparedTransactionError(f"{label}.path escapes or is missing") from exc
    if not resolved.is_file():
        raise PreparedTransactionError(f"{label}.path is not a regular file")
    return resolved


def validate_implementation_manifest(raw: bytes, root: Path) -> str:
    value = parse_canonical_json(raw, "implementation manifest")
    _exact_keys(
        value,
        {"algorithm_id", "bindings", "claim_scope", "precommit_commit", "schema_id"},
        "implementation manifest",
    )
    if value["schema_id"] != MANIFEST_SCHEMA or value["algorithm_id"] != ALGORITHM_ID:
        raise PreparedTransactionError("unsupported implementation manifest")
    if value["claim_scope"] != MANIFEST_CLAIM_SCOPE:
        raise PreparedTransactionError("implementation manifest claim_scope drift")
    commit = value["precommit_commit"]
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise PreparedTransactionError("implementation manifest precommit_commit is invalid")
    bindings = value["bindings"]
    if not isinstance(bindings, list):
        raise PreparedTransactionError("implementation manifest bindings must be a list")
    observed: list[str] = []
    for index, row in enumerate(bindings):
        if not isinstance(row, dict):
            raise PreparedTransactionError(f"implementation binding {index} must be an object")
        _exact_keys(row, {"bytes", "path", "sha256"}, f"implementation binding {index}")
        path = row["path"]
        candidate = _safe_bound_file(root, path, f"implementation binding {index}")
        if path in observed:
            raise PreparedTransactionError(f"duplicate implementation binding {path!r}")
        observed.append(path)
        data = candidate.read_bytes()
        if row["bytes"] != len(data) or row["sha256"] != hashlib.sha256(data).hexdigest():
            raise PreparedTransactionError(f"implementation binding drift: {path}")
    if observed != sorted(REQUIRED_IMPLEMENTATION_BINDINGS):
        raise PreparedTransactionError("implementation manifest must bind the exact required path set")
    try:
        ancestry = subprocess.run(
            ["git", "merge-base", "--is-ancestor", commit, "HEAD"],
            cwd=root,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except OSError as exc:
        raise PreparedTransactionError(f"cannot inspect git precommit ancestry: {exc}") from exc
    if ancestry.returncode != 0:
        raise PreparedTransactionError("task precommit commit is not an ancestor of HEAD")
    for path in (
        "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.json",
        "experiments/lm_core/runtime_prepared_transaction/fixtures/phase39_task_v1.precommit.json",
    ):
        show = subprocess.run(
            ["git", "show", f"{commit}:{path}"],
            cwd=root,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if show.returncode != 0 or show.stdout != (root / path).read_bytes():
            raise PreparedTransactionError(f"precommit commit does not contain exact current bytes: {path}")
    return hashlib.sha256(raw).hexdigest()


def _field_json(field: Mapping[Edge, Poly]) -> list[dict[str, object]]:
    return [
        {"edge": _edge_text(edge), "value": field[edge].json()}
        for edge in sorted(field)
    ]


def _field_hash(field: Mapping[Edge, Poly]) -> str:
    return hashlib.sha256(canonical_json_bytes(_field_json(field))).hexdigest()


def _state_json(phase: Sequence[int], field: Mapping[Edge, Poly]) -> dict[str, object]:
    return {
        "coupling": _field_json(field),
        "coupling_sha256": _field_hash(field),
        "phase": list(phase),
    }


def _readout(field: Mapping[Edge, Poly], edges: Iterable[Edge]) -> Poly:
    value = Poly.constant(0)
    for edge in edges:
        value = value + field[edge].scale(2)
    return value


def _selection(task: Task, field: Mapping[Edge, Poly]) -> tuple[str, dict[str, object]]:
    rows: list[dict[str, object]] = []
    residuals: list[tuple[Fraction, int, str]] = []
    for rank, address in enumerate(task.tie_order):
        readout = _readout(field, task.masks[address])
        error = Poly.constant(task.targets[address]) - readout
        residual = abs(error.constant_value(f"selector residual for {address}"))
        rows.append(
            {
                "abs_residual": Rat.from_fraction(residual).json(),
                "address_id": address,
                "error": error.json(),
                "readout": readout.json(),
                "target": task.targets[address].json(),
                "tie_rank": rank,
            }
        )
        residuals.append((residual, -rank, address))
    selected = max(residuals)[2]
    top = max(item[0] for item in residuals)
    tied = [address for residual, _rank, address in residuals if residual == top]
    return selected, {
        "candidates": rows,
        "selected_address": selected,
        "tie_branch": len(tied) > 1,
        "tied_maxima": tied,
    }


def _alignment(phase: Sequence[int], edge: Edge, phase_count: int) -> int:
    if phase_count != 4:
        raise PreparedTransactionError("only exact Z4 cosine is supported")
    difference = (phase[edge[0]] - phase[edge[1]]) % 4
    return {0: 1, 1: 0, 2: -1, 3: 0}[difference]


def _r0_at(k: Poly, alignment: int) -> Poly:
    if alignment == 0:
        return Poly.constant(0)
    if k == Poly.constant(2):
        return Poly.rho().scale(alignment)
    raise PreparedTransactionError(
        "unsupported nonzero c*R0(K): exact engine permits only K=2 and refuses approximation"
    )


def _clr_drift(task: Task, alignment: int, k: Poly) -> Poly:
    # 1 / matchedRadius = (2*rho2 - 1) / 8.
    inverse_radius = Poly((Fraction(-1, 8), Fraction(1, 4)))
    inside = _r0_at(k, alignment) - k.scale(2) * inverse_radius
    return inside.scale(task.eta)


def _apply_action(
    phase: Sequence[int], action: tuple[int, int], phase_count: int
) -> tuple[tuple[int, ...], dict[str, object]]:
    site, destination = action
    source = phase[site]
    proposed = list(phase)
    proposed[site] = destination
    changed = [index for index, (before, after) in enumerate(zip(phase, proposed)) if before != after]
    if changed != [site]:
        raise PreparedTransactionError("phase action is diagonal or changes the wrong number of sites")
    forward = (destination - source) % phase_count
    backward = (source - destination) % phase_count
    if forward == 1:
        direction = "forward"
    elif backward == 1:
        direction = "backward"
    else:
        raise PreparedTransactionError("phase action is not cyclic nearest-neighbor supported")
    return tuple(proposed), {
        "changed_site": site,
        "destination": destination,
        "direction": direction,
        "nearest_neighbor_guard": "accepted",
        "proposed_phase": proposed,
        "source": source,
    }


def _apply_mask(
    task: Task,
    phase: Sequence[int],
    field: Mapping[Edge, Poly],
    address: str,
) -> tuple[dict[Edge, Poly], list[dict[str, object]]]:
    result = dict(field)
    writes: list[dict[str, object]] = []
    for edge in task.masks[address]:
        before = result[edge]
        alignment = _alignment(phase, edge, task.phase_count)
        drift = _clr_drift(task, alignment, before)
        after = before + drift.scale(task.step)
        result[edge] = after
        writes.append(
            {
                "alignment": alignment,
                "changed": after != before,
                "drift": drift.json(),
                "edge": _edge_text(edge),
                "post_k": after.json(),
                "pre_k": before.json(),
            }
        )
    return result, writes


def prepare_receipt(
    task_raw: bytes,
    precommit_raw: bytes,
    *,
    implementation_manifest_sha256: str,
) -> dict[str, Any]:
    task_value = parse_canonical_json(task_raw, "task")
    task = validate_task(task_value)
    precommit = validate_precommit(
        parse_canonical_json(precommit_raw, "precommit"), task_raw
    )
    if not re.fullmatch(r"[0-9a-f]{64}", implementation_manifest_sha256):
        raise PreparedTransactionError("implementation manifest SHA-256 is invalid")

    phase = task.initial_phase
    field = dict(task.initial_field)
    stages: list[dict[str, object]] = []
    for index in range(task.iterations):
        selected, selection = _selection(task, field)
        post_phase, action = _apply_action(
            phase, task.actions[selected], task.phase_count
        )
        post_field, writes = _apply_mask(task, post_phase, field, selected)
        stage: dict[str, object] = {
            "action": action,
            "index": index,
            "post_state": _state_json(post_phase, post_field),
            "pre_state": _state_json(phase, field),
            "selection": selection,
            "writes": writes,
        }
        if index + 1 < task.iterations:
            _next, next_selection = _selection(task, post_field)
            stage["next_selection"] = next_selection
        else:
            stage["next_selection"] = {"status": "not_evaluated_terminal"}
        stages.append(stage)
        phase, field = post_phase, post_field

    body: dict[str, Any] = {
        "algorithm_id": ALGORITHM_ID,
        "claim_scope": CLAIM_SCOPE,
        "final_state": _state_json(phase, field),
        "implementation_binding": {
            "manifest_sha256": implementation_manifest_sha256,
        },
        "input_binding": {
            "artifact_id": precommit["artifact_id"],
            "bytes": len(task_raw),
            "precommit_sha256": hashlib.sha256(precommit_raw).hexdigest(),
            "sha256": hashlib.sha256(task_raw).hexdigest(),
        },
        "schema_id": RECEIPT_SCHEMA,
        "stages": stages,
        "status": "prepared",
        "symbolic_basis": {
            "atom": "rho2",
            "interpretation": "Foundation.Rung0.Bessel.R0 2",
            "no_numeric_approximation": True,
        },
    }
    receipt_hash = hashlib.sha256(canonical_json_bytes(body)).hexdigest()
    return {**body, "receipt_sha256": receipt_hash}


def rejection_receipt(task_raw: bytes, precommit_raw: bytes, reason: str) -> dict[str, Any]:
    """Return a noncertifying failure artifact with no phase or coupling field."""
    body: dict[str, Any] = {
        "algorithm_id": ALGORITHM_ID,
        "input_binding": {
            "bytes": len(task_raw),
            "precommit_sha256": hashlib.sha256(precommit_raw).hexdigest(),
            "sha256": hashlib.sha256(task_raw).hexdigest(),
        },
        "reason": reason,
        "schema_id": REJECTION_SCHEMA,
        "status": "rejected_noncertifying",
    }
    return {**body, "rejection_sha256": hashlib.sha256(canonical_json_bytes(body)).hexdigest()}


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", type=Path, required=True)
    parser.add_argument("--precommit", type=Path, required=True)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--implementation-manifest", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--rejection-out", type=Path, required=True)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    task_raw = b""
    precommit_raw = b""
    try:
        task_raw = args.task.read_bytes()
        precommit_raw = args.precommit.read_bytes()
        manifest_sha = validate_implementation_manifest(
            args.implementation_manifest.read_bytes(), args.root
        )
        receipt = prepare_receipt(
            task_raw,
            precommit_raw,
            implementation_manifest_sha256=manifest_sha,
        )
        args.out.write_bytes(canonical_json_bytes(receipt))
    except (OSError, PreparedTransactionError) as exc:
        try:
            args.rejection_out.write_bytes(
                canonical_json_bytes(rejection_receipt(task_raw, precommit_raw, str(exc)))
            )
        except OSError as rejection_exc:
            raise SystemExit(
                f"NOT PREPARED; REJECTION WRITE FAILED: {exc}; {rejection_exc}"
            ) from rejection_exc
        raise SystemExit(f"NOT PREPARED: {exc}") from exc
    print(
        json.dumps(
            {
                "output": str(args.out),
                "receipt_sha256": receipt["receipt_sha256"],
                "status": "prepared",
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
