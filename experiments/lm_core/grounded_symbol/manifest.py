"""Validate the static source/toolchain manifest for built review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Mapping

from .public_contract import ContractError, canonical_json_bytes


ROOT = Path(__file__).resolve().parents[3]
MANIFEST_PATH = ROOT / "experiments/lm_core/manifests/grounded_symbol_v1_2/manifest.json"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_and_validate(path: Path = MANIFEST_PATH) -> dict[str, object]:
    raw = path.read_bytes()
    try:
        value = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ContractError("manifest is not strict JSON") from error
    if not isinstance(value, dict) or canonical_json_bytes(value) + b"\n" != raw:
        raise ContractError("manifest is not canonical one-line JSON")
    if value.get("kind") != "foundation.gsmcc.implementation_manifest.v1.2":
        raise ContractError("manifest kind mismatch")
    if value.get("authority") != "source_only_creditless_no_execution":
        raise ContractError("manifest authority mismatch")
    sources = value.get("sources")
    if not isinstance(sources, dict) or not sources:
        raise ContractError("manifest source closure is empty")
    for name, identity in sources.items():
        if not isinstance(identity, dict) or set(identity) != {"bytes", "path", "sha256"}:
            raise ContractError(f"source identity malformed: {name}")
        source = ROOT / identity["path"]
        if not source.is_file() or source.is_symlink():
            raise ContractError(f"source is absent or symlinked: {name}")
        if source.stat().st_size != identity["bytes"] or _sha(source) != identity["sha256"]:
            raise ContractError(f"source identity drift: {name}")
    worker = value.get("worker")
    if not isinstance(worker, dict) or worker.get("environment") != {}:
        raise ContractError("worker environment is not empty")
    if worker.get("argv_suffix") != ["-I", "-S", "-B", "candidate_worker.py"]:
        raise ContractError("worker argv drift")
    ceilings = worker.get("resource_ceilings")
    if ceilings != {"input_bytes": 4096, "output_bytes": 6, "timeout_seconds": 5}:
        raise ContractError("worker resource ceiling drift")
    if value.get("qualification") != {
        "official_items_instantiated": False,
        "pass_predicate": "NOT_FROZEN_VERSIONED_AMENDMENT_REQUIRED",
        "science_authorized": False,
    }:
        raise ContractError("qualification ceiling drift")
    return value
