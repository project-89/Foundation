# AddressedBank legacy-adoption software review

Verdict: **PASS**

This is one bounded, independent software review of Candidate
`538b39a839739a32f52d9e7343b5efd85dcab4cbb7fdfc79b96c619d9324355e` for
WorkSpec `c806e54f0852a676c0b65dd791e3bdcb9af64ae0265faa556edc0015a4203fd4`.
The review did not rerun Lean, CI, cache verification, or any experiment.

## Mechanical findings

- `foundationctl lm-work-object-check` on the frozen candidate branch reports a valid
  `candidate_submitted` projection whose only blocker is the required software review.
- The Candidate is bound to sole-parent source commit
  `95defd101536004f137b488b516735729d9f618f`, tree
  `0f46a468f40ecdafcd9879a3197225d753e36568`, and clean authority parent
  `08b881de13b2a79557b566c147f403840545af70`, tree
  `7a213f5cfc57cb6f7ed08b322b1c89483cce0e93`.
- Its complete changed-path inventory contains only the focused receipt
  `experiments/lm_core/reconciliation/v2_receipts/lmw2-addb553be84a2effec424419928ced40/CHECK_ADDRESSED_BANK_EXACT.operational.json`,
  SHA-256 `da9d67a68a164e506907544e243cef8507717aca2913c36c577d6d8c78c37da2`,
  2,947 bytes. The legacy theorem source was not rewritten or claimed as new authorship.
- The receipt binds the exact registered argv
  `lake env lean Foundation/Rung0_Substrate/AddressedBank.lean`, cwd `.`, environment
  `b363bf7b1918d330aa0440211a618d3e570ada118566b6523b0514f968b1ed6f`, exit 0,
  empty stdout, and empty stderr. Receipt producer custody matches the Candidate producer.
- `Foundation/Rung0_Substrate/AddressedBank.lean` remains blob
  `877fbd55562c5a787e3127b4fa8c198824cf0d38`, SHA-256
  `4439450a3044a3bcd306bf6cc41f9f8abdc6de42a115177f1624b6fdb4510361`,
  4,094 bytes at the bound authority tree. It states and proves only
  `cue_conditioned_linear_addressing` and
  `orthonormal_address_capacity_le_finrank` under their explicit hypotheses.
- The authority-bound `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` are in
  WorkSpec read scope. The registered toolchain command therefore verifies these existing
  declarations at that authority; it does not provide learned-write, dynamics, noise,
  robustness, retention, nonlinear capacity, runtime integration, or empirical evidence.

## Hostile attacks

1. **Source-substitution attack — resisted.** Candidate Git seal, clean parent, source blob,
   receipt path, and receipt bytes agree with the frozen authority and inventory.
2. **Command/environment substitution — resisted.** Receipt argv and environment digests
   exactly match the WorkSpec and the exit/pass fields agree.
3. **Authorship inflation — resisted.** Candidate inventory adds only the receipt; the report
   explicitly treats the proof as legacy source undergoing v2 adoption.
4. **Scope inflation — resisted.** The claim ceiling remains rung 0 and excludes learned writes,
   noisy retrieval, retention, runtime integration, and any empirical mechanism claim.

There are no punches. PASS authorizes only the next Decision gate for this exact Candidate and
the narrow legacy-source/toolchain verification claim.
