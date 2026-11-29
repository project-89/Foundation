## 1. Executive Verdict

**CONDITIONAL PASS (0 P0, 5 P1, 11 P2)**

All 15 kernel statements are mathematically correct as stated. I re-derived each by hand and found no wrong sign, constant, or missing hypothesis in any Lean statement. The five blockers are all gaps between what the docs/titles/witness claim and what the statements export. Each is fixable by string edits or a few extra conjuncts in the witness.

This session had no file or shell access, so I worked only from the pasted source and registry diff. I did not re-run the build; your receipts are taken as given. Upstream definitions (`frobSq`, `nematicCov`, `participationRatio`, `tangProj`, `loheRHS`, `gibbs*`) are inferred from how this file unfolds them.

## 2. Theorem-by-Theorem Audit Table

| # | Node | Math | Edge cases | Statement ↔ docs/title |
|---|---|---|---|---|
| 1 | `nematic_lohe_free_energy_gram_equivalence` | ✓ | ✓ | ✓ (P2-4) |
| 2 | `spectral_waterfilling_unique_maximizer` | ✓ | ✓ | ✓ (P2-4) |
| 3 | `nematic_rank_saturation_and_ambient_invariance` | ✓ | ✓ | ✓ |
| 4 | `nematic_saturation_vs_fullrank_spectral_witness` | ✓ | ✓ (P2-7) | **P1-5** |
| 5 | `unit_sphere_cone_pr_upper_bound` | ✓ | ✓ | ✓ |
| 6 | `unit_sphere_cone_pr_sharp_witness` | ✓ | ✓ | **P1-5** |
| 7 | `quaternion_scalar_bias_pr_collapse` | ✓ | ✓ | **P1-2** |
| 8 | `matrix_sym_skew_frob_pythagorean_and_witness` | ✓ | ✓ | ✓ (P2-3) |
| 9 | `jordanWielandt_symm_and_paired_eigen` | ✓ | ✓ | ✓ |
| 10 | `bipartite_bilinear_reconstruction_and_product_sphere` | ✓ | ✓ | **P1-2** |
| 11 | `causal_prefix_nematic_state_equivalence` | ✓ | ✓ | ✓ (P2-2) |
| 12 | `causal_prefix_nematic_loheRHS_spine_weld` | ✓ | ✓ | ✓ (P2-11) |
| 13 | `sherman_morrison_causal_burg_precision_update` | ✓ | ✓ | **P1-2** |
| 14 | `tied_boundary_softmax_entropy_law` | ✓ | ✓ | **P1-1** |
| 15 | `module16_nonvacuity_witness` | ✓ | n/a | **P1-3, P1-4** |

Derivation notes (G = ZZᵀ, C = `nematicCov`, m = `meanVec`):

1. **Gram equivalence.**
   - Expanding −(γ/4N)[‖G‖² − 2(N/γ)⟨G,K⟩ + (N/γ)²‖K‖²] + (N/4γ)‖K‖² gives ½⟨K,G⟩ − (γ/4N)‖G‖². ✓
   - Tr(ZᵀKZ) = ⟨K,ZZᵀ⟩ needs no symmetry of K. ✓
   - The crowding bridge forces `nematicCrowdingEnergy = ¼‖C‖²` (inferred).
   - Edges: D = 0 and γ < 0 are fine; N = 0 and γ = 0 are excluded.
2. **Water-filling.**
   - S(ν) is continuous and nonincreasing, S(M) = 0, S(M−N) ≥ N, and S is strictly decreasing wherever S > 0, so ∃!. ✓
   - With a_k = (N/γ)λ_k − ν: J(μ*) − J(μ) = (γ/N)∑(μ*_k − a_k)μ_k + (γ/2N)∑(μ_k − μ*_k)². This uses (a_k − μ*_k)μ*_k = 0 and ∑(μ* − μ) = 0; both terms are ≥ 0. ✓
   - γ/(2N) is the sharp modulus. m = 0 is excluded and only existence needs it.
3. **Rank saturation.**
   - μ = diag(UᵀGU) ≥ 0 with ∑μ = N, so F = ½∑λμ − (γ/4N)‖UᵀGU‖² ≤ ½J(μ) ≤ ½J(μ*). ✓
   - Equality holds iff UᵀGU is diagonal and μ = μ*. ✓
   - PR = N²/∑μ*² ≤ r by Cauchy–Schwarz on the support. ✓
   - Edges: for D < r both sides of the iff are false; D = 0 is vacuous; degenerate λ is fine because U diag(μ*)Uᵀ is a function of K.
