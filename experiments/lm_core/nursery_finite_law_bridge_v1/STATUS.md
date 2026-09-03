# Finite nursery bridge handoff

Engineering source and developer checks only. No scientific or registered
qualification run has occurred. Canonical main and the active Lean lane have
not been modified by this work.

Branch: `codex/nursery-finite-law-bridge-20260903`.

## Preserved evidence

- Fixture/source-map freeze: `afecf7574a9fd3d37bb1d9d6a383162e9c5fcaff`.
- Original implementation: `de62263a0bfa4a7e0b3bd044eb77bf6d74016407`, tree
  `65cd23edb809c5cc3d019e79ec4b8023b2bffcb7`.
- One development check: [development.json](results/development.json), SHA-256
  `358624bff42a76aa6635bce9e3be5e127b31fce253c5346e153cb621c6b02b8f`.
  All 12,288 ambient profile cases agreed: 640 writes and 11,648 phase-only
  transitions. Including named fixtures, 12,303 differential cases passed;
  11 receipt mutations and 10 malformed inputs were rejected. Both IV-03
  premise-breaking controls produced their expected ambient counterexamples.
- Independent initial review: [review_initial.md](review_initial.md), FATAL
  for a symlinked results-path escape. No other blocking semantic defect found.
- Corrected harness: `272da4e23b34b782ce5f132a79455563ac55fdbf`, tree
  `920446c8231e9a6108d0e44942fa20e927e57064`; bundle
  `93266b78d21283c22d6bedd59977cab484b409c393412e90dd0ca9403c656d8c`.
- [Focused correction check](results/output_boundary_recheck.json): nine
  output-boundary cases passed. The producer, independent matrix reference and
  fixed transition corpus were unchanged. The full census was not repeated;
  the original whole-check receipt must not be relabeled as covering the
  corrected whole harness.
- Independent corrected software review: [review_corrected.md](review_corrected.md),
  PASS after 16 focused read-only checks. No full census repeat, integration
  approval, or FoundationDecision occurred.

## Launch boundary

`experiment.json` is a draft bounded engineering qualification manifest, not
an executed WorkSpec. Registration dry-run was admissible; this does not place
the new source on main or make it executable there.
The corrected draft's dry-run work ID was
`lmw2-418dbf4a622dd1eca7b07e44ea847d77`; it was not registered.

The actual source-adoption readiness preflight at descendant
`7c6a3181dd123f9bb5eef34825a42c461e768dbe` returned two structural blockers:

1. `LM-CORE-RIG` is `scout`; the integration gate requires `proposed`.
2. The mandatory reserved report path
   `docs/referee_transcripts/NURSERY_FINITE_LAW_BRIDGE_V1_2026-09-03.md`
   is outside that packet's write scope.

Final author closure also cannot refresh the deterministic program views:
the author lease covers only this experiment directory, and active integrator
session `20260903T080613Z-codex-sol-23455f01` holds the generated-view paths.
The rendered handoff was rejected before writing. The author session is to be
closed with the normal non-rendering handoff instead; its durable event's
projection refresh remains an integrator prerequisite to readiness. This
branch must not be described as integration-ready.

No packet amendment, stage transition, approval field, review fuse, full CI or
direct main movement was used to evade these blockers. A lawful, narrowly
scoped source-adoption decision is required before registering and executing
the exact qualification from main. Do not run the manifest against a main
snapshot that does not contain its source.

After that qualification and review, a learning trial still needs a validated
finite stochastic rate/scheduler implementation (or an explicitly different
restricted toy question), a numerical-error contract where applicable, and
separately frozen task inputs, matched controls and stop conditions. This
instrument does not earn runtimeReceipt, learning, retention, infinite-volume,
infinite-learning, hardware or architecture credit.
