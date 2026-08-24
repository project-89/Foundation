# EP V4 source attestation 003 — corrected Decision

Date: 2026-08-24 (America/Vancouver)  
Disposition: **CORRECTED**, generation 0 denied

## Ruling

Generation-0 source-attestation Work
`lmw2-38edeebb227a64b7cf77e34e692b6ca8` is corrected. The exact
sealed Candidate and fresh independent FATAL software Review bind one
deterministic P0 defect. This Decision denies the generation-0 claim, grants
nothing, and authorizes only a newly authored generation-1 WorkSpec that fixes
that exact premise. It grants no source attestation, envelope, execution
readiness, retry, recovery, nonce reveal, seed use, lease, output, RNG,
RunReceipt, result, scientific finding, integration, architecture, Nursery,
device, capability, or safety credit.

## Exact causal chain

- WorkSpec generation 0: `14c544096da1fa929dc73a0311101e15c668219b257a2fe28bfa3bde7007b4ad`
- Candidate: `31604562b4c77e510682efb161811a5d0af2feef0e2e5bdb8d565bb6531bffd2`
- Fresh software Review: `69096c223ac9312cb00d7de5b05f42a018340edcae1c20f6b64d358334973bab`, FATAL with one P0 punch
- Candidate commit/tree: `f761a0d9b1362edee6bbcaede36df36765b8835f` / `679c55d422397965445034d7d25af3ea0c128a84`
- Exact recovery Review tip/tree: `513b6e384eeada43a2da1052bfc2f8045c542ee4` / `5dc0cff238ee3bfdab1b2c582c278fee8f969228`

## Exact correction

Source-attestation 003 falsely required empty `credit_effects`, although blocked
scientific-007 Decision
`d008a0acbff047aa1a4f757050d9c691b1421f5880f00da1db4333a1734f2b0a`
carries one lawful `deny` effect. A denial is not a grant, retry, recovery, or
scientific credit. The false premise makes generation 0 deterministically
incapable of attesting the sealed four-path authorization-source surface.

Exactly one correction edge authorizes successor generation 1 to repair this
premise. The edge does not authorize execution or reuse of the failed Candidate.
The scientific-007 Work remains blocked, credit-false, nonce-burned, and
retry-forbidden.

## Boundary

This Decision has no integration target and no supersession edge. Its sole
credit effect is denial of the exact generation-0 rung-0 claim. A generation-1
WorkSpec must be separately authored and governed; this Decision confers no
operational retry authority.

The adjudication was static. It invoked no registered command, test, validator,
strict check, render, readiness path, recovery, or scientific execution. It did
not access or emit raw diagnostics, raw argv, raw environment, nonce material,
or a nonce reveal. Canonical settlement remains the responsibility of a
distinct integrator. No legacy handoff is emitted.
