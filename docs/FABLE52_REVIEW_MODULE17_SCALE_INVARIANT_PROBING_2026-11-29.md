# Module 17 referee report: `ScaleInvariantActiveProbingLaws.lean`

## Verdict: FAIL as submitted

The module does not compile, and two of the ten registered nodes depend on `sorryAx`. I found no false theorem statement: all ten are mathematically true as written. Once the P0 is fixed and the build is clean, this is a CONDITIONAL PASS; the three P1s are what remain for UNCONDITIONAL.

I had no shell or file access in this session, so this audit rests on the pasted source and log only. Nothing was rebuilt and the fix code below is uncompiled. `euclidNorm` and its lemmas are assumed to be `√(v ⬝ᵥ v)` with the shapes their call sites imply.

## P0: build is red

`scale_collapse_zero_signal_corollary` fails at line 304, on `simpa using ⟨hobs.1, zero_div η_B, hobs.2⟩`. The log shows the anonymous constructor is elaborated against the simp-normalised goal:

- simp has rewritten `0 - η_B` to `-η_B`, so `hobs.1 : Δ_A - η_A < 1 * 0 - 1 * η_B` no longer matches.
- simp has discharged the `0 / η_B = 0` conjunct, so the goal has two conjuncts and the triple does not fit.

Consequences:

- `scale_collapse_zero_signal_corollary` and `module17_nonvacuity_witness` both carry `sorryAx`.
- No `.olean` is produced, so nothing is importable or registrable.
- The header's "Zero `sorry`, standard axioms only" and "10 … kernel-checked", and `kind := .proven` on those two nodes, are false as built.

The other eight theorems are kernel-checked on the three standard axioms, and these are the only two errors in the log. Replace the last line of the proof:

```lean
  exact ⟨by linarith [hobs.1], zero_div η_B, hinf⟩
```

The witness theorem needs no change; its `sorryAx` is inherited. Rebuild and confirm all ten `#print axioms` lines are clean.

## P1 fixes

### P1-1: `binary_pure_cell_quantile_fixed_point` does not state a quantile

The theorem proves two counts: more than `q·N` samples at distance ≤ Δ, and none at distance < Δ. There is no quantile object in Lean, and `η₂` is substituted by hand in `asymMargin Δ 0 Δ` and `sepRatio Δ 0 Δ`. So "the empirical q-quantile radius equals Δ exactly" (title, header (c), HARD BOUNDARY (ii)) is an inference made outside Lean. Whether it holds depends on the definition:

| Quantile definition | Do the two counts give Q = Δ? |
|---|---|
| Lower / inverse CDF: least t with #{≤ t} ≥ qN | Only if `q > 0`, which is not a hypothesis. `q ≤ p` would suffice, so the strict `q < p` is stronger than needed. |
| Upper: least t with #{≤ t} > qN | Yes for `q ≥ 0`. Strict `q < p` is necessary: at `q = p` this quantile jumps to `p·d`. |
| Linear interpolation (NumPy default, type 7) | Not in general. It needs `q ≤ (k−1)/(N−1)`, which is strictly stronger than `q < k/N`. |

- **Missing hypothesis:** the docstring says `q ∈ (0,1)`, but Lean allows `q ≤ 0`, where the first count is trivial and no quantile is pinned.
- **Interpolation counterexample:** with N = 7, k = 5, q = 0.7 we have p = 5/7 > q, yet the type-7 quantile is `Δ + 0.2·(p·d − Δ) > Δ`, so `sepRatio < 1`.
- **Why the 75th-percentile claim survives:** at `q = 3/4`, integrality makes the two conditions coincide (`4k > 3N` iff `4(k−1) ≥ 3(N−1)`). The module's own N = 5, k = 4 witness sits exactly on that boundary.

Required:

1. Add `0 < q`.
2. Define a quantile predicate and prove it (with uniqueness), or reword the title to the two counts.
3. Name the quantile definition in HARD BOUNDARY (ii).

A sketch of the predicate:

```lean
def IsLowerEmpQuantile {N : ℕ} (r : Fin N → ℝ) (q t : ℝ) : Prop :=
  q * N ≤ ((Finset.univ.filter fun i => r i ≤ t).card : ℝ) ∧
  ∀ s, s < t → ((Finset.univ.filter fun i => r i ≤ s).card : ℝ) < q * N
```

### P1-2: "Laguerre" names a different rule

The rule `‖obs − μ‖ − η` is the additively weighted (Apollonius) Voronoi rule. The Laguerre, or power, rule compares `‖obs − μ‖² − η²`. Theorem 1b is correct for the rule it states, but the theorem name, docstrings and three node titles mislabel it. Rename it, or restate and re-prove with the power distance.

### P1-3: the witness node's statement is weaker than its title

Part (1) of `module17_nonvacuity_witness` drops `0 ≤ η₁`, `0 ≤ η₂` and `euclidNorm (μ₁ - μ₂) = Δ` from 1c(b). With `Δ` unconstrained, the existential is satisfiable by overlapping balls and a large `Δ`, so "disjoint balls" is not in the statement. Restore the dropped conjuncts or state the witness with concrete vectors.

