#!/usr/bin/env python3
"""Static and hostile source contract for Nursery EP Mode Lineage V1."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from model import (
    base_groups,
    fingerprint,
    fingerprint_distance,
    merge_carrier,
    split_carrier,
    topology_query_normal,
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    import numpy as np

    prereg = json.loads((HERE / "preregistration.json").read_text())
    calibration = json.loads((HERE / "calibration_summary.json").read_text())
    qualification = json.loads((HERE / "qualification_summary.json").read_text())
    design = ROOT / prereg["experiment_design"]
    require(design.is_file(), "design preregistration is absent")
    require(sha256_file(design) == prereg["experiment_design_sha256"], "design digest drift")
    amendment = ROOT / prereg["fingerprint"]["qualification_amendment"]
    require(amendment.is_file(), "qualification amendment is absent")
    require(
        sha256_file(amendment) == prereg["fingerprint"]["qualification_amendment_sha256"],
        "qualification amendment digest drift",
    )
    ancestor = subprocess.run(
        ["git", "merge-base", "--is-ancestor", prereg["experiment_design_commit"], "HEAD"],
        cwd=ROOT,
        check=False,
    )
    require(ancestor.returncode == 0, "design commit is not ancestral")
    selected = calibration["selected"]
    execution = prereg["execution"]
    learning = prereg["learning"]
    require(selected["cue_steps"] == execution["cue_steps"] == 800, "selected cue drift")
    require(selected["query_replicates"] == execution["query_replicates"] == 8, "replicate drift")
    require(selected["split_count"] == execution["split_count"] == 4, "split-count drift")
    require(selected["sibling_coupling"] == execution["sibling_coupling"] == 3.0, "sibling drift")
    require(selected["strength"] == learning["conflict_protection_strength"] == 8.0, "protection drift")
    require(
        selected["post_growth_base_update_scale"] == learning["post_growth_base_update_scale"] == 0.5,
        "base-update scale drift",
    )
    require(qualification["passed"] is False and qualification["scientific_credit"] is False, "qualification status drift")
    metrics = qualification["metrics"]
    endpoints = prereg["primary_endpoints"]
    predicates = qualification["predicates"]
    require(metrics["final_pooled_fidelity"] >= endpoints["final_pooled_fidelity_min"], "final fidelity drift")
    require(metrics["maximum_prior_fidelity_drop"] > endpoints["maximum_prior_fidelity_drop"], "negative interference result drift")
    require(metrics["maximum_growth_fingerprint_distance"] > endpoints["mode_lineage_fingerprint_distance_max"], "negative lineage result drift")
    require(metrics["maximum_merge_fingerprint_distance"] <= endpoints["mode_lineage_fingerprint_distance_max"], "merge lineage drift")
    require(metrics["post_growth_pooled_fidelity"] >= endpoints["post_growth_pooled_fidelity_min"], "growth recall drift")
    require(metrics["post_merge_pooled_fidelity"] >= endpoints["post_merge_pooled_fidelity_min"], "merge recall drift")
    require(metrics["no_write_pooled_fidelity"] <= endpoints["no_write_pooled_fidelity_max"], "no-write result drift")
    require(metrics["restart_answers_exact"] is True, "restart result drift")
    require(
        predicates["interference_bound"] is False
        and predicates["lineage_growth"] is False
        and all(
            value is True
            for key, value in predicates.items()
            if key not in {"interference_bound", "lineage_growth"}
        ),
        "negative predicate family drift",
    )

    rng = np.random.Generator(np.random.PCG64(991))
    upper = np.triu(rng.normal(size=(32, 32)), 1)
    coupling = upper + upper.T
    grown, groups, selected_nodes = split_carrier(coupling, count=4, sibling_coupling=3.0)
    require(len(selected_nodes) == 4 and grown.shape == (36, 36), "growth shape drift")
    require(np.array_equal(merge_carrier(grown, groups), coupling), "split/merge is not exact")
    theta = rng.normal(size=32)
    signature = fingerprint(theta)
    require(len(signature) == 8, "fingerprint component count drift")
    require(fingerprint_distance(signature, fingerprint(theta + 1.7)) < 1e-14, "global-phase invariance failed")
    cycle_rotated = np.concatenate((np.roll(theta[:16], 7), np.roll(theta[16:], 7)))
    require(fingerprint_distance(signature, fingerprint(cycle_rotated)) < 1e-14, "cycle-origin invariance failed")
    require(all(group == (index,) for index, group in enumerate(base_groups())), "base topology drift")
    base_bank = topology_query_normal(3, "contract/query", 32, (7,))
    grown_bank = topology_query_normal(3, "contract/query", 36, (7,))
    require(np.array_equal(base_bank, grown_bank[:, :32]), "query-bank logical prefix drift")

    forbidden = subprocess.run(
        [
            str(ROOT / "experiments/lm_core/run_exact_python.sh"),
            str(HERE / "runner.py"),
            "--mode",
            "governed",
            "--out-dir",
            "/tmp/nursery-mode-lineage-forbidden-governed",
        ],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        text=True,
    )
    require(forbidden.returncode != 0, "qualification runner accepted governed mode")
    require(not Path("/tmp/nursery-mode-lineage-forbidden-governed").exists(), "forbidden mode wrote output")
    print("MODE_LINEAGE_SOURCE_CONTRACT_PASS: sealed negative qualification; no science")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
