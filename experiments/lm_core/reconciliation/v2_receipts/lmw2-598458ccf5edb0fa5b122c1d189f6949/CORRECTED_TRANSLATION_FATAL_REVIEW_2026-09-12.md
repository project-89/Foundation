# Sole corrected SH06 translation review — SOFTWARE FATAL

2026-09-12. Mandatory hostile prompt: “a review that finds nothing is a FAILED
review.” Verdict: **FATAL**. The sole corrected invocation did not produce a
complete oracle trace, sealed oracle child receipt or Python comparison result.
Its terminal observed error is a child-cleanup PermissionError, not an observed
mathematical mismatch. The authorized corrected execution/review budget is now
exhausted; this Review grants no repair, replay, resealing or broader work.

## Identity and independence

Work `lmw2-598458ccf5edb0fa5b122c1d189f6949`, generation 0, Spec
`c28ed7f2bde15713d5cb816953a73f8a5c1d68232810a27af2aa39254d2a8f90`;
Candidate `e94d34909e3b71f34bc2278254ce7cb9802e035e57e6a0ae61d5d2017c35efe4`;
commit `9859d0ce680600beb451b752d59a5510e38f8730`, tree
`035b31ceb5bff0eaf0a0539f4fea98b85755a31e`, sole parent/authority
`4e2e0d2a0a7418a4dc2d24dd4582601c0b7ac6e4`.
Producer-closed clean starting tip `9a3e69132b567772607ba1d3373ed87114f8dac2`.

Reviewer `fresh-lm-core-software-referee`, packet LM-CORE-RIG role
`built_rig_referee`, native role `software_reviewer`, session
`20260912T194853Z-fresh-lm-core-software-referee-e8af9a33`, is distinct from
the author and producer `codex-retention-builder-v1-4` /
`20260912T193344Z-codex-retention-builder-v1-4-3879a8c8` and future adjudicator.
The report/Review lease began only after producer closure and an empty active
session census. No compiler, test, learner, new fixtures, source edits, chmod,
raw-evidence resealing, process kill or main movement by this reviewer.

## Authenticated observations

Rehashed native Candidate, WorkSpec and raw receipt; checked exact command,
normalized environment, parent/tree, Candidate inventory and actual raw streams.
The sole Candidate change is the failed focused receipt, 3384 bytes, SHA256
`504c2a43066153badbfdf5d1f58d5738bfa69758fc5cd29bfc353c09c5289b15`.
No source change occurred. Frozen binding preparation already verified all
twelve repaired-donor postimages at registered main, only Oracle differing
from the original by the two approved edits; the closed worktree remains clean.

Run `20260912T193247Z-189f6949-qualify-sh06-same-byte-r-d05e3db5` is archived
under the Git common runtime's `runs/` and this Work/run pair. Raw receipt
SHA256 `3e8ae6ef6899c89388e7218142afdfed34dde18d05ff4b9ab6fadbca6f9cd3ff`
records failed, exit 1, 838.296628 seconds, outer timeout 1200 seconds, no outer
signal/truncation or native lifecycle/cleanup errors, and verified COW cache
preparation. Native cleanup success does not erase the inner harness failure.
Outer stdout: 1420 bytes,
`ed74196f4c059f655f98773697d1313a37fde4be91f77ffbda4dcd3b7f7dd141`;
outer stderr: 2365 bytes,
`3d83544c84df66275406d2baf72cd6b2c623e0b00fad3937b904a521b21b3275`.

The reference-build child receipt and streams authenticate exit 0, no stop,
164.515148 seconds. Its stdout is 7695 bytes, SHA256
`89f3a672b8394c04adc2d852f8e706995880602ade606a0b84f5a6f5cbdc6d4f`.
Preserve the successful owner/dependency build separately from the failed
qualification. The twenty saved input-manifest entries and sixteen saved
pre-oracle owner-product entries still hash-match their actual files.

The external raw artifact directory `tmp/sh06-same-byte-5g_8m804` is not a
committed successful result capsule. Bounded read-only posthoc inspection found
122880 bytes of `lean-oracle.stdout`, SHA256
`5d3f5deff77d2564dd959da82f3e8fd784cfbdc2685541b2bfe9f46e2cfd84e4`.
It contains 341 newline-terminated JSON rows with the expected request IDs and
kinds through `case-0340` (observe), followed by 338 bytes of a truncated
`case-0341` query row. This confirms the corrected oracle progressed into
execution, but not that it finished or agreed with Python. Buffering means the
last visible row does not locate the operation consuming time or the true final
executed state. No posthoc partial comparison was run.

Oracle stdout/stderr remain mode 0644; stderr is empty. They were not chmodded
or resealed. `lean-oracle.json`, `owners-after-oracle.json`, `python-output.json`
and `result.json` are absent. Thus the child's final exit/stop record and
quiescence seal, full trace, final invariant checks and comparison were not
produced. Current hash observations cannot retroactively supply those stages.

## Blocking findings and inference boundary

**P1 INNER_CLEANUP_AND_SEAL_FAILURE.** Saved traceback is
`test_translation.py:107 -> stop_group:69 -> os.killpg(..., SIGKILL)` raising
`PermissionError: [Errno 1] Operation not permitted`. The frozen cleanup helper
handles ProcessLookupError but not this condition; the exception prevents child
receipt/seal publication. The precise host permission cause is not established.
The coordinator reported the named PID absent and no matching run process after
termination; that later observation is not the missing child quiescence receipt.

**P1 INCOMPLETE_FINITE_COMPARISON.** One unittest failed after 764.650 seconds,
approximately the 164.515-second build plus the 600-second oracle cap. The
elapsed time and frozen polling code support an inference that the oracle cap
was reached, but there is no sealed `stop=timeout` or child exit record. The
observed terminal failure is EPERM. Partial output and absent Python output
cannot satisfy the exact 399-row agreement obligation, regardless of whether
the underlying arithmetic would eventually agree. No general performance
mechanism, slower vector, learning failure or translation mismatch is diagnosed.

The first failed Work `lmw2-070c162f8e1f1beccb53c98f9e4ae7bc`, its FATAL and
BLOCKED Decision remain preserved alongside this corrected failure. A distinct
Decision should adjudicate this failed result without granting translation,
model/useful-learning, SH06 scientific closure, publication, registry/theorem,
rung or capability credit. Further diagnosis involving execution, repair or
retry requires new user authority; no budget reset follows from another Work ID.
