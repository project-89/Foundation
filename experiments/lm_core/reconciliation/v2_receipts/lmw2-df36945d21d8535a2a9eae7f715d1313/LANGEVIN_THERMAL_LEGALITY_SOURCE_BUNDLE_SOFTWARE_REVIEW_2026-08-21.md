# Langevin and thermal-legality source bundle software review

Verdict: **PASS**

There are no punches. This is a bounded source-custody review, not a Lean or physics
qualification.

Review target:

- Work: `lmw2-df36945d21d8535a2a9eae7f715d1313`
- WorkSpec: `911d2302c88de82627831880f1af9479e21a7e9095da4887f5af9c785a7e8f62`
- Candidate: `1c8b38531b1928b8eb59aa62f5f8d50c544291adf8b90cb52cd496d46f05a52a`
- Candidate content commit/tree: `2b80dc977e89ca064884e8ce7db1ece277abcd96` /
  `6ad9357d9b307da5df15e20833bf4004757a9234`
- Producer closed tip: `b883bb16219ec476770a7d3fa53f53c4020132d6`
- Required scope Decision:
  `65725171e13b97da65928bb4525e4700f70fcf4a14f796e157624fcf6852ada6`

## Custody, ancestry, and exact bytes

The Candidate content commit is the sole-parent child of clean authority commit
`02c6cd5457a23e01d7fd594baf58522863b09b20`, tree
`e8f1beafb8bfd4a87bdbea1bb9fc3ecaa7c3ad07`. Its exact delta adds only:

1. `Foundation/Rung0_Substrate/LangevinEstimatorRefinement.lean`
2. `Foundation/Rung0_Substrate/ThermalEpochCapitalLegality.lean`
3. `experiments/lm_core/reconciliation/v2_receipts/lmw2-df36945d21d8535a2a9eae7f715d1313/PROMOTE_LANGEVIN_THERMAL_LEGALITY_SOURCE_BUNDLE_EXACT.operational.json`

Both Lean destinations were absent at the Candidate parent. They are byte-identical to the
WorkSpec-sealed sources at clean staging commit
`8bee79321b74b7a88d967b08220792a22757684e`, tree
`5d87735b46440fcd99d3645fc62b3c921b32d58f`:

- `LangevinEstimatorRefinement.lean`: 19,244 bytes, 382 lines, Git blob
  `ceea870de6057c7e95d7aeaae6da3b70a5890de5`, SHA-256
  `1a1ad1245755533c05c3a305864892ee7c1237b1252cc7b8d4a3797144a098aa`.
- `ThermalEpochCapitalLegality.lean`: 24,863 bytes, 482 lines, Git blob
  `7d5a97ddfd75af11dd4f3203e4f2d8ff948b3fbb`, SHA-256
  `1742080ea81d6d7fca5591ba261544ff3da6264c5a31164615b266f9c00c3cd4`.

The operational receipt is 3,481 bytes with SHA-256
`9da83c650bd0269f468e56d7df838109f929b68f1bfe448a2f9178128c419612`.
It binds the exact two-source command, authority commit/tree, registered environment digest
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
successful exit, 159-byte stdout with SHA-256
`19febd74bc0668995ef46fac612e41781c7246b4aff9d7f9339a922baeca7d52`,
and empty stderr. Its stable argv digest recomputes to
`68ff41d17332ae624b9720ae310bfa9a0194b07e407986978941eb8661f51f0e`.

The Candidate object digest recomputes exactly. The publication commit
`d64dfa0a26c84f6d4e8d83e90499755364bf6de9` adds only that Candidate object, and the
producer-close commit adds only its immutable handoff event. The focused object checker passes at
`candidate_submitted`; the sole blocker before this record is `missing_review:software`, and its
dependency binding is exact.

## Deliberate dependency boundary

`ThermalEpochCapitalLegality.lean` imports
`Foundation.Rung0_Substrate.PersistenceQualifiedRichness`, which is present in the sealed staging
commit but is not present at the Candidate parent or producer tip. Therefore this two-source
Candidate is not a standalone compilation unit and earns no parse, elaboration, build, kernel,
axiom, NodeMeta, or theorem-graph credit. That is not hidden: the WorkSpec grants exact source
custody only and expressly excludes every such formal promotion. The separate dependency-source
and formal-qualification lanes must land and pass before any theorem claim can be made.

Exact source inspection finds no `sorry`, `admit`, `axiom`, `unsafe`, `sorryAx`,
`Lean.ofReduceBool`, `run_tac`, `native_decide`, `implemented_by`, `set_option`, `#eval`, or
`#print` escape surface. No Lean, Lake, GenViews, or CI command was run in this review; source
inspection cannot substitute for those later gates.

