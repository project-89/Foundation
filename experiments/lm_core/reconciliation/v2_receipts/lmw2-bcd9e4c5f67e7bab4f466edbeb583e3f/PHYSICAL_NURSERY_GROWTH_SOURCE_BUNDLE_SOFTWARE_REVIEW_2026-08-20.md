# Physical Nursery growth eight-source bundle software review

Verdict: **PASS**

Review target:

- Work: `lmw2-bcd9e4c5f67e7bab4f466edbeb583e3f`
- WorkSpec: `e97dae23c099092bc1eab39934fb67669a674c2317033e12d77af0a59910fac2`
- Candidate: `ca62e5503f60334c568e2d9ee6a2590da3eea8fb8bc24c32a03e7bf309b1d4a0`
- Candidate content commit/tree: `66c29012d6f4fcfc61e7b9688c281a211b9b0b81` / `4fd0063d4fcb6e99e1af33606cc6b2bc8dfae0e9`
- Candidate branch close tip: `54c34e06f09819883d2dfa41901ac911d777b206`
- Required scope Decision: `cd9180239d2e64cc3265b7d3ad6aef025d0f1bb8780752368d4c12f5fb414b69`

## Custody, ancestry, and exact inventory

The Candidate content commit is the sole-parent child of clean authority commit
`d065d7e56f81acb13ae50bc4a7bb9bc3833fe90b`; its parent tree is
`65f2737655c1b4f43e616002c72032fb53962399` and Candidate tree is
`4fd0063d4fcb6e99e1af33606cc6b2bc8dfae0e9`. The Candidate binds the completed scope Decision
above and, before this review, the affected closure reported only the required missing software
review.

The Candidate adds exactly nine paths: the eight authorized Lean sources, each exactly once, and
the single focused operational receipt. There are no modifications, deletions, renames, generated
registry changes, umbrella imports, or unrelated paths.

The exact source seals are:

1. `Foundation/Rung0_Substrate/NurseryGrowthCertificate.lean`: 12,338 bytes,
   SHA-256 `e1997b95d7d33f44d7a2c2572b7ea2bcaea206b2c081778adbc8a55036827369`.
2. `Foundation/Rung0_Substrate/ProtectedSubspaceGrowth.lean`: 14,170 bytes,
   SHA-256 `b0a3c7724440b5a46e7f0686a8907855eb1a33afec191925002ea7e538977ea4`.
3. `Foundation/Rung0_Substrate/ApproximateProtectedRetention.lean`: 11,194 bytes,
   SHA-256 `75cd806991c917f604d1c887dc120f2ada2d4104244deaaaa557ab355facf9f3`.
4. `Foundation/Rung0_Substrate/MarginStablePhysicalSelection.lean`: 5,107 bytes,
   SHA-256 `ac1d8b21f71301ff3c85816020dd7223bf33cef71f5a7a7f4b5ab79cfca6d5f1`.
5. `Foundation/Rung0_Substrate/BoundedPhysicalUpdateRefinement.lean`: 5,396 bytes,
   SHA-256 `3424956e063b9f65af11f98e37a038665cf69b0d1efc176b74a021518fc2b4a7`.
6. `Foundation/Rung0_Substrate/EnergyAccountedLearningStep.lean`: 4,512 bytes,
   SHA-256 `29dd11cab54786d0fc2af9a87a4ab2a251c0c26d658adc56ecadda7660a35dd0`.
7. `Foundation/Rung0_Substrate/TransactionalGrowthSemantics.lean`: 9,257 bytes,
   SHA-256 `c83978d3a3914c3724d1427e79aaea0fcced61dc250f0a855434ea939c8c7eb2`.
8. `Foundation/Rung0_Substrate/PhysicalNurseryGrowthRefinement.lean`: 71,400 bytes,
   SHA-256 `6452ef38ad19e27c6fe2ddd3b8398c71ee1c4f59292ad783355ec57922d2eb31`.