4. **Walsh–Hadamard witness.**
   - H4 is symmetric with orthonormal rows. N/γ = 1, max(0, λ−1) = (2,2,0,0), sum 4, support {0,1}. ✓
   - ½J(μ*) = ½·2·(6 − 2) = 4; cross-check F(Z_nem) = ½·12 − ¼·8 = 4. ✓
   - Z_nem rows: 2(¼+¼) = 1; PR = 16/8 = 2. ✓
   - Z_nyst rows: ∑(λ_k/2)·¼ = 1; ‖K‖² = 20; PR = 16/5. ✓
   - H4: PR = 16/4 = 4. ✓
5. **Cone bound.**
   - With u = m/√c and a = uᵀCu: a = mean⟨u,z_i⟩² ≥ c, and ‖C‖² = a² + ‖C − a·uuᵀ‖² ≥ c². ✓
   - With M = aP + ((1−a)/(D−1))Q: ⟨M,C⟩ = ‖M‖² = f(a), and f(a) − f(c) = (a−c)(D(a+c)−2)/(D−1) ≥ 0 when a ≥ c ≥ 1/D. ✓
   - Equality forces a = c; the D(a+c) = 2 branch also gives a = c. ✓
   - Edges: c = 1/D gives PR ≤ D; c = 1 gives PR ≤ 1; c = 0 is guarded; D = 0 is vacuous.
6. **Sharp witness.** z = √c·e₀ ± √(1−c)·e_{j+1} is unit with mean √c·e₀, C = diag(c, (1−c)/(D−1), …), and ‖C‖² = c² + (1−c)²/(D−1). ✓ c = 0 gives PR = D−1; c = 1 gives PR = 1.
7. **Scalar bias.**
   - Scalar coordinates of the mean: ∑_r(m_r/√q)² ≥ (mean_r m_r)² ≥ α². ✓
   - Then ‖C‖² ≥ c² ≥ α⁴. Base+fiber: c ≥ α²/2 and PR ≤ 4/α⁴. ✓
   - Unit blocks force α ≤ 1.
8. **Sym/skew.** ⟨A,B⟩ = ⟨Aᵀ,Bᵀ⟩ = −⟨A,B⟩ for A symmetric and B skew. Jᵀ = −J and J² = −I give JᵀJ = I and ‖J‖² = 2k. ✓ k = 0 only fails the guarded `0 <` conjunct.
9. **Jordan–Wielandt.** H(u;v) = (Mv; Mᵀu) and H(u;−v) = −σ(u;−v). ✓ H² is block-diagonal and ‖H‖² = 2‖M‖². ✓ The result is equation-level and holds for u = v = 0.
10. **Bipartite.** √σ·√σ = σ needs σ ≥ 0, which the statement has. J₁ = e₀(0,−1) + e₁(1,0) checked entrywise. ✓ The 4r-point cov is (1/4r)·4·½·I = I/(2r), so PR = 2r. ✓
11. **Prefix state.** ∑_s⟨z_t,z_s⟩z_s = (∑z_sz_sᵀ)z_t and C(prefixSlice) = S/(t+1). ✓ At t = 0, S = z₀z₀ᵀ. ✓
12. **Weld.** L = −tangentProj(q_t, −g + γ·pn) = tangProj(Z_t, g − γ·state); the sign is correct. ✓ Only `q t` needs to be unit.
13. **Sherman–Morrison.**
    - (A + zzᵀ)P′ = I + z(Pz)ᵀ[1 − (1 + zᵀPz)/den] = I, and P′z = Pz/den. ✓
    - Induction: den₀ = 1 + ‖z₀‖²/ε > 0; with y = P_t v, vᵀP_t v = yᵀA_t y ≥ ε‖y‖², so den ≥ 1. ✓
    - A_t/(t+1) = C_t + (ε/(t+1))I. ✓
14. **Softmax.** H = log Z − ρE[a] gives dH/dρ = −ρ·Var. ✓ C ↦ ρ²C leaves PR fixed, including C = 0. Edges: at ρ = 0 the derivative is 0; for ρ < 0 it is ≥ 0 (see P1-1).
15. **Witness numerics.**
    - ¼ + (¼)/3 = ⅓, so PR = 3 < 4. ✓
    - (4/5)⁻⁴ = 625/256 and 4·625/256 = 625/64. ✓
    - J₁(0,−1) = (1,0) and J₁ᵀ(1,0) = (0,−1). ✓
    - ½[(3/5)(3/5,4/5,0,0) + (1,0,0,0)] = (17/25, 6/25, 0, 0); L = (0, −6/25, 1, 0); ‖L‖² = 661/625. ✓
    - P₀ = diag(½,1), P₁ = ½I, A₁ = 2I. ✓

## 3. Root-Flag & Registry Parity Audit

