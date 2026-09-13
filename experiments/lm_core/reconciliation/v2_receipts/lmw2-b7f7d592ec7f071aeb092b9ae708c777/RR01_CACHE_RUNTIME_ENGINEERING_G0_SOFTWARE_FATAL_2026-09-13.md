# RR01 cache/runtime engineering g0 — independent SOFTWARE FATAL

Verdict: **FATAL** for the exact failed Candidate below. The sole registered
engineering invocation failed in its initial process census, before construction
or execution of the 41-fixture suite. Zero fixture outcomes exist; neither the
cache repair nor the cleanup repair is qualified by this run.

## Exact target and independent authentication

- Work: `lmw2-b7f7d592ec7f071aeb092b9ae708c777`, generation 0.
- WorkSpec: `e673a2cfff6143f8ee9e3160d87c05702d3fbd732a5e080f2d0946e27fb539c7`.
- Candidate: `57d37b2cee5972036ad42af562e34becf24f06dbffc035a642030b225a2ff47e`.
- Candidate commit/tree: `cb2a92cb2b81cebdb6dd8e7ce541dd0b7bb5fdb8` /
  `c065e05bf4ad09f4721d87d5f333a697b9b43729`.
- Closed producer tip/tree: `2be72d5273e29105ab46bb229e99c4b446407f86` /
  `ee485d7da20f9d52d67440d3f3a5263c0a7a85cb`.
- Run: `20260913T175208Z-e708c777-qualify-rr01-cache-runti-45859a80`.
- Registered authority: `298e53f304c7607fba74e4322513e8fc5cbb069d`.

I independently recomputed both canonical object digests, the focused receipt
digest, all six frozen command source hashes, raw stream hashes/sizes, and exact
command/environment equality. All seven source files remain identical to donor
`6d4f3bea8e283b90771093ae202a376d3c202e12`; the Candidate delta is only the focused
operational receipt. The dependency Decision `3df4a66fc7c4ad36f8e910bd56de904446be81972bb12d519216c14fd064a9d7`
is COMPLETE at its engineering-only scope, not formal or scientific credit.

Archive: the Git common directory's `foundation-coordination-v1/research-runtime-v1/runs/`
followed by this Work and Run. Exact saved evidence:

- Focused receipt: 2,869 bytes, SHA256 `661e7e58d1b5e00a6a615ec6e03c4fd3de081f56534400d6a2ec30bc49e10f09`.
- Raw `receipt.json`: 5,429 bytes, SHA256 `bc7cdb3d7c751725aebfeb9e8addaa963a9181020eb9f3cc208ad552f5b38073`;
  internal receipt identity `9bf9fbcb56d8c52d9f7d7278fd52c338b96f9e2ded6463f101f46a5b965f70c2`.
- Raw stdout: 0 bytes, SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Raw stderr: 1,486 bytes, SHA256 `f63a6886347f47fd6ad682815f4b7519a954be4d263039e0f9af15e522502785`.

Native outcome is failed, exit 1, 33.524167 seconds including custody, within the
180-second outer limit. No stream truncation or native lifecycle/cleanup errors
are recorded. Lean cache preparation was not required for this engineering run.
Native closure is not evidence that the new cleanup helper passed its fixtures.

## Exploited defect and bounded correction recommendation

`test_runtime.py:313` calls `Budget.check()` before suite construction. Saved
stderr reaches `process_control.py:32`, where `parse_census` requires every one
of the first four fields to satisfy `isdecimal()`. Any signed UID, including
`-2`, is rejected before ownership filtering. A legitimate unrelated host
process can therefore prevent this whole-host census from operating.

The actual offending census row was not saved. The coordinator separately
reported a later read-only host observation `44559 44559 -2 3136 Ss`; I do not
promote that later observation into the original run's immutable raw evidence.
The saved traceback proves the parser rejection and pre-fixture abort; code
inspection establishes the signed-UID incompatibility. It does not prove that
no other malformed row existed in the original census.

If separately adjudicated, one bounded correction is justified: parse the UID
column using the host's valid signed/unsigned 32-bit representation, range-check
it, and canonicalize to unsigned 32-bit identity before ownership comparisons.
Keep PID/PGID/RSS parsing strict; do not drop negative-UID rows, take absolute
values, ignore unknown ownership, or convert EPERM to absence. Add fixtures for
negative UID normalization and equivalent unsigned identity, valid boundaries,
out-of-range/malformed UIDs, and a foreign negative-UID group refusing signals.
Then the complete frozen engineering suite, not merely parser tests, needs its
one explicitly adjudicated correction/recheck. This Review itself authorizes
neither source editing nor a replay and does not predict that the fix passes.

## Retained limits and resisted overclaims

Static review confirms the drafted hard-link rejection, exact absolute
Lean/Lake and five-library pins, synthetic production-wrapper guards, closed
77-artifact inventory, and distinct original/cleanup errors. None was executed
by this failed invocation. Real donor restoration, relocation/no-build EAK
validation, all 21 RR01 declarations and complete axiom audit remain unverified.
No fixture child, Lake, Lean, sampler, model or benchmark was launched by this
command path. No source repair, tests or compiler execution occurred in review.

Preserve retrospective cache/toolchain provenance, the unexplained 12-byte EAK
g0/g1 discrepancy, OS/standard-library trust, non-atomic cooperative-process
observations, sampled rather than instantaneous RSS bounds, and all three prior
formal failures in both BLOCKED Works. The unchanged proof SHA256 is
`e759a241ca2cdcee9d1a7037558902e11d402636a6667f120aaa2927efe3bf2a`; inherited
auditor SHA256 remains `8fa4e658fb43f423e5536c0778329e196a18ff000edf80d3b0de2ca7553ecae4`.
The conditional-law, reachable-margin and adaptive first-failure gaps remain;
old SH06/RR01 results, strong-control ties and negative findings are unchanged.

PLAN's proposed 1,830-second future formal broker ceiling is not accepted here.
Any later formal registration must stay inside the authorized 1,800-second
whole-command maximum, reserving cleanup inside it; a frozen caller selecting
the existing 1,770-second Budget parameter is a narrower prospective option,
not a performed or authorized formal execution. No scientific, registry,
hypothesis, architecture, rung or infinite-learning credit follows.

This is the initial native SOFTWARE review, using independent reviewer context
that previously supplied read-only design findings but authored no source and
ran no fixtures. A distinct adjudicator must decide the bounded correction or
terminal disposition. Main and all producer evidence were left untouched.
