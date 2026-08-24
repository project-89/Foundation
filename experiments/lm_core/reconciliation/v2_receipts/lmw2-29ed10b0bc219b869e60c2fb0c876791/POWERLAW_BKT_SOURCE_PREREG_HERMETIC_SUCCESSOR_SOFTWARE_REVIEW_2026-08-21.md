# Power-law/BKT source-prereg hermetic successor software review

Verdict: **PASS**

Review target:

- Work: `lmw2-29ed10b0bc219b869e60c2fb0c876791`
- WorkSpec: `d553b0e4c19a91cc942eaaed17d887764a154e64ab9e16b456a4214e422af937`
- Candidate: `a6b9a227c896abd4cb9eca6bc8e6876cd033ac4219bac2a6f536790012cfa9e6`
- Candidate content commit/tree: `c474f0593de4f287cc46fba170dc60089ac148e3` /
  `2d21822a0e9dc0c12390ccf9f82201b0b2a9b47d`
- Candidate publication: `8426a47b7e14552907addd6f14d16c6f9206de3f`
- Producer closed tip: `3ab0a185fe55b61e6643499774c8ca0b19dc06a4`
- Required scope Decision: `65725171e13b97da65928bb4525e4700f70fcf4a14f796e157624fcf6852ada6`

## Exact topology and payload custody

The Candidate content commit is the sole-parent child of clean authority commit
`cf0631184049120eb8558efea6bb9fad27924770`, tree
`964a308c73dfef6b99361e309e2b856622ce2c66`. Candidate publication is its direct child and adds only
the immutable Candidate object. The producer-close commit is the direct child of publication and adds
only its custody handoff event. The v2 affected-closure checker passes at the closed tip with six causal
objects, clean merge state, and the sole pre-review blocker `missing_review:software`.

The content commit adds exactly the eight payloads authorized by the WorkSpec and one focused receipt:

1. `Foundation/Rung0_Substrate/PowerLawMemoryHorizon.lean` — 5,050 bytes, SHA-256
   `3bdebaeb17ef8bd354227835d10bdfffa66e021ccfc850888a86d2a045da2dcc`.
2. `Foundation/Rung0_Substrate/PersistenceQualifiedRichness.lean` — 8,919 bytes, SHA-256
   `64af6adad0e186a8e23cea2b1f7e489a9a99c0a228031a757ca995692790cb9d`.
3. `Foundation/Rung0_Substrate/FiniteTorusPowerEnvelope.lean` — 15,551 bytes, SHA-256
   `fc781b2943bb1f69a1acf82137cf4a94075d040345f6533765e87fd2242672f7`.
4. `Foundation/Rung0_Substrate/SpatialTemporalMemoryBridge.lean` — 14,370 bytes, SHA-256
   `f15bd48fd486d03645bdb21a5d2d63288a5f8e2fbf15a7def2b972695d597f23`.
5. `docs/JOINT_SPATIOTEMPORAL_BKT_REPLICATION_PREREG_2026-08-20.md` — 28,667 bytes,
   SHA-256 `4836939079e4d995c603e3362126ad8bb93ce1aca714a37aaa94e6dc10281782`.
6. `experiments/lm_core/critical_memory_bkt/joint_prereg.json` — 38,976 bytes, SHA-256
   `73fd57c016c7d5cabc1f78e9b785b6baf0851e97e9d30fe6b9e0a8eb3710a23d`.
7. `experiments/lm_core/critical_memory_bkt/joint_prereg.schema.json` — 3,479 bytes,
   SHA-256 `edd271775c73274259ea10f5b6bc08dad22a00966f24aaf9e46ec6dd53050723`.
8. `experiments/lm_core/critical_memory_bkt/check_prereg.py` — 75,864 bytes, SHA-256
   `74f910f279059636d34ca615de9716c521d82b94929eb82660fd39e53a16c8ed`.

