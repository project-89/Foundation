#!/usr/bin/env python3
"""One bounded, seedless qualification of the V1.4 source donor."""
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import signal
import sys
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model, runner, validate_results
from experiments.lm_core.nursery_cue_association_frontier_v1_4.tests import test_comparator_successor
from experiments.lm_core.nursery_cue_association_frontier_v1_3 import source_contract_check as old_check


def check_static_source():
    def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    for name, expected in old_check.V1_2_SOURCE_SHA256.items():
        model.require(sha(f"experiments/lm_core/nursery_cue_association_frontier_v1_2/{name}") == expected, "V1.2 source drift")
    model.require(sha("experiments/lm_core/nursery_cue_association_frontier_v1/model.py") == "150a61e0872139eff22892b303e724246b6d7bbfc216844e31e62a4a519a3043", "base model drift")
    model.require(sha("experiments/lm_core/nursery_cue_association_frontier_v1_3/model.py") == "eefef7d1b6f854177be9fb4f7680e08e414b90c14c404c56166a9049cd1562c1", "V1.3 oracle drift")
    prereg = json.loads((ROOT / runner.PREREG_RELATIVE).read_text())
    model.require(prereg["protocol_evidence_id"] == model.PROTOCOL_ID and prereg["execution"]["command_id"] == model.COMMAND_ID, "identity drift")
    model.require(prereg["execution"]["master_seed_text"] == list(model.SCIENTIFIC_SEED_TEXT), "seed text drift")
    model.require(prereg["execution"]["master_seed_commitments_sha256"] == [model.seed_commitment(x) for x in model.SCIENTIFIC_SEED_TEXT], "seed commitment drift")
    model.require(prereg["learned_comparator_semantics"]["floor"] == model.COMPARATOR_ERROR_FLOOR == 1e-15, "floor drift")
    model.require(prereg["oracle_control_semantics"]["schema_sha256"] == sha(runner.ORACLE_SCHEMA_RELATIVE), "oracle schema drift")
    model.require(tuple(prereg["terminal_tokens_in_order"]) == model.TERMINAL_TOKENS, "terminal order drift")
    model.require(len(runner.SOURCE_PATHS) == len(set(runner.SOURCE_PATHS)), "duplicate source inventory")
    for relative in runner.SOURCE_PATHS:
        model.require((ROOT / relative).is_file() and not (ROOT / relative).is_symlink(), f"missing/linked source: {relative}")
    package_prefix = HERE.relative_to(ROOT).as_posix() + "/"
    expected = {p for p in runner.SOURCE_PATHS if p.startswith(package_prefix)}
    actual = {p.relative_to(ROOT).as_posix() for p in HERE.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    model.require(actual == expected, "source package census drift")
    return {"protocol": model.PROTOCOL_ID, "source_paths": len(runner.SOURCE_PATHS), "preregistration_sha256": sha(runner.PREREG_RELATIVE)}


def main():
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("qualification exceeded 60 seconds")))
    signal.alarm(60)
    static = check_static_source()
    with ExitStack() as stack:
        for module in (model, model.v1_2):
            for name in ("scientific_seed_values", "rng_for", "pair_perturbation", "direct_perturbations"):
                stack.enter_context(patch.object(module, name, side_effect=AssertionError("science forbidden in qualification")))
        for name in ("run_unit", "build_result"):
            stack.enter_context(patch.object(runner._runtime, name, side_effect=AssertionError("assay forbidden in qualification")))
        suite = unittest.defaultTestLoader.loadTestsFromModule(test_comparator_successor)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
    signal.alarm(0)
    model.require(result.wasSuccessful(), "V1.4 focused source qualification failed")
    print(json.dumps({**static, "tests": result.testsRun, "status": "PASS", "scientific_execution": False}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
