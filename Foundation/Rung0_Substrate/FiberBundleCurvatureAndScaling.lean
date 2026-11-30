/-
Rung 0 (substrate) — FIBER-BUNDLE JOINT ABSTRACTION & ORDER SEPARATION,
CURVED CONTEXT-DEPENDENT GAUGE HOLONOMY, CORRIDOR-UNBLOCKED DIRECTIONAL NOVELTY,
MULTI-SCALE DOORWAY NON-PINCHING CONDUCTANCE, AND INVERSE-BATH-COVARIANCE WHITENING
(Wave 13 formalization motivated by the geometric mechanisms studied in `d426`–`d429`;
bridging `MotherPrimitive`, `PlatonicProcrustes`, `SemanticManifoldBridge`,
`ChiralStrategyAndGaugeComposition`, `StuartLandauReciprocalCLR`,
`SpatialConductanceNavigation`, and `CausalBurgShermanMorrison`).

WHAT THIS MODULE PROVES (5 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms):

1. **Joint `Base × Fiber` Product Separation Theorem (`fiber_bundle_joint_abstraction_order_separation`, `.rooted` via `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   Formalizes the product state space `BundleState D_b D_f := (Fin D_b → ℝ) × (Fin D_f → ℝ)` with
   `bundleApply P R (b, f) = (P *ᵥ b, R *ᵥ f)`, `baseOnlyApply P (b, f) = (P *ᵥ b, 0)`, and product
   norm `prodNorm (b, f) = √(b ⬝ᵥ b + f ⬝ᵥ f)`:
   - **(a) Hypothesis-free swapped-order commutator decomposition & diagonal base collapse:**
     for arbitrary `P_A, P_B : Matrix (Fin D_b) (Fin D_b) ℝ`, `R_A, R_B : Matrix (Fin D_f) (Fin D_f) ℝ`,
     and `x : BundleState D_b D_f`,
     `prodNormSq (prodSub (bundleApply (P_A * P_B) (R_A * R_B) x) (bundleApply (P_B * P_A) (R_B * R_A) x)) = ‖(P_A * P_B - P_B * P_A) *ᵥ x.1‖² + ‖(R_A * R_B - R_B * R_A) *ᵥ x.2‖²`;
     hence BOTH `baseOnlyApply` AND the fiber-trivial product `(·, 1)` collapse swapped order
     (`prodNorm = 0`) if and only if `(P_A * P_B - P_B * P_A) *ᵥ x.1 = 0`, which holds identically
     for ALL diagonal base operator pairs `Matrix.diagonal d_A, Matrix.diagonal d_B`;
   - **(b) `Rigid_O(D)` contraction obstruction (single operator and arbitrary depth):**
     for any orthogonal `R ∈ O(D)` and any orthogonal chain `relChain R_fam w` (`∀ a, IsOrthogonal (R_fam a)`),
     Euclidean distance is preserved identically (`euclidNorm (relChain R_fam w *ᵥ s₁ - relChain R_fam w *ᵥ s₂) = euclidNorm (s₁ - s₂)`),
     so on any distinct pair `s₁ ≠ s₂`, no contraction factor `κ < 1` can hold at any chain length `w`;
   - **(c) Product `FiberBundle` operator-level contraction, orthogonal injectivity, fiber norm preservation & `MotherPrimitive` plaquette commutator gap:**
     for orthogonal `R, R_A, R_B ∈ O(D_f)`:
     - Pythagorean product distance split `prodNormSq (prodSub (bundleApply P R x) (bundleApply P R y)) = ‖P *ᵥ (x.1 - y.1)‖² + ‖x.2 - y.2‖²`;
     - if `P` is operator-level `κ`-contractive (`∀ v, euclidNorm (P *ᵥ v) ≤ κ * euclidNorm v`),
       then for ALL pairs `x, y : BundleState D_b D_f`,
       `prodNormSq (prodSub (bundleApply P R x) (bundleApply P R y)) ≤ κ ^ 2 * ‖x.1 - y.1‖² + ‖x.2 - y.2‖²`,
       and on shared-fiber pairs `(s₁, f), (s₂, f)` this yields `prodNorm ≤ κ * prodNorm (prodSub (s₁, f) (s₂, f))`
       (with strict `<` when `κ < 1` and `s₁ ≠ s₂`);
     - exact kernel/injectivity characterization using `IsOrthogonal R`:
       `bundleApply P R x = bundleApply P R y ↔ P *ᵥ x.1 = P *ᵥ y.1 ∧ x.2 = y.2`, and fiber norm
       preservation `euclidNorm (R *ᵥ f) = euclidNorm f ∧ euclidNorm ((R_A * R_B) *ᵥ f) = euclidNorm f`;
     - exact plaquette-holonomy `MotherPrimitive.motherEnergy` identity (shared with Theorem 2 via
       `H_comm := (R_B * R_A)ᵀ * (R_A * R_B) ∈ O(D_f)`):
       `E_mother(R_B * R_A) - E_mother(R_A * R_B) = holonomyCurvatureEnergy H_comm f = (1 / 2) * ‖(R_A * R_B - R_B * R_A) *ᵥ f‖² ≥ 0`,
       strictly `> 0 ↔ (R_A * R_B) *ᵥ f ≠ (R_B * R_A) *ᵥ f`, and operator-level
       `holonomyMatrixEnergy H_comm = (1 / 2) * frobSq (R_A * R_B - R_B * R_A) ≥ 0` (`> 0 ↔ R_A * R_B ≠ R_B * R_A`);
   - **(d) Simultaneous constructive realization with DISTINCT globally contractive base maps `P_A ≠ P_B` (`D_b ≥ 2`, `D_f ≥ 3`, `0 ≤ κ₁ < κ₂ < 1`):**
     on ONE synonym pair `x₁ = (e₀ + e₁, f₀)`, `x₂ = (e₀ - e₁, f₀)` (`‖x₁ - x₂‖ = 2`) and ONE pair of
     swapped composite bundle maps `Φ_AB = bundleApply (P_A * P_B) (R_A * R_B)` and
     `Φ_BA = bundleApply (P_B * P_A) (R_B * R_A)` (`R_A = gaugeRot12 D_f`, `R_B = gaugeRot01 D_f ∈ SO(D_f)`):
     `P_A ≠ P_B`, both `P_A, P_B` are globally `κ₂`-contractive (`κ₂ < 1`), `baseOnlyApply` collapses
     `(P_A * P_B)` vs `(P_B * P_A)` to `0` on `x₁`, any `Q ∈ O(D_b)` keeps `‖Q s₁ - Q s₂‖ = 2`, while
     `Φ_AB` contracts `(x₁, x₂)` to `2 * (κ₁ * κ₂) < 2` (`0` when `κ₁ = 0`) AND separates `Φ_AB x₁` from
     `Φ_BA x₁` by `√2 > 0` with `MotherPrimitive.motherEnergy` gap `+1`.

2. **Context-Indexed Orthogonal Transport `R_curv(s)` Holonomy & Homonym-Floor Separation Theorem (`curved_gauge_connection_holonomy_separation`, `.rooted` via `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   Contrasts any context-independent map `T` (and any static orthogonal operator `R₀ ∈ O(D)`) against a
   context-indexed orthogonal family `R_curv : Ctx → O(D)` with discrete 2-sector comparison holonomy
   `loopHolonomy R_curv s₁ s₂ = (R_curv s₂)ᵀ * R_curv s₁`:
   - **(a) Static geometric error floor & sharp spherical `O(D)` minimax floor:**
     - for ANY context-independent function `T : (Fin D → ℝ) → (Fin D → ℝ)` and any two targets `y₁, y₂`,
       `euclidNorm (y₁ - y₂) / 2 ≤ max (euclidNorm (T u - y₁)) (euclidNorm (T u - y₂))`;
     - for unit vectors `u, y₁, y₂` (`u ⬝ᵥ u = y₁ ⬝ᵥ y₁ = y₂ ⬝ᵥ y₂ = 1`, inner product `c := y₁ ⬝ᵥ y₂`)
       and ANY static orthogonal operator `R₀ ∈ O(D)`, the spherical minimax bound holds:
       `√(2 * (1 - √((1 + c) / 2))) ≤ max (euclidNorm (R₀ *ᵥ u - y₁)) (euclidNorm (R₀ *ᵥ u - y₂))`,
       strictly exceeding `euclidNorm (y₁ - y₂) / 2` whenever `y₁ ≠ y₂` (with exact squared excess
       `(2 * (1 - √((1 + c) / 2))) - (euclidNorm (y₁ - y₂) / 2) ^ 2 = (1 - √((1 + c) / 2)) ^ 2`),
       AND attained exactly by some `R* ∈ O(D)` whenever `y₁ + y₂ ≠ 0`;
   - **(b) Context-indexed orthogonal transport `R_curv(s)` sphere preservation & `MotherPrimitive` holonomy energy:**
     for any orthogonal family `R_curv : Ctx → O(D)`, `H := loopHolonomy R_curv s₁ s₂ ∈ O(D)` preserves
     norms, satisfies `euclidNorm (R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u) = euclidNorm (H *ᵥ u - u)`, AND:
     - `holonomyCurvatureEnergy H u = (1 / 2) * ‖R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u‖² ≥ 0`
       (`> 0 ↔ R_curv s₁ *ᵥ u ≠ R_curv s₂ *ᵥ u`);
     - `holonomyMatrixEnergy H = (1 / 2) * frobSq (H - 1) = (1 / 2) * frobSq (R_curv s₁ - R_curv s₂) ≥ 0`
       (`> 0 ↔ H ≠ 1 ↔ R_curv s₁ ≠ R_curv s₂`);
   - **(c) Non-circular arbitrary-target `O(D)` realizability (Householder) & explicit `SO(D)` (`D ≥ 2`) realization:**
     - for EVERY `D : ℕ` and ANY equal-norm targets `y₁, y₂` (`euclidNorm y₁ = euclidNorm u`,
       `euclidNorm y₂ = euclidNorm u`), there exists an orthogonal connection `R_curv : Bool → O(D)`
       hitting BOTH targets with exact zero error (`R_curv false *ᵥ u = y₁ ∧ R_curv true *ᵥ u = y₂`)
       and `holonomyCurvatureEnergy (loopHolonomy R_curv false true) u = (1 / 2) * ‖y₁ - y₂‖²`
       (strictly `> 0` whenever `y₁ ≠ y₂`);
     - for every `D ≥ 2` and angle `θ`, the proper rotation connection `rotBlock01 D θ ∈ SO(D)` (`det = 1`)
       realizes `holonomyCurvatureEnergy = 1 - cos θ` and `holonomyMatrixEnergy = 2 * (1 - cos θ)`
       (both strictly positive whenever `cos θ < 1`).

3. **Corridor-Unblocked Directional Novelty Gradient `∇_x I_t` Strict Ascent & Wall-Contact Muting Obstruction (`corridor_unblocked_directional_novelty_ascent`, `.mathematics` via `CausalBurgSM.matrix_determinant_lemma_rankOne` & `SLPlane`):**
   Given a positive-definite information matrix `S : Matrix (Fin d) (Fin d) ℝ` (`S.PosDef`, precision
   `P := S⁻¹`) and a sensory feature map `φ : SLPlane → Fin d → ℝ` differentiable at `x : SLPlane`
   with coordinate gradients `dφ : Fin d → SLPlane` (`HasGradientAt (fun y => φ y k) (dφ k) x`):
   - **(a) Exact rank-1 log-determinant innovation identity, spatial gradient & local novelty ascent:**
     via `CausalBurgSM.matrix_determinant_lemma_rankOne`, for every `y : SLPlane`,
     `logNovelty P φ y = (1 / 2) * (Real.log (Matrix.det (S + Matrix.vecMulVec (φ y) (φ y))) - Real.log (Matrix.det S))`;
     `0 ≤ quadNovelty P φ x`, `0 < 1 + quadNovelty P φ x`, exact `HasGradientAt` for BOTH `quadNovelty`
     (`gI := noveltyGrad P φ dφ x`) and `logNovelty` (`(1 / (2 * (1 + I_quad x))) • gI`), exact
     directional derivatives along every `u : SLPlane`, and strict local increase of both `quadNovelty`
     and `logNovelty` along every `u` with `0 < inner ℝ gI u` (in particular along `gI` when `gI ≠ 0`);
   - **(b) Scalar-only zero directional novelty derivative & narrow-corridor contact-gating muting:**
     - if a baseline drift `v₀` is orthogonal to `gI` (`inner ℝ gI v₀ = 0`), then for EVERY scalar
       modulation `g_mod : ℝ → ℝ`, moving along `g_mod (quadNovelty P φ x) • v₀` has directional
       derivative `0` for BOTH `quadNovelty` and `logNovelty`, whereas adding `α • gI` (`α > 0, gI ≠ 0`)
       produces positive directional derivative `α * ‖gI‖ ^ 2 > 0` and strict local increase;
     - inside a parallel-wall corridor of width `w_corr` (`0 ≤ s ≤ w_corr` where `s := inner ℝ (y - p₀) n`),
       `0 ≤ corridorWallDist p₀ n w_corr y ≤ w_corr / 2` (and `0 < corridorWallDist` when `0 < s < w_corr`),
       so whenever `w_corr / 2 < r_gate`, `contactGatedDrive r_gate (corridorWallDist ...) v = 0` at every
       corridor point (yielding zero directional novelty derivative at `x`, proved in (c));
   - **(c) Two-sided corridor-safe & wall-tangent projection unblocking paired with gated zero rate:**
     for unit wall normal `n` (`inner ℝ n n = 1`) and ANY strictly interior corridor point `x`
     (`0 < inner ℝ (x - p₀) n < w_corr`):
     - `wallTangentProj n v` preserves signed corridor clearance identically for all `t : ℝ`;
     - the two-sided `corridorSafeProj p₀ n w_corr r_margin x v` preserves the tangential component
       `inner ℝ v (slQuarterTurn n)`, never pushes toward the lower wall when `s < r_margin` (`0 ≤ inner · n`),
       never pushes toward the upper wall when `w_corr - s < r_margin` (`inner · n ≤ 0`), equals
       `wallTangentProj n v` whenever `w_corr ≤ r_margin` (so both walls lie within margin `r_margin`),
       enforces **uniform finite-step closed-corridor invariance** (`0 ≤ s(t) ≤ w_corr` for every
       `t ≥ 0` with `t * |inner ℝ v n| ≤ r_margin`, independent of how close `x` lies to either wall),
       and satisfies `inner ℝ gI u_safe ≥ ⟨gI, slQuarterTurn n⟩²`;
     - whenever `inner ℝ gI (slQuarterTurn n) ≠ 0`, simultaneously at the same interior point `x`:
       if `w_corr / 2 < r_gate` then `contactGatedDrive` gives directional novelty derivative `0`, while
       BOTH `u_tang = wallTangentProj n gI` and `u_safe = corridorSafeProj p₀ n w_corr r_margin x gI`
       persist in `(0, w_corr)` for small `t > 0` AND strictly increase BOTH `quadNovelty` and `logNovelty`.

4. **Multi-Scale Conductance & Resolution Non-Pinching Doorway Transmission Theorem (`multiscale_conductance_doorway_nonpinching`, `.rooted` via `SpatialConductanceNavigation` & `Coupling`):**
   Bridges 1D full-cell doorway containment directly to `SpatialConductanceNavigation` (`screenedLaplacian`,
   `bondFlux`, `bondStep`, `vertexDeg`, `hopRatio`) via an explicit rasterized doorway-bridge coupling
   `rasterDoorwayCoupling`:
   - **(a) Full-cell containment threshold, explicit rasterized doorway blackout & general cut-blackout:**
     - for doorway `[a, b]` and step `h > 0`, `[x₀ + k*h - h/2, x₀ + k*h + h/2] ⊆ [a, b] ↔ cellFitsDoorway a b x₀ h k`,
       and `(∀ x₀ : ℝ, ∃ k : ℤ, cellFitsDoorway a b x₀ h k) ↔ h ≤ (b - a) / 2` (with adversarial phase
       `x₀ = (a + b - h) / 2` pinching every cell when `(b - a) / 2 < h`);
     - **Direct causal rasterization-to-PDE bridge (`rasterDoorwayCoupling`):** when `(b - a) / 2 < h`
       at `x₀ = (a + b - h) / 2`, the cut hypothesis for `A = {Sum.inl 1}` is PROVED from `¬ cellFitsDoorway`,
       so the unique screened-Poisson solution (`D ≥ 0, κ > 0, S (Sum.inl 1) = 0`) has `ψ* (Sum.inl 1) = 0`
       and zero flux; conversely, when `0 < h ≤ (b - a) / 2`, for EVERY grid phase `x₀` there exists an
       open cell shift `k_off` (`N ≥ 1`, `g₀ > 0`, `D > 0`, `S ≥ 0`, `0 < S (Sum.inl 0)`) such that the
       unique solution has `0 < ψ* (Sum.inl 1)` and, when `S (Sum.inl 1) = 0`, an open doorway cell `k`
       with `0 < bondFlux g ψ* (Sum.inl 1) (Sum.inr k)`;
     - **General cut-partition uniqueness & blackout:** on any finite symmetric `g : Coupling ι` with
       zero-conductance cut `A` (`D ≥ 0, κ > 0, S|_A = 0`), `(∃! ψ*, screenedLaplacian g D κ ψ* = S)`
       AND every solution satisfies `∀ u ∈ A, ψ* u = 0` and `∀ u ∈ A, ∀ v, bondFlux = 0`;
   - **(b1) General open-doorway transmission & unique-doorway arrival flux:**
     when `u_goal` (`0 < S u_goal`) reaches `v_d ∉ A`, open bond `0 < g v_d u_d` enters `u_d ∈ A`, and
     `u` is reachable from `u_d`, `0 < ψ* u`; if `S|_A = 0` and `(u_d, v_d)` is the unique cross-cut open
     bond, then `ψ* u_d < ψ* v_d` and `0 < bondFlux g ψ* u_d v_d`;
   - **(b2) Source bound, single-hop `hopRatio` bound, `L`-hop geometric lower bound, source-free damping upper bound & screening-factor monotonicity:**
     - `S u / (D * vertexDeg g u + κ u) ≤ ψ* u` and `hopRatio g D κ u v * ψ* v ≤ ψ* u`;
     - along any `L`-hop path `p` with conductance floor `g_min ≥ 0`, degree cap `d_max`, screening cap `κ_max`:
       `(D * g_min / (D * d_max + κ_max)) ^ L * (S (p 0) / (D * d_max + κ_max)) ≤ ψ* (p (Fin.last L))`;
     - at any source-free site (`S u = 0`) with `vertexDeg g u ≤ d_max`, `0 < κ_min ≤ κ u`, and neighbor
       bound `∀ v, 0 < (g u v : ℝ) → ψ* v ≤ B` (`0 ≤ B`):
       `ψ* u ≤ (D * d_max / (D * d_max + κ_min)) * B` with `D * d_max / (D * d_max + κ_min) < 1`;
     - shrinking screening (`0 < κ₁ < κ₂`) strictly increases the per-hop ratio `D * g_min / (D * d_max + κ)`
       AND the full `L`-hop lower bound `(D * g_min / (D * d_max + κ)) ^ L * (S₀ / (D * d_max + κ))` (`0 < S₀`);
   - **(b3) M-matrix multi-scale screening dominance:**
     for `0 < κ₁ u ≤ κ₂ u` everywhere (`S ≥ 0`), pointwise `∀ u, ψ₂ u ≤ ψ₁ u`, and whenever `κ₁ u₀ < κ₂ u₀`
     at a site `u₀` with `0 < ψ₂ u₀`, `ψ₂ u < ψ₁ u` at every site `u` reachable from `u₀` via `bondStep g`.

5. **Exact Inverse-Bath-Covariance Whitening Majority-Hub Suppression Theorem (`inverse_bath_covariance_whitening_hub_suppression`, `.mathematics` via `CausalBurgSM.causalGramSum`):**
   For any two unit prototypes `u_maj, u_min : Fin D → ℝ` (`u_maj ⬝ᵥ u_maj = u_min ⬝ᵥ u_min = 1`,
   overlap `ρ := u_maj ⬝ᵥ u_min` — with `ρ ^ 2 ≤ 1` proved via Cauchy–Schwarz, no extra `ρ ^ 2 < 1`
   hypothesis required), positive cluster weights `N_maj, N_min > 0`, and ridge `ε > 0`, let
   `G := twoClusterBathCov ε N_maj N_min u_maj u_min`:
   - **(a) Integer bath-sum & `causalGramSum` bridge, `PosDef` & closed-form inverse `P₀ = G⁻¹`:**
     identifies `causalGramSum ε (twoClusterBathSeq n_maj n_min u_maj u_min) (n_maj + n_min)` with
     `twoClusterBathCov`, proves that summing inner products over `range n_maj` and `Ico n_maj (n_maj + n_min)`
     equals `unwhitenedClusterScore` and `whitenedClusterScore`, proves `G.PosDef`, `0 < Δ`, closed-form
     `G⁻¹ *ᵥ u_maj`, `G⁻¹ *ᵥ u_min`, and all four cluster-vs-prototype whitened scores;
   - **(b) Unwhitened bath-sum baseline comparison:**
     on any equal-overlap query `q`, the unwhitened ratio is `N_maj / N_min`; on pure minority query
     `q = u_min`, `unwhitened(min) < unwhitened(maj) ↔ N_min < N_maj * ρ`;
   - **(c) Sharp necessary-and-sufficient whitened recovery criterion & orthogonal disparity bounds:**
     - exact margin identity
       `whitened(min, u_min) - whitened(maj, u_min) = (N_maj * (N_min * (1 - ρ ^ 2) - ε * ρ) + ε * N_min) / Δ`,
       giving the exact necessary-and-sufficient criterion
       `whitened(maj, u_min) < whitened(min, u_min) ↔ N_maj * (ε * ρ - N_min * (1 - ρ ^ 2)) < ε * N_min`,
       and the sharp universal-in-`N_maj` equivalence:
       `(∀ N_maj' > 0, whitened(maj, u_min) < whitened(min, u_min)) ↔ ε * ρ ≤ N_min * (1 - ρ ^ 2)`
       (proving BOTH minority recovery independent of `N_maj / N_min` when `ε * ρ ≤ N_min * (1 - ρ ^ 2)`
       AND unavoidable majority takeover at sufficiently large `N_maj'` whenever `N_min * (1 - ρ ^ 2) < ε * ρ`);
     - symmetric majority-query criterion on `q = u_maj`;
     - when `ρ = 0`, zero cross-talk, identical scores on balanced query `u_maj + u_min`
       (`N_maj / (N_maj + ε)` and `N_min / (N_min + ε)`), and bounded pure-prototype disparity for
       all `N_min ≤ N_maj`:
       `0 ≤ whitened(maj, u_maj) - whitened(min, u_min) < ε / (N_min + ε) < ε / N_min` and
       `1 ≤ whitened(maj, u_maj) / whitened(min, u_min) < 1 + ε / N_min` (independent of `N_maj`).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical models motivated by
  mechanisms studied in `d426`–`d429`. No formal equivalence between these Lean definitions and any
  Python script or empirical benchmark in `d426`–`d429` is proved here.
- **Theorem 1 product bundle scope:** `bundleApply P R` is a single block-diagonal linear map on
  `ℝ^{D_b + D_f}`; Theorem 1 separates the restricted structural classes (commuting/diagonal `Base_Only`,
  rigid `O(D)`, and block-diagonal `Base × Fiber`), NOT general unrestricted linear maps (which can
  both contract and fail to commute). Part (c)'s `MotherPrimitive` rooting uses the 2-site
  `procrustesBondCoupling : Coupling (Fin 2)` polarization identity `E = -⟨v, R u⟩` on the fiber
  plaquette holonomy `H_comm = (R_B * R_A)ᵀ * (R_A * R_B)`, shared with Theorem 2 via the same helper.
- **Theorem 2 context-indexed transport scope:** `Ctx : Type` (universe 0) is an abstract discrete
  index supplied as an explicit argument (context oracle; no context inference from token history is
  formalized). "Curved / non-flat" here means strictly `R_curv s₁ ≠ R_curv s₂` (non-trivial 2-sector
  comparison `loopHolonomy R_curv s₁ s₂ = (R_curv s₂)ᵀ * R_curv s₁ ≠ 1`), NOT differential-geometric
  curvature 2-forms on a smooth manifold. The error floors in Part (a) are deterministic geometric
  minimax bounds (triangle inequality for arbitrary functions, Cauchy–Schwarz on the unit sphere for
  `O(D)`), not probabilistic Bayes risk bounds. Householder realizability in Part (c) produces improper
  reflections in `O(D)` (`det = -1` when `u ≠ y`), whereas `rotBlock01 D θ` gives proper `SO(D)` for
  `D ≥ 2`. The `MotherPrimitive` rooting passes through the same 2-site `procrustesBondCoupling`
  polarization identity as Theorem 1.
- **Theorem 3 `.mathematics` & local-calculus scope:** carries `root := .mathematics` (the theorem
  uses `SLPlane = ℝ²` and `slQuarterTurn` for geometric compatibility with `ChiralStrategyAndGaugeComposition`,
  with no Spine coupling or dynamics). Precision `P = S⁻¹` is frozen at a single step (`S.PosDef`);
  `φ` is assumed differentiable at the single point `x` (`HasGradientAt`, not global smoothness);
  `contactGatedDrive` and `corridorSafeProj` are defined here for a flat parallel-wall corridor of
  width `w_corr > 0` (no corners, curved walls, 8-ray finite-difference probes, or global maze escape).
  Local strict ascent and open-corridor `(0, w_corr)` persistence hold for sufficiently small
  `t ∈ (0, ε₀)` (openness of `(0, w_corr)` at interior `x`), whereas `corridorSafeProj` additionally
  enforces uniform closed-corridor `[0, w_corr]` invariance for every `t ≥ 0` with
  `t * |inner ℝ v n| ≤ r_margin` (independent of how close `x` lies to either wall).
- **Theorem 4 rasterization & multi-scale PDE scope:** The 1D threshold `h ≤ (b - a) / 2` depends on
  the full-cell-containment (any-overlap wall inflation) convention `[c - h/2, c + h/2] ⊆ [a, b]`;
  center-point sampling `c ∈ [a, b]` yields `h ≤ b - a` instead. `rasterDoorwayCoupling` formalizes a
  2-room + `N`-candidate-doorway-cell bipartite coupling derived directly from `cellFitsDoorway` (not a
  full 2D polygon rasterizer or multi-grid prolongation operator). All graph clauses quantify over
  universe-0 finite types `{ι : Type}` with fixed symmetric `g : Coupling ι`, `D`, `κ`, `S`.
- **Theorem 5 `.mathematics` & two-prototype scope:** carries `root := .mathematics` (pure linear
  algebra / `CausalBurgSM.causalGramSum` resolvent, with no `spineRootedObjects` constant). Models an
  idealized two-prototype bath (`N_maj` copies of unit `u_maj` and `N_min` copies of unit `u_min`, no
  within-cluster variance, no `K > 2` hierarchy, no nematic relaxation). When `ε * ρ > N_min * (1 - ρ²)`,
  majority takeover STILL occurs after whitening for sufficiently large `N_maj` (proved explicitly in
  Part (c) and witnessed in `NonVacuityExamples`). In the orthogonal sector (`ρ = 0`), the bounds
  `< ε / N_min` and `< 1 + ε / N_min` are tight when `ε ≪ N_min` and loose when `N_min ≲ ε`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR
import Foundation.Rung0_Substrate.SpatialConductanceNavigation
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.CausalBurgShermanMorrison

namespace Foundation.Rung0.FiberBundleCurvatureAndScaling

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.SpatialConductanceNavigation
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.CausalBurgSM
open InnerProductSpace
open scoped BigOperators Matrix RealInnerProductSpace

/-! ============================================================================
    SHARED DEFINITIONS & PRIVATE HELPERS (HOLONOMY, ORTHOGONAL ALGEBRA, CALCULUS)
    ============================================================================ -/

section SharedDefsAndHelpers

/-- Closed-loop discrete 2-sector holonomy operator `(R s₂)ᵀ * R s₁` (forward transport along
`s₁` followed by inverse pullback along `s₂`). -/
def loopHolonomy {Ctx : Type*} {D : ℕ}
    (R : Ctx → Matrix (Fin D) (Fin D) ℝ) (s₁ s₂ : Ctx) : Matrix (Fin D) (Fin D) ℝ :=
  (R s₂)ᵀ * R s₁

/-- Vector-level `MotherPrimitive` holonomy curvature energy relative to flat identity holonomy `1`:
`E_mother(H; u, u) - E_mother(1; u, u)` on `procrustesBondCoupling : Coupling (Fin 2)`. -/
noncomputable def holonomyCurvatureEnergy {D : ℕ}
    (H : Matrix (Fin D) (Fin D) ℝ) (u : Fin D → ℝ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) H)
      ![embedRectToComplex (colVec u), embedRectToComplex (colVec u)]
    - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
        ![embedRectToComplex (colVec u), embedRectToComplex (colVec u)]

/-- Operator-level `MotherPrimitive` holonomy curvature energy on the identity frame `U = V = I_D`:
`E_mother(H; I, I) - E_mother(1; I, I)` on `procrustesBondCoupling : Coupling (Fin 2)`. -/
noncomputable def holonomyMatrixEnergy {D : ℕ} (H : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) H)
      ![embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ),
        embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
    - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) (1 : Matrix (Fin D) (Fin D) ℝ))
        ![embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ),
          embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]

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

private lemma euclidNorm_pos_iff {D : ℕ} (v : Fin D → ℝ) :
    0 < euclidNorm v ↔ v ≠ 0 := by
  unfold euclidNorm
  rw [Real.sqrt_pos, dotProduct_self_pos_iff]

private lemma euclidNorm_eq_zero_iff {D : ℕ} (v : Fin D → ℝ) :
    euclidNorm v = 0 ↔ v = 0 := by
  unfold euclidNorm
  rw [Real.sqrt_eq_zero (dotProduct_self_nonneg v), dotProduct_self_eq_zero_iff]

private lemma dotProduct_cauchy_schwarz_sq {D : ℕ} (u v : Fin D → ℝ) :
    (dotProduct u v) ^ 2 ≤ dotProduct u u * dotProduct v v := by
  by_cases hv : v = 0
  · subst hv; simp [dotProduct]
  · have hv_pos : 0 < dotProduct v v := (dotProduct_self_pos_iff v).mpr hv
    let t : ℝ := dotProduct u v / dotProduct v v
    have hnn : 0 ≤ dotProduct (u - t • v) (u - t • v) := dotProduct_self_nonneg _
    have hexp : dotProduct (u - t • v) (u - t • v)
        = dotProduct u u - (dotProduct u v) ^ 2 / dotProduct v v := by
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, dotProduct_smul, smul_dotProduct,
        smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        dotProduct_comm v u]
      dsimp only [t]
      field_simp [hv_pos.ne']
      ring
    rw [hexp] at hnn
    have hle : (dotProduct u v) ^ 2 / dotProduct v v ≤ dotProduct u u := by linarith
    exact (div_le_iff₀ hv_pos).mp hle

private lemma trace_colVec_eq_dot {D : ℕ} (u v : Fin D → ℝ) (R : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Rᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (R *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq {D : ℕ} (u v : Fin D → ℝ) (R : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) R)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (R *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 R
  rw [hm.2, trace_colVec_eq_dot]

private lemma isOrthogonal_mul {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) (hB : IsOrthogonal B) : IsOrthogonal (A * B) := by
  rw [isOrthogonal_iff_transpose_mul_self]
  exact orth_mul hA.1 hB.1

private lemma isOrthogonal_transpose {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) : IsOrthogonal Aᵀ :=
  ⟨by simpa [Matrix.transpose_transpose] using hA.2,
   by simpa [Matrix.transpose_transpose] using hA.1⟩

private lemma isOrthogonal_one {D : ℕ} : IsOrthogonal (1 : Matrix (Fin D) (Fin D) ℝ) :=
  ⟨by simp, by simp⟩

private lemma frobSq_one_eq_trace_one {D : ℕ} :
    frobSq (1 : Matrix (Fin D) (Fin D) ℝ) = Matrix.trace (1 : Matrix (Fin D) (Fin D) ℝ) := by
  unfold frobSq
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.one_apply]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_eq_single i]
  · simp
  · intro j _ hji
    have hij : i ≠ j := hji.symm
    simp [hij]
  · intro hm; exact absurd (Finset.mem_univ i) hm

private lemma frobSq_eq_zero_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq X = 0 ↔ X = 0 := by
  constructor
  · intro h
    ext i j
    unfold frobSq at h
    have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ =>
      Finset.sum_nonneg fun b _ => sq_nonneg (X a b))).mp h i (Finset.mem_univ i)
    have hj := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => sq_nonneg (X i b))).mp hi j (Finset.mem_univ j)
    exact sq_eq_zero_iff.mp hj
  · intro h
    subst h
    simp [frobSq]

private lemma frobSq_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ frobSq X :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobSq_pos_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 < frobSq X ↔ X ≠ 0 := by
  constructor
  · intro hpos hzero; subst hzero; simp [frobSq] at hpos
  · intro hne
    rcases (frobSq_nonneg X).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((frobSq_eq_zero_iff X).mp heq.symm) hne

private lemma frobSq_left_orth_mul {D N : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) (A : Matrix (Fin D) (Fin N) ℝ) :
    frobSq (Q * A) = frobSq A := by
  have h0 := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 A (0 : Matrix (Fin D) (Fin N) ℝ)).2.1 Q hQ).2.2.1
  simpa [frobSq] using h0

private lemma dotProduct_sub_self_orth {D : ℕ} {u v : Fin D → ℝ}
    (hnorm : dotProduct u u = dotProduct v v) :
    dotProduct (u - v) (u - v) = 2 * (dotProduct u u - dotProduct u v) := by
  simp only [dotProduct, Pi.sub_apply] at hnorm ⊢
  have hexp : ∑ i : Fin D, (u i - v i) * (u i - v i)
      = (∑ i : Fin D, u i * u i) + (∑ i : Fin D, v i * v i) - 2 * ∑ i : Fin D, u i * v i := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  linarith

private lemma dotProduct_mulVec_transpose_left {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ)
    (x y : Fin D → ℝ) :
    dotProduct x (Mᵀ *ᵥ y) = dotProduct (M *ᵥ x) y := by
  simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply]
  trans ∑ i : Fin D, ∑ j : Fin D, x i * (M j i * y j)
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
  · rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring

private lemma holonomyCurvatureEnergy_orth_eq {D : ℕ} {H : Matrix (Fin D) (Fin D) ℝ}
    (hH : IsOrthogonal H) (u : Fin D → ℝ) :
    holonomyCurvatureEnergy H u = (1 / 2 : ℝ) * dotProduct (H *ᵥ u - u) (H *ᵥ u - u) := by
  unfold holonomyCurvatureEnergy
  rw [motherEnergy_colVec_eq, motherEnergy_colVec_eq, Matrix.one_mulVec]
  have hnorm : dotProduct (H *ᵥ u) (H *ᵥ u) = dotProduct u u := orth_preserves_dotProduct hH.1 u u
  have hdiff := dotProduct_sub_self_orth hnorm
  have hcomm : dotProduct (H *ᵥ u) u = dotProduct u (H *ᵥ u) := dotProduct_comm _ _
  linarith

private lemma holonomyMatrixEnergy_orth_eq {D : ℕ} {H : Matrix (Fin D) (Fin D) ℝ}
    (hH : IsOrthogonal H) :
    holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (H - 1) := by
  unfold holonomyMatrixEnergy
  have hmH := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).1 H
  have hm1 := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).1 1
  have hf := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).2.1 H hH).2.2.1
  rw [hmH.2, hm1.2]
  simp only [Matrix.transpose_one, Matrix.mul_one] at hf ⊢
  rw [frobSq_one_eq_trace_one] at hf
  linarith

