# Finite nursery bridge handoff

Engineering source and developer checks only. No scientific or registered
qualification run has occurred. Canonical main and the active Lean lane have
not been modified by this work.

Source branch: `codex/nursery-finite-law-bridge-20260903`.

Integration branch: `codex/nursery-finite-law-bridge-integration-20260903`.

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

That initial author closure could not refresh the deterministic program views:
the author lease covered only this experiment directory, and integrator
session `20260903T080613Z-codex-sol-23455f01` held the generated-view paths.
The rendered handoff was rejected before writing. The author session was
closed with the normal non-rendering handoff instead; its durable event's
projection refresh remained an integrator prerequisite to readiness.

No packet amendment, stage transition, approval field, review fuse, full CI or
direct main movement was used to evade these blockers. A lawful, narrowly
scoped source-adoption decision is required before registering and executing
the exact qualification from main. Do not run the manifest against a main
snapshot that does not contain its source.

## Authorized source-adoption preparation — 2026-09-03

After explicit user authorization, the narrow preparation was made in two
separate commits:

1. Scope-only commit `1a94007b7a1b806dbff6982d780dd44ec16bb77f`
   appended exactly the reserved report path. The packet had 104 unique scope
   entries at SHA-256
   `0af9e94e77a3fd082ce4743c86abe629e3579cc824423b756295d14444b39f0a`
   and has 105 unique entries at scope-only SHA-256
   `e8372154783acefedf7a3fcb2b82760361ca78f00a8bb043e31160176d7ad258`.
2. Transition commit `1ca22db8b238ff74ccce865e8c8092d465fbff79`
   used `foundationctl transition` to move `LM-CORE-RIG` from `scout` to
   `proposed`, recording durable event
   `20260903T154354Z-LM-CORE-RIG-transition-2b612b0de89c`.

The transition grants permission for independent design/preregistration
review only. It grants no scientific, runtime, learning, integration, or
architecture credit. The source bundle remains byte-identical to corrected
reviewed source `272da4e23b34b782ce5f132a79455563ac55fdbf`.
`foundationctl check --strict` passes with 1,794 events.

At the preparation checkpoint, Phase50 integration held the generated-view
lease, so readiness was not yet green. Its integrator was notified without
interruption; lease ownership must be rechecked before rendering. The bridge
has not consumed a review fuse, registered a WorkSpec, or started an execution.

## Current-main integration checkpoint

The Phase50 lease cleared. Merge
`3fe0b1123e1239dc3e2666a33a28b2ff63199815` preserves both current main
`478efcfebb39fc03faae171d8f2c07e5f0e87f9b` and the complete bridge preparation
history at `0f368760d3bbdf647eadc942ebc4b4ba6237d3ca` as parents. There was no
squash, rebase, or manual main movement. The sole merge conflict was resolved
by retaining all six new Lean scope paths and the reserved bridge report path;
the merged packet contains 111 unique entries and remains `proposed`.

The frozen bridge source and qualification command remain unchanged. Canonical
program rendering and the repeatable readiness gate must bind the final clean
integration candidate. Historical blocked receipts above do not describe that
new candidate; its machine readiness receipt controls review eligibility.

After that qualification and review, a learning trial still needs a validated
finite stochastic rate/scheduler implementation (or an explicitly different
restricted toy question), a numerical-error contract where applicable, and
separately frozen task inputs, matched controls and stop conditions. This
instrument does not earn runtimeReceipt, learning, retention, infinite-volume,
infinite-learning, hardware or architecture credit.
