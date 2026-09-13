"""One governed full SH06 frozen-transformer run; no reduced demo/fallback."""
import argparse
import json
from pathlib import Path
import signal
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import (
    artifacts, audit_events, backend, execution, experiment, instrument,
    model_runtime, process_harness, validate_results)


def interrupted(signum, _frame):
    raise InterruptedError(f'run interrupted by signal{signum}')


def cleanup_after_failure(store, budget, original):
    errors = []
    try:
        store.close_unsealed()
    except BaseException as error:
        errors.append(error)
    finally:
        try:
            budget.cleanup()
        except BaseException as error:
            errors.append(error)
    if errors:
        raise BaseExceptionGroup('original run failure and cleanup failures preserved', [original, *errors])


def run(root, output, claim):
    started = time.monotonic()
    identity = execution.authorize(root, output, claim)
    store = artifacts.Store(Path(root)/output)
    budget = process_harness.Budget(root, seconds=14000)
    # Keep child stderr outside the closed publication corpus, but preserve its
    # byte hashes/inventory in accounting and its files in native run custody.
    scratch = Path(tempfile.mkdtemp(prefix='sh06-workers-'))
    try:
        lock = json.loads((Path(__file__).parent/'runtime_lock.json').read_text())
        python, model = model_runtime.locate(root, lock)
        engine = backend.Backend(root, scratch, budget, python, model)
        gates = instrument.run(engine)
        store.object('instrument.json', gates)
        if gates['status'] == 'instrument_pass':
            experiment.Experiment(engine, store.append).all_lineages()
        account = engine.close()
        budget.cleanup()
        import hashlib
        account['worker_stderr'] = [{'name': p.name, 'bytes': p.stat().st_size,
            'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(scratch.iterdir())]
        account['runtime_lock'] = lock
        account['runtime_verified_before_model'] = True
        account['duration_before_validation_seconds'] = time.monotonic()-started
        store.finish_streams()
        if gates['status'] != 'instrument_pass':
            findings = {'schema': 'sh06-findings-v1', 'credit': False,
                'status': 'vehicle_infeasible', 'scientific_lineages_executed': 0,
                'reason': 'fixed transformer relay instrument failed; no fallback or scientific scoring'}
        else:
            routing = validate_results.load_lines(store.directory/'routing.jsonl')
            trajectories = validate_results.load_lines(store.directory/'trajectories.jsonl')
            findings = validate_results.summarize_validated(routing, trajectories, gates)
            findings['schema'] = 'sh06-findings-v1'
            # One within-run deterministic raw-event replay. No model reload or
            # inference, added trial, seed selection or changed observation.
            totals = audit_events.validate(
                validate_results.load_lines(store.directory/'events.jsonl'), routing, trajectories,
                validate_results.load_lines(store.directory/'inputs.jsonl'),
                validate_results.load_lines(store.directory/'lineages.jsonl'), account,
                check_budget=budget.check)
            findings['proposal_and_observation_totals'] = totals
            findings['scientific_lineages_executed'] = 32
        budget.check()
        account['duration_including_validation_seconds'] = time.monotonic()-started
        store.object('accounting.json', account)
        store.object('findings.json', findings)
        store.seal(identity)
        print(json.dumps({'status': findings['status'], 'credit': False,
                          'output_directory': output, 'identity': identity}, sort_keys=True), flush=True)
    except BaseException as original:
        # A failure never writes COMPLETE or silently retries/changes science.
        # Even a disk-full flush/close failure cannot bypass child cleanup.
        cleanup_after_failure(store, budget, original)
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['governed'], required=True)
    parser.add_argument('--out-dir', required=True)
    parser.add_argument('--lease-claim', required=True)
    args = parser.parse_args()
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    run(Path('.').resolve(), args.out_dir, args.lease_claim)


if __name__ == '__main__':
    main()
