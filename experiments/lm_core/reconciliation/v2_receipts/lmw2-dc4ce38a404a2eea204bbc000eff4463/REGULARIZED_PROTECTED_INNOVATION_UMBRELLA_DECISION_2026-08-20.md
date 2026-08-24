# Regularized Protected Innovation umbrella Decision

Disposition: **COMPLETE**, within the registered Rung-0 integration ceiling.

## Frozen lineage

- WorkSpec: `64d40c1e71e6ea46e56fd7afff64da4d7080bd8fa7a91c1f1cb2978beb31d6ee`
- Candidate: `3d19c271748c459de56b22264fe313e9c640f30d2149bfe2739c3fb403bea39d`
- Software Review: `c10cb943f4f779805b15268fd5cf9387f7741a21cf45f5ffbf73e97f52a77224` (`PASS`, no punches)
- Candidate integration commit/tree: `1673c767940f608cd84ad6e7d896afffc4251e83` / `7e0115ee9a207aab03ccefbd38ee9986092bfce7`
- Focused command receipt: `ec5e8d176661587d41e041b02843880d9fde02722d744ca4c9e6a4f86c3a37c6` (3,874 bytes, exit 0, empty stderr)

## Independent findings

1. The umbrella WorkSpec depends exactly on completed focused formal Decision `6322a779dac5c80850e72cd97de8ab8dfcd499427b88392d7651ea8d6d280e91`. Its WorkSpec in turn depends on completed source-custody Decision `562f9a6e076a457dc1d9b046da160488917db0692edb5dfed3f97ac12d681214`.
2. Both dependency Decisions bind `Foundation/Rung0_Substrate/RegularizedProtectedInnovation.lean` at SHA-256 `34033982cb71277edf416f6fa97b104513893389b829b14d9867443f9c707636` and 9,176 bytes. A static source scan finds no `sorry`, `admit`, or `axiom` token.
3. The Candidate changes exactly three paths: `Foundation.lean`, the pinned operational receipt, and `generated/registry.yaml`.
4. `Foundation.lean` adds exactly one import, after `SequentialAddressedLearning` and before `NurseryTransactionLifecycle`.
5. The registry changes from 377 to 380 nodes. Its only new declarations are:
   - `Foundation.Rung0.regularizedProtectedInnovationUpdate_preserves_readout`
   - `Foundation.Rung0.abs_regularizedProtectedInnovationGain_le`
   - `Foundation.Rung0.addressedTargetError_after_regularizedProtectedInnovation`
   Each is recorded exactly once as `rung: 0`, `kind: proven`, `sorry: false`; no existing node row is changed.
6. The immutable receipt records one successful `lake --no-cache build Foundation` and one successful `lake env lean --run Tools/GenViews.lean`, with stdout SHA-256 `53b4d92e7af3959074c79692e1b358ca7dac133534c54746d4fb27d6896b21ba` and empty stderr. This adjudication did not rerun Lean or CI.
7. The distinct software Review resisted all registered attacks and matches the frozen Candidate exactly.

## Granted claim and hard ceiling

Grant umbrella import and theorem-graph visibility for the three exact Rung-0 declarations above at the pinned source and receipt identities.

Do not infer empirical cue discovery, causal identification, convergence on noisy or changing data, exact unregularized one-step correction, replay, consolidation, runtime refinement, empirical retention, Nursery capability, or architecture-rung credit. Those remain separate obligations.

The reviewed lineage was merged with the then-current canonical R28 registration tip before this Decision was prepared; no R28 artifact was overwritten or weakened.
