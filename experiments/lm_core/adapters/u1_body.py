"""Pure U(1) formula adapter for Foundation's Kuramoto body.

This module advances no state.  It binds float64 implementations of the exact
finite formulas to named Foundation declarations and exposes the runtime
normalization bridge ``K_energy = K_runtime / 2``.  Its honest scope is formula
conformance only.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import subprocess
from pathlib import Path
from typing import Any

import numpy as np


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BINDING_PATH = HERE / "u1_body_binding.json"
ADAPTER_ID = "lm-core-u1-formula-v1"
EXPECTED_CLAIM_ID = "LM-BODY-RECIPROCAL"
EXPECTED_RUNG_IDS = ["BODY-1", "BODY-2", "BODY-3"]
EXPECTED_AUTHORITY = "formula_binding_only_no_dynamics_or_rung_credit"
EXPECTED_FORMAL_DECLARATIONS = {
    "Foundation/Rung0_Substrate/Kuramoto.lean": [
        "Foundation.Rung0.kuramotoEnergy",
        "Foundation.Rung0.kuramotoGrad",
        "Foundation.Rung0.kuramoto_hasGradientAt",
    ],
    "Foundation/Rung0_Substrate/Cancellation.lean": [
        "Foundation.Rung0.symPart",
        "Foundation.Rung0.kuramotoEnergy_eq_symPart",
        "Foundation.Rung0.kuramotoGrad_eq_symPart",
    ],
    "Foundation/Rung0_Substrate/EngineRuntimeBridge.lean": [
        "Foundation.Rung0.EngineEnergySnapshot.toKuramotoMatrix",
        "Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt",
        "Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad",
    ],
}
EXPECTED_BOUNDARIES = [
    "Float64 formula conformance is not a real-number theorem or a binary32 refinement.",
    "No phase step, numerical integrator, settling, convergence, learning, or task capability is implemented.",
    "Only reciprocal non-negative runtime couplings enter the runtime bridge; general canonical energy/gradient formulas remain algebraic.",
    "Claim-level formal proof does not close BODY-1, BODY-2, or BODY-3.",
]
HEX_40 = re.compile(r"[0-9a-f]{40}")
HEX_64 = re.compile(r"[0-9a-f]{64}")


class U1FormulaError(ValueError):
    """Fail-closed U(1) adapter input or provenance error."""


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _git_blob_id(value: bytes) -> str:
    header = f"blob {len(value)}\0".encode("ascii")
    return hashlib.sha1(header + value, usedforsecurity=False).hexdigest()


def _strict_json(path: Path) -> dict[str, Any]:
    def reject_constant(token: str) -> None:
        raise U1FormulaError(f"non-finite JSON constant: {token}")

    def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise U1FormulaError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    value = json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=unique_object,
        parse_constant=reject_constant,
    )
    if not isinstance(value, dict):
        raise U1FormulaError("binding must be a JSON object")
    return value


def _git(*args: str) -> bytes:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise U1FormulaError(f"Git binding check failed: {detail}")
    return result.stdout


def verify_formal_binding(binding_path: Path = BINDING_PATH) -> dict[str, Any]:
    binding = _strict_json(binding_path)
    expected_top = {
        "schema_version", "adapter_id", "authority", "binding_commit", "claim_id",
        "formal_basis", "known_boundaries", "rung_ids",
    }
    if set(binding) != expected_top:
        raise U1FormulaError("binding has unexpected fields")
    if type(binding["schema_version"]) is not int or binding["schema_version"] != 1:
        raise U1FormulaError("binding schema version mismatch")
    if type(binding["adapter_id"]) is not str or binding["adapter_id"] != ADAPTER_ID:
        raise U1FormulaError("binding identity mismatch")
    if type(binding["authority"]) is not str or binding["authority"] != EXPECTED_AUTHORITY:
        raise U1FormulaError("binding authority mismatch")
    if type(binding["claim_id"]) is not str or binding["claim_id"] != EXPECTED_CLAIM_ID:
        raise U1FormulaError("binding claim mismatch")
    if binding["rung_ids"] != EXPECTED_RUNG_IDS:
        raise U1FormulaError("binding rung scope mismatch")
    if binding["known_boundaries"] != EXPECTED_BOUNDARIES:
        raise U1FormulaError("binding boundaries mismatch")
    commit = binding["binding_commit"]
    if type(commit) is not str or HEX_40.fullmatch(commit) is None:
        raise U1FormulaError("binding commit must be a full lowercase object ID")
    if subprocess.run(
        ["git", "merge-base", "--is-ancestor", commit, "HEAD"],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    ).returncode != 0:
        raise U1FormulaError("binding commit is not an ancestor of HEAD")
    seen_paths: set[str] = set()
    if not isinstance(binding["formal_basis"], list) or len(binding["formal_basis"]) != len(
        EXPECTED_FORMAL_DECLARATIONS
    ):
        raise U1FormulaError("formal basis inventory mismatch")
    for record in binding["formal_basis"]:
        expected_record = {"path", "blob", "bytes", "sha256", "declarations"}
        if not isinstance(record, dict) or set(record) != expected_record:
            raise U1FormulaError("formal basis record has unexpected fields")
        path = record["path"]
        if not isinstance(path, str) or path.startswith("/") or ".." in Path(path).parts:
            raise U1FormulaError("formal basis path must be repository-relative")
        if type(record["bytes"]) is not int or record["bytes"] < 0:
            raise U1FormulaError("formal basis byte count must be a non-negative integer")
        if type(record["blob"]) is not str or HEX_40.fullmatch(record["blob"]) is None:
            raise U1FormulaError("formal basis blob must be a full lowercase object ID")
        if type(record["sha256"]) is not str or HEX_64.fullmatch(record["sha256"]) is None:
            raise U1FormulaError("formal basis SHA-256 must be a lowercase digest")
        if not isinstance(record["declarations"], list) or not all(
            type(name) is str for name in record["declarations"]
        ):
            raise U1FormulaError("formal basis declarations must be a string list")
        if path in seen_paths:
            raise U1FormulaError("duplicate formal basis path")
        seen_paths.add(path)
        raw = (ROOT / path).read_bytes()
        if len(raw) != record["bytes"] or _sha256(raw) != record["sha256"]:
            raise U1FormulaError(f"formal basis byte mismatch: {path}")
        if _git_blob_id(raw) != record["blob"]:
            raise U1FormulaError(f"formal basis blob mismatch: {path}")
        committed_blob = _git("rev-parse", f"{commit}:{path}").decode().strip()
        if committed_blob != record["blob"] or _git("show", f"{commit}:{path}") != raw:
            raise U1FormulaError(f"formal basis commit mismatch: {path}")
        if record["declarations"] != EXPECTED_FORMAL_DECLARATIONS.get(path):
            raise U1FormulaError(f"formal basis declaration mismatch: {path}")
    if seen_paths != set(EXPECTED_FORMAL_DECLARATIONS):
        raise U1FormulaError("formal basis path set mismatch")
    return binding


def _strict_float64_array(value: Any, *, label: str) -> np.ndarray:
    def validate_source_scalar(item: Any) -> None:
        if isinstance(item, np.ndarray):
            for child in item.flat:
                validate_source_scalar(child)
            return
        if isinstance(item, (list, tuple)):
            for child in item:
                validate_source_scalar(child)
            return
        if isinstance(item, (bool, np.bool_)):
            raise U1FormulaError(f"{label} must not contain boolean values")
        if isinstance(item, (int, np.integer)):
            integer = int(item)
            try:
                converted_integer = float(integer)
            except (OverflowError, ValueError) as error:
                raise U1FormulaError(
                    f"{label} contains an integer not representable as float64"
                ) from error
            if not math.isfinite(converted_integer) or int(converted_integer) != integer:
                raise U1FormulaError(
                    f"{label} contains an integer not exactly representable as float64"
                )
            return
        if isinstance(item, (float, np.floating)):
            if isinstance(item, np.floating) and item.dtype.itemsize > 8:
                raise U1FormulaError(f"{label} contains a float wider than float64")
            if not math.isfinite(float(item)):
                raise U1FormulaError(f"{label} contains a non-finite value")
            return
        raise U1FormulaError(f"{label} must contain real non-boolean numeric values")

    validate_source_scalar(value)
    raw = np.asarray(value)
    if raw.dtype.kind not in {"f", "i", "u"} or raw.dtype.itemsize > 8:
        raise U1FormulaError(f"{label} must contain real non-boolean numeric values")
    try:
        with np.errstate(over="raise", invalid="raise"):
            converted = raw.astype(np.float64, casting="unsafe", copy=False)
            if raw.dtype.kind in {"i", "u"} and not np.array_equal(
                converted.astype(raw.dtype, casting="unsafe"), raw
            ):
                raise U1FormulaError(f"{label} contains an integer not exactly representable as float64")
    except (FloatingPointError, OverflowError, TypeError, ValueError) as error:
        if isinstance(error, U1FormulaError):
            raise
        raise U1FormulaError(f"{label} cannot be represented as float64") from error
    if not np.all(np.isfinite(converted)):
        raise U1FormulaError(f"{label} contains a non-finite value")
    return converted


def _phase_vector(phase: Any) -> np.ndarray:
    value = _strict_float64_array(phase, label="phase")
    if value.ndim != 1 or value.size == 0:
        raise U1FormulaError("phase must be a non-empty rank-1 vector")
    return value


def _square_matrix(coupling: Any, n: int) -> np.ndarray:
    if type(n) is not int or n <= 0:
        raise U1FormulaError("matrix dimension must be a positive integer")
    value = _strict_float64_array(coupling, label="coupling")
    if value.shape != (n, n):
        raise U1FormulaError(f"coupling must have shape {(n, n)}")
    return value


def symmetric_part(coupling: Any) -> np.ndarray:
    value = _strict_float64_array(coupling, label="coupling")
    if value.ndim != 2 or value.shape[0] != value.shape[1] or value.shape[0] == 0:
        raise U1FormulaError("coupling must be a non-empty square matrix")
    try:
        with np.errstate(over="raise", invalid="raise"):
            result = (value + value.T) / 2.0
    except FloatingPointError as error:
        raise U1FormulaError("symmetric-part evaluation overflowed float64") from error
    if not np.all(np.isfinite(result)):
        raise U1FormulaError("symmetric-part evaluation produced a non-finite value")
    return result


def kuramoto_energy(phase: Any, energy_coupling: Any) -> float:
    """``-sum_ij K_ij cos(phi_i-phi_j)`` (Foundation double sum)."""

    phi = _phase_vector(phase)
    coupling = _square_matrix(energy_coupling, phi.size)
    try:
        with np.errstate(over="raise", invalid="raise"):
            delta = phi[:, None] - phi[None, :]
            result = float(-np.sum(coupling * np.cos(delta), dtype=np.float64))
    except FloatingPointError as error:
        raise U1FormulaError("energy evaluation overflowed float64") from error
    if not math.isfinite(result):
        raise U1FormulaError("energy evaluation produced a non-finite value")
    return result


def kuramoto_gradient(phase: Any, energy_coupling: Any) -> np.ndarray:
    """Coordinate form of Foundation's double-summed ``kuramotoGrad``."""

    phi = _phase_vector(phase)
    coupling = _square_matrix(energy_coupling, phi.size)
    try:
        with np.errstate(over="raise", invalid="raise"):
            delta = phi[:, None] - phi[None, :]
            bond = coupling * np.sin(delta)
            result = np.sum(bond, axis=1) - np.sum(bond, axis=0)
    except FloatingPointError as error:
        raise U1FormulaError("gradient evaluation overflowed float64") from error
    if not np.all(np.isfinite(result)):
        raise U1FormulaError("gradient evaluation produced a non-finite value")
    return result