The receipt
`PROMOTE_PHYSICAL_NURSERY_GROWTH_SOURCE_BUNDLE_EXACT.operational.json` is 4,935 bytes with SHA-256
`f33c90c69707c8e3601cef33b74a6b2fe95be58e27c304abf90bb9dac125ce9b`. It binds the exact
eight-file copy command, authority commit/tree, producer custody, environment seal, exit zero,
178-byte stdout, and empty stderr. Its command checks that all destinations were absent, uses
exclusive temporary files and atomic replacements, and rechecks every destination seal.

## Proof-escape source inspection

Exact source inspection finds no `sorry`, `admit`, `axiom`, or `unsafe`. An extended scan also
finds no `opaque`, `extern`, or `implemented_by`. This is deliberately a source-stage review: no
Lean parser, elaborator, Lake build, CI, kernel, or axiom audit was rerun or credited.

## Leaf-module boundary audit

`NurseryGrowthCertificate` packages an ideal ridge update and bounded measurement intervals. Its
capital certificate derives legality only from supplied interval errors and a robust product
margin. It does not assert that a device produces those receipts or that capital is universally
monotone.

`ProtectedSubspaceGrowth` proves Hilbert-space span and finite-rank facts for a nonzero protected
innovation. Its physical-richness conclusion passes through the explicit
`ProtectedRankRichnessBridge`; it does not identify rank with PAS, NPD, thermodynamic richness, or
any deployed instrument.

`ApproximateProtectedRetention` keeps physical state error and observation error explicit. It
proves scaled forgetting and additive target-error bounds around the regularized ideal update; it
does not claim exact target recovery for positive ridge or that a substrate realizes the refinement
bound.

`MarginStablePhysicalSelection` consumes supplied top-one margins and score-error receipts. Lack of
a certified margin remains an abstention boundary; nothing is learned from R27/R28 thresholds and
no score calibration is inferred.

`BoundedPhysicalUpdateRefinement` distinguishes normalized dynamical state from additive learned
state. Its finite shadowing result needs supplied ideal-step stability and local implementation
defect. It gives no infinite-horizon convergence or hardware conformance.

`EnergyAccountedLearningStep` is exact finite bookkeeping over supplied nonnegative ledger entries.
It does not identify those numbers with heat, entropy, free energy, thermodynamic work, or a
Landauer minimum.

`TransactionalGrowthSemantics` cleanly separates durable logical rollback from physical state.
The restored constructor contains an equality-bearing `ExactPhysicalRestoreReceipt`; unavailable
restore evidence routes to quarantine. It claims no serializer, scheduler, concurrency, runtime,
or device refinement.

## Certificate gate and transaction control

The capstone gate is genuinely fail closed rather than a final-conjunction record in disguise.
`PhysicalNurseryCertificateVerdict.accepted` alone carries the selection, residual, refinement,
novelty, rank bridge, protected-subspace, alignment, energy/work, capital-reflection, observation,
and strict-target premises needed for commit. `PhysicalNurseryCertificateVerdict.rejected` carries
only `PhysicalRestoreEvidence`; it neither requires nor stores a failed check or any commit premise.

Correspondingly, the accepted branch derives committed status, stable native/path selection,
residual-sign preservation, bounded observed retention and target error, strict target progress,
protected-subspace/rank growth, supplied-bridge richness and capital legality, bounded energy/work,
and a `CertifiedStep`. The rejected branch exposes only exact logical rollback, a rollback
`CertifiedStep`, and the physically honest disposition: restored plus physical equality when an
exact receipt is present, otherwise quarantined. No selection, residual, retention, target-progress,
rank, richness, capital, energy, work, or commit conclusion leaks from rejection.

This proves safety under explicit receipts, not liveness. The source neither constructs a truthful
checker nor proves that an acceptance receipt can be obtained for any physical system.

## Exact finite stream and committed-only rank credit

The exact recursive stream uses `protectedInnovationCorrection`, the unregularized exact
correction. It does not mislabel the positive-ridge update as exact. The exact finite-stream theorem
requires a nonzero innovation at every active prefix and obtains exact earlier-target retention,
rank `+1`, and a finite-dimensional capacity bound only for that supplied finite novel stream.

