# Langevin/thermal two-module formal software review

Verdict: **PASS**

Review target:

- Work: `lmw2-49942a79bb3ac10f178156665ea11cc8`
- WorkSpec: `11accede0623f5c9dfc7324c15b035b5b21fc60197e6985fdadc917f008854bc`
- Candidate: `1d4394100b50b74ecfe64811add96f73522f177e79bb71c1b7e0c9b236c83de6`
- Candidate content commit/tree: `d12f50dcc5c27160c0963ecb1076e587594f961f` /
  `bc3dc31877308d4d75be6c1d827b30b7ab027bbe`
- Candidate publication: `4a9928ed9a48b92cebbf656bfa3e786b3cdfb99f`
- Producer closed tip/tree: `3603abec067c22a5f6493f542ab060aa59597b66` /
  `5333d7b4d9206f32568f79d08fce9143607b2b13`
- Lane C source-custody Decision:
  `c9dada08929dacb4e12ce4bfad2eb9faaeafd071cf59200d1ac8822298051b88`
- Lane B four-module formal Decision:
  `1d2ee91adf9afedc51d6664e7d3bd50223879c18f66c3cd3b787010f937652a6`

## Topology, dependencies, and receipt-only Candidate

The Candidate content commit is the direct child of clean authority commit
`717a94dcb1162c9c3991965244773380aa5e6011`, tree
`fc8354fabaf37fb87293876498e3337dc23261e8`. It adds exactly one path: the focused operational
receipt. Candidate publication adds only the immutable Candidate object; producer close adds only its
handoff event. The Candidate changes no Lean source, dependency, build configuration, cache input,
umbrella import, generated registry, experiment, or scientific output.

`foundationctl lm-work-object-check` passes the exact eighteen-object affected causal closure at the
producer tip. It reports a clean merge state and the sole pre-Review blocker
`missing_review:software`. The two bound dependency Decisions are present, content-address correctly,
have disposition `complete`, and their integration commits are ancestral to the authority and Candidate:

- Lane C source custody, WorkSpec `911d2302c88de82627831880f1af9479e21a7e9095da4887f5af9c785a7e8f62`,
  integration `2b80dc977e89ca064884e8ce7db1ece277abcd96`;
- Lane B four-module formal qualification, WorkSpec
  `58c93ee05030154d548cd41f9cdb568c3487a901882afb1ad80527218182cd07`, integration
  `e08e2e495efe837f2eaa85abe5594e59a1542229`.

The focused receipt
`CHECK_LANGEVIN_THERMAL_TWO_MODULE_FORMAL_EXACT.operational.json` is 6,038 bytes with SHA-256
`78cb5cc1628e67bcc0ddc37571212ec374e9ea4d45f356216d0d0a22cceb24ee`, blob
`a0d97c94abf9f925571bc8eebe0be3fd54d292c6`, mode `100644`. Its Candidate inventory agrees exactly.
It binds the WorkSpec, command, expected and actual environment
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`, clean authority,
distinct producer, PASS, and exit zero.

## Two exact source seals

The authority, Candidate, and producer-tip trees all contain identical `100644` blobs:

1. `Foundation/Rung0_Substrate/LangevinEstimatorRefinement.lean` — 19,244 bytes, SHA-256
   `1a1ad1245755533c05c3a305864892ee7c1237b1252cc7b8d4a3797144a098aa`, blob
   `ceea870de6057c7e95d7aeaae6da3b70a5890de5`.
2. `Foundation/Rung0_Substrate/ThermalEpochCapitalLegality.lean` — 24,863 bytes, SHA-256
   `1742080ea81d6d7fca5591ba261544ff3da6264c5a31164615b266f9c00c3cd4`, blob
   `7d5a97ddfd75af11dd4f3203e4f2d8ff948b3fbb`.

These are exactly the bytes granted source custody by the Lane C Decision. The executed command checks
both byte/hash seals before the build, rejects whole-word `sorry`, `admit`, `axiom`, and `unsafe` in both
files, then checks both seals and clean Git status again after the audit.

## Retained execution, toolchain, and copy-on-write custody

The retained operational run receipt has raw file SHA-256
`017bca7d39e8ad603cf87fbc005b3966f371be68306814bea09d72f4eb468821` and embedded canonical digest
`c6fdaac41a75501d6aa25bb9259aeac650b73f4faca1320692c584851df70861`. It records run
`20260821T110514Z-5ea11cc8-check-langevin-thermal-t-f1c640b2`, PASS, exit zero, 210.444914 seconds,
`credit:false`, clean terminal Git status, successful activity/handoff cleanup, and source-after identity
equal to the producer closed tip.

Its stdout is untruncated: 36,678 bytes, 611 lines, SHA-256
`73b69d41c32afea564a7b47180058ade4dc3d99004bc639afe9f0d7d26ca9e7f`. Stderr is untruncated and empty,
with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. These identities exactly
match the committed focused receipt.

Formal-cache status is `verified_copy_on_write`, clone method `clonefile`. Source and isolated worktree
verification agree:

- `All targets up-to-date (8492 jobs).`
- cache key `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`;
- 8,113 Mathlib artifacts.

The command asserts pinned toolchain `leanprover/lean4:v4.31.0-rc1`, a regular non-symlink `.lake`, Mathlib
commit `d568c8c09630de097a046763c17b9ea99f95f950`, at least 8,113 Mathlib `.olean` files, and a passing
cache verification before compilation.

The complete transcript is retained in the coordination run archive, not committed as an immutable
payload. The Candidate nevertheless commits its exact byte count and digest, the retained bytes match,
and WorkSpec control `require_immutable_run_receipt` is explicitly `false`. This is a preservation ceiling,
not a validity punch for this receipt-only Candidate: loss of the local archive would leave the committed
digest and count but not replayable stdout.

## Recorded two-target build and 27-declaration audit

The one build invocation is exactly:

`lake --no-cache build Foundation.Rung0_Substrate.LangevinEstimatorRefinement Foundation.Rung0_Substrate.ThermalEpochCapitalLegality`

The retained transcript records both requested targets built:

- `[8543/8545]` `LangevinEstimatorRefinement`;
- `[8545/8545]` `ThermalEpochCapitalLegality`;
- terminal `Build completed successfully (8545 jobs).`

The other terminal build markers are dependencies. Diagnostics are confined to pre-existing replayed
dependencies (`Kuramoto.lean`, `SelectionFlowCommutation.lean`, and `QuaternionSU2.lean`); neither sealed
module emits a warning or error. This is one focused two-target build, not a full-project or CI run.

The generated temporary audit imports exactly the two modules and requests `#print axioms` for thirteen
public Langevin declarations and fourteen public thermal declarations. The retained transcript contains
exactly 27 named reports. Every report lists only `propext`, `Classical.choice`, and `Quot.sound`; none
contains `sorryAx`. The sole private Langevin triangle helper is transitively covered by the audited public
estimator theorem that uses it. The command requires every exact name, rejects any axiom outside the
allowlist, deletes the temporary file in `finally`, and emits the unique terminal
`LANGEVIN_THERMAL_TWO_MODULE_FORMAL_OK` marker only after all checks pass.

