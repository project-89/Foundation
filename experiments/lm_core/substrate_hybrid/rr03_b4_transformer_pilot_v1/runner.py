"""One registered frozen development pilot; no fallback model or automatic retry."""
import argparse
from hashlib import sha256
from pathlib import Path
import signal
import subprocess
import time

from experiments.lm_core.substrate_hybrid.sh06.process_harness import Budget
from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v2.runner import locate
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1.memory import costs
from . import corpus as C
from .artifacts import Store
from .backend import ModelBackend
from .experiment import ARMS, Experiment, expected_census
from .results import summarize, invalid_summary

OUTPUT = "experiments/lm_core/substrate_hybrid/rr03_b4_transformer_pilot_v1/artifacts/pilot_v1"


def interrupted(signum, _frame):
    raise InterruptedError(f"B4 interrupted by signal {signum}")


def terminal_summary(score_rows, model_rows):
    try:
        return summarize(score_rows, model_rows), None
    except BaseException as error:
        failure = type(error).__name__ + ": " + str(error)
        return invalid_summary(failure, score_rows, model_rows), failure


def run(root, expected_inputs_sha256):
    root = Path(root).resolve()
    branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=root, text=True).strip()
    if not branch.startswith("codex/run-"):
        raise ValueError("pilot requires registered isolated run checkout")
    if subprocess.check_output(["git", "status", "--porcelain"], cwd=root):
        raise ValueError("pilot source must start clean")
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    frozen = C.frozen_wire()
    if sha256(S.canonical(frozen)).hexdigest() != expected_inputs_sha256:
        raise ValueError("frozen evaluator/model census hash mismatch")
    store = Store(root / OUTPUT)
    started = time.monotonic()
    budget = Budget(root, seconds=14400, min_free=20 * 1024**3, total_rss=32 * 1024**3)
    model_rows, score_rows = [], []
    costs_by_arm = {arm: {**costs(), "calls": 0, "elapsed_seconds": 0.0,
        "max_checkpoint_bytes": 0, "peak_supervised_rss_bytes": 0} for arm in ARMS}
    failure = cleanup_failure = summary_failure = None
    started_calls = {arm: 0 for arm in ARMS}
    model_closed = False
    engine = None

    def emit(name, value):
        store.append(name, value)
        if name == "scores":
            score_rows.append(value)
        if name == "operations" and value["stage"] == "started":
            started_calls[value["identity"].split(":", 1)[0]] += 1
        if name == "operations" and value["stage"] == "complete":
            totals = costs_by_arm[value["identity"].split(":", 1)[0]]
            audit = value["audit"]
            for key in costs():
                totals[key] += audit[key]
            totals["calls"] += 1
            totals["elapsed_seconds"] += audit["elapsed_seconds"]
            totals["max_checkpoint_bytes"] = max(totals["max_checkpoint_bytes"], audit["checkpoint_bytes"])
            totals["peak_supervised_rss_bytes"] = max(totals["peak_supervised_rss_bytes"],
                                                      audit["supervisor_peak_observed_rss_bytes"])

    try:
        store.object("inputs.json", {"source": source, "sha256": expected_inputs_sha256,
                                    "rows": frozen, "expected_scores": list(expected_census())})
        python, directory, runtime = locate(root, budget.check)
        store.object("runtime.json", runtime)
        scratch = store.directory / "workers"
        scratch.mkdir()
        engine = ModelBackend(root, scratch, budget, python, directory,
                              lambda value: store.append("model_responses", value))
        parsed = {}
        for row in C.census():
            reply = engine.infer(row.language_input(C.schema_for(row.lineage)))
            record = {"identity": row.identity, "reply": reply}
            store.append("models", record)
            model_rows.append(record)
            parsed[row.identity] = reply["row"]["parsed"]
            print(S.canonical({"phase": "language", "completed": len(model_rows), "expected": 124}).decode(),
                  flush=True)
        model_accounting = engine.close()
        model_closed = True
        store.object("model_accounting.json", model_accounting)
        Experiment(parsed, budget, emit, store.capture).run()
    except BaseException as error:
        failure = type(error).__name__ + ": " + str(error)
    finally:
        try:
            budget.cleanup()
        except BaseException as error:
            cleanup_failure = type(error).__name__ + ": " + str(error)
        summary, summary_failure = terminal_summary(score_rows, model_rows)
        for arm, totals in costs_by_arm.items():
            totals.update(started_calls=started_calls[arm],
                failed_or_unaccounted_calls=started_calls[arm] - totals["calls"],
                cost_scope="completed operations only; failed-call consumed work unknown, not zero",
                failed_call_consumed_costs=None)
        complete = (failure is None and cleanup_failure is None and summary_failure is None
                    and model_closed and summary["complete_census"])
        status = "completed_development_pilot_unadjudicated" if complete else "failed_prefix_preserved"
        summary.update(status=status, costs=costs_by_arm)
        store.object("summary.json", summary, terminal=True)
        store.object("accounting.json", {"status": status, "completed": complete, "credit": False,
            "source": source, "error": failure, "cleanup_error": cleanup_failure,
            "summary_error": summary_failure, "summary_valid": summary_failure is None,
            "elapsed_seconds": time.monotonic() - started, "shared_seconds_limit": 14400,
            "total_rss_limit_bytes": 32 * 1024**3,
            "peak_parent_and_model_rss_bytes": budget.peak_observed_total_rss,
            "memory_phase": "model absent; inherited parent-plus-memory-group 6GiB supervision",
            "model_closed_with_parameter_check": model_closed,
            "owned_model_workers": [worker.accounting() for worker in budget.workers],
            "model_backend_constructed": engine is not None,
            "expected_model_calls": 124, "recorded_model_calls": len(model_rows),
            "expected_score_rows": len(expected_census()), "recorded_score_rows": len(score_rows)}, terminal=True)
        store.seal(status, source)
    if not complete:
        raise RuntimeError("pilot failed; preserve sealed prefix: " +
                           str(failure or cleanup_failure or summary_failure))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs-sha256", required=True)
    args = parser.parse_args()
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    run(Path.cwd(), args.inputs_sha256)


if __name__ == "__main__":
    main()
