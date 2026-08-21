# Two-Slot Delay Covariance V4 runner

This directory contains a deterministic successor runner for the frozen V4 teacher-lattice contract. It is a mechanism rig for one finite five-label reciprocal two-slot toy. It is not a result, a capability claim, or permission to wake the scientific seed bank.

## Safe surfaces

The static checker reads the preregistration, nested seals, theorem binding, and exact 28,824-row manifest without instantiating a model RNG:

```sh
python3 experiments/lm_core/two_slot_delay_covariance_v4/check_freeze.py --hostile-self-test
```

The implementation tests and synthetic run use a visibly separate disposable namespace and never address scientific units `1000..1023`:

```sh
python3 -m unittest discover -s experiments/lm_core/two_slot_delay_covariance_v4/tests -v
python3 experiments/lm_core/two_slot_delay_covariance_v4/runner.py \
  --synthetic-self-test \
  --out-dir /absolute/new/path/with-synthetic-in-its-name
```

The scientific surface has no default mode and fails before output creation unless all three arguments are present: `--authorization`, `--authorization-sha256`, and an absolute `--out-dir`. The authorization must satisfy `execution_authorization.schema.json`, its self-digest and whole-file digest, and the stricter checks in `common.py`. In particular it must bind:

- a tracked, complete Living Mind v2 Decision granting exactly `two-slot-delay-covariance-v4-scientific-execution-authority-v1`;
- that Decision's exact WorkSpec and its read/write scope;
- the freeze, full manifest, runner, model, validator, checker, authorization schema, and dependency lock bytes;
- CPython `3.12.11`, NumPy `2.2.6`, binary64, PCG64, and single-thread environment variables;
- a live one-shot lease, absent no-replace lease-claim path, absent output directory, raw-phase tolerance, and finite output quota;
- the unchanged preregistered claim ceiling and `credit=false`.

Only a separately registered and reviewed execution-authority lane should construct that receipt. This implementation lane does not provide an example with live identities because a plausible-looking example is not authority.

## Scientific custody and output

After authorization, the runner consumes the lease with `O_EXCL` before opening the manifest. Each manifest row creates one fresh PCG64 generator, exactly the frozen number and type of draws, lossless before/after state hashes, and one retained content-addressed raw array. The validator replays all rows independently, including the 24 `100000 x 24` bootstrap banks.

Raw arrays live under `blobs/<sha256>.bin`. Unit/arm and seed-consumption records live in immutable JCS chunks. `chunk-index.jsonl` is a separate append-only hash chain. The runner then writes `raw-index.json` and hands the directory to `validate_results.py`. The validator checks execution completeness, 40-event per-arm write chains, copied/zero zero-write lineage, exact reciprocity, canonical covariance, both hostile sentinels, paired unit statistics, family-local Holm correction, and the frozen first-true terminal status. It finally publishes, without replacement:

- `terminal-results.json`
- `output-manifest.json`
- `COMPLETE.json`

Hashes never replace the underlying raw artifacts. An interrupted directory is evidence of an interrupted attempt, not a resumable seed bank; the one-shot lease prevents retry laundering.

## Honest ceiling and operational estimate

No current file authorizes a scientific execution. The exact CPython `3.12.11` / NumPy `2.2.6` runtime is an external prerequisite. The full run is expected to retain several gigabytes of stochastic increments and phase/observable telemetry; authorization should reserve the 16 GB contract ceiling and a conservative 30–90 minute single-thread window until a qualification receipt measures it on the target machine. A green run can emit only `SUPPORTED-TOY`, the conditional `SUPPORTED-ADJOINT-TOY`, `NEGATIVE`, or a frozen invalid token. It cannot establish unseen-edge generalization, autonomous sequence discovery, causal-delay acquisition, EP refinement, protected innovation/rank growth, hardware behavior, Nursery growth, or Living Mind capability credit.
