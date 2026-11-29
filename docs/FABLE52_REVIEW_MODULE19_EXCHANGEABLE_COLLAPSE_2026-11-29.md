# Round-1 audit: Module 19, `ExchangeableSlotCollapseLaws.lean`

**Verdict: NEEDS FIXES.** There is no P0: all six Lean statements are true and non-vacuous, and the pasted transcript is axiom-clean. The file fails check 2, with four P1 mismatches between the prose and the literal statements. All four are fixable in text alone, but the fixes change the hash, so I am not issuing any form of pass on `b4ec9bb0…`.

**Limits of this audit.** This session has no shell or file access, so I did not recompute the SHA-256, count lines, or re-run `lake env lean`. I also could not open Module 18 or `Foundation.Meta`. I inferred `matPR G = (∑ G i i)² / ∑∑ (G i j)²` and `equiMat m ρ i j = if i = j then 1 else ρ` from how the proofs unfold them.

## 1. Truth and non-vacuity

| Theorem | True | Non-vacuous | Note |
|---|---|---|---|
| 1a | yes | yes | The `S`-clause demands both twin hypotheses before either conclusion; each conclusion needs only one. |
| 1b | yes | yes | Both witness triples check by hand; 2√2 and √2 are the nonzero singular values of `M_dir`. |
| 2a | yes | yes | Only the column-external hypothesis is assumed or needed. |
| 3a | yes | yes, for `D ≥ m+1` | Tr = m, Frobenius² = m(1+(m−1)ρ²). Witnessed at m=16, D=17. |
| 4a | yes | yes (no hypotheses in part 1) | The twin clause is plain congruence, not a consequence of Cauchy–Schwarz. |
| 5 | yes | closed statement | 16/15.1135 ≈ 1.0587 < 11/10. |

## 2. Axioms

The transcript shows six lines, each exactly `[propext, Classical.choice, Quot.sound]`, with no `sorryAx`, error or warning lines. The source contains no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, or linter suppression. This rests on your paste, not on an independent run.

## 3. Triage

### P0
None.

### P1 (must fix)

1. **Phantom witness in header Part 5.** The header claims "a concrete zero-global-mean `4`-vector bank containing a collapsed twin pair with exact zero logit gap".
   - No such object exists in `module19_nonvacuity_witness`; the only bank is `bank32`.
   - Clause (4) is `∀ h z, h·z = h·z ∧ (h·z − h·z)² ≤ …`, which is `rfl` and `0 ≤ 0`.
   - Fix: delete the phrase, or add a real bank to the statement, for example `![![1,0],![1,0],![-1,0],![-1,0]]` with sum zero and `b 0 = b 1` (not compiled here).

2. **Wrong hypothesis for 2a in the header and HARD BOUNDARY (iii).** Lean assumes only `hext_col` (`M i a = M i b` for `i ∉ S`).
   - Header Part 2 adds a row condition (`M a j = M b j` for `j ∉ S`) that is not in the theorem.
   - HARD BOUNDARY (iii) quotes only that row condition, which is neither assumed nor sufficient.
   - Counterexample: `![![0,1/2,0],![1/2,0,0],![1,0,0]]`, `S = {0,1}`, `w = (1,−1,0)` satisfies the row condition, yet `(M w) 2 = 1 ≠ 0`.
   - "Characterizes" is also too strong: the theorem gives a sufficient condition with no converse.

3. **Two NodeMeta titles are false as literally written.**
   - 1a says "every nonzero eigenvector (u a = u b)". Lean says nonzero *eigenvalue*. Theorem 5 itself refutes the title: `w_c = ![1,-1,0]` is a nonzero eigenvector of `M_dir` (eigenvalue 0) with `w_c 0 ≠ w_c 1`.
   - The same phrase appears in header 1(b)/(c) and the 1a docstring, where the adjacent `λ ≠ 0` formula rescues it. Reword all of them to "eigenvector with nonzero eigenvalue".
   - 3a omits that `(c, e)` is orthonormal. Without it nothing in the title holds (take all `e_k` equal).

4. **Rounding up in header 3(d).** It says the bank keeps `G = equiMat m ρ` "completely collapsed". The theorem covers all `ρ ∈ [0,1]`; at `ρ = 0`, `G = 1` and `matPR = m`. Say "equicorrelated with overlap ρ (collapsed only at ρ = 1)".

### P2 (recommended)

- **1a header (c):** it says "nonempty" `S`, which Lean does not require. It also derives eigenvector constancy from row-twins alone, whereas the `S`-clause also demands column-twins. The claim does follow from the first conjunct; splitting the hypotheses per conclusion would make it literal and strengthen the theorem.
- **"Rayleigh quotient":** header 2(b) and the Theorem 5 docstring use it for `w ⬝ᵥ (M *ᵥ w)`, which is the quadratic form. In the witness the Rayleigh quotient is −1/2, not −1.
- **2a title:** it drops `w ≠ 0` for the negative quadratic form. "Eigenvector" is also applied to vectors allowed to be zero (`w = 0`, or `indS` when `S = ∅`).
- **3a unexported claims:**
  - "attaining m at ρ = 0", "collapsing to 1 at ρ = 1" and "as ρ → 1" are not conjuncts; the first two are specializations of the PR identity, and there is no limit statement.
  - Monotonicity is proved for the closed-form expression, and `ρ₂ ≤ 1` is unused.
  - "On the first m slots" is not stated: no conjunct relates `bank` to `z` or `G`.
- **"Cone-free" / "zero global cone":** the only formal content is `∑ bank = 0`; no cone notion is defined.
- **4a header:** it writes `|…| ^ 2`; Lean has `(…) ^ 2`.
- **Theorem 5 "concrete rational vectors":** the entries include √2, √(97/100) and √(3/100).
- **Witness coverage gaps:**
  - The eigenvector clause of 1a is never instantiated; `M_dir *ᵥ ![1,1,1] = 2 • ![1,1,1]` would do.
  - 2a is witnessed only with `S = univ`, so `hext_col`, the `i ∉ S` branch and the isolation hypothesis hold vacuously. `![![0,1/2,3],![1/2,0,5],![7,7,0]]` with `S = {0,1}` exercises them and shows the row condition is unnecessary.
- **Loose terms:**
  - "Isolated block" is one-directional: only `M i a = 0` for `i ∉ S`.
  - "Obstruction" has no formal referent; no `¬ PosSemidef` or similar is stated.
  - "Weld" means shared definitions plus `G = equiMat m ρ`; no Module 18 theorem is used.
  - The module title advertises "twin-column eigenvector" and "symmetric" results, but no statement is specific to either.
- **`imports := []` on all six nodes:** Theorem 5 uses the other five, and 3a, 4a and 5 use Module 18 definitions. Check this against the `Foundation.Meta` convention, which I could not see.

## 4. Round 2

No proof needs to change. Apply the four P1 text fixes, re-run on the new hash, and send the diff with the fresh transcript. If the Module 18 definitions match what I inferred, I expect the result to be a conditional pass, the condition being the unverified transcript and imports.
