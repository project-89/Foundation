# Module 21 referee report: `IsotropySNRTradeoffLaws.lean`

**Verdict: CONDITIONAL PASS** for SHA-256 `9ec544fc0ef160e378f1cbc64057f333d605636fa600b1b06d8a659a188ed85e`.

All five Lean statements are true, non-vacuous and axiom-clean, so there is no P0. Two prose defects (P1) need fixing before an unconditional pass. Both are comment-only, with no statement or proof change.

## What this audit could not check

- **Hash, line count, compile:** this session has no shell or file access, so I did not recompute the SHA-256 or the 844-line count, and did not re-run `lake env lean`. The audit is of the pasted text; the hash binding is your attestation.
- **Zero warnings:** this rests on the transcript being the complete output. It contains no warning or error lines.
- **Module 18:** its source was not supplied. The proofs here only go through if `matPR M` unfolds to `matTrace M ^ 2 / matFrobSq M`, with `matTrace` the diagonal sum and `matFrobSq` the entrywise sum of squares. I inferred those shapes; I did not read them.
- **Registry scripts:** the coherence_lattice bootstrap scripts were not run, for the same reason.

## P0 — none

## P1 — must fix (prose only)

**P1-1. HARD BOUNDARY (i) describes a different model from the one proven.**
It says "an `r`-dimensional signal subspace with uniform variance `s2` and a `(D - r)`-dimensional isotropic noise complement with variance `sig2`, with all filters diagonal". The Lean is narrower on both counts:
- **Noise:** `noiseCov D sig2` is `sig2·I` on all `D` modes, so `C` has eigenvalue `s2 + sig2` on `S` and `sig2` on `Sᶜ`. Every headline result depends on that noise floor inside the signal zone (the `s2/sig2` ceiling, the collapse ratio, `rho_raw = 1 + s2/sig2`). With noise only on the complement, the formulas would differ.
- **Filters:** Parts 1, 2 and 4(b–d) cover only two-zone filters, one positive scalar on `S` and one on `Sᶜ`. General diagonal weights appear only in 4(a). The "isotropy maximizer" is unique only within that family, and only up to a common positive scale.

**P1-2. "Wiener" is never defined in the header, and the name points at a different filter.**
- **What the Lean defines:** `wWienerS/N` are `√(λ/(λ+μ))` applied to the eigenvalues `λ` of the total covariance, with `μ` a free parameter.
- **What the name suggests:** the MMSE Wiener filter of the module's own `s2`/`sig2` model has gain `s2/(s2+sig2)` on `S` and `0` on `Sᶜ`. That filter is outside the positive-filter family, and for it `r < matPR` and `traceSNR < s2/sig2` both become equalities.
- **Fix:** state the weights in the header (or a boundary item iv), and scope "Wiener shrinkage strictly beats…" to `traceSNR` only. By conjunct 2 of Theorem 2, every positive two-zone filter with `wS > wN` beats raw in `traceSNR`; nothing is specific to this family.

## P2 — hygiene and imprecision

1. **Part 4(a) hypothesis mismatch.** The header and docstring say `k ∈ S`; the Lean quantifies over every `k : Fin D` and never mentions `S`.
   - The Lean is stronger, so the prose is implied. But "signal", "under-rank" and "centroids" are labels only: `u`, `v` are arbitrary vectors and there is no rank notion.
   - The conjunct is independent of every hypothesis of Theorem 4. Only Theorem 5 supplies `0 ∈ sigSet8`.
2. **"Four-tier ordering (Truncation, Full Whitening, Ridge, Raw, Wiener)"** lists five names. Truncation appears in neither chain.
3. **Omitted positivity hypotheses.**
   - Header Part 3(b) and NodeMeta title 3 list hypotheses but omit `0 < wS_w`.
   - NodeMeta title 1 omits `0 < wS, 0 < wN`.
   - Titles 2 and 4 state no hypotheses.
   - The prose as written fails at the degenerate filter (`wS = wN = 0` satisfies the balance equation). The docstrings on the theorems themselves are correct.
4. **`ncNoiseToSignal` is a definition, not a derived quantity.**
   - It equals `(q/n)·(filtered noise variance / filtered signal variance)²`, a squared variance ratio.
   - The amplification factor `(1 + s2/sig2)²` does not depend on `n`, `D` or `r`; "finite-sample" enters only through the floor.
   - Boundary (ii) should say "defines" rather than "formalizes the exact … formula". The module title line and theorem name drop "algebraic".
5. **"Non-vanishing floor"** is non-vanishing in SNR at fixed `n`; `(D-r)/n` goes to 0 as `n` grows.
6. **"Saturation ceiling":** the Lean proves a strict upper bound `r/(D-r)` only, with no tightness or limit statement.
7. **Unformalized glosses**, all true but not conjuncts:
   - "(equivalently `γ_white ≤ γ₁ < γ₂`)";
   - "equality iff `rho = 1`" (the Lean iff uses the balance equation);
   - header 1(c) is stated for `twoZonePR`, the Lean for `matPR`;
   - `γ_raw = 1`.