/-- Shared orthogonal-pair holonomy identity powering BOTH Theorem 1(c) (plaquette commutator
`Q₁ = R_A * R_B, Q₂ = R_B * R_A`) and Theorem 2(b) (`Q₁ = R_curv s₁, Q₂ = R_curv s₂`). -/
private lemma orth_pair_holonomy_energy_identities {D : ℕ}
    {Q₁ Q₂ : Matrix (Fin D) (Fin D) ℝ} (hQ₁ : IsOrthogonal Q₁) (hQ₂ : IsOrthogonal Q₂)
    (u : Fin D → ℝ) :
    let H := Q₂ᵀ * Q₁
    IsOrthogonal H ∧
    euclidNorm (Q₁ *ᵥ u - Q₂ *ᵥ u) = euclidNorm (H *ᵥ u - u) ∧
    holonomyCurvatureEnergy H u = (1 / 2 : ℝ) * dotProduct (Q₁ *ᵥ u - Q₂ *ᵥ u) (Q₁ *ᵥ u - Q₂ *ᵥ u) ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₂)
        ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₁)
          ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      = holonomyCurvatureEnergy H u ∧
    holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (H - 1) ∧
    holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (Q₁ - Q₂) := by
  dsimp only
  set H := Q₂ᵀ * Q₁
  have hH : IsOrthogonal H := isOrthogonal_mul (isOrthogonal_transpose hQ₂) hQ₁
  have hQ2H : Q₂ * H = Q₁ := by
    dsimp only [H]
    rw [← Matrix.mul_assoc, hQ₂.2, Matrix.one_mul]
  have hvec_iso : euclidNorm (Q₁ *ᵥ u - Q₂ *ᵥ u) = euclidNorm (H *ᵥ u - u) := by
    have heq : Q₁ *ᵥ u - Q₂ *ᵥ u = Q₂ *ᵥ (H *ᵥ u - u) := by
      rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hQ2H]
    rw [heq, orth_preserves_euclidNorm hQ₂.1]
  have hdot_eq : dotProduct (H *ᵥ u - u) (H *ᵥ u - u)
      = dotProduct (Q₁ *ᵥ u - Q₂ *ᵥ u) (Q₁ *ᵥ u - Q₂ *ᵥ u) := by
    rw [← euclidNorm_sq, ← euclidNorm_sq, hvec_iso]
  have hcurv : holonomyCurvatureEnergy H u
      = (1 / 2 : ℝ) * dotProduct (Q₁ *ᵥ u - Q₂ *ᵥ u) (Q₁ *ᵥ u - Q₂ *ᵥ u) := by
    rw [holonomyCurvatureEnergy_orth_eq hH, hdot_eq]
  have hgap : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₂)
        ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₁)
          ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      = holonomyCurvatureEnergy H u := by
    rw [hcurv, motherEnergy_colVec_eq, motherEnergy_colVec_eq]
    have hnorm : dotProduct (Q₁ *ᵥ u) (Q₁ *ᵥ u) = dotProduct (Q₂ *ᵥ u) (Q₂ *ᵥ u) := by
      rw [orth_preserves_dotProduct hQ₁.1, orth_preserves_dotProduct hQ₂.1]
    have hdiff := dotProduct_sub_self_orth hnorm
    linarith
  have hmat1 : holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (H - 1) :=
    holonomyMatrixEnergy_orth_eq hH
  have hfrob_eq : frobSq (H - 1) = frobSq (Q₁ - Q₂) := by
    have hmul : Q₂ * (H - 1) = Q₁ - Q₂ := by rw [Matrix.mul_sub, hQ2H, Matrix.mul_one]
    rw [← frobSq_left_orth_mul hQ₂ (H - 1), hmul]
  exact ⟨hH, hvec_iso, hcurv, hgap, hmat1, by rw [hmat1, hfrob_eq]⟩

private lemma exists_local_strict_increase_of_hasDerivAt_pos {f : ℝ → ℝ} {d : ℝ}
    (hf : HasDerivAt f d 0) (hd : 0 < d) :
    ∃ ε₀ : ℝ, 0 < ε₀ ∧ ∀ t : ℝ, 0 < t → t < ε₀ → f 0 < f t := by
  have htend : Filter.Tendsto (fun t : ℝ => t⁻¹ * (f t - f 0)) (nhdsWithin 0 (Set.Ioi 0)) (nhds d) := by
    simpa [slope_def_field] using hf.tendsto_slope_zero_right
  have hev : ∀ᶠ t in nhdsWithin (0 : ℝ) (Set.Ioi 0), (0 : ℝ) < t⁻¹ * (f t - f 0) :=
    htend.eventually (Ioi_mem_nhds hd)
  rw [eventually_nhdsWithin_iff, Metric.eventually_nhds_iff] at hev
  obtain ⟨ε₀, hε₀, hball⟩ := hev
  refine ⟨ε₀, hε₀, fun t ht_pos ht_lt => ?_⟩
  have hdist : dist t 0 < ε₀ := by
    rw [Real.dist_eq, sub_zero, abs_of_pos ht_pos]
    exact ht_lt
  have hmul : 0 < t⁻¹ * (f t - f 0) := hball hdist ht_pos
  have hsub : 0 < f t - f 0 := (mul_pos_iff_of_pos_left (inv_pos.mpr ht_pos)).mp hmul
  linarith

end SharedDefsAndHelpers

/-! ============================================================================
    SECTION 1 — JOINT `Base × Fiber` PRODUCT SEPARATION THEOREM
    ============================================================================ -/

section FiberBundleProductSeparation

/-- Product state space `Base × Fiber` in finite Euclidean coordinates. -/
abbrev BundleState (D_b D_f : ℕ) := (Fin D_b → ℝ) × (Fin D_f → ℝ)

/-- Coordinatewise difference of two product bundle states. -/
def prodSub {D_b D_f : ℕ} (x y : BundleState D_b D_f) : BundleState D_b D_f :=
  (x.1 - y.1, x.2 - y.2)

/-- Product squared Euclidean norm `‖b‖² + ‖f‖²` on `Base × Fiber`. -/
def prodNormSq {D_b D_f : ℕ} (x : BundleState D_b D_f) : ℝ :=
  dotProduct x.1 x.1 + dotProduct x.2 x.2

/-- Product Euclidean norm `√(‖b‖² + ‖f‖²)` on `Base × Fiber`. -/
noncomputable def prodNorm {D_b D_f : ℕ} (x : BundleState D_b D_f) : ℝ :=
  Real.sqrt (prodNormSq x)

/-- Product `Base × Fiber` bundle action `(b, f) ↦ (P *ᵥ b, R *ᵥ f)`. -/
def bundleApply {D_b D_f : ℕ}
    (P : Matrix (Fin D_b) (Fin D_b) ℝ) (R : Matrix (Fin D_f) (Fin D_f) ℝ)
    (x : BundleState D_b D_f) : BundleState D_b D_f :=
  (P *ᵥ x.1, R *ᵥ x.2)

/-- Base-only projection discarding the fiber channel (`gamma_f = 0`): `(b, f) ↦ (P *ᵥ b, 0)`. -/
def baseOnlyApply {D_b D_f : ℕ}
    (P : Matrix (Fin D_b) (Fin D_b) ℝ)
    (x : BundleState D_b D_f) : BundleState D_b D_f :=
  (P *ᵥ x.1, 0)

/-- Diagonal base operator `diag(c₀, c₁, c₁, ...)` on `Fin D_b` (globally `κ`-contractive when
`|c₀|, |c₁| ≤ κ`; see `baseDiagPair_contractive`). -/
def baseDiagPair (D_b : ℕ) (c₀ c₁ : ℝ) : Matrix (Fin D_b) (Fin D_b) ℝ :=
  Matrix.diagonal fun i : Fin D_b => if i.val = 0 then c₀ else c₁

private lemma prodNormSq_nonneg {D_b D_f : ℕ} (x : BundleState D_b D_f) :
    0 ≤ prodNormSq x :=
  add_nonneg (dotProduct_self_nonneg x.1) (dotProduct_self_nonneg x.2)

private lemma prodNorm_zero_pair {D_b D_f : ℕ} :
    prodNorm ((0 : Fin D_b → ℝ), (0 : Fin D_f → ℝ)) = 0 := by
  simp [prodNorm, prodNormSq]

private lemma prodNorm_fst_zero {D_b D_f : ℕ} (f : Fin D_f → ℝ) :
    prodNorm ((0 : Fin D_b → ℝ), f) = euclidNorm f := by
  simp [prodNorm, prodNormSq, euclidNorm]

private lemma prodNorm_snd_zero {D_b D_f : ℕ} (b : Fin D_b → ℝ) :
    prodNorm (b, (0 : Fin D_f → ℝ)) = euclidNorm b := by
  simp [prodNorm, prodNormSq, euclidNorm]

private lemma baseDiagPair_contractive {D_b : ℕ} {c₀ c₁ κ : ℝ}
    (hc₀ : |c₀| ≤ κ) (hc₁ : |c₁| ≤ κ) (hκ : 0 ≤ κ) (v : Fin D_b → ℝ) :
    euclidNorm (baseDiagPair D_b c₀ c₁ *ᵥ v) ≤ κ * euclidNorm v := by
  have hsq : dotProduct (baseDiagPair D_b c₀ c₁ *ᵥ v) (baseDiagPair D_b c₀ c₁ *ᵥ v)
      ≤ κ ^ 2 * dotProduct v v := by
    simp only [baseDiagPair, Matrix.mulVec_diagonal, dotProduct, Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    have hcoeff : (if i.val = 0 then c₀ else c₁) ^ 2 ≤ κ ^ 2 := by
      split_ifs
      · nlinarith [sq_abs c₀, abs_nonneg c₀]
      · nlinarith [sq_abs c₁, abs_nonneg c₁]
    have hmul : (if i.val = 0 then c₀ else c₁) * v i * ((if i.val = 0 then c₀ else c₁) * v i)
        = (if i.val = 0 then c₀ else c₁) ^ 2 * (v i * v i) := by ring
    rw [hmul]
    exact mul_le_mul_of_nonneg_right hcoeff (mul_self_nonneg (v i))
  calc euclidNorm (baseDiagPair D_b c₀ c₁ *ᵥ v)
      = Real.sqrt (dotProduct (baseDiagPair D_b c₀ c₁ *ᵥ v) (baseDiagPair D_b c₀ c₁ *ᵥ v)) := rfl
    _ ≤ Real.sqrt (κ ^ 2 * dotProduct v v) := Real.sqrt_le_sqrt hsq
    _ = Real.sqrt (κ ^ 2) * Real.sqrt (dotProduct v v) := Real.sqrt_mul (sq_nonneg κ) _
    _ = κ * euclidNorm v := by rw [Real.sqrt_sq hκ]; rfl

/-- **THEOREM 1 (JOINT `Base × Fiber` PRODUCT SEPARATION & `MotherPrimitive` PLAQUETTE COMMUTATOR LAW).**
Establishes the structural separation between commuting/diagonal `Base_Only`, rigid `O(D)`, and the
product `FiberBundle` `(b, f) ↦ (P *ᵥ b, R *ᵥ f)`:
1. **(a) Hypothesis-free swapped-order commutator decomposition & diagonal base collapse:**
   for arbitrary `P_A, P_B`, `R_A, R_B`, and `x = (b, f)`,
   `prodNormSq (prodSub (bundleApply (P_A * P_B) (R_A * R_B) x) (bundleApply (P_B * P_A) (R_B * R_A) x)) = ‖(P_A * P_B - P_B * P_A) *ᵥ b‖² + ‖(R_A * R_B - R_B * R_A) *ᵥ f‖²`;
   hence BOTH `baseOnlyApply` AND fiber-trivial `bundleApply · 1` vanish on swapped orders iff
   `(P_A * P_B - P_B * P_A) *ᵥ b = 0`, collapsing identically for ALL diagonal base pairs
   `Matrix.diagonal d_A, Matrix.diagonal d_B`;
2. **(b) `Rigid_O(D)` contraction obstruction (single operator and arbitrary chain length):**
   any orthogonal `R ∈ O(D)` and any orthogonal chain `relChain R_fam w` preserves Euclidean distance
   identically, ruling out any contraction factor `κ < 1` on any distinct pair `s₁ ≠ s₂` at any depth;
3. **(c) Product `FiberBundle` operator-level contraction, orthogonal injectivity, fiber norm preservation & `MotherPrimitive` plaquette commutator identity:**
   for orthogonal `R, R_A, R_B ∈ O(D_f)`:
   - Pythagorean product distance split `prodNormSq = ‖P (x.1 - y.1)‖² + ‖x.2 - y.2‖²`;
   - for operator-level `κ`-contractive `P` (`∀ v, euclidNorm (P *ᵥ v) ≤ κ * euclidNorm v`),
     `prodNormSq (prodSub (bundleApply P R x) (bundleApply P R y)) ≤ κ ^ 2 * ‖x.1 - y.1‖² + ‖x.2 - y.2‖²`
     for ALL `x, y`, specializing on shared-fiber pairs `(s₁, f), (s₂, f)` to contraction by `κ`
     (strict `<` when `κ < 1` and `s₁ ≠ s₂`);
   - exact injectivity characterization (load-bearing `IsOrthogonal R`):
     `bundleApply P R x = bundleApply P R y ↔ P *ᵥ x.1 = P *ᵥ y.1 ∧ x.2 = y.2`, and fiber norm
     preservation `euclidNorm (R *ᵥ f) = euclidNorm f ∧ euclidNorm ((R_A * R_B) *ᵥ f) = euclidNorm f`;
   - plaquette holonomy `H_comm := (R_B * R_A)ᵀ * (R_A * R_B) ∈ O(D_f)` satisfies
     `E_mother(R_B * R_A) - E_mother(R_A * R_B) = holonomyCurvatureEnergy H_comm f = (1 / 2) * ‖(R_A * R_B - R_B * R_A) *ᵥ f‖² ≥ 0`
     (`> 0 ↔ (R_A * R_B) *ᵥ f ≠ (R_B * R_A) *ᵥ f`) and
     `holonomyMatrixEnergy H_comm = (1 / 2) * frobSq (R_A * R_B - R_B * R_A) ≥ 0`
     (`> 0 ↔ R_A * R_B ≠ R_B * R_A`);
4. **(d) Simultaneous realization with DISTINCT globally contractive base maps `P_A ≠ P_B` (`D_b ≥ 2`, `D_f ≥ 3`, `0 ≤ κ₁ < κ₂ < 1`):**
   on ONE synonym pair `x₁ = (e₀ + e₁, f₀)`, `x₂ = (e₀ - e₁, f₀)` (`‖x₁ - x₂‖ = 2`) and ONE swapped
   composite pair `Φ_AB = bundleApply (P_A * P_B) (R_A * R_B)`, `Φ_BA = bundleApply (P_B * P_A) (R_B * R_A)`
   (`R_A = gaugeRot12 D_f`, `R_B = gaugeRot01 D_f ∈ SO(D_f)`): `P_A ≠ P_B`, both globally `κ₂`-contractive,
   `baseOnlyApply` collapses swapped order to `0` on `x₁`, rigid `O(D_b)` keeps distance `2`, while
   `Φ_AB` simultaneously contracts `(x₁, x₂)` to `2 * (κ₁ * κ₂) < 2` (`0` at `κ₁ = 0`) AND separates
   `Φ_AB x₁` from `Φ_BA x₁` by `√2` with `MotherPrimitive.motherEnergy` gap `+1`. -/
theorem fiber_bundle_joint_abstraction_order_separation :
    -- (a) Hypothesis-free commutator decomposition & diagonal base order collapse
    ((∀ {D_b D_f : ℕ} (P_A P_B : Matrix (Fin D_b) (Fin D_b) ℝ)
        (R_A R_B : Matrix (Fin D_f) (Fin D_f) ℝ) (x : BundleState D_b D_f),
        prodNormSq (prodSub
          (bundleApply (P_A * P_B) (R_A * R_B) x)
          (bundleApply (P_B * P_A) (R_B * R_A) x))
          = dotProduct ((P_A * P_B - P_B * P_A) *ᵥ x.1) ((P_A * P_B - P_B * P_A) *ᵥ x.1)
            + dotProduct ((R_A * R_B - R_B * R_A) *ᵥ x.2) ((R_A * R_B - R_B * R_A) *ᵥ x.2) ∧
        (prodNorm (prodSub (baseOnlyApply (P_A * P_B) x) (baseOnlyApply (P_B * P_A) x)) = 0 ↔
          (P_A * P_B - P_B * P_A) *ᵥ x.1 = 0) ∧
        (prodNorm (prodSub
          (bundleApply (P_A * P_B) (1 : Matrix (Fin D_f) (Fin D_f) ℝ) x)
          (bundleApply (P_B * P_A) (1 : Matrix (Fin D_f) (Fin D_f) ℝ) x)) = 0 ↔
          (P_A * P_B - P_B * P_A) *ᵥ x.1 = 0)) ∧
     (∀ {D_b D_f : ℕ} (d_A d_B : Fin D_b → ℝ) (x : BundleState D_b D_f),
        prodNorm (prodSub
          (baseOnlyApply (Matrix.diagonal d_A * Matrix.diagonal d_B) x)
          (baseOnlyApply (Matrix.diagonal d_B * Matrix.diagonal d_A) x)) = 0 ∧
        prodNorm (prodSub
          (bundleApply (Matrix.diagonal d_A * Matrix.diagonal d_B) (1 : Matrix (Fin D_f) (Fin D_f) ℝ) x)
          (bundleApply (Matrix.diagonal d_B * Matrix.diagonal d_A) (1 : Matrix (Fin D_f) (Fin D_f) ℝ) x)) = 0)) ∧
    -- (b) Rigid O(D) contraction obstruction (single operator and arbitrary chain length)
    ((∀ {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal R →
        ∀ (s₁ s₂ : Fin D → ℝ),
          euclidNorm (R *ᵥ s₁ - R *ᵥ s₂) = euclidNorm (s₁ - s₂) ∧
          (s₁ ≠ s₂ → R *ᵥ s₁ ≠ R *ᵥ s₂ ∧ 0 < euclidNorm (R *ᵥ s₁ - R *ᵥ s₂) ∧
            ∀ κ : ℝ, κ < 1 → ¬ (euclidNorm (R *ᵥ s₁ - R *ᵥ s₂) ≤ κ * euclidNorm (s₁ - s₂)))) ∧
     (∀ {D : ℕ} {Tok : Type} (R_fam : Tok → Matrix (Fin D) (Fin D) ℝ),
        (∀ a, IsOrthogonal (R_fam a)) →
        ∀ (w : List Tok) (s₁ s₂ : Fin D → ℝ),
          euclidNorm (relChain R_fam w *ᵥ s₁ - relChain R_fam w *ᵥ s₂) = euclidNorm (s₁ - s₂) ∧
          (s₁ ≠ s₂ → ∀ κ : ℝ, κ < 1 →
            ¬ (euclidNorm (relChain R_fam w *ᵥ s₁ - relChain R_fam w *ᵥ s₂) ≤ κ * euclidNorm (s₁ - s₂))))) ∧
    -- (c) Product FiberBundle operator-level contraction, orthogonal injectivity & MotherPrimitive plaquette gap
    (∀ {D_b D_f : ℕ} (P P_A P_B : Matrix (Fin D_b) (Fin D_b) ℝ)
      (R R_A R_B : Matrix (Fin D_f) (Fin D_f) ℝ),
      IsOrthogonal R → IsOrthogonal R_A → IsOrthogonal R_B →
      (∀ x y : BundleState D_b D_f,
        prodNormSq (prodSub (bundleApply P R x) (bundleApply P R y))
          = dotProduct (P *ᵥ (x.1 - y.1)) (P *ᵥ (x.1 - y.1)) + dotProduct (x.2 - y.2) (x.2 - y.2) ∧
        (bundleApply P R x = bundleApply P R y ↔ P *ᵥ x.1 = P *ᵥ y.1 ∧ x.2 = y.2)) ∧
      (∀ (κ : ℝ), (∀ v : Fin D_b → ℝ, euclidNorm (P *ᵥ v) ≤ κ * euclidNorm v) →
        (∀ x y : BundleState D_b D_f,
          prodNormSq (prodSub (bundleApply P R x) (bundleApply P R y))
            ≤ κ ^ 2 * dotProduct (x.1 - y.1) (x.1 - y.1) + dotProduct (x.2 - y.2) (x.2 - y.2)) ∧
        (∀ (s₁ s₂ : Fin D_b → ℝ) (f : Fin D_f → ℝ),
          prodNorm (prodSub (bundleApply P R (s₁, f)) (bundleApply P R (s₂, f)))
            ≤ κ * prodNorm (prodSub (s₁, f) (s₂, f)) ∧
          (κ < 1 → s₁ ≠ s₂ →
            prodNorm (prodSub (bundleApply P R (s₁, f)) (bundleApply P R (s₂, f)))
              < prodNorm (prodSub (s₁, f) (s₂, f))))) ∧
      (∀ f₁ : Fin D_f → ℝ,
        euclidNorm (R *ᵥ f₁) = euclidNorm f₁ ∧
        euclidNorm ((R_A * R_B) *ᵥ f₁) = euclidNorm f₁) ∧
      (let H_comm := (R_B * R_A)ᵀ * (R_A * R_B)
       IsOrthogonal H_comm ∧
       holonomyMatrixEnergy H_comm = (1 / 2 : ℝ) * frobSq (R_A * R_B - R_B * R_A) ∧
       0 ≤ holonomyMatrixEnergy H_comm ∧
       (0 < holonomyMatrixEnergy H_comm ↔ R_A * R_B ≠ R_B * R_A) ∧
       (∀ (b : Fin D_b → ℝ) (f : Fin D_f → ℝ),
         let E_AB := motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_A * R_B))
             ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f)), embedRectToComplex (colVec f)]
         let E_BA := motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_B * R_A))
             ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f)), embedRectToComplex (colVec f)]
         E_BA - E_AB = holonomyCurvatureEnergy H_comm f ∧
         E_BA - E_AB
           = (1 / 2 : ℝ) * dotProduct ((R_A * R_B - R_B * R_A) *ᵥ f) ((R_A * R_B - R_B * R_A) *ᵥ f) ∧
         0 ≤ E_BA - E_AB ∧
         (0 < E_BA - E_AB ↔ (R_A * R_B) *ᵥ f ≠ (R_B * R_A) *ᵥ f) ∧
         (P_A * P_B = P_B * P_A →
           prodNorm (prodSub
             (bundleApply (P_A * P_B) (R_A * R_B) (b, f))
             (bundleApply (P_B * P_A) (R_B * R_A) (b, f)))
             = euclidNorm ((R_A * R_B - R_B * R_A) *ᵥ f))))) ∧
    -- (d) Simultaneous realization with DISTINCT globally contractive P_A ≠ P_B on ONE state pair
    (∀ (D_b D_f : ℕ) (hDb : 2 ≤ D_b) (hDf : 3 ≤ D_f) (κ₁ κ₂ : ℝ),
      0 ≤ κ₁ → κ₁ < κ₂ → κ₂ < 1 →
      let e0b : Fin D_b → ℝ := Pi.single (⟨0, by omega⟩ : Fin D_b) 1
      let e1b : Fin D_b → ℝ := Pi.single (⟨1, by omega⟩ : Fin D_b) 1
      let s₁ : Fin D_b → ℝ := e0b + e1b
      let s₂ : Fin D_b → ℝ := e0b - e1b
      let P_A := baseDiagPair D_b κ₂ κ₁
      let P_B := baseDiagPair D_b κ₁ κ₂
      let R_A := gaugeRot12 D_f
      let R_B := gaugeRot01 D_f
      let f₀ : Fin D_f → ℝ := Pi.single (⟨0, by omega⟩ : Fin D_f) 1
      let x₁ : BundleState D_b D_f := (s₁, f₀)
      let x₂ : BundleState D_b D_f := (s₂, f₀)
      P_A ≠ P_B ∧
      (∀ v : Fin D_b → ℝ, euclidNorm (P_A *ᵥ v) ≤ κ₂ * euclidNorm v) ∧
      (∀ v : Fin D_b → ℝ, euclidNorm (P_B *ᵥ v) ≤ κ₂ * euclidNorm v) ∧
      IsOrthogonal R_A ∧ R_A.det = 1 ∧
      IsOrthogonal R_B ∧ R_B.det = 1 ∧
      prodNorm (prodSub x₁ x₂) = 2 ∧
      (∀ Q : Matrix (Fin D_b) (Fin D_b) ℝ, IsOrthogonal Q →
        euclidNorm (Q *ᵥ s₁ - Q *ᵥ s₂) = 2) ∧
      prodNorm (prodSub (baseOnlyApply (P_A * P_B) x₁) (baseOnlyApply (P_B * P_A) x₁)) = 0 ∧
      prodNorm (prodSub
        (bundleApply (P_A * P_B) (R_A * R_B) x₁)
        (bundleApply (P_A * P_B) (R_A * R_B) x₂)) = 2 * (κ₁ * κ₂) ∧
      prodNorm (prodSub
        (bundleApply (P_A * P_B) (R_A * R_B) x₁)
        (bundleApply (P_A * P_B) (R_A * R_B) x₂)) < 2 ∧
      prodNorm (prodSub
        (bundleApply (P_A * P_B) (R_A * R_B) x₁)
        (bundleApply (P_B * P_A) (R_B * R_A) x₁)) = Real.sqrt 2 ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_B * R_A))
          ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)]
        - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_A * R_B))
            ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)] = 1) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩
  · -- (a1) Hypothesis-free commutator decomposition
    intro D_b D_f P_A P_B R_A R_B x
    refine ⟨?_, ?_, ?_⟩
    · unfold prodNormSq prodSub bundleApply
      dsimp only
      rw [← Matrix.sub_mulVec, ← Matrix.sub_mulVec]
    · unfold prodSub baseOnlyApply
      dsimp only
      rw [sub_self, prodNorm_snd_zero, ← Matrix.sub_mulVec, euclidNorm_eq_zero_iff]
    · unfold prodSub bundleApply
      dsimp only
      rw [sub_self, prodNorm_snd_zero, ← Matrix.sub_mulVec, euclidNorm_eq_zero_iff]
  · -- (a2) Diagonal base order collapse (both baseOnlyApply and fiber-trivial bundleApply)
    intro D_b D_f d_A d_B x
    have hcomm : Matrix.diagonal d_A * Matrix.diagonal d_B = Matrix.diagonal d_B * Matrix.diagonal d_A := by
      rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_mul_diagonal]
      congr 1; ext i; exact mul_comm (d_A i) (d_B i)
    rw [hcomm]
    exact ⟨by simp [prodSub, prodNorm_zero_pair], by simp [prodSub, prodNorm_zero_pair]⟩
  · -- (b1) Rigid O(D) contraction obstruction (single operator)
    intro D R hR s₁ s₂
    have hiso : euclidNorm (R *ᵥ s₁ - R *ᵥ s₂) = euclidNorm (s₁ - s₂) := by
      rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm hR.1]
    refine ⟨hiso, fun hne => ?_⟩
    have hpos : 0 < euclidNorm (s₁ - s₂) := (euclidNorm_pos_iff _).mpr (sub_ne_zero.mpr hne)
    have hposR : 0 < euclidNorm (R *ᵥ s₁ - R *ᵥ s₂) := by rwa [hiso]
    have hneR : R *ᵥ s₁ ≠ R *ᵥ s₂ := sub_ne_zero.mp ((euclidNorm_pos_iff _).mp hposR)
    refine ⟨hneR, hposR, fun κ hκ hle => ?_⟩
    rw [hiso] at hle
    nlinarith
  · -- (b2) Rigid O(D) contraction obstruction (arbitrary chain length relChain)
    intro D Tok R_fam hRf w s₁ s₂
    have hchain : (relChain R_fam w)ᵀ * relChain R_fam w = 1 :=
      relChain_orth R_fam (fun a => (hRf a).1) w
    have hiso_w : euclidNorm (relChain R_fam w *ᵥ s₁ - relChain R_fam w *ᵥ s₂) = euclidNorm (s₁ - s₂) := by
      rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm hchain]
    refine ⟨hiso_w, fun hne κ hκ hle => ?_⟩
    have hpos : 0 < euclidNorm (s₁ - s₂) := (euclidNorm_pos_iff _).mpr (sub_ne_zero.mpr hne)
    rw [hiso_w] at hle
    nlinarith
  · -- (c) Product FiberBundle
    intro D_b D_f P P_A P_B R R_A R_B hR hRA hRB
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro x y
      refine ⟨?_, ?_⟩
      · unfold prodNormSq prodSub bundleApply
        simp only [← Matrix.mulVec_sub]
        rw [orth_preserves_dotProduct hR.1]
      · constructor
        · intro heq
          have h1 : P *ᵥ x.1 = P *ᵥ y.1 := congrArg Prod.fst heq
          have h2 : R *ᵥ x.2 = R *ᵥ y.2 := congrArg Prod.snd heq
          have hx2 : x.2 = y.2 := by
            calc x.2 = (Rᵀ * R) *ᵥ x.2 := by rw [hR.1, Matrix.one_mulVec]
              _ = Rᵀ *ᵥ (R *ᵥ x.2) := (Matrix.mulVec_mulVec x.2 Rᵀ R).symm
              _ = Rᵀ *ᵥ (R *ᵥ y.2) := by rw [h2]
              _ = (Rᵀ * R) *ᵥ y.2 := Matrix.mulVec_mulVec y.2 Rᵀ R
              _ = y.2 := by rw [hR.1, Matrix.one_mulVec]
          exact ⟨h1, hx2⟩
        · rintro ⟨h1, h2⟩
          simp [bundleApply, h1, h2]
    · intro κ hPcon
      have hsq_all : ∀ x y : BundleState D_b D_f,
          prodNormSq (prodSub (bundleApply P R x) (bundleApply P R y))
            ≤ κ ^ 2 * dotProduct (x.1 - y.1) (x.1 - y.1) + dotProduct (x.2 - y.2) (x.2 - y.2) := by
        intro x y
        unfold prodNormSq prodSub bundleApply
        dsimp only
        rw [← Matrix.mulVec_sub, ← Matrix.mulVec_sub, orth_preserves_dotProduct hR.1]
        have hle := hPcon (x.1 - y.1)
        have hsq : euclidNorm (P *ᵥ (x.1 - y.1)) ^ 2 ≤ (κ * euclidNorm (x.1 - y.1)) ^ 2 :=
          pow_le_pow_left₀ (euclidNorm_nonneg _) hle 2
        rw [euclidNorm_sq, mul_pow, euclidNorm_sq] at hsq
        linarith
      refine ⟨hsq_all, fun s₁ s₂ f => ?_⟩
      have hLHS : prodNorm (prodSub (bundleApply P R (s₁, f)) (bundleApply P R (s₂, f)))
          = euclidNorm (P *ᵥ (s₁ - s₂)) := by
        unfold prodSub bundleApply
        dsimp only
        rw [sub_self, prodNorm_snd_zero, ← Matrix.mulVec_sub]
      have hRHS : prodNorm (prodSub (s₁, f) (s₂, f)) = euclidNorm (s₁ - s₂) := by
        unfold prodSub
        dsimp only
        rw [sub_self, prodNorm_snd_zero]
      have hle_sh : prodNorm (prodSub (bundleApply P R (s₁, f)) (bundleApply P R (s₂, f)))
          ≤ κ * prodNorm (prodSub (s₁, f) (s₂, f)) := by
        rw [hLHS, hRHS]
        exact hPcon (s₁ - s₂)
      refine ⟨hle_sh, fun hκlt hne => ?_⟩
      have hpos : 0 < prodNorm (prodSub (s₁, f) (s₂, f)) := by
        rw [hRHS]; exact (euclidNorm_pos_iff _).mpr (sub_ne_zero.mpr hne)
      nlinarith
    · intro f₁
      exact ⟨orth_preserves_euclidNorm hR.1 f₁, orth_preserves_euclidNorm (orth_mul hRA.1 hRB.1) f₁⟩
    · dsimp only
      have hAB : IsOrthogonal (R_A * R_B) := isOrthogonal_mul hRA hRB
      have hBA : IsOrthogonal (R_B * R_A) := isOrthogonal_mul hRB hRA
      have hmat_id := orth_pair_holonomy_energy_identities hAB hBA 0
      refine ⟨hmat_id.1, hmat_id.2.2.2.2.2, ?_, ?_, fun b f => ?_⟩
      · rw [hmat_id.2.2.2.2.2]; exact mul_nonneg (by norm_num) (frobSq_nonneg _)
      · rw [hmat_id.2.2.2.2.2, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
          frobSq_pos_iff, sub_ne_zero]
      · have hvec_id := orth_pair_holonomy_energy_identities hAB hBA f
        have hgap_eq : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_B * R_A))
              ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f)), embedRectToComplex (colVec f)]
            - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_A * R_B))
                ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f)), embedRectToComplex (colVec f)]
            = (1 / 2 : ℝ) * dotProduct ((R_A * R_B - R_B * R_A) *ᵥ f) ((R_A * R_B - R_B * R_A) *ᵥ f) := by
          rw [hvec_id.2.2.2.1, hvec_id.2.2.1, Matrix.sub_mulVec]
        refine ⟨hvec_id.2.2.2.1, hgap_eq, ?_, ?_, fun hcomm => ?_⟩
        · rw [hgap_eq]; exact mul_nonneg (by norm_num) (dotProduct_self_nonneg _)
        · rw [hgap_eq, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
            dotProduct_self_pos_iff, Matrix.sub_mulVec, sub_ne_zero]
        · unfold prodSub bundleApply
          dsimp only
          rw [hcomm, sub_self, prodNorm_fst_zero, Matrix.sub_mulVec]
  · -- (d) Simultaneous constructive realization with DISTINCT globally contractive P_A ≠ P_B
    intro D_b D_f hDb hDf κ₁ κ₂ hκ₁_nn hκ₁₂ hκ₂_lt
    dsimp only
    set i0b : Fin D_b := ⟨0, by omega⟩
    set i1b : Fin D_b := ⟨1, by omega⟩
    have h01b : i0b ≠ i1b := by intro h; have := congrArg Fin.val h; simp [i0b, i1b] at this
    set e0b : Fin D_b → ℝ := Pi.single i0b 1
    set e1b : Fin D_b → ℝ := Pi.single i1b 1
    set s₁ : Fin D_b → ℝ := e0b + e1b
    set s₂ : Fin D_b → ℝ := e0b - e1b
    set P_A := baseDiagPair D_b κ₂ κ₁
    set P_B := baseDiagPair D_b κ₁ κ₂
    set R_A := gaugeRot12 D_f
    set R_B := gaugeRot01 D_f
    set f₀ : Fin D_f → ℝ := Pi.single (⟨0, by omega⟩ : Fin D_f) 1
    set x₁ : BundleState D_b D_f := (s₁, f₀)
    set x₂ : BundleState D_b D_f := (s₂, f₀)
    have hκ₂_nn : 0 ≤ κ₂ := le_of_lt (lt_of_le_of_lt hκ₁_nn hκ₁₂)
    have hPA_ne_PB : P_A ≠ P_B := by
      intro heq
      have h00 := congrArg (fun M : Matrix (Fin D_b) (Fin D_b) ℝ => M i0b i0b) heq
      simp [P_A, P_B, baseDiagPair, i0b] at h00
      linarith
    have hPA_con : ∀ v : Fin D_b → ℝ, euclidNorm (P_A *ᵥ v) ≤ κ₂ * euclidNorm v :=
      baseDiagPair_contractive (by rw [abs_of_nonneg hκ₂_nn]) (by rw [abs_of_nonneg hκ₁_nn]; exact le_of_lt hκ₁₂) hκ₂_nn
    have hPB_con : ∀ v : Fin D_b → ℝ, euclidNorm (P_B *ᵥ v) ≤ κ₂ * euclidNorm v :=
      baseDiagPair_contractive (by rw [abs_of_nonneg hκ₁_nn]; exact le_of_lt hκ₁₂) (by rw [abs_of_nonneg hκ₂_nn]) hκ₂_nn
    have hPAB_eq : P_A * P_B = (κ₁ * κ₂) • (1 : Matrix (Fin D_b) (Fin D_b) ℝ) := by
      ext i j
      simp only [P_A, P_B, baseDiagPair, Matrix.diagonal_mul_diagonal, Matrix.diagonal_apply,
        Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
      by_cases hij : i = j
      · subst hij
        by_cases h0 : i.val = 0
        · simp [h0]; ring
        · simp [h0]
      · simp [hij]
    have hPBA_eq : P_B * P_A = (κ₁ * κ₂) • (1 : Matrix (Fin D_b) (Fin D_b) ℝ) := by
      ext i j
      simp only [P_A, P_B, baseDiagPair, Matrix.diagonal_mul_diagonal, Matrix.diagonal_apply,
        Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
      by_cases hij : i = j
      · subst hij
        by_cases h0 : i.val = 0
        · simp [h0]
        · simp [h0]; ring
      · simp [hij]
    have hPcomm : P_A * P_B = P_B * P_A := hPAB_eq.trans hPBA_eq.symm
    have hproc := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 D_f hDf
    have hRB : IsOrthogonal R_B := hproc.1
    have hRB_det : R_B.det = 1 := hproc.2.1
    have hRA : IsOrthogonal R_A := hproc.2.2.1
    have hRA_det : R_A.det = 1 := hproc.2.2.2.1
    have hsep_f : euclidNorm ((R_A * R_B) *ᵥ f₀ - (R_B * R_A) *ᵥ f₀) = Real.sqrt 2 :=
      hproc.2.2.2.2.2.2.1
    have he1_norm : euclidNorm e1b = 1 := by
      unfold euclidNorm dotProduct
      rw [Finset.sum_eq_single i1b]
      · simp [e1b]
      · intro j _ hj; simp [e1b, Pi.single_eq_of_ne hj]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    have hs_sub : s₁ - s₂ = (2 : ℝ) • e1b := by
      ext j; simp [s₁, s₂]; ring
    have hs_norm : euclidNorm (s₁ - s₂) = 2 := by
      rw [hs_sub, euclidNorm_smul, he1_norm]; norm_num
    have hx_dist : prodNorm (prodSub x₁ x₂) = 2 := by
      unfold prodSub x₁ x₂
      dsimp only
      rw [sub_self, prodNorm_snd_zero, hs_norm]
    have hbo_col : prodNorm (prodSub (baseOnlyApply (P_A * P_B) x₁) (baseOnlyApply (P_B * P_A) x₁)) = 0 := by
      rw [hPcomm]; simp [prodSub, prodNorm_zero_pair]
    have hcon_exact : prodNorm (prodSub
        (bundleApply (P_A * P_B) (R_A * R_B) x₁)
        (bundleApply (P_A * P_B) (R_A * R_B) x₂)) = 2 * (κ₁ * κ₂) := by
      unfold prodSub bundleApply x₁ x₂
      dsimp only
      rw [sub_self, prodNorm_snd_zero, ← Matrix.mulVec_sub, hPAB_eq, Matrix.smul_mulVec,
        Matrix.one_mulVec, euclidNorm_smul, hs_norm, abs_of_nonneg (mul_nonneg hκ₁_nn hκ₂_nn)]
      ring
    have hprod_lt1 : κ₁ * κ₂ < 1 := by nlinarith
    have hord_exact : prodNorm (prodSub
        (bundleApply (P_A * P_B) (R_A * R_B) x₁)
        (bundleApply (P_B * P_A) (R_B * R_A) x₁)) = Real.sqrt 2 := by
      unfold prodSub bundleApply x₁
      dsimp only
      rw [hPcomm, sub_self, prodNorm_fst_zero, hsep_f]
    have hE_gap : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_B * R_A))
          ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)]
        - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_A * R_B))
            ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)] = 1 := by
      have hid := orth_pair_holonomy_energy_identities (isOrthogonal_mul hRA hRB) (isOrthogonal_mul hRB hRA) f₀
      rw [hid.2.2.2.1, hid.2.2.1, ← euclidNorm_sq, hsep_f]
      have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
      linarith
    have hrigid : ∀ Q : Matrix (Fin D_b) (Fin D_b) ℝ, IsOrthogonal Q →
        euclidNorm (Q *ᵥ s₁ - Q *ᵥ s₂) = 2 := fun Q hQ => by
      rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm hQ.1, hs_norm]
    exact ⟨hPA_ne_PB, hPA_con, hPB_con, hRA, hRA_det, hRB, hRB_det, hx_dist, hrigid, hbo_col,
      hcon_exact, by linarith, hord_exact, hE_gap⟩

