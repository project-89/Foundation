"""One registered engineering invocation; a negative table is saved, not tuned."""
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import sys
import time
import unittest

from experiments.lm_core.substrate_hybrid.sh06 import model_runtime
from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1 import process_control as control
from . import evaluator, test_instrument

FOLDER = Path(__file__).resolve().parent
ROOT = FOLDER.parents[3]


def verify_source():
    lock = json.loads((FOLDER / "source_lock.json").read_text())
    for name, expected in lock["pins"].items():
        path = ROOT / name
        if path.is_symlink() or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("source identity drift: " + name)
    return hashlib.sha256((FOLDER / "source_lock.json").read_bytes()).hexdigest()


def interrupted(signum, frame):
    raise RuntimeError("instrument interrupted by signal " + str(signum))


def main():
    output = FOLDER / "instrument_result.g1.json"
    if output.exists() or output.is_symlink():
        raise FileExistsError("exclusive result already exists; no replay")
    budget = control.Budget(seconds=836)
    handlers = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    result = {"schema": "rr02-native-chat-instrument-v1", "credit": False,
              "learning_executed": False, "scientific_execution": False,
              "status": "operational_failure", "error": None}
    error = None
    try:
        result["source_lock_sha256"] = verify_source()
        budget.phase = "non_model_unit_fixtures"
        budget.check()
        tests = unittest.defaultTestLoader.loadTestsFromModule(test_instrument)
        tested = unittest.TextTestRunner(verbosity=2).run(tests)
        result["unit_tests"] = {"run": tested.testsRun, "failures": len(tested.failures),
                                "errors": len(tested.errors), "skipped": len(tested.skipped)}
        if not tested.wasSuccessful() or tested.testsRun != 17 or tested.skipped:
            raise RuntimeError("fixed non-model unit fixture gate failed")
        result["rulers"] = evaluator.rulers()
        budget.phase = "pinned_runtime_authentication"
        budget.check()
        runtime_lock = json.loads((FOLDER.parent / "sh06/runtime_lock.json").read_text())
        python, model_dir = model_runtime.locate(ROOT, runtime_lock)
        budget.check()
        # These are passed only to the isolated, exact local interpreter. No package
        # installs, model download, global environment or shared runtime mutation.
        os.environ.update(PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1",
                          HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
                          TOKENIZERS_PARALLELISM="false")
        batch = evaluator.queries()
        payload = json.dumps(batch, sort_keys=True, allow_nan=False).encode()
        budget.phase = "72_actual_frozen_model_queries"
        raw = control.run_bounded([str(python), str(FOLDER / "worker.py"), str(model_dir)], budget, payload)
        model_result = json.loads(raw)
        if type(model_result) is not dict or set(model_result) != {
                "rows", "parameters_before", "parameters_after", "elapsed_seconds"}:
            raise ValueError("noncanonical worker result")
        before = model_result["parameters_before"]
        if (type(before) is not str or len(before) != 64 or
                any(c not in "0123456789abcdef" for c in before) or
                model_result["parameters_after"] != before):
            raise ValueError("model frozen-state digest mismatch")
        elapsed = model_result["elapsed_seconds"]
        if type(elapsed) not in (int, float) or not math.isfinite(elapsed) or elapsed < 0:
            raise ValueError("invalid worker elapsed time")
        result["model"] = model_result
        result["summary"] = evaluator.summarize(model_result["rows"])
        result["status"] = result["summary"]["status"]
        if verify_source() != result["source_lock_sha256"]:
            raise ValueError("source lock changed during command")
        budget.phase = "complete_census_validation"
        budget.check()
    except BaseException as exc:
        error = exc
        result.update(status="operational_failure", error=repr(exc))
    finally:
        for sig, handler in handlers.items():
            signal.signal(sig, handler)
        result["resources"] = {"elapsed_seconds": time.monotonic() - budget.started,
                               "peak_observed_rss_bytes": budget.peak_observed_rss,
                               "worker_stream_bytes": budget.stream_bytes,
                               "outer_seconds_limit": 866, "checker_seconds_limit": 836,
                               "rss_ceiling_bytes": control.RSS_BYTES,
                               "disk_floor_bytes": control.FREE_BYTES,
                               "stream_ceiling_bytes": control.STREAM_BYTES,
                               "measurement": "sampled checker plus cooperative owned group; not a hard OS bound"}
        encoded = (json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()
        with output.open("xb") as stream:
            stream.write(encoded)
        print(json.dumps({"result_path": output.relative_to(ROOT).as_posix(),
                          "bytes": len(encoded), "sha256": hashlib.sha256(encoded).hexdigest(),
                          "status": result["status"], "resources": result["resources"]}, sort_keys=True), flush=True)
    if error is not None:
        raise RuntimeError("RR02 instrument operational failure; evidence preserved") from error
    if result["status"] != "instrument_ready":
        raise RuntimeError("RR02 native-chat vehicle infeasible; no prompt/model tuning or retry")


if __name__ == "__main__":
    main()