The concrete values cited in titles and docstrings are arithmetically right but hidden inside existentials or absent from the statements. These are `η₁=0, η₂=4/5, Δ=1`, margin `2/5`, `c₀ = 2` and "80% misclassification".

## Check 1: vacuity, tautologies, division by zero

No theorem has contradictory hypotheses, and no `x / 0 = 0` artefact leaks into a conclusion.

| Theorem | Degenerate regimes | Content-free conjuncts |
|---|---|---|
| 1a trichotomy | None; `hη` guards `Δ/0`. | None |
| 1b shifted rule | `hη` excludes η₁ = η₂ = 0; a negative radius makes that half vacuous. | None |
| 1c | (a) same negative-radius vacuity; (b) genuine. | None |
| 2a | None; all denominators proved positive. | Ratio conjunct is `hinf` after cancelling `c`. |
| 2b | None | `0 / η_B = 0` is `zero_div` (true even at η_B = 0); the third conjunct does not depend on B. |
| 3a | `q ≤ 0` admitted (P1-1); n = 0 impossible, which is fine. | `‖v₀−μ₂‖ = Δ` is `rfl`; `asymMargin Δ 0 Δ = 0` holds for every Δ; `‖v₀−μ₁‖ = 0` is just `μ₁ := v₀`. |
| 3b | None; restricting to (0,1) avoids the junk values of `binaryFisherSNR`. | The variance identity is a `ring` identity. |
| 4a | None; `t > 0` and `0 < N` guard `0/0`. | Third conjunct is independent of the sample. |
| 4b | None; `hm` is needed (m = 0 would give `0/0 = 0 ≠ 1`). | None |

## Check 4: Cantelli

Both theorems are correct and non-vacuous; I re-derived the algebra by hand.

- **4a:** the shift `a = v/t` gives `K(t+a)² ≤ N(v+a²)`, and `(v+a²)/(t+a)² = v/(v+t²)`. Dividing by N is the right normalisation.
- **4b:** mean 0, variance m, K = 1 at t = m, and `m/(m+m²) = 1/(m+1)`.
- **Closed tail:** equality in 4b relies on the tail `≥`; with a strict tail K would be 0.
- **Scope of sharpness:** it is shown only for K = 1, where `(t/σ)² = m`.
- **Title of 4a:** the equation `= 1/(1+(t/σ)²)` needs the guard `σ > 0`. At `empVar = 0` Lean gives 0 on the left and 1 on the right. The theorem itself is guarded correctly.
- **No link to Parts 1–3:** Part 4 is free-standing in Lean. Cantelli is an upper bound only, so "Fisher SNR detects the confusion" is interpretation.
- **Suggested bridge theorem:** the Part 3 family attains Cantelli equality at `t = Δ`, giving `p = σ₂²/(σ₂²+Δ²) = 1/(1 + SNR²/2)`. The 4b sample is its k = 1 member.

## Check 5: shifted rule and unweighted centroid

- **`η₁ = 0` in 1b:** allowed (it needs `η₂ > 0`); the ball is the single point `μ₁`.
- **Boundary in 1b:** closed-ball boundary points are covered and are exactly where the margin bound is tight. Strictness survives because the margin is positive.
- **1c(a):** the strict `2·max < Δ` is necessary; at equality the midpoint ties.
- **1c(b):** the failure is not a boundary or degeneracy artefact. `obs` is interior (7/10 < 4/5) and the misclassification is strict (3/10 < 7/10). `η₁ = 1/10` fails the same way, so a witness with `0 < η₁` would pre-empt the objection.
- **Header vs Lean in 1b:** the header says "any η₁, η₂ ≥ 0", but Lean requires `η₁ + η₂ > 0`. At η₁ = η₂ = 0, `sepRatio = Δ/0 = 0`, so "equivalently `1 < sepRatio`" fails. Stating the hypothesis as `η₁ + η₂ < Δ` removes `hη` and covers that case.

## Check 2: remaining overclaims (P2, non-blocking)

- **Header (ii):** "matches `sepRatio > 1` exactly" and "requires `2·max η < Δ`" claim necessity. Only sufficiency plus one counterexample is proved; both converses are true but unformalised.
- **2a/2b:** the docs list `0 ≤ Δ_B`, which Lean does not assume (Lean is more general). Both are stated with raw `Δ − η` and `Δ/η`, not `asymMargin`/`sepRatio`.
- **3a header (a):** it claims `p ∈ (0,1)`, but the theorem assumes `p = k/N > 1/2` throughout.
- **3a header (c):** "whenever `p > q`" omits `p > 1/2` and is false for `q < p < 1/2`.
- **3b:** "strictly positive" and `σ_pool = d·√(p(1−p)/2)` are not conjuncts. "Vanishing as p → 1" is an ∃-form, and the limit follows only with monotonicity. `σ₂²` is a closed form not tied to `xs`.
- **Scope line:** it says "zero Living-Mind objects in theorem statements", yet `euclidNorm` lives in the `LivingMindZMathBridge` namespace.
- **Node metadata:** "P21 pathology" in a `root := .mathematics` title is an empirical pointer. Check `imports := []` on nodes proved from other nodes against the registry convention.
- **Part 5 coverage:** it never instantiates 1b, 1c(a) or 4a. Each is trivially satisfiable, and 1c(b)'s last conjunct could be derived from 1b.
