/-
Rung 0 (substrate) — SPECTRAL RANK-SATURATION CEILING, CONSTANT-CONE COLLAPSE,
DIRECTED BIPARTITE JORDAN–WIELANDT DILATION, AND CAUSAL PREFIX NEMATIC + TIED-BOUNDARY
SOFTMAX TEMPERATURE LAWS (Module 16 v2 — Fable 5.2 Remediation).

Formalizes four finite-dimensional geometric, variational, spectral, and causal-operator
theorem families motivated by nematic rank saturation, quaternion scalar-bias cone collapse,
non-reciprocal directed latent geometry, `O(T d²)` causal prefix nematic dynamics, and
tied-boundary softmax temperature scaling, together with an explicit `S³ ⊂ ℍ` operator weld
of Part 4's causal prefix nematic step to `Foundation.Rung0.loheRHS`.
**Scope of spine contact:** Part 4's `causal_prefix_nematic_loheRHS_spine_weld` (and its
re-instantiation in `module16_nonvacuity_witness`) is the module's ONLY contact with
Foundation's substrate spine; Parts 1, 2, 3, and the remainder of Part 4 are pure
finite-dimensional mathematics (`root := .mathematics`) with no substrate object in their
statements.
Zero `sorry`, zero custom axioms (`[propext, Classical.choice, Quot.sound]`).

WHAT IS PROVEN (15 registered headline theorems, kernel-checked; zero `sorry`, standard axioms only):
1. **Family 1 — Nematic Rank-Saturation Ceiling & Ambient-Dimension Invariance:**
   - `nematic_lohe_free_energy_gram_equivalence`: for any `Z : Matrix (Fin N) (Fin D) ℝ`,
     `K : Matrix (Fin N) (Fin N) ℝ`, `0 < N`, and `γ ≠ 0`, proves exact Gram-covariance Frobenius
     duality `frobSq (Zᵀ * Z) = frobSq (Z * Zᵀ)`, trace-inner duality
     `Matrix.trace (Zᵀ * K * Z) = frobInner K (Z * Zᵀ)`, exact crowding-energy bridge
     `(γ / (4 * N)) * frobSq (Zᵀ * Z) = γ * N * HourglassWaist.nematicCrowdingEnergy Z`, and exact
     quadratic Gram completion-of-the-square equivalence (concave in `G = Z * Zᵀ` for `γ > 0`)
     `nematicLoheFreeEnergy K γ Z = -(γ / (4 * N)) * frobSq (Z * Zᵀ - (N / γ) • K) + (N / (4 * γ)) * frobSq K`.
   - `spectral_waterfilling_unique_maximizer`: for `0 < m`, `0 < γ`, `0 < N`, and any real spectrum
     `λ : Fin m → ℝ`:
     (a) proves existence AND uniqueness of the water-filling threshold `ν : ℝ` solving
         `∑ k, max 0 ((N / γ) * λ k - ν) = N`;
     (b) for any `ν` satisfying that sum identity, `μ* k := max 0 ((N / γ) * λ k - ν)` is feasible,
         satisfies exact threshold support `μ* k = 0 ↔ λ k ≤ (γ / N) * ν` and
         `0 < μ* k ↔ (γ / N) * ν < λ k`, and uniquely globally maximizes
         `spectralObj λ γ N μ = ∑ k, (λ k * μ k - (γ / (2 * N)) * (μ k)²)` over `{μ ≥ 0 | ∑ μ = N}`
         with strong-concavity gap inequality
         `spectralObj λ γ N μ ≤ spectralObj λ γ N μ* - (γ / (2 * N)) * ∑ k, (μ k - μ* k)²`
         and equality iff `μ = μ*`.
   - `nematic_rank_saturation_and_ambient_invariance`:
     (a) zero-padding `Z : Matrix (Fin N) (Fin D₁) ℝ` into `D₂ ≥ D₁` identically preserves pairwise
         inner products, row norms, `Z * Zᵀ`, `nematicLoheFreeEnergy K γ Z`, `frobSq (nematicCov Z)`,
         and `participationRatio Z`;
     (b) for any orthogonal `U` (`Uᵀ * U = 1`), `K = U * diagonal λ * Uᵀ`, `0 < N`,
         `0 < γ`, and water-filling `(ν, μ*)` with active support size `r = |{k | (N/γ) λ_k > ν}|`:
         every `Z : Matrix (Fin N) (Fin D) ℝ` (in ANY ambient `D`) with `frobSq Z = N` satisfies
         `nematicLoheFreeEnergy K γ Z ≤ (1 / 2) * spectralObj λ γ N μ*`, with equality iff
         `Z * Zᵀ = U * diagonal μ* * Uᵀ` (forcing `participationRatio Z = spectralPR μ* ≤ r`);
         and whenever `r ≤ D₁ ≤ D₂`, there exists `Z* : Matrix (Fin N) (Fin D₁) ℝ` with `frobSq Z* = N`
         attaining this global maximum (`participationRatio Z* = spectralPR μ* ≤ r ≤ D₁`), and EVERY
         global maximizer `Z` in `D₂` with `frobSq Z = N` has identical free energy, identical Gram
         matrix, identical covariance Frobenius norm, and identical `participationRatio Z = participationRatio Z* ≤ r ≤ D₁`.
   - `nematic_saturation_vs_fullrank_spectral_witness`: explicit `N = 4, D₁ = 2, D₂ = 4, γ = 4`
     Walsh–Hadamard witness `K = H4 * diagonal ![3, 3, 1, 1] * H4ᵀ` (positive definite; `γ = 4` sits
     at the rank-2/rank-4 transition where `λ_2 = λ_3 = (γ/N) ν = 1`) where the unique water-filling
     threshold is `ν = 1`, every globally optimal fixed-`γ` Nematic embedding (in `D₁ = 2` or `D₂ = 4`,
     witnessed by unit-sphere `Z*_nem`) saturates at active rank `2` and `PR = 2 = D₁ < 4 = D₂`,
     whereas on the same kernel `K` the unit-sphere proportional Nyström/spectral square-root embedding
     (`Z_nyst * Z_nystᵀ = (1/2) • K`) strictly expands effective rank to `PR(Z_nyst) = 16 / 5 > 2`,
     and the whitened spectral eigenvector embedding `Z_white = H4` expands effective rank to
     `PR(Z_white) = 4 = D₂`.

2. **Family 2 — Constant-Cone & Quaternion Scalar-Bias `PR ≤ 1 / c²` Collapse Bound:**
   - `unit_sphere_cone_pr_upper_bound`: for `0 < N`, unit-sphere points (`∀ i, normSq (z i) = 1`),
     and `c := normSq (meanVec z)`:
     (a) `0 ≤ c ≤ 1` and `c² ≤ frobSq (nematicCov z)`, hence `participationRatio z ≤ 1 / c²` for all `c > 0`;
     (b) whenever `2 ≤ D` and `1 / D ≤ c`, proves the sharp dimension-aware bound
         `c² + (1 - c)² / (D - 1) ≤ frobSq (nematicCov z)` and
         `participationRatio z ≤ 1 / (c² + (1 - c)² / (D - 1))`, with exact equality iff
         `nematicCov z = c • outerVec u + ((1 - c) / (D - 1)) • (1 - outerVec u)` (`u = (1/√c) • meanVec z`),
         which forces every point onto the exact cone `∀ i, dot u (z i) = √c`.
   - `unit_sphere_cone_pr_sharp_witness`: for EVERY `2 ≤ D` and EVERY `c ∈ [0, 1]` (hence every
     `c ∈ [1 / D, 1]`), proves existence of an `N = 2 * (D - 1)` symmetric-cone unit ensemble around
     `e_0` (realized explicitly in the proof) attaining exact equality `meanVec z = √c • e_0`,
     `normSq (meanVec z) = c`, `frobSq (nematicCov z) = c² + (1 - c)² / (D - 1)`, and
     `participationRatio z = 1 / (c² + (1 - c)² / (D - 1))`.
   - `quaternion_scalar_bias_pr_collapse`:
     (a) pure stacked `q` unit 4D blocks (`0 < N`, `0 < q`, `D = 4 * q`, scaled by `1 / √q`):
         if the block-averaged first-coordinate ("scalar") mean satisfies `(1 / q) ∑_r (meanVec_r 0) ≥ α > 0`,
         then `∀ i, normSq (z i) = 1`, `α² ≤ normSq (meanVec z)`, `α⁴ ≤ frobSq (nematicCov z)`, and
         `participationRatio z ≤ 1 / α⁴` independent of `q` and `D = 4 * q`;
     (b) `1 / √2` unit base + `1 / √(2 * q)` unit 4D blocks (`0 < N`, `0 < q`, `D = d_base + 4 * q`):
         under the same scalar-mean hypothesis `≥ α > 0`, proves `∀ i, normSq (z i) = 1`,
         `α² / 2 ≤ normSq (meanVec z)`, `α⁴ / 4 ≤ frobSq (nematicCov z)`, and
         `participationRatio z ≤ 4 / α⁴` independent of `d_base, q, D`;
     (c) mean-centered restoration: for every `0 < D`, proves existence of an antipodal unit ensemble
         (via `ZeroNNFrontier.antipodal_basis_isotropic_equilibrium_witness`) achieving `meanVec = 0`
         and `participationRatio = D`.

3. **Family 3 — Directed Non-Reciprocal Bipartite Jordan–Wielandt Dilation on `S^{r-1} × S^{r-1}`:**
   - `matrix_sym_skew_frob_pythagorean_and_witness`: proves exact orthogonal decomposition
     `M = symPart M + skewPart M`, `frobInner (symPart M) (skewPart M) = 0`,
     `frobSq M = frobSq (symPart M) + frobSq (skewPart M)`, symmetric-approximation blindness
     `∀ S, Sᵀ = S → frobSq (S - M) = frobSq (S - symPart M) + frobSq (skewPart M) ≥ frobSq (skewPart M)`,
     and for every `0 < k` constructs the explicit `2k × 2k` skew-symmetric orthogonal matrix
     `J_k = symplecticBlock k` (`[[0, -I_k], [I_k, 0]]`, permutation-equivalent to `k` diagonal
     `2×2` symplectic blocks) with `symPart J_k = 0`, `J_kᵀ * J_k = 1`, `J_k * J_kᵀ = 1`,
     `frobSq J_k = 2 * k > 0`, and `∀ S, Sᵀ = S → 2 * k ≤ frobSq (S - J_k)`.
   - `jordanWielandt_symm_and_paired_eigen`: for `H(M) = Matrix.fromBlocks 0 M Mᵀ 0` on `Fin m ⊕ Fin n`,
     proves exact symmetry `H(M)ᵀ = H(M)`, exact square `H(M) * H(M) = fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M)`,
     exact Frobenius doubling `∑ a, ∑ b, (H(M) a b)² = 2 * frobSq M`, and exact equation-level paired
     eigen-correspondence `(M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔ H(M) *ᵥ Sum.elim u v = σ • Sum.elim u v`
     `↔ (H(M) *ᵥ Sum.elim u v = σ • Sum.elim u v ∧ H(M) *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v))`.
   - `bipartite_bilinear_reconstruction_and_product_sphere`:
     (a) for `∀ k, 0 ≤ σ k`, the bipartite chart `E_out(i, k) = √σ_k u_k(i)`, `E_in(j, k) = √σ_k v_k(j)`
         satisfies exact `r`-term (rank `≤ r`) bilinear reconstruction `dot (E_out i) (E_in j) = ∑_k σ_k u_k(i) v_k(j)`
         (preserving both `symPart` and `skewPart` identically whenever `M` equals that sum),
         plus existence of an exact 2-term factorization of `J_1` with `σ > 0` and zero Frobenius error;
     (b) product-sphere normalization `z_i = productSphereEmbed (e_out i) (e_in i)` for unit `e_out, e_in`
         on `S^{r-1} × S^{r-1}` lies exactly on `S^{2r-1}` (`normSq (z i) = 1`), averages inner products
         `dot (z i) (z j) = (dot (e_out i) (e_out j) + dot (e_in i) (e_in j)) / 2`, and splits mean
         norm `normSq (meanVec z) = (normSq (meanVec e_out) + normSq (meanVec e_in)) / 2`;
     (c) for every `0 < r`, proves existence of a `4 * r`-point product-sphere ensemble on
         `S^{r-1} × S^{r-1}` (realized explicitly in the proof) achieving `normSq (e_out i) = 1`,
         `normSq (e_in i) = 1`, `normSq (z i) = 1`, `meanVec z = 0` (zero cone bias),
         `nematicCov z = (1 / (2 * r)) • 1`, and `participationRatio z = 2 * r`.

4. **Family 4 — Exact `O(T d²)` Causal Prefix Nematic & Sherman–Morrison Precision + Tied-Boundary Softmax Law:**
   - `causal_prefix_nematic_state_equivalence`: for any `Z : ℕ → Fin d → ℝ` and `t : ℕ`, proves:
     (a) exact algebraic identity `prefixNematicPair Z t = prefixNematicState Z t = nematicCov (prefixSlice Z t) *ᵥ Z t`;
     (b) exact incremental covariance recurrence `prefixCovState Z 0 = outerVec (Z 0)`,
         `prefixCovState Z (t + 1) = prefixCovState Z t + outerVec (Z (t + 1))`, and symmetry;
     (c) exact non-anticipative causality (depends only on `s ≤ t`, including `Z t` itself): invariance
         under any future-only perturbation (`∀ s ≤ t, Z' s = Z s`, in particular `Function.update Z τ w`
         for any `t < τ`);
     (d) exact tangent-projection match to Module 15's `LivingMindZMathBridge.nematicInsertField` at `γ_mean = 0`.
   - `causal_prefix_nematic_loheRHS_spine_weld` (`root := .rooted` on `Foundation.Rung0.loheRHS`):
     on `S³ ⊂ ℍ`, for unit `q t` (`‖q t‖ = 1`), identifies `quatToR4 (quatPrefixNematic q t)` with
     `prefixNematicState Z t` and `prefixNematicPair Z t`, proves
     `quatToR4 (loheRHS (q t) (quatPrefixDrive g_t q γ t)) = tangProj (Z t) (quatToR4 g_t - γ • prefixNematicState Z t)`
     `= nematicInsertField (quatToR4 g_t) (nematicCov (prefixSlice Z t)) (meanVec (prefixSlice Z t)) γ 0 (Z t)`,
     exact tangency `⟪loheRHS ..., q t⟫ = 0`, and exact non-anticipative causality under future perturbations `τ > t`.
     *(Honest scope: spine content is the generic operator identity `loheRHS_eq_loheVelocity`, valid
     for any ambient drive; `quatPrefixDrive` is NOT identified with a nonnegative spine `Coupling` drive.)*
   - `sherman_morrison_causal_burg_precision_update`: exact rank-1 Sherman–Morrison precision update
     `P' = P - (1 / (1 + ⟨z, P z⟩)) • outerVec (P *ᵥ z)` and recursive online causal regularized
     precision state `causalBurgPrecision Z ε t` (starting from `(1 / ε) • I` for `0 < ε`):
     (a) general symmetric rank-1 identity `(A + outerVec z) * P' = 1`, `P' * (A + outerVec z) = 1`,
         `(P')ᵀ = P'`, and whitening scaling `P' *ᵥ z = (1 / (1 + ⟨z, P z⟩)) • (P *ᵥ z)` whenever
         `Aᵀ = A`, `Pᵀ = P`, `A * P = 1`, `1 + ⟨z, P z⟩ ≠ 0`;
     (b) for every `0 < ε` and every `t : ℕ`: unconditional positive definiteness
         `ε * normSq v ≤ ⟨v, causalBurgRegCov Z ε t *ᵥ v⟩`, PSD precision
         `0 ≤ ⟨v, causalBurgPrecision Z ε t *ᵥ v⟩` (hence unconditional `0 < 1 + ⟨v, P_t v⟩`),
         exact two-sided inverse `causalBurgRegCov Z ε t * causalBurgPrecision Z ε t = 1` and
         `causalBurgPrecision Z ε t * causalBurgRegCov Z ε t = 1`, exact normalized empirical
         inverse `(nematicCov (prefixSlice Z t) + (ε / (t + 1)) • 1) * ((t + 1) • causalBurgPrecision Z ε t) = 1`,
         and exact non-anticipative causality under any future perturbation `τ > t` for both
         `causalBurgPrecision Z ε t` and the whitening vector `causalBurgPrecision Z ε t *ᵥ Z t`.
   - `tied_boundary_softmax_entropy_law`: for `0 < V`, query `h : Fin d → ℝ`, boundary rows `e : Fin V → Fin d → ℝ`,
     and alignments `a j := dot h (e j)`:
     (a) exact logit scaling `dot h (ρ • e j) = ρ * a j` and scale invariance
         `participationRatio (fun j => ρ • e j) = participationRatio e` for all `ρ ≠ 0` (plus pairwise
         cosine invariance for unit `e j` and `ρ > 0`);
     (b) exact Gibbs weld `softmaxEntropy a ρ = Foundation.Rung0.gibbsEntropy a ρ`,
         `softmaxMean a ρ = gibbsMean a ρ`, `softmaxVar a ρ = gibbsVar a ρ`, probability normalization
         `∑ j, softmaxProb a ρ j = 1`, and strict positivity `0 < softmaxProb a ρ j`;
     (c) exact derivative `HasDerivAt (softmaxEntropy a) (-ρ * softmaxVar a ρ) ρ` for every `ρ : ℝ`
         (`≤ 0` on `ρ ≥ 0`, `= 0` at `ρ = 0`, `≥ 0` on `ρ ≤ 0`), nonnegativity `0 ≤ softmaxVar a ρ`,
         and exact strict-positivity iff `0 < softmaxVar a ρ ↔ ∃ i j, a i ≠ a j`;
     (d) `AntitoneOn (softmaxEntropy a) (Set.Ici 0)` unconditionally, and whenever `a` is non-constant
         (`∃ i j, a i ≠ a j`), proves `-ρ * softmaxVar a ρ < 0` for all `ρ > 0`,
         `StrictAntiOn (softmaxEntropy a) (Set.Ici 0)`, and in particular
         `softmaxEntropy a 1 < softmaxEntropy a (32 / 100)`.

5. **Part 5 — Comprehensive Non-Vacuity Witness (`module16_nonvacuity_witness`, `root := .rooted`):**
   Simultaneously instantiates ALL FOUR theorem families with concrete nontrivial witnesses,
   including the `N = 4, D₁ = 2, D₂ = 4` Walsh–Hadamard rank-saturation vs. Nyström/spectral witness
   (exporting Gram equivalence, unique `ν = 1`, active rank `2`, unit rows, zero-padded invariance,
   and global `∀ Z` saturation at `PR = 2` vs. `PR = 16/5` and `PR = 4`),
   the `D = 4, c = 1/2` sharp cone witness (`PR = 3 < 4`) and nontrivial `N = 2, q = 2` quaternion
   scalar-bias collapse witnesses at `α = 4/5` (pure `D = 8` with `c = 16/25` and
   `1 < PR = 625/337 ≤ 625/256 < 8`; base+fiber `D = 12` with `c = 8/25` and
   `1 < PR = 625/353 ≤ 625/64 < 12`) plus antipodal restoration (`PR = 8`), the `J_1` symplectic
   Jordan–Wielandt + 2-term bipartite (`σ > 0`, zero error) + `S¹ × S¹ ⊂ S³` (`normSq e_out = normSq e_in = normSq z = 1`,
   `meanVec = 0`, `PR = 4`) witness, the `t = 1` `S³` `loheRHS` causal prefix nematic weld with
   nontrivial nonzero attraction, prefix nematic, and tangential velocity `‖L‖² = 661/625` + future
   perturbation `τ = 2` invariance, the `d = 2, ε = 1, t = 1` Sherman–Morrison causal Burg precision
   inverse + `τ = 2` invariance witness, and the `V = 2` tied-boundary softmax strict entropy drop
   from `ρ = 32/100` to `ρ = 1` at constant `PR = 2` for all `ρ ≠ 0`.

HARD BOUNDARY (do not round up):
- (i) All theorems are deterministic finite-dimensional algebraic, spectral, geometric, and calculus
      identities/bounds; no empirical corpus accuracy, stochastic optimization convergence, or
      runtime hardware benchmark is formalized here.
- (ii) In Family 1, `nematic_rank_saturation_and_ambient_invariance` optimizes over the Frobenius
       trace constraint `frobSq Z = N` (which is a relaxation of row-wise unit-sphere normalization
       `∀ i, normSq (Z i) = 1`, and coincides with `∀ i, normSq (Z i) = 1` whenever the optimal
       eigenvectors `U` yield uniform diagonal entries `∑_k μ*_k U_{i,k}² = 1`, as certified in
       the Walsh–Hadamard witness `nematic_saturation_vs_fullrank_spectral_witness`). Note that in
       Theorem 1d, `γ = 4` sits at the rank-2/rank-4 transition (`λ_2 = λ_3 = (γ/N) ν = 1`, zero
       slack; any `γ > 4` activates all four modes). Outside the theorem domains: at `γ = 0`,
       `nematicLoheFreeEnergy` evaluates to `(1 / 2) Tr(Zᵀ K Z)` (well-defined), while Lean's
       division-by-zero junk value `0` appears in the completed-square RHS and `waterfillSpec` at
       `γ = 0`, in `nematicLoheFreeEnergy` at `N = 0`, and in `spectralPR μ` when `∑ μ_k² = 0`
       (e.g., `μ = 0`).
- (iii) In Family 2, `unit_sphere_cone_pr_upper_bound` part (b) requires `1 / D ≤ c`; for `c < 1 / D`,
        `c² + (1 - c)² / (D - 1) > 1 / D` can strictly exceed `frobSq (nematicCov z)` (e.g., at an
        isotropic ensemble where `c = 0` and `frobSq C = 1 / D`). Part (a) (`PR ≤ 1 / c²`) requires
        `0 < c` (`c² ≤ frobSq C` holds unconditionally for all `c ≥ 0`). `nematicCov` is the
        uncentered empirical second-moment tensor `(1 / N) ∑ z_i z_iᵀ`, coinciding with centered
        covariance iff `meanVec z = 0`.
- (iv) In Family 3, `jordanWielandt_symm_and_paired_eigen` is an equation-level equivalence (valid
       for all `u, v`, including `u = v = 0`). `bipartite_bilinear_reconstruction_and_product_sphere`
       part (a) takes an `r`-term decomposition `σ_k ≥ 0, u_k, v_k` as input and proves exact
       bilinear reconstruction (existence of a general matrix SVD is not re-proved here; for `J_1`
       an exact 2-term factorization is proved). Parts 3a, 3b, 3c(a), and 3c(b–c) are standalone
       geometric results: no theorem welds 3b's eigenpairs into 3c(a)'s charts or row-normalizes
       `E_out`/`E_in` onto the sphere, and 3c(b)'s joint inner product `dot (z i) (z j)` is symmetric.
- (v) In Family 4, `causal_prefix_nematic_state_equivalence` and
      `sherman_morrison_causal_burg_precision_update` prove the exact algebraic identities, rank-1
      incremental covariance/precision recurrences, two-sided invertibility, and non-anticipative
      causality (depending only on `s ≤ t`, including `Z t` itself, and invariant under future
      perturbations `τ > t`) of the prefix state operators; the `O(T d²)` vs. `O(T² d)` / `O(T d³)`
      asymptotic operation counts are mathematical remarks about the algebraically equal formulas,
      not a formalized Turing-machine or RAM complexity bound. For `causalBurgRegCov`, the effective
      empirical ridge parameter at step `t` is `ε / (t + 1)` because
      `causalBurgRegCov Z ε t = ε I + ∑_{s ≤ t} z_s z_sᵀ = (t + 1) (nematicCov (prefixSlice Z t) + (ε / (t + 1)) I)`.
- (vi) **Honest scope of `causal_prefix_nematic_loheRHS_spine_weld` (`.rooted`):** this theorem
       (and its re-instantiation in `module16_nonvacuity_witness`) is the module's ONLY contact with
       Foundation's substrate spine (verified: upstream `gibbsEntropy`, `nematicCrowdingEnergy`, and
       `nematicInsertField` are `.mathematics` and not in `tools/GenViews.lean`'s `spineRootedObjects`).
       Its spine content is the generic operator identity `Foundation.Rung0.loheRHS_eq_loheVelocity`
       (requiring unit `q t`, i.e., `‖q t‖ = 1`), which matches `loheRHS z g` to `-tangentProj z g`
       for ANY ambient drive `g : ℍ`. `quatPrefixDrive` is NOT identified with a nonnegative spine
       `Coupling` drive (the repulsive prefix nematic term has nonpositive effective coupling
       `-γ ⟪q t, q s⟫ / (t + 1)` when `γ ≥ 0` and `⟪q t, q s⟫ ≥ 0`).
- (vii) In Family 4, `tied_boundary_softmax_entropy_law` proves exact scale invariance of
        `participationRatio` (`ρ ≠ 0`) and cosine geometry (unit `e_j`, `ρ > 0`) alongside exact
        entropy derivative `dH/dρ = -ρ Var_{p(ρ)}(a)` for every `ρ : ℝ`, hence strictly negative
        `dH/dρ < 0` for `ρ > 0` and non-constant alignments `a` (zero at `ρ = 0`, strictly positive
        for `ρ < 0`); it formalizes the deterministic initial-temperature mechanism of boundary-norm
        scaling, not downstream stochastic gradient descent trajectories.
- (viii) **Nominal application labels:** "quaternion" blocks in `quaternion_scalar_bias_pr_collapse`
         are plain `Fin 4 → ℝ` vectors (no `ℍ` multiplication enters the statement), "Burg" in
         `sherman_morrison_causal_burg_precision_update` refers to the regularized inverse-covariance
         precision matrix (no log-det functional is formalized), and "tied" in
         `tied_boundary_softmax_entropy_law` takes an arbitrary query vector `h : Fin d → ℝ`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.HourglassNematicWaist
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.UnifiedManifoldChain
import Foundation.Rung0_Substrate.LivingMindZMathBridgeLaws
import Foundation.Rung0_Substrate.GibbsEntropy

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.SpectralRankDirected

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.HourglassWaist
open Foundation.Rung0.UnifiedManifold
open Foundation.Rung0.LivingMindZMathBridge
open scoped Matrix BigOperators RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ## Part 0: Shared Matrix & Outer-Product Primitives -/

section MatrixPrimitives

/-- Rank-1 symmetric outer product `u uᵀ : Matrix (Fin d) (Fin d) ℝ`. -/
def outerVec {d : ℕ} (u : Fin d → ℝ) : Matrix (Fin d) (Fin d) ℝ :=
  fun a b => u a * u b

lemma outerVec_transpose {d : ℕ} (u : Fin d → ℝ) : (outerVec u)ᵀ = outerVec u := by
  ext a b; simp [outerVec, mul_comm]

