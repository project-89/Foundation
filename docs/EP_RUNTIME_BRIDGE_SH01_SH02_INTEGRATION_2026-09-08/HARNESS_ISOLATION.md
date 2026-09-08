# Separately authorized drift-fixture isolation repair

The user explicitly authorized isolating the existing CI drift self-test and
obtaining a fresh review after both earlier source-adoption gates failed.
This is a bounded engineering repair, not another SH-01/SH-02 scientific
authoring attempt. Both complete proof owners, their audit evidence, the
registry wrapper, and the umbrella import must remain unchanged.

## Preserved failure and repair boundary

The v2 reviewed candidate is `69d92e59ac46b3c0959375f22305af106bc1bc6e`.
Its immutable red attestation SHA-256 is
`67eabe2c4a8a8b76e7d6ae95d52fe096c475845257e6d01cfb5a308d5acc6979`.
The outer guard observed `.lmwork0056-untracked-drift-fixture` while the existing
`test_repository_drift_is_integrity_failure_without_rewriting_child` intentionally
mutated its own checkout. The same test later mutates `generated/registry.yaml`.
Neither the test nor the guard was introduced by the Lean bundle.

The prior overall FAIL report at
`docs/referee_transcripts/SUBSTRATE_HYBRID_SH01_SH02_BUNDLE_2026-09-08.md`
and both consumed review IDs/candidates, attestations, fuses, raw logs and failed
worktrees are preserved. The new review must not reuse either consumed ID or
candidate. Main remains `547c46d8e7777822f5dff88f9a932fda40ac6f16` until a genuinely
green new attestation authorizes the single bulk source cutover.

## Intended engineering change

Only `experiments/lm_core/tests/test_control_plane_measurement.py` may change
executable behavior in this repair. Give its test helpers an explicit optional
repository argument, consistently used for both the observer's `--repo` and
the child's working directory. Construct a small disposable Git repository
outside the enclosing checkout, with a committed tracked fixture. Run both
intentional drift subcases there, preserving their existing assertions that
the child returns zero while the observer rejects the changed identity.

Also confine the adjacent output-directory rejection test's repository-local
sentinel to the disposable fixture. This removes its unnecessary unlink of a
path in the enclosing checkout without relaxing its rejection assertions.
Add a focused regression binding the observer and child to the same explicit
repository. No new source-drift exception, allowlist, skip, acceptance-predicate
change, production observer change, release-controller change or CI-suite
removal is authorized. Do not run the old root-mutating test to reproduce the
failure in the working checkout.

## Verification and review

Run the focused isolation regressions and the complete measurement test module
with the pinned certificate Python. Check exact source/working-tree identity
before and after the module and recheck all opaque-custody tests. Then run the
Living Mind regression suite as repeatable owner-side compatibility preparation,
not as a substitute for independent release certification.

Commit authority input changes before regenerating the formal map and program
views. Obtain exact clean-candidate owner readiness. A separate actor must
review the engineering delta, preserve the original mathematical scope limits,
and authenticate the old failure history. Reserve the fresh report path
`docs/referee_transcripts/SUBSTRATE_HYBRID_SH01_SH02_ISOLATION_2026-09-08.md`.
Only after that review may one new fused gate run under
`sh01-sh02-source-adoption-20260908-v3`. Stop on red; no automatic further
repair/retry or authoring restart is authorized by this note.

The packet adds only the exact test path, fresh report path, and already
committed archive-event paths needed for this user-authorized repair/review.
Its role assignments, stage, claims and scientific authority are unchanged.

## Owner preparation: fixture construction refinement

The initial three-test preparation run returned two failures because a new,
history-free repository cannot satisfy the unchanged observer's mandatory
LMWORK-0052 audit binding. The output-directory rejection control passed.
The failures occurred before a receipt/child run; a before/after identity
snapshot confirmed the enclosing checkout, index, proof owners and production
observer/controller bytes were unchanged. This was an owner preparation check,
not a consumed release attempt.

The fixture now uses a disposable sparse clone with its own Git directory,
index and working files. Git object alternates provide read-only access to
the actual history, preserving exact event-introduction authentication.
Only the tracked registry fixture and six required historical audit files are
checked out. No audit check is mocked, bypassed or weakened; no full Foundation
checkout or Lean cache is copied. All three focused checks then passed
(3 tests, 1.894 seconds). Full-module and clean-candidate verification follow.
