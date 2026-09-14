"""Exactly one prospective governed RR02 run; no fallback or implicit retry."""
import argparse
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import model_runtime, wire
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1 import evaluator as E, protocol as Q
from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v1 import artifacts, backend, experiment, protocol as P, replay
from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v2 import execution


def validate_inventory(raw, provision):
    """Authenticate original bytes, then compare contents independent of layout."""
    seal = dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    if seal != provision["seal"]:
        raise ValueError("qualified model inventory byte/hash drift")
    parsed = json.loads(raw, object_pairs_hook=wire.object_pairs)
    if wire.stable(parsed) != wire.stable(provision["inventory"]):
        raise ValueError("qualified model inventory content drift")


def locate(root, check_budget):
    """Read-only accepted runtime/model cache authentication, no provisioning."""
    source = root / "experiments/lm_core/substrate_hybrid"
    lock = json.loads((source / "sh06/runtime_lock.json").read_text())
    check_budget()
    python, _old_model = model_runtime.locate(root, lock)
    check_budget()
    common = Path(subprocess.check_output(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root, text=True).strip())
    provision = json.loads((source / "rr02_qwen_qualification_v1/provision_result.json").read_text())
    directory = common / provision["inventory"]["relative_to_git_common"]
    inventory_path = directory.parent / "inventory.json"
    if directory.is_symlink() or directory.parent.is_symlink() or inventory_path.is_symlink():
        raise ValueError("qualified model cache link drift")
    raw = inventory_path.read_bytes()
    validate_inventory(raw, provision)
    # Model.__init__ rehashes the exact ten allowed files against the qualified
    # lock and verifies the installed package versions before model inference.
    return python, directory, dict(runtime_lock=lock, qwen_inventory=provision,
                                  runtime_verified_before_model=True)


def interrupted(signum, _frame):
    raise InterruptedError(f"RR02 interrupted by signal {signum}")


def run(root, output, claim):
    started = time.monotonic()
    identity = execution.authorize(root, output, claim)  # refuses producer before claim/model/tapes
    store = artifacts.Store(root / output)
    budget = backend.Budget(root, seconds=14000, min_free=20 * 1024**3, total_rss=32 * 1024**3)
    scratch = Path(tempfile.mkdtemp(prefix="rr02-workers-"))
    try:
        python, directory, runtime = locate(root, budget.check)
        engine = backend.Backend(root, scratch, budget, python, directory)
        plants = []
        for context in Q.contexts():
            response = engine.model(context)
            store.append("instrument_calls", response)  # preserves completed rows even on later failure
            plants.append(response["row"])
        gates = E.summarize(plants)
        store.object("instrument.json", gates)
        print(json.dumps(dict(stage="instrument", status=gates["status"], calls=74)), flush=True)
        if gates["status"] == "instrument_ready":
            experiment.Experiment(engine, store.append, domain=P.DOMAIN).all_lineages()
        account = engine.close()
        budget.cleanup()
        account.update(runtime)
        account["worker_stderr"] = [dict(name=p.name, bytes=p.stat().st_size,
            sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(scratch.iterdir())]
        account["duration_before_validation_seconds"] = time.monotonic() - started
        store.finish_streams()
        print(json.dumps(dict(stage="same_input_validation", new_model_inferences=0)), flush=True)
        findings = replay.validate(store.directory, account, domain=P.DOMAIN, check_budget=budget.check)
        budget.check()
        account["duration_including_validation_seconds"] = time.monotonic() - started
        store.object("accounting.json", account)
        store.object("findings.json", findings)
        store.seal(identity)
        print(json.dumps(dict(status=findings["status"], credit=False,
                              output_directory=output, identity=identity), sort_keys=True), flush=True)
    except BaseException as original:
        errors = []
        try:
            store.close_unsealed()
        except BaseException as error:
            errors.append(error)
        try:
            budget.cleanup()
        except BaseException as error:
            errors.append(error)
        if errors:
            raise BaseExceptionGroup("original RR02 failure and cleanup failures", [original, *errors])
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["governed"], required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--lease-claim", required=True)
    args = parser.parse_args()
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    run(Path(".").resolve(), args.out_dir, args.lease_claim)


if __name__ == "__main__":
    main()
