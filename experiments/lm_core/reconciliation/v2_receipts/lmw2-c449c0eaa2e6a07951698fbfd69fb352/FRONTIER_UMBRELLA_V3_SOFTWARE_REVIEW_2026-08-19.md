# Frontier umbrella V3 — independent software review

Verdict: **PASS**

Target Candidate: `0b631fc464e0a9cfb5b207a9856ccc97f8b821f25078b8f09d524605234f979a`

WorkSpec: `b6dc29582121ad8636415d68373f7f5de7090e43557eebef0b3767b28301a48f`

Operational receipt: `ec98d313a08c2c9ca533c654b130861dacdb572a9d4d57b22680b1eb93a952ee`

## Authority and custody

- The operational receipt binds authority commit `ff2ba4c871ae4ef334d4eabfdeaccde95d467c52` and tree `fd4f86fbc5aa51049f0a0f801d47e83c8ebb2c3d`, exactly matching the Candidate's clean-main seal and parent.
- Candidate commit/tree are `fd8c54ad48b4ae711b7f58160b4a3d15a59e33e8` / `952cc9a92e8087160c53bcc173008ee38bbafc9c`.
- The producer (`codex-retention-builder-v1-4`, session `20260819T225254Z-codex-retention-builder-v1-4-87ebbe85`) is distinct from this reviewer.
- Work-object validation passes. The projection is `candidate_submitted`; its sole blocker is `missing_review:software`.

## Failed predecessors remain uncredited

- Candidate `09f0295d953ba04a5c78ec18b84c4b5f6ef7b02f0423b03f5cef6e9b9a82092f` binds execution receipt `144fa776a3d0f97db75441830692cbda870bb955998d1d9cc1c01c50f9805417`: outcome `failed`, exit `1`, `credit=false`.
- Candidate `6bccc9564a106c2646508111d86e39aaf9c8cba15c98b136c90a2ae0caabf85e` binds execution receipt `460f5d023f50270b5d33d973ee33a3837c2202023f2c7301545071c6ede5a428`: outcome `timeout`, signal-derived exit `-15`, `credit=false`.
- The V3 grant is therefore successor infrastructure evidence only. It does not launder either failed execution into theorem credit.

## Exact successful evidence

- The V3 operational receipt reports `passed`, exit `0`, empty lifecycle errors, clean final git status, complete cleanup, and empty stderr (`0` bytes; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).
- The focused receipt is `1f8a8e8cd58f2828d7bf929dd3fa1a18d30655d0ccc0122b38276275d4378485`; its argv and environment match the WorkSpec. Captured stdout is 50,094 bytes with SHA-256 `b1c1c0344a6b4e368179467869d68d7ea162b6a8bf4096dc204568f90793e887` and is not truncated.
- The registered command requires an initially absent `.lake/packages`, clonefile-copies the canonical verified cache, then checks Mathlib commit `d568c8c09630de097a046763c17b9ea99f95f950`, Mathlib manifest SHA-256 `a57d555a62046897b995eb353f8667a96d87352a30874023937af39ea3b6b36b`, and at least 8,678 cached `.olean` files.
- It invokes the pinned absolute launcher `/Users/parzival/.elan/bin/lake --no-cache build Foundation`. Captured stdout terminates with `Built Foundation`, `Build completed successfully (8586 jobs)`, followed by the GenViews result.
- GenViews reports exactly 368 nodes, every proven node inside the allowlist, no sorry, and no cross-rung leaks.
- The registered postcondition checks the exact sixteen requested declarations, each exactly once with `rung: 0`, `kind: proven`, and `sorry: false`.

## Diff and claim ceiling

- The Candidate content diff from authority contains only the added focused receipt and regenerated `generated/registry.yaml`. `Foundation.lean` is unchanged at SHA-256 `537210f6a8846df231521e241041a0ef3b930227f9160c606be055627e9209b8`.
- Its three relevant Nursery imports remain present exactly once and in the registered order.
- The regenerated registry SHA-256 is `bde95d8abe1b05de744a8d87c58231914cc765848bff76ee5266d3c87ceb6e0b`.
- This review grants integration visibility only. It does not grant ODE existence or regularity, trained-transformer correspondence, continual-learning or overcapacity laws, runtime refinement or atomicity, empirical validation, or Nursery capability.

No Lean build, GenViews generation, or CI was rerun during review; the audit binds and inspects the immutable Candidate, focused receipt, runtime receipt, and captured streams.
