# EP V4 source attestation 003 — blocked Decision

Date: 2026-08-24 (America/Vancouver)  
Disposition: **BLOCKED**, with the sole rung-0 claim denied

## Ruling

Source-attestation Work `lmw2-38edeebb227a64b7cf77e34e692b6ca8`
is terminally blocked. The exact sealed Candidate and independent FATAL software
Review bind one deterministic P0 defect. This Decision denies the sole claim and
grants no source attestation, envelope, execution readiness, retry, recovery,
nonce reveal, seed use, lease, output, RNG, RunReceipt, result, scientific
finding, integration, architecture, Nursery, device, capability, or safety
credit.

## Exact causal chain

- WorkSpec: `14c544096da1fa929dc73a0311101e15c668219b257a2fe28bfa3bde7007b4ad`
- Candidate: `31604562b4c77e510682efb161811a5d0af2feef0e2e5bdb8d565bb6531bffd2`
- Software Review: `1c25cec3290618b5a7e661e221c5ae2b87cc6d79e3e75fe01de7a8c3d5193ea2`, FATAL with one P0 punch
- Candidate commit/tree: `f761a0d9b1362edee6bbcaede36df36765b8835f` / `679c55d422397965445034d7d25af3ea0c128a84`
- Exact FATAL Review tip/tree: `60f7d5c284fb5caad85c8d9b310e4acf922e06a5` / `d20fa886395777a0376805c9c60957ca3b02f1b5`

## Bound P0 scar

**`SCIENTIFIC_007_DENY_EFFECT_FALSELY_REJECTED`.** The registered attestation
payload requires blocked scientific-007 Decision
`d008a0acbff047aa1a4f757050d9c691b1421f5880f00da1db4333a1734f2b0a`
to contain no credit effects. That premise is false: the immutable blocked
Decision lawfully contains exactly one `deny` effect for its rung-0 claim. A
denial is not a grant, retry, recovery, or scientific credit. Rejecting the
lawful denial makes the attestation command fail deterministically, so this
Candidate cannot attest the four-path authorization-source surface.

The scientific-007 Work remains blocked, credit-false, nonce-burned, and
retry-forbidden. This Decision does not alter or rehabilitate it. The failed
attestation receipt remains an immutable scar and supports no authority credit.

## Terminal boundary

This Decision has no integration target, correction edge, or supersession edge.
It authorizes zero retry and zero recovery. Any future source attestation must
use fresh Work and must explicitly accept the lawful deny effect; it cannot
reuse this failed Candidate as executable authority.

The adjudication was static. It invoked no registered command, test, validator,
strict check, render, publisher recovery, readiness path, or scientific
execution. It did not access or emit raw stderr, raw argv, raw environment,
nonce material, or a nonce reveal. Canonical settlement remains the
responsibility of a distinct integrator. No legacy handoff is emitted.
