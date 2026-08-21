# Two-Slot Delay Covariance V4 runner

This directory contains a deterministic successor runner for the frozen V4 teacher-lattice contract. It is a mechanism rig for one finite five-label reciprocal two-slot toy. It is not a result, a capability claim, or permission to wake the scientific seed bank.

## Safe surfaces

The static checker reads the preregistration, nested seals, theorem binding, and exact 28,824-row manifest without instantiating a model RNG:

```sh
python3 experiments/lm_core/two_slot_delay_covariance_v4/check_freeze.py --hostile-self-test
```

The implementation tests and synthetic run use a visibly separate disposable namespace and never instantiate the frozen PCG64 bank or address scientific units `1000..1023`. In addition to the 36 frozen contract mutants, the synthetic path exercises 20 runtime attacks against strict JSON/array envelopes, path custody, no-replace publication, quotas, sealing, seed authority/reuse, incomplete writes, and one-ULP asymmetry. Four further hostile governance tests reject circular self-reference, a wrong engineering Decision, a wrong scientific WorkSpec, and lease replay:

```sh
python3 -m unittest discover -s experiments/lm_core/two_slot_delay_covariance_v4/tests -v
python3 experiments/lm_core/two_slot_delay_covariance_v4/runner.py \
  --synthetic-self-test \
  --out-dir /absolute/new/path/with-synthetic-in-its-name
```

The scientific surface has no default mode and fails before output creation unless all three arguments are present: `--authorization`, `--authorization-sha256`, and an absolute `--out-dir`. Authority is deliberately split so no object is asked to contain its own future Decision.

First, an engineering Candidate adopts one `execution_authorization.schema.json` envelope. The envelope is credit-false and explicitly says that it authorizes neither execution nor scientific seeds by itself. It freezes the preregistration, freeze, full manifest, all nine runner artifacts, dependency lock, exact CPython/NumPy wrapper, claim ceiling, resource/review policy, failed-predecessor scar, and a single SHA-256 nonce commitment. It binds the frozen runner custody Decision, the Lane-A formal Decision, and one completed source-successor Decision whose integrated bytes are exactly this non-circular authorization implementation. Its exact bytes must occur in one active Candidate whose completed engineering Decision grants only `two-slot-delay-covariance-v4-engineering-authority-envelope-v2`.

Second, a later scientific WorkSpec depends on that already-complete engineering Decision. Its one exact command supplies the engineering Decision, a stable display ID, and the live nonce/lease fields through the six `EP_V4_*` variables named in `common.py`. The content-addressed WorkSpec identity is discovered from that unique display ID; it is never embedded in its own command. The runner requires all of the following before it opens the manifest:

- the scientific WorkSpec is closure-green at `execution_ready`, scheduler-classed `experiment_heavy`, reviewed for contract/prereg/software, and configured for a distinct executor, immutable RunReceipt, and later result review;
- its sole dependency is the completed engineering-envelope Decision, and its sole claim is `two-slot-delay-covariance-v4-scientific-execution-v2` at Rung 0;
- its exact command, safe executor environment, read scope, and exact output/lease/receipt write scope match the deterministic launcher assembled by `common.py`;
- the revealed 32-byte nonce opens the envelope commitment and deterministically selects one output directory and one `O_EXCL` lease-claim path;
- the lease is live for no more than 48 hours, both paths are absent, the raw-phase tolerance is fixed, and the hard output quota is 16 GB;
- CPython `3.12.11`, NumPy `2.2.6`, binary64, PCG64, and all single-thread variables match exactly.

The later scientific WorkSpec has no terminal Decision at launch time; its immutable RunReceipt, result review, and terminal Decision are downstream evidence. This is the acyclic seam: engineering policy is decided first, then the scientific lease names that completed Decision. This implementation lane provides no live envelope or scientific WorkSpec because plausible-looking identities are not authority.

## Scientific custody and output

After authorization, the runner consumes the lease with `O_EXCL` before opening the manifest. Each manifest row creates one fresh PCG64 generator, exactly the frozen number and type of draws, lossless before/after state hashes, and one retained content-addressed raw array. The validator replays all rows independently, including the 24 `100000 x 24` bootstrap banks.

Raw arrays live under `blobs/<sha256>.bin`. Unit/arm and seed-consumption records live in immutable JCS chunks. `chunk-index.jsonl` is a separate append-only hash chain and becomes read-only before terminal validation. The runner then writes `raw-index.json` and hands the directory to `validate_results.py`. The validator independently regenerates every frozen PCG64 draw, every direct teacher/student training trajectory, every direct query trajectory, each algebraic update, and each retained intermediate array; covariance-derived simultaneous traces must remain byte-identical to their replayed base. It also checks execution completeness, 40-event per-arm write chains, copied/zero zero-write lineage, exact reciprocity, both hostile sentinels, paired unit statistics, family-local Holm correction, and the frozen first-true terminal status. It finally publishes, without replacement:

- `terminal-results.json`
- `output-manifest.json`
- `COMPLETE.json`

Hashes never replace the underlying raw artifacts. An interrupted directory is evidence of an interrupted attempt, not a resumable seed bank; the one-shot lease prevents retry laundering.

## Resource class and honest ceiling

Static checking and the disposable synthetic suite are software-light (18 tests complete in roughly two seconds on the current development runtime). A scientific launch is `experiment_heavy`: one CPU thread, a provisional 30–90 minute runner-plus-independent-replay window, and one one-shot lease. The frozen manifest alone encodes 3,551,176,896 raw array bytes. Replay covers 62,254,080 student Langevin steps across execution and validation; retained EP observables, swapped covariance artifacts, chunks, and manifests put the expected final corpus near 10–12 GB. The authorization fixes a 16 GB hard ceiling; the host should have at least 20 GB free and roughly 2 GB available RAM until a measured qualification receipt sharpens those estimates.

No current file authorizes that launch, and the exact CPython `3.12.11` / NumPy `2.2.6` runtime remains an external prerequisite. A green run can emit only `SUPPORTED-TOY`, the conditional `SUPPORTED-ADJOINT-TOY`, `NEGATIVE`, or a frozen invalid token. It cannot establish unseen-edge generalization, autonomous sequence discovery, causal-delay acquisition, EP refinement, protected innovation/rank growth, hardware behavior, Nursery growth, or Living Mind capability credit.
