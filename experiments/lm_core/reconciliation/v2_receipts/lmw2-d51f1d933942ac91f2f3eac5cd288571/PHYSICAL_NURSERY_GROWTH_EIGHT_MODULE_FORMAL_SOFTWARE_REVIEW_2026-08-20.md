# Physical Nursery growth eight-module formal qualification software review

Verdict: **PASS**

Review target:

- Work: `lmw2-d51f1d933942ac91f2f3eac5cd288571`
- WorkSpec: `f6f704706b7e556a17cab8ea75b0f99d3ff90d672509be8836b1668e842df409`
- Candidate: `8a6529dda2dc7c4306c551639c7c02867bc65d138ad1d75708637dd99514e2b7`
- Candidate content commit/tree: `21819ebc661d66e22713f0331116d2242718caaf` / `e69e7798ef7d5c0af8312d8cff23665b6799be69`
- Candidate publication: `cadac5f874c9e957430603ef22633ba018f483a9`
- Producer-close tip: `6a40268cc454037ee15c7f049a05dc4b3006db15`
- Operational run receipt self-digest: `acc9ffb531c3612d081a48c56cb6f43d995718a77153c5f63028aa9c658bc95d`
- Required source Decision: `655bf0e193626fa777dd6d209442b2f8592152f697e28c376f20239c35943b6f`

## Candidate topology and receipt identities

The Candidate content commit is the sole-parent child of clean authority commit
`a5b42e5ae3c5f6ae4da59547e6f06c9671751b4c`; the sealed parent tree is
`c1a3920897cc007b53e4f8ff70fd306a6b75f770`. The Candidate changes exactly one path:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-d51f1d933942ac91f2f3eac5cd288571/CHECK_PHYSICAL_NURSERY_GROWTH_EIGHT_MODULE_FORMAL_EXACT.operational.json`

That focused receipt is 5,479 bytes with SHA-256
`281705bad48114aa1688644f34a996142bd74fb482c9e05f8549ce6063127512`. It binds the exact
WorkSpec command and environment, exit zero, 34,364-byte stdout at SHA-256
`585dc3703d0fc686f671e6bb0e99976e6ae2553e7993c204bdd537a19c0051d4`, and empty stderr at
SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The external research-runtime receipt is 7,909 bytes. Its content-addressed self-digest is exactly
`acc9ffb531c3612d081a48c56cb6f43d995718a77153c5f63028aa9c658bc95d`, recomputed over the
stable receipt preimage with the self-digest field omitted. The full serialized receipt file has
SHA-256 `500ed663abca0a27fcebc956087ad8de2a9c0114ade34221ccd597a85fdd8811`; these are deliberately
different identities. The receipt is untruncated, records 169.690432 seconds, exit zero, no signal,
empty lifecycle errors, clean Git status, stopped activity, committed handoff, and the exact
Candidate publication above.

The affected closure binds the completed eight-source custody Decision and, before this review,
reports only the required missing software-review blocker. No source, import, registry, theorem,
or generated-view path is changed by this qualification Candidate.

## Exact source binding and proof-token fence

Independent byte inspection matches all eight WorkSpec seals:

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

The exact command checks every seal before the build and again afterward, and begins and ends with
a clean Git status. Its word-boundary scan finds none of `sorry`, `admit`, `axiom`, or `unsafe` in
the eight files. Independent source inspection agrees. This token check complements rather than
replaces the declaration-level axiom audit below.

## Verified copy-on-write cache custody

The runtime receipt records `verified_copy_on_write` with clone method `clonefile`. The runner
implementation first verifies the canonical `.lake` cache, refuses silent fallback to a physical
copy, copy-on-write clones the cache into an otherwise isolated worktree, and verifies the clone
again before executing the WorkSpec command.

Both recorded verification transcripts agree:

- `All targets up-to-date (8492 jobs).`
- Mathlib cache key
  `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
- 8,113 verified Mathlib artifacts in both canonical source and isolated worktree.

The WorkSpec command separately checks Lean `v4.31.0-rc1`, Mathlib commit
`d568c8c09630de097a046763c17b9ea99f95f950`, a regular non-symlink `.lake`, at least 8,113
Mathlib `.olean` files, and a successful isolated `ci/lean_cache.py verify`. This is good evidence
for reproducible local cache custody; it is not a claim about remote CI or a clean-room network
rebuild.

## Focused build evidence

One `lake --no-cache build` invocation requests exactly the eight module targets derived from the
sealed paths. The complete stdout contains the eight terminal target records:

- `[8529/8536]` `MarginStablePhysicalSelection`
- `[8530/8536]` `BoundedPhysicalUpdateRefinement`
- `[8531/8536]` `EnergyAccountedLearningStep`
- `[8532/8536]` `TransactionalGrowthSemantics`
- `[8533/8536]` `ApproximateProtectedRetention`
- `[8534/8536]` `NurseryGrowthCertificate`
- `[8535/8536]` `ProtectedSubspaceGrowth`
- `[8536/8536]` `PhysicalNurseryGrowthRefinement`