8. **"Full whitening"** means whitening the total covariance. Noise is already white here, so raw is the noise-whitened space. This deserves one line in the boundary.
9. **Minor.**
   - `wWhite`, `wRidge μ`, `wRaw`, `wWiener μ` are not identifiers (raw is the literal `1 1`).
   - "Theorem 1a–4a" labels have no "b".
   - The `zoneFilter` docstring says "Positive" but the def is unconstrained.
   - `wWhiteN`, `wRidgeN`, `wWienerN` carry no docstring.
   - "Exact" is applied to strict inequalities.
   - `Σ_B`, `Σ_W` in the `traceSNR` docstring are undefined.
   - `paper :=` is self-referential.

## Truth of the statements (hand-checked)

Write `q = D − r`.

- **Theorem 1.**
  - Deficit: `(r+q)(rρ²+q) − (rρ+q)² = rq(ρ−1)²`.
  - Lower bound: `(rρ+q)² − r(rρ²+q) = q(r(2ρ−1)+q) > 0` for `ρ ≥ 1`.
  - Anti-monotonicity: the cross-multiplied difference is `rq(ρ₂−ρ₁)[r(2ρ₁ρ₂−ρ₁−ρ₂) + q(ρ₁+ρ₂−2)]`, positive for `1 ≤ ρ₁ < ρ₂`.
  - The iff with the balance equation holds since `wN²·sig2 > 0`.
- **Theorem 2.**
  - The traces are `r·wS²·s2` and `(r·wS² + q·wN²)·sig2`, giving the `γ` formula.
  - White is `r·s2/(D·sig2 + q·s2)`, raw is `r·s2/(D·sig2)`, ratio `D·sig2/(D·sig2 + q·s2) < 1`.
  - The ceiling reduces to `0 < r·D·sig2`.
  - Conjunct 4 follows from Theorem 1 plus monotonicity.
- **Theorem 3.** The balance equation turns `(wN²·sig2)²` into `(wS²(s2+sig2))²`; the ratio is `(s2+sig2)²/sig2²`; the floor reduces to `s2² < (s2+sig2)²`.
- **Theorem 4.**
  - `γ_white = sig2/(s2+sig2)`, `γ_ridge = (sig2+μ)/(s2+sig2+μ)`, `γ_wiener = (s2+sig2)(sig2+μ)/(sig2(s2+sig2+μ))`.
  - Each strict step reduces to `0 < s2·μ`.
  - All four `rho` values are ≥ 1, so the reverse `matPR` chain follows from Theorem 1.

No hypothesis set is contradictory; Theorem 5 instantiates all four.

## Theorem 5 witness values (D=256, r=8, q=248, n=112, s2=9, sig2=1, μ=1)

| Quantity | Hand value | Lean claim |
|---|---|---|
| `matPR` white | `ρ=1` → 256 | 256 ✓ |
| `matPR` raw | `ρ=10`: 328²/1048 = 13448/131 ≈ 102.656 | 13448/131, in (102, 103) ✓ |
| `traceSNR` white | 72/2488 = 9/311; 279 < 311 | 9/311 < 1/31 ✓ |
| `traceSNR` raw | 72/256 | 9/32 ✓ |
| collapse ratio | 256/2488 | 32/311 ✓ |
| amplification | (1+9)² | 100 ✓ |
| floor | 248/112 ≈ 2.214; white = 24800/9072 ≈ 2.734 | 2 < 248/112 < white ✓ |
| `γ` (white, ridge, raw, Wiener) | 1/10, 2/11, 1, 20/11 | chain ✓ |
| `traceSNR` chain | 9/311 ≈ 0.0289 < 18/343 ≈ 0.0525 < 9/32 ≈ 0.2813 < 180/361 ≈ 0.4986 < 9 | ✓ |
| `matPR` chain | 8 < 53.52 < 102.66 < 251.16 < 256 | ✓ |
| truncation | (0·6)² + 255·(1·0)² = 0, with `u ≠ v`; `0 ∈ sigSet8` | ✓ |

## Axioms

- All five theorems depend on exactly `[propext, Classical.choice, Quot.sound]`.
- There is no `sorryAx` and no `Lean.ofReduceBool`, consistent with `sigSet8_card` using `decide` rather than `native_decide`.
- The header's "subset of" claim is true.

## NodeMeta

- All five declarations use valid fields and constructors from `Foundation/Meta.lean`.
- `kind := .proven` matches the transcript.
- `root := .mathematics` matches the visible statements, which contain no spine objects.
- `imports := []` is correct under Meta's definition, since no external result is taken as a hypothesis.
- `rung := 0` matches the file location.
- The titles match the Lean apart from P1-2 and P2 items 1–3.

## To clear the condition

Rewrite HARD BOUNDARY (i) per P1-1 and define the Wiener weights per P1-2, then refreeze under a new SHA and re-run the five `#print axioms` lines. The P2 items are optional for the pass.
