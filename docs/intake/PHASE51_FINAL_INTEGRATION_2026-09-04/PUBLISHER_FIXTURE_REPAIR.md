# Phase51 publisher fixture repair — owner record

2026-09-04 UTC. Test-only preparation after the sealed v2 red release gate.
No main cutover, fresh fused release run, proof attempt or capability credit.

## Preserved release evidence

- Original fixture-repair candidate: `6449a2236bd47be4baca84c34d12815c31a8c319`.
- Review: `phase51-final-closure-il01-preparation-20260904-v2`.
- Started: 2026-09-04T09:27:57.452296+00:00.
- Finished: 2026-09-04T10:16:27.261891+00:00.
- Outcome: red; positive invoked once, both hostile suites unrun, cutover ineligible.
- Positive log SHA-256: `215511143f11961f73f1c49a9f25108b301ce07548cd556a2d271adda676da79`.
- Foundation: 219 tests, 218 successes and one skip; the repaired historical projection test passed.
- LivingMind: 715 tests, 714 successes and one failing exact-publisher wrapper.
- Inner publisher suite: 38 tests, eight failures and four errors.
- The v1 and v2 branches, private runs, logs, fuses and attestations remain preserved.
  The test log's internal simulated MAIN CUTOVER messages are not canonical-main movement.

## Cause and unchanged boundaries

Eleven inner failures directly encountered the publisher's production storage
guard. The twelfth is the same environmental refusal obscured by a weak fixture
precondition. Required free bytes are:

`D + max(2 * 1024**3, D // 5)`

on both the worktree and common-Git storage, where D includes corpus, lease,
streams, runtime receipt and manifest. The host had about 1.4 GiB available,
below even the fixed 2 GiB margin.

In `test_recovery_refuses_tampered_evidence`, a broad `assertRaises`
accepted the disk refusal before the intended injected receipt-commit crash.
A manifest had been assembled, but there was no evidence commit or journal.
After tampering, the unchanged production code therefore correctly rejected
unequal content-addressed bytes, rather than reaching journaled-recovery's
mutable-or-partial check. This is not evidence of an independent production bug.

The repair replaces that broad assertion with the exact injected-crash regex,
then requires one evidence commit, the 10-evidence journal, absence of the
20-receipt journal, and a clean worktree before tampering. The final
`mutable or partial` rejection and final one-commit assertion are unchanged.

No production publisher, storage guard, runtime wrapper, controller, Lean,
hypothesis, scientific artifact or old referee report was changed.
Production publisher SHA-256 remains
`5e952a5d34d9cb13819c8dd503808b88d565a80bb943e84f505cbea35994574c`.
The Foundation subtree remains
`960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`.

## Authorized headroom recovery

The user explicitly approved deletion of the exact unused Jest cache at
`/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/jest_dx`.
It occupied 1,843,552 KiB in the pre-deletion inventory. Rechecks found a
parzival-owned plain directory, no symlinks and no open handles; no Jest
process was observed. That directory was removed and verified absent.
Its generated cache can be regenerated. No Foundation worktree, cache,
run record or evidence was removed. Free space rose from about 1.3 GiB
to about 2.8 GiB; the shared host's available space can fluctuate.

## Focused owner validation

Ran the unchanged authenticated CPython 3.12.11 wrapper exactly once:

```text
./experiments/lm_core/run_exact_python.sh ci/run_exact_publisher_unittest.py
Ran 38 tests in 20.143s
OK
```

This is a focused software regression pass, not a replacement for the three
single-use release suites. Whitespace validation passed. Fresh independent
exact-candidate review and exact owner readiness remain required before any
new fused review. Check live headroom before committing another expensive
review transaction; the previous red record cannot be retried or relabelled.

The separate frozen IL-01 preparation at `88c41e8d` remains off-main,
unregistered and unexecuted. Its owner source and real attempt remain absent.
