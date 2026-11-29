# Module 17 v2, Round 2 referee report

## Verdict: CONDITIONAL PASS

All 11 registered theorems are mathematically true as stated, and the log shows them kernel-checked on `[propext, Classical.choice, Quot.sound]`. P0, P1-1 and P1-2 are fully fixed. One condition remains: the witness node's docstring and the module header claim instantiations of 1a, 1b and 4a that are not in the Lean statement. Fix that (comment-only edit below) and this is an UNCONDITIONAL PASS; nothing else here blocks.

I had no shell or file access in this session, so nothing was rebuilt. The audit rests on the pasted source and log, with every statement re-derived by hand. `euclidNorm` is still assumed to be `√(v ⬝ᵥ v)`, which `euclidNorm_fin2_axis` and the `euclidNorm_sq` call site corroborate.

## Round-1 items

| Item | Status | Evidence |
|---|---|---|
| P0 build | Fixed | 11 of 11 `#print axioms` lines are clean, in source order; helpers are covered transitively. The `ℹ` on the `Built` line means no warning-level output. |
| P1-1 quantile | Fixed | `IsLowerEmpQuantile` is the type-1 inverse-CDF quantile, and existence at `Δ` plus uniqueness are conjuncts. `0 < q ≤ p` is exactly the right range: the count at `Δ` is `k`, and it is 0 below `Δ`. |
| P1-1 boundary note | Fixed | HARD BOUNDARY (ii) names the definition. The type-7 condition `q ≤ (k−1)/(N−1)` and the integrality claim at `q = 3/4` are correct. |
| P1-2 naming | Fixed | No "Laguerre" remains; additively weighted is the Apollonius rule. `hsep : η₁ + η₂ < Δ` replaces `hη`, and the case `η₁ = η₂ = 0` is non-vacuous. |
| P1-2 witness 1c(b) | Fixed | Radii `1/10` and `4/5` sum to less than 1; `obs` is interior (`13/20 < 4/5`), strictly misclassified (`7/20 < 13/20`), with Apollonius margin `2/5`. |
| P1-3 witness statement | Partly fixed | `‖μ₁ − μ₂‖ = 1` is restored, the values are literal, and there are no existentials. The same defect class recurs for coverage (below). |
| Bridge 4c | Correct | Scores are `(1−p)d` and `−pd`, with mean 0 and variance `p(1−p)d²`. At `t = Δ`, `K/N = p = v/(v+Δ²) = 1/(1+SNR²/2)`, the equality case of 4a. |
| P2 polish | Applied, with one exception | Necessity claims, the `p > 1/2` scope, the 3b conjuncts, the `σ > 0` guard, the scope line and "P21" are all fixed. Part 5 coverage is not. |

## Blocking condition: witness coverage is overstated

Header item 5 says the witness "explicitly instantiates ALL Theorems 1a, 1b, 1c(a)–(b), 2a, 2b, 3a, 3b, 4a, 4b, 4c". The Theorem 5 docstring adds "Theorem 1b certifies `≥ 1/10` on both balls". Neither is true of the Lean:

- **1b:** `apollonius_shifted_two_sided_identification` is never invoked, and no conjunct quantifies over either ball with the shifted rule.
- **1a:** it is never invoked; `sepRatio … = 10/9` is a direct computation from 1c(b).
- **4a:** `finite_empirical_cantelli_bound` is never invoked.
- **1c(a):** only the Class-1 side is in the statement.

Round 1 listed this coverage gap as P2. In v2 the documentation asserts the opposite, which is the P1-3 defect (docstring claims absent from the statement) in a file whose header says "do not round up". The `NodeMeta` title is accurate, since it says "Parts" and lists only what is witnessed.

**Minimum fix (comments only).** Replace both coverage sentences with:

```
Instantiates Theorems 1c(a) (Class-1 side), 1c(b), 2b (hence 2a at c = 1), 3a,
3b (the √(2/3) bound), 4b and 4c. Theorems 1a, 1b and 4a are not instantiated;
their hypotheses are trivially satisfiable.
```

Also delete "Theorem 1b certifies `≥ 1/10` on both balls;" from the docstring.

**Stronger alternative.** If you want to keep the 1b sentence, add these conjuncts to part (1). This is uncompiled, and you would still need to drop 1a and 4a from the "ALL" list:

```lean
     (∀ z : Fin 2 → ℝ, euclidNorm (z - μ₁) ≤ (1 : ℝ) / 10 →
       euclidNorm (z - μ₁) - (1 : ℝ) / 10 < euclidNorm (z - μ₂) - (4 : ℝ) / 5) ∧
     (∀ z : Fin 2 → ℝ, euclidNorm (z - μ₂) ≤ (4 : ℝ) / 5 →
       euclidNorm (z - μ₂) - (4 : ℝ) / 5 < euclidNorm (z - μ₁) - (1 : ℝ) / 10)
```

```lean
    have h1b := apollonius_shifted_two_sided_identification
      (![0, 0] : Fin 2 → ℝ) ![1, 0] 1 ((1 : ℝ) / 10) ((4 : ℝ) / 5)
      (le_of_eq hμ.symm) (by norm_num)
    -- append to the tuple: fun z hz => (h1b.1 z hz).2, fun z hz => (h1b.2 z hz).2
```

## Non-blocking residue

- **3a "strictly misclassifies":** the conjunct is the unweighted comparison `0 < Δ`. Under the Apollonius rule at `η₁ = 0, η₂ = Δ`, the `v₀` samples tie at `0 = 0`. Name the rule in the docstring and title.
- **4c docstring:** "the exceedance event coincides EXACTLY with `xs i = v₀`" is proved internally (`hfilt`), but the statement exports only the count `K/N = p`. `‖u‖ = 1` is not a conjunct either.
- **Parentheticals that are not conjuncts:** `asymMargin = 1/10` in 1c(b), and `= 1/(1 + (√(1/2))²/2)` in the witness. Both are arithmetically right.
- **1b "exact margin ≥":** it is a lower bound; tightness is not formalized.
- **HARD BOUNDARY (ii):** the note is correct for strict `q < k/N`, but the theorem now allows `q = p`. At `N = 4, k = 3, q = 3/4` the lower quantile is `Δ` and the type-7 quantile is not.
- **`η₁ = 0`:** still set by hand rather than derived from a Class-1 sample (trivial).

## Not verified

- **Paste against built file:** my manual line count puts the `#print axioms` block within one line of the log's 1031–1041, which is consistent but not proof.
- **`imports := []`:** I cannot check the registry convention for the two nodes derived from other nodes without seeing `Foundation.Meta`.
- **Existing approval file:** the working tree already holds an untracked `docs/FABLE52_REVIEW_MODULE17_R2_APPROVAL_2026-11-29.md`. I could not read it; if it records an unconditional approval, it does not reflect this report.
