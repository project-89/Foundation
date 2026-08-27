#!/usr/bin/env python3
"""Validate source custody and the compact P2 learning-rule summary."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
import signal
import stat
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_rule_probe_v1 import model, runner


DESIGN_SHA256 = "2d3b52fb658e313e320d7629c2780a56c5887f9e19161922aa3510eb9ef5aa3d"
ACTIVATED_CUE_MODEL_SHA256 = (
    "4ca1dc7c6c1eaa39d016a197d27ff477276c06eb4dfd73d37566c1128e26337c"
)
ACTIVATED_P2_RUNNER_SHA256 = (
    "78ec303c91e6846955022a54317a82e4ca4fac261a94df99237c54259c637049"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def check_static_source(*, allow_result: bool) -> dict[str, Any]:
    require(
        runner.sha256_file(ROOT / runner.DESIGN_RELATIVE) == DESIGN_SHA256,
        "protocol design digest drift",
    )
    require(
        runner.sha256_file(
            ROOT / "experiments/lm_core/nursery_cue_association_frontier_v1/model.py"
        )
        == ACTIVATED_CUE_MODEL_SHA256,
        "activated cue model digest drift",
    )
    require(
        runner.sha256_file(
            ROOT
            / "experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/run.py"
        )
        == ACTIVATED_P2_RUNNER_SHA256,
        "activated P2 diagnostic source drift",
    )
    binding = runner.validate_predecessor_binding()
    require(
        binding["decision_sha256"] == runner.PREDECESSOR_DECISION_SHA256
        and binding["result_sha256"] == runner.PREDECESSOR_RESULT_SHA256,
        "predecessor binding drift",
    )
    expected_package = {
        relative
        for relative in runner.SOURCE_PATHS
        if relative.startswith(runner.PACKAGE_RELATIVE.as_posix() + "/")
    }
    if allow_result:
        expected_package.add(runner.RESULT_RELATIVE.as_posix())
    package = ROOT / runner.PACKAGE_RELATIVE
    actual_package = {
        path.relative_to(ROOT).as_posix()
        for path in package.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    require(actual_package == expected_package, "package path census drift")
    require(len(runner.SOURCE_PATHS) == 7, "source path census drift")
    require(
        not any(path.name == "__pycache__" or path.suffix == ".pyc" for path in package.rglob("*")),
        "bytecode cache leaked into source custody",
    )
    source_text = "\n".join(
        (ROOT / relative).read_text(encoding="utf-8")
        for relative in runner.SOURCE_PATHS
    )
    require(
        all(seed not in source_text for seed in model.cue.SCIENTIFIC_SEED_TEXT),
        "scientific seed text leaked into rule probe",
    )
    model_text = (ROOT / runner.PACKAGE_RELATIVE / "model.py").read_text(
        encoding="utf-8"
    )
    model_tree = ast.parse(model_text)
    imports = [node for node in ast.walk(model_tree) if isinstance(node, ast.ImportFrom)]
    require(
        any(
            node.module == "experiments.lm_core.nursery_cue_association_frontier_v1"
            and any(alias.name == "model" and alias.asname == "cue" for alias in node.names)
            for node in imports
        ),
        "activated cue model is not imported directly",
    )
    require(
        any(
            node.module
            == "experiments.lm_core.nursery_cue_p2_field_alignment_v1_diagnostic"
            and any(alias.name == "run" and alias.asname == "predecessor" for alias in node.names)
            for node in imports
        ),
        "activated P2 diagnostic is not imported directly",
    )
    forbidden_calls = {
        "pair_perturbation",
        "rng_for",
        "scientific_seed_values",
        "stable_seed",
    }
    calls = [node for node in ast.walk(model_tree) if isinstance(node, ast.Call)]
    require(
        not any(
            isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls
            for node in calls
        ),
        "RNG or scientific seed call appears in rule-probe model",
    )
    require(
        "np." + "random" not in model_text,
        "random namespace appears in rule-probe model",
    )
    return {
        "activated_imports_direct": True,
        "package_paths": len(actual_package),
        "rng_calls": 0,
        "scientific_seed_instantiation": False,
        "source_paths": len(runner.SOURCE_PATHS),
    }


def validate_result(path: Path) -> dict[str, Any]:
    require(
        path.resolve() == (ROOT / runner.RESULT_RELATIVE).resolve(),
        "result is not at the canonical package path",
    )
    raw = path.read_bytes()
    require(len(raw) <= runner.RESULT_LIMIT_BYTES, "result exceeds 256 KiB")
    metadata = path.stat(follow_symlinks=False)
    require(stat.S_ISREG(metadata.st_mode), "result is not a regular file")
    require(metadata.st_nlink == 1, "result has unexpected hard links")
    require(metadata.st_mode & 0o222 == 0, "result is writable")
    result = json.loads(raw)
    require(raw == runner.stable_bytes(result), "result is not stable JSON")
    require(model.cue.all_finite(result), "result contains unsupported evidence")
    require(result["schema"] == model.SCHEMA, "schema drift")
    require(result["diagnostic_id"] == model.DIAGNOSTIC_ID, "identity drift")
    require(result["scientific_credit"] is False, "result claimed scientific credit")
    require(result["status"] == "diagnostic_complete", "result incomplete")
    require(result["terminal_token"] in model.TERMINAL_TOKENS, "terminal vocabulary drift")
    require(
        result["terminal_token"] == model.classifier(result["classification_inputs"]),
        "terminal classifier does not recompute",
    )
    require(result["source_manifest"] == runner.source_manifest(), "source manifest drift")
    require(
        result["predecessor_binding"] == runner.validate_predecessor_binding(),
        "result predecessor binding drift",
    )
    require(
        result["configuration"]["rng_calls"] == 0
        and result["configuration"]["scientific_seed_instantiation"] is False
        and result["configuration"]["zero_perturbation"] is True,
        "seedless configuration drift",
    )
    recomputed = runner.build_summary(
        deadline=time.monotonic() + runner.INTERNAL_WALL_SECONDS
    )
    require(raw == runner.stable_bytes(recomputed), "result does not exactly recompute")
    return {
        "bytes": len(raw),
        "result_sha256": runner.sha256_bytes(raw),
        "terminal_token": result["terminal_token"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source-only", action="store_true")
    group.add_argument("--result", type=Path)
    args = parser.parse_args()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("P2 rule-probe source contract exceeded 30 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(runner.INTERNAL_WALL_SECONDS)
    started = time.monotonic()
    try:
        static = check_static_source(allow_result=args.result is not None)
        result = None if args.result is None else validate_result(args.result)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)
    print(
        json.dumps(
            {
                "elapsed_seconds": round(time.monotonic() - started, 6),
                "result": result,
                "static": static,
                "status": "NURSERY_CUE_ASSOCIATION_RULE_PROBE_V1_SOURCE_PASS",
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (
        RuntimeError,
        model.RuleProbeError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_P2_RULE_PROBE: {exc}", file=sys.stderr)
        raise SystemExit(2)