end FiberBundleProductSeparation

/-! ============================================================================
    SECTION 2 — CONTEXT-INDEXED ORTHOGONAL TRANSPORT HOLONOMY SEPARATION
    ============================================================================ -/

section CurvedGaugeHolonomy

/-- Proper planar rotation by angle `θ` in the `(0, 1)` coordinate plane embedded in `SO(D)`
(`D ≥ 2`). -/
noncomputable def rotBlock01 (D : ℕ) (θ : ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun i j =>
    if i.val = 0 ∧ j.val = 0 then Real.cos θ
    else if i.val = 0 ∧ j.val = 1 then -Real.sin θ
    else if i.val = 1 ∧ j.val = 0 then Real.sin θ
    else if i.val = 1 ∧ j.val = 1 then Real.cos θ
    else if 2 ≤ i.val ∧ i = j then 1
    else 0

private lemma exists_orth_map_eq_norm {D : ℕ} (u y : Fin D → ℝ)
    (hnorm : dotProduct y y = dotProduct u u) :
    ∃ Q : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal Q ∧ Q *ᵥ u = y := by
  by_cases huy : u = y
  · exact ⟨1, isOrthogonal_one, by rw [Matrix.one_mulVec, huy]⟩
  · set v : Fin D → ℝ := u - y
    have hv_ne : v ≠ 0 := sub_ne_zero.mpr huy
    have hv_pos : 0 < dotProduct v v := (dotProduct_self_pos_iff v).mpr hv_ne
    let Q : Matrix (Fin D) (Fin D) ℝ := 1 - (2 / dotProduct v v) • Matrix.vecMulVec v v
    have hQsym : Qᵀ = Q := by
      ext i j
      simp [Q, Matrix.transpose_apply, Matrix.one_apply, Matrix.vecMulVec_apply, eq_comm, mul_comm]
    have hQmul : Q * Q = 1 := by
      have hvv : Matrix.vecMulVec v v * Matrix.vecMulVec v v = (dotProduct v v) • Matrix.vecMulVec v v := by
        ext i j
        simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.smul_apply, smul_eq_mul, dotProduct]
        have hpt : ∀ k : Fin D, v i * v k * (v k * v j) = (v k * v k) * (v i * v j) := fun k => by ring
        simp_rw [hpt, ← Finset.sum_mul]
      have h1 : Q * Q = 1 - (2 / dotProduct v v) • Matrix.vecMulVec v v
          - (2 / dotProduct v v) •
              (Matrix.vecMulVec v v - (2 / dotProduct v v) • (Matrix.vecMulVec v v * Matrix.vecMulVec v v)) := by
        dsimp only [Q]
        rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.one_mul, Matrix.smul_mul,
          Matrix.mul_sub, Matrix.mul_one, Matrix.mul_smul]
      rw [h1, hvv]
      ext i j
      simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
      field_simp [hv_pos.ne']
      ring
    have hQorth : IsOrthogonal Q := ⟨by rw [hQsym]; exact hQmul, by rw [hQsym]; exact hQmul⟩
    have hvu : 2 * dotProduct v u = dotProduct v v := by
      have h1 : dotProduct v v = dotProduct u u - 2 * dotProduct u y + dotProduct y y := by
        dsimp only [v]
        rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, dotProduct_comm y u]
        ring
      have h2 : dotProduct v u = dotProduct u u - dotProduct y u := by
        dsimp only [v]; rw [sub_dotProduct]
      rw [h1, h2, hnorm, dotProduct_comm y u]
      ring
    have hQu : Q *ᵥ u = y := by
      have hvm : Matrix.vecMulVec v v *ᵥ u = (dotProduct v u) • v := by
        ext i
        simp only [Matrix.mulVec, dotProduct, Matrix.vecMulVec_apply, Pi.smul_apply, smul_eq_mul]
        rw [Finset.sum_mul]
        exact Finset.sum_congr rfl fun j _ => by ring
      dsimp only [Q]
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, hvm, smul_smul]
      have hcoeff : (2 / dotProduct v v) * dotProduct v u = 1 := by
        field_simp [hv_pos.ne']
        linarith
      rw [hcoeff, one_smul]
      ext i; simp [v]
    exact ⟨Q, hQorth, hQu⟩

private lemma spherical_static_minimax_floor {D : ℕ} {w y₁ y₂ : Fin D → ℝ}
    (hw : dotProduct w w = 1) (hy₁ : dotProduct y₁ y₁ = 1) (hy₂ : dotProduct y₂ y₂ = 1) :
    let c := dotProduct y₁ y₂
    0 ≤ (1 + c) / 2 ∧
    Real.sqrt ((1 + c) / 2) ≤ 1 ∧
    Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2)))
      ≤ max (euclidNorm (w - y₁)) (euclidNorm (w - y₂)) ∧
    2 * (1 - Real.sqrt ((1 + c) / 2)) - (euclidNorm (y₁ - y₂) / 2) ^ 2
      = (1 - Real.sqrt ((1 + c) / 2)) ^ 2 ∧
    (y₁ ≠ y₂ → euclidNorm (y₁ - y₂) / 2 < Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2)))) := by
  dsimp only
  set c := dotProduct y₁ y₂
  have hc_sq : c ^ 2 ≤ 1 := by
    have hcs := dotProduct_cauchy_schwarz_sq y₁ y₂
    rw [hy₁, hy₂, mul_one] at hcs
    exact hcs
  have hc_ge : -1 ≤ c := by nlinarith
  have hc_le : c ≤ 1 := by nlinarith
  have hhalf_nn : 0 ≤ (1 + c) / 2 := by linarith
  have hhalf_le1 : (1 + c) / 2 ≤ 1 := by linarith
  set t := Real.sqrt ((1 + c) / 2)
  have ht_nn : 0 ≤ t := Real.sqrt_nonneg _
  have ht_sq : t ^ 2 = (1 + c) / 2 := Real.sq_sqrt hhalf_nn
  have ht_le1 : t ≤ 1 := by
    calc t = Real.sqrt ((1 + c) / 2) := rfl
      _ ≤ Real.sqrt 1 := Real.sqrt_le_sqrt hhalf_le1
      _ = 1 := Real.sqrt_one
  have hz_dot : dotProduct (y₁ + y₂) (y₁ + y₂) = 2 * (1 + c) := by
    rw [dotProduct_add, add_dotProduct, add_dotProduct, hy₁, hy₂, dotProduct_comm y₂ y₁]
    dsimp only [c]; ring
  have hcs_w : (dotProduct w y₁ + dotProduct w y₂) ^ 2 ≤ 2 * (1 + c) := by
    have h := dotProduct_cauchy_schwarz_sq w (y₁ + y₂)
    rw [hw, one_mul, hz_dot, dotProduct_add] at h
    exact h
  have hsum_le : dotProduct w y₁ + dotProduct w y₂ ≤ 2 * t := by
    have h2t_sq : (2 * t) ^ 2 = 2 * (1 + c) := by
      rw [mul_pow, ht_sq]; ring
    nlinarith [ht_nn]
  have hmin_le : min (dotProduct w y₁) (dotProduct w y₂) ≤ t := by
    have h1 := min_le_left (dotProduct w y₁) (dotProduct w y₂)
    have h2 := min_le_right (dotProduct w y₁) (dotProduct w y₂)
    linarith
  have hd1_sq : euclidNorm (w - y₁) ^ 2 = 2 - 2 * dotProduct w y₁ := by
    rw [euclidNorm_sq, dotProduct_sub_self_orth (hw.trans hy₁.symm), hw]
    ring
  have hd2_sq : euclidNorm (w - y₂) ^ 2 = 2 - 2 * dotProduct w y₂ := by
    rw [euclidNorm_sq, dotProduct_sub_self_orth (hw.trans hy₂.symm), hw]
    ring
  have hmax_sq_ge : 2 * (1 - t) ≤ (max (euclidNorm (w - y₁)) (euclidNorm (w - y₂))) ^ 2 := by
    rcases le_total (dotProduct w y₁) (dotProduct w y₂) with h12 | h21
    · rw [min_eq_left h12] at hmin_le
      have hle : euclidNorm (w - y₁) ≤ max (euclidNorm (w - y₁)) (euclidNorm (w - y₂)) := le_max_left _ _
      have hsq : euclidNorm (w - y₁) ^ 2 ≤ (max (euclidNorm (w - y₁)) (euclidNorm (w - y₂))) ^ 2 :=
        pow_le_pow_left₀ (euclidNorm_nonneg _) hle 2
      linarith
    · rw [min_eq_right h21] at hmin_le
      have hle : euclidNorm (w - y₂) ≤ max (euclidNorm (w - y₁)) (euclidNorm (w - y₂)) := le_max_right _ _
      have hsq : euclidNorm (w - y₂) ^ 2 ≤ (max (euclidNorm (w - y₁)) (euclidNorm (w - y₂))) ^ 2 :=
        pow_le_pow_left₀ (euclidNorm_nonneg _) hle 2
      linarith
  have hmax_ge : Real.sqrt (2 * (1 - t)) ≤ max (euclidNorm (w - y₁)) (euclidNorm (w - y₂)) := by
    have hmax_nn : 0 ≤ max (euclidNorm (w - y₁)) (euclidNorm (w - y₂)) :=
      le_trans (euclidNorm_nonneg _) (le_max_left _ _)
    calc Real.sqrt (2 * (1 - t))
        ≤ Real.sqrt ((max (euclidNorm (w - y₁)) (euclidNorm (w - y₂))) ^ 2) := Real.sqrt_le_sqrt hmax_sq_ge
      _ = max (euclidNorm (w - y₁)) (euclidNorm (w - y₂)) := Real.sqrt_sq hmax_nn
  have hy_chord_sq : (euclidNorm (y₁ - y₂) / 2) ^ 2 = (1 - c) / 2 := by
    rw [div_pow, euclidNorm_sq, dotProduct_sub_self_orth (hy₁.trans hy₂.symm), hy₁]
    dsimp only [c]; ring
  have hexcess : 2 * (1 - t) - (euclidNorm (y₁ - y₂) / 2) ^ 2 = (1 - t) ^ 2 := by
    rw [hy_chord_sq]
    linarith [ht_sq]
  refine ⟨hhalf_nn, ht_le1, hmax_ge, hexcess, fun hne => ?_⟩
  have hpos_dist : 0 < dotProduct (y₁ - y₂) (y₁ - y₂) :=
    (dotProduct_self_pos_iff _).mpr (sub_ne_zero.mpr hne)
  have hc_lt1 : c < 1 := by
    have hd := dotProduct_sub_self_orth (hy₁.trans hy₂.symm)
    rw [hy₁] at hd
    linarith
  have ht_lt1 : t < 1 := by
    have hlt_sq : t ^ 2 < 1 := by linarith [ht_sq]
    nlinarith [ht_nn]
  have hsq_lt : (euclidNorm (y₁ - y₂) / 2) ^ 2 < 2 * (1 - t) := by
    have hpos_ex : 0 < (1 - t) ^ 2 := sq_pos_of_pos (by linarith)
    linarith
  have hch_nn : 0 ≤ euclidNorm (y₁ - y₂) / 2 := div_nonneg (euclidNorm_nonneg _) (by norm_num)
  calc euclidNorm (y₁ - y₂) / 2
      = Real.sqrt ((euclidNorm (y₁ - y₂) / 2) ^ 2) := (Real.sqrt_sq hch_nn).symm
    _ < Real.sqrt (2 * (1 - t)) := Real.sqrt_lt_sqrt (sq_nonneg _) hsq_lt

private lemma spherical_static_minimax_attained {D : ℕ} {u y₁ y₂ : Fin D → ℝ}
    (hu : dotProduct u u = 1) (hy₁ : dotProduct y₁ y₁ = 1) (hy₂ : dotProduct y₂ y₂ = 1)
    (hsum_ne : y₁ + y₂ ≠ 0) :
    ∃ R_star : Matrix (Fin D) (Fin D) ℝ,
      IsOrthogonal R_star ∧
      max (euclidNorm (R_star *ᵥ u - y₁)) (euclidNorm (R_star *ᵥ u - y₂))
        = Real.sqrt (2 * (1 - Real.sqrt ((1 + dotProduct y₁ y₂) / 2))) := by
  set c := dotProduct y₁ y₂
  have hz_dot : dotProduct (y₁ + y₂) (y₁ + y₂) = 2 * (1 + c) := by
    rw [dotProduct_add, add_dotProduct, add_dotProduct, hy₁, hy₂, dotProduct_comm y₂ y₁]
    dsimp only [c]; ring
  have hz_pos : 0 < dotProduct (y₁ + y₂) (y₁ + y₂) :=
    (dotProduct_self_pos_iff _).mpr hsum_ne
  have hnorm_pos : 0 < euclidNorm (y₁ + y₂) := (euclidNorm_pos_iff _).mpr hsum_ne
  set w : Fin D → ℝ := (1 / euclidNorm (y₁ + y₂)) • (y₁ + y₂)
  have hw_dot : dotProduct w w = 1 := by
    dsimp only [w]
    rw [dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, ← euclidNorm_sq]
    field_simp [hnorm_pos.ne']
  have h1c_pos : 0 < 1 + c := by linarith
  have ht_pos : 0 < Real.sqrt ((1 + c) / 2) := Real.sqrt_pos.mpr (by linarith)
  have htsq : Real.sqrt ((1 + c) / 2) ^ 2 = (1 + c) / 2 := Real.sq_sqrt (by linarith)
  have hnorm_eq : euclidNorm (y₁ + y₂) = 2 * Real.sqrt ((1 + c) / 2) := by
    have hsq : euclidNorm (y₁ + y₂) ^ 2 = (2 * Real.sqrt ((1 + c) / 2)) ^ 2 := by
      rw [euclidNorm_sq, hz_dot, mul_pow, htsq]; ring
    have hsub : (euclidNorm (y₁ + y₂) - 2 * Real.sqrt ((1 + c) / 2))
        * (euclidNorm (y₁ + y₂) + 2 * Real.sqrt ((1 + c) / 2)) = 0 := by linarith
    rcases mul_eq_zero.mp hsub with h | h <;> linarith
  have hwy1 : dotProduct w y₁ = Real.sqrt ((1 + c) / 2) := by
    dsimp only [w]
    rw [smul_dotProduct, add_dotProduct, hy₁, dotProduct_comm y₂ y₁, hnorm_eq]
    change (1 / (2 * Real.sqrt ((1 + c) / 2))) * (1 + c) = Real.sqrt ((1 + c) / 2)
    field_simp [ht_pos.ne']
    linarith
  have hwy2 : dotProduct w y₂ = Real.sqrt ((1 + c) / 2) := by
    dsimp only [w]
    rw [smul_dotProduct, add_dotProduct, hy₂, hnorm_eq]
    change (1 / (2 * Real.sqrt ((1 + c) / 2))) * (c + 1) = Real.sqrt ((1 + c) / 2)
    field_simp [ht_pos.ne']
    linarith
  obtain ⟨R_star, hR_orth, hRu⟩ := exists_orth_map_eq_norm u w (hw_dot.trans hu.symm)
  have hd1 : euclidNorm (w - y₁) = Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2))) := by
    unfold euclidNorm
    rw [dotProduct_sub_self_orth (hw_dot.trans hy₁.symm), hw_dot, hwy1]
  have hd2 : euclidNorm (w - y₂) = Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2))) := by
    unfold euclidNorm
    rw [dotProduct_sub_self_orth (hw_dot.trans hy₂.symm), hw_dot, hwy2]
  refine ⟨R_star, hR_orth, ?_⟩
  rw [hRu, hd1, hd2, max_self]

private lemma rotBlock01_orth {D : ℕ} (hD : 2 ≤ D) (θ : ℝ) :
    IsOrthogonal (rotBlock01 D θ) := by
  rw [isOrthogonal_iff_transpose_mul_self]
  ext i j
  rw [Matrix.mul_apply, Matrix.one_apply]
  have hi_cases : i.val = 0 ∨ i.val = 1 ∨ 2 ≤ i.val := by omega
  rcases hi_cases with h0 | h1 | h2
  · set k0 : Fin D := ⟨0, by omega⟩
    set k1 : Fin D := ⟨1, by omega⟩
    have h01 : k0 ≠ k1 := by intro h; have := congrArg Fin.val h; simp [k0, k1] at this
    have hsum : ∑ k : Fin D, (rotBlock01 D θ)ᵀ i k * rotBlock01 D θ k j
        = ∑ k ∈ ({k0, k1} : Finset (Fin D)), (rotBlock01 D θ)ᵀ i k * rotBlock01 D θ k j := by
      symm
      refine Finset.sum_subset (Finset.subset_univ _) fun k _ hk => ?_
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
      have hk0 : k.val ≠ 0 := fun hv => hk.1 (Fin.ext hv)
      have hk1 : k.val ≠ 1 := fun hv => hk.2 (Fin.ext hv)
      have hki : k ≠ i := fun heq => by subst heq; exact hk0 h0
      simp [Matrix.transpose_apply, rotBlock01, hk0, hk1, hki]
    rw [hsum, Finset.sum_pair h01]
    have hj_cases : j.val = 0 ∨ j.val = 1 ∨ 2 ≤ j.val := by omega
    rcases hj_cases with hj0 | hj1 | hj2
    · have hij : i = j := Fin.ext (by omega)
      simp only [Matrix.transpose_apply, rotBlock01, Matrix.of_apply, k0, k1, hj0, hij,
        ↓reduceIte, zero_ne_one, one_ne_zero, false_and, and_self]
      nlinarith [Real.cos_sq_add_sin_sq θ]
    · have hij : i ≠ j := fun h => by have := congrArg Fin.val h; omega
      simp only [Matrix.transpose_apply, rotBlock01, Matrix.of_apply, k0, k1, h0, hj1, hij,
        ↓reduceIte, zero_ne_one, one_ne_zero, and_false, false_and, and_self]
      ring
    · have hij : i ≠ j := fun h => by have := congrArg Fin.val h; omega
      have hj0' : j.val ≠ 0 := by omega
      have hj1' : j.val ≠ 1 := by omega
      simp [Matrix.transpose_apply, rotBlock01, k0, k1, h0, hij, hj0', hj1']
  · set k0 : Fin D := ⟨0, by omega⟩
    set k1 : Fin D := ⟨1, by omega⟩
    have h01 : k0 ≠ k1 := by intro h; have := congrArg Fin.val h; simp [k0, k1] at this
    have hsum : ∑ k : Fin D, (rotBlock01 D θ)ᵀ i k * rotBlock01 D θ k j
        = ∑ k ∈ ({k0, k1} : Finset (Fin D)), (rotBlock01 D θ)ᵀ i k * rotBlock01 D θ k j := by
      symm
      refine Finset.sum_subset (Finset.subset_univ _) fun k _ hk => ?_
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
      have hk0 : k.val ≠ 0 := fun hv => hk.1 (Fin.ext hv)
      have hk1 : k.val ≠ 1 := fun hv => hk.2 (Fin.ext hv)
      have hki : k ≠ i := fun heq => by subst heq; exact hk1 h1
      simp [Matrix.transpose_apply, rotBlock01, hk0, hk1, hki]
    rw [hsum, Finset.sum_pair h01]
    have hj_cases : j.val = 0 ∨ j.val = 1 ∨ 2 ≤ j.val := by omega
    rcases hj_cases with hj0 | hj1 | hj2
    · have hij : i ≠ j := fun h => by have := congrArg Fin.val h; omega
      simp only [Matrix.transpose_apply, rotBlock01, Matrix.of_apply, k0, k1, h1, hj0, hij,
        ↓reduceIte, zero_ne_one, one_ne_zero, and_false, false_and, and_self]
      ring
    · have hij : i = j := Fin.ext (by omega)
      simp only [Matrix.transpose_apply, rotBlock01, Matrix.of_apply, k0, k1, hj1, hij,
        ↓reduceIte, one_ne_zero, and_false, false_and, and_self]
      nlinarith [Real.cos_sq_add_sin_sq θ]
    · have hij : i ≠ j := fun h => by have := congrArg Fin.val h; omega
      have hj0' : j.val ≠ 0 := by omega
      have hj1' : j.val ≠ 1 := by omega
      simp [Matrix.transpose_apply, rotBlock01, k0, k1, h1, hij, hj0', hj1']
  · rw [Finset.sum_eq_single i]
    · have h0' : i.val ≠ 0 := by omega
      have h1' : i.val ≠ 1 := by omega
      by_cases hij : i = j
      · subst hij; simp [Matrix.transpose_apply, rotBlock01, h2, h0', h1']
      · simp [Matrix.transpose_apply, rotBlock01, h2, h0', h1', hij]
    · intro k _ hki
      have h0' : i.val ≠ 0 := by omega
      have h1' : i.val ≠ 1 := by omega
      simp [Matrix.transpose_apply, rotBlock01, h0', h1', hki]
    · intro hm; exact absurd (Finset.mem_univ i) hm

private lemma rotBlock01_det {D : ℕ} (hD : 2 ≤ D) (θ : ℝ) :
    (rotBlock01 D θ).det = 1 := by
  have heq_block : ∀ (m : ℕ) (hm : 2 ≤ m), (rotBlock01 m θ).det = 1 := by
    intro m hm
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hm
    induction k with
    | zero =>
      rw [Matrix.det_fin_two]
      simp [rotBlock01]
      nlinarith [Real.cos_sq_add_sin_sq θ]
    | succ k ih =>
      have h2k1 : 2 + k ≠ 1 := by omega
      change (rotBlock01 (2 + k + 1) θ).det = 1
      rw [Matrix.det_succ_row (rotBlock01 (2 + k + 1) θ) (Fin.last (2 + k))]
      rw [Finset.sum_eq_single (Fin.last (2 + k))]
      · have hsign : (-1 : ℝ) ^ ((Fin.last (2 + k) : ℕ) + (Fin.last (2 + k) : ℕ)) = 1 := by
          rw [← two_mul, pow_mul]
          norm_num
        have hentry : rotBlock01 (2 + k + 1) θ (Fin.last (2 + k)) (Fin.last (2 + k)) = 1 := by
          simp [rotBlock01, h2k1]
        have hsub : (rotBlock01 (2 + k + 1) θ).submatrix (Fin.last (2 + k)).succAbove
            (Fin.last (2 + k)).succAbove = rotBlock01 (2 + k) θ := by
          ext a b
          simp only [Matrix.submatrix_apply, Fin.succAbove_last, rotBlock01, Matrix.of_apply,
            Fin.val_castSucc]
          have hcast_eq : (a.castSucc = b.castSucc) ↔ a = b := Fin.castSucc_inj
          simp only [hcast_eq]
        rw [hsign, hentry, hsub, one_mul, one_mul]
        exact ih (by omega)
      · intro j _ hj
        have hne : Fin.last (2 + k) ≠ j := hj.symm
        simp [rotBlock01, h2k1, hne]
      · intro hm'; exact absurd (Finset.mem_univ _) hm'
  exact heq_block D hD

private lemma rotBlock01_trace {D : ℕ} (hD : 2 ≤ D) (θ : ℝ) :
    Matrix.trace (rotBlock01 D θ) = 2 * Real.cos θ + ((D : ℝ) - 2) := by
  set i0 : Fin D := ⟨0, by omega⟩
  set i1 : Fin D := ⟨1, by omega⟩
  have h01 : i0 ≠ i1 := by intro h; have := congrArg Fin.val h; simp [i0, i1] at this
  have hsplit : ∑ i : Fin D, rotBlock01 D θ i i
      = (∑ i ∈ ({i0, i1} : Finset (Fin D)), rotBlock01 D θ i i)
        + ∑ i ∈ ({i0, i1} : Finset (Fin D))ᶜ, rotBlock01 D θ i i :=
    (Finset.sum_add_sum_compl _ _).symm
  have hpair : ∑ i ∈ ({i0, i1} : Finset (Fin D)), rotBlock01 D θ i i = 2 * Real.cos θ := by
    rw [Finset.sum_pair h01]
    simp [rotBlock01, i0, i1]
    ring
  have hrest : ∑ i ∈ ({i0, i1} : Finset (Fin D))ᶜ, rotBlock01 D θ i i = (D : ℝ) - 2 := by
    have hconst : ∑ i ∈ ({i0, i1} : Finset (Fin D))ᶜ, rotBlock01 D θ i i
        = ∑ _i ∈ ({i0, i1} : Finset (Fin D))ᶜ, (1 : ℝ) := by
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [Finset.mem_compl, Finset.mem_insert, Finset.mem_singleton, not_or] at hi
      have h0 : i.val ≠ 0 := fun hv => hi.1 (Fin.ext hv)
      have h1 : i.val ≠ 1 := fun hv => hi.2 (Fin.ext hv)
      have h2 : 2 ≤ i.val := by omega
      simp [rotBlock01, h0, h1, h2]
    rw [hconst, Finset.sum_const, nsmul_eq_mul, mul_one, Finset.card_compl, Fintype.card_fin,
      Finset.card_pair h01]
    rw [Nat.cast_sub hD]
    norm_num
  unfold Matrix.trace Matrix.diag
  rw [hsplit, hpair, hrest]

/-- **THEOREM 2 (CONTEXT-INDEXED ORTHOGONAL TRANSPORT `R_curv(s)` HOLONOMY & HOMONYM-FLOOR SEPARATION).**
Contrasts static context-independent maps against context-indexed orthogonal transport
`R_curv : Ctx → O(D)`, rooted onto `MotherPrimitive.motherEnergy` via `procrustesBondCoupling`:
1. **(a) Static geometric error floor & sharp spherical `O(D)` minimax floor:**
   - for ANY context-independent map `T : (Fin D → ℝ) → (Fin D → ℝ)` and any two targets `y₁, y₂`,
     `euclidNorm (y₁ - y₂) / 2 ≤ max (euclidNorm (T u - y₁)) (euclidNorm (T u - y₂))`;
   - for unit `u, y₁, y₂` (`c := y₁ ⬝ᵥ y₂`) and ANY static orthogonal operator `R₀ ∈ O(D)`:
     `√(2 * (1 - √((1 + c) / 2))) ≤ max (euclidNorm (R₀ *ᵥ u - y₁)) (euclidNorm (R₀ *ᵥ u - y₂))`,
     strictly exceeding `euclidNorm (y₁ - y₂) / 2` whenever `y₁ ≠ y₂` (with squared excess
     `(1 - √((1 + c) / 2)) ^ 2`), AND attained by some `R_star ∈ O(D)` whenever `y₁ + y₂ ≠ 0`;
2. **(b) Context-indexed orthogonal transport `R_curv(s)` sphere preservation & `MotherPrimitive` holonomy energy:**
   for any orthogonal family `R_curv : Ctx → O(D)`, `H := loopHolonomy R_curv s₁ s₂ ∈ O(D)` preserves
   sphere norms, satisfies `euclidNorm (R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u) = euclidNorm (H *ᵥ u - u)`,
   `holonomyCurvatureEnergy H u = (1 / 2) * ‖R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u‖² ≥ 0`
   (`> 0 ↔ R_curv s₁ *ᵥ u ≠ R_curv s₂ *ᵥ u`), and
   `holonomyMatrixEnergy H = (1 / 2) * frobSq (H - 1) = (1 / 2) * frobSq (R_curv s₁ - R_curv s₂) ≥ 0`
   (`> 0 ↔ H ≠ 1 ↔ R_curv s₁ ≠ R_curv s₂`);
3. **(c) Non-circular arbitrary-target `O(D)` realizability (Householder) & explicit `SO(D)` (`D ≥ 2`) witness:**
   - for EVERY `D : ℕ` and arbitrary equal-norm `u, y₁, y₂` (`euclidNorm y₁ = euclidNorm u`,
     `euclidNorm y₂ = euclidNorm u`), there exists `R_curv : Bool → O(D)` attaining exact zero error
     on BOTH targets (`R_curv false *ᵥ u = y₁ ∧ R_curv true *ᵥ u = y₂`) with
     `holonomyCurvatureEnergy (loopHolonomy R_curv false true) u = (1 / 2) * ‖y₁ - y₂‖²`
     (`> 0` whenever `y₁ ≠ y₂`);
   - for every `D ≥ 2` and `θ`, the proper `SO(D)` rotation `rotBlock01 D θ` (`det = 1`) realizes
     `holonomyCurvatureEnergy = 1 - cos θ` and `holonomyMatrixEnergy = 2 * (1 - cos θ)`. -/
