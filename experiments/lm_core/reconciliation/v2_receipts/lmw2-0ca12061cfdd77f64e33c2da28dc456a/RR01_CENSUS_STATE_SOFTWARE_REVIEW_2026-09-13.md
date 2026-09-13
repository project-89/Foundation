# RR01 census-state repair — independent SOFTWARE review

**PASS, limited to the exact finite engineering qualification below.** The
single saved invocation passes all 47 tests. It establishes neither the cause
of the historical parser failure nor real donor-cache restoration or Lean proof
success. The specific limitations below are part of this verdict, not waived.

## Exact target and custody

- Work: `lmw2-0ca12061cfdd77f64e33c2da28dc456a`, generation 0.
- Spec: `8d09966d1961316fce934ee363f2e1f6b550e96a500d1143b6b1ed2229600d28`.
- Candidate: `837630cc218db44d1d394efc6c754ae295212e888efed56cb4d80d9c4a978f52`.
- Candidate commit/tree: `1006edc24c4f834ed48826e521d6e59c55cd2a19` /
  `bbe3f9feb401e77e0e40ae7c6c4de2b6ab202d25`.
- Registered authority: `aca55c3d9c7594a073ef88d217942be7c5061070`.
- Closed producer tip/tree: `91908f643fe85fefa851610582afe8dbf16c7358` /
  `a0457815c68ac5964602d66a05cb5495933869e7`.
- Run: `20260913T183033Z-28dc456a-qualify-rr01-census-stat-00bf9013`.

I independently authenticated canonical Spec/Candidate digests, all eight
frozen command source pins, exact command/environment equality, receipt/stream
hashes and sizes, clean producer closure and the receipt-only Candidate delta.
Source matches checkpoint `85057a9f`; all 43 preceding test-method ASTs are
unchanged and exactly four state-regression methods were added. The accepted
RR01 engineering dependency remains Decision `3df4a66fc7c4ad36f8e910bd56de904446be81972bb12d519216c14fd064a9d7`.
The previous parser Work remains BLOCKED under Decision
`18be719a8f991a86ea3e15bdb698f7aaf54ebf0113f0f52cb981b01315633caf`.
This newly user-authorized substantive task does not rewrite its failed attempts.

Raw archive is the Git common directory's `foundation-coordination-v1/research-runtime-v1/runs/`
followed by this Work and Run. Exact evidence:

- Focused receipt: 3,166 bytes, SHA256 `ffd2f8aae29549e2ebecad4fb99a686a2d77da163880174fbf2cc6b3fcfb128e`.
- Raw receipt: 5,726 bytes, SHA256 `5f5db66dd1dacb088b3478c0a308ed192b1087482b6faa80c626d2e6bc02b5a8`;
  internal identity `bb4f0998c5070937172584704626ad88c75ec881a0cef7295c4475e2ffdd49bf`.
- stdout: 4,446 bytes, SHA256 `e616e7526da72afa88ec5528224e542f27ca68c65cd62c8b05c8a3f1a86f1aeb`.
- stderr: 8,073 bytes, SHA256 `4592fda800036e7762f9295a5c743e34abbff25e919199456e19969dea5c6e34`.

Native outcome passed, exit 0, 28.232841 seconds including custody, within the
180-second outer limit. No lifecycle/cleanup errors or stream truncation are
recorded. Native Lean-cache preparation was not required. The registered limits
remain 16 MiB per stream and a 20 GiB free-disk floor, without an automatic retry.

## Source attack and actual test result

The parser adds only a leading `?` with the pre-existing suffix alphabet while
preserving all previously accepted state strings. Every such row remains in
the census, RSS accounting and membership; it cannot establish group absence.
Signed UID normalization and foreign-UID refusal remain intact. PID <= 0 still
fails. Invalid PID/state diagnostics now preserve the offending row. There is
no malformed-row skipping, selective census retry or permission relaxation.

Saved stderr lists 47 tests and `Ran 47 tests in 6.592s`, followed by `OK`:
18 census regressions, 12 synthetic cache tests, 11 mocked wrapper tests and
the same six real-process fixtures. Source inspection and AST comparison rule
out changing the old deadline fixture's expected TimeoutError to obtain a pass.
Both real timeout cases actually report TimeoutError: group 25472 receives
SIGTERM and exits -15; SIGTERM-ignoring group 25497 escalates to SIGKILL and
exits -9. Other groups cover exit 7 (25482), normal payload (25487), output-cap
termination (25491), and surviving grandchild 25516 in group 25515. All six real
groups have two empty censuses separated by more than 0.1 seconds, with no
cleanup failure. The two PGID 876543 quiescence records are mocks, not real groups.

Cache tests exercise synthetic COW clones, exact-existing handling, conflicts,
source mutation, hard links, symlinks, traversal, closed inventory and no physical
copy fallback. Wrapper tests use synthetic roots and mocked Git/restore bindings.
Unknown-state and UID regressions are synthetic compatibility tests, not evidence
that the missing historical row was observed or reproduced in this invocation.

## Concrete limitations and claim narrowing

1. **Original cause unresolved.** Previous raw evidence omitted the rejected
   PID/STAT row. Passing now does not prove that `?` caused that failure or that
   every future macOS state/process-table race is covered. The implementation
   accepts the scoped fallback and improves diagnostics; it is not a historical
   causal reconstruction or universal parser proof.
2. **Synthetic output resembles production.** stdout's `rr01_cache_supplement`
   record with manifest `0f68403157429a3781cba98cd3e54c1d0e26c677e1dbb6b90b398feed74480c5`
   comes from mocked wrapper bindings despite its real-looking donor label and
   77-file count. It is not a real donor restore. The final qualification object
   correctly says real donor cache, Lean and science were not invoked.
3. **Formal/cache trust remains open.** Actual 77-file relocation and exact
   no-build EAK preflight remain untested, as do RR01 compilation and the complete
   21-declaration axiom audit. Preserve retrospective artifact/toolchain capture,
   the unexplained 12-byte EAK cohort mismatch, trusted OS/standard-library scope,
   cooperative non-atomic group observation and sampled—not instantaneous—RSS.

No Lake, Lean, learner, model, seed or benchmark ran here. Unchanged theorem
SHA256 `e759a241ca2cdcee9d1a7037558902e11d402636a6667f120aaa2927efe3bf2a` and old
auditor `8fa4e658fb43f423e5536c0778329e196a18ff000edf80d3b0de2ca7553ecae4` remain
unqualified by these tests. All old failures, finite-law/adaptive first-failure
gaps, strong-control ties and adverse SH06 transformer evidence remain intact.

PASS supports only this exact source-bound finite engineering claim, subject to
a distinct Decision. It does not itself authorize main movement or formal
execution. The separately approved formal pass remains unspent and requires its
own prospective registration after accepted engineering: effective 1770-second
checker, 1800-second outer maximum, unchanged donor/proof, one attempt, no probes,
rebuild or retry. PLAN's 1830-second proposal remains excluded. No scientific,
registry, hypothesis, architecture, rung or infinite-learning credit is granted.

Reviewer context is independent of author/producer and includes prior read-only
design feedback and failure reviews; it authored no repair source and ran no
tests, ps probes, cache operations or compiler. Only this report, native Review
and ordinary closed handoff are written. Main and saved producer evidence stay
untouched; a distinct adjudicator makes the terminal Decision.
