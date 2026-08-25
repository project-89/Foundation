#!/usr/bin/env python3
"""Static contract for the terminal negative NPD capacity calibration."""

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
from experiments.lm_core.nursery_npd_capacity_surface_v1.model import ARMS, fairness_record


HERE = Path(__file__).resolve().parent
DESIGN = ROOT / "experiments/lm_core/protocols/NURSERY_NPD_CAPACITY_SURFACE_V1_DESIGN_2026-08-25.md"
HYPOTHESIS = ROOT / "experiments/lm_core/hypotheses/LMHYP-0031.json"
SUMMARY = HERE / "calibration_summary.json"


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
    hypothesis = json.loads(HYPOTHESIS.read_text(encoding="utf-8"))
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    require(sha256_file(DESIGN) == "7a2ad85082e183600f204fa9ac39e69f5d2856ab5a7bfb1d48df081f76724922", "design digest drift")
    require(hypothesis["definition_sha256"] == definition_sha256(hypothesis), "hypothesis digest drift")
    require(summary["status"] == "calibration_negative" and summary["selected_gain"] is None, "terminal status drift")
    require(summary["scientific_credit"] is False, "calibration claimed scientific credit")
    require(summary["qualification_seeds_touched"] is False, "qualification seed custody drift")
    require(summary["artifact"] == {
        "bytes": 954389,
        "sha256": "3bd70937fce78a4b0486e92dfc24e86cc665b47af1278c07324b2891ef1e60cc",
        "storage": "external calibration result; compact aggregate committed here, no trajectories or matrices",
    }, "external artifact seal drift")
    require([row["gain"] for row in summary["gain_rows"]] == [0.01, 0.025, 0.05, 0.1], "gain grid drift")
    require(all(row["selectable"] is False for row in summary["gain_rows"]), "negative selection drift")
    require(all(row["capacities"]["2026082502"]["deep"] == 0 for row in summary["gain_rows"]), "deep negative drift")
    for seed in (2026082501, 2026082502):
        fairness = fairness_record(seed, 0.025)
        require(fairness["passed"], f"fairness drift for seed {seed}")
        require(fairness["depths"] == {"flat": 1, "shallow": 2, "deep": 3, "scrambled": 1}, "depth ladder drift")
    tests = subprocess.run(
        [
            str(ROOT / "experiments/lm_core/run_exact_python.sh"),
            str(HERE / "tests/test_capacity_surface.py"),
        ],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(tests.returncode == 0 and b"Ran 5 tests" in tests.stderr, "focused tests failed")
    require(set(ARMS) == {"flat", "shallow", "deep", "scrambled"}, "arm set drift")
    print("NPD_CAPACITY_SURFACE_V1_SOURCE_PASS: terminal sparse-vehicle calibration negative; no science")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