theorem curved_gauge_connection_holonomy_separation :
    -- (a) General static-map error floor & strictly tighter spherical O(D) minimax floor
    ((∀ {D : ℕ} (T : (Fin D → ℝ) → (Fin D → ℝ)) (u y₁ y₂ : Fin D → ℝ),
        euclidNorm (y₁ - y₂) ≤ euclidNorm (T u - y₁) + euclidNorm (T u - y₂) ∧
        euclidNorm (y₁ - y₂) / 2 ≤ max (euclidNorm (T u - y₁)) (euclidNorm (T u - y₂))) ∧
     (∀ {D : ℕ} (R₀ : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal R₀ →
        ∀ (u y₁ y₂ : Fin D → ℝ),
          dotProduct u u = 1 → dotProduct y₁ y₁ = 1 → dotProduct y₂ y₂ = 1 →
          let c := dotProduct y₁ y₂
          0 ≤ (1 + c) / 2 ∧
          Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2)))
            ≤ max (euclidNorm (R₀ *ᵥ u - y₁)) (euclidNorm (R₀ *ᵥ u - y₂)) ∧
          2 * (1 - Real.sqrt ((1 + c) / 2)) - (euclidNorm (y₁ - y₂) / 2) ^ 2
            = (1 - Real.sqrt ((1 + c) / 2)) ^ 2 ∧
          (y₁ ≠ y₂ →
            euclidNorm (y₁ - y₂) / 2 < Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2)))) ∧
          (y₁ + y₂ ≠ 0 →
            ∃ R_star : Matrix (Fin D) (Fin D) ℝ,
              IsOrthogonal R_star ∧
              max (euclidNorm (R_star *ᵥ u - y₁)) (euclidNorm (R_star *ᵥ u - y₂))
                = Real.sqrt (2 * (1 - Real.sqrt ((1 + c) / 2)))))) ∧
    -- (b) Context-indexed orthogonal transport sphere preservation & MotherPrimitive holonomy energy
    (∀ {Ctx : Type} {D : ℕ} (R_curv : Ctx → Matrix (Fin D) (Fin D) ℝ),
      (∀ s : Ctx, IsOrthogonal (R_curv s)) →
      ∀ (s₁ s₂ : Ctx) (u : Fin D → ℝ),
        let H := loopHolonomy R_curv s₁ s₂
        IsOrthogonal H ∧
        euclidNorm (R_curv s₁ *ᵥ u) = euclidNorm u ∧
        euclidNorm (R_curv s₂ *ᵥ u) = euclidNorm u ∧
        euclidNorm (R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u) = euclidNorm (H *ᵥ u - u) ∧
        holonomyCurvatureEnergy H u
          = (1 / 2 : ℝ) * dotProduct (R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u) (R_curv s₁ *ᵥ u - R_curv s₂ *ᵥ u) ∧
        0 ≤ holonomyCurvatureEnergy H u ∧
        (0 < holonomyCurvatureEnergy H u ↔ R_curv s₁ *ᵥ u ≠ R_curv s₂ *ᵥ u) ∧
        holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (H - 1) ∧
        holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (R_curv s₁ - R_curv s₂) ∧
        0 ≤ holonomyMatrixEnergy H ∧
        (0 < holonomyMatrixEnergy H ↔ H ≠ 1) ∧
        (0 < holonomyMatrixEnergy H ↔ R_curv s₁ ≠ R_curv s₂)) ∧
    -- (c) Non-circular arbitrary-target O(D) realizability & explicit SO(D) (D ≥ 2) realization
    ((∀ {D : ℕ} (u y₁ y₂ : Fin D → ℝ),
        euclidNorm y₁ = euclidNorm u → euclidNorm y₂ = euclidNorm u →
        ∃ R_curv : Bool → Matrix (Fin D) (Fin D) ℝ,
          (∀ s : Bool, IsOrthogonal (R_curv s)) ∧
          R_curv false *ᵥ u = y₁ ∧
          R_curv true *ᵥ u = y₂ ∧
          holonomyCurvatureEnergy (loopHolonomy R_curv false true) u
            = (1 / 2 : ℝ) * dotProduct (y₁ - y₂) (y₁ - y₂) ∧
          (y₁ ≠ y₂ → 0 < holonomyCurvatureEnergy (loopHolonomy R_curv false true) u)) ∧
     (∀ (D : ℕ) (hD : 2 ≤ D) (θ : ℝ),
        let R_rot : Bool → Matrix (Fin D) (Fin D) ℝ := fun s => if s then rotBlock01 D θ else 1
        let u₀ : Fin D → ℝ := Pi.single (⟨0, by omega⟩ : Fin D) 1
        let H := loopHolonomy R_rot false true
        (∀ s : Bool, IsOrthogonal (R_rot s) ∧ (R_rot s).det = 1) ∧
        holonomyCurvatureEnergy H u₀ = 1 - Real.cos θ ∧
        holonomyMatrixEnergy H = 2 * (1 - Real.cos θ) ∧
        (Real.cos θ < 1 →
          0 < holonomyCurvatureEnergy H u₀ ∧ 0 < holonomyMatrixEnergy H))) := by
  refine ⟨⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩⟩
  · -- (a1) General static-map triangle floor
    intro D T u y₁ y₂
    have htri : euclidNorm (y₁ - y₂) ≤ euclidNorm (y₁ - T u) + euclidNorm (T u - y₂) :=
      euclidNorm_sub_le y₁ (T u) y₂
    rw [euclidNorm_sub_comm y₁ (T u)] at htri
    refine ⟨htri, ?_⟩
    have hm1 : euclidNorm (T u - y₁) ≤ max (euclidNorm (T u - y₁)) (euclidNorm (T u - y₂)) :=
      le_max_left _ _
    have hm2 : euclidNorm (T u - y₂) ≤ max (euclidNorm (T u - y₁)) (euclidNorm (T u - y₂)) :=
      le_max_right _ _
    linarith
  · -- (a2) Sharp spherical O(D) minimax floor & attainment when y₁ + y₂ ≠ 0
    intro D R₀ hR₀ u y₁ y₂ hu hy₁ hy₂
    have hw : dotProduct (R₀ *ᵥ u) (R₀ *ᵥ u) = 1 := by
      rw [orth_preserves_dotProduct hR₀.1 u u, hu]
    have hs := spherical_static_minimax_floor hw hy₁ hy₂
    exact ⟨hs.1, hs.2.2.1, hs.2.2.2.1, hs.2.2.2.2,
      fun hsum => spherical_static_minimax_attained hu hy₁ hy₂ hsum⟩
  · -- (b) Context-indexed orthogonal transport holonomy identities
    intro Ctx D R_curv hR s₁ s₂ u
    dsimp only
    unfold loopHolonomy
    have hid := orth_pair_holonomy_energy_identities (hR s₁) (hR s₂) u
    refine ⟨hid.1, orth_preserves_euclidNorm (hR s₁).1 u, orth_preserves_euclidNorm (hR s₂).1 u,
      hid.2.1, hid.2.2.1, ?_, ?_, hid.2.2.2.2.1, hid.2.2.2.2.2, ?_, ?_, ?_⟩
    · rw [hid.2.2.1]; exact mul_nonneg (by norm_num) (dotProduct_self_nonneg _)
    · rw [hid.2.2.1, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
        dotProduct_self_pos_iff, sub_ne_zero]
    · rw [hid.2.2.2.2.1]; exact mul_nonneg (by norm_num) (frobSq_nonneg _)
    · rw [hid.2.2.2.2.1, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
        frobSq_pos_iff, sub_ne_zero]
    · rw [hid.2.2.2.2.2, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
        frobSq_pos_iff, sub_ne_zero]
  · -- (c1) Non-circular Householder arbitrary-target O(D) realizability
    intro D u y₁ y₂ hy₁ hy₂
    have hd1 : dotProduct y₁ y₁ = dotProduct u u := by
      rw [← euclidNorm_sq, ← euclidNorm_sq, hy₁]
    have hd2 : dotProduct y₂ y₂ = dotProduct u u := by
      rw [← euclidNorm_sq, ← euclidNorm_sq, hy₂]
    obtain ⟨Q₁, hQ₁, hQ₁u⟩ := exists_orth_map_eq_norm u y₁ hd1
    obtain ⟨Q₂, hQ₂, hQ₂u⟩ := exists_orth_map_eq_norm u y₂ hd2
    let R_curv : Bool → Matrix (Fin D) (Fin D) ℝ := fun s => if s then Q₂ else Q₁
    have hR : ∀ s : Bool, IsOrthogonal (R_curv s) := fun s => by cases s <;> assumption
    have hid := orth_pair_holonomy_energy_identities (hR false) (hR true) u
    have hcurv : holonomyCurvatureEnergy (loopHolonomy R_curv false true) u
        = (1 / 2 : ℝ) * dotProduct (y₁ - y₂) (y₁ - y₂) := by
      have h := hid.2.2.1
      simpa [R_curv, loopHolonomy, hQ₁u, hQ₂u] using h
    refine ⟨R_curv, hR, hQ₁u, hQ₂u, hcurv, fun hne => ?_⟩
    rw [hcurv]
    exact mul_pos (by norm_num) ((dotProduct_self_pos_iff _).mpr (sub_ne_zero.mpr hne))
  · -- (c2) Explicit SO(D) (D ≥ 2) realization
    intro D hD θ
    dsimp only
    set R_rot : Bool → Matrix (Fin D) (Fin D) ℝ := fun s => if s then rotBlock01 D θ else 1
    set i0 : Fin D := ⟨0, by omega⟩
    set u₀ : Fin D → ℝ := Pi.single i0 1
    set H := loopHolonomy R_rot false true
    have hR_all : ∀ s : Bool, IsOrthogonal (R_rot s) ∧ (R_rot s).det = 1 := by
      intro s
      cases s
      · exact ⟨isOrthogonal_one, Matrix.det_one⟩
      · exact ⟨rotBlock01_orth hD θ, rotBlock01_det hD θ⟩
    have hH_eq : H = (rotBlock01 D θ)ᵀ := by simp [H, loopHolonomy, R_rot]
    have hu0_dot : dotProduct u₀ u₀ = 1 := by
      unfold dotProduct
      rw [Finset.sum_eq_single i0]
      · simp [u₀]
      · intro j _ hj; simp [u₀, Pi.single_eq_of_ne hj]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    have hdot_rot : dotProduct u₀ (rotBlock01 D θ *ᵥ u₀) = Real.cos θ := by
      simp only [dotProduct, Matrix.mulVec]
      rw [Finset.sum_eq_single i0]
      · simp only [u₀, Pi.single_eq_same, one_mul]
        rw [Finset.sum_eq_single i0]
        · simp [rotBlock01, i0]
        · intro j _ hj; simp [Pi.single_eq_of_ne hj]
        · intro hm; exact absurd (Finset.mem_univ _) hm
      · intro j _ hj; simp [u₀, Pi.single_eq_of_ne hj]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    have hcurv_eq : holonomyCurvatureEnergy H u₀ = 1 - Real.cos θ := by
      unfold holonomyCurvatureEnergy
      rw [motherEnergy_colVec_eq, motherEnergy_colVec_eq, Matrix.one_mulVec, hu0_dot, hH_eq,
        dotProduct_mulVec_transpose_left, dotProduct_comm, hdot_rot]
      ring
    have hmat_eq : holonomyMatrixEnergy H = 2 * (1 - Real.cos θ) := by
      unfold holonomyMatrixEnergy
      have hmH := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
        (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).1 H
      have hm1 := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
        (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).1 1
      rw [hmH.2, hm1.2]
      simp only [Matrix.transpose_one, Matrix.mul_one, hH_eq, Matrix.transpose_transpose]
      have htr1 : Matrix.trace (1 : Matrix (Fin D) (Fin D) ℝ) = (D : ℝ) := by simp [Matrix.trace]
      rw [htr1, rotBlock01_trace hD θ]
      ring
    exact ⟨hR_all, hcurv_eq, hmat_eq, fun hcos => ⟨by linarith, by linarith⟩⟩

end CurvedGaugeHolonomy

/-! ============================================================================
    SECTION 3 — CORRIDOR-UNBLOCKED DIRECTIONAL NOVELTY GRADIENT STRICT ASCENT
    ============================================================================ -/

section CorridorDirectionalNovelty

/-- Quadratic Mahalanobis novelty field `I_quad(y) = ⟨φ(y), P φ(y)⟩`. -/
def quadNovelty {d : ℕ} (P : Matrix (Fin d) (Fin d) ℝ) (φ : SLPlane → Fin d → ℝ)
    (y : SLPlane) : ℝ :=
  dotProduct (φ y) (P *ᵥ φ y)

/-- Logarithmic rank-1 determinant novelty `I_log(y) = (1 / 2) * log (1 + ⟨φ(y), P φ(y)⟩)`. -/
noncomputable def logNovelty {d : ℕ} (P : Matrix (Fin d) (Fin d) ℝ) (φ : SLPlane → Fin d → ℝ)
    (y : SLPlane) : ℝ :=
  (1 / 2 : ℝ) * Real.log (1 + quadNovelty P φ y)

/-- Explicit spatial gradient `∇_x I_quad(x) = 2 J(x)ᵀ P φ(x)` in `SLPlane`, given coordinate
gradients `dφ k = ∇_x (φ_k)(x)`. -/
noncomputable def noveltyGrad {d : ℕ} (P : Matrix (Fin d) (Fin d) ℝ)
    (φ : SLPlane → Fin d → ℝ) (dφ : Fin d → SLPlane) (x : SLPlane) : SLPlane :=
  ∑ k : Fin d, (2 * (P *ᵥ φ x) k) • dφ k

/-- Nearest-wall clearance inside a parallel-wall corridor of width `w_corr` with unit normal `n`
(walls at signed coordinates `0` and `w_corr`). -/
noncomputable def corridorWallDist (p₀ n : SLPlane) (w_corr : ℝ) (y : SLPlane) : ℝ :=
  min (inner ℝ (y - p₀) n) (w_corr - inner ℝ (y - p₀) n)

/-- Wall-contact-gated directional drive: mutes directional gradient `v` identically whenever
`d_wall < r_gate`. -/
noncomputable def contactGatedDrive (r_gate d_wall : ℝ) (v : SLPlane) : SLPlane :=
  if d_wall < r_gate then 0 else v

/-- Pure wall-tangent projection along `slQuarterTurn n` (zeroing normal component). -/
noncomputable def wallTangentProj (n v : SLPlane) : SLPlane :=
  (inner ℝ v (slQuarterTurn n)) • slQuarterTurn n

/-- Two-sided corridor-safe normal coefficient at signed clearance `s` inside `[0, w_corr]` with
wall margin `r_margin`: blocks inward drift toward the lower wall (`s < r_margin`), blocks inward
drift toward the upper wall (`w_corr - s < r_margin`), and zeros normal drift when both hold. -/
noncomputable def normalSafeCoeff (s w_corr r_margin a : ℝ) : ℝ :=
  if s < r_margin ∧ w_corr - s < r_margin then 0
  else if s < r_margin then max 0 a
  else if w_corr - s < r_margin then min 0 a
  else a

/-- Two-sided corridor-safe projection: blocks inward penetration into EITHER corridor wall while
preserving the full tangential component `⟨v, slQuarterTurn n⟩`. -/
noncomputable def corridorSafeProj (p₀ n : SLPlane) (w_corr r_margin : ℝ) (x v : SLPlane) : SLPlane :=
  normalSafeCoeff (inner ℝ (x - p₀) n) w_corr r_margin (inner ℝ v n) • n
    + (inner ℝ v (slQuarterTurn n)) • slQuarterTurn n

private lemma slQuarterTurn_orth_local (n : SLPlane) : inner ℝ n (slQuarterTurn n) = 0 := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [slQuarterTurn]
  ring

private lemma slQuarterTurn_inner_self_local (n : SLPlane) :
    inner ℝ (slQuarterTurn n) (slQuarterTurn n) = inner ℝ n n := by
  rw [PiLp.inner_apply, PiLp.inner_apply, Fin.sum_univ_two, Fin.sum_univ_two]
  simp [slQuarterTurn]
  ring

private lemma slPlane_orthonormal_decomp {n : SLPlane} (hn : inner ℝ n n = 1) (v : SLPlane) :
    v = (inner ℝ v n) • n + (inner ℝ v (slQuarterTurn n)) • slQuarterTurn n := by
  have hn_sq : n 0 ^ 2 + n 1 ^ 2 = 1 := by
    rw [PiLp.inner_apply, Fin.sum_univ_two] at hn
    simpa [pow_two] using hn
  ext i
  fin_cases i
  · simp only [PiLp.add_apply, PiLp.smul_apply, smul_eq_mul, PiLp.inner_apply, Fin.sum_univ_two,
      slQuarterTurn, RCLike.inner_apply, conj_trivial, Matrix.cons_val_zero, Matrix.cons_val_one]
    change v 0 = (n 0 * v 0 + n 1 * v 1) * n 0 + ((-n 1) * v 0 + n 0 * v 1) * (-n 1)
    linear_combination -v 0 * hn_sq
  · simp only [PiLp.add_apply, PiLp.smul_apply, smul_eq_mul, PiLp.inner_apply, Fin.sum_univ_two,
      slQuarterTurn, RCLike.inner_apply, conj_trivial, Matrix.cons_val_zero, Matrix.cons_val_one]
    change v 1 = (n 0 * v 0 + n 1 * v 1) * n 1 + ((-n 1) * v 0 + n 0 * v 1) * n 0
    linear_combination -v 1 * hn_sq

private lemma normalSafeCoeff_mul_nonneg (s w_corr r_margin a : ℝ) :
    0 ≤ a * normalSafeCoeff s w_corr r_margin a := by
  unfold normalSafeCoeff
  split_ifs
  · simp
  · rcases le_total 0 a with ha | ha
    · rw [max_eq_right ha]; exact mul_self_nonneg a
    · rw [max_eq_left ha, mul_zero]
  · rcases le_total 0 a with ha | ha
    · rw [min_eq_left ha, mul_zero]
    · rw [min_eq_right ha]; exact mul_self_nonneg a
  · exact mul_self_nonneg a

private lemma quadNovelty_hasGradientAt {d : ℕ}
    (P : Matrix (Fin d) (Fin d) ℝ) (hPsym : Pᵀ = P)
    (φ : SLPlane → Fin d → ℝ) (dφ : Fin d → SLPlane) (x : SLPlane)
    (hφ : ∀ k : Fin d, HasGradientAt (fun y => φ y k) (dφ k) x) :
    HasGradientAt (quadNovelty P φ) (noveltyGrad P φ dφ x) x := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hf_k : ∀ k : Fin d, HasFDerivAt (fun y => φ y k) (toDual ℝ SLPlane (dφ k)) x :=
    fun k => (hasGradientAt_iff_hasFDerivAt.mp (hφ k))
  have hterm : ∀ i j : Fin d,
      HasFDerivAt (fun y => P i j * (φ y i * φ y j))
        (P i j • (φ x j • toDual ℝ SLPlane (dφ i) + φ x i • toDual ℝ SLPlane (dφ j))) x := by
    intro i j
    have hmul := (hf_k i).mul (hf_k j)
    have hcm := hmul.const_mul (P i j)
    refine hcm.congr_fderiv ?_
    ext u
    simp only [ContinuousLinearMap.smul_apply, ContinuousLinearMap.add_apply, smul_eq_mul]
    ring
  have hsum : HasFDerivAt (fun y => ∑ i : Fin d, ∑ j : Fin d, P i j * (φ y i * φ y j))
      (∑ i : Fin d, ∑ j : Fin d,
        P i j • (φ x j • toDual ℝ SLPlane (dφ i) + φ x i • toDual ℝ SLPlane (dφ j))) x :=
    HasFDerivAt.fun_sum fun i _ => HasFDerivAt.fun_sum fun j _ => hterm i j
  have hfun_eq : (fun y => ∑ i : Fin d, ∑ j : Fin d, P i j * (φ y i * φ y j)) = quadNovelty P φ := by
    funext y
    unfold quadNovelty
    simp only [dotProduct, Matrix.mulVec]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hfun_eq] at hsum
  refine hsum.congr_fderiv ?_
  ext u
  simp only [ContinuousLinearMap.sum_apply, ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.add_apply, toDual_apply_apply, smul_eq_mul, noveltyGrad, sum_inner,
    real_inner_smul_left]
  have hsplit : (∑ i : Fin d, ∑ j : Fin d,
      P i j * (φ x j * inner ℝ (dφ i) u + φ x i * inner ℝ (dφ j) u))
      = (∑ i : Fin d, ∑ j : Fin d, P i j * φ x j * inner ℝ (dφ i) u)
        + (∑ i : Fin d, ∑ j : Fin d, P i j * φ x i * inner ℝ (dφ j) u) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  have h1 : (∑ i : Fin d, ∑ j : Fin d, P i j * φ x j * inner ℝ (dφ i) u)
      = ∑ i : Fin d, (P *ᵥ φ x) i * inner ℝ (dφ i) u := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_mul]
    rfl
  have h2 : (∑ i : Fin d, ∑ j : Fin d, P i j * φ x i * inner ℝ (dφ j) u)
      = ∑ j : Fin d, (P *ᵥ φ x) j * inner ℝ (dφ j) u := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← Finset.sum_mul]
    congr 1
    simp only [Matrix.mulVec, dotProduct]
    refine Finset.sum_congr rfl fun i _ => ?_
    have hsym_ij : P i j = P j i := by
      have := congrArg (fun M : Matrix (Fin d) (Fin d) ℝ => M j i) hPsym
      simpa [Matrix.transpose_apply] using this
    rw [hsym_ij]
  rw [hsplit, h1, h2, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => by ring

private lemma directional_hasDerivAt_of_hasGradientAt {f : SLPlane → ℝ} {g x : SLPlane}
    (hf : HasGradientAt f g x) (u : SLPlane) :
    HasDerivAt (fun t : ℝ => f (x + t • u)) (inner ℝ g u) 0 := by
  have hline : HasDerivAt (fun t : ℝ => x + t • u) u 0 := by
    have h1 : HasDerivAt (fun t : ℝ => t • u) ((1 : ℝ) • u) 0 := (hasDerivAt_id 0).smul_const u
    simpa using h1.const_add x
  have hf0 : HasFDerivAt f (toDual ℝ SLPlane g) (x + (0 : ℝ) • u) := by
    simpa using hasGradientAt_iff_hasFDerivAt.mp hf
  have hcomp := hf0.comp_hasDerivAt 0 hline
  exact hcomp.congr_deriv toDual_apply_apply

/-- **THEOREM 3 (CORRIDOR-UNBLOCKED DIRECTIONAL NOVELTY GRADIENT STRICT ASCENT & WALL-CONTACT MUTING OBSTRUCTION).**
For a positive-definite information matrix `S : Matrix (Fin d) (Fin d) ℝ` (`S.PosDef`, precision
`P := S⁻¹`) and a sensory feature map `φ : SLPlane → Fin d → ℝ` differentiable at `x : SLPlane`
with coordinate gradients `dφ : Fin d → SLPlane`:
1. **(a) Exact rank-1 log-determinant innovation identity, spatial gradient & local novelty ascent:**
   `logNovelty P φ y = (1 / 2) * (log det (S + φ(y) φ(y)ᵀ) - log det S)` via
   `CausalBurgSM.matrix_determinant_lemma_rankOne`, `0 ≤ quadNovelty P φ x`, `0 < 1 + quadNovelty P φ x`,
   `HasGradientAt` for BOTH `quadNovelty` and `logNovelty`, exact directional derivatives along every
   `u : SLPlane`, and local strict increase of both `quadNovelty` and `logNovelty` along every `u` with
   `0 < inner ℝ gI u` (in particular along `gI` when `gI ≠ 0`);
2. **(b) Scalar-only zero directional novelty derivative & narrow-corridor contact-gating muting:**
   - if `inner ℝ gI v₀ = 0`, EVERY scalar-modulated drive `g_mod (quadNovelty P φ x) • v₀` has
     directional derivative `0` for BOTH `quadNovelty` and `logNovelty`, whereas adding `α • gI`
     (`α > 0, gI ≠ 0`) produces positive directional derivative `α * ‖gI‖ ^ 2 > 0` and local strict
     ascent;
   - for any corridor point `y` with `0 ≤ inner ℝ (y - p₀) n ≤ w_corr`,
     `0 ≤ corridorWallDist p₀ n w_corr y ≤ w_corr / 2` (positive when `0 < s < w_corr`), so whenever
     `w_corr / 2 < r_gate`, `contactGatedDrive` vanishes identically at `y` (directional novelty rate `0`);
3. **(c) Two-sided corridor-safe & wall-tangent projection unblocking paired with gated zero rate:**
   for unit wall normal `n` (`inner ℝ n n = 1`) and ANY interior corridor point `x`
   (`0 < inner ℝ (x - p₀) n < w_corr`):
   - `wallTangentProj n v` preserves signed clearance for ALL `t : ℝ`, and `corridorSafeProj`
     prevents inward penetration at BOTH walls (`0 ≤ inner · n` when `s < r_margin`, `inner · n ≤ 0`
     when `w_corr - s < r_margin`, `= wallTangentProj n v` when `w_corr ≤ r_margin`), preserves the
     tangential component `inner ℝ v (slQuarterTurn n)`, AND enforces uniform closed-corridor
     invariance `0 ≤ s(t) ≤ w_corr` for every `t ≥ 0` with `t * |inner ℝ v n| ≤ r_margin`
     (independent of wall clearance `s`);
   - whenever `inner ℝ gI (slQuarterTurn n) ≠ 0`, simultaneously at `x`:
     - if `w_corr / 2 < r_gate`, `contactGatedDrive` has directional novelty derivative `0`,
     - BOTH `u_tang := wallTangentProj n gI` and `u_safe := corridorSafeProj p₀ n w_corr r_margin x gI`
       have ascent rate `≥ ⟨gI, slQuarterTurn n⟩² > 0` and persist in `(0, w_corr)` while strictly
       increasing BOTH `quadNovelty` and `logNovelty` for all sufficiently small `t > 0`. -/
theorem corridor_unblocked_directional_novelty_ascent {d : ℕ}
    (S : Matrix (Fin d) (Fin d) ℝ) (hS : S.PosDef)
    (φ : SLPlane → Fin d → ℝ) (dφ : Fin d → SLPlane) (x : SLPlane)
    (hφ : ∀ k : Fin d, HasGradientAt (fun y => φ y k) (dφ k) x) :
    let P := S⁻¹
    let gI := noveltyGrad P φ dφ x
    let denom := 1 + quadNovelty P φ x
    -- (a) Exact rank-1 log-det innovation identity, gradient & local strict ascent
    ((∀ y : SLPlane,
        0 ≤ quadNovelty P φ y ∧
        0 < 1 + quadNovelty P φ y ∧
        logNovelty P φ y
          = (1 / 2 : ℝ) * (Real.log (Matrix.det (S + Matrix.vecMulVec (φ y) (φ y)))
              - Real.log (Matrix.det S))) ∧
     HasGradientAt (quadNovelty P φ) gI x ∧
     HasGradientAt (logNovelty P φ) ((1 / (2 * denom)) • gI) x ∧
     (∀ u : SLPlane,
       HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u)) (inner ℝ gI u) 0 ∧
       HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u)) ((1 / (2 * denom)) * inner ℝ gI u) 0 ∧
       (0 < inner ℝ gI u →
         ∃ ε₀ : ℝ, 0 < ε₀ ∧ ∀ t : ℝ, 0 < t → t < ε₀ →
           quadNovelty P φ x < quadNovelty P φ (x + t • u) ∧
           logNovelty P φ x < logNovelty P φ (x + t • u))) ∧
     (gI ≠ 0 →
       0 < inner ℝ gI gI ∧
       ∃ ε₀ : ℝ, 0 < ε₀ ∧ ∀ t : ℝ, 0 < t → t < ε₀ →
         quadNovelty P φ x < quadNovelty P φ (x + t • gI) ∧
         logNovelty P φ x < logNovelty P φ (x + t • gI))) ∧
    -- (b) Scalar-only zero directional novelty derivative & corridor contact-gating obstruction
    ((∀ (g_mod : ℝ → ℝ) (v₀ : SLPlane),
        inner ℝ gI v₀ = 0 →
        let u_scal := g_mod (quadNovelty P φ x) • v₀
        HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_scal)) 0 0 ∧
        HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u_scal)) 0 0 ∧
        (∀ α : ℝ, 0 < α → gI ≠ 0 →
          let u_dir := u_scal + α • gI
          HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_dir)) (α * ‖gI‖ ^ 2) 0 ∧
          0 < α * ‖gI‖ ^ 2 ∧
          ∃ ε₀ : ℝ, 0 < ε₀ ∧ ∀ t : ℝ, 0 < t → t < ε₀ →
            quadNovelty P φ x < quadNovelty P φ (x + t • u_dir) ∧
            logNovelty P φ x < logNovelty P φ (x + t • u_dir))) ∧
     (∀ (p₀ n : SLPlane) (w_corr r_gate : ℝ) (y v : SLPlane),
        0 ≤ inner ℝ (y - p₀) n → inner ℝ (y - p₀) n ≤ w_corr →
        0 ≤ corridorWallDist p₀ n w_corr y ∧
        corridorWallDist p₀ n w_corr y ≤ w_corr / 2 ∧
        (0 < inner ℝ (y - p₀) n → inner ℝ (y - p₀) n < w_corr → 0 < corridorWallDist p₀ n w_corr y) ∧
        (w_corr / 2 < r_gate →
          corridorWallDist p₀ n w_corr y < r_gate ∧
          contactGatedDrive r_gate (corridorWallDist p₀ n w_corr y) v = 0))) ∧
    -- (c) Two-sided corridor-safe & wall-tangent projection unblocking paired with gated zero rate
    (∀ (p₀ n : SLPlane) (w_corr r_margin r_gate : ℝ),
      inner ℝ n n = 1 →
      0 < inner ℝ (x - p₀) n → inner ℝ (x - p₀) n < w_corr →
      (∀ v : SLPlane,
        v = (inner ℝ v n) • n + (inner ℝ v (slQuarterTurn n)) • slQuarterTurn n ∧
        inner ℝ (wallTangentProj n v) n = 0 ∧
        inner ℝ (wallTangentProj n v) (slQuarterTurn n) = inner ℝ v (slQuarterTurn n) ∧
        inner ℝ (corridorSafeProj p₀ n w_corr r_margin x v) (slQuarterTurn n)
          = inner ℝ v (slQuarterTurn n) ∧
        (inner ℝ (x - p₀) n < r_margin →
          0 ≤ inner ℝ (corridorSafeProj p₀ n w_corr r_margin x v) n) ∧
        (w_corr - inner ℝ (x - p₀) n < r_margin →
          inner ℝ (corridorSafeProj p₀ n w_corr r_margin x v) n ≤ 0) ∧
        (w_corr ≤ r_margin →
          corridorSafeProj p₀ n w_corr r_margin x v = wallTangentProj n v) ∧
        (∀ t : ℝ, 0 ≤ t → t * |inner ℝ v n| ≤ r_margin →
          0 ≤ inner ℝ ((x + t • corridorSafeProj p₀ n w_corr r_margin x v) - p₀) n ∧
          inner ℝ ((x + t • corridorSafeProj p₀ n w_corr r_margin x v) - p₀) n ≤ w_corr)) ∧
      (let u_tang := wallTangentProj n gI
       let u_safe := corridorSafeProj p₀ n w_corr r_margin x gI
       let u_gate := contactGatedDrive r_gate (corridorWallDist p₀ n w_corr x) gI
       (∀ t : ℝ, inner ℝ ((x + t • u_tang) - p₀) n = inner ℝ (x - p₀) n ∧
         corridorWallDist p₀ n w_corr (x + t • u_tang) = corridorWallDist p₀ n w_corr x) ∧
       inner ℝ gI u_tang = (inner ℝ gI (slQuarterTurn n)) ^ 2 ∧
       (inner ℝ gI (slQuarterTurn n)) ^ 2 ≤ inner ℝ gI u_safe ∧
       (w_corr / 2 < r_gate →
         u_gate = 0 ∧
         HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_gate)) 0 0 ∧
         HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u_gate)) 0 0) ∧
       (inner ℝ gI (slQuarterTurn n) ≠ 0 →
         0 < inner ℝ gI u_tang ∧
         0 < inner ℝ gI u_safe ∧
         (∃ ε₁ : ℝ, 0 < ε₁ ∧ ∀ t : ℝ, 0 < t → t < ε₁ →
           0 < inner ℝ ((x + t • u_tang) - p₀) n ∧ inner ℝ ((x + t • u_tang) - p₀) n < w_corr ∧
           quadNovelty P φ x < quadNovelty P φ (x + t • u_tang) ∧
           logNovelty P φ x < logNovelty P φ (x + t • u_tang)) ∧
         (∃ ε₂ : ℝ, 0 < ε₂ ∧ ∀ t : ℝ, 0 < t → t < ε₂ →
           0 < inner ℝ ((x + t • u_safe) - p₀) n ∧ inner ℝ ((x + t • u_safe) - p₀) n < w_corr ∧
           quadNovelty P φ x < quadNovelty P φ (x + t • u_safe) ∧
           logNovelty P φ x < logNovelty P φ (x + t • u_safe))))) := by
  dsimp only
  set P := S⁻¹
  set gI := noveltyGrad P φ dφ x
  set denom := 1 + quadNovelty P φ x
  have hPpd : P.PosDef := hS.inv
  have hPsym : Pᵀ = P := by
    simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hPpd.isHermitian
  have hdet_all : ∀ y : SLPlane,
      0 ≤ quadNovelty P φ y ∧
      0 < 1 + quadNovelty P φ y ∧
      logNovelty P φ y
        = (1 / 2 : ℝ) * (Real.log (Matrix.det (S + Matrix.vecMulVec (φ y) (φ y)))
            - Real.log (Matrix.det S)) := by
    intro y
    have hnn : 0 ≤ quadNovelty P φ y := by
      unfold quadNovelty
      simpa [star_trivial] using hPpd.posSemidef.dotProduct_mulVec_nonneg (φ y)
    have hpos1 : 0 < 1 + quadNovelty P φ y := by linarith
    have hdet := matrix_determinant_lemma_rankOne hS (φ y)
    change Matrix.det (S + Matrix.vecMulVec (φ y) (φ y))
      = Matrix.det S * (1 + quadNovelty P φ y) at hdet
    have hlog : Real.log (Matrix.det (S + Matrix.vecMulVec (φ y) (φ y)))
        = Real.log (Matrix.det S) + Real.log (1 + quadNovelty P φ y) := by
      rw [hdet, Real.log_mul hS.det_pos.ne' hpos1.ne']
    refine ⟨hnn, hpos1, ?_⟩
    unfold logNovelty
    rw [hlog]
    ring
  have hdenom_pos : 0 < denom := (hdet_all x).2.1
  have hgrad_quad : HasGradientAt (quadNovelty P φ) gI x :=
    quadNovelty_hasGradientAt P hPsym φ dφ x hφ
  have hgrad_log : HasGradientAt (logNovelty P φ) ((1 / (2 * denom)) • gI) x := by
    rw [hasGradientAt_iff_hasFDerivAt]
    have hadd : HasFDerivAt (fun y => 1 + quadNovelty P φ y) (toDual ℝ SLPlane gI) x :=
      (hasGradientAt_iff_hasFDerivAt.mp hgrad_quad).const_add 1
    have hlog := (hadd.log hdenom_pos.ne').const_mul (1 / 2 : ℝ)
    have hfun : (fun y => (1 / 2 : ℝ) * Real.log (1 + quadNovelty P φ y)) = logNovelty P φ := rfl
    rw [hfun] at hlog
    refine hlog.congr_fderiv ?_
    ext u
    simp only [ContinuousLinearMap.smul_apply, toDual_apply_apply,
      real_inner_smul_left, smul_eq_mul]
    dsimp only [denom]
    field_simp [hdenom_pos.ne']
  have hdir_all : ∀ u : SLPlane,
      HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u)) (inner ℝ gI u) 0 ∧
      HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u)) ((1 / (2 * denom)) * inner ℝ gI u) 0 ∧
      (0 < inner ℝ gI u →
        ∃ ε₀ : ℝ, 0 < ε₀ ∧ ∀ t : ℝ, 0 < t → t < ε₀ →
          quadNovelty P φ x < quadNovelty P φ (x + t • u) ∧
          logNovelty P φ x < logNovelty P φ (x + t • u)) := by
    intro u
    have hd1 := directional_hasDerivAt_of_hasGradientAt hgrad_quad u
    have hd2 : HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u))
        ((1 / (2 * denom)) * inner ℝ gI u) 0 := by
      have h := directional_hasDerivAt_of_hasGradientAt hgrad_log u
      rwa [real_inner_smul_left] at h
    refine ⟨hd1, hd2, fun hpos => ?_⟩
    obtain ⟨ε₁, hε₁, hinc1⟩ := exists_local_strict_increase_of_hasDerivAt_pos hd1 hpos
    have hpos2 : 0 < (1 / (2 * denom)) * inner ℝ gI u := by positivity
    obtain ⟨ε₂, hε₂, hinc2⟩ := exists_local_strict_increase_of_hasDerivAt_pos hd2 hpos2
    refine ⟨min ε₁ ε₂, lt_min hε₁ hε₂, fun t ht_pos ht_lt => ?_⟩
    have ht1 : t < ε₁ := lt_of_lt_of_le ht_lt (min_le_left _ _)
    have ht2 : t < ε₂ := lt_of_lt_of_le ht_lt (min_le_right _ _)
    have h1 := hinc1 t ht_pos ht1
    have h2 := hinc2 t ht_pos ht2
    simp only [zero_smul, add_zero] at h1 h2
    exact ⟨h1, h2⟩
  refine ⟨⟨hdet_all, hgrad_quad, hgrad_log, hdir_all, fun hne => ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · -- (a2) u = gI strict ascent
    have hpos : 0 < inner ℝ gI gI := by
      rw [real_inner_self_eq_norm_sq]; exact sq_pos_of_pos (norm_pos_iff.mpr hne)
    exact ⟨hpos, (hdir_all gI).2.2 hpos⟩
  · -- (b1) Scalar-only zero directional novelty derivative
    intro g_mod v₀ hv0
    set u_scal := g_mod (quadNovelty P φ x) • v₀
    have hin0 : inner ℝ gI u_scal = 0 := by
      dsimp only [u_scal]
      rw [real_inner_smul_right, hv0, mul_zero]
    have hd1 : HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_scal)) 0 0 := by
      have h := (hdir_all u_scal).1; rwa [hin0] at h
    have hd2 : HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u_scal)) 0 0 := by
      have h := (hdir_all u_scal).2.1; rw [hin0, mul_zero] at h; exact h
    refine ⟨hd1, hd2, fun α hα hne => ?_⟩
    set u_dir := u_scal + α • gI
    have hin_dir : inner ℝ gI u_dir = α * ‖gI‖ ^ 2 := by
      dsimp only [u_dir]
      rw [inner_add_right, hin0, zero_add, real_inner_smul_right, real_inner_self_eq_norm_sq]
    have hpos_dir : 0 < α * ‖gI‖ ^ 2 := mul_pos hα (sq_pos_of_pos (norm_pos_iff.mpr hne))
    have hd_dir : HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_dir)) (α * ‖gI‖ ^ 2) 0 := by
      have h := (hdir_all u_dir).1; rwa [hin_dir] at h
    exact ⟨hd_dir, hpos_dir, (hdir_all u_dir).2.2 (by rwa [hin_dir])⟩
  · -- (b2) Corridor contact-gating obstruction
    intro p₀ n w_corr r_gate y v hlo hhi
    have hnn : 0 ≤ corridorWallDist p₀ n w_corr y :=
      le_min hlo (by linarith)
    have hle : corridorWallDist p₀ n w_corr y ≤ w_corr / 2 := by
      unfold corridorWallDist
      by_cases h : inner ℝ (y - p₀) n ≤ w_corr / 2
      · exact le_trans (min_le_left _ _) h
      · exact le_trans (min_le_right _ _) (by linarith)
    refine ⟨hnn, hle, fun hpos_lo hpos_hi => lt_min hpos_lo (by linarith), fun hgate => ?_⟩
    have hlt : corridorWallDist p₀ n w_corr y < r_gate := lt_of_le_of_lt hle hgate
    exact ⟨hlt, by simp [contactGatedDrive, hlt]⟩
  · -- (c) Two-sided corridor-safe & wall-tangent unblocking
    intro p₀ n w_corr r_margin r_gate hn hx_lo hx_hi
    have horth : inner ℝ n (slQuarterTurn n) = 0 := slQuarterTurn_orth_local n
    have horth' : inner ℝ (slQuarterTurn n) n = 0 := by rw [real_inner_comm]; exact horth
    have hJn : inner ℝ (slQuarterTurn n) (slQuarterTurn n) = 1 := by
      rw [slQuarterTurn_inner_self_local, hn]
    have hsafe_n : ∀ v : SLPlane,
        inner ℝ (corridorSafeProj p₀ n w_corr r_margin x v) n
          = normalSafeCoeff (inner ℝ (x - p₀) n) w_corr r_margin (inner ℝ v n) := by
      intro v
      unfold corridorSafeProj
      rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, hn, horth', mul_one,
        mul_zero, add_zero]
    have hsafe_t : ∀ v : SLPlane,
        inner ℝ (corridorSafeProj p₀ n w_corr r_margin x v) (slQuarterTurn n)
          = inner ℝ v (slQuarterTurn n) := by
      intro v
      unfold corridorSafeProj
      rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, horth, hJn, mul_zero,
        mul_one, zero_add]
    have hshift : ∀ (u : SLPlane) (t : ℝ),
        inner ℝ ((x + t • u) - p₀) n = inner ℝ (x - p₀) n + t * inner ℝ u n := by
      intro u t
      have heq : (x + t • u) - p₀ = (x - p₀) + t • u := by abel
      rw [heq, inner_add_left, real_inner_smul_left]
    refine ⟨fun v => ?_, ?_⟩
    · refine ⟨slPlane_orthonormal_decomp hn v, ?_, ?_, hsafe_t v, ?_, ?_, ?_, ?_⟩
      · unfold wallTangentProj; rw [real_inner_smul_left, horth', mul_zero]
      · unfold wallTangentProj; rw [real_inner_smul_left, hJn, mul_one]
      · intro hlo
        rw [hsafe_n]
        unfold normalSafeCoeff
        split_ifs
        · exact le_rfl
        · exact le_max_left _ _
      · intro hhi
        rw [hsafe_n]
        unfold normalSafeCoeff
        split_ifs with hboth hlo
        · exact le_rfl
        · exfalso; exact hboth ⟨hlo, hhi⟩
        · exact min_le_left _ _
      · intro hnarrow
        have h1 : inner ℝ (x - p₀) n < r_margin := lt_of_lt_of_le hx_hi hnarrow
        have h2 : w_corr - inner ℝ (x - p₀) n < r_margin := by linarith
        unfold corridorSafeProj wallTangentProj normalSafeCoeff
        simp [h1, h2]
      · intro t ht_nn ht_step
        rw [hshift, hsafe_n]
        set s := inner ℝ (x - p₀) n
        set a := inner ℝ v n
        unfold normalSafeCoeff
        split_ifs with hboth hlo hhi
        · exact ⟨by linarith, by linarith⟩
        · have hrm_hi : r_margin ≤ w_corr - s := by
            by_contra hnot; push Not at hnot; exact hboth ⟨hlo, hnot⟩
          have hmax_nn : 0 ≤ max 0 a := le_max_left _ _
          have hmax_le : max 0 a ≤ |a| := max_le (abs_nonneg a) (le_abs_self a)
          have h1 : 0 ≤ t * max 0 a := mul_nonneg ht_nn hmax_nn
          have h2 : t * max 0 a ≤ t * |a| := mul_le_mul_of_nonneg_left hmax_le ht_nn
          exact ⟨by linarith, by linarith⟩
        · have hrm_lo : r_margin ≤ s := le_of_not_gt hlo
          have hmin_np : min 0 a ≤ 0 := min_le_left _ _
          have hmin_ge : -|a| ≤ min 0 a := le_min (neg_nonpos.mpr (abs_nonneg a)) (neg_abs_le a)
          have h1 : t * min 0 a ≤ 0 := mul_nonpos_of_nonneg_of_nonpos ht_nn hmin_np
          have h2 : -(t * |a|) ≤ t * min 0 a := by
            have := mul_le_mul_of_nonneg_left hmin_ge ht_nn; linarith
          exact ⟨by linarith, by linarith⟩
        · have hrm_lo : r_margin ≤ s := le_of_not_gt hlo
          have hrm_hi : r_margin ≤ w_corr - s := le_of_not_gt hhi
          have h1 : -(t * |a|) ≤ t * a := by
            have := mul_le_mul_of_nonneg_left (neg_abs_le a) ht_nn; linarith
          have h2 : t * a ≤ t * |a| := mul_le_mul_of_nonneg_left (le_abs_self a) ht_nn
          exact ⟨by linarith, by linarith⟩
    · set u_tang := wallTangentProj n gI
      set u_safe := corridorSafeProj p₀ n w_corr r_margin x gI
      set u_gate := contactGatedDrive r_gate (corridorWallDist p₀ n w_corr x) gI
      have hutang_n : inner ℝ u_tang n = 0 := by
        unfold u_tang wallTangentProj
        rw [real_inner_smul_left, horth', mul_zero]
      have hshift_tang : ∀ t : ℝ,
          inner ℝ ((x + t • u_tang) - p₀) n = inner ℝ (x - p₀) n ∧
          corridorWallDist p₀ n w_corr (x + t • u_tang) = corridorWallDist p₀ n w_corr x := by
        intro t
        have hs : inner ℝ ((x + t • u_tang) - p₀) n = inner ℝ (x - p₀) n := by
          rw [hshift u_tang t, hutang_n, mul_zero, add_zero]
        exact ⟨hs, by unfold corridorWallDist; rw [hs]⟩
      have hgt : inner ℝ gI u_tang = (inner ℝ gI (slQuarterTurn n)) ^ 2 := by
        unfold u_tang wallTangentProj
        rw [real_inner_smul_right, sq]
      have hgs : (inner ℝ gI (slQuarterTurn n)) ^ 2 ≤ inner ℝ gI u_safe := by
        unfold u_safe corridorSafeProj
        rw [inner_add_right, real_inner_smul_right, real_inner_smul_right, sq]
        have hnn := normalSafeCoeff_mul_nonneg (inner ℝ (x - p₀) n) w_corr r_margin (inner ℝ gI n)
        linarith
      refine ⟨hshift_tang, hgt, hgs, ?_, ?_⟩
      · intro hgate
        have hd_le : corridorWallDist p₀ n w_corr x ≤ w_corr / 2 := by
          unfold corridorWallDist
          by_cases h : inner ℝ (x - p₀) n ≤ w_corr / 2
          · exact le_trans (min_le_left _ _) h
          · exact le_trans (min_le_right _ _) (by linarith)
        have hlt : corridorWallDist p₀ n w_corr x < r_gate := lt_of_le_of_lt hd_le hgate
        have hu0 : u_gate = 0 := by simp [u_gate, contactGatedDrive, hlt]
        have hin0 : inner ℝ gI u_gate = 0 := by rw [hu0, inner_zero_right]
        have hd1 : HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_gate)) 0 0 := by
          have h := (hdir_all u_gate).1; rwa [hin0] at h
        have hd2 : HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • u_gate)) 0 0 := by
          have h := (hdir_all u_gate).2.1; rw [hin0, mul_zero] at h; exact h
        exact ⟨hu0, hd1, hd2⟩
      · intro hne
        have htang_pos : 0 < inner ℝ gI u_tang := by
          rw [hgt]; exact sq_pos_of_ne_zero hne
        have hsafe_pos : 0 < inner ℝ gI u_safe := lt_of_lt_of_le (sq_pos_of_ne_zero hne) hgs
        refine ⟨htang_pos, hsafe_pos, ?_, ?_⟩
        · obtain ⟨ε₁, hε₁, hinc1⟩ := (hdir_all u_tang).2.2 htang_pos
          refine ⟨ε₁, hε₁, fun t ht_pos ht_lt => ?_⟩
          have hs := (hshift_tang t).1
          rw [hs]
          exact ⟨hx_lo, hx_hi, (hinc1 t ht_pos ht_lt).1, (hinc1 t ht_pos ht_lt).2⟩
        · obtain ⟨ε_inc, hε_inc, hinc2⟩ := (hdir_all u_safe).2.2 hsafe_pos
          set s := inner ℝ (x - p₀) n
          set a := inner ℝ u_safe n
          have hden_pos : 0 < |a| + 1 := by positivity
          set δ_lo := s / (|a| + 1)
          set δ_hi := (w_corr - s) / (|a| + 1)
          have hδ_lo_pos : 0 < δ_lo := div_pos hx_lo hden_pos
          have hδ_hi_pos : 0 < δ_hi := div_pos (by linarith) hden_pos
          refine ⟨min ε_inc (min δ_lo δ_hi), lt_min hε_inc (lt_min hδ_lo_pos hδ_hi_pos),
            fun t ht_pos ht_lt => ?_⟩
          have ht_inc : t < ε_inc := lt_of_lt_of_le ht_lt (min_le_left _ _)
          have ht_lo : t < δ_lo :=
            lt_of_lt_of_le ht_lt (le_trans (min_le_right _ _) (min_le_left _ _))
          have ht_hi : t < δ_hi :=
            lt_of_lt_of_le ht_lt (le_trans (min_le_right _ _) (min_le_right _ _))
          have hta_le : t * a ≤ t * |a| :=
            mul_le_mul_of_nonneg_left (le_abs_self a) (le_of_lt ht_pos)
          have hta_ge : -(t * |a|) ≤ t * a := by
            have h := mul_le_mul_of_nonneg_left (neg_abs_le a) (le_of_lt ht_pos)
            linarith
          have h1 : t * (|a| + 1) < s := (lt_div_iff₀ hden_pos).mp ht_lo
          have h2 : t * (|a| + 1) < w_corr - s := (lt_div_iff₀ hden_pos).mp ht_hi
          have h_lo_new : 0 < inner ℝ ((x + t • u_safe) - p₀) n := by
            rw [hshift u_safe t]
            change 0 < s + t * a
            linarith
          have h_hi_new : inner ℝ ((x + t • u_safe) - p₀) n < w_corr := by
            rw [hshift u_safe t]
            change s + t * a < w_corr
            linarith
          exact ⟨h_lo_new, h_hi_new, (hinc2 t ht_pos ht_inc).1, (hinc2 t ht_pos ht_inc).2⟩

