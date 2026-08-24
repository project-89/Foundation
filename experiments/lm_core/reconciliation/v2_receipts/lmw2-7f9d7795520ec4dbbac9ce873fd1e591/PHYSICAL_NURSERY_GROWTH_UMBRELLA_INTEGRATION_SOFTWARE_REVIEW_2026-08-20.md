# Physical Nursery growth umbrella integration software review

Verdict: **PASS**

Review target:

- Work: `lmw2-7f9d7795520ec4dbbac9ce873fd1e591`
- WorkSpec: `e4f0f4a659d2a5f2ec6486475caa81ebc2e1fe6548c48d47e7090612399fde60`
- Candidate: `6aca7b53cbb1bc88922af124e50facdd29a2b3f0b6b95d7a5575efd663969b58`
- Candidate content commit/tree: `5c12055545708989f272e5e6d0170ee4dcd46aae` / `a501a88541a2e30fd9596829d8d08f301dc92aa8`
- Candidate publication: `d6f7b208c3db5352cc68096b13420b2157bb8378`
- Producer-close tip: `4e8444ae049d0664681d218a2ab9c0fd293257b5`
- Operational run receipt self-digest: `8709eaffa870440acb62599412994f8a5bbc0582f2f0c4d3cb274872d791a7ca`
- Required formal Decision: `2768fecf5782e0b2abb41322b76bc254b8b5abc9635dd6bb1f599bd9c0356950`

## Candidate topology and receipt custody

The Candidate content commit is the sole-parent child of clean authority commit
`59e23db5347ad6623c13db810b20d76e496a4c9f`; its sealed parent tree is
`e9515bc3414fea2b0110049213b7db4567c0d437`. It changes exactly three paths:

