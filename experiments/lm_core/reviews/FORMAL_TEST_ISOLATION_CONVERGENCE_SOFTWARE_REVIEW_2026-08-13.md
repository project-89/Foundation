# Formal-test isolation convergence software review — 2026-08-13

## Verdict

**PASS**, creditless, for the exact test-source commit
`981d0d871c2fe9cd814d5516c7db572e8933b8bb` (tree
`985fde58c9a6fb914df4256978def8b4eb93600a`) and its clean handoff descendant
`9a16d43d7314eae3aeb084bd9d60990646651e24`. The candidate repairs synthetic
test isolation and adds a missing expiry-disposition mirror. It changes no
production executable, schema, work registry, packet, science, Lean source,
formal candidate, evidence, or generated view and grants no claim, theorem,
experiment, integration, capability, packet, or rung credit.

The reviewed source delta is the single path `tests/test_foundationctl.py` from
parent `8c5006f7b16987ca56ca35cc2260673a8c56fcbe` to `981d0d8`. The handoff
descendant adds only
`program/events/20260813T080108Z-LM-CORE-RIG-handoff-04f66df52c12.json`.

## Defect and repair

The historical formal-submission fixture originally removed only the real
submission for the historical work ID it planned to replace. Once a second
durable formal submission existed, that unrelated later event survived in the
synthetic context while the fixture still supplied a historical registry that
could not know the later row. The fixture then failed as though production
authority were inconsistent.

The repair makes the intended fixture boundary explicit: it removes **every**
real event carrying a `formal_submission` object before injecting the one
synthetic submission under test. A new regression first proves that the live
context contains at least two real formal submissions, then proves that the
fixture contains none, injects its one synthetic event, and requires validation
to succeed. This does not weaken production validation. It changes only the
test-local copied event map and the production validator still sees the full
authoritative event set.

## Other bounded changes

The formal-snapshot equality test no longer assumes that live `HEAD^ -> HEAD`
is a generated-only transition. That assumption became false as legitimate
source and authority commits accumulated. It now pins the immutable reviewed
generated-only pair
`9079404602c4262a8cc50ea410d44a7e524b3b94 ->
8a81ce30d569336ba4ad028a7d169667b11a8ac9`, asserts its exact seven-path
generated/map change set, and then checks the source snapshot is identical.
The test is therefore stable without becoming vacuous: any path drift in the
pinned pair fails before the snapshot comparison.

The candidate also adds the disposition-side mirror of the release-expiry
negative controls. An `expired` record observed before its expiry and an
ordinary terminal record ending after expiry both fail closed. This exercises
the unchanged `session_authority_upper` source introduced at `35c714f`; no
production byte is duplicated or altered here.

## Independent execution and adversarial assessment

I independently ran the exact six focused tests on the handoff descendant:

1. lawful release survives late expiry observation;
2. impossible release terminal times reject;
3. lawful disposition survives late expiry observation;
4. impossible disposition terminal times reject;
5. multiple later real formal submissions are absent from the historical
   fixture and its synthetic event validates;
6. the pinned generated-only pair has the exact expected path set and identical
   formal source snapshot.

Result: **6/6 PASS** in 28.907 seconds.

The key hostile alternative—filtering only the historical work ID—would leave
the second real submission present and is rejected by the new regression. A
blanket event wipe would also be detectable because the fixture retains all
non-formal context and validates the injected event against the historical
registry. Replacing the pinned pair with arbitrary live ancestors would fail
the exact changed-path assertion.

`git diff --check` is clean. The handoff reports the same six focused checks,
strict validation at 30 claims / 19 packets / 848 events / 18 organs / 292 Lean
nodes, and explicitly discloses that generated views were stale due to separate
formal registrations/submissions and were outside this patch. Keeping those
views untouched is correct scope discipline, not a hidden failure.

## Scope and residual

This PASS says only that the test harness now isolates historical formal
submissions correctly and tests both sides of the expiry-time invariant. It is
not a review of the LMFORMAL-0014 theorem or its later referee/adjudication, even
though the test commit's parent carries that submitted formal lineage. It is
also not a fresh full-suite result; convergence must still settle generated
views and run the full suite on the eventual integration descendant.

## Decision

**PASS.** The exact test-only candidate and handoff are fit for trusted,
creditless convergence. The full-suite and generated-currentness gates remain
load-bearing at the integration tip.