end CorridorDirectionalNovelty


/-! ============================================================================
    SECTION 4 — MULTI-SCALE CONDUCTANCE & DOORWAY NON-PINCHING TRANSMISSION
    ============================================================================ -/

section MultiscaleConductanceDoorway

/-- 1D full-cell doorway containment predicate (any-overlap wall inflation convention):
grid cell centered at `x₀ + k * h` of width `h` fits entirely inside open doorway `[a, b]`. -/
def cellFitsDoorway (a b x₀ h : ℝ) (k : ℤ) : Prop :=
  a ≤ x₀ + (k : ℝ) * h - h / 2 ∧ x₀ + (k : ℝ) * h + h / 2 ≤ b

/-- Single-hop screened-Poisson propagation ratio from neighbor `v` into site `u`:
`D * g(u, v) / (D * vertexDeg g u + κ u)`. -/
noncomputable def hopRatio {ι : Type*} [Fintype ι] (g : Coupling ι) (D : ℝ) (κ : ι → ℝ)
    (u v : ι) : ℝ :=
  D * (g u v : ℝ) / (D * vertexDeg g u + κ u)

/-- Explicit bipartite 2-room + `N`-candidate-doorway-cell conductance coupling derived directly
from `cellFitsDoorway`: room `Sum.inl 0` (goal room) and room `Sum.inl 1` (agent room) connect
to candidate doorway cell `Sum.inr k` (grid index `k_off + k`) with conductance `g₀` if and only
if `cellFitsDoorway a b x₀ h (k_off + k)` holds. -/
noncomputable def rasterDoorwayCoupling (N : ℕ) (a b x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) :
    Coupling (Fin 2 ⊕ Fin N) := by
  classical
  exact fun u v =>
    match u, v with
    | Sum.inl _, Sum.inr k =>
        if cellFitsDoorway a b x₀ h (k_off + (k : ℤ)) then g₀ else 0
    | Sum.inr k, Sum.inl _ =>
        if cellFitsDoorway a b x₀ h (k_off + (k : ℤ)) then g₀ else 0
    | _, _ => 0

private lemma rasterDoorwayCoupling_symm (N : ℕ) (a b x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal)
    (u v : Fin 2 ⊕ Fin N) :
    rasterDoorwayCoupling N a b x₀ h k_off g₀ u v
      = rasterDoorwayCoupling N a b x₀ h k_off g₀ v u := by
  cases u <;> cases v <;> rfl

private lemma doorway_cell_containment_threshold (a b h : ℝ) (hh : 0 < h) :
    (∀ (x₀ : ℝ) (k : ℤ),
      (∀ y : ℝ, x₀ + (k : ℝ) * h - h / 2 ≤ y → y ≤ x₀ + (k : ℝ) * h + h / 2 → a ≤ y ∧ y ≤ b) ↔
        cellFitsDoorway a b x₀ h k) ∧
    ((∀ x₀ : ℝ, ∃ k : ℤ, cellFitsDoorway a b x₀ h k) ↔ h ≤ (b - a) / 2) ∧
    ((b - a) / 2 < h → ∀ k : ℤ, ¬ cellFitsDoorway a b ((a + b - h) / 2) h k) := by
  have hinterval : ∀ (x₀ : ℝ) (k : ℤ),
      (∀ y : ℝ, x₀ + (k : ℝ) * h - h / 2 ≤ y → y ≤ x₀ + (k : ℝ) * h + h / 2 → a ≤ y ∧ y ≤ b) ↔
        cellFitsDoorway a b x₀ h k := by
    intro x₀ k
    constructor
    · intro hall
      have hlo := hall (x₀ + (k : ℝ) * h - h / 2) le_rfl (by linarith)
      have hhi := hall (x₀ + (k : ℝ) * h + h / 2) (by linarith) le_rfl
      exact ⟨hlo.1, hhi.2⟩
    · intro hfit y hy1 hy2
      exact ⟨by linarith [hfit.1], by linarith [hfit.2]⟩
  have hpinch : (b - a) / 2 < h → ∀ k : ℤ, ¬ cellFitsDoorway a b ((a + b - h) / 2) h k := by
    intro hcoarse k hfit
    rcases hfit with ⟨h1, h2⟩
    by_cases hk : k ≤ 0
    · have hkR : (k : ℝ) ≤ 0 := Int.cast_nonpos.mpr hk
      have hkh : (k : ℝ) * h ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hkR (le_of_lt hh)
      linarith
    · have hk1 : (1 : ℤ) ≤ k := by omega
      have hkR : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk1
      have hkh : h ≤ (k : ℝ) * h := by nlinarith
      linarith
  refine ⟨hinterval, ⟨fun hall => ?_, fun hfine x₀ => ?_⟩, hpinch⟩
  · by_contra hnot
    push Not at hnot
    obtain ⟨k, hk⟩ := hall ((a + b - h) / 2)
    exact hpinch hnot k hk
  · set k : ℤ := ⌈(a + h / 2 - x₀) / h⌉
    have hge : (a + h / 2 - x₀) / h ≤ (k : ℝ) := Int.le_ceil _
    have hlt : (k : ℝ) < (a + h / 2 - x₀) / h + 1 := Int.ceil_lt_add_one _
    have h1 : a + h / 2 - x₀ ≤ (k : ℝ) * h := (div_le_iff₀ hh).mp hge
    have h2 : (k : ℝ) * h < a + h / 2 - x₀ + h := by
      have hmul := mul_lt_mul_of_pos_right hlt hh
      rw [add_mul, div_mul_cancel₀ _ hh.ne', one_mul] at hmul
      exact hmul
    exact ⟨k, by linarith, by linarith⟩

private lemma screenedLaplacian_eq_deg_sub {ι : Type*} [Fintype ι]
    (g : Coupling ι) (D : ℝ) (κ ψ : ι → ℝ) (u : ι) :
    screenedLaplacian g D κ ψ u
      = (D * vertexDeg g u + κ u) * ψ u - D * ∑ v : ι, (g u v : ℝ) * ψ v := by
  unfold screenedLaplacian vertexDeg
  have hsum : ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)
      = (∑ v : ι, (g u v : ℝ)) * ψ u - ∑ v : ι, (g u v : ℝ) * ψ v := by
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun v _ => by ring
  rw [hsum]
  ring

private lemma vertexDeg_nonneg {ι : Type*} [Fintype ι] (g : Coupling ι) (u : ι) :
    0 ≤ vertexDeg g u :=
  Finset.sum_nonneg fun v _ => NNReal.coe_nonneg (g u v)

private lemma screened_source_and_hop_lower_bounds {ι : Type*} [Fintype ι]
    (g : Coupling ι) {D : ℝ} (hD : 0 ≤ D)
    (κ S ψ_star : ι → ℝ) (hκ : ∀ u, 0 < κ u) (hS : ∀ u, 0 ≤ S u)
    (hsol : screenedLaplacian g D κ ψ_star = S) (u : ι) :
    0 < D * vertexDeg g u + κ u ∧
    S u / (D * vertexDeg g u + κ u) ≤ ψ_star u ∧
    ∀ v : ι, hopRatio g D κ u v * ψ_star v ≤ ψ_star u := by
  have hnn : ∀ x : ι, 0 ≤ ψ_star x :=
    m_matrix_nonneg_of_source_nonneg g hD κ S ψ_star hκ hS hsol
  have hden_pos : 0 < D * vertexDeg g u + κ u := by
    have hdeg := vertexDeg_nonneg g u
    have := mul_nonneg hD hdeg
    linarith [hκ u]
  have heq : (D * vertexDeg g u + κ u) * ψ_star u
      = S u + D * ∑ w : ι, (g u w : ℝ) * ψ_star w := by
    have h := congrFun hsol u
    rw [screenedLaplacian_eq_deg_sub] at h
    linarith
  have hsum_nn : 0 ≤ ∑ w : ι, (g u w : ℝ) * ψ_star w :=
    Finset.sum_nonneg fun w _ => mul_nonneg (NNReal.coe_nonneg _) (hnn w)
  have hsrc : S u / (D * vertexDeg g u + κ u) ≤ ψ_star u := by
    rw [div_le_iff₀ hden_pos]
    have hDsum := mul_nonneg hD hsum_nn
    linarith
  refine ⟨hden_pos, hsrc, fun v => ?_⟩
  unfold hopRatio
  rw [div_mul_eq_mul_div, div_le_iff₀ hden_pos]
  have hsingle : (g u v : ℝ) * ψ_star v ≤ ∑ w : ι, (g u w : ℝ) * ψ_star w :=
    Finset.single_le_sum (fun w _ => mul_nonneg (NNReal.coe_nonneg _) (hnn w)) (Finset.mem_univ v)
  have hDle : D * ((g u v : ℝ) * ψ_star v) ≤ D * ∑ w : ι, (g u w : ℝ) * ψ_star w :=
    mul_le_mul_of_nonneg_left hsingle hD
  linarith [hS u]

