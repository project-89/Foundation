# Prepared test fixtures — engineering slice V1

Work: `lmw2-cba35267228df34af2557a304d2f8ec8`.
Starting authority: `ec48c72d10f18dbecb9fca5be2e2459087be50e5`, tree
`c8be259d3fc2c1aa51f95973678eef8827a4f537`.

This slice changes test setup, not production validators or review policy.
It implements the prepared-fixture successor from
`../CONTROL_PLANE_INVARIANT_COST_AUDIT_2026-08-13.md`.

## Retained boundaries

- The committed-program strict-validity test and all mutation validators remain
  live. No existing test ID or assertion is removed.
- Repeated unit fixture acquisition shares one strictly validated input context
  per exact source/ref/index identity, returning a deep copy every time. It
  rejects acquisition under patched control functions, cached readers, paths or
  policy constants. Its conservative inventory covers all repository source
  files, explicit live evidence (including ignored files and empty directories),
  and parent-evidence availability. Unsupported source symlinks fail closed.
  This is not a
  cross-command production authorization cache.
- The integration baseline still starts at the historical `d3b85b90...` ledger,
  overlays the same dependencies, creates the same four local binding/render
  commits, renders, and passes strict validation. It is built once per class/job.
- Scenarios clone the original source repository, preserving its ref universe,
  then fetch the exact prepared commit. Each has separate working files, index,
  refs, Git directory and coordination bus. Each still runs strict validation.
- Input drift, failed preparation and dirty baselines fail closed. There is no
  persistent disk cache, retry, or reuse between test jobs.

## Measurement and acceptance

The preserved Phase49 V2 certification is a historical baseline, not an attempt
to rerun. Its `foundation-tests.json` records 219 tests (one skipped) in
1749.42 seconds: 206 unit tests in 1176.756126791 seconds and 13 integration
tests in 572.412575333 seconds. Machine load and source state can affect wall
time; before/after timing is diagnostic, not scientific credit.

Acceptance requires the original adversarial corpus plus added isolation,
invalidation and construction tests. Record exact tested source hashes and
commands with results. Distinguish focused developer tests from the single-use
full integration certification. Do not claim a full-suite speedup from a small
smoke comparison.

Rollback is removal of these test-only changes. Keep measurements and any failed
checks; do not modify prior Work objects, Phase49 receipts, or consumed fuses.

The initial development review found two unit-cache key gaps: out-of-render-scope
report/artifact bytes, and patched `lru_cache` readers. The initial paired
measurement is retained in `pilot_measurement.json` as non-acceptance evidence.
The repair adds direct report, ignored-evidence, empty-directory, ref-movement,
symlink and cached-reader tests. One intermediate test failed because its
temporary macOS path was not canonicalized and Git used a definition-time cwd;
the fixture now resolves its root and passes cwd explicitly. These were
developer checks, not consumed integration-certification attempts.

## Settlement and later optimization slices

Use the existing submission/final-convergence boundaries: finish source and
handoff events, settle the formal map, then render all four program views once.
Any subsequent authority input change still requires currentness checks and
the appropriate refresh. Avoid additional handoffs for unchanged evidence.

Small proof work may share an integration boundary only when its registered
scopes and dependency gates permit it. Every Work retains its own exact
Candidate, independent Review and Decision. This slice neither changes that
policy nor grants one proof phase another's credit. General production
validation reuse and altered review batching are separate successor slices;
they are not smuggled into test setup.