All eight paths are mode `100644`; their byte counts, SHA-256 seals, and Git blobs match the Candidate
inventory exactly. The four Lean blobs are byte-identical to sealed NodeMeta donor commit
`8bee79321b74b7a88d967b08220792a22757684e`, tree
`5d87735b46440fcd99d3645fc62b3c921b32d58f`. The four preregistration/checker blobs are byte-identical
to sealed engineering donor commit `008dfa8cf6edf4cb241010451791c4ad19876623`, tree
`964e00bfd2a4f6676ba8c6e154c2a318b12c16f1`. None of the eight destinations existed at the Candidate
parent.

The ninth path is the focused receipt
`PROMOTE_POWERLAW_BKT_SOURCE_PREREG_HERMETIC_SUCCESSOR.operational.json`: 9,275 bytes, SHA-256
`df44d70bb572355ecf1ec69e272493fc3c375ea9782e4456f1cd2a57be7fab41`. It binds the exact WorkSpec,
command, environment, clean authority, producer custody, exit code zero, 739-byte stdout at SHA-256
`405ddb0e2d54863a9be4139f5a9bce21d8107e4045aa8658230e716ec0229a76`, and empty stderr. The
Candidate inventory reproduces all nine content seals and modes.

## Governing scope Decision

Dependency Decision `65725171e13b97da65928bb4525e4700f70fcf4a14f796e157624fcf6852ada6`
is a complete, independently adjudicated Decision for exact WorkSpec
`833babd5dbb8c26cb8099d61234104ac4d4ce219f029219ab2090aad647078ed`. Its sole credit effect is
future packet path authority for the ordered twelve-path open-seams append. It explicitly grants no
source, theorem, Lean, build, checker, experiment, BKT, QLRO, temporal-memory, sequence-learning, NPD,
richness, Nursery, capability, integration, or architecture-rung credit. The current WorkSpec binds that
exact Decision and does not widen it.

## Failed predecessor and root-cause binding

This Candidate is a genuine single-defect successor to failed Work
`lmw2-afbbb58b3015f9fc79ee9cef56beb5df`, WorkSpec
`612edeff89eeb42a57f0a5c5943531eebf3af4f6cb35e27eb5e4543cd7537bc5`. At its closed tip
`6e4d707cdb8e46e31088245af34ea5f3e857e0e9`, tree
`dacaabe1482d1e67b3598a6c8c696415785ab022`, Candidate
`9f17b01fac306b86c0b3bbe025ba0c2af0d6418f594bc0ca59478a4e118f59d2` has exact raw byte count
2,943 and SHA-256 `f05da90d45d314a33f3154edbbc5abafcce364b975f5691d304ac94b6ff78971`.

Its focused receipt is 6,647 bytes with SHA-256
`f5d10fe7760d2e12325a5c2a14d07c1c198cce6900aa17387b1a76441b625a84`; it records `passed: false`,
exit code one, empty stdout, and 911-byte stderr at SHA-256
`32893641a6431fbdb40cb82bf9ecc9075e18ae4f644b081b6012343413022602`. Its exact command invoked
`check_prereg.py` directly under Python `-I -B`. The checker first attempts a package-relative
`joint_analysis` import and then a top-level fallback. Isolated safe-path execution does not add that
script directory to `sys.path`, so the fallback cannot resolve `joint_analysis`; the WorkSpec binds the
resulting `ModuleNotFoundError` as the sole corrected defect. The failed Candidate changed only its
focused receipt, and all eight proposed payload destinations are absent at the closed tip. It receives no
source, checker, or other credit.

The successor retains `-I -B` but invokes a small `-c` bootstrap that inserts the exact sealed donor
checker directory into `sys.path` and calls `runpy.run_path(..., run_name='__main__')`. Before that call,
the command binds both clean donor commits/trees and the failed Candidate, receipt, WorkSpec, and manifest
bytes. After the call, it requires return code zero plus the exact output witnesses `PREREG SEMANTIC CHECK
PASSED`, `mutants_rejected=32/32`, and `execution_authorized=false`. Only then does it no-clobber publish
the eight sealed payloads.

## Checker boundary and preregistration ceiling

