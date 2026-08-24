# R28 Lean source-scope Decision

Disposition: **COMPLETE**, within the registered packet-scope ceiling.

## Frozen lineage

- WorkSpec: `660b1ef54eac97922f4e0f61c92916036011e85c2df3b25f204dae93093c7d84`
- Candidate: `0d199ec6d9efe7e7326007bf7ab6fa5c6dd566f8d4aacd1fa488224c12128b7d`
- Software Review: `c679b0395fd91a9822e9165459a39f894bfad3175381dedce678040085c7a8c0` (`PASS`, no punches)
- Candidate commit/tree: `3204991ebfea9d0d53ace1d19773de22d677d909` / `013507ddab2baa50b84f0de08bf7d5933e6c45fc`
- Focused receipt: `42dd6ccaeb3eef3f7e7cc74881a794002d3beff53729a665f9a99c81eb17081a` (2,709 bytes, exit 0, empty stderr)

## Independent findings

1. The Candidate is rooted at the clean canonical authority `aeac81d9af8df9c1cce6cb3a41f77f287ffa4186` / `cd9e35f51a342d46fbe0ac13715f18429bab7a5e` and changes exactly the packet plus its focused operational receipt.
2. Relative to the exact 7,120-byte packet preimage SHA-256 `bd6093fb4b609d989c584050afa488ef3c112503ecde3e4f9b3b1a7a113c6bf3`, the only packet mutation is one tail append to `write_scope`, in this exact order:
   - `Foundation/Rung0_Substrate/TopOneMarginStability.lean`
   - `Foundation/Rung0_Substrate/TransitiveTriadResidualAlgebra.lean`
   - `Foundation/Rung0_Substrate/AttentionResidualJacobianBridge.lean`
   - `Foundation/Rung0_Substrate/SelectionFlowCommutation.lean`
   - `Foundation/Rung0_Substrate/CandidateIndependentBypassObstruction.lean`
   Each path occurs exactly once; all other packet fields are unchanged.
3. External R28 commit `b56dae71e74a8ba38e726401cef985210facdda4` and findings/protocol/results hashes `d40468cf07128a1e654d8a18054d634f16b5b69127fb9b6b6be513a80da2b2f9`, `5e5391d84424b943786b485e69a9738dcba2d4865def1454967b28ba5c3f5743`, and `43d9fbf08d120ca4b8fa6f93e5ab18f75677a5e6a1bb428f24ad72c5c4c8668e` are bound only as evidence/input identities.
4. The focused receipt binds the exact command and environment, reports success, has stdout SHA-256 `4ebcc7bd088a7d22ccd4673daf67659a0f86513c81e7b7023b151535e7503e8c`, and records zero stderr bytes.
5. The distinct software Review resisted packet-collateral, count/order/duplication, receipt-substitution, and threshold-promotion attacks and matches the frozen Candidate exactly.

## Granted claim and hard ceiling

Grant packet write authorization for exactly the five ordered Rung-0 source paths above.

This Decision grants no theorem, source, build, empirical, selection-threshold, replacement-law, R27 rescue, R28 authorizer, integration, capability, or architecture-rung credit. No threshold may be selected from either R27 or R28 outcomes. Any source implementation, Lean qualification, or empirical promotion requires its own registered lineage.
