# Sole corrected SH06 translation — BLOCKED Decision

2026-09-12. **BLOCKED; deny finite translation qualification.** Mandatory
instruction: “a review that finds nothing is a FAILED review.” The actual FATAL
findings are incomplete comparison and failed inner cleanup/sealing, not an
observed mathematical mismatch. This closes only the saved corrected attempt.
Integration commit/tree are null; correction and supersession edges are empty.

## Evidence and independent custody

Work `lmw2-598458ccf5edb0fa5b122c1d189f6949`, generation 0, display
`SH06_SAME_BYTE_TRANSLATION_CORRECTED_RECHECK_001`, Spec
`c28ed7f2bde15713d5cb816953a73f8a5c1d68232810a27af2aa39254d2a8f90`.
Candidate `e94d34909e3b71f34bc2278254ce7cb9802e035e57e6a0ae61d5d2017c35efe4`
binds commit `9859d0ce680600beb451b752d59a5510e38f8730`, tree
`035b31ceb5bff0eaf0a0539f4fea98b85755a31e`, sole parent/clean-main authority
`4e2e0d2a0a7418a4dc2d24dd4582601c0b7ac6e4`. Its sole change is a 3384-byte
failed focused receipt, SHA256
`504c2a43066153badbfdf5d1f58d5738bfa69758fc5cd29bfc353c09c5289b15`.
Source bytes did not change in this attempt.

Native software FATAL
`882447fcfce4bd5a769663f6a3be46675d0fa1f35d9b1d0a03bf43fab576f67c`
targets that Candidate. Its report
`CORRECTED_TRANSLATION_FATAL_REVIEW_2026-09-12.md` in this directory is 5997
bytes, SHA256 `e1c0279f9cc02cd6d8c1d1071693a4933b8beb3bf47b7311bfed2b9f995c9cf5`.
I authenticated the saved Candidate, WorkSpec, raw receipt and stream identities,
read the frozen failure path and actual Review, and confirmed the clean
reviewer-closed tip `9114f365ea7143e9649a4b4bdf78225caea4f989` with no active
lease before writing. Native affected-closure verification returned PASS with
`fatal_review:software` and `decision_pending`; that validates custody, not the
failed experiment. Its two exact source-admission dependency Decisions remain
`e3d22889a706bc1c09f65eef7fc3d9ee2bf8c635fd6033ad52827d4d5a0da77b` and
`832f6fc4b62dba7d406a808cd1bcaff6db76349528c05d09814f120b9ef7835f`.
Neither supplies missing execution or comparison evidence.

Decision maker `fresh-lm-core-evidence-adjudicator`, packet LM-CORE-RIG
adjudicator, native decision_maker session
`20260912T195151Z-fresh-lm-core-evidence-adjudicator-2183d6a8`, is distinct
from this Work's author, producer and software reviewer. Only this report,
Decision namespace and ordinary closed handoff are written. I performed no
compiler/test/learner execution, source edit, process kill, chmod, resealing,
replay, cleanup or main movement.

## Findings that determine disposition

The sole corrected run is
`20260912T193247Z-189f6949-qualify-sh06-same-byte-r-d05e3db5`; its preserved
raw receipt digest recomputes to
`3e8ae6ef6899c89388e7218142afdfed34dde18d05ff4b9ab6fadbca6f9cd3ff`.
It records exit 1, 838.296628 seconds, verified COW Lean-cache preparation,
1200-second outer cap, no outer signal/truncation or native lifecycle error.
Outer stdout is 1420 bytes, SHA256
`ed74196f4c059f655f98773697d1313a37fde4be91f77ffbda4dcd3b7f7dd141`;
stderr is 2365 bytes, SHA256
`3d83544c84df66275406d2baf72cd6b2c623e0b00fad3937b904a521b21b3275`.
Successful native cleanup is not the missing inner child seal.

1. **Inner cleanup and evidence seal failed.** The observed terminal traceback
   is `test_translation.py:107 -> stop_group:69 -> os.killpg(..., SIGKILL)`
   raising `PermissionError: [Errno 1] Operation not permitted`. The oracle
   child never published its final exit/stop receipt, quiescence seal or
   post-oracle checks. The precise host permission cause is not established.
2. **The finite comparison is incomplete.** Reference owner/dependency build
   passed in 164.515148 seconds. The corrected oracle reached runtime JSON
   emission, progressing beyond the earlier elaboration errors, but its saved
   stdout is only 122880 bytes with 341 newline-terminated rows and a truncated
   tail. No full 399-row trace, Python output, comparison or result exists.
   Oracle stdout/stderr remain mode 0644 and are not a sealed result capsule.
   The raw artifact directory `tmp/sh06-same-byte-5g_8m804` and all evidence
   remain untouched. Progress is not translation qualification.
3. **Timeout attribution is limited.** The test failed after 764.650 seconds,
   approximately the build time plus the frozen 600-second oracle cap. Timing
   and code support a cap-reached inference, not an observed sealed
   `stop=timeout` record. The terminal observed error is EPERM. Buffering means
   the last visible row does not identify the expensive operation or final
   executed state. No performance mechanism, arithmetic mismatch or learning
   failure is established by this evidence.

These findings independently justify BLOCKED/deny. No partial comparison,
inferred timeout or later process census can retrospectively supply the missing
child seal, invariant checks and complete same-byte comparison.

## Preservation and exhausted authorization

Preserve this entire failed lineage and external archive. Also preserve initial
failed Work `lmw2-070c162f8e1f1beccb53c98f9e4ae7bc`, FATAL
`081e94bfdd573f51bc0833ec584b62a77bf1fb8ae32c9d39bbc6f94197b0365b`, BLOCKED
Decision `7a4d0ab7515c25027065af9dd3a983fb77122f1724e7bb20f9db5aba82367f05`
and closed tip `2019710b7e04d4469581e58dd692d317e5008740`, unchanged.
No prior failure or source-admission Decision is superseded or rehabilitated.

The user's one corrected execution and one corrected software Review are spent.
A new Work ID does not replenish that cross-work budget. This Decision grants
no new execution, retry, repair, budget increase, harness/performance change,
resealing, cleanup or source/evidence placement on main. Further such work
requires new user authority and its own lawful scope; none is supplied here.
Deny the registered finite qualification claim, without claiming its underlying
mathematics refuted. Grant no scientific result/closure, SH01-05 acceptance,
SH06 closure, useful-learning/model/transformer result, registry/theorem/rung/
capability credit, process-confinement assurance, old proof retry, publication,
recovery, authority-kernel or activation/publication-fence change.
