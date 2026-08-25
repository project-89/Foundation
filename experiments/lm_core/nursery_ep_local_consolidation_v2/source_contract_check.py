#!/usr/bin/env python3
"""Static negative-source contract for local consolidation V2."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.command_center.research_hypotheses import definition_sha256
from experiments.lm_core.nursery_ep_local_consolidation_v2.model import (
    base_carrier,
    exact_hardness,
    merge_consolidated_carrier,
    split_consolidated_carrier,
)


HERE = Path(__file__).resolve().parent
DESIGN = ROOT / "experiments/lm_core/protocols/NURSERY_EP_LOCAL_CONSOLIDATION_V2_DESIGN_2026-08-25.md"
HYPOTHESIS = ROOT / "experiments/lm_core/hypotheses/LMHYP-0030.json"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> int:
    summary = json.loads((HERE / "calibration_summary.json").read_text())
    hypothesis = json.loads(HYPOTHESIS.read_text())
    require(sha256_file(DESIGN) == "96201fb01cf38c506d40d8209f927673075b4cb70c4985d79f01853bd3dd9fe4", "design digest drift")
    require(hypothesis["definition_sha256"] == definition_sha256(hypothesis), "hypothesis digest drift")
    require(summary["selected_alpha"] is None and summary["status"] == "calibration-negative", "negative selection drift")
    require(summary["scientific_credit"] is False and len(summary["rows"]) == 7, "credit/grid drift")
    require([row["alpha"] for row in summary["rows"]] == [0.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0], "alpha grid drift")
    require(all(row["passed"] is False for row in summary["rows"]), "negative row drift")
    alpha4 = summary["rows"][2]
    alpha8 = summary["rows"][3]
    require(alpha4["new_association_fidelity"] >= 0.75 and alpha4["maximum_seed_drop"] > 0.25, "plastic calibration boundary drift")
    require(alpha8["maximum_seed_drop"] <= 0.25 and alpha8["new_association_fidelity"] < 0.75, "stable calibration boundary drift")
    carrier = base_carrier()
    require(exact_hardness(carrier.hardness), "base hardness drift")
    grown, _ = split_consolidated_carrier(carrier, count=4, sibling_coupling=3.0)
    merged = merge_consolidated_carrier(grown)
    require((merged.coupling == carrier.coupling).all(), "coupling roundtrip drift")
    require((merged.hardness == carrier.hardness).all(), "hardness roundtrip drift")
    tests = subprocess.run(
        [
            str(ROOT / "experiments/lm_core/run_exact_python.sh"),
            str(HERE / "tests/test_local_consolidation.py"),
        ],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(tests.returncode == 0 and b"Ran 4 tests" in tests.stderr, "focused tests failed")
    print("LOCAL_CONSOLIDATION_V2_SOURCE_PASS: terminal negative calibration; no science")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
