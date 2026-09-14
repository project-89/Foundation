"""One registered provisioning-and-qualification command, with preserved failures."""
import hashlib
import json
import os
from pathlib import Path
import signal
import time
import unittest

from experiments.lm_core.substrate_hybrid.sh06 import model_runtime
from . import evaluator as E, protocol as P, process_control as control, provision, test_instrument

FOLDER = Path(__file__).resolve().parent
ROOT = FOLDER.parents[3]


def verify_source():
    raw = (FOLDER / "source_lock.json").read_bytes()
    for name, expected in json.loads(raw)["pins"].items():
        path = ROOT / name
        if path.is_symlink() or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("source identity drift: " + name)
    return hashlib.sha256(raw).hexdigest()


def interrupted(signum, frame):
    raise RuntimeError("qualification interrupted by signal " + str(signum))


def parse_worker(raw):
    records = [json.loads(line) for line in raw.splitlines()]
    if len(records) != 76:
        raise ValueError("worker NDJSON census")
    E.fields(records[0], "header")
    E.fields(records[-1], "final")
    header, final = records[0]["header"], records[-1]["final"]
    E.fields(header, "parameters_before model_id revision")
    E.fields(final, "parameters_after forward_counts elapsed_seconds")
    lock = json.loads((FOLDER / "model_lock.json").read_text())
    if (header["model_id"], header["revision"]) != (lock["model_id"], lock["revision"]):
        raise ValueError("worker model identity")
    digest = header["parameters_before"]
    if type(digest) is not str or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest) or digest != final["parameters_after"]:
        raise ValueError("frozen state digest mismatch")
    if E.finite(final["elapsed_seconds"]) < 0:
        raise ValueError("negative worker time")
    E.counts(final["forward_counts"])
    for record in records[1:-1]:
        E.fields(record, "row")
    return dict(rows=[r["row"] for r in records[1:-1]], **header, **final)


def main():
    output = FOLDER / "qualification_result.json"
    if output.exists() or output.is_symlink():
        raise FileExistsError("exclusive result exists; no automatic replay")
    budget = control.Budget(seconds=3570)
    handlers = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    result = dict(schema="rr02-qwen-qualification-v1", credit=False, learning_executed=False,
                  scientific_execution=False, status="operational_failure", error=None)
    error = None
    try:
        result["source_lock_sha256"] = verify_source()
        budget.phase = "sixteen_non_model_fixtures"
        budget.check()
        tested = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_instrument))
        result["unit_tests"] = dict(run=tested.testsRun, errors=len(tested.errors), failures=len(tested.failures), skipped=len(tested.skipped))
        if not tested.wasSuccessful() or tested.testsRun != 16 or tested.skipped:
            raise RuntimeError("non-model fixture gate failed")
        budget.phase = "existing_runtime_authentication"
        budget.check()
        python, _ = model_runtime.locate(ROOT, json.loads((FOLDER.parent / "sh06/runtime_lock.json").read_text()))
        budget.check()
        model_dir, result["provision"] = provision.provision(ROOT, FOLDER, budget)
        os.environ.update(PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1",
                          TRANSFORMERS_OFFLINE="1", TOKENIZERS_PARALLELISM="false")
        budget.phase = "74_frozen_Qwen_contexts"
        payload = json.dumps(P.contexts(), sort_keys=True, allow_nan=False).encode()
        raw = control.run_bounded([str(python), str(FOLDER / "worker.py"), str(model_dir)], budget, payload)
        result["model"] = parse_worker(raw)
        result["summary"] = E.summarize(result["model"]["rows"])
        counts = result["model"]["forward_counts"]
        if counts != result["summary"]["forward_counts"] or sum(counts.values()) > 814:
            raise ValueError("batch forward census")
        if verify_source() != result["source_lock_sha256"]:
            raise ValueError("source lock changed during qualification")
        budget.phase = "complete_census_validation"
        budget.check()
        result["status"] = result["summary"]["status"]
    except BaseException as exc:
        error = exc
        result.update(status="operational_failure", error=repr(exc))
    finally:
        for sig, handler in handlers.items():
            signal.signal(sig, handler)
        result["resources"] = dict(elapsed_seconds=time.monotonic() - budget.started,
            peak_observed_rss_bytes=budget.peak_observed_rss, worker_stream_bytes=budget.stream_bytes,
            checker_seconds_limit=3570, outer_seconds_limit=3600, rss_ceiling_bytes=control.RSS_BYTES,
            disk_floor_bytes=control.FREE_BYTES, stream_ceiling_bytes=control.STREAM_BYTES,
            measurement="sampled checker plus owned cooperative group; not a hard OS bound")
        seal = provision.write_new(output, result)
        print(json.dumps(dict(result_path=output.relative_to(ROOT).as_posix(), **seal, status=result["status"], resources=result["resources"]), sort_keys=True), flush=True)
    if error is not None:
        raise RuntimeError("RR02 replacement operational failure; evidence preserved") from error
    if result["status"] != "instrument_ready":
        raise RuntimeError("RR02 replacement failed the unchanged complete-fact gate; no automatic tuning/retry")


if __name__ == "__main__":
    main()
