# EP V4 JCS u63 receipt repair — Decision

Disposition: **COMPLETE**, limited to credit-false source custody.

- Work: `lmw2-0f698cbb57f89c589515943b0a29998e`
- WorkSpec: `4daf84db5b05a7aaaae87e8ddcc1cf70bd775a6172a97e2dd824eb55c7ac34cd`
- Candidate: `07536b2102a91112d31a7da5f0b44ae72c1c186f0426438b8d7ee65887834eae`
- Software Review: `8f213781af08d469e120b4d90bf2faf30bc8f8cd5986d368825076d4c83c53f0` (PASS, no punches)
- Candidate integration commit/tree: `82631ecdb8bbb9d14a56eb3f5e2448cb2fefe019` / `8d1c2816fe4d843153929aa30c356a6ba754e31c`

## Ruling

The sealed Candidate and independent Review establish the narrow P0 repair. The original frozen `u63` remains an integer in `[0, 2**63)` and remains the unchanged input to PCG64. Only the receipt-digest preimage replaces that integer with its canonical nonnegative base-10 string, avoiding JCS binary64 precision loss without changing the RNG draw, seed manifest, distribution, state transition, or result values. Producer and validator use the same closed helper. Float, string, Boolean, negative, and out-of-range inputs are refused.

The Candidate changes exactly `model.py`, `validate_results.py`, and `tests/test_v4_runner.py`, adds its focused receipt, and preserves the exact ten-file spent `_003` scar. The source postimages equal donor `09533a02b690d02eb7643049fb21a552499a6523`. Sealed producer evidence records 1/1 focused, 20/20 bounded, and 36/36 hostile PASS. The adjudicator did not rerun tests, RNG, launcher, envelope generation, science, or publication.

The `_003` scar remains credit-false and exact: one lease was consumed and one 32-byte seed blob was materialized before the JCS rejection; the chunk index is empty and there is no chunk receipt, complete corpus, publisher journal, evidence commit, or RunReceipt. It is failure evidence, not scientific evidence.

## Exact grant

Grant only source custody for the receipt-preimage repair and the preserved failure scar. The retained write boundary is exactly the focused receipt root plus the loader-minimum `README.md`, `common.py`, `execution_authorization.schema.json`, the changed `model.py`, the unchanged governed test boundary, and changed `validate_results.py`. `runner.py` is excluded.

This Decision grants no nonce, engineering envelope, lease, retry of `_003`, scientific execution, seed use, corpus, publisher invocation, result, empirical claim, EP finding, architecture, device, Nursery, Living Mind capability, or scientific credit. A later scientific attempt requires a fresh governed nonce and envelope, fresh preregistered Work, its required independent Reviews, and a distinct one-shot executor.

Under the declared stopping rule, no P0 or claim-invalidating defect remains in this source repair. Any lesser P1/P2 refinement is backlog.
