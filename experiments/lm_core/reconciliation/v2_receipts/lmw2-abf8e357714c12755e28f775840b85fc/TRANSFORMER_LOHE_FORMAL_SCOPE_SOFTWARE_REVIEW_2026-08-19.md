# Transformer-Lohe formal scope software review — 2026-08-19

Verdict: **PASS** for the exact Candidate
`bb9282d795bb3ca5328cc34a4e53dc968968e2c4a199db1eacea42e960aab34e`
under WorkSpec
`95aaf61c3cfe768fcf0a21a409e7600f6feb777e01de35f295893b1c3f98294e`.

This is one independent, creditless software review. The reviewer did not
author or produce the WorkSpec or Candidate and does not adjudicate, integrate,
execute Lean, edit source, or grant theorem or scientific credit.

## Exact custody audit

The authority parent is canonical commit
`daac054d0dbd5670842da8e32e9a8fd7fe0cb80e`, tree
`fd1f343ac503f3153657d855be50be20c41c6f09`. Its exact
`program/packets/LM-CORE-RIG.json` blob is 6,384 bytes with SHA-256
`95ae2e081b45327bde775cdb705fefe456575c9b507f0e48ae407c9813b9b99c`.

Candidate source commit `5c51301a0e516f2ff806c3fb5be88d4049dd84d5`
changes only the packet and its focused operational receipt. Every packet field
other than `write_scope` is equal to the authority parent. `write_scope` is the
old ordered list followed by exactly these five paths, each occurring once:

1. `Foundation/Rung0_Substrate/GeneralizedDirectedLoheField.lean`
2. `Foundation/Rung0_Substrate/NormalizedResidualRetraction.lean`
3. `Foundation/Rung0_Substrate/LoheContinuousDepthLimit.lean`
4. `Foundation/Rung0_Substrate/NormalizationFlowObstruction.lean`
5. `Foundation/Rung0_Substrate/ValueCurrentResidualPowerBridge.lean`

The amended packet is SHA-256
`1cc6ff2a66f78459b01d3f5dc2e3587b2afde6f5f5edd6d29e8776b5411fc276`.
The receipt is passing, has empty stdout and stderr, and binds the exact parent
commit/tree, registered command, environment digest, WorkSpec, and producer.
The Candidate inventory binds that receipt and only those two source-commit
paths. Commit `f51ee06fad5989acc34f39c64cb1528ecff23d52` adds only the
Candidate object; commit `347315854f6c055e9c40be18e59ea3cdaa76c6b4` adds only
the closed handoff. The topology is a strict linear descendant of canonical
main.

## Adversarial result

- Packet-field drift: resisted.
- Path injection, duplication, omission, or reorder: resisted.
- Receipt or Candidate substitution: resisted.
- Lean/source, generated-view, experiment, authority, capability, theorem, or
  scientific-credit smuggling: resisted.

This PASS permits only a distinct adjudicator to settle the exact packet-scope
amendment. It proves no Lean theorem and authorizes no claim beyond the
WorkSpec's Rung-0 scope-only ceiling.
