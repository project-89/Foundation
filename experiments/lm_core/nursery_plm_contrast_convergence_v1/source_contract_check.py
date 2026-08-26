#!/usr/bin/env python3
"""Validate source custody and the sole compact contrast diagnostic result."""

from __future__ import annotations

import argparse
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
from experiments.lm_core.nursery_plm_contrast_convergence_v1.model import (
    ASSOCIATIONS,
    CHAINS,
    CONFIGURATIONS,
    ROLES,
    SAMPLE_COUNT,
    SECONDARY_TOKENS,
    TERMINAL_TOKENS,
    all_finite,
    classifier,
    role_gates,
)
from experiments.lm_core.nursery_plm_contrast_convergence_v1.run import (
    DESIGN_RELATIVE,
    HYPOTHESIS_RELATIVE,
    RESULT_LIMIT_BYTES,
    SEEDS,
    SOURCE_PATHS,
    aggregate_arms,
    aggregate_role_gates,
    sha256_file,
    source_manifest,
    stable_bytes,
)


DESIGN_SHA256 = "9098ca5b32f171117302e0f433e9c368eeb7b2d18fab052be8ef2d19ca090b59"
EXPECTED_HYPOTHESIS_DEFINITION = (
    "483d5fda47d87367d3e5419e731cca7ac2622b9c785118ae1341d9c061077635"
)
RESULT_RELATIVE = (
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/"
    "diagnostic_summary.json"
)
RECOVERY_CANDIDATE_SHA256 = (
    "134b6a8647a3480a1ee4884eafb5e3a462e9705e7c6fe98f63cb1a528f28ff99"
)
RECOVERY_CANDIDATE_RELATIVE = (
    "program/living_mind/work_objects/"
    "lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b/candidate/"
    f"{RECOVERY_CANDIDATE_SHA256}.json"
)
RECOVERY_RESULT_SHA256 = (
    "21f5419ef6d1baf261a4e2b180bb234fb9680a4c83d571f0b998a3a9d422b611"
)
RECOVERY_CHANGED_SOURCE_PATHS = frozenset(
    {
        "experiments/lm_core/nursery_plm_contrast_convergence_v1/"
        "source_contract_check.py",
        "experiments/lm_core/nursery_plm_contrast_convergence_v1/"
        "tests/test_contrast_convergence.py",
    }
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def forbidden_payload_key(value: Any) -> str | None:
    forbidden = {
        "states",
        "trajectories",
        "matrices",
        "contrast_vectors",
        "checkpoints",
        "per_trial",
        "trials",
    }
    if isinstance(value, dict):
        for key, row in value.items():
            if key in forbidden:
                return key
            found = forbidden_payload_key(row)
            if found is not None:
                return found
    elif isinstance(value, list):
        for row in value:
            found = forbidden_payload_key(row)
            if found is not None:
                return found
    return None


def check_package_path_census(
    actual_paths: set[str], *, allow_result: bool
) -> None:
    expected_paths = set(SOURCE_PATHS)
    if allow_result:
        expected_paths.add(RESULT_RELATIVE)
    require(actual_paths == expected_paths, "package contains unreviewed paths")


def check_recovery_source_transition(
    sealed_source: dict[str, str], current_source: dict[str, str]
) -> None:
    expected_paths = set(SOURCE_PATHS)
    require(set(sealed_source) == expected_paths, "sealed source manifest path drift")
    require(set(current_source) == expected_paths, "current source manifest path drift")
    changed = {
        path
        for path in expected_paths
        if sealed_source[path] != current_source[path]
    }
    require(
        changed == RECOVERY_CHANGED_SOURCE_PATHS,
        "recovery source changes exceed the validator/test correction",
    )


def recovery_candidate_source_manifest(
    candidate: dict[str, Any], *, result_sha256: str
) -> dict[str, str]:
    require(
        candidate.get("object_sha256") == RECOVERY_CANDIDATE_SHA256,
        "recovery Candidate identity drift",
    )
    require(
        candidate.get("work_spec_sha256")
        == "7c1bf5ba818fa82e5744080ba148c6bc5f7c3d5a8976f385ac9ec2d0e808d217",
        "recovery Candidate WorkSpec drift",
    )
    rows = candidate.get("content_inventory")
    require(isinstance(rows, list), "recovery Candidate inventory absent")
    by_path = {row.get("path"): row for row in rows if isinstance(row, dict)}
    require(len(by_path) == len(rows), "recovery Candidate inventory duplicates paths")
    require(
        by_path.get(RESULT_RELATIVE, {}).get("sha256")
        == result_sha256
        == RECOVERY_RESULT_SHA256,
        "sealed result differs from recovery Candidate",
    )
    manifest = {
        path: str(by_path.get(path, {}).get("sha256", ""))
        for path in SOURCE_PATHS
    }
    require(
        all(len(value) == 64 for value in manifest.values()),
        "recovery Candidate source inventory is incomplete",
    )
    return manifest


def check_static_source(*, allow_result: bool = False) -> None:
    require(sha256_file(ROOT / DESIGN_RELATIVE) == DESIGN_SHA256, "design digest drift")
    hypothesis = json.loads((ROOT / HYPOTHESIS_RELATIVE).read_text(encoding="utf-8"))
    require(
        hypothesis["definition_sha256"] == EXPECTED_HYPOTHESIS_DEFINITION,
        "hypothesis definition identity drift",
    )
    require(
        definition_sha256(hypothesis) == EXPECTED_HYPOTHESIS_DEFINITION,
        "hypothesis definition digest does not recompute",
    )
    package = ROOT / "experiments/lm_core/nursery_plm_contrast_convergence_v1"
    actual_paths = {
        path.relative_to(ROOT).as_posix()
        for path in package.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    require(len(SOURCE_PATHS) == 7, "reviewed source-path census drift")
    check_package_path_census(actual_paths, allow_result=allow_result)
    diagnostic_seed_tokens = tuple(str(seed) for seed in SEEDS)
    test_text = (ROOT / SOURCE_PATHS[-1]).read_text(encoding="utf-8")
    require("990002" in test_text, "synthetic seed is absent from focused tests")
    require(
        all(token not in test_text for token in diagnostic_seed_tokens),
        "diagnostic seed leaked into tests",
    )
    run_text = (ROOT / SOURCE_PATHS[2]).read_text(encoding="utf-8")
    require(
        all(run_text.count(token) == 1 for token in diagnostic_seed_tokens),
        "diagnostic seed has unexpected source reach",
    )
    for relative in SOURCE_PATHS:
        if relative == SOURCE_PATHS[2]:
            continue
        text = (ROOT / relative).read_text(encoding="utf-8")
        require(
            all(token not in text for token in diagnostic_seed_tokens),
            f"diagnostic seed leaked outside governed runner: {relative}",
        )


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--result", type=Path)
    group.add_argument("--source-only", action="store_true")
    parser.add_argument(
        "--historical-candidate",
        type=Path,
        help="exact predecessor Candidate for no-rerun sealed-result recovery",
    )
    args = parser.parse_args()
    require(
        args.historical_candidate is None or args.result is not None,
        "historical Candidate requires result validation",
    )
    if args.result is not None:
        require(
            args.result.resolve() == (ROOT / RESULT_RELATIVE).resolve(),
            "result path is not the canonical diagnostic output",
        )
    check_static_source(allow_result=args.result is not None)
    if args.source_only:
        print(
            "PLM_CONTRAST_CONVERGENCE_V1_STATIC_SOURCE_PASS: "
            "seven reviewed paths; synthetic seed only"
        )
        return 0
    require(args.result is not None, "result path absent")

    raw = args.result.read_bytes()
    require(len(raw) <= RESULT_LIMIT_BYTES, "result exceeds 512 KiB")
    result = json.loads(raw)
    require(raw == stable_bytes(result), "result is not stable JSON")
    require(all_finite(result), "result contains nonfinite or unsupported evidence")
    metadata = args.result.stat(follow_symlinks=False)
    require(stat.S_ISREG(metadata.st_mode), "result is not a regular file")
    require(metadata.st_nlink == 1, "result has unexpected hard links")
    require(metadata.st_mode & 0o222 == 0, "result is writable")
    require(forbidden_payload_key(result) is None, "result contains forbidden bulk payload")

    require(result["schema"] == "nursery-plm-contrast-convergence-v1-diagnostic-v1", "schema drift")
    require(result["experiment_id"] == "NURSERY_PLM_CONTRAST_CONVERGENCE_V1", "identity drift")
    require(result["status"] == "diagnostic_complete", "diagnostic incomplete")
    require(result["scientific_credit"] is False, "diagnostic claimed scientific credit")
    require(result["terminal_token"] in TERMINAL_TOKENS, "terminal vocabulary drift")
    require(result["secondary_token"] in SECONDARY_TOKENS, "secondary vocabulary drift")
    require(
        (result["terminal_token"], result["secondary_token"]) == classifier(result),
        "classifier does not recompute",
    )

    config = result["configuration"]
    require(config["seeds"] == list(SEEDS), "seed custody drift")
    require(config["associations"] == list(range(ASSOCIATIONS)), "association custody drift")
    require(config["chains"] == CHAINS, "chain census drift")
    require(config["sample_count"] == SAMPLE_COUNT, "sample census drift")
    require(set(config["configurations"]) == set(CONFIGURATIONS), "horizon configuration drift")
    for name, pair in CONFIGURATIONS.items():
        require(
            config["configurations"][name]
            == {"free_burn": pair[0], "signed_burn": pair[1]},
            f"{name} horizon drift",
        )

    custody = result["custody"]
    require(custody["design_sha256"] == DESIGN_SHA256, "result design custody drift")
    require(
        custody["hypothesis_sha256"] == sha256_file(ROOT / HYPOTHESIS_RELATIVE),
        "result hypothesis file custody drift",
    )
    current_source = source_manifest()
    if args.historical_candidate is None:
        require(custody["source_sha256"] == current_source, "source manifest drift")
    else:
        require(
            args.historical_candidate.resolve()
            == (ROOT / RECOVERY_CANDIDATE_RELATIVE).resolve(),
            "historical Candidate path is not the exact recovery authority",
        )
        candidate_raw = args.historical_candidate.read_bytes()
        candidate = json.loads(candidate_raw)
        require(candidate_raw == stable_bytes(candidate), "historical Candidate is not stable JSON")
        sealed_source = recovery_candidate_source_manifest(
            candidate, result_sha256=sha256_file(args.result)
        )
        require(
            custody["source_sha256"] == sealed_source,
            "result source custody differs from recovery Candidate inventory",
        )
        check_recovery_source_transition(sealed_source, current_source)
    require(custody["stream_purpose_unique"] is True, "stream purpose custody failed")

    cells = result["cells"]
    require(len(cells) == len(SEEDS) * ASSOCIATIONS, "cell census drift")
    identities = {(row["seed"], row["association"]) for row in cells}
    expected = {(seed, association) for seed in SEEDS for association in range(ASSOCIATIONS)}
    require(identities == expected, "cell identity census drift")
    for cell in cells:
        counts = cell["edge_role_counts"]
        require(counts["ALL"] == 128, "carrier edge census drift")
        require(counts["NONSS"] == counts["SO"] + counts["OO"], "NONSS role count drift")
        require(counts["ALL"] == counts["SS"] + counts["SO"] + counts["OO"], "role union count drift")
        require(cell["gates"] == role_gates(cell["ensemble"]), "cell gate recomputation drift")
        for configuration in CONFIGURATIONS:
            for role in ROLES:
                metric = cell["ensemble"]["configurations"][configuration][role]
                require(metric["chain_count"] == CHAINS, "ensemble chain count drift")
                require(metric["edge_count"] == counts[role], "ensemble edge count drift")
                require(len(metric["mean_digest_sha256"]) == 64, "mean digest shape drift")
        plus = cell["ep_updates"]["ep_nonss_plus"]
        minus = cell["ep_updates"]["ep_nonss_minus"]
        require(abs(plus["unique_edge_norm"] - 0.05) <= 1e-12, "plus norm drift")
        require(abs(minus["unique_edge_norm"] - 0.05) <= 1e-12, "minus norm drift")
        require(
            math.isclose(
                cell["ep_updates"]["energy_sign_separation"],
                minus["energy_delta"] - plus["energy_delta"],
                rel_tol=0.0,
                abs_tol=1e-14,
            ),
            "energy sign separation drift",
        )
        dense = cell["oracles"]["dense_stationary_oracle"]
        require(dense["variable_edge_count"] == 496, "dense oracle is not all-pair")
        require(dense["matrix_rank"] == 31 and dense["matrix_nullity"] == 465, "dense oracle rank identity drift")
        require(dense["affine_range_feasible"] is True, "dense affine contradiction")
        for arm in ("sparse_stationary_oracle", "dense_stationary_oracle"):
            oracle = cell["oracles"][arm]
            basin = cell["contraction"][arm]
            require(
                basin["basin_evaluated"] == oracle["fixed_sphere_feasible"],
                f"{arm} infeasibility/evolution custody drift",
            )
        displacement_digests = {
            row["displacement_digest_sha256"]
            for row in cell["contraction"].values()
            if row["basin_evaluated"]
        }
        require(
            len(displacement_digests) == 1,
            "contraction arms did not share exact displacement bytes",
        )

    require(result["gates"]["by_role"] == aggregate_role_gates(cells), "aggregate role gates drift")
    require(
        result["gates"]["sign_all_cells"]
        == all(bool(cell["ep_updates"]["sign_gate"]) for cell in cells),
        "aggregate sign gate drift",
    )
    require(result["arms"] == aggregate_arms(cells), "arm aggregates drift")
    require(result["validity_passed"] is True, "assay validity failed")
    print("PLM_CONTRAST_CONVERGENCE_V1_SOURCE_PASS: compact credit-false diagnostic complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
