# Calibrated Device Learning Bridge Formal Qualification — Decision

Date: 2026-08-20  
Work: `lmw2-068c6a0f3075562881b131610dd90b59`  
Display ID: `LMFORMAL_CALIBRATED_DEVICE_LEARNING_BRIDGE_QUALIFICATION_001`  
Disposition: **COMPLETE — focused conditional Rung-0 formal qualification only**

## Bound authority

- WorkSpec: `2ed817c5daff88a38d6d8877620bff91bec22cbaf8b88845d6c757c1228fd38b`
- Candidate: `95ecd9ab1b8326d6b81091f511c4abda406a249318d9830c87bcc6107a5be347`
- External execution receipt self-digest: `b9d21bfb7bfe72adf72deb4a04a39153e28b4fce16c64c8adbf6b78d1117be2a`
- Sole required software Review: `fb2660aced48a7322661e7e4c12862079de554c7b39c7de6a8fbac9b41e15f3f` — `PASS`, zero punches
- Review report: `20baa0341f9687af5488b1a1bd2e3cdfe0dda2d51496eabc00f6a8d656c1fcf0` / 8,440 bytes
- Completed source dependency: Work `lmw2-0d3ecaebab0781e2b9a35d4a42b3fd14`, WorkSpec `5b671be95efc036aa9af066843ae8b7c64bc8bd44f37cb227d0af1a53bcc31ff`, Decision `f4593fac73d64cbed172a65941c33b4b2a4ecc98d81dc1bc0b03f6c957159f7e`

The author, producer, software reviewer, and decision maker have distinct actor and session identities as required. The decision-maker session is packet-native under an `adjudicator` lease; the immutable Decision actor role is `decision_maker`.

## Independent closure findings

The Candidate content commit `eb9ad82b7ed6d39a0e8a58cfd0c0185cc611bc51` (tree `163ebbdb7972b5452af4b5f7382e6d1e1aea275a`) is the sole-parent child of clean authority commit `69438b21df9c56401b5fd1dac6c7a6775cb4aa7d` (tree `fba74bf710543e1e0e1477f6983a3a9d5881e0ee`). Candidate publication `5d81fbfafca7f8319539a0b67fa836980d721357` and producer closeout `695bc21076201c10e179f821c4ff5af488cf742f` continue by sole-parent commits. The source Decision's exact integration commit is ancestral to the authority.

The Candidate adds exactly one work-local path and changes nothing else: `CHECK_CALIBRATED_DEVICE_LEARNING_BRIDGE_FORMAL_EXACT.operational.json`, SHA-256 `037f48ce10ca33779f1c102cd110474a32af9e533a3542427b2b2b686ddb2ee4`, 4,281 bytes, git blob `41c5dc7a866d0003349c1e00591890fa03b9253c`. No source, umbrella import, registry, generated view, or unrelated path enters the Candidate.

The reviewed authority retains the source exactly at SHA-256 `d32fb7a41ccbb2a2a1a3d73839bcf319629867542f3ff678b94dceb85ec5b2b8`, 22,901 bytes, git blob `f58f769a14c6a0d93ecbd57a6172248b7515aa16`, matching the completed source Decision.

## Sealed execution evidence

I independently read and recomputed the runtime receipt. Its serialized file is SHA-256 `c54435ff279a4d7da2e483f041569b5c0be67a6b6eb7c8564576189a715a20d3` / 6,711 bytes; removing only its embedded self-digest and applying stable JSON recomputes exactly `b9d21bfb7bfe72adf72deb4a04a39153e28b4fce16c64c8adbf6b78d1117be2a`.

The receipt binds the exact WorkSpec, command, Candidate, environment, and clean authority. It records 153.647725 seconds, exit zero, no signal, clean Git status, untruncated streams, no lifecycle or cleanup errors, stopped producer activity, and committed handoff. Its `credit: false` bit correctly leaves qualification to this Decision.

The formalization runner records verified `clonefile` copy-on-write cache custody. Source and isolated-worktree verification agree on cache seal `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9` and 8,113 Mathlib artifacts. The command pins Lean `v4.31.0-rc1`, Mathlib `d568c8c09630de097a046763c17b9ea99f95f950`, and the exact bridge bytes. This qualifies the sealed local run only; it is neither a network-clean rebuild nor remote CI.

The complete stdout is SHA-256 `0277993657123563321483a683ebdd70860ab70664f04f85fcc364f1348cf2f0` / 33,140 bytes. It contains one terminal build marker for exactly `Foundation.Rung0_Substrate.CalibratedDeviceLearningBridge`, one `Build completed successfully (8537 jobs).` marker, all seven named axiom reports, and one narrow success sentinel. Stderr is empty at SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Replayed warnings originate in existing dependencies and do not justify warning-clean credit; 8,537 is the total Lake job count, not newly built bridge modules.

I did not rerun Lean, Lake, the cache verifier, or CI during adjudication.

## Qualified declaration surface

The sealed transcript reports exactly these seven declarations:

1. `calibratedDeviceBridge_closesCanonicalLeaves`
2. `settleAbortWithCalibration_invalid_kind`
3. `settleAbortWithCalibration_exact_kind`
4. `capitalLegal_of_calibratedIntervalMargin`
5. `DeliveredWriteCalibration.toUpdateRefinementReceipt`
6. `synchronizeCheckpointFromDevice_preserves_durable_control`
7. `DecodedRestoreReceipt.toExactPhysicalRestoreReceipt`

The invalid- and exact-settlement declarations depend only on `propext` and `Quot.sound`; the other five depend only on `propext`, `Classical.choice`, and `Quot.sound`. All are within the declared standard allowlist, and the transcript contains no `sorryAx`. The exact source token audit also reports no whole-word `sorry`, `admit`, `axiom`, or `unsafe`.

## Decision and ceiling

I grant exactly the WorkSpec claim `calibrated-device-learning-bridge-formal-qualification-only` at Rung 0 and close this Work complete. The exact bridge bytes elaborate under the pinned toolchain and sealed runner, and the seven named declarations have only the stated allowlisted axiom surface.

The qualification remains conditional. It proves that supplied fresh-calibration witnesses and independently justified write, score, residual, energy, capital, and restoration enclosures compile into the stated canonical receipts. It does not prove those enclosures true, automatically construct them, or show that they arise from one physical transaction. Invalid calibration quarantines; decoded equality reaches exact physical restoration only through explicit decoder injectivity.

This Decision grants **no** new source custody, umbrella import, registry visibility, full-project or CI qualification, warning-clean status, automatic receipt construction, calibration or measurement truth, device or skyrmion conformance, material realization, decoder identifiability, energy or thermodynamic interpretation, Landauer claim, empirical result, transaction-runtime realization, safety, continual-learning result, Living Mind or Nursery capability, universal-physics claim, or architecture-rung credit.

No further review layer is required for this focused formal WorkSpec. Umbrella/registry integration, broader build qualification, device realization, calibrated experiments, thermodynamic interpretation, safety, and capability promotion remain separate future gates.