Static source inspection confirms an exact 32-entry `EXPECTED_MUTANTS` list and an exact 32-function
mutation list zipped with `strict=True`. The battery mutates execution authority, seed provenance,
nonpositive-point retention, signed ACF and gauge rules, censoring, dynamic equivalence, task-signal
clipping, semantic receipts, terminal adjudication, the prospective nested-model correction and
equivalence margins, temporal lags/block joins, shared-z fitting, and helicity initialization. Every
survivor is fatal. The main path prints the 32/32 census and `execution_authorized=false` only after
schema, file, frozen-value, whole-contract, and mutation validation.

The machine preregistration itself is `DRAFT_UNEXECUTED` with `execution_authorized: false`. Its
prospective V3 correction records zero scientific RNG initializations and no scientific outputs examined
before replacing the structurally impossible nested-model AICc gate. Its claim ceiling forbids a rigorous
BKT theorem, identification of carrier autocorrelation with semantic or protected memory, protected-rank
growth, task generalization, and any claim that NPD or effective rank caused memory.

The hermetic receipt qualifies the checker only at the exact sealed donor head, where its
`joint_analysis.py` dependency exists. The promoted eight-path bundle intentionally does not include
`joint_analysis.py`, a runner, authorization schema, implementation contract, or result validator; the
destination checker is therefore not yet a standalone integrated executable. That is inside this
WorkSpec's explicit source/prereg custody ceiling, not hidden execution authority. A later governed
implementation-source lane must bind those additional files before any execution proposal.

Likewise, the four Lean files are source bytes only. This Candidate changes no `Foundation.lean` import
or registry and this review grants no parsing, compilation, elaboration, kernel, no-sorry, axiom, theorem,
or rung credit.

This review did not rerun the checker, Python calibration, Lean, Lake, CI, a runner, analysis, validator,
seed, simulation, or experiment. It audited immutable Git topology, exact bytes/hashes, WorkSpec and
Decision closure, receipt fields, and source-declared gates only.

## Adversarial attacks

- **FAILED_PREDECESSOR_LAUNDERING:** resisted by the exact `9f17b01f` Candidate, `f5d10fe7` failed
  receipt, failed closed tip, and eight-path absence witness.
- **ROOT_CAUSE_SUBSTITUTION:** resisted by the predecessor's direct `-I -B` argv, checker import fallback,
  bound 911-byte stderr digest, and the successor's minimal explicit-path/runpy correction.
- **PAYLOAD_SUBSTITUTION_OR_EXTRA_PATH:** resisted by the sole-parent nine-path inventory, eight exact
  donor blobs, and one focused receipt.
- **MUTANT_OR_AUTHORITY_DRIFT:** resisted by the exact 32-entry/function census, strict zip, receipt output
  assertions, and repeated `execution_authorized: false` contract.
- **SCOPE_DECISION_WIDENING:** resisted by the exact complete scope Decision and its path-authority-only,
  zero-source-credit effect.
- **DONOR_CHECKER_AS_INTEGRATED_CAPABILITY:** resisted by explicitly recording the absent promoted
  `joint_analysis.py` dependency and withholding standalone checker, analysis, runner, and execution credit.
- **SOURCE_AS_FORMAL_OR_SCIENTIFIC_RESULT:** resisted by absent Lean imports/builds, unexecuted prereg status,
  absent scientific artifacts, and the WorkSpec's Rung-0 custody-only ceiling.
- **PARTIAL_PUBLICATION_OR_ROLLBACK_DRIFT:** resisted by no-clobber temporary files, exact-seal deletion
  guards, and the predecessor's committed zero-payload failure witness.

There are no punches. This PASS grants only exact custody of the eight Lane B source/preregistration
payloads and receipt-backed static/synthetic checker qualification at the sealed donor head. It grants no
Lean compilation or theorem credit, standalone checker integration, runner, analysis, validator,
execution authorization, frozen-seed use, empirical BKT or QLRO result, temporal or semantic memory,
persistence, learning, NPD, substrate richness, task-readability, Nursery or Living Mind capability,
integration, or architecture-rung credit.
