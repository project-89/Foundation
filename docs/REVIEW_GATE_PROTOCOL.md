# Single-use review gate

The final integration review is a transaction, not a command to rerun until it
turns green. Bundle preparation is a separate, repeatable owner responsibility.

## Which checks apply?

A corrected paragraph should cost a documentation check. A change to the code
that decides whether proofs pass needs the full independent review. Every
integration still requires a separate referee and a green receipt for the exact
candidate. The controller chooses the checks from the Git diff against the
certified base. Authors can request more checks with `review-readiness --full`.
There is no switch to request fewer.

| Candidate | Detached review |
| --- | --- |
| Edit a listed public guide or an existing Markdown page under `docs/guides/` | **documentation** checks relative links, workstation paths, registry counts, experiment coverage and navigation tests |
| Add or move a guide within those locations, or edit the experiment index or discovery script | **organization** adds search and routing regression tests |
| Change rung Lean sources, the library import list or compiled report files | **math** verifies the cache, builds Lean, checks imports, axioms and dependencies, and recomputes reports. Owner readiness also checks source bindings |
| Change only Python study code under `experiments/lm_core/organism/` | **living-mind** runs the pinned runtime checks, Living Mind tests and numerical certificates. Scientific claims still need their own evidence |
| Change controls, policy, shared infrastructure, toolchains, permissions, other experiments, unclassified files or multiple domains | **full** runs the positive suite and both hostile probes |

The [policy](../program/policy.json) names eligible guides and discovery files.
The [router](../ci/verify_tracks.py) reads both sides of moves from Git, including
file modes. Moving a guide used by a controller can require updating that
controller, which selects full review. Changes to Lean files bound by the
numerical body adapter also select full review. Protected guide entry points
must still exist. A change confined to administrative records gets full review.

Every profile checks packet scope, role separation, program integrity, rendered
views and the formal declaration map. A scoped change may include its own
packet registration or proposal, append-only intake and handoff events and the
associated generated views. The controller rechecks those records at the exact
candidate. Changing existing grants or unrelated packets requires full review.

For local reuse, the old main commit and tree must have a recorded cutover with a
matching green attestation and digest. The controller binds that prior receipt to
the new review and checks it again before cutover. Missing evidence selects full
review at readiness. Losing it later invalidates the scoped receipt. The first
integration of this policy must itself pass full review. For release candidates
always add `--full` to owner readiness.


## Ordinary change verification

For a proof change, install the pinned Lean toolchain through Elan and run
`python3 ci/lean_cache.py acquire` once per dependency cache. The following
commands run each track independently from the repository root.

```bash
python3 -I -S ci/verify_tracks.py --track documentation
python3 -I -S ci/verify_tracks.py --track organization
python3 -I -S ci/verify_tracks.py --track math
python3 ci/verify_tracks.py --track governance
python3 ci/verify_tracks.py --track living-mind
```

Use the branch point with the intended integration base. The plan includes
committed changes, staged and unstaged edits, and non-ignored new files.
A rename contributes both paths. An unknown path or empty diff selects all three core tracks. A missing base stops selection.

```bash
python3 -B ci/verify_tracks.py --base main --plan
python3 -B ci/verify_tracks.py --base main
```

| Track | Coverage | Prerequisites |
| --- | --- | --- |
| Documentation and organization | Public guide checks and discovery tests | Git and standard Python 3.11+ |
| Mathematics | Offline cache check, library build, audit tool compilation, import coverage, axiom and dependency checks, registry and bridge report comparison | Git, Python 3.11+ standard library, Elan and pinned Mathlib |
| Research governance | Review controller tests, strict program and rendered views, hypotheses, backlog, declaration map, historical and permissions tests | Full Git history and Python 3.11+ |
| Living Mind | Exact publisher runtime preflight, status, runtime suite, numerical certificates | Full Git history, certificate Python and the pinned research runtime in the Git common directory |

The math track asks Lean which modules the library actually imports. It checks
the working tree against reports generated in a temporary directory. A warm
native `gen_views` is rebuilt through Lake before use. On a checkout without
that executable the checker runs the same Lean source in the interpreter.
To update stale reports intentionally, run `lake --no-cache exe gen_views`
and inspect the diff. Missing cache receipts stop the check before compilation.

Pull requests run affected tracks. For a push to main, GitHub compares the
previous and new commits with the same router, then runs the selected checks and
the currentness checks. Preview this job matrix with
`python3 -B ci/verify_tracks.py --integration-base <previous-main-sha>` on a
committed checkout. The matrix does not consult local receipts or grant cutover.
Missing or non-ancestor bases trigger the full CI job, as does manual dispatch.
The scheduled and release workflows retain their separate source rebuild.

## Quick diagnosis for full and Living Mind reviews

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
timeout tests use sparse checkouts with the real audit history. Full and Living Mind readiness run this command first. The reviewer repeats the quick check in the detached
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
path to fit packet scope, and the checks for the chosen profile to pass without repository mutation.
Read the printed `certification_profile` and the checks in the receipt. It writes a local machine-readable
receipt with explicit blockers and hashed logs. Any candidate, tree, packet,
runtime, log, or expected-main drift invalidates the green receipt.

Readiness is not a review verdict and consumes no fuse. It moves compatibility
work to the actor who can still repair it cheaply. The referee receives one
exact green bundle rather than discovering packet and integration debt during
the irreversible review.

## Contract

`foundationctl review-run` binds one review id to one exact candidate commit and
tree. It:

1. Verifies the clean candidate, expected main, green readiness and selected profile.
2. Creates a private detached candidate checkout and runs preflight. Documentation,
   organization and math check the diff. Full and Living Mind repeat the quick
   diagnostics. Only full and math clone and verify a Lean cache.
3. Consumes the review ID and candidate exactly once and records the suite list.
4. Runs the selected suite once. Full review invokes `ci/check.sh`, then creates
   a separate hostile checkout and runs `ci/negative_test.sh` and
   `ci/rung_negative_test.sh`. A failed check stops the sequence.
5. Watches the candidate for changes and records the outcome and log digests
   in the local attestation.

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

When an agent launches the terminal, check who owns its lifetime. Some hosts
reap detached children when the launching task finishes. Keep the independent
review task active through the wrapper's exit and the final attestation. A
successful terminal launch or smoke check gives no assurance that the cache
copy or review finished. During preflight there may be no fuse yet. Check the
terminal, the controller process and the shared lock together. The diagnostic
lease alone can outlive the process. Preserve an interrupted checkout and its
logs even if the interruption happened before the fuse was written.

Record the session name, review ID, output directory and exit-file path before
launch. If the client stops, check the original session and the controller PID
from the fuse together with `review-status`. A missing exit file alone cannot
distinguish an active run from an interruption. Reconnect to a live controller.
If it is gone and there is no attestation, preserve the interrupted run and
its logs. The last probe message identifies the phase reached, including
restoration. A positive-suite pass alone never authorizes a cutover.

Use the following command for full or math review in a clean candidate worktree.
For other profiles omit the final `--cache-source` argument.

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
exactly one green record per required suite, unchanged log hashes, and the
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