## Mathematical and fail-closed boundary audit

`LangevinEstimatorRefinement` keeps the estimator target in the type. Finite Gibbs, global
Langevin, and basin-conditioned targets are distinct constructors. The staged receipt exposes
six nonnegative allowances—burn-in, sampling, discretization, nudge, settling, and device
error—and the accepted tolerance constructor carries the complete receipt and its total-budget
proof. The rejected constructor carries no certified estimate.

The finite-Gibbs path refines the already imported finite-temperature EP identity only within the
stated error budget. A global-Langevin target requires an explicit global-to-finite-Gibbs
comparison receipt; a basin target requires both basin-to-global and global-to-finite-Gibbs
receipts. No mixing, invariant-measure, basin-to-global, continuum-to-finite, or finite-time
settling theorem is manufactured.

The escape section also keeps the physics debt visible. A constant-hazard survival law is a
supplied receipt. The Arrhenius/Kramers barrier-to-rate inequality is another supplied receipt.
`CycleBarrier` contributes only the geometric path barrier. Their composition therefore proves a
conditional finite-horizon bound and cannot silently turn a geometric barrier into a rate law.

`ThermalEpochCapitalLegality` has two honest routes. A continuously credited flow must supply the
pointwise product-compensation inequality. An uncertified hot branch carries calibration,
accounting, and entropy-sign facts but deliberately has no capital-legality, protected-memory, or
learning-credit field. Cold reconsolidation must separately supply estimator tolerance, fixed
channel energy/work bounds, entropy sign, protected retention, endpoint compensation,
conservative calibrated capital intervals, and a constant-hazard escape budget.

Acceptance and rejection are different indexed constructors, and downstream credit requires
equality-bound accepted evidence. The accepted transaction installs only the supplied decoder's
cold endpoint. Rejection always restores the entire durable logical checkpoint exactly. A physical
state is labeled restored only when `ExactPhysicalRestoreReceipt` supplies equality with the
pre-hot state; without that equality the physical observation is quarantined. Thus logical
rollback cannot be used to counterfeit physical restoration.

The hostile controls preserve the key capital distinction: raw richness growth does not authorize
a capital drop, while PAS may fall only when the explicit finite product-compensation receipt pays
the debt. `ValidCalibration` certifies its frozen admission interval and sentinel drift, not sensor
truth. `ThermalLearnedStateAdapter` supplies its decoder and reflection equations; it does not infer
injectivity or device conformance. A basin-scoped estimator can support only its typed target unless
the separate comparison bridges are supplied.

Both files contain one narrow Rung-0 `NodeMeta`, but neither is imported by `Foundation.lean` in
this Candidate and no registry output changes. The metadata titles preserve the conditional
ceilings; their mere presence in source grants nothing.

## Adversarial attacks

- **SOURCE_OR_RECEIPT_SUBSTITUTION:** resisted by exact source commit/tree, byte counts, Git blobs,
  SHA-256 seals, Candidate inventory, clean ancestry, and receipt binding.
- **TARGET_SCOPE_ERASURE:** resisted; basin-conditioned, global-Langevin, and finite-Gibbs targets
  remain typed and the two comparison bridges remain explicit.
- **MIXING_OR_KRAMERS_SMUGGLE:** resisted; mixing and basin/global equivalence are absent, while the
  constant-hazard and barrier-to-rate laws are external receipt fields.
- **HOT_BRANCH_TO_LEARNING_PROMOTION:** resisted; speculative hot evidence has no capital or learning
  field, and accepted credit is equality-bound to the cold constructor.
- **LOGICAL_ABORT_TO_PHYSICAL_RESTORE:** resisted; exact logical rollback is unconditional, but
  physical release requires equality evidence and otherwise yields quarantine.
- **PAS_OR_RAW_RICHNESS_PROMOTION:** resisted by exact product compensation and the explicit hostile
  capital-drop theorem.
- **CALIBRATION_OR_ADAPTER_TO_DEVICE_TRUTH:** resisted; both remain supplied bridge data with their
  truth/conformance obligations open.
- **ABSENT_IMPORT_TO_FORMAL_CREDIT:** resisted by the custody-only claim ceiling and the explicit
  dependency scar above.

This PASS grants only custody of the two exact source artifacts and their operational receipt.
It grants no Lean, stochastic-physics, thermodynamic, energy-metrology, mixing, basin-escape,
Kramers, device, CertifiedCoherenceEpoch, Physical Nursery, empirical, capability, integration, or
architecture-rung credit.