The bounded local-write strengthening makes the margin bill explicit:

- `0 < delta n` for every active prefix;
- `delta n <= ||protectedInnovation ...||` for every active prefix;
- gain bounded by `|target error| / (delta n)^2`;
- state displacement bounded by `|target error| / delta n`.

Those positive margin premises derive the needed nonzero innovation. The theorem does not claim an
unbounded stream in finite dimension, an automatic novelty detector, or exactness for ridge,
noisy, or imperfect physical writes.

The mixed finite transaction theorem grants only exhaustive committed/restored/quarantined
dispositions, exact logical rollback on abort, and physical equality for receipt-bearing restored
outcomes. The physical finite-trace headline has an explicit premise that every indexed outcome is
committed before it grants physical protected-rank `+1` per step. Restored or quarantined steps do
not receive unconditional rank credit. The ideal recursive-bank rank lemmas remain mathematical
span facts, not physical durability claims.

The finite headline also retains supplied per-step `CertifiedStep`, energy, work, forgetting,
target recurrence, stability/defect, exact-prefix adapter, novelty-margin, protected-model, and
transaction premises. Its endpoint shadow, accumulated-budget, target, retention, and rank results
do not become an infinite-horizon continual-learning theorem or a deployed Nursery capability.

## NodeMeta honesty

The source contains one bounded Rung-0 proven NodeMeta per module. Every title names the decisive
premises or ceiling: supplied measurement intervals, supplied rank bridge, supplied physical and
observation errors, supplied selection margins, supplied stability/defect, abstract energy ledger,
exact-receipt-or-quarantine abort, and primitive accepted evidence versus fail-closed rejection.

No NodeMeta grants formal qualification at this source stage, and no title grants device,
thermodynamic, empirical, infinite-horizon, Living Mind, Nursery-capability, integration, or
architecture-rung credit. The Candidate adds no `Foundation.lean` import and no generated registry
row, so the declarations are not yet visible through the canonical umbrella or theorem graph.

## Adversarial attacks

- **SOURCE_OR_INVENTORY_SUBSTITUTION:** resisted by exact byte/SHA seals, Candidate inventory,
  sole-parent ancestry, absent destinations, and focused receipt binding.
- **PROOF_OR_UNSAFE_ESCAPE:** resisted by exact inspection for prohibited declaration and proof
  escape tokens.
- **REJECTION_TO_COMMIT_PREMISE_LEAK:** resisted structurally; rejection stores only restore
  evidence and yields rollback plus restored/quarantined disposition only.
- **RANK_CREDIT_WITHOUT_COMMIT:** resisted; physical trace rank growth requires every indexed
  outcome to be committed, while mixed outcomes receive disposition facts only.
- **RIDGE_TO_EXACT_OR_MARGIN_ERASURE:** resisted; exact recovery uses the exact correction and the
  bounded theorem retains strict positive innovation margins and both inverse-margin bounds.
- **LOGICAL_ABORT_TO_PHYSICAL_RESTORE:** resisted; physical equality requires an explicit receipt
  and unavailable evidence produces quarantine.
- **ACCOUNTING_TO_THERMODYNAMICS:** resisted; ledger entries remain externally supplied abstract
  quantities with no heat, entropy, free-energy, or Landauer identification.
- **FINITE_TO_UNBOUNDED_LEARNING:** resisted by the finite horizon, finite-dimensional capacity,
  novelty, adapter, and all-committed premises.
- **SOURCE_CUSTODY_TO_FORMAL_OR_PHYSICAL_CREDIT:** resisted by the WorkSpec ceiling and absence of
  umbrella/registry changes; this review grants source custody only.

There are no punches. This PASS grants only the exact eight-source custody authorized by the
WorkSpec. Formal build, no-sorry/axiom qualification, kernel proof, import and registry integration,
runtime/device refinement, physical applicability, calibration, thermodynamics, transaction-system
refinement, empirical validation, infinite-horizon learning, Living Mind/Nursery capability, and
architecture-rung credit remain separate future gates.
