#!/usr/bin/env python3
"""Exact checker for the N2 strict-minimum synthetic instrument (schema v1).

Schema v1 is intentionally narrow.  It executes one frozen rational quadratic
self-test and three frozen rational countermodels.  Every proof-relevant number
is a ``fractions.Fraction``; no binary float, Decimal context, square root, or
rounded transcendental comparison is used.

The checker does *not* certify convergence traces, discovery RNG use, general
automorphism enumeration, a full N1 energy, or C9 continuation.  Those fields
are rejected rather than accepted as self-attestation.  A later reviewed schema
must add an executable full-N1 interval evaluator before it can carry physics
evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


SCHEMA = "foundation.n2-strict-minimum/v1"
CHECKPOINT_SCHEMA = "foundation.n2-strict-minimum-checkpoint/v1"
COUNTERMODEL_SCHEMA = "foundation.n2-strict-minimum-countermodel/v1"
GENESIS_CHECKPOINT_SHA256 = hashlib.sha256(
    b"foundation.n2-strict-minimum-checkpoint/genesis/v1"
).hexdigest()
MAX_BYTES = 2_000_000
MAX_DECIMAL_CHARS = 256
DECIMAL_RE = re.compile(r"^-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def q(value: str | int) -> Fraction:
    """Internal exact rational constructor."""

    return Fraction(value)


# The only accepted positive instrument model.  In free coordinates (x,y),
# H = x^2 + (1/10)xy + (9/10)y^2 = (1/2) z^T Hessian z.
SYNTHETIC_HESSIAN = ((q(2), q("0.1")), (q("0.1"), q("1.8")))
SYNTHETIC_ROOT = (q(0), q(0))
SYNTHETIC_CODEBOOK = {
    "SYNTHETIC-A": (q(0), q(0)),
    "SYNTHETIC-B": (q(1), q(0)),
}
SYNTHETIC_CONFIG_SPEC = {
    "model": "synthetic-quadratic-self-test",
    "dimension": 3,
    "free_dimension": 2,
    "anchor_coordinates": [0],
    "free_hessian": [["2", "0.1"], ["0.1", "1.8"]],
    "decoder_codebook": {"SYNTHETIC-A": ["0", "0"], "SYNTHETIC-B": ["1", "0"]},
}
SYNTHETIC_ENERGY_SPEC = {
    "expression": "x^2 + 0.1*x*y + 0.9*y^2",
    "coordinates": ["x", "y"],
    "anchor": "theta_0=0",
}
SYNTHETIC_ANALYTIC_SPEC = {
    "root": ["0", "0"],
    "gradient": ["2*x + 0.1*y", "0.1*x + 1.8*y"],
    "hessian": [["2", "0.1"], ["0.1", "1.8"]],
}


COUNTERMODEL_SPECS: dict[str, dict[str, Any]] = {
    "saddle-quadratic": {
        "energy": "x^2 - 0.5*y^2",
        "hessian": [["2", "0"], ["0", "-1"]],
        "critical_point": ["0", "0"],
        "witness_direction": ["0", "1"],
    },
    "unanchored-gauge": {
        "energy": "0.5*(x-y)^2",
        "hessian": [["1", "-1"], ["-1", "1"]],
        "anchor_coordinates": [],
        "critical_point": ["0", "0"],
        "witness_direction": ["1", "1"],
    },
    "curved-low-path": {
        "energy": "10*x^2 + y^2",
        "hessian": [["20", "0"], ["0", "2"]],
        "root": ["0", "0"],
        "radius": "1",
        "sampled_high_chord": [["0", "0"], ["1", "0"]],
        "explicit_curved_path": [["0", "0"], ["0.05", "0.5"], ["0", "1"]],
        "false_claimed_barrier_lower": "10",
    },
}


class CertificateError(ValueError):
    """A deterministic, user-facing rejection."""


def reject(path: str, message: str) -> None:
    raise CertificateError(f"{path}: {message}")


def mapping(value: Any, path: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        reject(path, "must be an object")
    return value


def sequence(value: Any, path: str) -> list[Any]:
    if not isinstance(value, list):
        reject(path, "must be an array")
    return value


def exact_fields(
    value: Any, path: str, fields: set[str], *, required: set[str] | None = None
) -> dict[str, Any]:
    obj = mapping(value, path)
    req = fields if required is None else required
    missing = sorted(req - obj.keys())
    extra = sorted(obj.keys() - fields)
    if missing:
        reject(path, f"missing fields: {', '.join(missing)}")
    if extra:
        reject(path, f"unknown fields: {', '.join(extra)}")
    return obj


def text(value: Any, path: str, *, nonempty: bool = True) -> str:
    if not isinstance(value, str) or (nonempty and not value):
        reject(path, "must be a non-empty string" if nonempty else "must be a string")
    return value


def integer(value: Any, path: str, *, minimum: int | None = None) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        reject(path, "must be an integer")
    if minimum is not None and value < minimum:
        reject(path, f"must be >= {minimum}")
    return value


def rational(value: Any, path: str) -> Fraction:
    if not isinstance(value, str) or DECIMAL_RE.fullmatch(value) is None:
        reject(path, "must be a bounded decimal string (JSON floats are forbidden)")
    if len(value) > MAX_DECIMAL_CHARS:
        reject(path, f"decimal string exceeds {MAX_DECIMAL_CHARS} characters")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        reject(path, f"decimal string cannot be converted exactly: {exc}")


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def hex_digest(value: Any, path: str) -> str:
    value = text(value, path)
    if HEX64_RE.fullmatch(value) is None:
        reject(path, "must be 64 lowercase hexadecimal characters")
    return value


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise CertificateError(f"$: duplicate JSON key {key!r}")
        out[key] = value
    return out


def load_json_strict(path: Path) -> dict[str, Any]:
    if path.is_symlink():
        reject("$", "input path must not be a symlink")
    if not path.is_file():
        reject("$", "input path is not a regular file")
    if path.stat().st_size > MAX_BYTES:
        reject("$", f"input exceeds {MAX_BYTES} bytes")
    try:
        raw = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        reject("$", f"cannot read UTF-8 input: {exc}")
    try:
        value = json.loads(raw, object_pairs_hook=_no_duplicate_keys)
    except CertificateError:
        raise
    except json.JSONDecodeError as exc:
        reject("$", f"malformed JSON: {exc.msg} at line {exc.lineno}, column {exc.colno}")
    return mapping(value, "$")


def _matrix(raw: Any, path: str, d: int) -> tuple[tuple[Fraction, ...], ...]:
    rows = sequence(raw, path)
    if len(rows) != d:
        reject(path, f"must have {d} rows")
    result: list[tuple[Fraction, ...]] = []
    for i, raw_row in enumerate(rows):
        row = sequence(raw_row, f"{path}[{i}]")
        if len(row) != d:
            reject(f"{path}[{i}]", f"must have {d} entries")
        result.append(tuple(rational(v, f"{path}[{i}][{j}]") for j, v in enumerate(row)))
    return tuple(result)


def _vector(raw: Any, path: str, d: int) -> tuple[Fraction, ...]:
    values = sequence(raw, path)
    if len(values) != d:
        reject(path, f"must have {d} entries")
    return tuple(rational(v, f"{path}[{i}]") for i, v in enumerate(values))


def _mat_vec(
    matrix: tuple[tuple[Fraction, ...], ...], vector: tuple[Fraction, ...]
) -> tuple[Fraction, ...]:
    return tuple(sum((a * x for a, x in zip(row, vector)), q(0)) for row in matrix)


def _quadratic(
    matrix: tuple[tuple[Fraction, ...], ...], vector: tuple[Fraction, ...]
) -> Fraction:
    return sum((x * y for x, y in zip(vector, _mat_vec(matrix, vector))), q(0))


def _energy(
    matrix: tuple[tuple[Fraction, ...], ...], vector: tuple[Fraction, ...]
) -> Fraction:
    return _quadratic(matrix, vector) / 2


def _norm_sq(vector: tuple[Fraction, ...]) -> Fraction:
    return sum((x * x for x in vector), q(0))


def _det2(matrix: tuple[tuple[Fraction, ...], ...]) -> Fraction:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def _gershgorin_lower(matrix: tuple[tuple[Fraction, ...], ...]) -> Fraction:
    d = len(matrix)
    return min(
        matrix[i][i]
        - sum((abs(matrix[i][j]) for j in range(d) if j != i), q(0))
        for i in range(d)
    )


def _verify_frozen_model_invariants() -> Fraction:
    if SYNTHETIC_HESSIAN[0][1] != SYNTHETIC_HESSIAN[1][0]:
        raise RuntimeError("frozen synthetic Hessian is not symmetric")
    if SYNTHETIC_HESSIAN[0][0] <= 0 or _det2(SYNTHETIC_HESSIAN) <= 0:
        raise RuntimeError("frozen synthetic Hessian is not positive definite")
    # In two dimensions the only nonidentity coordinate permutation is swap.
    # Unequal diagonal entries prove that swap is not an automorphism.
    if SYNTHETIC_HESSIAN[0][0] == SYNTHETIC_HESSIAN[1][1]:
        raise RuntimeError("frozen synthetic model unexpectedly has swap symmetry")
    lower = _gershgorin_lower(SYNTHETIC_HESSIAN)
    if lower <= 0:
        raise RuntimeError("frozen synthetic Gershgorin lower bound is not positive")
    return lower


def verify_frozen_spec_consistency(
    config_spec: dict[str, Any],
    energy_spec: dict[str, Any],
    analytic_spec: dict[str, Any],
) -> None:
    """Fail closed if hashed declarations drift from the executed evaluator."""

    try:
        config_hessian = tuple(
            tuple(q(value) for value in row) for row in config_spec["free_hessian"]
        )
        analytic_hessian = tuple(
            tuple(q(value) for value in row) for row in analytic_spec["hessian"]
        )
        analytic_root = tuple(q(value) for value in analytic_spec["root"])
        config_codebook = {
            label: tuple(q(value) for value in point)
            for label, point in config_spec["decoder_codebook"].items()
        }
    except (KeyError, TypeError, ValueError, ZeroDivisionError, OverflowError) as exc:
        raise RuntimeError(f"frozen synthetic specification is malformed: {exc}") from exc
    if config_hessian != SYNTHETIC_HESSIAN or analytic_hessian != SYNTHETIC_HESSIAN:
        raise RuntimeError("frozen specification Hessian drifts from executed evaluator")
    if analytic_root != SYNTHETIC_ROOT:
        raise RuntimeError("frozen analytic root drifts from executed evaluator")
    if config_codebook != SYNTHETIC_CODEBOOK:
        raise RuntimeError("frozen decoder codebook drifts from executed evaluator")
    if (
        config_spec.get("model") != "synthetic-quadratic-self-test"
        or config_spec.get("dimension") != 3
        or config_spec.get("free_dimension") != len(SYNTHETIC_ROOT)
        or config_spec.get("anchor_coordinates") != [0]
    ):
        raise RuntimeError("frozen dimensions/anchors drift from executed evaluator")
    if energy_spec != {
        "expression": "x^2 + 0.1*x*y + 0.9*y^2",
        "coordinates": ["x", "y"],
        "anchor": "theta_0=0",
    }:
        raise RuntimeError("frozen energy identity drifts from executed evaluator")
    if analytic_spec.get("gradient") != ["2*x + 0.1*y", "0.1*x + 1.8*y"]:
        raise RuntimeError("frozen analytic gradient drifts from executed evaluator")


verify_frozen_spec_consistency(
    SYNTHETIC_CONFIG_SPEC, SYNTHETIC_ENERGY_SPEC, SYNTHETIC_ANALYTIC_SPEC
)


SYNTHETIC_GLOBAL_CURVATURE_LOWER = _verify_frozen_model_invariants()


def verify_instance(value: Any) -> dict[str, Any]:
    path = "$.instance"
    obj = exact_fields(
        value,
        path,
        {
            "model",
            "config_sha256",
            "energy_sha256",
            "analytic_constraints_sha256",
            "dimension",
            "free_dimension",
            "anchor_coordinates",
        },
    )
    if obj["model"] != SYNTHETIC_CONFIG_SPEC["model"]:
        reject(f"{path}.model", "schema v1 accepts only its executable frozen self-test")
    expected_hashes = {
        "config_sha256": canonical_sha256(SYNTHETIC_CONFIG_SPEC),
        "energy_sha256": canonical_sha256(SYNTHETIC_ENERGY_SPEC),
        "analytic_constraints_sha256": canonical_sha256(SYNTHETIC_ANALYTIC_SPEC),
    }
    for key, expected in expected_hashes.items():
        supplied = hex_digest(obj[key], f"{path}.{key}")
        if supplied != expected:
            reject(
                f"{path}.{key}",
                f"does not identify the executable frozen model; expected {expected}",
            )
    dimension = integer(obj["dimension"], f"{path}.dimension", minimum=1)
    free_dimension = integer(obj["free_dimension"], f"{path}.free_dimension", minimum=1)
    anchors = sequence(obj["anchor_coordinates"], f"{path}.anchor_coordinates")
    if dimension != 3 or free_dimension != 2 or anchors != [0]:
        reject(path, "dimension/free_dimension/anchor_coordinates must equal frozen [3,2,[0]]")
    return obj


def verify_root_box(
    value: Any, path: str
) -> tuple[str, list[Fraction], list[Fraction]]:
    obj = exact_fields(value, path, {"lo", "hi", "root_box_sha256"})
    lo_raw = sequence(obj["lo"], f"{path}.lo")
    hi_raw = sequence(obj["hi"], f"{path}.hi")
    if len(lo_raw) != 2 or len(hi_raw) != 2:
        reject(path, "lo and hi must each have two free-coordinate entries")
    lo = [rational(v, f"{path}.lo[{i}]") for i, v in enumerate(lo_raw)]
    hi = [rational(v, f"{path}.hi[{i}]") for i, v in enumerate(hi_raw)]
    for i, (lower, upper) in enumerate(zip(lo, hi)):
        if lower >= upper:
            reject(path, f"coordinate {i} has a non-positive interval width")
        if not lower <= SYNTHETIC_ROOT[i] <= upper:
            reject(path, f"coordinate {i} does not contain the exact analytic root")
    supplied = hex_digest(obj["root_box_sha256"], f"{path}.root_box_sha256")
    expected = canonical_sha256({"lo": lo_raw, "hi": hi_raw})
    if supplied != expected:
        reject(f"{path}.root_box_sha256", f"root-box content hash mismatch; expected {expected}")
    return supplied, lo, hi


def _linear_interval(
    coefficients: tuple[Fraction, ...], lo: list[Fraction], hi: list[Fraction]
) -> tuple[Fraction, Fraction]:
    lower = q(0)
    upper = q(0)
    for coefficient, xlo, xhi in zip(coefficients, lo, hi):
        endpoints = (coefficient * xlo, coefficient * xhi)
        lower += min(endpoints)
        upper += max(endpoints)
    return lower, upper


def verify_root_validation(
    value: Any, path: str, box_lo: list[Fraction], box_hi: list[Fraction]
) -> Fraction:
    obj = exact_fields(
        value,
        path,
        {"method", "gradient_intervals", "claimed_uniqueness_lower"},
    )
    if obj["method"] != "exact-linear-box-v1":
        reject(f"{path}.method", "must be exact-linear-box-v1")
    intervals = sequence(obj["gradient_intervals"], f"{path}.gradient_intervals")
    if len(intervals) != 2:
        reject(f"{path}.gradient_intervals", "must have two entries")
    for i, raw in enumerate(intervals):
        ipath = f"{path}.gradient_intervals[{i}]"
        interval = exact_fields(raw, ipath, {"lo", "hi"})
        declared_lo = rational(interval["lo"], f"{ipath}.lo")
        declared_hi = rational(interval["hi"], f"{ipath}.hi")
        actual_lo, actual_hi = _linear_interval(
            SYNTHETIC_HESSIAN[i], box_lo, box_hi
        )
        if declared_lo > actual_lo or declared_hi < actual_hi:
            reject(
                ipath,
                "directed enclosure fails: declared interval "
                f"[{fraction_text(declared_lo)},{fraction_text(declared_hi)}] "
                "does not contain exact interval "
                f"[{fraction_text(actual_lo)},{fraction_text(actual_hi)}]",
            )
        if not declared_lo <= 0 <= declared_hi:
            reject(ipath, "must enclose zero")
    uniqueness = rational(
        obj["claimed_uniqueness_lower"], f"{path}.claimed_uniqueness_lower"
    )
    if uniqueness <= 0 or uniqueness > SYNTHETIC_GLOBAL_CURVATURE_LOWER:
        reject(
            f"{path}.claimed_uniqueness_lower",
            "must be positive and no greater than the exact frozen-model lower bound "
            f"{fraction_text(SYNTHETIC_GLOBAL_CURVATURE_LOWER)}",
        )
    # The exact gradient is Hessian*z and det(Hessian)>0, so z=0 is the unique
    # root globally.  No convergence trace is involved.
    return uniqueness


def verify_curvature(value: Any, path: str) -> Fraction:
    obj = exact_fields(value, path, {"method", "claimed_eigen_lower_bound"})
    if obj["method"] != "exact-frozen-gershgorin-v1":
        reject(f"{path}.method", "must be exact-frozen-gershgorin-v1")
    lower = rational(
        obj["claimed_eigen_lower_bound"], f"{path}.claimed_eigen_lower_bound"
    )
    if lower <= 0 or lower > SYNTHETIC_GLOBAL_CURVATURE_LOWER:
        reject(
            f"{path}.claimed_eigen_lower_bound",
            "must be positive and no greater than exact Gershgorin lower bound "
            f"{fraction_text(SYNTHETIC_GLOBAL_CURVATURE_LOWER)}",
        )
    return lower


def _distance_lower_sq_to_box(
    point: tuple[Fraction, ...], lo: list[Fraction], hi: list[Fraction]
) -> Fraction:
    squared = q(0)
    for target, lower, upper in zip(point, lo, hi):
        if lower <= target <= upper:
            distance = q(0)
        else:
            distance = min(abs(target - lower), abs(target - upper))
        squared += distance * distance
    return squared


def _distance_upper_sq_to_box(
    point: tuple[Fraction, ...], lo: list[Fraction], hi: list[Fraction]
) -> Fraction:
    squared = q(0)
    for target, lower, upper in zip(point, lo, hi):
        distance = max(abs(target - lower), abs(target - upper))
        squared += distance * distance
    return squared


def verify_decoder(
    value: Any, path: str, box_lo: list[Fraction], box_hi: list[Fraction]
) -> str:
    obj = exact_fields(
        value,
        path,
        {
            "method",
            "label",
            "nearest_distance_upper",
            "second_distance_lower",
            "certified_margin",
            "minimum_margin",
        },
    )
    if obj["method"] != "exact-frozen-codebook-v1":
        reject(f"{path}.method", "must be exact-frozen-codebook-v1")
    label = text(obj["label"], f"{path}.label")
    nearest = rational(obj["nearest_distance_upper"], f"{path}.nearest_distance_upper")
    second = rational(obj["second_distance_lower"], f"{path}.second_distance_lower")
    margin = rational(obj["certified_margin"], f"{path}.certified_margin")
    minimum = rational(obj["minimum_margin"], f"{path}.minimum_margin")
    if nearest < 0 or second < 0 or minimum <= 0:
        reject(path, "distance bounds must be nonnegative and minimum_margin positive")
    if margin != second - nearest or margin < minimum:
        reject(path, "decoder margin is inconsistent or below its pinned minimum")
    if label != "SYNTHETIC-A":
        reject(f"{path}.label", "the exact frozen root decodes only as SYNTHETIC-A")

    # Compare squares exactly.  Taking a rounded sqrt can turn a value below the
    # true distance into a purported upper bound; this direction is forbidden.
    actual_nearest_upper_sq = _distance_upper_sq_to_box(
        SYNTHETIC_CODEBOOK["SYNTHETIC-A"], box_lo, box_hi
    )
    actual_second_lower_sq = _distance_lower_sq_to_box(
        SYNTHETIC_CODEBOOK["SYNTHETIC-B"], box_lo, box_hi
    )
    if nearest * nearest < actual_nearest_upper_sq:
        reject(
            f"{path}.nearest_distance_upper",
            "nearest-distance upper bound is below the exact box distance: "
            f"claim^2={fraction_text(nearest * nearest)} < "
            f"required={fraction_text(actual_nearest_upper_sq)}",
        )
    if second * second > actual_second_lower_sq:
        reject(
            f"{path}.second_distance_lower",
            "second-distance lower bound exceeds the exact box distance: "
            f"claim^2={fraction_text(second * second)} > "
            f"available={fraction_text(actual_second_lower_sq)}",
        )
    return label


def verify_isolation(
    value: Any, path: str, root_curvature_lower: Fraction
) -> Fraction:
    obj = exact_fields(
        value,
        path,
        {"method", "radius", "hessian_lower_bound", "claimed_barrier_lower"},
    )
    if obj["method"] != "global-quadratic-ball-v1":
        reject(
            f"{path}.method",
            "must be global-quadratic-ball-v1; sampled chord/NEB evidence is not a lower bound",
        )
    radius = rational(obj["radius"], f"{path}.radius")
    curvature = rational(obj["hessian_lower_bound"], f"{path}.hessian_lower_bound")
    claimed = rational(obj["claimed_barrier_lower"], f"{path}.claimed_barrier_lower")
    if radius <= 0 or curvature <= 0 or claimed <= 0:
        reject(path, "radius, curvature, and claimed barrier must be positive")
    if curvature > root_curvature_lower or curvature > SYNTHETIC_GLOBAL_CURVATURE_LOWER:
        reject(path, "ball curvature cannot exceed either exact checked curvature lower bound")
    computed = curvature * radius * radius / 2
    if claimed > computed:
        reject(
            f"{path}.claimed_barrier_lower",
            f"claim {fraction_text(claimed)} exceeds exact m*r^2/2={fraction_text(computed)}",
        )
    return claimed


def verify_root(value: Any, index: int) -> dict[str, Any]:
    path = f"$.roots[{index}]"
    raw_obj = mapping(value, path)
    if "convergence" in raw_obj:
        reject(
            f"{path}.convergence",
            "schema v1 certifies an exact analytic root and refuses self-attested convergence traces",
        )
    if "discovery_rng" in raw_obj:
        reject(
            f"{path}.discovery_rng",
            "schema v1 performs no random discovery and refuses RNG-use self-attestation",
        )
    if "symmetry" in raw_obj:
        reject(
            f"{path}.symmetry",
            "schema v1 computes the frozen two-coordinate symmetry case and refuses rank/orbit declarations",
        )
    obj = exact_fields(
        raw_obj,
        path,
        {"root_id", "root_box", "root_validation", "curvature", "decoder", "isolation"},
    )
    root_id = text(obj["root_id"], f"{path}.root_id")
    if root_id != "root-000":
        reject(f"{path}.root_id", "must equal the frozen analytic root id root-000")
    box_hash, box_lo, box_hi = verify_root_box(obj["root_box"], f"{path}.root_box")
    uniqueness = verify_root_validation(
        obj["root_validation"], f"{path}.root_validation", box_lo, box_hi
    )
    curvature = verify_curvature(obj["curvature"], f"{path}.curvature")
    if curvature > uniqueness:
        reject(f"{path}.curvature", "curvature claim cannot exceed the checked uniqueness lower bound")
    label = verify_decoder(obj["decoder"], f"{path}.decoder", box_lo, box_hi)
    barrier = verify_isolation(obj["isolation"], f"{path}.isolation", curvature)
    return {
        "root_id": root_id,
        "box_hash": box_hash,
        "label": label,
        "barrier": barrier,
    }


def verify_certificate(value: Any) -> dict[str, Any]:
    top = exact_fields(value, "$", {"schema", "scope", "instance", "roots", "checkpoint"})
    if top["schema"] != SCHEMA:
        reject("$.schema", f"must equal {SCHEMA}")
    if top["scope"] != "synthetic-checker-self-test":
        reject(
            "$.scope",
            "schema v1 rejects full-torus evidence until a reviewed N1 evaluator exists",
        )
    instance = verify_instance(top["instance"])
    roots_raw = sequence(top["roots"], "$.roots")
    if not roots_raw:
        reject("$.roots", "must contain the frozen analytic root")

    # Preserve the semantic anti-inflation failure before the one-root frozen
    # model check so a copied root cannot hide behind a generic cardinality error.
    root_ids: list[str] = []
    labels: list[str] = []
    for i, raw in enumerate(roots_raw):
        obj = mapping(raw, f"$.roots[{i}]")
        root_ids.append(text(obj.get("root_id"), f"$.roots[{i}].root_id"))
        decoder_obj = mapping(obj.get("decoder"), f"$.roots[{i}].decoder")
        labels.append(text(decoder_obj.get("label"), f"$.roots[{i}].decoder.label"))
    if len(set(root_ids)) != len(root_ids):
        reject("$.roots", "duplicate root_id")
    if len(set(labels)) != len(labels):
        reject("$.roots", "duplicate decoder label: multiple roots with one label count once")
    if len(roots_raw) != 1:
        reject("$.roots", "the executable frozen model has exactly one analytic root")

    reports = [verify_root(raw, i) for i, raw in enumerate(roots_raw)]
    checkpoint = exact_fields(
        top["checkpoint"],
        "$.checkpoint",
        {"schema", "sequence", "stage", "previous_sha256", "payload_sha256"},
    )
    if checkpoint["schema"] != CHECKPOINT_SCHEMA or checkpoint["stage"] != "root-certified":
        reject("$.checkpoint", "malformed checkpoint schema/stage")
    if integer(checkpoint["sequence"], "$.checkpoint.sequence", minimum=1) != 1:
        reject("$.checkpoint.sequence", "schema v1 accepts only genesis sequence 1")
    previous = hex_digest(checkpoint["previous_sha256"], "$.checkpoint.previous_sha256")
    if previous != GENESIS_CHECKPOINT_SHA256:
        reject(
            "$.checkpoint.previous_sha256",
            f"must link to frozen genesis predecessor {GENESIS_CHECKPOINT_SHA256}",
        )
    supplied_payload = hex_digest(
        checkpoint["payload_sha256"], "$.checkpoint.payload_sha256"
    )
    payload = {"scope": top["scope"], "instance": instance, "roots": roots_raw}
    expected_payload = canonical_sha256(payload)
    if supplied_payload != expected_payload:
        reject(
            "$.checkpoint.payload_sha256",
            f"checkpoint payload hash mismatch; expected {expected_payload}",
        )
    minimum_barrier = min(report["barrier"] for report in reports)
    return {
        "schema": SCHEMA,
        "scope": top["scope"],
        "root_count": len(reports),
        "labels": labels,
        "minimum_barrier_lower": fraction_text(minimum_barrier),
        "payload_sha256": expected_payload,
    }


def verify_countermodel(value: Any) -> dict[str, Any]:
    top = exact_fields(value, "$", {"schema", "id", "spec", "spec_sha256"})
    if top["schema"] != COUNTERMODEL_SCHEMA:
        reject("$.schema", f"must equal {COUNTERMODEL_SCHEMA}")
    case_id = text(top["id"], "$.id")
    if case_id not in COUNTERMODEL_SPECS:
        reject("$.id", "unknown frozen countermodel")
    expected_spec = COUNTERMODEL_SPECS[case_id]
    if top["spec"] != expected_spec:
        reject("$.spec", "must equal the executable frozen countermodel specification")
    expected_hash = canonical_sha256(expected_spec)
    if hex_digest(top["spec_sha256"], "$.spec_sha256") != expected_hash:
        reject("$.spec_sha256", f"must equal frozen countermodel hash {expected_hash}")

    spec = mapping(top["spec"], "$.spec")
    hessian = _matrix(spec["hessian"], "$.spec.hessian", 2)
    if hessian[0][1] != hessian[1][0]:
        reject("$.spec.hessian", "must be symmetric")

    if case_id == "saddle-quadratic":
        critical = _vector(spec["critical_point"], "$.spec.critical_point", 2)
        direction = _vector(spec["witness_direction"], "$.spec.witness_direction", 2)
        curvature = _quadratic(hessian, direction)
        if _mat_vec(hessian, critical) != (q(0), q(0)):
            reject("$.spec.critical_point", "must be an exact critical point")
        if direction == (q(0), q(0)) or curvature >= 0:
            reject("$.spec", "saddle witness must have strictly negative exact curvature")
        return {
            "id": case_id,
            "witness": "negative-curvature direction",
            "curvature": fraction_text(curvature),
        }

    if case_id == "unanchored-gauge":
        if spec["anchor_coordinates"] != []:
            reject("$.spec.anchor_coordinates", "gauge countermodel must be unanchored")
        critical = _vector(spec["critical_point"], "$.spec.critical_point", 2)
        direction = _vector(spec["witness_direction"], "$.spec.witness_direction", 2)
        image = _mat_vec(hessian, direction)
        if _mat_vec(hessian, critical) != (q(0), q(0)):
            reject("$.spec.critical_point", "must be an exact critical point")
        if direction == (q(0), q(0)) or image != (q(0), q(0)):
            reject("$.spec", "gauge witness must be a nonzero exact Hessian null direction")
        return {
            "id": case_id,
            "witness": "unanchored zero-curvature gauge direction",
            "curvature": "0",
        }

    if case_id == "curved-low-path":
        if hessian[0][0] <= 0 or _det2(hessian) <= 0:
            reject("$.spec.hessian", "path countermodel requires a convex quadratic")
        root = _vector(spec["root"], "$.spec.root", 2)
        radius = rational(spec["radius"], "$.spec.radius")
        claimed = rational(
            spec["false_claimed_barrier_lower"], "$.spec.false_claimed_barrier_lower"
        )
        chord = tuple(
            _vector(raw, f"$.spec.sampled_high_chord[{i}]", 2)
            for i, raw in enumerate(sequence(spec["sampled_high_chord"], "$.spec.sampled_high_chord"))
        )
        path = tuple(
            _vector(raw, f"$.spec.explicit_curved_path[{i}]", 2)
            for i, raw in enumerate(sequence(spec["explicit_curved_path"], "$.spec.explicit_curved_path"))
        )
        if len(chord) != 2 or len(path) < 3 or chord[0] != root or path[0] != root:
            reject("$.spec", "paths must begin at the root and have their frozen lengths")
        if _mat_vec(hessian, root) != (q(0), q(0)):
            reject("$.spec.root", "must be an exact critical point")
        if _norm_sq(chord[-1]) != radius * radius or _norm_sq(path[-1]) != radius * radius:
            reject("$.spec", "both paths must end on the exact radius boundary")
        if any(_norm_sq(point) > radius * radius for point in path[:-1]):
            reject("$.spec.explicit_curved_path", "pre-boundary vertices must remain inside the ball")
        if path[1][0] == 0:
            reject("$.spec.explicit_curved_path", "middle vertex must make the path non-collinear")
        high_chord_energy = _energy(hessian, chord[-1]) - _energy(hessian, root)
        path_vertex_energies = [_energy(hessian, point) - _energy(hessian, root) for point in path]
        path_upper = max(path_vertex_energies)
        # Positive-definite quadratic energy is convex; on each polyline segment
        # its value is at most the maximum of the endpoint values.  Therefore
        # the maximum vertex energy is an exact continuous-path upper bound.
        if claimed <= 0 or high_chord_energy < claimed or path_upper >= claimed:
            reject("$.spec", "frozen paths do not refute the purported chord lower bound")
        return {
            "id": case_id,
            "witness": "explicit curved path below sampled high chord",
            "sampled_chord_energy": fraction_text(high_chord_energy),
            "continuous_path_upper": fraction_text(path_upper),
            "false_claimed_lower": fraction_text(claimed),
        }

    raise RuntimeError("unreachable countermodel dispatch")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)
    try:
        artifact = load_json_strict(args.artifact)
        if artifact.get("schema") == COUNTERMODEL_SCHEMA:
            report = verify_countermodel(artifact)
            kind = "COUNTERMODEL"
        else:
            report = verify_certificate(artifact)
            kind = "CERTIFICATE"
    except CertificateError as exc:
        print(f"REJECT {exc}", file=sys.stderr)
        return 1
    if args.as_json:
        print(json.dumps({"kind": kind, **report}, sort_keys=True, separators=(",", ":")))
    else:
        print(f"PASS kind={kind} " + " ".join(f"{key}={value}" for key, value in report.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