- **`.mathematics` (13 nodes):** no `loheRHS`, `Coupling` or ℍ object appears in any statement. The "quaternion" theorem uses only `Fin 4 → ℝ`. ✓
- **`.rooted` (2 nodes):** both statements contain `Foundation.Rung0.loheRHS`. The weld's "generic identity, not a `Coupling` drive" disclaimer appears in the header, docstring and title. ✓
- **`imports: []`:** none of the 15 takes a receipt or conditional structure. ✓
- **YAML safety:** all titles are double-quoted with no embedded `"` or `\`. ✓
- **Sort order:** `Spatial…` < `SpectralRankDirected` < `Spine`, and the 15 entries are in byte order. ✓
- **Parity:** 15 `NodeMeta` ↔ 15 YAML entries ↔ 15 `#print axioms` lines, and 2208 + 15 = 2223. ✓ Titles match on read-through; byte-level parity is from your receipt.

Not verifiable from the pasted material:

- **Root tier of upstream objects.** I could not check the tier of `gibbsEntropy`, `nematicCrowdingEnergy` and `nematicInsertField`. If any is spine-tier, the header sentence "the module's ONLY contact with Foundation's substrate spine" is false and becomes a sixth P1.
- **Module attributions.** "Module 12" and "Module 15" are cited but not checkable here.
- **The rest of `registry.yaml`.** I saw only the diff.

## 4. Detailed Findings

### P0
None.

### P1 (blocking)

**P1-1. Softmax title and HARD BOUNDARY (vii) assert a sign that is false for ρ ≤ 0.**
- The title says "d/dρ H(softmax(ρ a)) = -ρ Var_{p(ρ)}(a) ≤ 0". The theorem proves the derivative for every real ρ, and for ρ < 0 with non-constant `a` it is strictly positive.
- (vii) says "dH/dρ = −ρ Var < 0 for non-constant alignments" with no ρ > 0.
- Fix: title "= -ρ Var_{p(ρ)}(a) for every real ρ (≤ 0 on ρ ≥ 0)"; (vii) "< 0 for ρ > 0 and non-constant a (zero at ρ = 0, positive for ρ < 0)".
- While there, change "cosine invariance" to "(unit e_j, ρ > 0)", which is what is exported.

**P1-2. Three titles omit a hypothesis without which the displayed claim is false.**
- `sherman_morrison…`: "(A + z zᵀ)(P − …) = I" has no relation between A and P. Fix: "for symmetric A, P with A P = I and 1 + zᵀ P z ≠ 0".
- `bipartite_bilinear…`: "E_out E_inᵀ = ∑ σ_k u_k v_kᵀ" fails for σ_k < 0 because `Real.sqrt` returns 0. Fix: add "for σ_k ≥ 0". This is the mildest of the three.
- `quaternion_scalar_bias…`: "(1/√2 base + 1/√(2q) fiber) forces PR ≤ 4/α⁴" is false for a non-unit base (a large isotropic base gives PR ≈ d_base). Fix: "1/√2 unit base".

**P1-3. `module16_nonvacuity_witness` omits items its docstring says it certifies.**
- Family 1 exports five facts: the square identity, F = 4, and three PR values. The docstring also claims "unique water-filling ν = 1", "active rank 2", "zero-padded invariance", "global Nematic rank saturation" (the ∀ Z clause) and "unit-sphere" Nyström.
- Family 3 discards the two `normSq (e_out i) = 1` / `normSq (e_in i) = 1` conjuncts. The exported existential therefore does not place the ensemble on S¹ × S¹, which the docstring and the registry title both claim.
- Family 4 exports PR = 2 at ρ = 32/100 and ρ = 1 only; the docstring says "for all ρ ≠ 0".
- Fix (preferred): add the conjuncts; all are already in scope.
  - Family 1: the `hw` projections for the sum, the card, the padded PR, the ∀ Z clause and the unit rows, plus `.1.unique` from Theorem 1b for uniqueness.
  - Family 3: keep the two unit conjuncts.
  - Family 4: `fun ρ hρ => (hlaw.2.1 ρ hρ).trans hpr_e`.
- Alternative: trim the docstring and the title's "S¹×S¹".

**P1-4. The witness's quaternion instance is a one-point ensemble (`Fin 1`), undisclosed and advertised as "nontrivial".**
- With N = 1, PR = 1 whatever α is, so "PR ≤ 625/256" and "PR ≤ 625/64" hold for a reason unrelated to scalar bias (c = 1 in the pure case).
- This is the one judgement call. If your bar for a witness is hypothesis-satisfiability only, it drops to P2.
- Fix: use N = 2 with `b_q i _ = ![4/5, ±3/5, 0, 0]` and `base_4 i = ![±1, 0, 0, 0]`. The scalar mean stays 4/5. By my hand computation (not Lean-checked) this gives c = α² (pure), c = α²/2 (fiber), and PR(z_pure) = 625/337, strictly between 1 and 625/256.
- Alternative: state N = 1 in the docstring and title.

