#!/usr/bin/env python3
"""Static and compact-result contract for the registered bridge."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import stat
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.command_center.research_hypotheses import definition_sha256
from experiments.lm_core.nursery_plm_write_readout_bridge_v1.model import (
    CODE_GEOMETRIES,
    DIRECTIONS,
    SUPPORTS,
    classify,
)
from experiments.lm_core.nursery_plm_write_readout_bridge_v1.run import SEEDS


HERE = Path(__file__).resolve().parent
DESIGN = ROOT / "experiments/lm_core/protocols/NURSERY_PLM_WRITE_READOUT_BRIDGE_V1_DESIGN_2026-08-25.md"
HYPOTHESIS = ROOT / "experiments/lm_core/hypotheses/LMHYP-0032.json"
DESIGN_SHA256 = "f855a30e0008ee4c0a7639c84a66faa83e9fd6a1c55fec2073bada946c997800"
TOKENS = {
    "INVALID_ASSAY",
    "WRITE_ESTIMATOR_SETTLING_BOTTLENECK",
    "WRITE_DIRECTION_BOTTLENECK",
    "BASIN_INSTALLATION_BOTTLENECK",
    "SOURCE_TO_STATE_BINDING_BOTTLENECK",
    "AUTONOMOUS_RELEASE_ESCAPE_BOTTLENECK",
    "OUTPUT_BOUNDARY_OBSERVABILITY_BOTTLENECK",
    "DECODER_GEOMETRY_BOTTLENECK",
    "ONE_WRITE_ADDRESSABILITY_PASS",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def stable_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def require_finite(value: Any, path: str = "$") -> None:
    if isinstance(value, bool) or value is None or isinstance(value, (str, int)):
        return
    if isinstance(value, float):
        require(math.isfinite(value), f"non-finite numeric evidence at {path}")
        return
    if isinstance(value, list):
        for index, row in enumerate(value):
            require_finite(row, f"{path}[{index}]")
        return
    if isinstance(value, dict):
        for key, row in value.items():
            require_finite(row, f"{path}.{key}")
        return
    raise RuntimeError(f"unsupported result value at {path}: {type(value).__name__}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--result", type=Path, required=True)
    args = parser.parse_args()
    require(sha256_file(DESIGN) == DESIGN_SHA256, "design digest drift")
    hypothesis = json.loads(HYPOTHESIS.read_text(encoding="utf-8"))
    require(hypothesis["definition_sha256"] == definition_sha256(hypothesis), "hypothesis digest drift")
    raw = args.result.read_bytes()
    require(len(raw) <= 2_000_000, "result exceeds compact ceiling")
    result = json.loads(raw)
    require_finite(result)
    require(raw == stable_bytes(result), "result is not stable JSON")
    metadata = args.result.stat(follow_symlinks=False)
    require(stat.S_ISREG(metadata.st_mode), "result is not regular")
    require(metadata.st_nlink == 1 and metadata.st_mode & 0o222 == 0, "result is not sealed")
    require(result["schema"] == "nursery-plm-write-readout-bridge-v1-diagnostic-v1", "schema drift")
    require(result["experiment_id"] == "NURSERY_PLM_WRITE_READOUT_BRIDGE_V1", "identity drift")
    require(result["status"] == "diagnostic_complete", "diagnostic incomplete")
    require(result["scientific_credit"] is False, "diagnostic claimed scientific credit")
    require(result["seeds"] == list(SEEDS), "frozen seed drift")
    require(result["supports"] == list(SUPPORTS), "support set drift")
    require(result["code_geometries"] == list(CODE_GEOMETRIES), "code geometry drift")
    require(result["directions"] == list(DIRECTIONS), "write direction drift")
    require(result["terminal_token"] in TOKENS, "terminal classifier escaped frozen vocabulary")
    require(result["secondary_token"] is None or result["secondary_token"] in TOKENS, "secondary classifier drift")
    require(
        (result["terminal_token"], result["secondary_token"]) == classify(result),
        "terminal classifier does not recompute",
    )
    require(len(result["groups"]) == 16, "factorial group census drift")
    identities = {
        (row["seed"], row["code_geometry"], row["support"], row["direction"])
        for row in result["groups"]
    }
    expected = {
        (seed, geometry, support, direction)
        for seed in SEEDS
        for geometry in CODE_GEOMETRIES
        for support in SUPPORTS
        for direction in DIRECTIONS
    }
    require(identities == expected, "factorial identity census drift")
    require(all(row["metrics"]["support_exact"] for row in result["groups"]), "support custody failed")
    require(result["custody_passed"] is True, "aggregate custody failed")
    required_primary = {
        "contrast_settling_cosine",
        "contrast_settling_cosines",
        "corrected",
        "ep_energy_delta",
        "legacy_energy_delta",
    }
    require(set(result["primary"]) == required_primary, "primary summary shape drift")
    cosines = result["primary"]["contrast_settling_cosines"]
    require(len(cosines) == 2, "seed-level settling cosine census drift")
    require(result["primary"]["contrast_settling_cosine"] == min(cosines), "settling minimum drift")
    print(
        "PLM_WRITE_READOUT_BRIDGE_V1_SOURCE_PASS: registered compact diagnostic complete; no science"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
