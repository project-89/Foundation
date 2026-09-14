"""One source-locked diagnostic command; no accuracy gate, tuning or retry."""
import hashlib
import json
import os
from pathlib import Path
import signal
import time
import unittest

from experiments.lm_core.substrate_hybrid.sh06 import model_runtime
from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1 import process_control as control
from . import evaluator as E, protocol as P, test_instrument

FOLDER = Path(__file__).resolve().parent
ROOT = FOLDER.parents[3]
HISTORY = (("plain", "rr02_composition_v1/instrument_result.json"),
           ("native", "rr02_native_chat_v1/instrument_result.g1.json"))


def verify_source():
    raw = (FOLDER / "source_lock.json").read_bytes()
    for name, expected in json.loads(raw)["pins"].items():
        path = ROOT / name
        if path.is_symlink() or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("source identity drift: " + name)
    return hashlib.sha256(raw).hexdigest()


def interrupted(signum, frame):
    raise RuntimeError("diagnostic interrupted by signal " + str(signum))


def worker_result(raw):
    records = [json.loads(line) for line in raw.splitlines()]
    if len(records) != 166:
        raise ValueError("incomplete NDJSON census")
    E.exact_fields(records[0], "header")
    E.exact_fields(records[-1], "final")
    header, final = records[0]["header"], records[-1]["final"]
    E.exact_fields(header, "parameters_before eos_token_id")
    E.exact_fields(final, "parameters_after forward_counts elapsed_seconds")
    for record in records[1:-1]:
        E.exact_fields(record, "row")
    before = header["parameters_before"]
    if (type(before) is not str or len(before) != 64 or
            any(c not in "0123456789abcdef" for c in before) or final["parameters_after"] != before):
        raise ValueError("frozen-state digest mismatch")
    if E.finite(final["elapsed_seconds"]) < 0:
        raise ValueError("negative worker elapsed time")
    E.counts(final["forward_counts"])
    return dict(rows=[r["row"] for r in records[1:-1]], **header, **final)


def main():
    output = FOLDER / "diagnostic_result.json"
    if output.exists() or output.is_symlink():
        raise FileExistsError("exclusive diagnostic result already exists; no replay")
    budget = control.Budget(seconds=870)
    handlers = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    result = dict(schema="rr02-cause-diagnostic-v1", credit=False, learning_executed=False,
                  scientific_execution=False, status="operational_failure", error=None)
    error = None
    try:
        result["source_lock_sha256"] = verify_source()
        budget.phase = "twenty_non_model_fixtures"
        budget.check()
        tests = unittest.defaultTestLoader.loadTestsFromModule(test_instrument)
        tested = unittest.TextTestRunner(verbosity=2).run(tests)
        result["unit_tests"] = dict(run=tested.testsRun, failures=len(tested.failures),
                                    errors=len(tested.errors), skipped=len(tested.skipped))
        if not tested.wasSuccessful() or tested.testsRun != 20 or tested.skipped:
            raise RuntimeError("fixed non-model fixture gate failed")
        result["rulers"] = E.rulers()
        budget.phase = "pinned_runtime_authentication"
        budget.check()
        runtime_lock = json.loads((FOLDER.parent / "sh06/runtime_lock.json").read_text())
        python, model_dir = model_runtime.locate(ROOT, runtime_lock)
        budget.check()
        os.environ.update(PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1",
                          TRANSFORMERS_OFFLINE="1", TOKENIZERS_PARALLELISM="false")
        payload = json.dumps(P.contexts(), sort_keys=True, allow_nan=False).encode()
        if len(payload) > 65536:
            raise ValueError("oversized public context batch")
        budget.phase = "164_context_scoring_reference_and_greedy_diagnostic"
        raw = control.run_bounded([str(python), str(FOLDER / "worker.py"), str(model_dir)], budget, payload)
        model = worker_result(raw)
        result["model"] = model
        result["summary"] = E.summarize(model["rows"], model["eos_token_id"])
        if model["forward_counts"] != result["summary"]["forward_counts"] or sum(model["forward_counts"].values()) > 3772:
            raise ValueError("batch forward census drift")
        # Historical files are authenticated source inputs but are read only
        # AFTER the one new worker completes. They never enter model contexts.
        result["historical_analysis"] = []
        for fmt, name in HISTORY:
            path = FOLDER.parent / name
            saved = path.read_bytes()
            result["historical_analysis"].append(dict(
                path=path.relative_to(ROOT).as_posix(), sha256=hashlib.sha256(saved).hexdigest(),
                **E.history_comparison(json.loads(saved), fmt, model["rows"])))
        if verify_source() != result["source_lock_sha256"]:
            raise ValueError("source lock changed during diagnostic")
        budget.phase = "complete_diagnostic_validation"
        budget.check()
        result["status"] = "diagnostic_complete"
    except BaseException as exc:
        error = exc
        result.update(status="operational_failure", error=repr(exc))
    finally:
        for sig, handler in handlers.items():
            signal.signal(sig, handler)
        result["resources"] = dict(elapsed_seconds=time.monotonic() - budget.started,
            peak_observed_rss_bytes=budget.peak_observed_rss, worker_stream_bytes=budget.stream_bytes,
            outer_seconds_limit=900, checker_seconds_limit=870, rss_ceiling_bytes=control.RSS_BYTES,
            disk_floor_bytes=control.FREE_BYTES, stream_ceiling_bytes=control.STREAM_BYTES,
            measurement="sampled checker plus cooperative owned group; not a hard OS bound")
        encoded = (json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()
        with output.open("xb") as stream:
            stream.write(encoded)
        print(json.dumps(dict(result_path=output.relative_to(ROOT).as_posix(), bytes=len(encoded),
                              sha256=hashlib.sha256(encoded).hexdigest(), status=result["status"],
                              resources=result["resources"]), sort_keys=True), flush=True)
    if error is not None:
        raise RuntimeError("RR02 cause diagnostic operational failure; partial evidence preserved, no retry") from error


if __name__ == "__main__":
    main()