private lemma screened_L_hop_lower_bound {ι : Type*} [Fintype ι]
    (g : Coupling ι) {D : ℝ} (hD : 0 ≤ D)
    (κ S ψ_star : ι → ℝ) (hκ : ∀ u, 0 < κ u) (hS : ∀ u, 0 ≤ S u)
    (hsol : screenedLaplacian g D κ ψ_star = S)
    {g_min d_max κ_max : ℝ} (hg_min : 0 ≤ g_min) :
    ∀ (L : ℕ) (p : Fin (L + 1) → ι),
      (∀ i : Fin L, g_min ≤ (g (p i.succ) (p i.castSucc) : ℝ)) →
      (∀ i : Fin (L + 1), vertexDeg g (p i) ≤ d_max) →
      (∀ i : Fin (L + 1), κ (p i) ≤ κ_max) →
      0 < D * d_max + κ_max ∧
      (D * g_min / (D * d_max + κ_max)) ^ L * (S (p 0) / (D * d_max + κ_max))
        ≤ ψ_star (p (Fin.last L)) := by
  have hnn : ∀ x : ι, 0 ≤ ψ_star x :=
    m_matrix_nonneg_of_source_nonneg g hD κ S ψ_star hκ hS hsol
  intro L
  induction L with
  | zero =>
    intro p _ hdeg hκle
    have h0 := screened_source_and_hop_lower_bounds g hD κ S ψ_star hκ hS hsol (p 0)
    have hden_le : D * vertexDeg g (p 0) + κ (p 0) ≤ D * d_max + κ_max := by
      have := mul_le_mul_of_nonneg_left (hdeg 0) hD
      linarith [hκle 0]
    have hden_pos : 0 < D * d_max + κ_max := lt_of_lt_of_le h0.1 hden_le
    refine ⟨hden_pos, ?_⟩
    simp only [pow_zero, one_mul, Fin.last_zero]
    have hmono : S (p 0) / (D * d_max + κ_max) ≤ S (p 0) / (D * vertexDeg g (p 0) + κ (p 0)) :=
      div_le_div_of_nonneg_left (hS (p 0)) h0.1 hden_le
    exact le_trans hmono h0.2.1
  | succ L ih =>
    intro p hbond hdeg hκle
    let p_pre : Fin (L + 1) → ι := fun i => p i.castSucc
    have ih_res := ih p_pre
      (fun i => by
        dsimp only [p_pre]
        rw [← Fin.succ_castSucc]
        exact hbond i.castSucc)
      (fun i => hdeg i.castSucc)
      (fun i => hκle i.castSucc)
    have hden_pos : 0 < D * d_max + κ_max := ih_res.1
    have hlast := screened_source_and_hop_lower_bounds g hD κ S ψ_star hκ hS hsol (p (Fin.last (L + 1)))
    have hden_last_le : D * vertexDeg g (p (Fin.last (L + 1))) + κ (p (Fin.last (L + 1)))
        ≤ D * d_max + κ_max := by
      have := mul_le_mul_of_nonneg_left (hdeg (Fin.last (L + 1))) hD
      linarith [hκle (Fin.last (L + 1))]
    have hbond_last : g_min ≤ (g (p (Fin.last (L + 1))) (p (Fin.last L).castSucc) : ℝ) := by
      simpa [Fin.succ_last] using hbond (Fin.last L)
    have hr_le : D * g_min / (D * d_max + κ_max)
        ≤ hopRatio g D κ (p (Fin.last (L + 1))) (p (Fin.last L).castSucc) := by
      unfold hopRatio
      have hnum_le : D * g_min ≤ D * (g (p (Fin.last (L + 1))) (p (Fin.last L).castSucc) : ℝ) :=
        mul_le_mul_of_nonneg_left hbond_last hD
      calc D * g_min / (D * d_max + κ_max)
          ≤ D * g_min / (D * vertexDeg g (p (Fin.last (L + 1))) + κ (p (Fin.last (L + 1)))) :=
            div_le_div_of_nonneg_left (mul_nonneg hD hg_min) hlast.1 hden_last_le
        _ ≤ D * (g (p (Fin.last (L + 1))) (p (Fin.last L).castSucc) : ℝ)
              / (D * vertexDeg g (p (Fin.last (L + 1))) + κ (p (Fin.last (L + 1)))) :=
            div_le_div_of_nonneg_right hnum_le (le_of_lt hlast.1)
    have hr_nn : 0 ≤ D * g_min / (D * d_max + κ_max) :=
      div_nonneg (mul_nonneg hD hg_min) (le_of_lt hden_pos)
    refine ⟨hden_pos, ?_⟩
    have h0_eq : p_pre 0 = p 0 := rfl
    have hlast_eq : p_pre (Fin.last L) = p (Fin.last L).castSucc := rfl
    calc (D * g_min / (D * d_max + κ_max)) ^ (L + 1) * (S (p 0) / (D * d_max + κ_max))
        = (D * g_min / (D * d_max + κ_max)) *
            ((D * g_min / (D * d_max + κ_max)) ^ L * (S (p_pre 0) / (D * d_max + κ_max))) := by
          rw [pow_succ', h0_eq]; ring
      _ ≤ (D * g_min / (D * d_max + κ_max)) * ψ_star (p_pre (Fin.last L)) :=
          mul_le_mul_of_nonneg_left ih_res.2 hr_nn
      _ ≤ hopRatio g D κ (p (Fin.last (L + 1))) (p (Fin.last L).castSucc)
            * ψ_star (p (Fin.last L).castSucc) := by
          rw [hlast_eq]
          exact mul_le_mul_of_nonneg_right hr_le (hnn _)
      _ ≤ ψ_star (p (Fin.last (L + 1))) := hlast.2.2 (p (Fin.last L).castSucc)

private lemma screened_source_free_damping_upper_bound {ι : Type*} [Fintype ι]
    (g : Coupling ι) {D : ℝ} (hD : 0 ≤ D)
    (κ S ψ_star : ι → ℝ)
    (hsol : screenedLaplacian g D κ ψ_star = S)
    {u : ι} (hSu : S u = 0)
    {d_max κ_min B : ℝ} (hdeg : vertexDeg g u ≤ d_max)
    (hκ_min_pos : 0 < κ_min) (hκ_le : κ_min ≤ κ u)
    (hB_nn : 0 ≤ B) (hnb : ∀ v : ι, 0 < (g u v : ℝ) → ψ_star v ≤ B) :
    0 < D * d_max + κ_min ∧
    D * d_max / (D * d_max + κ_min) < 1 ∧
    ψ_star u ≤ (D * d_max / (D * d_max + κ_min)) * B := by
  have hdeg_nn : 0 ≤ vertexDeg g u := vertexDeg_nonneg g u
  have hd_nn : 0 ≤ d_max := le_trans hdeg_nn hdeg
  have hDd_nn : 0 ≤ D * d_max := mul_nonneg hD hd_nn
  have hden_m_pos : 0 < D * d_max + κ_min := by linarith
  have hden_u_pos : 0 < D * vertexDeg g u + κ u := by
    have := mul_nonneg hD hdeg_nn; linarith
  have hlt1 : D * d_max / (D * d_max + κ_min) < 1 := by
    rw [div_lt_one hden_m_pos]; linarith
  have hsum_le : ∑ v : ι, (g u v : ℝ) * ψ_star v ≤ vertexDeg g u * B := by
    unfold vertexDeg
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun v _ => ?_
    rcases (NNReal.coe_nonneg (g u v)).lt_or_eq with hpos | hzero
    · exact mul_le_mul_of_nonneg_left (hnb v hpos) (le_of_lt hpos)
    · rw [← hzero, zero_mul, zero_mul]
  have heq : (D * vertexDeg g u + κ u) * ψ_star u = D * ∑ v : ι, (g u v : ℝ) * ψ_star v := by
    have h := congrFun hsol u
    rw [screenedLaplacian_eq_deg_sub, hSu] at h
    linarith
  have hψ_le_u : ψ_star u ≤ (D * vertexDeg g u / (D * vertexDeg g u + κ u)) * B := by
    rw [div_mul_eq_mul_div, le_div_iff₀ hden_u_pos, mul_comm (ψ_star u)]
    have := mul_le_mul_of_nonneg_left hsum_le hD
    linarith
  have hfrac_le : D * vertexDeg g u / (D * vertexDeg g u + κ u)
      ≤ D * d_max / (D * d_max + κ_min) := by
    rw [div_le_div_iff₀ hden_u_pos hden_m_pos]
    have hDdeg_le : D * vertexDeg g u ≤ D * d_max := mul_le_mul_of_nonneg_left hdeg hD
    have hDdeg_nn : 0 ≤ D * vertexDeg g u := mul_nonneg hD hdeg_nn
    have hcross : D * vertexDeg g u * κ_min ≤ D * d_max * κ u :=
      mul_le_mul hDdeg_le hκ_le (le_of_lt hκ_min_pos) hDd_nn
    nlinarith
  refine ⟨hden_m_pos, hlt1, le_trans hψ_le_u (mul_le_mul_of_nonneg_right hfrac_le hB_nn)⟩

/-- **THEOREM 4 (MULTI-SCALE CONDUCTANCE & RESOLUTION NON-PINCHING DOORWAY TRANSMISSION).**
Rooted in `SpatialConductanceNavigation` (`screenedLaplacian`, `bondFlux`, `bondStep`, `vertexDeg`,
`hopRatio`) and `Coupling`, via the explicit rasterized doorway coupling `rasterDoorwayCoupling`:
1. **(a) Full-cell containment threshold, causal rasterization-to-PDE bridge & general cut-blackout:**
   - **(a1) Sharp 1D doorway containment threshold:** for step `h > 0`, full cell inclusion
     `[x₀ + k*h - h/2, x₀ + k*h + h/2] ⊆ [a, b]` is equivalent to `cellFitsDoorway a b x₀ h k`;
     guaranteed existence of an open cell for every grid phase `x₀` is equivalent to `h ≤ (b - a) / 2`,
     and whenever `(b - a) / 2 < h` the adversarial phase `x₀ = (a + b - h) / 2` pinches EVERY cell `k`;
   - **(a2) Direct causal rasterization-to-PDE bridge (`rasterDoorwayCoupling`):**
     - when `(b - a) / 2 < h` at phase `x₀ = (a + b - h) / 2`, `¬ cellFitsDoorway` PROVES the cut
       condition for `{Sum.inl 1}`, yielding unique equilibrium with `ψ* (Sum.inl 1) = 0` and zero flux;
     - conversely, when `0 < h ≤ (b - a) / 2` (`1 ≤ N`, `0 < g₀`, `0 < D`, `0 < κ`, `0 ≤ S`,
       `0 < S (Sum.inl 0)`), for EVERY phase `x₀` there exists an integer shift `k_off` whose
       `rasterDoorwayCoupling` has a unique equilibrium with `0 < ψ* (Sum.inl 1)` and, whenever
       `S (Sum.inl 1) = 0`, an open doorway cell `k` with `cellFitsDoorway` and
       `0 < bondFlux g ψ* (Sum.inl 1) (Sum.inr k)`;
   - **(a3) General cut-partition uniqueness & blackout:** on any finite symmetric `g : Coupling ι`
     with zero-conductance cut `A` (`D ≥ 0`, `κ > 0`, `S|_A = 0`), there exists a unique solution `ψ*`
     to `screenedLaplacian g D κ ψ* = S`, and every solution has `ψ* = 0` on `A` and zero `bondFlux`
     on all edges incident to `A`;
2. **(b) Resolved doorway transmission, multi-hop decay & upper bounds, and M-matrix dominance:**
   - **(b1) Open doorway transmission & unique-doorway arrival flux:** whenever `u_goal` (`0 < S u_goal`)
     reaches `v_d ∉ A`, open doorway bond `0 < g v_d u_d` enters `u_d ∈ A`, and `u` is reachable from
     `u_d`, `0 < ψ* u`; if `S|_A = 0` and `(u_d, v_d)` is the unique open cross-cut bond, then
     `ψ* u_d < ψ* v_d` and `0 < bondFlux g ψ* u_d v_d`;
   - **(b2) Source lower bound, `hopRatio` bound, `L`-hop geometric lower bound, source-free 1-hop
     damping upper bound & screening-factor monotonicity:**
     - `S u / (D * vertexDeg g u + κ u) ≤ ψ* u` and `hopRatio g D κ u v * ψ* v ≤ ψ* u`;
     - along any `L`-hop path `p` with conductance floor `g_min ≥ 0`, degree cap `d_max`, screening
       cap `κ_max`: `(D * g_min / (D * d_max + κ_max)) ^ L * (S (p 0) / (D * d_max + κ_max)) ≤ ψ* (p (Fin.last L))`;
     - at any source-free site `u` (`S u = 0`) with `vertexDeg g u ≤ d_max`, `0 < κ_min ≤ κ u`, and
       neighbor ceiling `B ≥ 0`: `ψ* u ≤ (D * d_max / (D * d_max + κ_min)) * B` with factor `< 1`;
     - shrinking screening (`0 < κ₁ < κ₂`) strictly increases BOTH the per-hop ratio
       `D * g_min / (D * d_max + κ)` AND the full `L`-hop bound
       `(D * g_min / (D * d_max + κ)) ^ L * (S₀ / (D * d_max + κ))` (`0 < S₀`);
   - **(b3) M-matrix multi-scale screening dominance:** for `0 < κ₁ u ≤ κ₂ u` everywhere (`S ≥ 0`),
     `ψ₂ u ≤ ψ₁ u` pointwise, and whenever `κ₁ u₀ < κ₂ u₀` at a site `u₀` with `0 < ψ₂ u₀`,
     `ψ₂ u < ψ₁ u` strictly at every site `u` reachable from `u₀` via `bondStep g`. -/
theorem multiscale_conductance_doorway_nonpinching :
    -- (a1) Sharp 1D full-cell doorway containment threshold
    ((∀ (a b h : ℝ), 0 < h →
        (∀ (x₀ : ℝ) (k : ℤ),
          (∀ y : ℝ, x₀ + (k : ℝ) * h - h / 2 ≤ y → y ≤ x₀ + (k : ℝ) * h + h / 2 → a ≤ y ∧ y ≤ b) ↔
            cellFitsDoorway a b x₀ h k) ∧
        ((∀ x₀ : ℝ, ∃ k : ℤ, cellFitsDoorway a b x₀ h k) ↔ h ≤ (b - a) / 2) ∧
        ((b - a) / 2 < h → ∀ k : ℤ, ¬ cellFitsDoorway a b ((a + b - h) / 2) h k)) ∧
     -- (a2) Direct causal rasterization-to-PDE bridge (coarse blackout vs resolved open transmission)
     ((∀ (N : ℕ) (a b h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
          (κ S : (Fin 2 ⊕ Fin N) → ℝ),
          0 < h → (b - a) / 2 < h → 0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
          let g := rasterDoorwayCoupling N a b ((a + b - h) / 2) h k_off g₀
          (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
          (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
            ψ_star (Sum.inl 1) = 0 ∧
            ∀ v, bondFlux g ψ_star (Sum.inl 1) v = 0 ∧ bondFlux g ψ_star v (Sum.inl 1) = 0)) ∧
      (∀ (N : ℕ), 1 ≤ N → ∀ (a b x₀ h : ℝ) (g₀ : NNReal) (D : ℝ)
          (κ S : (Fin 2 ⊕ Fin N) → ℝ),
          0 < h → h ≤ (b - a) / 2 → 0 < (g₀ : ℝ) → 0 < D →
          (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) → 0 < S (Sum.inl 0) →
          ∃ k_off : ℤ,
            let g := rasterDoorwayCoupling N a b x₀ h k_off g₀
            (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
            (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
              0 < ψ_star (Sum.inl 1) ∧
              (S (Sum.inl 1) = 0 →
                ∃ k : Fin N,
                  cellFitsDoorway a b x₀ h (k_off + (k : ℤ)) ∧
                  0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr k))))) ∧
     -- (a3) General cut-partition uniqueness & zero-signal blackout
     (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (g : Coupling ι), (∀ u v, g u v = g v u) → ∀ {D : ℝ}, 0 ≤ D →
        ∀ (κ S : ι → ℝ), (∀ u, 0 < κ u) → ∀ (A : Finset ι),
        (∀ u ∈ A, ∀ v, v ∉ A → g u v = 0) →
        (∀ u ∈ A, S u = 0) →
        (∃! ψ_star : ι → ℝ, screenedLaplacian g D κ ψ_star = S) ∧
        (∀ ψ_star : ι → ℝ, screenedLaplacian g D κ ψ_star = S →
          (∀ u ∈ A, ψ_star u = 0) ∧
          (∀ u ∈ A, ∀ v : ι, bondFlux g ψ_star u v = 0 ∧ bondFlux g ψ_star v u = 0)))) ∧
    -- (b1) General open doorway positive transmission & unique-doorway positive arrival flux
    ((∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (g : Coupling ι), (∀ u v, g u v = g v u) → ∀ {D : ℝ}, 0 < D →
        ∀ (κ S ψ_star : ι → ℝ), (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
        screenedLaplacian g D κ ψ_star = S →
        ∀ (A : Finset ι) (u_goal v_d u_d : ι),
        0 < S u_goal →
        Relation.ReflTransGen (bondStep g) u_goal v_d →
        v_d ∉ A → u_d ∈ A → 0 < (g v_d u_d : ℝ) →
        (∀ u : ι, Relation.ReflTransGen (bondStep g) u_d u → 0 < ψ_star u) ∧
        ((∀ u ∈ A, S u = 0) →
          (∀ u ∈ A, ∀ v, v ∉ A → 0 < (g u v : ℝ) → u = u_d ∧ v = v_d) →
          ψ_star u_d < ψ_star v_d ∧ 0 < bondFlux g ψ_star u_d v_d)) ∧
     -- (b2) Source bound, hopRatio bound, L-hop lower bound, source-free damping upper bound & κ-monotonicity
     ((∀ {ι : Type} [Fintype ι]
          (g : Coupling ι) {D : ℝ}, 0 ≤ D →
          ∀ (κ S ψ_star : ι → ℝ), (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
          screenedLaplacian g D κ ψ_star = S → ∀ (u : ι),
          0 < D * vertexDeg g u + κ u ∧
          S u / (D * vertexDeg g u + κ u) ≤ ψ_star u ∧
          ∀ v : ι, hopRatio g D κ u v * ψ_star v ≤ ψ_star u) ∧
      (∀ {ι : Type} [Fintype ι]
          (g : Coupling ι) {D : ℝ}, 0 ≤ D →
          ∀ (κ S ψ_star : ι → ℝ), (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
          screenedLaplacian g D κ ψ_star = S →
          ∀ {g_min d_max κ_max : ℝ}, 0 ≤ g_min →
          ∀ (L : ℕ) (p : Fin (L + 1) → ι),
          (∀ i : Fin L, g_min ≤ (g (p i.succ) (p i.castSucc) : ℝ)) →
          (∀ i : Fin (L + 1), vertexDeg g (p i) ≤ d_max) →
          (∀ i : Fin (L + 1), κ (p i) ≤ κ_max) →
          0 < D * d_max + κ_max ∧
          (D * g_min / (D * d_max + κ_max)) ^ L * (S (p 0) / (D * d_max + κ_max))
            ≤ ψ_star (p (Fin.last L))) ∧
      (∀ {ι : Type} [Fintype ι]
          (g : Coupling ι) {D : ℝ}, 0 ≤ D →
          ∀ (κ S ψ_star : ι → ℝ),
          screenedLaplacian g D κ ψ_star = S →
          ∀ {u : ι}, S u = 0 →
          ∀ {d_max κ_min B : ℝ}, vertexDeg g u ≤ d_max →
          0 < κ_min → κ_min ≤ κ u →
          0 ≤ B → (∀ v : ι, 0 < (g u v : ℝ) → ψ_star v ≤ B) →
          0 < D * d_max + κ_min ∧
          D * d_max / (D * d_max + κ_min) < 1 ∧
          ψ_star u ≤ (D * d_max / (D * d_max + κ_min)) * B) ∧
      (∀ (D g_min d_max κ₁ κ₂ S₀ : ℝ) (L : ℕ),
          0 < D → 0 < g_min → 0 ≤ d_max → 0 < κ₁ → κ₁ < κ₂ → 0 < S₀ →
          D * g_min / (D * d_max + κ₂) < D * g_min / (D * d_max + κ₁) ∧
          (D * g_min / (D * d_max + κ₂)) ^ L * (S₀ / (D * d_max + κ₂))
            < (D * g_min / (D * d_max + κ₁)) ^ L * (S₀ / (D * d_max + κ₁)))) ∧
     -- (b3) M-matrix multi-scale screening dominance
     (∀ {ι : Type} [Fintype ι]
        (g : Coupling ι), (∀ u v, g u v = g v u) → ∀ {D : ℝ}, 0 < D →
        ∀ (κ₁ κ₂ S ψ₁ ψ₂ : ι → ℝ),
        (∀ u, 0 < κ₁ u) → (∀ u, κ₁ u ≤ κ₂ u) → (∀ u, 0 ≤ S u) →
        screenedLaplacian g D κ₁ ψ₁ = S →
        screenedLaplacian g D κ₂ ψ₂ = S →
        (∀ u : ι, ψ₂ u ≤ ψ₁ u) ∧
        (∀ u₀ : ι, κ₁ u₀ < κ₂ u₀ → 0 < ψ₂ u₀ →
          ∀ u : ι, Relation.ReflTransGen (bondStep g) u₀ u → ψ₂ u < ψ₁ u))) := by
  have hcut_gen : ∀ {ι : Type} [Fintype ι] [DecidableEq ι]
      (g : Coupling ι), (∀ u v, g u v = g v u) → ∀ {D : ℝ}, 0 ≤ D →
      ∀ (κ S : ι → ℝ), (∀ u, 0 < κ u) → ∀ (A : Finset ι),
      (∀ u ∈ A, ∀ v, v ∉ A → g u v = 0) →
      (∀ u ∈ A, S u = 0) →
      (∃! ψ_star : ι → ℝ, screenedLaplacian g D κ ψ_star = S) ∧
      (∀ ψ_star : ι → ℝ, screenedLaplacian g D κ ψ_star = S →
        (∀ u ∈ A, ψ_star u = 0) ∧
        (∀ u ∈ A, ∀ v : ι, bondFlux g ψ_star u v = 0 ∧ bondFlux g ψ_star v u = 0)) := by
    intro ι _ _ g hg D hD κ S hκ A hcut hSA
    refine ⟨(screenedLaplacian_bijective g hg hD κ hκ).2 S, fun ψ_star hsol => ?_⟩
    have hdec := zero_flux_and_component_decoupling_across_cut g hg hD κ S ψ_star hκ A hcut
    have hzeroA : ∀ u ∈ A, ψ_star u = 0 := hdec.2.2.1 hsol hSA
    refine ⟨hzeroA, fun u hu v => ?_⟩
    by_cases hv : v ∈ A
    · simp [bondFlux, hzeroA u hu, hzeroA v hv]
    · exact hdec.2.2.2 ψ_star u hu v hv
  refine ⟨⟨doorway_cell_containment_threshold, ⟨?_, ?_⟩, hcut_gen⟩,
    ⟨?_, ⟨?_, ?_, ?_, ?_⟩, ?_⟩⟩
  · -- (a2a) Coarse-grid rasterized blackout via ¬ cellFitsDoorway → cut condition
    intro N a b h k_off g₀ D κ S hh hcoarse hD hκ hS1
    dsimp only
    set x₀ := (a + b - h) / 2
    set g := rasterDoorwayCoupling N a b x₀ h k_off g₀
    have hg : ∀ u v, g u v = g v u := rasterDoorwayCoupling_symm N a b x₀ h k_off g₀
    have hpinch : ∀ k : ℤ, ¬ cellFitsDoorway a b x₀ h k :=
      (doorway_cell_containment_threshold a b h hh).2.2 hcoarse
    set A : Finset (Fin 2 ⊕ Fin N) := {Sum.inl 1}
    have hcutA : ∀ u ∈ A, ∀ v, v ∉ A → g u v = 0 := by
      intro u hu v _
      rw [Finset.mem_singleton] at hu
      subst hu
      cases v with
      | inl r => rfl
      | inr k =>
        dsimp only [g, rasterDoorwayCoupling]
        exact if_neg (hpinch (k_off + (k : ℤ)))
    have hSA : ∀ u ∈ A, S u = 0 := by
      intro u hu
      rw [Finset.mem_singleton] at hu
      rw [hu]; exact hS1
    have hres := hcut_gen g hg hD κ S hκ A hcutA hSA
    refine ⟨hres.1, fun ψ_star hsol => ?_⟩
    have hbl := hres.2 ψ_star hsol
    exact ⟨hbl.1 (Sum.inl 1) (Finset.mem_singleton_self _),
      fun v => hbl.2 (Sum.inl 1) (Finset.mem_singleton_self _) v⟩
  · -- (a2b) Resolved rasterized doorway transmission & positive open-doorway flux
    intro N hN a b x₀ h g₀ D κ S hh hfine hg0 hD hκ hS hS0
    obtain ⟨k_open, hk_open⟩ :=
      (doorway_cell_containment_threshold a b h hh).2.1.mpr hfine x₀
    refine ⟨k_open, ?_⟩
    dsimp only
    set g := rasterDoorwayCoupling N a b x₀ h k_open g₀
    have hg : ∀ u v, g u v = g v u := rasterDoorwayCoupling_symm N a b x₀ h k_open g₀
    refine ⟨(screenedLaplacian_bijective g hg (le_of_lt hD) κ hκ).2 S, fun ψ_star hsol => ?_⟩
    set c0 : Fin N := ⟨0, by omega⟩
    have hfit0 : cellFitsDoorway a b x₀ h (k_open + (c0 : ℤ)) := by
      simpa [c0] using hk_open
    have hg_0c : 0 < (g (Sum.inl 0) (Sum.inr c0) : ℝ) := by
      have heq : g (Sum.inl 0) (Sum.inr c0) = g₀ := by
        dsimp only [g, rasterDoorwayCoupling]
        exact if_pos hfit0
      rw [heq]; exact hg0
    have hg_c1 : 0 < (g (Sum.inr c0) (Sum.inl 1) : ℝ) := by
      have heq : g (Sum.inr c0) (Sum.inl 1) = g₀ := by
        dsimp only [g, rasterDoorwayCoupling]
        exact if_pos hfit0
      rw [heq]; exact hg0
    have hreach : Relation.ReflTransGen (bondStep g) (Sum.inl 0) (Sum.inl 1) :=
      Relation.ReflTransGen.tail (Relation.ReflTransGen.single hg_0c) hg_c1
    have hψ1_pos : 0 < ψ_star (Sum.inl 1) :=
      strict_positivity_on_connected_component g hg hD κ S ψ_star hκ hS hsol hS0 hreach
    refine ⟨hψ1_pos, fun hS1 => ?_⟩
    obtain ⟨v, hgv, hψ_lt, _⟩ :=
      (no_spurious_interior_maxima g hD κ S ψ_star hκ hsol hS1 hψ1_pos).1.2
    cases v with
    | inl r =>
      have hzero : (g (Sum.inl 1) (Sum.inl r) : ℝ) = 0 := by
        change ((0 : NNReal) : ℝ) = 0; simp
      linarith
    | inr k =>
      have hfit_k : cellFitsDoorway a b x₀ h (k_open + (k : ℤ)) := by
        by_contra hnot
        have hzero : g (Sum.inl 1) (Sum.inr k) = 0 := by
          dsimp only [g, rasterDoorwayCoupling]
          exact if_neg hnot
        rw [hzero] at hgv
        simp at hgv
      refine ⟨k, hfit_k, ?_⟩
      unfold bondFlux
      exact mul_pos hgv (sub_pos.mpr hψ_lt)
  · -- (b1) General open doorway transmission & unique-doorway positive arrival flux
    intro ι _ _ g hg D hD κ S ψ_star hκ hS hsol A u_goal v_d u_d hSgoal hreach_g hv_out hu_in hbond_d
    have hstep_d : bondStep g v_d u_d := hbond_d
    have hreach_ud : Relation.ReflTransGen (bondStep g) u_goal u_d :=
      Relation.ReflTransGen.tail hreach_g hstep_d
    refine ⟨fun u hreach_u =>
      strict_positivity_on_connected_component g hg hD κ S ψ_star hκ hS hsol hSgoal
        (Relation.ReflTransGen.trans hreach_ud hreach_u), fun hSA huniq => ?_⟩
    have hψ_ud_pos : 0 < ψ_star u_d :=
      strict_positivity_on_connected_component g hg hD κ S ψ_star hκ hS hsol hSgoal hreach_ud
    obtain ⟨u_max, hu_max_in, hmax⟩ := Finset.exists_max_image A ψ_star ⟨u_d, hu_in⟩
    have hψ_max_pos : 0 < ψ_star u_max := lt_of_lt_of_le hψ_ud_pos (hmax u_d hu_in)
    obtain ⟨v_esc, hgv_esc, hψ_lt, _⟩ :=
      (no_spurious_interior_maxima g hD κ S ψ_star hκ hsol (hSA u_max hu_max_in) hψ_max_pos).1.2
    have hv_out_esc : v_esc ∉ A := by
      intro hv_in
      linarith [hmax v_esc hv_in]
    obtain ⟨hu_eq, hv_eq⟩ := huniq u_max hu_max_in v_esc hv_out_esc hgv_esc
    rw [hu_eq, hv_eq] at hψ_lt
    refine ⟨hψ_lt, ?_⟩
    unfold bondFlux
    have hbond_rev : 0 < (g u_d v_d : ℝ) := by rwa [hg u_d v_d]
    exact mul_pos hbond_rev (sub_pos.mpr hψ_lt)
  · -- (b2a) Source lower bound & single-hop hopRatio bound
    intro ι _ g D hD κ S ψ_star hκ hS hsol u
    exact screened_source_and_hop_lower_bounds g hD κ S ψ_star hκ hS hsol u
  · -- (b2b) L-hop geometric lower bound
    intro ι _ g D hD κ S ψ_star hκ hS hsol g_min d_max κ_max hg_min L p hbond hdeg hκle
    exact screened_L_hop_lower_bound g hD κ S ψ_star hκ hS hsol hg_min L p hbond hdeg hκle
  · -- (b2c) Source-free 1-hop damping upper bound
    intro ι _ g D hD κ S ψ_star hsol u hSu d_max κ_min B hdeg hκ_min_pos hκ_le hB_nn hnb
    exact screened_source_free_damping_upper_bound g hD κ S ψ_star hsol hSu hdeg hκ_min_pos
      hκ_le hB_nn hnb
  · -- (b2d) Strict monotonicity of per-hop ratio AND full L-hop lower bound in κ
    intro D g_min d_max κ₁ κ₂ S₀ L hD hg_min hd_max hκ₁ hκ12 hS0
    have hden1_pos : 0 < D * d_max + κ₁ := by
      have := mul_nonneg (le_of_lt hD) hd_max; linarith
    have hden2_pos : 0 < D * d_max + κ₂ := by linarith
    have hden_lt : D * d_max + κ₁ < D * d_max + κ₂ := by linarith
    have hr_lt : D * g_min / (D * d_max + κ₂) < D * g_min / (D * d_max + κ₁) :=
      div_lt_div_of_pos_left (mul_pos hD hg_min) hden1_pos hden_lt
    have hs_lt : S₀ / (D * d_max + κ₂) < S₀ / (D * d_max + κ₁) :=
      div_lt_div_of_pos_left hS0 hden1_pos hden_lt
    have hr2_pos : 0 < D * g_min / (D * d_max + κ₂) := div_pos (mul_pos hD hg_min) hden2_pos
    have hpow_le : (D * g_min / (D * d_max + κ₂)) ^ L ≤ (D * g_min / (D * d_max + κ₁)) ^ L :=
      pow_le_pow_left₀ (le_of_lt hr2_pos) (le_of_lt hr_lt) L
    have hpow2_pos : 0 < (D * g_min / (D * d_max + κ₂)) ^ L := pow_pos hr2_pos L
    have hs1_pos : 0 < S₀ / (D * d_max + κ₁) := div_pos hS0 hden1_pos
    refine ⟨hr_lt, ?_⟩
    calc (D * g_min / (D * d_max + κ₂)) ^ L * (S₀ / (D * d_max + κ₂))
        < (D * g_min / (D * d_max + κ₂)) ^ L * (S₀ / (D * d_max + κ₁)) :=
          mul_lt_mul_of_pos_left hs_lt hpow2_pos
      _ ≤ (D * g_min / (D * d_max + κ₁)) ^ L * (S₀ / (D * d_max + κ₁)) :=
          mul_le_mul_of_nonneg_right hpow_le (le_of_lt hs1_pos)
  · -- (b3) M-matrix multi-scale screening dominance
    intro ι _ g hg D hD κ₁ κ₂ S ψ₁ ψ₂ hκ₁ hκle hS hsol1 hsol2
    have hκ₂ : ∀ u, 0 < κ₂ u := fun u => lt_of_lt_of_le (hκ₁ u) (hκle u)
    have hψ₂_nn : ∀ u, 0 ≤ ψ₂ u :=
      m_matrix_nonneg_of_source_nonneg g (le_of_lt hD) κ₂ S ψ₂ hκ₂ hS hsol2
    set δ : ι → ℝ := fun u => ψ₁ u - ψ₂ u
    set S_δ : ι → ℝ := fun u => (κ₂ u - κ₁ u) * ψ₂ u
    have hSδ_nn : ∀ u, 0 ≤ S_δ u := fun u => mul_nonneg (sub_nonneg.mpr (hκle u)) (hψ₂_nn u)
    have hsol_δ : screenedLaplacian g D κ₁ δ = S_δ := by
      funext u
      have h1 := congrFun hsol1 u
      have h2 := congrFun hsol2 u
      unfold screenedLaplacian at h1 h2 ⊢
      have hsum_sub : ∑ v : ι, (g u v : ℝ) * (δ u - δ v)
          = (∑ v : ι, (g u v : ℝ) * (ψ₁ u - ψ₁ v))
            - (∑ v : ι, (g u v : ℝ) * (ψ₂ u - ψ₂ v)) := by
        rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun v _ => by dsimp only [δ]; ring
      rw [hsum_sub]
      dsimp only [δ, S_δ]
      linarith
    have hδ_nn : ∀ u, 0 ≤ δ u :=
      m_matrix_nonneg_of_source_nonneg g (le_of_lt hD) κ₁ S_δ δ hκ₁ hSδ_nn hsol_δ
    refine ⟨fun u => sub_nonneg.mp (hδ_nn u), fun u₀ hκlt hψ2pos u hreach => ?_⟩
    have hSδ_pos : 0 < S_δ u₀ := mul_pos (sub_pos.mpr hκlt) hψ2pos
    have hδ_pos : 0 < δ u :=
      strict_positivity_on_connected_component g hg hD κ₁ S_δ δ hκ₁ hSδ_nn hsol_δ hSδ_pos hreach
    linarith [hδ_pos]

end MultiscaleConductanceDoorway

/-! ============================================================================
    SECTION 5 — EXACT INVERSE-BATH-COVARIANCE WHITENING MAJORITY-HUB SUPPRESSION
    ============================================================================ -/

section InverseBathWhitening

/-- Two-cluster bath covariance matrix `G = ε I + N_maj u_maj u_majᵀ + N_min u_min u_minᵀ`. -/
def twoClusterBathCov {D : ℕ} (ε N_maj N_min : ℝ) (u_maj u_min : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  ε • (1 : Matrix (Fin D) (Fin D) ℝ)
    + N_maj • Matrix.vecMulVec u_maj u_maj
    + N_min • Matrix.vecMulVec u_min u_min

/-- Concrete integer-indexed two-cluster bath stream of length `n_maj + n_min`:
indices `0 .. n_maj - 1` emit `u_maj`, indices `n_maj .. n_maj + n_min - 1` emit `u_min`,
and indices `≥ n_maj + n_min` emit `0`. -/
def twoClusterBathSeq {D : ℕ} (n_maj n_min : ℕ) (u_maj u_min : Fin D → ℝ) : ℕ → Fin D → ℝ :=
  fun τ => if τ < n_maj then u_maj else if τ < n_maj + n_min then u_min else 0

/-- Unwhitened cluster bath sum `∑_{τ ∈ cluster} ⟨z_τ, q⟩` for a cluster of weight `N` and
prototype `u`. -/
def unwhitenedClusterScore {D : ℕ} (N : ℝ) (u q : Fin D → ℝ) : ℝ :=
  N * dotProduct u q

/-- Exact whitened cluster bath sum `∑_{τ ∈ cluster} ⟨z_τ, G⁻¹ q⟩` for a cluster of weight `N`
and prototype `u`. -/
noncomputable def whitenedClusterScore {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ)
    (N : ℝ) (u q : Fin D → ℝ) : ℝ :=
  N * dotProduct u (G⁻¹ *ᵥ q)

/-- Explicit bath-sum unwhitened score over majority events `τ ∈ range n_maj`. -/
def bathUnwhitenedMaj {D : ℕ} (n_maj n_min : ℕ) (u_maj u_min q : Fin D → ℝ) : ℝ :=
  ∑ τ ∈ Finset.range n_maj, dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) q

/-- Explicit bath-sum unwhitened score over minority events `τ ∈ Ico n_maj (n_maj + n_min)`. -/
def bathUnwhitenedMin {D : ℕ} (n_maj n_min : ℕ) (u_maj u_min q : Fin D → ℝ) : ℝ :=
  ∑ τ ∈ Finset.Ico n_maj (n_maj + n_min), dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) q

/-- Explicit bath-sum whitened score over majority events `τ ∈ range n_maj` using
`CausalBurgSM.causalGramSum`. -/
noncomputable def bathWhitenedMaj {D : ℕ} (ε : ℝ) (n_maj n_min : ℕ)
    (u_maj u_min q : Fin D → ℝ) : ℝ :=
  let G := causalGramSum ε (twoClusterBathSeq n_maj n_min u_maj u_min) (n_maj + n_min)
  ∑ τ ∈ Finset.range n_maj, dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) (G⁻¹ *ᵥ q)

/-- Explicit bath-sum whitened score over minority events `τ ∈ Ico n_maj (n_maj + n_min)` using
`CausalBurgSM.causalGramSum`. -/
noncomputable def bathWhitenedMin {D : ℕ} (ε : ℝ) (n_maj n_min : ℕ)
    (u_maj u_min q : Fin D → ℝ) : ℝ :=
  let G := causalGramSum ε (twoClusterBathSeq n_maj n_min u_maj u_min) (n_maj + n_min)
  ∑ τ ∈ Finset.Ico n_maj (n_maj + n_min), dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) (G⁻¹ *ᵥ q)

private lemma causalGramSum_twoClusterBathSeq {D : ℕ} (ε : ℝ) (n_maj n_min : ℕ)
    (u_maj u_min : Fin D → ℝ) :
    causalGramSum ε (twoClusterBathSeq n_maj n_min u_maj u_min) (n_maj + n_min)
      = twoClusterBathCov ε (n_maj : ℝ) (n_min : ℝ) u_maj u_min := by
  unfold causalGramSum twoClusterBathCov
  rw [Finset.sum_range_add]
  have h1 : ∑ τ ∈ Finset.range n_maj,
      Matrix.vecMulVec (twoClusterBathSeq n_maj n_min u_maj u_min τ)
        (twoClusterBathSeq n_maj n_min u_maj u_min τ)
      = (n_maj : ℝ) • Matrix.vecMulVec u_maj u_maj := by
    have hcongr : ∑ τ ∈ Finset.range n_maj,
        Matrix.vecMulVec (twoClusterBathSeq n_maj n_min u_maj u_min τ)
          (twoClusterBathSeq n_maj n_min u_maj u_min τ)
        = ∑ _τ ∈ Finset.range n_maj, Matrix.vecMulVec u_maj u_maj := by
      refine Finset.sum_congr rfl fun τ hτ => ?_
      rw [Finset.mem_range] at hτ
      simp [twoClusterBathSeq, hτ]
    rw [hcongr, Finset.sum_const, Finset.card_range, Nat.cast_smul_eq_nsmul ℝ]
  have h2 : ∑ τ ∈ Finset.range n_min,
      Matrix.vecMulVec (twoClusterBathSeq n_maj n_min u_maj u_min (n_maj + τ))
        (twoClusterBathSeq n_maj n_min u_maj u_min (n_maj + τ))
      = (n_min : ℝ) • Matrix.vecMulVec u_min u_min := by
    have hcongr : ∑ τ ∈ Finset.range n_min,
        Matrix.vecMulVec (twoClusterBathSeq n_maj n_min u_maj u_min (n_maj + τ))
          (twoClusterBathSeq n_maj n_min u_maj u_min (n_maj + τ))
        = ∑ _τ ∈ Finset.range n_min, Matrix.vecMulVec u_min u_min := by
      refine Finset.sum_congr rfl fun τ hτ => ?_
      rw [Finset.mem_range] at hτ
      have hnot : ¬ (n_maj + τ < n_maj) := by omega
      have hlt : n_maj + τ < n_maj + n_min := by omega
      simp [twoClusterBathSeq, hnot, hlt]
    rw [hcongr, Finset.sum_const, Finset.card_range, Nat.cast_smul_eq_nsmul ℝ]
  rw [h1, h2, add_assoc]

private lemma bathSums_eq_clusterScores {D : ℕ} (ε : ℝ) (n_maj n_min : ℕ)
    (u_maj u_min q : Fin D → ℝ) :
    bathUnwhitenedMaj n_maj n_min u_maj u_min q = unwhitenedClusterScore (n_maj : ℝ) u_maj q ∧
    bathUnwhitenedMin n_maj n_min u_maj u_min q = unwhitenedClusterScore (n_min : ℝ) u_min q ∧
    bathWhitenedMaj ε n_maj n_min u_maj u_min q
      = whitenedClusterScore (twoClusterBathCov ε (n_maj : ℝ) (n_min : ℝ) u_maj u_min)
          (n_maj : ℝ) u_maj q ∧
    bathWhitenedMin ε n_maj n_min u_maj u_min q
      = whitenedClusterScore (twoClusterBathCov ε (n_maj : ℝ) (n_min : ℝ) u_maj u_min)
          (n_min : ℝ) u_min q := by
  have hmaj_sum : ∀ v : Fin D → ℝ,
      ∑ τ ∈ Finset.range n_maj, dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) v
        = (n_maj : ℝ) * dotProduct u_maj v := by
    intro v
    have hcongr : ∑ τ ∈ Finset.range n_maj,
        dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) v
        = ∑ _τ ∈ Finset.range n_maj, dotProduct u_maj v := by
      refine Finset.sum_congr rfl fun τ hτ => ?_
      rw [Finset.mem_range] at hτ
      simp [twoClusterBathSeq, hτ]
    rw [hcongr, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hmin_sum : ∀ v : Fin D → ℝ,
      ∑ τ ∈ Finset.Ico n_maj (n_maj + n_min),
        dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) v
        = (n_min : ℝ) * dotProduct u_min v := by
    intro v
    have hcongr : ∑ τ ∈ Finset.Ico n_maj (n_maj + n_min),
        dotProduct (twoClusterBathSeq n_maj n_min u_maj u_min τ) v
        = ∑ _τ ∈ Finset.Ico n_maj (n_maj + n_min), dotProduct u_min v := by
      refine Finset.sum_congr rfl fun τ hτ => ?_
      rw [Finset.mem_Ico] at hτ
      have hnot : ¬ (τ < n_maj) := by omega
      simp [twoClusterBathSeq, hnot, hτ.2]
    rw [hcongr, Finset.sum_const, Nat.card_Ico, Nat.add_sub_cancel_left, nsmul_eq_mul]
  refine ⟨hmaj_sum q, hmin_sum q, ?_, ?_⟩
  · unfold bathWhitenedMaj whitenedClusterScore
    dsimp only
    rw [causalGramSum_twoClusterBathSeq, hmaj_sum]
  · unfold bathWhitenedMin whitenedClusterScore
    dsimp only
    rw [causalGramSum_twoClusterBathSeq, hmin_sum]

private lemma vecMulVec_mulVec_eq {D : ℕ} (u v : Fin D → ℝ) :
    Matrix.vecMulVec u u *ᵥ v = (dotProduct u v) • u := by
  ext i
  simp only [Matrix.mulVec, dotProduct, Matrix.vecMulVec_apply, Pi.smul_apply, smul_eq_mul]
  rw [Finset.sum_mul]
  exact Finset.sum_congr rfl fun j _ => by ring

private lemma twoClusterBathCov_posDef {D : ℕ} {ε N_maj N_min : ℝ}
    (hε : 0 < ε) (hNmaj : 0 ≤ N_maj) (hNmin : 0 ≤ N_min) (u_maj u_min : Fin D → ℝ) :
    (twoClusterBathCov ε N_maj N_min u_maj u_min).PosDef := by
  have h1 : (ε • (1 : Matrix (Fin D) (Fin D) ℝ)).PosDef := Matrix.PosDef.one.smul hε
  have hpsd_rank1 : ∀ (c : ℝ) (u : Fin D → ℝ), 0 ≤ c → (c • Matrix.vecMulVec u u).PosSemidef := by
    intro c u hc
    have hHerm : (c • Matrix.vecMulVec u u).IsHermitian := by
      ext i j
      simp [Matrix.conjTranspose_apply, Matrix.vecMulVec_apply, mul_comm]
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm fun x => ?_
    simp only [star_trivial, Matrix.smul_mulVec, vecMulVec_mulVec_eq, dotProduct_smul, smul_eq_mul,
      dotProduct_comm x u]
    have hsq : 0 ≤ dotProduct u x * dotProduct u x := mul_self_nonneg _
    nlinarith
  have h2 := h1.add_posSemidef (hpsd_rank1 N_maj u_maj hNmaj)
  exact h2.add_posSemidef (hpsd_rank1 N_min u_min hNmin)

private lemma twoCluster_inv_and_scores {D : ℕ} {ε N_maj N_min : ℝ}
    (hε : 0 < ε) (hNmaj : 0 < N_maj) (hNmin : 0 < N_min)
    {u_maj u_min : Fin D → ℝ} (hu_maj : dotProduct u_maj u_maj = 1)
    (hu_min : dotProduct u_min u_min = 1) :
    let ρ := dotProduct u_maj u_min
    let G := twoClusterBathCov ε N_maj N_min u_maj u_min
    let Δ := (N_maj + ε) * (N_min + ε) - N_maj * N_min * ρ ^ 2
    ρ ^ 2 ≤ 1 ∧
    G.PosDef ∧
    0 < Δ ∧
    G⁻¹ *ᵥ u_maj = ((N_min + ε) / Δ) • u_maj - ((N_min * ρ) / Δ) • u_min ∧
    G⁻¹ *ᵥ u_min = ((N_maj + ε) / Δ) • u_min - ((N_maj * ρ) / Δ) • u_maj ∧
    whitenedClusterScore G N_maj u_maj u_maj = N_maj * (N_min * (1 - ρ ^ 2) + ε) / Δ ∧
    whitenedClusterScore G N_min u_min u_min = N_min * (N_maj * (1 - ρ ^ 2) + ε) / Δ ∧
    whitenedClusterScore G N_maj u_maj u_min = (N_maj * ε * ρ) / Δ ∧
    whitenedClusterScore G N_min u_min u_maj = (N_min * ε * ρ) / Δ := by
  dsimp only
  set ρ := dotProduct u_maj u_min
  set G := twoClusterBathCov ε N_maj N_min u_maj u_min
  set Δ := (N_maj + ε) * (N_min + ε) - N_maj * N_min * ρ ^ 2
  have hρ_sq : ρ ^ 2 ≤ 1 := by
    have hcs := dotProduct_cauchy_schwarz_sq u_maj u_min
    rw [hu_maj, hu_min, mul_one] at hcs
    exact hcs
  have hGpd : G.PosDef := twoClusterBathCov_posDef hε (le_of_lt hNmaj) (le_of_lt hNmin) u_maj u_min
  have hΔ_pos : 0 < Δ := by
    have h1 : 0 ≤ N_maj * N_min * (1 - ρ ^ 2) := mul_nonneg (mul_nonneg (le_of_lt hNmaj) (le_of_lt hNmin)) (by linarith)
    have h2 : Δ = N_maj * N_min * (1 - ρ ^ 2) + ε * N_maj + ε * N_min + ε ^ 2 := by
      dsimp only [Δ]; ring
    nlinarith
  have hGdet_unit : IsUnit G.det := isUnit_iff_ne_zero.mpr (ne_of_gt hGpd.det_pos)
  have hGinv_mul : G⁻¹ * G = 1 := Matrix.nonsing_inv_mul G hGdet_unit
  have hGumaj : G *ᵥ u_maj = (N_maj + ε) • u_maj + (N_min * ρ) • u_min := by
    ext i
    simp only [G, twoClusterBathCov, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
      vecMulVec_mulVec_eq, hu_maj, dotProduct_comm u_min u_maj, Pi.add_apply, Pi.smul_apply,
      smul_eq_mul]
    dsimp only [ρ]; ring
  have hGumin : G *ᵥ u_min = (N_maj * ρ) • u_maj + (N_min + ε) • u_min := by
    ext i
    simp only [G, twoClusterBathCov, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
      vecMulVec_mulVec_eq, hu_min, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    dsimp only [ρ]; ring
  have hinv_maj : G⁻¹ *ᵥ u_maj = ((N_min + ε) / Δ) • u_maj - ((N_min * ρ) / Δ) • u_min := by
    set w := ((N_min + ε) / Δ) • u_maj - ((N_min * ρ) / Δ) • u_min
    have hGw : G *ᵥ w = u_maj := by
      dsimp only [w]
      rw [Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul, hGumaj, hGumin]
      ext i
      simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      field_simp [hΔ_pos.ne']
      dsimp only [Δ]; ring
    calc G⁻¹ *ᵥ u_maj = G⁻¹ *ᵥ (G *ᵥ w) := by rw [hGw]
      _ = (G⁻¹ * G) *ᵥ w := Matrix.mulVec_mulVec w G⁻¹ G
      _ = w := by rw [hGinv_mul, Matrix.one_mulVec]
  have hinv_min : G⁻¹ *ᵥ u_min = ((N_maj + ε) / Δ) • u_min - ((N_maj * ρ) / Δ) • u_maj := by
    set w := ((N_maj + ε) / Δ) • u_min - ((N_maj * ρ) / Δ) • u_maj
    have hGw : G *ᵥ w = u_min := by
      dsimp only [w]
      rw [Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul, hGumin, hGumaj]
      ext i
      simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      field_simp [hΔ_pos.ne']
      dsimp only [Δ]; ring
    calc G⁻¹ *ᵥ u_min = G⁻¹ *ᵥ (G *ᵥ w) := by rw [hGw]
      _ = (G⁻¹ * G) *ᵥ w := Matrix.mulVec_mulVec w G⁻¹ G
      _ = w := by rw [hGinv_mul, Matrix.one_mulVec]
  have hwmaj_maj : whitenedClusterScore G N_maj u_maj u_maj = N_maj * (N_min * (1 - ρ ^ 2) + ε) / Δ := by
    unfold whitenedClusterScore
    rw [hinv_maj, dotProduct_sub, dotProduct_smul, dotProduct_smul, hu_maj, smul_eq_mul, smul_eq_mul]
    dsimp only [ρ]
    field_simp [hΔ_pos.ne']
    ring
  have hwmin_min : whitenedClusterScore G N_min u_min u_min = N_min * (N_maj * (1 - ρ ^ 2) + ε) / Δ := by
    unfold whitenedClusterScore
    rw [hinv_min, dotProduct_sub, dotProduct_smul, dotProduct_smul, hu_min,
      dotProduct_comm u_min u_maj, smul_eq_mul, smul_eq_mul]
    dsimp only [ρ]
    field_simp [hΔ_pos.ne']
    ring
  have hwmaj_min : whitenedClusterScore G N_maj u_maj u_min = (N_maj * ε * ρ) / Δ := by
    unfold whitenedClusterScore
    rw [hinv_min, dotProduct_sub, dotProduct_smul, dotProduct_smul, hu_maj, smul_eq_mul, smul_eq_mul]
    dsimp only [ρ]
    field_simp [hΔ_pos.ne']
    ring
  have hwmin_maj : whitenedClusterScore G N_min u_min u_maj = (N_min * ε * ρ) / Δ := by
    unfold whitenedClusterScore
    rw [hinv_maj, dotProduct_sub, dotProduct_smul, dotProduct_smul, hu_min,
      dotProduct_comm u_min u_maj, smul_eq_mul, smul_eq_mul]
    dsimp only [ρ]
    field_simp [hΔ_pos.ne']
    ring
  exact ⟨hρ_sq, hGpd, hΔ_pos, hinv_maj, hinv_min, hwmaj_maj, hwmin_min, hwmaj_min, hwmin_maj⟩

/-- **THEOREM 5 (EXACT INVERSE-BATH-COVARIANCE WHITENING MAJORITY-HUB SUPPRESSION).**
For two unit cluster prototypes `u_maj, u_min : Fin D → ℝ` (`u_maj ⬝ᵥ u_maj = 1`,
`u_min ⬝ᵥ u_min = 1`, overlap `ρ := u_maj ⬝ᵥ u_min` — with `ρ ^ 2 ≤ 1` proved via Cauchy–Schwarz),
positive cluster weights `N_maj, N_min > 0`, and ridge `ε > 0`, let
`G := twoClusterBathCov ε N_maj N_min u_maj u_min`:
1. **(a) Integer bath-sum & `CausalBurgSM.causalGramSum` bridge, `PosDef` & closed-form inverse `G⁻¹`:**
   for any integer counts `n_maj, n_min : ℕ`, `causalGramSum ε (twoClusterBathSeq n_maj n_min u_maj u_min) (n_maj + n_min) = twoClusterBathCov ε n_maj n_min u_maj u_min`
   and the explicit bath sums `bathUnwhitenedMaj/Min` and `bathWhitenedMaj/Min` equal
   `unwhitenedClusterScore` and `whitenedClusterScore`; for all positive `N_maj, N_min, ε`, `ρ ^ 2 ≤ 1`,
   `G.PosDef`, `0 < Δ`, exact closed-form `G⁻¹ *ᵥ u_maj`, `G⁻¹ *ᵥ u_min`, and all four whitened scores;
2. **(b) Unwhitened bath-sum baseline comparison:**
   on any equal-overlap query `q`, the unwhitened ratio is `N_maj / N_min`; on pure minority query
   `q = u_min`, `unwhitenedClusterScore N_min u_min u_min < unwhitenedClusterScore N_maj u_maj u_min ↔ N_min < N_maj * ρ`;
3. **(c) Sharp necessary-and-sufficient whitened recovery criterion & orthogonal disparity bounds:**
   - **(c1) Exact minority-query margin & sharp universal-in-`N_maj` equivalence:**
     `whitened(min, u_min) - whitened(maj, u_min) = (N_maj * (N_min * (1 - ρ ^ 2) - ε * ρ) + ε * N_min) / Δ`,
     giving the EXACT criterion
     `whitened(maj, u_min) < whitened(min, u_min) ↔ N_maj * (ε * ρ - N_min * (1 - ρ ^ 2)) < ε * N_min`
     AND the SHARP universal-in-`N_maj` equivalence
     `(∀ N_maj' > 0, whitened(maj, u_min) < whitened(min, u_min)) ↔ ε * ρ ≤ N_min * (1 - ρ ^ 2)`
     (simultaneously proving minority recovery independent of `N_maj / N_min` when
     `ε * ρ ≤ N_min * (1 - ρ ^ 2)` AND unavoidable majority takeover at large `N_maj'` when
     `N_min * (1 - ρ ^ 2) < ε * ρ`);
   - **(c2) Symmetric majority-query exact margin & `↔` criterion** on `q = u_maj`;
   - **(c3) Orthogonal (`ρ = 0`) zero cross-talk, identical balanced-query scores & bounded disparity (`N_min ≤ N_maj`):**
     zero cross-talk, identical scores on balanced query `u_maj + u_min` (`N_maj / (N_maj + ε)` and
     `N_min / (N_min + ε)`), and pure-prototype bounds
     `0 ≤ whitened(maj, u_maj) - whitened(min, u_min) < ε / (N_min + ε) < ε / N_min` and
     `1 ≤ whitened(maj, u_maj) / whitened(min, u_min) < 1 + ε / N_min` (independent of `N_maj`). -/
theorem inverse_bath_covariance_whitening_hub_suppression {D : ℕ}
    (ε N_maj N_min : ℝ) (hε : 0 < ε) (hNmaj : 0 < N_maj) (hNmin : 0 < N_min)
    (u_maj u_min : Fin D → ℝ)
    (hu_maj : dotProduct u_maj u_maj = 1) (hu_min : dotProduct u_min u_min = 1) :
    let ρ := dotProduct u_maj u_min
    let G := twoClusterBathCov ε N_maj N_min u_maj u_min
    let Δ := (N_maj + ε) * (N_min + ε) - N_maj * N_min * ρ ^ 2
    -- (a) Bath-sum / causalGramSum bridge, PosDef, closed-form G⁻¹ & all four whitened scores
    ((∀ (n_maj n_min : ℕ) (q : Fin D → ℝ),
        causalGramSum ε (twoClusterBathSeq n_maj n_min u_maj u_min) (n_maj + n_min)
          = twoClusterBathCov ε (n_maj : ℝ) (n_min : ℝ) u_maj u_min ∧
        bathUnwhitenedMaj n_maj n_min u_maj u_min q
          = unwhitenedClusterScore (n_maj : ℝ) u_maj q ∧
        bathUnwhitenedMin n_maj n_min u_maj u_min q
          = unwhitenedClusterScore (n_min : ℝ) u_min q ∧
        bathWhitenedMaj ε n_maj n_min u_maj u_min q
          = whitenedClusterScore (twoClusterBathCov ε (n_maj : ℝ) (n_min : ℝ) u_maj u_min)
              (n_maj : ℝ) u_maj q ∧
        bathWhitenedMin ε n_maj n_min u_maj u_min q
          = whitenedClusterScore (twoClusterBathCov ε (n_maj : ℝ) (n_min : ℝ) u_maj u_min)
              (n_min : ℝ) u_min q) ∧
     ρ ^ 2 ≤ 1 ∧
     G.PosDef ∧
     0 < Δ ∧
     G⁻¹ *ᵥ u_maj = ((N_min + ε) / Δ) • u_maj - ((N_min * ρ) / Δ) • u_min ∧
     G⁻¹ *ᵥ u_min = ((N_maj + ε) / Δ) • u_min - ((N_maj * ρ) / Δ) • u_maj ∧
     whitenedClusterScore G N_maj u_maj u_maj = N_maj * (N_min * (1 - ρ ^ 2) + ε) / Δ ∧
     whitenedClusterScore G N_min u_min u_min = N_min * (N_maj * (1 - ρ ^ 2) + ε) / Δ ∧
     whitenedClusterScore G N_maj u_maj u_min = (N_maj * ε * ρ) / Δ ∧
     whitenedClusterScore G N_min u_min u_maj = (N_min * ε * ρ) / Δ) ∧
    -- (b) Unwhitened bath-sum baseline comparison
    ((∀ q : Fin D → ℝ,
        dotProduct u_maj q = dotProduct u_min q → 0 < dotProduct u_min q →
        unwhitenedClusterScore N_maj u_maj q / unwhitenedClusterScore N_min u_min q
          = N_maj / N_min) ∧
     (unwhitenedClusterScore N_min u_min u_min < unwhitenedClusterScore N_maj u_maj u_min ↔
        N_min < N_maj * ρ)) ∧
    -- (c) Exact whitened recovery criterion, sharp universal-in-N_maj equivalence & ρ = 0 bounds
    ((whitenedClusterScore G N_min u_min u_min - whitenedClusterScore G N_maj u_maj u_min
        = (N_maj * (N_min * (1 - ρ ^ 2) - ε * ρ) + ε * N_min) / Δ ∧
      (whitenedClusterScore G N_maj u_maj u_min < whitenedClusterScore G N_min u_min u_min ↔
        N_maj * (ε * ρ - N_min * (1 - ρ ^ 2)) < ε * N_min) ∧
      ((∀ N_maj' : ℝ, 0 < N_maj' →
          let G' := twoClusterBathCov ε N_maj' N_min u_maj u_min
          whitenedClusterScore G' N_maj' u_maj u_min
            < whitenedClusterScore G' N_min u_min u_min) ↔
        ε * ρ ≤ N_min * (1 - ρ ^ 2))) ∧
     (whitenedClusterScore G N_maj u_maj u_maj - whitenedClusterScore G N_min u_min u_maj
        = (N_min * (N_maj * (1 - ρ ^ 2) - ε * ρ) + ε * N_maj) / Δ ∧
      (whitenedClusterScore G N_min u_min u_maj < whitenedClusterScore G N_maj u_maj u_maj ↔
        N_min * (ε * ρ - N_maj * (1 - ρ ^ 2)) < ε * N_maj)) ∧
     (ρ = 0 →
        whitenedClusterScore G N_maj u_maj u_min = 0 ∧
        whitenedClusterScore G N_min u_min u_maj = 0 ∧
        whitenedClusterScore G N_maj u_maj u_maj = N_maj / (N_maj + ε) ∧
        whitenedClusterScore G N_min u_min u_min = N_min / (N_min + ε) ∧
        whitenedClusterScore G N_maj u_maj (u_maj + u_min) = N_maj / (N_maj + ε) ∧
        whitenedClusterScore G N_min u_min (u_maj + u_min) = N_min / (N_min + ε) ∧
        (N_min ≤ N_maj →
          0 ≤ whitenedClusterScore G N_maj u_maj u_maj
                - whitenedClusterScore G N_min u_min u_min ∧
          whitenedClusterScore G N_maj u_maj u_maj - whitenedClusterScore G N_min u_min u_min
            < ε / (N_min + ε) ∧
          ε / (N_min + ε) < ε / N_min ∧
          1 ≤ whitenedClusterScore G N_maj u_maj u_maj
                / whitenedClusterScore G N_min u_min u_min ∧
          whitenedClusterScore G N_maj u_maj u_maj / whitenedClusterScore G N_min u_min u_min
            < 1 + ε / N_min))) := by
  dsimp only
  set ρ := dotProduct u_maj u_min
  set G := twoClusterBathCov ε N_maj N_min u_maj u_min
  set Δ := (N_maj + ε) * (N_min + ε) - N_maj * N_min * ρ ^ 2
  have hcore := twoCluster_inv_and_scores hε hNmaj hNmin hu_maj hu_min
  rcases hcore with ⟨hρ_sq, hGpd, hΔ_pos, hinv_maj, hinv_min, hwmaj_maj, hwmin_min, hwmaj_min, hwmin_maj⟩
  have hmargin_min : ∀ (N_maj' : ℝ) (hNm' : 0 < N_maj'),
      let G' := twoClusterBathCov ε N_maj' N_min u_maj u_min
      let Δ' := (N_maj' + ε) * (N_min + ε) - N_maj' * N_min * ρ ^ 2
      0 < Δ' ∧
      whitenedClusterScore G' N_min u_min u_min - whitenedClusterScore G' N_maj' u_maj u_min
        = (N_maj' * (N_min * (1 - ρ ^ 2) - ε * ρ) + ε * N_min) / Δ' ∧
      (whitenedClusterScore G' N_maj' u_maj u_min < whitenedClusterScore G' N_min u_min u_min ↔
        N_maj' * (ε * ρ - N_min * (1 - ρ ^ 2)) < ε * N_min) := by
    intro N_maj' hNm'
    dsimp only
    have hc' := twoCluster_inv_and_scores hε hNm' hNmin hu_maj hu_min
    have hΔ'_pos : 0 < (N_maj' + ε) * (N_min + ε) - N_maj' * N_min * ρ ^ 2 := hc'.2.2.1
    have hdiff : whitenedClusterScore (twoClusterBathCov ε N_maj' N_min u_maj u_min) N_min u_min u_min
        - whitenedClusterScore (twoClusterBathCov ε N_maj' N_min u_maj u_min) N_maj' u_maj u_min
        = (N_maj' * (N_min * (1 - ρ ^ 2) - ε * ρ) + ε * N_min)
            / ((N_maj' + ε) * (N_min + ε) - N_maj' * N_min * ρ ^ 2) := by
      rw [hc'.2.2.2.2.2.2.1, hc'.2.2.2.2.2.2.2.1]
      field_simp [hΔ'_pos.ne']
      ring
    refine ⟨hΔ'_pos, hdiff, ?_⟩
    rw [← sub_pos, hdiff, div_pos_iff_of_pos_right hΔ'_pos]
    constructor <;> intro h <;> linarith
  refine ⟨⟨fun n_maj n_min q =>
    ⟨causalGramSum_twoClusterBathSeq ε n_maj n_min u_maj u_min,
      bathSums_eq_clusterScores ε n_maj n_min u_maj u_min q⟩,
    hρ_sq, hGpd, hΔ_pos, hinv_maj, hinv_min, hwmaj_maj, hwmin_min, hwmaj_min, hwmin_maj⟩,
    ⟨?_, ?_⟩, ⟨⟨(hmargin_min N_maj hNmaj).2.1, (hmargin_min N_maj hNmaj).2.2, ?_⟩, ⟨?_, ?_⟩, ?_⟩⟩
  · -- (b1) Unwhitened equal-overlap ratio
    intro q heq hpos
    unfold unwhitenedClusterScore
    rw [heq]
    field_simp [hpos.ne', hNmin.ne']
  · -- (b2) Unwhitened pure minority takeover criterion
    unfold unwhitenedClusterScore
    rw [hu_min, mul_one]
  · -- (c1b) Sharp universal-in-N_maj equivalence
    constructor
    · intro hall
      by_contra hnot
      push Not at hnot
      set c := ε * ρ - N_min * (1 - ρ ^ 2)
      have hc_pos : 0 < c := sub_pos.mpr hnot
      set N_maj' := (ε * N_min) / c + 1
      have hNm'_pos : 0 < N_maj' := by
        have : 0 < (ε * N_min) / c := div_pos (mul_pos hε hNmin) hc_pos
        linarith
      have hlt := ((hmargin_min N_maj' hNm'_pos).2.2).mp (hall N_maj' hNm'_pos)
      have hprod : N_maj' * c = ε * N_min + c := by
        dsimp only [N_maj']
        rw [add_mul, div_mul_cancel₀ _ hc_pos.ne', one_mul]
      change N_maj' * c < ε * N_min at hlt
      linarith
    · intro hcond N_maj' hNm'
      rw [(hmargin_min N_maj' hNm').2.2]
      have hle : N_maj' * (ε * ρ - N_min * (1 - ρ ^ 2)) ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos (le_of_lt hNm') (sub_nonpos.mpr hcond)
      have hpos : 0 < ε * N_min := mul_pos hε hNmin
      linarith
  · -- (c2a) Symmetric majority-query exact margin
    dsimp only [ρ, Δ]
    rw [hwmaj_maj, hwmin_maj]
    field_simp [hΔ_pos.ne']
    ring
  · -- (c2b) Symmetric majority-query ↔ criterion
    have hdiff : whitenedClusterScore G N_maj u_maj u_maj - whitenedClusterScore G N_min u_min u_maj
        = (N_min * (N_maj * (1 - ρ ^ 2) - ε * ρ) + ε * N_maj) / Δ := by
      dsimp only [ρ, Δ]
      rw [hwmaj_maj, hwmin_maj]
      field_simp [hΔ_pos.ne']
      ring
    rw [← sub_pos, hdiff, div_pos_iff_of_pos_right hΔ_pos]
    constructor <;> intro h <;> linarith
  · -- (c3) Orthogonal sector ρ = 0: zero cross-talk & bounded disparity
    intro hρ0
    have hρ0' : dotProduct u_maj u_min = 0 := hρ0
    have hmaj_pos : 0 < N_maj + ε := by linarith
    have hmin_pos : 0 < N_min + ε := by linarith
    have hwmaj0 : whitenedClusterScore G N_maj u_maj u_min = 0 := by
      rw [hwmaj_min, hρ0']; simp
    have hwmin0 : whitenedClusterScore G N_min u_min u_maj = 0 := by
      rw [hwmin_maj, hρ0']; simp
    have hmaj_eq : whitenedClusterScore G N_maj u_maj u_maj = N_maj / (N_maj + ε) := by
      rw [hwmaj_maj, hρ0']
      simp only [sq, mul_zero, sub_zero, mul_one]
      field_simp [hmaj_pos.ne', hmin_pos.ne']
    have hmin_eq : whitenedClusterScore G N_min u_min u_min = N_min / (N_min + ε) := by
      rw [hwmin_min, hρ0']
      simp only [sq, mul_zero, sub_zero, mul_one]
      field_simp [hmaj_pos.ne', hmin_pos.ne']
    have hmaj_bal : whitenedClusterScore G N_maj u_maj (u_maj + u_min) = N_maj / (N_maj + ε) := by
      have hsplit : whitenedClusterScore G N_maj u_maj (u_maj + u_min)
          = whitenedClusterScore G N_maj u_maj u_maj + whitenedClusterScore G N_maj u_maj u_min := by
        unfold whitenedClusterScore
        rw [Matrix.mulVec_add, dotProduct_add, mul_add]
      rw [hsplit, hmaj_eq, hwmaj0, add_zero]
    have hmin_bal : whitenedClusterScore G N_min u_min (u_maj + u_min) = N_min / (N_min + ε) := by
      have hsplit : whitenedClusterScore G N_min u_min (u_maj + u_min)
          = whitenedClusterScore G N_min u_min u_maj + whitenedClusterScore G N_min u_min u_min := by
        unfold whitenedClusterScore
        rw [Matrix.mulVec_add, dotProduct_add, mul_add]
      rw [hsplit, hwmin0, hmin_eq, zero_add]
    refine ⟨hwmaj0, hwmin0, hmaj_eq, hmin_eq, hmaj_bal, hmin_bal, fun hle => ?_⟩
    rw [hmaj_eq, hmin_eq]
    have hdiff_eq : N_maj / (N_maj + ε) - N_min / (N_min + ε)
        = ε * (N_maj - N_min) / ((N_maj + ε) * (N_min + ε)) := by
      field_simp [hmaj_pos.ne', hmin_pos.ne']
      ring
    have hdiff_nn : 0 ≤ N_maj / (N_maj + ε) - N_min / (N_min + ε) := by
      rw [hdiff_eq]
      exact div_nonneg (mul_nonneg (le_of_lt hε) (sub_nonneg.mpr hle))
        (le_of_lt (mul_pos hmaj_pos hmin_pos))
    have hmaj_lt1 : N_maj / (N_maj + ε) < 1 := by
      rw [div_lt_one hmaj_pos]; linarith
    have hdiff_lt_eps : N_maj / (N_maj + ε) - N_min / (N_min + ε) < ε / (N_min + ε) := by
      have h1 : 1 - N_min / (N_min + ε) = ε / (N_min + ε) := by
        field_simp [hmin_pos.ne']; ring
      linarith
    have heps_lt : ε / (N_min + ε) < ε / N_min :=
      div_lt_div_of_pos_left hε hNmin (by linarith)
    have hmin_val_pos : 0 < N_min / (N_min + ε) := div_pos hNmin hmin_pos
    have hratio_ge1 : 1 ≤ (N_maj / (N_maj + ε)) / (N_min / (N_min + ε)) := by
      rw [one_le_div hmin_val_pos]
      linarith
    have hratio_lt : (N_maj / (N_maj + ε)) / (N_min / (N_min + ε)) < 1 + ε / N_min := by
      have h1 : 1 / (N_min / (N_min + ε)) = 1 + ε / N_min := by
        field_simp [hNmin.ne', hmin_pos.ne']
      calc (N_maj / (N_maj + ε)) / (N_min / (N_min + ε))
          < 1 / (N_min / (N_min + ε)) := div_lt_div_of_pos_right hmaj_lt1 hmin_val_pos
        _ = 1 + ε / N_min := h1
    exact ⟨hdiff_nn, hdiff_lt_eps, heps_lt, hratio_ge1, hratio_lt⟩

end InverseBathWhitening


/-! ============================================================================
    CONCRETE NON-VACUITY EXAMPLES (ALL 5 THEOREMS & SUBSTANTIVE BRANCHES)
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity witness for **Theorem 1** (`fiber_bundle_joint_abstraction_order_separation`):
exercises depth-2 `relChain` contraction obstruction (`w = [false, true]` in `SO(3)`),
distinct-fiber operator-level squared bound & orthogonal injectivity `↔`, simultaneous
realization with DISTINCT globally `1/2`-contractive base maps `P_A ≠ P_B` (`κ₁ = 1/4, κ₂ = 1/2`)
including the rigid `O(2)` distance preservation arm, and Part (c) plaquette holonomy energy `↔`. -/
example :
    let P_A := baseDiagPair 2 (1 / 2) (1 / 4)
    let P_B := baseDiagPair 2 (1 / 4) (1 / 2)
    let R_A := gaugeRot12 3
    let R_B := gaugeRot01 3
    let s₁ : Fin 2 → ℝ := Pi.single (0 : Fin 2) 1 + Pi.single (1 : Fin 2) 1
    let s₂ : Fin 2 → ℝ := Pi.single (0 : Fin 2) 1 - Pi.single (1 : Fin 2) 1
    let f₀ : Fin 3 → ℝ := Pi.single (0 : Fin 3) 1
    let f₁ : Fin 3 → ℝ := Pi.single (1 : Fin 3) 1
    let x₁ : BundleState 2 3 := (s₁, f₀)
    let x₂ : BundleState 2 3 := (s₂, f₀)
    let x_diff : BundleState 2 3 := (s₂, f₁)
    let R_fam : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun a => if a then R_B else R_A
    let w : List Bool := [false, true]
    -- Depth-2 orthogonal relChain contraction obstruction
    IsOrthogonal (relChain R_fam w) ∧
    euclidNorm (relChain R_fam w *ᵥ f₀ - relChain R_fam w *ᵥ f₁) = euclidNorm (f₀ - f₁) ∧
    ¬ (euclidNorm (relChain R_fam w *ᵥ f₀ - relChain R_fam w *ᵥ f₁) ≤ (1 / 2 : ℝ) * euclidNorm (f₀ - f₁)) ∧
    -- Distinct-fiber operator bound & orthogonal injectivity ↔
    prodNormSq (prodSub (bundleApply P_A R_A x₁) (bundleApply P_A R_A x_diff))
      ≤ (1 / 2 : ℝ) ^ 2 * dotProduct (x₁.1 - x_diff.1) (x₁.1 - x_diff.1)
        + dotProduct (x₁.2 - x_diff.2) (x₁.2 - x_diff.2) ∧
    (bundleApply P_A R_A x₁ = bundleApply P_A R_A x_diff ↔
      P_A *ᵥ x₁.1 = P_A *ᵥ x_diff.1 ∧ x₁.2 = x_diff.2) ∧
    -- Simultaneous realization with DISTINCT P_A ≠ P_B, rigid O(2) arm, and Part (c) plaquette holonomy ↔
    P_A ≠ P_B ∧
    (∀ Q : Matrix (Fin 2) (Fin 2) ℝ, IsOrthogonal Q → euclidNorm (Q *ᵥ s₁ - Q *ᵥ s₂) = 2) ∧
    prodNorm (prodSub (baseOnlyApply (P_A * P_B) x₁) (baseOnlyApply (P_B * P_A) x₁)) = 0 ∧
    prodNorm (prodSub (bundleApply (P_A * P_B) (R_A * R_B) x₁)
      (bundleApply (P_A * P_B) (R_A * R_B) x₂)) = 1 / 4 ∧
    prodNorm (prodSub (bundleApply (P_A * P_B) (R_A * R_B) x₁)
      (bundleApply (P_B * P_A) (R_B * R_A) x₁)) = Real.sqrt 2 ∧
    0 < holonomyMatrixEnergy (loopHolonomy (fun b : Bool => if b then R_B * R_A else R_A * R_B) false true) ∧
    0 < motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_B * R_A))
          ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)]
        - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_A * R_B))
            ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)] := by
  dsimp only
  have hsim := fiber_bundle_joint_abstraction_order_separation.2.2.2 2 3 (by omega) (by omega)
    (1 / 4) (1 / 2) (by norm_num) (by norm_num) (by norm_num)
  rcases hsim with ⟨hPA_ne, hPA_con, _hPB_con, hRA, _hRAdet, hRB, _hRBdet, _hxdist, hrigid, hbo,
    hcon, _hcon_lt, hord, _hEgap⟩
  set P_A := baseDiagPair 2 (1 / 2) (1 / 4)
  set P_B := baseDiagPair 2 (1 / 4) (1 / 2)
  set R_A := gaugeRot12 3
  set R_B := gaugeRot01 3
  set s₁ : Fin 2 → ℝ := Pi.single (0 : Fin 2) 1 + Pi.single (1 : Fin 2) 1
  set s₂ : Fin 2 → ℝ := Pi.single (0 : Fin 2) 1 - Pi.single (1 : Fin 2) 1
  set f₀ : Fin 3 → ℝ := Pi.single (0 : Fin 3) 1
  set f₁ : Fin 3 → ℝ := Pi.single (1 : Fin 3) 1
  set x₁ : BundleState 2 3 := (s₁, f₀)
  set x₂ : BundleState 2 3 := (s₂, f₀)
  set x_diff : BundleState 2 3 := (s₂, f₁)
  set R_fam : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun a => if a then R_B else R_A
  set w : List Bool := [false, true]
  have hRfam : ∀ a : Bool, IsOrthogonal (R_fam a) := fun a => by cases a <;> assumption
  have hf01 : f₀ ≠ f₁ := by
    intro h; have := congrFun h 0; simp [f₀, f₁] at this
  have hchain := fiber_bundle_joint_abstraction_order_separation.2.1.2 R_fam hRfam w f₀ f₁
  have hchain_orth : IsOrthogonal (relChain R_fam w) := by
    have hmul : relChain R_fam w = R_A * R_B := by
      simp [w, relChain, R_fam]
    rw [hmul]
    exact isOrthogonal_mul hRA hRB
  have hpart_c := fiber_bundle_joint_abstraction_order_separation.2.2.1 P_A P_A P_B R_A R_A R_B
    hRA hRA hRB
  have hcon_diff := (hpart_c.2.1 (1 / 2) hPA_con).1 x₁ x_diff
  have hinj := (hpart_c.1 x₁ x_diff).2
  have hcomm_ne : (R_A * R_B) *ᵥ f₀ ≠ (R_B * R_A) *ᵥ f₀ := by
    intro heq
    have hsep : euclidNorm ((R_A * R_B) *ᵥ f₀ - (R_B * R_A) *ᵥ f₀) = Real.sqrt 2 :=
      (procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 3 (by omega)).2.2.2.2.2.2.1
    rw [heq, sub_self, euclidNorm_zero] at hsep
    have hpos : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    linarith
  have hmat_ne : R_A * R_B ≠ R_B * R_A := fun h => hcomm_ne (by rw [h])
  have hmat_pos : 0 < holonomyMatrixEnergy ((R_B * R_A)ᵀ * (R_A * R_B)) :=
    (hpart_c.2.2.2.2.2.2.1).mpr hmat_ne
  have hEpos : 0 < motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_B * R_A))
        ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)]
      - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_A * R_B))
          ![embedRectToComplex (colVec ((R_A * R_B) *ᵥ f₀)), embedRectToComplex (colVec f₀)] :=
    ((hpart_c.2.2.2.2.2.2.2 s₁ f₀).2.2.2.1).mpr hcomm_ne
  refine ⟨hchain_orth, hchain.1, hchain.2 hf01 (1 / 2) (by norm_num),
    hcon_diff, hinj, hPA_ne, hrigid, hbo, ?_, hord, hmat_pos, hEpos⟩
  calc prodNorm (prodSub (bundleApply (P_A * P_B) (R_A * R_B) x₁)
        (bundleApply (P_A * P_B) (R_A * R_B) x₂))
      = 2 * ((1 / 4 : ℝ) * (1 / 2)) := hcon
    _ = 1 / 4 := by norm_num

/-- Non-vacuity witness for **Theorem 2** (`curved_gauge_connection_holonomy_separation`):
exercises Part (a) on non-identity `R₀ = rotBlock01 2 (π / 4)` with unit orthogonal targets
`y₁ = ![1, 0], y₂ = ![0, 1]` verifying the `√2 / 2` static floor, the sharp spherical `O(2)`
minimax floor `√(2 * (1 - √(1/2))) > √2 / 2`, AND its exact attainment; exercises Part (b)'s
`↔` biconditionals directly from `R_curv false *ᵥ u ≠ R_curv true *ᵥ u`; and exercises Part (c)
Householder arbitrary-target `O(2)` realizability (`z₁ = ![3/5, 4/5]`, `z₂ = ![-3/5, 4/5]`) and
`SO(2)` rotation at `θ = π / 2`. -/
example :
    let u : Fin 2 → ℝ := ![1, 0]
    let y₁ : Fin 2 → ℝ := ![1, 0]
    let y₂ : Fin 2 → ℝ := ![0, 1]
    let R₀ := rotBlock01 2 (Real.pi / 4)
    let R_curv : Bool → Matrix (Fin 2) (Fin 2) ℝ := fun s => if s then rotBlock01 2 (Real.pi / 2) else 1
    let z₁ : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let z₂ : Fin 2 → ℝ := ![-3 / 5, 4 / 5]
    -- Part (a): general floor, sharp spherical O(2) minimax floor, strict excess & attainment
    euclidNorm (y₁ - y₂) / 2 ≤ max (euclidNorm (R₀ *ᵥ u - y₁)) (euclidNorm (R₀ *ᵥ u - y₂)) ∧
    Real.sqrt (2 * (1 - Real.sqrt (1 / 2)))
      ≤ max (euclidNorm (R₀ *ᵥ u - y₁)) (euclidNorm (R₀ *ᵥ u - y₂)) ∧
    euclidNorm (y₁ - y₂) / 2 < Real.sqrt (2 * (1 - Real.sqrt (1 / 2))) ∧
    (∃ R_star : Matrix (Fin 2) (Fin 2) ℝ, IsOrthogonal R_star ∧
      max (euclidNorm (R_star *ᵥ u - y₁)) (euclidNorm (R_star *ᵥ u - y₂))
        = Real.sqrt (2 * (1 - Real.sqrt (1 / 2)))) ∧
    -- Part (b): holonomy energies > 0 proved directly from Part (b) biconditionals
    0 < holonomyCurvatureEnergy (loopHolonomy R_curv false true) u ∧
    0 < holonomyMatrixEnergy (loopHolonomy R_curv false true) ∧
    -- Part (c1): non-circular Householder O(2) realizability on arbitrary unit targets z₁, z₂
    (∃ R_h : Bool → Matrix (Fin 2) (Fin 2) ℝ,
      (∀ s : Bool, IsOrthogonal (R_h s)) ∧
      R_h false *ᵥ u = z₁ ∧ R_h true *ᵥ u = z₂ ∧
      0 < holonomyCurvatureEnergy (loopHolonomy R_h false true) u) ∧
    -- Part (c2): SO(2) exact energies at θ = π / 2
    holonomyCurvatureEnergy (loopHolonomy R_curv false true) u = 1 ∧
    holonomyMatrixEnergy (loopHolonomy R_curv false true) = 2 := by
  dsimp only
  set u : Fin 2 → ℝ := ![1, 0]
  set y₁ : Fin 2 → ℝ := ![1, 0]
  set y₂ : Fin 2 → ℝ := ![0, 1]
  set R₀ := rotBlock01 2 (Real.pi / 4)
  set R_curv : Bool → Matrix (Fin 2) (Fin 2) ℝ := fun s => if s then rotBlock01 2 (Real.pi / 2) else 1
  set z₁ : Fin 2 → ℝ := ![3 / 5, 4 / 5]
  set z₂ : Fin 2 → ℝ := ![-3 / 5, 4 / 5]
  have hu : dotProduct u u = 1 := by simp [u, dotProduct, Fin.sum_univ_two]
  have hy₁ : dotProduct y₁ y₁ = 1 := by simp [y₁, dotProduct, Fin.sum_univ_two]
  have hy₂ : dotProduct y₂ y₂ = 1 := by simp [y₂, dotProduct, Fin.sum_univ_two]
  have hc0 : dotProduct y₁ y₂ = 0 := by simp [y₁, y₂, dotProduct, Fin.sum_univ_two]
  have hy_ne : y₁ ≠ y₂ := by intro h; have := congrFun h 0; simp [y₁, y₂] at this
  have hsum_ne : y₁ + y₂ ≠ 0 := by intro h; have := congrFun h 0; simp [y₁, y₂] at this
  have hR₀_orth : IsOrthogonal R₀ := rotBlock01_orth (by omega) (Real.pi / 4)
  have ha1 := (curved_gauge_connection_holonomy_separation.1.1 (fun v => R₀ *ᵥ v) u y₁ y₂).2
  have ha2 := curved_gauge_connection_holonomy_separation.1.2 R₀ hR₀_orth u y₁ y₂ hu hy₁ hy₂
  have hc_half : (1 + dotProduct y₁ y₂) / 2 = 1 / 2 := by rw [hc0]; norm_num
  have hsph_ge : Real.sqrt (2 * (1 - Real.sqrt (1 / 2)))
      ≤ max (euclidNorm (R₀ *ᵥ u - y₁)) (euclidNorm (R₀ *ᵥ u - y₂)) := by
    have h := ha2.2.1; rw [hc_half] at h; exact h
  have hsph_gt : euclidNorm (y₁ - y₂) / 2 < Real.sqrt (2 * (1 - Real.sqrt (1 / 2))) := by
    have h := ha2.2.2.2.1 hy_ne; rw [hc_half] at h; exact h
  have hsph_att : ∃ R_star : Matrix (Fin 2) (Fin 2) ℝ, IsOrthogonal R_star ∧
      max (euclidNorm (R_star *ᵥ u - y₁)) (euclidNorm (R_star *ᵥ u - y₂))
        = Real.sqrt (2 * (1 - Real.sqrt (1 / 2))) := by
    have h := ha2.2.2.2.2 hsum_ne; rw [hc_half] at h; exact h
  have hc2 := curved_gauge_connection_holonomy_separation.2.2.2 2 (by omega) (Real.pi / 2)
  have hu_eq_u0 : u = Pi.single (⟨0, by omega⟩ : Fin 2) (1 : ℝ) := by
    ext i; fin_cases i <;> simp [u]
  have hcurv_eq : holonomyCurvatureEnergy (loopHolonomy R_curv false true) u = 1 := by
    have h := hc2.2.1
    rw [Real.cos_pi_div_two, sub_zero, ← hu_eq_u0] at h
    exact h
  have hmat_eq : holonomyMatrixEnergy (loopHolonomy R_curv false true) = 2 := by
    have h := hc2.2.2.1
    rw [Real.cos_pi_div_two, sub_zero, mul_one] at h
    exact h
  have hRcurv_orth : ∀ s : Bool, IsOrthogonal (R_curv s) := fun s => (hc2.1 s).1
  have hb := curved_gauge_connection_holonomy_separation.2.1 R_curv hRcurv_orth false true u
  have hrc_ne : R_curv false *ᵥ u ≠ R_curv true *ᵥ u := by
    intro heq
    have h0 := congrFun heq 0
    simp [R_curv, rotBlock01, u, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
      Real.cos_pi_div_two] at h0
  have hrc_mat_ne : R_curv false ≠ R_curv true := fun h => hrc_ne (by rw [h])
  have hcurv_pos : 0 < holonomyCurvatureEnergy (loopHolonomy R_curv false true) u :=
    hb.2.2.2.2.2.2.1.mpr hrc_ne
  have hmat_pos : 0 < holonomyMatrixEnergy (loopHolonomy R_curv false true) :=
    hb.2.2.2.2.2.2.2.2.2.2.2.mpr hrc_mat_ne
  have hz1_norm : euclidNorm z₁ = euclidNorm u := by
    unfold euclidNorm
    have h1 : dotProduct z₁ z₁ = 1 := by simp [z₁, dotProduct, Fin.sum_univ_two]; norm_num
    rw [h1, hu]
  have hz2_norm : euclidNorm z₂ = euclidNorm u := by
    unfold euclidNorm
    have h2 : dotProduct z₂ z₂ = 1 := by simp [z₂, dotProduct, Fin.sum_univ_two]; norm_num
    rw [h2, hu]
  have hz_ne : z₁ ≠ z₂ := by intro h; have := congrFun h 0; simp [z₁, z₂] at this; norm_num at this
  obtain ⟨R_h, hRh_orth, hRh1, hRh2, _, hRh_pos⟩ :=
    curved_gauge_connection_holonomy_separation.2.2.1 u z₁ z₂ hz1_norm hz2_norm
  exact ⟨ha1, hsph_ge, hsph_gt, hsph_att, hcurv_pos, hmat_pos,
    ⟨R_h, hRh_orth, hRh1, hRh2, hRh_pos hz_ne⟩, hcurv_eq, hmat_eq⟩

/-- Non-vacuity witness for **Theorem 3** (`corridor_unblocked_directional_novelty_ascent`):
with `S = I₂`, `φ(y) = y` at upper-margin interior corridor point `x = (3/4, 1)` (`p₀ = 0`,
`n = (1, 0)`, `w_corr = 1`, `r_margin = 1/3`, `r_gate = 1`, so `w_corr - s = 1/4 < 1/3` and the
upper-wall clamp actively fires on `gI = (3/2, 2)`), exercises:
- the `matrix_determinant_lemma_rankOne` log-det identity;
- scalar-only zero directional derivative along `v₀ = (4, -3)` (`⟨gI, v₀⟩ = 0`) AND strict local
  ascent of `(7 • v₀) + (1 • gI)`;
- narrow-corridor gated zero derivative (`u_gate = 0`);
- active upper-wall clamping (`u_safe ≠ gI`, `inner ℝ u_safe e₀ ≤ 0`), uniform finite-step
  closed-corridor invariance (`∀ t ≥ 0, t * |inner ℝ gI e₀| ≤ 1/3 → 0 ≤ s(t) ≤ 1`), AND small-`t`
  strict ascent of BOTH `quadNovelty` and `logNovelty` along `u_tang` and `u_safe`. -/
example :
    let S : Matrix (Fin 2) (Fin 2) ℝ := 1
    let P := S⁻¹
    let φ : SLPlane → Fin 2 → ℝ := fun y => ![y 0, y 1]
    let e₀ : SLPlane := WithLp.toLp 2 ![1, 0]
    let e₁ : SLPlane := WithLp.toLp 2 ![0, 1]
    let dφ : Fin 2 → SLPlane := ![e₀, e₁]
    let x : SLPlane := WithLp.toLp 2 ![3 / 4, 1]
    let p₀ : SLPlane := 0
    let gI := noveltyGrad P φ dφ x
    let v₀ : SLPlane := WithLp.toLp 2 ![4, -3]
    let u_tang := wallTangentProj e₀ gI
    let u_safe := corridorSafeProj p₀ e₀ 1 (1 / 3) x gI
    let u_gate := contactGatedDrive 1 (corridorWallDist p₀ e₀ 1 x) gI
    logNovelty P φ x
      = (1 / 2 : ℝ) * (Real.log (Matrix.det (S + Matrix.vecMulVec (φ x) (φ x)))
          - Real.log (Matrix.det S)) ∧
    HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • ((7 : ℝ) • v₀))) 0 0 ∧
    HasDerivAt (fun t : ℝ => logNovelty P φ (x + t • ((7 : ℝ) • v₀))) 0 0 ∧
    (∃ ε₀ : ℝ, 0 < ε₀ ∧ ∀ t : ℝ, 0 < t → t < ε₀ →
      quadNovelty P φ x < quadNovelty P φ (x + t • ((7 : ℝ) • v₀ + (1 : ℝ) • gI)) ∧
      logNovelty P φ x < logNovelty P φ (x + t • ((7 : ℝ) • v₀ + (1 : ℝ) • gI))) ∧
    u_gate = 0 ∧
    HasDerivAt (fun t : ℝ => quadNovelty P φ (x + t • u_gate)) 0 0 ∧
    u_safe ≠ gI ∧
    (∀ t : ℝ, 0 ≤ t → t * |inner ℝ gI e₀| ≤ 1 / 3 →
      0 ≤ inner ℝ ((x + t • u_safe) - p₀) e₀ ∧ inner ℝ ((x + t • u_safe) - p₀) e₀ ≤ 1) ∧
    (∃ ε₁ : ℝ, 0 < ε₁ ∧ ∀ t : ℝ, 0 < t → t < ε₁ →
      0 < inner ℝ ((x + t • u_tang) - p₀) e₀ ∧ inner ℝ ((x + t • u_tang) - p₀) e₀ < 1 ∧
      quadNovelty P φ x < quadNovelty P φ (x + t • u_tang) ∧
      logNovelty P φ x < logNovelty P φ (x + t • u_tang)) ∧
    (∃ ε₂ : ℝ, 0 < ε₂ ∧ ∀ t : ℝ, 0 < t → t < ε₂ →
      0 < inner ℝ ((x + t • u_safe) - p₀) e₀ ∧ inner ℝ ((x + t • u_safe) - p₀) e₀ < 1 ∧
      quadNovelty P φ x < quadNovelty P φ (x + t • u_safe) ∧
      logNovelty P φ x < logNovelty P φ (x + t • u_safe)) := by
  dsimp only
  set S : Matrix (Fin 2) (Fin 2) ℝ := 1
  set P := S⁻¹
  set φ : SLPlane → Fin 2 → ℝ := fun y => ![y 0, y 1]
  set e₀ : SLPlane := WithLp.toLp 2 ![1, 0]
  set e₁ : SLPlane := WithLp.toLp 2 ![0, 1]
  set dφ : Fin 2 → SLPlane := ![e₀, e₁]
  set x : SLPlane := WithLp.toLp 2 ![3 / 4, 1]
  set p₀ : SLPlane := 0
  set v₀ : SLPlane := WithLp.toLp 2 ![4, -3]
  have hS : S.PosDef := Matrix.PosDef.one
  have hφ : ∀ k : Fin 2, HasGradientAt (fun y => φ y k) (dφ k) x := by
    intro k
    rw [hasGradientAt_iff_hasFDerivAt]
    fin_cases k
    · change HasFDerivAt (fun y : SLPlane => φ y 0) (toDual ℝ SLPlane (dφ 0)) x
      have hfn : (fun y : SLPlane => φ y 0) = fun y : SLPlane => (toDual ℝ SLPlane (dφ 0)) y := by
        funext y
        simp [φ, dφ, e₀, PiLp.inner_apply, Fin.sum_univ_two, toDual_apply_apply]
      rw [hfn]
      exact (toDual ℝ SLPlane (dφ 0)).hasFDerivAt
    · change HasFDerivAt (fun y : SLPlane => φ y 1) (toDual ℝ SLPlane (dφ 1)) x
      have hfn : (fun y : SLPlane => φ y 1) = fun y : SLPlane => (toDual ℝ SLPlane (dφ 1)) y := by
        funext y
        simp [φ, dφ, e₁, PiLp.inner_apply, Fin.sum_univ_two, toDual_apply_apply]
      rw [hfn]
      exact (toDual ℝ SLPlane (dφ 1)).hasFDerivAt
  have hthm := corridor_unblocked_directional_novelty_ascent S hS φ dφ x hφ
  have hlog_det := (hthm.1.1 x).2.2
  have hgI_val : noveltyGrad P φ dφ x = WithLp.toLp 2 ![3 / 2, 2] := by
    ext i
    fin_cases i
    · simp [noveltyGrad, P, S, φ, dφ, e₀, e₁, x, Fin.sum_univ_two]; norm_num
    · simp [noveltyGrad, P, S, φ, dφ, e₀, e₁, x, Fin.sum_univ_two]
  have hgI_ne : noveltyGrad P φ dφ x ≠ 0 := by
    intro h0
    have h1 := congrArg (fun v : SLPlane => v 1) h0
    rw [hgI_val] at h1
    simp at h1
  have hv0_orth : inner ℝ (noveltyGrad P φ dφ x) v₀ = 0 := by
    rw [hgI_val, PiLp.inner_apply, Fin.sum_univ_two]
    simp [v₀]; norm_num
  have hscal := hthm.2.1.1 (fun _ => 7) v₀ hv0_orth
  have hdir_asc := (hscal.2.2 1 (by norm_num) hgI_ne).2.2
  have he0_norm : inner ℝ e₀ e₀ = 1 := by
    rw [PiLp.inner_apply, Fin.sum_univ_two]; simp [e₀]
  have hx_s : inner ℝ (x - p₀) e₀ = 3 / 4 := by
    rw [PiLp.inner_apply, Fin.sum_univ_two]; simp [x, p₀, e₀]
  have hpart_c_all := hthm.2.2 p₀ e₀ 1 (1 / 3) 1 he0_norm (by rw [hx_s]; norm_num)
    (by rw [hx_s]; norm_num)
  have hclamp_le : inner ℝ (corridorSafeProj p₀ e₀ 1 (1 / 3) x (noveltyGrad P φ dφ x)) e₀ ≤ 0 :=
    (hpart_c_all.1 (noveltyGrad P φ dφ x)).2.2.2.2.2.1 (by rw [hx_s]; norm_num)
  have hgI_n : inner ℝ (noveltyGrad P φ dφ x) e₀ = 3 / 2 := by
    rw [hgI_val, PiLp.inner_apply, Fin.sum_univ_two]; simp [e₀]
  have hsafe_ne : corridorSafeProj p₀ e₀ 1 (1 / 3) x (noveltyGrad P φ dφ x) ≠ noveltyGrad P φ dφ x := by
    intro heq
    rw [heq, hgI_n] at hclamp_le
    norm_num at hclamp_le
  have hfin_inv := (hpart_c_all.1 (noveltyGrad P φ dφ x)).2.2.2.2.2.2.2
  have hpart_c := hpart_c_all.2
  have hgate := hpart_c.2.2.2.1 (by norm_num)
  have htang_ne : inner ℝ (noveltyGrad P φ dφ x) (slQuarterTurn e₀) ≠ 0 := by
    rw [hgI_val, PiLp.inner_apply, Fin.sum_univ_two]
    simp [slQuarterTurn, e₀]
  have hasc := hpart_c.2.2.2.2 htang_ne
  exact ⟨hlog_det, hscal.1, hscal.2.1, hdir_asc, hgate.1, hgate.2.1,
    hsafe_ne, hfin_inv, hasc.2.2.1, hasc.2.2.2⟩

/-- Non-vacuity witness for **Theorem 4** (`multiscale_conductance_doorway_nonpinching`):
exercises:
- direct causal `rasterDoorwayCoupling` coarse pinch blackout (`h = 3/2 > 1`) AND resolved open
  transmission + positive open-doorway flux (`h = 1 ≤ 1`);
- general cut uniqueness & blackout `(a3)` on 3-site pinched graph (`∀ ψ*, L_κ ψ* = S3 → ψ* 2 = 0`);
- 3-site open chain `0 -- 1 -- 2` (`ψ_open = ![5/4, 1/2, 1/4]` at `κ = 1` vs
  `ψ_low_kappa = ![44/21, 8/7, 16/21]` at `κ = 1/2`) verifying `(b1)` arrival & doorway flux,
  `(b2)` `L = 2` geometric lower bound `2/27 ≤ 1/4`, source-free 1-hop damping upper bound at site `2`
  (`1/4 ≤ (1/2) * (1/2)`), screening-ratio & `L = 2` bound strict monotonicity, AND `(b3)` strict
  M-matrix dominance `ψ_open u < ψ_low_kappa u` at every site `u : Fin 3`. -/
example :
    let g_open : Coupling (Fin 3) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0
    let g_pinch : Coupling (Fin 3) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) then 1 else 0
    let S3 : Fin 3 → ℝ := ![2, 0, 0]
    let ψ_open : Fin 3 → ℝ := ![5 / 4, 1 / 2, 1 / 4]
    let ψ_low_kappa : Fin 3 → ℝ := ![44 / 21, 8 / 7, 16 / 21]
    let S_bip : (Fin 2 ⊕ Fin 2) → ℝ := fun u => match u with | Sum.inl 0 => 2 | _ => 0
    -- Causal rasterDoorwayCoupling coarse blackout (h = 3/2 > (2-0)/2)
    (let g_rc := rasterDoorwayCoupling 2 0 2 ((0 + 2 - (3 / 2 : ℝ)) / 2) (3 / 2) 0 1
     (∃! ψ_star, screenedLaplacian g_rc 1 (fun _ => 1) ψ_star = S_bip) ∧
     ∀ ψ_star, screenedLaplacian g_rc 1 (fun _ => 1) ψ_star = S_bip → ψ_star (Sum.inl 1) = 0) ∧
    -- Causal rasterDoorwayCoupling resolved transmission + open doorway flux (h = 1 ≤ (2-0)/2)
    (∃ k_off : ℤ,
      let g_rf := rasterDoorwayCoupling 2 0 2 (1 / 3) 1 k_off 1
      ∀ ψ_star, screenedLaplacian g_rf 1 (fun _ => 1) ψ_star = S_bip →
        0 < ψ_star (Sum.inl 1) ∧
        ∃ k : Fin 2, cellFitsDoorway 0 2 (1 / 3) 1 (k_off + (k : ℤ)) ∧
          0 < bondFlux g_rf ψ_star (Sum.inl 1) (Sum.inr k)) ∧
    -- General cut blackout + open arrival flux + L=2 lower bound + damping upper bound + κ dominance
    (∃! ψ_star, screenedLaplacian g_pinch 1 (fun _ => 1) ψ_star = S3) ∧
    (∀ ψ_star, screenedLaplacian g_pinch 1 (fun _ => 1) ψ_star = S3 → ψ_star 2 = 0) ∧
    0 < ψ_open 2 ∧
    ψ_open 2 < ψ_open 1 ∧
    0 < bondFlux g_open ψ_open 2 1 ∧
    (1 * 1 / (1 * 2 + 1) : ℝ) ^ 2 * (2 / (1 * 2 + 1)) ≤ ψ_open 2 ∧
    ψ_open 2 ≤ (1 * 1 / (1 * 1 + 1) : ℝ) * (1 / 2) ∧
    (1 * 1 / (1 * 2 + 1) : ℝ) ^ 2 * (2 / (1 * 2 + 1))
      < (1 * 1 / (1 * 2 + (1 / 2 : ℝ)) : ℝ) ^ 2 * (2 / (1 * 2 + (1 / 2 : ℝ))) ∧
    ∀ u : Fin 3, ψ_open u < ψ_low_kappa u := by
  dsimp only
  set g_open : Coupling (Fin 3) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0
  set g_pinch : Coupling (Fin 3) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) then 1 else 0
  set S3 : Fin 3 → ℝ := ![2, 0, 0]
  set ψ_open : Fin 3 → ℝ := ![5 / 4, 1 / 2, 1 / 4]
  set ψ_low_kappa : Fin 3 → ℝ := ![44 / 21, 8 / 7, 16 / 21]
  set S_bip : (Fin 2 ⊕ Fin 2) → ℝ := fun u => match u with | Sum.inl 0 => 2 | _ => 0
  have hrc := multiscale_conductance_doorway_nonpinching.1.2.1.1 2 0 2 (3 / 2) 0 1 1
    (fun _ => 1) S_bip (by norm_num) (by norm_num) (by norm_num) (fun _ => by norm_num) rfl
  obtain ⟨k_off, _, hrf_sol⟩ := multiscale_conductance_doorway_nonpinching.1.2.1.2 2 (by omega)
    0 2 (1 / 3) 1 1 1 (fun _ => 1) S_bip (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (fun _ => by norm_num)
    (fun u => by
      rcases u with r | k
      · fin_cases r <;> simp [S_bip]
      · simp [S_bip])
    (by simp [S_bip])
  have hg_open_sym : ∀ u v, g_open u v = g_open v u := by
    intro u v; fin_cases u <;> fin_cases v <;> simp [g_open]
  have hg_pinch_sym : ∀ u v, g_pinch u v = g_pinch v u := by
    intro u v; fin_cases u <;> fin_cases v <;> simp [g_pinch]
  have hsol_open : screenedLaplacian g_open 1 (fun _ => 1) ψ_open = S3 := by
    funext i; fin_cases i <;>
      simp [screenedLaplacian, g_open, ψ_open, S3, Fin.sum_univ_three] <;> norm_num
  have hsol_low : screenedLaplacian g_open 1 (fun _ => 1 / 2) ψ_low_kappa = S3 := by
    funext i; fin_cases i <;>
      simp [screenedLaplacian, g_open, ψ_low_kappa, S3, Fin.sum_univ_three] <;> norm_num
  have hcut_res := multiscale_conductance_doorway_nonpinching.1.2.2 g_pinch hg_pinch_sym
    (by norm_num : (0 : ℝ) ≤ 1) (fun _ => 1) S3 (fun _ => by norm_num) ({(2 : Fin 3)} : Finset (Fin 3))
    (fun u hu v hv => by
      rw [Finset.mem_singleton] at hu; subst hu
      fin_cases v
      · simp [g_pinch]
      · simp [g_pinch]
      · exact absurd (Finset.mem_singleton_self _) hv)
    (fun u hu => by rw [Finset.mem_singleton] at hu; subst hu; simp [S3])
  have hψpinch2 : ∀ ψ_star, screenedLaplacian g_pinch 1 (fun _ => 1) ψ_star = S3 → ψ_star 2 = 0 :=
    fun ψ_star hsol => (hcut_res.2 ψ_star hsol).1 2 (Finset.mem_singleton_self _)
  have hS3_nn : ∀ u, 0 ≤ S3 u := fun u => by fin_cases u <;> simp [S3]
  have hb1 := multiscale_conductance_doorway_nonpinching.2.1 g_open hg_open_sym
    (by norm_num : (0 : ℝ) < 1) (fun _ => 1) S3 ψ_open (fun _ => by norm_num) hS3_nn hsol_open
    ({(2 : Fin 3)} : Finset (Fin 3)) 0 1 2
    (by simp [S3])
    (Relation.ReflTransGen.single (by simp [bondStep, g_open]))
    (by decide) (Finset.mem_singleton_self _) (by simp [g_open])
  have hψ2_pos : 0 < ψ_open 2 := hb1.1 2 Relation.ReflTransGen.refl
  have hflux_b1 := hb1.2
    (fun u hu => by rw [Finset.mem_singleton] at hu; subst hu; simp [S3])
    (fun u hu v hv hgv => by
      rw [Finset.mem_singleton] at hu; subst hu
      fin_cases v
      · simp [g_open] at hgv
      · exact ⟨rfl, rfl⟩
      · exact absurd (Finset.mem_singleton_self _) hv)
  let p : Fin 3 → Fin 3 := ![0, 1, 2]
  have hL2 := (multiscale_conductance_doorway_nonpinching.2.2.1.2.1 g_open (by norm_num : (0 : ℝ) ≤ 1)
    (fun _ => 1) S3 ψ_open (fun _ => by norm_num) hS3_nn hsol_open
    (g_min := 1) (d_max := 2) (κ_max := 1) (by norm_num) 2 p
    (fun i => by fin_cases i <;> simp [p, g_open])
    (fun i => by fin_cases i <;> simp [p, vertexDeg, g_open, Fin.sum_univ_three]; norm_num)
    (fun _ => le_rfl)).2
  have hdamp := (multiscale_conductance_doorway_nonpinching.2.2.1.2.2.1 g_open (by norm_num : (0 : ℝ) ≤ 1)
    (fun _ => 1) S3 ψ_open hsol_open (u := 2) (by simp [S3])
    (d_max := 1) (κ_min := 1) (B := 1 / 2)
    (by simp [vertexDeg, g_open, Fin.sum_univ_three])
    (by norm_num) le_rfl (by norm_num)
    (fun v hv => by
      fin_cases v
      · simp [g_open] at hv
      · simp [ψ_open]
      · simp [g_open] at hv)).2.2
  have hmono_L2 := (multiscale_conductance_doorway_nonpinching.2.2.1.2.2.2 1 1 2 (1 / 2) 1 2 2
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)).2
  have hdom := (multiscale_conductance_doorway_nonpinching.2.2.2 g_open hg_open_sym
    (by norm_num : (0 : ℝ) < 1) (fun _ => 1 / 2) (fun _ => 1) S3 ψ_low_kappa ψ_open
    (fun _ => by norm_num) (fun _ => by norm_num) hS3_nn hsol_low hsol_open).2 0
    (by norm_num) (by simp [ψ_open])
  have hreach_all : ∀ u : Fin 3, Relation.ReflTransGen (bondStep g_open) 0 u := by
    intro u
    fin_cases u
    · exact Relation.ReflTransGen.refl
    · exact Relation.ReflTransGen.single (by simp [bondStep, g_open])
    · exact Relation.ReflTransGen.tail (b := (1 : Fin 3))
        (Relation.ReflTransGen.single (by simp [bondStep, g_open]))
        (by simp [bondStep, g_open])
  refine ⟨⟨hrc.1, fun ψ hs => (hrc.2 ψ hs).1⟩,
    ⟨k_off, fun ψ hs => ⟨(hrf_sol ψ hs).1, (hrf_sol ψ hs).2 rfl⟩⟩,
    hcut_res.1, hψpinch2, hψ2_pos, hflux_b1.1, hflux_b1.2,
    by simpa [p, S3] using hL2, hdamp, hmono_L2, fun u => hdom u (hreach_all u)⟩

/-- Non-vacuity witness for **Theorem 5** (`inverse_bath_covariance_whitening_hub_suppression`):
exercises:
- integer bath-sum & `CausalBurgSM.causalGramSum` bridge (`n_maj = 100, n_min = 10, ε = 1, ρ = 3/5`);
- unwhitened majority takeover (`10 < 60`) vs universal-in-`N_maj` whitened minority recovery
  (`ε * ρ = 3/5 ≤ 32/5 = N_min * (1 - ρ²)`) AND majority-query recovery;
- **explicit whitened failure regime** (`ε = 20, N_maj = 100, N_min = 10, ρ = 3/5`:
  `100 * (12 - 32/5) = 560 > 200`, so majority still beats minority after whitening);
- orthogonal `ρ = 0` (`N_maj = 1000, N_min = 10, ε = 1`) zero cross-talk, identical balanced-query
  scores on `u_maj + u_min`, and bounded pure-prototype disparity. -/
example :
    let u_maj : Fin 2 → ℝ := ![1, 0]
    let u_min : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let u_orth : Fin 2 → ℝ := ![0, 1]
    let G_rec := twoClusterBathCov 1 100 10 u_maj u_min
    let G_fail := twoClusterBathCov 20 100 10 u_maj u_min
    let G_orth := twoClusterBathCov 1 1000 10 u_maj u_orth
    -- Integer bath-sum & causalGramSum bridge
    causalGramSum 1 (twoClusterBathSeq 100 10 u_maj u_min) (100 + 10) = G_rec ∧
    bathWhitenedMin 1 100 10 u_maj u_min u_min = whitenedClusterScore G_rec 10 u_min u_min ∧
    -- Unwhitened takeover vs whitened recovery (both minority and majority queries)
    unwhitenedClusterScore 10 u_min u_min < unwhitenedClusterScore 100 u_maj u_min ∧
    whitenedClusterScore G_rec 100 u_maj u_min < whitenedClusterScore G_rec 10 u_min u_min ∧
    whitenedClusterScore G_rec 10 u_min u_maj < whitenedClusterScore G_rec 100 u_maj u_maj ∧
    (∀ N_maj' : ℝ, 0 < N_maj' →
      let G' := twoClusterBathCov 1 N_maj' 10 u_maj u_min
      whitenedClusterScore G' N_maj' u_maj u_min < whitenedClusterScore G' 10 u_min u_min) ∧
    -- Whitened failure regime when ε * ρ > N_min * (1 - ρ²) and N_maj is large
    whitenedClusterScore G_fail 10 u_min u_min < whitenedClusterScore G_fail 100 u_maj u_min ∧
    -- Orthogonal ρ = 0 zero cross-talk & bounded disparity
    whitenedClusterScore G_orth 1000 u_maj u_orth = 0 ∧
    whitenedClusterScore G_orth 1000 u_maj (u_maj + u_orth) = 1000 / 1001 ∧
    whitenedClusterScore G_orth 10 u_orth (u_maj + u_orth) = 10 / 11 ∧
    whitenedClusterScore G_orth 1000 u_maj u_maj - whitenedClusterScore G_orth 10 u_orth u_orth
      < 1 / 11 ∧
    whitenedClusterScore G_orth 1000 u_maj u_maj / whitenedClusterScore G_orth 10 u_orth u_orth
      < 1 + 1 / 10 := by
  dsimp only
  set u_maj : Fin 2 → ℝ := ![1, 0]
  set u_min : Fin 2 → ℝ := ![3 / 5, 4 / 5]
  set u_orth : Fin 2 → ℝ := ![0, 1]
  have hum : dotProduct u_maj u_maj = 1 := by simp [u_maj, dotProduct, Fin.sum_univ_two]
  have hun : dotProduct u_min u_min = 1 := by simp [u_min, dotProduct, Fin.sum_univ_two]; norm_num
  have huo : dotProduct u_orth u_orth = 1 := by simp [u_orth, dotProduct, Fin.sum_univ_two]
  have hρ : dotProduct u_maj u_min = 3 / 5 := by simp [u_maj, u_min, dotProduct, Fin.sum_univ_two]
  have hρ0 : dotProduct u_maj u_orth = 0 := by simp [u_maj, u_orth, dotProduct, Fin.sum_univ_two]
  have hrec := inverse_bath_covariance_whitening_hub_suppression 1 100 10
    (by norm_num) (by norm_num) (by norm_num) u_maj u_min hum hun
  have hfail := inverse_bath_covariance_whitening_hub_suppression 20 100 10
    (by norm_num) (by norm_num) (by norm_num) u_maj u_min hum hun
  have horth := inverse_bath_covariance_whitening_hub_suppression 1 1000 10
    (by norm_num) (by norm_num) (by norm_num) u_maj u_orth hum huo
  have hbridge := hrec.1.1 100 10 u_min
  have hunw : unwhitenedClusterScore 10 u_min u_min < unwhitenedClusterScore 100 u_maj u_min :=
    hrec.2.1.2.mpr (by rw [hρ]; norm_num)
  have hrec_min : whitenedClusterScore (twoClusterBathCov 1 100 10 u_maj u_min) 100 u_maj u_min
      < whitenedClusterScore (twoClusterBathCov 1 100 10 u_maj u_min) 10 u_min u_min :=
    hrec.2.2.1.2.1.mpr (by rw [hρ]; norm_num)
  have hrec_maj : whitenedClusterScore (twoClusterBathCov 1 100 10 u_maj u_min) 10 u_min u_maj
      < whitenedClusterScore (twoClusterBathCov 1 100 10 u_maj u_min) 100 u_maj u_maj :=
    hrec.2.2.2.1.2.mpr (by rw [hρ]; norm_num)
  have hall_Nmaj := hrec.2.2.1.2.2.mpr (by rw [hρ]; norm_num)
  have hfail_lt : whitenedClusterScore (twoClusterBathCov 20 100 10 u_maj u_min) 10 u_min u_min
      < whitenedClusterScore (twoClusterBathCov 20 100 10 u_maj u_min) 100 u_maj u_min := by
    have hdiff := hfail.2.2.1.1
    have hΔ_pos := hfail.1.2.2.2.1
    rw [hρ] at hdiff
    have hnum_neg : (100 : ℝ) * (10 * (1 - (3 / 5 : ℝ) ^ 2) - 20 * (3 / 5)) + 20 * 10 < 0 := by norm_num
    have hdiv_neg : ((100 : ℝ) * (10 * (1 - (3 / 5 : ℝ) ^ 2) - 20 * (3 / 5)) + 20 * 10)
        / ((100 + 20) * (10 + 20) - 100 * 10 * (3 / 5 : ℝ) ^ 2) < 0 :=
      div_neg_of_neg_of_pos hnum_neg (by rw [← hρ]; exact hΔ_pos)
    linarith
  have ho := horth.2.2.2.2 hρ0
  have ho_bd := ho.2.2.2.2.2.2 (by norm_num)
  refine ⟨by simpa using hbridge.1, by simpa using hbridge.2.2.2.2,
    hunw, hrec_min, hrec_maj, hall_Nmaj, hfail_lt, ho.1,
    by simpa [show (1000 : ℝ) + 1 = 1001 by norm_num] using ho.2.2.2.2.1,
    by simpa [show (10 : ℝ) + 1 = 11 by norm_num] using ho.2.2.2.2.2.1,
    by simpa [show (10 : ℝ) + 1 = 11 by norm_num] using ho_bd.2.1,
    ho_bd.2.2.2.2⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (5 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_fiber_bundle_joint_abstraction_order_separation : NodeMeta :=
  { decl := ``fiber_bundle_joint_abstraction_order_separation, rung := 0, kind := .proven,
    root := .rooted,
    title := "JOINT BASE x FIBER PRODUCT SEPARATION (MOTHERPRIMITIVE ROOTING): hypothesis-free commutator norm split proves Base_Only and fiber-trivial (., 1) collapse swapped order iff (P_A*P_B - P_B*P_A)*x1 = 0 (identically for diagonal bases); any single or relChain orthogonal O(D) family preserves Euclidean distance identically preventing any kappa < 1 contraction on distinct inputs; a product bundle (P, R) with operator-level kappa-contractive P and orthogonal R in O(D_f) satisfies the product norm bound, shared-fiber contraction, orthogonal injectivity iff, and MotherPrimitive plaquette commutator gap (1/2)*||(R_A*R_B - R_B*R_A)*f||^2 >= 0 (strictly > 0 iff (R_A*R_B)*f != (R_B*R_A)*f), simultaneously realized on one pair with distinct globally contractive P_A != P_B and SO(D_f) rotations for all D_b >= 2, D_f >= 3",
    paper := "FiberBundleCurvatureAndScaling.lean; MotherPrimitive.lean; PlatonicProcrustes.lean; SemanticManifoldBridge.lean; ChiralStrategyAndGaugeComposition.lean" }

def node_curved_gauge_connection_holonomy_separation : NodeMeta :=
  { decl := ``curved_gauge_connection_holonomy_separation, rung := 0, kind := .proven,
    root := .rooted,
    title := "CONTEXT-INDEXED ORTHOGONAL TRANSPORT HOLONOMY & HOMONYM-FLOOR SEPARATION (MOTHERPRIMITIVE ROOTING): any context-independent map T suffers minimax target error >= ||y1 - y2|| / 2 and any static R0 in O(D) on unit input and unit targets (c = inner(y1, y2)) suffers the sharp spherical minimax floor sqrt(2*(1 - sqrt((1 + c)/2))) > ||y1 - y2|| / 2 (for y1 != y2, attained by some R* in O(D) whenever y1 + y2 != 0); context-indexed orthogonal transport R_curv(s) in O(D) preserves sphere norms with loop holonomy H = R_curv(s2)^T * R_curv(s1) in O(D), MotherPrimitive holonomy curvature energy (1/2)*||R_curv(s1)*u - R_curv(s2)*u||^2 >= 0 (> 0 iff outputs differ), and matrix energy (1/2)*frobSq(R_curv(s1) - R_curv(s2)) >= 0 (> 0 iff H != 1); Householder O(D) transport achieves exact zero error on arbitrary equal-norm targets (and SO(D) rotBlock01 realizes 1 - cos theta for D >= 2)",
    paper := "FiberBundleCurvatureAndScaling.lean; MotherPrimitive.lean; PlatonicProcrustes.lean" }

def node_corridor_unblocked_directional_novelty_ascent : NodeMeta :=
  { decl := ``corridor_unblocked_directional_novelty_ascent, rung := 0, kind := .proven,
    root := .mathematics,
    title := "CORRIDOR-UNBLOCKED DIRECTIONAL NOVELTY GRADIENT STRICT ASCENT & WALL-CONTACT MUTING OBSTRUCTION: for S.PosDef (P = S^-1) and phi differentiable at x, logNovelty equals (1/2)*(log det(S + phi*phi^T) - log det S) via CausalBurgSM.matrix_determinant_lemma_rankOne with exact gradients and local strict ascent of quadNovelty and logNovelty along every u with inner(gI, u) > 0; scalar-only drives g_mod*v0 with inner(gI, v0) = 0 have zero directional novelty derivative, and contact gating mutes every corridor point whenever w_corr/2 < r_gate; at any interior corridor point x, wallTangentProj preserves clearance for all t and two-sided corridorSafeProj enforces uniform closed-corridor invariance [0, w_corr] for every t >= 0 with t*|inner(v, n)| <= r_margin, while whenever inner(gI, slQuarterTurn n) != 0 both persist in (0, w_corr) and strictly increase quadNovelty and logNovelty for small t > 0",
    paper := "FiberBundleCurvatureAndScaling.lean; CausalBurgShermanMorrison.lean; StuartLandauReciprocalCLR.lean" }

def node_multiscale_conductance_doorway_nonpinching : NodeMeta :=
  { decl := ``multiscale_conductance_doorway_nonpinching, rung := 0, kind := .proven,
    root := .rooted,
    title := "MULTI-SCALE CONDUCTANCE & DOORWAY NON-PINCHING TRANSMISSION (SPATIAL CONDUCTANCE ROOTING): 1D full-cell doorway containment for some cell k holds for every grid phase iff h <= (b - a)/2; via rasterDoorwayCoupling derived directly from cellFitsDoorway, (b - a)/2 < h at phase (a + b - h)/2 forces unique-equilibrium source-free room blackout (psi* = 0, zero flux), whereas 0 < h <= (b - a)/2 yields an open shift with psi* > 0 and positive doorway flux; general cut partitions with S|_A = 0 give unique blackout while open doorways give positive arrival, unique-doorway positive flux, source/hopRatio/L-hop geometric lower bounds, source-free 1-hop damping upper bound, strict kappa-monotonicity of per-hop and L-hop bounds, and M-matrix dominance psi_2* <= psi_1* for 0 < kappa_1 <= kappa_2 (strictly psi_2* u < psi_1* u at every u reachable from a positive-field site u0 where kappa_1 u0 < kappa_2 u0)",
    paper := "FiberBundleCurvatureAndScaling.lean; SpatialConductanceNavigation.lean" }

def node_inverse_bath_covariance_whitening_hub_suppression : NodeMeta :=
  { decl := ``inverse_bath_covariance_whitening_hub_suppression, rung := 0, kind := .proven,
    root := .mathematics,
    title := "EXACT INVERSE-BATH-COVARIANCE WHITENING MAJORITY-HUB SUPPRESSION: on a two-prototype bath (bridged explicitly to integer bath sums and CausalBurgSM.causalGramSum, with rho^2 <= 1 proved via Cauchy-Schwarz), G = eps*I + N_maj*u_maj*u_maj^T + N_min*u_min*u_min^T is PosDef with exact closed-form G^-1; unwhitened scores scale as N_maj/N_min and flip minority queries iff N_min < N_maj*rho, whereas whitened minority recovery holds iff N_maj*(eps*rho - N_min*(1 - rho^2)) < eps*N_min and holds for ALL N_maj > 0 iff eps*rho <= N_min*(1 - rho^2) (proving both hub suppression and the large-N_maj failure regime); at rho = 0 cross-talk vanishes with disparity < eps/(N_min + eps) < eps/N_min and ratio < 1 + eps/N_min independent of N_maj",
    paper := "FiberBundleCurvatureAndScaling.lean; CausalBurgShermanMorrison.lean" }

end Foundation.Rung0.FiberBundleCurvatureAndScaling
