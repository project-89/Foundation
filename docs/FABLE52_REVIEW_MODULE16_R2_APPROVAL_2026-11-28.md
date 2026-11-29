## Verdict

**UNCONDITIONAL PASS (0 P0, 0 P1).** All five Round 1 P1s and all eleven P2s are closed, the upstream root-tier check is clean, and I found no regression. Three new non-blocking P2 notes are listed below.

I had no file or shell access this session, so I worked from the pasted v2 source and registry diff. The build, `#print axioms` output, byte-parity check and `gen_views` result are taken from your receipts, not re-run.

## Round 1 P1s

| ID | What I checked against the kernel statement | Status |
|---|---|---|
| P1-1 | The softmax title now says "for every real ρ (≤ 0 on ρ ≥ 0)" and "(unit e_j, ρ > 0)". HARD BOUNDARY (vii) restricts `< 0` to ρ > 0 with non-constant `a`. The ρ < 0 remark follows from the exported derivative and the `Var > 0 ↔ non-constant` conjunct. | Closed |
| P1-2 | Sherman–Morrison title carries "symmetric A, P with A P = I and 1 + zᵀ P z ≠ 0". Bipartite title carries "σ_k ≥ 0" and "unit e_out and e_in". Quaternion title carries "0 < N and 0 < q" and "unit base". Each matches the binders. | Closed |
| P1-3 | Family 1 exports the sum, uniqueness, card = 2, unit rows (×3), padded F and PR, and the `∀ {D} Z` clause. Family 3 exports `∀ k, 0 < σ k` and both unit-factor conjuncts. Family 4 exports `∀ ρ ≠ 0, PR = 2`. The 20-slot `obtain` pattern lines up with 1d's 20 conjuncts in order. | Closed |
| P1-4 | The instance is N = 2 with exact values exported; numerics re-derived below. See new P2-A. | Closed |
| P1-5 | 1d exports `∀ ν', … → ν' = 1` via `.1.unique hν' hμ_sum`, which is the right direction. 2b exports the `meanVec` conjunct and the witness re-exports it at c = 1/2. | Closed |

## Round 1 P2s

All eleven are applied as described. The ones with content to re-check:

- **P2-1:** the junk-value sentence is now correct. At γ = 0 the free energy is ½Tr(ZᵀKZ); the junk `N/0 = 0` sits in the completed-square side and in `waterfillSpec`.
- **P2-3:** `finProdFinEquiv (a, r) = r + n·a`, so `symplecticBlock k` is [[0, −I_k],[I_k, 0]] and `stackQuatBlocks` is component-major, as the docstrings now say.
- **P2-7:** the transition claim holds. Rank-2 support needs 4/γ ≤ 12/γ − 2, i.e. γ ≤ 4; for γ > 4, ν = 8/γ − 1 < 4/γ and all four modes are active.
- **P2-10:** `outerPair` is gone and 1c takes only `Uᵀ * U = 1`. The drop is sound because U is square; the single call site in 1d was updated to match.

P2-2, 4, 5, 6, 8, 9 and 11 are wording changes and read correctly, with one leftover from P2-4 (see P2-B).

## Upstream root tier

Clean. None of `gibbsEntropy`, `nematicCrowdingEnergy`, `nematicInsertField` is in `spineRootedObjects`, and the four registry entries shown are `root: mathematics`. The "ONLY contact with the spine" sentence stands, so there is no sixth P1.

## New and changed math

- **Pure instance (D = 8):**
  - Blocks (4/5, ±3/5, 0, 0) are unit and the scalar mean is exactly 4/5.
  - d = ⟨z₀, z₁⟩ = (16 − 9)/25 = 7/25.
  - c = (1 + d)/2 = 16/25 = α².
  - PR = 2/(1 + d²) = 2·625/674 = 625/337, and 1/α⁴ = 625/256.
- **Fiber instance (D = 12):**
  - Base vectors ±e₀ give base dot −1, so d = ½(−1) + ½(7/25) = −9/25.
  - c = 8/25 = α²/2.
  - PR = 2·625/706 = 625/353, and 4/α⁴ = 625/64.
- **Helper lemmas:** `dot_stackQuatBlocks`, `dot_baseQuatFiberEmbed` and `two_unit_mean_and_pr` state the right identities. The last one is ‖(z₀+z₁)/2‖² = (1 + d)/2 and (frobSq z)²/frobSq(zzᵀ) = 4/(2 + 2d²).
- **1d uniqueness:** S(ν) = 2·max(0, 3 − ν) + 2·max(0, 1 − ν) equals 4 only at ν = 1.
- **Witness Gram conjunct:** G − K = −I, so F = −¼·4 + ¼·20 = 4, consistent with the exported F = 4.
- **Unchanged Family 3 and 4 numerics** (J₁ eigenpairs, (17/25, 6/25, 0, 0), ‖L‖² = 661/625, P₁ = ½I) still check.

## Titles, docstrings and registry

- **Titles vs binders:** all 15 `NodeMeta` titles match their statements' hypotheses and conclusions.
- **Registry:** all 15 titles in the diff are identical to the source on read-through. Entries are in byte order, 2208 + 15 = 2223, and roots are 13 `mathematics` and 2 `rooted`.
- **HARD BOUNDARY (i)–(viii):** each is accurate against the statements.

## New P2 notes (non-blocking)

**P2-A. The N = 2 quaternion instance does not make the α-bound bind.**
- With N = 2, PR ≤ 2 by rank alone, and both 625/256 ≈ 2.44 and 625/64 ≈ 9.77 exceed 2. The two `≤` conjuncts are therefore implied by the rank bound.
- What the instance does certify is that the hypotheses are satisfiable, that the mean bounds are tight (c = α² and c = α²/2 exactly), and that PR is non-degenerate.
- This construction was my Round 1 suggestion, so the gap is mine. Every exported statement is true and the title claims nothing more.
- Optional fix: add one disclosing clause, or switch the pure instance to α = 24/25 with blocks (24/25, ±7/25, 0, 0). By hand, not Lean-checked, that gives PR = 390625/334177 ≤ 390625/331776 < 2.
- The fiber bound 4/α⁴ ≥ 4 can never bind at N = 2; it would need N ≥ 5.

**P2-B. Wording leftovers.**
- The `bipartiteOut` and `bipartiteIn` definition docstrings still say "rank-`r`".
- "Antipodal" in the 2c and witness titles names the proof's construction; the existential exports only unit, zero-mean and PR = D.
- The 2b title says "sharpness witness" for every c ∈ [0, 1], but it is sharp for 2a(b) only when c ≥ 1/D. The docstring says this; the title does not.
- HARD BOUNDARY (vi) says the upstream objects "are `.mathematics`". Root tags attach to nodes, so "appear only in `.mathematics` nodes" is more exact.

**P2-C. Receipt 1 covers only the three objects I named.** `gibbsMean`, `gibbsVar` and `tangProj` also appear in `.mathematics` statements. They are covered only if the `gen_views` root-flag pass enforces what its message says, and `tangProj` already appears in the Module 15 `.mathematics` node in your receipt.
