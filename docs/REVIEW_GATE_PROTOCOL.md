# Single-use review gate

The final integration review is a transaction, not a command to rerun until it
turns green. Bundle preparation is a separate, repeatable owner responsibility.

## Ordinary change verification

For a proof change, install the pinned Lean toolchain through Elan and run
`python3 ci/lean_cache.py acquire` once per dependency cache. The following
commands run each track independently from the repository root.

```bash
python3 -I -S ci/verify_tracks.py --track math
python3 ci/verify_tracks.py --track governance
python3 ci/verify_tracks.py --track living-mind
```

Use the branch point with the intended integration base. The plan includes
committed changes, staged and unstaged edits, and non-ignored new files.
A rename contributes both paths. An unknown path or empty diff selects all
three tracks. A missing base stops selection.

```bash
python3 -B ci/verify_tracks.py --base main --plan
python3 -B ci/verify_tracks.py --base main
```

| Track | Coverage | Prerequisites |
| --- | --- | --- |
| Mathematics | Offline cache check, library build, audit tool compilation, import coverage, axiom and dependency checks, registry and bridge report comparison | Git, Python 3.11+ standard library, Elan and pinned Mathlib |
| Research governance | Review controller tests, strict program and rendered views, hypotheses, backlog, declaration map, historical and permissions tests | Full Git history and Python 3.11+ |
| Living Mind | Exact publisher runtime preflight, status, runtime suite, numerical certificates | Full Git history, certificate Python and the pinned research runtime in the Git common directory |

The math track asks Lean which modules the library actually imports. It checks
the working tree against reports generated in a temporary directory. A warm
native `gen_views` is rebuilt through Lake before use. On a checkout without
that executable the checker runs the same Lean source in the interpreter.
To update stale reports intentionally, run `lake --no-cache exe gen_views`
and inspect the diff. Missing cache receipts stop the check before compilation.

Pull requests run the selected tracks in separate jobs. A proof and its
registry and bridge reports select mathematics. A handoff event or regenerated
program inventory and formal declaration map also select governance. Changes
to the underlying Living Mind records or the map builder still select Living
Mind as well. Changes to shared
controllers select both research tracks. Shared CI changes select all three.
The selected checks give feedback on a change. Cross-track checks such as
Living Mind source bindings to Lean files still run during owner readiness
and integration. A successful track grants no review receipt or cutover.

Pushes to main keep the entire positive suite and all negative controls.
Scheduled and release builds retain the separate source rebuild workflow.
Independent certification still requires the single-use transaction below.

## Quick diagnosis

From the candidate root with the certification Python and intended temporary
volume, run either command without taking the review lock or spending a fuse.

```bash
python3 -I -B ci/review_smoke.py --quick
python3 -I -B ci/review_smoke.py
```

The quick check probes the publisher runtime, temporary file permissions and
minimum disk reserve. It discovers both test suites, checks that the recorder
accepts every ID, and verifies that the historical Foundation tests still
appear in order. It also runs focused checks for Lean source bindings, cache
ordering, committed source ancestry and bounded checker output.

The default command adds the frozen coordination replay, both hostile scripts
with a stand-in for Lake, and the root and descendant timeout tests. Both
timeout tests use sparse checkouts with the real audit history. Owner readiness
runs this command first. The reviewer repeats the quick check in the detached
checkout before cloning the Lean cache. This catches differences in runtime,
file creation permissions and temporary storage between the two launches.

These diagnostics leave formal readiness and certification mandatory. A pass
cannot predict disk growth, later load, a process lifetime limit, or failures
that occur only during the full build or measured test run.

## Owner-side readiness

Before requesting an independent review, the bundle owner runs:

```bash
./foundationctl review-readiness \
  --packet <work-packet-id> \
  --candidate HEAD \
  --expected-main refs/heads/main \
  --referee-report docs/referee_transcripts/<exact-report-name>.md
```

This read-only gate may be rerun while the owner repairs the bundle. It requires
the exact candidate to descend from current `main`, the packet to be `proposed`,
the owner and referee assignments to be nonempty and independent, prospective
WIP and prerequisites to fit policy, every changed path and the reserved report
path to fit packet scope, and the strict/currentness/formal-map/research/status
checks to pass without repository mutation. It writes a local machine-readable
receipt with explicit blockers and hashed logs. Any candidate, tree, packet,
runtime, log, or expected-main drift invalidates the green receipt.

