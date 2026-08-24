# EP V4 source-attestation 003 — terminal software review

Verdict: **FATAL**

Review kind: software  
Target: Candidate `31604562b4c77e510682efb161811a5d0af2feef0e2e5bdb8d565bb6531bffd2`  
Work: `lmw2-38edeebb227a64b7cf77e34e692b6ca8`  
WorkSpec: `14c544096da1fa929dc73a0311101e15c668219b257a2fe28bfa3bde7007b4ad`  
Producer tip: `e693915caa35e00211b5a8570c2b67a87271ed12`  
Producer tree: `5d3199369d28f4126448a0c41a00262d92e4aa89`

## Scope and method

This is a terminal, static-only review of the sealed WorkSpec, Candidate, focused operational receipt, and the already-sealed scientific-007 blocked Decision. I did not execute the registered command, either focused mock test, a validator, strict/render, readiness, or science. I did not inspect or reproduce raw stderr, argv, environment, a nonce, or a reveal.

The registered payload was decoded for syntax inspection without executing it. Its decoded-source SHA-256 is `03bcef19947d331b8f40810b44892814d1672fa241a7422686670ac03c033e79`.

## Sole P0 — blocked Decision is required to have no credit effects

The payload binds scientific-007 Decision `d008a0acbff047aa1a4f757050d9c691b1421f5880f00da1db4333a1734f2b0a` and contains an equality comparison requiring that Decision's `credit_effects` value to be an empty list.

The immutable Decision does not satisfy that false premise. Its disposition is `blocked`, and it contains exactly one lawful credit effect: a deny of `two-slot-delay-covariance-v4-scientific-execution-v2`. That deny preserves the source-claim mismatch and burned-credential boundary; it is not stray positive credit and must not be erased to make an attestation pass.

Therefore the registered command is deterministically incapable of attesting the source surface against the sealed inputs. The Candidate confirms the consequence with exit code 1. This is a WorkSpec/command defect, not a source-surface failure and not grounds to alter scientific 007 or any earlier scar.

Punch: `SCIENTIFIC_007_DENY_EFFECT_FALSELY_REJECTED` — P0.

## Candidate and custody findings

The Candidate binds clean parent commit `37541be980cdc067d504bc2b43d4aa69270215c6` and tree `b6a9c29dc462598ad0a96219df443cfd7de2a192`. Its candidate commit/tree are `f761a0d9b1362edee6bbcaede36df36765b8835f` / `679c55d422397965445034d7d25af3ea0c128a84`.

The focused receipt is failed and immutable:

- exit code: 1
- stdout: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- stderr: 148 bytes, SHA-256 `11d32ccc1b2e376510cb1ef6093a21c81d3cccf1e269c34628bce92cd34b9479`
- receipt: 4,737 bytes, SHA-256 `69ee3a60094bbd4c385a001be99c4dc61a1a0fd0dd362a202dd126a13b94e8f2`

The Candidate inventory and parent-to-candidate path diff contain only that operational receipt. No lease, scientific output, RNG artifact, or RunReceipt exists in the Candidate delta. The run produced no source-file change and no scientific execution evidence.

## Required disposition

Reject this Candidate for source-successor credit. Preserve scientific 007, its FATAL Review, blocked Decision, burned-credential boundary, and the complete scar chain byte-for-byte. Do not retry this registered WorkSpec. A successor must correct only the false empty-`credit_effects` premise, retain the exact frozen authorization-source claim and four-path scope, and receive fresh independent review before any new envelope can cite it.

No envelope, readiness, nonce reveal, seed, lease, output, RNG, RunReceipt, scientific result, architecture, safety, device, Nursery, or capability credit is granted by this review.
