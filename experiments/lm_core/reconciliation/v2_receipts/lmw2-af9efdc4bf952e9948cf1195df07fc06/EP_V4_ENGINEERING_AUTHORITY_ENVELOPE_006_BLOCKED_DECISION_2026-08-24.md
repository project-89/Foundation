# EP V4 engineering-authority envelope 006 — terminal Decision

Date: 2026-08-24 (America/Vancouver)  
Disposition: **BLOCKED**  
Credit: **false**

- Work: `lmw2-af9efdc4bf952e9948cf1195df07fc06`
- WorkSpec: `eee958f1d66744b64e16191f105796beccbb507aff6b8398408e73a0f47ef5e4`
- Candidate: `9b05d4b6dea10c30f4e63c5e882e81e50b3be59eb78ab79d4e5f8f75dbb8bfd9`
- FATAL software Review: `4f2013f10293af2aed30ae0fc327700c69d5223bc71e612c16fe500efcfe1840`
- Decision maker: `fresh-lm-core-evidence-adjudicator`, v2 role `decision_maker`

## Ruling

The Candidate is terminally blocked. The independent software Review proved the
P0 punch `UNTRACKED_SCAR_OMITTED_FROM_DIFF_INVENTORY`: the exact envelope-006
program used `git diff --name-only` for its required postimage census. That
census cannot observe a newly created untracked file, so it omitted the required
scientific-005 readiness scar and deterministically failed its inventory
assertion.

Rollback then restored the prior engineering-authority envelope and removed the
new scar. The sealed Candidate consequently contains only the failed operational
receipt as its changed path. It contains neither the envelope-006 authority
postimage nor
`experiments/lm_core/reconciliation/ep_v4_scars/scientific_005_readiness_failure/scar.json`.
The failed receipt truthfully preserves the attempt, but it cannot substitute
for either missing governed authority.

## Terminal boundary

This Decision denies the WorkSpec's sole rung-0 envelope claim. It grants no
engineering-envelope, execution, scientific, result, empirical, capability,
integration, safety, or architecture-rung credit. Integration commit and tree
are null. No correction edge, successor generation, supersession edge, or retry
is authorized.

The exact Work, WorkSpec, red Candidate, failed receipt, FATAL Review, inventory
bug, and missing-authority state remain an immutable failure scar. This Work and
Candidate must not be retried, amended, corrected, superseded, integrated, or
re-reviewed toward completion. In particular, neither envelope 006 nor the
scientific-005 readiness-failure scar acquires authority from this failed
closure.

## Static custody boundary

This adjudication consumed only Git-sealed bytes at the exact FATAL tip
`8ce9468f50d138d7e022c26355c9d1d493927c27` / tree
`b45e04ff52dbac7123a8de6cbd0f9d9aa4182921`. It did not rerun the registered
command, invoke a test, validator, strict check, renderer, readiness helper,
publisher, seed traversal, RNG, lease, output, RunReceipt, or science. It did not
access any private nonce reveal and emits no legacy handoff.