def validate_runtime_coupling(runtime_coupling: Any, n: int) -> np.ndarray:
    coupling = _square_matrix(runtime_coupling, n)
    if np.any(coupling < 0.0):
        raise U1FormulaError("runtime coupling must be non-negative")
    if not np.array_equal(coupling, coupling.T):
        raise U1FormulaError("runtime coupling must be exactly reciprocal")
    return coupling


def runtime_to_energy_coupling(runtime_coupling: Any, n: int) -> np.ndarray:
    """Mandatory bridge for the double-summed energy: ``K_energy=K_runtime/2``."""

    result = validate_runtime_coupling(runtime_coupling, n) / 2.0
    if not np.all(np.isfinite(result)):
        raise U1FormulaError("runtime normalization produced a non-finite value")
    return result


def runtime_drift(phase: Any, runtime_coupling: Any) -> np.ndarray:
    """Exact-real formula computed by one reciprocal runtime neighbor sum."""

    phi = _phase_vector(phase)
    coupling = validate_runtime_coupling(runtime_coupling, phi.size)
    try:
        with np.errstate(over="raise", invalid="raise"):
            result = np.sum(coupling * np.sin(phi[None, :] - phi[:, None]), axis=1)
    except FloatingPointError as error:
        raise U1FormulaError("runtime drift evaluation overflowed float64") from error
    if not np.all(np.isfinite(result)):
        raise U1FormulaError("runtime drift evaluation produced a non-finite value")
    return result


class U1FormulaAdapter:
    """Verified formula surface; deliberately contains no step or solver."""

    def __init__(self) -> None:
        self.binding = verify_formal_binding()

    def identity(self) -> dict[str, Any]:
        return {
            "adapter_id": ADAPTER_ID,
            "adapter_sha256": _sha256(Path(__file__).read_bytes()),
            "binding_sha256": _sha256(BINDING_PATH.read_bytes()),
            "authority": self.binding["authority"],
        }

    @staticmethod
    def energy(phase: Any, energy_coupling: Any) -> float:
        return kuramoto_energy(phase, energy_coupling)

    @staticmethod
    def gradient(phase: Any, energy_coupling: Any) -> np.ndarray:
        return kuramoto_gradient(phase, energy_coupling)

    @staticmethod
    def runtime_energy_coupling(runtime_coupling: Any, n: int) -> np.ndarray:
        return runtime_to_energy_coupling(runtime_coupling, n)

    @staticmethod
    def drift(phase: Any, runtime_coupling: Any) -> np.ndarray:
        return runtime_drift(phase, runtime_coupling)
