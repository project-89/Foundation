#!/usr/bin/env python3
"""Fail-closed checker for N2 strict-minimum witness bundles (schema v1).

Version 1 deliberately accepts only the synthetic checker self-test scope.  It
checks the algebra and integrity of interval-root, curvature, symmetry,
decoder, isolation, checkpoint, and deterministic-RNG witnesses.  It does not
evaluate the full N1 trigonometric energy; therefore a full C9 continuation is
rejected until a later schema version contains a reviewed model evaluator.

The checker is Python-stdlib-only and treats unknown fields, JSON duplicate
keys, binary floating-point JSON numbers, symlinks, and non-canonical witness
relations as errors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


SCHEMA = "foundation.n2-strict-minimum/v1"
CHECKPOINT_SCHEMA = "foundation.n2-strict-minimum-checkpoint/v1"
MAX_BYTES = 2_000_000
DECIMAL_RE = re.compile(r"^-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX32_RE = re.compile(r"^[0-9a-f]{32}$")

# The only model executable in schema v1.  Keeping it tiny makes the checker a
# real arithmetic certificate test rather than a parser demo.  Free coordinates
# are (x,y), with H = x^2 + 0.1*x*y + 0.9*y^2 and exact Hessian below.
SYNTHETIC_HESSIAN = (
    (Decimal("2.00"), Decimal("0.10")),
    (Decimal("0.10"), Decimal("1.80")),
)
SYNTHETIC_ROOT = (Decimal("0"), Decimal("0"))
SYNTHETIC_CODEBOOK = {
    "SYNTHETIC-A": (Decimal("0"), Decimal("0")),
    "SYNTHETIC-B": (Decimal("1"), Decimal("0")),
}
SYNTHETIC_CONFIG_SPEC = {
    "model": "synthetic-quadratic-self-test",
    "dimension": 3,
    "free_dimension": 2,
    "anchor_coordinates": [0],
    "free_hessian": [["2.00", "0.10"], ["0.10", "1.80"]],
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
    "hessian": [["2.00", "0.10"], ["0.10", "1.80"]],
}


class CertificateError(ValueError):
    """A deterministic, user-facing certificate rejection."""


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


def boolean(value: Any, path: str) -> bool:
    if not isinstance(value, bool):
        reject(path, "must be a boolean")
    return value


def decimal(value: Any, path: str) -> Decimal:
    if not isinstance(value, str) or DECIMAL_RE.fullmatch(value) is None:
        reject(path, "must be a canonical decimal string (JSON floats are forbidden)")
    try:
        out = Decimal(value)
    except InvalidOperation:
        reject(path, "invalid decimal")
    if not out.is_finite():
        reject(path, "must be finite")
    return out


def hex_digest(value: Any, path: str, *, short: bool = False) -> str:
    value = text(value, path)
    pattern = HEX32_RE if short else HEX64_RE
    if pattern.fullmatch(value) is None:
        reject(path, f"must be {32 if short else 64} lowercase hexadecimal characters")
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
        reject("$", "certificate path must not be a symlink")
    if not path.is_file():
        reject("$", "certificate path is not a regular file")
    if path.stat().st_size > MAX_BYTES:
        reject("$", f"certificate exceeds {MAX_BYTES} bytes")
    try:
        raw = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        reject("$", f"cannot read UTF-8 certificate: {exc}")
    try:
        value = json.loads(raw, object_pairs_hook=_no_duplicate_keys)
    except CertificateError:
        raise
    except json.JSONDecodeError as exc:
        reject("$", f"malformed JSON: {exc.msg} at line {exc.lineno}, column {exc.colno}")
    return mapping(value, "$")


def verify_rng(value: Any, path: str) -> None:
    obj = exact_fields(
        value,
        path,
        {"algorithm", "seed_material", "seed_hex", "python_hash_used"},
    )
    if obj["algorithm"] != "sha256-v1":
        reject(f"{path}.algorithm", "must be deterministic sha256-v1; salted/hash RNG is forbidden")
    material = text(obj["seed_material"], f"{path}.seed_material")
    seed = hex_digest(obj["seed_hex"], f"{path}.seed_hex", short=True)
    expected = hashlib.sha256(material.encode("utf-8")).hexdigest()[:32]
    if seed != expected:
        reject(f"{path}.seed_hex", f"does not equal SHA-256(seed_material)[:32]; expected {expected}")
    if boolean(obj["python_hash_used"], f"{path}.python_hash_used"):
        reject(f"{path}.python_hash_used", "Python hash() is salted and forbidden")


def verify_instance(value: Any) -> tuple[dict[str, Any], int]:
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
            "rng",
        },
    )
    if obj["model"] != "synthetic-quadratic-self-test":
        reject(
            f"{path}.model",
            "schema v1 has no reviewed full-N1 evaluator and accepts only the synthetic self-test",
        )
    supplied_hashes = {
        "config_sha256": hex_digest(obj["config_sha256"], f"{path}.config_sha256"),
        "energy_sha256": hex_digest(obj["energy_sha256"], f"{path}.energy_sha256"),
        "analytic_constraints_sha256": hex_digest(
            obj["analytic_constraints_sha256"], f"{path}.analytic_constraints_sha256"
        ),
    }
    expected_hashes = {
        "config_sha256": canonical_sha256(SYNTHETIC_CONFIG_SPEC),
        "energy_sha256": canonical_sha256(SYNTHETIC_ENERGY_SPEC),
        "analytic_constraints_sha256": canonical_sha256(SYNTHETIC_ANALYTIC_SPEC),
    }
    for key, supplied in supplied_hashes.items():
        if supplied != expected_hashes[key]:
            reject(
                f"{path}.{key}",
                "does not identify the executable v1 synthetic model; "
                f"expected {expected_hashes[key]}",
            )
    dimension = integer(obj["dimension"], f"{path}.dimension", minimum=1)
    free_dimension = integer(obj["free_dimension"], f"{path}.free_dimension", minimum=1)
    if free_dimension >= dimension:
        reject(f"{path}.free_dimension", "must be smaller than dimension because an anchor is required")
    anchors = sequence(obj["anchor_coordinates"], f"{path}.anchor_coordinates")
    if not anchors:
        reject(f"{path}.anchor_coordinates", "must contain at least one clamped coordinate")
    checked = [integer(v, f"{path}.anchor_coordinates[{i}]", minimum=0) for i, v in enumerate(anchors)]
    if checked != sorted(set(checked)) or checked[-1] >= dimension:
        reject(f"{path}.anchor_coordinates", "must be sorted, unique, and inside the instance dimension")
    if dimension - len(checked) != free_dimension:
        reject(f"{path}.free_dimension", "must equal dimension minus the number of anchors")
    verify_rng(obj["rng"], f"{path}.rng")
    return obj, free_dimension


def verify_root_box(
    value: Any, path: str, d: int
) -> tuple[str, list[Decimal], list[Decimal]]:
    obj = exact_fields(value, path, {"lo", "hi", "root_box_sha256"})
    lo_raw = sequence(obj["lo"], f"{path}.lo")
    hi_raw = sequence(obj["hi"], f"{path}.hi")
    if len(lo_raw) != d or len(hi_raw) != d:
        reject(path, f"lo and hi must each have free_dimension={d} entries")
    lo = [decimal(v, f"{path}.lo[{i}]") for i, v in enumerate(lo_raw)]
    hi = [decimal(v, f"{path}.hi[{i}]") for i, v in enumerate(hi_raw)]
    for i, (lower, upper) in enumerate(zip(lo, hi)):
        if not lower < upper:
            reject(path, f"coordinate {i} has a non-positive interval width")
        if not lower <= SYNTHETIC_ROOT[i] <= upper:
            reject(path, f"coordinate {i} does not contain the executable model's exact root")
    supplied = hex_digest(obj["root_box_sha256"], f"{path}.root_box_sha256")
    expected = canonical_sha256({"lo": lo_raw, "hi": hi_raw})
    if supplied != expected:
        reject(f"{path}.root_box_sha256", f"root box content hash mismatch; expected {expected}")
    return supplied, lo, hi


def verify_convergence(value: Any, path: str) -> None:
    obj = exact_fields(
        value,
        path,
        {
            "status",
            "termination_reason",
            "iterations",
            "max_iterations",
            "gradient_tolerance",
            "step_tolerance",
            "energy_change_tolerance",
            "final_gradient_norm",
            "final_step_norm",
            "final_energy_change",
            "trace_samples",
            "trace_sha256",
        },
    )
    if obj["status"] != "converged" or obj["termination_reason"] != "tolerance":
        reject(path, "unconverged/max-iteration endpoints are unresolved, never minima")
    iterations = integer(obj["iterations"], f"{path}.iterations", minimum=1)
    maximum = integer(obj["max_iterations"], f"{path}.max_iterations", minimum=1)
    if iterations > maximum:
        reject(f"{path}.iterations", "exceeds max_iterations")
    checks = (
        ("final_gradient_norm", "gradient_tolerance"),
        ("final_step_norm", "step_tolerance"),
        ("final_energy_change", "energy_change_tolerance"),
    )
    for actual_key, tolerance_key in checks:
        actual = decimal(obj[actual_key], f"{path}.{actual_key}")
        tolerance = decimal(obj[tolerance_key], f"{path}.{tolerance_key}")
        if actual < 0 or tolerance <= 0 or actual > tolerance:
            reject(f"{path}.{actual_key}", f"must be nonnegative and <= {tolerance_key}")
    integer(obj["trace_samples"], f"{path}.trace_samples", minimum=2)
    hex_digest(obj["trace_sha256"], f"{path}.trace_sha256")


def _linear_interval(
    coefficients: tuple[Decimal, ...], lo: list[Decimal], hi: list[Decimal]
) -> tuple[Decimal, Decimal]:
    lower = Decimal(0)
    upper = Decimal(0)
    for coefficient, xlo, xhi in zip(coefficients, lo, hi):
        endpoints = (coefficient * xlo, coefficient * xhi)
        lower += min(endpoints)
        upper += max(endpoints)
    return lower, upper


def verify_root_validation(
    value: Any, path: str, d: int, box_lo: list[Decimal], box_hi: list[Decimal]
) -> None:
    obj = exact_fields(
        value,
        path,
        {"method", "wrapped_coordinates", "gradient_intervals", "uniqueness_margin"},
    )
    if obj["method"] != "interval-newton-v1":
        reject(f"{path}.method", "must be interval-newton-v1")
    if not boolean(obj["wrapped_coordinates"], f"{path}.wrapped_coordinates"):
        reject(f"{path}.wrapped_coordinates", "torus coordinates must be explicitly wrapped")
    intervals = sequence(obj["gradient_intervals"], f"{path}.gradient_intervals")
    if len(intervals) != d:
        reject(f"{path}.gradient_intervals", f"must have free_dimension={d} entries")
    for i, raw in enumerate(intervals):
        ipath = f"{path}.gradient_intervals[{i}]"
        interval = exact_fields(raw, ipath, {"lo", "hi"})
        lo = decimal(interval["lo"], f"{ipath}.lo")
        hi = decimal(interval["hi"], f"{ipath}.hi")
        if not (lo <= 0 <= hi):
            reject(ipath, "must enclose zero")
        actual_lo, actual_hi = _linear_interval(SYNTHETIC_HESSIAN[i], box_lo, box_hi)
        if lo > actual_lo or hi < actual_hi:
            reject(
                ipath,
                f"does not enclose the executable synthetic gradient interval [{actual_lo},{actual_hi}]",
            )
    uniqueness = decimal(obj["uniqueness_margin"], f"{path}.uniqueness_margin")
    exact_gershgorin = min(
        SYNTHETIC_HESSIAN[i][i]
        - sum((abs(SYNTHETIC_HESSIAN[i][j]) for j in range(d) if j != i), Decimal(0))
        for i in range(d)
    )
    if uniqueness <= 0 or uniqueness > exact_gershgorin:
        reject(f"{path}.uniqueness_margin", "must be positive")


def verify_hessian(value: Any, path: str, d: int) -> Decimal:
    obj = exact_fields(
        value,
        path,
        {"method", "diagonal_lower", "offdiag_abs_upper", "eigen_lower_bound"},
    )
    if obj["method"] != "interval-gershgorin-v1":
        reject(f"{path}.method", "must be interval-gershgorin-v1")
    diag_raw = sequence(obj["diagonal_lower"], f"{path}.diagonal_lower")
    off_raw = sequence(obj["offdiag_abs_upper"], f"{path}.offdiag_abs_upper")
    if len(diag_raw) != d or len(off_raw) != d:
        reject(path, f"Hessian witness must have dimension {d}")
    diag = [decimal(v, f"{path}.diagonal_lower[{i}]") for i, v in enumerate(diag_raw)]
    off: list[list[Decimal]] = []
    for i, row_raw in enumerate(off_raw):
        row_values = sequence(row_raw, f"{path}.offdiag_abs_upper[{i}]")
        if len(row_values) != d:
            reject(f"{path}.offdiag_abs_upper[{i}]", f"must have {d} entries")
        row = [decimal(v, f"{path}.offdiag_abs_upper[{i}][{j}]") for j, v in enumerate(row_values)]
        if any(v < 0 for v in row):
            reject(f"{path}.offdiag_abs_upper[{i}]", "absolute upper bounds must be nonnegative")
        if row[i] != 0:
            reject(f"{path}.offdiag_abs_upper[{i}][{i}]", "diagonal entry must be zero")
        off.append(row)
    for i in range(d):
        for j in range(d):
            if off[i][j] != off[j][i]:
                reject(path, "off-diagonal absolute-bound matrix must be symmetric")
            if i != j and off[i][j] < abs(SYNTHETIC_HESSIAN[i][j]):
                reject(path, f"off-diagonal bound [{i},{j}] misses the executable synthetic Hessian")
        if diag[i] > SYNTHETIC_HESSIAN[i][i]:
            reject(path, f"diagonal lower bound {i} exceeds the executable synthetic Hessian")
    lower = decimal(obj["eigen_lower_bound"], f"{path}.eigen_lower_bound")
    if lower <= 0:
        reject(f"{path}.eigen_lower_bound", "saddle/non-positive curvature is forbidden")
    for i in range(d):
        margin = diag[i] - sum(off[i], Decimal(0))
        if margin < lower:
            reject(path, f"row {i} Gershgorin margin {margin} is below eigen_lower_bound {lower}")
    return lower


def verify_symmetry(value: Any, path: str, d: int, root_box_sha256: str) -> str:
    obj = exact_fields(
        value,
        path,
        {
            "method",
            "gauge_anchor_present",
            "free_incidence_rank",
            "representative_sha256",
            "orbit_member_sha256",
        },
    )
    if obj["method"] != "enumerated-automorphisms-v1":
        reject(f"{path}.method", "must be enumerated-automorphisms-v1")
    if not boolean(obj["gauge_anchor_present"], f"{path}.gauge_anchor_present"):
        reject(f"{path}.gauge_anchor_present", "unremoved global gauge orbit")
    rank = integer(obj["free_incidence_rank"], f"{path}.free_incidence_rank", minimum=0)
    if rank != d:
        reject(f"{path}.free_incidence_rank", "gauge/flat direction: rank must equal free_dimension")
    representative = hex_digest(obj["representative_sha256"], f"{path}.representative_sha256")
    members_raw = sequence(obj["orbit_member_sha256"], f"{path}.orbit_member_sha256")
    members = [hex_digest(v, f"{path}.orbit_member_sha256[{i}]") for i, v in enumerate(members_raw)]
    if not members or members != sorted(set(members)):
        reject(f"{path}.orbit_member_sha256", "must be nonempty, sorted, and unique")
    if representative != members[0]:
        reject(f"{path}.representative_sha256", "must be the lexicographically least orbit member")
    if members != [root_box_sha256]:
        reject(path, "the asymmetric synthetic model has the identity orbit only, represented by the root-box hash")
    return representative


def _distance_lower_to_box(
    point: tuple[Decimal, ...], lo: list[Decimal], hi: list[Decimal]
) -> Decimal:
    squared = Decimal(0)
    for target, lower, upper in zip(point, lo, hi):
        if lower <= target <= upper:
            distance = Decimal(0)
        else:
            distance = min(abs(target - lower), abs(target - upper))
        squared += distance * distance
    return squared.sqrt()


def _distance_upper_to_box(
    point: tuple[Decimal, ...], lo: list[Decimal], hi: list[Decimal]
) -> Decimal:
    squared = Decimal(0)
    for target, lower, upper in zip(point, lo, hi):
        distance = max(abs(target - lower), abs(target - upper))
        squared += distance * distance
    return squared.sqrt()


def verify_decoder(
    value: Any, path: str, box_lo: list[Decimal], box_hi: list[Decimal]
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
    if obj["method"] != "interval-nearest-v1":
        reject(f"{path}.method", "must be interval-nearest-v1")
    label = text(obj["label"], f"{path}.label")
    nearest = decimal(obj["nearest_distance_upper"], f"{path}.nearest_distance_upper")
    second = decimal(obj["second_distance_lower"], f"{path}.second_distance_lower")
    margin = decimal(obj["certified_margin"], f"{path}.certified_margin")
    minimum = decimal(obj["minimum_margin"], f"{path}.minimum_margin")
    if nearest < 0 or minimum <= 0 or margin != second - nearest or margin < minimum:
        reject(path, "decoder interval margin is inconsistent or below its pinned minimum")
    if label != "SYNTHETIC-A":
        reject(f"{path}.label", "the executable v1 synthetic root decodes only as SYNTHETIC-A")
    actual_nearest_upper = _distance_upper_to_box(
        SYNTHETIC_CODEBOOK["SYNTHETIC-A"], box_lo, box_hi
    )
    actual_second_lower = _distance_lower_to_box(
        SYNTHETIC_CODEBOOK["SYNTHETIC-B"], box_lo, box_hi
    )
    if nearest < actual_nearest_upper or second > actual_second_lower:
        reject(
            path,
            "decoder bounds do not enclose distances computed from the executable synthetic codebook",
        )
    return label


def verify_isolation(value: Any, path: str, root_lower: Decimal) -> Decimal:
    obj = exact_fields(
        value,
        path,
        {"method", "radius", "hessian_lower_bound", "claimed_barrier_lower", "energy_interval_sha256"},
    )
    if obj["method"] != "interval-hessian-ball-v1":
        reject(
            f"{path}.method",
            "sampled path/NEB/high-chord evidence is not a lower-barrier proof",
        )
    radius = decimal(obj["radius"], f"{path}.radius")
    curvature = decimal(obj["hessian_lower_bound"], f"{path}.hessian_lower_bound")
    claimed = decimal(obj["claimed_barrier_lower"], f"{path}.claimed_barrier_lower")
    hex_digest(obj["energy_interval_sha256"], f"{path}.energy_interval_sha256")
    if radius <= 0 or curvature <= 0 or curvature > root_lower or claimed <= 0:
        reject(path, "radius, curvature, and barrier must be positive; ball curvature cannot exceed root witness")
    exact_gershgorin = Decimal("1.70")
    if curvature > exact_gershgorin:
        reject(path, "ball curvature exceeds the executable synthetic energy's global lower bound")
    computed = curvature * radius * radius / Decimal(2)
    if claimed > computed:
        reject(path, f"claimed barrier {claimed} exceeds m*r^2/2 = {computed}")
    return claimed


def verify_root(value: Any, index: int, d: int) -> dict[str, Any]:
    path = f"$.roots[{index}]"
    obj = exact_fields(
        value,
        path,
        {
            "root_id",
            "root_box",
            "convergence",
            "root_validation",
            "hessian",
            "symmetry",
            "decoder",
            "isolation",
            "discovery_rng",
        },
    )
    root_id = text(obj["root_id"], f"{path}.root_id")
    box_hash, box_lo, box_hi = verify_root_box(obj["root_box"], f"{path}.root_box", d)
    verify_convergence(obj["convergence"], f"{path}.convergence")
    verify_root_validation(
        obj["root_validation"], f"{path}.root_validation", d, box_lo, box_hi
    )
    eigen_lower = verify_hessian(obj["hessian"], f"{path}.hessian", d)
    representative = verify_symmetry(
        obj["symmetry"], f"{path}.symmetry", d, box_hash
    )
    label = verify_decoder(obj["decoder"], f"{path}.decoder", box_lo, box_hi)
    barrier = verify_isolation(obj["isolation"], f"{path}.isolation", eigen_lower)
    verify_rng(obj["discovery_rng"], f"{path}.discovery_rng")
    return {
        "root_id": root_id,
        "box_hash": box_hash,
        "representative": representative,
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
            "schema v1 intentionally rejects full-torus evidence until a reviewed N1 interval evaluator exists",
        )
    instance, d = verify_instance(top["instance"])
    roots_raw = sequence(top["roots"], "$.roots")
    if not roots_raw:
        reject("$.roots", "must contain at least one validated root")

    # Cheap cross-root checks are intentionally early so the duplicate-label
    # mutation cannot be masked by a later stale copied witness field.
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
        reject("$.roots", "duplicate decoder label: multiple physical roots with one label count once")
    if root_ids != sorted(root_ids):
        reject("$.roots", "roots must be sorted by root_id")

    reports = [verify_root(raw, i, d) for i, raw in enumerate(roots_raw)]
    for field in ("box_hash", "representative"):
        values = [report[field] for report in reports]
        if len(set(values)) != len(values):
            reject("$.roots", f"duplicate {field}")

    checkpoint = exact_fields(
        top["checkpoint"],
        "$.checkpoint",
        {"schema", "sequence", "stage", "previous_sha256", "payload_sha256"},
    )
    if checkpoint["schema"] != CHECKPOINT_SCHEMA or checkpoint["stage"] != "root-certified":
        reject("$.checkpoint", "malformed checkpoint schema/stage")
    if integer(checkpoint["sequence"], "$.checkpoint.sequence", minimum=1) != len(reports):
        reject("$.checkpoint.sequence", "must equal the number of certified roots")
    hex_digest(checkpoint["previous_sha256"], "$.checkpoint.previous_sha256")
    supplied_payload = hex_digest(checkpoint["payload_sha256"], "$.checkpoint.payload_sha256")
    payload = {"scope": top["scope"], "instance": instance, "roots": roots_raw}
    expected_payload = canonical_sha256(payload)
    if supplied_payload != expected_payload:
        reject("$.checkpoint.payload_sha256", f"checkpoint payload hash mismatch; expected {expected_payload}")

    return {
        "schema": SCHEMA,
        "scope": top["scope"],
        "root_count": len(reports),
        "labels": labels,
        "minimum_barrier_lower": str(min(report["barrier"] for report in reports)),
        "payload_sha256": expected_payload,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)
    try:
        report = verify_certificate(load_json_strict(args.certificate))
    except CertificateError as exc:
        print(f"REJECT {exc}", file=sys.stderr)
        return 1
    if args.as_json:
        print(json.dumps(report, sort_keys=True, separators=(",", ":")))
    else:
        print(
            "PASS"
            f" schema={report['schema']}"
            f" scope={report['scope']}"
            f" roots={report['root_count']}"
            f" min_barrier={report['minimum_barrier_lower']}"
            f" payload_sha256={report['payload_sha256']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
