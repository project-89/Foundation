# LMWORK-0049 RETROSPECTIVE CUTOVER REPAIR — WORK-BOUND SOFTWARE REVIEW (2026-08-13)

**Verdict: PASS**

Reviewed work: `LMWORK-0049`  
Exact reviewed tip: `d6163ca9f16b2e39a89db2f352fa4730a39a397a`  
Submission event: `20260813T114810Z-LM-CORE-RIG-decision-aea0f6cbffda`  
Source and tests: `ce2df2c576bdc3fb6a8266ce9ade75518a9024a3`  
Source parent: `9856215833683fd9a2a3ec1be9c0e8ff48acc148`  
Reviewer session: `20260813T115247Z-fresh-lm-core-software-referee-dc495190`

This is the fresh work-bound review the earlier emergency review could not be.
It grants no theorem, experiment, evidence, integration, capability, promotion,
or Living Mind rung credit. The emergency PASS report at `bc51a5b` is
corroborating history only; this verdict is independently tied to the exact
submitted `LMWORK-0049` lifecycle.

## Exact-byte and custody findings

`foundationctl` and `tests/test_foundationctl.py` at the reviewed tip have the
same Git blobs as `ce2df2c` (`465e79c...` and `685c2b7...`). Their working-tree
SHA-256 values are `234b0fee...` and `593076b4...`. The source diff remains
exactly those two paths: 13 changed lines in the controller and a 101-line
frozen-bus regression. The immutable cutover manifest is unchanged at SHA-256
`a80d493b...`. Source, emergency candidate, prior report, registration, and
submission are all ancestors of the reviewed tip.

The chronology establishes the claimed catch-22 rather than excusing it by
prose. At source commit `ce2df2c` (11:31:40Z), `LMWORK-0049` did not exist in
the registry. The source session has no work claim; its recovery note says the
unchanged real bus failed at legacy operation `07ee1bf4...` before context,
claim, or registration could run. Running the parent controller over today's
same bus independently reproduces that exact failure. Only after the repair
and its independent emergency review did `0f4aa32` register `LMWORK-0049`, and
`2f0698f` submit it. This is a narrow, retrospective binding of an otherwise
unregisterable controller incident, not a reusable exception to claim custody.

## Independent execution and attacks

The exact 17-test cutover/durable-authority matrix passes in 57.107 seconds.
It covers the copied real bus; all nine legacy rows; ordinary complete and
negative closures; forbidden negative bindings; invalid status/queue tuples;
the fully resealed `LMFORMAL-0012`-to-`LMFORMAL-0011` cross-work transplant;
identity and authority transplants; exact Git introduction; and cutover
mutation and advancement.

The frozen pre-retrospective bus is still exactly 42 reservations, all nine
`LMFORMAL-0001` through `LMFORMAL-0009`, with aggregate receipt SHA-256
`cab04b20...`. The live bus now has 43 reservations for one transparent reason:
submitting `LMWORK-0049` appended its own valid operation `b568e29c...` after
the frozen cohort. Removing only that self-binding row reproduces the exact
42-row receipt. This is expected journal growth, not a changed historical
fixture; the earlier emergency report explicitly did not freeze all future
bus growth at 42.

Two independent red controls also pass:

- The parent implementation still rejects the real bus at `07ee1bf4...`.
- A temporary fully resealed mutation retaining work id `LMFORMAL-0002` while
  changing its event summary is rejected with `release journal bindings
  disagree`. A legacy work id alone cannot enter the exception; the exact
  manifest event/content/work tuple remains load-bearing.

The six shared prospective policy and authority validators are AST-identical
to the source parent. `foundationctl check --strict` passes at 30 claims,
19 packets, 916 events, 18 organs, and 292 Lean nodes. `git diff --check`
passes.

## Boundary

PASS means only that the exact immutable-cutover compatibility repair is sound,
that the reviewed emergency bytes are the submitted `LMWORK-0049` bytes, and
that the exceptional chronology is now bound to an ordinary work lifecycle.
It does not authorize another unclaimed patch, widen the immutable manifest,
or grant scientific or capability credit. A distinct adjudicator may now
dispose this exact submitted work.
