# Round-1 audit of Module 18: `OutOfSampleSpectralTransferLaws.lean`

## Verdict: NEEDS FIXES (prose and metadata only)

All 8 Lean statements are true as written and non-vacuous, so there is no P0. Two registered prose claims say more than the Lean does (P1), so this hash should not pass as-is under "do not round up". No proof needs to change.

**What I could not check:** this session has no shell or file tools. I did not re-run `lake env lean`, hash the file, count lines, or run the `AGENT.md` registry scripts. Item 3 is judged from your pasted transcript only. Everything else is a by-hand read of the pasted source.

## 1. Truth and non-vacuity

| Thm | True as stated | Non-vacuous | Note |
|---|---|---|---|
| 1a | Yes | Yes | `matTrace C ≠ 0` is correctly required for the biconditional. |
| 1b | Yes | Yes | `D ≠ 0` is correctly derived from `hdiag`. |
| 2a | Yes | Yes | The invariance conjunct does not actually need `hM`; harmless. |
| 2b | Yes | Yes | — |
| 3a | Yes | Yes | `r² ≤ 1` is load-bearing: for `r² > 1` the bound fails near a simplex vertex. |
| 3b | Yes | Yes | I rechecked `W M W = 1` by eigenvalues (`a²(1−r) = 1`, `c²(1+(D−1)r) = 1`) and the `hfactor` identity by hand. |
| 4a | Yes | Yes | The fifth conjunct's hypotheses are jointly satisfiable (the witness does so). |
| 5 | Yes | Closed statement | All numbers rechecked: trace 3, diagFrob 3, offDiag 3/2, Frob 9/2, comm Frob 3, ∑R² 9/2. |

## 2. Triage

### P0
None.

### P1-1: the 4a `NodeMeta` title drops a load-bearing hypothesis and is false as written
- **Title says:** "nonzero commutator forces strict collapse `matPR (diagCong g M) < diagPR (diagCong g M)` for every positive diagonal filter".
- **Lean requires:** `∀ i, 0 < M i i` for that conclusion.
- **Counterexample without it:** `M = !![0,1;1,0]`, `lam = ![0,1]`, `g ≡ 1`. Then `comm ≠ 0`, but `matPR = 0` and `diagPR = 0/0 = 0`, so `0 < 0` fails. `!![1,1;1,-1]` fails the same way with a nonzero denominator.
- **Fix:** add "for `M` with strictly positive diagonal" to the title. The header 4(c) and the docstring already carry it.

### P1-2: HARD BOUNDARY (ii) rounds up
The sentence is "These theorems explain algebraically why anchor-diagonal spectral filters suffer an out-of-sample PR ceiling whenever the query cross-Gram fails to commute with the anchor kernel". It overstates in three ways:
- **"Ceiling" from non-commutation.** `comm ≠ 0` yields only the pointwise `matPR < diagPR` of 4a. The quantitative, g-independent ceilings of 3a need a uniform floor `r² ≤ R_ij²` on every off-diagonal pair, which non-commutation does not give. Even the composite `matPR (diagCong g M) < D` is not an exported statement.
- **Dropped hypotheses.** The Lean needs a strictly positive filter and a strictly positive diagonal of `M`.
- **Unformalized dictionary.** `U`, `K_tt`, `H_fr`, "anchor kernel", "query cross-Gram" and "out-of-sample" are not Lean objects. `lam` is an arbitrary vector and `M` an arbitrary matrix, with no symmetry or PSD assumed. Nothing relates `comm` to `[K_tt, H_fr]`. The same applies to the opening sentence of the 4a docstring and to the module title.
- **Fix:** reword (ii) to the literal 4a statement with its hypotheses, and add a boundary (iii) saying the kernel/eigenbasis reading is a modelling dictionary that is not formalized.

### P2
1. **3b "equality at `g ≡ 1`" / "(sharp)".** The Lean states `matPR (equiMat D r) = …`, not `matPR (diagCong (fun _ => 1) (equiMat D r)) = …`. The bridge `diagCong 1 M = M` is trivial but not in the file.
2. **Unexported adjectives in 3b.**
   - "Full rank": only quadratic-form positivity is stated, no `rank`.
   - "Non-diagonal": no conjunct says `W` has a nonzero off-diagonal entry.
   - "`W = M^{-1/2}`": positivity of `W` and `W² = M⁻¹` are not stated.
3. **Header 4(c) "`0 < offDiagFrobSq M`".** This is not a literal conjunct; it follows from two conjuncts by transitivity. The header says positive diagonal is needed only for the PR claim, but in Lean all three conclusions sit behind `∀ i, 0 < M i i`.
4. **2b "ceiling" / "capped at".** The theorem is an equality at one filter, not a supremum, and `gStar` is not the best diagonal filter in general. Example: with `R₁₂ = 0.9` and other correlations 0 (PSD), whitening gives PR ≈ 1.948 while weights `(0.2625, 0.2625, 0.475)` give ≈ 2.105. Rename to "value" or add a note.
5. **Theorem 5 "COMPLETE" overstates coverage.**
   - `M` has unit diagonal, so `gStar ≡ 1` and the 2b instance is the identity filter.
   - `< 4` is non-binding because `1/r² = 4 > D = 3`; it holds for any 3×3 matrix.
   - The biconditionals of 1a, 2b and 4a(b) are never instantiated.
   - The Hadamard formula and simplex weights are not shown at `![1,2,3]`.
6. **Titles omitting hypotheses.**
   - 2b omits positive diagonal and is false at `M = 0`.
   - 2a omits `0 < D`; only `∑ w = 1` fails at `D = 0`.
   - 3a omits both, but I checked the claim survives, so this one is cosmetic.
7. **`imports := []` on all 8 nodes.** Six nodes use earlier registered theorems (1b←1a; 2b←1a,2a; 3a←2a; 3b←3a; 4a←1a; 5←all). I could not see `Foundation.Meta`, so check this against its convention.
8. **Unsourced empirical sentence in (ii).** "Non-diagonal whitening can degrade semantic classification…" has no pointer to a result. Cite the record or mark it as a hypothesis.
9. **"Commutator lower bound" wording in 4a.** The inequality is an upper bound on `‖comm‖²`, which is a lower bound on off-diagonal energy.
10. **`matPR` is the trace/Frobenius functional.** Its identity with the eigenvalue participation ratio for symmetric `C` is not formalized, and it does not hold for the non-symmetric `M` the theorems allow.

## 3. Axioms

The pasted transcript shows 8 of 8 lines as `[propext, Classical.choice, Quot.sound]`. There is no `sorryAx`, no `Lean.ofReduceBool`, and no error or warning lines. The three helper lemmas are covered transitively. This is consistent with a pass on item 3, on the transcript's authority and not mine.

## Round 2

The two P1 edits are required. P2 items 1, 2 and 5 are better fixed by strengthening the Lean statements than by softening the prose; the rest are wording.
