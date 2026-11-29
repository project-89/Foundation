# Round-2 audit: Module 19, `ExchangeableSlotCollapseLaws.lean` (v2)

**Verdict: `CONDITIONAL PASS`.** No P0 and no P1 remain, and nothing in the file needs to change. All four Round-1 P1 items are closed, and all six statements are still true and non-vacuous. The condition is provenance only: I reviewed the source and transcript as pasted and could not check either against the hash (§5).

**Limits of this audit.** This session has no shell or file access.
- I did not recompute SHA-256 `11d4a753…0669`, count the 775 lines, or re-run `lake env lean`.
- I did not open `Foundation.Meta`, `gen_views` or Module 18.
- I did not write this report to `docs/FABLE52_REVIEW_MODULE19_R2_FINAL_APPROVAL_2026-11-29.md`; it exists only as this reply.

## 1. Round-1 P1 items

| Item | Status | What I checked |
|---|---|---|
| P1-1 phantom 4-vector bank | Closed | `bank4` is a `let` in the witness statement with three conjuncts: sum zero, `bank4 0 = bank4 1`, and equal logits for every `h`. The sum is (1,0)+(1,0)+(−1,0)+(−1,0) = 0. The proof takes the logit clause from 4a's twin clause. |
| P1-2 wrong hypothesis for 2a | Closed | Header Part 2, the docstring, the title and HARD BOUNDARY (iii) all quote `hext_col`, say no row condition is assumed, and say "sufficient, no converse". On `M_ext` with `S = {0,1}`: d = 0, c = 1/2, external column 7 = 7, `M_ext *ᵥ w_c = (−1/2, 1/2, 0)`, quadratic form −1. The external rows are 3 and 5, so the old row condition fails and the theorem still applies. |
| P1-3 false titles | Closed | The 1a title, header and docstring all say "eigenvector with nonzero eigenvalue". `M_dir *ᵥ (1,1,1) = (2,2,2)` checks, and the proof routes it through 1a's pair clause. The 3a title now states the orthonormal system. |
| P1-4 "completely collapsed" | Closed | Header 3(c) now reads "equicorrelated block with overlap ρ (collapsing to rank-1 at ρ = 1)". |

## 2. Round-1 P2 items

| Item | Status |
|---|---|
| 1a `S`-clause split; "nonempty" | Closed. Conjunct 2 assumes row-twins only and conjunct 3 column-twins only; both are true, including at `S = ∅`. |
| "Rayleigh quotient" | Closed. |
| 2a title: `w ≠ 0`; "eigenvector" for possibly-zero vectors | Closed. |
| 3a: endpoint and limit claims, unused `ρ₂ ≤ 1`, "first m slots" | Closed. `bank (Fin.castAdd m k) = z k` is now a conjunct. |
| "Cone-free", "weld", "rational", `\|…\|^2` | Closed. "Cone" appears only in the disclaimer in HARD BOUNDARY (ii). |
| 1a eigenvector clause never instantiated | Closed. |
| 2a witnessed only at `S = univ` | Closed for the two contrast clauses; still open for the indicator clause (§4, item 1). |
| "Isolated" | One occurrence remains (§4, item 2). |
| `imports := []` | Kept by your choice; I could not check the convention (§5). |

## 3. Truth, non-vacuity, definitions, axioms

| Theorem | True | Non-vacuous | Note |
|---|---|---|---|
| 1a | yes | yes | Three independent clauses now. |
| 1b | yes | yes | Unchanged. |
| 2a | yes | yes | Hypotheses hold on a proper subset (`M_ext`). |
| 3a | yes | yes, for `D ≥ m+1` | Monotonicity is for the closed form on [0, ∞). |
| 4a | yes | yes | Unchanged. |
| 5 | yes | closed statement | Every numeric conjunct rechecked by hand; 16/15.1135 ≈ 1.0587 < 11/10. |

- **Module 18 definitions.** The four pasted definitions are exactly what I inferred in Round 1. They give Tr = m and Frobenius² = m(1+(m−1)ρ²) for `equiMat m ρ`, hence the PR formula.
- **No junk-value reliance.** No theorem leans on Lean's `x / 0 = 0` or `√(negative) = 0`: `m ≥ 2` keeps both denominators at least m, and `0 ≤ ρ ≤ 1` keeps both radicands non-negative.
- **Axioms.** The transcript has six lines for the six current names (including the renamed 2a), each `[propext, Classical.choice, Quot.sound]`, with no `sorryAx` and no warnings.
- **Source scan.** The pasted source has no `sorry`, `admit`, `axiom`, `native_decide` or `unsafe`; its only `set_option` tightens a linter.

## 4. Residual items (optional; none blocks)

1. **Indicator clause of 2a.** It is still witnessed only at `S = univ`, where "external columns vanish" holds vacuously. The hypothesis is satisfiable on a proper subset: `![![0,1/2,3],![1/2,0,5],![0,0,9]]` with `S = {0,1}` gives `M *ᵥ ![1,1,0] = (1/2) • ![1,1,0]` (hand-checked, not compiled).
2. **"Isolated block `S = univ`"** in header Part 5 is true only vacuously. "The full block `S = univ`" would be literal.
3. **Unexported facts about `M_ext`.** `S = {0,1}` and "asymmetric external rows 3 ≠ 5" are read off the literal matrix and the proof; neither is a conjunct, unlike `M_dir ≠ M_dirᵀ`. Adding `M_ext 0 2 ≠ M_ext 1 2` would export the second.
4. **Cauchy–Schwarz instance.** Its left side is 0, because `h = (1,1)` is orthogonal to `z_a − z_b`, so it reads 0 ≤ 4. `h = ![1,0]` would give 1 ≤ 2 with a nonzero gap.
5. **1a conjunct 2** (constancy on `S`) is not itself instantiated; the witness uses the pair clause it follows from.
6. **3a wording.**
   - "Collapsing to rank-1 at ρ = 1" is true, but no rank statement is proved.
   - The title says the formula decreases "on [0, ∞)" and the header says "on [0, 1]". The Lean conjunct concerns the closed-form expression on [0, ∞); `matPR G` is proved equal to it only for ρ ∈ [0, 1].
7. **`e_pos`** is named in the Theorem 5 docstring but is not a `let` in the statement.

## 5. Condition

The pass holds provided:

1. **Provenance.** The pasted source is the file with SHA-256 `11d4a753…0669`, and the six-line transcript is the complete output of `lake env lean` on it. The proofs unfold the Module 18 definitions, so a clean compile also corroborates those.
2. **Registry convention.** `imports := []` is what `gen_views` expects. I take your description of the convention as given.

Both are discharged by your own build record, so no Round 3 is needed from me. If you apply any §4 edit, the hash changes and the transcript must be regenerated.
