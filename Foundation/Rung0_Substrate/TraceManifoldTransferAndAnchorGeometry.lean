/-
Rung 0 (substrate) — ADAPTIVE-EMA CURVATURE-SPIKE VARIANCE–BIAS LAW, AFFINE ANCHOR-RADIUS &
RANDOM-PROJECTOR FLOOR, BASE-SECTOR PROCRUSTES DOMINANCE & VARIANCE REDUCTION, COMPETING-BASIN
SHIFTED GOLDILOCKS ESCAPE, AND BLACK-BOX TRACE-MANIFOLD TRANSFER PREDICTIONS
(Wave 16-C formalization motivated by Wave 14 `CONV-017` empirical separations & failure boundaries
and `EXP-NEXT-12` Black-Box Geometric Intelligence Transfer hypotheses; rooted onto `MotherPrimitive`,
`ContinuousCurveFiberSymbolicTransport`, `CausalBurgShermanMorrison`,
`MetricCompatibilityAndShrinkage`, `ChiralStrategyAndGaugeComposition`, `PlatonicProcrustes`,
`SemanticManifoldBridge`, `BridgeLohe`, and `SpineSU2`).

WHAT THIS MODULE PROVES (5 kernel-checked `NodeMeta` theorems; all `.rooted`; zero `sorry`,
zero custom axioms):

1. **Adaptive-EMA Curvature-Spike Variance–Bias Law (`adaptive_ema_spike_variance_bias_law`,
   `.rooted` via genuine two-site `emaBondEnergy` on `MotherPrimitive.motherEnergy` &
   `procrustesBondCoupling : Coupling (Fin 2)` and `ContinuousCurveFiberSymbolicTransport.emaRaw`):**
   - **(a) Causal EMA impulse-response variance & strict monotone variance penalty:**
     From the causal first-order EMA weights `w_k = (1 - λ) λ^k` (`0 < λ < 1`), the finite-horizon
     squared-weight sum equals `emaFiniteVar λ T = emaVar λ * (1 - λ^(2*T))` where
     `emaVar λ = (1 - λ) / (1 + λ) > 0`, converging to `emaVar λ` as `T → ∞` (`HasSum` and
     `Tendsto`). For every `0 < λ_lo < λ_hi < 1`,
     `emaVar λ_lo - emaVar λ_hi = 2 * (λ_hi - λ_lo) / ((1 + λ_lo) * (1 + λ_hi)) > 0`, fixed `λ_hi`
     preserves the steady-state fixed point `emaPostSteadyMSE λ_hi λ_hi 0 σ_sq = emaVar λ_hi * σ_sq`,
     and under stationary variance `σ_sq > 0` (`Δ_sq = 0`), adaptive decay reduction `λ_hi → λ_lo`
     strictly worsens steady-state MSE, clean-prior one-step MSE, AND post-steady-state one-step MSE;
   - **(b) Exact persistent-shift crossover thresholds & optimal decay:**
     For `0 < λ_lo < λ_hi < 1` and arbitrary `Δ_sq, σ_sq : ℝ`:
     - Clean-prior one-step MSE `emaOneStepMSE λ Δ_sq σ_sq = λ^2 * Δ_sq + (1 - λ)^2 * σ_sq`:
       exact sharp iff `emaOneStepMSE λ_lo Δ_sq σ_sq < emaOneStepMSE λ_hi Δ_sq σ_sq ↔
       ((2 - λ_hi - λ_lo) / (λ_hi + λ_lo)) * σ_sq < Δ_sq`, with unique global minimizer
       `λ* = σ_sq / (Δ_sq + σ_sq)` whenever `0 ≤ Δ_sq, 0 < σ_sq`;
     - Post-steady-state one-step MSE
       `emaPostSteadyMSE λ_hi λ Δ_sq σ_sq = λ^2 * (Δ_sq + emaVar λ_hi * σ_sq) + (1 - λ)^2 * σ_sq`:
       exact sharp iff `emaPostSteadyMSE λ_hi λ_lo Δ_sq σ_sq < emaPostSteadyMSE λ_hi λ_hi Δ_sq σ_sq ↔
       ((2 * (1 - λ_lo)) / ((1 + λ_hi) * (λ_hi + λ_lo))) * σ_sq < Δ_sq`;
   - **(c) False-alarm mixture thresholds & genuine two-site `MotherPrimitive` gradient-step rooting:**
     For every `q : ℝ`, `emaMixtureMSE λ q Δ_sq σ_sq = emaOneStepMSE λ (q * Δ_sq) σ_sq` (and
     identically for `emaPostSteadyMixtureMSE`), yielding sharp braking thresholds in `q * Δ_sq`
     and explicit strict loss at `q = 0, σ_sq > 0`. On the genuine two-site bond potential
     `emaBondEnergy u x = (1/2)(‖x‖² + ‖u‖²) + motherEnergy (Kr procrustesBondCoupling) (procrustesConn 1) [u, x]`:
     - `emaBondEnergy u x = (1/2) ‖x - u‖²` with directional gradient `HasDerivAt (fun t => emaBondEnergy u (x + t • v)) (⟨x - u, v⟩) 0`;
     - one causal `emaRaw` step is literally a steepest-descent step of size `(1 - λ)` on `emaBondEnergy u`:
       `emaRaw λ b₀ (fun _ => u) 1 = b₀ - (1 - λ) • (b₀ - u)`;
     - symmetric 2-sign averaging of `2 * emaBondEnergy μ₁ (emaRaw λ μ₀ (fun _ => μ₁ ± ε) 1)` equals
       `emaOneStepMSE λ ‖μ₁ - μ₀‖² ‖ε‖²`, and 4-sign independent averaging of
       `2 * emaBondEnergy μ₁ (emaRaw λ (μ₀ ± η) (fun _ => μ₁ ± ε) 1)` (with `‖η‖² = emaVar λ_hi * ‖ε‖²`)
       equals `emaPostSteadyMSE λ_hi λ ‖μ₁ - μ₀‖² ‖ε‖²` identically.

2. **Affine Anchor-Radius & Orthonormal-Frame Random-Projector Floor Law
   (`affine_anchor_radius_and_random_projector_floor`, `.rooted` via `MotherPrimitive.motherEnergy`
   on `procrustesBondCoupling : Coupling (Fin 2)` and `ContinuousCurveFiberSymbolicTransport`):**
   For any ambient dimension `D`, orthogonal projector `P` (`IsOrthProjector P`), pair `(a, b)`
   with `m = pairMidpoint a b`, `d = pairHalfDiff a b`, and arbitrary estimated anchor `m_hat`:
   - **(a) Exact bidirectional reflection error identity & `MotherPrimitive` bond-energy weld:**
     Setting `T := affineReflect m_hat P` and `R_P := 1 - 2 • P` (`IsOrthogonal R_P`),
     `‖T a - b‖² = ‖T b - a‖²`,
     `‖T a - b‖² - ‖a - b‖² = 4 * ‖P (m - m_hat)‖² - 4 * ‖P d‖²`,
     exact zero-error iff `‖T a - b‖² = 0 ↔ P *ᵥ d = d ∧ P *ᵥ (m - m_hat) = 0`, AND exact
     `MotherPrimitive.motherEnergy` variation on the centered bond `(b - m_hat, a - m_hat)`:
     `E_mother(R_P; b - m_hat, a - m_hat) - E_mother(1; b - m_hat, a - m_hat) =
     2 * ‖P (m - m_hat)‖² - 2 * ‖P d‖²`;
   - **(b) Sharp critical anchor-accuracy iff (strict gain, break-even equality, & strict degradation)
     and shared static-anchor ensemble degradation:**
     `‖T a - b‖² < ‖a - b‖² ↔ ‖P (m - m_hat)‖² < ‖P d‖² ↔ E_mother(R_P) < E_mother(1)`,
     `‖T a - b‖² = ‖a - b‖² ↔ ‖P (m - m_hat)‖² = ‖P d‖²`, and
     `‖a - b‖² < ‖T a - b‖² ↔ ‖P d‖² < ‖P (m - m_hat)‖²`; across `k` pairs `(a i, b i)` sharing
     one static anchor `m_bar`, total error delta is `4 * ∑ i, ‖P (m_i - m_bar)‖² - 4 * ∑ i, ‖P d_i‖²`
     (strictly degrading iff `∑ i, ‖P d_i‖² < ∑ i, ‖P (m_i - m_bar)‖²`);
   - **(c) Exact isotropic & orthonormal-frame random rank-`r` / rank-`1` projector floor:**
     At true midpoint `m_hat = m`, any isotropic projector family `P_f : Fin M → Matrix (Fin D) (Fin D) ℝ`
     (`IsIsotropicProjFamily r P_f`) has exact average gain `(4 * r / D) * ‖d‖²` and exact average
     `MotherPrimitive.motherEnergy` reduction `-(2 * r / D) * ‖d‖²`. For ANY orthonormal basis
     `e : Fin D → Fin D → ℝ` (`0 < D`) and `r ≤ D`, the rank-1 projectors satisfy Parseval
     completeness `∑ i, P_i = 1`, the uniform family of all `Nat.choose D r` rank-`r` coordinate
     projectors satisfies the exported isotropy equation `(1 / choose D r) • ∑ S, P_S = (r / D) • 1`
     and `IsIsotropicProjFamily (r : ℝ)` (under reindexing `Fin (Nat.choose D r)`), giving average
     gain `(4 * r / D) * ‖d‖²` (`> 0` whenever `1 ≤ r` and `d ≠ 0`) and specializing at `r = 1` to
     `(1 / D) * ∑ i, ‖P_i d‖² = (1 / D) * ‖d‖²` and average gain `(4 / D) * ‖d‖² > 0`.

3. **Base-Sector Orthogonal Procrustes Dominance & Variance Reduction Law
   (`base_sector_procrustes_dominance_and_variance_reduction`, `.rooted` via
   `MotherPrimitive.motherEnergy` on `procrustesBondCoupling`, `PlatonicProcrustes`, and
   `MetricCompatibilityAndShrinkage.weightedCentroid`):**
   Given `p : Fin K → ℝ` (`∀ k, 0 < p k`, `∑ k, p k = 1`) and sector cross-moments
   `M : Fin K → Matrix (Fin D) (Fin D) ℝ` with pooled centroid `M_glob = weightedCentroid p M`:
   - **(a) Existence of sector-optimal Procrustes operators, exact dominance, sharp strict-gain iff,
     `MotherPrimitive.motherEnergy` Spine dominance, and paired-data Frobenius MSE reduction:**
     There always exists an orthogonal family `R_sec` maximizing `tr(Rᵀ * M k)` in every sector; for
     ANY such sector-optimal orthogonal family `R_sec` and ANY global `R_glob ∈ O(D)`,
     `tr(R_globᵀ * M_glob) = ∑ k, p k * tr(R_globᵀ * M k) ≤ ∑ k, p k * tr((R_sec k)ᵀ * M k)`,
     with strict `<` iff `∃ k, tr(R_globᵀ * M k) < tr((R_sec k)ᵀ * M k)`, mirrored identically by
     weighted `MotherPrimitive.motherEnergy` and (when `M k = V k * (U k)ᵀ`) by `2×` Frobenius MSE
     reduction;
   - **(b) Exact Frobenius variance decomposition:**
     `∑ k, p k * frobSq (M k - M_glob) = (∑ k, p k * frobSq (M k)) - frobSq M_glob ≥ 0`, equal to
     `(1 / 2) * ∑ k₁, ∑ k₂, p k₁ * p k₂ * frobSq (M k₁ - M k₂)`, and strictly positive iff
     `∃ k₁ k₂, M k₁ ≠ M k₂`;
   - **(c) Constructive `K = 2, D = 2` `SO(2)` opposite-sense rotation cancellation witness:**
     Two proper-rotation sectors `M 0 = J_rot ∈ SO(2)` and `M 1 = -J_rot ∈ SO(2)` (both `det = +1`,
     opposite rotation senses `±90°`) with `p = ![1/2, 1/2]` yield `M_glob = 0` so EVERY global
     orthogonal operator `R_glob ∈ O(2)` gets `0` alignment (`motherEnergy = 0`), while
     `R_sec k = M k ∈ SO(2)` achieves Procrustes-optimal alignment `2` (`motherEnergy = -2`) and
     exact Frobenius variance `2`.

4. **Multi-Attractor Competing-Basin Escape & Shifted Goldilocks Theorem
   (`competing_basin_shifted_goldilocks_escape`, `.rooted` via `MotherPrimitive.motherEnergy` &
   `BridgeLohe.loheRHS`, extending Wave 14-D `ContinuousCurveFiberSymbolicTransport.contrastive_trajectory_basin_separation`):**
   For competing-basin spherical energy
   `competingBasinEnergy w_err α_ctrl z_pos z_err z = -(1/2)(z_pos ⬝ᵥ z)² - ((w_err - α_ctrl)/2)(z_err ⬝ᵥ z)²`
   with unit `z_pos, z_err` and overlap `0 < c := z_pos ⬝ᵥ z_err < 1` (`s = √(1 - c²)`):
   - **(a) Exact reduction to Wave 14-D `contrastiveEnergy (α_ctrl - w_err)`, zero-rival reduction
     (`w_err = 0`), and genuinely new positive-only (`α_ctrl = 0`) global rival-basin capture theorem:**
     - When `w_err = 0`, `competingBasinEnergy 0 0 = posOnlyEnergy z_pos` has strictly negative
       geodesic derivative `HasDerivAt f0 (f0' θ) θ` (`f0' θ < 0`) on ALL of `[0, arccos c)`,
       `f0' (arccos c) = 0`, AND `z_pos` is the unique strict global spherical minimizer up to sign
       (`∀ z, z ⬝ᵥ z = 1 → z ≠ z_pos → z ≠ -z_pos → E(z_pos) < E(z)`);
     - When `0 ≤ w_err` and `α_ctrl = 0`: `z_err` has strictly negative energy `-(w_err + c²)/2 < 0`
       and strict global transverse stability (`g''(0) = w_err + c² > 0`), geodesic curvature at
       `z_err` is `f''(0) = w_err + 2c² - 1` (`> 0 ↔ 1 - 2c² < w_err`), target `z_pos` has slope
       `f'(arccos c) = w_err * c * s` (strictly `> 0` whenever `0 < w_err`), midpoint `m_unit`
       strictly beats `z_pos` iff `1 < w_err * (1 + 2c)`, and `E_comp(z_err) < E_comp(z_pos) ↔ 1 < w_err`;
     - **New global rival-basin capture law (`1 < w_err, α_ctrl = 0`):** midpoint slope
       `f'(arccos c / 2) = ((w_err - 1)/2) * s > 0` blocks escape, and there EXISTS `θ* ∈ (0, arccos c / 2)`
       strictly closer to `z_err` than `z_pos` (`⟨γ θ*, z_pos⟩ < ⟨γ θ*, z_err⟩`) with `f'(θ*) = 0`,
       strictly positive geodesic curvature `f''(θ*) > 0`, `E* := E_comp(γ θ*) < 0`, strict global
       transverse minimality, AND exact full-sphere quadratic decomposition for EVERY unit vector
       `z ∈ S^{D-1}`:
       `E_comp(z) - E_comp(γ θ*) = (-E*) * ‖z_⊥‖² + (1/2) * f''(θ*) * ⟨z, w*⟩² ≥ 0`,
       certifying `γ(θ*)` as the **unique strict global spherical minimizer (up to `±γ(θ*)`) on ALL
       of `S^{D-1}`**!
   - **(b) Shifted-Goldilocks corollaries of Wave 14-D under `α_eff := α_ctrl - w_err` plus new
     target transverse stability, full-arc `[0, arccos c)` downhill escape, & monotone overshoot bias:**
     Transfers Wave 14-D's Goldilocks window to `w_err + c² < α_ctrl < w_err + 1 / c²` (witnessed at
     `α_ctrl = w_err + 1`), adds full-interval `[0, arccos c)` downhill certification for `w_err ≤ α_ctrl`,
     strict global transverse stability iff at `z_pos` (`g_+''(0) = 1 - (α_ctrl - w_err) * c² > 0 ↔
     α_ctrl < w_err + 1 / c²`), and strict monotonicity of overshoot magnitude `|(w_err - α) * c * s|`
     for `w_err < α₁ < α₂`;
   - **(c) Dual Spine Rooting (direct corollaries of Wave 14-D at `α_eff := α_ctrl - w_err`):**
     Arbitrary-`D` `MotherPrimitive.motherEnergy` on `procrustesBondCoupling` and `ℍ ≅ S³ ≅ SU(2)`
     unique constrained spherical gradient `-t = BridgeLohe.loheRHS q (quatCompetingGrad ...)`.

5. **Quantitative Predictions for `EXP-NEXT-12` Black-Box Trace-Manifold Transfer
   (`blackbox_trace_manifold_transfer_predictions`, `.rooted` via `MotherPrimitive.motherEnergy`,
   `ChiralStrategyAndGaugeComposition`, and `CausalBurgSM` → `SpineSU2.su2Flow` + `BridgeLohe.loheRHS`):**
   - **(a) Gauge-invariant dual-teacher separability (`H1`, `MotherPrimitive` rooted):**
     For any `Z_A, Z_B : Matrix (Fin N) (Fin D) ℝ` and any `Q ∈ O(D)`:
     `(Z_A * Q) * (Z_A * Q)ᵀ = Z_A * Z_Aᵀ`, exact `O(D)` invariance of Gram distance, quantitative
     Procrustes lower bound `‖Z_A Z_Aᵀ - Z_B Z_Bᵀ‖_F ≤ (‖Z_A‖_F + ‖Z_B‖_F) * ‖Z_A Q - Z_B‖_F`,
     exact `MotherPrimitive.motherEnergy` Procrustes weld, and whenever `Z_A Z_Aᵀ ≠ Z_B Z_Bᵀ`,
     strictly positive infimum floor `0 < δ ≤ sInf { ‖Z_A Q - Z_B‖_F | Q ∈ O(D) }`;
   - **(b) Non-Abelian step-level holonomy lower bound (`H2` & `H5`, `MotherPrimitive` rooted in `b2`):**
     For any `A, B` and any commuting pair `U, V` (`U * V = V * U`):
     `‖[A, B]‖_F ≤ ‖AB - UV‖_F + ‖BA - VU‖_F`,
     `(1/2) ‖[A, B]‖_F ≤ max(‖AB - UV‖_F, ‖BA - VU‖_F)`, and
     `(1/2) ‖[A, B]‖_F² ≤ ‖AB - UV‖_F² + ‖BA - VU‖_F²` (with all six LHS/RHS strict positivity
     conclusions whenever `A * B ≠ B * A`); instantiated for ALL `D ≥ 3` via
     `A = gaugeRot01 D, B = gaugeRot12 D ∈ SO(D)` with exact commutator `frobSq (A * B - B * A) = 6`,
     minimax Abelian floor `√6 / 2` (sum-of-squares floor `3`), unique orthogonal Procrustes
     recovery of `A`, `B`, `A * B`, and `B * A` over `O(D)` (`tr(Rᵀ Q) ≤ D` with equality iff `R = Q`,
     and `frobSq (R * Z - Q * Z) = 0 ↔ R = Q` for every orthogonal probe frame `Z ∈ O(D)`), and
     `-1` vs `0` `MotherPrimitive.motherEnergy` gap;
   - **(c) D-optimal log-det submodular teacher-query dominance (`H6`, mathematics-grade via
     `CausalBurgSM` Sherman–Morrison theorems, plus `D = 4` `SpineSU2.su2Flow` + `BridgeLohe.loheRHS`
     post-query precision rooting via `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg`):**
     - **(c1)** For any nonempty finite prompt pool `Fin M` (`0 < M`), `S.PosDef`, and candidate vectors
       `x : Fin M → Fin D → ℝ`, every rank-1 update `S + vecMulVec (x i) (x i)` is `PosDef` with
       exact log-det gain `log det(S + x_i x_iᵀ) - log det S = logDetGain S (x i) ≥ 0` (`> 0 ↔ x i ≠ 0`),
       greedy D-optimal selection `i_star` satisfies `(1/M) * ∑ i, logDetGain S (x i) ≤ logDetGain S (x i_star)`
       with strict `<` iff `∃ i j, q i ≠ q j`, and querying `x j` obeys exact submodular diminishing
       returns `logDetGain S' (x i) ≤ logDetGain S (x i)` (strict `<` iff `x i ⬝ᵥ (S⁻¹ *ᵥ x j) ≠ 0`);
     - **(c2)** For `D = 4` and any selected query `j : Fin M` (in particular greedy `i_star`), the
       post-query precision `P' := smUpdate S⁻¹ (x j) = (S + vecMulVec (x j) (x j))⁻¹` is `PosDef`
       and directly feeds `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` to produce the
       exact `SpineSU2.su2Flow` + `BridgeLohe.loheRHS` constrained-gradient decomposition on `S³ ⊂ ℍ`
       (including the exact ridge-covariance formula when `S = G + ε • 1`, `G.PosSemidef`, `0 < ε`).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by
  Wave 14 (`CONV-017`, e.g., `H-W2.5`, `W4`, `W2-b`, `H-W5.2`) empirical findings and `EXP-NEXT-12`
  experimental hypotheses. No formal equivalence between these Lean definitions and any Python
  script, benchmark dataset, or neural network evaluation is claimed or proved here.
- **Theorem 1 scope:** Parts (a), (b), and (c1) formalize scalar first-order EMA variance-bias MSE
  (`emaVar`, `emaFiniteVar`, `emaOneStepMSE`, `emaPostSteadyMSE`, `emaMixtureMSE`,
  `emaPostSteadyMixtureMSE`); Part (c2) provides the `.rooted` Spine link by identifying one causal
  `emaRaw` step as steepest descent on the genuine two-site `MotherPrimitive.motherEnergy` bond
  potential `emaBondEnergy u x` and bridging both `emaOneStepMSE` (2-sign average) and
  `emaPostSteadyMSE` (4-sign independent-noise average) directly to `emaBondEnergy`. Non-stationary
  correlated-noise processes and online curvature estimators are not formalized here.
- **Theorem 2 scope:** Pure finite-dimensional Euclidean projection geometry on `Fin D → ℝ`,
  rooted via the exact centered-bond `MotherPrimitive.motherEnergy` variation of `1 - 2 • P`. The
  random rank-`r` floor is proved for arbitrary isotropic projector families (`IsIsotropicProjFamily`)
  and explicitly realized by the discrete uniform distribution over all `Nat.choose D r` coordinate
  subspaces of ANY orthonormal frame `{e_i}` (not continuous Haar measure over Grassmannians).
- **Theorem 3 scope:** Models population/sample sector cross-moment matrices `M k` with fixed known
  positive weights `p k`; finite-sample estimation variance of sector operators under small `n_k` is
  separately governed by `MetricCompatibilityAndShrinkage.two_stage_shrinkage_illusion_and_curvature_snr_threshold`.
- **Theorem 4 scope:** Models the 2-component quadratic spherical potential `competingBasinEnergy` on
  unit `z_pos, z_err` with `0 < c < 1`. Parts (b) and (c) are direct corollaries of Wave 14-D
  `ContinuousCurveFiberSymbolicTransport.contrastive_trajectory_basin_separation` under the
  substitution `α_eff := α_ctrl - w_err` (augmented with target transverse stability `g_pos`,
  full-arc `[0, arccos c)` downhill certification, and target-bias overshoot monotonicity), while
  Part (a)'s global rival-basin capture theorem for `1 < w_err` (certifying `γ(θ*)` as the unique
  strict global spherical minimizer up to `±` on ALL of `S^{D-1}` via exact orthogonal quadratic
  decomposition) is genuinely new. Part (c2)'s `BridgeLohe.loheRHS` rooting certifies the exact
  static constrained gradient on `S³ ⊂ ℍ` (no global ODE convergence theorem).
- **Theorem 5 scope:** Part (a) bounds the orthogonal Procrustes infimum over `O(D)` via exact Gram
  matrix separation with a `MotherPrimitive.motherEnergy` weld; Part (b1) is pure Frobenius matrix
  algebra while Part (b2) provides the constructive `SO(D)` (`D ≥ 3`) witness, unique orthogonal
  Procrustes recovery of `A`, `B`, `A * B`, and `B * A`, and `MotherPrimitive.motherEnergy` gap;
  Part (c1) is mathematics-grade linear algebra using `CausalBurgSM`'s Sherman–Morrison theorems
  (single-step greedy dominance and rank-1 submodularity; no multi-step `(1 - 1/e)` approximation
  theorem is claimed here), while Part (c2) roots the post-query `D = 4` precision
  `P' = smUpdate S⁻¹ (x j)` directly into `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg`
  (`SpineSU2.su2Flow` + `BridgeLohe.loheRHS`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.CausalBurgShermanMorrison
import Foundation.Rung0_Substrate.MetricCompatibilityAndShrinkage
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.ContinuousCurveFiberSymbolicTransport

namespace Foundation.Rung0.TraceManifoldTransferAndAnchorGeometry

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.CausalBurgSM
open Foundation.Rung0.MetricCompatibilityAndShrinkage
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.ContinuousCurveFiberSymbolicTransport
open Foundation.Rung0.SpectralLoheNystrom
open InnerProductSpace
open scoped BigOperators Matrix RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ============================================================================
    SHARED PRIVATE HELPERS (FROBENIUS, DOT PRODUCT, ORTHOGONALITY, MOTHER SPINE)
    ============================================================================ -/

section SharedHelpers

private lemma dotProduct_self_eq_zero_iff {D : ℕ} (v : Fin D → ℝ) :
    dotProduct v v = 0 ↔ v = 0 := by
  constructor
  · intro h
    ext i
    have hnn : ∀ j ∈ (Finset.univ : Finset (Fin D)), 0 ≤ v j * v j :=
      fun j _ => mul_self_nonneg (v j)
    have hzero := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hzero
  · intro h
    subst h
    simp [dotProduct]

private lemma dotProduct_self_pos_iff {D : ℕ} (v : Fin D → ℝ) :
    0 < dotProduct v v ↔ v ≠ 0 := by
  constructor
  · intro hpos hzero
    subst hzero
    simp [dotProduct] at hpos
  · intro hne
    rcases (dotProduct_self_nonneg v).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((dotProduct_self_eq_zero_iff v).mp heq.symm) hne

private lemma frobSq_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ frobSq X := by
  unfold frobSq
  exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobNorm_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ frobNorm X :=
  Real.sqrt_nonneg _

private lemma frobNorm_sq {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobNorm X ^ 2 = frobSq X :=
  Real.sq_sqrt (frobSq_nonneg X)

private lemma frobSq_eq_zero_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq X = 0 ↔ X = 0 := by
  constructor
  · intro h
    ext i j
    have hrow : ∀ r ∈ (Finset.univ : Finset (Fin m)), 0 ≤ ∑ c : Fin n, (X r c) ^ 2 :=
      fun r _ => Finset.sum_nonneg fun c _ => sq_nonneg _
    have hri := (Finset.sum_eq_zero_iff_of_nonneg hrow).mp h i (Finset.mem_univ i)
    have hcij := (Finset.sum_eq_zero_iff_of_nonneg (fun c _ => sq_nonneg (X i c))).mp hri j
      (Finset.mem_univ j)
    exact sq_eq_zero_iff.mp hcij
  · intro h
    subst h
    simp [frobSq]

private lemma frobSq_pos_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 < frobSq X ↔ X ≠ 0 := by
  constructor
  · intro hpos h0
    subst h0
    simp [frobSq] at hpos
  · intro hne
    rcases (frobSq_nonneg X).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((frobSq_eq_zero_iff X).mp heq.symm) hne

private lemma frobNorm_pos_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 < frobNorm X ↔ X ≠ 0 := by
  unfold frobNorm
  rw [Real.sqrt_pos, frobSq_pos_iff]

private lemma frobSq_transpose {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq Xᵀ = frobSq X := by
  unfold frobSq
  rw [Finset.sum_comm]
  rfl

private lemma frobNorm_transpose {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobNorm Xᵀ = frobNorm X := by
  unfold frobNorm
  rw [frobSq_transpose]

private lemma frobSq_neg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (-X) = frobSq X := by
  simp [frobSq]

private lemma frobNorm_neg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobNorm (-X) = frobNorm X := by
  unfold frobNorm
  rw [frobSq_neg]

private lemma frobInner_comm {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = frobInner B A := by
  unfold frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

private lemma frobInner_self {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A A = frobSq A := by
  unfold frobInner frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq _).symm

private lemma frobInner_sq_le {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    (frobInner A B) ^ 2 ≤ frobSq A * frobSq B := by
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq
    (Finset.univ : Finset (Fin m × Fin n))
    (fun p => A p.1 p.2) (fun p => B p.1 p.2)
  have hL : (∑ p : Fin m × Fin n, A p.1 p.2 * B p.1 p.2) = frobInner A B := by
    rw [Fintype.sum_prod_type]; rfl
  have hA : (∑ p : Fin m × Fin n, A p.1 p.2 ^ 2) = frobSq A := by
    rw [Fintype.sum_prod_type]; rfl
  have hB : (∑ p : Fin m × Fin n, B p.1 p.2 ^ 2) = frobSq B := by
    rw [Fintype.sum_prod_type]; rfl
  rw [hL, hA, hB] at hcs
  exact hcs

private lemma frobInner_le_mul_frobNorm {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B ≤ frobNorm A * frobNorm B := by
  have hsq : (frobInner A B) ^ 2 ≤ (frobNorm A * frobNorm B) ^ 2 := by
    rw [mul_pow, frobNorm_sq, frobNorm_sq]
    exact frobInner_sq_le A B
  have hnn : 0 ≤ frobNorm A * frobNorm B := mul_nonneg (frobNorm_nonneg A) (frobNorm_nonneg B)
  nlinarith

private lemma frobSq_add {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A + B) = frobSq A + 2 * frobInner A B + frobSq B := by
  unfold frobSq frobInner
  have hpt : ∀ i j, (A i j + B i j) ^ 2 = A i j ^ 2 + 2 * (A i j * B i j) + B i j ^ 2 :=
    fun _ _ => by ring
  simp only [Matrix.add_apply, hpt, Finset.sum_add_distrib, ← Finset.mul_sum]

private lemma frobSq_sub {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A - B) = frobSq A - 2 * frobInner A B + frobSq B := by
  unfold frobSq frobInner
  have hpt : ∀ i j, (A i j - B i j) ^ 2 = A i j ^ 2 - 2 * (A i j * B i j) + B i j ^ 2 :=
    fun _ _ => by ring
  simp only [Matrix.sub_apply, hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]

private lemma frobNorm_add_le {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobNorm (A + B) ≤ frobNorm A + frobNorm B := by
  have hsq : frobNorm (A + B) ^ 2 ≤ (frobNorm A + frobNorm B) ^ 2 := by
    rw [frobNorm_sq, frobSq_add]
    have h1 : (frobNorm A + frobNorm B) ^ 2 = frobSq A + 2 * (frobNorm A * frobNorm B) + frobSq B := by
      nlinarith [frobNorm_sq A, frobNorm_sq B]
    rw [h1]
    linarith [frobInner_le_mul_frobNorm A B]
  have hnn : 0 ≤ frobNorm A + frobNorm B := add_nonneg (frobNorm_nonneg A) (frobNorm_nonneg B)
  nlinarith [frobNorm_nonneg (A + B)]

private lemma frobNorm_sub_le {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobNorm (A - B) ≤ frobNorm A + frobNorm B := by
  rw [sub_eq_add_neg]
  calc frobNorm (A + -B) ≤ frobNorm A + frobNorm (-B) := frobNorm_add_le A (-B)
    _ = frobNorm A + frobNorm B := by rw [frobNorm_neg]

private lemma frobSq_mul_le {m k n : ℕ}
    (A : Matrix (Fin m) (Fin k) ℝ) (B : Matrix (Fin k) (Fin n) ℝ) :
    frobSq (A * B) ≤ frobSq A * frobSq B := by
  unfold frobSq
  calc ∑ i : Fin m, ∑ j : Fin n, ((A * B) i j) ^ 2
      ≤ ∑ i : Fin m, ∑ j : Fin n, (∑ r : Fin k, (A i r) ^ 2) * (∑ r : Fin k, (B r j) ^ 2) := by
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
        rw [Matrix.mul_apply]
        exact Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun r => A i r) (fun r => B r j)
    _ = (∑ i : Fin m, ∑ r : Fin k, (A i r) ^ 2) * (∑ j : Fin n, ∑ r : Fin k, (B r j) ^ 2) := by
        simp_rw [← Finset.mul_sum, ← Finset.sum_mul]
    _ = (∑ i : Fin m, ∑ r : Fin k, (A i r) ^ 2) * (∑ r : Fin k, ∑ j : Fin n, (B r j) ^ 2) := by
        rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ) (f := fun j r => (B r j) ^ 2)]

private lemma frobNorm_mul_le {m k n : ℕ}
    (A : Matrix (Fin m) (Fin k) ℝ) (B : Matrix (Fin k) (Fin n) ℝ) :
    frobNorm (A * B) ≤ frobNorm A * frobNorm B := by
  have hsq : frobNorm (A * B) ^ 2 ≤ (frobNorm A * frobNorm B) ^ 2 := by
    rw [mul_pow, frobNorm_sq, frobNorm_sq, frobNorm_sq]
    exact frobSq_mul_le A B
  have hnn : 0 ≤ frobNorm A * frobNorm B := mul_nonneg (frobNorm_nonneg A) (frobNorm_nonneg B)
  nlinarith [frobNorm_nonneg (A * B)]

private lemma isOrthogonal_transpose {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) : IsOrthogonal Qᵀ := by
  exact ⟨by simpa using hQ.2, by simpa using hQ.1⟩

private lemma frobSq_mul_orthogonal {N D : ℕ}
    (Z : Matrix (Fin N) (Fin D) ℝ) {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) : frobSq (Z * Q) = frobSq Z := by
  have h := frobSq_mul_transpose_orthogonal Z (isOrthogonal_transpose hQ)
  simpa using h

private lemma frobNorm_mul_orthogonal {N D : ℕ}
    (Z : Matrix (Fin N) (Fin D) ℝ) {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) : frobNorm (Z * Q) = frobNorm Z := by
  unfold frobNorm
  rw [frobSq_mul_orthogonal Z hQ]

private lemma vecMulVec_mulVec_apply {D : ℕ} (u v w : Fin D → ℝ) :
    Matrix.vecMulVec u v *ᵥ w = (dotProduct v w) • u := by
  funext i
  simp only [Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Pi.smul_apply, smul_eq_mul]
  have hpt : ∀ j : Fin D, u i * v j * w j = (v j * w j) * u i := fun j => by ring
  simp_rw [hpt, ← Finset.sum_mul]

private lemma vecMulVec_mul_vecMulVec_apply {D : ℕ} (a b c d : Fin D → ℝ) :
    Matrix.vecMulVec a b * Matrix.vecMulVec c d = (dotProduct b c) • Matrix.vecMulVec a d := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.smul_apply, smul_eq_mul, dotProduct]
  have hpt : ∀ k : Fin D, a i * b k * (c k * d j) = (b k * c k) * (a i * d j) := fun k => by ring
  simp_rw [hpt, ← Finset.sum_mul]

private lemma trace_colVec_eq_dot {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Mᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (M *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (M *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 M
  rw [hm.2, trace_colVec_eq_dot]

private lemma motherEnergy_mat_eq_neg_trace {D : ℕ} (R M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R)
        ![embedRectToComplex M, embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
      = -Matrix.trace (Rᵀ * M) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) M).1 R
  simpa using hm.2

private lemma dotProduct_mulVec_orthProjector {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProjector P) (u v : Fin D → ℝ) :
    dotProduct (P *ᵥ u) (P *ᵥ v) = dotProduct u (P *ᵥ v) := by
  calc dotProduct (P *ᵥ u) (P *ᵥ v)
      = dotProduct ((P *ᵥ v) ᵥ* P) u := by rw [dotProduct_comm, Matrix.dotProduct_mulVec]
    _ = dotProduct ((P *ᵥ v) ᵥ* Pᵀ) u := by rw [hP.1]
    _ = dotProduct (P *ᵥ (P *ᵥ v)) u := by rw [Matrix.vecMul_transpose]
    _ = dotProduct u (P *ᵥ v) := by rw [Matrix.mulVec_mulVec, hP.2, dotProduct_comm]

private lemma isOrthogonal_reflectOfProj {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProjector P) : IsOrthogonal (1 - (2 : ℝ) • P) := by
  have hsym : (1 - (2 : ℝ) • P)ᵀ = 1 - (2 : ℝ) • P := by
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_smul, hP.1]
  have hsq : (1 - (2 : ℝ) • P) * (1 - (2 : ℝ) • P) = 1 := by
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
      Matrix.smul_mul, Matrix.mul_smul, hP.2]
    ext i j
    simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  exact ⟨by rw [hsym]; exact hsq, by rw [hsym]; exact hsq⟩

end SharedHelpers

/-! ============================================================================
    SECTION 1 — ADAPTIVE-EMA CURVATURE-SPIKE VARIANCE–BIAS LAW (SPINE-ROOTED)
    ============================================================================ -/

section AdaptiveEMASpikeLaw

/-- Steady-state noise-variance multiplier of causal first-order EMA with decay `λ ∈ (0, 1)`:
`emaVar λ = (1 - λ) / (1 + λ) = ∑_{k=0}^∞ ((1 - λ) λ^k)²`. -/
noncomputable def emaVar (lam : ℝ) : ℝ :=
  (1 - lam) / (1 + lam)

/-- Finite-horizon sum of squared causal EMA impulse weights over lags `0 ≤ k < T`:
`∑_{k=0}^{T-1} ((1 - λ) λ^k)²`. -/
def emaFiniteVar (lam : ℝ) (T : ℕ) : ℝ :=
  ∑ k ∈ Finset.range T, ((1 - lam) * lam ^ k) ^ 2

/-- Clean-prior one-step EMA squared error under persistent shift squared magnitude `Δ_sq`
and observation noise variance `σ_sq`: `λ² Δ_sq + (1 - λ)² σ_sq`. -/
def emaOneStepMSE (lam Δ_sq σ_sq : ℝ) : ℝ :=
  lam ^ 2 * Δ_sq + (1 - lam) ^ 2 * σ_sq

/-- Post-steady-state one-step EMA squared error when entering with stationary EMA variance
`emaVar lam_hi * σ_sq`, applying decay `lam` on shift `Δ_sq` plus fresh noise `σ_sq`. -/
noncomputable def emaPostSteadyMSE (lam_hi lam Δ_sq σ_sq : ℝ) : ℝ :=
  lam ^ 2 * (Δ_sq + emaVar lam_hi * σ_sq) + (1 - lam) ^ 2 * σ_sq

/-- Expected one-step MSE at a curvature-spike trigger with true-shift probability `q`
(shift `Δ_sq`) and false-alarm probability `1 - q` (shift `0`). -/
def emaMixtureMSE (lam q Δ_sq σ_sq : ℝ) : ℝ :=
  q * emaOneStepMSE lam Δ_sq σ_sq + (1 - q) * emaOneStepMSE lam 0 σ_sq

/-- Post-steady-state expected one-step MSE under true-shift probability `q` and false-alarm
probability `1 - q`. -/
noncomputable def emaPostSteadyMixtureMSE (lam_hi lam q Δ_sq σ_sq : ℝ) : ℝ :=
  q * emaPostSteadyMSE lam_hi lam Δ_sq σ_sq + (1 - q) * emaPostSteadyMSE lam_hi lam 0 σ_sq

/-- Exact clean-prior shift-to-noise crossover multiplier `(2 - λ_hi - λ_lo) / (λ_hi + λ_lo)`. -/
noncomputable def emaOneStepShiftThreshold (lam_lo lam_hi : ℝ) : ℝ :=
  (2 - lam_hi - lam_lo) / (lam_hi + lam_lo)

/-- Exact post-steady-state shift-to-noise crossover multiplier
`2 (1 - λ_lo) / ((1 + λ_hi)(λ_hi + λ_lo))`. -/
noncomputable def emaPostSteadyShiftThreshold (lam_lo lam_hi : ℝ) : ℝ :=
  (2 * (1 - lam_lo)) / ((1 + lam_hi) * (lam_hi + lam_lo))

/-- Genuine two-site `MotherPrimitive` quadratic bond potential between distinct target `u`
and state `x` on `procrustesBondCoupling : Coupling (Fin 2)`:
`emaBondEnergy u x = (1/2) (‖x‖² + ‖u‖²) + motherEnergy (Kr procrustesBondCoupling) (procrustesConn 1) [u, x]`. -/
noncomputable def emaBondEnergy {D : ℕ} (u x : Fin D → ℝ) : ℝ :=
  (1 / 2 : ℝ) * (dotProduct x x + dotProduct u u) +
    motherEnergy (Spine.Kr procrustesBondCoupling)
      (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
      ![embedRectToComplex (colVec u), embedRectToComplex (colVec x)]

private lemma emaBondEnergy_eq_half_sq {D : ℕ} (u x : Fin D → ℝ) :
    emaBondEnergy u x = (1 / 2 : ℝ) * dotProduct (x - u) (x - u) := by
  unfold emaBondEnergy
  rw [motherEnergy_colVec_eq, Matrix.one_mulVec, sub_dotProduct, dotProduct_sub, dotProduct_sub,
    dotProduct_comm x u]
  ring

private lemma emaFiniteVar_closed_form {lam : ℝ} (h0 : 0 < lam) (h1 : lam < 1) (T : ℕ) :
    emaFiniteVar lam T = emaVar lam * (1 - lam ^ (2 * T)) := by
  have hsq_lt : lam ^ 2 < 1 := by nlinarith
  have hsq_ne : lam ^ 2 ≠ 1 := ne_of_lt hsq_lt
  have h1p : 1 + lam ≠ 0 := by linarith
  have h1m : 1 - lam ≠ 0 := by linarith
  unfold emaFiniteVar emaVar
  have hterm : ∀ k : ℕ, ((1 - lam) * lam ^ k) ^ 2 = (1 - lam) ^ 2 * (lam ^ 2) ^ k := fun k => by
    rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm k 2]
  simp_rw [hterm, ← Finset.mul_sum, geom_sum_eq hsq_ne]
  rw [← pow_mul]
  have hden : lam ^ 2 - 1 ≠ 0 := sub_ne_zero.mpr hsq_ne
  field_simp [hden, h1p]
  ring

private lemma emaFiniteVar_hasSum {lam : ℝ} (h0 : 0 < lam) (h1 : lam < 1) :
    HasSum (fun k : ℕ => ((1 - lam) * lam ^ k) ^ 2) (emaVar lam) := by
  have hsq_nn : 0 ≤ lam ^ 2 := sq_nonneg lam
  have hsq_lt : lam ^ 2 < 1 := by nlinarith
  have hgeom := (hasSum_geometric_of_lt_one hsq_nn hsq_lt).mul_left ((1 - lam) ^ 2)
  have hval : (1 - lam) ^ 2 * (1 - lam ^ 2)⁻¹ = emaVar lam := by
    unfold emaVar
    have h1p : 1 + lam ≠ 0 := by linarith
    have h1m2 : 1 - lam ^ 2 ≠ 0 := by nlinarith
    field_simp [h1p, h1m2]
    ring
  rw [hval] at hgeom
  refine hgeom.congr_fun fun k => ?_
  rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm k 2]

/-- **THEOREM 1 (ADAPTIVE-EMA CURVATURE-SPIKE VARIANCE–BIAS LAW & `MotherPrimitive` ROOTING).**
1. **(a) Causal impulse-response variance & strict monotone variance penalty:**
   For `0 < λ < 1`, `emaFiniteVar λ T = emaVar λ * (1 - λ^(2*T))` converges to `emaVar λ = (1 - λ)/(1 + λ) > 0`
   (`HasSum` and `Tendsto`); for any `0 < λ_lo < λ_hi < 1`,
   `emaVar λ_lo - emaVar λ_hi = 2 (λ_hi - λ_lo) / ((1 + λ_lo)(1 + λ_hi)) > 0`, fixed `λ_hi`
   preserves the steady-state fixed point `emaPostSteadyMSE λ_hi λ_hi 0 σ_sq = emaVar λ_hi * σ_sq`,
   and under stationary variance `σ_sq > 0` (`Δ_sq = 0`), braking `λ_hi → λ_lo` strictly worsens
   steady-state MSE, clean-prior one-step MSE, AND post-steady-state one-step MSE;
2. **(b) Exact persistent-shift crossover thresholds & unique optimal one-step decay:**
   For `0 < λ_lo < λ_hi < 1`:
   - `emaOneStepMSE λ_lo Δ_sq σ_sq < emaOneStepMSE λ_hi Δ_sq σ_sq ↔
     emaOneStepShiftThreshold λ_lo λ_hi * σ_sq < Δ_sq` (with strict positivity of the threshold,
     and unique global optimum `λ* = σ_sq / (Δ_sq + σ_sq)` when `0 ≤ Δ_sq, 0 < σ_sq`);
   - `emaPostSteadyMSE λ_hi λ_lo Δ_sq σ_sq < emaPostSteadyMSE λ_hi λ_hi Δ_sq σ_sq ↔
     emaPostSteadyShiftThreshold λ_lo λ_hi * σ_sq < Δ_sq` (strictly positive threshold);
3. **(c) False-alarm mixture thresholds & genuine two-site `MotherPrimitive` gradient-step rooting:**
   For any `q : ℝ`, `emaMixtureMSE λ q Δ_sq σ_sq = emaOneStepMSE λ (q * Δ_sq) σ_sq` (and
   identically for `emaPostSteadyMixtureMSE`), yielding sharp false-alarm braking thresholds in
   `q * Δ_sq` and explicit strict loss at `q = 0, σ_sq > 0`; on the genuine two-site bond potential
   `emaBondEnergy u x = (1/2)(‖x‖² + ‖u‖²) + motherEnergy (Kr procrustesBondCoupling) (procrustesConn 1) [u, x]`,
   proves `emaBondEnergy u x = (1/2)‖x - u‖²`, directional gradient `HasDerivAt (fun t => emaBondEnergy u (x + t • v)) (⟨x - u, v⟩) 0`,
   steepest-descent step identity `emaRaw λ b₀ (fun _ => u) 1 = b₀ - (1 - λ) • (b₀ - u)`,
   2-sign symmetric-noise rooting of `emaOneStepMSE`, AND 4-sign independent-noise rooting of
   `emaPostSteadyMSE` directly to `emaBondEnergy`. -/
theorem adaptive_ema_spike_variance_bias_law :
    -- (a) Causal impulse-response variance, fixed point, & strict monotone stationary penalty
    (∀ (lam : ℝ), 0 < lam → lam < 1 →
      0 < emaVar lam ∧
      (∀ T : ℕ, emaFiniteVar lam T = emaVar lam * (1 - lam ^ (2 * T))) ∧
      HasSum (fun k : ℕ => ((1 - lam) * lam ^ k) ^ 2) (emaVar lam) ∧
      Filter.Tendsto (emaFiniteVar lam) Filter.atTop (nhds (emaVar lam)) ∧
      (∀ σ_sq : ℝ, emaPostSteadyMSE lam lam 0 σ_sq = emaVar lam * σ_sq)) ∧
    (∀ (lam_lo lam_hi : ℝ), 0 < lam_lo → lam_lo < lam_hi → lam_hi < 1 →
      emaVar lam_lo - emaVar lam_hi
        = 2 * (lam_hi - lam_lo) / ((1 + lam_lo) * (1 + lam_hi)) ∧
      emaVar lam_hi < emaVar lam_lo ∧
      (∀ σ_sq : ℝ, 0 < σ_sq →
        0 < emaVar lam_lo * σ_sq - emaVar lam_hi * σ_sq ∧
        emaOneStepMSE lam_lo 0 σ_sq - emaOneStepMSE lam_hi 0 σ_sq
          = (lam_hi - lam_lo) * (2 - lam_hi - lam_lo) * σ_sq ∧
        0 < emaOneStepMSE lam_lo 0 σ_sq - emaOneStepMSE lam_hi 0 σ_sq ∧
        emaPostSteadyMSE lam_hi lam_lo 0 σ_sq - emaPostSteadyMSE lam_hi lam_hi 0 σ_sq
          = (2 * (1 - lam_lo) * (lam_hi - lam_lo) / (1 + lam_hi)) * σ_sq ∧
        0 < emaPostSteadyMSE lam_hi lam_lo 0 σ_sq - emaPostSteadyMSE lam_hi lam_hi 0 σ_sq)) ∧
    -- (b) Exact persistent-shift crossover thresholds & unique optimal one-step decay
    (∀ (lam_lo lam_hi Δ_sq σ_sq : ℝ), 0 < lam_lo → lam_lo < lam_hi → lam_hi < 1 →
      0 < emaOneStepShiftThreshold lam_lo lam_hi ∧
      emaOneStepMSE lam_hi Δ_sq σ_sq - emaOneStepMSE lam_lo Δ_sq σ_sq
        = (lam_hi - lam_lo) *
            ((lam_hi + lam_lo) * Δ_sq - (2 - lam_hi - lam_lo) * σ_sq) ∧
      (emaOneStepMSE lam_lo Δ_sq σ_sq < emaOneStepMSE lam_hi Δ_sq σ_sq
        ↔ emaOneStepShiftThreshold lam_lo lam_hi * σ_sq < Δ_sq) ∧
      0 < emaPostSteadyShiftThreshold lam_lo lam_hi ∧
      emaPostSteadyMSE lam_hi lam_hi Δ_sq σ_sq - emaPostSteadyMSE lam_hi lam_lo Δ_sq σ_sq
        = (lam_hi - lam_lo) *
            ((lam_hi + lam_lo) * Δ_sq - (2 * (1 - lam_lo) / (1 + lam_hi)) * σ_sq) ∧
      (emaPostSteadyMSE lam_hi lam_lo Δ_sq σ_sq < emaPostSteadyMSE lam_hi lam_hi Δ_sq σ_sq
        ↔ emaPostSteadyShiftThreshold lam_lo lam_hi * σ_sq < Δ_sq)) ∧
    (∀ (Δ_sq σ_sq : ℝ), 0 ≤ Δ_sq → 0 < σ_sq →
      let lam_star := σ_sq / (Δ_sq + σ_sq)
      0 < lam_star ∧ lam_star ≤ 1 ∧
      ∀ lam : ℝ,
        emaOneStepMSE lam Δ_sq σ_sq
          = (Δ_sq + σ_sq) * (lam - lam_star) ^ 2 + (Δ_sq * σ_sq) / (Δ_sq + σ_sq) ∧
        emaOneStepMSE lam_star Δ_sq σ_sq ≤ emaOneStepMSE lam Δ_sq σ_sq ∧
        (emaOneStepMSE lam_star Δ_sq σ_sq = emaOneStepMSE lam Δ_sq σ_sq ↔ lam = lam_star)) ∧
    -- (c1) False-alarm mixture thresholds & explicit q = 0 braking loss
    (∀ (lam_lo lam_hi q Δ_sq σ_sq : ℝ), 0 < lam_lo → lam_lo < lam_hi → lam_hi < 1 →
      (∀ lam : ℝ, emaMixtureMSE lam q Δ_sq σ_sq = emaOneStepMSE lam (q * Δ_sq) σ_sq) ∧
      (∀ lam : ℝ, emaPostSteadyMixtureMSE lam_hi lam q Δ_sq σ_sq
        = emaPostSteadyMSE lam_hi lam (q * Δ_sq) σ_sq) ∧
      (emaMixtureMSE lam_lo q Δ_sq σ_sq < emaMixtureMSE lam_hi q Δ_sq σ_sq
        ↔ emaOneStepShiftThreshold lam_lo lam_hi * σ_sq < q * Δ_sq) ∧
      (emaPostSteadyMixtureMSE lam_hi lam_lo q Δ_sq σ_sq
          < emaPostSteadyMixtureMSE lam_hi lam_hi q Δ_sq σ_sq
        ↔ emaPostSteadyShiftThreshold lam_lo lam_hi * σ_sq < q * Δ_sq) ∧
      (q = 0 → 0 < σ_sq →
        emaMixtureMSE lam_hi q Δ_sq σ_sq < emaMixtureMSE lam_lo q Δ_sq σ_sq ∧
        emaPostSteadyMixtureMSE lam_hi lam_hi q Δ_sq σ_sq
          < emaPostSteadyMixtureMSE lam_hi lam_lo q Δ_sq σ_sq)) ∧
    -- (c2) Genuine two-site MotherPrimitive bond-energy gradient-step rooting of emaRaw,
    --      emaOneStepMSE, and emaPostSteadyMSE
    (∀ {D : ℕ} (lam lam_hi : ℝ) (μ₀ μ₁ η ε : Fin D → ℝ),
      (∀ u x : Fin D → ℝ, emaBondEnergy u x = (1 / 2 : ℝ) * dotProduct (x - u) (x - u)) ∧
      (∀ u x v : Fin D → ℝ,
        HasDerivAt (fun t : ℝ => emaBondEnergy u (x + t • v)) (dotProduct (x - u) v) 0) ∧
      (∀ b₀ u : Fin D → ℝ, emaRaw lam b₀ (fun _ => u) 1 = b₀ - (1 - lam) • (b₀ - u)) ∧
      (emaBondEnergy μ₁ (emaRaw lam μ₀ (fun _ => μ₁ + ε) 1)
          + emaBondEnergy μ₁ (emaRaw lam μ₀ (fun _ => μ₁ - ε) 1)
        = emaOneStepMSE lam (dotProduct (μ₁ - μ₀) (μ₁ - μ₀)) (dotProduct ε ε)) ∧
      (dotProduct η η = emaVar lam_hi * dotProduct ε ε →
        (1 / 2 : ℝ) *
          (emaBondEnergy μ₁ (emaRaw lam (μ₀ + η) (fun _ => μ₁ + ε) 1) +
           emaBondEnergy μ₁ (emaRaw lam (μ₀ + η) (fun _ => μ₁ - ε) 1) +
           emaBondEnergy μ₁ (emaRaw lam (μ₀ - η) (fun _ => μ₁ + ε) 1) +
           emaBondEnergy μ₁ (emaRaw lam (μ₀ - η) (fun _ => μ₁ - ε) 1))
        = emaPostSteadyMSE lam_hi lam (dotProduct (μ₁ - μ₀) (μ₁ - μ₀)) (dotProduct ε ε))) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (a1) Impulse response variance, Tendsto, and steady-state fixed point
    intro lam h0 h1
    have hvar_pos : 0 < emaVar lam := by
      unfold emaVar
      exact div_pos (by linarith) (by linarith)
    have hclosed := emaFiniteVar_closed_form h0 h1
    have hsum := emaFiniteVar_hasSum h0 h1
    have htend : Filter.Tendsto (emaFiniteVar lam) Filter.atTop (nhds (emaVar lam)) := by
      have hsq_nn : 0 ≤ lam ^ 2 := sq_nonneg lam
      have hsq_lt : lam ^ 2 < 1 := by nlinarith
      have hpow : Filter.Tendsto (fun T : ℕ => (lam ^ 2) ^ T) Filter.atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one hsq_nn hsq_lt
      have hlin : Filter.Tendsto (fun T : ℕ => emaVar lam * (1 - (lam ^ 2) ^ T)) Filter.atTop
          (nhds (emaVar lam * (1 - 0))) :=
        tendsto_const_nhds.mul (tendsto_const_nhds.sub hpow)
      simp only [sub_zero, mul_one] at hlin
      refine hlin.congr fun T => ?_
      rw [hclosed T, ← pow_mul]
    have hfix : ∀ σ_sq : ℝ, emaPostSteadyMSE lam lam 0 σ_sq = emaVar lam * σ_sq := by
      intro σ_sq
      unfold emaPostSteadyMSE emaVar
      have h1p : 1 + lam ≠ 0 := by linarith
      field_simp [h1p]
      ring
    exact ⟨hvar_pos, hclosed, hsum, htend, hfix⟩
  · -- (a2) Strict monotone variance penalty
    intro lam_lo lam_hi h0 hlt h1
    have h1p_lo : 0 < 1 + lam_lo := by linarith
    have h1p_hi : 0 < 1 + lam_hi := by linarith
    have hdiff_var : emaVar lam_lo - emaVar lam_hi
        = 2 * (lam_hi - lam_lo) / ((1 + lam_lo) * (1 + lam_hi)) := by
      unfold emaVar
      field_simp [h1p_lo.ne', h1p_hi.ne']
      ring
    have hvar_lt : emaVar lam_hi < emaVar lam_lo := by
      have hpos : 0 < 2 * (lam_hi - lam_lo) / ((1 + lam_lo) * (1 + lam_hi)) :=
        div_pos (by linarith) (mul_pos h1p_lo h1p_hi)
      linarith
    refine ⟨hdiff_var, hvar_lt, fun σ_sq hσ => ?_⟩
    have hst_pos : 0 < emaVar lam_lo * σ_sq - emaVar lam_hi * σ_sq := by
      have : emaVar lam_lo * σ_sq - emaVar lam_hi * σ_sq = (emaVar lam_lo - emaVar lam_hi) * σ_sq := by ring
      rw [this]
      exact mul_pos (by linarith) hσ
    have h1s_eq : emaOneStepMSE lam_lo 0 σ_sq - emaOneStepMSE lam_hi 0 σ_sq
        = (lam_hi - lam_lo) * (2 - lam_hi - lam_lo) * σ_sq := by
      unfold emaOneStepMSE; ring
    have h1s_pos : 0 < emaOneStepMSE lam_lo 0 σ_sq - emaOneStepMSE lam_hi 0 σ_sq := by
      rw [h1s_eq]
      exact mul_pos (mul_pos (by linarith) (by linarith)) hσ
    have hps_eq : emaPostSteadyMSE lam_hi lam_lo 0 σ_sq - emaPostSteadyMSE lam_hi lam_hi 0 σ_sq
        = (2 * (1 - lam_lo) * (lam_hi - lam_lo) / (1 + lam_hi)) * σ_sq := by
      unfold emaPostSteadyMSE emaVar
      field_simp [h1p_hi.ne']
      ring
    have hps_pos : 0 < emaPostSteadyMSE lam_hi lam_lo 0 σ_sq - emaPostSteadyMSE lam_hi lam_hi 0 σ_sq := by
      rw [hps_eq]
      exact mul_pos (div_pos (by nlinarith) h1p_hi) hσ
    exact ⟨hst_pos, h1s_eq, h1s_pos, hps_eq, hps_pos⟩
  · -- (b1) Exact persistent-shift crossover thresholds
    intro lam_lo lam_hi Δ_sq σ_sq h0 hlt h1
    have hsum_pos : 0 < lam_hi + lam_lo := by linarith
    have hdiff_pos : 0 < lam_hi - lam_lo := by linarith
    have h1p_hi : 0 < 1 + lam_hi := by linarith
    have hthr1_pos : 0 < emaOneStepShiftThreshold lam_lo lam_hi := by
      unfold emaOneStepShiftThreshold
      exact div_pos (by linarith) hsum_pos
    have hdiff1 : emaOneStepMSE lam_hi Δ_sq σ_sq - emaOneStepMSE lam_lo Δ_sq σ_sq
        = (lam_hi - lam_lo) *
            ((lam_hi + lam_lo) * Δ_sq - (2 - lam_hi - lam_lo) * σ_sq) := by
      unfold emaOneStepMSE; ring
    have hiff1 : emaOneStepMSE lam_lo Δ_sq σ_sq < emaOneStepMSE lam_hi Δ_sq σ_sq
        ↔ emaOneStepShiftThreshold lam_lo lam_hi * σ_sq < Δ_sq := by
      unfold emaOneStepShiftThreshold
      rw [← sub_pos, hdiff1, mul_pos_iff_of_pos_left hdiff_pos, sub_pos]
      constructor
      · intro h
        rw [div_mul_eq_mul_div, div_lt_iff₀ hsum_pos]
        linarith
      · intro h
        rw [div_mul_eq_mul_div, div_lt_iff₀ hsum_pos] at h
        linarith
    have hthr2_pos : 0 < emaPostSteadyShiftThreshold lam_lo lam_hi := by
      unfold emaPostSteadyShiftThreshold
      exact div_pos (by linarith) (mul_pos h1p_hi hsum_pos)
    have hdiff2 : emaPostSteadyMSE lam_hi lam_hi Δ_sq σ_sq - emaPostSteadyMSE lam_hi lam_lo Δ_sq σ_sq
        = (lam_hi - lam_lo) *
            ((lam_hi + lam_lo) * Δ_sq - (2 * (1 - lam_lo) / (1 + lam_hi)) * σ_sq) := by
      unfold emaPostSteadyMSE emaVar
      field_simp [h1p_hi.ne']
      ring
    have hiff2 : emaPostSteadyMSE lam_hi lam_lo Δ_sq σ_sq < emaPostSteadyMSE lam_hi lam_hi Δ_sq σ_sq
        ↔ emaPostSteadyShiftThreshold lam_lo lam_hi * σ_sq < Δ_sq := by
      unfold emaPostSteadyShiftThreshold
      rw [← sub_pos, hdiff2, mul_pos_iff_of_pos_left hdiff_pos, sub_pos]
      have hden_pos : 0 < (1 + lam_hi) * (lam_hi + lam_lo) := mul_pos h1p_hi hsum_pos
      constructor
      · intro h
        rw [div_mul_eq_mul_div, div_lt_iff₀ hden_pos]
        rw [div_mul_eq_mul_div, div_lt_iff₀ h1p_hi] at h
        linarith
      · intro h
        rw [div_mul_eq_mul_div, div_lt_iff₀ hden_pos] at h
        rw [div_mul_eq_mul_div, div_lt_iff₀ h1p_hi]
        linarith
    exact ⟨hthr1_pos, hdiff1, hiff1, hthr2_pos, hdiff2, hiff2⟩
  · -- (b2) Unique optimal one-step decay
    intro Δ_sq σ_sq hΔ hσ
    dsimp only
    have hsum_pos : 0 < Δ_sq + σ_sq := by linarith
    refine ⟨div_pos hσ hsum_pos, (div_le_one hsum_pos).mpr (by linarith), fun lam => ?_⟩
    have hcomp : emaOneStepMSE lam Δ_sq σ_sq
        = (Δ_sq + σ_sq) * (lam - σ_sq / (Δ_sq + σ_sq)) ^ 2 + (Δ_sq * σ_sq) / (Δ_sq + σ_sq) := by
      unfold emaOneStepMSE
      field_simp [hsum_pos.ne']
      ring
    have hopt : emaOneStepMSE (σ_sq / (Δ_sq + σ_sq)) Δ_sq σ_sq = (Δ_sq * σ_sq) / (Δ_sq + σ_sq) := by
      unfold emaOneStepMSE
      field_simp [hsum_pos.ne']
      ring
    have hle : emaOneStepMSE (σ_sq / (Δ_sq + σ_sq)) Δ_sq σ_sq ≤ emaOneStepMSE lam Δ_sq σ_sq := by
      rw [hcomp, hopt]
      nlinarith [sq_nonneg (lam - σ_sq / (Δ_sq + σ_sq))]
    have heq : emaOneStepMSE (σ_sq / (Δ_sq + σ_sq)) Δ_sq σ_sq = emaOneStepMSE lam Δ_sq σ_sq
        ↔ lam = σ_sq / (Δ_sq + σ_sq) := by
      rw [hcomp, hopt]
      constructor
      · intro h
        have h0 : (Δ_sq + σ_sq) * (lam - σ_sq / (Δ_sq + σ_sq)) ^ 2 = 0 := by linarith
        rcases mul_eq_zero.mp h0 with hbad | hsq0
        · linarith
        · exact sub_eq_zero.mp (sq_eq_zero_iff.mp hsq0)
      · intro h; rw [h]; ring
    exact ⟨hcomp, hle, heq⟩
  · -- (c1) False-alarm mixture thresholds
    intro lam_lo lam_hi q Δ_sq σ_sq h0 hlt h1
    have hmix1 : ∀ lam : ℝ, emaMixtureMSE lam q Δ_sq σ_sq = emaOneStepMSE lam (q * Δ_sq) σ_sq := by
      intro lam; unfold emaMixtureMSE emaOneStepMSE; ring
    have hmix2 : ∀ lam : ℝ, emaPostSteadyMixtureMSE lam_hi lam q Δ_sq σ_sq
        = emaPostSteadyMSE lam_hi lam (q * Δ_sq) σ_sq := by
      intro lam; unfold emaPostSteadyMixtureMSE emaPostSteadyMSE; ring
    have hsum_pos : 0 < lam_hi + lam_lo := by linarith
    have hdiff_pos : 0 < lam_hi - lam_lo := by linarith
    have h1p_hi : 0 < 1 + lam_hi := by linarith
    refine ⟨hmix1, hmix2, ?_, ?_, ?_⟩
    · rw [hmix1 lam_lo, hmix1 lam_hi]
      unfold emaOneStepShiftThreshold
      have hdiff1 : emaOneStepMSE lam_hi (q * Δ_sq) σ_sq - emaOneStepMSE lam_lo (q * Δ_sq) σ_sq
          = (lam_hi - lam_lo) *
              ((lam_hi + lam_lo) * (q * Δ_sq) - (2 - lam_hi - lam_lo) * σ_sq) := by
        unfold emaOneStepMSE; ring
      rw [← sub_pos, hdiff1, mul_pos_iff_of_pos_left hdiff_pos, sub_pos, div_mul_eq_mul_div,
        div_lt_iff₀ hsum_pos]
      constructor <;> intro h <;> linarith
    · rw [hmix2 lam_lo, hmix2 lam_hi]
      unfold emaPostSteadyShiftThreshold
      have hdiff2 : emaPostSteadyMSE lam_hi lam_hi (q * Δ_sq) σ_sq
            - emaPostSteadyMSE lam_hi lam_lo (q * Δ_sq) σ_sq
          = (lam_hi - lam_lo) *
              ((lam_hi + lam_lo) * (q * Δ_sq) - (2 * (1 - lam_lo) / (1 + lam_hi)) * σ_sq) := by
        unfold emaPostSteadyMSE emaVar
        field_simp [h1p_hi.ne']
        ring
      have hden_pos : 0 < (1 + lam_hi) * (lam_hi + lam_lo) := mul_pos h1p_hi hsum_pos
      rw [← sub_pos, hdiff2, mul_pos_iff_of_pos_left hdiff_pos, sub_pos,
        div_mul_eq_mul_div, div_mul_eq_mul_div, div_lt_iff₀ h1p_hi, div_lt_iff₀ hden_pos]
      constructor <;> intro h <;> linarith
    · intro hq0 hσ
      rw [hmix1 lam_hi, hmix1 lam_lo, hmix2 lam_hi, hmix2 lam_lo, hq0, zero_mul]
      constructor
      · have h1s : emaOneStepMSE lam_lo 0 σ_sq - emaOneStepMSE lam_hi 0 σ_sq
            = (lam_hi - lam_lo) * (2 - lam_hi - lam_lo) * σ_sq := by
          unfold emaOneStepMSE; ring
        have hpos : 0 < (lam_hi - lam_lo) * (2 - lam_hi - lam_lo) * σ_sq :=
          mul_pos (mul_pos hdiff_pos (by linarith)) hσ
        linarith
      · have hps : emaPostSteadyMSE lam_hi lam_lo 0 σ_sq - emaPostSteadyMSE lam_hi lam_hi 0 σ_sq
            = (2 * (1 - lam_lo) * (lam_hi - lam_lo) / (1 + lam_hi)) * σ_sq := by
          unfold emaPostSteadyMSE emaVar
          field_simp [h1p_hi.ne']
          ring
        have hpos : 0 < (2 * (1 - lam_lo) * (lam_hi - lam_lo) / (1 + lam_hi)) * σ_sq :=
          mul_pos (div_pos (by nlinarith) h1p_hi) hσ
        linarith
  · -- (c2) Genuine two-site MotherPrimitive bond-energy gradient-step rooting
    intro D lam lam_hi μ₀ μ₁ η ε
    have hgrad : ∀ u x v : Fin D → ℝ,
        HasDerivAt (fun t : ℝ => emaBondEnergy u (x + t • v)) (dotProduct (x - u) v) 0 := by
      intro u x v
      have hquad : (fun t : ℝ => emaBondEnergy u (x + t • v))
          = fun t : ℝ =>
              (1 / 2 : ℝ) * dotProduct (x - u) (x - u)
                + t * dotProduct (x - u) v
                + (1 / 2 : ℝ) * (t ^ 2 * dotProduct v v) := by
        funext t
        rw [emaBondEnergy_eq_half_sq]
        have hsub : x + t • v - u = (x - u) + t • v := by abel
        rw [hsub, add_dotProduct, dotProduct_add, dotProduct_add,
          smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
          smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
          dotProduct_comm v (x - u)]
        ring
      rw [hquad]
      have hd1 : HasDerivAt (fun t : ℝ => (1 / 2 : ℝ) * dotProduct (x - u) (x - u)
            + t * dotProduct (x - u) v) (dotProduct (x - u) v) 0 := by
        have := ((hasDerivAt_id (0 : ℝ)).mul_const (dotProduct (x - u) v)).const_add
          ((1 / 2 : ℝ) * dotProduct (x - u) (x - u))
        simpa using this
      have hd2 : HasDerivAt (fun t : ℝ => (1 / 2 : ℝ) * (t ^ 2 * dotProduct v v)) 0 0 := by
        have := (((hasDerivAt_pow 2 (0 : ℝ)).mul_const (dotProduct v v)).const_mul (1 / 2 : ℝ))
        simpa using this
      have hadd := hd1.fun_add hd2
      simpa using hadd
    have hstep : ∀ b₀ u : Fin D → ℝ,
        emaRaw lam b₀ (fun _ => u) 1 = b₀ - (1 - lam) • (b₀ - u) := by
      intro b₀ u; ext i; simp [emaRaw]; ring
    have h1step :
        emaBondEnergy μ₁ (emaRaw lam μ₀ (fun _ => μ₁ + ε) 1)
          + emaBondEnergy μ₁ (emaRaw lam μ₀ (fun _ => μ₁ - ε) 1)
        = emaOneStepMSE lam (dotProduct (μ₁ - μ₀) (μ₁ - μ₀)) (dotProduct ε ε) := by
      rw [emaBondEnergy_eq_half_sq, emaBondEnergy_eq_half_sq]
      have hep : emaRaw lam μ₀ (fun _ => μ₁ + ε) 1 - μ₁ = (-lam) • (μ₁ - μ₀) + (1 - lam) • ε := by
        ext i; simp [emaRaw]; ring
      have hem : emaRaw lam μ₀ (fun _ => μ₁ - ε) 1 - μ₁ = (-lam) • (μ₁ - μ₀) - (1 - lam) • ε := by
        ext i; simp [emaRaw]; ring
      rw [hep, hem]
      unfold emaOneStepMSE
      rw [add_dotProduct, dotProduct_add, dotProduct_add,
        sub_dotProduct, dotProduct_sub, dotProduct_sub]
      simp only [smul_dotProduct, dotProduct_smul, smul_eq_mul, dotProduct_comm ε (μ₁ - μ₀)]
      ring
    have h4step :
        dotProduct η η = emaVar lam_hi * dotProduct ε ε →
        (1 / 2 : ℝ) *
          (emaBondEnergy μ₁ (emaRaw lam (μ₀ + η) (fun _ => μ₁ + ε) 1) +
           emaBondEnergy μ₁ (emaRaw lam (μ₀ + η) (fun _ => μ₁ - ε) 1) +
           emaBondEnergy μ₁ (emaRaw lam (μ₀ - η) (fun _ => μ₁ + ε) 1) +
           emaBondEnergy μ₁ (emaRaw lam (μ₀ - η) (fun _ => μ₁ - ε) 1))
        = emaPostSteadyMSE lam_hi lam (dotProduct (μ₁ - μ₀) (μ₁ - μ₀)) (dotProduct ε ε) := by
      intro hη
      rw [emaBondEnergy_eq_half_sq, emaBondEnergy_eq_half_sq,
        emaBondEnergy_eq_half_sq, emaBondEnergy_eq_half_sq]
      have hpp : emaRaw lam (μ₀ + η) (fun _ => μ₁ + ε) 1 - μ₁
          = ((-lam) • (μ₁ - μ₀) + lam • η) + (1 - lam) • ε := by ext i; simp [emaRaw]; ring
      have hpm : emaRaw lam (μ₀ + η) (fun _ => μ₁ - ε) 1 - μ₁
          = ((-lam) • (μ₁ - μ₀) + lam • η) - (1 - lam) • ε := by ext i; simp [emaRaw]; ring
      have hmp : emaRaw lam (μ₀ - η) (fun _ => μ₁ + ε) 1 - μ₁
          = ((-lam) • (μ₁ - μ₀) - lam • η) + (1 - lam) • ε := by ext i; simp [emaRaw]; ring
      have hmm : emaRaw lam (μ₀ - η) (fun _ => μ₁ - ε) 1 - μ₁
          = ((-lam) • (μ₁ - μ₀) - lam • η) - (1 - lam) • ε := by ext i; simp [emaRaw]; ring
      rw [hpp, hpm, hmp, hmm]
      have hpair : ∀ a b : Fin D → ℝ,
          dotProduct (a + b) (a + b) + dotProduct (a - b) (a - b)
            = 2 * dotProduct a a + 2 * dotProduct b b := by
        intro a b
        rw [add_dotProduct, dotProduct_add, dotProduct_add,
          sub_dotProduct, dotProduct_sub, dotProduct_sub, dotProduct_comm b a]
        ring
      have h12 := hpair ((-lam) • (μ₁ - μ₀) + lam • η) ((1 - lam) • ε)
      have h34 := hpair ((-lam) • (μ₁ - μ₀) - lam • η) ((1 - lam) • ε)
      have hηp := hpair ((-lam) • (μ₁ - μ₀)) (lam • η)
      unfold emaPostSteadyMSE
      rw [← hη]
      have hsm1 : dotProduct ((-lam) • (μ₁ - μ₀)) ((-lam) • (μ₁ - μ₀))
          = lam ^ 2 * dotProduct (μ₁ - μ₀) (μ₁ - μ₀) := by
        simp [smul_dotProduct, dotProduct_smul]; ring
      have hsm2 : dotProduct (lam • η) (lam • η) = lam ^ 2 * dotProduct η η := by
        simp [smul_dotProduct, dotProduct_smul]; ring
      have hsm3 : dotProduct ((1 - lam) • ε) ((1 - lam) • ε) = (1 - lam) ^ 2 * dotProduct ε ε := by
        simp [smul_dotProduct, dotProduct_smul]; ring
      linarith
    exact ⟨emaBondEnergy_eq_half_sq, hgrad, hstep, h1step, h4step⟩

end AdaptiveEMASpikeLaw

/-! ============================================================================
    SECTION 2 — AFFINE ANCHOR-RADIUS & RANDOM-PROJECTOR FLOOR (SPINE-ROOTED)
    ============================================================================ -/

section AffineAnchorRadiusAndFloor

/-- Squared-error reduction ("gain") of `affineReflect m_hat P` over `delete_only` (`R = I`)
on an antonym pair `(a, b)`: `‖a - b‖² - ‖affineReflect m_hat P a - b‖²`. -/
def affineReflectGain {D : ℕ} (m_hat : Fin D → ℝ) (P : Matrix (Fin D) (Fin D) ℝ)
    (a b : Fin D → ℝ) : ℝ :=
  dotProduct (a - b) (a - b) -
    dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)

/-- Coordinate-subspace projector `∑ i ∈ S, e_i e_iᵀ` associated with a subset `S` of a frame `e`. -/
def subsetFrameProjector {D : ℕ} (e : Fin D → Fin D → ℝ) (S : Finset (Fin D)) :
    Matrix (Fin D) (Fin D) ℝ :=
  ∑ i ∈ S, Matrix.vecMulVec (e i) (e i)

/-- Isotropic finite projector family predicate: each `P_f j` is an orthogonal projector and the
uniform average equals `(r / D) • 1`. -/
def IsIsotropicProjFamily {M D : ℕ} (r : ℝ)
    (P_f : Fin M → Matrix (Fin D) (Fin D) ℝ) : Prop :=
  (∀ j : Fin M, IsOrthProjector (P_f j)) ∧
    (1 / (M : ℝ)) • ∑ j : Fin M, P_f j = (r / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)

private lemma orthBasis_completeness {D : ℕ} {e : Fin D → Fin D → ℝ}
    (he : ∀ i j : Fin D, dotProduct (e i) (e j) = if i = j then 1 else 0) :
    ∑ i : Fin D, Matrix.vecMulVec (e i) (e i) = (1 : Matrix (Fin D) (Fin D) ℝ) := by
  let E : Matrix (Fin D) (Fin D) ℝ := Matrix.of fun r i => e i r
  have hEtE : Eᵀ * E = 1 := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, E, Matrix.of_apply, Matrix.one_apply]
    simpa [dotProduct] using he i j
  have hEEt : E * Eᵀ = 1 := mul_eq_one_comm.mp hEtE
  ext r s
  have hrs := congrArg (fun M : Matrix (Fin D) (Fin D) ℝ => M r s) hEEt
  simpa [Matrix.mul_apply, Matrix.transpose_apply, E, Matrix.of_apply,
    Matrix.sum_apply, Matrix.vecMulVec_apply] using hrs

private lemma subsetFrameProjector_props {D : ℕ} {e : Fin D → Fin D → ℝ}
    (he : ∀ i j : Fin D, dotProduct (e i) (e j) = if i = j then 1 else 0)
    (S : Finset (Fin D)) :
    IsOrthProjector (subsetFrameProjector e S) ∧
    Matrix.trace (subsetFrameProjector e S) = (S.card : ℝ) ∧
    ∀ d : Fin D → ℝ,
      dotProduct (subsetFrameProjector e S *ᵥ d) (subsetFrameProjector e S *ᵥ d)
        = ∑ i ∈ S, (dotProduct (e i) d) ^ 2 := by
  have hsym : (subsetFrameProjector e S)ᵀ = subsetFrameProjector e S := by
    ext a b
    simp only [subsetFrameProjector, Matrix.transpose_apply, Matrix.sum_apply,
      Matrix.vecMulVec_apply]
    exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  have hidem : subsetFrameProjector e S * subsetFrameProjector e S = subsetFrameProjector e S := by
    unfold subsetFrameProjector
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mul_sum, Finset.sum_eq_single i]
    · rw [vecMulVec_mul_vecMulVec_apply, he i i]
      simp
    · intro j _ hji
      rw [vecMulVec_mul_vecMulVec_apply, he i j]
      simp [hji.symm]
    · intro hm; exact absurd hi hm
  have htr : Matrix.trace (subsetFrameProjector e S) = (S.card : ℝ) := by
    unfold subsetFrameProjector
    rw [Matrix.trace_sum]
    have hterm : ∀ i ∈ S, Matrix.trace (Matrix.vecMulVec (e i) (e i)) = 1 := by
      intro i _
      have h1 : Matrix.trace (Matrix.vecMulVec (e i) (e i)) = dotProduct (e i) (e i) := by
        simp [Matrix.trace, Matrix.diag_apply, Matrix.vecMulVec_apply, dotProduct]
      rw [h1, he i i]
      simp
    rw [Finset.sum_congr rfl hterm, Finset.sum_const, nsmul_eq_mul, mul_one]
  refine ⟨⟨hsym, hidem⟩, htr, fun d => ?_⟩
  rw [dotProduct_mulVec_orthProjector ⟨hsym, hidem⟩]
  unfold subsetFrameProjector
  rw [Matrix.sum_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [vecMulVec_mulVec_apply, dotProduct_smul, smul_eq_mul, dotProduct_comm d (e i), sq]

private lemma card_powersetCard_mem {D r : ℕ} (i : Fin D) (hr : 1 ≤ r) :
    ((Finset.powersetCard r (Finset.univ : Finset (Fin D))).filter (fun S => i ∈ S)).card
      = Nat.choose (D - 1) (r - 1) := by
  have hbij :
      ((Finset.powersetCard r (Finset.univ : Finset (Fin D))).filter (fun S => i ∈ S)).card
        = (Finset.powersetCard (r - 1) ((Finset.univ : Finset (Fin D)).erase i)).card := by
    refine Finset.card_bij (fun S _ => S.erase i) ?_ ?_ ?_
    · intro S hS
      simp only [Finset.mem_filter, Finset.mem_powersetCard] at hS
      rw [Finset.mem_powersetCard]
      refine ⟨?_, ?_⟩
      · intro x hx
        exact Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hx).1, Finset.mem_univ x⟩
      · rw [Finset.card_erase_of_mem hS.2, hS.1.2]
    · intro S₁ hS₁ S₂ hS₂ heq
      simp only [Finset.mem_filter] at hS₁ hS₂
      rw [← Finset.insert_erase hS₁.2, ← Finset.insert_erase hS₂.2, heq]
    · intro T hT
      rw [Finset.mem_powersetCard] at hT
      have hiT : i ∉ T := fun him => (Finset.mem_erase.mp (hT.1 him)).1 rfl
      refine ⟨insert i T, ?_, Finset.erase_insert hiT⟩
      simp only [Finset.mem_filter, Finset.mem_powersetCard]
      refine ⟨⟨Finset.subset_univ _, ?_⟩, Finset.mem_insert_self i T⟩
      rw [Finset.card_insert_of_notMem hiT, hT.2]
      omega
  rw [hbij, Finset.card_powersetCard, Finset.card_erase_of_mem (Finset.mem_univ i),
    Finset.card_univ, Fintype.card_fin]

private lemma powersetCard_projector_isotropy {D r : ℕ} (hD : 0 < D) (hr : r ≤ D)
    {e : Fin D → Fin D → ℝ}
    (he : ∀ i j : Fin D, dotProduct (e i) (e j) = if i = j then 1 else 0) :
    (1 / (Nat.choose D r : ℝ)) •
        ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)), subsetFrameProjector e S
      = ((r : ℝ) / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
  have hch_pos : (0 : ℝ) < (Nat.choose D r : ℝ) := Nat.cast_pos.mpr (Nat.choose_pos hr)
  have hD_pos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
  by_cases hr0 : r = 0
  · subst hr0
    simp [subsetFrameProjector]
  · have hr1 : 1 ≤ r := Nat.pos_of_ne_zero hr0
    have hsum_swap :
        ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)), subsetFrameProjector e S
          = (Nat.choose (D - 1) (r - 1) : ℝ) •
              ∑ i : Fin D, Matrix.vecMulVec (e i) (e i) := by
      unfold subsetFrameProjector
      have hcomm :
          ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
              ∑ i ∈ S, Matrix.vecMulVec (e i) (e i)
            = ∑ i : Fin D,
                ∑ S ∈ (Finset.powersetCard r (Finset.univ : Finset (Fin D))).filter (fun S => i ∈ S),
                  Matrix.vecMulVec (e i) (e i) := by
        have hfilt : ∀ S : Finset (Fin D),
            ∑ i ∈ S, Matrix.vecMulVec (e i) (e i)
              = ∑ i : Fin D, if i ∈ S then Matrix.vecMulVec (e i) (e i) else 0 := by
          intro S
          rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
        simp_rw [hfilt]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.sum_filter]
      rw [hcomm, Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_const, card_powersetCard_mem i hr1, Nat.cast_smul_eq_nsmul]
    rw [hsum_swap, orthBasis_completeness he, smul_smul]
    congr 1
    have hnat : D * Nat.choose (D - 1) (r - 1) = Nat.choose D r * r := by
      have h := Nat.add_one_mul_choose_eq (D - 1) (r - 1)
      have hD1 : D - 1 + 1 = D := by omega
      have hr1' : r - 1 + 1 = r := by omega
      rw [hD1, hr1'] at h
      exact h
    have hreal : (D : ℝ) * (Nat.choose (D - 1) (r - 1) : ℝ) = (Nat.choose D r : ℝ) * (r : ℝ) := by
      exact_mod_cast hnat
    field_simp [hch_pos.ne', hD_pos.ne']
    linarith

private lemma affineReflect_error_identity {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ)
    (hP : IsOrthProjector P) (a b m_hat : Fin D → ℝ) :
    let m := pairMidpoint a b
    let d := pairHalfDiff a b
    let R_P := (1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P
    dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
      = 4 * dotProduct ((1 - P) *ᵥ d) ((1 - P) *ᵥ d)
          + 4 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat)) ∧
    dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
      - dotProduct (a - b) (a - b)
      = 4 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))
          - 4 * dotProduct (P *ᵥ d) (P *ᵥ d) ∧
    dotProduct (affineReflect m_hat P b - a) (affineReflect m_hat P b - a)
      = dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b) ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) R_P)
        ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
      - motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
          ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
      = 2 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))
          - 2 * dotProduct (P *ᵥ d) (P *ᵥ d) := by
  dsimp only
  set m := pairMidpoint a b
  set d := pairHalfDiff a b
  set R_P := (1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P
  have ha_eq : a = m + d := by ext i; simp [m, d, pairMidpoint, pairHalfDiff]; ring
  have hb_eq : b = m - d := by ext i; simp [m, d, pairMidpoint, pairHalfDiff]; ring
  have hab_eq : a - b = (2 : ℝ) • d := by ext i; simp [d, pairHalfDiff]
  have hTa : affineReflect m_hat P a - b = (2 : ℝ) • ((1 - P) *ᵥ d) - (2 : ℝ) • (P *ᵥ (m - m_hat)) := by
    unfold affineReflect
    have ham : a - m_hat = d + (m - m_hat) := by rw [ha_eq]; abel
    rw [ham, Matrix.mulVec_add, Matrix.sub_mulVec, Matrix.one_mulVec]
    have h1 : m_hat + (d + (m - m_hat)) - (2 : ℝ) • (P *ᵥ d + P *ᵥ (m - m_hat)) - b
        = (a - b) - (2 : ℝ) • (P *ᵥ d) - (2 : ℝ) • (P *ᵥ (m - m_hat)) := by
      rw [ha_eq]; ext i; simp; ring
    rw [h1, hab_eq]
    ext i; simp; ring
  have hTb : affineReflect m_hat P b - a = -((2 : ℝ) • ((1 - P) *ᵥ d)) - (2 : ℝ) • (P *ᵥ (m - m_hat)) := by
    unfold affineReflect
    have hbm : b - m_hat = -d + (m - m_hat) := by rw [hb_eq]; abel
    rw [hbm, Matrix.mulVec_add, Matrix.mulVec_neg, Matrix.sub_mulVec, Matrix.one_mulVec]
    have h1 : m_hat + (-d + (m - m_hat)) - (2 : ℝ) • (-(P *ᵥ d) + P *ᵥ (m - m_hat)) - a
        = -(a - b) + (2 : ℝ) • (P *ᵥ d) - (2 : ℝ) • (P *ᵥ (m - m_hat)) := by
      rw [hb_eq, ha_eq]; ext i; simp; ring
    rw [h1, hab_eq]
    ext i; simp; ring
  have horth : dotProduct ((1 - P) *ᵥ d) (P *ᵥ (m - m_hat)) = 0 := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_dotProduct,
      dotProduct_mulVec_orthProjector hP d (m - m_hat), sub_self]
  have horth' : dotProduct (P *ᵥ (m - m_hat)) ((1 - P) *ᵥ d) = 0 := by
    rw [dotProduct_comm, horth]
  have hIP_sq : dotProduct ((1 - P) *ᵥ d) ((1 - P) *ᵥ d)
      = dotProduct d d - dotProduct (P *ᵥ d) (P *ᵥ d) := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_dotProduct, dotProduct_sub, dotProduct_sub,
      dotProduct_mulVec_orthProjector hP d d, dotProduct_comm (P *ᵥ d) d,
      ← dotProduct_mulVec_orthProjector hP d d]
    ring
  have hTa_sq : dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
      = 4 * dotProduct ((1 - P) *ᵥ d) ((1 - P) *ᵥ d)
          + 4 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat)) := by
    rw [hTa, sub_dotProduct, dotProduct_sub, dotProduct_sub]
    simp only [smul_dotProduct, dotProduct_smul, smul_eq_mul, horth, horth']
    ring
  have hTb_sq : dotProduct (affineReflect m_hat P b - a) (affineReflect m_hat P b - a)
      = dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b) := by
    rw [hTb, hTa_sq, sub_dotProduct, dotProduct_sub, dotProduct_sub]
    simp only [neg_dotProduct, dotProduct_neg, smul_dotProduct, dotProduct_smul, smul_eq_mul,
      horth, horth']
    ring
  have hab_sq : dotProduct (a - b) (a - b) = 4 * dotProduct d d := by
    rw [hab_eq, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
    ring
  have hdelta : dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
      - dotProduct (a - b) (a - b)
      = 4 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))
          - 4 * dotProduct (P *ᵥ d) (P *ᵥ d) := by
    rw [hTa_sq, hIP_sq, hab_sq]
    ring
  have hmother :
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) R_P)
          ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
        - motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
            ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
        = 2 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))
            - 2 * dotProduct (P *ᵥ d) (P *ᵥ d) := by
    rw [motherEnergy_colVec_eq, motherEnergy_colVec_eq, Matrix.one_mulVec]
    have hRP_mv : R_P *ᵥ (a - m_hat) = (a - m_hat) - (2 : ℝ) • (P *ᵥ (a - m_hat)) := by
      dsimp only [R_P]
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec]
    rw [hRP_mv, dotProduct_sub, dotProduct_smul, smul_eq_mul]
    have hstep : -((b - m_hat) ⬝ᵥ (a - m_hat) - 2 * ((b - m_hat) ⬝ᵥ (P *ᵥ (a - m_hat))))
        - -((b - m_hat) ⬝ᵥ (a - m_hat))
        = 2 * ((b - m_hat) ⬝ᵥ (P *ᵥ (a - m_hat))) := by ring
    rw [hstep, ← dotProduct_mulVec_orthProjector hP (b - m_hat) (a - m_hat)]
    have hbm : b - m_hat = (m - m_hat) - d := by rw [hb_eq]; abel
    have ham : a - m_hat = (m - m_hat) + d := by rw [ha_eq]; abel
    rw [hbm, ham, Matrix.mulVec_sub, Matrix.mulVec_add, sub_dotProduct, dotProduct_add,
      dotProduct_add, dotProduct_comm (P *ᵥ d) (P *ᵥ (m - m_hat))]
    ring
  exact ⟨hTa_sq, hdelta, hTb_sq, hmother⟩

/-- **THEOREM 2 (EXACT AFFINE ANCHOR-RADIUS & ORTHONORMAL-FRAME RANDOM-PROJECTOR FLOOR LAW,
`MotherPrimitive` ROOTED).**
1. **(a) Exact bidirectional reflection error identity & `MotherPrimitive` bond-energy weld:**
   For any orthogonal projector `P`, pair `(a, b)` with `m = pairMidpoint a b, d = pairHalfDiff a b`,
   and anchor `m_hat`, letting `T := affineReflect m_hat P` and `R_P := 1 - 2 • P`:
   `IsOrthogonal R_P`, `‖T b - a‖² = ‖T a - b‖²`,
   `‖T a - b‖² - ‖a - b‖² = 4 * ‖P (m - m_hat)‖² - 4 * ‖P d‖²`,
   `‖T a - b‖² = 0 ↔ P *ᵥ d = d ∧ P *ᵥ (m - m_hat) = 0`, AND exact `MotherPrimitive.motherEnergy`
   difference `E_mother(R_P; b - m_hat, a - m_hat) - E_mother(1; b - m_hat, a - m_hat) =
   2 * ‖P (m - m_hat)‖² - 2 * ‖P d‖²`;
2. **(b) Sharp critical anchor-accuracy iff & shared static-anchor ensemble degradation:**
   `‖T a - b‖² < ‖a - b‖² ↔ ‖P (m - m_hat)‖² < ‖P d‖² ↔ E_mother(R_P) < E_mother(1)` (with
   exact equality and strict degradation iffs); across any `k` pairs `(a i, b i)` sharing one
   static anchor `m_bar`, total error change equals `4 * ∑ i, ‖P (m_i - m_bar)‖² - 4 * ∑ i, ‖P d_i‖²`
   (strictly degrading iff `∑ i, ‖P d_i‖² < ∑ i, ‖P (m_i - m_bar)‖²`);
3. **(c) Exact isotropic & orthonormal-frame random rank-`r` / rank-`1` projector floor:**
   At true midpoint `m_hat = m`:
   - For ANY isotropic projector family `P_f : Fin M → Matrix (Fin D) (Fin D) ℝ` (`0 < M, 0 < D`),
     `(1 / M) * ∑ j, affineReflectGain m (P_f j) a b = (4 * r / D) * ‖d‖²`, with exact average
     `MotherPrimitive.motherEnergy` shift `-(2 * r / D) * ‖d‖²`;
   - For ANY orthonormal basis `e : Fin D → Fin D → ℝ` (`0 < D`) and ANY `r ≤ D`:
     `∑ i, vecMulVec (e i) (e i) = 1`, each coordinate projector `P_S = subsetFrameProjector e S`
     (`S ∈ powersetCard r univ`) is orthogonal of trace `r`, the uniform average over all
     `Nat.choose D r` rank-`r` projectors satisfies
     `(1 / choose D r) * ∑ S, affineReflectGain m (P_S) a b = (4 * r / D) * ‖d‖²`
     (`> 0` whenever `1 ≤ r` and `d ≠ 0`), specializing at `r = 1` to
     `(1 / D) * ∑ i, ‖P_i d‖² = (1 / D) * ‖d‖²` and average gain `(4 / D) * ‖d‖² > 0`. -/
theorem affine_anchor_radius_and_random_projector_floor :
    -- (a) Bidirectional reflection error identity, exact zero-error iff & MotherPrimitive weld
    (∀ {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (a b m_hat : Fin D → ℝ),
      IsOrthProjector P →
      let m := pairMidpoint a b
      let d := pairHalfDiff a b
      let R_P := (1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P
      IsOrthogonal R_P ∧
      dotProduct (affineReflect m_hat P b - a) (affineReflect m_hat P b - a)
        = dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b) ∧
      dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
          - dotProduct (a - b) (a - b)
        = 4 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))
            - 4 * dotProduct (P *ᵥ d) (P *ᵥ d) ∧
      (dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b) = 0
        ↔ P *ᵥ d = d ∧ P *ᵥ (m - m_hat) = 0) ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) R_P)
          ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
        - motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
            ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
        = 2 * dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))
            - 2 * dotProduct (P *ᵥ d) (P *ᵥ d)) ∧
    -- (b) Sharp anchor-accuracy iff & static cluster-anchor ensemble degradation
    (∀ {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (a b m_hat : Fin D → ℝ),
      IsOrthProjector P →
      let m := pairMidpoint a b
      let d := pairHalfDiff a b
      let R_P := (1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P
      (dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
          < dotProduct (a - b) (a - b)
        ↔ dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat)) < dotProduct (P *ᵥ d) (P *ᵥ d)) ∧
      (dotProduct (affineReflect m_hat P b - a) (affineReflect m_hat P b - a)
          < dotProduct (a - b) (a - b)
        ↔ dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat)) < dotProduct (P *ᵥ d) (P *ᵥ d)) ∧
      (motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) R_P)
            ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
          < motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
              ![embedRectToComplex (colVec (b - m_hat)), embedRectToComplex (colVec (a - m_hat))]
        ↔ dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat)) < dotProduct (P *ᵥ d) (P *ᵥ d)) ∧
      (dotProduct (a - b) (a - b)
          < dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
        ↔ dotProduct (P *ᵥ d) (P *ᵥ d) < dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat))) ∧
      (dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b)
          = dotProduct (a - b) (a - b)
        ↔ dotProduct (P *ᵥ (m - m_hat)) (P *ᵥ (m - m_hat)) = dotProduct (P *ᵥ d) (P *ᵥ d))) ∧
    (∀ {k D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (a b : Fin k → Fin D → ℝ) (m_bar : Fin D → ℝ),
      IsOrthProjector P →
      (∑ i : Fin k,
          (dotProduct (affineReflect m_bar P (a i) - b i) (affineReflect m_bar P (a i) - b i)
            - dotProduct (a i - b i) (a i - b i)))
        = 4 * (∑ i : Fin k,
            dotProduct (P *ᵥ (pairMidpoint (a i) (b i) - m_bar))
              (P *ᵥ (pairMidpoint (a i) (b i) - m_bar)))
          - 4 * (∑ i : Fin k,
            dotProduct (P *ᵥ pairHalfDiff (a i) (b i)) (P *ᵥ pairHalfDiff (a i) (b i))) ∧
      (0 < ∑ i : Fin k,
            (dotProduct (affineReflect m_bar P (a i) - b i) (affineReflect m_bar P (a i) - b i)
              - dotProduct (a i - b i) (a i - b i))
        ↔ ∑ i : Fin k, dotProduct (P *ᵥ pairHalfDiff (a i) (b i)) (P *ᵥ pairHalfDiff (a i) (b i))
          < ∑ i : Fin k, dotProduct (P *ᵥ (pairMidpoint (a i) (b i) - m_bar))
              (P *ᵥ (pairMidpoint (a i) (b i) - m_bar)))) ∧
    -- (c1) General trace-r isotropic projector family floor at own midpoint
    (∀ {M D : ℕ} (r : ℝ) (P_f : Fin M → Matrix (Fin D) (Fin D) ℝ) (a b : Fin D → ℝ),
      0 < M → 0 < D → IsIsotropicProjFamily r P_f →
      let m := pairMidpoint a b
      let d := pairHalfDiff a b
      (1 / (M : ℝ)) * ∑ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d)
        = (r / (D : ℝ)) * dotProduct d d ∧
      (1 / (M : ℝ)) * ∑ j : Fin M, affineReflectGain m (P_f j) a b
        = (4 * r / (D : ℝ)) * dotProduct d d ∧
      (1 / (M : ℝ)) * ∑ j : Fin M,
          (motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) ((1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P_f j))
              ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
            - motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
                ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))])
        = -(2 * r / (D : ℝ)) * dotProduct d d) ∧
    -- (c2) Orthonormal-frame rank-r & rank-1 random projector floor at own midpoint
    (∀ {D : ℕ} (r : ℕ) (e : Fin D → Fin D → ℝ) (a b : Fin D → ℝ),
      0 < D → r ≤ D →
      (∀ i j : Fin D, dotProduct (e i) (e j) = if i = j then 1 else 0) →
      let m := pairMidpoint a b
      let d := pairHalfDiff a b
      let P1 : Fin D → Matrix (Fin D) (Fin D) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
      ∑ i : Fin D, P1 i = 1 ∧
      (∀ i : Fin D, IsOrthProjector (P1 i)) ∧
      (1 / (D : ℝ)) * ∑ i : Fin D, dotProduct (P1 i *ᵥ d) (P1 i *ᵥ d)
        = (1 / (D : ℝ)) * dotProduct d d ∧
      (1 / (D : ℝ)) * ∑ i : Fin D, affineReflectGain m (P1 i) a b
        = (4 / (D : ℝ)) * dotProduct d d ∧
      (d ≠ 0 → 0 < (1 / (D : ℝ)) * ∑ i : Fin D, affineReflectGain m (P1 i) a b) ∧
      (∀ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
        IsOrthProjector (subsetFrameProjector e S) ∧
        Matrix.trace (subsetFrameProjector e S) = (r : ℝ)) ∧
      IsIsotropicProjFamily (1 : ℝ) P1 ∧
      (1 / (Nat.choose D r : ℝ)) •
          ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
            subsetFrameProjector e S
        = ((r : ℝ) / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ) ∧
      (∃ P_r : Fin (Nat.choose D r) → Matrix (Fin D) (Fin D) ℝ,
        IsIsotropicProjFamily (r : ℝ) P_r ∧
        ∀ j : Fin (Nat.choose D r), Matrix.trace (P_r j) = (r : ℝ)) ∧
      (1 / (Nat.choose D r : ℝ)) *
          ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
            affineReflectGain m (subsetFrameProjector e S) a b
        = (4 * (r : ℝ) / (D : ℝ)) * dotProduct d d ∧
      (1 ≤ r → d ≠ 0 →
        0 < (1 / (Nat.choose D r : ℝ)) *
          ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
            affineReflectGain m (subsetFrameProjector e S) a b)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- (a) Bidirectional identity, exact zero iff, and MotherPrimitive weld
    intro D P a b m_hat hP
    dsimp only
    rcases affineReflect_error_identity P hP a b m_hat with ⟨hTa_sq, hdelta, hTb_sq, hmother⟩
    have hzero_iff : dotProduct (affineReflect m_hat P a - b) (affineReflect m_hat P a - b) = 0
        ↔ P *ᵥ pairHalfDiff a b = pairHalfDiff a b ∧ P *ᵥ (pairMidpoint a b - m_hat) = 0 := by
      rw [hTa_sq]
      have h1_nn : 0 ≤ dotProduct ((1 - P) *ᵥ pairHalfDiff a b) ((1 - P) *ᵥ pairHalfDiff a b) :=
        dotProduct_self_nonneg _
      have h2_nn : 0 ≤ dotProduct (P *ᵥ (pairMidpoint a b - m_hat)) (P *ᵥ (pairMidpoint a b - m_hat)) :=
        dotProduct_self_nonneg _
      constructor
      · intro h
        have h1z : dotProduct ((1 - P) *ᵥ pairHalfDiff a b) ((1 - P) *ᵥ pairHalfDiff a b) = 0 := by
          linarith
        have h2z : dotProduct (P *ᵥ (pairMidpoint a b - m_hat)) (P *ᵥ (pairMidpoint a b - m_hat)) = 0 := by
          linarith
        have hv1 : (1 - P) *ᵥ pairHalfDiff a b = 0 := (dotProduct_self_eq_zero_iff _).mp h1z
        have hv2 : P *ᵥ (pairMidpoint a b - m_hat) = 0 := (dotProduct_self_eq_zero_iff _).mp h2z
        rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_eq_zero] at hv1
        exact ⟨hv1.symm, hv2⟩
      · rintro ⟨hPd, hPm⟩
        have hv1 : (1 - P) *ᵥ pairHalfDiff a b = 0 := by
          rw [Matrix.sub_mulVec, Matrix.one_mulVec, hPd, sub_self]
        rw [hv1, hPm]
        simp [dotProduct]
    exact ⟨isOrthogonal_reflectOfProj hP, hTb_sq, hdelta, hzero_iff, hmother⟩
  · -- (b1) Sharp anchor-accuracy iff
    intro D P a b m_hat hP
    dsimp only
    rcases affineReflect_error_identity P hP a b m_hat with ⟨_, hdelta, hTb_sq, hmother⟩
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · constructor <;> intro h <;> linarith
    · rw [hTb_sq]; constructor <;> intro h <;> linarith
    · constructor <;> intro h <;> linarith
    · constructor <;> intro h <;> linarith
    · constructor <;> intro h <;> linarith
  · -- (b2) Static cluster-anchor ensemble degradation
    intro k D P a b m_bar hP
    have hsum :
        (∑ i : Fin k,
            (dotProduct (affineReflect m_bar P (a i) - b i) (affineReflect m_bar P (a i) - b i)
              - dotProduct (a i - b i) (a i - b i)))
          = 4 * (∑ i : Fin k,
              dotProduct (P *ᵥ (pairMidpoint (a i) (b i) - m_bar))
                (P *ᵥ (pairMidpoint (a i) (b i) - m_bar)))
            - 4 * (∑ i : Fin k,
              dotProduct (P *ᵥ pairHalfDiff (a i) (b i)) (P *ᵥ pairHalfDiff (a i) (b i))) := by
      have hterm : ∀ i : Fin k,
          dotProduct (affineReflect m_bar P (a i) - b i) (affineReflect m_bar P (a i) - b i)
              - dotProduct (a i - b i) (a i - b i)
            = 4 * dotProduct (P *ᵥ (pairMidpoint (a i) (b i) - m_bar))
                  (P *ᵥ (pairMidpoint (a i) (b i) - m_bar))
              - 4 * dotProduct (P *ᵥ pairHalfDiff (a i) (b i))
                  (P *ᵥ pairHalfDiff (a i) (b i)) :=
        fun i => (affineReflect_error_identity P hP (a i) (b i) m_bar).2.1
      simp_rw [hterm, Finset.sum_sub_distrib, ← Finset.mul_sum]
    refine ⟨hsum, ?_⟩
    rw [hsum]
    constructor <;> intro h <;> linarith
  · -- (c1) General trace-r isotropic projector family floor at own midpoint
    intro M D r P_f a b _hM _hD hiso
    dsimp only
    set m := pairMidpoint a b
    set d := pairHalfDiff a b
    have hproj_avg : (1 / (M : ℝ)) * ∑ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d)
        = (r / (D : ℝ)) * dotProduct d d := by
      have hterm : ∀ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d) = dotProduct d (P_f j *ᵥ d) :=
        fun j => dotProduct_mulVec_orthProjector (hiso.1 j) d d
      simp_rw [hterm, ← dotProduct_sum, ← Matrix.sum_mulVec, ← smul_eq_mul, ← dotProduct_smul,
        ← Matrix.smul_mulVec]
      rw [hiso.2, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_smul, smul_eq_mul]
    have hgain_term : ∀ j : Fin M,
        affineReflectGain m (P_f j) a b = 4 * dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d) := by
      intro j
      unfold affineReflectGain
      have hid := (affineReflect_error_identity (P_f j) (hiso.1 j) a b m).2.1
      have hzero : m - m = 0 := sub_self m
      rw [hzero, Matrix.mulVec_zero, dotProduct_zero] at hid
      linarith
    have hgain_avg : (1 / (M : ℝ)) * ∑ j : Fin M, affineReflectGain m (P_f j) a b
        = (4 * r / (D : ℝ)) * dotProduct d d := by
      simp_rw [hgain_term, ← Finset.mul_sum]
      calc (1 / (M : ℝ)) * (4 * ∑ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d))
          = 4 * ((1 / (M : ℝ)) * ∑ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d)) := by ring
        _ = 4 * ((r / (D : ℝ)) * dotProduct d d) := by rw [hproj_avg]
        _ = (4 * r / (D : ℝ)) * dotProduct d d := by ring
    have hmother_term : ∀ j : Fin M,
        motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) ((1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P_f j))
            ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
          - motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
              ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
          = -(2 * dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d)) := by
      intro j
      have hid := (affineReflect_error_identity (P_f j) (hiso.1 j) a b m).2.2.2
      have hzero : m - m = 0 := sub_self m
      rw [hzero, Matrix.mulVec_zero, dotProduct_zero] at hid
      linarith
    have hmother_avg :
        (1 / (M : ℝ)) * ∑ j : Fin M,
            (motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) ((1 : Matrix (Fin D) (Fin D) ℝ) - (2 : ℝ) • P_f j))
                ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
              - motherEnergy (Spine.Kr procrustesBondCoupling)
                  (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
                  ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))])
          = -(2 * r / (D : ℝ)) * dotProduct d d := by
      simp_rw [hmother_term, Finset.sum_neg_distrib, ← Finset.mul_sum]
      calc (1 / (M : ℝ)) * -(2 * ∑ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d))
          = -2 * ((1 / (M : ℝ)) * ∑ j : Fin M, dotProduct (P_f j *ᵥ d) (P_f j *ᵥ d)) := by ring
        _ = -2 * ((r / (D : ℝ)) * dotProduct d d) := by rw [hproj_avg]
        _ = -(2 * r / (D : ℝ)) * dotProduct d d := by ring
    exact ⟨hproj_avg, hgain_avg, hmother_avg⟩
  · -- (c2) Orthonormal-frame rank-r and rank-1 random projector floor
    intro D r e a b hD hr he
    dsimp only
    set m := pairMidpoint a b
    set d := pairHalfDiff a b
    set P1 : Fin D → Matrix (Fin D) (Fin D) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
    have hcomp : ∑ i : Fin D, P1 i = 1 := orthBasis_completeness he
    have hP1_orth : ∀ i : Fin D, IsOrthProjector (P1 i) := by
      intro i
      refine ⟨?_, ?_⟩
      · ext x y; simp [P1, Matrix.transpose_apply, Matrix.vecMulVec_apply, mul_comm]
      · dsimp only [P1]; rw [vecMulVec_mul_vecMulVec_apply, he i i]; simp
    have hD_pos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
    have hP1_avg : (1 / (D : ℝ)) * ∑ i : Fin D, dotProduct (P1 i *ᵥ d) (P1 i *ᵥ d)
        = (1 / (D : ℝ)) * dotProduct d d := by
      have hterm : ∀ i : Fin D, dotProduct (P1 i *ᵥ d) (P1 i *ᵥ d) = dotProduct d (P1 i *ᵥ d) :=
        fun i => dotProduct_mulVec_orthProjector (hP1_orth i) d d
      simp_rw [hterm, ← dotProduct_sum, ← Matrix.sum_mulVec, hcomp, Matrix.one_mulVec]
    have hP1_gain_term : ∀ i : Fin D,
        affineReflectGain m (P1 i) a b = 4 * dotProduct (P1 i *ᵥ d) (P1 i *ᵥ d) := by
      intro i
      unfold affineReflectGain
      have hid := (affineReflect_error_identity (P1 i) (hP1_orth i) a b m).2.1
      rw [sub_self, Matrix.mulVec_zero, dotProduct_zero] at hid
      linarith
    have hP1_gain : (1 / (D : ℝ)) * ∑ i : Fin D, affineReflectGain m (P1 i) a b
        = (4 / (D : ℝ)) * dotProduct d d := by
      simp_rw [hP1_gain_term, ← Finset.mul_sum]
      calc (1 / (D : ℝ)) * (4 * ∑ i : Fin D, dotProduct (P1 i *ᵥ d) (P1 i *ᵥ d))
          = 4 * ((1 / (D : ℝ)) * ∑ i : Fin D, dotProduct (P1 i *ᵥ d) (P1 i *ᵥ d)) := by ring
        _ = 4 * ((1 / (D : ℝ)) * dotProduct d d) := by rw [hP1_avg]
        _ = (4 / (D : ℝ)) * dotProduct d d := by ring
    have hP1_pos : d ≠ 0 → 0 < (1 / (D : ℝ)) * ∑ i : Fin D, affineReflectGain m (P1 i) a b := by
      intro hd
      rw [hP1_gain]
      exact mul_pos (div_pos (by norm_num) hD_pos) ((dotProduct_self_pos_iff d).mpr hd)
    have hS_props : ∀ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
        IsOrthProjector (subsetFrameProjector e S) ∧
        Matrix.trace (subsetFrameProjector e S) = (r : ℝ) := by
      intro S hS
      have hcard : S.card = r := (Finset.mem_powersetCard.mp hS).2
      have hp := subsetFrameProjector_props he S
      exact ⟨hp.1, by rw [hp.2.1, hcard]⟩
    have hr_gain :
        (1 / (Nat.choose D r : ℝ)) *
            ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
              affineReflectGain m (subsetFrameProjector e S) a b
          = (4 * (r : ℝ) / (D : ℝ)) * dotProduct d d := by
      have hterm : ∀ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
          affineReflectGain m (subsetFrameProjector e S) a b
            = 4 * dotProduct d (subsetFrameProjector e S *ᵥ d) := by
        intro S hS
        have hPS := (hS_props S hS).1
        unfold affineReflectGain
        have hid := (affineReflect_error_identity (subsetFrameProjector e S) hPS a b m).2.1
        rw [sub_self, Matrix.mulVec_zero, dotProduct_zero] at hid
        rw [← dotProduct_mulVec_orthProjector hPS d d]
        linarith
      rw [Finset.sum_congr rfl hterm, ← Finset.mul_sum, ← dotProduct_sum, ← Matrix.sum_mulVec]
      have hiso := powersetCard_projector_isotropy hD hr he
      calc (1 / (Nat.choose D r : ℝ)) *
              (4 * dotProduct d
                ((∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
                    subsetFrameProjector e S) *ᵥ d))
          = 4 * dotProduct d
              (((1 / (Nat.choose D r : ℝ)) •
                ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
                  subsetFrameProjector e S) *ᵥ d) := by
            rw [Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul]; ring
        _ = 4 * dotProduct d ((((r : ℝ) / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)) *ᵥ d) := by
            rw [hiso]
        _ = (4 * (r : ℝ) / (D : ℝ)) * dotProduct d d := by
            rw [Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_smul, smul_eq_mul]; ring
    have hr_pos : 1 ≤ r → d ≠ 0 →
        0 < (1 / (Nat.choose D r : ℝ)) *
          ∑ S ∈ Finset.powersetCard r (Finset.univ : Finset (Fin D)),
            affineReflectGain m (subsetFrameProjector e S) a b := by
      intro hr1 hd
      rw [hr_gain]
      have hr_pos' : (0 : ℝ) < (r : ℝ) := Nat.cast_pos.mpr (by omega)
      exact mul_pos (div_pos (by positivity) hD_pos) ((dotProduct_self_pos_iff d).mpr hd)
    have hiso1 : IsIsotropicProjFamily (1 : ℝ) P1 :=
      ⟨hP1_orth, by rw [hcomp]⟩
    have hiso_mat := powersetCard_projector_isotropy hD hr he
    have hiso_r : ∃ P_r : Fin (Nat.choose D r) → Matrix (Fin D) (Fin D) ℝ,
        IsIsotropicProjFamily (r : ℝ) P_r ∧
        ∀ j : Fin (Nat.choose D r), Matrix.trace (P_r j) = (r : ℝ) := by
      let s := Finset.powersetCard r (Finset.univ : Finset (Fin D))
      have hcard : s.card = Nat.choose D r := by
        simp [s, Finset.card_powersetCard]
      let eqv := s.equivFinOfCardEq hcard
      let P_r : Fin (Nat.choose D r) → Matrix (Fin D) (Fin D) ℝ :=
        fun j => subsetFrameProjector e (eqv.symm j).1
      have hsum_eq : ∑ j : Fin (Nat.choose D r), P_r j = ∑ S ∈ s, subsetFrameProjector e S := by
        calc ∑ j : Fin (Nat.choose D r), subsetFrameProjector e (eqv.symm j).1
            = ∑ x : s, subsetFrameProjector e x.1 :=
              Fintype.sum_equiv eqv.symm _ (fun x : s => subsetFrameProjector e x.1) (fun _ => rfl)
          _ = ∑ S ∈ s, subsetFrameProjector e S := Finset.sum_coe_sort s (subsetFrameProjector e)
      refine ⟨P_r, ⟨fun j => (hS_props (eqv.symm j).1 (eqv.symm j).2).1, ?_⟩,
        fun j => (hS_props (eqv.symm j).1 (eqv.symm j).2).2⟩
      rw [hsum_eq]
      exact hiso_mat
    exact ⟨hcomp, hP1_orth, hP1_avg, hP1_gain, hP1_pos, hS_props, hiso1, hiso_mat, hiso_r, hr_gain, hr_pos⟩

end AffineAnchorRadiusAndFloor

/-! ============================================================================
    SECTION 3 — BASE-SECTOR PROCRUSTES DOMINANCE & VARIANCE REDUCTION (SPINE-ROOTED)
    ============================================================================ -/

section BaseSectorProcrustesDominance

/-- Proper 90° counterclockwise rotation in `SO(2)`: `![![0, -1], ![1, 0]]`. -/
def quarterTurn2D : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![0, -1], ![1, 0]]

private lemma quarterTurn2D_orth :
    IsOrthogonal quarterTurn2D ∧ quarterTurn2D.det = 1 := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [quarterTurn2D, Matrix.mul_apply, Fin.sum_univ_two]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [quarterTurn2D, Matrix.mul_apply, Fin.sum_univ_two]
  · simp [quarterTurn2D, Matrix.det_fin_two]

private lemma trace_orth_mul_orth_le_dim {D : ℕ} {R Q : Matrix (Fin D) (Fin D) ℝ}
    (hR : IsOrthogonal R) (hQ : IsOrthogonal Q) :
    Matrix.trace (Rᵀ * Q) ≤ (D : ℝ) := by
  let W := Rᵀ * Q
  have hW : W * Wᵀ = 1 := by
    dsimp only [W]
    calc (Rᵀ * Q) * (Rᵀ * Q)ᵀ
        = Rᵀ * (Q * Qᵀ) * R := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = Rᵀ * 1 * R := by rw [hQ.2]
      _ = Rᵀ * R := by simp
      _ = 1 := hR.1
  change ∑ k : Fin D, W k k ≤ (D : ℝ)
  calc ∑ k : Fin D, W k k ≤ ∑ _k : Fin D, (1 : ℝ) :=
        Finset.sum_le_sum fun k _ => orthogonal_diag_le_one hW k
    _ = (D : ℝ) := by simp

/-- **THEOREM 3 (BASE-SECTOR ORTHOGONAL PROCRUSTES DOMINANCE & VARIANCE REDUCTION LAW,
`MotherPrimitive` ROOTED).**
Given `p : Fin K → ℝ` (`∀ k, 0 < p k`, `∑ k, p k = 1`) and sector cross-moments
`M : Fin K → Matrix (Fin D) (Fin D) ℝ` with pooled moment `M_glob = weightedCentroid p M`:
1. **(a1) Universal existence of sector-optimal orthogonal Procrustes operators:**
   There always exists `R_sec : Fin K → Matrix (Fin D) (Fin D) ℝ` with `IsOrthogonal (R_sec k)`
   maximizing `tr(Rᵀ * M k)` (equivalently minimizing `MotherPrimitive.motherEnergy`) in every sector;
2. **(a2) Exact sector-conditioned Procrustes dominance, sharp strict-gain iff, `MotherPrimitive`
   Spine dominance, and paired-data Frobenius MSE reduction:**
   For ANY sector-optimal orthogonal family `R_sec` and ANY global `R_glob ∈ O(D)`:
   - `tr(R_globᵀ * M_glob) = ∑ k, p k * tr(R_globᵀ * M k) ≤ ∑ k, p k * tr((R_sec k)ᵀ * M k)`;
   - `tr(R_globᵀ * M_glob) < ∑ k, p k * tr((R_sec k)ᵀ * M k) ↔
     ∃ k, tr(R_globᵀ * M k) < tr((R_sec k)ᵀ * M k)`;
   - Identical weak and strict dominance on `MotherPrimitive.motherEnergy` over `procrustesBondCoupling`;
   - When `M k = V k * (U k)ᵀ`, weighted Frobenius risk drops by
     `2 * ∑ k, p k * (tr((R_sec k)ᵀ * M k) - tr(R_globᵀ * M k)) ≥ 0`;
3. **(b) Exact Frobenius variance decomposition:**
   `∑ k, p k * frobSq (M k - M_glob) = (∑ k, p k * frobSq (M k)) - frobSq M_glob ≥ 0`, equal to
   `(1/2) * ∑ k₁, ∑ k₂, p k₁ * p k₂ * frobSq (M k₁ - M k₂)`, strictly positive iff
   `∃ k₁ k₂, M k₁ ≠ M k₂`;
4. **(c) Constructive `K = 2, D = 2` `SO(2)` opposite-sense rotation cancellation witness:**
   `p = ![1/2, 1/2]`, `M = ![quarterTurn2D, -quarterTurn2D]` (`∈ SO(2)`, both `det = +1`)
   gives `M_glob = 0`, global alignment `0` (`motherEnergy = 0`) for EVERY `R_glob ∈ O(2)`,
   sector-optimal alignment `2` (`motherEnergy = -2`), and Frobenius variance `2`. -/
theorem base_sector_procrustes_dominance_and_variance_reduction :
    -- (a1) Existence of sector-optimal orthogonal Procrustes family for every M
    (∀ {K D : ℕ} (M : Fin K → Matrix (Fin D) (Fin D) ℝ),
      ∃ R_sec : Fin K → Matrix (Fin D) (Fin D) ℝ,
        ∀ k : Fin K, IsOrthogonal (R_sec k) ∧
          ∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
            Matrix.trace (Rᵀ * M k) ≤ Matrix.trace ((R_sec k)ᵀ * M k)) ∧
    -- (a2) Exact sector-conditioned Procrustes & MotherPrimitive dominance + paired MSE reduction
    (∀ {K D : ℕ} (p : Fin K → ℝ) (M : Fin K → Matrix (Fin D) (Fin D) ℝ)
      (R_sec : Fin K → Matrix (Fin D) (Fin D) ℝ) (R_glob : Matrix (Fin D) (Fin D) ℝ),
      (∀ k, 0 < p k) → (∑ k : Fin K, p k = 1) →
      (∀ k, IsOrthogonal (R_sec k) ∧
        ∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
          Matrix.trace (Rᵀ * M k) ≤ Matrix.trace ((R_sec k)ᵀ * M k)) →
      IsOrthogonal R_glob →
      let M_glob := weightedCentroid p M
      Matrix.trace (R_globᵀ * M_glob) = ∑ k : Fin K, p k * Matrix.trace (R_globᵀ * M k) ∧
      (∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k)) - Matrix.trace (R_globᵀ * M_glob)
        = ∑ k : Fin K, p k * (Matrix.trace ((R_sec k)ᵀ * M k) - Matrix.trace (R_globᵀ * M k)) ∧
      Matrix.trace (R_globᵀ * M_glob) ≤ ∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k) ∧
      (Matrix.trace (R_globᵀ * M_glob) < ∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k)
        ↔ ∃ k : Fin K, Matrix.trace (R_globᵀ * M k) < Matrix.trace ((R_sec k)ᵀ * M k)) ∧
      (∑ k : Fin K, p k *
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (R_sec k))
            ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
        ≤ motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R_glob)
            ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]) ∧
      ((∑ k : Fin K, p k *
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (R_sec k))
            ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
        < motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R_glob)
            ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)])
        ↔ ∃ k : Fin K,
            motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (R_sec k))
              ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
            < motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R_glob)
              ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]) ∧
      (∀ {N : ℕ} (U V : Fin K → Matrix (Fin D) (Fin N) ℝ),
        (∀ k, M k = V k * (U k)ᵀ) →
        (∑ k : Fin K, p k * frobSq (R_glob * U k - V k))
          - (∑ k : Fin K, p k * frobSq (R_sec k * U k - V k))
          = 2 * ((∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k))
              - Matrix.trace (R_globᵀ * M_glob)) ∧
        ∑ k : Fin K, p k * frobSq (R_sec k * U k - V k)
          ≤ ∑ k : Fin K, p k * frobSq (R_glob * U k - V k))) ∧
    -- (b) Exact Frobenius variance decomposition & sharp non-constancy iff
    (∀ {K D : ℕ} (p : Fin K → ℝ) (M : Fin K → Matrix (Fin D) (Fin D) ℝ),
      (∀ k, 0 < p k) → (∑ k : Fin K, p k = 1) →
      let M_glob := weightedCentroid p M
      (∑ k : Fin K, p k * frobSq (M k - M_glob))
        = (∑ k : Fin K, p k * frobSq (M k)) - frobSq M_glob ∧
      (∑ k : Fin K, p k * frobSq (M k - M_glob))
        = (1 / 2 : ℝ) * ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ * frobSq (M k₁ - M k₂) ∧
      0 ≤ ∑ k : Fin K, p k * frobSq (M k - M_glob) ∧
      (0 < ∑ k : Fin K, p k * frobSq (M k - M_glob) ↔ ∃ k₁ k₂ : Fin K, M k₁ ≠ M k₂)) ∧
    -- (c) Explicit K = 2, D = 2 SO(2) opposite-sense rotation cancellation witness
    (let p : Fin 2 → ℝ := ![1 / 2, 1 / 2]
     let M : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := ![quarterTurn2D, -quarterTurn2D]
     let M_glob := weightedCentroid p M
     (∀ k, 0 < p k) ∧ (∑ k : Fin 2, p k = 1) ∧
     (∀ k, IsOrthogonal (M k) ∧ (M k).det = 1) ∧
     (∀ (k : Fin 2) (R : Matrix (Fin 2) (Fin 2) ℝ), IsOrthogonal R →
       Matrix.trace (Rᵀ * M k) ≤ Matrix.trace ((M k)ᵀ * M k)) ∧
     M_glob = 0 ∧
     (∀ R_glob : Matrix (Fin 2) (Fin 2) ℝ, Matrix.trace (R_globᵀ * M_glob) = 0) ∧
     (∑ k : Fin 2, p k * Matrix.trace ((M k)ᵀ * M k)) = 2 ∧
     (∑ k : Fin 2, p k * frobSq (M k - M_glob)) = 2 ∧
     (∀ R_glob : Matrix (Fin 2) (Fin 2) ℝ,
       motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) R_glob)
         ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)] = 0) ∧
     (∑ k : Fin 2, p k *
       motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) (M k))
         ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)]) = -2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (a1) Existence of sector-optimal orthogonal Procrustes family
    intro K D M
    have hex : ∀ k : Fin K, ∃ R_star : Matrix (Fin D) (Fin D) ℝ,
        IsOrthogonal R_star ∧
        ∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
          Matrix.trace (Rᵀ * M k) ≤ Matrix.trace (R_starᵀ * M k) := by
      intro k
      rcases (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
          (1 : Matrix (Fin D) (Fin D) ℝ) (M k)).2.2 with
        ⟨P, Q, σ, _, _, _, _, hR_orth, _, _, _, hopt⟩
      refine ⟨P * Qᵀ, hR_orth, fun R hR => ?_⟩
      simpa using (hopt R hR).1
    choose R_sec hR_sec using hex
    exact ⟨R_sec, hR_sec⟩
  · -- (a2) Exact Procrustes & MotherPrimitive dominance + paired MSE reduction
    intro K D p M R_sec R_glob hp_pos hp_sum hsec hglob
    dsimp only
    set M_glob := weightedCentroid p M
    have htr_lin : Matrix.trace (R_globᵀ * M_glob)
        = ∑ k : Fin K, p k * Matrix.trace (R_globᵀ * M k) := by
      unfold M_glob weightedCentroid
      rw [Matrix.mul_sum, Matrix.trace_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul]
    have hgap :
        (∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k)) - Matrix.trace (R_globᵀ * M_glob)
          = ∑ k : Fin K, p k * (Matrix.trace ((R_sec k)ᵀ * M k) - Matrix.trace (R_globᵀ * M k)) := by
      rw [htr_lin, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun k _ => by ring
    have hterm_nn : ∀ k : Fin K,
        0 ≤ p k * (Matrix.trace ((R_sec k)ᵀ * M k) - Matrix.trace (R_globᵀ * M k)) := by
      intro k
      exact mul_nonneg (le_of_lt (hp_pos k)) (sub_nonneg.mpr ((hsec k).2 R_glob hglob))
    have hle : Matrix.trace (R_globᵀ * M_glob)
        ≤ ∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k) := by
      have hnn : 0 ≤ ∑ k : Fin K, p k * (Matrix.trace ((R_sec k)ᵀ * M k) - Matrix.trace (R_globᵀ * M k)) :=
        Finset.sum_nonneg fun k _ => hterm_nn k
      linarith
    have hlt_iff :
        Matrix.trace (R_globᵀ * M_glob) < ∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k)
          ↔ ∃ k : Fin K, Matrix.trace (R_globᵀ * M k) < Matrix.trace ((R_sec k)ᵀ * M k) := by
      rw [← sub_pos, hgap]
      constructor
      · intro hpos
        by_contra hall
        push Not at hall
        have hz : ∑ k : Fin K, p k * (Matrix.trace ((R_sec k)ᵀ * M k) - Matrix.trace (R_globᵀ * M k)) = 0 := by
          refine Finset.sum_eq_zero fun k _ => ?_
          have hle_k := (hsec k).2 R_glob hglob
          have heq_k : Matrix.trace ((R_sec k)ᵀ * M k) = Matrix.trace (R_globᵀ * M k) :=
            le_antisymm (hall k) hle_k
          rw [heq_k, sub_self, mul_zero]
        linarith
      · rintro ⟨k₀, hk₀⟩
        have hpos_k0 :
            0 < p k₀ * (Matrix.trace ((R_sec k₀)ᵀ * M k₀) - Matrix.trace (R_globᵀ * M k₀)) :=
          mul_pos (hp_pos k₀) (sub_pos.mpr hk₀)
        have hle_sum :
            p k₀ * (Matrix.trace ((R_sec k₀)ᵀ * M k₀) - Matrix.trace (R_globᵀ * M k₀))
              ≤ ∑ k : Fin K, p k * (Matrix.trace ((R_sec k)ᵀ * M k) - Matrix.trace (R_globᵀ * M k)) :=
          Finset.single_le_sum (fun k _ => hterm_nn k) (Finset.mem_univ k₀)
        linarith
    have hmother_le :
        ∑ k : Fin K, p k *
            motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (R_sec k))
              ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
          ≤ motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R_glob)
              ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)] := by
      simp_rw [motherEnergy_mat_eq_neg_trace, mul_neg, Finset.sum_neg_distrib]
      linarith
    have hmother_lt_iff :
        (∑ k : Fin K, p k *
            motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (R_sec k))
              ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
          < motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R_glob)
              ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)])
          ↔ ∃ k : Fin K,
              motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (R_sec k))
                ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
              < motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R_glob)
                ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)] := by
      simp_rw [motherEnergy_mat_eq_neg_trace, mul_neg, Finset.sum_neg_distrib, neg_lt_neg_iff]
      exact hlt_iff
    refine ⟨htr_lin, hgap, hle, hlt_iff, hmother_le, hmother_lt_iff, fun U V hUV => ?_⟩
    have hdiff_mse :
        (∑ k : Fin K, p k * frobSq (R_glob * U k - V k))
          - (∑ k : Fin K, p k * frobSq (R_sec k * U k - V k))
          = 2 * ((∑ k : Fin K, p k * Matrix.trace ((R_sec k)ᵀ * M k))
              - Matrix.trace (R_globᵀ * M_glob)) := by
      rw [hgap, Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun k _ => ?_
      have hg := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (U k) (V k)).2.1
        R_glob hglob).2.2.1
      have hs := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (U k) (V k)).2.1
        (R_sec k) (hsec k).1).2.2.1
      rw [hg, hs, ← hUV k]
      ring
    exact ⟨hdiff_mse, by linarith⟩
  · -- (b) Exact Frobenius variance decomposition
    intro K D p M hp_pos hp_sum
    dsimp only
    set M_glob := weightedCentroid p M
    have hinner_sum : ∑ k : Fin K, p k * frobInner (M k) M_glob = frobSq M_glob := by
      unfold frobInner frobSq
      have hlin : ∀ i j : Fin D, ∑ k : Fin K, p k * (M k i j * M_glob i j) = M_glob i j ^ 2 := by
        intro i j
        have hpt : ∀ k : Fin K, p k * (M k i j * M_glob i j) = (p k * M k i j) * M_glob i j :=
          fun _ => by ring
        simp_rw [hpt, ← Finset.sum_mul]
        have hMij : (∑ k : Fin K, p k * M k i j) = M_glob i j := by
          simp [M_glob, weightedCentroid, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
        rw [hMij, sq]
      calc ∑ k : Fin K, p k * ∑ i : Fin D, ∑ j : Fin D, M k i j * M_glob i j
          = ∑ k : Fin K, ∑ i : Fin D, ∑ j : Fin D, p k * (M k i j * M_glob i j) := by
            refine Finset.sum_congr rfl fun k _ => ?_
            simp_rw [Finset.mul_sum]
        _ = ∑ i : Fin D, ∑ k : Fin K, ∑ j : Fin D, p k * (M k i j * M_glob i j) := Finset.sum_comm
        _ = ∑ i : Fin D, ∑ j : Fin D, ∑ k : Fin K, p k * (M k i j * M_glob i j) :=
            Finset.sum_congr rfl fun i _ => Finset.sum_comm
        _ = ∑ i : Fin D, ∑ j : Fin D, M_glob i j ^ 2 :=
            Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => hlin i j
    have hvar_eq :
        (∑ k : Fin K, p k * frobSq (M k - M_glob))
          = (∑ k : Fin K, p k * frobSq (M k)) - frobSq M_glob := by
      have hexp : ∀ k : Fin K,
          p k * frobSq (M k - M_glob)
            = p k * frobSq (M k) - 2 * (p k * frobInner (M k) M_glob) + p k * frobSq M_glob := by
        intro k; rw [frobSq_sub]; ring
      simp_rw [hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
        ← Finset.sum_mul, hp_sum, one_mul, hinner_sum]
      ring
    have hpair_eq :
        (∑ k : Fin K, p k * frobSq (M k - M_glob))
          = (1 / 2 : ℝ) * ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ * frobSq (M k₁ - M k₂) := by
      have hcross : ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ * frobInner (M k₁) (M k₂)
          = frobSq M_glob := by
        unfold frobInner frobSq
        have hstep : ∀ k₁ : Fin K,
            ∑ k₂ : Fin K, p k₁ * p k₂ * ∑ i : Fin D, ∑ j : Fin D, M k₁ i j * M k₂ i j
              = p k₁ * frobInner (M k₁) M_glob := by
          intro k₁
          unfold frobInner
          calc ∑ k₂ : Fin K, p k₁ * p k₂ * ∑ i : Fin D, ∑ j : Fin D, M k₁ i j * M k₂ i j
              = p k₁ * ∑ k₂ : Fin K, ∑ i : Fin D, ∑ j : Fin D,
                  M k₁ i j * (p k₂ * M k₂ i j) := by
                rw [Finset.mul_sum]
                refine Finset.sum_congr rfl fun k₂ _ => ?_
                rw [Finset.mul_sum, Finset.mul_sum]
                refine Finset.sum_congr rfl fun i _ => ?_
                rw [Finset.mul_sum, Finset.mul_sum]
                refine Finset.sum_congr rfl fun j _ => by ring
            _ = p k₁ * ∑ i : Fin D, ∑ j : Fin D, M k₁ i j * M_glob i j := by
                congr 1
                rw [Finset.sum_comm]
                refine Finset.sum_congr rfl fun i _ => ?_
                rw [Finset.sum_comm]
                refine Finset.sum_congr rfl fun j _ => ?_
                rw [← Finset.mul_sum]
                congr 1
                simp [M_glob, weightedCentroid, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
        simp_rw [hstep]
        exact hinner_sum
      have hexp2 : ∀ k₁ k₂ : Fin K,
          p k₁ * p k₂ * frobSq (M k₁ - M k₂)
            = p k₁ * p k₂ * frobSq (M k₁)
              - 2 * (p k₁ * p k₂ * frobInner (M k₁) (M k₂))
              + p k₁ * p k₂ * frobSq (M k₂) := by
        intro k₁ k₂; rw [frobSq_sub]; ring
      have hS1 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ * frobSq (M k₁)
          = ∑ k : Fin K, p k * frobSq (M k) := by
        refine Finset.sum_congr rfl fun k₁ _ => ?_
        have hpt : ∀ k₂ : Fin K, p k₁ * p k₂ * frobSq (M k₁) = p k₂ * (p k₁ * frobSq (M k₁)) :=
          fun _ => by ring
        simp_rw [hpt, ← Finset.sum_mul, hp_sum, one_mul]
      have hS2 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ * frobSq (M k₂)
          = ∑ k : Fin K, p k * frobSq (M k) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun k₂ _ => ?_
        have hpt : ∀ k₁ : Fin K, p k₁ * p k₂ * frobSq (M k₂) = p k₁ * (p k₂ * frobSq (M k₂)) :=
          fun _ => by ring
        simp_rw [hpt, ← Finset.sum_mul, hp_sum, one_mul]
      simp_rw [hexp2, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
      rw [hS1, hS2, hcross, hvar_eq]
      ring
    have hnn : 0 ≤ ∑ k : Fin K, p k * frobSq (M k - M_glob) :=
      Finset.sum_nonneg fun k _ => mul_nonneg (le_of_lt (hp_pos k)) (frobSq_nonneg _)
    have hpos_iff : (0 < ∑ k : Fin K, p k * frobSq (M k - M_glob)) ↔ ∃ k₁ k₂ : Fin K, M k₁ ≠ M k₂ := by
      constructor
      · intro hpos
        by_contra hall
        push Not at hall
        have hne : (Finset.univ : Finset (Fin K)).Nonempty := by
          by_contra hemp
          rw [Finset.not_nonempty_iff_eq_empty] at hemp
          rw [hemp, Finset.sum_empty] at hp_sum
          norm_num at hp_sum
        rcases hne with ⟨k₀, _⟩
        have hMg : M_glob = M k₀ := by
          unfold M_glob weightedCentroid
          have hpt : ∀ k : Fin K, p k • M k = p k • M k₀ := fun k => by rw [hall k k₀]
          simp_rw [hpt, ← Finset.sum_smul, hp_sum, one_smul]
        have hz : ∑ k : Fin K, p k * frobSq (M k - M_glob) = 0 := by
          refine Finset.sum_eq_zero fun k _ => ?_
          rw [hMg, hall k k₀, sub_self, (frobSq_eq_zero_iff 0).mpr rfl, mul_zero]
        linarith
      · rintro ⟨k₁, k₂, hne⟩
        have hex : ∃ k : Fin K, M k ≠ M_glob := by
          by_cases h1 : M k₁ = M_glob
          · exact ⟨k₂, fun h2 => hne (h1.trans h2.symm)⟩
          · exact ⟨k₁, h1⟩
        rcases hex with ⟨k₀, hk₀⟩
        have hpos_k0 : 0 < p k₀ * frobSq (M k₀ - M_glob) :=
          mul_pos (hp_pos k₀) ((frobSq_pos_iff _).mpr (sub_ne_zero.mpr hk₀))
        have hle_k0 : p k₀ * frobSq (M k₀ - M_glob) ≤ ∑ k : Fin K, p k * frobSq (M k - M_glob) :=
          Finset.single_le_sum (f := fun k => p k * frobSq (M k - M_glob))
            (fun k _ => mul_nonneg (le_of_lt (hp_pos k)) (frobSq_nonneg _))
            (Finset.mem_univ k₀)
        linarith
    exact ⟨hvar_eq, hpair_eq, hnn, hpos_iff⟩
  · -- (c) Explicit K = 2, D = 2 SO(2) opposite-sense rotation cancellation witness
    dsimp only
    set p : Fin 2 → ℝ := ![1 / 2, 1 / 2]
    set M : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := ![quarterTurn2D, -quarterTurn2D]
    set M_glob := weightedCentroid p M
    have hp_pos : ∀ k : Fin 2, 0 < p k := fun k => by fin_cases k <;> simp [p]
    have hp_sum : ∑ k : Fin 2, p k = 1 := by simp [p, Fin.sum_univ_two]; norm_num
    have hJ := quarterTurn2D_orth
    have hM_orth : ∀ k : Fin 2, IsOrthogonal (M k) ∧ (M k).det = 1 := by
      intro k
      fin_cases k
      · exact hJ
      · refine ⟨⟨?_, ?_⟩, ?_⟩
        · simpa [M] using hJ.1.1
        · simpa [M] using hJ.1.2
        · simp [M, quarterTurn2D, Matrix.det_fin_two]
    have hM_tr : ∀ k : Fin 2, Matrix.trace ((M k)ᵀ * M k) = 2 := by
      intro k
      rw [(hM_orth k).1.1]
      simp [Matrix.trace]
    have hM_opt : ∀ (k : Fin 2) (R : Matrix (Fin 2) (Fin 2) ℝ), IsOrthogonal R →
        Matrix.trace (Rᵀ * M k) ≤ Matrix.trace ((M k)ᵀ * M k) := by
      intro k R hR
      rw [hM_tr k]
      simpa using trace_orth_mul_orth_le_dim hR (hM_orth k).1
    have hMg : M_glob = 0 := by
      unfold M_glob weightedCentroid
      rw [Fin.sum_univ_two]
      ext i j
      fin_cases i <;> fin_cases j <;> simp [p, M, quarterTurn2D]
    have hglob_tr : ∀ R_glob : Matrix (Fin 2) (Fin 2) ℝ, Matrix.trace (R_globᵀ * M_glob) = 0 := by
      intro R_glob; rw [hMg, Matrix.mul_zero, Matrix.trace_zero]
    have hsec_tr : (∑ k : Fin 2, p k * Matrix.trace ((M k)ᵀ * M k)) = 2 := by
      rw [Fin.sum_univ_two, hM_tr 0, hM_tr 1]
      simp [p]; ring
    have hM_frob : ∀ k : Fin 2, frobSq (M k) = 2 := by
      intro k
      rw [frobSq_eq_trace_transpose_mul, hM_tr k]
    have hvar : (∑ k : Fin 2, p k * frobSq (M k - M_glob)) = 2 := by
      rw [hMg]
      simp_rw [sub_zero, hM_frob]
      rw [Fin.sum_univ_two]; simp [p]; ring
    have hglob_m : ∀ R_glob : Matrix (Fin 2) (Fin 2) ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) R_glob)
          ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)] = 0 := by
      intro R_glob
      rw [motherEnergy_mat_eq_neg_trace, hglob_tr R_glob, neg_zero]
    have hsec_m : (∑ k : Fin 2, p k *
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) (M k))
          ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)]) = -2 := by
      simp_rw [motherEnergy_mat_eq_neg_trace, mul_neg, Finset.sum_neg_distrib, hsec_tr]
    exact ⟨hp_pos, hp_sum, hM_orth, hM_opt, hMg, hglob_tr, hsec_tr, hvar, hglob_m, hsec_m⟩

end BaseSectorProcrustesDominance

/-! ============================================================================
    SECTION 4 — COMPETING-BASIN ESCAPE & SHIFTED GOLDILOCKS WINDOW (DUAL SPINE-ROOTED)
    ============================================================================ -/

section CompetingBasinShiftedGoldilocks

/-- Competing-basin spherical energy with ambient rival memory weight `w_err` and contrastive
suppression control `α_ctrl`:
`E_comp(z) = -(1/2) ⟨z_pos, z⟩² - ((w_err - α_ctrl)/2) ⟨z_err, z⟩²`. -/
noncomputable def competingBasinEnergy {D : ℕ} (w_err α_ctrl : ℝ)
    (z_pos z_err z : Fin D → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * (dotProduct z_pos z) ^ 2
    - ((w_err - α_ctrl) / 2 : ℝ) * (dotProduct z_err z) ^ 2

/-- Signed competing-basin coupling operator
`J_comp = z_pos z_posᵀ + (w_err - α_ctrl) z_err z_errᵀ`. -/
def competingBasinCouplingMat {D : ℕ} (w_err α_ctrl : ℝ) (z_pos z_err : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  Matrix.vecMulVec z_pos z_pos + (w_err - α_ctrl) • Matrix.vecMulVec z_err z_err

/-- Quaternion-lift competing-basin energy on `ℍ ≅ ℝ⁴`. -/
noncomputable def quatCompetingEnergy (w_err α_ctrl : ℝ) (q_pos q_err x : ℍ) : ℝ :=
  -(1 / 2 : ℝ) * (inner ℝ q_pos x) ^ 2
    - ((w_err - α_ctrl) / 2 : ℝ) * (inner ℝ q_err x) ^ 2

/-- Ambient quaternion gradient of `quatCompetingEnergy w_err α_ctrl q_pos q_err` at `x : ℍ`. -/
noncomputable def quatCompetingGrad (w_err α_ctrl : ℝ) (q_pos q_err x : ℍ) : ℍ :=
  (-(inner ℝ q_pos x)) • q_pos + ((α_ctrl - w_err) * inner ℝ q_err x) • q_err

private lemma competingBasinEnergy_eq_contrastive {D : ℕ} (w_err α_ctrl : ℝ)
    (z_pos z_err z : Fin D → ℝ) :
    competingBasinEnergy w_err α_ctrl z_pos z_err z
      = contrastiveEnergy (α_ctrl - w_err) z_pos z_err z := by
  unfold competingBasinEnergy contrastiveEnergy
  ring

private lemma competingBasinCouplingMat_eq_contrastive {D : ℕ} (w_err α_ctrl : ℝ)
    (z_pos z_err : Fin D → ℝ) :
    competingBasinCouplingMat w_err α_ctrl z_pos z_err
      = contrastiveCouplingMat (α_ctrl - w_err) z_pos z_err := by
  unfold competingBasinCouplingMat contrastiveCouplingMat
  ext i j
  simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
  ring

private lemma quatCompetingEnergy_eq_contrastive (w_err α_ctrl : ℝ) (q_pos q_err : ℍ) :
    quatCompetingEnergy w_err α_ctrl q_pos q_err
      = quatContrastiveEnergy (α_ctrl - w_err) q_pos q_err := by
  funext x
  unfold quatCompetingEnergy quatContrastiveEnergy
  ring

private lemma quatCompetingGrad_eq_contrastive (w_err α_ctrl : ℝ) (q_pos q_err x : ℍ) :
    quatCompetingGrad w_err α_ctrl q_pos q_err x
      = quatContrastiveGrad (α_ctrl - w_err) q_pos q_err x := rfl

private lemma competing_geodesic_slope_trig {c w : ℝ}
    (hc0 : 0 < c) (hc1 : c < 1) :
    let s := Real.sqrt (1 - c ^ 2)
    let φ := Real.arccos c
    let f' : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        + w * Real.cos θ * Real.sin θ
    let f'' : ℝ → ℝ := fun θ =>
      Real.cos (2 * θ - 2 * φ) + w * Real.cos (2 * θ)
    (∀ θ : ℝ, f' θ = (1 / 2 : ℝ) * Real.sin (2 * θ - 2 * φ) + (w / 2 : ℝ) * Real.sin (2 * θ)) ∧
    (∀ θ : ℝ, HasDerivAt f' (f'' θ) θ) ∧
    f' (φ / 2) = ((w - 1) / 2 : ℝ) * s := by
  dsimp only
  set s := Real.sqrt (1 - c ^ 2)
  set φ := Real.arccos c
  have hcosφ : Real.cos φ = c := Real.cos_arccos (by linarith) (le_of_lt hc1)
  have hsinφ : Real.sin φ = s := Real.sin_arccos c
  have htrig : ∀ θ : ℝ,
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          + w * Real.cos θ * Real.sin θ
        = (1 / 2 : ℝ) * Real.sin (2 * θ - 2 * φ) + (w / 2 : ℝ) * Real.sin (2 * θ) := by
    intro θ
    have h1 : c * Real.cos θ + s * Real.sin θ = Real.cos (θ - φ) := by
      rw [Real.cos_sub, hcosφ, hsinφ]; ring
    have h2 : -c * Real.sin θ + s * Real.cos θ = -Real.sin (θ - φ) := by
      rw [Real.sin_sub, hcosφ, hsinφ]; ring
    rw [h1, h2]
    have hs1 : Real.sin (2 * θ - 2 * φ) = 2 * Real.sin (θ - φ) * Real.cos (θ - φ) := by
      have : 2 * θ - 2 * φ = 2 * (θ - φ) := by ring
      rw [this, Real.sin_two_mul]
    have hs2 : Real.sin (2 * θ) = 2 * Real.sin θ * Real.cos θ := Real.sin_two_mul θ
    rw [hs1, hs2]
    ring
  have hderiv : ∀ θ : ℝ, HasDerivAt
      (fun τ => -(c * Real.cos τ + s * Real.sin τ) * (-c * Real.sin τ + s * Real.cos τ)
        + w * Real.cos τ * Real.sin τ)
      (Real.cos (2 * θ - 2 * φ) + w * Real.cos (2 * θ)) θ := by
    intro θ
    have heq : (fun τ => -(c * Real.cos τ + s * Real.sin τ) * (-c * Real.sin τ + s * Real.cos τ)
          + w * Real.cos τ * Real.sin τ)
        = fun τ => (1 / 2 : ℝ) * Real.sin (2 * τ - 2 * φ) + (w / 2 : ℝ) * Real.sin (2 * τ) :=
      funext htrig
    rw [heq]
    have hlin1 : HasDerivAt (fun τ => 2 * τ - 2 * φ) 2 θ := by
      simpa using ((hasDerivAt_id θ).const_mul (2 : ℝ)).sub_const (2 * φ)
    have hlin2 : HasDerivAt (fun τ => 2 * τ) 2 θ := by
      simpa using (hasDerivAt_id θ).const_mul (2 : ℝ)
    have hd1 := ((Real.hasDerivAt_sin (2 * θ - 2 * φ)).comp θ hlin1).const_mul (1 / 2 : ℝ)
    have hd2 := ((Real.hasDerivAt_sin (2 * θ)).comp θ hlin2).const_mul (w / 2 : ℝ)
    convert hd1.add hd2 using 1
    ring
  have hmid :
      -(c * Real.cos (φ / 2) + s * Real.sin (φ / 2)) *
          (-c * Real.sin (φ / 2) + s * Real.cos (φ / 2))
        + w * Real.cos (φ / 2) * Real.sin (φ / 2)
      = ((w - 1) / 2 : ℝ) * s := by
    rw [htrig (φ / 2)]
    have harg1 : 2 * (φ / 2) - 2 * φ = -φ := by ring
    have harg2 : 2 * (φ / 2) = φ := by ring
    rw [harg1, harg2, Real.sin_neg, hsinφ]
    ring
  exact ⟨htrig, hderiv, hmid⟩

private lemma competing_global_spherical_min_at_crit {D : ℕ} (w_err θ_star : ℝ)
    (z_pos z_err : Fin D → ℝ)
    (hzp : dotProduct z_pos z_pos = 1) (hze : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) (hc1 : dotProduct z_pos z_err < 1)
    (hcrit : -(dotProduct z_pos z_err * Real.cos θ_star
        + Real.sqrt (1 - dotProduct z_pos z_err ^ 2) * Real.sin θ_star)
      * (-(dotProduct z_pos z_err) * Real.sin θ_star
        + Real.sqrt (1 - dotProduct z_pos z_err ^ 2) * Real.cos θ_star)
      + w_err * Real.cos θ_star * Real.sin θ_star = 0)
    (hcurv : 0 < Real.cos (2 * θ_star - 2 * Real.arccos (dotProduct z_pos z_err))
      + w_err * Real.cos (2 * θ_star))
    (hE_neg : competingBasinEnergy w_err 0 z_pos z_err (geodesicArc z_pos z_err θ_star) < 0) :
    let c := dotProduct z_pos z_err
    let z_star := geodesicArc z_pos z_err θ_star
    let w_star := geodesicArc z_pos z_err (θ_star + Real.pi / 2)
    let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
    let E_star := competingBasinEnergy w_err 0 z_pos z_err z_star
    ∀ z : Fin D → ℝ, dotProduct z z = 1 →
      let r1 := dotProduct z_star z
      let r2 := dotProduct w_star z
      let z_perp := z - r1 • z_star - r2 • w_star
      competingBasinEnergy w_err 0 z_pos z_err z - E_star
        = (-E_star) * dotProduct z_perp z_perp + (curv / 2 : ℝ) * r2 ^ 2 ∧
      E_star ≤ competingBasinEnergy w_err 0 z_pos z_err z ∧
      (E_star < competingBasinEnergy w_err 0 z_pos z_err z ↔ z ≠ z_star ∧ z ≠ -z_star) := by
  dsimp only
  set c := dotProduct z_pos z_err
  set s := Real.sqrt (1 - c ^ 2)
  set φ := Real.arccos c
  set v_perp := geodesicTangent z_pos z_err
  set z_star := geodesicArc z_pos z_err θ_star
  set w_star := geodesicArc z_pos z_err (θ_star + Real.pi / 2)
  set curv := Real.cos (2 * θ_star - 2 * φ) + w_err * Real.cos (2 * θ_star)
  set E_star := competingBasinEnergy w_err 0 z_pos z_err z_star
  have h1mc2 : 0 < 1 - c ^ 2 := by nlinarith [hc0, hc1]
  have hs_pos : 0 < s := Real.sqrt_pos.mpr h1mc2
  have hs_sq : s ^ 2 = 1 - c ^ 2 := Real.sq_sqrt (le_of_lt h1mc2)
  have hcosφ : Real.cos φ = c := Real.cos_arccos (by linarith) (le_of_lt hc1)
  have hsinφ : Real.sin φ = s := Real.sin_arccos c
  have hv_err : dotProduct z_err v_perp = 0 := by
    unfold v_perp geodesicTangent
    rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      dotProduct_comm z_err z_pos, hze]
    change (1 / s) * (c - c * 1) = 0; ring
  have hv_u : dotProduct v_perp v_perp = 1 := by
    unfold v_perp geodesicTangent
    rw [smul_dotProduct, dotProduct_smul, sub_dotProduct, dotProduct_sub, dotProduct_sub,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hzp, hze, dotProduct_comm z_err z_pos]
    change (1 / s) * ((1 / s) * (1 - c * c - (c * c - c * (c * 1)))) = 1
    field_simp [hs_pos.ne']
    linarith [hs_sq]
  have hz_pos_decomp : z_pos = c • z_err + s • v_perp := by
    unfold v_perp geodesicTangent
    change z_pos = c • z_err + s • ((1 / s) • (z_pos - c • z_err))
    rw [smul_smul, mul_one_div_cancel hs_pos.ne', one_smul]
    abel
  have hw_eq : w_star = (-Real.sin θ_star) • z_err + Real.cos θ_star • v_perp := by
    unfold w_star geodesicArc
    rw [Real.cos_add_pi_div_two, Real.sin_add_pi_div_two]
  have hzs_u : dotProduct z_star z_star = 1 := by
    unfold z_star geodesicArc
    rw [add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hze, hv_u, hv_err, dotProduct_comm v_perp z_err, hv_err]
    nlinarith [Real.sin_sq_add_cos_sq θ_star]
  have hws_u : dotProduct w_star w_star = 1 := by
    rw [hw_eq, add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hze, hv_u, hv_err, dotProduct_comm v_perp z_err, hv_err]
    nlinarith [Real.sin_sq_add_cos_sq θ_star]
  have hzw : dotProduct z_star w_star = 0 := by
    rw [hw_eq]
    unfold z_star geodesicArc
    rw [add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hze, hv_u, hv_err, dotProduct_comm v_perp z_err, hv_err]
    ring
  have hz_err_eq : z_err = Real.cos θ_star • z_star - Real.sin θ_star • w_star := by
    rw [hw_eq]
    ext i
    simp only [z_star, geodesicArc, v_perp, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    have hcs := Real.sin_sq_add_cos_sq θ_star
    calc z_err i = (Real.sin θ_star ^ 2 + Real.cos θ_star ^ 2) * z_err i := by rw [hcs, one_mul]
      _ = Real.cos θ_star * (Real.cos θ_star * z_err i + Real.sin θ_star * geodesicTangent z_pos z_err i)
          - Real.sin θ_star * (-Real.sin θ_star * z_err i + Real.cos θ_star * geodesicTangent z_pos z_err i) := by ring
  have hv_perp_eq : v_perp = Real.sin θ_star • z_star + Real.cos θ_star • w_star := by
    rw [hw_eq]
    ext i
    simp only [z_star, geodesicArc, v_perp, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    have hcs := Real.sin_sq_add_cos_sq θ_star
    calc geodesicTangent z_pos z_err i
        = (Real.sin θ_star ^ 2 + Real.cos θ_star ^ 2) * geodesicTangent z_pos z_err i := by rw [hcs, one_mul]
      _ = Real.sin θ_star * (Real.cos θ_star * z_err i + Real.sin θ_star * geodesicTangent z_pos z_err i)
          + Real.cos θ_star * (-Real.sin θ_star * z_err i + Real.cos θ_star * geodesicTangent z_pos z_err i) := by ring
  have hz_pos_eq : z_pos = (c * Real.cos θ_star + s * Real.sin θ_star) • z_star
      + (-c * Real.sin θ_star + s * Real.cos θ_star) • w_star := by
    rw [hz_pos_decomp, hz_err_eq, hv_perp_eq]
    ext i; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hE_star_val : E_star = -(1 / 2 : ℝ) * (c * Real.cos θ_star + s * Real.sin θ_star) ^ 2
      - (w_err / 2 : ℝ) * (Real.cos θ_star) ^ 2 := by
    dsimp only [E_star]
    unfold competingBasinEnergy
    rw [hz_pos_eq, hz_err_eq, add_dotProduct, sub_dotProduct, smul_dotProduct, smul_dotProduct,
      smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hzs_u, dotProduct_comm w_star z_star, hzw]
    ring
  have hcurv_alg : curv = (c * Real.cos θ_star + s * Real.sin θ_star) ^ 2
      - (-c * Real.sin θ_star + s * Real.cos θ_star) ^ 2
      + w_err * ((Real.cos θ_star) ^ 2 - (Real.sin θ_star) ^ 2) := by
    dsimp only [curv]
    have h1 : Real.cos (2 * θ_star - 2 * φ) = Real.cos (θ_star - φ) ^ 2 - Real.sin (θ_star - φ) ^ 2 := by
      have : 2 * θ_star - 2 * φ = 2 * (θ_star - φ) := by ring
      rw [this, Real.cos_two_mul']
    have h2 : Real.cos (2 * θ_star) = Real.cos θ_star ^ 2 - Real.sin θ_star ^ 2 :=
      Real.cos_two_mul' θ_star
    have h3 : Real.cos (θ_star - φ) = c * Real.cos θ_star + s * Real.sin θ_star := by
      rw [Real.cos_sub, hcosφ, hsinφ]; ring
    have h4 : Real.sin (θ_star - φ) = -(-c * Real.sin θ_star + s * Real.cos θ_star) := by
      rw [Real.sin_sub, hcosφ, hsinφ]; ring
    rw [h1, h2, h3, h4]
    ring
  intro z hz
  set r1 := dotProduct z_star z
  set r2 := dotProduct w_star z
  set z_perp := z - r1 • z_star - r2 • w_star
  have hzp_sq : dotProduct z_perp z_perp = 1 - r1 ^ 2 - r2 ^ 2 := by
    simp only [z_perp, sub_dotProduct, dotProduct_sub, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, hz, hzs_u, hws_u, hzw,
      dotProduct_comm w_star z_star, dotProduct_comm z z_star, dotProduct_comm z w_star]
    dsimp only [r1, r2]
    ring
  have hze_z : dotProduct z_err z = Real.cos θ_star * r1 - Real.sin θ_star * r2 := by
    rw [hz_err_eq, sub_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
  have hzp_z : dotProduct z_pos z = (c * Real.cos θ_star + s * Real.sin θ_star) * r1
      + (-c * Real.sin θ_star + s * Real.cos θ_star) * r2 := by
    rw [hz_pos_eq, add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
  have hdecomp : competingBasinEnergy w_err 0 z_pos z_err z - E_star
      = (-E_star) * dotProduct z_perp z_perp + (curv / 2 : ℝ) * r2 ^ 2 := by
    have hE_z : competingBasinEnergy w_err 0 z_pos z_err z
        = -(1 / 2 : ℝ) * ((c * Real.cos θ_star + s * Real.sin θ_star) * r1
            + (-c * Real.sin θ_star + s * Real.cos θ_star) * r2) ^ 2
          - (w_err / 2 : ℝ) * (Real.cos θ_star * r1 - Real.sin θ_star * r2) ^ 2 := by
      unfold competingBasinEnergy; rw [hzp_z, hze_z]; ring
    rw [hE_z, hE_star_val, hzp_sq, hcurv_alg]
    set A := c * Real.cos θ_star + s * Real.sin θ_star
    set B := -c * Real.sin θ_star + s * Real.cos θ_star
    have hcrit' : -A * B + w_err * Real.cos θ_star * Real.sin θ_star = 0 := hcrit
    have hpoly :
        (-(1 / 2 : ℝ) * (A * r1 + B * r2) ^ 2 - (w_err / 2 : ℝ) * (Real.cos θ_star * r1 - Real.sin θ_star * r2) ^ 2)
          - (-(1 / 2 : ℝ) * A ^ 2 - (w_err / 2 : ℝ) * (Real.cos θ_star) ^ 2)
        = (-( -(1 / 2 : ℝ) * A ^ 2 - (w_err / 2 : ℝ) * (Real.cos θ_star) ^ 2)) * (1 - r1 ^ 2 - r2 ^ 2)
          + ((A ^ 2 - B ^ 2 + w_err * ((Real.cos θ_star) ^ 2 - (Real.sin θ_star) ^ 2)) / 2 : ℝ) * r2 ^ 2
          + r1 * r2 * (-A * B + w_err * Real.cos θ_star * Real.sin θ_star) := by ring
    rw [hpoly, hcrit', mul_zero, add_zero]
  have hle : E_star ≤ competingBasinEnergy w_err 0 z_pos z_err z := by
    have h1 : 0 ≤ (-E_star) * dotProduct z_perp z_perp :=
      mul_nonneg (by linarith) (dotProduct_self_nonneg z_perp)
    have h2 : 0 ≤ (curv / 2 : ℝ) * r2 ^ 2 := mul_nonneg (by linarith) (sq_nonneg r2)
    linarith
  have hlt_iff : E_star < competingBasinEnergy w_err 0 z_pos z_err z ↔ z ≠ z_star ∧ z ≠ -z_star := by
    constructor
    · intro hlt
      refine ⟨fun h => ?_, fun h => ?_⟩
      · rw [h] at hlt; exact lt_irrefl _ hlt
      · have hnegE : competingBasinEnergy w_err 0 z_pos z_err (-z_star) = E_star := by
          unfold E_star competingBasinEnergy; simp [dotProduct_neg]
        rw [h, hnegE] at hlt; exact lt_irrefl _ hlt
    · rintro ⟨hne1, hne2⟩
      by_contra hle'
      have heq : competingBasinEnergy w_err 0 z_pos z_err z - E_star = 0 := by linarith
      rw [hdecomp] at heq
      have h1_nn : 0 ≤ (-E_star) * dotProduct z_perp z_perp :=
        mul_nonneg (by linarith) (dotProduct_self_nonneg z_perp)
      have h2_nn : 0 ≤ (curv / 2 : ℝ) * r2 ^ 2 := mul_nonneg (by linarith) (sq_nonneg r2)
      have h1z : (-E_star) * dotProduct z_perp z_perp = 0 := by linarith
      have h2z : (curv / 2 : ℝ) * r2 ^ 2 = 0 := by linarith
      have hzp0 : dotProduct z_perp z_perp = 0 := by
        rcases mul_eq_zero.mp h1z with hbad | hok
        · linarith
        · exact hok
      have hr20 : r2 = 0 := by
        rcases mul_eq_zero.mp h2z with hbad | hok
        · linarith
        · exact sq_eq_zero_iff.mp hok
      have hv0 : z_perp = 0 := (dotProduct_self_eq_zero_iff z_perp).mp hzp0
      have hz_col : z = r1 • z_star := by
        have : z - r1 • z_star - 0 • w_star = 0 := by simpa [z_perp, hr20] using hv0
        rw [zero_smul, sub_zero, sub_eq_zero] at this
        exact this
      have hr1_sq : r1 ^ 2 = 1 := by
        rw [hzp0, hr20] at hzp_sq; linarith
      rcases sq_eq_one_iff.mp hr1_sq with h1 | hm1
      · exact hne1 (by rw [hz_col, h1, one_smul])
      · exact hne2 (by rw [hz_col, hm1, neg_one_smul])
  exact ⟨hdecomp, hle, hlt_iff⟩

private lemma competing_basin_gt_one {D : ℕ} (w_err : ℝ) (z_pos z_err : Fin D → ℝ)
    (hzp : dotProduct z_pos z_pos = 1) (hze : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) (hc1 : dotProduct z_pos z_err < 1)
    (hw1 : 1 < w_err) :
    let c := dotProduct z_pos z_err
    let s := Real.sqrt (1 - c ^ 2)
    let γ := geodesicArc z_pos z_err
    let f0' : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        + w_err * Real.cos θ * Real.sin θ
    competingBasinEnergy w_err 0 z_pos z_err z_err
      < competingBasinEnergy w_err 0 z_pos z_err z_pos ∧
    f0' (Real.arccos c / 2) = ((w_err - 1) / 2 : ℝ) * s ∧
    0 < f0' (Real.arccos c / 2) ∧
    ∃ θ_star : ℝ,
      0 < θ_star ∧ θ_star < Real.arccos c / 2 ∧
      dotProduct (γ θ_star) z_pos < dotProduct (γ θ_star) z_err ∧
      f0' θ_star = 0 ∧
      (let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
       HasDerivAt f0' curv θ_star ∧ 0 < curv) ∧
      competingBasinEnergy w_err 0 z_pos z_err (γ θ_star) < 0 ∧
      (∀ z : Fin D → ℝ, dotProduct z z = 1 →
        let z_star := γ θ_star
        let w_star := γ (θ_star + Real.pi / 2)
        let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
        let E_star := competingBasinEnergy w_err 0 z_pos z_err z_star
        let r1 := dotProduct z_star z
        let r2 := dotProduct w_star z
        let z_perp := z - r1 • z_star - r2 • w_star
        competingBasinEnergy w_err 0 z_pos z_err z - E_star
          = (-E_star) * dotProduct z_perp z_perp + (curv / 2 : ℝ) * r2 ^ 2 ∧
        E_star ≤ competingBasinEnergy w_err 0 z_pos z_err z ∧
        (E_star < competingBasinEnergy w_err 0 z_pos z_err z ↔ z ≠ z_star ∧ z ≠ -z_star)) ∧
      (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
        let E_star := competingBasinEnergy w_err 0 z_pos z_err (γ θ_star)
        let g_star : ℝ → ℝ :=
          fun τ => competingBasinEnergy w_err 0 z_pos z_err (transverseArc (γ θ_star) w τ)
        let g_star' : ℝ → ℝ := fun τ => (-2 * E_star) * Real.cos τ * Real.sin τ
        (∀ τ, HasDerivAt g_star (g_star' τ) τ) ∧
        g_star' 0 = 0 ∧
        HasDerivAt g_star' (-2 * E_star) 0 ∧
        0 < -2 * E_star ∧
        (∀ τ : ℝ, Real.sin τ ≠ 0 → g_star 0 < g_star τ)) := by
  dsimp only
  set c := dotProduct z_pos z_err
  set s := Real.sqrt (1 - c ^ 2)
  set φ := Real.arccos c
  set γ := geodesicArc z_pos z_err
  set f0' : ℝ → ℝ := fun θ =>
    -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
      + w_err * Real.cos θ * Real.sin θ
  have h1mc2 : 0 < 1 - c ^ 2 := by nlinarith [hc0, hc1]
  have hs_pos : 0 < s := Real.sqrt_pos.mpr h1mc2
  have hcosφ : Real.cos φ = c := Real.cos_arccos (by linarith) (le_of_lt hc1)
  have hsinφ : Real.sin φ = s := Real.sin_arccos c
  have hφ_pos : 0 < φ := by
    rw [← Real.arccos_one]
    exact Real.arccos_lt_arccos (by linarith) hc1 le_rfl
  have hφ_lt_pi2 : φ < Real.pi / 2 := by
    rw [← Real.arccos_zero]
    exact Real.arccos_lt_arccos (by linarith) hc0 (le_of_lt hc1)
  have hgap := (contrastive_trajectory_basin_separation.2.1 (-w_err) z_pos z_err hzp hze hc0 hc1).2.2.2.1
  have htrig := competing_geodesic_slope_trig (w := w_err) hc0 hc1
  have hinv : competingBasinEnergy w_err 0 z_pos z_err z_err
      < competingBasinEnergy w_err 0 z_pos z_err z_pos := by
    rw [competingBasinEnergy_eq_contrastive, competingBasinEnergy_eq_contrastive,
      show (0 : ℝ) - w_err = -w_err by ring, ← sub_neg, hgap]
    exact mul_neg_of_neg_of_pos (by linarith) h1mc2
  have hmid_val : f0' (φ / 2) = ((w_err - 1) / 2 : ℝ) * s := htrig.2.2
  have hmid_pos : 0 < ((w_err - 1) / 2 : ℝ) * s := mul_pos (by linarith) hs_pos
  have hf0'_cont : ContinuousOn f0' (Set.Icc 0 (φ / 2)) :=
    (continuous_iff_continuousAt.mpr fun θ => (htrig.2.1 θ).continuousAt).continuousOn
  have hf0'_0 : f0' 0 = -c * s := by
    dsimp only [f0']
    rw [Real.cos_zero, Real.sin_zero]
    ring
  have hf0'_0_neg : f0' 0 < 0 := by
    rw [hf0'_0]
    have hcs : 0 < c * s := mul_pos hc0 hs_pos
    linarith
  have hf0'_mid_pos : 0 < f0' (φ / 2) := by rw [hmid_val]; exact hmid_pos
  have hivt : (0 : ℝ) ∈ Set.Ioo (f0' 0) (f0' (φ / 2)) := ⟨hf0'_0_neg, hf0'_mid_pos⟩
  rcases intermediate_value_Ioo (by linarith : (0 : ℝ) ≤ φ / 2) hf0'_cont hivt with
    ⟨θ_star, ⟨hθ_pos, hθ_lt⟩, hθ_zero⟩
  have hv_dot_pos : dotProduct z_pos (geodesicTangent z_pos z_err) = s := by
    unfold geodesicTangent
    rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, smul_eq_mul, hzp]
    change (1 / s) * (1 - c * c) = s
    have hs_sq : s ^ 2 = 1 - c ^ 2 := Real.sq_sqrt (le_of_lt h1mc2)
    field_simp [hs_pos.ne']
    linarith [hs_sq]
  have hv_dot_err : dotProduct z_err (geodesicTangent z_pos z_err) = 0 := by
    unfold geodesicTangent
    rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      dotProduct_comm z_err z_pos, hze]
    change (1 / s) * (c - c * 1) = 0
    ring
  have hdot_pos : dotProduct (γ θ_star) z_pos = Real.cos (φ - θ_star) := by
    rw [dotProduct_comm]
    unfold γ geodesicArc
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      hv_dot_pos, Real.cos_sub, hcosφ, hsinφ]
    change Real.cos θ_star * c + Real.sin θ_star * s = c * Real.cos θ_star + s * Real.sin θ_star
    ring
  have hdot_err : dotProduct (γ θ_star) z_err = Real.cos θ_star := by
    rw [dotProduct_comm]
    unfold γ geodesicArc
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      hze, hv_dot_err]
    ring
  have hcloser : dotProduct (γ θ_star) z_pos < dotProduct (γ θ_star) z_err := by
    rw [hdot_pos, hdot_err]
    exact Real.strictAntiOn_cos ⟨le_of_lt hθ_pos, by linarith [Real.pi_pos]⟩
      ⟨by linarith, by linarith [Real.pi_pos]⟩ (by linarith)
  set curv := Real.cos (2 * θ_star - 2 * φ) + w_err * Real.cos (2 * θ_star)
  have hcurv_pos : 0 < curv := by
    have hsin2θ_pos : 0 < Real.sin (2 * θ_star) :=
      Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
    have htrig0 : f0' θ_star = (1 / 2 : ℝ) * Real.sin (2 * θ_star - 2 * φ) + (w_err / 2 : ℝ) * Real.sin (2 * θ_star) :=
      htrig.1 θ_star
    rw [hθ_zero] at htrig0
    have hw_sin : w_err * Real.sin (2 * θ_star) = Real.sin (2 * φ - 2 * θ_star) := by
      have hneg : Real.sin (2 * θ_star - 2 * φ) = -Real.sin (2 * φ - 2 * θ_star) := by
        rw [← Real.sin_neg]; congr 1; ring
      rw [hneg] at htrig0
      linarith
    have hprod : Real.sin (2 * θ_star) * curv = 2 * c * s := by
      dsimp only [curv]
      have hcos_neg : Real.cos (2 * θ_star - 2 * φ) = Real.cos (2 * φ - 2 * θ_star) := by
        rw [← Real.cos_neg]; congr 1; ring
      rw [hcos_neg]
      calc Real.sin (2 * θ_star) * (Real.cos (2 * φ - 2 * θ_star) + w_err * Real.cos (2 * θ_star))
          = Real.sin (2 * θ_star) * Real.cos (2 * φ - 2 * θ_star)
            + Real.cos (2 * θ_star) * (w_err * Real.sin (2 * θ_star)) := by ring
        _ = Real.sin (2 * θ_star) * Real.cos (2 * φ - 2 * θ_star)
            + Real.cos (2 * θ_star) * Real.sin (2 * φ - 2 * θ_star) := by rw [hw_sin]
        _ = Real.sin (2 * θ_star + (2 * φ - 2 * θ_star)) := (Real.sin_add _ _).symm
        _ = Real.sin (2 * φ) := by congr 1; ring
        _ = 2 * Real.sin φ * Real.cos φ := Real.sin_two_mul φ
        _ = 2 * c * s := by rw [hsinφ, hcosφ]; ring
    have h2cs : 0 < 2 * c * s := by positivity
    exact pos_of_mul_pos_right (by linarith : 0 < Real.sin (2 * θ_star) * curv) (le_of_lt hsin2θ_pos)
  have hE_star_neg : competingBasinEnergy w_err 0 z_pos z_err (γ θ_star) < 0 := by
    unfold competingBasinEnergy
    rw [dotProduct_comm z_pos (γ θ_star), dotProduct_comm z_err (γ θ_star), hdot_pos, hdot_err]
    have hcos_pos : 0 < Real.cos θ_star :=
      Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], by linarith⟩
    have hsq1 : 0 ≤ (Real.cos (φ - θ_star)) ^ 2 := sq_nonneg _
    have hsq2 : 0 < (Real.cos θ_star) ^ 2 := sq_pos_of_pos hcos_pos
    have ht2 : 0 < ((w_err - 0) / 2 : ℝ) * (Real.cos θ_star) ^ 2 := mul_pos (by linarith) hsq2
    linarith
  have hglob_min := competing_global_spherical_min_at_crit w_err θ_star z_pos z_err hzp hze
    hc0 hc1 hθ_zero hcurv_pos hE_star_neg
  refine ⟨hinv, hmid_val, hf0'_mid_pos,
    θ_star, hθ_pos, hθ_lt, hcloser, hθ_zero, ⟨htrig.2.1 θ_star, hcurv_pos⟩, hE_star_neg,
    hglob_min, ?_⟩
  intro w hw hwp hwe
  set E_star := competingBasinEnergy w_err 0 z_pos z_err (γ θ_star)
  have hE_trans : ∀ τ : ℝ,
      competingBasinEnergy w_err 0 z_pos z_err (transverseArc (γ θ_star) w τ)
        = E_star * (Real.cos τ) ^ 2 := by
    intro τ
    dsimp only [E_star]
    unfold competingBasinEnergy transverseArc
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_add, dotProduct_smul,
      dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, hwp, hwe]
    ring
  have hg_deriv : ∀ τ : ℝ,
      HasDerivAt (fun u => competingBasinEnergy w_err 0 z_pos z_err (transverseArc (γ θ_star) w u))
        ((-2 * E_star) * Real.cos τ * Real.sin τ) τ := by
    intro τ
    have hfn : (fun u => competingBasinEnergy w_err 0 z_pos z_err (transverseArc (γ θ_star) w u))
        = fun u => E_star * (Real.cos u) ^ 2 := funext hE_trans
    rw [hfn]
    have hsq := (hasDerivAt_pow 2 (Real.cos τ)).comp τ (Real.hasDerivAt_cos τ)
    convert hsq.const_mul E_star using 1
    ring
  have hg_d2 : HasDerivAt (fun τ => (-2 * E_star) * Real.cos τ * Real.sin τ) (-2 * E_star) 0 := by
    have hp := ((Real.hasDerivAt_cos 0).const_mul (-2 * E_star)).fun_mul (Real.hasDerivAt_sin 0)
    convert hp using 1
    simp [Real.cos_zero, Real.sin_zero]
  refine ⟨hg_deriv, by simp, hg_d2, by linarith, fun τ hsin => ?_⟩
  rw [hE_trans τ, hE_trans 0, Real.cos_zero]
  have hsin2 : 0 < (Real.sin τ) ^ 2 := sq_pos_of_ne_zero hsin
  have hcs : (Real.cos τ) ^ 2 = 1 - (Real.sin τ) ^ 2 := by linarith [Real.sin_sq_add_cos_sq τ]
  rw [hcs]
  have hp : 0 < (-E_star) * (Real.sin τ) ^ 2 := mul_pos (by linarith) hsin2
  linarith

private lemma competing_basin_part_a {D : ℕ} (w_err : ℝ) (z_pos z_err : Fin D → ℝ)
    (hzp : dotProduct z_pos z_pos = 1) (hze : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) (hc1 : dotProduct z_pos z_err < 1) :
    let c := dotProduct z_pos z_err
    let s := Real.sqrt (1 - c ^ 2)
    let γ := geodesicArc z_pos z_err
    let m_unit := sphereMidpoint z_pos z_err
    let f0 : ℝ → ℝ := fun θ => competingBasinEnergy w_err 0 z_pos z_err (γ θ)
    let f0' : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        + w_err * Real.cos θ * Real.sin θ
    (∀ α_ctrl z, competingBasinEnergy w_err α_ctrl z_pos z_err z
      = contrastiveEnergy (α_ctrl - w_err) z_pos z_err z) ∧
    (w_err = 0 →
      (∀ z, competingBasinEnergy w_err 0 z_pos z_err z = posOnlyEnergy z_pos z) ∧
      (∀ θ : ℝ, HasDerivAt f0 (f0' θ) θ) ∧
      (∀ θ : ℝ, 0 ≤ θ → θ < Real.arccos c → f0' θ < 0) ∧
      f0' (Real.arccos c) = 0 ∧
      (∀ z : Fin D → ℝ, dotProduct z z = 1 →
        competingBasinEnergy w_err 0 z_pos z_err z_pos ≤ competingBasinEnergy w_err 0 z_pos z_err z ∧
        (competingBasinEnergy w_err 0 z_pos z_err z_pos < competingBasinEnergy w_err 0 z_pos z_err z
          ↔ z ≠ z_pos ∧ z ≠ -z_pos))) ∧
    (0 ≤ w_err →
      competingBasinEnergy w_err 0 z_pos z_err z_err = -(w_err + c ^ 2) / 2 ∧
      competingBasinEnergy w_err 0 z_pos z_err z_err < 0 ∧
      (∀ θ, HasDerivAt f0 (f0' θ) θ) ∧
      f0' (Real.arccos c) = w_err * c * s ∧
      (0 < w_err → 0 < f0' (Real.arccos c)) ∧
      HasDerivAt f0' (w_err + 2 * c ^ 2 - 1) 0 ∧
      (0 < w_err + 2 * c ^ 2 - 1 ↔ 1 - 2 * c ^ 2 < w_err) ∧
      (competingBasinEnergy w_err 0 z_pos z_err m_unit
          < competingBasinEnergy w_err 0 z_pos z_err z_pos
        ↔ 1 < w_err * (1 + 2 * c)) ∧
      (competingBasinEnergy w_err 0 z_pos z_err z_err
          < competingBasinEnergy w_err 0 z_pos z_err z_pos
        ↔ 1 < w_err) ∧
      (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
        let g : ℝ → ℝ := fun θ => competingBasinEnergy w_err 0 z_pos z_err (transverseArc z_err w θ)
        let g' : ℝ → ℝ := fun θ => (w_err + c ^ 2) * Real.cos θ * Real.sin θ
        (∀ θ, HasDerivAt g (g' θ) θ) ∧
        g' 0 = 0 ∧
        HasDerivAt g' (w_err + c ^ 2) 0 ∧
        0 < w_err + c ^ 2 ∧
        (∀ θ : ℝ, Real.sin θ ≠ 0 → g 0 < g θ))) ∧
    (1 < w_err →
      competingBasinEnergy w_err 0 z_pos z_err z_err
        < competingBasinEnergy w_err 0 z_pos z_err z_pos ∧
      f0' (Real.arccos c / 2) = ((w_err - 1) / 2 : ℝ) * s ∧
      0 < f0' (Real.arccos c / 2) ∧
      ∃ θ_star : ℝ,
        0 < θ_star ∧ θ_star < Real.arccos c / 2 ∧
        dotProduct (γ θ_star) z_pos < dotProduct (γ θ_star) z_err ∧
        f0' θ_star = 0 ∧
        (let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
         HasDerivAt f0' curv θ_star ∧ 0 < curv) ∧
        competingBasinEnergy w_err 0 z_pos z_err (γ θ_star) < 0 ∧
        (∀ z : Fin D → ℝ, dotProduct z z = 1 →
          let z_star := γ θ_star
          let w_star := γ (θ_star + Real.pi / 2)
          let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
          let E_star := competingBasinEnergy w_err 0 z_pos z_err z_star
          let r1 := dotProduct z_star z
          let r2 := dotProduct w_star z
          let z_perp := z - r1 • z_star - r2 • w_star
          competingBasinEnergy w_err 0 z_pos z_err z - E_star
            = (-E_star) * dotProduct z_perp z_perp + (curv / 2 : ℝ) * r2 ^ 2 ∧
          E_star ≤ competingBasinEnergy w_err 0 z_pos z_err z ∧
          (E_star < competingBasinEnergy w_err 0 z_pos z_err z ↔ z ≠ z_star ∧ z ≠ -z_star)) ∧
        (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
          let E_star := competingBasinEnergy w_err 0 z_pos z_err (γ θ_star)
          let g_star : ℝ → ℝ :=
            fun τ => competingBasinEnergy w_err 0 z_pos z_err (transverseArc (γ θ_star) w τ)
          let g_star' : ℝ → ℝ := fun τ => (-2 * E_star) * Real.cos τ * Real.sin τ
          (∀ τ, HasDerivAt g_star (g_star' τ) τ) ∧
          g_star' 0 = 0 ∧
          HasDerivAt g_star' (-2 * E_star) 0 ∧
          0 < -2 * E_star ∧
          (∀ τ : ℝ, Real.sin τ ≠ 0 → g_star 0 < g_star τ))) := by
  dsimp only
  set c := dotProduct z_pos z_err
  set s := Real.sqrt (1 - c ^ 2)
  set φ := Real.arccos c
  set γ := geodesicArc z_pos z_err
  have h1mc : 0 < 1 - c := by linarith
  have h1mc2 : 0 < 1 - c ^ 2 := by nlinarith [hc0, hc1]
  have hs_pos : 0 < s := Real.sqrt_pos.mpr h1mc2
  have hcosφ : Real.cos φ = c := Real.cos_arccos (by linarith) (le_of_lt hc1)
  have hsinφ : Real.sin φ = s := Real.sin_arccos c
  have hφ_lt_pi2 : φ < Real.pi / 2 := by
    rw [← Real.arccos_zero]
    exact Real.arccos_lt_arccos (by linarith) hc0 (le_of_lt hc1)
  have hf0_base := (contrastive_trajectory_basin_separation.2.1 (-w_err) z_pos z_err hzp hze hc0 hc1)
  rcases hf0_base with ⟨hE_pos, hE_err, hE_mid, hgap, _, _, _, _, _, _, _, _, hgeod, htrans⟩
  rcases hgeod with ⟨_, _, _, _, _, _, hf_deriv, _, _, _, _, hf_d2, _, _⟩
  have hf0_eq : (fun θ => competingBasinEnergy w_err 0 z_pos z_err (γ θ))
      = fun θ => contrastiveEnergy (-w_err) z_pos z_err (γ θ) := by
    funext θ; rw [competingBasinEnergy_eq_contrastive]; ring_nf
  have hf0'_eq : (fun θ =>
        -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          + w_err * Real.cos θ * Real.sin θ)
      = fun θ =>
        -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          - (-w_err) * Real.cos θ * Real.sin θ := by
    funext θ; ring
  have hderiv_f0 : ∀ θ, HasDerivAt (fun τ => competingBasinEnergy w_err 0 z_pos z_err (γ τ))
      (-(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        + w_err * Real.cos θ * Real.sin θ) θ := by
    intro θ
    rw [hf0_eq]
    convert hf_deriv θ using 1
    ring
  refine ⟨fun α_ctrl z => competingBasinEnergy_eq_contrastive w_err α_ctrl z_pos z_err z, ?_, ?_, ?_⟩
  · -- Zero-rival reduction w_err = 0
    intro hw0
    refine ⟨fun z => by rw [hw0]; unfold competingBasinEnergy posOnlyEnergy; ring, hderiv_f0, ?_, ?_, ?_⟩
    · intro θ hθ0 hθ_lt
      rw [hw0, zero_mul, zero_mul, add_zero]
      have hterm1 : c * Real.cos θ + s * Real.sin θ = Real.cos (φ - θ) := by
        rw [Real.cos_sub, hcosφ, hsinφ]
      have hterm2 : -c * Real.sin θ + s * Real.cos θ = Real.sin (φ - θ) := by
        rw [Real.sin_sub, hsinφ, hcosφ]; ring
      rw [hterm1, hterm2]
      have hc_p : 0 < Real.cos (φ - θ) :=
        Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], by linarith⟩
      have hs_p : 0 < Real.sin (φ - θ) :=
        Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
      have hp : 0 < Real.cos (φ - θ) * Real.sin (φ - θ) := mul_pos hc_p hs_p
      linarith
    · rw [hw0, hcosφ, hsinφ]; ring
    · intro z hz
      rw [hw0]
      have hdiff : competingBasinEnergy 0 0 z_pos z_err z - competingBasinEnergy 0 0 z_pos z_err z_pos
          = (1 / 2 : ℝ) * dotProduct (z - (dotProduct z_pos z) • z_pos)
              (z - (dotProduct z_pos z) • z_pos) := by
        unfold competingBasinEnergy
        rw [hzp, sub_dotProduct, dotProduct_sub, dotProduct_sub,
          smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
          smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, hz, hzp, dotProduct_comm z z_pos]
        ring
      have hnn := dotProduct_self_nonneg (z - (dotProduct z_pos z) • z_pos)
      refine ⟨by linarith, ?_⟩
      constructor
      · intro hlt
        refine ⟨fun h => ?_, fun h => ?_⟩
        · rw [h] at hlt; exact lt_irrefl _ hlt
        · have hneg : competingBasinEnergy 0 0 z_pos z_err (-z_pos)
              = competingBasinEnergy 0 0 z_pos z_err z_pos := by
            unfold competingBasinEnergy; simp [dotProduct_neg]
          rw [h, hneg] at hlt; exact lt_irrefl _ hlt
      · rintro ⟨hne1, hne2⟩
        have hnz : z - (dotProduct z_pos z) • z_pos ≠ 0 := by
          intro h0
          have hz_col : z = (dotProduct z_pos z) • z_pos := sub_eq_zero.mp h0
          have hr_sq : (dotProduct z_pos z) ^ 2 = 1 := by
            have := congrArg (fun v => dotProduct v v) hz_col
            rw [hz, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, hzp] at this
            nlinarith
          rcases sq_eq_one_iff.mp hr_sq with h1 | hm1
          · exact hne1 (by rw [hz_col, h1, one_smul])
          · exact hne2 (by rw [hz_col, hm1, neg_one_smul])
        have hpos := (dotProduct_self_pos_iff _).mpr hnz
        linarith
  · -- Positive-only energetics & curvatures for w_err ≥ 0
    intro hw_nn
    have hc2_pos : 0 < c ^ 2 := sq_pos_of_pos hc0
    have hEe : competingBasinEnergy w_err 0 z_pos z_err z_err = -(w_err + c ^ 2) / 2 := by
      rw [competingBasinEnergy_eq_contrastive, show (0 : ℝ) - w_err = -w_err by ring, hE_err]; ring
    have hEe_neg : competingBasinEnergy w_err 0 z_pos z_err z_err < 0 := by
      rw [hEe]; linarith
    have hf0'_tgt : -(c * Real.cos φ + s * Real.sin φ) * (-c * Real.sin φ + s * Real.cos φ)
        + w_err * Real.cos φ * Real.sin φ = w_err * c * s := by
      rw [hcosφ, hsinφ]; ring
    have hf0'_tgt_pos : 0 < w_err →
        0 < -(c * Real.cos φ + s * Real.sin φ) * (-c * Real.sin φ + s * Real.cos φ)
          + w_err * Real.cos φ * Real.sin φ := by
      intro hw_pos
      rw [hf0'_tgt]
      exact mul_pos (mul_pos hw_pos hc0) hs_pos
    have hf0_d2 : HasDerivAt (fun θ =>
          -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
            + w_err * Real.cos θ * Real.sin θ)
        (w_err + 2 * c ^ 2 - 1) 0 := by
      rw [hf0'_eq]
      convert hf_d2 using 1
      ring
    have hmid_iff : competingBasinEnergy w_err 0 z_pos z_err (sphereMidpoint z_pos z_err)
          < competingBasinEnergy w_err 0 z_pos z_err z_pos
        ↔ 1 < w_err * (1 + 2 * c) := by
      rw [competingBasinEnergy_eq_contrastive, competingBasinEnergy_eq_contrastive,
        show (0 : ℝ) - w_err = -w_err by ring, hE_mid, hE_pos]
      have hdiff : -(1 - -w_err * c ^ 2) / 2 - ((-w_err - 1) / 4) * (1 + c)
          = (1 - c) * (w_err * (1 + 2 * c) - 1) / 4 := by ring
      constructor
      · intro h
        have hpos : 0 < (1 - c) * (w_err * (1 + 2 * c) - 1) := by linarith
        exact sub_pos.mp (pos_of_mul_pos_right hpos (le_of_lt h1mc))
      · intro h
        have hpos : 0 < (1 - c) * (w_err * (1 + 2 * c) - 1) / 4 :=
          div_pos (mul_pos h1mc (sub_pos.mpr h)) (by norm_num)
        linarith
    have hinv_iff : competingBasinEnergy w_err 0 z_pos z_err z_err
          < competingBasinEnergy w_err 0 z_pos z_err z_pos
        ↔ 1 < w_err := by
      rw [competingBasinEnergy_eq_contrastive, competingBasinEnergy_eq_contrastive,
        show (0 : ℝ) - w_err = -w_err by ring, ← sub_neg, hgap]
      constructor
      · intro h
        have hneg : (1 + -w_err) / 2 < 0 := neg_of_mul_neg_left h (le_of_lt h1mc2)
        linarith
      · intro h
        exact mul_neg_of_neg_of_pos (by linarith) h1mc2
    refine ⟨hEe, hEe_neg, hderiv_f0, hf0'_tgt, hf0'_tgt_pos, hf0_d2,
      ⟨fun h => by linarith, fun h => by linarith⟩, hmid_iff, hinv_iff, ?_⟩
    intro w hw hwp hwe
    rcases htrans w hw hwp hwe with ⟨_, _, hg_val, hg_deriv, _, hg_d2, _, _⟩
    have hg_eq : (fun θ => competingBasinEnergy w_err 0 z_pos z_err (transverseArc z_err w θ))
        = fun θ => contrastiveEnergy (-w_err) z_pos z_err (transverseArc z_err w θ) := by
      funext θ; rw [competingBasinEnergy_eq_contrastive]; ring_nf
    have hg'_eq : (fun θ => (w_err + c ^ 2) * Real.cos θ * Real.sin θ)
        = fun θ => -(-w_err - c ^ 2) * Real.cos θ * Real.sin θ := by
      funext θ; ring
    refine ⟨fun θ => by rw [hg_eq]; convert hg_deriv θ using 1; ring, by simp, ?_, by linarith, ?_⟩
    · rw [hg'_eq]
      convert hg_d2 using 1; ring
    · intro θ hsin
      dsimp only at hg_val
      rw [competingBasinEnergy_eq_contrastive, competingBasinEnergy_eq_contrastive,
        show (0 : ℝ) - w_err = -w_err by ring, hg_val θ, hg_val 0, Real.cos_zero]
      have hsin2 : 0 < (Real.sin θ) ^ 2 := sq_pos_of_ne_zero hsin
      have hcs : (Real.cos θ) ^ 2 = 1 - (Real.sin θ) ^ 2 := by linarith [Real.sin_sq_add_cos_sq θ]
      rw [hcs]
      have hp : 0 < (w_err + c ^ 2) * (Real.sin θ) ^ 2 := mul_pos (by linarith) hsin2
      linarith
  · -- Global rival-basin capture for 1 < w_err (delegated to competing_basin_gt_one)
    exact fun hw1 => competing_basin_gt_one w_err z_pos z_err hzp hze hc0 hc1 hw1

private lemma competing_basin_part_b {D : ℕ} (w_err α_ctrl : ℝ) (z_pos z_err : Fin D → ℝ)
    (hzp : dotProduct z_pos z_pos = 1) (hze : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) (hc1 : dotProduct z_pos z_err < 1) :
    let c := dotProduct z_pos z_err
    let s := Real.sqrt (1 - c ^ 2)
    let γ := geodesicArc z_pos z_err
    let f : ℝ → ℝ := fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (γ θ)
    let f' : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        - (α_ctrl - w_err) * Real.cos θ * Real.sin θ
    (0 < competingBasinEnergy w_err α_ctrl z_pos z_err z_err ↔ w_err + c ^ 2 < α_ctrl) ∧
    (competingBasinEnergy w_err α_ctrl z_pos z_err z_pos < 0 ↔ α_ctrl < w_err + 1 / c ^ 2) ∧
    (∀ θ, HasDerivAt f (f' θ) θ) ∧
    HasDerivAt f' (w_err + 2 * c ^ 2 - 1 - α_ctrl) 0 ∧
    (w_err + c ^ 2 < α_ctrl → w_err + 2 * c ^ 2 - 1 - α_ctrl < 0) ∧
    (w_err ≤ α_ctrl → ∀ θ : ℝ, 0 ≤ θ → θ < Real.arccos c → f' θ < 0) ∧
    f' (Real.arccos c) = (w_err - α_ctrl) * c * s ∧
    (f' (Real.arccos c) = 0 ↔ α_ctrl = w_err) ∧
    (∀ α₁ α₂ : ℝ, w_err < α₁ → α₁ < α₂ →
      |(w_err - α₁) * c * s| < |(w_err - α₂) * c * s|) ∧
    (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
      let g_err : ℝ → ℝ :=
        fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_err w θ)
      let g_err' : ℝ → ℝ := fun θ => -(α_ctrl - w_err - c ^ 2) * Real.cos θ * Real.sin θ
      let g_pos : ℝ → ℝ :=
        fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w θ)
      let g_pos' : ℝ → ℝ :=
        fun θ => (1 - (α_ctrl - w_err) * c ^ 2) * Real.cos θ * Real.sin θ
      (∀ θ, HasDerivAt g_err (g_err' θ) θ) ∧
      g_err' 0 = 0 ∧
      HasDerivAt g_err' (w_err + c ^ 2 - α_ctrl) 0 ∧
      (w_err + c ^ 2 - α_ctrl < 0 ↔ w_err + c ^ 2 < α_ctrl) ∧
      ((∀ θ : ℝ, Real.sin θ ≠ 0 → g_err θ < g_err 0) ↔ w_err + c ^ 2 < α_ctrl) ∧
      (∀ θ, HasDerivAt g_pos (g_pos' θ) θ) ∧
      g_pos' 0 = 0 ∧
      HasDerivAt g_pos' (1 - (α_ctrl - w_err) * c ^ 2) 0 ∧
      (0 < 1 - (α_ctrl - w_err) * c ^ 2 ↔ α_ctrl < w_err + 1 / c ^ 2) ∧
      ((∀ θ : ℝ, Real.sin θ ≠ 0 → g_pos 0 < g_pos θ) ↔ α_ctrl < w_err + 1 / c ^ 2)) ∧
    (w_err + c ^ 2 < w_err + 1 ∧ w_err + 1 < w_err + 1 / c ^ 2 ∧
      competingBasinEnergy w_err (w_err + 1) z_pos z_err z_pos < 0 ∧
      0 < competingBasinEnergy w_err (w_err + 1) z_pos z_err z_err) := by
  dsimp only
  set c := dotProduct z_pos z_err
  set s := Real.sqrt (1 - c ^ 2)
  set φ := Real.arccos c
  set γ := geodesicArc z_pos z_err
  have h1mc2 : 0 < 1 - c ^ 2 := by nlinarith [hc0, hc1]
  have hs_pos : 0 < s := Real.sqrt_pos.mpr h1mc2
  have hc2_pos : 0 < c ^ 2 := sq_pos_of_pos hc0
  have hcosφ : Real.cos φ = c := Real.cos_arccos (by linarith) (le_of_lt hc1)
  have hsinφ : Real.sin φ = s := Real.sin_arccos c
  have hφ_lt_pi2 : φ < Real.pi / 2 := by
    rw [← Real.arccos_zero]
    exact Real.arccos_lt_arccos (by linarith) hc0 (le_of_lt hc1)
  rcases contrastive_trajectory_basin_separation.2.1 (α_ctrl - w_err) z_pos z_err hzp hze hc0 hc1 with
    ⟨_, _, _, _, _, _, _, _, hflip_err, hflip_pos, _, hgold1, hgeod, htrans⟩
  rcases hgeod with ⟨_, _, _, _, _, _, hf_deriv, _, _, _, hf_tgt, hf_d2, _, _⟩
  have hflip_err' : 0 < competingBasinEnergy w_err α_ctrl z_pos z_err z_err ↔ w_err + c ^ 2 < α_ctrl := by
    rw [competingBasinEnergy_eq_contrastive, hflip_err]
    constructor <;> intro h <;> linarith
  have hflip_pos' : competingBasinEnergy w_err α_ctrl z_pos z_err z_pos < 0 ↔ α_ctrl < w_err + 1 / c ^ 2 := by
    rw [competingBasinEnergy_eq_contrastive, hflip_pos]
    constructor
    · intro h
      have h1 : α_ctrl - w_err < 1 / c ^ 2 := (lt_div_iff₀ hc2_pos).mpr h
      linarith
    · intro h
      have h1 : α_ctrl - w_err < 1 / c ^ 2 := by linarith
      exact (lt_div_iff₀ hc2_pos).mp h1
  have hf_eq : (fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (γ θ))
      = fun θ => contrastiveEnergy (α_ctrl - w_err) z_pos z_err (γ θ) :=
    funext fun θ => competingBasinEnergy_eq_contrastive w_err α_ctrl z_pos z_err (γ θ)
  have hf_d2' : HasDerivAt (fun θ =>
        -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          - (α_ctrl - w_err) * Real.cos θ * Real.sin θ)
      (w_err + 2 * c ^ 2 - 1 - α_ctrl) 0 := by
    convert hf_d2 using 1; ring
  have hcurv_neg : w_err + c ^ 2 < α_ctrl → w_err + 2 * c ^ 2 - 1 - α_ctrl < 0 := by
    intro h; linarith
  have hdownhill : w_err ≤ α_ctrl → ∀ θ : ℝ, 0 ≤ θ → θ < φ →
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        - (α_ctrl - w_err) * Real.cos θ * Real.sin θ < 0 := by
    intro hw θ hθ0 hθ_lt
    have hterm1 : c * Real.cos θ + s * Real.sin θ = Real.cos (φ - θ) := by
      rw [Real.cos_sub, hcosφ, hsinφ]
    have hterm2 : -c * Real.sin θ + s * Real.cos θ = Real.sin (φ - θ) := by
      rw [Real.sin_sub, hsinφ, hcosφ]; ring
    rw [hterm1, hterm2]
    have hc1_p : 0 < Real.cos (φ - θ) :=
      Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], by linarith⟩
    have hs1_p : 0 < Real.sin (φ - θ) :=
      Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
    have hc2_nn : 0 ≤ Real.cos θ :=
      le_of_lt (Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], by linarith⟩)
    have hs2_nn : 0 ≤ Real.sin θ :=
      Real.sin_nonneg_of_nonneg_of_le_pi hθ0 (by linarith [Real.pi_pos])
    have hprod1 : 0 < Real.cos (φ - θ) * Real.sin (φ - θ) := mul_pos hc1_p hs1_p
    have hprod2 : 0 ≤ (α_ctrl - w_err) * Real.cos θ * Real.sin θ :=
      mul_nonneg (mul_nonneg (by linarith) hc2_nn) hs2_nn
    linarith
  have hf_tgt' : -(c * Real.cos φ + s * Real.sin φ) * (-c * Real.sin φ + s * Real.cos φ)
      - (α_ctrl - w_err) * Real.cos φ * Real.sin φ = (w_err - α_ctrl) * c * s := by
    rw [hcosφ, hsinφ]; ring
  have htgt_zero_iff : (w_err - α_ctrl) * c * s = 0 ↔ α_ctrl = w_err := by
    have hcs_ne : c * s ≠ 0 := (mul_pos hc0 hs_pos).ne'
    constructor
    · intro h
      have h1 : (w_err - α_ctrl) * (c * s) = 0 := by linarith
      rcases mul_eq_zero.mp h1 with hw | hbad
      · linarith
      · exact absurd hbad hcs_ne
    · intro h; rw [h]; ring
  have hbias_mono : ∀ α₁ α₂ : ℝ, w_err < α₁ → α₁ < α₂ →
      |(w_err - α₁) * c * s| < |(w_err - α₂) * c * s| := by
    intro α₁ α₂ h1 h2
    have hcs : 0 < c * s := mul_pos hc0 hs_pos
    have hn1 : (w_err - α₁) * c * s < 0 := by
      have : (w_err - α₁) * (c * s) < 0 := mul_neg_of_neg_of_pos (by linarith) hcs
      linarith
    have hn2 : (w_err - α₂) * c * s < 0 := by
      have : (w_err - α₂) * (c * s) < 0 := mul_neg_of_neg_of_pos (by linarith) hcs
      linarith
    rw [abs_of_neg hn1, abs_of_neg hn2]
    have hgt : (α₁ - w_err) * (c * s) < (α₂ - w_err) * (c * s) :=
      mul_lt_mul_of_pos_right (by linarith) hcs
    linarith
  have htrans_all :
      ∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
        let g_err : ℝ → ℝ :=
          fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_err w θ)
        let g_err' : ℝ → ℝ := fun θ => -(α_ctrl - w_err - c ^ 2) * Real.cos θ * Real.sin θ
        let g_pos : ℝ → ℝ :=
          fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w θ)
        let g_pos' : ℝ → ℝ :=
          fun θ => (1 - (α_ctrl - w_err) * c ^ 2) * Real.cos θ * Real.sin θ
        (∀ θ, HasDerivAt g_err (g_err' θ) θ) ∧
        g_err' 0 = 0 ∧
        HasDerivAt g_err' (w_err + c ^ 2 - α_ctrl) 0 ∧
        (w_err + c ^ 2 - α_ctrl < 0 ↔ w_err + c ^ 2 < α_ctrl) ∧
        ((∀ θ : ℝ, Real.sin θ ≠ 0 → g_err θ < g_err 0) ↔ w_err + c ^ 2 < α_ctrl) ∧
        (∀ θ, HasDerivAt g_pos (g_pos' θ) θ) ∧
        g_pos' 0 = 0 ∧
        HasDerivAt g_pos' (1 - (α_ctrl - w_err) * c ^ 2) 0 ∧
        (0 < 1 - (α_ctrl - w_err) * c ^ 2 ↔ α_ctrl < w_err + 1 / c ^ 2) ∧
        ((∀ θ : ℝ, Real.sin θ ≠ 0 → g_pos 0 < g_pos θ) ↔ α_ctrl < w_err + 1 / c ^ 2) := by
    intro w hw hwp hwe
    dsimp only
    rcases htrans w hw hwp hwe with ⟨_, _, _, hge_d, hge_0, hge_d2, _, hge_rep⟩
    have hge_eq : (fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_err w θ))
        = fun θ => contrastiveEnergy (α_ctrl - w_err) z_pos z_err (transverseArc z_err w θ) :=
      funext fun θ => competingBasinEnergy_eq_contrastive w_err α_ctrl z_pos z_err _
    have hgp_val : ∀ θ : ℝ,
        competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w θ)
          = -((1 - (α_ctrl - w_err) * c ^ 2) / 2) * (Real.cos θ) ^ 2 := by
      intro θ
      unfold competingBasinEnergy transverseArc
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_add, dotProduct_smul,
        dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        hzp, hwp, hwe, dotProduct_comm z_err z_pos]
      dsimp only [c]; ring
    have hgp_d : ∀ θ : ℝ,
        HasDerivAt (fun τ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w τ))
          ((1 - (α_ctrl - w_err) * c ^ 2) * Real.cos θ * Real.sin θ) θ := by
      intro θ
      have hfn : (fun τ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w τ))
          = fun τ => -((1 - (α_ctrl - w_err) * c ^ 2) / 2) * (Real.cos τ) ^ 2 := funext hgp_val
      rw [hfn]
      have hsq := (hasDerivAt_pow 2 (Real.cos θ)).comp θ (Real.hasDerivAt_cos θ)
      convert hsq.const_mul (-((1 - (α_ctrl - w_err) * c ^ 2) / 2)) using 1
      ring
    have hgp_d2 : HasDerivAt
        (fun θ => (1 - (α_ctrl - w_err) * c ^ 2) * Real.cos θ * Real.sin θ)
        (1 - (α_ctrl - w_err) * c ^ 2) 0 := by
      have hp := ((Real.hasDerivAt_cos 0).const_mul (1 - (α_ctrl - w_err) * c ^ 2)).fun_mul
        (Real.hasDerivAt_sin 0)
      convert hp using 1
      simp [Real.cos_zero, Real.sin_zero]
    have hgp_curv_iff : 0 < 1 - (α_ctrl - w_err) * c ^ 2 ↔ α_ctrl < w_err + 1 / c ^ 2 := by
      constructor
      · intro h
        have : α_ctrl - w_err < 1 / c ^ 2 := (lt_div_iff₀ hc2_pos).mpr (by linarith)
        linarith
      · intro h
        have : (α_ctrl - w_err) * c ^ 2 < 1 := (lt_div_iff₀ hc2_pos).mp (by linarith)
        linarith
    have hgp_min_iff :
        (∀ θ : ℝ, Real.sin θ ≠ 0 →
          competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w 0)
            < competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w θ))
          ↔ α_ctrl < w_err + 1 / c ^ 2 := by
      rw [← hgp_curv_iff]
      constructor
      · intro h
        have hpi2 := h (Real.pi / 2) (by rw [Real.sin_pi_div_two]; norm_num)
        rw [hgp_val 0, hgp_val (Real.pi / 2), Real.cos_zero, Real.cos_pi_div_two] at hpi2
        linarith
      · intro h θ hsin
        rw [hgp_val 0, hgp_val θ, Real.cos_zero]
        have hsin2 : 0 < (Real.sin θ) ^ 2 := sq_pos_of_ne_zero hsin
        have hcs : (Real.cos θ) ^ 2 = 1 - (Real.sin θ) ^ 2 := by linarith [Real.sin_sq_add_cos_sq θ]
        rw [hcs]
        have hp : 0 < (1 - (α_ctrl - w_err) * c ^ 2) * (Real.sin θ) ^ 2 := mul_pos h hsin2
        linarith
    refine ⟨fun θ => by rw [hge_eq]; exact hge_d θ, hge_0,
      by convert hge_d2 using 1; ring,
      ⟨fun h => by linarith, fun h => by linarith⟩,
      by simp_rw [competingBasinEnergy_eq_contrastive]; rw [hge_rep]; constructor <;> intro h <;> linarith,
      hgp_d, by simp, hgp_d2, hgp_curv_iff, hgp_min_iff⟩
  have hgold_w1 :
      w_err + c ^ 2 < w_err + 1 ∧ w_err + 1 < w_err + 1 / c ^ 2 ∧
      competingBasinEnergy w_err (w_err + 1) z_pos z_err z_pos < 0 ∧
      0 < competingBasinEnergy w_err (w_err + 1) z_pos z_err z_err := by
    have hc2_lt1 : c ^ 2 < 1 := hgold1.1
    have h1_lt_inv : (1 : ℝ) < 1 / c ^ 2 := (lt_div_iff₀ hc2_pos).mpr (by linarith)
    refine ⟨by linarith, by linarith, ?_, ?_⟩
    · rw [competingBasinEnergy_eq_contrastive, show w_err + 1 - w_err = 1 by ring]
      exact hgold1.2.2.1
    · rw [competingBasinEnergy_eq_contrastive, show w_err + 1 - w_err = 1 by ring]
      exact hgold1.2.2.2
  exact ⟨hflip_err', hflip_pos', fun θ => by rw [hf_eq]; exact hf_deriv θ, hf_d2',
    hcurv_neg, hdownhill, hf_tgt', by rw [hf_tgt']; exact htgt_zero_iff, hbias_mono,
    htrans_all, hgold_w1⟩

/-- **THEOREM 4 (MULTI-ATTRACTOR COMPETING-BASIN GLOBAL CAPTURE & SHIFTED GOLDILOCKS THEOREM,
DUAL `MotherPrimitive` & `BridgeLohe.loheRHS` SPINE ROOTED; EXTENDS WAVE 14-D
`ContinuousCurveFiberSymbolicTransport.contrastive_trajectory_basin_separation`).**
For competing-basin spherical energy
`competingBasinEnergy w_err α_ctrl z_pos z_err z = -(1/2)(z_pos ⬝ᵥ z)² - ((w_err - α_ctrl)/2)(z_err ⬝ᵥ z)²`
on unit `z_pos, z_err` with overlap `0 < c := z_pos ⬝ᵥ z_err < 1` (`s = √(1 - c²)`):
1. **(a) Exact reduction to Wave 14-D `contrastiveEnergy (α_ctrl - w_err)`, zero-rival reduction
   (`w_err = 0`), and genuinely new positive-only (`α_ctrl = 0`) global rival-basin capture theorem:**
   - Identical reduction `competingBasinEnergy w_err α_ctrl = contrastiveEnergy (α_ctrl - w_err)`;
   - At `w_err = 0, α_ctrl = 0`: reduces to `posOnlyEnergy z_pos`, with certified derivative
     `HasDerivAt f0 (f0' θ) θ`, strictly downhill (`f0' θ < 0`) on ALL of `[0, arccos c)`,
     `f0' (arccos c) = 0`, AND `z_pos` is the unique strict global spherical minimizer up to sign
     (`∀ z, z ⬝ᵥ z = 1 → E(z_pos) < E(z) ↔ z ≠ z_pos ∧ z ≠ -z_pos`);
   - At `α_ctrl = 0, 0 ≤ w_err`:
     - `E_comp(z_err) = -(w_err + c²)/2 < 0` with strict global transverse attraction
       (`g''(0) = w_err + c² > 0`, `∀ θ, sin θ ≠ 0 → E_comp(z_err) < E_comp(η θ)`);
     - Geodesic curvature at `z_err` is `f''(0) = w_err + 2c² - 1` (`> 0 ↔ 1 - 2c² < w_err`);
     - Target `z_pos` has slope `f0'(arccos c) = w_err * c * s` (strictly `> 0` whenever `0 < w_err`);
     - Midpoint `m_unit` strictly beats `z_pos` iff `1 < w_err * (1 + 2 * c)`;
     - Rival energy inversion `E_comp(z_err) < E_comp(z_pos) ↔ 1 < w_err`;
     - Whenever `1 < w_err`: midpoint slope `f0'(arccos c / 2) = ((w_err - 1)/2) * s > 0` blocks
       escape AND there EXISTS `θ* ∈ (0, arccos c / 2)` closer to `z_err` than `z_pos`
       (`⟨γ θ*, z_pos⟩ < ⟨γ θ*, z_err⟩`) with `f0' θ* = 0`, `f0'' θ* > 0`, `E_star := E_comp(γ θ*) < 0`,
       exact full-sphere quadratic excess `E_comp(z) - E_star = (-E_star)‖z_⊥‖² + (curv/2) r₂²`
       certifying `γ(θ*)` as the **unique strict global spherical minimizer up to sign `±γ(θ*)`
       on ALL of `S^{D-1}`**, plus explicit transverse great-circle derivatives;
2. **(b) Shifted-Goldilocks corollaries of Wave 14-D under `α_eff := α_ctrl - w_err`, augmented with
   full-arc `[0, arccos c)` downhill escape, target transverse stability iff `g_pos`, & monotone
   overshoot bias:**
   - Transfers Wave 14-D's window `(c², 1/c²)` to `w_err + c² < α_ctrl < w_err + 1/c²` (witnessed at
     `α_ctrl = w_err + 1`), proves `f'(θ) < 0` on ALL of `[0, arccos c)` whenever `w_err ≤ α_ctrl`,
     proves target transverse stability `g_pos''(0) = 1 - (α_ctrl - w_err) * c² > 0 ↔
     (∀ θ, sin θ ≠ 0 → g_pos 0 < g_pos θ) ↔ α_ctrl < w_err + 1/c²`, and proves `|(w_err - α) c s|`
     increases strictly for `w_err < α₁ < α₂`;
3. **(c) Dual Spine Rooting (direct corollaries of Wave 14-D at `α_eff := α_ctrl - w_err`):**
   - Arbitrary-`D` `MotherPrimitive.motherEnergy` polarization identity on `procrustesBondCoupling`;
   - Exact `D = 4` (`ℍ ≅ S³ ≅ SU(2)`) `HasGradientAt`, unique `IsConstrainedGradientFor`, and
     `-t = BridgeLohe.loheRHS q (quatCompetingGrad w_err α_ctrl q_pos q_err q)`. -/
theorem competing_basin_shifted_goldilocks_escape :
    -- (a) Exact reduction, zero-rival global minimality, & positive-only (α_ctrl = 0) global rival-basin capture
    (∀ {D : ℕ} (w_err : ℝ) (z_pos z_err : Fin D → ℝ),
      dotProduct z_pos z_pos = 1 → dotProduct z_err z_err = 1 →
      0 < dotProduct z_pos z_err → dotProduct z_pos z_err < 1 →
      let c := dotProduct z_pos z_err
      let s := Real.sqrt (1 - c ^ 2)
      let γ := geodesicArc z_pos z_err
      let m_unit := sphereMidpoint z_pos z_err
      let f0 : ℝ → ℝ := fun θ => competingBasinEnergy w_err 0 z_pos z_err (γ θ)
      let f0' : ℝ → ℝ := fun θ =>
        -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          + w_err * Real.cos θ * Real.sin θ
      (∀ α_ctrl z, competingBasinEnergy w_err α_ctrl z_pos z_err z
        = contrastiveEnergy (α_ctrl - w_err) z_pos z_err z) ∧
      -- Zero-rival reduction (w_err = 0): unique global spherical minimum at ±z_pos
      (w_err = 0 →
        (∀ z, competingBasinEnergy w_err 0 z_pos z_err z = posOnlyEnergy z_pos z) ∧
        (∀ θ : ℝ, HasDerivAt f0 (f0' θ) θ) ∧
        (∀ θ : ℝ, 0 ≤ θ → θ < Real.arccos c → f0' θ < 0) ∧
        f0' (Real.arccos c) = 0 ∧
        (∀ z : Fin D → ℝ, dotProduct z z = 1 →
          competingBasinEnergy w_err 0 z_pos z_err z_pos ≤ competingBasinEnergy w_err 0 z_pos z_err z ∧
          (competingBasinEnergy w_err 0 z_pos z_err z_pos < competingBasinEnergy w_err 0 z_pos z_err z
            ↔ z ≠ z_pos ∧ z ≠ -z_pos))) ∧
      -- Positive-only (α_ctrl = 0) exact energetics & curvatures under rival weight w_err ≥ 0
      (0 ≤ w_err →
        competingBasinEnergy w_err 0 z_pos z_err z_err = -(w_err + c ^ 2) / 2 ∧
        competingBasinEnergy w_err 0 z_pos z_err z_err < 0 ∧
        (∀ θ, HasDerivAt f0 (f0' θ) θ) ∧
        f0' (Real.arccos c) = w_err * c * s ∧
        (0 < w_err → 0 < f0' (Real.arccos c)) ∧
        HasDerivAt f0' (w_err + 2 * c ^ 2 - 1) 0 ∧
        (0 < w_err + 2 * c ^ 2 - 1 ↔ 1 - 2 * c ^ 2 < w_err) ∧
        (competingBasinEnergy w_err 0 z_pos z_err m_unit
            < competingBasinEnergy w_err 0 z_pos z_err z_pos
          ↔ 1 < w_err * (1 + 2 * c)) ∧
        (competingBasinEnergy w_err 0 z_pos z_err z_err
            < competingBasinEnergy w_err 0 z_pos z_err z_pos
          ↔ 1 < w_err) ∧
        (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
          let g : ℝ → ℝ := fun θ => competingBasinEnergy w_err 0 z_pos z_err (transverseArc z_err w θ)
          let g' : ℝ → ℝ := fun θ => (w_err + c ^ 2) * Real.cos θ * Real.sin θ
          (∀ θ, HasDerivAt g (g' θ) θ) ∧
          g' 0 = 0 ∧
          HasDerivAt g' (w_err + c ^ 2) 0 ∧
          0 < w_err + c ^ 2 ∧
          (∀ θ : ℝ, Real.sin θ ≠ 0 → g 0 < g θ))) ∧
      -- Global rival-basin capture for w_err > 1: unique strict global spherical minimizer ±γ(θ*)
      (1 < w_err →
        competingBasinEnergy w_err 0 z_pos z_err z_err
          < competingBasinEnergy w_err 0 z_pos z_err z_pos ∧
        f0' (Real.arccos c / 2) = ((w_err - 1) / 2 : ℝ) * s ∧
        0 < f0' (Real.arccos c / 2) ∧
        ∃ θ_star : ℝ,
          0 < θ_star ∧ θ_star < Real.arccos c / 2 ∧
          dotProduct (γ θ_star) z_pos < dotProduct (γ θ_star) z_err ∧
          f0' θ_star = 0 ∧
          (let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
           HasDerivAt f0' curv θ_star ∧ 0 < curv) ∧
          competingBasinEnergy w_err 0 z_pos z_err (γ θ_star) < 0 ∧
          (∀ z : Fin D → ℝ, dotProduct z z = 1 →
            let z_star := γ θ_star
            let w_star := γ (θ_star + Real.pi / 2)
            let curv := Real.cos (2 * θ_star - 2 * Real.arccos c) + w_err * Real.cos (2 * θ_star)
            let E_star := competingBasinEnergy w_err 0 z_pos z_err z_star
            let r1 := dotProduct z_star z
            let r2 := dotProduct w_star z
            let z_perp := z - r1 • z_star - r2 • w_star
            competingBasinEnergy w_err 0 z_pos z_err z - E_star
              = (-E_star) * dotProduct z_perp z_perp + (curv / 2 : ℝ) * r2 ^ 2 ∧
            E_star ≤ competingBasinEnergy w_err 0 z_pos z_err z ∧
            (E_star < competingBasinEnergy w_err 0 z_pos z_err z ↔ z ≠ z_star ∧ z ≠ -z_star)) ∧
          (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
            let E_star := competingBasinEnergy w_err 0 z_pos z_err (γ θ_star)
            let g_star : ℝ → ℝ :=
              fun τ => competingBasinEnergy w_err 0 z_pos z_err (transverseArc (γ θ_star) w τ)
            let g_star' : ℝ → ℝ := fun τ => (-2 * E_star) * Real.cos τ * Real.sin τ
            (∀ τ, HasDerivAt g_star (g_star' τ) τ) ∧
            g_star' 0 = 0 ∧
            HasDerivAt g_star' (-2 * E_star) 0 ∧
            0 < -2 * E_star ∧
            (∀ τ : ℝ, Real.sin τ ≠ 0 → g_star 0 < g_star τ)))) ∧
    -- (b) Exact shifted-Goldilocks escape & target-stability window (w_err + c², w_err + 1/c²)
    (∀ {D : ℕ} (w_err α_ctrl : ℝ) (z_pos z_err : Fin D → ℝ),
      dotProduct z_pos z_pos = 1 → dotProduct z_err z_err = 1 →
      0 < dotProduct z_pos z_err → dotProduct z_pos z_err < 1 →
      let c := dotProduct z_pos z_err
      let s := Real.sqrt (1 - c ^ 2)
      let γ := geodesicArc z_pos z_err
      let f : ℝ → ℝ := fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (γ θ)
      let f' : ℝ → ℝ := fun θ =>
        -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          - (α_ctrl - w_err) * Real.cos θ * Real.sin θ
      (0 < competingBasinEnergy w_err α_ctrl z_pos z_err z_err ↔ w_err + c ^ 2 < α_ctrl) ∧
      (competingBasinEnergy w_err α_ctrl z_pos z_err z_pos < 0 ↔ α_ctrl < w_err + 1 / c ^ 2) ∧
      (∀ θ, HasDerivAt f (f' θ) θ) ∧
      HasDerivAt f' (w_err + 2 * c ^ 2 - 1 - α_ctrl) 0 ∧
      (w_err + c ^ 2 < α_ctrl → w_err + 2 * c ^ 2 - 1 - α_ctrl < 0) ∧
      (w_err ≤ α_ctrl → ∀ θ : ℝ, 0 ≤ θ → θ < Real.arccos c → f' θ < 0) ∧
      f' (Real.arccos c) = (w_err - α_ctrl) * c * s ∧
      (f' (Real.arccos c) = 0 ↔ α_ctrl = w_err) ∧
      (∀ α₁ α₂ : ℝ, w_err < α₁ → α₁ < α₂ →
        |(w_err - α₁) * c * s| < |(w_err - α₂) * c * s|) ∧
      -- Transverse flip at z_err & transverse stability at z_pos
      (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
        let g_err : ℝ → ℝ :=
          fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_err w θ)
        let g_err' : ℝ → ℝ := fun θ => -(α_ctrl - w_err - c ^ 2) * Real.cos θ * Real.sin θ
        let g_pos : ℝ → ℝ :=
          fun θ => competingBasinEnergy w_err α_ctrl z_pos z_err (transverseArc z_pos w θ)
        let g_pos' : ℝ → ℝ :=
          fun θ => (1 - (α_ctrl - w_err) * c ^ 2) * Real.cos θ * Real.sin θ
        (∀ θ, HasDerivAt g_err (g_err' θ) θ) ∧
        g_err' 0 = 0 ∧
        HasDerivAt g_err' (w_err + c ^ 2 - α_ctrl) 0 ∧
        (w_err + c ^ 2 - α_ctrl < 0 ↔ w_err + c ^ 2 < α_ctrl) ∧
        ((∀ θ : ℝ, Real.sin θ ≠ 0 → g_err θ < g_err 0) ↔ w_err + c ^ 2 < α_ctrl) ∧
        (∀ θ, HasDerivAt g_pos (g_pos' θ) θ) ∧
        g_pos' 0 = 0 ∧
        HasDerivAt g_pos' (1 - (α_ctrl - w_err) * c ^ 2) 0 ∧
        (0 < 1 - (α_ctrl - w_err) * c ^ 2 ↔ α_ctrl < w_err + 1 / c ^ 2) ∧
        ((∀ θ : ℝ, Real.sin θ ≠ 0 → g_pos 0 < g_pos θ) ↔ α_ctrl < w_err + 1 / c ^ 2)) ∧
      -- Constructive non-empty shifted Goldilocks witness at α_ctrl = w_err + 1
      (w_err + c ^ 2 < w_err + 1 ∧ w_err + 1 < w_err + 1 / c ^ 2 ∧
        competingBasinEnergy w_err (w_err + 1) z_pos z_err z_pos < 0 ∧
        0 < competingBasinEnergy w_err (w_err + 1) z_pos z_err z_err)) ∧
    -- (c1) Arbitrary-D MotherPrimitive.motherEnergy rooting on procrustesBondCoupling
    (∀ {D : ℕ} (w_err α_ctrl : ℝ) (z_pos z_err z : Fin D → ℝ),
      competingBasinEnergy w_err α_ctrl z_pos z_err z
        = (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (competingBasinCouplingMat w_err α_ctrl z_pos z_err))
            ![embedRectToComplex (colVec z), embedRectToComplex (colVec z)]) ∧
    -- (c2) Genuine SU(2) ≅ S³ BridgeLohe.loheRHS constrained-gradient flow rooting on ℍ
    (∀ (w_err α_ctrl : ℝ) (q_pos q_err q : ℍ),
      inner ℝ q q = 1 →
      (∀ x : ℍ, quatCompetingEnergy w_err α_ctrl q_pos q_err x
        = competingBasinEnergy w_err α_ctrl (quatCoords q_pos) (quatCoords q_err) (quatCoords x)) ∧
      HasGradientAt (quatCompetingEnergy w_err α_ctrl q_pos q_err)
        (quatCompetingGrad w_err α_ctrl q_pos q_err q) q ∧
      (∃! t : ℍ, IsConstrainedGradientFor (quatCompetingEnergy w_err α_ctrl q_pos q_err) q t) ∧
      (∀ t : ℍ, IsConstrainedGradientFor (quatCompetingEnergy w_err α_ctrl q_pos q_err) q t →
        -t = loheRHS q (quatCompetingGrad w_err α_ctrl q_pos q_err q)) ∧
      quatCoords (loheRHS q (quatCompetingGrad w_err α_ctrl q_pos q_err q))
        = contrastiveDescentForce (α_ctrl - w_err) (quatCoords q_pos) (quatCoords q_err) (quatCoords q)) := by
  refine ⟨fun w_err z_pos z_err hzp hze hc0 hc1 =>
      competing_basin_part_a w_err z_pos z_err hzp hze hc0 hc1,
    fun w_err α_ctrl z_pos z_err hzp hze hc0 hc1 =>
      competing_basin_part_b w_err α_ctrl z_pos z_err hzp hze hc0 hc1, ?_, ?_⟩
  · -- (c1) Arbitrary-D MotherPrimitive.motherEnergy rooting
    intro D w_err α_ctrl z_pos z_err z
    rw [competingBasinEnergy_eq_contrastive, competingBasinCouplingMat_eq_contrastive]
    exact contrastive_trajectory_basin_separation.2.2.1 (α_ctrl - w_err) z_pos z_err z
  · -- (c2) Genuine SU(2) ≅ S³ BridgeLohe.loheRHS rooting
    intro w_err α_ctrl q_pos q_err q hq
    rw [quatCompetingEnergy_eq_contrastive, quatCompetingGrad_eq_contrastive]
    have hc2 := contrastive_trajectory_basin_separation.2.2.2 (α_ctrl - w_err) q_pos q_err q hq
    refine ⟨fun x => ?_, hc2.2.1, hc2.2.2.1, hc2.2.2.2.1, hc2.2.2.2.2⟩
    rw [competingBasinEnergy_eq_contrastive]
    exact hc2.1 x

end CompetingBasinShiftedGoldilocks

/-! ============================================================================
    SECTION 5 — BLACK-BOX TRACE-MANIFOLD TRANSFER PREDICTIONS (SPINE-ROOTED)
    ============================================================================ -/

section BlackBoxTraceManifoldTransfer

/-- Rank-1 Sherman–Morrison log-determinant information gain `log(1 + xᵀ S⁻¹ x)` of querying a
prompt vector `x` against positive-definite precision matrix `S`. -/
noncomputable def logDetGain {D : ℕ} (S : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) : ℝ :=
  Real.log (1 + dotProduct x (S⁻¹ *ᵥ x))

private lemma gaugeRot01_gaugeRot12_commutator_frobSq {D : ℕ} (hD : 3 ≤ D) :
    frobSq (gaugeRot01 D * gaugeRot12 D - gaugeRot12 D * gaugeRot01 D) = 6 := by
  let A := gaugeRot01 D
  let B := gaugeRot12 D
  have hAB : ∀ i j : Fin D, (A * B) i j =
      if i.val = 0 ∧ j.val = 2 then 1
      else if i.val = 1 ∧ j.val = 0 then 1
      else if i.val = 2 ∧ j.val = 1 then 1
      else if i.val ≥ 3 ∧ i = j then 1
      else 0 := by
    intro i j
    rw [Matrix.mul_apply]
    let k0 : Fin D := ⟨0, by omega⟩
    let k1 : Fin D := ⟨1, by omega⟩
    let k2 : Fin D := ⟨2, by omega⟩
    by_cases hi0 : i.val = 0
    · rw [Finset.sum_eq_single k1]
      · simp [A, B, gaugeRot01, gaugeRot12, hi0, k1]
      · intro k _ hk1
        have hkv : k.val ≠ 1 := fun h => hk1 (Fin.ext h)
        simp [A, gaugeRot01, hi0, hkv]
      · intro hm; exact absurd (Finset.mem_univ k1) hm
    · by_cases hi1 : i.val = 1
      · rw [Finset.sum_eq_single k0]
        · simp only [A, B, gaugeRot01, gaugeRot12, Matrix.of_apply, hi1, k0]
          by_cases hj0 : j.val = 0
          · have hkj : (⟨0, by omega⟩ : Fin D) = j := Fin.ext hj0.symm
            simp [hj0, hkj]
          · have hkj : (⟨0, by omega⟩ : Fin D) ≠ j := fun h => hj0 (congrArg Fin.val h.symm)
            simp [hj0, hkj]
        · intro k _ hk0
          have hkv : k.val ≠ 0 := fun h => hk0 (Fin.ext h)
          simp [A, gaugeRot01, hi1, hkv]
        · intro hm; exact absurd (Finset.mem_univ k0) hm
      · by_cases hi2 : i.val = 2
        · rw [Finset.sum_eq_single k2]
          · have hki : i = k2 := Fin.ext hi2
            simp [A, B, gaugeRot01, gaugeRot12, hki, k2]
          · intro k _ hk2
            have hik : i ≠ k := fun h => hk2 (Fin.ext (by rw [← h, hi2]))
            simp [A, gaugeRot01, hi2, hik]
          · intro hm; exact absurd (Finset.mem_univ k2) hm
        · have hi3 : i.val ≥ 3 := by omega
          rw [Finset.sum_eq_single i]
          · simp [A, B, gaugeRot01, gaugeRot12, hi0, hi1, hi2, hi3,
              show i.val ≥ 2 by omega]
          · intro k _ hki
            simp [A, gaugeRot01, hi0, hi1, show i.val ≥ 2 by omega, hki.symm]
          · intro hm; exact absurd (Finset.mem_univ i) hm
  have hBA : ∀ i j : Fin D, (B * A) i j =
      if i.val = 0 ∧ j.val = 1 then -1
      else if i.val = 1 ∧ j.val = 2 then -1
      else if i.val = 2 ∧ j.val = 0 then 1
      else if i.val ≥ 3 ∧ i = j then 1
      else 0 := by
    intro i j
    rw [Matrix.mul_apply]
    let k0 : Fin D := ⟨0, by omega⟩
    let k1 : Fin D := ⟨1, by omega⟩
    let k2 : Fin D := ⟨2, by omega⟩
    by_cases hi0 : i.val = 0
    · rw [Finset.sum_eq_single k0]
      · have hik : i = k0 := Fin.ext hi0
        simp [A, B, gaugeRot01, gaugeRot12, hik, k0]
      · intro k _ hk0
        have hik : i ≠ k := fun h => hk0 (Fin.ext (by rw [← h, hi0]))
        simp [B, gaugeRot12, hi0, hik]
      · intro hm; exact absurd (Finset.mem_univ k0) hm
    · by_cases hi1 : i.val = 1
      · rw [Finset.sum_eq_single k2]
        · simp only [A, B, gaugeRot01, gaugeRot12, Matrix.of_apply, hi1, k2]
          by_cases hj2 : j.val = 2
          · have hkj : (⟨2, by omega⟩ : Fin D) = j := Fin.ext hj2.symm
            simp [hj2, hkj]
          · have hkj : (⟨2, by omega⟩ : Fin D) ≠ j := fun h => hj2 (congrArg Fin.val h.symm)
            simp [hj2, hkj]
        · intro k _ hk2
          have hkv : k.val ≠ 2 := fun h => hk2 (Fin.ext h)
          simp [B, gaugeRot12, hi1, hkv]
        · intro hm; exact absurd (Finset.mem_univ k2) hm
      · by_cases hi2 : i.val = 2
        · rw [Finset.sum_eq_single k1]
          · simp [A, B, gaugeRot01, gaugeRot12, hi2, k1]
          · intro k _ hk1
            have hkv : k.val ≠ 1 := fun h => hk1 (Fin.ext h)
            simp [B, gaugeRot12, hi2, hkv]
          · intro hm; exact absurd (Finset.mem_univ k1) hm
        · have hi3 : i.val ≥ 3 := by omega
          rw [Finset.sum_eq_single i]
          · simp [A, B, gaugeRot01, gaugeRot12, hi0, hi1, hi2, hi3,
              show i.val ≥ 2 by omega]
          · intro k _ hki
            simp [B, gaugeRot12, hi0, hi1, hi2, hi3, hki.symm]
          · intro hm; exact absurd (Finset.mem_univ i) hm
  let k0 : Fin D := ⟨0, by omega⟩
  let k1 : Fin D := ⟨1, by omega⟩
  let k2 : Fin D := ⟨2, by omega⟩
  have hrow0 : ∑ j : Fin D, ((A * B - B * A) k0 j) ^ 2 = 2 := by
    have hsplit : ∑ j : Fin D, ((A * B - B * A) k0 j) ^ 2
        = ((A * B - B * A) k0 k1) ^ 2 + ((A * B - B * A) k0 k2) ^ 2 := by
      have hsub : ({k1, k2} : Finset (Fin D)) ⊆ Finset.univ := Finset.subset_univ _
      rw [← Finset.sum_subset hsub]
      · rw [Finset.sum_pair (by intro h; have := congrArg Fin.val h; simp [k1, k2] at this)]
      · intro j _ hj
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
        have hj1 : j.val ≠ 1 := fun h => hj.1 (Fin.ext h)
        have hj2 : j.val ≠ 2 := fun h => hj.2 (Fin.ext h)
        simp [Matrix.sub_apply, hAB, hBA, k0, hj1, hj2]
    rw [hsplit]
    simp [Matrix.sub_apply, hAB, hBA, k0, k1, k2]
    norm_num
  have hrow1 : ∑ j : Fin D, ((A * B - B * A) k1 j) ^ 2 = 2 := by
    have hsplit : ∑ j : Fin D, ((A * B - B * A) k1 j) ^ 2
        = ((A * B - B * A) k1 k0) ^ 2 + ((A * B - B * A) k1 k2) ^ 2 := by
      have hsub : ({k0, k2} : Finset (Fin D)) ⊆ Finset.univ := Finset.subset_univ _
      rw [← Finset.sum_subset hsub]
      · rw [Finset.sum_pair (by intro h; have := congrArg Fin.val h; simp [k0, k2] at this)]
      · intro j _ hj
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
        have hj0 : j.val ≠ 0 := fun h => hj.1 (Fin.ext h)
        have hj2 : j.val ≠ 2 := fun h => hj.2 (Fin.ext h)
        simp [Matrix.sub_apply, hAB, hBA, k1, hj0, hj2]
    rw [hsplit]
    simp [Matrix.sub_apply, hAB, hBA, k0, k1, k2]
    norm_num
  have hrow2 : ∑ j : Fin D, ((A * B - B * A) k2 j) ^ 2 = 2 := by
    have hsplit : ∑ j : Fin D, ((A * B - B * A) k2 j) ^ 2
        = ((A * B - B * A) k2 k0) ^ 2 + ((A * B - B * A) k2 k1) ^ 2 := by
      have hsub : ({k0, k1} : Finset (Fin D)) ⊆ Finset.univ := Finset.subset_univ _
      rw [← Finset.sum_subset hsub]
      · rw [Finset.sum_pair (by intro h; have := congrArg Fin.val h; simp [k0, k1] at this)]
      · intro j _ hj
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
        have hj0 : j.val ≠ 0 := fun h => hj.1 (Fin.ext h)
        have hj1 : j.val ≠ 1 := fun h => hj.2 (Fin.ext h)
        simp [Matrix.sub_apply, hAB, hBA, k2, hj0, hj1]
    rw [hsplit]
    simp [Matrix.sub_apply, hAB, hBA, k0, k1, k2]
    norm_num
  have hrow_ge3 : ∀ i : Fin D, i ∉ ({k0, k1, k2} : Finset (Fin D)) →
      ∑ j : Fin D, ((A * B - B * A) i j) ^ 2 = 0 := by
    intro i hi
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
    have hi0 : i.val ≠ 0 := fun h => hi.1 (Fin.ext h)
    have hi1 : i.val ≠ 1 := fun h => hi.2.1 (Fin.ext h)
    have hi2 : i.val ≠ 2 := fun h => hi.2.2 (Fin.ext h)
    have hi3 : i.val ≥ 3 := by omega
    refine Finset.sum_eq_zero fun j _ => ?_
    by_cases hij : i = j
    · subst hij
      simp [Matrix.sub_apply, hAB, hBA, hi0, hi1, hi2, hi3]
    · simp [Matrix.sub_apply, hAB, hBA, hi0, hi1, hi2, hi3, hij]
  unfold frobSq
  have hsub : ({k0, k1, k2} : Finset (Fin D)) ⊆ Finset.univ := Finset.subset_univ _
  rw [← Finset.sum_subset hsub (fun i _ hi => hrow_ge3 i hi)]
  rw [Finset.sum_insert (by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨fun h => by have := congrArg Fin.val h; simp [k0, k1] at this,
               fun h => by have := congrArg Fin.val h; simp [k0, k2] at this⟩),
      Finset.sum_pair (by intro h; have := congrArg Fin.val h; simp [k1, k2] at this)]
  rw [hrow0, hrow1, hrow2]
  norm_num

private lemma frobInner_eq_trace_transpose_mul {m n : ℕ}
    (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = Matrix.trace (Aᵀ * B) := by
  unfold frobInner
  rw [Matrix.trace]
  simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  exact Finset.sum_comm

private lemma frobSq_of_isOrthogonal {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) : frobSq Q = (D : ℝ) := by
  rw [← frobInner_self, frobInner_eq_trace_transpose_mul, hQ.1, Matrix.trace_one, Fintype.card_fin]

private lemma isOrthogonal_mul {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) (hB : IsOrthogonal B) : IsOrthogonal (A * B) := by
  constructor
  · calc (A * B)ᵀ * (A * B) = Bᵀ * (Aᵀ * A) * B := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = Bᵀ * (1 : Matrix (Fin D) (Fin D) ℝ) * B := by rw [hA.1]
      _ = Bᵀ * B := by simp
      _ = 1 := hB.1
  · calc (A * B) * (A * B)ᵀ = A * (B * Bᵀ) * Aᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = A * (1 : Matrix (Fin D) (Fin D) ℝ) * Aᵀ := by rw [hB.2]
      _ = A * Aᵀ := by simp
      _ = 1 := hA.2

private lemma orthogonal_procrustes_unique_recovery {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) :
    (∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
      Matrix.trace (Rᵀ * Q) ≤ (D : ℝ) ∧
      (Matrix.trace (Rᵀ * Q) = (D : ℝ) ↔ R = Q)) ∧
    (∀ Z : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Z →
      ∀ R : Matrix (Fin D) (Fin D) ℝ,
        frobSq (R * Z - Q * Z) = frobSq (R - Q) ∧
        (frobSq (R * Z - Q * Z) = 0 ↔ R = Q)) := by
  constructor
  · intro R hR
    have hdiff : frobSq (R - Q) = 2 * ((D : ℝ) - Matrix.trace (Rᵀ * Q)) := by
      rw [frobSq_sub, frobSq_of_isOrthogonal hR, frobSq_of_isOrthogonal hQ,
        frobInner_eq_trace_transpose_mul]
      ring
    have hnn := frobSq_nonneg (R - Q)
    refine ⟨by linarith, ?_⟩
    constructor
    · intro htr
      have h0 : frobSq (R - Q) = 0 := by linarith
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff (R - Q)).mp h0)
    · intro heq
      subst heq
      rw [hR.1, Matrix.trace_one, Fintype.card_fin]
  · intro Z hZ R
    have hmul : R * Z - Q * Z = (R - Q) * Z := by rw [Matrix.sub_mul]
    have hsq : frobSq (R * Z - Q * Z) = frobSq (R - Q) := by
      rw [hmul, frobSq_mul_orthogonal (R - Q) hZ]
    refine ⟨hsq, ?_⟩
    rw [hsq, frobSq_eq_zero_iff, sub_eq_zero]

private lemma vecMulVec_self_posSemidef {D : ℕ} (z : Fin D → ℝ) :
    (Matrix.vecMulVec z z).PosSemidef := by
  have hHerm : (Matrix.vecMulVec z z).IsHermitian := by
    ext i j
    simp [Matrix.conjTranspose_apply, Matrix.vecMulVec_apply, mul_comm]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro x
  have hquad : star x ⬝ᵥ (Matrix.vecMulVec z z *ᵥ x) = (dotProduct z x) ^ 2 := by
    rw [star_trivial, vecMulVec_mulVec_apply, dotProduct_smul, smul_eq_mul, dotProduct_comm x z, sq]
  rw [hquad]
  exact sq_nonneg _

/-- **THEOREM 5 (QUANTITATIVE PREDICTIONS FOR `EXP-NEXT-12` BLACK-BOX TRACE-MANIFOLD TRANSFER,
ROOTED ONTO `MotherPrimitive`, `ChiralStrategyAndGaugeComposition`, & `SpineSU2.su2Flow` +
`BridgeLohe.loheRHS` via `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg`).**
1. **(a) Gauge-invariant dual-teacher separability (`H1`, `MotherPrimitive` rooted):**
   For any `Z_A, Z_B : Matrix (Fin N) (Fin D) ℝ` and any `Q ∈ O(D)`:
   - `(Z_A * Q) * (Z_A * Q)ᵀ = Z_A * Z_Aᵀ`, preserving Gram Frobenius distance identically;
   - Quantitative Procrustes lower bound:
     `frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) ≤ (frobNorm Z_A + frobNorm Z_B) * frobNorm (Z_A * Q - Z_B)`;
   - Exact `MotherPrimitive.motherEnergy` Procrustes identity for `frobSq (Z_A * Q - Z_B)`;
   - Whenever `Z_A * Z_Aᵀ ≠ Z_B * Z_Bᵀ`, explicit strictly positive infimum floor
     `0 < δ ≤ sInf { r | ∃ Q, IsOrthogonal Q ∧ r = frobNorm (Z_A * Q - Z_B) }` with
     `δ = frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) / (frobNorm Z_A + frobNorm Z_B)`;
2. **(b) Non-Abelian step-level holonomy lower bound (`H2` & `H5`, `MotherPrimitive` rooted in `b2`):**
   For ANY `A, B` and ANY commuting comparator pair `U, V` (`U * V = V * U`):
   - `frobNorm (A * B - B * A) ≤ frobNorm (A * B - U * V) + frobNorm (B * A - V * U)`,
   - `(1 / 2) * frobNorm (A * B - B * A) ≤ max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U))`,
   - `(1 / 2) * frobSq (A * B - B * A) ≤ frobSq (A * B - U * V) + frobSq (B * A - V * U)`,
     with all six LHS and RHS quantities strictly positive whenever `A * B ≠ B * A`;
   - Constructive `SO(D)` (`3 ≤ D`) realization via `A = gaugeRot01 D, B = gaugeRot12 D`:
     exact `frobSq (A * B - B * A) = 6`, minimax Abelian floor `Real.sqrt 6 / 2 > 0`
     (sum-of-squares floor `3 > 0`), unique orthogonal Procrustes recovery over `O(D)` for each
     of `A`, `B`, `A * B`, and `B * A` (`tr(Rᵀ Q) ≤ D` with equality iff `R = Q`, and
     `frobSq (R * Z - Q * Z) = 0 ↔ R = Q` for every orthogonal probe frame `Z ∈ O(D)`), and exact
     `-1` vs `0` `MotherPrimitive.motherEnergy` gap;
3. **(c) D-optimal log-det submodular query dominance (`H6`, mathematics-grade via `CausalBurgSM`
   Sherman–Morrison theorems) & `D = 4` `SpineSU2.su2Flow` + `BridgeLohe.loheRHS` post-query
   precision rooting:**
   - **(c1)** For any nonempty finite prompt pool `Fin M` (`0 < M`), `S.PosDef`, and candidate
     vectors `x : Fin M → Fin D → ℝ` with innovations `q i = dotProduct (x i) (S⁻¹ *ᵥ x i)`:
     every rank-1 update `S + vecMulVec (x i) (x i)` is `PosDef` with exact log-det gain
     `Real.log (S + vecMulVec (x i) (x i)).det - Real.log S.det = logDetGain S (x i) ≥ 0`
     (`> 0 ↔ x i ≠ 0`); greedy max-surprise selection `i_star` exists and satisfies
     `(1 / M) * ∑ i, logDetGain S (x i) ≤ logDetGain S (x i_star)` (strict `<` iff
     `∃ i j : Fin M, q i ≠ q j`); and querying `x j` obeys exact submodular diminishing returns
     `logDetGain S' (x i) ≤ logDetGain S (x i)` (strict `<` iff `dotProduct (x i) (S⁻¹ *ᵥ x j) ≠ 0`).
   - **(c2)** For `D = 4` and any selected prompt `j : Fin M` (in particular greedy `i_star`),
     the Sherman–Morrison post-query precision `P' := smUpdate S⁻¹ (x j) = (S + vecMulVec (x j) (x j))⁻¹`
     is `PosDef` and enters `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` directly to
     certify `HasGradientAt`, `IsConstrainedGradientFor`, and the exact `SpineSU2.su2Flow` +
     `BridgeLohe.loheRHS` decomposition on `S³ ⊂ ℍ` (including the exact ridge-covariance formula
     when `S = G + ε • 1`, `G.PosSemidef`, `0 < ε`). -/
theorem blackbox_trace_manifold_transfer_predictions :
    -- (a) Gauge-invariant dual-teacher separability (H1) & MotherPrimitive Procrustes weld
    (∀ {N D : ℕ} (Z_A Z_B : Matrix (Fin N) (Fin D) ℝ),
      (∀ Q : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Q →
        (Z_A * Q) * (Z_A * Q)ᵀ = Z_A * Z_Aᵀ ∧
        frobNorm ((Z_A * Q) * (Z_A * Q)ᵀ - Z_B * Z_Bᵀ) = frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) ∧
        frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ)
          ≤ (frobNorm Z_A + frobNorm Z_B) * frobNorm (Z_A * Q - Z_B) ∧
        frobSq (Z_A * Q - Z_B)
          = frobSq Z_A + frobSq Z_B +
              2 * motherEnergy (Spine.Kr procrustesBondCoupling)
                    (procrustesConn (N := N) Qᵀ)
                    ![embedRectToComplex Z_Bᵀ, embedRectToComplex Z_Aᵀ]) ∧
      (Z_A * Z_Aᵀ ≠ Z_B * Z_Bᵀ →
        let δ := frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) / (frobNorm Z_A + frobNorm Z_B)
        0 < δ ∧
        (∀ Q : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Q → δ ≤ frobNorm (Z_A * Q - Z_B)) ∧
        δ ≤ sInf { r : ℝ | ∃ Q : Matrix (Fin D) (Fin D) ℝ,
              IsOrthogonal Q ∧ r = frobNorm (Z_A * Q - Z_B) })) ∧
    -- (b1) Non-Abelian step-level holonomy lower bound (H2 & H5; all 6 positivity bounds)
    (∀ {D : ℕ} (A B U V : Matrix (Fin D) (Fin D) ℝ),
      U * V = V * U →
      frobNorm (A * B - B * A) ≤ frobNorm (A * B - U * V) + frobNorm (B * A - V * U) ∧
      (1 / 2 : ℝ) * frobNorm (A * B - B * A)
        ≤ max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U)) ∧
      (1 / 2 : ℝ) * frobSq (A * B - B * A)
        ≤ frobSq (A * B - U * V) + frobSq (B * A - V * U) ∧
      (A * B ≠ B * A →
        0 < frobNorm (A * B - B * A) ∧
        0 < frobNorm (A * B - U * V) + frobNorm (B * A - V * U) ∧
        0 < (1 / 2 : ℝ) * frobNorm (A * B - B * A) ∧
        0 < max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U)) ∧
        0 < (1 / 2 : ℝ) * frobSq (A * B - B * A) ∧
        0 < frobSq (A * B - U * V) + frobSq (B * A - V * U))) ∧
    -- (b2) Constructive SO(D) (D ≥ 3) witness, unique Procrustes recovery, & MotherPrimitive gap
    (∀ (D : ℕ) (hD : 3 ≤ D),
      let A := gaugeRot01 D
      let B := gaugeRot12 D
      let z₀ : Fin D → ℝ := Pi.single (⟨0, by omega⟩ : Fin D) 1
      IsOrthogonal A ∧ A.det = 1 ∧
      IsOrthogonal B ∧ B.det = 1 ∧
      frobSq (A * B - B * A) = 6 ∧
      frobNorm (A * B - B * A) = Real.sqrt 6 ∧
      (∀ Q ∈ ([A, B, A * B, B * A] : List (Matrix (Fin D) (Fin D) ℝ)),
        (∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
          Matrix.trace (Rᵀ * Q) ≤ (D : ℝ) ∧
          (Matrix.trace (Rᵀ * Q) = (D : ℝ) ↔ R = Q)) ∧
        (∀ Z : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Z →
          ∀ R : Matrix (Fin D) (Fin D) ℝ,
            frobSq (R * Z - Q * Z) = frobSq (R - Q) ∧
            (frobSq (R * Z - Q * Z) = 0 ↔ R = Q))) ∧
      (∀ U V : Matrix (Fin D) (Fin D) ℝ, U * V = V * U →
        Real.sqrt 6 / 2 ≤ max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U)) ∧
        3 ≤ frobSq (A * B - U * V) + frobSq (B * A - V * U)) ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (B * A))
        ![embedRectToComplex (colVec ((B * A) *ᵥ z₀)), embedRectToComplex (colVec z₀)] = -1 ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (A * B))
        ![embedRectToComplex (colVec ((B * A) *ᵥ z₀)), embedRectToComplex (colVec z₀)] = 0) ∧
    -- (c1) Mathematics-grade D-optimal log-det submodular query dominance (H6)
    (∀ {M D : ℕ}, 0 < M → ∀ (S : Matrix (Fin D) (Fin D) ℝ) (x : Fin M → Fin D → ℝ),
      S.PosDef →
      let q : Fin M → ℝ := fun i => dotProduct (x i) (S⁻¹ *ᵥ x i)
      (∀ i : Fin M,
        (S + Matrix.vecMulVec (x i) (x i)).PosDef ∧
        0 ≤ q i ∧
        (0 < q i ↔ x i ≠ 0) ∧
        Real.log (S + Matrix.vecMulVec (x i) (x i)).det - Real.log S.det = logDetGain S (x i) ∧
        0 ≤ logDetGain S (x i) ∧
        (0 < logDetGain S (x i) ↔ x i ≠ 0)) ∧
      (∃ i_star : Fin M,
        (∀ i : Fin M, q i ≤ q i_star) ∧
        (∀ i : Fin M, logDetGain S (x i) ≤ logDetGain S (x i_star)) ∧
        (1 / (M : ℝ)) * ∑ i : Fin M, logDetGain S (x i) ≤ logDetGain S (x i_star) ∧
        ((1 / (M : ℝ)) * ∑ i : Fin M, logDetGain S (x i) < logDetGain S (x i_star)
          ↔ ∃ i j : Fin M, q i ≠ q j)) ∧
      (∀ i j : Fin M,
        let S' := S + Matrix.vecMulVec (x j) (x j)
        logDetGain S' (x i) ≤ logDetGain S (x i) ∧
        (logDetGain S' (x i) < logDetGain S (x i)
          ↔ dotProduct (x i) (S⁻¹ *ᵥ x j) ≠ 0))) ∧
    -- (c2) D = 4 post-query Sherman-Morrison precision weld onto SpineSU2.su2Flow + BridgeLohe.loheRHS
    (∀ {M : ℕ} (S : Matrix (Fin 4) (Fin 4) ℝ) (x : Fin M → Fin 4 → ℝ),
      S.PosDef →
      ∀ (j : Fin M),
        let S' := S + Matrix.vecMulVec (x j) (x j)
        let P' := smUpdate S⁻¹ (x j)
        S'.PosDef ∧ P' = S'⁻¹ ∧ P'.PosDef ∧
        (∀ {N : ℕ} (K : Coupling (Fin N)) (α ε : ℝ)
            (q_u : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q_u i‖ = 1)
            (i₀ : Fin N), (∀ i : Fin N, K i₀ i = K i i₀) →
          let f : ℍ → ℝ := fun u =>
            -(1 / 2 : ℝ) *
                frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q_u i₀ u)) -
              ((α * ε) / 2) * inner ℝ u (quatMatApply P' u)
          let g : ℍ :=
            -(∑ i : Fin N, Spine.Kr K i₀ i • q_u i) - (α * ε) • quatMatApply P' (q_u i₀)
          HasGradientAt f g (q_u i₀) ∧
          InnerProductSpace.IsConstrainedGradientFor f (q_u i₀)
            (InnerProductSpace.projTangent (q_u i₀) g) ∧
          (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q_u i₀) t →
            -t = -UniversalCouplingManifold.coupledLoheGradRHS (Spine.Kr K) q_u i₀ -
                  loheRHS (q_u i₀) ((α * ε) • quatMatApply P' (q_u i₀)) ∧
            Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
              SpineSU2.su2Flow K (SpineSU2.ofQuat q_u hq (fun _ => 1)) i₀ +
                Quaternion.toMatrixℂ ((2 : ℝ) •
                  InnerProductSpace.projTangent (q_u i₀) ((α * ε) • quatMatApply P' (q_u i₀))) ∧
            (∀ G : Matrix (Fin 4) (Fin 4) ℝ, G.PosSemidef → 0 < ε → S = G + ε • 1 →
              Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
                SpineSU2.su2Flow K (SpineSU2.ofQuat q_u hq (fun _ => 1)) i₀ +
                  Quaternion.toMatrixℂ ((2 : ℝ) •
                    loheRHS (q_u i₀)
                      (α • quatMatApply ((G + Matrix.vecMulVec (x j) (x j)) * P') (q_u i₀))))))) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- (a) Gauge-invariant dual-teacher separability (H1)
    intro N D Z_A Z_B
    have hQ_all : ∀ Q : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Q →
        (Z_A * Q) * (Z_A * Q)ᵀ = Z_A * Z_Aᵀ ∧
        frobNorm ((Z_A * Q) * (Z_A * Q)ᵀ - Z_B * Z_Bᵀ) = frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) ∧
        frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ)
          ≤ (frobNorm Z_A + frobNorm Z_B) * frobNorm (Z_A * Q - Z_B) ∧
        frobSq (Z_A * Q - Z_B)
          = frobSq Z_A + frobSq Z_B +
              2 * motherEnergy (Spine.Kr procrustesBondCoupling)
                    (procrustesConn (N := N) Qᵀ)
                    ![embedRectToComplex Z_Bᵀ, embedRectToComplex Z_Aᵀ] := by
      intro Q hQ
      have hgram : (Z_A * Q) * (Z_A * Q)ᵀ = Z_A * Z_Aᵀ := by
        calc (Z_A * Q) * (Z_A * Q)ᵀ
            = Z_A * (Q * Qᵀ) * Z_Aᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
          _ = Z_A * (1 : Matrix (Fin D) (Fin D) ℝ) * Z_Aᵀ := by rw [hQ.2]
          _ = Z_A * Z_Aᵀ := by simp
      have hdist_eq : frobNorm ((Z_A * Q) * (Z_A * Q)ᵀ - Z_B * Z_Bᵀ)
          = frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) := by rw [hgram]
      have hbound : frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ)
          ≤ (frobNorm Z_A + frobNorm Z_B) * frobNorm (Z_A * Q - Z_B) := by
        set X := Z_A * Q
        have hfac : Z_A * Z_Aᵀ - Z_B * Z_Bᵀ = (X - Z_B) * Xᵀ + Z_B * (X - Z_B)ᵀ := by
          rw [← hgram]
          simp [Matrix.sub_mul, Matrix.mul_sub, Matrix.transpose_sub, sub_add_sub_cancel]
        rw [hfac]
        calc frobNorm ((X - Z_B) * Xᵀ + Z_B * (X - Z_B)ᵀ)
            ≤ frobNorm ((X - Z_B) * Xᵀ) + frobNorm (Z_B * (X - Z_B)ᵀ) := frobNorm_add_le _ _
          _ ≤ frobNorm (X - Z_B) * frobNorm Xᵀ + frobNorm Z_B * frobNorm (X - Z_B)ᵀ :=
              add_le_add (frobNorm_mul_le _ _) (frobNorm_mul_le _ _)
          _ = frobNorm (X - Z_B) * frobNorm X + frobNorm Z_B * frobNorm (X - Z_B) := by
              rw [frobNorm_transpose, frobNorm_transpose]
          _ = (frobNorm Z_A + frobNorm Z_B) * frobNorm (Z_A * Q - Z_B) := by
              rw [show frobNorm X = frobNorm Z_A from frobNorm_mul_orthogonal Z_A hQ]
              ring
      have hmother : frobSq (Z_A * Q - Z_B)
          = frobSq Z_A + frobSq Z_B +
              2 * motherEnergy (Spine.Kr procrustesBondCoupling)
                    (procrustesConn (N := N) Qᵀ)
                    ![embedRectToComplex Z_Bᵀ, embedRectToComplex Z_Aᵀ] := by
        have hQt : IsOrthogonal Qᵀ := isOrthogonal_transpose hQ
        have hm := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 Z_Aᵀ Z_Bᵀ).2.1
          Qᵀ hQt).2.2.2
        have htr_sub : (Z_A * Q - Z_B)ᵀ = Qᵀ * Z_Aᵀ - Z_Bᵀ := by
          simp [Matrix.transpose_sub, Matrix.transpose_mul]
        rw [← frobSq_transpose (Z_A * Q - Z_B), htr_sub, hm, frobSq_transpose, frobSq_transpose]
      exact ⟨hgram, hdist_eq, hbound, hmother⟩
    refine ⟨hQ_all, fun hne => ?_⟩
    dsimp only
    have hnum_pos : 0 < frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) :=
      (frobNorm_pos_iff _).mpr (sub_ne_zero.mpr hne)
    have hden_pos : 0 < frobNorm Z_A + frobNorm Z_B := by
      have hnnA := frobNorm_nonneg Z_A
      have hnnB := frobNorm_nonneg Z_B
      by_contra hle
      push Not at hle
      have hA0 : frobNorm Z_A = 0 := by linarith
      have hB0 : frobNorm Z_B = 0 := by linarith
      have hZA0 : Z_A = 0 := by
        have : frobSq Z_A = 0 := by rw [← frobNorm_sq, hA0]; ring
        exact (frobSq_eq_zero_iff Z_A).mp this
      have hZB0 : Z_B = 0 := by
        have : frobSq Z_B = 0 := by rw [← frobNorm_sq, hB0]; ring
        exact (frobSq_eq_zero_iff Z_B).mp this
      exact hne (by simp [hZA0, hZB0])
    have hδ_pos : 0 < frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) / (frobNorm Z_A + frobNorm Z_B) :=
      div_pos hnum_pos hden_pos
    have hδ_le : ∀ Q : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Q →
        frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) / (frobNorm Z_A + frobNorm Z_B)
          ≤ frobNorm (Z_A * Q - Z_B) := by
      intro Q hQ
      rw [div_le_iff₀ hden_pos]
      have hb := (hQ_all Q hQ).2.2.1
      linarith
    have hne_set : ({ r : ℝ | ∃ Q : Matrix (Fin D) (Fin D) ℝ,
        IsOrthogonal Q ∧ r = frobNorm (Z_A * Q - Z_B) }).Nonempty :=
      ⟨frobNorm (Z_A * 1 - Z_B), 1, ⟨by simp, by simp⟩, rfl⟩
    have hinf_le : frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) / (frobNorm Z_A + frobNorm Z_B)
        ≤ sInf { r : ℝ | ∃ Q : Matrix (Fin D) (Fin D) ℝ,
            IsOrthogonal Q ∧ r = frobNorm (Z_A * Q - Z_B) } := by
      refine le_csInf hne_set ?_
      rintro r ⟨Q, hQ, rfl⟩
      exact hδ_le Q hQ
    exact ⟨hδ_pos, hδ_le, hinf_le⟩
  · -- (b1) Non-Abelian step-level holonomy lower bound
    intro D A B U V hcomm
    have hsplit : A * B - B * A = (A * B - U * V) - (B * A - V * U) := by
      rw [hcomm]; abel
    have htri : frobNorm (A * B - B * A)
        ≤ frobNorm (A * B - U * V) + frobNorm (B * A - V * U) := by
      rw [hsplit]
      exact frobNorm_sub_le _ _
    have hmax : (1 / 2 : ℝ) * frobNorm (A * B - B * A)
        ≤ max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U)) := by
      have h1 : frobNorm (A * B - U * V) ≤ max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U)) :=
        le_max_left _ _
      have h2 : frobNorm (B * A - V * U) ≤ max (frobNorm (A * B - U * V)) (frobNorm (B * A - V * U)) :=
        le_max_right _ _
      linarith
    have hsq : (1 / 2 : ℝ) * frobSq (A * B - B * A)
        ≤ frobSq (A * B - U * V) + frobSq (B * A - V * U) := by
      have h1 : frobNorm (A * B - B * A) ^ 2
          ≤ (frobNorm (A * B - U * V) + frobNorm (B * A - V * U)) ^ 2 := by
        nlinarith [frobNorm_nonneg (A * B - B * A), frobNorm_nonneg (A * B - U * V),
          frobNorm_nonneg (B * A - V * U)]
      have h2 : (frobNorm (A * B - U * V) + frobNorm (B * A - V * U)) ^ 2
          ≤ 2 * (frobNorm (A * B - U * V) ^ 2 + frobNorm (B * A - V * U) ^ 2) := by
        nlinarith [sq_nonneg (frobNorm (A * B - U * V) - frobNorm (B * A - V * U))]
      rw [frobNorm_sq] at h1
      rw [frobNorm_sq, frobNorm_sq] at h2
      linarith
    refine ⟨htri, hmax, hsq, fun hne => ?_⟩
    have hnorm_pos : 0 < frobNorm (A * B - B * A) :=
      (frobNorm_pos_iff _).mpr (sub_ne_zero.mpr hne)
    have hhalf_pos : 0 < (1 / 2 : ℝ) * frobNorm (A * B - B * A) :=
      mul_pos (by norm_num) hnorm_pos
    have hsq_pos : 0 < (1 / 2 : ℝ) * frobSq (A * B - B * A) :=
      mul_pos (by norm_num) ((frobSq_pos_iff _).mpr (sub_ne_zero.mpr hne))
    exact ⟨hnorm_pos, lt_of_lt_of_le hnorm_pos htri, hhalf_pos, lt_of_lt_of_le hhalf_pos hmax,
      hsq_pos, lt_of_lt_of_le hsq_pos hsq⟩
  · -- (b2) Constructive SO(D) (D ≥ 3) witness, unique Procrustes recovery, & MotherPrimitive gap
    intro D hD
    dsimp only
    rcases procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 D hD with
      ⟨hA_orth, hA_det, hB_orth, hB_det, _, _, _, _, hE_BA, hE_AB⟩
    have hfsq : frobSq (gaugeRot01 D * gaugeRot12 D - gaugeRot12 D * gaugeRot01 D) = 6 :=
      gaugeRot01_gaugeRot12_commutator_frobSq hD
    have hfnorm : frobNorm (gaugeRot01 D * gaugeRot12 D - gaugeRot12 D * gaugeRot01 D) = Real.sqrt 6 := by
      unfold frobNorm; rw [hfsq]
    have huniq : ∀ Q ∈ ([gaugeRot01 D, gaugeRot12 D, gaugeRot01 D * gaugeRot12 D,
        gaugeRot12 D * gaugeRot01 D] : List (Matrix (Fin D) (Fin D) ℝ)),
        (∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
          Matrix.trace (Rᵀ * Q) ≤ (D : ℝ) ∧
          (Matrix.trace (Rᵀ * Q) = (D : ℝ) ↔ R = Q)) ∧
        (∀ Z : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Z →
          ∀ R : Matrix (Fin D) (Fin D) ℝ,
            frobSq (R * Z - Q * Z) = frobSq (R - Q) ∧
            (frobSq (R * Z - Q * Z) = 0 ↔ R = Q)) := by
      intro Q hQmem
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hQmem
      rcases hQmem with rfl | rfl | rfl | rfl
      · exact orthogonal_procrustes_unique_recovery hA_orth
      · exact orthogonal_procrustes_unique_recovery hB_orth
      · exact orthogonal_procrustes_unique_recovery (isOrthogonal_mul hA_orth hB_orth)
      · exact orthogonal_procrustes_unique_recovery (isOrthogonal_mul hB_orth hA_orth)
    refine ⟨hA_orth, hA_det, hB_orth, hB_det, hfsq, hfnorm, huniq, ?_, hE_BA, hE_AB⟩
    intro U V hcomm
    have hsplit : gaugeRot01 D * gaugeRot12 D - gaugeRot12 D * gaugeRot01 D
        = (gaugeRot01 D * gaugeRot12 D - U * V) - (gaugeRot12 D * gaugeRot01 D - V * U) := by
      rw [hcomm]; abel
    have htri : Real.sqrt 6
        ≤ frobNorm (gaugeRot01 D * gaugeRot12 D - U * V)
          + frobNorm (gaugeRot12 D * gaugeRot01 D - V * U) := by
      rw [← hfnorm, hsplit]
      exact frobNorm_sub_le _ _
    have hmax : Real.sqrt 6 / 2
        ≤ max (frobNorm (gaugeRot01 D * gaugeRot12 D - U * V))
              (frobNorm (gaugeRot12 D * gaugeRot01 D - V * U)) := by
      have h1 := le_max_left (frobNorm (gaugeRot01 D * gaugeRot12 D - U * V))
        (frobNorm (gaugeRot12 D * gaugeRot01 D - V * U))
      have h2 := le_max_right (frobNorm (gaugeRot01 D * gaugeRot12 D - U * V))
        (frobNorm (gaugeRot12 D * gaugeRot01 D - V * U))
      linarith
    have hsq : 3 ≤ frobSq (gaugeRot01 D * gaugeRot12 D - U * V)
        + frobSq (gaugeRot12 D * gaugeRot01 D - V * U) := by
      have h1 : Real.sqrt 6 ^ 2
          ≤ (frobNorm (gaugeRot01 D * gaugeRot12 D - U * V)
            + frobNorm (gaugeRot12 D * gaugeRot01 D - V * U)) ^ 2 := by
        nlinarith [Real.sqrt_nonneg 6,
          frobNorm_nonneg (gaugeRot01 D * gaugeRot12 D - U * V),
          frobNorm_nonneg (gaugeRot12 D * gaugeRot01 D - V * U)]
      have h2 : (frobNorm (gaugeRot01 D * gaugeRot12 D - U * V)
            + frobNorm (gaugeRot12 D * gaugeRot01 D - V * U)) ^ 2
          ≤ 2 * (frobSq (gaugeRot01 D * gaugeRot12 D - U * V)
            + frobSq (gaugeRot12 D * gaugeRot01 D - V * U)) := by
        have hs1 := frobNorm_sq (gaugeRot01 D * gaugeRot12 D - U * V)
        have hs2 := frobNorm_sq (gaugeRot12 D * gaugeRot01 D - V * U)
        nlinarith [sq_nonneg (frobNorm (gaugeRot01 D * gaugeRot12 D - U * V)
          - frobNorm (gaugeRot12 D * gaugeRot01 D - V * U))]
      have h6 : Real.sqrt 6 ^ 2 = 6 := Real.sq_sqrt (by norm_num)
      linarith
    exact ⟨hmax, hsq⟩
  · -- (c) D-optimal log-det submodular teacher-query dominance (via CausalBurgSM)
    intro M D hM S x hS
    dsimp only
    set q : Fin M → ℝ := fun i => dotProduct (x i) (S⁻¹ *ᵥ x i)
    have hSdet_pos : 0 < S.det := hS.det_pos
    have hcand : ∀ i : Fin M,
        (S + Matrix.vecMulVec (x i) (x i)).PosDef ∧
        0 ≤ q i ∧
        (0 < q i ↔ x i ≠ 0) ∧
        Real.log (S + Matrix.vecMulVec (x i) (x i)).det - Real.log S.det = logDetGain S (x i) ∧
        0 ≤ logDetGain S (x i) ∧
        (0 < logDetGain S (x i) ↔ x i ≠ 0) := by
      intro i
      have hpd := rankOneUpdate_posDef hS (x i)
      have hsm := shermanMorrison_denom_ge_one hS (x i)
      have hqi_nn : 0 ≤ q i := by linarith [hsm.1]
      have hqi_pos_iff : 0 < q i ↔ x i ≠ 0 := by
        constructor
        · intro hpos hx0
          have : q i = 0 := by simp [q, hx0]
          linarith
        · intro hne
          linarith [hsm.2.2 hne]
      have hdet := matrix_determinant_lemma_rankOne hS (x i)
      have h1pq_pos : 0 < 1 + q i := hsm.2.1
      have hlog_eq : Real.log (S + Matrix.vecMulVec (x i) (x i)).det - Real.log S.det
          = logDetGain S (x i) := by
        unfold logDetGain
        rw [hdet, Real.log_mul hSdet_pos.ne' h1pq_pos.ne']
        ring
      have hgain_nn : 0 ≤ logDetGain S (x i) := Real.log_nonneg hsm.1
      have hgain_pos_iff : 0 < logDetGain S (x i) ↔ x i ≠ 0 := by
        unfold logDetGain
        rw [Real.log_pos_iff (le_of_lt h1pq_pos), lt_add_iff_pos_right]
        exact hqi_pos_iff
      exact ⟨hpd, hqi_nn, hqi_pos_iff, hlog_eq, hgain_nn, hgain_pos_iff⟩
    have huniv_ne : (Finset.univ : Finset (Fin M)).Nonempty :=
      ⟨⟨0, hM⟩, Finset.mem_univ _⟩
    rcases Finset.exists_max_image Finset.univ q huniv_ne with ⟨i_star, _, hi_star⟩
    have hq_max : ∀ i : Fin M, q i ≤ q i_star := fun i => hi_star i (Finset.mem_univ i)
    have hlog_max : ∀ i : Fin M, logDetGain S (x i) ≤ logDetGain S (x i_star) := by
      intro i
      unfold logDetGain
      have h1p : 0 < 1 + q i := by linarith [(hcand i).2.1]
      exact Real.log_le_log h1p (by linarith [hq_max i])
    have hM_pos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
    have havg_le : (1 / (M : ℝ)) * ∑ i : Fin M, logDetGain S (x i) ≤ logDetGain S (x i_star) := by
      have hsum_le : ∑ i : Fin M, logDetGain S (x i) ≤ ∑ _i : Fin M, logDetGain S (x i_star) :=
        Finset.sum_le_sum fun i _ => hlog_max i
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hsum_le
      calc (1 / (M : ℝ)) * ∑ i : Fin M, logDetGain S (x i)
          ≤ (1 / (M : ℝ)) * ((M : ℝ) * logDetGain S (x i_star)) :=
            mul_le_mul_of_nonneg_left hsum_le (by positivity)
        _ = logDetGain S (x i_star) := by field_simp [hM_pos.ne']
    have havg_lt_iff :
        (1 / (M : ℝ)) * ∑ i : Fin M, logDetGain S (x i) < logDetGain S (x i_star)
          ↔ ∃ i j : Fin M, q i ≠ q j := by
      constructor
      · intro hlt
        by_contra hall
        push Not at hall
        have hconst : ∀ i : Fin M, logDetGain S (x i) = logDetGain S (x i_star) := by
          intro i
          change Real.log (1 + q i) = Real.log (1 + q i_star)
          rw [hall i i_star]
        have hsum_eq : ∑ i : Fin M, logDetGain S (x i) = (M : ℝ) * logDetGain S (x i_star) := by
          rw [Finset.sum_congr rfl (fun i _ => hconst i), Finset.sum_const, Finset.card_univ,
            Fintype.card_fin, nsmul_eq_mul]
        rw [hsum_eq] at hlt
        have heq : (1 / (M : ℝ)) * ((M : ℝ) * logDetGain S (x i_star)) = logDetGain S (x i_star) := by
          field_simp [hM_pos.ne']
        linarith
      · rintro ⟨i₁, i₂, hne⟩
        have hex_lt : ∃ i₀ : Fin M, q i₀ < q i_star := by
          by_cases h1 : q i₁ = q i_star
          · exact ⟨i₂, lt_of_le_of_ne (hq_max i₂) (fun h2 => hne (h1.trans h2.symm))⟩
          · exact ⟨i₁, lt_of_le_of_ne (hq_max i₁) h1⟩
        rcases hex_lt with ⟨i₀, hi₀⟩
        have hlog_lt : logDetGain S (x i₀) < logDetGain S (x i_star) := by
          unfold logDetGain
          have h1p : 0 < 1 + q i₀ := by linarith [(hcand i₀).2.1]
          exact Real.log_lt_log h1p (by linarith)
        have hsum_lt : ∑ i : Fin M, logDetGain S (x i) < ∑ _i : Fin M, logDetGain S (x i_star) :=
          Finset.sum_lt_sum (fun i _ => hlog_max i) ⟨i₀, Finset.mem_univ i₀, hlog_lt⟩
        rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hsum_lt
        have hmul_lt := mul_lt_mul_of_pos_left hsum_lt (by positivity : (0 : ℝ) < 1 / (M : ℝ))
        have heq : (1 / (M : ℝ)) * ((M : ℝ) * logDetGain S (x i_star)) = logDetGain S (x i_star) := by
          field_simp [hM_pos.ne']
        linarith
    -- Submodular diminishing returns via CausalBurgSM.shermanMorrison_loewner_contraction
    have hsubmod : ∀ i j : Fin M,
        let S' := S + Matrix.vecMulVec (x j) (x j)
        logDetGain S' (x i) ≤ logDetGain S (x i) ∧
        (logDetGain S' (x i) < logDetGain S (x i)
          ↔ dotProduct (x i) (S⁻¹ *ᵥ x j) ≠ 0) := by
      intro i j
      dsimp only
      set S' := S + Matrix.vecMulVec (x j) (x j)
      have hinv := (shermanMorrison_rankOne_inv hS (x j)).2.2.1
      have hloew := shermanMorrison_loewner_contraction hS (x j) (x i)
      have hden_pos : 0 < 1 + dotProduct (x j) (S⁻¹ *ᵥ x j) :=
        (shermanMorrison_denom_ge_one hS (x j)).2.1
      have hq'_eq : dotProduct (x i) (S'⁻¹ *ᵥ x i)
          = dotProduct (x i) (S⁻¹ *ᵥ x i)
            - (dotProduct (x i) (S⁻¹ *ᵥ x j)) ^ 2 / (1 + dotProduct (x j) (S⁻¹ *ᵥ x j)) := by
        rw [show S'⁻¹ = smUpdate S⁻¹ (x j) from hinv]; exact hloew.1
      have hq'_nn : 0 ≤ dotProduct (x i) (S'⁻¹ *ᵥ x i) := by
        rw [show S'⁻¹ = smUpdate S⁻¹ (x j) from hinv]; exact hloew.2.1
      have hq'_le : dotProduct (x i) (S'⁻¹ *ᵥ x i) ≤ dotProduct (x i) (S⁻¹ *ᵥ x i) := by
        rw [show S'⁻¹ = smUpdate S⁻¹ (x j) from hinv]; exact hloew.2.2
      have h1p'_pos : 0 < 1 + dotProduct (x i) (S'⁻¹ *ᵥ x i) := by linarith
      have h1p_pos : 0 < 1 + dotProduct (x i) (S⁻¹ *ᵥ x i) := by linarith [(hcand i).2.1]
      refine ⟨Real.log_le_log h1p'_pos (by linarith), ?_⟩
      unfold logDetGain
      rw [Real.log_lt_log_iff h1p'_pos h1p_pos, hq'_eq]
      constructor
      · intro hlt hzero
        rw [hzero] at hlt
        simp at hlt
      · intro hne
        have hdrop_pos : 0 < (dotProduct (x i) (S⁻¹ *ᵥ x j)) ^ 2 / (1 + dotProduct (x j) (S⁻¹ *ᵥ x j)) :=
          div_pos (sq_pos_of_ne_zero hne) hden_pos
        linarith
    exact ⟨hcand, ⟨i_star, hq_max, hlog_max, havg_le, havg_lt_iff⟩, hsubmod⟩
  · -- (c2) D = 4 post-query Sherman-Morrison precision weld onto SpineSU2.su2Flow + BridgeLohe.loheRHS
    intro M S x hS j
    dsimp only
    set S' := S + Matrix.vecMulVec (x j) (x j)
    set P' := smUpdate S⁻¹ (x j)
    have hS'_pd : S'.PosDef := rankOneUpdate_posDef hS (x j)
    have hP'_eq : P' = S'⁻¹ := (shermanMorrison_rankOne_inv hS (x j)).2.2.1.symm
    have hP'_pd : P'.PosDef := by
      rw [hP'_eq]
      exact hS'_pd.inv
    refine ⟨hS'_pd, hP'_eq, hP'_pd, ?_⟩
    intro N K α ε q_u hq i₀ hK
    have hburg := causal_burg_quat_flow_eq_loheRHS_add_burg K α ε hP'_pd q_u hq i₀ hK
    refine ⟨hburg.1, hburg.2.1, fun t ht => ?_⟩
    have ht_all := hburg.2.2 t ht
    refine ⟨ht_all.2.1, ht_all.2.2.1, fun G hG hε hSG => ?_⟩
    set G' := G + Matrix.vecMulVec (x j) (x j)
    have hG'_psd : G'.PosSemidef := hG.add (vecMulVec_self_posSemidef (x j))
    have hP'_ridge : P' = (G' + ε • (1 : Matrix (Fin 4) (Fin 4) ℝ))⁻¹ := by
      rw [hP'_eq]
      congr 1
      simp only [S', G', hSG]
      abel
    exact ht_all.2.2.2 G' hG'_psd hε hP'_ridge

end BlackBoxTraceManifoldTransfer

/-! ============================================================================
    CONCRETE NON-VACUITY WITNESSES (EXERCISING ALL 5 HEADLINE THEOREMS)
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity witness for **Theorem 1** (`adaptive_ema_spike_variance_bias_law`):
Concrete `λ_lo = 1/2`, `λ_hi = 3/4`, `σ_sq = 1`:
- Steady-state variances `emaVar (3/4) = 1/7 < 1/3 = emaVar (1/2)`;
- Stationary (`Δ_sq = 0`): braking strictly worsens post-steady-state MSE (`1/7 → 2/7`);
- Exact crossover thresholds: clean-prior `3/5`, post-steady-state `16/35`;
  - Below threshold (`Δ_sq = 1/2`): braking strictly loses;
  - Above threshold (`Δ_sq = 1`): braking strictly wins, AND `λ* = 1/2` is the unique global
    minimizer of `emaOneStepMSE lam 1 1` (minimum `1/2`, exercising Part b2);
- False-alarm mixtures (Part c1): braking strictly loses at `q = 1/2, Δ_sq = 1` AND at `q = 0`;
- Genuine two-site `emaBondEnergy` gradient-step rooting on `ℝ²` (Part c2) with `μ₀ = ![0, 0]`,
  `μ₁ = ![1, 0]`, `ε = ![0, 1]`, `η = ![0, 1 / Real.sqrt 7]` (`η ⬝ᵥ η = 1/7 = emaVar (3/4) * (ε ⬝ᵥ ε)`):
  directional derivative `HasDerivAt`, `emaRaw` steepest-descent step, 2-sign `emaOneStepMSE`
  (`= 1/2`), AND 4-sign `emaPostSteadyMSE` (`= 15/28`). -/
example :
    emaVar (3 / 4) = 1 / 7 ∧
    emaVar (1 / 2) = 1 / 3 ∧
    emaVar (3 / 4) < emaVar (1 / 2) ∧
    emaPostSteadyMSE (3 / 4) (3 / 4) 0 1 = 1 / 7 ∧
    emaPostSteadyMSE (3 / 4) (1 / 2) 0 1 = 2 / 7 ∧
    emaOneStepShiftThreshold (1 / 2) (3 / 4) = 3 / 5 ∧
    emaPostSteadyShiftThreshold (1 / 2) (3 / 4) = 16 / 35 ∧
    emaOneStepMSE (3 / 4) (1 / 2) 1 < emaOneStepMSE (1 / 2) (1 / 2) 1 ∧
    emaOneStepMSE (1 / 2) 1 1 < emaOneStepMSE (3 / 4) 1 1 ∧
    (emaOneStepMSE (1 / 2) 1 1 = 1 / 2 ∧
      ∀ lam : ℝ, emaOneStepMSE (1 / 2) 1 1 ≤ emaOneStepMSE lam 1 1 ∧
        (emaOneStepMSE (1 / 2) 1 1 = emaOneStepMSE lam 1 1 ↔ lam = 1 / 2)) ∧
    emaMixtureMSE (3 / 4) (1 / 2) 1 1 < emaMixtureMSE (1 / 2) (1 / 2) 1 1 ∧
    emaMixtureMSE (3 / 4) 0 1 1 < emaMixtureMSE (1 / 2) 0 1 1 ∧
    emaPostSteadyMixtureMSE (3 / 4) (3 / 4) 0 1 1 < emaPostSteadyMixtureMSE (3 / 4) (1 / 2) 0 1 1 ∧
    (let μ₀ : Fin 2 → ℝ := ![0, 0]
     let μ₁ : Fin 2 → ℝ := ![1, 0]
     let ε : Fin 2 → ℝ := ![0, 1]
     let η : Fin 2 → ℝ := ![0, 1 / Real.sqrt 7]
     HasDerivAt (fun t : ℝ => emaBondEnergy μ₁ (μ₀ + t • μ₁)) (-1) 0 ∧
     emaRaw (1 / 2) μ₀ (fun _ => μ₁) 1 = μ₀ - (1 - 1 / 2 : ℝ) • (μ₀ - μ₁) ∧
     emaBondEnergy μ₁ (emaRaw (1 / 2) μ₀ (fun _ => μ₁ + ε) 1)
       + emaBondEnergy μ₁ (emaRaw (1 / 2) μ₀ (fun _ => μ₁ - ε) 1) = 1 / 2 ∧
     (1 / 2 : ℝ) *
       (emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ + η) (fun _ => μ₁ + ε) 1) +
        emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ + η) (fun _ => μ₁ - ε) 1) +
        emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ - η) (fun _ => μ₁ + ε) 1) +
        emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ - η) (fun _ => μ₁ - ε) 1)) = 15 / 28) := by
  have ha1 := adaptive_ema_spike_variance_bias_law.1 (3 / 4) (by norm_num) (by norm_num)
  have ha2 := adaptive_ema_spike_variance_bias_law.2.1 (1 / 2) (3 / 4)
    (by norm_num) (by norm_num) (by norm_num)
  have hb_below := adaptive_ema_spike_variance_bias_law.2.2.1 (1 / 2) (3 / 4) (1 / 2) 1
    (by norm_num) (by norm_num) (by norm_num)
  have hb_above := adaptive_ema_spike_variance_bias_law.2.2.1 (1 / 2) (3 / 4) 1 1
    (by norm_num) (by norm_num) (by norm_num)
  have hb2 := adaptive_ema_spike_variance_bias_law.2.2.2.1 1 1 (by norm_num) (by norm_num)
  have hc_mix := adaptive_ema_spike_variance_bias_law.2.2.2.2.1 (1 / 2) (3 / 4) (1 / 2) 1 1
    (by norm_num) (by norm_num) (by norm_num)
  have hc_mix0 := adaptive_ema_spike_variance_bias_law.2.2.2.2.1 (1 / 2) (3 / 4) 0 1 1
    (by norm_num) (by norm_num) (by norm_num)
  have hv34 : emaVar (3 / 4) = 1 / 7 := by unfold emaVar; norm_num
  have hv12 : emaVar (1 / 2) = 1 / 3 := by unfold emaVar; norm_num
  have hps_fix : emaPostSteadyMSE (3 / 4) (3 / 4) 0 1 = 1 / 7 := by
    rw [ha1.2.2.2.2 1, hv34]; norm_num
  have hps_lo : emaPostSteadyMSE (3 / 4) (1 / 2) 0 1 = 2 / 7 := by
    have hdiff := (ha2.2.2 1 (by norm_num)).2.2.2.1
    rw [hps_fix] at hdiff
    linarith
  have hthr1 : emaOneStepShiftThreshold (1 / 2) (3 / 4) = 3 / 5 := by
    unfold emaOneStepShiftThreshold; norm_num
  have hthr2 : emaPostSteadyShiftThreshold (1 / 2) (3 / 4) = 16 / 35 := by
    unfold emaPostSteadyShiftThreshold; norm_num
  have hbelow : emaOneStepMSE (3 / 4) (1 / 2) 1 < emaOneStepMSE (1 / 2) (1 / 2) 1 := by
    have h := hb_below.2.1; norm_num at h; linarith
  have habove : emaOneStepMSE (1 / 2) 1 1 < emaOneStepMSE (3 / 4) 1 1 :=
    hb_above.2.2.1.mpr (by rw [hthr1]; norm_num)
  have hopt_part : emaOneStepMSE (1 / 2) 1 1 = 1 / 2 ∧
      ∀ lam : ℝ, emaOneStepMSE (1 / 2) 1 1 ≤ emaOneStepMSE lam 1 1 ∧
        (emaOneStepMSE (1 / 2) 1 1 = emaOneStepMSE lam 1 1 ↔ lam = 1 / 2) := by
    refine ⟨by unfold emaOneStepMSE; norm_num, fun lam => ?_⟩
    have h := hb2.2.2 lam
    norm_num at h
    exact ⟨h.2.1, h.2.2⟩
  have hmix_lose : emaMixtureMSE (3 / 4) (1 / 2) 1 1 < emaMixtureMSE (1 / 2) (1 / 2) 1 1 := by
    rw [hc_mix.1 (3 / 4), hc_mix.1 (1 / 2)]
    convert hbelow using 2 <;> norm_num
  have hmix0_loss := hc_mix0.2.2.2.2 rfl (by norm_num)
  refine ⟨hv34, hv12, ha2.2.1, hps_fix, hps_lo, hthr1, hthr2, hbelow, habove, hopt_part,
    hmix_lose, hmix0_loss.1, hmix0_loss.2, ?_⟩
  dsimp only
  set μ₀ : Fin 2 → ℝ := ![0, 0]
  set μ₁ : Fin 2 → ℝ := ![1, 0]
  set ε : Fin 2 → ℝ := ![0, 1]
  set η : Fin 2 → ℝ := ![0, 1 / Real.sqrt 7]
  have hc_vec := adaptive_ema_spike_variance_bias_law.2.2.2.2.2 (1 / 2) (3 / 4) μ₀ μ₁ η ε
  have hderiv : HasDerivAt (fun t : ℝ => emaBondEnergy μ₁ (μ₀ + t • μ₁)) (-1) 0 := by
    have hd := hc_vec.2.1 μ₁ μ₀ μ₁
    have hdot : dotProduct (μ₀ - μ₁) μ₁ = -1 := by
      simp [μ₀, μ₁, dotProduct, Fin.sum_univ_two]
    rwa [hdot] at hd
  have hstep : emaRaw (1 / 2) μ₀ (fun _ => μ₁) 1 = μ₀ - (1 - 1 / 2 : ℝ) • (μ₀ - μ₁) :=
    hc_vec.2.2.1 μ₀ μ₁
  have h2s : emaBondEnergy μ₁ (emaRaw (1 / 2) μ₀ (fun _ => μ₁ + ε) 1)
      + emaBondEnergy μ₁ (emaRaw (1 / 2) μ₀ (fun _ => μ₁ - ε) 1) = 1 / 2 := by
    rw [hc_vec.2.2.2.1]
    unfold emaOneStepMSE
    simp [μ₀, μ₁, ε, dotProduct, Fin.sum_univ_two]
    norm_num
  have hη_sq : dotProduct η η = emaVar (3 / 4) * dotProduct ε ε := by
    rw [hv34]
    simp only [η, ε, dotProduct, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
    ring_nf
    rw [inv_pow, Real.sq_sqrt (by norm_num)]
    norm_num
  have h4s : (1 / 2 : ℝ) *
      (emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ + η) (fun _ => μ₁ + ε) 1) +
       emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ + η) (fun _ => μ₁ - ε) 1) +
       emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ - η) (fun _ => μ₁ + ε) 1) +
       emaBondEnergy μ₁ (emaRaw (1 / 2) (μ₀ - η) (fun _ => μ₁ - ε) 1)) = 15 / 28 := by
    rw [hc_vec.2.2.2.2 hη_sq]
    unfold emaPostSteadyMSE
    rw [hv34]
    simp [μ₀, μ₁, ε, dotProduct, Fin.sum_univ_two]
    norm_num
  exact ⟨hderiv, hstep, h2s, h4s⟩

/-- Non-vacuity witness for **Theorem 2** (`affine_anchor_radius_and_random_projector_floor`):
In `ℝ⁴` with standard orthonormal basis `e_i`, antonym pair `a = ![2, 0, 0, 0]`, `b = ![0, 0, 0, 0]`
(`m = ![1, 0, 0, 0]`, `d = ![1, 0, 0, 0]`, `‖a - b‖² = 4`), and rank-1 projector `P0 = e_0 e_0ᵀ`:
- At own midpoint `m`: exact swap `‖T a - b‖² = 0`, gain `4`, and exact `MotherPrimitive` shift `-2`;
- At break-even anchor `m_eq = ![2, 0, 0, 0]` (`‖P0(m - m_eq)‖² = 1 = ‖P0 d‖²`): exact equality
  `‖T a - b‖² = 4 = ‖a - b‖²` (exercising Part b1 equality iff);
- At off-radius anchor `m_bad = ![3, 0, 0, 0]` (`‖P0(m - m_bad)‖² = 4 > 1 = ‖P0 d‖²`):
  strict degradation `‖a - b‖² < ‖T a - b‖² = 16` and exact `MotherPrimitive` shift `+6`;
- Directly exercises Part (c1) on BOTH the exported rank-1 `IsIsotropicProjFamily 1 P1` (gain `1`,
  `MotherPrimitive` shift `-1/2`) and the exported rank-2 `IsIsotropicProjFamily 2 P_r` across
  `Fin (Nat.choose 4 2)` (gain `2`, `MotherPrimitive` shift `-1`), alongside the `powersetCard 2`
  average gain `2`. -/
example :
    let e : Fin 4 → Fin 4 → ℝ := fun i => Pi.single i 1
    let P1 : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
    let P0 := P1 0
    let a : Fin 4 → ℝ := ![2, 0, 0, 0]
    let b : Fin 4 → ℝ := ![0, 0, 0, 0]
    let m := pairMidpoint a b
    let m_eq : Fin 4 → ℝ := ![2, 0, 0, 0]
    let m_bad : Fin 4 → ℝ := ![3, 0, 0, 0]
    dotProduct (affineReflect m P0 a - b) (affineReflect m P0 a - b) = 0 ∧
    affineReflectGain m P0 a b = 4 ∧
    (motherEnergy (Spine.Kr procrustesBondCoupling)
        (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P0))
        ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
      - motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
          ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]) = -2 ∧
    dotProduct (affineReflect m_eq P0 a - b) (affineReflect m_eq P0 a - b) = dotProduct (a - b) (a - b) ∧
    dotProduct (a - b) (a - b) < dotProduct (affineReflect m_bad P0 a - b) (affineReflect m_bad P0 a - b) ∧
    dotProduct (affineReflect m_bad P0 a - b) (affineReflect m_bad P0 a - b) = 16 ∧
    (motherEnergy (Spine.Kr procrustesBondCoupling)
        (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P0))
        ![embedRectToComplex (colVec (b - m_bad)), embedRectToComplex (colVec (a - m_bad))]
      - motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
          ![embedRectToComplex (colVec (b - m_bad)), embedRectToComplex (colVec (a - m_bad))]) = 6 ∧
    IsIsotropicProjFamily (1 : ℝ) P1 ∧
    (1 / (4 : ℝ)) * ∑ i : Fin 4, affineReflectGain m (P1 i) a b = 1 ∧
    (1 / (4 : ℝ)) * ∑ i : Fin 4,
      (motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P1 i))
          ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
        - motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
            ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]) = -(1 / 2 : ℝ) ∧
    (∃ P_r : Fin (Nat.choose 4 2) → Matrix (Fin 4) (Fin 4) ℝ,
      IsIsotropicProjFamily (2 : ℝ) P_r ∧
      (1 / (Nat.choose 4 2 : ℝ)) * ∑ j : Fin (Nat.choose 4 2), affineReflectGain m (P_r j) a b = 2 ∧
      (1 / (Nat.choose 4 2 : ℝ)) * ∑ j : Fin (Nat.choose 4 2),
        (motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P_r j))
            ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
          - motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
              ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]) = -1) ∧
    (1 / (Nat.choose 4 2 : ℝ)) *
      ∑ S ∈ Finset.powersetCard 2 (Finset.univ : Finset (Fin 4)),
        affineReflectGain m (subsetFrameProjector e S) a b = 2 := by
  dsimp only
  set e : Fin 4 → Fin 4 → ℝ := fun i => Pi.single i 1
  set P1 : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
  set P0 := P1 0
  set a : Fin 4 → ℝ := ![2, 0, 0, 0]
  set b : Fin 4 → ℝ := ![0, 0, 0, 0]
  set m := pairMidpoint a b
  set m_eq : Fin 4 → ℝ := ![2, 0, 0, 0]
  set m_bad : Fin 4 → ℝ := ![3, 0, 0, 0]
  have he : ∀ i j : Fin 4, dotProduct (e i) (e j) = if i = j then 1 else 0 := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [e, dotProduct, Fin.sum_univ_four]
  have hc2 := affine_anchor_radius_and_random_projector_floor.2.2.2.2 2 e a b
    (by omega) (by omega) he
  have hP0 : IsOrthProjector P0 := hc2.2.1 0
  have ha_own := affine_anchor_radius_and_random_projector_floor.1 P0 a b m hP0
  have ha_bad := affine_anchor_radius_and_random_projector_floor.1 P0 a b m_bad hP0
  have hb_eq := affine_anchor_radius_and_random_projector_floor.2.1 P0 a b m_eq hP0
  have hb_bad := affine_anchor_radius_and_random_projector_floor.2.1 P0 a b m_bad hP0
  have hd_eq : pairHalfDiff a b = ![1, 0, 0, 0] := by
    ext i; fin_cases i <;> simp [pairHalfDiff, a, b]
  have hm_eq_vec : m = ![1, 0, 0, 0] := by
    ext i; fin_cases i <;> simp [m, pairMidpoint, a, b]
  have hdd : dotProduct (pairHalfDiff a b) (pairHalfDiff a b) = 1 := by
    rw [hd_eq]; simp [dotProduct, Fin.sum_univ_four]
  have hP0d : P0 *ᵥ pairHalfDiff a b = pairHalfDiff a b := by
    rw [hd_eq]; ext i; fin_cases i <;>
      simp [P0, P1, e, Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Fin.sum_univ_four]
  have hP0d_sq : dotProduct (P0 *ᵥ pairHalfDiff a b) (P0 *ᵥ pairHalfDiff a b) = 1 := by
    rw [hP0d, hdd]
  have hzero : dotProduct (affineReflect m P0 a - b) (affineReflect m P0 a - b) = 0 :=
    ha_own.2.2.2.1.mpr ⟨hP0d, by simp [m]⟩
  have hab_sq : dotProduct (a - b) (a - b) = 4 := by
    simp [a, b, dotProduct, Fin.sum_univ_four]; norm_num
  have hgain0 : affineReflectGain m P0 a b = 4 := by
    unfold affineReflectGain; rw [hab_sq, hzero]; norm_num
  have hmother_own :
      motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P0))
          ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
        - motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
            ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))] = -2 := by
    have h := ha_own.2.2.2.2
    simp only [m, sub_self, Matrix.mulVec_zero, dotProduct_zero, mul_zero, zero_sub] at h
    rw [h, hP0d_sq]; norm_num
  have hP0_eq : dotProduct (P0 *ᵥ (m - m_eq)) (P0 *ᵥ (m - m_eq)) = 1 := by
    have hsub : m - m_eq = ![-1, 0, 0, 0] := by
      rw [hm_eq_vec]; ext i; fin_cases i <;> (simp [m_eq]; try norm_num)
    rw [hsub]
    have hmv : P0 *ᵥ ![-1, 0, 0, 0] = ![-1, 0, 0, 0] := by
      ext i; fin_cases i <;>
        simp [P0, P1, e, Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Fin.sum_univ_four]
    rw [hmv]; simp [dotProduct, Fin.sum_univ_four]
  have heq_anchor :
      dotProduct (affineReflect m_eq P0 a - b) (affineReflect m_eq P0 a - b)
        = dotProduct (a - b) (a - b) :=
    hb_eq.2.2.2.2.mpr (by rw [hP0_eq, hP0d_sq])
  have hP0_bad : dotProduct (P0 *ᵥ (m - m_bad)) (P0 *ᵥ (m - m_bad)) = 4 := by
    have hsub : m - m_bad = ![-2, 0, 0, 0] := by
      rw [hm_eq_vec]; ext i; fin_cases i <;> (simp [m_bad]; try norm_num)
    rw [hsub]
    have hmv : P0 *ᵥ ![-2, 0, 0, 0] = ![-2, 0, 0, 0] := by
      ext i; fin_cases i <;>
        simp [P0, P1, e, Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Fin.sum_univ_four]
    rw [hmv]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hbad_lt : dotProduct (a - b) (a - b)
      < dotProduct (affineReflect m_bad P0 a - b) (affineReflect m_bad P0 a - b) :=
    hb_bad.2.2.2.1.mpr (by rw [hP0_bad, hP0d_sq]; norm_num)
  have hbad_val : dotProduct (affineReflect m_bad P0 a - b) (affineReflect m_bad P0 a - b) = 16 := by
    have h := ha_bad.2.2.1
    rw [hab_sq, hP0_bad, hP0d_sq] at h
    linarith
  have hmother_bad :
      motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P0))
          ![embedRectToComplex (colVec (b - m_bad)), embedRectToComplex (colVec (a - m_bad))]
        - motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
            ![embedRectToComplex (colVec (b - m_bad)), embedRectToComplex (colVec (a - m_bad))] = 6 := by
    rw [ha_bad.2.2.2.2, hP0_bad, hP0d_sq]; norm_num
  have hiso1 : IsIsotropicProjFamily (1 : ℝ) P1 := hc2.2.2.2.2.2.2.1
  have hc1_1 := affine_anchor_radius_and_random_projector_floor.2.2.2.1 (1 : ℝ) P1 a b
    (by omega) (by omega) hiso1
  have hfloor1 : (1 / (4 : ℝ)) * ∑ i : Fin 4, affineReflectGain m (P1 i) a b = 1 := by
    have h := hc1_1.2.1
    rw [hdd] at h
    norm_num at h
    simpa [m] using h
  have hmother_floor1 :
      (1 / (4 : ℝ)) * ∑ i : Fin 4,
        (motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P1 i))
            ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
          - motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
              ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))])
        = -(1 / 2 : ℝ) := by
    have h := hc1_1.2.2
    rw [hdd] at h
    norm_num at h
    simpa [m] using h
  rcases hc2.2.2.2.2.2.2.2.2.1 with ⟨P_r, hPr_iso, _⟩
  have hc1_2 := affine_anchor_radius_and_random_projector_floor.2.2.2.1 (2 : ℝ) P_r a b
    (by decide : 0 < Nat.choose 4 2) (by omega) hPr_iso
  have hPr_witness :
      ∃ P_r : Fin (Nat.choose 4 2) → Matrix (Fin 4) (Fin 4) ℝ,
        IsIsotropicProjFamily (2 : ℝ) P_r ∧
        (1 / (Nat.choose 4 2 : ℝ)) * ∑ j : Fin (Nat.choose 4 2), affineReflectGain m (P_r j) a b = 2 ∧
        (1 / (Nat.choose 4 2 : ℝ)) * ∑ j : Fin (Nat.choose 4 2),
          (motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) ((1 : Matrix (Fin 4) (Fin 4) ℝ) - (2 : ℝ) • P_r j))
              ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]
            - motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
                ![embedRectToComplex (colVec (b - m)), embedRectToComplex (colVec (a - m))]) = -1 := by
    refine ⟨P_r, hPr_iso, ?_, ?_⟩
    · have h := hc1_2.2.1; rw [hdd] at h; norm_num at h; simpa [m] using h
    · have h := hc1_2.2.2; rw [hdd] at h; norm_num at h; simpa [m] using h
  have hfloor2 : (1 / (Nat.choose 4 2 : ℝ)) *
      ∑ S ∈ Finset.powersetCard 2 (Finset.univ : Finset (Fin 4)),
        affineReflectGain m (subsetFrameProjector e S) a b = 2 := by
    have h := hc2.2.2.2.2.2.2.2.2.2.1
    rw [hdd] at h
    norm_num at h
    simpa [m, one_div] using h
  exact ⟨hzero, hgain0, hmother_own, heq_anchor, hbad_lt, hbad_val, hmother_bad,
    hiso1, hfloor1, hmother_floor1, hPr_witness, hfloor2⟩

/-- Non-vacuity witness for **Theorem 3** (`base_sector_procrustes_dominance_and_variance_reduction`):
Explicitly exercises Parts (a2), (b), and (c) on the `K = 2, D = 2` opposite-sense `SO(2)` rotation
witness with global operator `R_glob = 1`: strict trace dominance `0 < 2` via Part (a2), strict
`MotherPrimitive.motherEnergy` dominance `-2 < 0` via Part (a2)'s `motherEnergy` iff, and exact
Frobenius variance decomposition `∑ p_k ‖M k - M_glob‖_F² = (∑ p_k ‖M k‖_F²) - ‖M_glob‖_F² = 2 > 0`
via Part (b). -/
example :
    let p : Fin 2 → ℝ := ![1 / 2, 1 / 2]
    let M : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := ![quarterTurn2D, -quarterTurn2D]
    let M_glob := weightedCentroid p M
    Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * M_glob) = 0 ∧
    ∑ k : Fin 2, p k * Matrix.trace ((M k)ᵀ * M k) = 2 ∧
    Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * M_glob)
      < ∑ k : Fin 2, p k * Matrix.trace ((M k)ᵀ * M k) ∧
    (∑ k : Fin 2, p k *
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) (M k))
          ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)]) = -2 ∧
    motherEnergy (Spine.Kr procrustesBondCoupling)
        (procrustesConn (N := 2) (1 : Matrix (Fin 2) (Fin 2) ℝ))
        ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)] = 0 ∧
    (∑ k : Fin 2, p k *
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) (M k))
          ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)])
      < motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 2) (1 : Matrix (Fin 2) (Fin 2) ℝ))
          ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)] ∧
    ∑ k : Fin 2, p k * frobSq (M k - M_glob) = (∑ k : Fin 2, p k * frobSq (M k)) - frobSq M_glob ∧
    ∑ k : Fin 2, p k * frobSq (M k - M_glob) = 2 ∧
    0 < ∑ k : Fin 2, p k * frobSq (M k - M_glob) := by
  dsimp only
  set p : Fin 2 → ℝ := ![1 / 2, 1 / 2]
  set M : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := ![quarterTurn2D, -quarterTurn2D]
  set M_glob := weightedCentroid p M
  rcases base_sector_procrustes_dominance_and_variance_reduction.2.2.2 with
    ⟨hp_pos, hp_sum, hM_orth, hM_opt, _, hglob_tr, hsec_tr, hvar, hglob_m, hsec_m⟩
  have h1_orth : IsOrthogonal (1 : Matrix (Fin 2) (Fin 2) ℝ) := ⟨by simp, by simp⟩
  have ha2 := base_sector_procrustes_dominance_and_variance_reduction.2.1 p M M 1
    hp_pos hp_sum (fun k => ⟨(hM_orth k).1, hM_opt k⟩) h1_orth
  have hb := base_sector_procrustes_dominance_and_variance_reduction.2.2.1 p M hp_pos hp_sum
  have htr_glob : Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * M_glob) = 0 := hglob_tr 1
  have htr0_glob : Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * M 0) = 0 := by
    simp [M, quarterTurn2D, Matrix.trace, Matrix.diag_apply, Fin.sum_univ_two]
  have htr0_sec : Matrix.trace ((M 0)ᵀ * M 0) = 2 := by
    rw [(hM_orth 0).1.1, Matrix.trace_one, Fintype.card_fin]; norm_num
  have htr_lt : Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * M_glob)
      < ∑ k : Fin 2, p k * Matrix.trace ((M k)ᵀ * M k) :=
    ha2.2.2.2.1.mpr ⟨0, by rw [htr0_glob, htr0_sec]; norm_num⟩
  have hm_lt :
      (∑ k : Fin 2, p k *
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 2) (M k))
            ![embedRectToComplex (M k), embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)])
        < motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 2) (1 : Matrix (Fin 2) (Fin 2) ℝ))
            ![embedRectToComplex M_glob, embedRectToComplex (1 : Matrix (Fin 2) (Fin 2) ℝ)] := by
    refine ha2.2.2.2.2.2.1.mpr ⟨0, ?_⟩
    rw [motherEnergy_mat_eq_neg_trace, motherEnergy_mat_eq_neg_trace, htr0_sec, htr0_glob]
    norm_num
  have hvar_pos : 0 < ∑ k : Fin 2, p k * frobSq (M k - M_glob) := by
    refine hb.2.2.2.mpr ⟨0, 1, ?_⟩
    intro heq
    have h01 := congrArg (fun A : Matrix (Fin 2) (Fin 2) ℝ => A 0 1) heq
    simp [M, quarterTurn2D] at h01
    norm_num at h01
  exact ⟨htr_glob, hsec_tr, htr_lt, hsec_m, hglob_m 1, hm_lt, hb.1, hvar, hvar_pos⟩

/-- Non-vacuity witness for **Theorem 4** (`competing_basin_shifted_goldilocks_escape`):
Concrete unit quaternions `q_pos = ⟨1, 0, 0, 0⟩`, `q_err = ⟨3/5, 4/5, 0, 0⟩` (`c = 3/5`, `s = 4/5`,
`c² = 9/25`, `1/c² = 25/9`), orthogonal transverse vector `w_perp = ![0, 0, 1, 0]`, and rival weight
`w_err = 2 > 1`:
- At `α_ctrl = 0` (positive-only): exact rival energy `-59/50 < -43/50` (target energy), exact
  midpoint barrier slope `2/5 > 0`, AND an error-side critical point `θ* ∈ (0, arccos(3/5) / 2)`
  with `f0' θ* = 0`, `0 < curv`, and unique strict global spherical minimality up to sign `±γ(θ*)`
  on ALL of `S³`;
- Inside shifted Goldilocks window `(59/25, 43/9)` at `α_ctrl = 3 = w_err + 1`:
  exact energies `E(z_pos) = -8/25 < 0` and `E(z_err) = 8/25 > 0`, exact transverse curvatures
  `-16/25` at `z_err` and `+16/25` at `z_pos` along `w_perp`, AND unique constrained spherical
  gradient `-t = BridgeLohe.loheRHS q_err (quatCompetingGrad 2 3 q_pos q_err q_err)` on `S³ ⊂ ℍ`. -/
example :
    let q_pos : ℍ := ⟨1, 0, 0, 0⟩
    let q_err : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
    let z_pos := quatCoords q_pos
    let z_err := quatCoords q_err
    let w_perp : Fin 4 → ℝ := ![0, 0, 1, 0]
    let f0' : ℝ → ℝ := fun θ =>
      -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ)
          * (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ)
        + (2 : ℝ) * Real.cos θ * Real.sin θ
    competingBasinEnergy 2 0 z_pos z_err z_err = -(59 / 50 : ℝ) ∧
    competingBasinEnergy 2 0 z_pos z_err z_pos = -(43 / 50 : ℝ) ∧
    competingBasinEnergy 2 0 z_pos z_err z_err < competingBasinEnergy 2 0 z_pos z_err z_pos ∧
    f0' (Real.arccos (3 / 5) / 2) = 2 / 5 ∧
    (∃ θ_star : ℝ,
      0 < θ_star ∧ θ_star < Real.arccos (3 / 5) / 2 ∧
      dotProduct (geodesicArc z_pos z_err θ_star) z_pos
        < dotProduct (geodesicArc z_pos z_err θ_star) z_err ∧
      f0' θ_star = 0 ∧
      0 < Real.cos (2 * θ_star - 2 * Real.arccos (3 / 5)) + (2 : ℝ) * Real.cos (2 * θ_star) ∧
      ∀ z : Fin 4 → ℝ, dotProduct z z = 1 →
        z ≠ geodesicArc z_pos z_err θ_star → z ≠ -geodesicArc z_pos z_err θ_star →
        competingBasinEnergy 2 0 z_pos z_err (geodesicArc z_pos z_err θ_star)
          < competingBasinEnergy 2 0 z_pos z_err z) ∧
    competingBasinEnergy 2 3 z_pos z_err z_pos = -(8 / 25 : ℝ) ∧
    competingBasinEnergy 2 3 z_pos z_err z_err = 8 / 25 ∧
    HasDerivAt (fun θ : ℝ => -((3 - 2 - (3 / 5 : ℝ) ^ 2) : ℝ) * Real.cos θ * Real.sin θ)
      (-(16 / 25 : ℝ)) 0 ∧
    HasDerivAt (fun θ : ℝ => (1 - (3 - 2 : ℝ) * (3 / 5 : ℝ) ^ 2) * Real.cos θ * Real.sin θ)
      (16 / 25 : ℝ) 0 ∧
    (∀ θ : ℝ, Real.sin θ ≠ 0 →
      competingBasinEnergy 2 3 z_pos z_err (transverseArc z_err w_perp θ)
        < competingBasinEnergy 2 3 z_pos z_err (transverseArc z_err w_perp 0) ∧
      competingBasinEnergy 2 3 z_pos z_err (transverseArc z_pos w_perp 0)
        < competingBasinEnergy 2 3 z_pos z_err (transverseArc z_pos w_perp θ)) ∧
    (∃! t : ℍ, IsConstrainedGradientFor (quatCompetingEnergy 2 3 q_pos q_err) q_err t) ∧
    (∀ t : ℍ, IsConstrainedGradientFor (quatCompetingEnergy 2 3 q_pos q_err) q_err t →
      -t = loheRHS q_err (quatCompetingGrad 2 3 q_pos q_err q_err)) := by
  dsimp only
  set q_pos : ℍ := ⟨1, 0, 0, 0⟩
  set q_err : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
  set z_pos := quatCoords q_pos
  set z_err := quatCoords q_err
  set w_perp : Fin 4 → ℝ := ![0, 0, 1, 0]
  have hdot_in : ∀ a b : ℍ, inner ℝ a b = dotProduct (quatCoords a) (quatCoords b) := by
    intro a b
    have hiso := Quaternion.linearIsometryEquivTuple.inner_map_map a b
    rw [← hiso, PiLp.inner_apply]
    unfold dotProduct quatCoords
    exact Finset.sum_congr rfl fun k _ => by simp [RCLike.inner_apply, mul_comm]
  have hqp : inner ℝ q_pos q_pos = 1 := by rw [Quaternion.inner_def]; simp [q_pos]
  have hqe : inner ℝ q_err q_err = 1 := by rw [Quaternion.inner_def]; simp [q_err]; norm_num
  have hqpe : inner ℝ q_pos q_err = 3 / 5 := by rw [Quaternion.inner_def]; simp [q_pos, q_err]
  have hzp : dotProduct z_pos z_pos = 1 := by rw [← hdot_in, hqp]
  have hze : dotProduct z_err z_err = 1 := by rw [← hdot_in, hqe]
  have hc : dotProduct z_pos z_err = 3 / 5 := by rw [← hdot_in, hqpe]
  have hs : Real.sqrt (1 - (3 / 5 : ℝ) ^ 2) = 4 / 5 := by
    rw [show (1 - (3 / 5 : ℝ) ^ 2 : ℝ) = (4 / 5 : ℝ) ^ 2 by norm_num,
      Real.sqrt_sq (by norm_num)]
  have hw_u : dotProduct w_perp w_perp = 1 := by
    simp [w_perp, dotProduct, Fin.sum_univ_four]
  have hw_p : dotProduct z_pos w_perp = 0 := by
    simp [z_pos, q_pos, w_perp, quatCoords, dotProduct, Fin.sum_univ_four]
  have hw_e : dotProduct z_err w_perp = 0 := by
    simp [z_err, q_err, w_perp, quatCoords, dotProduct, Fin.sum_univ_four]
  have ha := competing_basin_shifted_goldilocks_escape.1 2 z_pos z_err hzp hze
    (by rw [hc]; norm_num) (by rw [hc]; norm_num)
  have htrap := ha.2.2.2 (by norm_num)
  have hE0_err : competingBasinEnergy 2 0 z_pos z_err z_err = -(59 / 50 : ℝ) := by
    have h := (ha.2.2.1 (by norm_num)).1
    rw [hc] at h
    linarith
  have hE0_pos : competingBasinEnergy 2 0 z_pos z_err z_pos = -(43 / 50 : ℝ) := by
    unfold competingBasinEnergy
    rw [hzp, dotProduct_comm z_err z_pos, hc]
    norm_num
  have hmid_slope :
      (-((3 / 5 : ℝ) * Real.cos (Real.arccos (3 / 5) / 2)
            + (4 / 5 : ℝ) * Real.sin (Real.arccos (3 / 5) / 2))
          * (-(3 / 5 : ℝ) * Real.sin (Real.arccos (3 / 5) / 2)
            + (4 / 5 : ℝ) * Real.cos (Real.arccos (3 / 5) / 2))
        + (2 : ℝ) * Real.cos (Real.arccos (3 / 5) / 2) * Real.sin (Real.arccos (3 / 5) / 2))
        = 2 / 5 := by
    have h := htrap.2.1
    rw [hc, hs] at h
    linarith
  rcases htrap.2.2.2 with ⟨θ_star, hθ0, hθlt, hcl, hf0z, ⟨_, hcurv_pos⟩, _, hglob, _⟩
  have hθ_ex : ∃ θ_star : ℝ,
      0 < θ_star ∧ θ_star < Real.arccos (3 / 5) / 2 ∧
      dotProduct (geodesicArc z_pos z_err θ_star) z_pos
        < dotProduct (geodesicArc z_pos z_err θ_star) z_err ∧
      (-((3 / 5 : ℝ) * Real.cos θ_star + (4 / 5 : ℝ) * Real.sin θ_star)
          * (-(3 / 5 : ℝ) * Real.sin θ_star + (4 / 5 : ℝ) * Real.cos θ_star)
        + (2 : ℝ) * Real.cos θ_star * Real.sin θ_star) = 0 ∧
      0 < Real.cos (2 * θ_star - 2 * Real.arccos (3 / 5)) + (2 : ℝ) * Real.cos (2 * θ_star) ∧
      ∀ z : Fin 4 → ℝ, dotProduct z z = 1 →
        z ≠ geodesicArc z_pos z_err θ_star → z ≠ -geodesicArc z_pos z_err θ_star →
        competingBasinEnergy 2 0 z_pos z_err (geodesicArc z_pos z_err θ_star)
          < competingBasinEnergy 2 0 z_pos z_err z := by
    refine ⟨θ_star, hθ0, by rwa [hc] at hθlt, hcl, ?_, ?_, fun z hz hne1 hne2 => ?_⟩
    · rwa [hc, hs] at hf0z
    · rwa [hc] at hcurv_pos
    · exact (hglob z hz).2.2.mpr ⟨hne1, hne2⟩
  have hb := competing_basin_shifted_goldilocks_escape.2.1 2 3 z_pos z_err hzp hze
    (by rw [hc]; norm_num) (by rw [hc]; norm_num)
  have hE3_pos : competingBasinEnergy 2 3 z_pos z_err z_pos = -(8 / 25 : ℝ) := by
    unfold competingBasinEnergy
    rw [hzp, dotProduct_comm z_err z_pos, hc]
    norm_num
  have hE3_err : competingBasinEnergy 2 3 z_pos z_err z_err = 8 / 25 := by
    unfold competingBasinEnergy
    rw [hze, hc]
    norm_num
  have htr := hb.2.2.2.2.2.2.2.2.2.1 w_perp hw_u hw_p hw_e
  have hd_err : HasDerivAt (fun θ : ℝ => -((3 - 2 - (3 / 5 : ℝ) ^ 2) : ℝ) * Real.cos θ * Real.sin θ)
      (-(16 / 25 : ℝ)) 0 := by
    have h := htr.2.2.1
    rw [hc] at h
    convert h using 1
    norm_num
  have hd_pos : HasDerivAt (fun θ : ℝ => (1 - (3 - 2 : ℝ) * (3 / 5 : ℝ) ^ 2) * Real.cos θ * Real.sin θ)
      (16 / 25 : ℝ) 0 := by
    have h := htr.2.2.2.2.2.2.2.1
    rw [hc] at h
    convert h using 1
    norm_num
  have htrans_strict : ∀ θ : ℝ, Real.sin θ ≠ 0 →
      competingBasinEnergy 2 3 z_pos z_err (transverseArc z_err w_perp θ)
        < competingBasinEnergy 2 3 z_pos z_err (transverseArc z_err w_perp 0) ∧
      competingBasinEnergy 2 3 z_pos z_err (transverseArc z_pos w_perp 0)
        < competingBasinEnergy 2 3 z_pos z_err (transverseArc z_pos w_perp θ) := by
    intro θ hsin
    have herr_all := htr.2.2.2.2.1.mpr (by rw [hc]; norm_num)
    have hpos_all := htr.2.2.2.2.2.2.2.2.2.mpr (by rw [hc]; norm_num)
    exact ⟨herr_all θ hsin, hpos_all θ hsin⟩
  have hc2 := competing_basin_shifted_goldilocks_escape.2.2.2 2 3 q_pos q_err q_err hqe
  exact ⟨hE0_err, hE0_pos, htrap.1, hmid_slope, hθ_ex, hE3_pos, hE3_err, hd_err, hd_pos,
    htrans_strict, hc2.2.2.1, hc2.2.2.2.1⟩

/-- Non-vacuity witness for **Theorem 5** (`blackbox_trace_manifold_transfer_predictions`):
- **(a) (H1):** `2 × 2` teachers `Z_A = I_2` vs `Z_B = ![![1, 0], ![0, 0]]` have exact
  `frobNorm (G_A - G_B) = 1`, `frobNorm Z_A = √2`, `frobNorm Z_B = 1`, giving universal `O(2)`
  Procrustes floor `1 / (√2 + 1) ≤ frobNorm (Z_A * Q - Z_B)` for EVERY `Q ∈ O(2)`;
- **(b) (H2/H5):** `SO(3)` rotations `A = gaugeRot01 3, B = gaugeRot12 3` force Abelian floors
  `√6 / 2 ≤ max ‖AB - UV‖_F ‖BA - VU‖_F` and `3 ≤ ‖AB - UV‖_F² + ‖BA - VU‖_F²`, AND admit unique
  orthogonal Procrustes recovery over `O(3)` (`tr(Rᵀ A) = 3 ↔ R = A` and `tr(Rᵀ (A * B)) = 3 ↔ R = A * B`);
- **(c1) & (c2) (`D = 4`, H6 + `SpineSU2.su2Flow` + `BridgeLohe.loheRHS`):** On `S = I_4 = 0 + 1 • I_4`
  with `M = 2` prompts `x 0 = ![1, 0, 0, 0]`, `x 1 = ![0, 2, 0, 0]`:
  exact `logDetGain S (x 0) = log 2`, `logDetGain S (x 1) = log 5`, strict D-optimal dominance
  `(log 2 + log 5) / 2 < log 5`, exact submodular contraction `logDetGain S₀' (x 0) = log (3/2) < log 2`,
  AND feeding the greedy winner's post-query precision `P' = smUpdate S⁻¹ (x 1)` into Part (c2)
  at non-orthogonal `q_u 0 = ⟨3/5, 4/5, 0, 0⟩` yields `P'.PosDef`, `P' = (S + x_1 x_1ᵀ)⁻¹`,
  explicit existence of the constrained spherical gradient `t`, strictly nonzero `loheRHS` Burg
  term, and the exact `SpineSU2.su2Flow` + `BridgeLohe.loheRHS` identity on `S³ ⊂ ℍ`! -/
example :
    let Z_A : Matrix (Fin 2) (Fin 2) ℝ := 1
    let Z_B : Matrix (Fin 2) (Fin 2) ℝ := ![![1, 0], ![0, 0]]
    let S : Matrix (Fin 4) (Fin 4) ℝ := 1
    let x : Fin 2 → Fin 4 → ℝ := ![![1, 0, 0, 0], ![0, 2, 0, 0]]
    let P' := smUpdate S⁻¹ (x 1)
    let q_u : Fin 2 → ℍ := ![⟨3 / 5, 4 / 5, 0, 0⟩, ⟨0, 1, 0, 0⟩]
    (frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) = 1 ∧
      frobNorm Z_A = Real.sqrt 2 ∧
      frobNorm Z_B = 1 ∧
      0 < 1 / (Real.sqrt 2 + 1) ∧
      ∀ Q : Matrix (Fin 2) (Fin 2) ℝ, IsOrthogonal Q →
        1 / (Real.sqrt 2 + 1) ≤ frobNorm (Z_A * Q - Z_B)) ∧
    ((∀ U V : Matrix (Fin 3) (Fin 3) ℝ, U * V = V * U →
      Real.sqrt 6 / 2 ≤ max (frobNorm (gaugeRot01 3 * gaugeRot12 3 - U * V))
                            (frobNorm (gaugeRot12 3 * gaugeRot01 3 - V * U)) ∧
      3 ≤ frobSq (gaugeRot01 3 * gaugeRot12 3 - U * V)
        + frobSq (gaugeRot12 3 * gaugeRot01 3 - V * U)) ∧
      (∀ R : Matrix (Fin 3) (Fin 3) ℝ, IsOrthogonal R →
        Matrix.trace (Rᵀ * gaugeRot01 3) ≤ 3 ∧
        (Matrix.trace (Rᵀ * gaugeRot01 3) = 3 ↔ R = gaugeRot01 3)) ∧
      (∀ R : Matrix (Fin 3) (Fin 3) ℝ, IsOrthogonal R →
        (Matrix.trace (Rᵀ * (gaugeRot01 3 * gaugeRot12 3)) = 3 ↔ R = gaugeRot01 3 * gaugeRot12 3))) ∧
    (logDetGain S (x 0) = Real.log 2 ∧
      logDetGain S (x 1) = Real.log 5 ∧
      (1 / (2 : ℝ)) * ∑ i : Fin 2, logDetGain S (x i) < logDetGain S (x 1) ∧
      logDetGain (S + Matrix.vecMulVec (x 0) (x 0)) (x 0) = Real.log (3 / 2) ∧
      logDetGain (S + Matrix.vecMulVec (x 0) (x 0)) (x 0) < logDetGain S (x 0)) ∧
    (P' = (S + Matrix.vecMulVec (x 1) (x 1))⁻¹ ∧ P'.PosDef ∧
      loheRHS (q_u 0)
        ((1 : ℝ) • quatMatApply ((0 + Matrix.vecMulVec (x 1) (x 1)) * P') (q_u 0)) ≠ 0 ∧
      ∃ hq : ∀ i : Fin 2, ‖q_u i‖ = 1,
        let f : ℍ → ℝ := fun u =>
          -(1 / 2 : ℝ) *
              frobInner (Matrix.of (Spine.Kr procrustesBondCoupling))
                (innerGram (Function.update q_u 0 u)) -
            ((1 * 1) / 2 : ℝ) * inner ℝ u (quatMatApply P' u)
        (∃ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q_u 0) t) ∧
        ∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q_u 0) t →
          Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
            SpineSU2.su2Flow procrustesBondCoupling (SpineSU2.ofQuat q_u hq (fun _ => 1)) 0 +
              Quaternion.toMatrixℂ ((2 : ℝ) •
                loheRHS (q_u 0)
                  ((1 : ℝ) • quatMatApply ((0 + Matrix.vecMulVec (x 1) (x 1)) * P') (q_u 0)))) := by
  dsimp only
  set Z_A : Matrix (Fin 2) (Fin 2) ℝ := 1
  set Z_B : Matrix (Fin 2) (Fin 2) ℝ := ![![1, 0], ![0, 0]]
  set S : Matrix (Fin 4) (Fin 4) ℝ := 1
  set x : Fin 2 → Fin 4 → ℝ := ![![1, 0, 0, 0], ![0, 2, 0, 0]]
  set P' := smUpdate S⁻¹ (x 1)
  set q_u : Fin 2 → ℍ := ![⟨3 / 5, 4 / 5, 0, 0⟩, ⟨0, 1, 0, 0⟩]
  have hne : Z_A * Z_Aᵀ ≠ Z_B * Z_Bᵀ := by
    intro h
    have h11 := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℝ => M 1 1) h
    simp [Z_A, Z_B, Matrix.mul_apply, Fin.sum_univ_two] at h11
  have hfn_diff : frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) = 1 := by
    unfold frobNorm frobSq
    simp [Z_A, Z_B, Matrix.mul_apply, Fin.sum_univ_two]
  have hfn_A : frobNorm Z_A = Real.sqrt 2 := by
    unfold frobNorm frobSq
    simp [Z_A, Fin.sum_univ_two]
    norm_num
  have hfn_B : frobNorm Z_B = 1 := by
    unfold frobNorm frobSq
    simp [Z_B, Fin.sum_univ_two]
  have ha := (blackbox_trace_manifold_transfer_predictions.1 Z_A Z_B).2 hne
  have ha_part :
      frobNorm (Z_A * Z_Aᵀ - Z_B * Z_Bᵀ) = 1 ∧
      frobNorm Z_A = Real.sqrt 2 ∧
      frobNorm Z_B = 1 ∧
      0 < 1 / (Real.sqrt 2 + 1) ∧
      ∀ Q : Matrix (Fin 2) (Fin 2) ℝ, IsOrthogonal Q →
        1 / (Real.sqrt 2 + 1) ≤ frobNorm (Z_A * Q - Z_B) := by
    have h1 := ha.1; have h2 := ha.2.1
    rw [hfn_diff, hfn_A, hfn_B] at h1 h2
    exact ⟨hfn_diff, hfn_A, hfn_B, h1, h2⟩
  have hb2 := blackbox_trace_manifold_transfer_predictions.2.2.1 3 (by omega)
  have hb_uniq := hb2.2.2.2.2.2.2.1
  have hb_abel := hb2.2.2.2.2.2.2.2.1
  have hb_A : ∀ R : Matrix (Fin 3) (Fin 3) ℝ, IsOrthogonal R →
      Matrix.trace (Rᵀ * gaugeRot01 3) ≤ 3 ∧
      (Matrix.trace (Rᵀ * gaugeRot01 3) = 3 ↔ R = gaugeRot01 3) := by
    intro R hR
    simpa using (hb_uniq (gaugeRot01 3) (by simp)).1 R hR
  have hb_AB : ∀ R : Matrix (Fin 3) (Fin 3) ℝ, IsOrthogonal R →
      (Matrix.trace (Rᵀ * (gaugeRot01 3 * gaugeRot12 3)) = 3 ↔ R = gaugeRot01 3 * gaugeRot12 3) := by
    intro R hR
    simpa using ((hb_uniq (gaugeRot01 3 * gaugeRot12 3) (by simp)).1 R hR).2
  have hS : S.PosDef := Matrix.PosDef.one
  have hc1 := blackbox_trace_manifold_transfer_predictions.2.2.2.1 (by omega : 0 < 2) S x hS
  rcases hc1.2.1 with ⟨i_star, hq_max, _, _, hlt_iff⟩
  have hq0 : dotProduct (x 0) (S⁻¹ *ᵥ x 0) = 1 := by
    simp [S, x, dotProduct, Fin.sum_univ_four]
  have hq1 : dotProduct (x 1) (S⁻¹ *ᵥ x 1) = 4 := by
    simp [S, x, dotProduct, Fin.sum_univ_four]; norm_num
  have hgain0 : logDetGain S (x 0) = Real.log 2 := by
    unfold logDetGain; rw [hq0]; norm_num
  have hgain1 : logDetGain S (x 1) = Real.log 5 := by
    unfold logDetGain; rw [hq1]; norm_num
  have histar_eq : i_star = 1 := by
    fin_cases i_star
    · have h : dotProduct (x 1) (S⁻¹ *ᵥ x 1) ≤ dotProduct (x 0) (S⁻¹ *ᵥ x 0) := hq_max 1
      rw [hq0, hq1] at h
      norm_num at h
    · rfl
  have havg_lt : (1 / (2 : ℝ)) * ∑ i : Fin 2, logDetGain S (x i) < logDetGain S (x 1) := by
    rw [← histar_eq]
    exact hlt_iff.mpr ⟨0, 1, by dsimp only; rw [hq0, hq1]; norm_num⟩
  have hsub_val : logDetGain (S + Matrix.vecMulVec (x 0) (x 0)) (x 0) = Real.log (3 / 2) := by
    unfold logDetGain
    have hinv0 := (shermanMorrison_rankOne_inv hS (x 0)).2.2.1
    have hloew0 := (shermanMorrison_loewner_contraction hS (x 0) (x 0)).1
    rw [hinv0, hloew0, hq0]
    norm_num
  have hsub_lt : logDetGain (S + Matrix.vecMulVec (x 0) (x 0)) (x 0) < logDetGain S (x 0) :=
    (hc1.2.2 0 0).2.mpr (by rw [hq0]; norm_num)
  have hc2 := blackbox_trace_manifold_transfer_predictions.2.2.2.2 S x hS 1
  have hq_unit : ∀ i : Fin 2, ‖q_u i‖ = 1 := by
    intro i
    fin_cases i
    · rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
      simp [q_u]; norm_num
    · rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
      simp [q_u]
  have hburg_vec :
      ((0 + Matrix.vecMulVec (x 1) (x 1)) * P') *ᵥ quatCoords (q_u 0) = ![0, 16 / 25, 0, 0] := by
    ext i
    fin_cases i <;>
      (simp [P', smUpdate, S, x, q_u, quatCoords, Matrix.mul_apply, Matrix.mulVec,
        dotProduct, Fin.sum_univ_four]; try norm_num)
  have hburg_quat :
      quatMatApply ((0 + Matrix.vecMulVec (x 1) (x 1)) * P') (q_u 0) = ⟨0, 16 / 25, 0, 0⟩ := by
    unfold quatMatApply
    rw [hburg_vec]
    apply Quaternion.linearIsometryEquivTuple.injective
    rw [LinearIsometryEquiv.apply_symm_apply]
    ext k
    fin_cases k <;> rfl
  have hburg_nz :
      loheRHS (q_u 0)
        ((1 : ℝ) • quatMatApply ((0 + Matrix.vecMulVec (x 1) (x 1)) * P') (q_u 0)) ≠ 0 := by
    have hq0_in : inner ℝ (q_u 0) (q_u 0) = 1 := by
      rw [Quaternion.inner_def]; simp [q_u]; norm_num
    rw [hburg_quat, one_smul, loheRHS_eq_neg_tangentProj hq0_in]
    intro h0
    have hre := congrArg (fun q : ℍ => q.re) h0
    simp [tangentProj, Quaternion.inner_def, q_u] at hre
    change (16 / 25 : ℝ) * (4 / 5) * (3 / 5) = 0 at hre
    norm_num at hre
  have hK_sym : ∀ i : Fin 2, procrustesBondCoupling 0 i = procrustesBondCoupling i 0 := by
    intro i; fin_cases i <;> rfl
  have hburg := hc2.2.2.2 procrustesBondCoupling 1 1 q_u hq_unit 0 hK_sym
  have hS_ridge : S = (0 : Matrix (Fin 4) (Fin 4) ℝ) + (1 : ℝ) • 1 := by simp [S]
  have h0_psd : (0 : Matrix (Fin 4) (Fin 4) ℝ).PosSemidef := Matrix.PosSemidef.zero
  refine ⟨ha_part, ⟨hb_abel, hb_A, hb_AB⟩, ⟨hgain0, hgain1, havg_lt, hsub_val, hsub_lt⟩,
    hc2.2.1, hc2.2.2.1, hburg_nz, hq_unit, ⟨_, hburg.2.1⟩,
    fun t ht => (hburg.2.2 t ht).2.2 0 h0_psd (by norm_num) hS_ridge⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (5 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_adaptive_ema_spike_variance_bias_law : NodeMeta :=
  { decl := ``adaptive_ema_spike_variance_bias_law, rung := 0, kind := .proven,
    root := .rooted,
    title := "ADAPTIVE-EMA VARIANCE-BIAS LAW (MOTHERPRIMITIVE ROOTING) - derives steady-state EMA variance emaVar lam = (1-lam)/(1+lam) > 0 from causal weights ((1-lam)*lam^k)^2 (finite-horizon closed form, HasSum, Tendsto) and fixed point emaPostSteadyMSE lam lam 0 sigma_sq = emaVar lam * sigma_sq; proves strict monotone stationary penalty whenever 0 < lam_lo < lam_hi < 1 and sigma_sq > 0 across steady-state, clean-prior one-step, and post-steady-state MSE; proves exact sharp shift crossover thresholds Delta_sq > ((2-lam_hi-lam_lo)/(lam_hi+lam_lo))*sigma_sq (with unique global optimum lam* = sigma_sq/(Delta_sq+sigma_sq)) and Delta_sq > (2*(1-lam_lo)/((1+lam_hi)*(lam_hi+lam_lo)))*sigma_sq; proves exact mixture thresholds in q*Delta_sq with explicit strict loss at q = 0, sigma_sq > 0; and roots emaRaw, emaOneStepMSE (2-sign), and emaPostSteadyMSE (4-sign) as steepest descent of step size (1-lam) on the two-site MotherPrimitive.motherEnergy bond potential emaBondEnergy u x on procrustesBondCoupling",
    paper := "TraceManifoldTransferAndAnchorGeometry.lean; ContinuousCurveFiberSymbolicTransport.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean" }

def node_affine_anchor_radius_and_random_projector_floor : NodeMeta :=
  { decl := ``affine_anchor_radius_and_random_projector_floor, rung := 0, kind := .proven,
    root := .rooted,
    title := "AFFINE ANCHOR-RADIUS & ORTHONORMAL-FRAME RANDOM-PROJECTOR FLOOR LAW (MOTHERPRIMITIVE ROOTING) - for any orthogonal projector P, pair (a, b) with midpoint m and half-difference d, and anchor m_hat, proves exact bidirectional reflection identity ||T(a)-b||^2 = ||T(b)-a||^2 and ||T(a)-b||^2 - ||a-b||^2 = 4*||P(m-m_hat)||^2 - 4*||P d||^2, exact zero-error iff (P d = d and P(m-m_hat) = 0), exact MotherPrimitive.motherEnergy bond-energy variation 2*||P(m-m_hat)||^2 - 2*||P d||^2 on procrustesBondCoupling, sharp improvement/equality/degradation iffs comparing ||P(m-m_hat)||^2 against ||P d||^2 (and ensemble degradation iff sum ||P d_i||^2 < sum ||P(m_i-m_bar)||^2), plus the exact own-midpoint isotropic projector floor (4*r/D)*||d||^2 (MotherPrimitive shift -(2*r/D)*||d||^2) for every IsIsotropicProjFamily r P_f, constructively exporting IsIsotropicProjFamily 1 P1, the C(D,r) rank-r matrix isotropy identity, and an explicit rank-r IsIsotropicProjFamily witness for any orthonormal frame",
    paper := "TraceManifoldTransferAndAnchorGeometry.lean; ContinuousCurveFiberSymbolicTransport.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean" }

def node_base_sector_procrustes_dominance_and_variance_reduction : NodeMeta :=
  { decl := ``base_sector_procrustes_dominance_and_variance_reduction, rung := 0, kind := .proven,
    root := .rooted,
    title := "BASE-SECTOR ORTHOGONAL PROCRUSTES DOMINANCE & VARIANCE REDUCTION LAW (MOTHERPRIMITIVE ROOTING) - for finite sectors Fin K with positive probability weights p (sum p = 1) and cross-moments M k with pooled centroid M_glob = weightedCentroid p M, proves universal existence of sector-optimal orthogonal Procrustes operators R_sec k in O(D), exact dominance tr(R_glob^T M_glob) = sum p_k tr(R_glob^T M_k) <= sum p_k tr(R_sec_k^T M_k) with sharp strict-gain iff (exists k, tr(R_glob^T M_k) < tr(R_sec_k^T M_k)), mirrored identically in MotherPrimitive.motherEnergy on procrustesBondCoupling and 2x paired Frobenius MSE reduction; proves exact Frobenius variance decomposition sum p_k ||M_k - M_glob||_F^2 = (sum p_k ||M_k||_F^2) - ||M_glob||_F^2 = (1/2) sum p_{k1} p_{k2} ||M_{k1} - M_{k2}||_F^2 >= 0 (strictly positive iff exists k1 k2, M_{k1} != M_{k2}), and constructs a K=2, D=2 SO(2) opposite-sense rotation witness where global alignment is identically 0 (motherEnergy 0) while sector-conditioned alignment achieves exact optimal 2 (motherEnergy -2)",
    paper := "TraceManifoldTransferAndAnchorGeometry.lean; PlatonicProcrustes.lean; MetricCompatibilityAndShrinkage.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean" }

def node_competing_basin_shifted_goldilocks_escape : NodeMeta :=
  { decl := ``competing_basin_shifted_goldilocks_escape, rung := 0, kind := .proven,
    root := .rooted,
    title := "MULTI-ATTRACTOR COMPETING-BASIN GLOBAL CAPTURE & SHIFTED GOLDILOCKS THEOREM (MOTHERPRIMITIVE & BRIDGELOHE ROOTING; EXTENDS WAVE 14-D CONTRASTIVE_TRAJECTORY_BASIN_SEPARATION) - for competingBasinEnergy w_err alpha_ctrl z_pos z_err z = -(1/2)(z_pos.z)^2 - ((w_err - alpha_ctrl)/2)(z_err.z)^2 on unit z_pos, z_err with 0 < c = z_pos.z_err < 1, proves exact reduction to Wave 14-D contrastiveEnergy (alpha_ctrl - w_err), proves at w_err = 0, alpha_ctrl = 0 that +-z_pos is the unique strict global spherical minimizer with f0' < 0 on [0, arccos c), proves new positive-only (alpha_ctrl = 0) global rival-basin capture for 1 < w_err (midpoint barrier ((w_err-1)/2)*s > 0, critical point theta* in (0, arccos c / 2) with f0'(theta*) = 0 and f0''(theta*) > 0, and exact full-sphere orthogonal quadratic excess E_comp(z) - E_star = (-E_star)*||z_perp||^2 + (curv/2)*r2^2 certifying +-gamma(theta*) as the unique strict global spherical minimizer on all of S^(D-1)), transfers Wave 14-D's Goldilocks window to w_err + c^2 < alpha_ctrl < w_err + 1/c^2 augmented with full-arc [0, arccos c) downhill escape, target transverse stability g_pos, and monotone overshoot bias, and routes dual MotherPrimitive and S^3 BridgeLohe.loheRHS corollaries",
    paper := "TraceManifoldTransferAndAnchorGeometry.lean; ContinuousCurveFiberSymbolicTransport.lean; MotherPrimitive.lean; BridgeLohe.lean" }

def node_blackbox_trace_manifold_transfer_predictions : NodeMeta :=
  { decl := ``blackbox_trace_manifold_transfer_predictions, rung := 0, kind := .proven,
    root := .rooted,
    title := "GRAM-PROCRUSTES SEPARABILITY, NON-ABELIAN HOLONOMY FLOOR, AND D-OPTIMAL RANK-1 QUERY SUBMODULARITY (MOTHERPRIMITIVE & SPINESU2 ROOTING) - proves: (a) exact O(D) invariance of Gram matrices (Z_A Q)(Z_A Q)^T = Z_A Z_A^T, quantitative Procrustes bound ||Z_A Z_A^T - Z_B Z_B^T||_F <= (||Z_A||_F + ||Z_B||_F)||Z_A Q - Z_B||_F with MotherPrimitive.motherEnergy weld and strictly positive infimum floor delta > 0 whenever Z_A Z_A^T != Z_B Z_B^T; (b) commutator lower bounds ||[A,B]||_F <= ||AB-UV||_F + ||BA-VU||_F, ||[A,B]||_F / 2 <= max(||AB-UV||_F, ||BA-VU||_F), and ||[A,B]||_F^2 / 2 <= ||AB-UV||_F^2 + ||BA-VU||_F^2 (all six LHS/RHS terms strictly positive for AB != BA) for every commuting pair U V = V U, constructively realized in SO(D) (D >= 3) via gaugeRot01, gaugeRot12 with ||[A,B]||_F^2 = 6, Abelian minimax floor sqrt(6)/2, sum-of-squares floor 3, unique orthogonal Procrustes recovery over O(D) of A, B, A*B, and B*A, and -1 vs 0 MotherPrimitive energy gap; (c1) mathematics-grade rank-1 log-det greedy dominance and submodular diminishing returns via CausalBurgSM Sherman-Morrison theorems; and (c2) D = 4 post-query precision weld P' = smUpdate S^-1 (x j) into CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg onto SpineSU2.su2Flow + BridgeLohe.loheRHS",
    paper := "TraceManifoldTransferAndAnchorGeometry.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean; CausalBurgShermanMorrison.lean; PlatonicProcrustes.lean; SpineSU2.lean; BridgeLohe.lean" }

end Foundation.Rung0.TraceManifoldTransferAndAnchorGeometry