lemma frobInner_comm {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = frobInner B A := by
  unfold frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

lemma frobInner_self {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A A = frobSq A := by
  unfold frobInner frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq (A i j)).symm

lemma frobInner_add_left {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner (A + B) C = frobInner A C + frobInner B C := by
  unfold frobInner
  simp only [Matrix.add_apply, add_mul, Finset.sum_add_distrib]

lemma frobInner_add_right {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (B + C) = frobInner A B + frobInner A C := by
  rw [frobInner_comm, frobInner_add_left, frobInner_comm B A, frobInner_comm C A]

lemma frobInner_sub_left {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner (A - B) C = frobInner A C - frobInner B C := by
  unfold frobInner
  simp only [Matrix.sub_apply, sub_mul, Finset.sum_sub_distrib]

lemma frobInner_sub_right {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (B - C) = frobInner A B - frobInner A C := by
  rw [frobInner_comm, frobInner_sub_left, frobInner_comm B A, frobInner_comm C A]

lemma frobInner_smul_left {m n : ℕ} (c : ℝ) (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner (c • A) B = c * frobInner A B := by
  unfold frobInner
  simp only [Matrix.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum]

lemma frobInner_smul_right {m n : ℕ} (c : ℝ) (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (c • B) = c * frobInner A B := by
  rw [frobInner_comm, frobInner_smul_left, frobInner_comm]

lemma frobInner_neg_right {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (-B) = -frobInner A B := by
  have h : -B = (-1 : ℝ) • B := by simp
  rw [h, frobInner_smul_right]; ring

lemma frobSq_smul {m n : ℕ} (c : ℝ) (A : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (c • A) = c ^ 2 * frobSq A := by
  rw [← frobInner_self, frobInner_smul_left, frobInner_smul_right, frobInner_self]; ring

lemma frobSq_sub {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A - B) = frobSq A - 2 * frobInner A B + frobSq B := by
  have h : A - B = A + (-B) := sub_eq_add_neg A B
  rw [h, frobSq_add, frobInner_neg_right, frobSq_neg]; ring

lemma frobInner_transpose {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner Aᵀ Bᵀ = frobInner A B := by
  unfold frobInner
  rw [Finset.sum_comm]
  rfl

lemma frobSq_transpose {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobSq Aᵀ = frobSq A := by
  rw [← frobInner_self, frobInner_transpose, frobInner_self]

lemma frobInner_mul_left_orth {n m : ℕ} (U : Matrix (Fin n) (Fin n) ℝ)
    (hU : Uᵀ * U = 1) (A B : Matrix (Fin n) (Fin m) ℝ) :
    frobInner (U * A) (U * B) = frobInner A B := by
  unfold frobInner
  have hUtU : ∀ r s : Fin n, (∑ i : Fin n, U i r * U i s) = if r = s then 1 else 0 := by
    intro r s
    have h := congrFun (congrFun hU r) s
    simpa [Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply] using h
  calc
    ∑ i : Fin n, ∑ j : Fin m, (U * A) i j * (U * B) i j
        = ∑ i : Fin n, ∑ j : Fin m,
            (∑ r : Fin n, U i r * A r j) * (∑ s : Fin n, U i s * B s j) := by
          simp only [Matrix.mul_apply]
    _ = ∑ j : Fin m, ∑ r : Fin n, ∑ s : Fin n,
          (∑ i : Fin n, U i r * U i s) * (A r j * B s j) := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun j _ => ?_
          simp_rw [Finset.sum_mul, Finset.mul_sum]
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun r _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun s _ => ?_
          refine Finset.sum_congr rfl fun i _ => by ring
    _ = ∑ j : Fin m, ∑ r : Fin n, A r j * B r j := by
          refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun r _ => ?_
          simp_rw [hUtU r]
          simp
    _ = ∑ r : Fin n, ∑ j : Fin m, A r j * B r j := Finset.sum_comm

lemma frobInner_conj_orth {n : ℕ} (U : Matrix (Fin n) (Fin n) ℝ)
    (hUUt : U * Uᵀ = 1) (A B : Matrix (Fin n) (Fin n) ℝ) :
    frobInner (Uᵀ * A * U) (Uᵀ * B * U) = frobInner A B := by
  have h1 : frobInner (Uᵀ * (A * U)) (Uᵀ * (B * U)) = frobInner (A * U) (B * U) := by
    apply frobInner_mul_left_orth Uᵀ
    simpa [Matrix.transpose_transpose] using hUUt
  have h2 : frobInner (A * U) (B * U) = frobInner A B := by
    rw [← frobInner_transpose (A * U) (B * U), Matrix.transpose_mul, Matrix.transpose_mul]
    rw [frobInner_mul_left_orth Uᵀ (by simpa [Matrix.transpose_transpose] using hUUt)]
    exact frobInner_transpose A B
  simpa [Matrix.mul_assoc] using h1.trans h2

lemma frobSq_conj_orth {n : ℕ} (U : Matrix (Fin n) (Fin n) ℝ)
    (hUUt : U * Uᵀ = 1) (A : Matrix (Fin n) (Fin n) ℝ) :
    frobSq (Uᵀ * A * U) = frobSq A := by
  rw [← frobInner_self, frobInner_conj_orth U hUUt, frobInner_self]

lemma frobSq_diagonal {n : ℕ} (d : Fin n → ℝ) :
    frobSq (Matrix.diagonal d) = ∑ k : Fin n, (d k) ^ 2 := by
  unfold frobSq
  refine Finset.sum_congr rfl fun k _ => ?_
  have h : ∑ l : Fin n, (Matrix.diagonal d k l) ^ 2 =
      ∑ l : Fin n, if k = l then (d k) ^ 2 else 0 := by
    refine Finset.sum_congr rfl fun l _ => by
      by_cases hkl : k = l <;> simp [Matrix.diagonal, hkl]
  rw [h, Finset.sum_ite_eq]; simp

lemma mul_diagonal_mul_transpose_apply {n : ℕ}
    (U : Matrix (Fin n) (Fin n) ℝ) (d : Fin n → ℝ) (i j : Fin n) :
    (U * Matrix.diagonal d * Uᵀ) i j = ∑ k : Fin n, d k * U i k * U j k := by
  rw [Matrix.mul_apply]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Matrix.mul_diagonal, Matrix.transpose_apply]
  ring

lemma frobSq_eq_sum_diag_add_offdiag {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) :
    frobSq M = (∑ k : Fin n, (M k k) ^ 2) +
      ∑ k : Fin n, ∑ l : Fin n, if k = l then (0 : ℝ) else (M k l) ^ 2 := by
  unfold frobSq
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hsplit : ∑ l : Fin n, (M k l) ^ 2 =
      (∑ l : Fin n, if k = l then (M k l) ^ 2 else 0) +
      (∑ l : Fin n, if k = l then (0 : ℝ) else (M k l) ^ 2) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun l _ => by split_ifs <;> ring
  rw [hsplit]
  congr 1
  simp

lemma frobSq_eq_sum_diag_iff_diagonal {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) :
    frobSq M = (∑ k : Fin n, (M k k) ^ 2) ↔ M = Matrix.diagonal (fun k => M k k) := by
  rw [frobSq_eq_sum_diag_add_offdiag M]
  constructor
  · intro h
    have hoff0 : ∑ k : Fin n, ∑ l : Fin n, (if k = l then (0 : ℝ) else (M k l) ^ 2) = 0 := by
      linarith
    have hnn_outer : ∀ k ∈ (Finset.univ : Finset (Fin n)),
        0 ≤ ∑ l : Fin n, if k = l then (0 : ℝ) else (M k l) ^ 2 :=
      fun k _ => Finset.sum_nonneg fun l _ => by split_ifs <;> positivity
    have houter := (Finset.sum_eq_zero_iff_of_nonneg hnn_outer).mp hoff0
    ext k l
    by_cases hkl : k = l
    · subst hkl; simp [Matrix.diagonal]
    · have hinner := (Finset.sum_eq_zero_iff_of_nonneg (fun l' _ => by split_ifs <;> positivity)).mp
        (houter k (Finset.mem_univ k)) l (Finset.mem_univ l)
      simp only [hkl, ↓reduceIte] at hinner
      simp [Matrix.diagonal, hkl, sq_eq_zero_iff.mp hinner]
  · intro hM
    have hoff0 : ∑ k : Fin n, ∑ l : Fin n, (if k = l then (0 : ℝ) else (M k l) ^ 2) = 0 := by
      refine Finset.sum_eq_zero fun k _ => Finset.sum_eq_zero fun l _ => ?_
      by_cases hkl : k = l
      · simp [hkl]
      · have h0 : M k l = 0 := by rw [hM]; simp [Matrix.diagonal, hkl]
        simp [hkl, h0]
    linarith

lemma frobSq_ge_sum_diag_sq {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) :
    (∑ k : Fin n, (M k k) ^ 2) ≤ frobSq M := by
  rw [frobSq_eq_sum_diag_add_offdiag M]
  have hnn : 0 ≤ ∑ k : Fin n, ∑ l : Fin n, if k = l then (0 : ℝ) else (M k l) ^ 2 :=
    Finset.sum_nonneg fun k _ => Finset.sum_nonneg fun l _ => by split_ifs <;> positivity
  linarith

end MatrixPrimitives

/-! ## Part 1: Family 1 — Nematic Rank-Saturation Ceiling & Ambient-Dimension Invariance -/

section Part1NematicRankSaturation

/-- Pairwise Gram matrix `Z Zᵀ : Matrix (Fin N) (Fin N) ℝ` of an ensemble `Z : Matrix (Fin N) (Fin D) ℝ`. -/
def gramMatrix {N D : ℕ} (Z : Matrix (Fin N) (Fin D) ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  Z * Zᵀ

/-- Nematic Lohe free energy functional:
    `F_γ(K, Z) = (1 / 2) Tr(Zᵀ K Z) - (γ / (4 N)) ‖Zᵀ Z‖_F²`. -/
noncomputable def nematicLoheFreeEnergy {N D : ℕ}
    (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ) (Z : Matrix (Fin N) (Fin D) ℝ) : ℝ :=
  (1 / 2 : ℝ) * Matrix.trace (Zᵀ * K * Z) -
    (γ / (4 * (N : ℝ))) * frobSq (Zᵀ * Z)

/-- Diagonal spectral water-filling objective:
    `J(λ, γ, N; μ) = ∑_k (λ_k μ_k - (γ / (2 N)) μ_k²)`. -/
noncomputable def spectralObj {m : ℕ} (lam : Fin m → ℝ) (γ N : ℝ) (μ : Fin m → ℝ) : ℝ :=
  ∑ k : Fin m, (lam k * μ k - (γ / (2 * N)) * (μ k) ^ 2)

/-- Water-filling / soft-thresholded spectrum `μ*_k(ν) = max(0, (N / γ) λ_k - ν)`. -/
noncomputable def waterfillSpec {m : ℕ} (lam : Fin m → ℝ) (γ N ν : ℝ) : Fin m → ℝ :=
  fun k => max 0 ((N / γ) * lam k - ν)

/-- Active spectral support `{k | (N / γ) λ_k > ν}` of the water-filling solution. -/
noncomputable def activeSpectralSupport {m : ℕ} (lam : Fin m → ℝ) (γ N ν : ℝ) : Finset (Fin m) :=
  by classical exact Finset.univ.filter (fun k => ν < (N / γ) * lam k)

/-- Spectral participation ratio `(∑_k μ_k)² / (∑_k μ_k²)` of a nonnegative eigenvalue vector. -/
noncomputable def spectralPR {m : ℕ} (μ : Fin m → ℝ) : ℝ :=
  (∑ k : Fin m, μ k) ^ 2 / (∑ k : Fin m, (μ k) ^ 2)

/-- Zero-padding isometric inclusion of a vector `v : Fin D₁ → ℝ` into `Fin D₂ → ℝ` (`D₁ ≤ D₂`). -/
def zeroPadVec {D₁ D₂ : ℕ} (_hD : D₁ ≤ D₂) (v : Fin D₁ → ℝ) : Fin D₂ → ℝ :=
  fun k => if h : (k : ℕ) < D₁ then v ⟨k, h⟩ else 0

/-- Row-wise zero-padding of `Z : Matrix (Fin N) (Fin D₁) ℝ` into `Matrix (Fin N) (Fin D₂) ℝ`. -/
def zeroPadMat {N D₁ D₂ : ℕ} (hD : D₁ ≤ D₂) (Z : Matrix (Fin N) (Fin D₁) ℝ) :
    Matrix (Fin N) (Fin D₂) ℝ :=
  fun i => zeroPadVec hD (Z i)

lemma frobSq_transpose_mul_eq_mul_transpose {N D : ℕ} (Z : Matrix (Fin N) (Fin D) ℝ) :
    frobSq (Zᵀ * Z) = frobSq (Z * Zᵀ) := by
  unfold frobSq
  calc
    ∑ a : Fin D, ∑ b : Fin D, ((Zᵀ * Z) a b) ^ 2
        = ∑ a : Fin D, ∑ b : Fin D,
            (∑ i : Fin N, Z i a * Z i b) * (∑ j : Fin N, Z j a * Z j b) := by
          refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
          simp only [Matrix.mul_apply, Matrix.transpose_apply, sq]
    _ = ∑ i : Fin N, ∑ j : Fin N,
            (∑ a : Fin D, Z i a * Z j a) * (∑ b : Fin D, Z i b * Z j b) := by
          simp_rw [Finset.sum_mul, Finset.mul_sum]
          calc
            ∑ a : Fin D, ∑ b : Fin D, ∑ i : Fin N, ∑ j : Fin N,
                Z i a * Z i b * (Z j a * Z j b)
                = ∑ a : Fin D, ∑ i : Fin N, ∑ b : Fin D, ∑ j : Fin N,
                    Z i a * Z i b * (Z j a * Z j b) := by
                  refine Finset.sum_congr rfl fun a _ => Finset.sum_comm
            _ = ∑ i : Fin N, ∑ a : Fin D, ∑ b : Fin D, ∑ j : Fin N,
                    Z i a * Z i b * (Z j a * Z j b) := Finset.sum_comm
            _ = ∑ i : Fin N, ∑ a : Fin D, ∑ j : Fin N, ∑ b : Fin D,
                    Z i a * Z i b * (Z j a * Z j b) := by
                  refine Finset.sum_congr rfl fun i _ =>
                    Finset.sum_congr rfl fun a _ => Finset.sum_comm
            _ = ∑ i : Fin N, ∑ j : Fin N, ∑ a : Fin D, ∑ b : Fin D,
                    Z i a * Z j a * (Z i b * Z j b) := by
                  refine Finset.sum_congr rfl fun i _ => ?_
                  rw [Finset.sum_comm]
                  refine Finset.sum_congr rfl fun j _ =>
                    Finset.sum_congr rfl fun a _ =>
                    Finset.sum_congr rfl fun b _ => by ring
    _ = ∑ i : Fin N, ∑ j : Fin N, ((Z * Zᵀ) i j) ^ 2 := by
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
          simp only [Matrix.mul_apply, Matrix.transpose_apply, sq]

lemma trace_transpose_mul_eq_frobInner_gram {N D : ℕ}
    (K : Matrix (Fin N) (Fin N) ℝ) (Z : Matrix (Fin N) (Fin D) ℝ) :
    Matrix.trace (Zᵀ * K * Z) = frobInner K (Z * Zᵀ) := by
  unfold Matrix.trace Matrix.diag frobInner
  calc
    ∑ a : Fin D, (Zᵀ * K * Z) a a
        = ∑ a : Fin D, ∑ j : Fin N, (∑ i : Fin N, Z i a * K i j) * Z j a := by
          refine Finset.sum_congr rfl fun a _ => ?_
          simp only [Matrix.mul_apply, Matrix.transpose_apply]
    _ = ∑ a : Fin D, ∑ i : Fin N, ∑ j : Fin N, K i j * (Z i a * Z j a) := by
          refine Finset.sum_congr rfl fun a _ => ?_
          simp_rw [Finset.sum_mul]
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    _ = ∑ i : Fin N, ∑ j : Fin N, ∑ a : Fin D, K i j * (Z i a * Z j a) := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ i : Fin N, ∑ j : Fin N, K i j * (Z * Zᵀ) i j := by
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
          rw [← Finset.mul_sum]
          simp only [Matrix.mul_apply, Matrix.transpose_apply]

lemma nematicCov_eq_inv_N_smul_transpose_mul {N D : ℕ} (Z : Matrix (Fin N) (Fin D) ℝ) :
    nematicCov Z = ((1 / (N : ℝ)) : ℝ) • (Zᵀ * Z) := by
  ext a b
  simp only [nematicCov, Matrix.smul_apply, smul_eq_mul, Matrix.mul_apply, Matrix.transpose_apply]
  ring

lemma frobSq_nematicCov_eq_inv_sq_mul_gram {N D : ℕ} (Z : Matrix (Fin N) (Fin D) ℝ) :
    frobSq (nematicCov Z) = (1 / ((N : ℝ) ^ 2)) * frobSq (Z * Zᵀ) := by
  rw [nematicCov_eq_inv_N_smul_transpose_mul, frobSq_smul, frobSq_transpose_mul_eq_mul_transpose]
  ring

/-- **Theorem 1a — Exact Quadratic Gram Equivalence for Nematic Lohe Free Energy.**
    For any `0 < N`, `D : ℕ`, `K : Matrix (Fin N) (Fin N) ℝ`, `γ ≠ 0`, and `Z : Matrix (Fin N) (Fin D) ℝ`:
    1. Exact Frobenius duality `frobSq (Zᵀ * Z) = frobSq (Z * Zᵀ)`;
    2. Exact trace duality `Matrix.trace (Zᵀ * K * Z) = frobInner K (Z * Zᵀ)`;
    3. Exact Module 12 crowding-energy bridge `(γ / (4 * N)) * frobSq (Zᵀ * Z) = γ * N * nematicCrowdingEnergy Z`;
    4. Exact quadratic Gram completion of the square (concave in `G = Z * Zᵀ` for `γ > 0`):
       `nematicLoheFreeEnergy K γ Z = -(γ / (4 * N)) * frobSq (Z * Zᵀ - ((N : ℝ) / γ) • K) + ((N : ℝ) / (4 * γ)) * frobSq K`. -/
theorem nematic_lohe_free_energy_gram_equivalence
    {N D : ℕ} (hN : 0 < N) (K : Matrix (Fin N) (Fin N) ℝ)
    (γ : ℝ) (hγ : γ ≠ 0) (Z : Matrix (Fin N) (Fin D) ℝ) :
    frobSq (Zᵀ * Z) = frobSq (Z * Zᵀ) ∧
    Matrix.trace (Zᵀ * K * Z) = frobInner K (Z * Zᵀ) ∧
    (γ / (4 * (N : ℝ))) * frobSq (Zᵀ * Z) =
      γ * (N : ℝ) * HourglassWaist.nematicCrowdingEnergy Z ∧
    nematicLoheFreeEnergy K γ Z =
      -(γ / (4 * (N : ℝ))) * frobSq (Z * Zᵀ - ((N : ℝ) / γ) • K) +
        ((N : ℝ) / (4 * γ)) * frobSq K := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hfrob : frobSq (Zᵀ * Z) = frobSq (Z * Zᵀ) := frobSq_transpose_mul_eq_mul_transpose Z
  have htr : Matrix.trace (Zᵀ * K * Z) = frobInner K (Z * Zᵀ) :=
    trace_transpose_mul_eq_frobInner_gram K Z
  have hcrowd : (γ / (4 * (N : ℝ))) * frobSq (Zᵀ * Z) =
      γ * (N : ℝ) * HourglassWaist.nematicCrowdingEnergy Z := by
    unfold HourglassWaist.nematicCrowdingEnergy
    rw [frobSq_nematicCov_eq_inv_sq_mul_gram, ← hfrob]
    field_simp [hN0]
  have heq : nematicLoheFreeEnergy K γ Z =
      -(γ / (4 * (N : ℝ))) * frobSq (Z * Zᵀ - ((N : ℝ) / γ) • K) +
        ((N : ℝ) / (4 * γ)) * frobSq K := by
    unfold nematicLoheFreeEnergy
    rw [htr, hfrob, frobSq_sub, frobInner_smul_right, frobSq_smul, frobInner_comm (Z * Zᵀ) K]
    field_simp [hN0, hγ]
    ring
  exact ⟨hfrob, htr, hcrowd, heq⟩

/-- **Theorem 1b — Exact Spectral Water-Filling / Soft-Thresholding Optimality & Threshold Uniqueness.**
    For any `0 < m`, `0 < γ`, `0 < N`, and real spectrum `lam : Fin m → ℝ`:
    1. There exists a UNIQUE threshold `ν : ℝ` solving `∑ k, max 0 ((N / γ) * lam k - ν) = N`;
    2. For any `ν : ℝ` solving that sum equation, `μ* := waterfillSpec lam γ N ν` satisfies:
       - feasibility: `∀ k, 0 ≤ μ* k` and `∑ k, μ* k = N`;
       - exact threshold cutoff: `μ* k = 0 ↔ lam k ≤ (γ / N) * ν` and `0 < μ* k ↔ (γ / N) * ν < lam k`;
       - for EVERY feasible `μ` (`∀ k, 0 ≤ μ k` and `∑ k, μ k = N`), strong-concavity gap inequality
         `spectralObj lam γ N μ ≤ spectralObj lam γ N μ* - (γ / (2 * N)) * ∑ k, (μ k - μ* k) ^ 2`,
         hence `spectralObj lam γ N μ ≤ spectralObj lam γ N μ*`, with equality IF AND ONLY IF `μ = μ*`. -/
theorem spectral_waterfilling_unique_maximizer
    {m : ℕ} (hm : 0 < m) (lam : Fin m → ℝ) {γ N : ℝ} (hγ : 0 < γ) (hN : 0 < N) :
    (∃! ν : ℝ, ∑ k : Fin m, waterfillSpec lam γ N ν k = N) ∧
    (∀ ν : ℝ, (∑ k : Fin m, waterfillSpec lam γ N ν k = N) →
      let μ_star := waterfillSpec lam γ N ν
      (∀ k : Fin m, 0 ≤ μ_star k) ∧
      (∑ k : Fin m, μ_star k = N) ∧
      (∀ k : Fin m, μ_star k = 0 ↔ lam k ≤ (γ / N) * ν) ∧
      (∀ k : Fin m, 0 < μ_star k ↔ (γ / N) * ν < lam k) ∧
      (∀ μ : Fin m → ℝ, (∀ k, 0 ≤ μ k) → (∑ k, μ k = N) →
        spectralObj lam γ N μ ≤
          spectralObj lam γ N μ_star - (γ / (2 * N)) * ∑ k : Fin m, (μ k - μ_star k) ^ 2 ∧
        spectralObj lam γ N μ ≤ spectralObj lam γ N μ_star ∧
        (spectralObj lam γ N μ = spectralObj lam γ N μ_star ↔ μ = μ_star))) := by
  have hN0 : N ≠ 0 := hN.ne'
  have hγ0 : γ ≠ 0 := hγ.ne'
  have hS_cont : Continuous (fun ν : ℝ => ∑ k : Fin m, waterfillSpec lam γ N ν k) := by
    unfold waterfillSpec
    refine continuous_finsetSum Finset.univ fun k _ => ?_
    exact continuous_const.max (continuous_const.sub continuous_id)
  have hS_strict : ∀ ν₁ ν₂ : ℝ, ν₁ < ν₂ →
      (∑ k : Fin m, waterfillSpec lam γ N ν₂ k = N) →
      ∑ k : Fin m, waterfillSpec lam γ N ν₂ k < ∑ k : Fin m, waterfillSpec lam γ N ν₁ k := by
    intro ν₁ ν₂ hlt hsum2
    have hle : ∀ k : Fin m, waterfillSpec lam γ N ν₂ k ≤ waterfillSpec lam γ N ν₁ k := by
      intro k
      unfold waterfillSpec
      exact max_le_max_left 0 (by linarith)
    have hex_pos : ∃ k₀ : Fin m, 0 < waterfillSpec lam γ N ν₂ k₀ := by
      by_contra hall
      push Not at hall
      have hzero : ∑ k : Fin m, waterfillSpec lam γ N ν₂ k = 0 := by
        refine Finset.sum_eq_zero fun k _ => le_antisymm (hall k) (le_max_left 0 _)
      linarith
    obtain ⟨k₀, hk₀⟩ := hex_pos
    have hlt_k₀ : waterfillSpec lam γ N ν₂ k₀ < waterfillSpec lam γ N ν₁ k₀ := by
      unfold waterfillSpec at hk₀ ⊢
      have harg : 0 < (N / γ) * lam k₀ - ν₂ := by
        rcases lt_or_ge 0 ((N / γ) * lam k₀ - ν₂) with h | h
        · exact h
        · rw [max_eq_left h] at hk₀; linarith
      rw [max_eq_right harg.le, max_eq_right (by linarith : 0 ≤ (N / γ) * lam k₀ - ν₁)]
      linarith
    exact Finset.sum_lt_sum (fun k _ => hle k) ⟨k₀, Finset.mem_univ k₀, hlt_k₀⟩
  have hex_uniq : ∃! ν : ℝ, ∑ k : Fin m, waterfillSpec lam γ N ν k = N := by
    have hne : (Finset.univ : Finset (Fin m)).Nonempty := ⟨⟨0, hm⟩, Finset.mem_univ _⟩
    obtain ⟨k_max, _, hk_max⟩ := Finset.exists_max_image Finset.univ (fun k => (N / γ) * lam k) hne
    set M : ℝ := (N / γ) * lam k_max
    have hlo_le_hi : M - N ≤ M := by linarith
    have hS_hi : ∑ k : Fin m, waterfillSpec lam γ N M k = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      unfold waterfillSpec
      exact max_eq_left (by linarith [hk_max k (Finset.mem_univ k)])
    have hS_lo : N ≤ ∑ k : Fin m, waterfillSpec lam γ N (M - N) k := by
      have hterm : waterfillSpec lam γ N (M - N) k_max = N := by
        unfold waterfillSpec
        have hsub : (N / γ) * lam k_max - (M - N) = N := by dsimp only [M]; ring
        rw [hsub, max_eq_right hN.le]
      have hsingle : waterfillSpec lam γ N (M - N) k_max ≤
          ∑ k : Fin m, waterfillSpec lam γ N (M - N) k :=
        Finset.single_le_sum (f := fun k => waterfillSpec lam γ N (M - N) k)
          (fun k _ => le_max_left 0 _) (Finset.mem_univ k_max)
      linarith
    have hmem : N ∈ Set.Icc (∑ k : Fin m, waterfillSpec lam γ N M k)
        (∑ k : Fin m, waterfillSpec lam γ N (M - N) k) := ⟨by linarith, hS_lo⟩
    obtain ⟨ν₀, _, hν₀⟩ := intermediate_value_Icc' hlo_le_hi hS_cont.continuousOn hmem
    refine ⟨ν₀, hν₀, ?_⟩
    intro ν hν
    rcases lt_trichotomy ν ν₀ with hlt | rfl | hgt
    · have := hS_strict ν ν₀ hlt hν₀; linarith
    · rfl
    · have := hS_strict ν₀ ν hgt hν; linarith
  refine ⟨hex_uniq, ?_⟩
  intro ν hsum μ_star
  have hnn_star : ∀ k : Fin m, 0 ≤ μ_star k := fun k => le_max_left 0 _
  have hcut0 : ∀ k : Fin m, μ_star k = 0 ↔ lam k ≤ (γ / N) * ν := by
    intro k
    dsimp only [μ_star]; unfold waterfillSpec
    rw [max_eq_left_iff]
    constructor
    · intro h
      have h1 : (N / γ) * lam k ≤ ν := by linarith
      have h2 := mul_le_mul_of_nonneg_left h1 (div_pos hγ hN).le
      have hcancel : (γ / N) * ((N / γ) * lam k) = lam k := by field_simp [hN0, hγ0]
      linarith
    · intro h
      have h1 := mul_le_mul_of_nonneg_left h (div_pos hN hγ).le
      have hcancel : (N / γ) * ((γ / N) * ν) = ν := by field_simp [hN0, hγ0]
      linarith
  have hcutpos : ∀ k : Fin m, 0 < μ_star k ↔ (γ / N) * ν < lam k := by
    intro k
    constructor
    · intro hpos
      by_contra hle
      push Not at hle
      have h0 := (hcut0 k).mpr hle
      linarith
    · intro hlt
      by_contra hle
      push Not at hle
      have h0 : μ_star k = 0 := le_antisymm hle (hnn_star k)
      have := (hcut0 k).mp h0
      linarith
  refine ⟨hnn_star, hsum, hcut0, hcutpos, ?_⟩
  intro μ hμ_nn hμ_sum
  have hgap : spectralObj lam γ N μ_star - spectralObj lam γ N μ =
      (γ / N) * (∑ k : Fin m, (μ_star k - ((N / γ) * lam k - ν)) * μ k) +
        (γ / (2 * N)) * ∑ k : Fin m, (μ k - μ_star k) ^ 2 := by
    unfold spectralObj
    rw [← Finset.sum_sub_distrib]
    have hzero_shift : (γ / N) * ν * (∑ k : Fin m, (μ_star k - μ k)) = 0 := by
      rw [Finset.sum_sub_distrib, hsum, hμ_sum, sub_self, mul_zero]
    have hterm : ∀ k : Fin m,
        (lam k * μ_star k - (γ / (2 * N)) * (μ_star k) ^ 2) -
          (lam k * μ k - (γ / (2 * N)) * (μ k) ^ 2) -
          (γ / N) * ν * (μ_star k - μ k) =
        (γ / N) * ((μ_star k - ((N / γ) * lam k - ν)) * μ k) +
          (γ / (2 * N)) * (μ k - μ_star k) ^ 2 := by
      intro k
      have hcomp : ((N / γ) * lam k - ν - μ_star k) * μ_star k = 0 := by
        dsimp only [μ_star]; unfold waterfillSpec
        rcases le_total 0 ((N / γ) * lam k - ν) with h | h
        · rw [max_eq_right h]; ring
        · rw [max_eq_left h]; ring
      have hident :
          (lam k * μ_star k - (γ / (2 * N)) * (μ_star k) ^ 2) -
            (lam k * μ k - (γ / (2 * N)) * (μ k) ^ 2) -
            (γ / N) * ν * (μ_star k - μ k) =
          (γ / N) * (((N / γ) * lam k - ν - μ_star k) * μ_star k) +
          (γ / N) * ((μ_star k - ((N / γ) * lam k - ν)) * μ k) +
          (γ / (2 * N)) * (μ k - μ_star k) ^ 2 := by
        field_simp [hN0, hγ0]
        ring
      rw [hident, hcomp, mul_zero, zero_add]
    have hsum_eq :
        (∑ k : Fin m, ((lam k * μ_star k - (γ / (2 * N)) * (μ_star k) ^ 2) -
          (lam k * μ k - (γ / (2 * N)) * (μ k) ^ 2))) -
          (γ / N) * ν * (∑ k : Fin m, (μ_star k - μ k)) =
        (γ / N) * (∑ k : Fin m, (μ_star k - ((N / γ) * lam k - ν)) * μ k) +
          (γ / (2 * N)) * ∑ k : Fin m, (μ k - μ_star k) ^ 2 := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum,
        ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun k _ => hterm k
    linarith
  have hlin_nn : 0 ≤ (γ / N) * ∑ k : Fin m, (μ_star k - ((N / γ) * lam k - ν)) * μ k := by
    refine mul_nonneg (div_pos hγ hN).le (Finset.sum_nonneg fun k _ => ?_)
    have hdiff_nn : 0 ≤ μ_star k - ((N / γ) * lam k - ν) := by
      dsimp only [μ_star]; unfold waterfillSpec
      linarith [le_max_right (0 : ℝ) ((N / γ) * lam k - ν)]
    exact mul_nonneg hdiff_nn (hμ_nn k)
  have hquad_nn : 0 ≤ (γ / (2 * N)) * ∑ k : Fin m, (μ k - μ_star k) ^ 2 :=
    mul_nonneg (by positivity) (Finset.sum_nonneg fun k _ => sq_nonneg _)
  have hstrong : spectralObj lam γ N μ ≤
      spectralObj lam γ N μ_star - (γ / (2 * N)) * ∑ k : Fin m, (μ k - μ_star k) ^ 2 := by
    linarith
  have hle : spectralObj lam γ N μ ≤ spectralObj lam γ N μ_star := by linarith
  have hiff : spectralObj lam γ N μ = spectralObj lam γ N μ_star ↔ μ = μ_star := by
    constructor
    · intro heq
      have hq0 : (γ / (2 * N)) * ∑ k : Fin m, (μ k - μ_star k) ^ 2 = 0 := by linarith
      have hcpos : (0 : ℝ) < γ / (2 * N) := by positivity
      have hsum0 : ∑ k : Fin m, (μ k - μ_star k) ^ 2 = 0 :=
        (mul_eq_zero.mp hq0).resolve_left hcpos.ne'
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ => sq_nonneg (μ k - μ_star k))).mp hsum0
      funext k
      have hk := sq_eq_zero_iff.mp (hall k (Finset.mem_univ k))
      linarith
    · intro h; rw [h]
  exact ⟨hstrong, hle, hiff⟩

lemma spectralPR_le_activeSupport_card {m : ℕ} (lam : Fin m → ℝ) {γ N ν : ℝ}
    (hN : 0 < N) (hsum : ∑ k : Fin m, waterfillSpec lam γ N ν k = N) :
    let μ_star := waterfillSpec lam γ N ν
    let r := (activeSpectralSupport lam γ N ν).card
    0 < ∑ k : Fin m, (μ_star k) ^ 2 ∧
    spectralPR μ_star ≤ (r : ℝ) := by
  intro μ_star r
  have hsupp : ∀ k : Fin m, k ∉ activeSpectralSupport lam γ N ν → μ_star k = 0 := by
    intro k hk
    dsimp only [μ_star]; unfold waterfillSpec
    unfold activeSpectralSupport at hk
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hk
    exact max_eq_left (by linarith)
  have hsum_supp : ∑ k ∈ activeSpectralSupport lam γ N ν, μ_star k = N :=
    (Finset.sum_subset (Finset.subset_univ _) fun k _ hk => hsupp k hk).trans hsum
  have hsq_supp : ∑ k ∈ activeSpectralSupport lam γ N ν, (μ_star k) ^ 2 =
      ∑ k : Fin m, (μ_star k) ^ 2 := by
    exact Finset.sum_subset (Finset.subset_univ _) fun k _ hk => by rw [hsupp k hk]; norm_num
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq (activeSpectralSupport lam γ N ν)
    (fun k => μ_star k) (fun _ => (1 : ℝ))
  simp only [mul_one, one_pow, Finset.sum_const, nsmul_eq_mul, hsum_supp, hsq_supp] at hcs
  have hsq_pos : 0 < ∑ k : Fin m, (μ_star k) ^ 2 := by
    by_contra hle
    push Not at hle
    have h0 : ∑ k : Fin m, (μ_star k) ^ 2 = 0 :=
      le_antisymm hle (Finset.sum_nonneg fun k _ => sq_nonneg _)
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ => sq_nonneg (μ_star k))).mp h0
    have hN0 : ∑ k : Fin m, μ_star k = 0 :=
      Finset.sum_eq_zero fun k _ => sq_eq_zero_iff.mp (hall k (Finset.mem_univ k))
    linarith
  have hpr : spectralPR μ_star ≤ (r : ℝ) := by
    unfold spectralPR
    rw [hsum, div_le_iff₀ hsq_pos]
    dsimp only [r]
    linarith
  exact ⟨hsq_pos, hpr⟩

lemma dot_zeroPadVec {D₁ D₂ : ℕ} (hD : D₁ ≤ D₂) (u v : Fin D₁ → ℝ) :
    dot (zeroPadVec hD u) (zeroPadVec hD v) = dot u v := by
  unfold dot zeroPadVec
  have h1 : (∑ k : Fin D₂,
      (if h : (k : ℕ) < D₁ then u ⟨k, h⟩ else 0) *
      (if h : (k : ℕ) < D₁ then v ⟨k, h⟩ else 0)) =
      ∑ k ∈ Finset.range D₂,
        if h : k < D₁ then u ⟨k, h⟩ * v ⟨k, h⟩ else 0 := by
    rw [Fin.sum_univ_eq_sum_range (fun k =>
      (if h : k < D₁ then u ⟨k, h⟩ else 0) * (if h : k < D₁ then v ⟨k, h⟩ else 0))]
    refine Finset.sum_congr rfl fun k _ => by split_ifs <;> ring
  have h2 : (∑ k ∈ Finset.range D₂, if h : k < D₁ then u ⟨k, h⟩ * v ⟨k, h⟩ else 0) =
      ∑ k ∈ Finset.range D₁, if h : k < D₁ then u ⟨k, h⟩ * v ⟨k, h⟩ else 0 := by
    symm
    exact Finset.sum_subset (Finset.range_mono hD) fun k _ hk => by
      simp only [Finset.mem_range, not_lt] at hk
      simp [not_lt.mpr hk]
  rw [h1, h2, ← Fin.sum_univ_eq_sum_range (fun k => if h : k < D₁ then u ⟨k, h⟩ * v ⟨k, h⟩ else 0)]
  refine Finset.sum_congr rfl fun k _ => by simp [k.isLt]

lemma gramMatrix_zeroPadMat {N D₁ D₂ : ℕ} (hD : D₁ ≤ D₂) (Z : Matrix (Fin N) (Fin D₁) ℝ) :
    gramMatrix (zeroPadMat hD Z) = gramMatrix Z := by
  ext i j
  change dot (zeroPadVec hD (Z i)) (zeroPadVec hD (Z j)) = dot (Z i) (Z j)
  exact dot_zeroPadVec hD (Z i) (Z j)

lemma participationRatio_eq_frobSq_div_gram {N D : ℕ} (hN : 0 < N)
    (Z : Matrix (Fin N) (Fin D) ℝ) :
    participationRatio Z = (frobSq Z) ^ 2 / frobSq (Z * Zᵀ) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  unfold participationRatio
  rw [trace_nematicCov_eq_mean_normSq, frobSq_nematicCov_eq_inv_sq_mul_gram]
  have hfrobZ : (∑ i : Fin N, normSq (Z i)) = frobSq Z := by
    unfold frobSq
    refine Finset.sum_congr rfl fun i _ => normSq_eq_sum_sq (Z i)
  rw [hfrobZ]
  field_simp [hN0]

/-- **Theorem 1c — Nematic Rank-Saturation Ceiling & Ambient-Dimension Invariance.**
    1. **Zero-padding invariance (`D₁ ≤ D₂`):** embedding `Z : Matrix (Fin N) (Fin D₁) ℝ` into
       `Fin D₂` via `zeroPadMat hD Z` identically preserves pairwise inner products, row norms,
       `gramMatrix`, `nematicLoheFreeEnergy K γ`, `frobSq (nematicCov Z)`, and `participationRatio Z`;
    2. **Full-matrix rank-saturation ceiling:** for any orthogonal `U` (`Uᵀ * U = 1`),
       `K = U * diagonal lam * Uᵀ`, `0 < N`, `0 < γ`, and water-filling `(ν, μ*)` with active
       support size `r = (activeSpectralSupport lam γ N ν).card`:
       - For EVERY ambient dimension `D : ℕ` and EVERY `Z : Matrix (Fin N) (Fin D) ℝ` with
         `frobSq Z = N`, `nematicLoheFreeEnergy K γ Z ≤ (1 / 2) * spectralObj lam γ N μ*`, with
         equality IF AND ONLY IF `Z * Zᵀ = U * diagonal μ* * Uᵀ`, in which case
         `participationRatio Z = spectralPR μ* ≤ r`;
       - Whenever `r ≤ D₁ ≤ D₂`, there exists `Z* : Matrix (Fin N) (Fin D₁) ℝ` with `frobSq Z* = N`
         attaining this global maximum over ALL ambient dimensions (`participationRatio Z* = spectralPR μ* ≤ r ≤ D₁`),
         and EVERY global maximizer `Z : Matrix (Fin N) (Fin D₂) ℝ` with `frobSq Z = N` satisfies
         identical free energy, identical Gram matrix `Z * Zᵀ = Z* * (Z*)ᵀ`, identical
         `frobSq (nematicCov Z) = frobSq (nematicCov Z*)`, and identical
         `participationRatio Z = participationRatio Z* = spectralPR μ* ≤ r ≤ D₁`. -/
theorem nematic_rank_saturation_and_ambient_invariance
    {N : ℕ} (hN : 0 < N) :
    (∀ {D₁ D₂ : ℕ} (hD : D₁ ≤ D₂) (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ)
      (Z : Matrix (Fin N) (Fin D₁) ℝ),
      (∀ i j : Fin N, dot (zeroPadMat hD Z i) (zeroPadMat hD Z j) = dot (Z i) (Z j)) ∧
      (∀ i : Fin N, normSq (zeroPadMat hD Z i) = normSq (Z i)) ∧
      gramMatrix (zeroPadMat hD Z) = gramMatrix Z ∧
      nematicLoheFreeEnergy K γ (zeroPadMat hD Z) = nematicLoheFreeEnergy K γ Z ∧
      frobSq (nematicCov (zeroPadMat hD Z)) = frobSq (nematicCov Z) ∧
      participationRatio (zeroPadMat hD Z) = participationRatio Z) ∧
    (∀ (U : Matrix (Fin N) (Fin N) ℝ), Uᵀ * U = 1 →
      ∀ (lam : Fin N → ℝ) (γ : ℝ), 0 < γ →
      ∀ (ν : ℝ), (∑ k : Fin N, waterfillSpec lam γ (N : ℝ) ν k = (N : ℝ)) →
      let K := U * Matrix.diagonal lam * Uᵀ
      let μ_star := waterfillSpec lam γ (N : ℝ) ν
      let r := (activeSpectralSupport lam γ (N : ℝ) ν).card
      (∀ {D : ℕ} (Z : Matrix (Fin N) (Fin D) ℝ), frobSq Z = (N : ℝ) →
        nematicLoheFreeEnergy K γ Z ≤ (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star ∧
        (nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star ↔
          Z * Zᵀ = U * Matrix.diagonal μ_star * Uᵀ) ∧
        (nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star →
          participationRatio Z = spectralPR μ_star ∧ participationRatio Z ≤ (r : ℝ))) ∧
      (∀ {D₁ D₂ : ℕ}, r ≤ D₁ → ∀ (hD₁D₂ : D₁ ≤ D₂),
        ∃ Z_star : Matrix (Fin N) (Fin D₁) ℝ,
          frobSq Z_star = (N : ℝ) ∧
          Z_star * Z_starᵀ = U * Matrix.diagonal μ_star * Uᵀ ∧
          nematicLoheFreeEnergy K γ Z_star = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star ∧
          participationRatio Z_star = spectralPR μ_star ∧
          participationRatio Z_star ≤ (r : ℝ) ∧
          participationRatio Z_star ≤ (D₁ : ℝ) ∧
          nematicLoheFreeEnergy K γ (zeroPadMat hD₁D₂ Z_star) = nematicLoheFreeEnergy K γ Z_star ∧
          participationRatio (zeroPadMat hD₁D₂ Z_star) = participationRatio Z_star ∧
          (∀ Z : Matrix (Fin N) (Fin D₂) ℝ, frobSq Z = (N : ℝ) →
            nematicLoheFreeEnergy K γ Z ≤ nematicLoheFreeEnergy K γ Z_star ∧
            (nematicLoheFreeEnergy K γ Z = nematicLoheFreeEnergy K γ Z_star →
              Z * Zᵀ = Z_star * Z_starᵀ ∧
              frobSq (nematicCov Z) = frobSq (nematicCov Z_star) ∧
              participationRatio Z = participationRatio Z_star ∧
              participationRatio Z ≤ (r : ℝ) ∧
              participationRatio Z ≤ (D₁ : ℝ))))) := by
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hpart1 : ∀ {D₁ D₂ : ℕ} (hD : D₁ ≤ D₂) (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ)
      (Z : Matrix (Fin N) (Fin D₁) ℝ),
      (∀ i j : Fin N, dot (zeroPadMat hD Z i) (zeroPadMat hD Z j) = dot (Z i) (Z j)) ∧
      (∀ i : Fin N, normSq (zeroPadMat hD Z i) = normSq (Z i)) ∧
      gramMatrix (zeroPadMat hD Z) = gramMatrix Z ∧
      nematicLoheFreeEnergy K γ (zeroPadMat hD Z) = nematicLoheFreeEnergy K γ Z ∧
      frobSq (nematicCov (zeroPadMat hD Z)) = frobSq (nematicCov Z) ∧
      participationRatio (zeroPadMat hD Z) = participationRatio Z := by
    intro D₁ D₂ hD K γ Z
    have hdot : ∀ i j : Fin N, dot (zeroPadMat hD Z i) (zeroPadMat hD Z j) = dot (Z i) (Z j) :=
      fun i j => dot_zeroPadVec hD (Z i) (Z j)
    have hns : ∀ i : Fin N, normSq (zeroPadMat hD Z i) = normSq (Z i) := fun i => hdot i i
    have hgram : gramMatrix (zeroPadMat hD Z) = gramMatrix Z := gramMatrix_zeroPadMat hD Z
    have hF : nematicLoheFreeEnergy K γ (zeroPadMat hD Z) = nematicLoheFreeEnergy K γ Z := by
      unfold nematicLoheFreeEnergy
      rw [trace_transpose_mul_eq_frobInner_gram, trace_transpose_mul_eq_frobInner_gram,
        frobSq_transpose_mul_eq_mul_transpose, frobSq_transpose_mul_eq_mul_transpose]
      change (1 / 2 : ℝ) * frobInner K (gramMatrix (zeroPadMat hD Z)) -
          (γ / (4 * (N : ℝ))) * frobSq (gramMatrix (zeroPadMat hD Z)) =
        (1 / 2 : ℝ) * frobInner K (gramMatrix Z) -
          (γ / (4 * (N : ℝ))) * frobSq (gramMatrix Z)
      rw [hgram]
    have hcov : frobSq (nematicCov (zeroPadMat hD Z)) = frobSq (nematicCov Z) := by
      rw [frobSq_nematicCov_eq_inv_sq_mul_gram, frobSq_nematicCov_eq_inv_sq_mul_gram]
      change (1 / ((N : ℝ) ^ 2)) * frobSq (gramMatrix (zeroPadMat hD Z)) =
        (1 / ((N : ℝ) ^ 2)) * frobSq (gramMatrix Z)
      rw [hgram]
    have hpr : participationRatio (zeroPadMat hD Z) = participationRatio Z := by
      unfold participationRatio
      rw [trace_nematicCov_eq_mean_normSq, trace_nematicCov_eq_mean_normSq, hcov]
      simp_rw [hns]
    exact ⟨hdot, hns, hgram, hF, hcov, hpr⟩
  refine ⟨hpart1, ?_⟩
  · intro U hUtU lam γ hγ ν hsum K μ_star r
    have hUUt : U * Uᵀ = 1 := mul_eq_one_comm.mp hUtU
    have hwf := (spectral_waterfilling_unique_maximizer hN lam hγ hNpos).2 ν hsum
    have hpr_bound := spectralPR_le_activeSupport_card lam hNpos hsum
    have hbound : ∀ {D : ℕ} (Z : Matrix (Fin N) (Fin D) ℝ), frobSq Z = (N : ℝ) →
        nematicLoheFreeEnergy K γ Z ≤ (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star ∧
        (nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star ↔
          Z * Zᵀ = U * Matrix.diagonal μ_star * Uᵀ) ∧
        (nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star →
          participationRatio Z = spectralPR μ_star ∧ participationRatio Z ≤ (r : ℝ)) := by
      intro D Z hZfrob
      set G : Matrix (Fin N) (Fin N) ℝ := Z * Zᵀ
      set Gtilde : Matrix (Fin N) (Fin N) ℝ := Uᵀ * G * U
      set μ : Fin N → ℝ := fun k => Gtilde k k
      have hGtilde_eq : Gtilde = (Uᵀ * Z) * (Uᵀ * Z)ᵀ := by
        simp only [Gtilde, G, Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc]
      have hμ_nn : ∀ k : Fin N, 0 ≤ μ k := by
        intro k
        change 0 ≤ Gtilde k k
        rw [hGtilde_eq, Matrix.mul_apply]
        exact Finset.sum_nonneg fun a _ => by
          simpa [Matrix.transpose_apply] using mul_self_nonneg ((Uᵀ * Z) k a)
      have hμ_sum : ∑ k : Fin N, μ k = (N : ℝ) := by
        change Matrix.trace Gtilde = (N : ℝ)
        rw [hGtilde_eq, ← frobSq_eq_trace_mul_transpose,
          ← frobInner_self (Uᵀ * Z),
          frobInner_mul_left_orth Uᵀ (by simpa [Matrix.transpose_transpose] using hUUt),
          frobInner_self, hZfrob]
      have htr_eq : Matrix.trace (Zᵀ * K * Z) = ∑ k : Fin N, lam k * μ k := by
        rw [trace_transpose_mul_eq_frobInner_gram]
        change frobInner K G = _
        have hconjK : Uᵀ * K * U = Matrix.diagonal lam := by
          dsimp only [K]
          calc
            Uᵀ * (U * Matrix.diagonal lam * Uᵀ) * U
                = (Uᵀ * U) * Matrix.diagonal lam * (Uᵀ * U) := by simp [Matrix.mul_assoc]
            _ = Matrix.diagonal lam := by rw [hUtU, Matrix.one_mul, Matrix.mul_one]
        rw [← frobInner_conj_orth U hUUt K G, hconjK]
        unfold frobInner
        refine Finset.sum_congr rfl fun k _ => ?_
        simp [Matrix.diagonal, μ, Gtilde]
      have hfrob_G : frobSq (Zᵀ * Z) = frobSq Gtilde := by
        rw [frobSq_transpose_mul_eq_mul_transpose]
        exact (frobSq_conj_orth U hUUt G).symm
      have hfrob_ge : ∑ k : Fin N, (μ k) ^ 2 ≤ frobSq Gtilde := frobSq_ge_sum_diag_sq Gtilde
      have hF_mid_eq : (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ - nematicLoheFreeEnergy K γ Z =
          (γ / (4 * (N : ℝ))) * (frobSq Gtilde - ∑ k : Fin N, (μ k) ^ 2) := by
        unfold nematicLoheFreeEnergy spectralObj
        rw [htr_eq, hfrob_G, Finset.sum_sub_distrib, ← Finset.mul_sum]
        ring
      have hF_le_mid : nematicLoheFreeEnergy K γ Z ≤ (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ := by
        have hc : 0 ≤ γ / (4 * (N : ℝ)) := by positivity
        have hmul : 0 ≤ (γ / (4 * (N : ℝ))) * (frobSq Gtilde - ∑ k : Fin N, (μ k) ^ 2) :=
          mul_nonneg hc (by linarith)
        linarith
      have hwf_μ := hwf.2.2.2.2 μ hμ_nn hμ_sum
      have hF_le : nematicLoheFreeEnergy K γ Z ≤ (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star := by
        linarith [hwf_μ.2.1]
      have hiff : nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star ↔
          Z * Zᵀ = U * Matrix.diagonal μ_star * Uᵀ := by
        constructor
        · intro heq
          have hmid_eq : spectralObj lam γ (N : ℝ) μ = spectralObj lam γ (N : ℝ) μ_star := by
            linarith [hwf_μ.2.1]
          have hμ_eq : μ = μ_star := hwf_μ.2.2.mp hmid_eq
          have hfrob_eq : frobSq Gtilde = ∑ k : Fin N, (μ k) ^ 2 := by
            have hdiff : (γ / (4 * (N : ℝ))) * (frobSq Gtilde - ∑ k : Fin N, (μ k) ^ 2) = 0 := by
              linarith
            have hcpos : 0 < γ / (4 * (N : ℝ)) := by positivity
            have := (mul_eq_zero.mp hdiff).resolve_left hcpos.ne'
            linarith
          have hGtilde_diag : Gtilde = Matrix.diagonal μ_star := by
            rw [← hμ_eq]
            exact (frobSq_eq_sum_diag_iff_diagonal Gtilde).mp hfrob_eq
          calc
            Z * Zᵀ = 1 * G * 1 := by simp [G]
            _ = (U * Uᵀ) * G * (U * Uᵀ) := by rw [hUUt]
            _ = U * (Uᵀ * G * U) * Uᵀ := by simp [Matrix.mul_assoc]
            _ = U * Matrix.diagonal μ_star * Uᵀ := by rw [← hGtilde_diag]
        · intro hG_eq
          have hGtilde_diag : Gtilde = Matrix.diagonal μ_star := by
            dsimp only [Gtilde, G]
            rw [hG_eq]
            calc
              Uᵀ * (U * Matrix.diagonal μ_star * Uᵀ) * U
                  = (Uᵀ * U) * Matrix.diagonal μ_star * (Uᵀ * U) := by simp [Matrix.mul_assoc]
              _ = Matrix.diagonal μ_star := by rw [hUtU, Matrix.one_mul, Matrix.mul_one]
          have hμ_eq : μ = μ_star := by
            funext k; dsimp only [μ]; rw [hGtilde_diag]; simp [Matrix.diagonal]
          have hfrob_eq : frobSq Gtilde = ∑ k : Fin N, (μ_star k) ^ 2 := by
            rw [hGtilde_diag, frobSq_diagonal]
          unfold nematicLoheFreeEnergy spectralObj
          rw [htr_eq, hμ_eq, hfrob_G, hfrob_eq, Finset.sum_sub_distrib, ← Finset.mul_sum]
          ring
      have hpr_eq : nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star →
          participationRatio Z = spectralPR μ_star ∧ participationRatio Z ≤ (r : ℝ) := by
        intro heq
        have hG_eq := hiff.mp heq
        have hfrob_gram : frobSq (Z * Zᵀ) = ∑ k : Fin N, (μ_star k) ^ 2 := by
          rw [hG_eq]
          have h1 : frobSq (U * Matrix.diagonal μ_star * Uᵀ) = frobSq (Matrix.diagonal μ_star) := by
            have := frobSq_conj_orth U hUUt (U * Matrix.diagonal μ_star * Uᵀ)
            have hsimp : Uᵀ * (U * Matrix.diagonal μ_star * Uᵀ) * U = Matrix.diagonal μ_star := by
              calc
                Uᵀ * (U * Matrix.diagonal μ_star * Uᵀ) * U
                    = (Uᵀ * U) * Matrix.diagonal μ_star * (Uᵀ * U) := by simp [Matrix.mul_assoc]
                _ = Matrix.diagonal μ_star := by rw [hUtU, Matrix.one_mul, Matrix.mul_one]
            rw [hsimp] at this
            exact this.symm
          rw [h1, frobSq_diagonal]
        have hpr_val : participationRatio Z = spectralPR μ_star := by
          rw [participationRatio_eq_frobSq_div_gram hN Z, hZfrob, hfrob_gram]
          unfold spectralPR
          rw [hsum]
        exact ⟨hpr_val, hpr_val ▸ hpr_bound.2⟩
      exact ⟨hF_le, hiff, hpr_eq⟩
    refine ⟨fun {D} Z hZ => hbound Z hZ, ?_⟩
    intro D₁ D₂ hrD₁ hD₁D₂
    classical
    let e : Fin r ≃ activeSpectralSupport lam γ (N : ℝ) ν :=
      ((activeSpectralSupport lam γ (N : ℝ) ν).equivFin).symm
    let Z_star : Matrix (Fin N) (Fin D₁) ℝ := fun i a =>
      if h : (a : ℕ) < r then
        Real.sqrt (μ_star (e ⟨a, h⟩).1) * U i (e ⟨a, h⟩).1
      else 0
    have hZstar_gram : Z_star * Z_starᵀ = U * Matrix.diagonal μ_star * Uᵀ := by
      ext i j
      rw [Matrix.mul_apply, mul_diagonal_mul_transpose_apply]
      simp only [Matrix.transpose_apply]
      have h1 : (∑ a : Fin D₁, Z_star i a * Z_star j a) =
          ∑ a : Fin r, μ_star (e a).1 * U i (e a).1 * U j (e a).1 := by
        let g : ℕ → ℝ := fun a =>
          if h : a < r then
            (Real.sqrt (μ_star (e ⟨a, h⟩).1) * U i (e ⟨a, h⟩).1) *
            (Real.sqrt (μ_star (e ⟨a, h⟩).1) * U j (e ⟨a, h⟩).1)
          else 0
        have hr_sum : (∑ a : Fin D₁, Z_star i a * Z_star j a) = ∑ a ∈ Finset.range D₁, g a := by
          rw [← Fin.sum_univ_eq_sum_range g]
          refine Finset.sum_congr rfl fun a _ => ?_
          dsimp only [Z_star, g]; split_ifs <;> ring
        rw [hr_sum]
        have hsub : ∑ a ∈ Finset.range D₁, g a = ∑ a ∈ Finset.range r, g a := by
          symm
          exact Finset.sum_subset (Finset.range_mono hrD₁) fun a _ ha => by
            simp only [Finset.mem_range, not_lt] at ha
            dsimp only [g]
            simp [not_lt.mpr ha]
        rw [hsub, ← Fin.sum_univ_eq_sum_range g]
        refine Finset.sum_congr rfl fun a _ => ?_
        dsimp only [g]
        simp only [a.isLt, ↓reduceDIte]
        have hnn : 0 ≤ μ_star (e a).1 := hwf.1 (e a).1
        calc
          Real.sqrt (μ_star (e a).1) * U i (e a).1 * (Real.sqrt (μ_star (e a).1) * U j (e a).1)
              = (Real.sqrt (μ_star (e a).1) * Real.sqrt (μ_star (e a).1)) *
                  U i (e a).1 * U j (e a).1 := by ring
          _ = μ_star (e a).1 * U i (e a).1 * U j (e a).1 := by rw [Real.mul_self_sqrt hnn]
      have h2 : (∑ a : Fin r, μ_star (e a).1 * U i (e a).1 * U j (e a).1) =
          ∑ k ∈ activeSpectralSupport lam γ (N : ℝ) ν, μ_star k * U i k * U j k := by
        rw [← Finset.sum_coe_sort (activeSpectralSupport lam γ (N : ℝ) ν)
          (fun k => μ_star k * U i k * U j k)]
        exact Fintype.sum_equiv e _ _ (fun _ => rfl)
      have h3 : (∑ k ∈ activeSpectralSupport lam γ (N : ℝ) ν, μ_star k * U i k * U j k) =
          ∑ k : Fin N, μ_star k * U i k * U j k := by
        refine Finset.sum_subset (Finset.subset_univ _) fun k _ hk => ?_
        have hk0 : μ_star k = 0 := by
          dsimp only [μ_star]; unfold waterfillSpec
          unfold activeSpectralSupport at hk
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hk
          exact max_eq_left (by linarith)
        rw [hk0]; ring
      rw [h1, h2, h3]
    have hZstar_frob : frobSq Z_star = (N : ℝ) := by
      rw [frobSq_eq_trace_mul_transpose, hZstar_gram]
      calc
        Matrix.trace (U * Matrix.diagonal μ_star * Uᵀ)
            = Matrix.trace (Uᵀ * (U * Matrix.diagonal μ_star)) := Matrix.trace_mul_comm _ Uᵀ
        _ = Matrix.trace ((Uᵀ * U) * Matrix.diagonal μ_star) := by simp [Matrix.mul_assoc]
        _ = Matrix.trace (Matrix.diagonal μ_star) := by rw [hUtU, Matrix.one_mul]
        _ = ∑ k : Fin N, μ_star k := by simp [Matrix.trace, Matrix.diag, Matrix.diagonal]
        _ = (N : ℝ) := hsum
    have hstar_res := hbound Z_star hZstar_frob
    have hstar_F : nematicLoheFreeEnergy K γ Z_star =
        (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star := hstar_res.2.1.mpr hZstar_gram
    have hstar_pr := hstar_res.2.2 hstar_F
    have hr_le_D1 : (r : ℝ) ≤ (D₁ : ℝ) := Nat.cast_le.mpr hrD₁
    have hpad_star := hpart1 hD₁D₂ K γ Z_star
    refine ⟨Z_star, hZstar_frob, hZstar_gram, hstar_F, hstar_pr.1, hstar_pr.2,
      le_trans hstar_pr.2 hr_le_D1, hpad_star.2.2.2.1, hpad_star.2.2.2.2.2, ?_⟩
    intro Z hZfrob
    have hZ_res := hbound Z hZfrob
    refine ⟨by linarith [hZ_res.1], ?_⟩
    intro hZ_eq
    have hZ_F : nematicLoheFreeEnergy K γ Z = (1 / 2 : ℝ) * spectralObj lam γ (N : ℝ) μ_star := by
      linarith
    have hZ_gram : Z * Zᵀ = Z_star * Z_starᵀ := (hZ_res.2.1.mp hZ_F).trans hZstar_gram.symm
    have hZ_cov : frobSq (nematicCov Z) = frobSq (nematicCov Z_star) := by
      rw [frobSq_nematicCov_eq_inv_sq_mul_gram, frobSq_nematicCov_eq_inv_sq_mul_gram, hZ_gram]
    have hZ_pr := hZ_res.2.2 hZ_F
    exact ⟨hZ_gram, hZ_cov, hZ_pr.1.trans hstar_pr.1.symm, hZ_pr.2,
      le_trans hZ_pr.2 hr_le_D1⟩

/-- Normalized 4×4 orthogonal Walsh–Hadamard matrix `(1 / 2) H_4`. -/
noncomputable def hadamard4 : Matrix (Fin 4) (Fin 4) ℝ :=
  (1 / 2 : ℝ) • !![1, 1, 1, 1; 1, -1, 1, -1; 1, 1, -1, -1; 1, -1, -1, 1]

lemma hadamard4_sq_entry (i j : Fin 4) : (hadamard4 i j) ^ 2 = 1 / 4 := by
  fin_cases i <;> fin_cases j <;> (simp [hadamard4]; norm_num)

lemma hadamard4_transpose : hadamard4ᵀ = hadamard4 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [hadamard4]

lemma hadamard4_mul_self : hadamard4 * hadamard4 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    (simp [hadamard4, Matrix.mul_apply, Fin.sum_univ_four]; try norm_num)

/-- **Theorem 1d — Concrete Witness: Fixed-`γ` Nematic Rank Saturation vs. Full-Rank Spectral/Nyström Expansion.**
    In `N = 4`, `D₁ = 2`, `D₂ = 4`, `γ = 4` with the 4×4 orthogonal Walsh–Hadamard matrix `hadamard4` and
    positive-definite full-rank kernel `K = hadamard4 * diagonal ![3, 3, 1, 1] * hadamard4ᵀ`
    (`γ = 4` sits at the rank-2/rank-4 transition where `λ_2 = λ_3 = (γ / N) ν = 1`):
    1. Unique water-filling threshold is `ν = 1`, `μ* = ![2, 2, 0, 0]`, active support size is `2`;
    2. Explicit unit-sphere (`∀ i, normSq = 1`) embedding `Z_nem` in `D₁ = 2` (and its zero-padded
       lift in `D₂ = 4`) globally maximizes `nematicLoheFreeEnergy K 4` across ALL ambient dimensions
       `D` and ALL `Z` with `frobSq Z = 4` (`F_4 = 4`), yet saturates at `PR(Z_nem) = 2 = D₁ < 4 = D₂`;
    3. Every global maximizer `Z : Matrix (Fin 4) (Fin 4) ℝ` with `frobSq Z = 4` also has `PR(Z) = 2`;
    4. On the exact same kernel `K`, the unit-sphere proportional Nyström/spectral square-root
       embedding `Z_nyst` in `D₂ = 4` (`Z_nyst * Z_nystᵀ = (1 / 2) • K`) strictly expands effective
       rank to `PR(Z_nyst) = 16 / 5 > 2`, and the whitened spectral eigenvector embedding `Z_white = hadamard4`
       strictly expands effective rank to `PR(Z_white) = 4 = D₂ > 16 / 5 > 2`. -/
theorem nematic_saturation_vs_fullrank_spectral_witness :
    let H4 : Matrix (Fin 4) (Fin 4) ℝ := hadamard4
    let lam : Fin 4 → ℝ := ![3, 3, 1, 1]
    let K : Matrix (Fin 4) (Fin 4) ℝ := H4 * Matrix.diagonal lam * H4ᵀ
    let Z_nem : Matrix (Fin 4) (Fin 2) ℝ :=
      fun i a => Real.sqrt 2 * H4 i ⟨a.val, by omega⟩
    let Z_nem_pad : Matrix (Fin 4) (Fin 4) ℝ := zeroPadMat (by omega : 2 ≤ 4) Z_nem
    let Z_nyst : Matrix (Fin 4) (Fin 4) ℝ :=
      fun i k => Real.sqrt (lam k / 2) * H4 i k
    let Z_white : Matrix (Fin 4) (Fin 4) ℝ := H4
    H4ᵀ * H4 = 1 ∧
    H4 * H4ᵀ = 1 ∧
    (∀ k : Fin 4, 0 < lam k) ∧
    (∑ k : Fin 4, waterfillSpec lam 4 4 1 k = 4) ∧
    (∀ ν' : ℝ, (∑ k : Fin 4, waterfillSpec lam 4 4 ν' k = 4) → ν' = 1) ∧
    waterfillSpec lam 4 4 1 = ![2, 2, 0, 0] ∧
    (activeSpectralSupport lam 4 4 1).card = 2 ∧
    (∀ i : Fin 4, normSq (Z_nem i) = 1) ∧
    nematicLoheFreeEnergy K 4 Z_nem = 4 ∧
    participationRatio Z_nem = 2 ∧
    nematicLoheFreeEnergy K 4 Z_nem_pad = 4 ∧
    participationRatio Z_nem_pad = 2 ∧
    (∀ {D : ℕ} (Z : Matrix (Fin 4) (Fin D) ℝ), frobSq Z = 4 →
      nematicLoheFreeEnergy K 4 Z ≤ 4 ∧
      (nematicLoheFreeEnergy K 4 Z = 4 → participationRatio Z = 2)) ∧
    (∀ i : Fin 4, normSq (Z_nyst i) = 1) ∧
    Z_nyst * Z_nystᵀ = (1 / 2 : ℝ) • K ∧
    participationRatio Z_nyst = 16 / 5 ∧
    (2 : ℝ) < participationRatio Z_nyst ∧
    (∀ i : Fin 4, normSq (Z_white i) = 1) ∧
    participationRatio Z_white = 4 ∧
    participationRatio Z_nyst < participationRatio Z_white := by
  intro H4 lam K Z_nem Z_nem_pad Z_nyst Z_white
  have hH4tH4 : H4ᵀ * H4 = 1 := by dsimp only [H4]; rw [hadamard4_transpose, hadamard4_mul_self]
  have hH4H4t : H4 * H4ᵀ = 1 := by dsimp only [H4]; rw [hadamard4_transpose, hadamard4_mul_self]
  have hlam_pos : ∀ k : Fin 4, 0 < lam k := by
    intro k; fin_cases k <;> (simp [lam]; try norm_num)
  have hμ_eq : waterfillSpec lam 4 4 1 = ![2, 2, 0, 0] := by
    funext k; fin_cases k <;> (simp [waterfillSpec, lam]; try norm_num)
  have hμ_sum : ∑ k : Fin 4, waterfillSpec lam 4 4 1 k = 4 := by
    rw [hμ_eq, Fin.sum_univ_four]; simp; norm_num
  have hν_uniq : ∀ ν' : ℝ, (∑ k : Fin 4, waterfillSpec lam 4 4 ν' k = 4) → ν' = 1 := by
    intro ν' hν'
    exact (spectral_waterfilling_unique_maximizer (by norm_num : 0 < 4) lam
      (by norm_num : (0 : ℝ) < 4) (by norm_num : (0 : ℝ) < 4)).1.unique hν' hμ_sum
  have hsupp_card : (activeSpectralSupport lam 4 4 1).card = 2 := by
    have hset : activeSpectralSupport lam 4 4 1 = ({(0 : Fin 4), 1} : Finset (Fin 4)) := by
      ext k
      unfold activeSpectralSupport
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
        Finset.mem_singleton]
      fin_cases k <;> (simp [lam]; try norm_num)
    rw [hset]
    decide
  have hZnem_unit : ∀ i : Fin 4, normSq (Z_nem i) = 1 := by
    intro i
    rw [normSq_eq_sum_sq, Fin.sum_univ_two]
    dsimp only [Z_nem, H4]
    rw [mul_pow, mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2),
      hadamard4_sq_entry, hadamard4_sq_entry]
    norm_num
  have hZnem_frob : frobSq Z_nem = 4 := by
    have : frobSq Z_nem = ∑ i : Fin 4, normSq (Z_nem i) := by
      unfold frobSq
      exact Finset.sum_congr rfl fun i _ => (normSq_eq_sum_sq (Z_nem i)).symm
    rw [this]
    simp [hZnem_unit]
  have hZnem_gram : Z_nem * Z_nemᵀ = H4 * Matrix.diagonal (waterfillSpec lam 4 4 1) * H4ᵀ := by
    rw [hμ_eq]
    ext i j
    rw [Matrix.mul_apply, mul_diagonal_mul_transpose_apply]
    simp only [Matrix.transpose_apply, Fin.sum_univ_two, Fin.sum_univ_four]
    dsimp only [Z_nem]
    have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val, Fin.isValue, zero_mul,
      add_zero]
    calc
      Real.sqrt 2 * H4 i 0 * (Real.sqrt 2 * H4 j 0) +
        Real.sqrt 2 * H4 i 1 * (Real.sqrt 2 * H4 j 1)
          = (Real.sqrt 2 * Real.sqrt 2) * H4 i 0 * H4 j 0 +
            (Real.sqrt 2 * Real.sqrt 2) * H4 i 1 * H4 j 1 := by ring
      _ = 2 * H4 i 0 * H4 j 0 + 2 * H4 i 1 * H4 j 1 := by rw [hsq]
  have hobj_val : (1 / 2 : ℝ) * spectralObj lam 4 4 (waterfillSpec lam 4 4 1) = 4 := by
    rw [hμ_eq]
    unfold spectralObj
    simp [lam, Fin.sum_univ_four]
    norm_num
  have hpr_val : spectralPR (waterfillSpec lam 4 4 1) = 2 := by
    rw [hμ_eq]
    unfold spectralPR
    simp [Fin.sum_univ_four]
    norm_num
  have hsat := (nematic_rank_saturation_and_ambient_invariance (by norm_num : 0 < 4)).2
    H4 hH4tH4 lam 4 (by norm_num) 1 (by simpa using hμ_sum)
  have hZnem_res := hsat.1 Z_nem (by simpa using hZnem_frob)
  have hZnem_F : nematicLoheFreeEnergy K 4 Z_nem = 4 := by
    have h := hZnem_res.2.1.mpr hZnem_gram
    change nematicLoheFreeEnergy K 4 Z_nem = (1 / 2 : ℝ) * spectralObj lam 4 4 (waterfillSpec lam 4 4 1) at h
    rw [h, hobj_val]
  have hZnem_pr : participationRatio Z_nem = 2 := by
    have hF' : nematicLoheFreeEnergy K 4 Z_nem = (1 / 2 : ℝ) * spectralObj lam 4 4 (waterfillSpec lam 4 4 1) := by
      rw [hZnem_F, hobj_val]
    have h := (hZnem_res.2.2 (by simpa using hF')).1
    rw [h]; simpa using hpr_val
  have hpad := (nematic_rank_saturation_and_ambient_invariance (by norm_num : 0 < 4)).1
    (by omega : 2 ≤ 4) K 4 Z_nem
  have hpad_F : nematicLoheFreeEnergy K 4 Z_nem_pad = 4 := hpad.2.2.2.1.trans hZnem_F
  have hpad_pr : participationRatio Z_nem_pad = 2 := hpad.2.2.2.2.2.trans hZnem_pr
  have hall_opt : ∀ {D : ℕ} (Z : Matrix (Fin 4) (Fin D) ℝ), frobSq Z = 4 →
      nematicLoheFreeEnergy K 4 Z ≤ 4 ∧
      (nematicLoheFreeEnergy K 4 Z = 4 → participationRatio Z = 2) := by
    intro D Z hZf
    have hr := hsat.1 Z (by simpa using hZf)
    have hle : nematicLoheFreeEnergy K 4 Z ≤ 4 := by
      have h1 := hr.1
      change nematicLoheFreeEnergy K 4 Z ≤ (1 / 2 : ℝ) * spectralObj lam 4 4 (waterfillSpec lam 4 4 1) at h1
      rw [hobj_val] at h1
      exact h1
    refine ⟨hle, ?_⟩
    intro heq
    have hF' : nematicLoheFreeEnergy K 4 Z = (1 / 2 : ℝ) * spectralObj lam 4 4 (waterfillSpec lam 4 4 1) := by
      rw [heq, hobj_val]
    have hp := (hr.2.2 (by simpa using hF')).1
    rw [hp]; simpa using hpr_val
  have hZnyst_unit : ∀ i : Fin 4, normSq (Z_nyst i) = 1 := by
    intro i
    rw [normSq_eq_sum_sq, Fin.sum_univ_four]
    dsimp only [Z_nyst, H4]
    simp only [mul_pow, hadamard4_sq_entry]
    rw [Real.sq_sqrt (by simp [lam]; try norm_num), Real.sq_sqrt (by simp [lam]; try norm_num),
      Real.sq_sqrt (by simp [lam]; try norm_num), Real.sq_sqrt (by simp [lam]; try norm_num)]
    simp [lam]; norm_num
  have hZnyst_frob : frobSq Z_nyst = 4 := by
    have : frobSq Z_nyst = ∑ i : Fin 4, normSq (Z_nyst i) := by
      unfold frobSq
      exact Finset.sum_congr rfl fun i _ => (normSq_eq_sum_sq (Z_nyst i)).symm
    rw [this]; simp [hZnyst_unit]
  have hZnyst_gram : Z_nyst * Z_nystᵀ = (1 / 2 : ℝ) • K := by
    ext i j
    rw [Matrix.mul_apply, Matrix.smul_apply, smul_eq_mul]
    dsimp only [K]
    rw [mul_diagonal_mul_transpose_apply]
    simp only [Matrix.transpose_apply, Z_nyst]
    have hlhs : ∑ k : Fin 4, Real.sqrt (lam k / 2) * H4 i k * (Real.sqrt (lam k / 2) * H4 j k) =
        ∑ k : Fin 4, (lam k / 2) * H4 i k * H4 j k := by
      refine Finset.sum_congr rfl fun k _ => ?_
      have hnn : 0 ≤ lam k / 2 := by linarith [hlam_pos k]
      calc
        Real.sqrt (lam k / 2) * H4 i k * (Real.sqrt (lam k / 2) * H4 j k)
            = (Real.sqrt (lam k / 2) * Real.sqrt (lam k / 2)) * H4 i k * H4 j k := by ring
        _ = (lam k / 2) * H4 i k * H4 j k := by rw [Real.mul_self_sqrt hnn]
    rw [hlhs, Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => by ring
  have hK_frob : frobSq K = 20 := by
    have h1 : frobSq K = frobSq (Matrix.diagonal lam) := by
      have := frobSq_conj_orth H4 hH4H4t K
      have hsimp : H4ᵀ * K * H4 = Matrix.diagonal lam := by
        dsimp only [K]
        calc
          H4ᵀ * (H4 * Matrix.diagonal lam * H4ᵀ) * H4
              = (H4ᵀ * H4) * Matrix.diagonal lam * (H4ᵀ * H4) := by simp [Matrix.mul_assoc]
          _ = Matrix.diagonal lam := by rw [hH4tH4, Matrix.one_mul, Matrix.mul_one]
      rw [hsimp] at this
      exact this.symm
    rw [h1, frobSq_diagonal]
    simp [lam, Fin.sum_univ_four]
    norm_num
  have hZnyst_pr : participationRatio Z_nyst = 16 / 5 := by
    rw [participationRatio_eq_frobSq_div_gram (by norm_num : 0 < 4) Z_nyst,
      hZnyst_frob, hZnyst_gram, frobSq_smul, hK_frob]
    norm_num
  have hZwhite_unit : ∀ i : Fin 4, normSq (Z_white i) = 1 := by
    intro i
    rw [normSq_eq_sum_sq, Fin.sum_univ_four]
    dsimp only [Z_white, H4]
    simp only [hadamard4_sq_entry]
    norm_num
  have hZwhite_frob : frobSq Z_white = 4 := by
    have : frobSq Z_white = ∑ i : Fin 4, normSq (Z_white i) := by
      unfold frobSq
      exact Finset.sum_congr rfl fun i _ => (normSq_eq_sum_sq (Z_white i)).symm
    rw [this]; simp [hZwhite_unit]
  have hZwhite_pr : participationRatio Z_white = 4 := by
    rw [participationRatio_eq_frobSq_div_gram (by norm_num : 0 < 4) Z_white, hZwhite_frob]
    have h1 : Z_white * Z_whiteᵀ = 1 := hH4H4t
    rw [h1]
    have hf1 : frobSq (1 : Matrix (Fin 4) (Fin 4) ℝ) = 4 := by
      unfold frobSq; simp [Matrix.one_apply]
    rw [hf1]; norm_num
  exact ⟨hH4tH4, hH4H4t, hlam_pos, hμ_sum, hν_uniq, hμ_eq, hsupp_card, hZnem_unit, hZnem_F, hZnem_pr,
    hpad_F, hpad_pr, hall_opt, hZnyst_unit, hZnyst_gram, hZnyst_pr, by rw [hZnyst_pr]; norm_num,
    hZwhite_unit, hZwhite_pr, by rw [hZnyst_pr, hZwhite_pr]; norm_num⟩

end Part1NematicRankSaturation

/-! ## Part 2: Family 2 — Constant-Cone & Quaternion Scalar-Bias `PR ≤ 1 / c²` Collapse Bound -/

section Part2ConstantConeCollapse

lemma dot_quad_nematicCov {N D : ℕ} (z : Fin N → Fin D → ℝ) (u : Fin D → ℝ) :
    dot u (nematicCov z *ᵥ u) = (∑ i : Fin N, (dot u (z i)) ^ 2) / (N : ℝ) := by
  unfold dot nematicCov Matrix.mulVec
  change (∑ k : Fin D, u k * ∑ l : Fin D, ((∑ i : Fin N, z i k * z i l) / (N : ℝ)) * u l) = _
  calc
    ∑ k : Fin D, u k * ∑ l : Fin D, ((∑ i : Fin N, z i k * z i l) / (N : ℝ)) * u l
        = ∑ k : Fin D, ∑ l : Fin D, ∑ i : Fin N,
            (u k * z i k) * (u l * z i l) / (N : ℝ) := by
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun l _ => ?_
          rw [div_eq_mul_inv, Finset.sum_mul, Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => by ring
    _ = ∑ i : Fin N, (∑ k : Fin D, ∑ l : Fin D, (u k * z i k) * (u l * z i l)) / (N : ℝ) := by
          rw [Finset.sum_comm]
          have hswap : (∑ l : Fin D, ∑ k : Fin D, ∑ i : Fin N,
              (u k * z i k) * (u l * z i l) / (N : ℝ)) =
              ∑ i : Fin N, ∑ k : Fin D, ∑ l : Fin D,
                (u k * z i k) * (u l * z i l) / (N : ℝ) := by
            calc
              ∑ l : Fin D, ∑ k : Fin D, ∑ i : Fin N, (u k * z i k) * (u l * z i l) / (N : ℝ)
                  = ∑ l : Fin D, ∑ i : Fin N, ∑ k : Fin D,
                      (u k * z i k) * (u l * z i l) / (N : ℝ) := by
                    refine Finset.sum_congr rfl fun l _ => Finset.sum_comm
              _ = ∑ i : Fin N, ∑ l : Fin D, ∑ k : Fin D,
                      (u k * z i k) * (u l * z i l) / (N : ℝ) := Finset.sum_comm
              _ = ∑ i : Fin N, ∑ k : Fin D, ∑ l : Fin D,
                      (u k * z i k) * (u l * z i l) / (N : ℝ) := by
                    refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
          rw [hswap]
          refine Finset.sum_congr rfl fun i _ => ?_
          simp_rw [Finset.sum_div]
    _ = (∑ i : Fin N, (∑ k : Fin D, u k * z i k) ^ 2) / (N : ℝ) := by
          rw [Finset.sum_div]
          refine Finset.sum_congr rfl fun i _ => ?_
          congr 1
          rw [sq, Finset.sum_mul]
          refine Finset.sum_congr rfl fun k _ => (Finset.mul_sum _ _ _).symm

lemma dot_meanVec {N D : ℕ} (z : Fin N → Fin D → ℝ) (u : Fin D → ℝ) :
    dot u (meanVec z) = (∑ i : Fin N, dot u (z i)) / (N : ℝ) := by
  unfold dot meanVec
  rw [Finset.sum_div]
  calc
    ∑ k : Fin D, u k * ((∑ i : Fin N, z i k) / (N : ℝ))
        = ∑ k : Fin D, ∑ i : Fin N, (u k * z i k) / (N : ℝ) := by
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [← mul_div_assoc, Finset.mul_sum, Finset.sum_div]
    _ = ∑ i : Fin N, ∑ k : Fin D, (u k * z i k) / (N : ℝ) := Finset.sum_comm
    _ = ∑ i : Fin N, (∑ k : Fin D, u k * z i k) / (N : ℝ) := by
          refine Finset.sum_congr rfl fun i _ => (Finset.sum_div _ _ _).symm

lemma quad_nematicCov_sub_dot_mean_sq {N D : ℕ} (hN : 0 < N)
    (z : Fin N → Fin D → ℝ) (u : Fin D → ℝ) :
    dot u (nematicCov z *ᵥ u) - (dot u (meanVec z)) ^ 2 =
      (∑ i : Fin N, (dot u (z i) - dot u (meanVec z)) ^ 2) / (N : ℝ) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  set μ : ℝ := dot u (meanVec z)
  have hsum : ∑ i : Fin N, dot u (z i) = (N : ℝ) * μ := by
    have h := dot_meanVec z u
    dsimp only [μ]; rw [h]; field_simp [hN0]
  rw [dot_quad_nematicCov]
  have hexp : ∑ i : Fin N, (dot u (z i) - μ) ^ 2 =
      (∑ i : Fin N, (dot u (z i)) ^ 2) - 2 * μ * (∑ i : Fin N, dot u (z i)) + (N : ℝ) * μ ^ 2 := by
    have hpt : ∀ i : Fin N, (dot u (z i) - μ) ^ 2 =
        (dot u (z i)) ^ 2 - 2 * μ * dot u (z i) + μ ^ 2 := fun i => by ring
    simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hexp, hsum]
  field_simp [hN0]
  ring

lemma frobInner_outerVec {D : ℕ} (u : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (outerVec u) M = dot u (M *ᵥ u) := by
  simp only [frobInner, outerVec, dot, Matrix.mulVec, dotProduct]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun l _ => by ring

lemma frobInner_one_right {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (1 : Matrix (Fin D) (Fin D) ℝ) M = ∑ k : Fin D, M k k := by
  unfold frobInner
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [Matrix.one_apply]

lemma frobSq_outerVec {D : ℕ} (u : Fin D → ℝ) :
    frobSq (outerVec u) = (normSq u) ^ 2 := by
  unfold frobSq outerVec normSq dot
  rw [sq, Finset.sum_mul]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun l _ => by ring

/-- **Theorem 2a — Exact Sharp Constant-Cone Participation Ratio Collapse Bound.**
    For any `0 < N`, `D : ℕ`, unit-sphere ensemble `z : Fin N → Fin D → ℝ` (`∀ i, normSq (z i) = 1`),
    and squared mean norm `c := normSq (meanVec z)`:
    1. `0 ≤ c ≤ 1` and `c ^ 2 ≤ frobSq (nematicCov z)`; whenever `0 < c`, `participationRatio z ≤ 1 / c ^ 2`;
    2. Whenever `2 ≤ D` and `1 / (D : ℝ) ≤ c`, let `u := (1 / Real.sqrt c) • meanVec z` (unit axis):
       - `0 < c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)`;
       - `c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ≤ frobSq (nematicCov z)`;
       - `participationRatio z ≤ 1 / (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1))`;
       - Exact equality characterization:
         `frobSq (nematicCov z) = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ↔`
           `nematicCov z = c • outerVec u + ((1 - c) / ((D : ℝ) - 1)) • (1 - outerVec u)`;
       - Equality forces every ensemble point onto the exact constant-angle cone
         `∀ i : Fin N, dot u (z i) = Real.sqrt c`. -/
theorem unit_sphere_cone_pr_upper_bound
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ) (hz : ∀ i : Fin N, normSq (z i) = 1) :
    let c := normSq (meanVec z)
    0 ≤ c ∧
    c ≤ 1 ∧
    c ^ 2 ≤ frobSq (nematicCov z) ∧
    (0 < c → participationRatio z ≤ 1 / c ^ 2) ∧
    (2 ≤ D → 1 / (D : ℝ) ≤ c →
      let u := (1 / Real.sqrt c) • meanVec z
      0 < c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ∧
      c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ≤ frobSq (nematicCov z) ∧
      participationRatio z ≤ 1 / (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)) ∧
      (frobSq (nematicCov z) = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ↔
        nematicCov z =
          c • outerVec u + ((1 - c) / ((D : ℝ) - 1)) • (1 - outerVec u)) ∧
      (frobSq (nematicCov z) = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) →
        ∀ i : Fin N, dot u (z i) = Real.sqrt c)) := by
  intro c
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  obtain ⟨hfrob_pos, _, hpr_eq, _, _, _⟩ := participationRatio_unit_eq_inv_frobSq hN z hz
  have htr : ∑ k : Fin D, nematicCov z k k = 1 := by
    rw [trace_nematicCov_eq_mean_normSq]
    simp only [hz, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    exact div_self hNpos.ne'
  have hc_nn : 0 ≤ c := normSq_nonneg (meanVec z)
  have hc_le_one : c ≤ 1 := by
    have hmean_frob : c = (∑ i : Fin N, ∑ j : Fin N, dot (z i) (z j)) / ((N : ℝ) ^ 2) := by
      dsimp only [c]; unfold normSq dot meanVec
      have h1 : ∀ k : Fin D, ((∑ i : Fin N, z i k) / (N : ℝ)) * ((∑ j : Fin N, z j k) / (N : ℝ)) =
          (∑ i : Fin N, ∑ j : Fin N, z i k * z j k) / ((N : ℝ) ^ 2) := by
        intro k
        rw [div_mul_div_comm, ← sq (N : ℝ), Finset.sum_mul]
        congr 1
        refine Finset.sum_congr rfl fun i _ => Finset.mul_sum _ _ _
      simp_rw [h1, ← Finset.sum_div]
      congr 1
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
    rw [hmean_frob, div_le_one (by positivity)]
    calc
      ∑ i : Fin N, ∑ j : Fin N, dot (z i) (z j)
          ≤ ∑ _i : Fin N, ∑ _j : Fin N, (1 : ℝ) := by
            refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
            have hcs := dot_sq_le_normSq_mul_normSq (z i) (z j)
            rw [hz i, hz j, mul_one] at hcs
            nlinarith [sq_nonneg (dot (z i) (z j) - 1)]
      _ = (N : ℝ) ^ 2 := by
            simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
            ring
  have hunit_axis : ∀ (hc_pos : 0 < c),
      let u := (1 / Real.sqrt c) • meanVec z
      let a := dot u (nematicCov z *ᵥ u)
      normSq u = 1 ∧
      dot u (meanVec z) = Real.sqrt c ∧
      c ≤ a ∧
      a - c = (∑ i : Fin N, (dot u (z i) - Real.sqrt c) ^ 2) / (N : ℝ) ∧
      frobSq (nematicCov z) = a ^ 2 + frobSq (nematicCov z - a • outerVec u) := by
    intro hc_pos u a
    have hsqrt_pos : 0 < Real.sqrt c := Real.sqrt_pos.mpr hc_pos
    have hsqrt_sq : (Real.sqrt c) ^ 2 = c := Real.sq_sqrt hc_pos.le
    have hu_norm : normSq u = 1 := by
      dsimp only [u]; rw [normSq_smul]
      change (1 / Real.sqrt c) ^ 2 * c = 1
      rw [div_pow, one_pow, hsqrt_sq, one_div_mul_cancel hc_pos.ne']
    have hu_mean : dot u (meanVec z) = Real.sqrt c := by
      dsimp only [u]; rw [dot_smul_left]
      change (1 / Real.sqrt c) * c = Real.sqrt c
      calc
        (1 / Real.sqrt c) * c = (1 / Real.sqrt c) * (Real.sqrt c * Real.sqrt c) := by
          rw [← sq, hsqrt_sq]
        _ = Real.sqrt c := by field_simp [hsqrt_pos.ne']
    have hdiff : a - c = (∑ i : Fin N, (dot u (z i) - Real.sqrt c) ^ 2) / (N : ℝ) := by
      have h := quad_nematicCov_sub_dot_mean_sq hN z u
      rw [hu_mean, hsqrt_sq] at h
      exact h
    have hc_le_a : c ≤ a := by
      have hnn : 0 ≤ (∑ i : Fin N, (dot u (z i) - Real.sqrt c) ^ 2) / (N : ℝ) :=
        div_nonneg (Finset.sum_nonneg fun i _ => sq_nonneg _) hNpos.le
      linarith
    have hfrob_rank1 : frobSq (nematicCov z) = a ^ 2 + frobSq (nematicCov z - a • outerVec u) := by
      rw [frobSq_sub, frobInner_smul_right, frobInner_comm (nematicCov z) (outerVec u),
        frobInner_outerVec, frobSq_smul, frobSq_outerVec, hu_norm]
      change frobSq (nematicCov z) = a ^ 2 + (frobSq (nematicCov z) - 2 * (a * a) + a ^ 2 * 1 ^ 2)
      ring
    exact ⟨hu_norm, hu_mean, hc_le_a, hdiff, hfrob_rank1⟩
  have hcsq_le : c ^ 2 ≤ frobSq (nematicCov z) := by
    rcases eq_or_lt_of_le hc_nn with hc0 | hc_pos
    · rw [← hc0]; norm_num; exact frobSq_nonneg _
    · obtain ⟨_, _, hc_le_a, _, hfrob_r1⟩ := hunit_axis hc_pos
      have hnn := frobSq_nonneg (nematicCov z - dot ((1 / Real.sqrt c) • meanVec z)
        (nematicCov z *ᵥ ((1 / Real.sqrt c) • meanVec z)) • outerVec ((1 / Real.sqrt c) • meanVec z))
      nlinarith
  have hpr_uncond : 0 < c → participationRatio z ≤ 1 / c ^ 2 := by
    intro hc_pos
    rw [hpr_eq]
    exact one_div_le_one_div_of_le (sq_pos_of_pos hc_pos) hcsq_le
  refine ⟨hc_nn, hc_le_one, hcsq_le, hpr_uncond, ?_⟩
  intro hD2 hc_ge u
  have hDpos : (0 : ℝ) < (D : ℝ) := by exact_mod_cast (by omega : 0 < D)
  have hDm1_pos : (0 : ℝ) < (D : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (D : ℝ) := by exact_mod_cast hD2
    linarith
  have hDm1_ne : ((D : ℝ) - 1) ≠ 0 := hDm1_pos.ne'
  have hc_pos : 0 < c := lt_of_lt_of_le (div_pos one_pos hDpos) hc_ge
  obtain ⟨hu_norm, _, hc_le_a, hdiff, _⟩ := hunit_axis hc_pos
  set C : Matrix (Fin D) (Fin D) ℝ := nematicCov z
  set a : ℝ := dot u (C *ᵥ u)
  set P : Matrix (Fin D) (Fin D) ℝ := outerVec u
  set Q : Matrix (Fin D) (Fin D) ℝ := 1 - P
  set M : Matrix (Fin D) (Fin D) ℝ := a • P + ((1 - a) / ((D : ℝ) - 1)) • Q
  have hP_frob : frobSq P = 1 := by rw [frobSq_outerVec, hu_norm]; norm_num
  have h1_P : frobInner (1 : Matrix (Fin D) (Fin D) ℝ) P = 1 := by
    rw [frobInner_one_right]
    change normSq u = 1
    exact hu_norm
  have h1_1 : frobSq (1 : Matrix (Fin D) (Fin D) ℝ) = (D : ℝ) := by
    unfold frobSq
    simp [Matrix.one_apply]
  have hP_Q : frobInner P Q = 0 := by
    dsimp only [Q]
    rw [frobInner_sub_right, frobInner_comm P 1, h1_P, frobInner_self, hP_frob, sub_self]
  have hQ_frob : frobSq Q = (D : ℝ) - 1 := by
    dsimp only [Q]
    rw [frobSq_sub, h1_1, h1_P, hP_frob]; ring
  have hP_C : frobInner P C = a := frobInner_outerVec u C
  have hQ_C : frobInner Q C = 1 - a := by
    dsimp only [Q]
    rw [frobInner_sub_left, frobInner_one_right, htr, hP_C]
  have hM_C : frobInner M C = a ^ 2 + (1 - a) ^ 2 / ((D : ℝ) - 1) := by
    dsimp only [M]
    rw [frobInner_add_left, frobInner_smul_left, frobInner_smul_left, hP_C, hQ_C]
    ring
  have hM_frob : frobSq M = a ^ 2 + (1 - a) ^ 2 / ((D : ℝ) - 1) := by
    dsimp only [M]
    rw [frobSq_add, frobSq_smul, frobSq_smul, frobInner_smul_left, frobInner_smul_right,
      hP_frob, hQ_frob, hP_Q]
    field_simp [hDm1_ne]
    ring
  have hpyth : frobSq C = a ^ 2 + (1 - a) ^ 2 / ((D : ℝ) - 1) + frobSq (C - M) := by
    rw [frobSq_sub, frobInner_comm C M, hM_C, hM_frob]; ring
  have hmono_gap :
      (a ^ 2 + (1 - a) ^ 2 / ((D : ℝ) - 1)) - (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)) =
      (a - c) * ((D : ℝ) * (a + c) - 2) / ((D : ℝ) - 1) := by
    field_simp [hDm1_ne]; ring
  have hDc_ge : (1 : ℝ) ≤ (D : ℝ) * c := by
    have := mul_le_mul_of_nonneg_left hc_ge hDpos.le
    have hDmul : (D : ℝ) * (1 / (D : ℝ)) = 1 := by field_simp [hDpos.ne']
    linarith
  have hfactor_nn : 0 ≤ (D : ℝ) * (a + c) - 2 := by nlinarith
  have hmono_nn : 0 ≤ (a - c) * ((D : ℝ) * (a + c) - 2) / ((D : ℝ) - 1) :=
    div_nonneg (mul_nonneg (by linarith) hfactor_nn) hDm1_pos.le
  have hlb_pos : 0 < c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) := by
    have h1 : 0 < c ^ 2 := sq_pos_of_pos hc_pos
    have h2 : 0 ≤ (1 - c) ^ 2 / ((D : ℝ) - 1) := div_nonneg (sq_nonneg _) hDm1_pos.le
    linarith
  have hlb : c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ≤ frobSq C := by
    have := frobSq_nonneg (C - M)
    linarith
  have hpr_sharp : participationRatio z ≤ 1 / (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)) := by
    rw [hpr_eq]
    exact one_div_le_one_div_of_le hlb_pos hlb
  have heq_a : frobSq C = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) → a = c := by
    intro heq
    have hcm_nn : 0 ≤ frobSq (C - M) := frobSq_nonneg (C - M)
    have hgap0 : (a - c) * ((D : ℝ) * (a + c) - 2) / ((D : ℝ) - 1) = 0 := by linarith
    have hprod0 : (a - c) * ((D : ℝ) * (a + c) - 2) = 0 :=
      (div_eq_zero_iff.mp hgap0).resolve_right hDm1_ne
    rcases mul_eq_zero.mp hprod0 with hac | hfac
    · linarith
    · have hDa : (D : ℝ) * c ≤ (D : ℝ) * a := mul_le_mul_of_nonneg_left hc_le_a hDpos.le
      have hDa_eq : (D : ℝ) * a = (D : ℝ) * c := by linarith
      exact mul_left_cancel₀ hDpos.ne' hDa_eq
  have heq_iff : frobSq C = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ↔
      C = c • P + ((1 - c) / ((D : ℝ) - 1)) • Q := by
    constructor
    · intro heq
      have ha : a = c := heq_a heq
      have hcm0 : frobSq (C - M) = 0 := by
        rw [hpyth, ha] at heq; linarith
      have hCM : C = M := sub_eq_zero.mp ((frobSq_eq_zero_iff (C - M)).mp hcm0)
      rw [hCM]; dsimp only [M]; rw [ha]
    · intro hC
      rw [hC, frobSq_add, frobSq_smul, frobSq_smul, frobInner_smul_left, frobInner_smul_right,
        hP_frob, hQ_frob, hP_Q]
      field_simp [hDm1_ne]; ring
  have heq_cone : frobSq C = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) →
      ∀ i : Fin N, dot u (z i) = Real.sqrt c := by
    intro heq i
    have ha : a = c := heq_a heq
    have hsum0 : ∑ j : Fin N, (dot u (z j) - Real.sqrt c) ^ 2 = 0 := by
      have h0 : (∑ j : Fin N, (dot u (z j) - Real.sqrt c) ^ 2) / (N : ℝ) = 0 := by
        rw [← hdiff, ha, sub_self]
      exact (div_eq_zero_iff.mp h0).resolve_right hNpos.ne'
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg _)).mp hsum0
    have hi := sq_eq_zero_iff.mp (hall i (Finset.mem_univ i))
    linarith
  exact ⟨hlb_pos, hlb, hpr_sharp, heq_iff, heq_cone⟩

/-- **Theorem 2b — Exact Sharpness Witness for the Constant-Cone PR Bound (Every `D ≥ 2`, `c ∈ [0, 1]`).**
    For EVERY `2 ≤ D` and EVERY `c ∈ [0, 1]` (in particular every `c ∈ [1 / D, 1]`), proves existence
    of an `N = 2 * (D - 1)` symmetric-cone unit ensemble around axis `e_0` in `ℝ^D` (realized explicitly
    in the proof) attaining:
    - `∀ i, normSq (z i) = 1`;
    - `meanVec z = fun k => if k.val = 0 then Real.sqrt c else 0` (`Real.sqrt c • e_0`) and `normSq (meanVec z) = c`;
    - `frobSq (nematicCov z) = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)`;
    - `participationRatio z = 1 / (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1))`. -/
theorem unit_sphere_cone_pr_sharp_witness
    {D : ℕ} (hD : 2 ≤ D) {c : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) :
    ∃ z : Fin (2 * (D - 1)) → Fin D → ℝ,
      (∀ i, normSq (z i) = 1) ∧
      (∀ k : Fin D, meanVec z k = if k.val = 0 then Real.sqrt c else 0) ∧
      normSq (meanVec z) = c ∧
      frobSq (nematicCov z) = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) ∧
      participationRatio z = 1 / (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)) := by
  have hDm1_pos_nat : 0 < D - 1 := by omega
  have hN_pos_nat : 0 < 2 * (D - 1) := by omega
  have hDm1_cast : ((D - 1 : ℕ) : ℝ) = (D : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega : 1 ≤ D), Nat.cast_one]
  have hDm1_pos : (0 : ℝ) < (D : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (D : ℝ) := by exact_mod_cast hD
    linarith
  have hDm1_ne : ((D : ℝ) - 1) ≠ 0 := hDm1_pos.ne'
  have hN_cast : ((2 * (D - 1) : ℕ) : ℝ) = 2 * ((D : ℝ) - 1) := by
    rw [Nat.cast_mul, Nat.cast_ofNat, hDm1_cast]
  let e : Fin 2 × Fin (D - 1) ≃ Fin (2 * (D - 1)) := finProdFinEquiv
  let z : Fin (2 * (D - 1)) → Fin D → ℝ := fun i k =>
    let p := e.symm i
    if k.val = 0 then Real.sqrt c
    else if k.val = p.2.val + 1 then (if p.1 = 0 then 1 else -1) * Real.sqrt (1 - c)
    else 0
  have h1mc : 0 ≤ 1 - c := by linarith
  have hunit : ∀ i : Fin (2 * (D - 1)), normSq (z i) = 1 := by
    intro i
    rw [normSq_eq_sum_sq]
    set p := e.symm i
    let k0 : Fin D := ⟨0, by omega⟩
    let k1 : Fin D := ⟨p.2.val + 1, by omega⟩
    have hne : k0 ≠ k1 := by
      intro h; have := congrArg Fin.val h; dsimp only [k0, k1] at this; omega
    have hsupp : ∀ k : Fin D, k ∉ ({k0, k1} : Finset (Fin D)) → (z i k) ^ 2 = 0 := by
      intro k hk
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
      have h0 : k.val ≠ 0 := fun h => hk.1 (Fin.ext h)
      have h1 : k.val ≠ p.2.val + 1 := fun h => hk.2 (Fin.ext h)
      dsimp only [z]
      change (if k.val = 0 then _ else if k.val = p.2.val + 1 then _ else (0 : ℝ)) ^ 2 = 0
      simp [h0, h1]
    rw [← Finset.sum_subset (Finset.subset_univ ({k0, k1} : Finset (Fin D)))
      (fun k _ hk => hsupp k hk), Finset.sum_pair hne]
    have hz0 : (z i k0) ^ 2 = c := by
      dsimp only [z, k0]; simp [Real.sq_sqrt hc0]
    have hz1 : (z i k1) ^ 2 = 1 - c := by
      dsimp only [z, k1]
      have hne0 : p.2.val + 1 ≠ 0 := by omega
      change (if p.2.val + 1 = 0 then _ else
        if p.2.val + 1 = p.2.val + 1 then (if p.1 = 0 then (1 : ℝ) else -1) * Real.sqrt (1 - c) else 0) ^ 2 = 1 - c
      simp only [hne0, ↓reduceIte, mul_pow, Real.sq_sqrt h1mc]
      by_cases hp1 : p.1 = 0 <;> simp [hp1]
    rw [hz0, hz1]; ring
  have hmean : ∀ k : Fin D, meanVec z k = if k.val = 0 then Real.sqrt c else 0 := by
    intro k
    unfold meanVec
    have hsum : ∑ i : Fin (2 * (D - 1)), z i k =
        ∑ s : Fin 2, ∑ j : Fin (D - 1), z (e (s, j)) k := by
      rw [← Fintype.sum_prod_type']
      exact (Fintype.sum_equiv e (fun p => z (e p) k) (fun i => z i k) (fun _ => rfl)).symm
    rw [hsum, hN_cast]
    by_cases hk0 : k.val = 0
    · simp only [hk0, ↓reduceIte]
      have hconst : ∀ s : Fin 2, ∀ j : Fin (D - 1), z (e (s, j)) k = Real.sqrt c := by
        intro s j; dsimp only [z]; simp [hk0]
      simp_rw [hconst, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
        hDm1_cast, Nat.cast_ofNat]
      field_simp [hDm1_ne]
    · simp only [hk0, ↓reduceIte]
      have h0 : ∑ s : Fin 2, ∑ j : Fin (D - 1), z (e (s, j)) k = 0 := by
        rw [Fin.sum_univ_two, ← Finset.sum_add_distrib]
        refine Finset.sum_eq_zero fun j _ => ?_
        dsimp only [z]
        simp only [Equiv.symm_apply_apply, hk0, ↓reduceIte, Fin.isValue, one_ne_zero]
        split_ifs <;> ring
      rw [h0, zero_div]
  have hmean_norm : normSq (meanVec z) = c := by
    rw [normSq_eq_sum_sq]
    let k0 : Fin D := ⟨0, by omega⟩
    rw [← Finset.sum_subset (Finset.subset_univ ({k0} : Finset (Fin D))) (fun k _ hk => by
      simp only [Finset.mem_singleton] at hk
      have hk0 : k.val ≠ 0 := fun h => hk (Fin.ext h)
      rw [hmean k]; simp [hk0])]
    rw [Finset.sum_singleton, hmean k0]
    simp [k0, Real.sq_sqrt hc0]
  have hcov : ∀ k l : Fin D, nematicCov z k l =
      if k = l then (if k.val = 0 then c else (1 - c) / ((D : ℝ) - 1)) else 0 := by
    intro k l
    unfold nematicCov
    have hsum : ∑ i : Fin (2 * (D - 1)), z i k * z i l =
        ∑ s : Fin 2, ∑ j : Fin (D - 1), z (e (s, j)) k * z (e (s, j)) l := by
      rw [← Fintype.sum_prod_type']
      exact (Fintype.sum_equiv e (fun p => z (e p) k * z (e p) l)
        (fun i => z i k * z i l) (fun _ => rfl)).symm
    rw [hsum, hN_cast]
    by_cases hkl : k = l
    · subst hkl
      simp only [↓reduceIte]
      by_cases hk0 : k.val = 0
      · simp only [hk0, ↓reduceIte]
        have hpt : ∀ s : Fin 2, ∀ j : Fin (D - 1), z (e (s, j)) k * z (e (s, j)) k = c := by
          intro s j; dsimp only [z]; simp [hk0, Real.mul_self_sqrt hc0]
        simp_rw [hpt, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
          hDm1_cast, Nat.cast_ofNat]
        field_simp [hDm1_ne]
      · simp only [hk0, ↓reduceIte]
        let j0 : Fin (D - 1) := ⟨k.val - 1, by omega⟩
        have hj0_eq : j0.val + 1 = k.val := by dsimp only [j0]; omega
        have hinner : ∀ s : Fin 2,
            ∑ j : Fin (D - 1), z (e (s, j)) k * z (e (s, j)) k = 1 - c := by
          intro s
          rw [← Finset.sum_subset (Finset.subset_univ ({j0} : Finset (Fin (D - 1)))) (fun j _ hj => by
            simp only [Finset.mem_singleton] at hj
            have hne : k.val ≠ j.val + 1 := fun h => hj (Fin.ext (by dsimp only [j0]; omega))
            dsimp only [z]; simp [hk0, hne])]
          rw [Finset.sum_singleton]
          dsimp only [z]
          simp only [Equiv.symm_apply_apply, hk0, ↓reduceIte, hj0_eq]
          by_cases hs : s = 0
          · simp [hs, Real.mul_self_sqrt h1mc]
          · simp [hs, Real.mul_self_sqrt h1mc]
        simp_rw [hinner, Fin.sum_univ_two]
        field_simp [hDm1_ne]; ring
    · simp only [hkl, ↓reduceIte]
      have h0 : ∑ s : Fin 2, ∑ j : Fin (D - 1), z (e (s, j)) k * z (e (s, j)) l = 0 := by
        rw [Fin.sum_univ_two, ← Finset.sum_add_distrib]
        refine Finset.sum_eq_zero fun j _ => ?_
        dsimp only [z]
        simp only [Equiv.symm_apply_apply, Fin.isValue, ↓reduceIte, one_ne_zero]
        by_cases hk0 : k.val = 0
        · have hl0 : l.val ≠ 0 := fun h => hkl (Fin.ext (by omega))
          simp only [hk0, hl0, ↓reduceIte]
          split_ifs <;> ring
        · by_cases hl0 : l.val = 0
          · simp only [hk0, hl0, ↓reduceIte]
            split_ifs <;> ring
          · have hneq : ¬ (k.val = j.val + 1 ∧ l.val = j.val + 1) := by
              intro ⟨h1, h2⟩; exact hkl (Fin.ext (by omega))
            simp only [hk0, hl0, ↓reduceIte]
            by_cases hkj : k.val = j.val + 1
            · have hlj : l.val ≠ j.val + 1 := fun h => hneq ⟨hkj, h⟩
              simp [hkj, hlj]
            · simp [hkj]
      rw [h0, zero_div]
  have hfrob : frobSq (nematicCov z) = c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1) := by
    unfold frobSq
    have hdiag : ∀ k : Fin D, ∑ l : Fin D, (nematicCov z k l) ^ 2 =
        if k.val = 0 then c ^ 2 else ((1 - c) / ((D : ℝ) - 1)) ^ 2 := by
      intro k
      simp_rw [hcov k]
      rw [← Finset.sum_subset (Finset.subset_univ ({k} : Finset (Fin D))) (fun l _ hl => by
        simp only [Finset.mem_singleton] at hl
        have hkl : k ≠ l := Ne.symm hl
        simp [hkl])]
      simp
    simp_rw [hdiag]
    let k0 : Fin D := ⟨0, by omega⟩
    have hsplit : (∑ k : Fin D, if k.val = 0 then c ^ 2 else ((1 - c) / ((D : ℝ) - 1)) ^ 2) =
        c ^ 2 + ∑ k ∈ Finset.univ.erase k0, ((1 - c) / ((D : ℝ) - 1)) ^ 2 := by
      rw [← Finset.add_sum_erase Finset.univ
        (fun k : Fin D => if k.val = 0 then c ^ 2 else ((1 - c) / ((D : ℝ) - 1)) ^ 2)
        (Finset.mem_univ k0)]
      refine congrArg₂ (· + ·) ?_ ?_
      · simp [k0]
      · refine Finset.sum_congr rfl fun k hk => ?_
        have hk0 : k.val ≠ 0 := fun h => (Finset.mem_erase.mp hk).1 (Fin.ext h)
        simp [hk0]
    rw [hsplit, Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ k0),
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, hDm1_cast]
    field_simp [hDm1_ne]
  have hpr : participationRatio z = 1 / (c ^ 2 + (1 - c) ^ 2 / ((D : ℝ) - 1)) := by
    rw [(participationRatio_unit_eq_inv_frobSq hN_pos_nat z hunit).2.2.1, hfrob]
  exact ⟨z, hunit, hmean, hmean_norm, hfrob, hpr⟩

/-- Stacks `q` 4D blocks `b : Fin q → Fin 4 → ℝ` into `Fin (4 * q) → ℝ`, scaled by `1 / √q`.
    Uses the component-major bijection `finProdFinEquiv (m := 4) (n := q)` (`(a, r) ↦ a * q + r`),
    which is a coordinate permutation of contiguous 4-tuples and leaves `normSq`, `dot`,
    `nematicCov` spectrum, and `participationRatio` invariant. -/
noncomputable def stackQuatBlocks {q : ℕ} (b : Fin q → Fin 4 → ℝ) : Fin (4 * q) → ℝ :=
  fun k =>
    let p := (finProdFinEquiv (m := 4) (n := q)).symm k
    (1 / Real.sqrt (q : ℝ)) * b p.2 p.1

/-- Combines a base vector `base : Fin d_base → ℝ` (scaled by `1 / √2`) with `q` stacked
    4D quaternion blocks (total scaling `1 / √(2 * q)`) in `Fin (d_base + 4 * q) → ℝ`. -/
noncomputable def baseQuatFiberEmbed {d_base q : ℕ}
    (base : Fin d_base → ℝ) (b : Fin q → Fin 4 → ℝ) : Fin (d_base + 4 * q) → ℝ :=
  fun k =>
    if h : k.val < d_base then
      (1 / Real.sqrt 2) * base ⟨k.val, h⟩
    else
      (1 / Real.sqrt 2) * stackQuatBlocks b ⟨k.val - d_base, by omega⟩

lemma normSq_stackQuatBlocks {q : ℕ} (hq : 0 < q) (b : Fin q → Fin 4 → ℝ) :
    normSq (stackQuatBlocks b) = (∑ r : Fin q, normSq (b r)) / (q : ℝ) := by
  have hq_pos : (0 : ℝ) < (q : ℝ) := Nat.cast_pos.mpr hq
  rw [normSq_eq_sum_sq]
  let e : Fin 4 × Fin q ≃ Fin (4 * q) := finProdFinEquiv
  have h1 : ∑ k : Fin (4 * q), (stackQuatBlocks b k) ^ 2 =
      ∑ a : Fin 4, ∑ r : Fin q, ((1 / Real.sqrt (q : ℝ)) * b r a) ^ 2 := by
    rw [← Fintype.sum_prod_type']
    exact (Fintype.sum_equiv e (fun p => ((1 / Real.sqrt (q : ℝ)) * b p.2 p.1) ^ 2)
      (fun k => (stackQuatBlocks b k) ^ 2) (fun p => by simp [stackQuatBlocks, e])).symm
  rw [h1, Finset.sum_comm]
  have h2 : ∀ r : Fin q, ∑ a : Fin 4, ((1 / Real.sqrt (q : ℝ)) * b r a) ^ 2 =
      normSq (b r) / (q : ℝ) := by
    intro r
    rw [normSq_eq_sum_sq, Finset.sum_div]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [mul_pow, div_pow, one_pow, Real.sq_sqrt hq_pos.le]
    ring
  simp_rw [h2, ← Finset.sum_div]

lemma normSq_meanVec_stackQuatBlocks_ge {N q : ℕ} (hq : 0 < q)
    (b : Fin N → Fin q → Fin 4 → ℝ) {α : ℝ} (hα : 0 ≤ α)
    (hbias : α ≤ (∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ)) / (q : ℝ)) :
    α ^ 2 ≤ normSq (meanVec (fun i => stackQuatBlocks (b i))) := by
  have hq_pos : (0 : ℝ) < (q : ℝ) := Nat.cast_pos.mpr hq
  have hq_ne : (q : ℝ) ≠ 0 := hq_pos.ne'
  rw [normSq_eq_sum_sq]
  let e : Fin 4 × Fin q ≃ Fin (4 * q) := finProdFinEquiv
  have hmean_entry : ∀ a : Fin 4, ∀ r : Fin q,
      meanVec (fun i => stackQuatBlocks (b i)) (e (a, r)) =
        (1 / Real.sqrt (q : ℝ)) * ((∑ i : Fin N, b i r a) / (N : ℝ)) := by
    intro a r
    unfold meanVec stackQuatBlocks
    simp only [e, Equiv.symm_apply_apply]
    rw [← Finset.mul_sum]; ring
  have hsum : ∑ k : Fin (4 * q), (meanVec (fun i => stackQuatBlocks (b i)) k) ^ 2 =
      ∑ a : Fin 4, ∑ r : Fin q, (meanVec (fun i => stackQuatBlocks (b i)) (e (a, r))) ^ 2 := by
    rw [← Fintype.sum_prod_type']
    exact (Fintype.sum_equiv e _ _ (fun _ => rfl)).symm
  rw [hsum]
  have h0_le : ∑ r : Fin q, (meanVec (fun i => stackQuatBlocks (b i)) (e (0, r))) ^ 2 ≤
      ∑ a : Fin 4, ∑ r : Fin q, (meanVec (fun i => stackQuatBlocks (b i)) (e (a, r))) ^ 2 :=
    Finset.single_le_sum (f := fun a : Fin 4 =>
        ∑ r : Fin q, (meanVec (fun i => stackQuatBlocks (b i)) (e (a, r))) ^ 2)
      (fun a _ => Finset.sum_nonneg fun r _ => sq_nonneg _) (Finset.mem_univ (0 : Fin 4))
  have h0_eq : ∑ r : Fin q, (meanVec (fun i => stackQuatBlocks (b i)) (e (0, r))) ^ 2 =
      (∑ r : Fin q, ((∑ i : Fin N, b i r 0) / (N : ℝ)) ^ 2) / (q : ℝ) := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [hmean_entry 0 r, mul_pow, div_pow, one_pow, Real.sq_sqrt hq_pos.le]
    ring
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin q))
    (fun r => (∑ i : Fin N, b i r 0) / (N : ℝ)) (fun _ => (1 : ℝ))
  simp only [mul_one, one_pow, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul] at hcs
  have hqα : (q : ℝ) * α ≤ ∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ) := by
    have := mul_le_mul_of_nonneg_left hbias hq_pos.le
    have hqmul : (q : ℝ) * ((∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ)) / (q : ℝ)) =
        ∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ) := by field_simp [hq_ne]
    linarith
  have hsq_le : ((q : ℝ) * α) ^ 2 ≤
      (∑ r : Fin q, ((∑ i : Fin N, b i r 0) / (N : ℝ)) ^ 2) * (q : ℝ) := by
    have h1 : ((q : ℝ) * α) ^ 2 ≤ (∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ)) ^ 2 := by
      have hnn : 0 ≤ (q : ℝ) * α := mul_nonneg hq_pos.le hα
      nlinarith
    linarith
  have hα2 : α ^ 2 ≤ (∑ r : Fin q, ((∑ i : Fin N, b i r 0) / (N : ℝ)) ^ 2) / (q : ℝ) := by
    rw [le_div_iff₀ hq_pos]
    have hq2 : (q : ℝ) * α ^ 2 * (q : ℝ) = ((q : ℝ) * α) ^ 2 := by ring
    nlinarith [hq2]
  linarith

lemma normSq_baseQuatFiberEmbed {d_base q : ℕ}
    (base : Fin d_base → ℝ) (b : Fin q → Fin 4 → ℝ) :
    normSq (baseQuatFiberEmbed base b) =
      (1 / 2 : ℝ) * normSq base + (1 / 2 : ℝ) * normSq (stackQuatBlocks b) := by
  rw [normSq_eq_sum_sq, normSq_eq_sum_sq, normSq_eq_sum_sq, Fin.sum_univ_add]
  congr 1
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold baseQuatFiberEmbed
    simp only [Fin.val_castAdd, k.isLt, ↓reduceDIte, mul_pow, div_pow, one_pow,
      Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold baseQuatFiberEmbed
    have hnot : ¬ (d_base + k.val < d_base) := by omega
    simp only [Fin.val_natAdd, hnot, ↓reduceDIte, Nat.add_sub_cancel_left, Fin.eta, mul_pow,
      div_pow, one_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

/-- **Theorem 2c — Product-Fiber / Quaternion Scalar-Bias `PR` Collapse & Mean-Centered Restoration.**
    1. **Pure `q`-block unit quaternion stack (`D = 4 * q`, `1 / √q` scaling):** for `0 < N`, `0 < q`,
       unit blocks (`∀ i r, normSq (b i r) = 1`), and block-averaged scalar mean
       `(1 / q) ∑_r ((1 / N) ∑_i b i r 0) ≥ α > 0`:
       `∀ i, normSq (z i) = 1`, `α ^ 2 ≤ normSq (meanVec z)`, `α ^ 4 ≤ frobSq (nematicCov z)`,
       and `participationRatio z ≤ 1 / α ^ 4` independent of `q` and `D = 4 * q`;
    2. **Base + `q`-quaternion fiber split (`D = d_base + 4 * q`, `1 / √2` base + `1 / √(2 * q)` fiber):**
       for unit base (`∀ i, normSq (base i) = 1`) and unit quaternion blocks with the same scalar
       average `≥ α > 0`:
       `∀ i, normSq (z i) = 1`, `α ^ 2 / 2 ≤ normSq (meanVec z)`, `α ^ 4 / 4 ≤ frobSq (nematicCov z)`,
       and `participationRatio z ≤ 4 / α ^ 4` independent of `d_base`, `q`, and `D = d_base + 4 * q`;
    3. **Mean-centered antipodal restoration:** for EVERY `0 < D`, there exists a unit ensemble on
       `Fin (2 * D) → Fin D → ℝ` with `meanVec = 0` (`c = 0`) restoring full `participationRatio = D`. -/
theorem quaternion_scalar_bias_pr_collapse :
    (∀ {N q : ℕ}, 0 < N → 0 < q →
      ∀ (b : Fin N → Fin q → Fin 4 → ℝ), (∀ i r, normSq (b i r) = 1) →
      ∀ {α : ℝ}, 0 < α →
      α ≤ (∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ)) / (q : ℝ) →
      let z := fun i => stackQuatBlocks (b i)
      (∀ i, normSq (z i) = 1) ∧
      α ^ 2 ≤ normSq (meanVec z) ∧
      α ^ 4 ≤ frobSq (nematicCov z) ∧
      participationRatio z ≤ 1 / α ^ 4) ∧
    (∀ {N d_base q : ℕ}, 0 < N → 0 < q →
      ∀ (base : Fin N → Fin d_base → ℝ) (b : Fin N → Fin q → Fin 4 → ℝ),
      (∀ i, normSq (base i) = 1) → (∀ i r, normSq (b i r) = 1) →
      ∀ {α : ℝ}, 0 < α →
      α ≤ (∑ r : Fin q, (∑ i : Fin N, b i r 0) / (N : ℝ)) / (q : ℝ) →
      let z := fun i => baseQuatFiberEmbed (base i) (b i)
      (∀ i, normSq (z i) = 1) ∧
      α ^ 2 / 2 ≤ normSq (meanVec z) ∧
      α ^ 4 / 4 ≤ frobSq (nematicCov z) ∧
      participationRatio z ≤ 4 / α ^ 4) ∧
    (∀ {D : ℕ}, 0 < D →
      ∃ z : Fin (2 * D) → Fin D → ℝ,
        (∀ i, normSq (z i) = 1) ∧ meanVec z = 0 ∧ participationRatio z = (D : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro N q hN hq b hb α hα hbias z
    have hq_pos : (0 : ℝ) < (q : ℝ) := Nat.cast_pos.mpr hq
    have hunit : ∀ i, normSq (z i) = 1 := by
      intro i
      dsimp only [z]
      rw [normSq_stackQuatBlocks hq (b i)]
      simp only [hb i, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
      exact div_self hq_pos.ne'
    have hc_ge : α ^ 2 ≤ normSq (meanVec z) := normSq_meanVec_stackQuatBlocks_ge hq b hα.le hbias
    have hcone := unit_sphere_cone_pr_upper_bound hN z hunit
    have hfrob_ge : α ^ 4 ≤ frobSq (nematicCov z) := by
      have h1 : α ^ 4 ≤ (normSq (meanVec z)) ^ 2 := by
        have hsq : α ^ 4 = (α ^ 2) ^ 2 := by ring
        rw [hsq]; nlinarith [sq_nonneg α]
      linarith [hcone.2.2.1]
    have hpr_le : participationRatio z ≤ 1 / α ^ 4 := by
      rw [(participationRatio_unit_eq_inv_frobSq hN z hunit).2.2.1]
      exact one_div_le_one_div_of_le (pow_pos hα 4) hfrob_ge
    exact ⟨hunit, hc_ge, hfrob_ge, hpr_le⟩
  · intro N d_base q hN hq base b hbase hb α hα hbias z
    have hq_pos : (0 : ℝ) < (q : ℝ) := Nat.cast_pos.mpr hq
    have hunit_q : ∀ i, normSq (stackQuatBlocks (b i)) = 1 := by
      intro i
      rw [normSq_stackQuatBlocks hq (b i)]
      simp only [hb i, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
      exact div_self hq_pos.ne'
    have hunit : ∀ i, normSq (z i) = 1 := by
      intro i
      dsimp only [z]
      rw [normSq_baseQuatFiberEmbed, hbase i, hunit_q i]; norm_num
    have hmean_split : normSq (meanVec z) =
        (1 / 2 : ℝ) * normSq (meanVec base) +
        (1 / 2 : ℝ) * normSq (meanVec (fun i => stackQuatBlocks (b i))) := by
      have hvec : meanVec z = baseQuatFiberEmbed (meanVec base) (fun r a =>
          (∑ i : Fin N, b i r a) / (N : ℝ)) := by
        funext k
        dsimp only [z]
        unfold meanVec baseQuatFiberEmbed
        by_cases hk : k.val < d_base
        · simp only [hk, ↓reduceDIte]
          rw [← Finset.mul_sum]; ring
        · simp only [hk, ↓reduceDIte]
          rw [← Finset.mul_sum]
          have hstack : (∑ i : Fin N, stackQuatBlocks (b i) ⟨k.val - d_base, by omega⟩) / (N : ℝ) =
              stackQuatBlocks (fun r a => (∑ i : Fin N, b i r a) / (N : ℝ))
                ⟨k.val - d_base, by omega⟩ := by
            unfold stackQuatBlocks
            rw [← Finset.mul_sum]; ring
          rw [mul_div_assoc, hstack]
      have hstack_mean : stackQuatBlocks (fun r a => (∑ i : Fin N, b i r a) / (N : ℝ)) =
          meanVec (fun i => stackQuatBlocks (b i)) := by
        funext k
        unfold stackQuatBlocks meanVec
        rw [← Finset.mul_sum]; ring
      rw [hvec, normSq_baseQuatFiberEmbed, hstack_mean]
    have hc_ge : α ^ 2 / 2 ≤ normSq (meanVec z) := by
      have h1 := normSq_meanVec_stackQuatBlocks_ge hq b hα.le hbias
      have h2 := normSq_nonneg (meanVec base)
      linarith
    have hcone := unit_sphere_cone_pr_upper_bound hN z hunit
    have hfrob_ge : α ^ 4 / 4 ≤ frobSq (nematicCov z) := by
      have h1 : α ^ 4 / 4 ≤ (normSq (meanVec z)) ^ 2 := by
        have hsq : α ^ 4 / 4 = (α ^ 2 / 2) ^ 2 := by ring
        rw [hsq]; nlinarith [sq_nonneg α]
      linarith [hcone.2.2.1]
    have hpr_le : participationRatio z ≤ 4 / α ^ 4 := by
      rw [(participationRatio_unit_eq_inv_frobSq hN z hunit).2.2.1]
      have hpos : 0 < α ^ 4 / 4 := by positivity
      have h1 := one_div_le_one_div_of_le hpos hfrob_ge
      have hrew : (1 : ℝ) / (α ^ 4 / 4) = 4 / α ^ 4 := by field_simp [hα.ne']
      linarith [hrew]
    exact ⟨hunit, hc_ge, hfrob_ge, hpr_le⟩
  · intro D hD
    obtain ⟨z, hunit, hmean, hcov, _, _⟩ := antipodal_basis_isotropic_equilibrium_witness hD
    have hpr : participationRatio z = (D : ℝ) :=
      ((participationRatio_unit_bounds_and_iff (by omega : 0 < 2 * D) z hunit).2.2.1).mpr hcov
    exact ⟨z, hunit, hmean, hpr⟩

end Part2ConstantConeCollapse

/-! ## Part 3: Family 3 — Directed Non-Reciprocal Bipartite Jordan–Wielandt Dilation on `S^{r-1} × S^{r-1}` -/

section Part3DirectedJordanWielandt

/-- Symmetric part `(1 / 2) (M + Mᵀ)` of a square real matrix. -/
noncomputable def symPart {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  (1 / 2 : ℝ) • (M + Mᵀ)

/-- Skew-symmetric part `(1 / 2) (M - Mᵀ)` of a square real matrix. -/
noncomputable def skewPart {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  (1 / 2 : ℝ) • (M - Mᵀ)

/-- Explicit `2k × 2k` skew-symmetric orthogonal symplectic matrix `J_k`: under
    `finProdFinEquiv (m := 2) (n := k)`, it has the block form `[[0, -I_k], [I_k, 0]]`,
    which is permutation-equivalent to `k` diagonal `2 × 2` blocks `!![0, -1; 1, 0]`
    (and equals `!![0, -1; 1, 0]` for `k = 1`). -/
def symplecticBlock (k : ℕ) : Matrix (Fin (2 * k)) (Fin (2 * k)) ℝ :=
  fun i j =>
    let pi := (finProdFinEquiv (m := 2) (n := k)).symm i
    let pj := (finProdFinEquiv (m := 2) (n := k)).symm j
    if pi.2 = pj.2 then
      if pi.1 = 0 ∧ pj.1 = 1 then -1
      else if pi.1 = 1 ∧ pj.1 = 0 then 1
      else 0
    else 0

lemma fin_two_cases (x : Fin 2) : x = 0 ∨ x = 1 := by
  fin_cases x <;> simp

lemma fin2_symp_skew (a b : Fin 2) :
    (if b = 0 ∧ a = 1 then (-1 : ℝ) else if b = 1 ∧ a = 0 then 1 else 0) =
    -(if a = 0 ∧ b = 1 then (-1 : ℝ) else if a = 1 ∧ b = 0 then 1 else 0) := by
  fin_cases a <;> fin_cases b <;> norm_num

lemma fin2_symp_mul (a b c : Fin 2) :
    -(if b = 0 ∧ a = 1 then (-1 : ℝ) else if b = 1 ∧ a = 0 then 1 else 0) *
      (if a = 0 ∧ c = 1 then (-1 : ℝ) else if a = 1 ∧ c = 0 then 1 else 0) =
    if b ≠ a ∧ c ≠ a then 1 else 0 := by
  fin_cases a <;> fin_cases b <;> fin_cases c <;> norm_num

lemma symplecticBlock_one_eq : symplecticBlock 1 = !![0, -1; 1, 0] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [symplecticBlock, finProdFinEquiv, Fin.divNat, Fin.modNat]

/-- Symmetric Jordan–Wielandt bipartite block dilation `H(M) = [[0, M], [Mᵀ, 0]]` on `Fin m ⊕ Fin n`. -/
def jordanWielandt {m n : ℕ} (M : Matrix (Fin m) (Fin n) ℝ) :
    Matrix (Fin m ⊕ Fin n) (Fin m ⊕ Fin n) ℝ :=
  Matrix.fromBlocks 0 M Mᵀ 0

/-- Out-chart matrix `E_out(i, k) = √σ_k * u_k(i)` for rank-`r` bipartite factorization. -/
noncomputable def bipartiteOut {V r : ℕ} (σ : Fin r → ℝ) (u : Fin r → Fin V → ℝ) :
    Matrix (Fin V) (Fin r) ℝ :=
  fun i k => Real.sqrt (σ k) * u k i

/-- In-chart matrix `E_in(j, k) = √σ_k * v_k(j)` for rank-`r` bipartite factorization. -/
noncomputable def bipartiteIn {V r : ℕ} (σ : Fin r → ℝ) (v : Fin r → Fin V → ℝ) :
    Matrix (Fin V) (Fin r) ℝ :=
  fun j k => Real.sqrt (σ k) * v k j

/-- Product-sphere embedding `(e_out / √2, e_in / √2)` mapping `S^{r-1} × S^{r-1}` into `S^{2r-1}`. -/
noncomputable def productSphereEmbed {r : ℕ} (e_out e_in : Fin r → ℝ) : Fin (2 * r) → ℝ :=
  fun k =>
    if h : k.val < r then e_out ⟨k.val, h⟩ / Real.sqrt 2
    else e_in ⟨k.val - r, by omega⟩ / Real.sqrt 2

/-- **Theorem 3a — Exact Symmetric + Skew-Symmetric Frobenius Pythagorean Decomposition & Non-Reciprocal Witness.**
    1. For every square matrix `M : Matrix (Fin n) (Fin n) ℝ`:
       - `M = symPart M + skewPart M`, `(symPart M)ᵀ = symPart M`, `(skewPart M)ᵀ = -skewPart M`;
       - `frobInner (symPart M) (skewPart M) = 0`;
       - `frobSq M = frobSq (symPart M) + frobSq (skewPart M)`;
       - Symmetric-approximation blindness: for EVERY symmetric matrix `S` (`Sᵀ = S`, including any
         single-chart Gram matrix `Z * Zᵀ`), `frobInner S (skewPart M) = 0` and
         `frobSq (S - M) = frobSq (S - symPart M) + frobSq (skewPart M) ≥ frobSq (skewPart M)`;
    2. For every `0 < k`, `J_k := symplecticBlock k` is a full-rank orthogonal skew-symmetric matrix
       with `symPart J_k = 0`, `J_kᵀ * J_k = 1`, `J_k * J_kᵀ = 1`, `frobSq J_k = frobSq (skewPart J_k) = 2 * k > 0`,
       and `∀ S, Sᵀ = S → 2 * k ≤ frobSq (S - J_k)`. -/
theorem matrix_sym_skew_frob_pythagorean_and_witness :
    (∀ {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ),
      M = symPart M + skewPart M ∧
      (symPart M)ᵀ = symPart M ∧
      (skewPart M)ᵀ = -skewPart M ∧
      frobInner (symPart M) (skewPart M) = 0 ∧
      frobSq M = frobSq (symPart M) + frobSq (skewPart M) ∧
      (∀ S : Matrix (Fin n) (Fin n) ℝ, Sᵀ = S →
        frobInner S (skewPart M) = 0 ∧
        frobSq (S - M) = frobSq (S - symPart M) + frobSq (skewPart M) ∧
        frobSq (skewPart M) ≤ frobSq (S - M))) ∧
    (∀ {k : ℕ}, 0 < k →
      let J := symplecticBlock k
      symPart J = 0 ∧
      Jᵀ * J = 1 ∧
      J * Jᵀ = 1 ∧
      frobSq J = (2 * k : ℝ) ∧
      frobSq (skewPart J) = (2 * k : ℝ) ∧
      (0 : ℝ) < frobSq J ∧
      (∀ S : Matrix (Fin (2 * k)) (Fin (2 * k)) ℝ, Sᵀ = S → (2 * k : ℝ) ≤ frobSq (S - J))) := by
  have horth_sym_skew : ∀ {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ),
      Aᵀ = A → Bᵀ = -B → frobInner A B = 0 := by
    intro n A B hA hB
    have h := frobInner_transpose A B
    rw [hA, hB, frobInner_neg_right] at h
    linarith
  have hpart1 : ∀ {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ),
      M = symPart M + skewPart M ∧
      (symPart M)ᵀ = symPart M ∧
      (skewPart M)ᵀ = -skewPart M ∧
      frobInner (symPart M) (skewPart M) = 0 ∧
      frobSq M = frobSq (symPart M) + frobSq (skewPart M) ∧
      (∀ S : Matrix (Fin n) (Fin n) ℝ, Sᵀ = S →
        frobInner S (skewPart M) = 0 ∧
        frobSq (S - M) = frobSq (S - symPart M) + frobSq (skewPart M) ∧
        frobSq (skewPart M) ≤ frobSq (S - M)) := by
    intro n M
    have hdecomp : M = symPart M + skewPart M := by
      ext i j; simp [symPart, skewPart]; ring
    have hsym : (symPart M)ᵀ = symPart M := by
      ext i j; simp [symPart]; ring
    have hskew : (skewPart M)ᵀ = -skewPart M := by
      ext i j; simp [skewPart]; ring
    have horth : frobInner (symPart M) (skewPart M) = 0 := horth_sym_skew _ _ hsym hskew
    have hpyth : frobSq M = frobSq (symPart M) + frobSq (skewPart M) := by
      conv_lhs => rw [hdecomp]
      rw [frobSq_add, horth]; ring
    refine ⟨hdecomp, hsym, hskew, horth, hpyth, ?_⟩
    intro S hS
    have hS_orth : frobInner S (skewPart M) = 0 := horth_sym_skew S _ hS hskew
    have hsub : S - M = (S - symPart M) - skewPart M := by
      ext i j; simp [symPart, skewPart]; ring
    have hsub_orth : frobInner (S - symPart M) (skewPart M) = 0 := by
      rw [frobInner_sub_left, hS_orth, horth, sub_self]
    have hsub_pyth : frobSq (S - M) = frobSq (S - symPart M) + frobSq (skewPart M) := by
      rw [hsub, frobSq_sub, hsub_orth]; ring
    exact ⟨hS_orth, hsub_pyth, by linarith [frobSq_nonneg (S - symPart M)]⟩
  refine ⟨hpart1, ?_⟩
  intro k hk J
  let e : Fin 2 × Fin k ≃ Fin (2 * k) := finProdFinEquiv
  have hJ_skew : Jᵀ = -J := by
    ext i j
    dsimp only [J, symplecticBlock]
    simp only [Matrix.transpose_apply, Matrix.neg_apply]
    set pi := e.symm i
    set pj := e.symm j
    by_cases h2 : pj.2 = pi.2
    · have h2' : pi.2 = pj.2 := h2.symm
      change (if pj.2 = pi.2 then
          if pj.1 = 0 ∧ pi.1 = 1 then (-1 : ℝ) else if pj.1 = 1 ∧ pi.1 = 0 then 1 else 0 else 0) =
        -(if pi.2 = pj.2 then
          if pi.1 = 0 ∧ pj.1 = 1 then (-1 : ℝ) else if pi.1 = 1 ∧ pj.1 = 0 then 1 else 0 else 0)
      rw [if_pos h2, if_pos h2']
      exact fin2_symp_skew pi.1 pj.1
    · have h2' : pi.2 ≠ pj.2 := fun h => h2 h.symm
      change (if pj.2 = pi.2 then _ else (0 : ℝ)) = -(if pi.2 = pj.2 then _ else (0 : ℝ))
      simp only [h2, h2', ↓reduceIte, neg_zero]
  have hsym0 : symPart J = 0 := by
    unfold symPart; rw [hJ_skew, add_neg_cancel, smul_zero]
  have hskewJ : skewPart J = J := by
    unfold skewPart; rw [hJ_skew]
    ext i j; simp; ring
  have hJtJ : Jᵀ * J = 1 := by
    ext i j
    rw [Matrix.mul_apply, hJ_skew]
    set pi := e.symm i
    set pj := e.symm j
    have hsum : ∑ l : Fin (2 * k), (-J) i l * J l j =
        ∑ a : Fin 2, ∑ r : Fin k, (-J) i (e (a, r)) * J (e (a, r)) j := by
      rw [← Fintype.sum_prod_type']
      exact (Fintype.sum_equiv e _ _ (fun _ => rfl)).symm
    rw [hsum, Fin.sum_univ_two]
    have hpt : ∀ a : Fin 2, ∀ r : Fin k,
        (-J) i (e (a, r)) * J (e (a, r)) j =
        if pi.2 = r ∧ pj.2 = r then
          (if pi.1 ≠ a ∧ pj.1 ≠ a then (1 : ℝ) else 0)
        else 0 := by
      intro a r
      simp only [Matrix.neg_apply]
      dsimp only [J, symplecticBlock]
      simp only [e, Equiv.symm_apply_apply]
      change -(if pi.2 = r then
          if pi.1 = 0 ∧ a = 1 then -1 else if pi.1 = 1 ∧ a = 0 then 1 else 0 else 0) *
        (if r = pj.2 then
          if a = 0 ∧ pj.1 = 1 then -1 else if a = 1 ∧ pj.1 = 0 then 1 else 0 else 0) = _
      by_cases h1 : pi.2 = r
      · by_cases h2 : pj.2 = r
        · have h2' : r = pj.2 := h2.symm
          rw [if_pos h1, if_pos h2']
          conv_rhs => rw [if_pos ⟨h1, h2⟩]
          exact fin2_symp_mul a pi.1 pj.1
        · have h2' : r ≠ pj.2 := fun h => h2 h.symm
          simp [h1, h2, h2']
      · simp [h1]
    simp_rw [hpt]
    have hcollapse : ∀ a : Fin 2,
        (∑ r : Fin k, if pi.2 = r ∧ pj.2 = r then
            if pi.1 ≠ a ∧ pj.1 ≠ a then (1 : ℝ) else 0 else 0) =
        if pi.2 = pj.2 ∧ pi.1 ≠ a ∧ pj.1 ≠ a then 1 else 0 := by
      intro a
      by_cases h2 : pi.2 = pj.2
      · rw [← Finset.sum_subset (Finset.subset_univ ({pi.2} : Finset (Fin k))) (fun r _ hr => by
          simp only [Finset.mem_singleton] at hr
          have hne : pi.2 ≠ r := Ne.symm hr
          simp [hne])]
        rw [Finset.sum_singleton]
        simp [h2]
      · simp only [h2, false_and, ↓reduceIte]
        refine Finset.sum_eq_zero fun r _ => ?_
        have hfalse : ¬ (pi.2 = r ∧ pj.2 = r) := fun ⟨h1, h3⟩ => h2 (h1.trans h3.symm)
        simp [hfalse]
    rw [hcollapse 0, hcollapse 1]
    have hij_iff : i = j ↔ pi.2 = pj.2 ∧ pi.1 = pj.1 := by
      constructor
      · intro h; subst h; exact ⟨rfl, rfl⟩
      · intro ⟨h2, h1⟩
        apply e.symm.injective
        exact Prod.ext h1 h2
    rw [Matrix.one_apply]
    by_cases hij : i = j
    · obtain ⟨h2, h1⟩ := hij_iff.mp hij
      simp only [hij, h2, ↓reduceIte, true_and]
      rcases fin_two_cases pi.1 with hi | hi <;> rcases fin_two_cases pj.1 with hj | hj <;>
        simp [hi, hj] at h1 ⊢
    · simp only [hij, ↓reduceIte]
      by_cases h2 : pi.2 = pj.2
      · have h1 : pi.1 ≠ pj.1 := fun h => hij (hij_iff.mpr ⟨h2, h⟩)
        simp only [h2, true_and]
        rcases fin_two_cases pi.1 with hi | hi <;> rcases fin_two_cases pj.1 with hj | hj <;>
          simp [hi, hj] at h1 ⊢
      · simp [h2]
  have hJJt : J * Jᵀ = 1 := by
    have hneg : J * Jᵀ = (-J) * (-Jᵀ) := by simp
    rw [hneg, hJ_skew, neg_neg]
    have : (-J) * J = Jᵀ * J := by rw [hJ_skew]
    rw [this, hJtJ]
  have hfrobJ : frobSq J = (2 * k : ℝ) := by
    rw [frobSq_eq_trace_transpose_mul, hJtJ]
    simp [Matrix.trace, Matrix.diag]
  have hfrob_skew : frobSq (skewPart J) = (2 * k : ℝ) := by rw [hskewJ, hfrobJ]
  have hfrob_pos : (0 : ℝ) < frobSq J := by
    rw [hfrobJ]
    have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr hk
    linarith
  have hblind : ∀ S : Matrix (Fin (2 * k)) (Fin (2 * k)) ℝ, Sᵀ = S →
      (2 * k : ℝ) ≤ frobSq (S - J) := by
    intro S hS
    have h := (hpart1 J).2.2.2.2.2 S hS |>.2.2
    rw [hfrob_skew] at h
    exact h
  exact ⟨hsym0, hJtJ, hJJt, hfrobJ, hfrob_skew, hfrob_pos, hblind⟩

/-- **Theorem 3b — Symmetric Jordan–Wielandt Block Dilation & Exact Equation-Level Paired Eigen-Correspondence.**
    For any real matrix `M : Matrix (Fin m) (Fin n) ℝ` and `H := jordanWielandt M = [[0, M], [Mᵀ, 0]]`:
    1. Exact symmetry `Hᵀ = H`;
    2. Exact block-diagonal square `H * H = Matrix.fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M)`;
    3. Exact Frobenius doubling `∑ a, ∑ b, (H a b) ^ 2 = 2 * frobSq M`;
    4. Exact equation-level paired eigen-correspondence for ALL `u : Fin m → ℝ`, `v : Fin n → ℝ`,
       `σ : ℝ` (including `u = v = 0`):
       `(M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔ H *ᵥ Sum.elim u v = σ • Sum.elim u v`
       `↔ (H *ᵥ Sum.elim u v = σ • Sum.elim u v ∧ H *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v))`. -/
theorem jordanWielandt_symm_and_paired_eigen {m n : ℕ} (M : Matrix (Fin m) (Fin n) ℝ) :
    let H := jordanWielandt M
    Hᵀ = H ∧
    H * H = Matrix.fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M) ∧
    (∑ a : Fin m ⊕ Fin n, ∑ b : Fin m ⊕ Fin n, (H a b) ^ 2) = 2 * frobSq M ∧
    (∀ (u : Fin m → ℝ) (v : Fin n → ℝ) (σ : ℝ),
      ((M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔ H *ᵥ Sum.elim u v = σ • Sum.elim u v) ∧
      ((M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔
        (H *ᵥ Sum.elim u v = σ • Sum.elim u v ∧
         H *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v)))) := by
  intro H
  have hsymm : Hᵀ = H := by
    dsimp only [H]; unfold jordanWielandt
    simp [Matrix.fromBlocks_transpose]
  have hsq : H * H = Matrix.fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M) := by
    dsimp only [H]; unfold jordanWielandt
    rw [Matrix.fromBlocks_multiply]
    simp
  have hfrob : (∑ a : Fin m ⊕ Fin n, ∑ b : Fin m ⊕ Fin n, (H a b) ^ 2) = 2 * frobSq M := by
    simp only [Fintype.sum_sum_type, H, jordanWielandt, Matrix.fromBlocks_apply₁₁,
      Matrix.fromBlocks_apply₁₂, Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂,
      Matrix.zero_apply, sq, mul_zero, Finset.sum_const_zero, zero_add, add_zero]
    have h1 : (∑ i : Fin m, ∑ j : Fin n, M i j * M i j) = frobSq M := by
      unfold frobSq
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq (M i j)).symm
    have h2 : (∑ j : Fin n, ∑ i : Fin m, Mᵀ j i * Mᵀ j i) = frobSq M := by
      rw [Finset.sum_comm]
      exact h1
    rw [h1, h2]; ring
  have heig : ∀ (u : Fin m → ℝ) (v : Fin n → ℝ) (σ : ℝ),
      ((M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔ H *ᵥ Sum.elim u v = σ • Sum.elim u v) ∧
      ((M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔
        (H *ᵥ Sum.elim u v = σ • Sum.elim u v ∧
         H *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v))) := by
    intro u v σ
    have hpos_mv : H *ᵥ Sum.elim u v = Sum.elim (M *ᵥ v) (Mᵀ *ᵥ u) := by
      dsimp only [H]; unfold jordanWielandt
      rw [Matrix.fromBlocks_mulVec]
      simp
    have hneg_mv : H *ᵥ Sum.elim u (-v) = Sum.elim (-(M *ᵥ v)) (Mᵀ *ᵥ u) := by
      dsimp only [H]; unfold jordanWielandt
      rw [Matrix.fromBlocks_mulVec]
      simp [Matrix.mulVec_neg]
    have hsmul_pos : σ • Sum.elim u v = Sum.elim (σ • u) (σ • v) := by
      funext x; cases x <;> rfl
    have hsmul_neg : (-σ) • Sum.elim u (-v) = Sum.elim (-(σ • u)) (σ • v) := by
      funext x; cases x with
      | inl i => simp [Pi.smul_apply]
      | inr j => simp [Pi.smul_apply]
    have hiff1 : (M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔ H *ᵥ Sum.elim u v = σ • Sum.elim u v := by
      rw [hpos_mv, hsmul_pos]
      constructor
      · intro ⟨h1, h2⟩; rw [h1, h2]
      · intro h
        exact ⟨funext fun i => congrFun h (Sum.inl i), funext fun j => congrFun h (Sum.inr j)⟩
    have hiff2 : (M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ↔
        (H *ᵥ Sum.elim u v = σ • Sum.elim u v ∧
         H *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v)) := by
      constructor
      · intro h
        refine ⟨hiff1.mp h, ?_⟩
        rw [hneg_mv, hsmul_neg, h.1, h.2]
      · intro ⟨h1, _⟩; exact hiff1.mpr h1
    exact ⟨hiff1, hiff2⟩
  exact ⟨hsymm, hsq, hfrob, heig⟩

lemma dot_productSphereEmbed {r : ℕ} (a₁ b₁ a₂ b₂ : Fin r → ℝ) :
    dot (productSphereEmbed a₁ b₁) (productSphereEmbed a₂ b₂) =
      (dot a₁ a₂ + dot b₁ b₂) / 2 := by
  have hsplit : ∀ f : Fin (2 * r) → ℝ,
      (∑ k : Fin (2 * r), f k) =
        (∑ k : Fin r, f ⟨k.val, by omega⟩) + (∑ k : Fin r, f ⟨r + k.val, by omega⟩) := by
    intro f
    have h1 : (∑ k : Fin (2 * r), f k) = ∑ k ∈ Finset.range (2 * r),
        if h : k < 2 * r then f ⟨k, h⟩ else 0 := by
      rw [← Fin.sum_univ_eq_sum_range (fun k => if h : k < 2 * r then f ⟨k, h⟩ else 0)]
      exact Finset.sum_congr rfl fun k _ => by simp [k.isLt]
    have hrange : Finset.range (2 * r) = Finset.range (r + r) := by rw [two_mul]
    rw [h1, hrange, Finset.sum_range_add]
    congr 1
    · rw [← Fin.sum_univ_eq_sum_range]
      exact Finset.sum_congr rfl fun k _ => by simp [show k.val < 2 * r by omega]
    · rw [← Fin.sum_univ_eq_sum_range]
      exact Finset.sum_congr rfl fun k _ => by simp [show r + k.val < 2 * r by omega]
  unfold dot
  rw [hsplit]
  have hsq2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hleft : (∑ k : Fin r, productSphereEmbed a₁ b₁ ⟨k.val, by omega⟩ *
      productSphereEmbed a₂ b₂ ⟨k.val, by omega⟩) = (∑ k : Fin r, a₁ k * a₂ k) / 2 := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold productSphereEmbed
    simp only [k.isLt, ↓reduceDIte, Fin.eta]
    rw [div_mul_div_comm, hsq2]
  have hright : (∑ k : Fin r, productSphereEmbed a₁ b₁ ⟨r + k.val, by omega⟩ *
      productSphereEmbed a₂ b₂ ⟨r + k.val, by omega⟩) = (∑ k : Fin r, b₁ k * b₂ k) / 2 := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold productSphereEmbed
    have hnot : ¬ (r + k.val < r) := by omega
    simp only [hnot, ↓reduceDIte, Nat.add_sub_cancel_left, Fin.eta]
    rw [div_mul_div_comm, hsq2]
  rw [hleft, hright]; ring

/-- **Theorem 3c — Bipartite Bilinear Reconstruction & Product-Sphere `S^{r-1} × S^{r-1} ⊂ S^{2r-1}` Geometry.**
    (Parts 1, 2, and 3 are standalone finite-dimensional geometric results — see HARD BOUNDARY (iv).)
    1. **Exact `r`-term (rank `≤ r`) bilinear reconstruction:** for any `σ : Fin r → ℝ` (`∀ k, 0 ≤ σ k`),
       `u, v : Fin r → Fin V → ℝ`, `E_out := bipartiteOut σ u`, and `E_in := bipartiteIn σ v`:
       - `∀ i j, dot (E_out i) (E_in j) = ∑ k, σ k * u k i * v k j` and
         `E_out * E_inᵀ = fun i j => ∑ k, σ k * u k i * v k j`;
       - Whenever `M = fun i j => ∑ k, σ k * u k i * v k j`, `E_out * E_inᵀ = M`, so
         `symPart (E_out * E_inᵀ) = symPart M`, `skewPart (E_out * E_inᵀ) = skewPart M`, and
         `frobSq (E_out * E_inᵀ - M) = 0`;
       - Concrete non-reciprocal witness: `J_1 = symplecticBlock 1` admits an exact 2-term bipartite
         factorization (`σ > 0`) with `E_out * E_inᵀ = J_1` (`frobSq (E_out * E_inᵀ - J_1) = 0`);
    2. **Product-sphere normalization on `S^{r-1} × S^{r-1} ⊂ S^{2r-1}`:** for unit factors
       `∀ i, normSq (e_out i) = 1 ∧ normSq (e_in i) = 1`, `z i := productSphereEmbed (e_out i) (e_in i)`
       satisfies `∀ i, normSq (z i) = 1`, `dot (z i) (z j) = (dot (e_out i) (e_out j) + dot (e_in i) (e_in j)) / 2`,
       `normSq (meanVec z) = (normSq (meanVec e_out) + normSq (meanVec e_in)) / 2`, and
       `meanVec e_out = 0 ∧ meanVec e_in = 0 → meanVec z = 0`;
    3. **Zero forced scalar-cone bias & full-rank witness:** for EVERY `0 < r`, proves existence of a
       `4 * r`-point ensemble `(e_out, e_in)` on `S^{r-1} × S^{r-1}` (realized explicitly in the proof)
       whose joint embedding `z i = productSphereEmbed (e_out i) (e_in i)` satisfies
       `∀ i, normSq (e_out i) = 1 ∧ normSq (e_in i) = 1 ∧ normSq (z i) = 1`,
       `meanVec z = 0`, `nematicCov z = (1 / (2 * r : ℝ)) • 1`, and `participationRatio z = (2 * r : ℝ)`. -/
theorem bipartite_bilinear_reconstruction_and_product_sphere :
    (∀ {V r : ℕ} (σ : Fin r → ℝ), (∀ k, 0 ≤ σ k) →
      ∀ (u v : Fin r → Fin V → ℝ),
      let E_out := bipartiteOut σ u
      let E_in := bipartiteIn σ v
      (∀ i j : Fin V, dot (E_out i) (E_in j) = ∑ k : Fin r, σ k * u k i * v k j) ∧
      E_out * E_inᵀ = (fun i j => ∑ k : Fin r, σ k * u k i * v k j) ∧
      (∀ M : Matrix (Fin V) (Fin V) ℝ, M = (fun i j => ∑ k : Fin r, σ k * u k i * v k j) →
        symPart (E_out * E_inᵀ) = symPart M ∧
        skewPart (E_out * E_inᵀ) = skewPart M ∧
        frobSq (E_out * E_inᵀ - M) = 0)) ∧
    (∃ (σ : Fin 2 → ℝ) (u v : Fin 2 → Fin 2 → ℝ),
      (∀ k, 0 < σ k) ∧
      bipartiteOut σ u * (bipartiteIn σ v)ᵀ = symplecticBlock 1 ∧
      frobSq (bipartiteOut σ u * (bipartiteIn σ v)ᵀ - symplecticBlock 1) = 0) ∧
    (∀ {N r : ℕ} (e_out e_in : Fin N → Fin r → ℝ),
      (∀ i, normSq (e_out i) = 1) → (∀ i, normSq (e_in i) = 1) →
      let z := fun i => productSphereEmbed (e_out i) (e_in i)
      (∀ i, normSq (z i) = 1) ∧
      (∀ i j, dot (z i) (z j) = (dot (e_out i) (e_out j) + dot (e_in i) (e_in j)) / 2) ∧
      normSq (meanVec z) = (normSq (meanVec e_out) + normSq (meanVec e_in)) / 2 ∧
      (meanVec e_out = 0 → meanVec e_in = 0 → meanVec z = 0)) ∧
    (∀ {r : ℕ}, 0 < r →
      ∃ (e_out e_in : Fin (4 * r) → Fin r → ℝ),
        let z := fun i => productSphereEmbed (e_out i) (e_in i)
        (∀ i, normSq (e_out i) = 1) ∧
        (∀ i, normSq (e_in i) = 1) ∧
        (∀ i, normSq (z i) = 1) ∧
        meanVec z = 0 ∧
        nematicCov z = (1 / ((2 * r : ℕ) : ℝ)) • (1 : Matrix (Fin (2 * r)) (Fin (2 * r)) ℝ) ∧
        participationRatio z = (2 * r : ℝ)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro V r σ hσ u v E_out E_in
    have hdot : ∀ i j : Fin V, dot (E_out i) (E_in j) = ∑ k : Fin r, σ k * u k i * v k j := by
      intro i j
      unfold dot
      refine Finset.sum_congr rfl fun k _ => ?_
      dsimp only [E_out, E_in]; unfold bipartiteOut bipartiteIn
      calc
        Real.sqrt (σ k) * u k i * (Real.sqrt (σ k) * v k j)
            = (Real.sqrt (σ k) * Real.sqrt (σ k)) * u k i * v k j := by ring
        _ = σ k * u k i * v k j := by rw [Real.mul_self_sqrt (hσ k)]
    have hmat : E_out * E_inᵀ = (fun i j => ∑ k : Fin r, σ k * u k i * v k j) := by
      ext i j
      change dot (E_out i) (E_in j) = _
      exact hdot i j
    refine ⟨hdot, hmat, ?_⟩
    intro M hM
    rw [hmat, ← hM]
    exact ⟨rfl, rfl, by rw [sub_self]; exact (frobSq_eq_zero_iff 0).mpr rfl⟩
  · refine ⟨![1, 1], ![![1, 0], ![0, 1]], ![![0, -1], ![1, 0]], ?_, ?_, ?_⟩
    · intro k; fin_cases k <;> norm_num
    · rw [symplecticBlock_one_eq]
      ext i j
      fin_cases i <;> fin_cases j <;>
        (simp [bipartiteOut, bipartiteIn, Matrix.mul_apply, Fin.sum_univ_two]; try norm_num)
    · have h : bipartiteOut (![(1 : ℝ), 1]) (![![1, 0], ![0, 1]]) *
          (bipartiteIn (![(1 : ℝ), 1]) (![![0, -1], ![1, 0]]))ᵀ = symplecticBlock 1 := by
        rw [symplecticBlock_one_eq]
        ext i j
        fin_cases i <;> fin_cases j <;>
          (simp [bipartiteOut, bipartiteIn, Matrix.mul_apply, Fin.sum_univ_two]; try norm_num)
      rw [h, sub_self]
      exact (frobSq_eq_zero_iff 0).mpr rfl
  · intro N r e_out e_in hout hin z
    have hdot : ∀ i j, dot (z i) (z j) = (dot (e_out i) (e_out j) + dot (e_in i) (e_in j)) / 2 :=
      fun i j => dot_productSphereEmbed (e_out i) (e_in i) (e_out j) (e_in j)
    have hunit : ∀ i, normSq (z i) = 1 := by
      intro i
      change dot (z i) (z i) = 1
      rw [hdot i i]
      change (normSq (e_out i) + normSq (e_in i)) / 2 = 1
      rw [hout i, hin i]; norm_num
    have hmean_eq : meanVec z = productSphereEmbed (meanVec e_out) (meanVec e_in) := by
      funext k
      dsimp only [z]
      unfold meanVec productSphereEmbed
      by_cases hk : k.val < r
      · simp only [hk, ↓reduceDIte]
        rw [← Finset.sum_div]; ring
      · simp only [hk, ↓reduceDIte]
        rw [← Finset.sum_div]; ring
    have hmean_norm : normSq (meanVec z) = (normSq (meanVec e_out) + normSq (meanVec e_in)) / 2 := by
      rw [hmean_eq]
      exact dot_productSphereEmbed (meanVec e_out) (meanVec e_in) (meanVec e_out) (meanVec e_in)
    have hmean_zero : meanVec e_out = 0 → meanVec e_in = 0 → meanVec z = 0 := by
      intro h1 h2
      rw [hmean_eq, h1, h2]
      funext k; unfold productSphereEmbed; split_ifs <;> simp
    exact ⟨hunit, hdot, hmean_norm, hmean_zero⟩
  · intro r hr
    have hr_pos : (0 : ℝ) < (r : ℝ) := Nat.cast_pos.mpr hr
    have hr_ne : (r : ℝ) ≠ 0 := hr_pos.ne'
    have h4r_pos : 0 < 4 * r := by omega
    let eqv : (Fin 2 × Fin 2) × Fin r ≃ Fin (4 * r) :=
      (finProdFinEquiv (m := 2) (n := 2)).prodCongr (Equiv.refl (Fin r)) |>.trans
        (finProdFinEquiv (m := 4) (n := r))
    let sgn : Fin 2 → ℝ := fun s => if s = 0 then 1 else -1
    let basis : Fin r → Fin r → ℝ := fun k l => if k = l then 1 else 0
    let e_out : Fin (4 * r) → Fin r → ℝ := fun i =>
      let p := eqv.symm i
      sgn p.1.1 • basis p.2
    let e_in : Fin (4 * r) → Fin r → ℝ := fun i =>
      let p := eqv.symm i
      sgn p.1.2 • basis p.2
    let z : Fin (4 * r) → Fin (2 * r) → ℝ := fun i => productSphereEmbed (e_out i) (e_in i)
    have hbasis_norm : ∀ k : Fin r, normSq (basis k) = 1 := by
      intro k; rw [normSq_eq_sum_sq]; simp [basis]
    have hsgn_sq : ∀ s : Fin 2, (sgn s) ^ 2 = 1 := by
      intro s; fin_cases s <;> simp [sgn]
    have hout_unit : ∀ i, normSq (e_out i) = 1 := by
      intro i; dsimp only [e_out]; rw [normSq_smul, hsgn_sq, hbasis_norm]; ring
    have hin_unit : ∀ i, normSq (e_in i) = 1 := by
      intro i; dsimp only [e_in]; rw [normSq_smul, hsgn_sq, hbasis_norm]; ring
    have hz_unit : ∀ i, normSq (z i) = 1 := by
      intro i
      change dot (z i) (z i) = 1
      rw [dot_productSphereEmbed]
      change (normSq (e_out i) + normSq (e_in i)) / 2 = 1
      rw [hout_unit i, hin_unit i]; norm_num
    have hsum_eqv : ∀ f : Fin (4 * r) → ℝ,
        (∑ i : Fin (4 * r), f i) =
          ∑ s1 : Fin 2, ∑ s2 : Fin 2, ∑ k : Fin r, f (eqv ((s1, s2), k)) := by
      intro f
      have h1 : (∑ i : Fin (4 * r), f i) =
          ∑ p : (Fin 2 × Fin 2) × Fin r, f (eqv p) :=
        (Fintype.sum_equiv eqv (fun p => f (eqv p)) f (fun _ => rfl)).symm
      rw [h1, Fintype.sum_prod_type, Fintype.sum_prod_type]
    have hz_eval : ∀ s1 s2 : Fin 2, ∀ k : Fin r, ∀ a : Fin (2 * r),
        z (eqv ((s1, s2), k)) a =
          if h : a.val < r then
            (sgn s1 * basis k ⟨a.val, h⟩) / Real.sqrt 2
          else
            (sgn s2 * basis k ⟨a.val - r, by omega⟩) / Real.sqrt 2 := by
      intro s1 s2 k a
      dsimp only [z, productSphereEmbed, e_out, e_in]
      simp only [Equiv.symm_apply_apply, Pi.smul_apply, smul_eq_mul]
    have hmean0 : meanVec z = 0 := by
      funext a
      unfold meanVec
      rw [hsum_eqv]
      have h0 : ∑ s1 : Fin 2, ∑ s2 : Fin 2, ∑ k : Fin r, z (eqv ((s1, s2), k)) a = 0 := by
        simp_rw [hz_eval]
        by_cases ha : a.val < r
        · simp only [ha, ↓reduceDIte, Fin.sum_univ_two, sgn, ↓reduceIte, one_ne_zero]
          simp_rw [← Finset.sum_add_distrib]
          refine Finset.sum_eq_zero fun k _ => by ring
        · simp only [ha, ↓reduceDIte, Fin.sum_univ_two, sgn, ↓reduceIte, one_ne_zero]
          simp_rw [← Finset.sum_add_distrib]
          refine Finset.sum_eq_zero fun k _ => by ring
      rw [h0, zero_div]; rfl
    have hsq2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
    have hcov : nematicCov z = (1 / ((2 * r : ℕ) : ℝ)) • (1 : Matrix (Fin (2 * r)) (Fin (2 * r)) ℝ) := by
      ext a b
      unfold nematicCov
      rw [hsum_eqv]
      simp_rw [hz_eval]
      simp only [Matrix.smul_apply, smul_eq_mul, Matrix.one_apply]
      by_cases ha : a.val < r <;> by_cases hb : b.val < r
      · simp only [ha, hb, ↓reduceDIte]
        have hsum_ab : ∑ s1 : Fin 2, ∑ _s2 : Fin 2, ∑ k : Fin r,
            (sgn s1 * basis k ⟨a.val, ha⟩) / Real.sqrt 2 *
            ((sgn s1 * basis k ⟨b.val, hb⟩) / Real.sqrt 2) =
            if a = b then 2 else 0 := by
          have hinner : ∀ s1 : Fin 2,
              (∑ k : Fin r, (sgn s1 * basis k ⟨a.val, ha⟩) / Real.sqrt 2 *
                ((sgn s1 * basis k ⟨b.val, hb⟩) / Real.sqrt 2)) =
              if a = b then (1 / 2 : ℝ) else 0 := by
            intro s1
            have hpt : ∀ k : Fin r,
                (sgn s1 * basis k ⟨a.val, ha⟩) / Real.sqrt 2 *
                ((sgn s1 * basis k ⟨b.val, hb⟩) / Real.sqrt 2) =
                if k = ⟨a.val, ha⟩ ∧ k = ⟨b.val, hb⟩ then (1 / 2 : ℝ) else 0 := by
              intro k
              by_cases hka : k = ⟨a.val, ha⟩
              · by_cases hkb : k = ⟨b.val, hb⟩
                · have hb1 : basis k ⟨a.val, ha⟩ = 1 := by simp [basis, hka]
                  have hb2 : basis k ⟨b.val, hb⟩ = 1 := by simp [basis, hkb]
                  rw [hb1, hb2, div_mul_div_comm, hsq2, if_pos ⟨hka, hkb⟩]
                  have hs := hsgn_sq s1
                  have hmul : (sgn s1 * 1) * (sgn s1 * 1) = (sgn s1) ^ 2 := by ring
                  rw [hmul, hs]
                · have hb2 : basis k ⟨b.val, hb⟩ = 0 := by simp [basis, hkb]
                  simp [hkb, hb2]
              · have hb1 : basis k ⟨a.val, ha⟩ = 0 := by simp [basis, hka]
                simp [hka, hb1]
            simp_rw [hpt]
            by_cases hab : a = b
            · subst hab
              simp only [and_self, ↓reduceIte]
              rw [Finset.sum_ite_eq']
              simp
            · have hne : (⟨a.val, ha⟩ : Fin r) ≠ ⟨b.val, hb⟩ := by
                intro h
                exact hab (Fin.ext (congrArg (fun x : Fin r => x.val) h))
              simp only [hab, ↓reduceIte]
              refine Finset.sum_eq_zero fun k _ => ?_
              have hnot : ¬ (k = ⟨a.val, ha⟩ ∧ k = ⟨b.val, hb⟩) := fun ⟨h1, h2⟩ => hne (h1.symm.trans h2)
              simp only [hnot, ↓reduceIte]
          simp_rw [hinner]
          rw [Fin.sum_univ_two, Fin.sum_univ_two]
          split_ifs <;> norm_num
        rw [hsum_ab]
        split_ifs
        · push_cast; field_simp [hr_ne]; ring
        · simp
      · have hab : a ≠ b := fun h => hb (h ▸ ha)
        simp only [ha, hb, hab, ↓reduceDIte, ↓reduceIte, mul_zero]
        have h0 : ∑ s1 : Fin 2, ∑ s2 : Fin 2, ∑ k : Fin r,
            (sgn s1 * basis k ⟨a.val, ha⟩) / Real.sqrt 2 *
            ((sgn s2 * basis k ⟨b.val - r, by omega⟩) / Real.sqrt 2) = 0 := by
          simp only [Fin.sum_univ_two, sgn, ↓reduceIte, one_ne_zero]
          simp_rw [← Finset.sum_add_distrib]
          refine Finset.sum_eq_zero fun k _ => by ring
        rw [h0, zero_div]
      · have hab : a ≠ b := fun h => ha (h ▸ hb)
        simp only [ha, hb, hab, ↓reduceDIte, ↓reduceIte, mul_zero]
        have h0 : ∑ s1 : Fin 2, ∑ s2 : Fin 2, ∑ k : Fin r,
            (sgn s2 * basis k ⟨a.val - r, by omega⟩) / Real.sqrt 2 *
            ((sgn s1 * basis k ⟨b.val, hb⟩) / Real.sqrt 2) = 0 := by
          simp only [Fin.sum_univ_two, sgn, ↓reduceIte, one_ne_zero]
          simp_rw [← Finset.sum_add_distrib]
          refine Finset.sum_eq_zero fun k _ => by ring
        rw [h0, zero_div]
      · simp only [ha, hb, ↓reduceDIte]
        have hsum_ab : ∑ _s1 : Fin 2, ∑ s2 : Fin 2, ∑ k : Fin r,
            (sgn s2 * basis k ⟨a.val - r, by omega⟩) / Real.sqrt 2 *
            ((sgn s2 * basis k ⟨b.val - r, by omega⟩) / Real.sqrt 2) =
            if a = b then 2 else 0 := by
          have hinner : ∀ s2 : Fin 2,
              (∑ k : Fin r, (sgn s2 * basis k ⟨a.val - r, by omega⟩) / Real.sqrt 2 *
                ((sgn s2 * basis k ⟨b.val - r, by omega⟩) / Real.sqrt 2)) =
              if a = b then (1 / 2 : ℝ) else 0 := by
            intro s2
            have hpt : ∀ k : Fin r,
                (sgn s2 * basis k ⟨a.val - r, by omega⟩) / Real.sqrt 2 *
                ((sgn s2 * basis k ⟨b.val - r, by omega⟩) / Real.sqrt 2) =
                if k = ⟨a.val - r, by omega⟩ ∧ k = ⟨b.val - r, by omega⟩ then (1 / 2 : ℝ) else 0 := by
              intro k
              by_cases hka : k = ⟨a.val - r, by omega⟩
              · by_cases hkb : k = ⟨b.val - r, by omega⟩
                · have hb1 : basis k ⟨a.val - r, by omega⟩ = 1 := by simp [basis, hka]
                  have hb2 : basis k ⟨b.val - r, by omega⟩ = 1 := by simp [basis, hkb]
                  rw [hb1, hb2, div_mul_div_comm, hsq2, if_pos ⟨hka, hkb⟩]
                  have hs := hsgn_sq s2
                  have hmul : (sgn s2 * 1) * (sgn s2 * 1) = (sgn s2) ^ 2 := by ring
                  rw [hmul, hs]
                · have hb2 : basis k ⟨b.val - r, by omega⟩ = 0 := by simp [basis, hkb]
                  simp [hkb, hb2]
              · have hb1 : basis k ⟨a.val - r, by omega⟩ = 0 := by simp [basis, hka]
                simp [hka, hb1]
            simp_rw [hpt]
            by_cases hab : a = b
            · subst hab
              simp only [and_self, ↓reduceIte]
              rw [Finset.sum_ite_eq']
              simp
            · have hne : (⟨a.val - r, by omega⟩ : Fin r) ≠ ⟨b.val - r, by omega⟩ := by
                intro h
                have hv := congrArg (fun x : Fin r => x.val) h
                dsimp only at hv
                exact hab (Fin.ext (by omega))
              simp only [hab, ↓reduceIte]
              refine Finset.sum_eq_zero fun k _ => ?_
              have hnot : ¬ (k = ⟨a.val - r, by omega⟩ ∧ k = ⟨b.val - r, by omega⟩) :=
                fun ⟨h1, h2⟩ => hne (h1.symm.trans h2)
              simp only [hnot, ↓reduceIte]
          simp_rw [hinner]
          rw [Fin.sum_univ_two, Fin.sum_univ_two]
          split_ifs <;> norm_num
        rw [hsum_ab]
        split_ifs
        · push_cast; field_simp [hr_ne]; ring
        · simp
    have hpr : participationRatio z = (2 * r : ℝ) := by
      have h := ((participationRatio_unit_bounds_and_iff h4r_pos z hz_unit).2.2.1).mpr hcov
      simpa [Nat.cast_mul, Nat.cast_ofNat] using h
    exact ⟨e_out, e_in, hout_unit, hin_unit, hz_unit, hmean0, hcov, hpr⟩

end Part3DirectedJordanWielandt

/-! ## Part 4: Family 4 — Causal Prefix Nematic State Equivalence, `loheRHS` Weld & Tied-Boundary Softmax Law -/

section Part4CausalPrefixAndSoftmax

/-- Finite causal prefix slice `Fin (t + 1) → Fin d → ℝ` extracting `Z 0, ..., Z t`. -/
def prefixSlice {d : ℕ} (Z : ℕ → Fin d → ℝ) (t : ℕ) : Fin (t + 1) → Fin d → ℝ :=
  fun s => Z s.val

/-- Incremental causal prefix second-moment matrix `S(Z, t) = ∑_{s ≤ t} z_s z_sᵀ`. -/
def prefixCovState {d : ℕ} (Z : ℕ → Fin d → ℝ) (t : ℕ) : Matrix (Fin d) (Fin d) ℝ :=
  fun a b => ∑ s ∈ Finset.range (t + 1), Z s a * Z s b

/-- Pairwise prefix nematic force `r_pair(Z, t) = (1 / (t + 1)) ∑_{s ≤ t} ⟨z_t, z_s⟩ z_s`. -/
noncomputable def prefixNematicPair {d : ℕ} (Z : ℕ → Fin d → ℝ) (t : ℕ) : Fin d → ℝ :=
  ((1 / ((t + 1 : ℕ) : ℝ)) : ℝ) •
    ∑ s ∈ Finset.range (t + 1), (dot (Z t) (Z s)) • Z s

/-- State-based prefix nematic force `r_state(Z, t) = (1 / (t + 1)) (S(Z, t) z_t)`. -/
noncomputable def prefixNematicState {d : ℕ} (Z : ℕ → Fin d → ℝ) (t : ℕ) : Fin d → ℝ :=
  ((1 / ((t + 1 : ℕ) : ℝ)) : ℝ) • (prefixCovState Z t *ᵥ Z t)

/-- **Theorem 4a — Exact Causal Prefix Nematic State Equivalence, `O(d²)` Recurrence & Non-Anticipative Causality.**
    For any sequence `Z : ℕ → Fin d → ℝ`, external drive `g_t : Fin d → ℝ`, `γ : ℝ`, and step `t : ℕ`:
    1. Exact algebraic equivalence:
       `prefixNematicPair Z t = prefixNematicState Z t` and
       `prefixNematicState Z t = nematicCov (prefixSlice Z t) *ᵥ Z t`;
    2. Exact incremental covariance recurrence & symmetry:
       `prefixCovState Z 0 = outerVec (Z 0)`,
       `prefixCovState Z (t + 1) = prefixCovState Z t + outerVec (Z (t + 1))`, and
       `(prefixCovState Z t)ᵀ = prefixCovState Z t`;
    3. Exact non-anticipative causality (depends only on `s ≤ t`, including `Z t` itself): for ANY
       `Z' : ℕ → Fin d → ℝ` agreeing with `Z` on `{s | s ≤ t}` (and in particular
       `Function.update Z τ w` for ANY future index `t < τ` and ANY `w`),
       `prefixCovState Z' t = prefixCovState Z t`, `prefixNematicState Z' t = prefixNematicState Z t`,
       and `prefixNematicPair Z' t = prefixNematicPair Z t`;
    4. Exact Module 15 tangential-field weld:
       `tangProj (Z t) (g_t - γ • prefixNematicState Z t) = nematicInsertField g_t (nematicCov (prefixSlice Z t)) (meanVec (prefixSlice Z t)) γ 0 (Z t)`. -/
theorem causal_prefix_nematic_state_equivalence {d : ℕ}
    (Z : ℕ → Fin d → ℝ) (g_t : Fin d → ℝ) (γ : ℝ) (t : ℕ) :
    prefixNematicPair Z t = prefixNematicState Z t ∧
    prefixNematicState Z t = nematicCov (prefixSlice Z t) *ᵥ Z t ∧
    prefixCovState Z 0 = outerVec (Z 0) ∧
    prefixCovState Z (t + 1) = prefixCovState Z t + outerVec (Z (t + 1)) ∧
    (prefixCovState Z t)ᵀ = prefixCovState Z t ∧
    (∀ Z' : ℕ → Fin d → ℝ, (∀ s : ℕ, s ≤ t → Z' s = Z s) →
      prefixCovState Z' t = prefixCovState Z t ∧
      prefixNematicState Z' t = prefixNematicState Z t ∧
      prefixNematicPair Z' t = prefixNematicPair Z t) ∧
    (∀ (τ : ℕ) (w : Fin d → ℝ), t < τ →
      prefixCovState (Function.update Z τ w) t = prefixCovState Z t ∧
      prefixNematicState (Function.update Z τ w) t = prefixNematicState Z t ∧
      prefixNematicPair (Function.update Z τ w) t = prefixNematicPair Z t) ∧
    tangProj (Z t) (g_t - γ • prefixNematicState Z t) =
      nematicInsertField g_t (nematicCov (prefixSlice Z t))
        (meanVec (prefixSlice Z t)) γ 0 (Z t) := by
  have heq : prefixNematicPair Z t = prefixNematicState Z t := by
    funext a
    unfold prefixNematicPair prefixNematicState prefixCovState
    simp only [Pi.smul_apply, smul_eq_mul, Finset.sum_apply, Matrix.mulVec, dotProduct]
    congr 1
    unfold dot
    calc
      ∑ s ∈ Finset.range (t + 1), (∑ b : Fin d, Z t b * Z s b) * Z s a
          = ∑ s ∈ Finset.range (t + 1), ∑ b : Fin d, Z s a * Z s b * Z t b := by
            refine Finset.sum_congr rfl fun s _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun b _ => by ring
      _ = ∑ b : Fin d, ∑ s ∈ Finset.range (t + 1), Z s a * Z s b * Z t b := Finset.sum_comm
      _ = ∑ b : Fin d, (∑ s ∈ Finset.range (t + 1), Z s a * Z s b) * Z t b := by
            refine Finset.sum_congr rfl fun b _ => (Finset.sum_mul _ _ _).symm
  have hcov_slice : ((1 / ((t + 1 : ℕ) : ℝ)) : ℝ) • prefixCovState Z t =
      nematicCov (prefixSlice Z t) := by
    ext a b
    unfold prefixCovState nematicCov prefixSlice
    simp only [Matrix.smul_apply, smul_eq_mul]
    rw [Fin.sum_univ_eq_sum_range (fun s => Z s a * Z s b)]
    ring
  have hstate_cov : prefixNematicState Z t = nematicCov (prefixSlice Z t) *ᵥ Z t := by
    unfold prefixNematicState
    rw [← hcov_slice, Matrix.smul_mulVec]
  have hbase : prefixCovState Z 0 = outerVec (Z 0) := by
    ext a b; simp [prefixCovState, outerVec]
  have hrec : prefixCovState Z (t + 1) = prefixCovState Z t + outerVec (Z (t + 1)) := by
    ext a b
    simp [prefixCovState, outerVec, Finset.sum_range_succ]
  have hsymm : (prefixCovState Z t)ᵀ = prefixCovState Z t := by
    ext a b
    unfold prefixCovState
    simp only [Matrix.transpose_apply]
    refine Finset.sum_congr rfl fun s _ => mul_comm _ _
  have hcausal : ∀ Z' : ℕ → Fin d → ℝ, (∀ s : ℕ, s ≤ t → Z' s = Z s) →
      prefixCovState Z' t = prefixCovState Z t ∧
      prefixNematicState Z' t = prefixNematicState Z t ∧
      prefixNematicPair Z' t = prefixNematicPair Z t := by
    intro Z' hagree
    have hS : prefixCovState Z' t = prefixCovState Z t := by
      ext a b
      unfold prefixCovState
      refine Finset.sum_congr rfl fun s hs => ?_
      have hle : s ≤ t := Nat.lt_succ_iff.mp (Finset.mem_range.mp hs)
      rw [hagree s hle]
    have hst : prefixNematicState Z' t = prefixNematicState Z t := by
      unfold prefixNematicState
      rw [hS, hagree t le_rfl]
    have hpr : prefixNematicPair Z' t = prefixNematicPair Z t := by
      unfold prefixNematicPair
      rw [hagree t le_rfl]
      congr 1
      refine Finset.sum_congr rfl fun s hs => ?_
      have hle : s ≤ t := Nat.lt_succ_iff.mp (Finset.mem_range.mp hs)
      rw [hagree s hle]
    exact ⟨hS, hst, hpr⟩
  have hupdate : ∀ (τ : ℕ) (w : Fin d → ℝ), t < τ →
      prefixCovState (Function.update Z τ w) t = prefixCovState Z t ∧
      prefixNematicState (Function.update Z τ w) t = prefixNematicState Z t ∧
      prefixNematicPair (Function.update Z τ w) t = prefixNematicPair Z t := by
    intro τ w hlt
    exact hcausal (Function.update Z τ w) fun s hs =>
      Function.update_of_ne (by omega : s ≠ τ) w Z
  have hinsert : tangProj (Z t) (g_t - γ • prefixNematicState Z t) =
      nematicInsertField g_t (nematicCov (prefixSlice Z t))
        (meanVec (prefixSlice Z t)) γ 0 (Z t) := by
    rw [hstate_cov]
    funext k
    unfold tangProj nematicInsertField nematicInsertDrive
    simp only [zero_smul, sub_zero, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    rfl
  exact ⟨heq, hstate_cov, hbase, hrec, hsymm, hcausal, hupdate, hinsert⟩

/-- Quaternion causal prefix nematic mean field `(1 / (t + 1)) ∑_{s ≤ t} ⟪q t, q s⟫ q s` on `ℍ`. -/
noncomputable def quatPrefixNematic (q : ℕ → ℍ) (t : ℕ) : ℍ :=
  ((1 / ((t + 1 : ℕ) : ℝ)) : ℝ) •
    ∑ s ∈ Finset.range (t + 1), inner ℝ (q t) (q s) • q s

/-- Ambient quaternion drive `-g_t + γ • quatPrefixNematic q t` (matching `∇E` sign of `loheRHS`). -/
noncomputable def quatPrefixDrive (g_t : ℍ) (q : ℕ → ℍ) (γ : ℝ) (t : ℕ) : ℍ :=
  -g_t + γ • quatPrefixNematic q t

/-- **Theorem 4b — Lohe-Operator Spine Weld of Causal Prefix Nematic Flow on `S³ ⊂ ℍ` (`root := .rooted`).**
    On `S³ ⊂ ℍ`, for any `q : ℕ → ℍ`, `t : ℕ`, external attraction `g_t : ℍ`, `γ : ℝ`, with `‖q t‖ = 1`:
    1. `quatToR4 (quatPrefixNematic q t) = prefixNematicState Z t = prefixNematicPair Z t`;
    2. Exact `loheRHS` operator weld:
       `quatToR4 (loheRHS (q t) (quatPrefixDrive g_t q γ t)) = tangProj (Z t) (quatToR4 g_t - γ • prefixNematicState Z t)`;
    3. Exact Module 15 `nematicInsertField` weld:
       `quatToR4 (loheRHS (q t) (quatPrefixDrive g_t q γ t)) = nematicInsertField (quatToR4 g_t) (nematicCov (prefixSlice Z t)) (meanVec (prefixSlice Z t)) γ 0 (Z t)`;
    4. Exact tangency `⟪loheRHS (q t) (quatPrefixDrive g_t q γ t), q t⟫ = 0`;
    5. Exact non-anticipative causality under any future-only perturbation `q'` agreeing with `q` on `s ≤ t`
       (and in particular `Function.update q τ w` for any `t < τ`).
    *(Honest scope: the spine content is the generic operator identity `loheRHS_eq_loheVelocity`,
    valid for any ambient drive; `quatPrefixDrive` is NOT identified with a nonnegative spine
    `Coupling` drive — see HARD BOUNDARY (vi).)* -/
theorem causal_prefix_nematic_loheRHS_spine_weld
    (g_t : ℍ) (q : ℕ → ℍ) (γ : ℝ) (t : ℕ) (hqt : ‖q t‖ = 1) :
    let Z : ℕ → Fin 4 → ℝ := fun s => quatToR4 (q s)
    let L := Foundation.Rung0.loheRHS (q t) (quatPrefixDrive g_t q γ t)
    quatToR4 (quatPrefixNematic q t) = prefixNematicState Z t ∧
    quatToR4 (quatPrefixNematic q t) = prefixNematicPair Z t ∧
    quatToR4 L = tangProj (Z t) (quatToR4 g_t - γ • prefixNematicState Z t) ∧
    quatToR4 L = nematicInsertField (quatToR4 g_t) (nematicCov (prefixSlice Z t))
      (meanVec (prefixSlice Z t)) γ 0 (Z t) ∧
    inner ℝ L (q t) = 0 ∧
    (∀ q' : ℕ → ℍ, (∀ s : ℕ, s ≤ t → q' s = q s) →
      Foundation.Rung0.loheRHS (q' t) (quatPrefixDrive g_t q' γ t) = L) ∧
    (∀ (τ : ℕ) (w : ℍ), t < τ →
      Foundation.Rung0.loheRHS ((Function.update q τ w) t)
        (quatPrefixDrive g_t (Function.update q τ w) γ t) = L) := by
  intro Z L
  have hqt_inner : inner ℝ (q t) (q t) = 1 := by
    rw [real_inner_self_eq_norm_sq, hqt]; norm_num
  have hqt_dot : dot (Z t) (Z t) = 1 := by
    dsimp only [Z]
    rw [← inner_quat_eq_dot_quatToR4, hqt_inner]
  have hpair : quatToR4 (quatPrefixNematic q t) = prefixNematicPair Z t := by
    unfold quatPrefixNematic prefixNematicPair
    rw [quatToR4_smul, quatToR4_sum]
    congr 1
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [quatToR4_smul, inner_quat_eq_dot_quatToR4]
  have heq_ps := causal_prefix_nematic_state_equivalence Z (quatToR4 g_t) γ t
  have hstate : quatToR4 (quatPrefixNematic q t) = prefixNematicState Z t :=
    hpair.trans heq_ps.1
  have hdrive : quatToR4 (quatPrefixDrive g_t q γ t) =
      -(quatToR4 g_t - γ • prefixNematicState Z t) := by
    unfold quatPrefixDrive
    rw [quatToR4_add, quatToR4_neg, quatToR4_smul, hstate]
    funext k; simp only [Pi.add_apply, Pi.neg_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hL_tang : quatToR4 L = tangProj (Z t) (quatToR4 g_t - γ • prefixNematicState Z t) := by
    dsimp only [L]
    rw [Foundation.Rung0.loheRHS_eq_loheVelocity hqt_inner]
    unfold Foundation.Rung0.loheVelocity Foundation.Rung0.tangentProj tangProj
    rw [quatToR4_neg, quatToR4_sub, quatToR4_smul, inner_quat_eq_dot_quatToR4, hdrive]
    funext k
    simp only [Pi.neg_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    have hnd : dot (-(quatToR4 g_t - γ • prefixNematicState Z t)) (Z t) =
        -dot (quatToR4 g_t - γ • prefixNematicState Z t) (Z t) := by
      change dotProduct _ _ = -dotProduct _ _
      exact neg_dotProduct _ _
    rw [hnd]; ring
  have hL_ins : quatToR4 L = nematicInsertField (quatToR4 g_t) (nematicCov (prefixSlice Z t))
      (meanVec (prefixSlice Z t)) γ 0 (Z t) :=
    hL_tang.trans heq_ps.2.2.2.2.2.2.2
  have htan : inner ℝ L (q t) = 0 := by
    rw [inner_quat_eq_dot_quatToR4, hL_tang]
    exact ZeroNNFrontier.tangProj_orthogonal (Z t) _ hqt_dot
  have hcausal : ∀ q' : ℕ → ℍ, (∀ s : ℕ, s ≤ t → q' s = q s) →
      Foundation.Rung0.loheRHS (q' t) (quatPrefixDrive g_t q' γ t) = L := by
    intro q' hagree
    have hqt' : q' t = q t := hagree t le_rfl
    have hpn' : quatPrefixNematic q' t = quatPrefixNematic q t := by
      unfold quatPrefixNematic
      rw [hqt']
      congr 1
      refine Finset.sum_congr rfl fun s hs => ?_
      have hle : s ≤ t := Nat.lt_succ_iff.mp (Finset.mem_range.mp hs)
      rw [hagree s hle]
    dsimp only [L]
    unfold quatPrefixDrive
    rw [hqt', hpn']
  have hupdate : ∀ (τ : ℕ) (w : ℍ), t < τ →
      Foundation.Rung0.loheRHS ((Function.update q τ w) t)
        (quatPrefixDrive g_t (Function.update q τ w) γ t) = L := by
    intro τ w hlt
    exact hcausal (Function.update q τ w) fun s hs =>
      Function.update_of_ne (by omega : s ≠ τ) w q
  exact ⟨hstate, hpair, hL_tang, hL_ins, htan, hcausal, hupdate⟩

/-- Single rank-1 symmetric Sherman–Morrison precision update:
    `P' = P - (1 / (1 + ⟨z, P z⟩)) • outerVec (P *ᵥ z)`. -/
noncomputable def shermanMorrisonStep {d : ℕ}
    (P : Matrix (Fin d) (Fin d) ℝ) (z : Fin d → ℝ) : Matrix (Fin d) (Fin d) ℝ :=
  P - (1 / (1 + dot z (P *ᵥ z))) • outerVec (P *ᵥ z)

/-- Regularized causal prefix covariance state `A(Z, ε, t) = ε I + ∑_{s ≤ t} z_s z_sᵀ`. -/
noncomputable def causalBurgRegCov {d : ℕ} (Z : ℕ → Fin d → ℝ) (ε : ℝ) (t : ℕ) :
    Matrix (Fin d) (Fin d) ℝ :=
  ε • (1 : Matrix (Fin d) (Fin d) ℝ) + prefixCovState Z t

/-- Recursive `O(d²)` Sherman–Morrison causal Burg precision state:
    `P(Z, ε, 0) = shermanMorrisonStep ((1 / ε) • I) (Z 0)`,
    `P(Z, ε, t + 1) = shermanMorrisonStep (P(Z, ε, t)) (Z (t + 1))`. -/
noncomputable def causalBurgPrecision {d : ℕ} (Z : ℕ → Fin d → ℝ) (ε : ℝ) :
    ℕ → Matrix (Fin d) (Fin d) ℝ
  | 0 => shermanMorrisonStep ((1 / ε) • (1 : Matrix (Fin d) (Fin d) ℝ)) (Z 0)
  | t + 1 => shermanMorrisonStep (causalBurgPrecision Z ε t) (Z (t + 1))

lemma mul_outerVec_apply {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) (u : Fin d → ℝ) (i j : Fin d) :
    (M * outerVec u) i j = (M *ᵥ u) i * u j := by
  simp only [Matrix.mul_apply, outerVec, Matrix.mulVec, dotProduct]
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun k _ => by ring

lemma outerVec_mul_symm_apply {d : ℕ} {P : Matrix (Fin d) (Fin d) ℝ} (hP : Pᵀ = P)
    (z : Fin d → ℝ) (i j : Fin d) :
    (outerVec z * P) i j = z i * (P *ᵥ z) j := by
  simp only [Matrix.mul_apply, outerVec, Matrix.mulVec, dotProduct]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hPk : P k j = P j k := by
    have := congrFun (congrFun hP j) k
    simpa [Matrix.transpose_apply] using this
  rw [hPk]; ring

lemma outerVec_mul_outerVec_apply {d : ℕ} (z u : Fin d → ℝ) (i j : Fin d) :
    (outerVec z * outerVec u) i j = dot z u * (z i * u j) := by
  simp only [Matrix.mul_apply, outerVec, dot]
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun k _ => by ring

lemma shermanMorrisonStep_inv_of_symm {d : ℕ}
    {A P : Matrix (Fin d) (Fin d) ℝ} (hA : Aᵀ = A) (hP : Pᵀ = P) (hAP : A * P = 1)
    (z : Fin d → ℝ) (hden : 1 + dot z (P *ᵥ z) ≠ 0) :
    let P' := shermanMorrisonStep P z
    (P')ᵀ = P' ∧
    (A + outerVec z) * P' = 1 ∧
    P' * (A + outerVec z) = 1 ∧
    P' *ᵥ z = (1 / (1 + dot z (P *ᵥ z))) • (P *ᵥ z) := by
  intro P'
  set u : Fin d → ℝ := P *ᵥ z
  set denom : ℝ := 1 + dot z u
  have hP'_symm : (P')ᵀ = P' := by
    dsimp only [P']; unfold shermanMorrisonStep
    rw [Matrix.transpose_sub, Matrix.transpose_smul, hP, outerVec_transpose]
  have hAu : A *ᵥ u = z := by
    dsimp only [u]
    rw [Matrix.mulVec_mulVec, hAP, Matrix.one_mulVec]
  have hright : (A + outerVec z) * P' = 1 := by
    ext i j
    dsimp only [P']; unfold shermanMorrisonStep
    rw [Matrix.mul_sub, Matrix.add_mul, Matrix.add_mul, Matrix.mul_smul, Matrix.mul_smul]
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    rw [hAP, outerVec_mul_symm_apply hP z i j, mul_outerVec_apply A u i j, hAu,
      outerVec_mul_outerVec_apply z u i j]
    change (1 : Matrix (Fin d) (Fin d) ℝ) i j + z i * u j -
      ((1 / denom) * (z i * u j) + (1 / denom) * (dot z u * (z i * u j))) =
      (1 : Matrix (Fin d) (Fin d) ℝ) i j
    have hcancel : z i * u j - ((1 / denom) * (z i * u j) + (1 / denom) * (dot z u * (z i * u j))) = 0 := by
      have hfac : z i * u j - ((1 / denom) * (z i * u j) + (1 / denom) * (dot z u * (z i * u j))) =
          (1 - (1 + dot z u) / denom) * (z i * u j) := by ring
      rw [hfac]
      change (1 - denom / denom) * (z i * u j) = 0
      rw [div_self hden, sub_self, zero_mul]
    linarith
  have hleft : P' * (A + outerVec z) = 1 := by
    have hA'_symm : (A + outerVec z)ᵀ = A + outerVec z := by
      rw [Matrix.transpose_add, hA, outerVec_transpose]
    have htr := congrArg Matrix.transpose hright
    rw [Matrix.transpose_mul, Matrix.transpose_one, hP'_symm, hA'_symm] at htr
    exact htr
  have hact : P' *ᵥ z = (1 / denom) • u := by
    funext i
    dsimp only [P']; unfold shermanMorrisonStep
    rw [Matrix.sub_mulVec, Matrix.smul_mulVec]
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    have hou : (outerVec u *ᵥ z) i = dot z u * u i := by
      simp only [Matrix.mulVec, dotProduct, outerVec, dot]
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun k _ => by ring
    change u i - (1 / denom) * (outerVec u *ᵥ z) i = (1 / denom) * u i
    rw [hou]
    have hden_eq : denom = 1 + dot z u := rfl
    field_simp [hden]
    linarith [hden_eq]
  exact ⟨hP'_symm, hright, hleft, hact⟩

/-- **Theorem 4c — Exact Rank-1 Sherman–Morrison Causal Burg Precision Update & Non-Anticipative Causality.**
    1. **General symmetric rank-1 Sherman–Morrison identity:** for any symmetric matrices `A, P`
       with `A * P = 1` and any `z : Fin d → ℝ` with `1 + dot z (P *ᵥ z) ≠ 0`,
       `P' := shermanMorrisonStep P z = P - (1 / (1 + ⟨z, P z⟩)) • outerVec (P *ᵥ z)` is symmetric,
       satisfies `(A + outerVec z) * P' = 1` and `P' * (A + outerVec z) = 1`, and rescales along `z`
       as `P' *ᵥ z = (1 / (1 + ⟨z, P z⟩)) • (P *ᵥ z)`;
    2. **Global online causal regularized precision law (`0 < ε`, ALL `t : ℕ`):** for any sequence
       `Z : ℕ → Fin d → ℝ`, any ridge `0 < ε`, and every step `t : ℕ`:
       - Exact symmetry of `causalBurgRegCov Z ε t` and `causalBurgPrecision Z ε t`;
       - Strict positive definiteness `∀ v, ε * normSq v ≤ dot v (causalBurgRegCov Z ε t *ᵥ v)`;
       - Unconditional PSD precision & nonsingularity:
         `∀ v, 0 ≤ dot v (causalBurgPrecision Z ε t *ᵥ v)` and
         `∀ v, 0 < 1 + dot v (causalBurgPrecision Z ε t *ᵥ v)`;
       - Exact two-sided matrix inverse at EVERY step `t`:
         `causalBurgRegCov Z ε t * causalBurgPrecision Z ε t = 1` and
         `causalBurgPrecision Z ε t * causalBurgRegCov Z ε t = 1`;
       - Exact normalized empirical regularized inverse:
         `(nematicCov (prefixSlice Z t) + (ε / (t + 1)) • 1) * ((t + 1) • causalBurgPrecision Z ε t) = 1`
         and `((t + 1) • causalBurgPrecision Z ε t) * (nematicCov (prefixSlice Z t) + (ε / (t + 1)) • 1) = 1`;
       - Exact non-anticipative causality under any future-only perturbation (`∀ s ≤ t, Z' s = Z s`, and in
         particular `Function.update Z τ w` for any `t < τ`) for `causalBurgRegCov`,
         `causalBurgPrecision`, and the online whitening vector
         `causalBurgPrecision Z ε t *ᵥ Z t`. -/
theorem sherman_morrison_causal_burg_precision_update {d : ℕ} :
    (∀ (A P : Matrix (Fin d) (Fin d) ℝ), Aᵀ = A → Pᵀ = P → A * P = 1 →
      ∀ (z : Fin d → ℝ), 1 + dot z (P *ᵥ z) ≠ 0 →
      let P' := shermanMorrisonStep P z
      (P')ᵀ = P' ∧
      (A + outerVec z) * P' = 1 ∧
      P' * (A + outerVec z) = 1 ∧
      P' *ᵥ z = (1 / (1 + dot z (P *ᵥ z))) • (P *ᵥ z)) ∧
    (∀ (Z : ℕ → Fin d → ℝ) {ε : ℝ}, 0 < ε → ∀ (t : ℕ),
      (causalBurgRegCov Z ε t)ᵀ = causalBurgRegCov Z ε t ∧
      (causalBurgPrecision Z ε t)ᵀ = causalBurgPrecision Z ε t ∧
      (∀ v : Fin d → ℝ, ε * normSq v ≤ dot v (causalBurgRegCov Z ε t *ᵥ v)) ∧
      (∀ v : Fin d → ℝ, 0 ≤ dot v (causalBurgPrecision Z ε t *ᵥ v)) ∧
      (∀ v : Fin d → ℝ, 0 < 1 + dot v (causalBurgPrecision Z ε t *ᵥ v)) ∧
      causalBurgRegCov Z ε t * causalBurgPrecision Z ε t = 1 ∧
      causalBurgPrecision Z ε t * causalBurgRegCov Z ε t = 1 ∧
      (nematicCov (prefixSlice Z t) + (ε / ((t + 1 : ℕ) : ℝ)) • (1 : Matrix (Fin d) (Fin d) ℝ)) *
        (((t + 1 : ℕ) : ℝ) • causalBurgPrecision Z ε t) = 1 ∧
      (((t + 1 : ℕ) : ℝ) • causalBurgPrecision Z ε t) *
        (nematicCov (prefixSlice Z t) + (ε / ((t + 1 : ℕ) : ℝ)) • (1 : Matrix (Fin d) (Fin d) ℝ)) = 1 ∧
      (∀ Z' : ℕ → Fin d → ℝ, (∀ s : ℕ, s ≤ t → Z' s = Z s) →
        causalBurgRegCov Z' ε t = causalBurgRegCov Z ε t ∧
        causalBurgPrecision Z' ε t = causalBurgPrecision Z ε t ∧
        causalBurgPrecision Z' ε t *ᵥ Z' t = causalBurgPrecision Z ε t *ᵥ Z t) ∧
      (∀ (τ : ℕ) (w : Fin d → ℝ), t < τ →
        causalBurgRegCov (Function.update Z τ w) ε t = causalBurgRegCov Z ε t ∧
        causalBurgPrecision (Function.update Z τ w) ε t = causalBurgPrecision Z ε t ∧
        causalBurgPrecision (Function.update Z τ w) ε t *ᵥ (Function.update Z τ w) t =
          causalBurgPrecision Z ε t *ᵥ Z t)) := by
  refine ⟨fun A P hA hP hAP z hden => shermanMorrisonStep_inv_of_symm hA hP hAP z hden, ?_⟩
  intro Z ε hε
  have hreg_symm : ∀ t : ℕ, (causalBurgRegCov Z ε t)ᵀ = causalBurgRegCov Z ε t := by
    intro t
    unfold causalBurgRegCov
    rw [Matrix.transpose_add, Matrix.transpose_smul, Matrix.transpose_one,
      (causal_prefix_nematic_state_equivalence Z 0 0 t).2.2.2.2.1]
  have hreg_pd : ∀ (t : ℕ) (v : Fin d → ℝ),
      ε * normSq v ≤ dot v (causalBurgRegCov Z ε t *ᵥ v) := by
    intro t v
    unfold causalBurgRegCov
    rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, dot_add_right, dot_smul_right]
    have hcov_nn : 0 ≤ dot v (prefixCovState Z t *ᵥ v) := by
      have hquad : dot v (prefixCovState Z t *ᵥ v) =
          ∑ s ∈ Finset.range (t + 1), (dot v (Z s)) ^ 2 := by
        simp only [dot, prefixCovState, Matrix.mulVec, dotProduct]
        calc
          ∑ a : Fin d, v a * ∑ b : Fin d, (∑ s ∈ Finset.range (t + 1), Z s a * Z s b) * v b
              = ∑ a : Fin d, ∑ b : Fin d, ∑ s ∈ Finset.range (t + 1),
                  (v a * Z s a) * (v b * Z s b) := by
                refine Finset.sum_congr rfl fun a _ => ?_
                rw [Finset.mul_sum]
                refine Finset.sum_congr rfl fun b _ => ?_
                rw [Finset.sum_mul, Finset.mul_sum]
                refine Finset.sum_congr rfl fun s _ => by ring
          _ = ∑ s ∈ Finset.range (t + 1), ∑ a : Fin d, ∑ b : Fin d,
                  (v a * Z s a) * (v b * Z s b) := by
                calc
                  ∑ a : Fin d, ∑ b : Fin d, ∑ s ∈ Finset.range (t + 1),
                      (v a * Z s a) * (v b * Z s b)
                      = ∑ a : Fin d, ∑ s ∈ Finset.range (t + 1), ∑ b : Fin d,
                          (v a * Z s a) * (v b * Z s b) :=
                        Finset.sum_congr rfl fun a _ => Finset.sum_comm
                  _ = ∑ s ∈ Finset.range (t + 1), ∑ a : Fin d, ∑ b : Fin d,
                          (v a * Z s a) * (v b * Z s b) := Finset.sum_comm
          _ = ∑ s ∈ Finset.range (t + 1), (∑ a : Fin d, v a * Z s a) ^ 2 := by
                refine Finset.sum_congr rfl fun s _ => ?_
                rw [sq, Finset.sum_mul]
                refine Finset.sum_congr rfl fun a _ => (Finset.mul_sum _ _ _).symm
      rw [hquad]
      exact Finset.sum_nonneg fun s _ => sq_nonneg _
    change ε * normSq v ≤ ε * normSq v + dot v (prefixCovState Z t *ᵥ v)
    linarith
  have hpsd_of_inv : ∀ (t : ℕ) (P : Matrix (Fin d) (Fin d) ℝ),
      Pᵀ = P → causalBurgRegCov Z ε t * P = 1 →
      ∀ v : Fin d → ℝ, 0 ≤ dot v (P *ᵥ v) := by
    intro t P _ hAP v
    set y : Fin d → ℝ := P *ᵥ v
    have hAy : causalBurgRegCov Z ε t *ᵥ y = v := by
      dsimp only [y]; rw [Matrix.mulVec_mulVec, hAP, Matrix.one_mulVec]
    have hdot_eq : dot v (P *ᵥ v) = dot y (causalBurgRegCov Z ε t *ᵥ y) := by
      change dot v y = dot y (causalBurgRegCov Z ε t *ᵥ y)
      rw [hAy, dot_comm]
    rw [hdot_eq]
    have hnn : 0 ≤ ε * normSq y := mul_nonneg hε.le (normSq_nonneg y)
    linarith [hreg_pd t y]
  have hind : ∀ t : ℕ,
      (causalBurgPrecision Z ε t)ᵀ = causalBurgPrecision Z ε t ∧
      causalBurgRegCov Z ε t * causalBurgPrecision Z ε t = 1 ∧
      causalBurgPrecision Z ε t * causalBurgRegCov Z ε t = 1 ∧
      (∀ v : Fin d → ℝ, 0 ≤ dot v (causalBurgPrecision Z ε t *ᵥ v)) := by
    intro t
    induction t with
    | zero =>
      have hA0 : causalBurgRegCov Z ε 0 = ε • (1 : Matrix (Fin d) (Fin d) ℝ) + outerVec (Z 0) := by
        unfold causalBurgRegCov
        rw [(causal_prefix_nematic_state_equivalence Z 0 0 0).2.2.1]
      have hAinit_symm : (ε • (1 : Matrix (Fin d) (Fin d) ℝ))ᵀ = ε • 1 := by
        rw [Matrix.transpose_smul, Matrix.transpose_one]
      have hPinit_symm : ((1 / ε) • (1 : Matrix (Fin d) (Fin d) ℝ))ᵀ = (1 / ε) • 1 := by
        rw [Matrix.transpose_smul, Matrix.transpose_one]
      have hAPinit : (ε • (1 : Matrix (Fin d) (Fin d) ℝ)) * ((1 / ε) • (1 : Matrix (Fin d) (Fin d) ℝ)) = 1 := by
        rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul, smul_smul, mul_one_div_cancel hε.ne', one_smul]
      have hden0 : 1 + dot (Z 0) (((1 / ε) • (1 : Matrix (Fin d) (Fin d) ℝ)) *ᵥ Z 0) ≠ 0 := by
        rw [Matrix.smul_mulVec, Matrix.one_mulVec, dot_smul_right]
        have hnn : 0 ≤ (1 / ε) * normSq (Z 0) := mul_nonneg (by positivity) (normSq_nonneg _)
        change 1 + (1 / ε) * normSq (Z 0) ≠ 0
        linarith
      have hstep := shermanMorrisonStep_inv_of_symm hAinit_symm hPinit_symm hAPinit (Z 0) hden0
      have hP0_symm : (causalBurgPrecision Z ε 0)ᵀ = causalBurgPrecision Z ε 0 := hstep.1
      have hP0_right : causalBurgRegCov Z ε 0 * causalBurgPrecision Z ε 0 = 1 := by
        rw [hA0]; exact hstep.2.1
      have hP0_left : causalBurgPrecision Z ε 0 * causalBurgRegCov Z ε 0 = 1 := by
        rw [hA0]; exact hstep.2.2.1
      exact ⟨hP0_symm, hP0_right, hP0_left, hpsd_of_inv 0 _ hP0_symm hP0_right⟩
    | succ t ih =>
      obtain ⟨hPt_symm, hPt_right, _, hPt_psd⟩ := ih
      have hAt1 : causalBurgRegCov Z ε (t + 1) = causalBurgRegCov Z ε t + outerVec (Z (t + 1)) := by
        unfold causalBurgRegCov
        rw [(causal_prefix_nematic_state_equivalence Z 0 0 t).2.2.2.1, add_assoc]
      have hden : 1 + dot (Z (t + 1)) (causalBurgPrecision Z ε t *ᵥ Z (t + 1)) ≠ 0 := by
        have hnn := hPt_psd (Z (t + 1))
        linarith
      have hstep := shermanMorrisonStep_inv_of_symm (hreg_symm t) hPt_symm hPt_right (Z (t + 1)) hden
      have hPs_symm : (causalBurgPrecision Z ε (t + 1))ᵀ = causalBurgPrecision Z ε (t + 1) := hstep.1
      have hPs_right : causalBurgRegCov Z ε (t + 1) * causalBurgPrecision Z ε (t + 1) = 1 := by
        rw [hAt1]; exact hstep.2.1
      have hPs_left : causalBurgPrecision Z ε (t + 1) * causalBurgRegCov Z ε (t + 1) = 1 := by
        rw [hAt1]; exact hstep.2.2.1
      exact ⟨hPs_symm, hPs_right, hPs_left, hpsd_of_inv (t + 1) _ hPs_symm hPs_right⟩
  have hprec_causal : ∀ (t : ℕ) (Z' : ℕ → Fin d → ℝ), (∀ s : ℕ, s ≤ t → Z' s = Z s) →
      causalBurgPrecision Z' ε t = causalBurgPrecision Z ε t := by
    intro t
    induction t with
    | zero =>
      intro Z' hagree
      simp only [causalBurgPrecision, hagree 0 le_rfl]
    | succ t ih =>
      intro Z' hagree
      simp only [causalBurgPrecision, hagree (t + 1) le_rfl]
      rw [ih Z' (fun s hs => hagree s (by omega))]
  intro t
  obtain ⟨hPt_symm, hPt_right, hPt_left, hPt_psd⟩ := hind t
  have htp1_pos : (0 : ℝ) < ((t + 1 : ℕ) : ℝ) := by positivity
  have htp1_ne : ((t + 1 : ℕ) : ℝ) ≠ 0 := htp1_pos.ne'
  have hnorm_cov :
      nematicCov (prefixSlice Z t) + (ε / ((t + 1 : ℕ) : ℝ)) • (1 : Matrix (Fin d) (Fin d) ℝ) =
        ((1 / ((t + 1 : ℕ) : ℝ)) : ℝ) • causalBurgRegCov Z ε t := by
    ext a b
    unfold nematicCov prefixSlice causalBurgRegCov prefixCovState
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    rw [Fin.sum_univ_eq_sum_range (fun s => Z s a * Z s b)]
    ring
  have hnorm_right :
      (nematicCov (prefixSlice Z t) + (ε / ((t + 1 : ℕ) : ℝ)) • (1 : Matrix (Fin d) (Fin d) ℝ)) *
        (((t + 1 : ℕ) : ℝ) • causalBurgPrecision Z ε t) = 1 := by
    rw [hnorm_cov, Matrix.smul_mul, Matrix.mul_smul, smul_smul, one_div_mul_cancel htp1_ne,
      one_smul, hPt_right]
  have hnorm_left :
      (((t + 1 : ℕ) : ℝ) • causalBurgPrecision Z ε t) *
        (nematicCov (prefixSlice Z t) + (ε / ((t + 1 : ℕ) : ℝ)) • (1 : Matrix (Fin d) (Fin d) ℝ)) = 1 := by
    rw [hnorm_cov, Matrix.smul_mul, Matrix.mul_smul, smul_smul, mul_one_div_cancel htp1_ne,
      one_smul, hPt_left]
  have hcausal_all : ∀ Z' : ℕ → Fin d → ℝ, (∀ s : ℕ, s ≤ t → Z' s = Z s) →
      causalBurgRegCov Z' ε t = causalBurgRegCov Z ε t ∧
      causalBurgPrecision Z' ε t = causalBurgPrecision Z ε t ∧
      causalBurgPrecision Z' ε t *ᵥ Z' t = causalBurgPrecision Z ε t *ᵥ Z t := by
    intro Z' hagree
    have hreg' : causalBurgRegCov Z' ε t = causalBurgRegCov Z ε t := by
      unfold causalBurgRegCov
      rw [((causal_prefix_nematic_state_equivalence Z 0 0 t).2.2.2.2.2.1 Z' hagree).1]
    have hprec' : causalBurgPrecision Z' ε t = causalBurgPrecision Z ε t :=
      hprec_causal t Z' hagree
    exact ⟨hreg', hprec', by rw [hprec', hagree t le_rfl]⟩
  have hupdate_all : ∀ (τ : ℕ) (w : Fin d → ℝ), t < τ →
      causalBurgRegCov (Function.update Z τ w) ε t = causalBurgRegCov Z ε t ∧
      causalBurgPrecision (Function.update Z τ w) ε t = causalBurgPrecision Z ε t ∧
      causalBurgPrecision (Function.update Z τ w) ε t *ᵥ (Function.update Z τ w) t =
        causalBurgPrecision Z ε t *ᵥ Z t := by
    intro τ w hlt
    exact hcausal_all (Function.update Z τ w) fun s hs =>
      Function.update_of_ne (by omega : s ≠ τ) w Z
  exact ⟨hreg_symm t, hPt_symm, hreg_pd t, hPt_psd, fun v => by linarith [hPt_psd v],
    hPt_right, hPt_left, hnorm_right, hnorm_left, hcausal_all, hupdate_all⟩

/-- Softmax probability `p(ρ)_j = exp(ρ a_j) / ∑_i exp(ρ a_i)` on `Fin V`. -/
noncomputable def softmaxProb {V : ℕ} (a : Fin V → ℝ) (ρ : ℝ) (j : Fin V) : ℝ :=
  Real.exp (ρ * a j) / ∑ i : Fin V, Real.exp (ρ * a i)

/-- Softmax mean `E_{p(ρ)}[a] = ∑_j p(ρ)_j a_j`. -/
noncomputable def softmaxMean {V : ℕ} (a : Fin V → ℝ) (ρ : ℝ) : ℝ :=
  ∑ j : Fin V, softmaxProb a ρ j * a j

/-- Softmax variance `Var_{p(ρ)}(a) = ∑_j p(ρ)_j (a_j - E_{p(ρ)}[a])²`. -/
noncomputable def softmaxVar {V : ℕ} (a : Fin V → ℝ) (ρ : ℝ) : ℝ :=
  ∑ j : Fin V, softmaxProb a ρ j * (a j - softmaxMean a ρ) ^ 2

/-- Shannon entropy `H(softmax(ρ a)) = -∑_j p(ρ)_j log(p(ρ)_j)` of temperature-scaled logits `ρ a`. -/
noncomputable def softmaxEntropy {V : ℕ} (a : Fin V → ℝ) (ρ : ℝ) : ℝ :=
  -∑ j : Fin V, softmaxProb a ρ j * Real.log (softmaxProb a ρ j)

/-- **Theorem 4d — Tied-Boundary Norm Softmax Temperature & Strict Entropy Collapse Law.**
    For any nonempty finite vocabulary (`0 < V`), hidden query `h : Fin d → ℝ`, boundary rows
    `e : Fin V → Fin d → ℝ`, and raw alignments `a j := dot h (e j)`:
    1. **Geometric scale invariance:** for every `ρ ≠ 0`, rescaling `e j ↦ ρ • e j` scales logits
       linearly `dot h (ρ • e j) = ρ * a j` while leaving `participationRatio (fun j => ρ • e j) = participationRatio e`
       identically invariant (and preserving pairwise cosine similarity for unit `e j` and `ρ > 0`);
    2. **Exact Gibbs-entropy weld:** for every `ρ : ℝ`:
       - `∀ j, 0 < softmaxProb a ρ j` and `∑ j, softmaxProb a ρ j = 1`;
       - `softmaxMean a ρ = Foundation.Rung0.gibbsMean a ρ`;
       - `softmaxVar a ρ = Foundation.Rung0.gibbsVar a ρ`;
       - `softmaxEntropy a ρ = Foundation.Rung0.gibbsEntropy a ρ`;
    3. **Exact entropy derivative & strict variance characterization:** for every `ρ : ℝ`:
       - `HasDerivAt (softmaxEntropy a) (-ρ * softmaxVar a ρ) ρ`;
       - `0 ≤ softmaxVar a ρ` and `(0 < softmaxVar a ρ ↔ ∃ i j : Fin V, a i ≠ a j)`;
    4. **Monotonicity & strict collapse for non-constant alignments:**
       - `AntitoneOn (softmaxEntropy a) (Set.Ici 0)` unconditionally;
       - Whenever `∃ i j : Fin V, a i ≠ a j`:
         * `∀ ρ > 0, -ρ * softmaxVar a ρ < 0`;
         * `StrictAntiOn (softmaxEntropy a) (Set.Ici 0)`;
         * In particular `softmaxEntropy a 1 < softmaxEntropy a (32 / 100)`. -/
theorem tied_boundary_softmax_entropy_law
    {V d : ℕ} (hV : 0 < V) (h : Fin d → ℝ) (e : Fin V → Fin d → ℝ) :
    let a : Fin V → ℝ := fun j => dot h (e j)
    (∀ (ρ : ℝ) (j : Fin V), dot h (ρ • e j) = ρ * a j) ∧
    (∀ ρ : ℝ, ρ ≠ 0 → participationRatio (fun j => ρ • e j) = participationRatio e) ∧
    ((∀ j : Fin V, normSq (e j) = 1) → ∀ ρ : ℝ, 0 < ρ → ∀ i j : Fin V,
      dot (ρ • e i) (ρ • e j) / (euclidNorm (ρ • e i) * euclidNorm (ρ • e j)) = dot (e i) (e j)) ∧
    (∀ ρ : ℝ,
      (∀ j : Fin V, 0 < softmaxProb a ρ j) ∧
      (∑ j : Fin V, softmaxProb a ρ j = 1) ∧
      softmaxMean a ρ = Foundation.Rung0.gibbsMean a ρ ∧
      softmaxVar a ρ = Foundation.Rung0.gibbsVar a ρ ∧
      softmaxEntropy a ρ = Foundation.Rung0.gibbsEntropy a ρ ∧
      HasDerivAt (softmaxEntropy a) (-ρ * softmaxVar a ρ) ρ ∧
      0 ≤ softmaxVar a ρ ∧
      (0 < softmaxVar a ρ ↔ ∃ i j : Fin V, a i ≠ a j)) ∧
    AntitoneOn (softmaxEntropy a) (Set.Ici 0) ∧
    ((∃ i j : Fin V, a i ≠ a j) →
      (∀ ρ : ℝ, 0 < ρ → -ρ * softmaxVar a ρ < 0) ∧
      StrictAntiOn (softmaxEntropy a) (Set.Ici 0) ∧
      softmaxEntropy a 1 < softmaxEntropy a (32 / 100)) := by
  intro a
  haveI : Nonempty (Fin V) := ⟨⟨0, hV⟩⟩
  have hlogit : ∀ (ρ : ℝ) (j : Fin V), dot h (ρ • e j) = ρ * a j :=
    fun ρ j => dot_smul_right ρ h (e j)
  have hpr_scale : ∀ ρ : ℝ, ρ ≠ 0 → participationRatio (fun j => ρ • e j) = participationRatio e := by
    intro ρ hρ
    have hcov_scale : nematicCov (fun j => ρ • e j) = (ρ ^ 2) • nematicCov e := by
      ext k l
      unfold nematicCov
      simp only [Matrix.smul_apply, smul_eq_mul, Pi.smul_apply]
      have hsum : ∑ i : Fin V, (ρ * e i k) * (ρ * e i l) =
          ρ ^ 2 * ∑ i : Fin V, e i k * e i l := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [hsum]; ring
    unfold participationRatio
    rw [hcov_scale, frobSq_smul]
    have htr_scale : (∑ k : Fin d, ((ρ ^ 2) • nematicCov e) k k) =
        ρ ^ 2 * ∑ k : Fin d, nematicCov e k k := by
      simp only [Matrix.smul_apply, smul_eq_mul, ← Finset.mul_sum]
    rw [htr_scale, mul_pow]
    have hρ4 : (ρ ^ 2) ^ 2 ≠ 0 := by positivity
    rw [mul_div_mul_left _ _ hρ4]
  have hcos_inv : (∀ j : Fin V, normSq (e j) = 1) → ∀ ρ : ℝ, 0 < ρ → ∀ i j : Fin V,
      dot (ρ • e i) (ρ • e j) / (euclidNorm (ρ • e i) * euclidNorm (ρ • e j)) = dot (e i) (e j) := by
    intro hunit ρ hρ i j
    rw [dot_smul_left, dot_smul_right, euclidNorm_smul, euclidNorm_smul, abs_of_pos hρ]
    have hi : euclidNorm (e i) = 1 := (euclidNorm_eq_one_iff (e i)).mpr (hunit i)
    have hj : euclidNorm (e j) = 1 := (euclidNorm_eq_one_iff (e j)).mpr (hunit j)
    rw [hi, hj]
    field_simp [hρ.ne']
  have hpointwise : ∀ ρ : ℝ,
      (∀ j : Fin V, 0 < softmaxProb a ρ j) ∧
      (∑ j : Fin V, softmaxProb a ρ j = 1) ∧
      softmaxMean a ρ = Foundation.Rung0.gibbsMean a ρ ∧
      softmaxVar a ρ = Foundation.Rung0.gibbsVar a ρ ∧
      softmaxEntropy a ρ = Foundation.Rung0.gibbsEntropy a ρ ∧
      HasDerivAt (softmaxEntropy a) (-ρ * softmaxVar a ρ) ρ ∧
      0 ≤ softmaxVar a ρ ∧
      (0 < softmaxVar a ρ ↔ ∃ i j : Fin V, a i ≠ a j) := by
    intro ρ
    have hZ_pos : 0 < Foundation.Rung0.gibbsZ a ρ := Foundation.Rung0.gibbsZ_pos a ρ
    have hZ_ne : Foundation.Rung0.gibbsZ a ρ ≠ 0 := hZ_pos.ne'
    have hp_pos : ∀ j : Fin V, 0 < softmaxProb a ρ j := fun j =>
      div_pos (Real.exp_pos _) hZ_pos
    have hp_sum : ∑ j : Fin V, softmaxProb a ρ j = 1 := by
      unfold softmaxProb
      rw [← Finset.sum_div]
      exact div_self hZ_ne
    have hmean_eq : softmaxMean a ρ = Foundation.Rung0.gibbsMean a ρ := by
      unfold softmaxMean softmaxProb Foundation.Rung0.gibbsMean Foundation.Rung0.gibbsZ
      rw [Finset.sum_div]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hvar_eq : softmaxVar a ρ = Foundation.Rung0.gibbsVar a ρ := by
      unfold softmaxVar Foundation.Rung0.gibbsVar Foundation.Rung0.gibbsMean2
      rw [← hmean_eq]
      set μ : ℝ := softmaxMean a ρ
      have hexp : ∑ j : Fin V, softmaxProb a ρ j * (a j - μ) ^ 2 =
          (∑ j : Fin V, softmaxProb a ρ j * (a j) ^ 2) -
          2 * μ * (∑ j : Fin V, softmaxProb a ρ j * a j) +
          μ ^ 2 * (∑ j : Fin V, softmaxProb a ρ j) := by
        have hpt : ∀ j : Fin V, softmaxProb a ρ j * (a j - μ) ^ 2 =
            softmaxProb a ρ j * (a j) ^ 2 - 2 * μ * (softmaxProb a ρ j * a j) +
            μ ^ 2 * softmaxProb a ρ j := fun j => by ring
        simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
      have h2 : ∑ j : Fin V, softmaxProb a ρ j * (a j) ^ 2 =
          (∑ j : Fin V, (a j) ^ 2 * Real.exp (ρ * a j)) / Foundation.Rung0.gibbsZ a ρ := by
        unfold softmaxProb Foundation.Rung0.gibbsZ
        rw [Finset.sum_div]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [hexp, hp_sum, h2]
      change _ - 2 * μ * μ + μ ^ 2 * 1 = _ - μ ^ 2
      ring
    have hfun_eq : softmaxEntropy a = Foundation.Rung0.gibbsEntropy a := by
      funext r
      have hZr_pos : 0 < Foundation.Rung0.gibbsZ a r := Foundation.Rung0.gibbsZ_pos a r
      have hZr_ne : Foundation.Rung0.gibbsZ a r ≠ 0 := hZr_pos.ne'
      have hpr_sum : ∑ j : Fin V, softmaxProb a r j = 1 := by
        unfold softmaxProb; rw [← Finset.sum_div]; exact div_self hZr_ne
      have hmr_eq : softmaxMean a r = Foundation.Rung0.gibbsMean a r := by
        unfold softmaxMean softmaxProb Foundation.Rung0.gibbsMean Foundation.Rung0.gibbsZ
        rw [Finset.sum_div]; refine Finset.sum_congr rfl fun j _ => by ring
      unfold softmaxEntropy Foundation.Rung0.gibbsEntropy
      rw [← hmr_eq]
      have hlog : ∀ j : Fin V,
          softmaxProb a r j * Real.log (softmaxProb a r j) =
            r * (softmaxProb a r j * a j) -
            Real.log (Foundation.Rung0.gibbsZ a r) * softmaxProb a r j := by
        intro j
        have hlj : Real.log (softmaxProb a r j) =
            r * a j - Real.log (Foundation.Rung0.gibbsZ a r) := by
          unfold softmaxProb
          change Real.log (Real.exp (r * a j) / Foundation.Rung0.gibbsZ a r) = _
          rw [Real.log_div (Real.exp_pos _).ne' hZr_ne, Real.log_exp]
        rw [hlj]; ring
      simp_rw [hlog, Finset.sum_sub_distrib, ← Finset.mul_sum, hpr_sum]
      change -(r * softmaxMean a r - Real.log (Foundation.Rung0.gibbsZ a r) * 1) = _
      ring
    have hent_eq : softmaxEntropy a ρ = Foundation.Rung0.gibbsEntropy a ρ := congrFun hfun_eq ρ
    have hderiv : HasDerivAt (softmaxEntropy a) (-ρ * softmaxVar a ρ) ρ := by
      rw [hfun_eq, hvar_eq]
      exact Foundation.Rung0.gibbsEntropy_hasDerivAt a ρ
    have hvar_nn : 0 ≤ softmaxVar a ρ :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hp_pos j).le (sq_nonneg _)
    have hvar_pos_iff : 0 < softmaxVar a ρ ↔ ∃ i j : Fin V, a i ≠ a j := by
      constructor
      · intro hpos
        by_contra hconst
        push Not at hconst
        have hzero : softmaxVar a ρ = 0 := by
          let j0 : Fin V := ⟨0, hV⟩
          have hmean_val : softmaxMean a ρ = a j0 := by
            unfold softmaxMean
            have : ∀ j : Fin V, softmaxProb a ρ j * a j = softmaxProb a ρ j * a j0 :=
              fun j => by rw [hconst j j0]
            simp_rw [this, ← Finset.sum_mul, hp_sum, one_mul]
          unfold softmaxVar
          refine Finset.sum_eq_zero fun j _ => ?_
          rw [hmean_val, hconst j j0, sub_self, zero_pow (by norm_num), mul_zero]
        linarith
      · intro ⟨i, j, hne⟩
        by_contra hle
        push Not at hle
        have hzero : softmaxVar a ρ = 0 := le_antisymm hle hvar_nn
        have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ =>
          mul_nonneg (hp_pos k).le (sq_nonneg _))).mp hzero
        have hi0 := (mul_eq_zero.mp (hall i (Finset.mem_univ i))).resolve_left (hp_pos i).ne'
        have hj0 := (mul_eq_zero.mp (hall j (Finset.mem_univ j))).resolve_left (hp_pos j).ne'
        have hai : a i = softmaxMean a ρ := sub_eq_zero.mp (sq_eq_zero_iff.mp hi0)
        have haj : a j = softmaxMean a ρ := sub_eq_zero.mp (sq_eq_zero_iff.mp hj0)
        exact hne (hai.trans haj.symm)
    exact ⟨hp_pos, hp_sum, hmean_eq, hvar_eq, hent_eq, hderiv, hvar_nn, hvar_pos_iff⟩
  have hanti : AntitoneOn (softmaxEntropy a) (Set.Ici 0) := by
    have hfun : softmaxEntropy a = Foundation.Rung0.gibbsEntropy a :=
      funext fun ρ => (hpointwise ρ).2.2.2.2.1
    rw [hfun]
    exact Foundation.Rung0.gibbsEntropy_antitoneOn a
  refine ⟨hlogit, hpr_scale, hcos_inv, hpointwise, hanti, ?_⟩
  intro hnonconst
  have hderiv_neg : ∀ ρ : ℝ, 0 < ρ → -ρ * softmaxVar a ρ < 0 := by
    intro ρ hρ
    have hv : 0 < softmaxVar a ρ := (hpointwise ρ).2.2.2.2.2.2.2.mpr hnonconst
    nlinarith
  have hstrict : StrictAntiOn (softmaxEntropy a) (Set.Ici 0) := by
    apply strictAntiOn_of_deriv_neg (convex_Ici 0)
    · exact fun ρ _ => ((hpointwise ρ).2.2.2.2.2.1.continuousAt).continuousWithinAt
    · intro ρ hρ
      rw [interior_Ici] at hρ
      rw [(hpointwise ρ).2.2.2.2.2.1.deriv]
      exact hderiv_neg ρ hρ
  have hdrop : softmaxEntropy a 1 < softmaxEntropy a (32 / 100) :=
    hstrict (by norm_num : (0 : ℝ) ≤ 32 / 100) (by norm_num : (0 : ℝ) ≤ 1) (by norm_num)
  exact ⟨hderiv_neg, hstrict, hdrop⟩

end Part4CausalPrefixAndSoftmax

/-! ## Part 5: Comprehensive Non-Vacuity Witness (All 4 Families + `loheRHS` Spine Weld) -/

section NonVacuityWitness

private lemma dot_stackQuatBlocks {q : ℕ} (hq : 0 < q) (b₁ b₂ : Fin q → Fin 4 → ℝ) :
    dot (stackQuatBlocks b₁) (stackQuatBlocks b₂) =
      (∑ r : Fin q, dot (b₁ r) (b₂ r)) / (q : ℝ) := by
  have hq_pos : (0 : ℝ) < (q : ℝ) := Nat.cast_pos.mpr hq
  unfold dot
  let e : Fin 4 × Fin q ≃ Fin (4 * q) := finProdFinEquiv
  have h1 : ∑ k : Fin (4 * q), stackQuatBlocks b₁ k * stackQuatBlocks b₂ k =
      ∑ a : Fin 4, ∑ r : Fin q,
        ((1 / Real.sqrt (q : ℝ)) * b₁ r a) * ((1 / Real.sqrt (q : ℝ)) * b₂ r a) := by
    rw [← Fintype.sum_prod_type']
    exact (Fintype.sum_equiv e
      (fun p => ((1 / Real.sqrt (q : ℝ)) * b₁ p.2 p.1) * ((1 / Real.sqrt (q : ℝ)) * b₂ p.2 p.1))
      (fun k => stackQuatBlocks b₁ k * stackQuatBlocks b₂ k)
      (fun p => by simp [stackQuatBlocks, e])).symm
  rw [h1, Finset.sum_comm, Finset.sum_div]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl fun a _ => ?_
  have hsq : Real.sqrt (q : ℝ) * Real.sqrt (q : ℝ) = (q : ℝ) := Real.mul_self_sqrt hq_pos.le
  calc
    ((1 / Real.sqrt (q : ℝ)) * b₁ r a) * ((1 / Real.sqrt (q : ℝ)) * b₂ r a)
        = (1 / (Real.sqrt (q : ℝ) * Real.sqrt (q : ℝ))) * (b₁ r a * b₂ r a) := by ring
    _ = (b₁ r a * b₂ r a) / (q : ℝ) := by rw [hsq]; ring

private lemma dot_baseQuatFiberEmbed {d_base q : ℕ}
    (base₁ base₂ : Fin d_base → ℝ) (b₁ b₂ : Fin q → Fin 4 → ℝ) :
    dot (baseQuatFiberEmbed base₁ b₁) (baseQuatFiberEmbed base₂ b₂) =
      (1 / 2 : ℝ) * dot base₁ base₂ +
      (1 / 2 : ℝ) * dot (stackQuatBlocks b₁) (stackQuatBlocks b₂) := by
  unfold dot
  rw [Fin.sum_univ_add]
  have hsq2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  congr 1
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold baseQuatFiberEmbed
    simp only [Fin.val_castAdd, k.isLt, ↓reduceDIte]
    calc
      (1 / Real.sqrt 2 * base₁ k) * (1 / Real.sqrt 2 * base₂ k)
          = (1 / (Real.sqrt 2 * Real.sqrt 2)) * (base₁ k * base₂ k) := by ring
      _ = (1 / 2 : ℝ) * (base₁ k * base₂ k) := by rw [hsq2]
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold baseQuatFiberEmbed
    have hnot : ¬ (d_base + k.val < d_base) := by omega
    simp only [Fin.val_natAdd, hnot, ↓reduceDIte, Nat.add_sub_cancel_left, Fin.eta]
    calc
      (1 / Real.sqrt 2 * stackQuatBlocks b₁ k) * (1 / Real.sqrt 2 * stackQuatBlocks b₂ k)
          = (1 / (Real.sqrt 2 * Real.sqrt 2)) * (stackQuatBlocks b₁ k * stackQuatBlocks b₂ k) := by ring
      _ = (1 / 2 : ℝ) * (stackQuatBlocks b₁ k * stackQuatBlocks b₂ k) := by rw [hsq2]

private lemma two_unit_mean_and_pr {D : ℕ} (z : Matrix (Fin 2) (Fin D) ℝ)
    (hz : ∀ i : Fin 2, normSq (z i) = 1) :
    normSq (meanVec z) = (1 + dot (z 0) (z 1)) / 2 ∧
    participationRatio z = 2 / (1 + (dot (z 0) (z 1)) ^ 2) := by
  have hmean : normSq (meanVec z) = (1 + dot (z 0) (z 1)) / 2 := by
    have hmv : meanVec z = (1 / 2 : ℝ) • (z 0 + z 1) := by
      funext k
      unfold meanVec
      rw [Fin.sum_univ_two]
      simp only [Pi.smul_apply, Pi.add_apply, smul_eq_mul, Nat.cast_ofNat]
      ring
    rw [hmv, normSq_smul]
    have hadd : normSq (z 0 + z 1) = normSq (z 0) + 2 * dot (z 0) (z 1) + normSq (z 1) := by
      unfold normSq dot
      have hpt : ∀ k : Fin D, (z 0 k + z 1 k) * (z 0 k + z 1 k) =
          z 0 k * z 0 k + 2 * (z 0 k * z 1 k) + z 1 k * z 1 k := fun k => by ring
      simp only [Pi.add_apply]
      simp_rw [hpt, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hadd, hz 0, hz 1]; ring
  have hpr : participationRatio z = 2 / (1 + (dot (z 0) (z 1)) ^ 2) := by
    rw [participationRatio_eq_frobSq_div_gram (by norm_num : 0 < 2) z]
    have hfrobZ : frobSq z = 2 := by
      have : frobSq z = ∑ i : Fin 2, normSq (z i) := by
        unfold frobSq
        exact Finset.sum_congr rfl fun i _ => (normSq_eq_sum_sq (z i)).symm
      rw [this, Fin.sum_univ_two, hz 0, hz 1]; norm_num
    have hfrobG : frobSq (z * zᵀ) = 2 * (1 + (dot (z 0) (z 1)) ^ 2) := by
      unfold frobSq
      rw [Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two]
      have h00 : (z * zᵀ) 0 0 = 1 := by change normSq (z 0) = 1; exact hz 0
      have h11 : (z * zᵀ) 1 1 = 1 := by change normSq (z 1) = 1; exact hz 1
      have h01 : (z * zᵀ) 0 1 = dot (z 0) (z 1) := rfl
      have h10 : (z * zᵀ) 1 0 = dot (z 0) (z 1) := by
        change dot (z 1) (z 0) = dot (z 0) (z 1); exact dot_comm (z 1) (z 0)
      rw [h00, h11, h01, h10]; ring
    rw [hfrobZ, hfrobG]
    have hden : 1 + (dot (z 0) (z 1)) ^ 2 ≠ 0 := by positivity
    field_simp [hden]
  exact ⟨hmean, hpr⟩

/-- **Module 16 Comprehensive Non-Vacuity Witness (`root := .rooted`).**
    Simultaneously instantiates ALL FOUR theorem families with concrete nontrivial parameters:
    1. **Family 1:** `N = 4, D₁ = 2, D₂ = 4, γ = 4` Walsh–Hadamard witness certifying exact Gram
       equivalence (`F_4 = 4`), unique water-filling threshold `ν = 1`, active rank `2`, unit-sphere
       rows for `Z_nem`, `Z_nyst`, and `H4`, zero-padded invariance (`F_4 = 4, PR = 2`), global
       `∀ {D} Z` Nematic rank saturation (`F_4 ≤ 4`, equality forces `PR = 2`), vs. unit-sphere
       Nyström (`PR = 16 / 5 > 2`) and whitened spectral (`PR = 4 > 16 / 5`) expansion;
    2. **Family 2:** `D = 4, c = 1 / 2` exact sharp cone witness (`meanVec = √(1/2) • e_0`,
       `PR = 3 = 1 / (c² + (1 - c)² / 3) < 4 = 1 / c²`), nontrivial `N = 2, q = 2` quaternion
       scalar-bias collapse witnesses at `α = 4 / 5` (pure `D = 8`: `c = 16 / 25`,
       `1 < PR = 625 / 337 ≤ 625 / 256 < 8`; base+fiber `d_base = 4, D = 12`: `c = 8 / 25`,
       `1 < PR = 625 / 353 ≤ 625 / 64 < 12`), and mean-centered antipodal restoration (`PR = 8` in `ℝ⁸`);
    3. **Family 3:** `k = 1` symplectic witness `J_1 = symplecticBlock 1` (`symPart J_1 = 0`,
       `frobSq J_1 = 2`, every symmetric matrix has `frobSq (S - J_1) ≥ 2`), Jordan–Wielandt
       paired eigenvectors `(e₀, -e₁)` (`+1`) and `(e₀, e₁)` (`-1`), exact zero-error 2-term
       bipartite factorization (`σ > 0`) of `J_1`, and `r = 2` (`S¹ × S¹ ⊂ S³`, `N = 8`) product-sphere
       ensemble with unit factors (`∀ i, normSq (e_out i) = 1 ∧ normSq (e_in i) = 1 ∧ normSq (z i) = 1`),
       `meanVec = 0`, and `PR = 4`;
    4. **Family 4:** `S³ ⊂ ℍ` causal prefix nematic `loheRHS` weld at `t = 1` with `q 0 = ⟨3/5, 4/5, 0, 0⟩`,
       `q 1 = ⟨1, 0, 0, 0⟩`, `g_1 = ⟨0, 0, 1, 0⟩`, `γ = 1` (nonzero attraction, nonzero prefix nematic,
       nonzero `loheRHS` tangent velocity `‖L‖² = 661 / 625`, exact recurrence, exact non-anticipative
       causality under future perturbation `τ = 2`, exact `tangProj` and `nematicInsertField` match),
       `d = 2, ε = 1, t = 1` Sherman–Morrison causal Burg precision witness (`A_1 = 2 • 1`,
       `P_1 = (1 / 2) • 1`, `A_1 * P_1 = 1`, empirical regularized inverse, and `τ = 2` causality),
       AND `V = 2` tied-boundary softmax witness (`a = ![1, 0]`) certifying constant `PR = 2` for ALL
       `ρ ≠ 0` alongside strict entropy drop `softmaxEntropy a 1 < softmaxEntropy a (32 / 100)`. -/
theorem module16_nonvacuity_witness :
    -- Family 1 witness
    (let H4 : Matrix (Fin 4) (Fin 4) ℝ := hadamard4
     let lam : Fin 4 → ℝ := ![3, 3, 1, 1]
     let K : Matrix (Fin 4) (Fin 4) ℝ := H4 * Matrix.diagonal lam * H4ᵀ
     let Z_nem : Matrix (Fin 4) (Fin 2) ℝ := fun i a => Real.sqrt 2 * H4 i ⟨a.val, by omega⟩
     let Z_nem_pad : Matrix (Fin 4) (Fin 4) ℝ := zeroPadMat (by omega : 2 ≤ 4) Z_nem
     let Z_nyst : Matrix (Fin 4) (Fin 4) ℝ := fun i k => Real.sqrt (lam k / 2) * H4 i k
     nematicLoheFreeEnergy K 4 Z_nem =
       -(4 / (4 * (4 : ℝ))) * frobSq (Z_nem * Z_nemᵀ - ((4 : ℝ) / 4) • K) +
         ((4 : ℝ) / (4 * 4)) * frobSq K ∧
     (∑ k : Fin 4, waterfillSpec lam 4 4 1 k = 4) ∧
     (∀ ν' : ℝ, (∑ k : Fin 4, waterfillSpec lam 4 4 ν' k = 4) → ν' = 1) ∧
     (activeSpectralSupport lam 4 4 1).card = 2 ∧
     (∀ i : Fin 4, normSq (Z_nem i) = 1) ∧
     nematicLoheFreeEnergy K 4 Z_nem = 4 ∧
     participationRatio Z_nem = 2 ∧
     nematicLoheFreeEnergy K 4 Z_nem_pad = 4 ∧
     participationRatio Z_nem_pad = 2 ∧
     (∀ {D : ℕ} (Z : Matrix (Fin 4) (Fin D) ℝ), frobSq Z = 4 →
       nematicLoheFreeEnergy K 4 Z ≤ 4 ∧
       (nematicLoheFreeEnergy K 4 Z = 4 → participationRatio Z = 2)) ∧
     (∀ i : Fin 4, normSq (Z_nyst i) = 1) ∧
     participationRatio Z_nyst = 16 / 5 ∧
     (∀ i : Fin 4, normSq (H4 i) = 1) ∧
     participationRatio H4 = 4) ∧
    -- Family 2 witness
    ((∃ z_cone : Fin 6 → Fin 4 → ℝ,
        (∀ i, normSq (z_cone i) = 1) ∧
        (∀ k : Fin 4, meanVec z_cone k = if k.val = 0 then Real.sqrt (1 / 2) else 0) ∧
        normSq (meanVec z_cone) = 1 / 2 ∧
        frobSq (nematicCov z_cone) = 1 / 3 ∧
        participationRatio z_cone = 3 ∧
        participationRatio z_cone < 4) ∧
     (let b_q : Fin 2 → Fin 2 → Fin 4 → ℝ := fun i _ =>
        if i = 0 then ![4 / 5, 3 / 5, 0, 0] else ![4 / 5, -(3 / 5), 0, 0]
      let base_4 : Fin 2 → Fin 4 → ℝ := fun i =>
        if i = 0 then ![1, 0, 0, 0] else ![-1, 0, 0, 0]
      let z_pure := fun i => stackQuatBlocks (b_q i)
      let z_fiber := fun i => baseQuatFiberEmbed (base_4 i) (b_q i)
      (∀ i, normSq (z_pure i) = 1) ∧
      normSq (meanVec z_pure) = 16 / 25 ∧
      participationRatio z_pure = 625 / 337 ∧
      (1 : ℝ) < participationRatio z_pure ∧
      participationRatio z_pure ≤ 625 / 256 ∧
      (625 / 256 : ℝ) < 8 ∧
      (∀ i, normSq (z_fiber i) = 1) ∧
      normSq (meanVec z_fiber) = 8 / 25 ∧
      participationRatio z_fiber = 625 / 353 ∧
      (1 : ℝ) < participationRatio z_fiber ∧
      participationRatio z_fiber ≤ 625 / 64 ∧
      (625 / 64 : ℝ) < 12) ∧
     (∃ z_iso : Fin 16 → Fin 8 → ℝ,
        (∀ i, normSq (z_iso i) = 1) ∧ meanVec z_iso = 0 ∧ participationRatio z_iso = 8)) ∧
    -- Family 3 witness
    (let J1 := symplecticBlock 1
     let u0 : Fin 2 → ℝ := ![1, 0]
     let v0 : Fin 2 → ℝ := ![0, -1]
     symPart J1 = 0 ∧
     frobSq J1 = 2 ∧
     (∀ S : Matrix (Fin 2) (Fin 2) ℝ, Sᵀ = S → (2 : ℝ) ≤ frobSq (S - J1)) ∧
     jordanWielandt J1 *ᵥ Sum.elim u0 v0 = (1 : ℝ) • Sum.elim u0 v0 ∧
     jordanWielandt J1 *ᵥ Sum.elim u0 (-v0) = (-1 : ℝ) • Sum.elim u0 (-v0) ∧
     (∃ (σ : Fin 2 → ℝ) (u v : Fin 2 → Fin 2 → ℝ),
       (∀ k, 0 < σ k) ∧
       bipartiteOut σ u * (bipartiteIn σ v)ᵀ = J1) ∧
     (∃ (e_out e_in : Fin 8 → Fin 2 → ℝ),
       let z := fun i => productSphereEmbed (e_out i) (e_in i)
       (∀ i, normSq (e_out i) = 1) ∧
       (∀ i, normSq (e_in i) = 1) ∧
       (∀ i, normSq (z i) = 1) ∧
       meanVec z = 0 ∧
       participationRatio z = 4)) ∧
    -- Family 4 witness (includes `.rooted` `loheRHS` causal weld + tied-boundary softmax law)
    ((let q1I : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
      let q1 : ℍ := ⟨1, 0, 0, 0⟩
      let qJ : ℍ := ⟨0, 0, 1, 0⟩
      let q : ℕ → ℍ := fun s => if s = 0 then q1I else q1
      let Z : ℕ → Fin 4 → ℝ := fun s => quatToR4 (q s)
      let L := Foundation.Rung0.loheRHS (q 1) (quatPrefixDrive qJ q 1 1)
      prefixNematicPair Z 1 = prefixNematicState Z 1 ∧
      prefixCovState Z 1 = prefixCovState Z 0 + outerVec (Z 1) ∧
      quatToR4 (quatPrefixNematic q 1) = ![17 / 25, 6 / 25, 0, 0] ∧
      quatToR4 L = tangProj (Z 1) (quatToR4 qJ - (1 : ℝ) • prefixNematicState Z 1) ∧
      quatToR4 L = nematicInsertField (quatToR4 qJ) (nematicCov (prefixSlice Z 1))
        (meanVec (prefixSlice Z 1)) 1 0 (Z 1) ∧
      inner ℝ L (q 1) = 0 ∧
      ‖L‖ ^ 2 = 661 / 625 ∧
      Foundation.Rung0.loheRHS ((Function.update q 2 qJ) 1)
        (quatPrefixDrive qJ (Function.update q 2 qJ) 1 1) = L) ∧
     (let Z_b : ℕ → Fin 2 → ℝ := fun s => if s = 0 then ![1, 0] else ![0, 1]
      causalBurgRegCov Z_b 1 1 = (2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∧
      causalBurgPrecision Z_b 1 1 = (1 / 2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∧
      causalBurgRegCov Z_b 1 1 * causalBurgPrecision Z_b 1 1 = 1 ∧
      (nematicCov (prefixSlice Z_b 1) + (1 / ((1 + 1 : ℕ) : ℝ)) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) *
        (((1 + 1 : ℕ) : ℝ) • causalBurgPrecision Z_b 1 1) = 1 ∧
      causalBurgPrecision (Function.update Z_b 2 ![3, 4]) 1 1 = causalBurgPrecision Z_b 1 1) ∧
     (let h_q : Fin 2 → ℝ := ![1, 0]
      let e_b : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![0, 1]]
      let a : Fin 2 → ℝ := fun j => dot h_q (e_b j)
      (∀ ρ : ℝ, ρ ≠ 0 → participationRatio (fun j => ρ • e_b j) = 2) ∧
      HasDerivAt (softmaxEntropy a) (-(1 : ℝ) * softmaxVar a 1) 1 ∧
      -(1 : ℝ) * softmaxVar a 1 < 0 ∧
      softmaxEntropy a 1 < softmaxEntropy a (32 / 100))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Family 1
    intro H4 lam K Z_nem Z_nem_pad Z_nyst
    obtain ⟨_, _, _, hμ_sum, hν_uniq, _, hsupp_card, hZnem_u, hZnem_F, hZnem_pr,
      hpad_F, hpad_pr, hall_opt, hZnyst_u, _, hZnyst_pr, _, hZwhite_u, hZwhite_pr, _⟩ :=
      nematic_saturation_vs_fullrank_spectral_witness
    have hge := (nematic_lohe_free_energy_gram_equivalence (by norm_num : 0 < 4) K 4 (by norm_num) Z_nem).2.2.2
    exact ⟨hge, hμ_sum, hν_uniq, hsupp_card, hZnem_u, hZnem_F, hZnem_pr,
      hpad_F, hpad_pr, hall_opt, hZnyst_u, hZnyst_pr, hZwhite_u, hZwhite_pr⟩
  · -- Family 2
    refine ⟨?_, ?_, ?_⟩
    · obtain ⟨z_cone, hunit, hmean_vec, hmean, hfrob, hpr⟩ :=
        unit_sphere_cone_pr_sharp_witness (D := 4) (by norm_num) (c := 1 / 2) (by norm_num) (by norm_num)
      have hf13 : frobSq (nematicCov z_cone) = 1 / 3 := by rw [hfrob]; norm_num
      have hpr3 : participationRatio z_cone = 3 := by rw [hpr]; norm_num
      exact ⟨z_cone, hunit, hmean_vec, hmean, hf13, hpr3, by rw [hpr3]; norm_num⟩
    · intro b_q base_4 z_pure z_fiber
      have hb_unit : ∀ (i : Fin 2) (r : Fin 2), normSq (b_q i r) = 1 := by
        intro i r; fin_cases i <;> (simp [b_q, normSq, dot, Fin.sum_univ_four]; norm_num)
      have hbase_unit : ∀ i : Fin 2, normSq (base_4 i) = 1 := by
        intro i; fin_cases i <;> (simp [base_4, normSq, dot, Fin.sum_univ_four])
      have hbias : (4 / 5 : ℝ) ≤
          (∑ r : Fin 2, (∑ i : Fin 2, b_q i r 0) / ((2 : ℕ) : ℝ)) / ((2 : ℕ) : ℝ) := by
        simp [b_q, Fin.sum_univ_two]
      have hpure := quaternion_scalar_bias_pr_collapse.1 (by norm_num : 0 < 2) (by norm_num : 0 < 2)
        b_q hb_unit (by norm_num : (0 : ℝ) < 4 / 5) hbias
      have hfib := quaternion_scalar_bias_pr_collapse.2.1 (by norm_num : 0 < 2) (by norm_num : 0 < 2)
        base_4 b_q hbase_unit hb_unit (by norm_num : (0 : ℝ) < 4 / 5) hbias
      have hdot_pure : dot (z_pure 0) (z_pure 1) = 7 / 25 := by
        dsimp only [z_pure]
        rw [dot_stackQuatBlocks (by norm_num : 0 < 2)]
        simp [b_q, dot, Fin.sum_univ_four]; norm_num
      have hdot_base : dot (base_4 0) (base_4 1) = -1 := by
        simp [base_4, dot, Fin.sum_univ_four]
      have hdot_fiber : dot (z_fiber 0) (z_fiber 1) = -(9 / 25) := by
        dsimp only [z_fiber]
        rw [dot_baseQuatFiberEmbed, hdot_base]
        change (1 / 2 : ℝ) * (-1) + (1 / 2 : ℝ) * dot (z_pure 0) (z_pure 1) = -(9 / 25)
        rw [hdot_pure]; norm_num
      have h2_pure := two_unit_mean_and_pr z_pure hpure.1
      have h2_fiber := two_unit_mean_and_pr z_fiber hfib.1
      have hc_pure : normSq (meanVec z_pure) = 16 / 25 := by rw [h2_pure.1, hdot_pure]; norm_num
      have hpr_pure : participationRatio z_pure = 625 / 337 := by rw [h2_pure.2, hdot_pure]; norm_num
      have hc_fiber : normSq (meanVec z_fiber) = 8 / 25 := by rw [h2_fiber.1, hdot_fiber]; norm_num
      have hpr_fiber : participationRatio z_fiber = 625 / 353 := by rw [h2_fiber.2, hdot_fiber]; norm_num
      have hpure_le : participationRatio z_pure ≤ 625 / 256 := by
        have h := hpure.2.2.2
        have hnum : (1 : ℝ) / (4 / 5 : ℝ) ^ 4 = 625 / 256 := by norm_num
        linarith [h, hnum]
      have hfib_le : participationRatio z_fiber ≤ 625 / 64 := by
        have h := hfib.2.2.2
        have hnum : (4 : ℝ) / (4 / 5 : ℝ) ^ 4 = 625 / 64 := by norm_num
        linarith [h, hnum]
      exact ⟨hpure.1, hc_pure, hpr_pure, by rw [hpr_pure]; norm_num, hpure_le, by norm_num,
        hfib.1, hc_fiber, hpr_fiber, by rw [hpr_fiber]; norm_num, hfib_le, by norm_num⟩
    · obtain ⟨z_iso, hunit, hmean, hpr⟩ := quaternion_scalar_bias_pr_collapse.2.2 (D := 8) (by norm_num)
      exact ⟨z_iso, hunit, hmean, by simpa using hpr⟩
  · -- Family 3
    intro J1 u0 v0
    have hsk := matrix_sym_skew_frob_pythagorean_and_witness.2 (k := 1) (by norm_num)
    have hjw := (jordanWielandt_symm_and_paired_eigen J1).2.2.2 u0 v0 1
    have hmv1 : J1 *ᵥ v0 = (1 : ℝ) • u0 := by
      dsimp only [J1]; rw [symplecticBlock_one_eq]
      funext i; fin_cases i <;>
        (simp [v0, u0, Matrix.mulVec, dotProduct, Fin.sum_univ_two]; try norm_num)
    have hmv2 : J1ᵀ *ᵥ u0 = (1 : ℝ) • v0 := by
      dsimp only [J1]; rw [symplecticBlock_one_eq]
      funext j; fin_cases j <;>
        (simp [v0, u0, Matrix.mulVec, dotProduct, Fin.sum_univ_two]; try norm_num)
    have hpair := hjw.2.mp ⟨hmv1, hmv2⟩
    obtain ⟨σ, u, v, hσ_pos, hfac, _⟩ := bipartite_bilinear_reconstruction_and_product_sphere.2.1
    obtain ⟨e_out, e_in, hout_u, hin_u, hz_u, hz_m, _, hz_pr⟩ :=
      bipartite_bilinear_reconstruction_and_product_sphere.2.2.2 (r := 2) (by norm_num)
    refine ⟨hsk.1, by simpa using hsk.2.2.2.1, by simpa using hsk.2.2.2.2.2.2,
      hpair.1, hpair.2, ⟨σ, u, v, hσ_pos, hfac⟩,
      ⟨e_out, e_in, hout_u, hin_u, hz_u, hz_m, by norm_num [hz_pr]⟩⟩
  · -- Family 4
    refine ⟨?_, ?_, ?_⟩
    · intro q1I q1 qJ q Z L
      have hq1_norm : ‖q 1‖ = 1 := by
        have h1 : q 1 = q1 := by simp [q]
        rw [h1]
        have hin : inner ℝ q1 q1 = 1 := by
          rw [inner_quat_eq_dot_quatToR4]; simp [q1, quatToR4, dot, Fin.sum_univ_four]
        rw [real_inner_self_eq_norm_sq] at hin
        have hnn : (0 : ℝ) ≤ ‖q1‖ := norm_nonneg q1
        nlinarith [sq_nonneg (‖q1‖ - 1)]
      have heq0 := causal_prefix_nematic_state_equivalence Z (quatToR4 qJ) 1 0
      have heq := causal_prefix_nematic_state_equivalence Z (quatToR4 qJ) 1 1
      have hweld := causal_prefix_nematic_loheRHS_spine_weld qJ q 1 1 hq1_norm
      have hin0 : inner ℝ (q 1) (q 0) = 3 / 5 := by
        rw [inner_quat_eq_dot_quatToR4]
        simp [q, q1, q1I, quatToR4, dot, Fin.sum_univ_four]
      have hin1 : inner ℝ (q 1) (q 1) = 1 := by
        rw [real_inner_self_eq_norm_sq, hq1_norm]; norm_num
      have hpn_val : quatToR4 (quatPrefixNematic q 1) = ![17 / 25, 6 / 25, 0, 0] := by
        unfold quatPrefixNematic
        rw [Finset.sum_range_succ, Finset.sum_range_one, hin0, hin1, quatToR4_smul, quatToR4_add,
          quatToR4_smul, quatToR4_smul]
        funext k; fin_cases k <;> (simp [q, q1, q1I, quatToR4]; try norm_num)
      have hL_val : quatToR4 L = ![0, -(6 / 25), 1, 0] := by
        rw [hweld.2.2.1, ← hweld.1, hpn_val]
        funext k; fin_cases k <;>
          (simp [tangProj, dot, q, q1, qJ, quatToR4, Fin.sum_univ_four]; try norm_num)
      have hL_normSq : ‖L‖ ^ 2 = 661 / 625 := by
        rw [← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4, hL_val]
        simp [dot, Fin.sum_univ_four]; norm_num
      exact ⟨heq.1, heq0.2.2.2.1, hpn_val, hweld.2.2.1, hweld.2.2.2.1, hweld.2.2.2.2.1,
        hL_normSq, hweld.2.2.2.2.2.2 2 qJ (by norm_num)⟩
    · intro Z_b
      have hsm := sherman_morrison_causal_burg_precision_update.2 Z_b (by norm_num : (0 : ℝ) < 1) 1
      have hA1 : causalBurgRegCov Z_b 1 1 = (2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
        ext i j
        simp only [causalBurgRegCov, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul,
          prefixCovState]
        rw [Finset.sum_range_succ, Finset.sum_range_one]
        fin_cases i <;> fin_cases j <;> (simp [Z_b]; try norm_num)
      have hP1 : causalBurgPrecision Z_b 1 1 = (1 / 2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
        have hmul := hsm.2.2.2.2.2.1
        rw [hA1, Matrix.smul_mul, Matrix.one_mul] at hmul
        ext i j
        have hij := congrFun (congrFun hmul i) j
        simp only [Matrix.smul_apply, smul_eq_mul] at hij ⊢
        linarith
      exact ⟨hA1, hP1, hsm.2.2.2.2.2.1, hsm.2.2.2.2.2.2.2.1,
        (hsm.2.2.2.2.2.2.2.2.2.2 2 ![3, 4] (by norm_num)).2.1⟩
    · intro h_q e_b a
      have hlaw := tied_boundary_softmax_entropy_law (by norm_num : 0 < 2) h_q e_b
      have hpr_e : participationRatio e_b = 2 := by
        have hunit_e : ∀ j : Fin 2, normSq (e_b j) = 1 := by
          intro j; fin_cases j <;> simp [e_b, normSq, dot, Fin.sum_univ_two]
        have hcov_e : nematicCov e_b = (1 / (2 : ℝ)) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
          ext k l; fin_cases k <;> fin_cases l <;>
            (simp [nematicCov, e_b, Fin.sum_univ_two]; try norm_num)
        exact ((participationRatio_unit_bounds_and_iff (by norm_num : 0 < 2) e_b hunit_e).2.2.1).mpr
          (by simpa using hcov_e)
      have hnonconst : ∃ i j : Fin 2, a i ≠ a j := by
        refine ⟨0, 1, ?_⟩
        simp [a, h_q, e_b, dot, Fin.sum_univ_two]
      have hpr_all : ∀ ρ : ℝ, ρ ≠ 0 → participationRatio (fun j => ρ • e_b j) = 2 :=
        fun ρ hρ => (hlaw.2.1 ρ hρ).trans hpr_e
      have hd1 := (hlaw.2.2.2.1 1).2.2.2.2.2.1
      have hstrict := hlaw.2.2.2.2.2 hnonconst
      exact ⟨hpr_all, hd1, hstrict.1 1 (by norm_num), hstrict.2.2⟩

end NonVacuityWitness

/-! ## Registered Foundation Nodes (All 15 Headline Theorems, 1-to-1 Parity) -/

section RegisteredNodes

def node_nematic_lohe_free_energy_gram_equivalence : NodeMeta :=
  { decl := ``nematic_lohe_free_energy_gram_equivalence,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NEMATIC LOHE FREE ENERGY EXACT QUADRATIC GRAM EQUIVALENCE: for 0 < N and γ ≠ 0, proves frobSq(ZᵀZ) = frobSq(ZZᵀ), Tr(ZᵀKZ) = frobInner K (ZZᵀ), crowding bridge (γ/(4N))‖ZᵀZ‖_F² = γ N E_nem(Z), and F_γ(K, Z) = -(γ/(4N))‖ZZᵀ - (N/γ)K‖_F² + (N/(4γ))‖K‖_F²",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 1)" }

def node_spectral_waterfilling_unique_maximizer : NodeMeta :=
  { decl := ``spectral_waterfilling_unique_maximizer,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SPECTRAL WATER-FILLING / SOFT-THRESHOLDING UNIQUE OPTIMALITY: for 0 < m, 0 < γ, 0 < N and any spectrum lam, proves existence and uniqueness of threshold ν solving ∑ max(0, (N/γ) lam_k - ν) = N, exact cutoff μ*_k = 0 ↔ lam_k ≤ (γ/N) ν, strong-concavity gap inequality, and unique global maximality of μ* on {μ ≥ 0 | ∑ μ = N}",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 1)" }

def node_nematic_rank_saturation_and_ambient_invariance : NodeMeta :=
  { decl := ``nematic_rank_saturation_and_ambient_invariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NEMATIC RANK-SATURATION CEILING & AMBIENT-DIMENSION INVARIANCE: proves exact zero-padding invariance (D₁ ≤ D₂) of Gram, F_γ, covariance Frobenius norm, and PR, and proves for K = U diag(lam) Uᵀ (Uᵀ U = I, 0 < N, 0 < γ) that once D₁ covers active water-filling support r, raising D₁ → D₂ cannot increase optimal F_γ or PR across all Z with frobSq Z = N (every maximizer satisfies PR = spectralPR μ* ≤ r ≤ D₁)",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 1)" }

def node_nematic_saturation_vs_fullrank_spectral_witness : NodeMeta :=
  { decl := ``nematic_saturation_vs_fullrank_spectral_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FIXED-γ NEMATIC RANK SATURATION VS. FULL-RANK SPECTRAL/NYSTRÖM WITNESS: in N = 4, D₁ = 2, D₂ = 4, γ = 4 on Walsh-Hadamard kernel K = H4 diag(3,3,1,1) H4ᵀ (unique threshold ν = 1), every optimal fixed-γ Nematic embedding (unit-sphere Z_nem, F_4 = 4) saturates at PR = 2 = D₁ < D₂, whereas unit-sphere Nyström square-root (Z_nyst Z_nystᵀ = (1/2) K) achieves PR = 16/5 > 2 and whitened H4 achieves PR = 4 = D₂",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 1)" }

def node_unit_sphere_cone_pr_upper_bound : NodeMeta :=
  { decl := ``unit_sphere_cone_pr_upper_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT SHARP UNIT-SPHERE CONSTANT-CONE PR COLLAPSE BOUND: for 0 < N, unit-sphere z, and c = ‖meanVec z‖², proves c² ≤ ‖C‖_F² (PR ≤ 1/c² for c > 0) and, for 2 ≤ D and 1/D ≤ c, sharp bound ‖C‖_F² ≥ c² + (1-c)²/(D-1) and PR ≤ 1/(c² + (1-c)²/(D-1)) with exact equality iff C = c u uᵀ + ((1-c)/(D-1))(I - u uᵀ), forcing ∀ i, ⟨u, z_i⟩ = √c",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 2)" }

def node_unit_sphere_cone_pr_sharp_witness : NodeMeta :=
  { decl := ``unit_sphere_cone_pr_sharp_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT SHARPNESS WITNESS FOR CONSTANT-CONE PR BOUND: for every D ≥ 2 and every c ∈ [0, 1], proves existence of an N = 2(D - 1) symmetric-cone unit ensemble attaining meanVec z = √c e_0, ‖meanVec z‖² = c, ‖C‖_F² = c² + (1 - c)²/(D - 1), and PR = 1/(c² + (1 - c)²/(D - 1))",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 2)" }

def node_quaternion_scalar_bias_pr_collapse : NodeMeta :=
  { decl := ``quaternion_scalar_bias_pr_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "QUATERNION SCALAR-BIAS PRODUCT-FIBER PR COLLAPSE & MEAN-CENTERED RESTORATION: for 0 < N and 0 < q, stacking q unit 4D blocks (1/√q scaling) with average scalar mean ≥ α > 0 forces PR ≤ 1/α⁴ independent of D = 4q; (1/√2 unit base + 1/√(2q) unit 4D blocks) forces PR ≤ 4/α⁴ independent of D = d_base + 4q; proves existence of a mean-centered antipodal unit ensemble restoring PR = D for every D > 0",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 2)" }

def node_matrix_sym_skew_frob_pythagorean_and_witness : NodeMeta :=
  { decl := ``matrix_sym_skew_frob_pythagorean_and_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SYMMETRIC + SKEW-SYMMETRIC FROBENIUS PYTHAGOREAN DECOMPOSITION & FULL-RANK NON-RECIPROCAL WITNESS: proves ‖M‖_F² = ‖sym M‖_F² + ‖skew M‖_F² and symmetric blindness ‖S - M‖_F² = ‖S - sym M‖_F² + ‖skew M‖_F² ≥ ‖skew M‖_F² for all Sᵀ = S, plus explicit 2k × 2k orthogonal symplectic witness J_k (k > 0) with sym J_k = 0 and ‖J_k‖_F² = 2k",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 3)" }

def node_jordanWielandt_symm_and_paired_eigen : NodeMeta :=
  { decl := ``jordanWielandt_symm_and_paired_eigen,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "JORDAN-WIELANDT BLOCK DILATION SYMMETRY & PAIRED EIGEN-CORRESPONDENCE: for H(M) = [[0, M], [Mᵀ, 0]] on Fin m ⊕ Fin n, proves Hᵀ = H, H² = blockDiag(M Mᵀ, Mᵀ M), Frobenius doubling 2‖M‖_F², and exact paired equivalence (M v = σ u ∧ Mᵀ u = σ v) ↔ H (u, v) = σ (u, v) ↔ (H (u, v) = σ (u, v) ∧ H (u, -v) = -σ (u, -v))",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 3)" }

def node_bipartite_bilinear_reconstruction_and_product_sphere : NodeMeta :=
  { decl := ``bipartite_bilinear_reconstruction_and_product_sphere,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BIPARTITE BILINEAR RECONSTRUCTION & PRODUCT-SPHERE S^{r-1} × S^{r-1} ⊂ S^{2r-1} GEOMETRY: proves exact r-term bilinear reconstruction E_out E_inᵀ = ∑ σ_k u_k v_kᵀ for σ_k ≥ 0 (preserving both symPart and skewPart, witnessed with zero error on J_1), exact S^{2r-1} normalization of (e_out/√2, e_in/√2) for unit e_out and e_in, and existence of a 4r-point zero-mean isotropic witness on S^{r-1} × S^{r-1} attaining PR = 2r for every r > 0",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 3)" }

def node_causal_prefix_nematic_state_equivalence : NodeMeta :=
  { decl := ``causal_prefix_nematic_state_equivalence,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT CAUSAL PREFIX NEMATIC STATE EQUIVALENCE, INCREMENTAL RECURRENCE & NON-ANTICIPATIVE CAUSALITY: proves r_pair(Z, t) = r_state(Z, t) = nematicCov(prefixSlice Z t) z_t, exact rank-1 recurrence S(Z, t+1) = S(Z, t) + outerVec(Z (t+1)), invariance under future perturbations τ > t, and exact tangProj match to Module 15 nematicInsertField at γ_mean = 0",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 4)" }

def node_causal_prefix_nematic_loheRHS_spine_weld : NodeMeta :=
  { decl := ``causal_prefix_nematic_loheRHS_spine_weld,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CAUSAL PREFIX NEMATIC LOHE-OPERATOR WELD (S³ ⊂ ℍ): for unit q t (‖q t‖ = 1), identifies quatPrefixNematic with prefixNematicState/Pair and proves quatToR4 (loheRHS (q t) (quatPrefixDrive g_t q γ t)) = tangProj (Z t) (quatToR4 g_t - γ prefixNematicState Z t) = nematicInsertField ..., tangency, and non-anticipative causality; spine content is the generic identity loheRHS_eq_loheVelocity (valid for any drive), and quatPrefixDrive is NOT identified with a nonnegative spine Coupling drive",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 4); rooted on Foundation.Rung0.loheRHS" }

def node_sherman_morrison_causal_burg_precision_update : NodeMeta :=
  { decl := ``sherman_morrison_causal_burg_precision_update,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHERMAN-MORRISON RANK-1 CAUSAL BURG PRECISION UPDATE & NON-ANTICIPATIVE CAUSALITY: for symmetric A, P with A P = I and 1 + zᵀ P z ≠ 0, proves rank-1 inverse (A + z zᵀ)(P - (P z)(P z)ᵀ/(1 + zᵀ P z)) = I, and proves by induction for every 0 < ε and t : ℕ that recursive causalBurgPrecision Z ε t is symmetric, PSD (unconditionally 1 + zᵀ P_t z > 0), exact two-sided inverse of ε I + S(Z, t) and (via scaling by t+1) of nematicCov(prefixSlice Z t) + (ε/(t+1)) I, and invariant under future perturbations τ > t",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 4)" }

def node_tied_boundary_softmax_entropy_law : NodeMeta :=
  { decl := ``tied_boundary_softmax_entropy_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TIED-BOUNDARY NORM SOFTMAX TEMPERATURE & STRICT ENTROPY COLLAPSE LAW: for 0 < V and alignments a_j = ⟨h, e_j⟩, proves exact PR invariance (ρ ≠ 0) and cosine invariance (unit e_j, ρ > 0) under e_j ↦ ρ e_j, exact Gibbs-entropy weld softmaxEntropy a ρ = gibbsEntropy a ρ, exact derivative d/dρ H(softmax(ρ a)) = -ρ Var_{p(ρ)}(a) for every real ρ (≤ 0 on ρ ≥ 0), Var > 0 ↔ a non-constant, and strict entropy decrease on [0, ∞) (including H(1) < H(32/100)) whenever a is non-constant",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16, Family 4)" }

def node_module16_nonvacuity_witness : NodeMeta :=
  { decl := ``module16_nonvacuity_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "MODULE 16 COMPREHENSIVE NON-VACUITY WITNESS (ALL FAMILIES 1-4 + CAUSAL loheRHS WELD + SHERMAN-MORRISON BURG): concrete N=4 Walsh-Hadamard Gram equivalence, unique ν=1, zero-padded invariance, and global ∀ Z saturation (PR=2 vs unit Nyström 16/5 and whitened 4), D=4 c=1/2 sharp cone (PR=3 < 4) and nontrivial N=2 q=2 pure/fiber scalar-bias collapse (α=4/5, 1 < PR=625/337 ≤ 625/256 < 8 and 1 < PR=625/353 ≤ 625/64 < 12) + antipodal PR=8 restoration, J_1 symplectic blindness + Jordan-Wielandt ±1 paired eigen + 2-term bipartite factorization + S¹×S¹ unit ensemble (PR=4), t=1 S³ causal loheRHS weld (‖L‖²=661/625, τ=2 causality) + d=2 ε=1 Sherman-Morrison Burg precision inverse (P_1=(1/2)I, τ=2 causality), and V=2 tied-boundary softmax strict drop H(1) < H(32/100) at constant PR=2 for all ρ ≠ 0",
    paper := "Foundation/Rung0_Substrate/SpectralRankAndDirectedLatentGeometry.lean (Module 16); rooted on Foundation.Rung0.loheRHS" }

end RegisteredNodes

end Foundation.Rung0.SpectralRankDirected

#print axioms Foundation.Rung0.SpectralRankDirected.nematic_lohe_free_energy_gram_equivalence
#print axioms Foundation.Rung0.SpectralRankDirected.spectral_waterfilling_unique_maximizer
#print axioms Foundation.Rung0.SpectralRankDirected.nematic_rank_saturation_and_ambient_invariance
#print axioms Foundation.Rung0.SpectralRankDirected.nematic_saturation_vs_fullrank_spectral_witness
#print axioms Foundation.Rung0.SpectralRankDirected.unit_sphere_cone_pr_upper_bound
#print axioms Foundation.Rung0.SpectralRankDirected.unit_sphere_cone_pr_sharp_witness
#print axioms Foundation.Rung0.SpectralRankDirected.quaternion_scalar_bias_pr_collapse
#print axioms Foundation.Rung0.SpectralRankDirected.matrix_sym_skew_frob_pythagorean_and_witness
#print axioms Foundation.Rung0.SpectralRankDirected.jordanWielandt_symm_and_paired_eigen
#print axioms Foundation.Rung0.SpectralRankDirected.bipartite_bilinear_reconstruction_and_product_sphere
#print axioms Foundation.Rung0.SpectralRankDirected.causal_prefix_nematic_state_equivalence
#print axioms Foundation.Rung0.SpectralRankDirected.causal_prefix_nematic_loheRHS_spine_weld
#print axioms Foundation.Rung0.SpectralRankDirected.sherman_morrison_causal_burg_precision_update
#print axioms Foundation.Rung0.SpectralRankDirected.tied_boundary_softmax_entropy_law
#print axioms Foundation.Rung0.SpectralRankDirected.module16_nonvacuity_witness
