# Module 17 v3, Round 3 referee report (final sign-off)

## Verdict: UNCONDITIONAL PASS

The Round-2 blocking condition is fully resolved. All 11 registered theorems are mathematically true as stated, and the pasted log shows each one on `[propext, Classical.choice, Quot.sound]`.

One correction to the submission note: Round 2 listed six non-blocking residue items, not five. Five are closed; the sixth is unchanged and does not affect the verdict.

I had no shell or file access in this session, so nothing was rebuilt or hashed, and I did not write the R3 file; this reply is the report text. The verdict attaches to the pasted source and log. I could not diff against v2, so I re-derived every statement from the v3 paste by hand.

## 1. Blocking condition (witness coverage): resolved

| Check | Result |
|---|---|
| Header item 5 | Lists 1b, 1c(a) (Class-1 side), 1c(b), 2b (hence 2a), 3a, 3b (the `√(2/3)` bound), 4b and 4c, and says 1a and 4a are not invoked. This matches the proof. |
| Theorem 5 docstring | Same list. "1b certifies margin `≥ 1/10` on both balls" is now a literal pair of conjuncts. |
| New conjuncts | Each ball exports the margin `≥ 1/10` and the strict rule. This is stronger than my Round-2 suggestion, which had only the strict rule. |
| Proof | `apollonius_shifted_two_sided_identification` is invoked at `Δ = 1, η₁ = 1/10, η₂ = 4/5`, with `asymMargin = 1/10` rewritten in. |

Hand check of the new conjuncts:
- **Hypotheses:** `1/10 + 4/5 = 9/10 < 1`, and the margin is `1 − 9/10 = 1/10`.
- **Sharpness:** the bound is attained at `z = (1/10, 0)` on ball 1 and `z = (1/5, 0)` on ball 2, so `≥ 1/10` cannot be improved. This is not formalized and not claimed.
- **Consistency:** `obs = (7/20, 0)` lies in ball 2 with margin `2/5 ≥ 1/10`.

## 2. Round-2 residue: five of six closed

| Item | Status | Evidence |
|---|---|---|
| 3a "strictly misclassifies" | Closed | Header, docstring and node title all say "under unweighted nearest centroid"; the Apollonius tie at `0 = 0` is stated. |
| 4c docstring | Closed, with one leftover word | The "coincides EXACTLY" sentence is gone and the docstring claims only the exported count `K/N = p`. The node title still says "unit separation axis"; that is true by construction but `‖u‖ = 1` is not a conjunct. |
| Parentheticals that are not conjuncts | Closed | `asymMargin = 1/10` in 1c(b) and `= 1/(1 + (√(1/2))²/2)` in the witness are both removed. |
| 1b "exact margin ≥" | Closed | Header, docstring and node title all say margin `≥`; "exact" is used only for the `2/5` equality. |
| HARD BOUNDARY (ii) | Closed | The type-7 condition `q ≤ (k−1)/(N−1)` is right. At `N = 4, k = 3, q = 3/4` the type-7 quantile is `Δ + (1/4)(pd − Δ) > Δ`, as the note now says. |
| `η₁ = 0` set by hand | Unchanged | There is still no Class-1 sample. The docs state it as setup ("pure Class 1 (`μ₁ = v₀`, `η₁ = 0`)"), so nothing is overclaimed. |

## 3. Build log: clean as pasted

- **Axioms:** 11 of 11 lines read `[propext, Classical.choice, Quot.sound]`, and the names match the 11 `#print axioms` commands in source order.
- **`sorryAx`:** none appears. The four helper lemmas and the imported `euclidNorm` lemmas are covered transitively.
- **Errors and warnings:** none appear. As far as I know, direct `lean` prints info messages bare and prefixes warnings and errors with `file:line:col`, so 11 bare blocks is what a clean run looks like.
- **Limits:** the paste shows no exit status, and I could not rerun it.

## Optional polish (comment-only, non-blocking)

- **4c node title:** drop "unit", or leave it as a description of `u := (1/d) • (v₀ − v₁)`.
- **Witness inline comment (1):** "+ 1c(a)" could read "+ 1c(a) Class-1 side", as the docstring does.
- **3a inline comment:** "strictly misclassifies to Class 1!" could name the unweighted rule, as the docstring does.
- **Witness docstring item 3:** it writes `Δ²`, while the conjunct uses `((1 − 4/5) * ‖v₀ − v₁‖)²`. The two are equal by 3a, but the witness does not state the identity.
- **1c(b) docstring:** "Conversely" introduces a counterexample, not a converse. HARD BOUNDARY (iii) already says converses are not formalized.

## Not verified

- **SHA-256 and line count:** I could not hash the file or confirm 1068 lines. The R3 log has no line numbers, so there is no positional cross-check this round.
- **`euclidNorm`:** still assumed to be `√(v ⬝ᵥ v)`. The `unfold euclidNorm dotProduct` in `euclidNorm_fin2_axis` and the `euclidNorm_sq` call corroborate it.
- **`imports := []`:** 2b is derived from 2a and the witness from six other nodes. I cannot check the registry convention without `Foundation.Meta`.
- **`.olean` freshness:** `lake env lean` does not write the module's `.olean`. Run `lake build` on the module before anything imports v3.
- **R2 file:** I could not read `docs/FABLE52_REVIEW_MODULE17_R2_APPROVAL_2026-11-29.md`, so "preserved verbatim" is taken as stated.