## Exact mathematical ceiling

- `LangevinEstimatorRefinement` proves additive error bookkeeping through supplied burn-in, sampling,
  discretization, finite-nudge, settling, and device allowances; a fail-closed exact-real tolerance gate;
  direct refinement for a supplied finite-Gibbs estimator; global and basin variants only through explicit
  target-comparison bridge receipts; and finite-horizon escape inequalities from a supplied constant-hazard
  law. The Arrhenius conclusion assumes a `rate_le_arrhenius` field. The module constructs no mixing,
  invariant-measure, basin-to-global, barrier-to-rate, or Kramers theorem.
- `ThermalEpochCapitalLegality` proves monotone product capital only under a pointwise cross-sector
  compensation law, then composes supplied calibration, protected-retention, estimator, energy/work,
  entropy-sign, hazard, adapter, and transaction evidence. Accepted evidence commits a decoded cold state;
  rejected evidence restores the logical checkpoint and physically releases only with indexed exact-restore
  evidence, otherwise quarantining. PAS may fall only when explicit compensation keeps product capital from
  falling; raw richness growth alone cannot legalize a capital drop.
- The structures deliberately carry externally supplied measurement and bridge facts. Compilation proves
  the consequences of those premises, not their truth for a physical device.

## Adversarial attacks

- **SOURCE_SUBSTITUTION:** resisted by exact byte/hash/blob seals at authority, Candidate, producer tip,
  pre-command and post-command checks, plus the receipt-only Candidate diff.
- **DEPENDENCY_DECISION_BYPASS:** resisted by two exact COMPLETE Decision bindings and ancestral integration
  commits for source custody and the imported `PersistenceQualifiedRichness` formal qualification.
- **CACHE_ALIAS_OR_TOOLCHAIN_DRIFT:** resisted by verified clonefile copy-on-write custody, identical source
  and worktree cache verification, pinned Lean/Mathlib identities, and the artifact census.
- **PARTIAL_BUILD_OR_TARGET_SUBSTITUTION:** resisted by one exact two-target argv, both terminal target
  markers, and successful completion of all 8,545 jobs.
- **FORBIDDEN_PLACEHOLDER_LAUNDERING:** resisted by the whole-word four-token scan, post-build source seals,
  and absence of `sorryAx` in retained output.
- **AXIOM_AUDIT_OMISSION:** resisted by the `13+14` exact-name manifest, 27 retained reports, allowed-axiom
  subset assertion, and the terminal success marker.
- **CONDITIONAL_RECEIPT_AS_PHYSICS:** resisted by typed bridge premises, source-level negative claims, Rung-0
  ceiling, `credit:false`, and absence of any experiment, metrology, or device evidence.
- **FOCUSED_BUILD_AS_UMBRELLA_OR_CAPABILITY:** resisted by the exact two-target command, receipt-only diff,
  and explicit no-umbrella/no-CI/no-capability ceiling.

There are no punches. This PASS grants only conditional Rung-0 kernel elaboration and the focused axiom
surface for these two exact files under the recorded toolchain/cache envelope. It grants no new source
custody, umbrella import, registry discovery, full-project or CI qualification, Langevin mixing, invariant
measure, basin/global equivalence, barrier-to-rate or Kramers physics, thermodynamic identification,
total-entropy metrology, hot-exploration safety, restoration truth absent indexed evidence, device
conformance, experiment, empirical result, Physical Nursery capability, Living Mind integration, safety,
capability, or architecture-rung credit.

This Review did not rerun Lean, Lake, the cache verifier, CI, axiom audit, source build, experiment, frozen
seed, scientific code, or device code. It inspected immutable Git objects, the exact committed focused
receipt, the retained hash-matching runtime receipt/transcript, dependency Decisions, and the two sealed Lean
files only.
