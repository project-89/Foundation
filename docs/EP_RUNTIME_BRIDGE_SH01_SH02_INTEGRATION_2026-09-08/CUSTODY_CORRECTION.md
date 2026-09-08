# One corrected integration candidate

This is the single owner correction after the first independent review. It is
not a new SH-01 or SH-02 scientific authoring attempt. Both audited Lean owners,
the registration wrapper, and `Foundation.lean` are unchanged from the failed
integration candidate.

## Retained failed gate

Candidate `54b4a771adab44b02c0d858c2ebfa7d27791abc3`, tree
`16e75d1e6d5043e73fd959585ffc3f821e158d4c`, consumed review
`sh01-sh02-source-adoption-20260908-v1` and failed its positive suite. The
independent semantic review was scoped PASS, but the overall release verdict
was RED and no cutover occurred. Canonical main remained
`547c46d8e7777822f5dff88f9a932fda40ac6f16`.

The immutable local attestation under the shared Git directory's
`foundation-review-control-v1/attestations/` has SHA-256
`0cd8343165dd58d7caa3bbeffa5b60a9fc9ae1764ef9ac5f776fbc5fe4f00ecf`.
Its positive raw log has 138301 bytes and SHA-256
`27a94669f24c1bad71e9155c58d3961102196bc34be3f0b14c89c895b382182e`.
The failed worktree, fuses, logs, and attestation remain intact.

The positive invocation ran once and exited 1 after 2534.101312 seconds.
Foundation's 219 controller tests had no failures or errors and one existing
optional MCP-runtime skip. Living Mind ran 729 tests with ten errors. All ten
errors originated in four stale `Foundation.lean` source bindings. Neither
negative suite was invoked. Successful earlier build/GenViews stages do not
override this red verdict.

## Exact forward rebind

The one-line umbrella import added 66 bytes. The live Phase43, Phase44,
Phase45, and Phase46 opaque manifests still bound the previous umbrella:

- Old: 11904 bytes, Git blob `33d9531c788c6860e8fc8a87f0f5bb09204f7536`,
  SHA-256 `a4b0b1c7724ff8b061313d71d1af63bb5c618e4bd690ed49ce4cb3ee9be0cf1f`.
- Current: 11970 bytes, Git blob `dc1e0640e7e858455e41bf0170c617fbea913913`,
  SHA-256 `bc0751ad84aa9389d6b069afb7253b9fb7a678d2aac61188b9c21d6a27574f92`.

Following the already reviewed Phase51 precedent
`d643e788e5c4e2f88f20e4be9d1fdd551403645a`, exactly six existing files receive
24 literal line substitutions:

- Four live opaque manifests: CLR joint process, absorption, continuous-time
  completion, and local-polynomial completion.
- The Phase45 and Phase46 exact-fingerprint regression tests.

All four umbrella bindings are refreshed. The two tests retain literal exact
fingerprint assertions; the linked Phase45-test expectation in the Phase46
test is refreshed, as are each changed test's own manifest source binding.
No assertion, branch, tolerance, audit scope, dependency census, declaration
card, acceptance predicate, or certificate status changes. Historical Git
objects and authoring/review evidence are not rewritten. This is current-source
compatibility custody, not a retroactive claim that the red review passed.

The same-length test files now bind:

- Phase45: 17025 bytes, Git blob `153469f17cab4ce5322276a8488666a2f3b4c031`,
  SHA-256 `7279269f4a15fbf36b613d3f29feb2f6d01937f9f74c9572f0df063ea8859e54`.
- Phase46: 21508 bytes, Git blob `f7cae9b30c06bc5cdb30e4f97c8f79aad7dd97e0`,
  SHA-256 `49ec777e2ed0f860c2811a54cffac3cca94ebd1fad065fb2fdd745ebae484603`.

## Coordination custody

Closing integrator session `20260908T054047Z-codex-sol-e6ab6b76` as failed
was refused. The earlier author handoff event had been inherited uncommitted
at this session's start and committed afterwards, without an exact event-path
lease. `--allow-dirty` did not exempt that path from the later handoff check.
The refused handoff created no event and is not represented as a successful
closure.

No lease record or controller check was edited. The owner shortened its lease
through the public `session-renew --ttl-hours 0.01` operation, allowed it to
expire at `2026-09-08T06:53:34Z`, and verified no active sessions. Fresh
integrator session `20260908T065417Z-codex-sol-8c1c6bf0` began on the clean
failed candidate, leasing the six exact correction paths, this integration
directory, and the existing generated projection paths. The author handoff's
committed bytes remain intact. The new session needs no packet-scope expansion.

## Verification boundary

Owner-side focused regressions passed: the pinned certificate Python ran
`-m unittest discover -s experiments/lm_core/tests -p 'test_*opaque*.py'`:
77 tests in 1.289 seconds, no failures, errors, or skips. This is a focused
compatibility check, not a rerun of the consumed full release gate.

The repeatable readiness check on correction commit `9493664d00aff604807bb45e7aafffe52ee64ab4`
passed strict validation, then stopped on the now-stale committed-source
inventory. The formal declaration map remained current. The official program
renderer refreshed only the Git blob and SHA-256 fields for these six files
in `generated/living_mind_inventory.json` (twelve value substitutions); no
claim, count, credit, or formal-source snapshot changed. Those projection
updates are committed after their source correction, before new readiness.

The corrected candidate still needs exact owner readiness and the one allowed
independent corrected recheck. Under
`docs/REVIEW_GATE_PROTOCOL.md`, only a new clean commit with new readiness may
enter a new single-use review ID. The old ID/candidate may never be rerun.
There is still at most one eventual bulk source cutover, and only a green
attestation can authorize it. No scientific claim or native work status is
promoted by this repair.
