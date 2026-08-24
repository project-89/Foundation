# R28 Lean source-scope software review

Verdict: **PASS**, bounded to the packet-scope amendment. This grants no Lean source, theorem, build, empirical, threshold-selection, replacement-law, R27-rescue, integration, capability, or architecture-rung credit.

## Evidence audited

- WorkSpec: `660b1ef54eac97922f4e0f61c92916036011e85c2df3b25f204dae93093c7d84`.
- Candidate: `0d199ec6d9efe7e7326007bf7ab6fa5c6dd566f8d4aacd1fa488224c12128b7d`.
- Candidate commit/tree: `3204991ebfea9d0d53ace1d19773de22d677d909` / `013507ddab2baa50b84f0de08bf7d5933e6c45fc`.
- Clean parent: `aeac81d9af8df9c1cce6cb3a41f77f287ffa4186`, exactly matching the Candidate's sole parent and clean-main seal; parent tree `cd9e35f51a342d46fbe0ac13715f18429bab7a5e`.
- Candidate publication commit: `ad14ecfb3b87d90b0da33180aa9394d1026d7894`; the Candidate object digest recomputes exactly.
- External operational receipt: `24670abadfa3c13ce335fbcd969ed85c39c2dbe6c88619f4ddd34c07357ba4a8`, 47.083458 seconds, exit 0, empty stderr, with exact WorkSpec argv and environment digest and a clean two-path candidate inventory.
- Focused in-repository receipt: 2709 bytes, SHA-256 `42dd6ccaeb3eef3f7e7cc74881a794002d3beff53729a665f9a99c81eb17081a`; stdout is the exact 89-byte success marker and stderr is empty.
- Exact packet preimage: 7120 bytes, SHA-256 `bd6093fb4b609d989c584050afa488ef3c112503ecde3e4f9b3b1a7a113c6bf3`.
- Resulting packet: 7463 bytes, SHA-256 `2df43e1b5d2b23b086a922b25193dcd5a6aceb22a59fe1bc3fcd0e0d4ed68251`.

## Adversarial findings

1. **Exact preimage and deterministic mutation.** The candidate starts from the WorkSpec's byte-exact packet preimage. Every top-level packet field other than `write_scope` is unchanged.
2. **Exactly five ordered appends.** The old 56-element `write_scope` remains a byte-order-equivalent prefix. The only suffix, in order, is `TopOneMarginStability.lean`, `TransitiveTriadResidualAlgebra.lean`, `AttentionResidualJacobianBridge.lean`, `SelectionFlowCommutation.lean`, and `CandidateIndependentBypassObstruction.lean`. Each occurs once in the result and zero times in the preimage.
3. **No source smuggling or collateral packet edit.** The candidate commit changes exactly the packet plus its work-local operational receipt. No Lean source or unrelated path enters the inventory.
4. **Receipt custody is exact.** The Candidate's command, environment, receipt path/digest, exit status, stdout digest, and empty-stderr digest match the focused receipt. The external execution receipt's self-digest recomputes exactly and binds the same Candidate seal.
5. **Evidence is not a theorem.** External R28 commit `b56dae71e74a8ba38e726401cef985210facdda4` and findings/protocol/results hashes `d40468cf07128a1e654d8a18054d634f16b5b69127fb9b6b6be513a80da2b2f9`, `5e5391d84424b943786b485e69a9738dcba2d4865def1454967b28ba5c3f5743`, and `43d9fbf08d120ca4b8fa6f93e5ab18f75677a5e6a1bb428f24ad72c5c4c8668e` remain evidence/input only. The WorkSpec explicitly forbids selecting a threshold from either R27 or R28 outcomes; this candidate neither contains nor claims one.
6. **No hidden rerun.** This review did not run Lean or CI and did not mutate source. Formal source production, build evidence, theorem review, and integration remain separate gates.

The five-path authorization amendment is fit for distinct adjudication exactly as frozen.