The transcript then states `Build completed successfully (8536 jobs).` Thus 8,536 is the total
dependency/build job count, not a claim that 8,536 Nursery modules were newly compiled. The output
also includes replayed dependency linter/deprecation warnings, chiefly from existing Kuramoto,
SelectionFlowCommutation, and QuaternionSU2 dependencies. The WorkSpec does not claim a
warning-clean tree; those warnings are nonfatal, stdout is complete, stderr is empty, and all eight
requested targets end in successful build records.

This is a focused eight-target qualification only. It is not a full `Foundation` build, generated
registry run, or CI suite.

## Twelve-declaration axiom audit

The command constructs a temporary audit module importing the capstone and issues exactly twelve
`#print axioms` commands: the eight NodeMeta-target theorem declarations plus four additional
composition/finite-horizon capstones.

The complete stdout contains twelve unique reports:

1. `coherenceIntervalCertificate_certifiedStep`
2. `observedTargetError_le_regularizedFactor_add`
3. `physicalCandidatePair_eq_ideal_of_scoreError`
4. `finiteTrace_shadowing_le`
5. `energyChange_le_accumulatedLedger`
6. `physicalCapital_mono_of_rankBridge`
7. `settleAbort_unavailable_kind`
8. `physicalNurseryCertificateGate`
9. `heterogeneousSingleStep`
10. `physicalNursery_finiteTrace_core`
11. `physicalNursery_committedFiniteTrace`
12. `exactFiniteSuppliedNovelPrefixStream_boundedLocalWrites`

`settleAbort_unavailable_kind` reports no axioms. Each of the other eleven reports only
`propext`, `Classical.choice`, and `Quot.sound`. The transcript contains no `sorryAx`; no requested
declaration is missing, duplicated, or silently substituted. The command's parser asserts the
allowlist and exact report count before emitting its final success sentinel.

## Mathematical and claim ceiling

The receipt qualifies elaboration and the stated axiom surface for these exact bytes. It does not
widen the mathematical hypotheses reviewed at source stage. In particular:

- certificate acceptance still consumes explicit selection margins, perturbation bounds,
  refinement and observation receipts, novelty, rank adapter, capital reflection, energy ledger,
  and strict-target premises;
- rejection still grants logical rollback and exact physical restoration only with an
  `ExactPhysicalRestoreReceipt`, otherwise quarantine;
- positive-ridge updates retain additive physical/observation errors and are not promoted to exact
  target recovery;
- exact finite-stream recovery still uses the exact unregularized correction with positive novelty
  margins and finite-dimensional capacity;
- the physical finite-trace headline still requires every indexed transaction outcome to be
  committed before it receives physical rank-growth credit; mixed restored or quarantined traces
  receive disposition/rollback facts only;
- energy entries remain abstract supplied accounting quantities, not thermodynamic heat, entropy,
  free energy, or Landauer work.

The Candidate grants conditional Rung-0 formal qualification only. It adds no `Foundation.lean`
import or generated registry row and therefore grants no canonical discovery or integration credit.
It proves no automatic certificate construction, gate completeness, runtime transaction
refinement, physical-device or skyrmion conformance, calibration, empirical validity,
infinite-horizon convergence, deployed continual learning, Living Mind/Nursery capability, safety
certification, or architecture-rung promotion.

## Adversarial attacks

- **SOURCE_OR_RECEIPT_SUBSTITUTION:** resisted by the exact eight source seals, sole-parent
  Candidate inventory, focused receipt digest, operational receipt self-digest, and complete output
  hashes.
- **COW_TO_SHARED_MUTABLE_CACHE:** resisted by the runner's no-fallback copy-on-write policy,
  recorded `clonefile` method, and matching pre/post verification of 8,113 artifacts.
- **TARGET_OR_JOB_COUNT_INFLATION:** resisted; exactly eight targets are requested and reported,
  while 8,536 is explicitly treated as total Lake jobs.
- **SOURCE_TOKEN_OR_SORRY_ESCAPE:** resisted by before/after exact seals, the focused token scan,
  twelve declaration reports, and absence of `sorryAx`.
- **AXIOM_REPORT_OMISSION_OR_SUBSTITUTION:** resisted by twelve unique named reports and the exact
  standard-axiom allowlist.
- **WARNINGS_TO_CLEAN_TREE_PROMOTION:** resisted; dependency warnings are disclosed and no
  warning-clean claim is granted.
- **FOCUSED_BUILD_TO_FULL_PROJECT_OR_CI:** resisted by the eight-target command and explicit claim
  ceiling.
- **COMMITTED_ONLY_RANK_ERASURE:** resisted; all-committed remains an explicit premise and mixed
  outcomes receive no rank-growth credit.
- **FORMAL_TO_PHYSICAL_OR_CAPABILITY_CREDIT:** resisted by the source premises, absent umbrella and
  registry changes, and explicit exclusions in the WorkSpec.

There are no punches. This PASS grants only the exact focused formal qualification authorized by
the WorkSpec. Integration, full-project/CI qualification, generated discovery, device refinement,
thermodynamics, empirical evidence, infinite-horizon learning, Nursery capability, safety, and
architecture credit remain separate future gates.
