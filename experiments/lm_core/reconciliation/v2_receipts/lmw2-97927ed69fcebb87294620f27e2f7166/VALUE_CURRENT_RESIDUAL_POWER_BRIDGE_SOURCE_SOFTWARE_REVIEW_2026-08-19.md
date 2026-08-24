# Value-current/residual-power bridge source review — 2026-08-19

Verdict: **PASS** for exact Candidate
`6a94bcc4917f034b8d27c1eaaa3798b3b6ff3065a103036a24050c44f4dffae6`
under WorkSpec
`904590894bbce4963c4416d5a92eb5a0d150ee6d6543829d5c0782116888b350`.

This is one independent, creditless software review of source custody. The
reviewer did not author or produce the WorkSpec or Candidate and does not
execute Lean, adjudicate, integrate, or grant theorem or scientific credit.

## Exact custody audit

The authority parent is commit
`e5c9af280767cd92ed22fb4595745ec12d5adcd0`, tree
`1a227759dde1ff53805fdd0584485b904b2751f0`. Candidate source commit
`7281c8a1aa486355ba43f9842f6e76a4ab071ad1`, tree
`5ba8dc4e98092b17ff2d8c5a3534d4442d1f0a48`, adds exactly the two
WorkSpec-authorized paths:

1. `Foundation/Rung0_Substrate/ValueCurrentResidualPowerBridge.lean`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-97927ed69fcebb87294620f27e2f7166/STAGE_LMFORMAL_VALUE_CURRENT_RESIDUAL_BRIDGE_SOURCE.operational.json`

The source is exactly 4,345 bytes with SHA-256
`8d984ba4f446a93a70d849c9299bc4ee643c7abb3bc8a09e74e4394b2c9fa0b9`.
It contains no `sorry`, `admit`, `axiom`, `unsafe`, or `IO` token. The focused
receipt is exactly 4,310 bytes with SHA-256
`761aec453b9c3e0a2d15c82f0b8b7be461e6214b9b0abe075e2e197416221764`.
It records exit zero, empty stdout and stderr, the expected environment digest,
the exact WorkSpec and producer, and an argv payload that requires precisely
the registered source byte count and digest before installing the file.

The Candidate inventory binds those exact two additions, their Git blobs and
digests, the clean authority parent, and only the passing focused receipt.
Commit `9e3a97f65f18cfa4f80af6131114d953ed245113` adds only the Candidate
object; commit `1f2c5c8dfb140dbb715f11dc877d214e73b14ef4` adds only the closed
producer handoff. The reviewed lineage contains the exact Candidate unchanged.

## Scientific-boundary audit

The source defines the path premise as
`nonreciprocalResidualPower Kp φp ≤ foldValueCurrent path` and the native
premise in the opposite direction as
`foldValueCurrent native ≤ nonreciprocalResidualPower Kn φn`. The theorem
uses only these explicit model-specific premises and
`CurrentIntegrityDominates` to form the valid one-sided inequality chain. It
does not establish the premises, identify the empirical value-current proxy
with residual power, or universalize the R24 receipt.

The relaxation conjunct is exactly the decoder-grounded
`foldGroundedGap native ≤ foldGroundedGap path`; no full-graph Fiedler value is
introduced or substituted. Module and theorem comments explicitly deny any
transformer/Lohe identification. The signed residual-power ordering is not
inflated into a broader stability, capacity, or transformer theorem.

## Adversarial result

- Source, receipt, Candidate, parent, and topology substitution: resisted.
- Write-scope expansion or undeclared path mutation: resisted.
- Forbidden Lean escape hatch: resisted by exact token inspection.
- Proxy-equality or empirical-universality smuggling: resisted.
- Transformer/Lohe claim or full-graph Fiedler substitution: resisted.

This PASS permits only a distinct adjudicator to settle the exact source-stage
claim. It does not certify Lean elaboration or add this module to
`Foundation.lean`; those remain later formal-integration custody.