Readiness is not a review verdict and consumes no fuse. It moves compatibility
work to the actor who can still repair it cheaply. The referee receives one
exact green bundle rather than discovering packet and integration debt during
the irreversible review.

## Contract

`foundationctl review-run` binds one review id to one exact candidate commit and
tree. It:

1. requires the invoking worktree to be clean at the exact candidate and the
   candidate to descend from the expected `main`;
2. creates private detached positive and hostile worktrees;
3. repeats the quick check, then COW-clones the declared Lean cache, rejects shared inodes, verifies every
   regular file and symlink target, and runs the official offline cache check;
4. requires and authenticates the exact green owner-readiness receipt, then
   verifies the reviewer-provided Lean cache before consuming the fuse;
5. atomically consumes the review id and candidate commit while binding the
   readiness receipt;
6. invokes `ci/check.sh`, `ci/negative_test.sh`, and
   `ci/rung_negative_test.sh` exactly once each, stopping after the first red;
7. continuously terminates the positive gate if HEAD, tree, index, or tracked
   status moves; and
8. writes an immutable local attestation. There is no retry, force, or override
   option.

A preflight failure does not consume the fuse because no expensive certification
has begun. Once consumed, a failed or interrupted review remains failed. Repair
the defect in a new commit and begin a new review. Do not delete or edit fuse or
attestation records.

The negative harnesses internally run the analyzer once against their injected
counterexample and once after restoration. Those two phases are the definition
of one hostile-suite invocation. Both builds must succeed. The injected run
must exit 1 with the named fault and matching violation counts, and the restored
run must succeed. A build failure or an unrelated analyzer error fails the suite.

## Invocation

Before consuming the fuse, check the lifetime of the process that will run the
controller. Budget for cache verification, the full positive suite, a second
cache clone and both hostile suites including restoration. A previous two-hour
job limit interrupted the last suite. Choose a durable local terminal session
that can finish the whole transaction even if a client disconnects. Keep the
controller in the foreground of that session and retain its exit status and log.
Reconnect to the same session to collect the result. Never launch a second
controller for the candidate. Only the controller's green attestation permits
cutover.

Record the session name, review ID, output directory and exit-file path before
launch. If the client stops, check the original session and the controller PID
from the fuse together with `review-status`. A missing exit file alone cannot
distinguish an active run from an interruption. Reconnect to a live controller.
If it is gone and there is no attestation, preserve the interrupted run and
its logs. The last probe message identifies the phase reached, including
restoration. A positive-suite pass alone never authorizes a cutover.

From the clean candidate worktree:

```bash
./foundationctl review-run \
  --review-id <durable-review-id> \
  --packet <work-packet-id> \
  --candidate HEAD \
  --expected-main refs/heads/main \
  --referee-report docs/referee_transcripts/<exact-report-name>.md \
  --cache-source <receipt-bearing-worktree-or-.lake>
```

Inspect the local record without changing authority:

```bash
./foundationctl review-status --review-id <durable-review-id>
```

Only after the attestation is green, run from a worktree containing the same
controller version:

```bash
./foundationctl review-cutover \
  --review-id <durable-review-id> \
  --main-worktree <clean-canonical-main-worktree>
```

Cutover requires the attested old `main`, a clean worktree attached to `main`,
three exact single-invocation green suite records, unchanged log hashes, and the
same candidate commit/tree. It detaches the canonical worktree, performs an
old-value-guarded `update-ref`, and switches back to `main`. Any drift refuses
before authority moves.

## Local custody

Readiness receipts/runs, fuses, attestations, and cutover receipts live under the
shared Git directory at `foundation-review-control-v1/`. They are local control
records, not scientific evidence and not tracked program state. Readiness uses
the same exclusive controller lock but no fuse. While a review is active, a
kernel-held exclusive lock and nonce-bound worktree lease reject unrelated
`foundationctl` commands inside its private run root. Raw filesystem or Git
mutation is caught by the continuous repository-identity sentinel.