**P1-5. Two theorem docstrings assert facts their statements do not export.**
- 1d: "Unique water-filling threshold is ν = 1". The statement shows only that ν = 1 solves the equation. Fix: export `∀ ν', … → ν' = 1`, or write "ν = 1 solves it (unique by Theorem 1b)".
- 2b: the bullet "`meanVec z = Real.sqrt c • e_0`". Only `normSq (meanVec z) = c` is exported. Fix: add the conjunct (`hmean` already proves it) or delete the bullet.

### P2 (non-blocking)

1. **HARD BOUNDARY (ii) junk sentence is wrong.** At γ = 0, `nematicLoheFreeEnergy` is ½Tr(ZᵀKZ), not junk; the junk sits in the completed-square right side and `waterfillSpec`. `spectralPR` has no N or γ; its junk case is μ = 0.
2. **"Strict causality" is used for non-anticipation.** The state at t reads `Z t` itself. The causality conjuncts in 4a are true by construction (sums over `range (t+1)`).
3. **Definition docstrings describe a layout the code does not have.** For k ≥ 2, `symplecticBlock` is [[0, −I_k],[I_k, 0]], not k diagonal 2×2 blocks. `stackQuatBlocks` is component-major, not contiguous. Both are permutation-equivalent and no theorem is affected. This rests on my recollection that `finProdFinEquiv` sends (a, r) to r + n·a.
4. **Wording.**
   - "Convex" in 1a: F is a concave quadratic in G for γ > 0.
   - "Strictly positive kernel" in 1d: K has zero entries; say positive definite.
   - "Rank-r" in 3c: say r-term, rank ≤ r.
   - "Exact strong-concavity gap" in 1b is an inequality.
5. **Family 3's heading implies links that are not formalized.** No theorem ties 3b's eigenpairs to 3c's charts or normalizes `E_out`/`E_in` rows onto the sphere. The joint embedding's inner product is symmetric. The `∀ M, M = … →` clause in 3c is pure congruence.
6. **Application labels carry no formal content.** "Quaternion" (plain ℝ⁴ blocks), "Burg" (no log-det functional) and "tied" (h is arbitrary) are names only.
7. **The 1d witness sits on the rank transition.** γ = 4 is the largest γ with rank-2 support; modes 3 and 4 have zero slack, and any γ > 4 gives full support. Use γ < 4 or disclose.
8. **HARD BOUNDARY labels and nits.** (iii) cites "part (i)/(ii)" where the header uses (a)/(b). In (vi), "negative" should be "nonpositive", and the identity needs unit `q t`.
9. **"Explicit" constructions are bare existentials.** 2b, 2c(3) and 3c(3) are described as explicit constructions but their statements are `∃`.
10. **Code hygiene.**
    - `outerPair` is never used.
    - `hfun_eq` duplicates `hent_eq`.
    - `hpad_F`/`hpad_pr` duplicate Part 1 of 1c.
    - 1c takes both `Uᵀ * U = 1` and `U * Uᵀ = 1`.
11. **4b title relies on "(S³ ⊂ ℍ)" for the hypothesis.** State ‖q t‖ = 1 explicitly; only `q t` needs it.

## 5. HARD BOUNDARY Audit & Final Verdict

| Item | Verdict |
|---|---|
| (i) deterministic, no empirical claims | Accurate |
| (ii) Frobenius relaxation of unit rows | Relaxation disclosure accurate; junk sentence wrong (P2-1) |
| (iii) 1/D ≤ c needed; uncentered C | Accurate; f(c) > 1/D for c ≠ 1/D confirmed; label mismatch (P2-8) |
| (iv) SVD taken as input | Accurate; should also say (a) is not welded to (b)/(c) (P2-5) |
| (v) O(T d²) is a remark; ridge ε/(t+1) | Accurate |
| (vi) weld scope | Accurate and honest; nits in P2-8 |
| (vii) softmax scope | **Missing ρ > 0 (P1-1)** |

Boundaries worth adding: the witness's N = 1 instance if kept (P1-4), the nominal labels (P2-6), the equation-level scope of 3b, and the marginal γ in 1d (P2-7).

**Final verdict: CONDITIONAL PASS (0 P0, 5 P1, 11 P2).** It clears to UNCONDITIONAL PASS once P1-1 through P1-5 are applied and `gen_views` is re-run, since four titles change. The upstream root-tier check in section 3 must also come back clean.
