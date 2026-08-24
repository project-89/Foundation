# Open-seams eight-module umbrella integration Decision

Date: 2026-08-21

Decision-maker: `fresh-lm-core-evidence-adjudicator`

Work: `lmw2-d8550ceca9a0bd6e2f976e098199baf1`

WorkSpec: `a9fa364661bba5ef77abc1e163345c8705784c4512b9e7ddb80c5958161af8fd`

Candidate: `51333c594ac888a3520d21f7f2505c249bb57c2e88f006d9cedd6ff51990bca8`

Review: `5ca014a3930d30129be3820b22814a4e01ce4f61ad078272ff769430d84cf1af` (`PASS`, no punches)

Reviewed closed tip/tree: `3c573008c6520ef67d606961aa29c173616cac86` / `c47e92f7d5bd9d5645339f36b092e12931392755`

## Disposition

`complete`

The sealed custody chain is clean and the one bounded integration claim is granted. This Decision grants only the exact eight `Foundation.lean` imports, their verified full-target compatibility in the retained Candidate evidence, and the mechanically generated `generated/registry.yaml` visibility of the eight already-qualified Rung-0 capstones. It does not promote or strengthen the mathematical content of any imported source.

## Evidence audited

This adjudication inspected sealed records only. It did not rerun Lean, Lake, cache verification, `Tools/GenViews.lean`, CI, or any scientific command.

- The WorkSpec has generation 0 and a single claim ceiling, `open-seams-eight-module-umbrella-integration-visibility-only`, at Rung 0.
- Candidate `51333c594ac888a3520d21f7f2505c249bb57c2e88f006d9cedd6ff51990bca8` binds content commit/tree `5f7705423f2e45de3f026993badfbe5def6a121f` / `bc3157293184bc77a2f7966ab93e06e71b2e5fa0`, exact clean-main authority `9aec49c216d7e17cc26ba1ea485bcc6d25bfc0be` / `d669d0aee67e94a5da09e89e9e8689e0aface7d8`, and exactly three scientific-tree outputs: `Foundation.lean`, `generated/registry.yaml`, and the focused receipt.
- The retained run is unique and `PASS`: `20260821T132133Z-8199baf1-integrate-open-seams-eig-ce4d7c6c`, exit 0, with operational self-digest `61d864ad241241570c2614409197f0455a6a6bd5f2de26df9bd91397a1088481`.
- Focused receipt SHA-256/bytes are `3e9959dbe3e663a4e8fcc20ce18b2280681d6c064d1733fe96ab9cc522084360` / 7,625. Its stdout SHA-256/bytes are `db3e9f390cc8c78db77da1ea2877329c1dc9194bf2603061efb9773b5a459480` / 46,329; stderr is empty.
- `Foundation.lean` moves from SHA-256/bytes `8afdd08d3c8d68daf176659922a0e16d593cc571bde797e3612eba0cda870e03` / 5,526 to `0ac266109b983f72f31c47023153bce5a34efa288112953252bedf4b8b9422f9` / 6,039 by inserting exactly these imports, in dependency-respecting order, after `CalibratedDeviceLearningBridge` and before `Critical`:
  1. `ReciprocalTwoSlotSuccessorRepresentation`
  2. `CenteredEPRefinesTwoSlotProtectedUpdate`
  3. `PowerLawMemoryHorizon`
  4. `PersistenceQualifiedRichness`
  5. `FiniteTorusPowerEnvelope`
  6. `SpatialTemporalMemoryBridge`
  7. `LangevinEstimatorRefinement`
  8. `ThermalEpochCapitalLegality`
- The eight source files remain byte-identical to their qualified seals, respectively: `30622314b4b75f6c2ac54594a70c05d5f5bbc10bcecefac640e05b58f121b216` / 15,357; `d3f6ad0764bf9936b6f28749a3774836ca5756bd6f19c917320f763aaa239edc` / 30,591; `3bdebaeb17ef8bd354227835d10bdfffa66e021ccfc850888a86d2a045da2dcc` / 5,050; `64af6adad0e186a8e23cea2b1f7e489a9a99c0a228031a757ca995692790cb9d` / 8,919; `fc781b2943bb1f69a1acf82137cf4a94075d040345f6533765e87fd2242672f7` / 15,551; `f15bd48fd486d03645bdb21a5d2d63288a5f8e2fbf15a7def2b972695d597f23` / 14,370; `1a1ad1245755533c05c3a305864892ee7c1237b1252cc7b8d4a3797144a098aa` / 19,244; and `1742080ea81d6d7fca5591ba261544ff3da6264c5a31164615b266f9c00c3cd4` / 24,863.
- `Tools/GenViews.lean` is unchanged at SHA-256/bytes `eea5a5aaa67f991c452768289b5097940e045058d1461dfefd7053dfdf9104ad` / 7,341.
- `generated/registry.yaml` moves from SHA-256/bytes/nodes `8dc745ba4543c997cd3bcc0997edf9cdf222b96d975ff2d7de611920f8bc2d25` / 165,612 / 412 to `df4a0d119d783a2ceb70c9a194cbd50e06a70731a63ee50235200bce4b8f3622` / 168,992 / 420. All 412 prior declaration blocks are byte-identical. The only additions are the eight already-qualified unique Rung-0, proven, sorry-free NodeMeta capstones named by the WorkSpec.
- Review `5ca014a3930d30129be3820b22814a4e01ce4f61ad078272ff769430d84cf1af` binds report SHA-256/bytes `6b36a3237c84257c4cb5cb88012687dd5d03e86fae7a47af1de917bad7ec6722` / 11,904, returns `PASS`, and has no punches.
- The governance object check at the reviewed tip returns `PASS`, stage `decision_pending`, no blockers, clean merge state, and projection SHA-256 `7a9a7641dc5b863f5f3ca4baf89415ff769363436970df76d56250f1b8170c92`.

## Dependency custody retained

This Decision preserves, does not replace, all six upstream bounded Decisions:

- `e57eeb3b78421c128afdb2af09af1263bf3b6a1ea4021248836b10e66ab246e6` for Work `lmw2-617020f92a2c612eb76655207573552e`;
- `9c1ae0c66962d5f5ac21598b195d2b16b09b6ee648fc319ef341f9282c9739c7` for Work `lmw2-29ed10b0bc219b869e60c2fb0c876791`;
- `c9dada08929dacb4e12ce4bfad2eb9faaeafd071cf59200d1ac8822298051b88` for Work `lmw2-df36945d21d8535a2a9eae7f715d1313`;
- `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de` for Work `lmw2-c53d99e0e8e3e94ed47cc920ea3461c1`;
- `1d2ee91adf9afedc51d6664e7d3bd50223879c18f66c3cd3b787010f937652a6` for Work `lmw2-05195ba3aa413bfcb732129437b3d948`;
- `56301add91fe0f9ffa60e132010e7e681b2a09efa6cc44fb2bb5dca27bf62307` for Work `lmw2-49942a79bb3ac10f178156665ea11cc8`.

Each remains `complete`, with one bounded grant and empty correction and supersession edges. The present Decision adds no correction or supersession edge.

## Credit ceiling

The granted credit is integration and visibility only. There is no new theorem, proof, source-custody, BKT, QLRO, critical-point, task-memory, finite-capacity, NPD-causation, persistence-causes-learning, stochastic-physics, mixing, basin-to-global, Kramers, thermodynamic, device, metrology, empirical, experiment, Physical Nursery, Living Mind, safety, capability, or architecture-rung credit. No conditional premise in an upstream theorem is discharged merely because its module is now reachable from the umbrella import graph.