1. `Foundation.lean`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-7f9d7795520ec4dbbac9ce873fd1e591/INTEGRATE_PHYSICAL_NURSERY_GROWTH_UMBRELLA_EXACT.operational.json`
3. `generated/registry.yaml`

There are no source-module, theorem, policy, hypothesis, architecture, or unrelated changes. The
Candidate binds the completed exact-byte formal qualification Decision above. Before this review,
the affected closure reports only the required missing software review and a clean merge state.

The focused receipt is 5,761 bytes with SHA-256
`8bc19e2c77ee959134b4de490ae9665fbe710945c6b17f04dd43b468bf0143c4`. It binds the exact
WorkSpec command and environment, exit zero, complete 46,074-byte stdout at SHA-256
`820ea672d6740314f17f04c3fa6983a7d0ae9524b488768356df12f3406bd2ea`, and empty stderr at
SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The external research-runtime receipt is 8,191 bytes. Its content-addressed self-digest recomputes
exactly as `8709eaffa870440acb62599412994f8a5bbc0582f2f0c4d3cb274872d791a7ca` over the stable
receipt preimage without the embedded digest field. The full serialized receipt file has SHA-256
`cd62d78790b40275611e29b51b252605a10e3dc473abcbe32c004446f8d4ffa1`. It records
393.293468 seconds, exit zero, no signal, untruncated stdout/stderr, empty lifecycle errors, clean
final Git status, stopped activity, committed handoff, and the exact Candidate seal/publication.

## Exact umbrella edit and placement

The `Foundation.lean` diff is exactly one line:

`import Foundation.Rung0_Substrate.PhysicalNurseryGrowthRefinement`

It occurs exactly once, immediately after
`import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth` and immediately before
`import Foundation.Rung1_EM_2D.Critical`. This is therefore the requested final Rung-0 umbrella
slot, not a duplicate import or a cross-rung insertion. The file changes from the sealed 5,395-byte
parent at SHA-256 `a0be3fbf5bfac7fed1d91b49556450ec2d8659d649ca228741b40eba7f8845fd`
to exactly 5,461 bytes at SHA-256
`90a11913c9a5ac5b9e3fd4165bf0afe8584ddecfaca63ead3e45f35681692a11`.

## Unchanged qualified source surface

Independent byte inspection confirms that all eight imported source modules retain the exact
formally qualified seals:

1. `NurseryGrowthCertificate.lean`: 12,338 bytes,
   `e1997b95d7d33f44d7a2c2572b7ea2bcaea206b2c081778adbc8a55036827369`.
2. `ProtectedSubspaceGrowth.lean`: 14,170 bytes,
   `b0a3c7724440b5a46e7f0686a8907855eb1a33afec191925002ea7e538977ea4`.
3. `ApproximateProtectedRetention.lean`: 11,194 bytes,
   `75cd806991c917f604d1c887dc120f2ada2d4104244deaaaa557ab355facf9f3`.
4. `MarginStablePhysicalSelection.lean`: 5,107 bytes,
   `ac1d8b21f71301ff3c85816020dd7223bf33cef71f5a7a7f4b5ab79cfca6d5f1`.
5. `BoundedPhysicalUpdateRefinement.lean`: 5,396 bytes,
   `3424956e063b9f65af11f98e37a038665cf69b0d1efc176b74a021518fc2b4a7`.
6. `EnergyAccountedLearningStep.lean`: 4,512 bytes,
   `29dd11cab54786d0fc2af9a87a4ab2a251c0c26d658adc56ecadda7660a35dd0`.
7. `TransactionalGrowthSemantics.lean`: 9,257 bytes,
   `c83978d3a3914c3724d1427e79aaea0fcced61dc250f0a855434ea939c8c7eb2`.
8. `PhysicalNurseryGrowthRefinement.lean`: 71,400 bytes,
   `6452ef38ad19e27c6fe2ddd3b8398c71ee1c4f59292ad783355ec57922d2eb31`.

The Candidate diff contains none of these paths, and the sealed command verifies each source before
and after the full build and view generation. This integration creates no new theorem or source
qualification.

## Full Foundation build and generated views

The formalization runner records verified copy-on-write cache custody via `clonefile`. Both the
canonical cache and isolated worktree report the same cache key and 8,113 verified Mathlib
artifacts. The command then verifies the cache again inside the isolated worktree before invoking
the build.

The complete stdout contains:

- `[8602/8604] Built Foundation.Rung0_Substrate.PhysicalNurseryGrowthRefinement`;
- `[8603/8604] Built Foundation`;
- `Build completed successfully (8604 jobs).`;
- `gen_views OK — 411 nodes; all proven nodes are within the allowlist, no sorry, and rung-clean`;
- the exact final success sentinel describing one final Rung-0 import, unchanged eight-source
  surface, full Foundation build, and the 403-to-411 registry transition.

The build output includes nonfatal linter/deprecation warnings from existing dependencies and one
`String.trim` deprecation warning from `Tools/GenViews.lean`. The WorkSpec does not claim a
warning-clean tree. Exit is zero, stderr is empty, and both the full `Foundation` target and
GenViews complete successfully. This review does not rerun either command.

## Exact 403-to-411 registry transition

The parent registry is 161,700 bytes at SHA-256
`1e20161053f7dea5c6a5a44379bf0bb30394c65e0d3653fea99fe2331b426b13` and contains exactly
403 unique declaration rows. The generated Candidate registry is 165,132 bytes at SHA-256
`e52e6b7c797cc100b9e004b419092ffce62db01b3f9e99e5999dca6abfa563eb` and contains exactly
411 unique declaration rows.

Set comparison finds exactly eight additions and zero removals:

1. `Foundation.Rung0.PhysicalNursery.coherenceIntervalCertificate_certifiedStep`
2. `Foundation.Rung0.PhysicalNursery.energyChange_le_accumulatedLedger`
3. `Foundation.Rung0.PhysicalNursery.finiteTrace_shadowing_le`
4. `Foundation.Rung0.PhysicalNursery.observedTargetError_le_regularizedFactor_add`
5. `Foundation.Rung0.PhysicalNursery.physicalCandidatePair_eq_ideal_of_scoreError`
6. `Foundation.Rung0.PhysicalNurseryGrowthRefinement.physicalNurseryCertificateGate`
7. `Foundation.Rung0.ProtectedSubspaceGrowth.physicalCapital_mono_of_rankBridge`
8. `Foundation.Rung0.TransactionalGrowthSemantics.settleAbort_unavailable_kind`

Every new declaration appears exactly once and is `rung: 0`, `kind: proven`, and `sorry: false`.
Seven rows report only the already-qualified standard axiom basis `propext`, `Classical.choice`,
and `Quot.sound`; `settleAbort_unavailable_kind` reports an empty axiom basis. The titles retain
their decisive premises and exclusions: supplied interval errors, supplied ledger bounds,
finite-horizon shadowing, additive refinement/observation errors, supplied winner margins,
primitive accepted evidence versus fail-closed quarantine, supplied rank-richness bridge, and
exact-receipt-only physical restoration.

No extra capstone, helper, structure, assumption, or unqualified declaration enters the theorem
graph.

## Claim ceiling

This Candidate grants umbrella import, full-build compatibility, and generated theorem-graph
visibility for the already qualified conditional Rung-0 surface. It does not grant new theorem or
source qualification, automatic certificate construction, gate completeness, unconditional
physical restoration, runtime transaction refinement, device or skyrmion conformance,
measurement calibration, empirical validity, thermodynamic or Landauer interpretation, a
universal-physics law, unconditional capital ascent, infinite-horizon convergence, deployed
continual learning, Living Mind/Nursery capability, safety certification, or architecture-rung
credit.

All selection margins, refinement and observation bounds, novelty/rank/capital adapters,
transaction invariants, energy ledgers, physical bridges, and the all-committed finite-trace premise
remain external obligations exactly as before integration.

## Adversarial attacks

- **CANDIDATE_SCOPE_SUBSTITUTION:** resisted by sole-parent ancestry and the exact three-path
  Candidate inventory.
- **IMPORT_DUPLICATION_OR_RUNG_MISPLACEMENT:** resisted by the one-line diff and exact
  CertifiedCoherenceGrowth / PhysicalNurseryGrowthRefinement / Rung1 adjacency.
- **SOURCE_DRIFT_DURING_INTEGRATION:** resisted by all eight before/after byte seals and absence of
  source paths from the Candidate diff.
- **FOCUSED_BUILD_TO_FULL_BUILD_PROMOTION:** resisted by the sealed `build Foundation` invocation
  and explicit successful `Foundation` target record.
- **REGISTRY_COUNT_INFLATION_OR_ROW_SUBSTITUTION:** resisted by independent 403/411 unique-row set
  comparison, exactly eight additions, zero removals, and exact row-field checks.
- **HAND_EDIT_TO_GENERATED_VIEW_CREDIT:** resisted by the sealed GenViews invocation, deterministic
  output seal, and success transcript.
- **WARNING_SUPPRESSION:** resisted; existing dependency and generator warnings are disclosed and
  no warning-clean claim is made.
- **VISIBILITY_TO_NEW_THEOREM_OR_PHYSICAL_CREDIT:** resisted by unchanged sources, the dependency
  Decision, bounded NodeMeta titles, and the integration-only claim ceiling.

There are no punches. This PASS grants only the exact umbrella integration, full-build
compatibility, and eight-row generated visibility authorized by the WorkSpec. It grants no broader
formal, physical, empirical, thermodynamic, continual-learning, capability, safety, or architecture
credit.
