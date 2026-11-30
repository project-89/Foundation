/-
Rung 0 (substrate) — SPECTRAL FIBER-ROUTING OVERHEAD, CONTINUOUS-CURVE TOKEN LIFTING &
CURVATURE-PIVOT SEPARATION, SUBSPACE-FACTORED MULTI-SLOT DEPTH INVARIANCE,
ORIGIN-ANCHORED REFLECTION OBSTRUCTION vs. AFFINE FIBER INVOLUTION, AND
CONTRASTIVE DARK-KNOWLEDGE BASIN SEPARATION
(Wave 14 formalization motivated by Transformer Lohe anatomy and empirical failure boundaries in
`CONV-013` / `CONV-014`; bridging `FiberBundleBaseRouting`, `FiberBundleCurvatureAndScaling`,
`CausalBurgShermanMorrison`, `SemanticManifoldBridge`, `ChiralStrategyAndGaugeComposition`,
`MotherPrimitive`, `BridgeLohe`, `ZeroNNFrontierTheorems`, and `SpectralLoheNystromDuality`).

WHAT THIS MODULE PROVES (5 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms):

1. **Spectral Fiber-Routing Overhead & Effective-Coupling Truncation Theorem (`spectral_fiber_routing_overhead_and_truncation`, `.mathematics` via `FiberBundleBaseRouting.pythagorean_base_fiber_energy`):**
   For any strictly positive finite probability spectrum `p : Fin n → ℝ` (`IsPosProbSpectrum p`:
   `∀ i, 0 < p i` and `∑ i, p i = 1`), with Shannon entropy `H₁ = shannonEntropy p = -∑ pᵢ log pᵢ`,
   Rényi-2 entropy `H₂ = renyiTwoEntropy p = -log (∑ pᵢ²)`, base effective coupling dimension
   `dEff p = (∑ pᵢ²)⁻¹ = exp H₂`, total safe fiber-bundle dimension `dTotal p = exp H₁`, and
   routing overhead multiplier `fiberMultiplier p = dTotal p / dEff p`:
   - **(a) Exact entropy–dimension identities & universal sandwich:**
     `0 < ∑ pᵢ² ≤ 1`, `dEff p = Real.exp (renyiTwoEntropy p)`,
     `fiberMultiplier p = Real.exp (shannonEntropy p - renyiTwoEntropy p)`,
     `1 ≤ dEff p`, `dEff p ≤ dTotal p`, `dTotal p ≤ n`, `1 ≤ fiberMultiplier p`, and
     `fiberMultiplier p ≤ n`;
   - **(b) Exact equality & strict-overhead characterization:**
     `dTotal p = dEff p ↔ ∀ i j, p i = p j`, `fiberMultiplier p = 1 ↔ ∀ i j, p i = p j`,
     `dTotal p = n ↔ ∀ i j, p i = p j`, `dEff p < dTotal p ↔ ∃ i j, p i ≠ p j`, and
     `1 < fiberMultiplier p ↔ ∃ i j, p i ≠ p j` (strictly positive routing-fiber overhead
     whenever the spectrum is non-uniform);
   - **(c) General coordinate-subspace truncation energy loss (`FiberBundle.pythagorean_base_fiber_energy`)
     & Two-Tier Core + Routing-Fiber Tail quantitative law:**
     - for ANY subset `S : Finset (Fin n)` and any state `x : EuclideanSpace ℝ (Fin n)` with
       mode energies `(x i)² = p i`, `‖x‖² = 1`, `‖baseProj (coordSubspace S) x‖² = ∑ i ∈ S, p i`,
       and exact discarded routing-fiber energy `‖fiberProj (coordSubspace S) x‖² = ∑ i ∈ Sᶜ, p i`;
     - for the two-tier core-plus-tail spectrum `twoTierSpectrum k m ε` (`1 ≤ k, 1 ≤ m, 0 < ε < 1`):
       `IsPosProbSpectrum`, closed forms for `dEff`, `shannonEntropy`, and `dTotal`,
       strict overhead `1 < fiberMultiplier ↔ ε * k ≠ (1 - ε) * m` (in particular whenever
       `p_core > p_tail`), `m`-independent base ceiling `dEff < k / (1 - ε)²` paired with unbounded
       total dimension and multiplier growth as `m → ∞`, and exact core-subspace truncation loss
       `‖baseProj‖² = 1 - ε`, `‖fiberProj‖² = ε`.

2. **Continuous-Curve Token Lifting, Zero-Curvature Geodesic Arcs & Curvature-Pivot Separation (`continuous_curve_ema_geodesic_pivot_and_bundle_lift`, `.mathematics` via `CausalBurgSM.matrix_determinant_lemma_rankOne` & `FiberBundleCurvatureAndScaling.BundleState`):**
   Formalizes the causal EMA base curve `emaRaw lam b₀ u` (`b̃_{t+1} = lam • b̃_t + (1 - lam) • u_{t+1}`)
   and spherical normalization `emaBaseCurve lam b₀ u t = sphereNormalize (emaRaw lam b₀ u t)` (`0 < lam < 1`):
   - **(a) Constant-concept arc stability, strict monotone convergence & zero turning curvature:**
     for unit `b₀, u` with `-1 < b₀ ⬝ᵥ u` (sharp antipodal-avoidance boundary),
     - exact closed form `emaRaw t = lam^t • b₀ + (1 - lam^t) • u` with uniform norm floor
       `(1 + b₀ ⬝ᵥ u) / 2 ≤ ‖emaRaw t‖²` (`0 < euclidNorm (emaRaw t)` and `euclidNorm (b_t) = 1`);
     - exact exponential raw alignment convergence `1 - emaRaw t ⬝ᵥ u = lam^t * (1 - b₀ ⬝ᵥ u)`;
     - strictly increasing normalized alignment `b_t ⬝ᵥ u < b_{t+1} ⬝ᵥ u` for all `t` whenever `b₀ ≠ u`,
       with `Tendsto (fun t => b_t ⬝ᵥ u) atTop (nhds 1)` and `Tendsto (fun t => euclidNorm (b_t - u)) atTop (nhds 0)`;
     - exact 2D geodesic cone confinement (`b_t = α_t • b₀ + β_t • u` with `α_t > 0, β_t ≥ 0`),
       zero projection onto every `w ⊥ b₀, u`, and exact collinearity of all orthogonal deflections
       `orthDeflection u (b_t)` and step deflections `orthDeflection u (b_{t+1} - b_t)` along
       `orthDeflection u b₀` (vanishing identically when `b₀ = u`);
   - **(b) Sharp curvature-pivot jump & `CausalBurgSM` Sherman–Morrison innovation jump:**
     when an aligned state `u₁` transitions to a unit concept `u₂` (`c := u₁ ⬝ᵥ u₂`, `-1 < c < 1`),
     - exact raw chord norm `(1 - lam) * √(2 * (1 - c)) > 0`, exact raw orthogonal deflection norm
       `(1 - lam) * √(1 - c²) > 0`, exact normalized orthogonal deflection norm
       `(1 - lam) * √(1 - c²) / euclidNorm b_raw > 0` (vs `0` on intra-arc continuation `u₂ = u₁`),
       and exact positive spherical chord squared distance `2 * (1 - (lam + (1 - lam) * c) / euclidNorm b_raw) > 0`;
     - against a `T`-step (`1 ≤ T`) aligned prefix `S_T := causalGramSum ε₀ (fun _ => u₁) T` (`0 < ε₀`):
       `S_T.PosDef`, exact closed-form `S_T⁻¹`, exact rank-1 log-determinant innovation identity via
       `CausalBurgSM.matrix_determinant_lemma_rankOne`, closed-form quadratic scores for `u₁` vs `u₂`,
       and strict innovation jump `log (1 + u₁ᵀ S_T⁻¹ u₁) < log (1 + u₂ᵀ S_T⁻¹ u₂)`;
   - **(c) Horizontal-base-guided vertical fiber lift (zero horizontal bleed & non-Abelian order separation):**
     on `BundleState D_b D_f` with sector map `sector` and orthogonal vertical fiber operators
     `Q : Sector → O(D_f)`, the lifted trajectory `liftedBundleTraj`:
     - has zero vertical-to-horizontal bleed (`(liftedBundleTraj ... t).1 = emaBaseCurve lam b₀ u t`,
       identically independent of `Q` and `f₀`),
     - preserves vertical fiber norm `euclidNorm f_t = euclidNorm f₀` and pairwise vertical distances
       for all `t`,
     - separates 2-step swapped sectors `(s₁, s₂)` vs `(s₂, s₁)` by `euclidNorm ((Q s₂ * Q s₁ - Q s₁ * Q s₂) *ᵥ f₀)`
       (`> 0 ↔ (Q s₂ * Q s₁) *ᵥ f₀ ≠ (Q s₁ * Q s₂) *ᵥ f₀`), constructively realized for all
       `D_b ≥ 2, D_f ≥ 3` with exact separation `√2 > 0` via `gaugeRot01 D_f, gaugeRot12 D_f ∈ SO(D_f)`.

3. **Multi-Step Depth-Attenuation Obstruction & Subspace-Factored Isometric Multi-Slot Depth Invariance (`multistep_depth_attenuation_and_subspace_factored_stability`, `.rooted` via `MotherPrimitive.motherEnergy`, `procrustesBondCoupling : Coupling (Fin 2)` & `ChiralStrategyAndGaugeComposition`):**
   - **(a) Single-vector contractive depth-decay obstruction:**
     under `h_{t+1} = α • (R_t *ᵥ h_t) + u_t` (`0 < α < 1`, `∀ t, IsOrthogonal (R_t)`, `∀ t, euclidNorm (u_t) ≤ M`):
     exact superposition `h_L = h_sig L + h_int L`, exact exponential outer-signal decay
     `euclidNorm (h_sig L) = α ^ L * euclidNorm h₀`, interference ceiling
     `euclidNorm (h_int L) ≤ M * (1 - α ^ L) / (1 - α)`; whenever `0 < M` and `0 < euclidNorm h₀`,
     exact iff horizon criterion
     `α ^ L * euclidNorm h₀ < M * (1 - α ^ L) / (1 - α) ↔ α ^ L < M / (M + (1 - α) * euclidNorm h₀)`,
     guaranteed finite horizon `∃ L_max, ∀ L ≥ L_max, ...`, and exact constant-aligned attainment witness
     (`R_t = 1, u_t = M • e`) where actual interference norm strictly beats outer-signal norm for all `L ≥ L_max`;
   - **(b1) Subspace-factored block-orthogonal depth invariance & `MotherPrimitive` outer-slot energy invariance (`.rooted`):**
     for ANY orthogonal inner-clause family `Q_in : Tok → O(D_in)` lifted to
     `innerSlotLift (Q_in a) = blockDiagMat 1 (Q_in a) ∈ O(D_out + D_in)` and ANY word `w : List Tok`,
     letting `R_super := relChain Q_in w` and `M_w := relChain (fun a => innerSlotLift (Q_in a)) w`:
     - `IsOrthogonal R_super`, `IsOrthogonal M_w`, and exact associative folding `M_w = innerSlotLift R_super`;
     - exact zero depth attenuation on outer slot (`outerSlot (M_w *ᵥ v) = outerSlot v`), outer inner-product
       margins, and outer Euclidean retrieval margins across arbitrary depth `L = w.length`, while the
       inner slot evolves isometrically via `R_super`;
     - exact `MotherPrimitive.motherEnergy` outer-slot bond invariance on `procrustesBondCoupling : Coupling (Fin 2)`:
       for EVERY outer probe `p_out`, `E_mother(M_w; concat p_out 0, v) = E_mother(1; concat p_out 0, v) = -⟨p_out, outerSlot v⟩`
       (zero depth attenuation at arbitrary `w.length`), paired with exact inner-probe bond energy
       `E_mother(M_w; concat 0 p_in, v) = -⟨p_in, R_super *ᵥ innerSlot v⟩`;
   - **(b2) Like-for-like subspace-factored contractive-inner recurrence with additive interference (`factoredContractiveRecurrence`):**
     under the EXACT same contractive (`0 < α < 1`, orthogonal `R_in t`) and bounded additive interference
     (`‖u_in t‖ ≤ M`) dynamics as Part (a) restricted to the inner slot
     `h_{t+1} = blockDiagMat 1 (α • R_in t) *ᵥ h_t + concatVec 0 (u_in t)`:
     - `outerSlot (h_L) = outerSlot h₀` identically for EVERY depth `L` (ZERO outer-slot depth attenuation,
       ZERO outer margin degradation, and exact `MotherPrimitive.motherEnergy` outer-probe bond invariance
       `E_mother(1; concat p_out 0, h_L) = -⟨p_out, outerSlot h₀⟩`),
     - while `innerSlot (h_L) = contractiveRecurrence α R_in u_in (innerSlot h₀) L` satisfies the exact
       Part (a) signal-decay and interference-envelope laws quarantined inside `F_inner`;
   - **(c) Telescoping linear isometric multi-step error stability vs. exponential non-orthogonal blowup:**
     - exact Frobenius-to-operator norm bound `euclidNorm (M *ᵥ w) ≤ √(frobSq M) * euclidNorm w`;
     - for ANY two orthogonal operator sequences `Q, Qhat : ℕ → O(D)` with per-step operator error `≤ ε`
       (in particular when `√(frobSq (Qhat k - Q k)) ≤ ε`), exact linear accumulation
       `euclidNorm ((matChain Qhat K - matChain Q K) *ᵥ v) ≤ (K : ℝ) * ε * euclidNorm v` for all `v`;
     - sharp non-orthogonal contrast: for `Q k = 1` and `A k = (1 + ε) • 1` (`0 < ε`, exact per-step error `ε`),
       `euclidNorm ((matChain A K - matChain Q K) *ᵥ v) = ((1 + ε) ^ K - 1) * euclidNorm v`, strictly
       exceeding `(K : ℝ) * ε * euclidNorm v` for every `K ≥ 2` and `v ≠ 0`, and diverging as `K → ∞`.

4. **Global Origin-Anchored Householder Reflection Obstruction & Affine Fiber-Localized Midpoint-Centered Involution Cure (`origin_reflection_obstruction_and_affine_fiber_involution`, `.mathematics`):**
   - **(a) Origin-anchored Householder reflection algebra, bilateral error identity & multi-domain spectral ceiling:**
     for any unit `q : Fin D → ℝ` (`q ⬝ᵥ q = 1`), `R_q := householderMat q = 1 - 2 • vecMulVec q q` satisfies:
     - `R_qᵀ = R_q`, `R_q * R_q = 1`, `IsOrthogonal R_q`, and `R_q.det = -1`;
     - exact bilateral squared-error identity for any pair `a, b` with `m = pairMidpoint a b`, `d = pairHalfDiff a b`:
       `‖R_q *ᵥ a - b‖² - ‖a - b‖² = 4 * ((m ⬝ᵥ q)² - (d ⬝ᵥ q)²)` (and identically for `a ↔ b`),
       exact swap iff characterization `R_q *ᵥ a = b ↔ m ⬝ᵥ q = 0 ∧ (d ⬝ᵥ q)² = d ⬝ᵥ d`,
       sharp iff improvement/degradation criteria, and exact finite cross-domain ensemble sum
       `∑ ‖R_q *ᵥ a_i - b_i‖² - ∑ ‖a_i - b_i‖² = 4 * (∑ (m_i ⬝ᵥ q)² - ∑ (d_i ⬝ᵥ q)²)`;
     - exact Orthogonal Multi-Domain Spectral Ceiling (Bessel): for `k` mutually orthogonal equal-norm axes
       `d_1, ..., d_k` (`d_i ⬝ᵥ d_i = s ≥ 0`), ANY single unit axis `q` obeys `∑ (d_i ⬝ᵥ q)² ≤ s`
       (attained at `q = (1 / √s) • d_0` when `1 ≤ k, 0 < s`), capturing at most `1 / k` of total variance
       `k * s`, AND leaving ensemble residual at least `(1 - 1 / k) * ∑ ‖a_i - b_i‖² + 4 ∑ (m_i ⬝ᵥ q)²`;
   - **(b) Affine fiber-localized midpoint-centered involution cure (`affineReflect m P`):**
     for ANY midpoint `m` and ANY orthogonal projector `P` (`IsOrthProjector P`: `Pᵀ = P ∧ P * P = P`):
     - exact global involution `affineReflect m P (affineReflect m P x) = x`,
     - exact global Euclidean isometry `euclidNorm (affineReflect m P x - affineReflect m P y) = euclidNorm (x - y)`,
     - exact midpoint fixation `affineReflect m P m = m`,
     - exact zero-error bilateral swap `affineReflect m P a = b ∧ affineReflect m P b = a` whenever `P *ᵥ d = d`,
     - exact neutral preservation `affineReflect m P (m + n) = m + n` (and neutral-shifted swap
       `affineReflect m P (a + n) = b + n ∧ affineReflect m P (b + n) = a + n`) whenever `P *ᵥ n = 0`,
     - explicit multi-domain rank-`k` fiber projector `fiberProjector e = ∑ vecMulVec (e i) (e i)` for
       orthonormal axes `e : Fin k → Fin D → ℝ` satisfying `IsOrthProjector`, preserving every polarity axis,
       annihilating every neutral vector orthogonal to `{e i}`, AND achieving exact zero-error bilateral swap
       across ALL `k` orthogonal antonym pairs when localized to each pair's midpoint `m_i` (breaking the
       `(1 - 1 / k)` rank-1 residual floor to `0`).

5. **Contrastive Dark-Knowledge Trajectory Separation (`J^+` vs `J^-`) & `MotherPrimitive` / `BridgeLohe` Rooted Basin Flip (`contrastive_trajectory_basin_separation`, `.rooted` via `MotherPrimitive.motherEnergy`, `procrustesBondCoupling : Coupling (Fin 2)`, & `BridgeLohe.loheRHS`):**
   For unit target `z_pos` and unit error branch `z_err` with positive overlap `0 < c := z_pos ⬝ᵥ z_err < 1`
   and unit spherical midpoint `m_unit := sphereMidpoint z_pos z_err = (1 / √(2(1 + c))) • (z_pos + z_err)`:
   - **(a) Curated positive-only (`α = 0`) transverse attraction & uncurated both-positive (`α = -1`) midpoint hallucination:**
     - under curated positive-only coupling `posOnlyEnergy z_pos z = -(1/2)(z_pos ⬝ᵥ z)²` (`α = 0`):
       `posOnlyEnergy z_pos z_err = -(1/2) c² < 0` sits strictly below orthogonal states, any query `x` with
       `0 < z_pos ⬝ᵥ x < z_err ⬝ᵥ x` has lower unweighted energy at `z_err`, and along every unit transverse
       geodesic `η(θ)` (`w ⊥ z_pos, z_err`), `z_err` is a **strict global transverse minimizer**
       (`g'(0) = 0, g''(0) = +c² > 0`, and `∀ θ, sin θ ≠ 0 → E⁺(z_err) < E⁺(η θ)`); along the geodesic `γ`
       toward `z_pos`, `z_err` is NOT a critical point (`f'_0(0) = -c √(1 - c²) < 0`, proved explicitly);
     - under **uncurated both-positive coupling** (`α = -1`, reinforcing both `z_pos` and `z_err`
       positively), `z_pos` and `z_err` become energy-degenerate AND the spherical midpoint `m_unit`
       strictly lowers energy below `z_pos` (`E(-1; m_unit) - E(-1; z_pos) = -(c (1 - c)) / 2 < 0`);
   - **(b) Contrastive energy `E_contrast(z) = -(1/2)(z_pos ⬝ᵥ z)² + (α/2)(z_err ⬝ᵥ z)²` exact midpoint threshold,
     margin amplification, Goldilocks window, interior geodesic acceleration, target bias & transverse flip:**
     - exact basin values `E_contrast(z_pos) = -(1 - α c²)/2`, `E_contrast(z_err) = (α - c²)/2`,
       `E_contrast(m_unit) = ((α - 1)/4)(1 + c)`, and amplified gap `((1 + α)/2)(1 - c²)`;
     - sharp midpoint-hallucination iff thresholds:
       `E_contrast(z_pos) < E_contrast(m_unit) ↔ 0 < 1 + α * (1 + 2 * c)` (i.e. `α > -1 / (1 + 2c)`) and
       `E_contrast(m_unit) < E_contrast(z_err) ↔ 0 < α + 1 + 2 * c`; thus curated positive-only `α = 0`
       already removes the `α = -1` midpoint hallucination (`E⁺(z_pos) < E⁺(m_unit) < E⁺(z_err)`), while
       contrastive `α > 0` strictly widens the total gap AND both midpoint margins relative to `α = 0`;
     - exact baseline-flip & Goldilocks iff characterizations:
       `0 < E_contrast(z_err) ↔ c² < α`, `E_contrast(z_pos) < 0 ↔ α * c² < 1`, with explicit proof that
       `α = 1` lies strictly inside the nonempty window `(c², 1/c²)` (`E_1(z_pos) < 0 < E_1(z_err)`);
     - along the unit great-circle geodesic `γ(θ)` from `z_err` (`θ = 0`) to `z_pos` (`θ = arccos c`):
       first-order endpoint slope `f'_α(0) = -c √(1 - c²) < 0` and tangent descent alignment `c √(1 - c²)`
       are **identical for every `α` (including `α = 0`)**, while contrastive `α > 0` strictly accelerates
       the already-negative geodesic descent at **EVERY interior point `θ ∈ (0, arccos c)`**
       (`f'_α(θ) < f'_0(θ) < 0`, `f'_α(θ) - f'_0(θ) = -α cos θ sin θ < 0`), strictly lowers endpoint curvature
       to `2 c² - 1 - α` (`< 0 ↔ 2 c² - 1 < α`, and in particular `< 0` whenever `c² < α`), AND induces an
       exact target-point slope `f'_α(arccos c) = -α c √(1 - c²)` (disclosing nonzero target bias past `z_pos`
       whenever `α ≠ 0`);
     - along every unit transverse geodesic `η(θ) = cos θ • z_err + sin θ • w`:
       exact first derivative `0`, exact second derivative `c² - α` (`< 0 ↔ c² < α`), and strict
       global transverse repulsion `∀ θ, sin θ ≠ 0 → E_contrast(η θ) < E_contrast(z_err)` iff `c² < α`;
   - **(c) Dual Spine Rooting (`MotherPrimitive.motherEnergy` & `SU(2) ≅ S³` `BridgeLohe.loheRHS`):**
     - arbitrary-`D` exact bilinear polarization identity on `procrustesBondCoupling : Coupling (Fin 2)`
       with real symmetric operator `J_contrast := vecMulVec z_pos z_pos - α • vecMulVec z_err z_err`:
       `contrastiveEnergy α z_pos z_err z = (1/2) * motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) J_contrast) ![embedRectToComplex (colVec z), embedRectToComplex (colVec z)]`;
     - genuine `D = 4` (`ℍ ≅ S³ ≅ SU(2)`) constrained-gradient flow bridge: for any unit quaternions
       `q_pos, q_err, q : ℍ` and any `α : ℝ`, proves exact coordinate equivalence to `contrastiveEnergy`,
       ambient `HasGradientAt`, existence and uniqueness `∃! t, IsConstrainedGradientFor E_q q t` on
       `S³ ⊂ ℍ`, exact match `-t = BridgeLohe.loheRHS q (g_q q)`, and exact coordinate correspondence
       with `contrastiveDescentForce`.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical models motivated by
  Transformer Lohe anatomy and empirical mechanisms in `CONV-013` / `CONV-014`. No formal equivalence
  between these Lean definitions and any Python script or empirical benchmark is proved here.
- **Theorem 1 scope:** Operates on strictly positive finite probability spectra (`∀ i, 0 < p i`,
  avoiding `0 log 0` conventions) and orthogonal coordinate subspaces `coordSubspace S` of
  `EuclideanSpace ℝ (Fin n)`. Proves exact algebraic/analytic bounds and the two-tier `m → ∞`
  routing-multiplier divergence; empirical neural-network loss deltas (e.g., `+3.89` on GPT-2) and
  specific numerical ratios (`~2.4×`) are empirical observations outside kernel scope.
- **Theorem 2 scope:** `emaRaw` / `emaBaseCurve` formalizes causal first-order spherical EMA on
  `Fin D → ℝ`. Part (a) requires the sharp antipodal-avoidance hypothesis `-1 < b₀ ⬝ᵥ u` (witnessed
  sharp at `b₀ = -u, lam = 1/2, t = 1`, where `emaRaw = 0`, in `NonVacuityExamples`). Part (b)'s
  `CausalBurgSM` innovation jump models a pure constant-`u₁` prefix of length `T ≥ 1`
  (`S_T = ε₀ I + T u₁ u₁ᵀ`), not noisy multi-concept histories. Part (c) takes an abstract sector
  classifier `sector : (Fin D_b → ℝ) → Sector` and orthogonal connection `Q : Sector → O(D_f)` as
  explicit inputs (no online learning of `Q` or clustering into sectors is formalized), and
  `liftedBundleTraj` defines the horizontal base directly as `emaBaseCurve` independent of `Q` and
  `f₀`, so zero vertical-to-horizontal bleed holds structurally by definition of the product lift.
- **Theorem 3 scope:** Part (a) models a linear contractive recurrence with fixed scalar decay
  `0 < α < 1`, orthogonal step maps `R_t ∈ O(D)`, and bounded additive interference `‖u_t‖ ≤ M`.
  Parts (b1) and (b2) model exact block-diagonal subspace factoring `I_outer ⊕ Q_in` and
  `I_outer ⊕ (α • R_in t)` with zero cross-slot coupling and inner-only additive interference
  `concatVec 0 (u_in t)`; empirical architectures may exhibit finite cross-slot leakage. Parts (b1)/(b2)'s
  `.rooted` bridge uses the 2-site `procrustesBondCoupling : Coupling (Fin 2)` polarization identity
  on `MotherPrimitive.motherEnergy` (matching Waves 12–13; Parts (a) and (c) are pure linear algebra).
  Part (c)'s linear bound `≤ K ε ‖v‖` assumes BOTH `Q_k ∈ O(D)` and `Qhat_k ∈ O(D)`; the `(1 + ε) • 1`
  vs `Q = 1` witness proves orthogonality of `Qhat` is necessary to prevent exponential blowup (and does
  not claim attainment of exact `K ε` by orthogonal pairs on the unit sphere).
- **Theorem 4 scope:** Pure finite-dimensional Euclidean algebra and orthogonal projection geometry.
  Part (b) assumes the local domain midpoint `m` and an orthogonal polarity-fiber projector `P` with
  `P *ᵥ d = d` are provided (no online midpoint estimation or unsupervised polarity-subspace discovery
  is formalized). Across `k` pairs with distinct midpoints `m_i`, Part (b2)'s zero-residual cure applies
  `k` per-pair-midpoint affine maps `affineReflect m_i P` (collapsing to one global affine map iff the
  midpoints coincide).
- **Theorem 5 scope:** Models a single-pair quadratic nematic/contrastive potential
  `-(1/2)(z_pos ⬝ᵥ z)² + (α/2)(z_err ⬝ᵥ z)²` on unit vectors `z_pos, z_err` with `0 < z_pos ⬝ᵥ z_err < 1`
  (not multi-branch trace ensembles or stochastic trajectory sampling). Under curated positive-only
  coupling (`α = 0`), `z_err` is NOT a critical point (`f'_0(0) = -c √(1 - c²) < 0` is identical for all `α`)
  and `α = 0` already removes the midpoint hallucination of uncurated both-positive coupling (`α = -1`),
  since `E_α(z_pos) < E_α(m_unit) ↔ 0 < 1 + α(1 + 2c)`; contrastive coupling (`α > 0`) strictly widens
  both midpoint margins and the total gap, strictly accelerates interior geodesic descent
  (`f'_α(θ) < f'_0(θ) < 0`) on `(0, arccos c)`, flips `z_err` into a positive-energy global transverse
  repeller iff `c² < α`, and achieves `E(z_pos) < 0 < E(z_err)` iff `c² < α < 1 / c²`. **Target bias:**
  for `α ≠ 0`, `z_pos` is NOT a constrained critical point (`f'_α(arccos c) = -α c √(1 - c²) ≠ 0`, proved
  in (b)); the spherical minimizer shifts past `z_pos` away from `z_err` to the top eigenvector of
  `J_contrast`. Part (c1)'s `MotherPrimitive` identity is an exact bilinear polarization identity using
  the symmetric 2-site `procrustesBondCoupling : Coupling (Fin 2)` with real symmetric (non-orthogonal,
  non-unitary) `J_contrast = z_pos z_posᵀ - α z_err z_errᵀ` embedded via `procrustesConn`, whereas
  Part (c2)'s `BridgeLohe.loheRHS` constrained-gradient theorem provides the substantive `S³ ≅ SU(2)`
  induced-metric gradient rooting at a single unit state `q` (no global ODE convergence theorem on `S³`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.FiberBundleBaseRouting
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CausalBurgShermanMorrison
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FiberBundleCurvatureAndScaling

namespace Foundation.Rung0.ContinuousCurveFiberSymbolicTransport

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.FiberBundle
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CausalBurgSM
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.FiberBundleCurvatureAndScaling
open InnerProductSpace
open scoped BigOperators Matrix RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ============================================================================
    SHARED PRIVATE HELPERS (EUCLIDEAN & ORTHOGONAL ALGEBRA, CALCULUS)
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
  have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin D)) u v
  simpa [dotProduct, sq] using h

private lemma isOrthogonal_one {D : ℕ} : IsOrthogonal (1 : Matrix (Fin D) (Fin D) ℝ) :=
  ⟨by simp, by simp⟩

private lemma isOrthogonal_mul {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) (hB : IsOrthogonal B) : IsOrthogonal (A * B) := by
  rw [isOrthogonal_iff_transpose_mul_self]
  exact orth_mul hA.1 hB.1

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

private lemma log_lt_sub_one_of_pos_ne_one {x : ℝ} (hx : 0 < x) (hne : x ≠ 1) :
    Real.log x < x - 1 := by
  have hlog_ne : Real.log x ≠ 0 := by
    intro h0
    apply hne
    calc x = Real.exp (Real.log x) := (Real.exp_log hx).symm
      _ = Real.exp 0 := by rw [h0]
      _ = 1 := Real.exp_zero
  have hlt := Real.add_one_lt_exp hlog_ne
  rw [Real.exp_log hx] at hlt
  linarith

private lemma log_eq_sub_one_iff_eq_one {x : ℝ} (hx : 0 < x) :
    Real.log x = x - 1 ↔ x = 1 := by
  constructor
  · intro heq
    by_contra hne
    exact absurd heq (ne_of_lt (log_lt_sub_one_of_pos_ne_one hx hne))
  · intro h1
    subst h1
    simp

end SharedHelpers

/-! ============================================================================
    SECTION 1 — SPECTRAL FIBER-ROUTING OVERHEAD & EFFECTIVE-COUPLING TRUNCATION
    ============================================================================ -/

section SpectralFiberRoutingOverhead

/-- Strictly positive finite probability spectrum on `Fin n`. -/
def IsPosProbSpectrum {n : ℕ} (p : Fin n → ℝ) : Prop :=
  (∀ i : Fin n, 0 < p i) ∧ ∑ i : Fin n, p i = 1

/-- Shannon spectral entropy `H₁(p) = - ∑ᵢ pᵢ log pᵢ`. -/
noncomputable def shannonEntropy {n : ℕ} (p : Fin n → ℝ) : ℝ :=
  - ∑ i : Fin n, p i * Real.log (p i)

/-- Rényi-2 collision entropy `H₂(p) = - log (∑ᵢ pᵢ²)`. -/
noncomputable def renyiTwoEntropy {n : ℕ} (p : Fin n → ℝ) : ℝ :=
  - Real.log (∑ i : Fin n, p i ^ 2)

/-- Effective coupling (base) dimension / participation ratio `d_eff(p) = (∑ᵢ pᵢ²)⁻¹ = exp(H₂)`. -/
noncomputable def dEff {n : ℕ} (p : Fin n → ℝ) : ℝ :=
  (∑ i : Fin n, p i ^ 2)⁻¹

/-- Total safe fiber-bundle dimension `d_total(p) = exp(H₁(p))`. -/
noncomputable def dTotal {n : ℕ} (p : Fin n → ℝ) : ℝ :=
  Real.exp (shannonEntropy p)

/-- Spectral routing-fiber overhead multiplier `M(p) = d_total(p) / d_eff(p) = exp(H₁ - H₂)`. -/
noncomputable def fiberMultiplier {n : ℕ} (p : Fin n → ℝ) : ℝ :=
  dTotal p / dEff p

/-- Two-tier core + routing-fiber tail probability spectrum on `Fin (k + m)`:
`k` uniform core modes carrying total mass `1 - ε`, and `m` uniform routing-fiber tail modes
carrying total mass `ε`. -/
noncomputable def twoTierSpectrum (k m : ℕ) (ε : ℝ) : Fin (k + m) → ℝ :=
  fun i => if i.val < k then (1 - ε) / (k : ℝ) else ε / (m : ℝ)

/-- Coordinate subspace of `EuclideanSpace ℝ (Fin n)` supported on mode subset `S : Finset (Fin n)`. -/
def coordSubspace {n : ℕ} (S : Finset (Fin n)) : Submodule ℝ (EuclideanSpace ℝ (Fin n)) where
  carrier := {x | ∀ i : Fin n, i ∉ S → x i = 0}
  add_mem' ha hb i hi := by simp [ha i hi, hb i hi]
  zero_mem' i _ := by simp
  smul_mem' c x hx i hi := by simp [hx i hi]

/-- First-`k` core coordinate subset `{i : Fin (k + m) | i.val < k}`. -/
def coreModeSet (k m : ℕ) : Finset (Fin (k + m)) :=
  Finset.univ.filter fun i : Fin (k + m) => i.val < k

private lemma posProb_pos_n {n : ℕ} {p : Fin n → ℝ} (hp : IsPosProbSpectrum p) : 0 < n := by
  by_contra h0
  have hn : n = 0 := by omega
  subst hn
  have hsum := hp.2
  simp at hsum

private lemma posProb_sq_sum_pos {n : ℕ} {p : Fin n → ℝ} (hp : IsPosProbSpectrum p) :
    0 < ∑ i : Fin n, p i ^ 2 := by
  have hn : 0 < n := posProb_pos_n hp
  haveI : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  exact Finset.sum_pos (fun i _ => sq_pos_of_pos (hp.1 i)) Finset.univ_nonempty

private lemma posProb_le_one {n : ℕ} {p : Fin n → ℝ} (hp : IsPosProbSpectrum p) (i : Fin n) :
    p i ≤ 1 := by
  calc p i ≤ ∑ j : Fin n, p j :=
        Finset.single_le_sum (fun j _ => le_of_lt (hp.1 j)) (Finset.mem_univ i)
    _ = 1 := hp.2

private lemma posProb_sq_sum_le_one {n : ℕ} {p : Fin n → ℝ} (hp : IsPosProbSpectrum p) :
    ∑ i : Fin n, p i ^ 2 ≤ 1 := by
  calc ∑ i : Fin n, p i ^ 2
      ≤ ∑ i : Fin n, p i := by
        refine Finset.sum_le_sum fun i _ => ?_
        have hpos := hp.1 i
        have hle := posProb_le_one hp i
        nlinarith
    _ = 1 := hp.2

private lemma shannon_ge_renyiTwo {n : ℕ} {p : Fin n → ℝ} (hp : IsPosProbSpectrum p) :
    renyiTwoEntropy p ≤ shannonEntropy p ∧
    (shannonEntropy p = renyiTwoEntropy p ↔ ∀ i j : Fin n, p i = p j) := by
  set S : ℝ := ∑ j : Fin n, p j ^ 2
  have hS : 0 < S := posProb_sq_sum_pos hp
  have hterm_nn : ∀ i : Fin n, 0 ≤ p i * ((p i / S - 1) - Real.log (p i / S)) := by
    intro i
    have hpi : 0 < p i := hp.1 i
    have hle := Real.log_le_sub_one_of_pos (div_pos hpi hS)
    exact mul_nonneg (le_of_lt hpi) (by linarith)
  have hgap_eq : shannonEntropy p - renyiTwoEntropy p
      = ∑ i : Fin n, p i * ((p i / S - 1) - Real.log (p i / S)) := by
    have hsplit : ∀ i : Fin n,
        p i * ((p i / S - 1) - Real.log (p i / S))
          = p i ^ 2 / S - p i - p i * Real.log (p i) + p i * Real.log S := by
      intro i
      rw [Real.log_div (hp.1 i).ne' hS.ne']
      ring
    simp_rw [hsplit]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
      ← Finset.sum_div, ← Finset.sum_mul, hp.2, one_mul, div_self hS.ne']
    unfold shannonEntropy renyiTwoEntropy
    dsimp only [S]
    ring
  have hge : renyiTwoEntropy p ≤ shannonEntropy p := by
    have hnn : 0 ≤ ∑ i : Fin n, p i * ((p i / S - 1) - Real.log (p i / S)) :=
      Finset.sum_nonneg fun i _ => hterm_nn i
    linarith
  refine ⟨hge, ?_⟩
  constructor
  · intro heq i j
    have hsum0 : ∑ k : Fin n, p k * ((p k / S - 1) - Real.log (p k / S)) = 0 := by linarith
    have hall : ∀ k : Fin n, p k = S := by
      intro k
      have hk0 := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => hterm_nn a)).mp hsum0 k (Finset.mem_univ k)
      have hdiff0 : (p k / S - 1) - Real.log (p k / S) = 0 :=
        (mul_eq_zero.mp hk0).resolve_left (hp.1 k).ne'
      have hlog_eq : Real.log (p k / S) = p k / S - 1 := by linarith
      have hdiv1 : p k / S = 1 := (log_eq_sub_one_iff_eq_one (div_pos (hp.1 k) hS)).mp hlog_eq
      exact (div_eq_one_iff_eq hS.ne').mp hdiv1
    rw [hall i, hall j]
  · intro hunif
    have hn : 0 < n := posProb_pos_n hp
    let i0 : Fin n := ⟨0, hn⟩
    have hconst : ∀ i : Fin n, p i = p i0 := fun i => hunif i i0
    have hsum_val : (n : ℝ) * p i0 = 1 := by
      have h := hp.2
      simp_rw [hconst] at h
      simpa [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] using h
    have hS_eq : S = p i0 := by
      dsimp only [S]
      simp_rw [hconst]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      calc (n : ℝ) * p i0 ^ 2 = ((n : ℝ) * p i0) * p i0 := by ring
        _ = p i0 := by rw [hsum_val, one_mul]
    have hsum0 : ∑ k : Fin n, p k * ((p k / S - 1) - Real.log (p k / S)) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [hconst k, hS_eq, div_self (hp.1 i0).ne', Real.log_one]
      ring
    linarith

private lemma shannon_le_log_card {n : ℕ} {p : Fin n → ℝ} (hp : IsPosProbSpectrum p) :
    shannonEntropy p ≤ Real.log (n : ℝ) ∧
    (shannonEntropy p = Real.log (n : ℝ) ↔ ∀ i j : Fin n, p i = p j) := by
  have hn : 0 < n := posProb_pos_n hp
  have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hterm_nn : ∀ i : Fin n,
      0 ≤ p i * ((1 / ((n : ℝ) * p i) - 1) - Real.log (1 / ((n : ℝ) * p i))) := by
    intro i
    have hpi : 0 < p i := hp.1 i
    have hle := Real.log_le_sub_one_of_pos (div_pos one_pos (mul_pos hn_pos hpi))
    exact mul_nonneg (le_of_lt hpi) (by linarith)
  have hgap_eq : Real.log (n : ℝ) - shannonEntropy p
      = ∑ i : Fin n, p i * ((1 / ((n : ℝ) * p i) - 1) - Real.log (1 / ((n : ℝ) * p i))) := by
    have hsplit : ∀ i : Fin n,
        p i * ((1 / ((n : ℝ) * p i) - 1) - Real.log (1 / ((n : ℝ) * p i)))
          = 1 / (n : ℝ) - p i + p i * Real.log (n : ℝ) + p i * Real.log (p i) := by
      intro i
      have hpi : p i ≠ 0 := (hp.1 i).ne'
      rw [Real.log_div one_ne_zero (mul_ne_zero hn_pos.ne' hpi), Real.log_one, zero_sub,
        Real.log_mul hn_pos.ne' hpi]
      field_simp [hn_pos.ne', hpi]
      ring
    simp_rw [hsplit]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      mul_one_div_cancel hn_pos.ne', ← Finset.sum_mul, hp.2, one_mul]
    unfold shannonEntropy
    ring
  have hle : shannonEntropy p ≤ Real.log (n : ℝ) := by
    have hnn : 0 ≤ ∑ i : Fin n, p i * ((1 / ((n : ℝ) * p i) - 1) - Real.log (1 / ((n : ℝ) * p i))) :=
      Finset.sum_nonneg fun i _ => hterm_nn i
    linarith
  refine ⟨hle, ?_⟩
  constructor
  · intro heq i j
    have hsum0 : ∑ k : Fin n, p k * ((1 / ((n : ℝ) * p k) - 1) - Real.log (1 / ((n : ℝ) * p k))) = 0 := by
      linarith
    have hall : ∀ k : Fin n, p k = 1 / (n : ℝ) := by
      intro k
      have hk0 := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => hterm_nn a)).mp hsum0 k (Finset.mem_univ k)
      have hdiff0 : (1 / ((n : ℝ) * p k) - 1) - Real.log (1 / ((n : ℝ) * p k)) = 0 :=
        (mul_eq_zero.mp hk0).resolve_left (hp.1 k).ne'
      have hlog_eq : Real.log (1 / ((n : ℝ) * p k)) = 1 / ((n : ℝ) * p k) - 1 := by linarith
      have hdiv1 : 1 / ((n : ℝ) * p k) = 1 :=
        (log_eq_sub_one_iff_eq_one (div_pos one_pos (mul_pos hn_pos (hp.1 k)))).mp hlog_eq
      have hmul1 : (n : ℝ) * p k = 1 := by
        have hne := mul_ne_zero hn_pos.ne' (hp.1 k).ne'
        exact ((div_eq_one_iff_eq hne).mp hdiv1).symm
      field_simp [hn_pos.ne']
      linarith
    rw [hall i, hall j]
  · intro hunif
    let i0 : Fin n := ⟨0, hn⟩
    have hconst : ∀ i : Fin n, p i = p i0 := fun i => hunif i i0
    have hsum_val : (n : ℝ) * p i0 = 1 := by
      have h := hp.2
      simp_rw [hconst] at h
      simpa [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] using h
    have hsum0 : ∑ k : Fin n, p k * ((1 / ((n : ℝ) * p k) - 1) - Real.log (1 / ((n : ℝ) * p k))) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [hconst k, hsum_val, div_one, Real.log_one]
      ring
    linarith

private lemma coordSubspace_baseProj_fiberProj {n : ℕ} (S : Finset (Fin n))
    (x : EuclideanSpace ℝ (Fin n)) :
    let x_S : EuclideanSpace ℝ (Fin n) := WithLp.toLp 2 (fun i => if i ∈ S then x i else 0)
    let x_Sc : EuclideanSpace ℝ (Fin n) := WithLp.toLp 2 (fun i => if i ∈ S then 0 else x i)
    baseProj (coordSubspace S) x = x_S ∧
    fiberProj (coordSubspace S) x = x_Sc ∧
    ‖baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ S, (x i) ^ 2 ∧
    ‖fiberProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, (x i) ^ 2 := by
  dsimp only
  set x_S : EuclideanSpace ℝ (Fin n) := WithLp.toLp 2 (fun i => if i ∈ S then x i else 0)
  set x_Sc : EuclideanSpace ℝ (Fin n) := WithLp.toLp 2 (fun i => if i ∈ S then 0 else x i)
  have hxS_mem : x_S ∈ coordSubspace S := by
    intro i hi
    simp [x_S, hi]
  have hsub_eq : x - x_S = x_Sc := by
    ext i
    by_cases hi : i ∈ S <;> simp [x_S, x_Sc, hi]
  have horth : x - x_S ∈ (coordSubspace S)ᗮ := by
    rw [Submodule.mem_orthogonal]
    intro w hw
    rw [hsub_eq, PiLp.inner_apply]
    refine Finset.sum_eq_zero fun i _ => ?_
    by_cases hi : i ∈ S
    · simp [x_Sc, hi]
    · simp [hw i hi]
  have hbase : baseProj (coordSubspace S) x = x_S :=
    (eq_baseProj_of_mem_of_sub_mem_orth (coordSubspace S) hxS_mem horth).symm
  have hfiber : fiberProj (coordSubspace S) x = x_Sc := by
    rw [fiberProj_def, hbase, hsub_eq]
  have hbase_sq : ‖baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ S, (x i) ^ 2 := by
    rw [hbase, ← real_inner_self_eq_norm_sq, PiLp.inner_apply]
    simp only [x_S, RCLike.inner_apply, conj_trivial]
    have hite : ∀ i : Fin n,
        (if i ∈ S then x i else 0) * (if i ∈ S then x i else 0)
          = if i ∈ S then (x i) ^ 2 else 0 := by
      intro i; by_cases hi : i ∈ S <;> simp [hi, sq]
    simp_rw [hite, Finset.sum_ite_mem, Finset.univ_inter]
  have hfiber_sq : ‖fiberProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, (x i) ^ 2 := by
    rw [hfiber, ← real_inner_self_eq_norm_sq, PiLp.inner_apply]
    simp only [x_Sc, RCLike.inner_apply, conj_trivial]
    have hite : ∀ i : Fin n,
        (if i ∈ S then 0 else x i) * (if i ∈ S then 0 else x i)
          = if i ∈ Sᶜ then (x i) ^ 2 else 0 := by
      intro i; by_cases hi : i ∈ S <;> simp [hi, sq]
    simp_rw [hite, Finset.sum_ite_mem, Finset.univ_inter]
  exact ⟨hbase, hfiber, hbase_sq, hfiber_sq⟩

private lemma card_coreModeSet (k m : ℕ) : (coreModeSet k m).card = k := by
  have hbij : (coreModeSet k m).card = (Finset.univ : Finset (Fin k)).card := by
    refine Finset.card_bij (fun (i : Fin (k + m)) (hi : i ∈ coreModeSet k m) =>
        (⟨i.val, (Finset.mem_filter.mp hi).2⟩ : Fin k))
      (fun _ _ => Finset.mem_univ _)
      (fun a _ b _ h => Fin.ext (congrArg (fun x : Fin k => x.val) h))
      (fun j _ => ⟨⟨j.val, by omega⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, j.isLt⟩, rfl⟩)
  simpa using hbij

private lemma card_coreModeSet_compl (k m : ℕ) : (coreModeSet k m)ᶜ.card = m := by
  have hsum := Finset.card_add_card_compl (coreModeSet k m)
  rw [card_coreModeSet, Fintype.card_fin] at hsum
  omega

private lemma twoTier_sum_split (k m : ℕ) (a b : ℝ) :
    (∑ i : Fin (k + m), if i.val < k then a else b) = (k : ℝ) * a + (m : ℝ) * b := by
  rw [← Finset.sum_add_sum_compl (coreModeSet k m)]
  have h1 : ∑ i ∈ coreModeSet k m, (if i.val < k then a else b) = (k : ℝ) * a := by
    have hcongr : ∑ i ∈ coreModeSet k m, (if i.val < k then a else b)
        = ∑ _i ∈ coreModeSet k m, a := by
      refine Finset.sum_congr rfl fun i hi => ?_
      simp [(Finset.mem_filter.mp hi).2]
    rw [hcongr, Finset.sum_const, card_coreModeSet, nsmul_eq_mul]
  have h2 : ∑ i ∈ (coreModeSet k m)ᶜ, (if i.val < k then a else b) = (m : ℝ) * b := by
    have hcongr : ∑ i ∈ (coreModeSet k m)ᶜ, (if i.val < k then a else b)
        = ∑ _i ∈ (coreModeSet k m)ᶜ, b := by
      refine Finset.sum_congr rfl fun i hi => ?_
      have hnot : ¬ i.val < k := by
        simpa [coreModeSet] using hi
      simp [hnot]
    rw [hcongr, Finset.sum_const, card_coreModeSet_compl, nsmul_eq_mul]
  rw [h1, h2]

/-- **THEOREM 1 (SPECTRAL FIBER-ROUTING OVERHEAD & EFFECTIVE-COUPLING TRUNCATION LAW).**
Certifies the exact inequality hierarchy between base effective coupling dimension
`dEff p = exp(H₂) = (∑ pᵢ²)⁻¹` and total safe fiber-bundle dimension `dTotal p = exp(H₁)`,
its exact equality characterization, the `FiberBundle.pythagorean_base_fiber_energy` truncation
loss law, and the two-tier core + routing-fiber tail quantitative law:
1. **(a) Universal entropy–dimension sandwich:** for every strictly positive probability spectrum
   `p : Fin n → ℝ`, `dEff p = exp(H₂)`, `fiberMultiplier p = exp(H₁ - H₂)`,
   `1 ≤ dEff p ≤ dTotal p ≤ n`, and `1 ≤ fiberMultiplier p`;
2. **(b) Exact equality & strict-overhead iff characterization:**
   `dTotal p = dEff p ↔ fiberMultiplier p = 1 ↔ dTotal p = n ↔ ∀ i j, p i = p j`, and
   `dEff p < dTotal p ↔ 1 < fiberMultiplier p ↔ ∃ i j, p i ≠ p j`;
3. **(c) Coordinate-subspace `FiberBundle.pythagorean_base_fiber_energy` truncation bridge &
   two-tier core + routing-fiber tail quantitative law:**
   - truncating any unit-energy spectral state `x` (`(x i)² = p i`) to mode subset `S` retains
     base energy `∑_{i ∈ S} p i` and loses exact routing-fiber energy `∑_{i ∉ S} p i`;
   - for `twoTierSpectrum k m ε` (`1 ≤ k, 1 ≤ m, 0 < ε < 1`), proves exact closed forms for
     `dEff`, `shannonEntropy`, and `dTotal`, strict overhead `1 < fiberMultiplier ↔ ε * k ≠ (1 - ε) * m`,
     `m`-independent base ceiling `dEff < k / (1 - ε)²` alongside unbounded `dTotal` and
     `fiberMultiplier` growth as `m → ∞`, and exact core-subspace truncation loss `ε`. -/
theorem spectral_fiber_routing_overhead_and_truncation :
    -- (a) Universal entropy-dimension identities & sandwich bounds
    (∀ {n : ℕ} (p : Fin n → ℝ), IsPosProbSpectrum p →
      0 < ∑ i : Fin n, p i ^ 2 ∧
      ∑ i : Fin n, p i ^ 2 ≤ 1 ∧
      dEff p = Real.exp (renyiTwoEntropy p) ∧
      fiberMultiplier p = Real.exp (shannonEntropy p - renyiTwoEntropy p) ∧
      1 ≤ dEff p ∧
      dEff p ≤ dTotal p ∧
      dTotal p ≤ (n : ℝ) ∧
      1 ≤ fiberMultiplier p ∧
      fiberMultiplier p ≤ (n : ℝ)) ∧
    -- (b) Exact equality & strict-overhead characterization
    (∀ {n : ℕ} (p : Fin n → ℝ), IsPosProbSpectrum p →
      (dTotal p = dEff p ↔ ∀ i j : Fin n, p i = p j) ∧
      (fiberMultiplier p = 1 ↔ ∀ i j : Fin n, p i = p j) ∧
      (dTotal p = (n : ℝ) ↔ ∀ i j : Fin n, p i = p j) ∧
      (dEff p < dTotal p ↔ ∃ i j : Fin n, p i ≠ p j) ∧
      (1 < fiberMultiplier p ↔ ∃ i j : Fin n, p i ≠ p j)) ∧
    -- (c1) General FiberBundle.pythagorean_base_fiber_energy truncation energy loss
    (∀ {n : ℕ} (p : Fin n → ℝ), IsPosProbSpectrum p →
      ∀ (S : Finset (Fin n)) (x : EuclideanSpace ℝ (Fin n)),
      (∀ i : Fin n, (x i) ^ 2 = p i) →
        ‖x‖ ^ 2 = 1 ∧
        ‖x‖ ^ 2 = ‖baseProj (coordSubspace S) x‖ ^ 2 + ‖fiberProj (coordSubspace S) x‖ ^ 2 ∧
        ‖baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ S, p i ∧
        ‖fiberProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, p i ∧
        ‖x - baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, p i) ∧
    -- (c2) Two-tier core + routing-fiber tail quantitative law & unbounded multiplier divergence
    (∀ (k m : ℕ) (ε : ℝ), 1 ≤ k → 1 ≤ m → 0 < ε → ε < 1 →
      let p := twoTierSpectrum k m ε
      IsPosProbSpectrum p ∧
      dEff p = ((1 - ε) ^ 2 / (k : ℝ) + ε ^ 2 / (m : ℝ))⁻¹ ∧
      shannonEntropy p = (1 - ε) * Real.log ((k : ℝ) / (1 - ε)) + ε * Real.log ((m : ℝ) / ε) ∧
      dTotal p = ((k : ℝ) / (1 - ε)) ^ (1 - ε) * ((m : ℝ) / ε) ^ ε ∧
      dEff p < (k : ℝ) / (1 - ε) ^ 2 ∧
      (1 < fiberMultiplier p ↔ ε * (k : ℝ) ≠ (1 - ε) * (m : ℝ)) ∧
      (ε / (m : ℝ) < (1 - ε) / (k : ℝ) → dEff p < dTotal p ∧ 1 < fiberMultiplier p) ∧
      (∀ x : EuclideanSpace ℝ (Fin (k + m)), (∀ i, (x i) ^ 2 = p i) →
        ‖baseProj (coordSubspace (coreModeSet k m)) x‖ ^ 2 = 1 - ε ∧
        ‖fiberProj (coordSubspace (coreModeSet k m)) x‖ ^ 2 = ε)) ∧
    (∀ (k : ℕ) (ε B : ℝ), 1 ≤ k → 0 < ε → ε < 1 →
      ∃ m₀ : ℕ, 1 ≤ m₀ ∧ ∀ m : ℕ, m₀ ≤ m →
        dEff (twoTierSpectrum k m ε) < (k : ℝ) / (1 - ε) ^ 2 ∧
        B < dTotal (twoTierSpectrum k m ε) ∧
        B < fiberMultiplier (twoTierSpectrum k m ε)) := by
  have hpart_a : ∀ {n : ℕ} (p : Fin n → ℝ), IsPosProbSpectrum p →
      0 < ∑ i : Fin n, p i ^ 2 ∧
      ∑ i : Fin n, p i ^ 2 ≤ 1 ∧
      dEff p = Real.exp (renyiTwoEntropy p) ∧
      fiberMultiplier p = Real.exp (shannonEntropy p - renyiTwoEntropy p) ∧
      1 ≤ dEff p ∧
      dEff p ≤ dTotal p ∧
      dTotal p ≤ (n : ℝ) ∧
      1 ≤ fiberMultiplier p ∧
      fiberMultiplier p ≤ (n : ℝ) := by
    intro n p hp
    have hS_pos : 0 < ∑ i : Fin n, p i ^ 2 := posProb_sq_sum_pos hp
    have hS_le : ∑ i : Fin n, p i ^ 2 ≤ 1 := posProb_sq_sum_le_one hp
    have hdEff_exp : dEff p = Real.exp (renyiTwoEntropy p) := by
      unfold dEff renyiTwoEntropy
      rw [Real.exp_neg, Real.exp_log hS_pos]
    have hdEff_pos : 0 < dEff p := inv_pos.mpr hS_pos
    have hmult_exp : fiberMultiplier p = Real.exp (shannonEntropy p - renyiTwoEntropy p) := by
      unfold fiberMultiplier dTotal
      rw [hdEff_exp, ← Real.exp_sub]
    have h1_le_dEff : 1 ≤ dEff p := by
      unfold dEff
      exact (one_le_inv₀ hS_pos).mpr hS_le
    have hH2_le_H1 : renyiTwoEntropy p ≤ shannonEntropy p := (shannon_ge_renyiTwo hp).1
    have hdEff_le_dTot : dEff p ≤ dTotal p := by
      rw [hdEff_exp]
      exact Real.exp_le_exp.mpr hH2_le_H1
    have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr (posProb_pos_n hp)
    have hdTot_le_n : dTotal p ≤ (n : ℝ) := by
      unfold dTotal
      calc Real.exp (shannonEntropy p)
          ≤ Real.exp (Real.log (n : ℝ)) := Real.exp_le_exp.mpr (shannon_le_log_card hp).1
        _ = (n : ℝ) := Real.exp_log hn_pos
    have h1_le_mult : 1 ≤ fiberMultiplier p := by
      unfold fiberMultiplier
      exact (one_le_div hdEff_pos).mpr hdEff_le_dTot
    have hmult_le_n : fiberMultiplier p ≤ (n : ℝ) := by
      unfold fiberMultiplier
      calc dTotal p / dEff p ≤ dTotal p / 1 :=
            div_le_div_of_nonneg_left (Real.exp_pos _).le zero_lt_one h1_le_dEff
        _ = dTotal p := div_one _
        _ ≤ (n : ℝ) := hdTot_le_n
    exact ⟨hS_pos, hS_le, hdEff_exp, hmult_exp, h1_le_dEff, hdEff_le_dTot, hdTot_le_n,
      h1_le_mult, hmult_le_n⟩
  have hpart_b : ∀ {n : ℕ} (p : Fin n → ℝ), IsPosProbSpectrum p →
      (dTotal p = dEff p ↔ ∀ i j : Fin n, p i = p j) ∧
      (fiberMultiplier p = 1 ↔ ∀ i j : Fin n, p i = p j) ∧
      (dTotal p = (n : ℝ) ↔ ∀ i j : Fin n, p i = p j) ∧
      (dEff p < dTotal p ↔ ∃ i j : Fin n, p i ≠ p j) ∧
      (1 < fiberMultiplier p ↔ ∃ i j : Fin n, p i ≠ p j) := by
    intro n p hp
    have ha := hpart_a p hp
    have hdEff_pos : 0 < dEff p := lt_of_lt_of_le one_pos ha.2.2.2.2.1
    have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr (posProb_pos_n hp)
    have h1 : dTotal p = dEff p ↔ ∀ i j : Fin n, p i = p j := by
      unfold dTotal
      rw [ha.2.2.1, Real.exp_eq_exp]
      exact (shannon_ge_renyiTwo hp).2
    have h2 : fiberMultiplier p = 1 ↔ ∀ i j : Fin n, p i = p j := by
      unfold fiberMultiplier
      rw [div_eq_one_iff_eq hdEff_pos.ne']
      exact h1
    have h3 : dTotal p = (n : ℝ) ↔ ∀ i j : Fin n, p i = p j := by
      unfold dTotal
      rw [← Real.exp_log hn_pos, Real.exp_eq_exp]
      exact (shannon_le_log_card hp).2
    have h4 : dEff p < dTotal p ↔ ∃ i j : Fin n, p i ≠ p j := by
      rw [lt_iff_le_and_ne]
      constructor
      · rintro ⟨_, hne⟩
        by_contra hall
        push Not at hall
        exact hne (h1.mpr hall).symm
      · intro hex
        refine ⟨ha.2.2.2.2.2.1, fun heq => ?_⟩
        have hall := h1.mp heq.symm
        obtain ⟨i, j, hij⟩ := hex
        exact hij (hall i j)
    have h5 : 1 < fiberMultiplier p ↔ ∃ i j : Fin n, p i ≠ p j := by
      unfold fiberMultiplier
      rw [one_lt_div hdEff_pos]
      exact h4
    exact ⟨h1, h2, h3, h4, h5⟩
  have hpart_c1 : ∀ {n : ℕ} (p : Fin n → ℝ), IsPosProbSpectrum p →
      ∀ (S : Finset (Fin n)) (x : EuclideanSpace ℝ (Fin n)),
      (∀ i : Fin n, (x i) ^ 2 = p i) →
        ‖x‖ ^ 2 = 1 ∧
        ‖x‖ ^ 2 = ‖baseProj (coordSubspace S) x‖ ^ 2 + ‖fiberProj (coordSubspace S) x‖ ^ 2 ∧
        ‖baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ S, p i ∧
        ‖fiberProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, p i ∧
        ‖x - baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, p i := by
    intro n p hp S x hx
    have hproj := coordSubspace_baseProj_fiberProj S x
    have hpyth := pythagorean_base_fiber_energy (coordSubspace S) x
    have hnormx : ‖x‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, PiLp.inner_apply]
      simp only [RCLike.inner_apply, conj_trivial]
      have hsq : ∀ i : Fin n, x i * x i = p i := fun i => by rw [← sq, hx i]
      simp_rw [hsq]
      exact hp.2
    have hb_eq : ‖baseProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ S, p i := by
      rw [hproj.2.2.1]
      exact Finset.sum_congr rfl fun i _ => hx i
    have hf_eq : ‖fiberProj (coordSubspace S) x‖ ^ 2 = ∑ i ∈ Sᶜ, p i := by
      rw [hproj.2.2.2]
      exact Finset.sum_congr rfl fun i _ => hx i
    refine ⟨hnormx, hpyth, hb_eq, hf_eq, ?_⟩
    simpa [fiberProj_def] using hf_eq
  have hpart_c2 : ∀ (k m : ℕ) (ε : ℝ), 1 ≤ k → 1 ≤ m → 0 < ε → ε < 1 →
      let p := twoTierSpectrum k m ε
      IsPosProbSpectrum p ∧
      dEff p = ((1 - ε) ^ 2 / (k : ℝ) + ε ^ 2 / (m : ℝ))⁻¹ ∧
      shannonEntropy p = (1 - ε) * Real.log ((k : ℝ) / (1 - ε)) + ε * Real.log ((m : ℝ) / ε) ∧
      dTotal p = ((k : ℝ) / (1 - ε)) ^ (1 - ε) * ((m : ℝ) / ε) ^ ε ∧
      dEff p < (k : ℝ) / (1 - ε) ^ 2 ∧
      (1 < fiberMultiplier p ↔ ε * (k : ℝ) ≠ (1 - ε) * (m : ℝ)) ∧
      (ε / (m : ℝ) < (1 - ε) / (k : ℝ) → dEff p < dTotal p ∧ 1 < fiberMultiplier p) ∧
      (∀ x : EuclideanSpace ℝ (Fin (k + m)), (∀ i, (x i) ^ 2 = p i) →
        ‖baseProj (coordSubspace (coreModeSet k m)) x‖ ^ 2 = 1 - ε ∧
        ‖fiberProj (coordSubspace (coreModeSet k m)) x‖ ^ 2 = ε) := by
    intro k m ε hk hm hε0 hε1
    dsimp only
    set p := twoTierSpectrum k m ε
    have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
    have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr (by omega)
    have h1ε_pos : 0 < 1 - ε := by linarith
    have hp_pos : ∀ i : Fin (k + m), 0 < p i := by
      intro i
      unfold p twoTierSpectrum
      split_ifs
      · exact div_pos h1ε_pos hk_pos
      · exact div_pos hε0 hm_pos
    have hp_sum : ∑ i : Fin (k + m), p i = 1 := by
      unfold p twoTierSpectrum
      rw [twoTier_sum_split]
      field_simp [hk_pos.ne', hm_pos.ne']
      ring
    have hp : IsPosProbSpectrum p := ⟨hp_pos, hp_sum⟩
    have hsq_sum : ∑ i : Fin (k + m), p i ^ 2 = (1 - ε) ^ 2 / (k : ℝ) + ε ^ 2 / (m : ℝ) := by
      have hite : ∀ i : Fin (k + m), p i ^ 2
          = if i.val < k then ((1 - ε) / (k : ℝ)) ^ 2 else (ε / (m : ℝ)) ^ 2 := by
        intro i; unfold p twoTierSpectrum; split_ifs <;> rfl
      simp_rw [hite]
      rw [twoTier_sum_split]
      field_simp [hk_pos.ne', hm_pos.ne']
    have hdEff_eq : dEff p = ((1 - ε) ^ 2 / (k : ℝ) + ε ^ 2 / (m : ℝ))⁻¹ := by
      unfold dEff
      rw [hsq_sum]
    have hH1_eq : shannonEntropy p
        = (1 - ε) * Real.log ((k : ℝ) / (1 - ε)) + ε * Real.log ((m : ℝ) / ε) := by
      unfold shannonEntropy
      have hite : ∀ i : Fin (k + m), p i * Real.log (p i)
          = if i.val < k then ((1 - ε) / (k : ℝ)) * Real.log ((1 - ε) / (k : ℝ))
            else (ε / (m : ℝ)) * Real.log (ε / (m : ℝ)) := by
        intro i; unfold p twoTierSpectrum; split_ifs <;> rfl
      simp_rw [hite]
      rw [twoTier_sum_split, Real.log_div h1ε_pos.ne' hk_pos.ne',
        Real.log_div hε0.ne' hm_pos.ne', Real.log_div hk_pos.ne' h1ε_pos.ne',
        Real.log_div hm_pos.ne' hε0.ne']
      field_simp [hk_pos.ne', hm_pos.ne']
      ring
    have hdTot_eq : dTotal p = ((k : ℝ) / (1 - ε)) ^ (1 - ε) * ((m : ℝ) / ε) ^ ε := by
      unfold dTotal
      rw [hH1_eq, Real.exp_add, Real.rpow_def_of_pos (div_pos hk_pos h1ε_pos),
        Real.rpow_def_of_pos (div_pos hm_pos hε0)]
      ring_nf
    have hdEff_lt : dEff p < (k : ℝ) / (1 - ε) ^ 2 := by
      rw [hdEff_eq]
      have hcore_pos : 0 < (1 - ε) ^ 2 / (k : ℝ) := div_pos (sq_pos_of_pos h1ε_pos) hk_pos
      have htail_pos : 0 < ε ^ 2 / (m : ℝ) := div_pos (sq_pos_of_pos hε0) hm_pos
      have hlt : (1 - ε) ^ 2 / (k : ℝ) < (1 - ε) ^ 2 / (k : ℝ) + ε ^ 2 / (m : ℝ) := by linarith
      have hinv := inv_strictAnti₀ hcore_pos hlt
      simpa [inv_div] using hinv
    have hmult_iff : 1 < fiberMultiplier p ↔ ε * (k : ℝ) ≠ (1 - ε) * (m : ℝ) := by
      rw [(hpart_b p hp).2.2.2.2]
      constructor
      · rintro ⟨i, j, hij⟩ heq
        have htier : (1 - ε) / (k : ℝ) = ε / (m : ℝ) := by
          field_simp [hk_pos.ne', hm_pos.ne']
          linarith
        apply hij
        unfold p twoTierSpectrum
        split_ifs <;> first | rfl | exact htier | exact htier.symm
      · intro hne
        refine ⟨⟨0, by omega⟩, ⟨k, by omega⟩, ?_⟩
        unfold p twoTierSpectrum
        simp only [show (0 : ℕ) < k by omega, ↓reduceIte, lt_self_iff_false]
        intro hdiv
        apply hne
        have hcross : (1 - ε) * (m : ℝ) = ε * (k : ℝ) := by
          have := (div_eq_div_iff hk_pos.ne' hm_pos.ne').mp hdiv
          linarith
        linarith
    have hcore_gt_tail : ε / (m : ℝ) < (1 - ε) / (k : ℝ) → dEff p < dTotal p ∧ 1 < fiberMultiplier p := by
      intro hlt
      have hcross : ε * (k : ℝ) < (1 - ε) * (m : ℝ) := by
        have := (div_lt_div_iff₀ hm_pos hk_pos).mp hlt
        linarith
      have h1 : 1 < fiberMultiplier p := hmult_iff.mpr (ne_of_lt hcross)
      have h2 : dEff p < dTotal p := (hpart_b p hp).2.2.2.1.mpr ((hpart_b p hp).2.2.2.2.mp h1)
      exact ⟨h2, h1⟩
    have htrunc : ∀ x : EuclideanSpace ℝ (Fin (k + m)), (∀ i, (x i) ^ 2 = p i) →
        ‖baseProj (coordSubspace (coreModeSet k m)) x‖ ^ 2 = 1 - ε ∧
        ‖fiberProj (coordSubspace (coreModeSet k m)) x‖ ^ 2 = ε := by
      intro x hx
      have hc1 := hpart_c1 p hp (coreModeSet k m) x hx
      have hS_sum : ∑ i ∈ coreModeSet k m, p i = 1 - ε := by
        have hcongr : ∑ i ∈ coreModeSet k m, p i = ∑ _i ∈ coreModeSet k m, ((1 - ε) / (k : ℝ)) := by
          refine Finset.sum_congr rfl fun i hi => ?_
          unfold p twoTierSpectrum
          simp [(Finset.mem_filter.mp hi).2]
        rw [hcongr, Finset.sum_const, card_coreModeSet, nsmul_eq_mul, mul_div_cancel₀ _ hk_pos.ne']
      have hSc_sum : ∑ i ∈ (coreModeSet k m)ᶜ, p i = ε := by
        have hcongr : ∑ i ∈ (coreModeSet k m)ᶜ, p i = ∑ _i ∈ (coreModeSet k m)ᶜ, (ε / (m : ℝ)) := by
          refine Finset.sum_congr rfl fun i hi => ?_
          unfold p twoTierSpectrum
          have hnot : ¬ i.val < k := by simpa [coreModeSet] using hi
          simp [hnot]
        rw [hcongr, Finset.sum_const, card_coreModeSet_compl, nsmul_eq_mul, mul_div_cancel₀ _ hm_pos.ne']
      exact ⟨hc1.2.2.1.trans hS_sum, hc1.2.2.2.1.trans hSc_sum⟩
    exact ⟨hp, hdEff_eq, hH1_eq, hdTot_eq, hdEff_lt, hmult_iff, hcore_gt_tail, htrunc⟩
  refine ⟨hpart_a, hpart_b, hpart_c1, hpart_c2, ?_⟩
  -- Unbounded dTotal and fiberMultiplier divergence as m → ∞
  intro k ε B hk hε0 hε1
  have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
  have h1ε_pos : 0 < 1 - ε := by linarith
  set C_cap : ℝ := (k : ℝ) / (1 - ε) ^ 2
  have hC_pos : 0 < C_cap := div_pos hk_pos (sq_pos_of_pos h1ε_pos)
  set T_target : ℝ := max 1 (max B (B * C_cap)) + 1
  have hT_pos : 0 < T_target := by positivity
  set thresh : ℝ := ε * Real.exp ((Real.log T_target - (1 - ε) * Real.log ((k : ℝ) / (1 - ε))) / ε)
  refine ⟨max 1 (Nat.ceil thresh + 1), le_max_left _ _, fun m hm => ?_⟩
  have hm1 : 1 ≤ m := le_trans (le_max_left _ _) hm
  have hm_gt : thresh < (m : ℝ) := by
    have h1 : (Nat.ceil thresh + 1 : ℕ) ≤ m := le_trans (le_max_right _ _) hm
    have h2 : thresh ≤ (Nat.ceil thresh : ℝ) := Nat.le_ceil thresh
    have h3 : (Nat.ceil thresh : ℝ) + 1 ≤ (m : ℝ) := by exact_mod_cast h1
    linarith
  have hc2 := hpart_c2 k m ε hk hm1 hε0 hε1
  have hdEff_lt : dEff (twoTierSpectrum k m ε) < C_cap := hc2.2.2.2.2.1
  have hdEff_pos : 0 < dEff (twoTierSpectrum k m ε) :=
    lt_of_lt_of_le one_pos (hpart_a _ hc2.1).2.2.2.2.1
  have hm_div_gt : Real.exp ((Real.log T_target - (1 - ε) * Real.log ((k : ℝ) / (1 - ε))) / ε)
      < (m : ℝ) / ε := by
    rw [lt_div_iff₀ hε0]
    dsimp only [thresh] at hm_gt
    linarith
  have hlog_gt : (Real.log T_target - (1 - ε) * Real.log ((k : ℝ) / (1 - ε))) / ε
      < Real.log ((m : ℝ) / ε) := by
    have h := Real.log_lt_log (Real.exp_pos _) hm_div_gt
    rwa [Real.log_exp] at h
  have hH1_gt : Real.log T_target < shannonEntropy (twoTierSpectrum k m ε) := by
    rw [hc2.2.2.1]
    have hmul := (div_lt_iff₀ hε0).mp hlog_gt
    linarith
  have hdTot_gt_T : T_target < dTotal (twoTierSpectrum k m ε) := by
    unfold dTotal
    have h := Real.exp_lt_exp.mpr hH1_gt
    rwa [Real.exp_log hT_pos] at h
  have hB_le_T : B < T_target := by
    have : B ≤ max 1 (max B (B * C_cap)) := le_trans (le_max_left _ _) (le_max_right _ _)
    linarith
  have hBC_lt_T : B * C_cap < T_target := by
    have : B * C_cap ≤ max 1 (max B (B * C_cap)) := le_trans (le_max_right _ _) (le_max_right _ _)
    linarith
  have hB_lt_dTot : B < dTotal (twoTierSpectrum k m ε) := lt_trans hB_le_T hdTot_gt_T
  have hB_lt_mult : B < fiberMultiplier (twoTierSpectrum k m ε) := by
    unfold fiberMultiplier
    rw [lt_div_iff₀ hdEff_pos]
    by_cases hBnn : 0 ≤ B
    · calc B * dEff (twoTierSpectrum k m ε)
          ≤ B * C_cap := mul_le_mul_of_nonneg_left (le_of_lt hdEff_lt) hBnn
        _ < T_target := hBC_lt_T
        _ < dTotal (twoTierSpectrum k m ε) := hdTot_gt_T
    · have hBneg : B * dEff (twoTierSpectrum k m ε) < 0 :=
        mul_neg_of_neg_of_pos (lt_of_not_ge hBnn) hdEff_pos
      have hdTot_pos : 0 < dTotal (twoTierSpectrum k m ε) := Real.exp_pos _
      linarith
  exact ⟨hdEff_lt, hB_lt_dTot, hB_lt_mult⟩

end SpectralFiberRoutingOverhead

/-! ============================================================================
    SECTION 2 — CONTINUOUS-CURVE TOKEN LIFTING, GEODESIC ARCS & PIVOT JUMP
    ============================================================================ -/

section ContinuousCurveLifting

/-- Causal raw EMA base trajectory `b̃_{t+1} = lam • b̃_t + (1 - lam) • u_{t+1}` on `Fin D → ℝ`. -/
def emaRaw {D : ℕ} (lam : ℝ) (b₀ : Fin D → ℝ) (u : ℕ → Fin D → ℝ) : ℕ → Fin D → ℝ
  | 0 => b₀
  | t + 1 => lam • emaRaw lam b₀ u t + (1 - lam) • u (t + 1)

/-- Spherical normalization `sphereNormalize v = (1 / euclidNorm v) • v` on `Fin D → ℝ`. -/
noncomputable def sphereNormalize {D : ℕ} (v : Fin D → ℝ) : Fin D → ℝ :=
  (1 / euclidNorm v) • v

/-- Normalized causal EMA base curve `b_t = sphereNormalize (emaRaw lam b₀ u t)`. -/
noncomputable def emaBaseCurve {D : ℕ} (lam : ℝ) (b₀ : Fin D → ℝ) (u : ℕ → Fin D → ℝ) (t : ℕ) :
    Fin D → ℝ :=
  sphereNormalize (emaRaw lam b₀ u t)

/-- Orthogonal deflection of `w` perpendicular to unit reference direction `u`: `w - (u ⬝ᵥ w) • u`. -/
def orthDeflection {D : ℕ} (u w : Fin D → ℝ) : Fin D → ℝ :=
  w - (dotProduct u w) • u

/-- Horizontal-base-guided vertical fiber lift on `BundleState D_b D_f`:
the base evolves solely along `emaBaseCurve` while the vertical fiber applies `Q (sector b_{t+1})`. -/
noncomputable def liftedBundleTraj {Sector : Type*} {D_b D_f : ℕ}
    (lam : ℝ) (sector : (Fin D_b → ℝ) → Sector)
    (Q : Sector → Matrix (Fin D_f) (Fin D_f) ℝ)
    (u : ℕ → Fin D_b → ℝ) (x₀ : BundleState D_b D_f) : ℕ → BundleState D_b D_f
  | 0 => (sphereNormalize x₀.1, x₀.2)
  | t + 1 =>
    let b_next := emaBaseCurve lam x₀.1 u (t + 1)
    let prev := liftedBundleTraj lam sector Q u x₀ t
    (b_next, Q (sector b_next) *ᵥ prev.2)

private lemma sphereNormalize_unit {D : ℕ} {v : Fin D → ℝ} (hv : 0 < euclidNorm v) :
    dotProduct (sphereNormalize v) (sphereNormalize v) = 1 ∧
    euclidNorm (sphereNormalize v) = 1 := by
  have hdot : dotProduct (sphereNormalize v) (sphereNormalize v) = 1 := by
    unfold sphereNormalize
    rw [dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, ← euclidNorm_sq]
    field_simp [hv.ne']
  exact ⟨hdot, by unfold euclidNorm; rw [hdot, Real.sqrt_one]⟩

private lemma emaRaw_const_eq {D : ℕ} (lam : ℝ) (b₀ u : Fin D → ℝ) (t : ℕ) :
    emaRaw lam b₀ (fun _ => u) t = (lam ^ t) • b₀ + (1 - lam ^ t) • u := by
  induction t with
  | zero => simp [emaRaw]
  | succ t ih =>
    simp only [emaRaw, ih]
    ext i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, pow_succ]
    ring

private lemma convex_unit_normSq_lower {c r : ℝ} (hc_le : c ≤ 1) :
    (1 + c) / 2 ≤ 1 - 2 * r * (1 - r) * (1 - c) := by
  have hdiff : (1 - 2 * r * (1 - r) * (1 - c)) - (1 + c) / 2
      = (2 * r - 1) ^ 2 * (1 - c) / 2 := by ring
  have hnn : 0 ≤ (2 * r - 1) ^ 2 * (1 - c) / 2 :=
    div_nonneg (mul_nonneg (sq_nonneg _) (by linarith)) (by norm_num)
  linarith

private lemma ema_alignment_strictAnti {c r₁ r₂ : ℝ}
    (hc_gt : -1 < c) (hc_lt : c < 1) (hr₁_nn : 0 ≤ r₁) (hr₁₂ : r₁ < r₂) :
    (1 - r₂ * (1 - c)) / Real.sqrt (1 - 2 * r₂ * (1 - r₂) * (1 - c))
      < (1 - r₁ * (1 - c)) / Real.sqrt (1 - 2 * r₁ * (1 - r₁) * (1 - c)) := by
  let D : ℝ → ℝ := fun r => 1 - 2 * r * (1 - r) * (1 - c)
  let g : ℝ → ℝ := fun r => 1 - r * (1 - c)
  let f : ℝ → ℝ := fun r => g r / Real.sqrt (D r)
  have hD_pos : ∀ r : ℝ, 0 < D r := fun r => by
    have hlow := convex_unit_normSq_lower (r := r) (le_of_lt hc_lt)
    dsimp only [D]
    linarith
  have hderiv : ∀ r : ℝ, HasDerivAt f
      (-(r * (1 - c ^ 2)) / (Real.sqrt (D r) * D r)) r := by
    intro r
    have hD_deriv : HasDerivAt D (-2 * (1 - 2 * r) * (1 - c)) r := by
      have h1 : HasDerivAt (fun x : ℝ => 1 - 2 * x * (1 - x) * (1 - c))
          (0 - ((0 * r + 2 * 1) * (1 - r) + 2 * r * (0 - 1)) * (1 - c)) r :=
        (hasDerivAt_const r (1 : ℝ)).fun_sub
          ((((hasDerivAt_const r (2 : ℝ)).fun_mul (hasDerivAt_id r)).fun_mul
            ((hasDerivAt_const r (1 : ℝ)).fun_sub (hasDerivAt_id r))).mul_const (1 - c))
      convert h1 using 1
      ring
    have hsqrt_deriv : HasDerivAt (fun x : ℝ => Real.sqrt (D x))
        ((-2 * (1 - 2 * r) * (1 - c)) / (2 * Real.sqrt (D r))) r :=
      hD_deriv.sqrt (hD_pos r).ne'
    have hg_deriv : HasDerivAt g (-(1 - c)) r := by
      have h1 := (hasDerivAt_const r (1 : ℝ)).sub ((hasDerivAt_id r).mul_const (1 - c))
      convert h1 using 1
      ring
    have hquot := hg_deriv.div hsqrt_deriv (Real.sqrt_pos.mpr (hD_pos r)).ne'
    convert hquot using 1
    have hsq : Real.sqrt (D r) ^ 2 = D r := Real.sq_sqrt (le_of_lt (hD_pos r))
    have hrt_ne : Real.sqrt (D r) ≠ 0 := (Real.sqrt_pos.mpr (hD_pos r)).ne'
    have hD_ne : D r ≠ 0 := (hD_pos r).ne'
    field_simp [hrt_ne, hD_ne]
    rw [hsq]
    dsimp only [D, g]
    ring
  have hanti : StrictAntiOn f (Set.Icc r₁ r₂) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc r₁ r₂)
    · exact fun r _ => (hderiv r).continuousAt.continuousWithinAt
    · intro r hr
      rw [interior_Icc] at hr
      rw [(hderiv r).deriv]
      have hr_pos : 0 < r := lt_of_le_of_lt hr₁_nn hr.1
      have h1c2 : 0 < 1 - c ^ 2 := by nlinarith
      have hnum : -(r * (1 - c ^ 2)) < 0 := by nlinarith
      have hden : 0 < Real.sqrt (D r) * D r := mul_pos (Real.sqrt_pos.mpr (hD_pos r)) (hD_pos r)
      exact div_neg_of_neg_of_pos hnum hden
  exact hanti ⟨le_rfl, le_of_lt hr₁₂⟩ ⟨le_of_lt hr₁₂, le_rfl⟩ hr₁₂

private lemma const_prefix_causalGramSum_eq {D : ℕ} (ε₀ : ℝ) (u : Fin D → ℝ) (T : ℕ) :
    causalGramSum ε₀ (fun _ => u) T = ε₀ • (1 : Matrix (Fin D) (Fin D) ℝ) + (T : ℝ) • Matrix.vecMulVec u u := by
  unfold causalGramSum
  simp only [Finset.sum_const, Finset.card_range, Nat.cast_smul_eq_nsmul]

private lemma rankOne_ridge_inv {D : ℕ} {ε₀ : ℝ} {T : ℕ} {u : Fin D → ℝ}
    (hε : 0 < ε₀) (hu : dotProduct u u = 1) :
    let S : Matrix (Fin D) (Fin D) ℝ := causalGramSum ε₀ (fun _ => u) T
    let P : Matrix (Fin D) (Fin D) ℝ := (1 / ε₀) • 1 - ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) • Matrix.vecMulVec u u
    S.PosDef ∧ S⁻¹ = P := by
  dsimp only
  set S : Matrix (Fin D) (Fin D) ℝ := causalGramSum ε₀ (fun _ => u) T
  set P : Matrix (Fin D) (Fin D) ℝ := (1 / ε₀) • 1 - ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) • Matrix.vecMulVec u u
  have hS_eq : S = ε₀ • (1 : Matrix (Fin D) (Fin D) ℝ) + (T : ℝ) • Matrix.vecMulVec u u :=
    const_prefix_causalGramSum_eq ε₀ u T
  have hεT : 0 < ε₀ + (T : ℝ) := by positivity
  have hS_pd : S.PosDef := (causal_burg_logDet_telescoping_info_gain hε (fun _ => u) T).1
  have hSP : S * P = 1 := by
    rw [hS_eq]
    dsimp only [P]
    simp only [Matrix.add_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.one_mul, Matrix.mul_one, vecMulVec_mul_vecMulVec_apply, hu, one_smul]
    ext i j
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    field_simp [hε.ne', hεT.ne']
    ring
  have hinv : S⁻¹ = P := by
    have hdet_ne : IsUnit S.det := isUnit_iff_ne_zero.mpr (ne_of_gt hS_pd.det_pos)
    have hleft : S⁻¹ * S = 1 := Matrix.nonsing_inv_mul S hdet_ne
    calc S⁻¹ = S⁻¹ * 1 := (Matrix.mul_one _).symm
      _ = S⁻¹ * (S * P) := by rw [hSP]
      _ = (S⁻¹ * S) * P := (Matrix.mul_assoc _ _ _).symm
      _ = P := by rw [hleft, Matrix.one_mul]
  exact ⟨hS_pd, hinv⟩

/-- **THEOREM 2 (CONTINUOUS-CURVE TOKEN LIFTING, ZERO-CURVATURE GEODESIC ARCS, CURVATURE-PIVOT
SHARP SEPARATION & HORIZONTAL-GUIDED VERTICAL FIBER LIFT).**
1. **(a) Constant-concept arc stability, strict monotone convergence & zero turning curvature:**
   for `0 < lam < 1` and unit `b₀, u` with `-1 < b₀ ⬝ᵥ u`:
   - `emaRaw t = lam^t • b₀ + (1 - lam^t) • u` stays strictly away from `0` (`(1 + c) / 2 ≤ ‖emaRaw t‖²`),
     so `b_t = emaBaseCurve lam b₀ (fun _ => u) t` stays unit-norm on the 2D geodesic cone `span(b₀, u)`,
     orthogonal to every `w ⊥ b₀, u`;
   - raw alignment converges exponentially (`1 - emaRaw t ⬝ᵥ u = lam^t * (1 - c)`), normalized alignment
     strictly increases at every step when `b₀ ≠ u`, and `b_t ⬝ᵥ u → 1`, `euclidNorm (b_t - u) → 0`;
   - all orthogonal deflections `orthDeflection u (b_t)` and step deflections
     `orthDeflection u (b_{t+1} - b_t)` are collinear with `orthDeflection u b₀` (and identically `0`
     when `b₀ = u`);
2. **(b) Sharp curvature-pivot jump & `CausalBurgSM` Sherman–Morrison innovation jump:**
   from an aligned unit state `u₁` to a pivot unit concept `u₂` (`c := u₁ ⬝ᵥ u₂`, `-1 < c < 1`),
   proves exact positive raw chord norm `(1 - lam) √(2(1 - c))`, exact positive raw & normalized
   orthogonal deflection perpendicular to `u₁` (`(1 - lam) √(1 - c²) / ‖b_raw‖ > 0` vs `0` for `u₂ = u₁`),
   exact positive spherical chord squared distance, AND exact `CausalBurgSM` rank-1 log-det innovation
   jump `log (1 + u₁ᵀ S_T⁻¹ u₁) < log (1 + u₂ᵀ S_T⁻¹ u₂)` over any `T ≥ 1` aligned `u₁`-prefix;
3. **(c) Horizontal-base-guided vertical fiber lift (`BundleState D_b D_f`):**
   proves zero vertical-to-horizontal bleed, exact vertical fiber norm and distance preservation for
   all `t`, exact 2-step non-Abelian commutator separation, and constructive `SO(D_f)` realization
   (`√2 > 0`) for every `D_b ≥ 2, D_f ≥ 3`. -/
theorem continuous_curve_ema_geodesic_pivot_and_bundle_lift :
    -- (a) Constant-concept arc stability, strict convergence & zero turning curvature
    (∀ {D : ℕ} (lam : ℝ) (b₀ u : Fin D → ℝ),
      0 < lam → lam < 1 → dotProduct b₀ b₀ = 1 → dotProduct u u = 1 → -1 < dotProduct b₀ u →
      let c := dotProduct b₀ u
      let b_raw := emaRaw lam b₀ (fun _ => u)
      let b := emaBaseCurve lam b₀ (fun _ => u)
      (∀ t : ℕ,
        b_raw t = (lam ^ t) • b₀ + (1 - lam ^ t) • u ∧
        (1 + c) / 2 ≤ dotProduct (b_raw t) (b_raw t) ∧
        0 < euclidNorm (b_raw t) ∧
        dotProduct (b t) (b t) = 1 ∧
        euclidNorm (b t) = 1 ∧
        1 - dotProduct (b_raw t) u = lam ^ t * (1 - c) ∧
        b t = (lam ^ t / euclidNorm (b_raw t)) • b₀ + ((1 - lam ^ t) / euclidNorm (b_raw t)) • u ∧
        0 < lam ^ t / euclidNorm (b_raw t) ∧
        0 ≤ (1 - lam ^ t) / euclidNorm (b_raw t) ∧
        (∀ w : Fin D → ℝ, dotProduct w b₀ = 0 → dotProduct w u = 0 →
          dotProduct w (b t) = 0 ∧ dotProduct w (b (t + 1) - b t) = 0) ∧
        orthDeflection u (b t) = (lam ^ t / euclidNorm (b_raw t)) • orthDeflection u b₀ ∧
        orthDeflection u (b (t + 1) - b t)
          = (lam ^ (t + 1) / euclidNorm (b_raw (t + 1)) - lam ^ t / euclidNorm (b_raw t))
              • orthDeflection u b₀) ∧
      (b₀ = u → ∀ t : ℕ, b t = u ∧ b (t + 1) - b t = 0 ∧ orthDeflection u (b t) = 0) ∧
      (b₀ ≠ u → ∀ t : ℕ, dotProduct (b t) u < dotProduct (b (t + 1)) u) ∧
      Filter.Tendsto (fun t : ℕ => dotProduct (b t) u) Filter.atTop (nhds 1) ∧
      Filter.Tendsto (fun t : ℕ => euclidNorm (b t - u)) Filter.atTop (nhds 0)) ∧
    -- (b) Sharp curvature-pivot jump & CausalBurgSM Sherman-Morrison innovation jump
    (∀ {D : ℕ} (lam : ℝ) (u₁ u₂ : Fin D → ℝ),
      0 < lam → lam < 1 → dotProduct u₁ u₁ = 1 → dotProduct u₂ u₂ = 1 →
      -1 < dotProduct u₁ u₂ → dotProduct u₁ u₂ < 1 →
      let c := dotProduct u₁ u₂
      let b_raw := lam • u₁ + (1 - lam) • u₂
      let b_next := sphereNormalize b_raw
      0 < euclidNorm b_raw ∧
      euclidNorm (b_raw - u₁) = (1 - lam) * Real.sqrt (2 * (1 - c)) ∧
      0 < euclidNorm (b_raw - u₁) ∧
      orthDeflection u₁ b_raw = (1 - lam) • orthDeflection u₁ u₂ ∧
      euclidNorm (orthDeflection u₁ b_raw) = (1 - lam) * Real.sqrt (1 - c ^ 2) ∧
      0 < euclidNorm (orthDeflection u₁ b_raw) ∧
      orthDeflection u₁ b_next = ((1 - lam) / euclidNorm b_raw) • orthDeflection u₁ u₂ ∧
      euclidNorm (orthDeflection u₁ b_next) = (1 - lam) * Real.sqrt (1 - c ^ 2) / euclidNorm b_raw ∧
      0 < euclidNorm (orthDeflection u₁ b_next) ∧
      dotProduct (b_next - u₁) (b_next - u₁) = 2 * (1 - (lam + (1 - lam) * c) / euclidNorm b_raw) ∧
      0 < dotProduct (b_next - u₁) (b_next - u₁) ∧
      (∀ (ε₀ : ℝ) (T : ℕ), 0 < ε₀ → 1 ≤ T →
        let S_T := causalGramSum ε₀ (fun _ => u₁) T
        S_T.PosDef ∧
        dotProduct u₁ (S_T⁻¹ *ᵥ u₁) = 1 / (ε₀ + (T : ℝ)) ∧
        dotProduct u₂ (S_T⁻¹ *ᵥ u₂)
          = 1 / (ε₀ + (T : ℝ)) + ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) * (1 - c ^ 2) ∧
        Real.log (1 + dotProduct u₁ (S_T⁻¹ *ᵥ u₁))
          = Real.log (Matrix.det (S_T + Matrix.vecMulVec u₁ u₁)) - Real.log (Matrix.det S_T) ∧
        Real.log (1 + dotProduct u₂ (S_T⁻¹ *ᵥ u₂))
          = Real.log (Matrix.det (S_T + Matrix.vecMulVec u₂ u₂)) - Real.log (Matrix.det S_T) ∧
        Real.log (1 + dotProduct u₁ (S_T⁻¹ *ᵥ u₁)) < Real.log (1 + dotProduct u₂ (S_T⁻¹ *ᵥ u₂)))) ∧
    -- (c1) Horizontal-base-guided vertical fiber lift: zero horizontal bleed, isometry & commutator
    (∀ {Sector : Type} {D_b D_f : ℕ}
      (lam : ℝ) (sector : (Fin D_b → ℝ) → Sector)
      (Q Q₂ : Sector → Matrix (Fin D_f) (Fin D_f) ℝ),
      (∀ s, IsOrthogonal (Q s)) →
      ∀ (u : ℕ → Fin D_b → ℝ) (b₀ : Fin D_b → ℝ) (f₀ f₀' : Fin D_f → ℝ),
      (∀ t : ℕ,
        (liftedBundleTraj lam sector Q u (b₀, f₀) t).1 = emaBaseCurve lam b₀ u t ∧
        (liftedBundleTraj lam sector Q u (b₀, f₀) t).1
          = (liftedBundleTraj lam sector Q₂ u (b₀, f₀') t).1 ∧
        euclidNorm (liftedBundleTraj lam sector Q u (b₀, f₀) t).2 = euclidNorm f₀ ∧
        euclidNorm ((liftedBundleTraj lam sector Q u (b₀, f₀) t).2
            - (liftedBundleTraj lam sector Q u (b₀, f₀') t).2)
          = euclidNorm (f₀ - f₀')) ∧
      (∀ (u_ab u_ba : ℕ → Fin D_b → ℝ) (s₁ s₂ : Sector),
        sector (emaBaseCurve lam b₀ u_ab 1) = s₁ →
        sector (emaBaseCurve lam b₀ u_ab 2) = s₂ →
        sector (emaBaseCurve lam b₀ u_ba 1) = s₂ →
        sector (emaBaseCurve lam b₀ u_ba 2) = s₁ →
        (liftedBundleTraj lam sector Q u_ab (b₀, f₀) 2).2 = (Q s₂ * Q s₁) *ᵥ f₀ ∧
        (liftedBundleTraj lam sector Q u_ba (b₀, f₀) 2).2 = (Q s₁ * Q s₂) *ᵥ f₀ ∧
        euclidNorm ((liftedBundleTraj lam sector Q u_ab (b₀, f₀) 2).2
            - (liftedBundleTraj lam sector Q u_ba (b₀, f₀) 2).2)
          = euclidNorm ((Q s₂ * Q s₁ - Q s₁ * Q s₂) *ᵥ f₀) ∧
        (0 < euclidNorm ((liftedBundleTraj lam sector Q u_ab (b₀, f₀) 2).2
            - (liftedBundleTraj lam sector Q u_ba (b₀, f₀) 2).2)
          ↔ (Q s₂ * Q s₁) *ᵥ f₀ ≠ (Q s₁ * Q s₂) *ᵥ f₀))) ∧
    -- (c2) Constructive SO(D_f) non-Abelian vertical lift realization for all D_b ≥ 2, D_f ≥ 3
    (∀ (D_b D_f : ℕ) (hDb : 2 ≤ D_b) (hDf : 3 ≤ D_f),
      let i0b : Fin D_b := ⟨0, by omega⟩
      let i1b : Fin D_b := ⟨1, by omega⟩
      let e0b : Fin D_b → ℝ := Pi.single i0b 1
      let e1b : Fin D_b → ℝ := Pi.single i1b 1
      let f₀ : Fin D_f → ℝ := Pi.single (⟨0, by omega⟩ : Fin D_f) 1
      let sector : (Fin D_b → ℝ) → Bool := fun b => decide (b i0b < b i1b)
      let Q : Bool → Matrix (Fin D_f) (Fin D_f) ℝ := fun s =>
        if s then gaugeRot12 D_f else gaugeRot01 D_f
      let u_ab : ℕ → Fin D_b → ℝ := fun t => if t = 1 then e0b else e1b
      let u_ba : ℕ → Fin D_b → ℝ := fun t => if t = 1 then e1b else e0b
      (∀ s, IsOrthogonal (Q s) ∧ (Q s).det = 1) ∧
      euclidNorm ((liftedBundleTraj (1 / 4) sector Q u_ab ((1 / Real.sqrt 2) • (e0b + e1b), f₀) 2).2
          - (liftedBundleTraj (1 / 4) sector Q u_ba ((1 / Real.sqrt 2) • (e0b + e1b), f₀) 2).2)
        = Real.sqrt 2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (a) Constant-concept arc
    intro D lam b₀ u hlam0 hlam1 hb₀ hu hc_gt
    dsimp only
    set c := dotProduct b₀ u
    set b_raw := emaRaw lam b₀ (fun _ => u)
    set b := emaBaseCurve lam b₀ (fun _ => u)
    have hc_le : c ≤ 1 := by
      have hcs := dotProduct_cauchy_schwarz_sq b₀ u
      rw [hb₀, hu, mul_one] at hcs
      nlinarith
    have hnormSq_eq : ∀ t : ℕ,
        dotProduct (b_raw t) (b_raw t) = 1 - 2 * lam ^ t * (1 - lam ^ t) * (1 - c) := by
      intro t
      have hraw : b_raw t = (lam ^ t) • b₀ + (1 - lam ^ t) • u := emaRaw_const_eq lam b₀ u t
      rw [hraw, dotProduct_add, add_dotProduct, add_dotProduct, dotProduct_smul, smul_dotProduct,
        dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
        dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, hb₀, hu, dotProduct_comm u b₀]
      dsimp only [c]
      ring
    have hnorm_pos : ∀ t : ℕ, 0 < euclidNorm (b_raw t) := by
      intro t
      unfold euclidNorm
      rw [Real.sqrt_pos, hnormSq_eq t]
      have hlow := convex_unit_normSq_lower (r := lam ^ t) hc_le
      linarith
    have hdot_raw_u : ∀ t : ℕ, dotProduct (b_raw t) u = 1 - lam ^ t * (1 - c) := by
      intro t
      have hraw : b_raw t = (lam ^ t) • b₀ + (1 - lam ^ t) • u := emaRaw_const_eq lam b₀ u t
      rw [hraw, add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, hu]
      dsimp only [c]
      ring
    have hstep_all : ∀ t : ℕ,
        b_raw t = (lam ^ t) • b₀ + (1 - lam ^ t) • u ∧
        (1 + c) / 2 ≤ dotProduct (b_raw t) (b_raw t) ∧
        0 < euclidNorm (b_raw t) ∧
        dotProduct (b t) (b t) = 1 ∧
        euclidNorm (b t) = 1 ∧
        1 - dotProduct (b_raw t) u = lam ^ t * (1 - c) ∧
        b t = (lam ^ t / euclidNorm (b_raw t)) • b₀ + ((1 - lam ^ t) / euclidNorm (b_raw t)) • u ∧
        0 < lam ^ t / euclidNorm (b_raw t) ∧
        0 ≤ (1 - lam ^ t) / euclidNorm (b_raw t) ∧
        (∀ w : Fin D → ℝ, dotProduct w b₀ = 0 → dotProduct w u = 0 →
          dotProduct w (b t) = 0 ∧ dotProduct w (b (t + 1) - b t) = 0) ∧
        orthDeflection u (b t) = (lam ^ t / euclidNorm (b_raw t)) • orthDeflection u b₀ ∧
        orthDeflection u (b (t + 1) - b t)
          = (lam ^ (t + 1) / euclidNorm (b_raw (t + 1)) - lam ^ t / euclidNorm (b_raw t))
              • orthDeflection u b₀ := by
      intro t
      have hraw := emaRaw_const_eq lam b₀ u t
      have hlow : (1 + c) / 2 ≤ dotProduct (b_raw t) (b_raw t) := by
        rw [hnormSq_eq t]; exact convex_unit_normSq_lower hc_le
      have hunit := sphereNormalize_unit (hnorm_pos t)
      have hdef_exp : 1 - dotProduct (b_raw t) u = lam ^ t * (1 - c) := by
        rw [hdot_raw_u t]; ring
      have hcone : ∀ s : ℕ,
          b s = (lam ^ s / euclidNorm (b_raw s)) • b₀ + ((1 - lam ^ s) / euclidNorm (b_raw s)) • u := by
        intro s
        change (1 / euclidNorm (b_raw s)) • b_raw s = _
        rw [show (1 / euclidNorm (b_raw s)) • b_raw s
            = (1 / euclidNorm (b_raw s)) • ((lam ^ s) • b₀ + (1 - lam ^ s) • u) from
              congrArg ((1 / euclidNorm (b_raw s)) • ·) (emaRaw_const_eq lam b₀ u s)]
        rw [smul_add, smul_smul, smul_smul]
        simp only [one_div_mul_eq_div]
      have hpow_pos : 0 < lam ^ t := pow_pos hlam0 t
      have hpow_le : lam ^ t ≤ 1 := pow_le_one₀ (le_of_lt hlam0) (le_of_lt hlam1)
      have hα_pos : 0 < lam ^ t / euclidNorm (b_raw t) := div_pos hpow_pos (hnorm_pos t)
      have hβ_nn : 0 ≤ (1 - lam ^ t) / euclidNorm (b_raw t) :=
        div_nonneg (by linarith) (le_of_lt (hnorm_pos t))
      have horth_w : ∀ w : Fin D → ℝ, dotProduct w b₀ = 0 → dotProduct w u = 0 →
          dotProduct w (b t) = 0 ∧ dotProduct w (b (t + 1) - b t) = 0 := by
        intro w hwb hwu
        have hws : ∀ s : ℕ, dotProduct w (b s) = 0 := fun s => by
          rw [hcone s, dotProduct_add, dotProduct_smul, dotProduct_smul, hwb, hwu]; simp
        exact ⟨hws t, by rw [dotProduct_sub, hws (t + 1), hws t, sub_self]⟩
      have hdefl : ∀ s : ℕ,
          orthDeflection u (b s) = (lam ^ s / euclidNorm (b_raw s)) • orthDeflection u b₀ := by
        intro s
        unfold orthDeflection
        rw [hcone s, dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hu]
        ext i
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        ring
      have hdefl_step : orthDeflection u (b (t + 1) - b t)
          = (lam ^ (t + 1) / euclidNorm (b_raw (t + 1)) - lam ^ t / euclidNorm (b_raw t))
              • orthDeflection u b₀ := by
        have hlin : orthDeflection u (b (t + 1) - b t)
            = orthDeflection u (b (t + 1)) - orthDeflection u (b t) := by
          unfold orthDeflection
          rw [dotProduct_sub, sub_smul]
          ext i; simp; ring
        rw [hlin, hdefl (t + 1), hdefl t, ← sub_smul]
      exact ⟨hraw, hlow, hnorm_pos t, hunit.1, hunit.2, hdef_exp, hcone t,
        hα_pos, hβ_nn, horth_w, hdefl t, hdefl_step⟩
    have hconst_eq : b₀ = u → ∀ t : ℕ, b t = u ∧ b (t + 1) - b t = 0 ∧ orthDeflection u (b t) = 0 := by
      intro heq t
      have hraw_eq : ∀ s : ℕ, b_raw s = u := fun s => by
        rw [(hstep_all s).1, heq, ← add_smul]
        simp
      have hb_eq : ∀ s : ℕ, b s = u := fun s => by
        change sphereNormalize (b_raw s) = u
        rw [hraw_eq s]
        unfold sphereNormalize euclidNorm
        rw [hu, Real.sqrt_one, div_one, one_smul]
      refine ⟨hb_eq t, by rw [hb_eq (t + 1), hb_eq t, sub_self], ?_⟩
      rw [hb_eq t]
      unfold orthDeflection
      rw [hu, one_smul, sub_self]
    have hstrict_mono : b₀ ≠ u → ∀ t : ℕ, dotProduct (b t) u < dotProduct (b (t + 1)) u := by
      intro hne t
      have hc_lt : c < 1 := by
        have hpos : 0 < dotProduct (b₀ - u) (b₀ - u) := (dotProduct_self_pos_iff _).mpr (sub_ne_zero.mpr hne)
        have hexp : dotProduct (b₀ - u) (b₀ - u) = 2 * (1 - c) := by
          rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, hb₀, hu, dotProduct_comm u b₀]
          dsimp only [c]; ring
        linarith
      have hbt : ∀ s : ℕ, dotProduct (b s) u
          = (1 - lam ^ s * (1 - c)) / Real.sqrt (1 - 2 * lam ^ s * (1 - lam ^ s) * (1 - c)) := by
        intro s
        change dotProduct (sphereNormalize (b_raw s)) u = _
        unfold sphereNormalize
        rw [smul_dotProduct, smul_eq_mul, hdot_raw_u s, one_div_mul_eq_div]
        unfold euclidNorm
        rw [hnormSq_eq s]
      rw [hbt t, hbt (t + 1)]
      have hr₁_nn : 0 ≤ lam ^ (t + 1) := le_of_lt (pow_pos hlam0 _)
      have hr₁₂ : lam ^ (t + 1) < lam ^ t := by
        rw [pow_succ]
        nlinarith [pow_pos hlam0 t]
      exact ema_alignment_strictAnti hc_gt hc_lt hr₁_nn hr₁₂
    have hpow_zero : Filter.Tendsto (fun t : ℕ => lam ^ t) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (le_of_lt hlam0) hlam1
    have htend_dot : Filter.Tendsto (fun t : ℕ => dotProduct (b t) u) Filter.atTop (nhds 1) := by
      have hfn : (fun t : ℕ => dotProduct (b t) u)
          = fun t : ℕ => (1 - lam ^ t * (1 - c)) / Real.sqrt (1 - 2 * lam ^ t * (1 - lam ^ t) * (1 - c)) := by
        funext t
        change dotProduct (sphereNormalize (b_raw t)) u = _
        unfold sphereNormalize
        rw [smul_dotProduct, smul_eq_mul, hdot_raw_u t, one_div_mul_eq_div]
        unfold euclidNorm
        rw [hnormSq_eq t]
      rw [hfn]
      have hnum : Filter.Tendsto (fun t : ℕ => 1 - lam ^ t * (1 - c)) Filter.atTop (nhds 1) := by
        simpa using (tendsto_const_nhds.sub (hpow_zero.mul_const (1 - c)))
      have hden_in : Filter.Tendsto (fun t : ℕ => 1 - 2 * lam ^ t * (1 - lam ^ t) * (1 - c))
          Filter.atTop (nhds 1) := by
        have h1 : Filter.Tendsto (fun t : ℕ => 2 * lam ^ t) Filter.atTop (nhds 0) := by
          simpa using hpow_zero.const_mul 2
        have h2 : Filter.Tendsto (fun t : ℕ => 1 - lam ^ t) Filter.atTop (nhds 1) := by
          simpa using tendsto_const_nhds.sub hpow_zero
        have h3 : Filter.Tendsto (fun t : ℕ => (2 * lam ^ t) * (1 - lam ^ t) * (1 - c))
            Filter.atTop (nhds 0) := by
          simpa using (h1.mul h2).mul_const (1 - c)
        simpa using tendsto_const_nhds.sub h3
      have hden : Filter.Tendsto (fun t : ℕ => Real.sqrt (1 - 2 * lam ^ t * (1 - lam ^ t) * (1 - c)))
          Filter.atTop (nhds 1) := by
        simpa [Function.comp_def, Real.sqrt_one] using (Real.continuous_sqrt.continuousAt.tendsto.comp hden_in)
      simpa [Pi.div_def] using hnum.div hden one_ne_zero
    have htend_dist : Filter.Tendsto (fun t : ℕ => euclidNorm (b t - u)) Filter.atTop (nhds 0) := by
      have hfn : (fun t : ℕ => euclidNorm (b t - u))
          = fun t : ℕ => Real.sqrt (2 * (1 - dotProduct (b t) u)) := by
        funext t
        unfold euclidNorm
        congr 1
        rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, (hstep_all t).2.2.2.1, hu,
          dotProduct_comm u (b t)]
        ring
      rw [hfn]
      have hin : Filter.Tendsto (fun t : ℕ => 2 * (1 - dotProduct (b t) u)) Filter.atTop (nhds 0) := by
        simpa using ((tendsto_const_nhds (x := (1 : ℝ))).sub htend_dot).const_mul 2
      simpa [Function.comp_def, Real.sqrt_zero] using (Real.continuous_sqrt.continuousAt.tendsto.comp hin)
    exact ⟨hstep_all, hconst_eq, hstrict_mono, htend_dot, htend_dist⟩
  · -- (b) Sharp curvature-pivot jump & CausalBurgSM innovation jump
    intro D lam u₁ u₂ hlam0 hlam1 hu₁ hu₂ hc_gt hc_lt
    dsimp only
    set c := dotProduct u₁ u₂
    set b_raw := lam • u₁ + (1 - lam) • u₂
    set b_next := sphereNormalize b_raw
    have h1lam : 0 < 1 - lam := by linarith
    have hraw_sq : dotProduct b_raw b_raw = 1 - 2 * lam * (1 - lam) * (1 - c) := by
      dsimp only [b_raw]
      rw [dotProduct_add, add_dotProduct, add_dotProduct, dotProduct_smul, smul_dotProduct,
        dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
        dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, hu₁, hu₂, dotProduct_comm u₂ u₁]
      dsimp only [c]; ring
    have hraw_pos : 0 < euclidNorm b_raw := by
      unfold euclidNorm
      rw [Real.sqrt_pos, hraw_sq]
      have hlow := convex_unit_normSq_lower (r := lam) (le_of_lt hc_lt)
      linarith
    have hraw_sub : b_raw - u₁ = (1 - lam) • (u₂ - u₁) := by
      ext i; simp [b_raw]; ring
    have hdiff_u : dotProduct (u₂ - u₁) (u₂ - u₁) = 2 * (1 - c) := by
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, hu₁, hu₂, dotProduct_comm u₂ u₁]
      dsimp only [c]; ring
    have hchord_raw : euclidNorm (b_raw - u₁) = (1 - lam) * Real.sqrt (2 * (1 - c)) := by
      rw [hraw_sub, euclidNorm_smul, abs_of_pos h1lam]
      unfold euclidNorm
      rw [hdiff_u]
    have hchord_raw_pos : 0 < euclidNorm (b_raw - u₁) := by
      rw [hchord_raw]
      exact mul_pos h1lam (Real.sqrt_pos.mpr (by linarith))
    have hdefl_raw : orthDeflection u₁ b_raw = (1 - lam) • orthDeflection u₁ u₂ := by
      unfold orthDeflection
      dsimp only [b_raw]
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hu₁]
      ext i
      simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have hdefl_u2_sq : dotProduct (orthDeflection u₁ u₂) (orthDeflection u₁ u₂) = 1 - c ^ 2 := by
      unfold orthDeflection
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, dotProduct_smul, smul_dotProduct,
        dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        hu₁, hu₂, dotProduct_comm u₂ u₁]
      dsimp only [c]; ring
    have h1c2_pos : 0 < 1 - c ^ 2 := by nlinarith
    have hdefl_raw_norm : euclidNorm (orthDeflection u₁ b_raw) = (1 - lam) * Real.sqrt (1 - c ^ 2) := by
      rw [hdefl_raw, euclidNorm_smul, abs_of_pos h1lam]
      unfold euclidNorm
      rw [hdefl_u2_sq]
    have hdefl_raw_pos : 0 < euclidNorm (orthDeflection u₁ b_raw) := by
      rw [hdefl_raw_norm]
      exact mul_pos h1lam (Real.sqrt_pos.mpr h1c2_pos)
    have hdefl_next : orthDeflection u₁ b_next = ((1 - lam) / euclidNorm b_raw) • orthDeflection u₁ u₂ := by
      unfold orthDeflection
      dsimp only [b_next]
      unfold sphereNormalize
      rw [dotProduct_smul, smul_eq_mul, ← smul_smul, ← smul_sub]
      change (1 / euclidNorm b_raw) • orthDeflection u₁ b_raw = _
      rw [hdefl_raw, smul_smul, one_div_mul_eq_div]
      rfl
    have hdefl_next_norm : euclidNorm (orthDeflection u₁ b_next)
        = (1 - lam) * Real.sqrt (1 - c ^ 2) / euclidNorm b_raw := by
      rw [hdefl_next, euclidNorm_smul, abs_of_pos (div_pos h1lam hraw_pos)]
      unfold euclidNorm
      rw [hdefl_u2_sq]
      ring
    have hdefl_next_pos : 0 < euclidNorm (orthDeflection u₁ b_next) := by
      rw [hdefl_next_norm]
      exact div_pos (mul_pos h1lam (Real.sqrt_pos.mpr h1c2_pos)) hraw_pos
    have hb_next_unit := sphereNormalize_unit hraw_pos
    have hb_next_dot_u1 : dotProduct b_next u₁ = (lam + (1 - lam) * c) / euclidNorm b_raw := by
      dsimp only [b_next]
      unfold sphereNormalize
      rw [smul_dotProduct, smul_eq_mul, one_div_mul_eq_div]
      dsimp only [b_raw]
      rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, hu₁,
        dotProduct_comm u₂ u₁]
      dsimp only [c]; ring
    have hchord_next_sq : dotProduct (b_next - u₁) (b_next - u₁)
        = 2 * (1 - (lam + (1 - lam) * c) / euclidNorm b_raw) := by
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, hb_next_unit.1, hu₁,
        dotProduct_comm u₁ b_next, hb_next_dot_u1]
      ring
    have hchord_next_pos : 0 < dotProduct (b_next - u₁) (b_next - u₁) := by
      have hne : b_next ≠ u₁ := by
        intro heq
        have h0 : orthDeflection u₁ b_next = 0 := by
          rw [heq]; unfold orthDeflection; rw [hu₁, one_smul, sub_self]
        rw [h0, euclidNorm_zero] at hdefl_next_pos
        exact lt_irrefl 0 hdefl_next_pos
      exact (dotProduct_self_pos_iff _).mpr (sub_ne_zero.mpr hne)
    refine ⟨hraw_pos, hchord_raw, hchord_raw_pos, hdefl_raw, hdefl_raw_norm, hdefl_raw_pos,
      hdefl_next, hdefl_next_norm, hdefl_next_pos, hchord_next_sq, hchord_next_pos, ?_⟩
    -- Sherman-Morrison innovation jump
    intro ε₀ T hε₀ hT
    set S_T := causalGramSum ε₀ (fun _ => u₁) T
    have hT_pos : (0 : ℝ) < (T : ℝ) := Nat.cast_pos.mpr (by omega)
    have hinv_pair := rankOne_ridge_inv (T := T) hε₀ hu₁
    have hST_pd : S_T.PosDef := hinv_pair.1
    have hST_inv : S_T⁻¹ = (1 / ε₀) • 1 - ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) • Matrix.vecMulVec u₁ u₁ :=
      hinv_pair.2
    have hεT_pos : 0 < ε₀ + (T : ℝ) := by linarith
    have hquad_gen : ∀ v : Fin D → ℝ, dotProduct v v = 1 →
        dotProduct v (S_T⁻¹ *ᵥ v) = (1 / ε₀) - ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) * (dotProduct u₁ v) ^ 2 := by
      intro v hv
      rw [hST_inv, Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec,
        vecMulVec_mulVec_apply, dotProduct_sub, dotProduct_smul, dotProduct_smul,
        dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, hv, dotProduct_comm v u₁]
      ring
    have hq1 : dotProduct u₁ (S_T⁻¹ *ᵥ u₁) = 1 / (ε₀ + (T : ℝ)) := by
      rw [hquad_gen u₁ hu₁, hu₁]
      field_simp [hε₀.ne', hεT_pos.ne']
      ring
    have hq2 : dotProduct u₂ (S_T⁻¹ *ᵥ u₂)
        = 1 / (ε₀ + (T : ℝ)) + ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) * (1 - c ^ 2) := by
      rw [hquad_gen u₂ hu₂]
      dsimp only [c]
      field_simp [hε₀.ne', hεT_pos.ne']
      ring
    have hlog_det : ∀ v : Fin D → ℝ,
        Real.log (1 + dotProduct v (S_T⁻¹ *ᵥ v))
          = Real.log (Matrix.det (S_T + Matrix.vecMulVec v v)) - Real.log (Matrix.det S_T) := by
      intro v
      have hdet := matrix_determinant_lemma_rankOne hST_pd v
      have hdet_pos : 0 < Matrix.det S_T := hST_pd.det_pos
      have hden_pos : 0 < 1 + dotProduct v (S_T⁻¹ *ᵥ v) :=
        lt_of_lt_of_le one_pos (shermanMorrison_denom_ge_one hST_pd v).1
      rw [hdet, Real.log_mul hdet_pos.ne' hden_pos.ne']
      ring
    have hq_lt : dotProduct u₁ (S_T⁻¹ *ᵥ u₁) < dotProduct u₂ (S_T⁻¹ *ᵥ u₂) := by
      rw [hq1, hq2]
      have hterm : 0 < ((T : ℝ) / (ε₀ * (ε₀ + (T : ℝ)))) * (1 - c ^ 2) :=
        mul_pos (div_pos hT_pos (mul_pos hε₀ hεT_pos)) h1c2_pos
      linarith
    have hlog_lt : Real.log (1 + dotProduct u₁ (S_T⁻¹ *ᵥ u₁))
        < Real.log (1 + dotProduct u₂ (S_T⁻¹ *ᵥ u₂)) := by
      have h1_pos : 0 < 1 + dotProduct u₁ (S_T⁻¹ *ᵥ u₁) :=
        lt_of_lt_of_le one_pos (shermanMorrison_denom_ge_one hST_pd u₁).1
      exact Real.log_lt_log h1_pos (by linarith)
    exact ⟨hST_pd, hq1, hq2, hlog_det u₁, hlog_det u₂, hlog_lt⟩
  · -- (c1) Horizontal-base-guided vertical fiber lift
    intro Sector D_b D_f lam sector Q Q₂ hQ u b₀ f₀ f₀'
    have hfst : ∀ (Q' : Sector → Matrix (Fin D_f) (Fin D_f) ℝ) (f' : Fin D_f → ℝ) (t : ℕ),
        (liftedBundleTraj lam sector Q' u (b₀, f') t).1 = emaBaseCurve lam b₀ u t := by
      intro Q' f' t
      cases t <;> rfl
    have hnorm : ∀ (f' : Fin D_f → ℝ) (t : ℕ),
        euclidNorm (liftedBundleTraj lam sector Q u (b₀, f') t).2 = euclidNorm f' := by
      intro f' t
      induction t with
      | zero => rfl
      | succ t ih =>
        simp only [liftedBundleTraj]
        rw [orth_preserves_euclidNorm (hQ _).1, ih]
    have hdist : ∀ t : ℕ,
        euclidNorm ((liftedBundleTraj lam sector Q u (b₀, f₀) t).2
            - (liftedBundleTraj lam sector Q u (b₀, f₀') t).2)
          = euclidNorm (f₀ - f₀') := by
      intro t
      induction t with
      | zero => rfl
      | succ t ih =>
        simp only [liftedBundleTraj]
        rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm (hQ _).1, ih]
    refine ⟨fun t => ⟨hfst Q f₀ t, (hfst Q f₀ t).trans (hfst Q₂ f₀' t).symm, hnorm f₀ t, hdist t⟩, ?_⟩
    intro u_ab u_ba s₁ s₂ hab1 hab2 hba1 hba2
    have h2ab : (liftedBundleTraj lam sector Q u_ab (b₀, f₀) 2).2 = (Q s₂ * Q s₁) *ᵥ f₀ := by
      simp only [liftedBundleTraj, hab1, hab2, Matrix.mulVec_mulVec]
    have h2ba : (liftedBundleTraj lam sector Q u_ba (b₀, f₀) 2).2 = (Q s₁ * Q s₂) *ᵥ f₀ := by
      simp only [liftedBundleTraj, hba1, hba2, Matrix.mulVec_mulVec]
    have hsep : euclidNorm ((liftedBundleTraj lam sector Q u_ab (b₀, f₀) 2).2
        - (liftedBundleTraj lam sector Q u_ba (b₀, f₀) 2).2)
        = euclidNorm ((Q s₂ * Q s₁ - Q s₁ * Q s₂) *ᵥ f₀) := by
      rw [h2ab, h2ba, Matrix.sub_mulVec]
    refine ⟨h2ab, h2ba, hsep, ?_⟩
    rw [hsep, euclidNorm_pos_iff, Matrix.sub_mulVec, sub_ne_zero]
  · -- (c2) Constructive SO(D_f) non-Abelian vertical lift realization
    intro D_b D_f hDb hDf
    dsimp only
    set i0b : Fin D_b := ⟨0, by omega⟩
    set i1b : Fin D_b := ⟨1, by omega⟩
    have h01b : i0b ≠ i1b := by intro h; have := congrArg Fin.val h; simp [i0b, i1b] at this
    set e0b : Fin D_b → ℝ := Pi.single i0b 1
    set e1b : Fin D_b → ℝ := Pi.single i1b 1
    set b₀ : Fin D_b → ℝ := (1 / Real.sqrt 2) • (e0b + e1b)
    set f₀ : Fin D_f → ℝ := Pi.single (⟨0, by omega⟩ : Fin D_f) 1
    set sector : (Fin D_b → ℝ) → Bool := fun b => decide (b i0b < b i1b)
    set Q : Bool → Matrix (Fin D_f) (Fin D_f) ℝ := fun s =>
      if s then gaugeRot12 D_f else gaugeRot01 D_f
    set u_ab : ℕ → Fin D_b → ℝ := fun t => if t = 1 then e0b else e1b
    set u_ba : ℕ → Fin D_b → ℝ := fun t => if t = 1 then e1b else e0b
    have hproc := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 D_f hDf
    have hQ_so : ∀ s : Bool, IsOrthogonal (Q s) ∧ (Q s).det = 1 := by
      intro s
      cases s
      · exact ⟨hproc.1, hproc.2.1⟩
      · exact ⟨hproc.2.2.1, hproc.2.2.2.1⟩
    have hsqrt2_pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    have hsqrt2_inv_pos : 0 < 1 / Real.sqrt 2 := div_pos one_pos hsqrt2_pos
    have hb0_0 : b₀ i0b = 1 / Real.sqrt 2 := by
      simp [b₀, e0b, e1b, Pi.single_eq_of_ne h01b]
    have hb0_1 : b₀ i1b = 1 / Real.sqrt 2 := by
      simp [b₀, e0b, e1b, Pi.single_eq_of_ne h01b.symm]
    -- Helper: scaling by positive factor preserves coordinate order
    have hsec_pos : ∀ (v : Fin D_b → ℝ), 0 < euclidNorm v →
        sector (sphereNormalize v) = decide (v i0b < v i1b) := by
      intro v hv
      unfold sector sphereNormalize
      simp only [Pi.smul_apply, smul_eq_mul, decide_eq_decide]
      exact mul_lt_mul_iff_right₀ (div_pos one_pos hv)
    -- Compute coordinates of raw EMA at t = 1, 2 for u_ab and u_ba
    have hab1_0 : emaRaw (1 / 4) b₀ u_ab 1 i0b = (1 / 4 : ℝ) * (1 / Real.sqrt 2) + 3 / 4 := by
      simp [emaRaw, u_ab, hb0_0, e0b]; ring
    have hab1_1 : emaRaw (1 / 4) b₀ u_ab 1 i1b = (1 / 4 : ℝ) * (1 / Real.sqrt 2) := by
      simp [emaRaw, u_ab, hb0_1, e0b, Pi.single_eq_of_ne h01b.symm]
    have hab1_norm : 0 < euclidNorm (emaRaw (1 / 4) b₀ u_ab 1) := by
      rw [euclidNorm_pos_iff]
      intro h0
      have hi := congrFun h0 i0b
      rw [hab1_0] at hi
      simp only [Pi.zero_apply] at hi
      linarith
    have hsec_ab1 : sector (emaBaseCurve (1 / 4) b₀ u_ab 1) = false := by
      change sector (sphereNormalize (emaRaw (1 / 4) b₀ u_ab 1)) = false
      rw [hsec_pos _ hab1_norm, hab1_0, hab1_1]
      simp only [decide_eq_false_iff_not, not_lt]
      linarith
    have hab2_0 : emaRaw (1 / 4) b₀ u_ab 2 i0b = (1 / 16 : ℝ) * (1 / Real.sqrt 2) + 3 / 16 := by
      simp [emaRaw, u_ab, hb0_0, e0b, e1b, Pi.single_eq_of_ne h01b]; ring
    have hab2_1 : emaRaw (1 / 4) b₀ u_ab 2 i1b = (1 / 16 : ℝ) * (1 / Real.sqrt 2) + 3 / 4 := by
      simp [emaRaw, u_ab, hb0_1, e0b, e1b, Pi.single_eq_of_ne h01b.symm]; ring
    have hab2_norm : 0 < euclidNorm (emaRaw (1 / 4) b₀ u_ab 2) := by
      rw [euclidNorm_pos_iff]
      intro h0
      have hi := congrFun h0 i1b
      rw [hab2_1] at hi
      simp only [Pi.zero_apply] at hi
      linarith
    have hsec_ab2 : sector (emaBaseCurve (1 / 4) b₀ u_ab 2) = true := by
      change sector (sphereNormalize (emaRaw (1 / 4) b₀ u_ab 2)) = true
      rw [hsec_pos _ hab2_norm, hab2_0, hab2_1]
      simp only [decide_eq_true_eq]
      linarith
    have hba1_0 : emaRaw (1 / 4) b₀ u_ba 1 i0b = (1 / 4 : ℝ) * (1 / Real.sqrt 2) := by
      simp [emaRaw, u_ba, hb0_0, e1b, Pi.single_eq_of_ne h01b]
    have hba1_1 : emaRaw (1 / 4) b₀ u_ba 1 i1b = (1 / 4 : ℝ) * (1 / Real.sqrt 2) + 3 / 4 := by
      simp [emaRaw, u_ba, hb0_1, e1b]; ring
    have hba1_norm : 0 < euclidNorm (emaRaw (1 / 4) b₀ u_ba 1) := by
      rw [euclidNorm_pos_iff]
      intro h0
      have hi := congrFun h0 i1b
      rw [hba1_1] at hi
      simp only [Pi.zero_apply] at hi
      linarith
    have hsec_ba1 : sector (emaBaseCurve (1 / 4) b₀ u_ba 1) = true := by
      change sector (sphereNormalize (emaRaw (1 / 4) b₀ u_ba 1)) = true
      rw [hsec_pos _ hba1_norm, hba1_0, hba1_1]
      simp only [decide_eq_true_eq]
      linarith
    have hba2_0 : emaRaw (1 / 4) b₀ u_ba 2 i0b = (1 / 16 : ℝ) * (1 / Real.sqrt 2) + 3 / 4 := by
      simp [emaRaw, u_ba, hb0_0, e0b, e1b, Pi.single_eq_of_ne h01b]; ring
    have hba2_1 : emaRaw (1 / 4) b₀ u_ba 2 i1b = (1 / 16 : ℝ) * (1 / Real.sqrt 2) + 3 / 16 := by
      simp [emaRaw, u_ba, hb0_1, e0b, e1b, Pi.single_eq_of_ne h01b.symm]; ring
    have hba2_norm : 0 < euclidNorm (emaRaw (1 / 4) b₀ u_ba 2) := by
      rw [euclidNorm_pos_iff]
      intro h0
      have hi := congrFun h0 i0b
      rw [hba2_0] at hi
      simp only [Pi.zero_apply] at hi
      linarith
    have hsec_ba2 : sector (emaBaseCurve (1 / 4) b₀ u_ba 2) = false := by
      change sector (sphereNormalize (emaRaw (1 / 4) b₀ u_ba 2)) = false
      rw [hsec_pos _ hba2_norm, hba2_0, hba2_1]
      simp only [decide_eq_false_iff_not, not_lt]
      linarith
    have h2ab : (liftedBundleTraj (1 / 4) sector Q u_ab (b₀, f₀) 2).2
        = (gaugeRot12 D_f * gaugeRot01 D_f) *ᵥ f₀ := by
      simp only [liftedBundleTraj, hsec_ab1, hsec_ab2, Q, ↓reduceIte, Bool.false_eq_true,
        Matrix.mulVec_mulVec]
    have h2ba : (liftedBundleTraj (1 / 4) sector Q u_ba (b₀, f₀) 2).2
        = (gaugeRot01 D_f * gaugeRot12 D_f) *ᵥ f₀ := by
      simp only [liftedBundleTraj, hsec_ba1, hsec_ba2, Q, ↓reduceIte, Bool.false_eq_true,
        Matrix.mulVec_mulVec]
    refine ⟨hQ_so, ?_⟩
    rw [h2ab, h2ba]
    exact hproc.2.2.2.2.2.2.1

end ContinuousCurveLifting

/-! ============================================================================
    SECTION 3 — MULTI-STEP DEPTH ATTENUATION & SUBSPACE-FACTORED STABILITY
    ============================================================================ -/

section MultistepDepthAndSubspaceFactoredStability

/-- Single-vector contractive recurrence `h_{t+1} = α • (R_t *ᵥ h_t) + u_t`. -/
def contractiveRecurrence {D : ℕ} (α : ℝ)
    (R : ℕ → Matrix (Fin D) (Fin D) ℝ) (u : ℕ → Fin D → ℝ) (h₀ : Fin D → ℝ) : ℕ → Fin D → ℝ
  | 0 => h₀
  | t + 1 => α • (R t *ᵥ contractiveRecurrence α R u h₀ t) + u t

/-- Homogeneous outer-signal component of `contractiveRecurrence` (`u ≡ 0`). -/
def contractiveSignal {D : ℕ} (α : ℝ)
    (R : ℕ → Matrix (Fin D) (Fin D) ℝ) (h₀ : Fin D → ℝ) : ℕ → Fin D → ℝ :=
  contractiveRecurrence α R (fun _ => 0) h₀

/-- Inhomogeneous inner-interference component of `contractiveRecurrence` (`h₀ = 0`). -/
def contractiveInterference {D : ℕ} (α : ℝ)
    (R : ℕ → Matrix (Fin D) (Fin D) ℝ) (u : ℕ → Fin D → ℝ) : ℕ → Fin D → ℝ :=
  contractiveRecurrence α R u 0

/-- Concatenation of outer-slot (`Fin D_out`) and inner-slot (`Fin D_in`) vectors into
`Fin (D_out + D_in) → ℝ`. -/
def concatVec {D_out D_in : ℕ} (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) : Fin (D_out + D_in) → ℝ :=
  fun i => if hi : i.val < D_out then a ⟨i.val, hi⟩ else b ⟨i.val - D_out, by omega⟩

/-- Projection onto the outer slot `Fin D_out → ℝ`. -/
def outerSlot {D_out D_in : ℕ} (v : Fin (D_out + D_in) → ℝ) : Fin D_out → ℝ :=
  fun i => v ⟨i.val, by omega⟩

/-- Projection onto the inner slot `Fin D_in → ℝ`. -/
def innerSlot {D_out D_in : ℕ} (v : Fin (D_out + D_in) → ℝ) : Fin D_in → ℝ :=
  fun j => v ⟨D_out + j.val, by omega⟩

/-- Block-diagonal matrix `A ⊕ B` on `Fin (D_out + D_in)`. -/
def blockDiagMat {D_out D_in : ℕ}
    (A : Matrix (Fin D_out) (Fin D_out) ℝ)
    (B : Matrix (Fin D_in) (Fin D_in) ℝ) :
    Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ :=
  Matrix.of fun i j =>
    if hi : i.val < D_out then
      if hj : j.val < D_out then A ⟨i.val, hi⟩ ⟨j.val, hj⟩ else 0
    else
      if hj : j.val < D_out then 0 else B ⟨i.val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩

/-- Inner-slot-only lifted operator `I_outer ⊕ Q_in` acting isometrically on `F_inner` while fixing
`F_outer` identically. -/
def innerSlotLift {D_out D_in : ℕ} (Q_in : Matrix (Fin D_in) (Fin D_in) ℝ) :
    Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ :=
  blockDiagMat (1 : Matrix (Fin D_out) (Fin D_out) ℝ) Q_in

/-- Like-for-like subspace-factored contractive-inner recurrence with additive inner interference:
`h_{t+1} = (I_outer ⊕ α R_in t) *ᵥ h_t + (0 ⊕ u_in t)`. Matches Part (a)'s contractive +
interference dynamics inside `F_inner` while factoring out `F_outer`. -/
def factoredContractiveRecurrence {D_out D_in : ℕ} (α : ℝ)
    (R_in : ℕ → Matrix (Fin D_in) (Fin D_in) ℝ)
    (u_in : ℕ → Fin D_in → ℝ) (h₀ : Fin (D_out + D_in) → ℝ) : ℕ → Fin (D_out + D_in) → ℝ
  | 0 => h₀
  | t + 1 =>
    blockDiagMat (1 : Matrix (Fin D_out) (Fin D_out) ℝ) (α • R_in t)
        *ᵥ factoredContractiveRecurrence α R_in u_in h₀ t
      + concatVec (0 : Fin D_out → ℝ) (u_in t)

/-- Chronological `K`-step matrix chain `Q_{K-1} * ... * Q_0`. -/
def matChain {D : ℕ} (Q : ℕ → Matrix (Fin D) (Fin D) ℝ) : ℕ → Matrix (Fin D) (Fin D) ℝ
  | 0 => 1
  | k + 1 => Q k * matChain Q k

private lemma contractiveRecurrence_split {D : ℕ} (α : ℝ)
    (R : ℕ → Matrix (Fin D) (Fin D) ℝ) (u : ℕ → Fin D → ℝ) (h₀ : Fin D → ℝ) (L : ℕ) :
    contractiveRecurrence α R u h₀ L = contractiveSignal α R h₀ L + contractiveInterference α R u L := by
  induction L with
  | zero => simp [contractiveRecurrence, contractiveSignal, contractiveInterference]
  | succ L ih =>
    simp only [contractiveRecurrence, contractiveSignal, contractiveInterference] at ih ⊢
    rw [ih, Matrix.mulVec_add, smul_add, add_zero]
    abel

private lemma contractiveSignal_norm {D : ℕ} {α : ℝ} (hα : 0 ≤ α)
    {R : ℕ → Matrix (Fin D) (Fin D) ℝ} (hR : ∀ t, IsOrthogonal (R t)) (h₀ : Fin D → ℝ) (L : ℕ) :
    euclidNorm (contractiveSignal α R h₀ L) = α ^ L * euclidNorm h₀ := by
  induction L with
  | zero => simp [contractiveSignal, contractiveRecurrence]
  | succ L ih =>
    simp only [contractiveSignal, contractiveRecurrence, add_zero] at ih ⊢
    rw [euclidNorm_smul, abs_of_nonneg hα, orth_preserves_euclidNorm (hR L).1, ih, pow_succ']
    ring

private lemma contractiveInterference_norm_le {D : ℕ} {α M : ℝ} (hα0 : 0 < α) (hα1 : α < 1)
    {R : ℕ → Matrix (Fin D) (Fin D) ℝ} (hR : ∀ t, IsOrthogonal (R t))
    {u : ℕ → Fin D → ℝ} (hu : ∀ t, euclidNorm (u t) ≤ M) (L : ℕ) :
    euclidNorm (contractiveInterference α R u L) ≤ M * (1 - α ^ L) / (1 - α) := by
  have h1α : 0 < 1 - α := by linarith
  induction L with
  | zero =>
    simp [contractiveInterference, contractiveRecurrence, euclidNorm_zero]
  | succ L ih =>
    simp only [contractiveInterference, contractiveRecurrence] at ih ⊢
    calc euclidNorm (α • (R L *ᵥ contractiveRecurrence α R u 0 L) + u L)
        ≤ euclidNorm (α • (R L *ᵥ contractiveRecurrence α R u 0 L)) + euclidNorm (u L) :=
          euclidNorm_add_le _ _
      _ = α * euclidNorm (contractiveRecurrence α R u 0 L) + euclidNorm (u L) := by
          rw [euclidNorm_smul, abs_of_pos hα0, orth_preserves_euclidNorm (hR L).1]
      _ ≤ α * (M * (1 - α ^ L) / (1 - α)) + M := by
          have h1 := mul_le_mul_of_nonneg_left ih (le_of_lt hα0)
          linarith [hu L]
      _ = M * (1 - α ^ (L + 1)) / (1 - α) := by
          rw [pow_succ']
          field_simp [h1α.ne']
          ring

private lemma contractiveInterference_const_id {D : ℕ} {α M : ℝ} (hα1 : α ≠ 1)
    (e : Fin D → ℝ) (L : ℕ) :
    contractiveInterference α (fun _ => 1) (fun _ => M • e) L
      = (M * (1 - α ^ L) / (1 - α)) • e := by
  have h1α : 1 - α ≠ 0 := sub_ne_zero.mpr hα1.symm
  induction L with
  | zero => simp [contractiveInterference, contractiveRecurrence]
  | succ L ih =>
    simp only [contractiveInterference, contractiveRecurrence, Matrix.one_mulVec] at ih ⊢
    rw [ih, smul_smul, ← add_smul]
    congr 1
    rw [pow_succ']
    field_simp [h1α]
    ring

private lemma sum_fin_add_split {D_out D_in : ℕ} (f : Fin (D_out + D_in) → ℝ) :
    (∑ i : Fin (D_out + D_in), f i)
      = (∑ a : Fin D_out, f ⟨a.val, by omega⟩) + ∑ b : Fin D_in, f ⟨D_out + b.val, by omega⟩ :=
  Fin.sum_univ_add f

private lemma outerSlot_concat {D_out D_in : ℕ} (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) :
    outerSlot (concatVec a b) = a := by
  funext i
  simp [outerSlot, concatVec, i.isLt]

private lemma innerSlot_concat {D_out D_in : ℕ} (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) :
    innerSlot (concatVec a b) = b := by
  funext j
  have hnot : ¬ (D_out + j.val < D_out) := by omega
  simp [innerSlot, concatVec, hnot]

private lemma concat_outer_inner {D_out D_in : ℕ} (v : Fin (D_out + D_in) → ℝ) :
    concatVec (outerSlot v) (innerSlot v) = v := by
  funext i
  unfold concatVec outerSlot innerSlot
  split_ifs with hi
  · rfl
  · congr 1
    ext
    dsimp only
    omega

private lemma dotProduct_concat {D_out D_in : ℕ}
    (a₁ a₂ : Fin D_out → ℝ) (b₁ b₂ : Fin D_in → ℝ) :
    dotProduct (concatVec a₁ b₁) (concatVec a₂ b₂) = dotProduct a₁ a₂ + dotProduct b₁ b₂ := by
  unfold dotProduct
  rw [sum_fin_add_split]
  congr 1
  · refine Finset.sum_congr rfl fun a _ => ?_
    simp [concatVec, a.isLt]
  · refine Finset.sum_congr rfl fun b _ => ?_
    have hnot : ¬ (D_out + b.val < D_out) := by omega
    simp [concatVec, hnot]

private lemma blockDiagMat_one {D_out D_in : ℕ} :
    blockDiagMat (1 : Matrix (Fin D_out) (Fin D_out) ℝ) (1 : Matrix (Fin D_in) (Fin D_in) ℝ) = 1 := by
  ext i j
  simp only [blockDiagMat, Matrix.of_apply, Matrix.one_apply]
  by_cases hi : i.val < D_out <;> by_cases hj : j.val < D_out <;> simp only [hi, hj, ↓reduceDIte]
  · by_cases h : i = j
    · subst h; simp
    · have h' : (⟨i.val, hi⟩ : Fin D_out) ≠ ⟨j.val, hj⟩ :=
        fun heq => h (Fin.ext (congrArg (fun x : Fin D_out => x.val) heq))
      simp [h, h']
  · have h : i ≠ j := fun heq => hj (heq ▸ hi)
    simp [h]
  · have h : i ≠ j := fun heq => hi (heq.symm ▸ hj)
    simp [h]
  · by_cases h : i = j
    · subst h; simp
    · have h' : (⟨i.val - D_out, by omega⟩ : Fin D_in) ≠ ⟨j.val - D_out, by omega⟩ := by
        intro heq
        have hv := congrArg (fun x : Fin D_in => x.val) heq
        dsimp only at hv
        exact h (Fin.ext (by omega))
      simp [h, h']

private lemma blockDiagMat_transpose {D_out D_in : ℕ}
    (A : Matrix (Fin D_out) (Fin D_out) ℝ) (B : Matrix (Fin D_in) (Fin D_in) ℝ) :
    (blockDiagMat A B)ᵀ = blockDiagMat Aᵀ Bᵀ := by
  ext i j
  simp only [Matrix.transpose_apply, blockDiagMat, Matrix.of_apply]
  by_cases hi : i.val < D_out <;> by_cases hj : j.val < D_out <;> simp [hi, hj]

private lemma blockDiagMat_mul {D_out D_in : ℕ}
    (A₁ A₂ : Matrix (Fin D_out) (Fin D_out) ℝ) (B₁ B₂ : Matrix (Fin D_in) (Fin D_in) ℝ) :
    blockDiagMat A₁ B₁ * blockDiagMat A₂ B₂ = blockDiagMat (A₁ * A₂) (B₁ * B₂) := by
  ext i j
  rw [Matrix.mul_apply, sum_fin_add_split]
  simp only [blockDiagMat, Matrix.of_apply]
  by_cases hi : i.val < D_out <;> by_cases hj : j.val < D_out <;> simp only [hi, hj, ↓reduceDIte]
  · have h1 : ∀ a : Fin D_out, (if h : a.val < D_out then A₁ ⟨i.val, hi⟩ ⟨a.val, h⟩ else 0)
        * (if h : a.val < D_out then A₂ ⟨a.val, h⟩ ⟨j.val, hj⟩ else 0)
        = A₁ ⟨i.val, hi⟩ a * A₂ a ⟨j.val, hj⟩ := fun a => by simp [a.isLt]
    have h2 : ∀ b : Fin D_in,
        (if h : D_out + b.val < D_out then A₁ ⟨i.val, hi⟩ ⟨D_out + b.val, h⟩ else 0)
        * (if h : D_out + b.val < D_out then A₂ ⟨D_out + b.val, h⟩ ⟨j.val, hj⟩ else 0) = 0 := by
      intro b
      have hn : ¬ (D_out + b.val < D_out) := by omega
      simp [hn]
    simp_rw [h1, h2]
    simp [Matrix.mul_apply]
  · have h1 : ∀ a : Fin D_out,
        (if h : a.val < D_out then A₁ ⟨i.val, hi⟩ ⟨a.val, h⟩ else 0)
        * (if h : a.val < D_out then (0 : ℝ) else B₂ ⟨a.val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩) = 0 :=
      fun a => by simp [a.isLt]
    have h2 : ∀ b : Fin D_in,
        (if h : D_out + b.val < D_out then A₁ ⟨i.val, hi⟩ ⟨D_out + b.val, h⟩ else 0)
        * (if h : D_out + b.val < D_out then (0 : ℝ) else B₂ ⟨D_out + b.val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩) = 0 := by
      intro b
      have hn : ¬ (D_out + b.val < D_out) := by omega
      simp [hn]
    simp_rw [h1, h2]
    simp
  · have h1 : ∀ a : Fin D_out,
        (if h : a.val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨a.val - D_out, by omega⟩)
        * (if h : a.val < D_out then A₂ ⟨a.val, h⟩ ⟨j.val, hj⟩ else 0) = 0 :=
      fun a => by simp [a.isLt]
    have h2 : ∀ b : Fin D_in,
        (if h : D_out + b.val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨D_out + b.val - D_out, by omega⟩)
        * (if h : D_out + b.val < D_out then A₂ ⟨D_out + b.val, h⟩ ⟨j.val, hj⟩ else 0) = 0 := by
      intro b
      have hn : ¬ (D_out + b.val < D_out) := by omega
      simp [hn]
    simp_rw [h1, h2]
    simp
  · have h1 : ∀ a : Fin D_out,
        (if h : a.val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨a.val - D_out, by omega⟩)
        * (if h : a.val < D_out then (0 : ℝ) else B₂ ⟨a.val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩) = 0 :=
      fun a => by simp [a.isLt]
    have h2 : ∀ b : Fin D_in,
        (if h : D_out + b.val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨D_out + b.val - D_out, by omega⟩)
        * (if h : D_out + b.val < D_out then (0 : ℝ) else B₂ ⟨D_out + b.val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩)
        = B₁ ⟨i.val - D_out, by omega⟩ b * B₂ b ⟨j.val - D_out, by omega⟩ := by
      intro b
      have hn : ¬ (D_out + b.val < D_out) := by omega
      simp [hn]
    simp_rw [h1, h2]
    simp [Matrix.mul_apply]

private lemma blockDiagMat_isOrthogonal {D_out D_in : ℕ}
    {A : Matrix (Fin D_out) (Fin D_out) ℝ} {B : Matrix (Fin D_in) (Fin D_in) ℝ}
    (hA : IsOrthogonal A) (hB : IsOrthogonal B) :
    IsOrthogonal (blockDiagMat A B) := by
  refine ⟨?_, ?_⟩
  · rw [blockDiagMat_transpose, blockDiagMat_mul, hA.1, hB.1, blockDiagMat_one]
  · rw [blockDiagMat_transpose, blockDiagMat_mul, hA.2, hB.2, blockDiagMat_one]

private lemma blockDiagMat_mulVec_concat {D_out D_in : ℕ}
    (A : Matrix (Fin D_out) (Fin D_out) ℝ) (B : Matrix (Fin D_in) (Fin D_in) ℝ)
    (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) :
    blockDiagMat A B *ᵥ concatVec a b = concatVec (A *ᵥ a) (B *ᵥ b) := by
  funext i
  simp only [Matrix.mulVec, dotProduct, blockDiagMat, Matrix.of_apply, concatVec]
  rw [sum_fin_add_split]
  by_cases hi : i.val < D_out <;> simp only [hi, ↓reduceDIte]
  · have h1 : ∀ k : Fin D_out,
        (if hk : k.val < D_out then A ⟨i.val, hi⟩ ⟨k.val, hk⟩ else 0)
        * (if hk : k.val < D_out then a ⟨k.val, hk⟩ else b ⟨k.val - D_out, by omega⟩)
        = A ⟨i.val, hi⟩ k * a k := fun k => by simp [k.isLt]
    have h2 : ∀ k : Fin D_in,
        (if hk : D_out + k.val < D_out then A ⟨i.val, hi⟩ ⟨D_out + k.val, hk⟩ else 0)
        * (if hk : D_out + k.val < D_out then a ⟨D_out + k.val, hk⟩ else b ⟨D_out + k.val - D_out, by omega⟩) = 0 := by
      intro k
      have hn : ¬ (D_out + k.val < D_out) := by omega
      simp [hn]
    simp_rw [h1, h2]
    simp
  · have h1 : ∀ k : Fin D_out,
        (if hk : k.val < D_out then (0 : ℝ) else B ⟨i.val - D_out, by omega⟩ ⟨k.val - D_out, by omega⟩)
        * (if hk : k.val < D_out then a ⟨k.val, hk⟩ else b ⟨k.val - D_out, by omega⟩) = 0 :=
      fun k => by simp [k.isLt]
    have h2 : ∀ k : Fin D_in,
        (if hk : D_out + k.val < D_out then (0 : ℝ) else B ⟨i.val - D_out, by omega⟩ ⟨D_out + k.val - D_out, by omega⟩)
        * (if hk : D_out + k.val < D_out then a ⟨D_out + k.val, hk⟩ else b ⟨D_out + k.val - D_out, by omega⟩)
        = B ⟨i.val - D_out, by omega⟩ k * b k := by
      intro k
      have hn : ¬ (D_out + k.val < D_out) := by omega
      simp [hn]
    simp_rw [h1, h2]
    simp

private lemma concatVec_add {D_out D_in : ℕ}
    (a₁ a₂ : Fin D_out → ℝ) (b₁ b₂ : Fin D_in → ℝ) :
    concatVec a₁ b₁ + concatVec a₂ b₂ = concatVec (a₁ + a₂) (b₁ + b₂) := by
  funext i
  unfold concatVec
  by_cases hi : i.val < D_out <;> simp [hi]

private lemma factoredContractiveRecurrence_slots {D_out D_in : ℕ} (α : ℝ)
    (R_in : ℕ → Matrix (Fin D_in) (Fin D_in) ℝ)
    (u_in : ℕ → Fin D_in → ℝ) (h₀ : Fin (D_out + D_in) → ℝ) (L : ℕ) :
    factoredContractiveRecurrence α R_in u_in h₀ L
      = concatVec (outerSlot h₀) (contractiveRecurrence α R_in u_in (innerSlot h₀) L) := by
  induction L with
  | zero =>
    simp [factoredContractiveRecurrence, contractiveRecurrence, concat_outer_inner]
  | succ L ih =>
    simp only [factoredContractiveRecurrence, contractiveRecurrence, ih,
      blockDiagMat_mulVec_concat, Matrix.one_mulVec, Matrix.smul_mulVec, concatVec_add, add_zero]

private lemma relChain_innerSlotLift {Tok : Type*} {D_out D_in : ℕ}
    (Q_in : Tok → Matrix (Fin D_in) (Fin D_in) ℝ) (w : List Tok) :
    relChain (fun a => innerSlotLift (D_out := D_out) (Q_in a)) w
      = innerSlotLift (D_out := D_out) (relChain Q_in w) := by
  induction w with
  | nil =>
    simp [relChain, innerSlotLift, blockDiagMat_one]
  | cons a rest ih =>
    rw [relChain, relChain, ih]
    unfold innerSlotLift
    rw [blockDiagMat_mul, Matrix.one_mul]

private lemma euclidNorm_mulVec_le_frob {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    euclidNorm (M *ᵥ v) ≤ Real.sqrt (PlatonicProcrustes.frobSq M) * euclidNorm v := by
  have hsq : dotProduct (M *ᵥ v) (M *ᵥ v) ≤ PlatonicProcrustes.frobSq M * dotProduct v v := by
    unfold dotProduct PlatonicProcrustes.frobSq
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun i _ => ?_
    have hcs := dotProduct_cauchy_schwarz_sq (fun j => M i j) v
    have hrow : (M *ᵥ v) i * (M *ᵥ v) i = (dotProduct (fun j => M i j) v) ^ 2 := by
      simp [Matrix.mulVec, dotProduct, sq]
    have hrow_sq : dotProduct (fun j => M i j) (fun j => M i j) = ∑ j : Fin D, (M i j) ^ 2 := by
      simp [dotProduct, sq]
    rw [hrow, ← hrow_sq]
    exact hcs
  have hf_nn : 0 ≤ PlatonicProcrustes.frobSq M :=
    Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _
  calc euclidNorm (M *ᵥ v)
      = Real.sqrt (dotProduct (M *ᵥ v) (M *ᵥ v)) := rfl
    _ ≤ Real.sqrt (PlatonicProcrustes.frobSq M * dotProduct v v) := Real.sqrt_le_sqrt hsq
    _ = Real.sqrt (PlatonicProcrustes.frobSq M) * Real.sqrt (dotProduct v v) := Real.sqrt_mul hf_nn _
    _ = Real.sqrt (PlatonicProcrustes.frobSq M) * euclidNorm v := rfl

private lemma matChain_isOrthogonal {D : ℕ} {Q : ℕ → Matrix (Fin D) (Fin D) ℝ} {K : ℕ}
    (hQ : ∀ k < K, IsOrthogonal (Q k)) :
    IsOrthogonal (matChain Q K) := by
  induction K with
  | zero => exact isOrthogonal_one
  | succ K ih =>
    have hprev := ih (fun k hk => hQ k (by omega))
    exact isOrthogonal_mul (hQ K (by omega)) hprev

private lemma matChain_scalar_one {D : ℕ} (c : ℝ) (K : ℕ) :
    matChain (fun _ => c • (1 : Matrix (Fin D) (Fin D) ℝ)) K = (c ^ K) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
  induction K with
  | zero => simp [matChain]
  | succ K ih =>
    simp only [matChain, ih, Matrix.mul_smul, Matrix.mul_one, smul_smul, pow_succ]

private lemma bernoulli_strict_gt {ε : ℝ} (hε : 0 < ε) :
    ∀ K : ℕ, 2 ≤ K → (K : ℝ) * ε < (1 + ε) ^ K - 1 := by
  intro K hK
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hK
  induction m with
  | zero =>
    simp only [add_zero, Nat.cast_ofNat]
    nlinarith [sq_pos_of_pos hε]
  | succ m ih =>
    have hstep := ih (by omega)
    have hcast : ((2 + (m + 1) : ℕ) : ℝ) = ((2 + m : ℕ) : ℝ) + 1 := by push_cast; ring
    rw [hcast, show 2 + (m + 1) = (2 + m) + 1 by omega, pow_succ]
    have hpow_gt : 1 < (1 + ε) ^ (2 + m) := by
      have hm_pos : (0 : ℝ) < ((2 + m : ℕ) : ℝ) * ε := mul_pos (by positivity) hε
      linarith
    nlinarith

/-- **THEOREM 3 (MULTI-STEP DEPTH-ATTENUATION OBSTRUCTION, SUBSPACE-FACTORED ISOMETRIC MULTI-SLOT
DEPTH INVARIANCE ON `MotherPrimitive`, AND TELESCOPING LINEAR ISOMETRIC ERROR STABILITY).**
1. **(a) Single-vector contractive depth-decay obstruction:**
   under `h_{t+1} = α • (R_t *ᵥ h_t) + u_t` (`0 < α < 1`, orthogonal `R_t`, `‖u_t‖ ≤ M`),
   proves exact signal/interference split, exponential outer-signal decay `α^L * euclidNorm h₀`,
   cumulative interference envelope `M * (1 - α^L) / (1 - α)`, exact iff depth-horizon criterion,
   guaranteed finite `L_max`, and exact constant-aligned attainment where interference strictly
   dominates outer signal for all `L ≥ L_max`;
2. **(b1) Subspace-factored block-orthogonal multi-slot depth invariance (`.rooted` via
   `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   for ANY orthogonal inner-clause family `Q_in : Tok → O(D_in)` lifted via
   `innerSlotLift (Q_in a) = blockDiagMat 1 (Q_in a)` and ANY arbitrary-depth word `w : List Tok`,
   proves exact associative folding `relChain (innerSlotLift ∘ Q_in) w = innerSlotLift (relChain Q_in w)`,
   ZERO depth attenuation on outer-slot state, outer inner-product margins, outer Euclidean margins,
   and `MotherPrimitive.motherEnergy` outer-slot bonds, while evolving the inner slot isometrically;
3. **(b2) Like-for-like subspace-factored contractive-inner recurrence with additive inner interference:**
   under `factoredContractiveRecurrence α R_in u_in h₀ L` (`h_{t+1} = blockDiagMat 1 (α • R_in t) *ᵥ h_t + concatVec 0 (u_in t)`
   with the exact Part (a) hypotheses `0 < α < 1`, orthogonal `R_in t`, `‖u_in t‖ ≤ M`), proves for every
   depth `L`: outer-slot state, outer inner-product/Euclidean margins, and `MotherPrimitive.motherEnergy`
   outer-slot bonds are preserved identically (`0` attenuation), while the inner slot equals
   `contractiveRecurrence α R_in u_in (innerSlot h₀) L` with its exact Part (a) signal+interference split,
   exponential signal norm `α^L * euclidNorm (innerSlot h₀)`, and interference ceiling `M * (1 - α^L) / (1 - α)`;
4. **(c) Telescoping linear isometric `K`-step error stability vs. exponential non-orthogonal blowup:**
   proves Frobenius-to-operator bound, exact `O(K ε)` linear error bound
   `euclidNorm ((matChain Qhat K - matChain Q K) *ᵥ v) ≤ K * ε * euclidNorm v` for orthogonal
   `Q, Qhat ∈ O(D)`, and sharp exponential blowup `((1 + ε)^K - 1) * euclidNorm v > K * ε * euclidNorm v`
   for non-orthogonal `(1 + ε) • 1` at every `K ≥ 2`. -/
theorem multistep_depth_attenuation_and_subspace_factored_stability :
    -- (a) Contractive depth-decay obstruction & finite horizon
    (∀ {D : ℕ} (α M : ℝ) (R : ℕ → Matrix (Fin D) (Fin D) ℝ)
      (u : ℕ → Fin D → ℝ) (h₀ : Fin D → ℝ),
      0 < α → α < 1 → (∀ t, IsOrthogonal (R t)) → (∀ t, euclidNorm (u t) ≤ M) →
      (∀ L : ℕ,
        contractiveRecurrence α R u h₀ L = contractiveSignal α R h₀ L + contractiveInterference α R u L ∧
        euclidNorm (contractiveSignal α R h₀ L) = α ^ L * euclidNorm h₀ ∧
        euclidNorm (contractiveInterference α R u L) ≤ M * (1 - α ^ L) / (1 - α)) ∧
      (0 < M → 0 < euclidNorm h₀ →
        (∀ L : ℕ,
          α ^ L * euclidNorm h₀ < M * (1 - α ^ L) / (1 - α) ↔
            α ^ L < M / (M + (1 - α) * euclidNorm h₀)) ∧
        ∃ L_max : ℕ, ∀ L : ℕ, L_max ≤ L →
          α ^ L * euclidNorm h₀ < M * (1 - α ^ L) / (1 - α) ∧
          ∀ e : Fin D → ℝ, dotProduct e e = 1 →
            euclidNorm (contractiveSignal α (fun _ => 1) h₀ L)
              < euclidNorm (contractiveInterference α (fun _ => 1) (fun _ => M • e) L))) ∧
    -- (b) Subspace-factored block-orthogonal multi-slot depth invariance (MotherPrimitive rooted)
    (∀ {Tok : Type} {D_out D_in : ℕ}
      (Q_in : Tok → Matrix (Fin D_in) (Fin D_in) ℝ),
      (∀ a : Tok, IsOrthogonal (Q_in a)) →
      ∀ (w : List Tok) (v : Fin (D_out + D_in) → ℝ),
      let R_super := relChain Q_in w
      let M_w := relChain (fun a => innerSlotLift (D_out := D_out) (Q_in a)) w
      IsOrthogonal R_super ∧
      IsOrthogonal M_w ∧
      M_w = innerSlotLift (D_out := D_out) R_super ∧
      outerSlot (M_w *ᵥ v) = outerSlot v ∧
      innerSlot (M_w *ᵥ v) = R_super *ᵥ innerSlot v ∧
      euclidNorm (innerSlot (M_w *ᵥ v)) = euclidNorm (innerSlot v) ∧
      euclidNorm (M_w *ᵥ v) = euclidNorm v ∧
      (∀ c₁ c₂ : Fin D_out → ℝ,
        dotProduct c₁ (outerSlot (M_w *ᵥ v)) - dotProduct c₂ (outerSlot (M_w *ᵥ v))
          = dotProduct c₁ (outerSlot v) - dotProduct c₂ (outerSlot v) ∧
        euclidNorm (outerSlot (M_w *ᵥ v) - c₂) - euclidNorm (outerSlot (M_w *ᵥ v) - c₁)
          = euclidNorm (outerSlot v - c₂) - euclidNorm (outerSlot v - c₁)) ∧
      (∀ p_out : Fin D_out → ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
              embedRectToComplex (colVec v)]
          = motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ))
              ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
                embedRectToComplex (colVec v)] ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
              embedRectToComplex (colVec v)]
          = -dotProduct p_out (outerSlot v)) ∧
      (∀ p_in : Fin D_in → ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
            ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) p_in)),
              embedRectToComplex (colVec v)]
          = -dotProduct p_in (R_super *ᵥ innerSlot v))) ∧
    -- (b2) Like-for-like subspace-factored contractive-inner recurrence with additive interference
    (∀ {D_out D_in : ℕ} (α M : ℝ)
      (R_in : ℕ → Matrix (Fin D_in) (Fin D_in) ℝ)
      (u_in : ℕ → Fin D_in → ℝ) (h₀ : Fin (D_out + D_in) → ℝ),
      0 < α → α < 1 → (∀ t, IsOrthogonal (R_in t)) → (∀ t, euclidNorm (u_in t) ≤ M) →
      ∀ L : ℕ,
        let h_L := factoredContractiveRecurrence α R_in u_in h₀ L
        outerSlot h_L = outerSlot h₀ ∧
        innerSlot h_L = contractiveRecurrence α R_in u_in (innerSlot h₀) L ∧
        innerSlot h_L = contractiveSignal α R_in (innerSlot h₀) L + contractiveInterference α R_in u_in L ∧
        euclidNorm (contractiveSignal α R_in (innerSlot h₀) L) = α ^ L * euclidNorm (innerSlot h₀) ∧
        euclidNorm (contractiveInterference α R_in u_in L) ≤ M * (1 - α ^ L) / (1 - α) ∧
        (∀ c₁ c₂ : Fin D_out → ℝ,
          dotProduct c₁ (outerSlot h_L) - dotProduct c₂ (outerSlot h_L)
            = dotProduct c₁ (outerSlot h₀) - dotProduct c₂ (outerSlot h₀) ∧
          euclidNorm (outerSlot h_L - c₂) - euclidNorm (outerSlot h_L - c₁)
            = euclidNorm (outerSlot h₀ - c₂) - euclidNorm (outerSlot h₀ - c₁)) ∧
        (∀ p_out : Fin D_out → ℝ,
          motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ))
              ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
                embedRectToComplex (colVec h_L)]
            = -dotProduct p_out (outerSlot h₀))) ∧
    -- (c1) Telescoping linear isometric K-step error stability (operator & Frobenius forms)
    (∀ {D : ℕ} (K : ℕ) (ε : ℝ) (Q Qhat : ℕ → Matrix (Fin D) (Fin D) ℝ),
      (∀ k < K, IsOrthogonal (Q k) ∧ IsOrthogonal (Qhat k)) →
      (∀ k < K, ∀ w : Fin D → ℝ, euclidNorm ((Qhat k - Q k) *ᵥ w) ≤ ε * euclidNorm w) →
      ∀ v : Fin D → ℝ,
        euclidNorm ((matChain Qhat K - matChain Q K) *ᵥ v) ≤ (K : ℝ) * ε * euclidNorm v) ∧
    (∀ {D : ℕ} (K : ℕ) (ε : ℝ) (Q Qhat : ℕ → Matrix (Fin D) (Fin D) ℝ),
      (∀ k < K, IsOrthogonal (Q k) ∧ IsOrthogonal (Qhat k)) →
      (∀ k < K, Real.sqrt (PlatonicProcrustes.frobSq (Qhat k - Q k)) ≤ ε) →
      ∀ v : Fin D → ℝ,
        euclidNorm ((matChain Qhat K - matChain Q K) *ᵥ v) ≤ (K : ℝ) * ε * euclidNorm v) ∧
    -- (c2) Sharp non-orthogonal exponential blowup contrast
    (∀ {D : ℕ} (ε : ℝ), 0 < ε →
      let Q_id : ℕ → Matrix (Fin D) (Fin D) ℝ := fun _ => 1
      let A_exp : ℕ → Matrix (Fin D) (Fin D) ℝ := fun _ => (1 + ε) • 1
      (∀ k (w : Fin D → ℝ), euclidNorm ((A_exp k - Q_id k) *ᵥ w) = ε * euclidNorm w) ∧
      (∀ (K : ℕ) (v : Fin D → ℝ),
        euclidNorm ((matChain A_exp K - matChain Q_id K) *ᵥ v) = ((1 + ε) ^ K - 1) * euclidNorm v) ∧
      (∀ (K : ℕ) (v : Fin D → ℝ), 2 ≤ K → v ≠ 0 →
        (K : ℝ) * ε * euclidNorm v < euclidNorm ((matChain A_exp K - matChain Q_id K) *ᵥ v)) ∧
      Filter.Tendsto (fun K : ℕ => (1 + ε) ^ K - 1) Filter.atTop Filter.atTop) := by
  have hpart_c1 : ∀ {D : ℕ} (K : ℕ) (ε : ℝ) (Q Qhat : ℕ → Matrix (Fin D) (Fin D) ℝ),
      (∀ k < K, IsOrthogonal (Q k) ∧ IsOrthogonal (Qhat k)) →
      (∀ k < K, ∀ w : Fin D → ℝ, euclidNorm ((Qhat k - Q k) *ᵥ w) ≤ ε * euclidNorm w) →
      ∀ v : Fin D → ℝ,
        euclidNorm ((matChain Qhat K - matChain Q K) *ᵥ v) ≤ (K : ℝ) * ε * euclidNorm v := by
    intro D K ε Q Qhat hQ hstep v
    induction K with
    | zero =>
      simp [matChain, euclidNorm_zero]
    | succ K ih =>
      have hprev := ih (fun k hk => hQ k (by omega)) (fun k hk => hstep k (by omega))
      have hQK_orth : IsOrthogonal (matChain Q K) :=
        matChain_isOrthogonal (fun k hk => (hQ k (by omega)).1)
      have hQhatK : IsOrthogonal (Qhat K) := (hQ K (by omega)).2
      have hsplit : (matChain Qhat (K + 1) - matChain Q (K + 1)) *ᵥ v
          = Qhat K *ᵥ ((matChain Qhat K - matChain Q K) *ᵥ v)
            + (Qhat K - Q K) *ᵥ (matChain Q K *ᵥ v) := by
        ext i
        simp only [matChain, Matrix.sub_mulVec, Matrix.mulVec_mulVec, Matrix.mulVec_sub,
          Matrix.sub_mul, Pi.add_apply, Pi.sub_apply]
        ring
      calc euclidNorm ((matChain Qhat (K + 1) - matChain Q (K + 1)) *ᵥ v)
          = euclidNorm (Qhat K *ᵥ ((matChain Qhat K - matChain Q K) *ᵥ v)
              + (Qhat K - Q K) *ᵥ (matChain Q K *ᵥ v)) := by rw [hsplit]
        _ ≤ euclidNorm (Qhat K *ᵥ ((matChain Qhat K - matChain Q K) *ᵥ v))
              + euclidNorm ((Qhat K - Q K) *ᵥ (matChain Q K *ᵥ v)) := euclidNorm_add_le _ _
        _ = euclidNorm ((matChain Qhat K - matChain Q K) *ᵥ v)
              + euclidNorm ((Qhat K - Q K) *ᵥ (matChain Q K *ᵥ v)) := by
            rw [orth_preserves_euclidNorm hQhatK.1]
        _ ≤ (K : ℝ) * ε * euclidNorm v + ε * euclidNorm (matChain Q K *ᵥ v) :=
            add_le_add hprev (hstep K (by omega) _)
        _ = (K : ℝ) * ε * euclidNorm v + ε * euclidNorm v := by
            rw [orth_preserves_euclidNorm hQK_orth.1]
        _ = ((K + 1 : ℕ) : ℝ) * ε * euclidNorm v := by push_cast; ring
  refine ⟨?_, ?_, ?_, hpart_c1, ?_, ?_⟩
  · -- (a) Contractive depth-decay obstruction
    intro D α M R u h₀ hα0 hα1 hR hu
    have h1α : 0 < 1 - α := by linarith
    refine ⟨fun L => ⟨contractiveRecurrence_split α R u h₀ L,
      contractiveSignal_norm (le_of_lt hα0) hR h₀ L,
      contractiveInterference_norm_le hα0 hα1 hR hu L⟩, ?_⟩
    intro hM_pos hh₀_pos
    have hden_pos : 0 < M + (1 - α) * euclidNorm h₀ := by nlinarith
    have hiff : ∀ L : ℕ,
        α ^ L * euclidNorm h₀ < M * (1 - α ^ L) / (1 - α) ↔
          α ^ L < M / (M + (1 - α) * euclidNorm h₀) := by
      intro L
      rw [lt_div_iff₀ h1α, lt_div_iff₀ hden_pos]
      constructor <;> intro h <;> nlinarith
    refine ⟨hiff, ?_⟩
    have hthr_pos : 0 < M / (M + (1 - α) * euclidNorm h₀) := div_pos hM_pos hden_pos
    have htend : Filter.Tendsto (fun L : ℕ => α ^ L) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (le_of_lt hα0) hα1
    have hev : ∀ᶠ L : ℕ in Filter.atTop, α ^ L < M / (M + (1 - α) * euclidNorm h₀) :=
      htend.eventually (Iio_mem_nhds hthr_pos)
    rw [Filter.eventually_atTop] at hev
    obtain ⟨L_max, hL_max⟩ := hev
    refine ⟨L_max, fun L hL => ?_⟩
    have hlt := (hiff L).mpr (hL_max L hL)
    refine ⟨hlt, fun e he => ?_⟩
    have hsig_id : euclidNorm (contractiveSignal α (fun _ => 1) h₀ L) = α ^ L * euclidNorm h₀ :=
      contractiveSignal_norm (le_of_lt hα0) (fun _ => isOrthogonal_one) h₀ L
    have hint_id : euclidNorm (contractiveInterference α (fun _ => 1) (fun _ => M • e) L)
        = M * (1 - α ^ L) / (1 - α) := by
      rw [contractiveInterference_const_id (ne_of_lt hα1) e L, euclidNorm_smul]
      have hpow_le : α ^ L ≤ 1 := pow_le_one₀ (le_of_lt hα0) (le_of_lt hα1)
      have hcoeff_nn : 0 ≤ M * (1 - α ^ L) / (1 - α) :=
        div_nonneg (mul_nonneg (le_of_lt hM_pos) (by linarith)) (le_of_lt h1α)
      have he_norm : euclidNorm e = 1 := by unfold euclidNorm; rw [he, Real.sqrt_one]
      rw [abs_of_nonneg hcoeff_nn, he_norm, mul_one]
    rw [hsig_id, hint_id]
    exact hlt
  · -- (b) Subspace-factored block-orthogonal depth invariance (MotherPrimitive rooted)
    intro Tok D_out D_in Q_in hQin w v
    dsimp only
    set R_super := relChain Q_in w
    set M_w := relChain (fun a => innerSlotLift (D_out := D_out) (Q_in a)) w
    have hR_orth : IsOrthogonal R_super := by
      rw [isOrthogonal_iff_transpose_mul_self]
      exact relChain_orth Q_in (fun a => (hQin a).1) w
    have hMw_eq : M_w = innerSlotLift (D_out := D_out) R_super :=
      relChain_innerSlotLift Q_in w
    have hMw_orth : IsOrthogonal M_w := by
      rw [hMw_eq]
      exact blockDiagMat_isOrthogonal isOrthogonal_one hR_orth
    have hMw_v : M_w *ᵥ v = concatVec (outerSlot v) (R_super *ᵥ innerSlot v) := by
      conv_lhs => rw [hMw_eq, ← concat_outer_inner v]
      unfold innerSlotLift
      rw [blockDiagMat_mulVec_concat, Matrix.one_mulVec]
    have houter : outerSlot (M_w *ᵥ v) = outerSlot v := by
      rw [hMw_v, outerSlot_concat]
    have hinner : innerSlot (M_w *ᵥ v) = R_super *ᵥ innerSlot v := by
      rw [hMw_v, innerSlot_concat]
    have hinner_norm : euclidNorm (innerSlot (M_w *ᵥ v)) = euclidNorm (innerSlot v) := by
      rw [hinner, orth_preserves_euclidNorm hR_orth.1]
    have htot_norm : euclidNorm (M_w *ᵥ v) = euclidNorm v :=
      orth_preserves_euclidNorm hMw_orth.1 v
    have hmargins : ∀ c₁ c₂ : Fin D_out → ℝ,
        dotProduct c₁ (outerSlot (M_w *ᵥ v)) - dotProduct c₂ (outerSlot (M_w *ᵥ v))
          = dotProduct c₁ (outerSlot v) - dotProduct c₂ (outerSlot v) ∧
        euclidNorm (outerSlot (M_w *ᵥ v) - c₂) - euclidNorm (outerSlot (M_w *ᵥ v) - c₁)
          = euclidNorm (outerSlot v - c₂) - euclidNorm (outerSlot v - c₁) := by
      intro c₁ c₂; rw [houter]; exact ⟨rfl, rfl⟩
    have hmother_out : ∀ p_out : Fin D_out → ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
              embedRectToComplex (colVec v)]
          = motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ))
              ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
                embedRectToComplex (colVec v)] ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
              embedRectToComplex (colVec v)]
          = -dotProduct p_out (outerSlot v) := by
      intro p_out
      rw [motherEnergy_colVec_eq, motherEnergy_colVec_eq, Matrix.one_mulVec, hMw_v]
      have h1 : dotProduct (concatVec p_out (0 : Fin D_in → ℝ))
          (concatVec (outerSlot v) (R_super *ᵥ innerSlot v)) = dotProduct p_out (outerSlot v) := by
        rw [dotProduct_concat, zero_dotProduct, add_zero]
      have h2 : dotProduct (concatVec p_out (0 : Fin D_in → ℝ)) v
          = dotProduct p_out (outerSlot v) := by
        conv_lhs => rw [← concat_outer_inner v]
        rw [dotProduct_concat, zero_dotProduct, add_zero]
      rw [h1, h2]
      exact ⟨rfl, rfl⟩
    have hmother_in : ∀ p_in : Fin D_in → ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
            ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) p_in)),
              embedRectToComplex (colVec v)]
          = -dotProduct p_in (R_super *ᵥ innerSlot v) := by
      intro p_in
      rw [motherEnergy_colVec_eq, hMw_v, dotProduct_concat, zero_dotProduct, zero_add]
    exact ⟨hR_orth, hMw_orth, hMw_eq, houter, hinner, hinner_norm, htot_norm,
      hmargins, hmother_out, hmother_in⟩
  · -- (b2) Like-for-like subspace-factored contractive-inner recurrence with additive interference
    intro D_out D_in α M R_in u_in h₀ hα0 hα1 hRin huin L
    dsimp only
    have hslots := factoredContractiveRecurrence_slots α R_in u_in h₀ L
    have hout : outerSlot (factoredContractiveRecurrence α R_in u_in h₀ L) = outerSlot h₀ := by
      rw [hslots, outerSlot_concat]
    have hin : innerSlot (factoredContractiveRecurrence α R_in u_in h₀ L)
        = contractiveRecurrence α R_in u_in (innerSlot h₀) L := by
      rw [hslots, innerSlot_concat]
    have hsplit : innerSlot (factoredContractiveRecurrence α R_in u_in h₀ L)
        = contractiveSignal α R_in (innerSlot h₀) L + contractiveInterference α R_in u_in L :=
      hin.trans (contractiveRecurrence_split α R_in u_in (innerSlot h₀) L)
    have hsig : euclidNorm (contractiveSignal α R_in (innerSlot h₀) L)
        = α ^ L * euclidNorm (innerSlot h₀) :=
      contractiveSignal_norm (le_of_lt hα0) hRin (innerSlot h₀) L
    have hint : euclidNorm (contractiveInterference α R_in u_in L)
        ≤ M * (1 - α ^ L) / (1 - α) :=
      contractiveInterference_norm_le hα0 hα1 hRin huin L
    have hmarg : ∀ c₁ c₂ : Fin D_out → ℝ,
        dotProduct c₁ (outerSlot (factoredContractiveRecurrence α R_in u_in h₀ L))
          - dotProduct c₂ (outerSlot (factoredContractiveRecurrence α R_in u_in h₀ L))
          = dotProduct c₁ (outerSlot h₀) - dotProduct c₂ (outerSlot h₀) ∧
        euclidNorm (outerSlot (factoredContractiveRecurrence α R_in u_in h₀ L) - c₂)
          - euclidNorm (outerSlot (factoredContractiveRecurrence α R_in u_in h₀ L) - c₁)
          = euclidNorm (outerSlot h₀ - c₂) - euclidNorm (outerSlot h₀ - c₁) := by
      intro c₁ c₂; rw [hout]; exact ⟨rfl, rfl⟩
    have hmother : ∀ p_out : Fin D_out → ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ))
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
              embedRectToComplex (colVec (factoredContractiveRecurrence α R_in u_in h₀ L))]
          = -dotProduct p_out (outerSlot h₀) := by
      intro p_out
      rw [motherEnergy_colVec_eq, Matrix.one_mulVec, hslots, dotProduct_concat,
        zero_dotProduct, add_zero]
    exact ⟨hout, hin, hsplit, hsig, hint, hmarg, hmother⟩
  · -- (c1-Frobenius corollary)
    intro D K ε Q Qhat hQ hfrob v
    exact hpart_c1 K ε Q Qhat hQ (fun k hk w =>
      le_trans (euclidNorm_mulVec_le_frob (Qhat k - Q k) w)
        (mul_le_mul_of_nonneg_right (hfrob k hk) (euclidNorm_nonneg w))) v
  · -- (c2) Sharp non-orthogonal exponential blowup contrast
    intro D ε hε
    dsimp only
    set Q_id : ℕ → Matrix (Fin D) (Fin D) ℝ := fun _ => 1
    set A_exp : ℕ → Matrix (Fin D) (Fin D) ℝ := fun _ => (1 + ε) • 1
    have hstep_exact : ∀ k (w : Fin D → ℝ), euclidNorm ((A_exp k - Q_id k) *ᵥ w) = ε * euclidNorm w := by
      intro k w
      have hsub : (A_exp k - Q_id k) *ᵥ w = ε • w := by
        dsimp only [A_exp, Q_id]
        rw [Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec]
        ext i; simp; ring
      rw [hsub, euclidNorm_smul, abs_of_pos hε]
    have hchain_exact : ∀ (K : ℕ) (v : Fin D → ℝ),
        euclidNorm ((matChain A_exp K - matChain Q_id K) *ᵥ v) = ((1 + ε) ^ K - 1) * euclidNorm v := by
      intro K v
      have hA : matChain A_exp K = ((1 + ε) ^ K) • (1 : Matrix (Fin D) (Fin D) ℝ) :=
        matChain_scalar_one (1 + ε) K
      have hQ : matChain Q_id K = (1 : Matrix (Fin D) (Fin D) ℝ) := by
        have h := matChain_scalar_one (D := D) 1 K
        simpa [Q_id] using h
      have hsub : (matChain A_exp K - matChain Q_id K) *ᵥ v = ((1 + ε) ^ K - 1) • v := by
        rw [hA, hQ, Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, sub_smul, one_smul]
      have hge1 : 1 ≤ (1 + ε) ^ K := one_le_pow₀ (by linarith)
      rw [hsub, euclidNorm_smul, abs_of_nonneg (by linarith)]
    have hstrict : ∀ (K : ℕ) (v : Fin D → ℝ), 2 ≤ K → v ≠ 0 →
        (K : ℝ) * ε * euclidNorm v < euclidNorm ((matChain A_exp K - matChain Q_id K) *ᵥ v) := by
      intro K v hK hv
      rw [hchain_exact K v]
      have hv_pos : 0 < euclidNorm v := (euclidNorm_pos_iff v).mpr hv
      exact mul_lt_mul_of_pos_right (bernoulli_strict_gt hε K hK) hv_pos
    have htend : Filter.Tendsto (fun K : ℕ => (1 + ε) ^ K - 1) Filter.atTop Filter.atTop := by
      have h1 : Filter.Tendsto (fun K : ℕ => (1 + ε) ^ K) Filter.atTop Filter.atTop :=
        tendsto_pow_atTop_atTop_of_one_lt (by linarith)
      exact Filter.tendsto_atTop_add_const_right Filter.atTop (-1 : ℝ) h1
    exact ⟨hstep_exact, hchain_exact, hstrict, htend⟩

end MultistepDepthAndSubspaceFactoredStability

/-! ============================================================================
    SECTION 4 — ORIGIN-ANCHORED REFLECTION OBSTRUCTION & AFFINE FIBER INVOLUTION
    ============================================================================ -/

section OriginReflectionAndAffineInvolution

/-- Origin-anchored Householder reflection matrix `R_q = I - 2 q qᵀ`. -/
def householderMat {D : ℕ} (q : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  1 - (2 : ℝ) • Matrix.vecMulVec q q

/-- Midpoint of an antonym pair `(a, b)`: `m = (a + b) / 2`. -/
noncomputable def pairMidpoint {D : ℕ} (a b : Fin D → ℝ) : Fin D → ℝ :=
  (1 / 2 : ℝ) • (a + b)

/-- Half-difference of an antonym pair `(a, b)`: `d = (a - b) / 2`. -/
noncomputable def pairHalfDiff {D : ℕ} (a b : Fin D → ℝ) : Fin D → ℝ :=
  (1 / 2 : ℝ) • (a - b)

/-- Orthogonal projector predicate `Pᵀ = P ∧ P * P = P`. -/
def IsOrthProjector {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) : Prop :=
  Pᵀ = P ∧ P * P = P

/-- Affine fiber-localized midpoint-centered involution `x ↦ m + (x - m) - 2 P (x - m)`. -/
def affineReflect {D : ℕ} (m : Fin D → ℝ) (P : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) : Fin D → ℝ :=
  m + (x - m) - (2 : ℝ) • (P *ᵥ (x - m))

/-- Rank-`k` orthogonal polarity-fiber projector `∑ᵢ eᵢ eᵢᵀ` built from orthonormal axes `e`. -/
def fiberProjector {k D : ℕ} (e : Fin k → Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  ∑ i : Fin k, Matrix.vecMulVec (e i) (e i)

private lemma householderMat_props {D : ℕ} {q : Fin D → ℝ} (hq : dotProduct q q = 1) :
    (householderMat q)ᵀ = householderMat q ∧
    householderMat q * householderMat q = 1 ∧
    IsOrthogonal (householderMat q) ∧
    (householderMat q).det = -1 ∧
    ∀ x : Fin D → ℝ, householderMat q *ᵥ x = x - (2 * dotProduct q x) • q := by
  have hsym : (householderMat q)ᵀ = householderMat q := by
    ext i j
    simp [householderMat, Matrix.transpose_apply, Matrix.one_apply, Matrix.vecMulVec_apply,
      eq_comm, mul_comm]
  have hinv : householderMat q * householderMat q = 1 := by
    unfold householderMat
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
      Matrix.smul_mul, Matrix.mul_smul, vecMulVec_mul_vecMulVec_apply, hq, one_smul]
    ext i j
    simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  have horth : IsOrthogonal (householderMat q) :=
    ⟨by rw [hsym]; exact hinv, by rw [hsym]; exact hinv⟩
  have hdet : (householderMat q).det = -1 := by
    let A : Matrix (Fin D) (Fin 1) ℝ := Matrix.of fun i _ => (-2 : ℝ) * q i
    let B : Matrix (Fin 1) (Fin D) ℝ := Matrix.of fun _ j => q j
    have hAB : 1 + A * B = householderMat q := by
      ext i j
      simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_one, A, B, Matrix.of_apply,
        householderMat, Matrix.sub_apply, Matrix.smul_apply, Matrix.vecMulVec_apply, smul_eq_mul]
      ring
    have hBA : 1 + B * A = Matrix.of fun _ _ => (-1 : ℝ) := by
      ext i j
      simp only [Matrix.add_apply, Matrix.one_apply, Matrix.mul_apply, A, B, Matrix.of_apply]
      have hi : i = j := Subsingleton.elim i j
      subst hi
      simp only [↓reduceIte]
      have hsum : ∑ k : Fin D, q k * (-2 * q k) = -2 * dotProduct q q := by
        unfold dotProduct
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun k _ => by ring
      rw [hsum, hq]
      ring
    rw [← hAB, Matrix.det_one_add_mul_comm A B, hBA, Matrix.det_fin_one]
    simp
  have hmulv : ∀ x : Fin D → ℝ, householderMat q *ᵥ x = x - (2 * dotProduct q x) • q := by
    intro x
    unfold householderMat
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, vecMulVec_mulVec_apply, smul_smul]
  exact ⟨hsym, hinv, horth, hdet, hmulv⟩

private lemma bessel_orthogonal_equal_norm {k D : ℕ} {s : ℝ} (hs_nn : 0 ≤ s)
    {d : Fin k → Fin D → ℝ} (hd_orth : ∀ i j : Fin k, i ≠ j → dotProduct (d i) (d j) = 0)
    (hd_norm : ∀ i : Fin k, dotProduct (d i) (d i) = s)
    {q : Fin D → ℝ} (hq : dotProduct q q = 1) :
    ∑ i : Fin k, (dotProduct (d i) q) ^ 2 ≤ s := by
  by_cases hs0 : s = 0
  · subst hs0
    have hall : ∀ i : Fin k, dotProduct (d i) q = 0 := by
      intro i
      have hdi0 : d i = 0 := (dotProduct_self_eq_zero_iff _).mp (hd_norm i)
      simp [hdi0]
    simp [hall]
  · have hs_pos : 0 < s := lt_of_le_of_ne hs_nn (Ne.symm hs0)
    let r : Fin D → ℝ := q - ∑ i : Fin k, ((dotProduct (d i) q) / s) • d i
    have hr_nn : 0 ≤ dotProduct r r := dotProduct_self_nonneg r
    have hsum_dot : dotProduct (∑ i : Fin k, ((dotProduct (d i) q) / s) • d i)
        (∑ j : Fin k, ((dotProduct (d j) q) / s) • d j)
        = (∑ i : Fin k, (dotProduct (d i) q) ^ 2) / s := by
      rw [sum_dotProduct]
      have hpt : ∀ i : Fin k,
          dotProduct (((dotProduct (d i) q) / s) • d i)
            (∑ j : Fin k, ((dotProduct (d j) q) / s) • d j)
          = (dotProduct (d i) q) ^ 2 / s := by
        intro i
        rw [dotProduct_sum, Finset.sum_eq_single i]
        · rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, hd_norm i]
          field_simp [hs_pos.ne']
        · intro j _ hji
          rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, hd_orth i j hji.symm]
          ring
        · intro hm; exact absurd (Finset.mem_univ i) hm
      simp_rw [hpt, ← Finset.sum_div]
    have hcross : dotProduct q (∑ i : Fin k, ((dotProduct (d i) q) / s) • d i)
        = (∑ i : Fin k, (dotProduct (d i) q) ^ 2) / s := by
      rw [dotProduct_sum]
      have hpt : ∀ i : Fin k,
          dotProduct q (((dotProduct (d i) q) / s) • d i) = (dotProduct (d i) q) ^ 2 / s := by
        intro i
        rw [dotProduct_smul, smul_eq_mul, dotProduct_comm q (d i)]
        ring
      simp_rw [hpt, ← Finset.sum_div]
    have hexp : dotProduct r r = 1 - (∑ i : Fin k, (dotProduct (d i) q) ^ 2) / s := by
      dsimp only [r]
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, hq, dotProduct_comm _ q, hcross, hsum_dot]
      ring
    rw [hexp] at hr_nn
    have hdiv_le : (∑ i : Fin k, (dotProduct (d i) q) ^ 2) / s ≤ 1 := by linarith
    exact (div_le_one hs_pos).mp hdiv_le

/-- **THEOREM 4 (GLOBAL ORIGIN-ANCHORED HOUSEHOLDER REFLECTION OBSTRUCTION & AFFINE
FIBER-LOCALIZED MIDPOINT-CENTERED INVOLUTION CURE).**
1. **(a) Origin-anchored Householder obstruction & orthogonal multi-domain spectral ceiling:**
   for any unit `q : Fin D → ℝ` (`q ⬝ᵥ q = 1`), `R_q = householderMat q = 1 - 2 q qᵀ`:
   - is symmetric, involutive (`R_q * R_q = 1`), orthogonal (`IsOrthogonal R_q`), and improper (`det R_q = -1`);
   - satisfies the exact bilateral squared-error identity for any pair `(a, b)` with midpoint `m`
     and half-difference `d`:
     `‖R_q *ᵥ a - b‖² - ‖a - b‖² = 4 * ((m ⬝ᵥ q)² - (d ⬝ᵥ q)²)` (and identically for `a ↔ b`),
     yielding exact iff improvement/degradation criteria and the finite cross-domain ensemble sum
     `∑ ‖R_q *ᵥ a_i - b_i‖² - ∑ ‖a_i - b_i‖² = 4 * (∑ (m_i ⬝ᵥ q)² - ∑ (d_i ⬝ᵥ q)²)`;
   - obeys the Bessel `1 / k` multi-domain spectral ceiling across any `k ≥ 1` mutually orthogonal
     equal-norm antonym axes `d_1, ..., d_k`;
2. **(b) Affine fiber-localized midpoint-centered involution cure:**
   for any midpoint `m` and orthogonal projector `P` (`Pᵀ = P ∧ P * P = P`), `affineReflect m P`
   is a global Euclidean isometric involution fixing `m`, swapping every antonym pair `(a, b)` with
   `P *ᵥ d = d` at exact zero error, fixing every orthogonal neutral perturbation `m + n` (`P *ᵥ n = 0`),
   and constructively realized across arbitrary `k` orthonormal polarity axes by `fiberProjector e`,
   breaking the `(1 - 1 / k)` rank-1 residual floor to `0` using `k` affine maps each localized at its
   pair midpoint `m_i`. -/
theorem origin_reflection_obstruction_and_affine_fiber_involution :
    -- (a1) Householder algebra & exact bilateral pair error identity
    (∀ {D : ℕ} (q : Fin D → ℝ), dotProduct q q = 1 →
      let R_q := householderMat q
      R_qᵀ = R_q ∧
      R_q * R_q = 1 ∧
      IsOrthogonal R_q ∧
      R_q.det = -1 ∧
      (∀ a b : Fin D → ℝ,
        let m := pairMidpoint a b
        let d := pairHalfDiff a b
        dotProduct (R_q *ᵥ a - b) (R_q *ᵥ a - b) - dotProduct (a - b) (a - b)
          = 4 * ((dotProduct m q) ^ 2 - (dotProduct d q) ^ 2) ∧
        dotProduct (R_q *ᵥ b - a) (R_q *ᵥ b - a) - dotProduct (b - a) (b - a)
          = 4 * ((dotProduct m q) ^ 2 - (dotProduct d q) ^ 2) ∧
        (R_q *ᵥ a = b ↔ dotProduct m q = 0 ∧ (dotProduct d q) ^ 2 = dotProduct d d) ∧
        (euclidNorm (R_q *ᵥ a - b) < euclidNorm (a - b) ↔ (dotProduct m q) ^ 2 < (dotProduct d q) ^ 2) ∧
        (euclidNorm (a - b) < euclidNorm (R_q *ᵥ a - b) ↔ (dotProduct d q) ^ 2 < (dotProduct m q) ^ 2)) ∧
      -- (a2) Finite cross-domain ensemble sum degradation law
      (∀ {ι : Type} [Fintype ι] (a b : ι → Fin D → ℝ),
        (∑ i : ι, dotProduct (R_q *ᵥ a i - b i) (R_q *ᵥ a i - b i))
          - (∑ i : ι, dotProduct (a i - b i) (a i - b i))
          = 4 * ((∑ i : ι, (dotProduct (pairMidpoint (a i) (b i)) q) ^ 2)
            - (∑ i : ι, (dotProduct (pairHalfDiff (a i) (b i)) q) ^ 2)) ∧
        (∑ i : ι, dotProduct (a i - b i) (a i - b i)
            < ∑ i : ι, dotProduct (R_q *ᵥ a i - b i) (R_q *ᵥ a i - b i) ↔
          ∑ i : ι, (dotProduct (pairHalfDiff (a i) (b i)) q) ^ 2
            < ∑ i : ι, (dotProduct (pairMidpoint (a i) (b i)) q) ^ 2)) ∧
      -- (a3) Orthogonal multi-domain 1/k spectral ceiling & (1 - 1/k) ensemble residual floor
      (∀ {k : ℕ} (s : ℝ) (d : Fin k → Fin D → ℝ),
        0 ≤ s →
        (∀ i j : Fin k, i ≠ j → dotProduct (d i) (d j) = 0) →
        (∀ i : Fin k, dotProduct (d i) (d i) = s) →
        (∑ i : Fin k, (dotProduct (d i) q) ^ 2) ≤ s ∧
        (k : ℝ) * (∑ i : Fin k, (dotProduct (d i) q) ^ 2) ≤ ∑ i : Fin k, dotProduct (d i) (d i) ∧
        (1 ≤ k → 0 < s →
          (∑ i : Fin k, (dotProduct (d i) q) ^ 2) / (∑ i : Fin k, dotProduct (d i) (d i))
            ≤ 1 / (k : ℝ)) ∧
        (∀ a b : Fin k → Fin D → ℝ, (∀ i, pairHalfDiff (a i) (b i) = d i) →
          1 ≤ k →
          (1 - 1 / (k : ℝ)) * (∑ i : Fin k, dotProduct (a i - b i) (a i - b i))
            + 4 * (∑ i : Fin k, (dotProduct (pairMidpoint (a i) (b i)) q) ^ 2)
            ≤ ∑ i : Fin k, dotProduct (R_q *ᵥ a i - b i) (R_q *ᵥ a i - b i)))) ∧
    -- (a4) Sharpness: the 1/k Bessel ceiling is attained at q* = (1 / √s) • d 0
    (∀ {k D : ℕ} (hk : 1 ≤ k) (s : ℝ) (d : Fin k → Fin D → ℝ),
      0 < s →
      (∀ i j : Fin k, i ≠ j → dotProduct (d i) (d j) = 0) →
      (∀ i : Fin k, dotProduct (d i) (d i) = s) →
      let q_star := (1 / Real.sqrt s) • d ⟨0, by omega⟩
      dotProduct q_star q_star = 1 ∧
      ∑ i : Fin k, (dotProduct (d i) q_star) ^ 2 = s ∧
      (∑ i : Fin k, (dotProduct (d i) q_star) ^ 2) / (∑ i : Fin k, dotProduct (d i) (d i))
        = 1 / (k : ℝ)) ∧
    -- (b1) Affine fiber-localized midpoint-centered involution cure
    (∀ {D : ℕ} (m : Fin D → ℝ) (P : Matrix (Fin D) (Fin D) ℝ), IsOrthProjector P →
      (∀ x : Fin D → ℝ, affineReflect m P (affineReflect m P x) = x) ∧
      (∀ x y : Fin D → ℝ,
        euclidNorm (affineReflect m P x - affineReflect m P y) = euclidNorm (x - y)) ∧
      affineReflect m P m = m ∧
      (∀ a b : Fin D → ℝ, pairMidpoint a b = m → P *ᵥ pairHalfDiff a b = pairHalfDiff a b →
        affineReflect m P a = b ∧ affineReflect m P b = a ∧
        ∀ n : Fin D → ℝ, P *ᵥ n = 0 →
          affineReflect m P (a + n) = b + n ∧ affineReflect m P (b + n) = a + n) ∧
      (∀ n : Fin D → ℝ, P *ᵥ n = 0 → affineReflect m P (m + n) = m + n)) ∧
    -- (b2) Constructive rank-k orthogonal polarity-fiber projector breaking the (1 - 1/k) floor to 0
    (∀ {k D : ℕ} (e : Fin k → Fin D → ℝ),
      (∀ i j : Fin k, dotProduct (e i) (e j) = if i = j then 1 else 0) →
      let P := fiberProjector e
      IsOrthProjector P ∧
      (∀ (i : Fin k) (α : ℝ), P *ᵥ (α • e i) = α • e i) ∧
      (∀ n : Fin D → ℝ, (∀ i : Fin k, dotProduct (e i) n = 0) → P *ᵥ n = 0) ∧
      (∀ (a b : Fin k → Fin D → ℝ) (r : Fin k → ℝ),
        (∀ i : Fin k, pairHalfDiff (a i) (b i) = r i • e i) →
        (∀ i : Fin k,
          affineReflect (pairMidpoint (a i) (b i)) P (a i) = b i ∧
          affineReflect (pairMidpoint (a i) (b i)) P (b i) = a i) ∧
        ∑ i : Fin k, dotProduct (affineReflect (pairMidpoint (a i) (b i)) P (a i) - b i)
            (affineReflect (pairMidpoint (a i) (b i)) P (a i) - b i) = 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (a) Origin-anchored Householder obstruction
    intro D q hq
    dsimp only
    have hp := householderMat_props hq
    have hpair_id : ∀ a b : Fin D → ℝ,
        dotProduct (householderMat q *ᵥ a - b) (householderMat q *ᵥ a - b)
          - dotProduct (a - b) (a - b)
          = 4 * ((dotProduct (pairMidpoint a b) q) ^ 2 - (dotProduct (pairHalfDiff a b) q) ^ 2) := by
      intro a b
      rw [hp.2.2.2.2 a]
      have ha_eq : a = pairMidpoint a b + pairHalfDiff a b := by
        ext i; simp [pairMidpoint, pairHalfDiff]; ring
      have hb_eq : b = pairMidpoint a b - pairHalfDiff a b := by
        ext i; simp [pairMidpoint, pairHalfDiff]; ring
      set m := pairMidpoint a b
      set d := pairHalfDiff a b
      have hdiff_ab : a - b = (2 : ℝ) • d := by
        rw [ha_eq, hb_eq]; ext i; simp; ring
      have hRa_b : a - (2 * dotProduct q a) • q - b
          = (2 : ℝ) • d - (2 * (dotProduct m q + dotProduct d q)) • q := by
        rw [ha_eq, hb_eq, dotProduct_add, dotProduct_comm q m, dotProduct_comm q d]
        ext i; simp; ring
      rw [hRa_b, hdiff_ab, dotProduct_sub, sub_dotProduct, sub_dotProduct,
        dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
        dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
        smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        smul_eq_mul, smul_eq_mul, hq, dotProduct_comm q d]
      ring
    refine ⟨hp.1, hp.2.1, hp.2.2.1, hp.2.2.2.1, ?_, ?_, ?_⟩
    · intro a b
      have h1 := hpair_id a b
      have h2 : dotProduct (householderMat q *ᵥ b - a) (householderMat q *ᵥ b - a)
          - dotProduct (b - a) (b - a)
          = 4 * ((dotProduct (pairMidpoint a b) q) ^ 2 - (dotProduct (pairHalfDiff a b) q) ^ 2) := by
        have hba := hpair_id b a
        have hm_sym : pairMidpoint b a = pairMidpoint a b := by
          ext i; simp [pairMidpoint]; ring
        have hd_sym : pairHalfDiff b a = -pairHalfDiff a b := by
          ext i; simp [pairHalfDiff]; ring
        rw [hm_sym, hd_sym, neg_dotProduct, neg_sq] at hba
        exact hba
      have hswap_iff : householderMat q *ᵥ a = b ↔
          dotProduct (pairMidpoint a b) q = 0 ∧
          (dotProduct (pairHalfDiff a b) q) ^ 2 = dotProduct (pairHalfDiff a b) (pairHalfDiff a b) := by
        have hab_sq : dotProduct (a - b) (a - b) = 4 * dotProduct (pairHalfDiff a b) (pairHalfDiff a b) := by
          have hd : a - b = (2 : ℝ) • pairHalfDiff a b := by
            ext i; simp [pairHalfDiff]
          rw [hd, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul]
          ring
        have hcs : (dotProduct (pairHalfDiff a b) q) ^ 2 ≤ dotProduct (pairHalfDiff a b) (pairHalfDiff a b) := by
          have h := dotProduct_cauchy_schwarz_sq (pairHalfDiff a b) q
          rwa [hq, mul_one] at h
        rw [← sub_eq_zero, ← dotProduct_self_eq_zero_iff]
        have hval : dotProduct (householderMat q *ᵥ a - b) (householderMat q *ᵥ a - b)
            = 4 * (dotProduct (pairHalfDiff a b) (pairHalfDiff a b) - (dotProduct (pairHalfDiff a b) q) ^ 2)
              + 4 * (dotProduct (pairMidpoint a b) q) ^ 2 := by linarith
        rw [hval]
        constructor
        · intro h0
          have hm0_sq : (dotProduct (pairMidpoint a b) q) ^ 2 = 0 := by nlinarith [sq_nonneg (dotProduct (pairMidpoint a b) q)]
          have hd_eq : (dotProduct (pairHalfDiff a b) q) ^ 2 = dotProduct (pairHalfDiff a b) (pairHalfDiff a b) := by linarith
          exact ⟨sq_eq_zero_iff.mp hm0_sq, hd_eq⟩
        · rintro ⟨hm0, hd_eq⟩
          rw [hm0, hd_eq]; ring
      have hlt1 : euclidNorm (householderMat q *ᵥ a - b) < euclidNorm (a - b) ↔
          (dotProduct (pairMidpoint a b) q) ^ 2 < (dotProduct (pairHalfDiff a b) q) ^ 2 := by
        unfold euclidNorm
        rw [Real.sqrt_lt_sqrt_iff (dotProduct_self_nonneg _)]
        constructor <;> intro h <;> linarith
      have hlt2 : euclidNorm (a - b) < euclidNorm (householderMat q *ᵥ a - b) ↔
          (dotProduct (pairHalfDiff a b) q) ^ 2 < (dotProduct (pairMidpoint a b) q) ^ 2 := by
        unfold euclidNorm
        rw [Real.sqrt_lt_sqrt_iff (dotProduct_self_nonneg _)]
        constructor <;> intro h <;> linarith
      exact ⟨h1, h2, hswap_iff, hlt1, hlt2⟩
    · intro ι _ a b
      have hsum : (∑ i : ι, dotProduct (householderMat q *ᵥ a i - b i) (householderMat q *ᵥ a i - b i))
          - (∑ i : ι, dotProduct (a i - b i) (a i - b i))
          = 4 * ((∑ i : ι, (dotProduct (pairMidpoint (a i) (b i)) q) ^ 2)
            - (∑ i : ι, (dotProduct (pairHalfDiff (a i) (b i)) q) ^ 2)) := by
        rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => hpair_id (a i) (b i)
      refine ⟨hsum, ?_⟩
      constructor <;> intro h <;> linarith
    · intro k s d hs_nn hd_orth hd_norm
      have hbess : ∑ i : Fin k, (dotProduct (d i) q) ^ 2 ≤ s :=
        bessel_orthogonal_equal_norm hs_nn hd_orth hd_norm hq
      have htot : ∑ i : Fin k, dotProduct (d i) (d i) = (k : ℝ) * s := by
        simp [hd_norm, Finset.sum_const, nsmul_eq_mul]
      have hmul : (k : ℝ) * (∑ i : Fin k, (dotProduct (d i) q) ^ 2)
          ≤ ∑ i : Fin k, dotProduct (d i) (d i) := by
        rw [htot]
        exact mul_le_mul_of_nonneg_left hbess (Nat.cast_nonneg k)
      refine ⟨hbess, hmul, fun hk1 hs_pos => ?_, fun a b hab hk1 => ?_⟩
      · rw [htot]
        have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
        rw [div_le_div_iff₀ (mul_pos hk_pos hs_pos) hk_pos]
        nlinarith
      · have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
        have hsum_ab : ∑ i : Fin k, dotProduct (a i - b i) (a i - b i) = 4 * ((k : ℝ) * s) := by
          have hpt : ∀ i : Fin k, dotProduct (a i - b i) (a i - b i) = 4 * s := by
            intro i
            have h2d : a i - b i = (2 : ℝ) • d i := by
              rw [← hab i]; ext j; simp [pairHalfDiff]
            rw [h2d, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, hd_norm i]
            ring
          simp [hpt, Finset.sum_const, nsmul_eq_mul]
          ring
        have hens : (∑ i : Fin k, dotProduct (householderMat q *ᵥ a i - b i) (householderMat q *ᵥ a i - b i))
            - (∑ i : Fin k, dotProduct (a i - b i) (a i - b i))
            = 4 * ((∑ i : Fin k, (dotProduct (pairMidpoint (a i) (b i)) q) ^ 2)
              - (∑ i : Fin k, (dotProduct (d i) q) ^ 2)) := by
          rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [← hab i]; exact hpair_id (a i) (b i)
        have hfloor : (1 - 1 / (k : ℝ)) * (4 * ((k : ℝ) * s)) = 4 * ((k : ℝ) * s) - 4 * s := by
          field_simp [hk_pos.ne']
        rw [hsum_ab, hfloor]
        linarith
  · -- (a4) Sharpness: 1/k Bessel ceiling attained at q* = (1 / √s) • d 0
    intro k D hk s d hs_pos hd_orth hd_norm
    dsimp only
    set i0 : Fin k := ⟨0, by omega⟩
    set q_star := (1 / Real.sqrt s) • d i0
    have hrt_pos : 0 < Real.sqrt s := Real.sqrt_pos.mpr hs_pos
    have hrt_sq : Real.sqrt s ^ 2 = s := Real.sq_sqrt (le_of_lt hs_pos)
    have hq_unit : dotProduct q_star q_star = 1 := by
      dsimp only [q_star]
      rw [dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, hd_norm i0]
      field_simp [hrt_pos.ne']
      linarith [hrt_sq]
    have hsum_eq : ∑ i : Fin k, (dotProduct (d i) q_star) ^ 2 = s := by
      rw [Finset.sum_eq_single i0]
      · dsimp only [q_star]
        rw [dotProduct_smul, smul_eq_mul, hd_norm i0]
        field_simp [hrt_pos.ne']
        nlinarith [hrt_sq]
      · intro i _ hi0
        dsimp only [q_star]
        rw [dotProduct_smul, smul_eq_mul, hd_orth i i0 hi0]
        ring
      · intro hm; exact absurd (Finset.mem_univ i0) hm
    have htot : ∑ i : Fin k, dotProduct (d i) (d i) = (k : ℝ) * s := by
      simp [hd_norm, Finset.sum_const, nsmul_eq_mul]
    have hratio : (∑ i : Fin k, (dotProduct (d i) q_star) ^ 2) / (∑ i : Fin k, dotProduct (d i) (d i))
        = 1 / (k : ℝ) := by
      rw [hsum_eq, htot]
      have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
      field_simp [hk_pos.ne', hs_pos.ne']
    exact ⟨hq_unit, hsum_eq, hratio⟩
  · -- (b1) Affine fiber-localized midpoint-centered involution cure
    intro D m P hP
    have hdiff_form : ∀ x : Fin D → ℝ,
        affineReflect m P x - m = (1 - (2 : ℝ) • P) *ᵥ (x - m) := by
      intro x
      unfold affineReflect
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec]
      ext i; simp; ring
    have hR_orth : IsOrthogonal (1 - (2 : ℝ) • P) := by
      have hsym : (1 - (2 : ℝ) • P)ᵀ = 1 - (2 : ℝ) • P := by
        rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_smul, hP.1]
      have hsq : (1 - (2 : ℝ) • P) * (1 - (2 : ℝ) • P) = 1 := by
        simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
          Matrix.smul_mul, Matrix.mul_smul, hP.2]
        ext i j
        simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
        ring
      exact ⟨by rw [hsym]; exact hsq, by rw [hsym]; exact hsq⟩
    have hinv : ∀ x : Fin D → ℝ, affineReflect m P (affineReflect m P x) = x := by
      intro x
      have h1 := hdiff_form (affineReflect m P x)
      rw [hdiff_form x, Matrix.mulVec_mulVec] at h1
      have hsq : (1 - (2 : ℝ) • P) * (1 - (2 : ℝ) • P) = 1 := by
        have hsym : (1 - (2 : ℝ) • P)ᵀ = 1 - (2 : ℝ) • P := by
          rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_smul, hP.1]
        simpa [hsym] using hR_orth.1
      rw [hsq, Matrix.one_mulVec] at h1
      have h2 : affineReflect m P (affineReflect m P x) = m + (x - m) := eq_add_of_sub_eq' h1
      rw [h2]; abel
    have hiso : ∀ x y : Fin D → ℝ,
        euclidNorm (affineReflect m P x - affineReflect m P y) = euclidNorm (x - y) := by
      intro x y
      have hsub : affineReflect m P x - affineReflect m P y = (1 - (2 : ℝ) • P) *ᵥ (x - y) := by
        have hx := hdiff_form x
        have hy := hdiff_form y
        have h1 : affineReflect m P x - affineReflect m P y
            = (affineReflect m P x - m) - (affineReflect m P y - m) := by abel
        rw [h1, hx, hy, ← Matrix.mulVec_sub]
        have h2 : (x - m) - (y - m) = x - y := by abel
        rw [h2]
      rw [hsub, orth_preserves_euclidNorm hR_orth.1]
    have hfix : affineReflect m P m = m := by
      unfold affineReflect
      simp
    have hswap : ∀ a b : Fin D → ℝ, pairMidpoint a b = m → P *ᵥ pairHalfDiff a b = pairHalfDiff a b →
        affineReflect m P a = b ∧ affineReflect m P b = a ∧
        ∀ n : Fin D → ℝ, P *ᵥ n = 0 →
          affineReflect m P (a + n) = b + n ∧ affineReflect m P (b + n) = a + n := by
      intro a b hm hPd
      have ham : a - m = pairHalfDiff a b := by
        rw [← hm]; ext i; simp [pairMidpoint, pairHalfDiff]; ring
      have hbm : b - m = -pairHalfDiff a b := by
        rw [← hm]; ext i; simp [pairMidpoint, pairHalfDiff]; ring
      have hma : m - pairHalfDiff a b = b := by
        rw [← hm]; ext i; simp [pairMidpoint, pairHalfDiff]; ring
      have hmb : m + pairHalfDiff a b = a := by
        rw [← hm]; ext i; simp [pairMidpoint, pairHalfDiff]; ring
      have ha_swap : affineReflect m P a = b := by
        unfold affineReflect
        rw [ham, hPd]
        have : m + pairHalfDiff a b - (2 : ℝ) • pairHalfDiff a b = m - pairHalfDiff a b := by
          ext i; simp; ring
        rw [this, hma]
      have hb_swap : affineReflect m P b = a := by
        unfold affineReflect
        rw [hbm, Matrix.mulVec_neg, hPd]
        have : m + -pairHalfDiff a b - (2 : ℝ) • (-pairHalfDiff a b) = m + pairHalfDiff a b := by
          ext i; simp; ring
        rw [this, hmb]
      refine ⟨ha_swap, hb_swap, fun n hn => ?_⟩
      have han : (a + n) - m = pairHalfDiff a b + n := by
        have : (a + n) - m = (a - m) + n := by abel
        rw [this, ham]
      have hbn : (b + n) - m = -pairHalfDiff a b + n := by
        have : (b + n) - m = (b - m) + n := by abel
        rw [this, hbm]
      have han_swap : affineReflect m P (a + n) = b + n := by
        unfold affineReflect
        rw [han, Matrix.mulVec_add, hPd, hn, add_zero]
        have : m + (pairHalfDiff a b + n) - (2 : ℝ) • pairHalfDiff a b
            = (m - pairHalfDiff a b) + n := by ext i; simp; ring
        rw [this, hma]
      have hbn_swap : affineReflect m P (b + n) = a + n := by
        unfold affineReflect
        rw [hbn, Matrix.mulVec_add, Matrix.mulVec_neg, hPd, hn, add_zero]
        have : m + (-pairHalfDiff a b + n) - (2 : ℝ) • (-pairHalfDiff a b)
            = (m + pairHalfDiff a b) + n := by ext i; simp; ring
        rw [this, hmb]
      exact ⟨han_swap, hbn_swap⟩
    have hneut : ∀ n : Fin D → ℝ, P *ᵥ n = 0 → affineReflect m P (m + n) = m + n := by
      intro n hn
      unfold affineReflect
      rw [add_sub_cancel_left, hn, smul_zero, sub_zero]
    exact ⟨hinv, hiso, hfix, hswap, hneut⟩
  · -- (b2) Constructive rank-k orthogonal polarity-fiber projector
    intro k D e he
    dsimp only
    set P := fiberProjector e
    have hsym : Pᵀ = P := by
      ext a b
      simp only [P, fiberProjector, Matrix.transpose_apply, Matrix.sum_apply, Matrix.vecMulVec_apply]
      exact Finset.sum_congr rfl fun i _ => mul_comm _ _
    have hidem : P * P = P := by
      unfold P fiberProjector
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.sum_eq_single i]
      · rw [vecMulVec_mul_vecMulVec_apply, he i i]
        simp
      · intro j _ hji
        rw [vecMulVec_mul_vecMulVec_apply, he i j]
        simp [hji.symm]
      · intro hm; exact absurd (Finset.mem_univ i) hm
    have haxis : ∀ (i : Fin k) (α : ℝ), P *ᵥ (α • e i) = α • e i := by
      intro i α
      unfold P fiberProjector
      rw [Matrix.sum_mulVec, Finset.sum_eq_single i]
      · rw [vecMulVec_mulVec_apply, dotProduct_smul, smul_eq_mul, he i i]
        simp
      · intro j _ hji
        rw [vecMulVec_mulVec_apply, dotProduct_smul, smul_eq_mul, he j i]
        simp [hji]
      · intro hm; exact absurd (Finset.mem_univ i) hm
    have hker : ∀ n : Fin D → ℝ, (∀ i : Fin k, dotProduct (e i) n = 0) → P *ᵥ n = 0 := by
      intro n hn
      unfold P fiberProjector
      rw [Matrix.sum_mulVec]
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [vecMulVec_mulVec_apply, hn i, zero_smul]
    refine ⟨⟨hsym, hidem⟩, haxis, hker, ?_⟩
    intro a b r hr
    have hsw : ∀ i : Fin k,
        affineReflect (pairMidpoint (a i) (b i)) P (a i) = b i ∧
        affineReflect (pairMidpoint (a i) (b i)) P (b i) = a i := by
      intro i
      have hPd : P *ᵥ pairHalfDiff (a i) (b i) = pairHalfDiff (a i) (b i) := by
        rw [hr i]; exact haxis i (r i)
      have ham : a i - pairMidpoint (a i) (b i) = pairHalfDiff (a i) (b i) := by
        ext j; simp [pairMidpoint, pairHalfDiff]; ring
      have hbm : b i - pairMidpoint (a i) (b i) = -pairHalfDiff (a i) (b i) := by
        ext j; simp [pairMidpoint, pairHalfDiff]; ring
      constructor
      · unfold affineReflect
        rw [ham, hPd]
        ext j; simp [pairMidpoint, pairHalfDiff]; ring
      · unfold affineReflect
        rw [hbm, Matrix.mulVec_neg, hPd]
        ext j; simp [pairMidpoint, pairHalfDiff]; ring
    refine ⟨hsw, ?_⟩
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [(hsw i).1, sub_self, zero_dotProduct]

end OriginReflectionAndAffineInvolution

/-! ============================================================================
    SECTION 5 — CONTRASTIVE DARK-KNOWLEDGE BASIN SEPARATION (SPINE-ROOTED)
    ============================================================================ -/

section ContrastiveDarkKnowledgeBasin

/-- Positive-only quadratic trajectory attraction energy `E⁺(z) = -(1/2) (z_pos ⬝ᵥ z)²`. -/
noncomputable def posOnlyEnergy {D : ℕ} (z_pos z : Fin D → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * (dotProduct z_pos z) ^ 2

/-- Contrastive dark-knowledge energy `E_contrast(z) = -(1/2)(z_pos ⬝ᵥ z)² + (α/2)(z_err ⬝ᵥ z)²`. -/
noncomputable def contrastiveEnergy {D : ℕ} (α : ℝ) (z_pos z_err z : Fin D → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * (dotProduct z_pos z) ^ 2 + (α / 2 : ℝ) * (dotProduct z_err z) ^ 2

/-- Ambient Euclidean gradient of `contrastiveEnergy α z_pos z_err` at `z`. -/
def contrastiveGrad {D : ℕ} (α : ℝ) (z_pos z_err z : Fin D → ℝ) : Fin D → ℝ :=
  (-(dotProduct z_pos z)) • z_pos + (α * dotProduct z_err z) • z_err

/-- Spherical tangent descent force `-tangProj z (contrastiveGrad α z_pos z_err z)`. -/
def contrastiveDescentForce {D : ℕ} (α : ℝ) (z_pos z_err z : Fin D → ℝ) : Fin D → ℝ :=
  -tangProj z (contrastiveGrad α z_pos z_err z)

/-- Signed contrastive coupling operator `J_contrast = z_pos z_posᵀ - α z_err z_errᵀ`. -/
def contrastiveCouplingMat {D : ℕ} (α : ℝ) (z_pos z_err : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  Matrix.vecMulVec z_pos z_pos - α • Matrix.vecMulVec z_err z_err

/-- Unit spherical midpoint `m_unit = (1 / √(2(1 + z_pos ⬝ᵥ z_err))) • (z_pos + z_err)`. -/
noncomputable def sphereMidpoint {D : ℕ} (z_pos z_err : Fin D → ℝ) : Fin D → ℝ :=
  (1 / Real.sqrt (2 * (1 + dotProduct z_pos z_err))) • (z_pos + z_err)

/-- Unit tangent vector at `z_err` pointing along the great-circle geodesic toward `z_pos`. -/
noncomputable def geodesicTangent {D : ℕ} (z_pos z_err : Fin D → ℝ) : Fin D → ℝ :=
  let c := dotProduct z_pos z_err
  (1 / Real.sqrt (1 - c ^ 2)) • (z_pos - c • z_err)

/-- Great-circle geodesic `γ(θ) = cos θ • z_err + sin θ • v_perp` from `z_err` to `z_pos`. -/
noncomputable def geodesicArc {D : ℕ} (z_pos z_err : Fin D → ℝ) (θ : ℝ) : Fin D → ℝ :=
  Real.cos θ • z_err + Real.sin θ • geodesicTangent z_pos z_err

/-- Transverse unit geodesic `η(θ) = cos θ • z_err + sin θ • w` orthogonal to `span(z_pos, z_err)`. -/
noncomputable def transverseArc {D : ℕ} (z_err w : Fin D → ℝ) (θ : ℝ) : Fin D → ℝ :=
  Real.cos θ • z_err + Real.sin θ • w

/-- Quaternion-lift contrastive energy on `ℍ ≅ ℝ⁴`. -/
noncomputable def quatContrastiveEnergy (α : ℝ) (q_pos q_err x : ℍ) : ℝ :=
  -(1 / 2 : ℝ) * (inner ℝ q_pos x) ^ 2 + (α / 2 : ℝ) * (inner ℝ q_err x) ^ 2

/-- Ambient quaternion gradient of `quatContrastiveEnergy α q_pos q_err` at `x : ℍ`. -/
noncomputable def quatContrastiveGrad (α : ℝ) (q_pos q_err x : ℍ) : ℍ :=
  (-(inner ℝ q_pos x)) • q_pos + (α * inner ℝ q_err x) • q_err

private lemma inner_quat_eq_dot_quatCoords (a b : ℍ) :
    inner ℝ a b = dotProduct (quatCoords a) (quatCoords b) := by
  have hiso := Quaternion.linearIsometryEquivTuple.inner_map_map a b
  rw [← hiso, PiLp.inner_apply]
  unfold dotProduct quatCoords
  exact Finset.sum_congr rfl fun k _ => by simp [RCLike.inner_apply, mul_comm]

private lemma quatCoords_add (a b : ℍ) : quatCoords (a + b) = quatCoords a + quatCoords b := by
  funext k; fin_cases k <;> simp [quatCoords]

private lemma quatCoords_neg (a : ℍ) : quatCoords (-a) = -quatCoords a := by
  funext k; fin_cases k <;> simp [quatCoords]

private lemma quatCoords_sub (a b : ℍ) : quatCoords (a - b) = quatCoords a - quatCoords b := by
  funext k; fin_cases k <;> simp [quatCoords]

private lemma quatCoords_smul (r : ℝ) (a : ℍ) : quatCoords (r • a) = r • quatCoords a := by
  funext k; fin_cases k <;> simp [quatCoords]

private lemma hasGradientAt_sq_inner (a x : ℍ) :
    HasGradientAt (fun y : ℍ => (inner ℝ a y) ^ 2) ((2 * inner ℝ a x) • a) x := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hlin : HasFDerivAt (fun y : ℍ => inner ℝ a y) (toDual ℝ ℍ a) x := by
    have heq : (fun y : ℍ => inner ℝ a y) = fun y => (toDual ℝ ℍ a) y := by
      funext y; simp [toDual_apply_apply]
    rw [heq]
    exact (toDual ℝ ℍ a).hasFDerivAt
  have hsq : HasDerivAt (fun t : ℝ => t ^ 2) (2 * inner ℝ a x) (inner ℝ a x) := by
    simpa using hasDerivAt_pow 2 (inner ℝ a x)
  have hcomp := hsq.comp_hasFDerivAt x hlin
  convert hcomp using 1
  ext v
  simp [toDual_apply_apply]

private lemma hasGradientAt_quatContrastiveEnergy (α : ℝ) (q_pos q_err x : ℍ) :
    HasGradientAt (quatContrastiveEnergy α q_pos q_err) (quatContrastiveGrad α q_pos q_err x) x := by
  rw [hasGradientAt_iff_hasFDerivAt]
  unfold quatContrastiveEnergy quatContrastiveGrad
  have h1 : HasFDerivAt (fun y : ℍ => -(1 / 2 : ℝ) * (inner ℝ q_pos y) ^ 2)
      ((-(1 / 2 : ℝ)) • toDual ℝ ℍ ((2 * inner ℝ q_pos x) • q_pos)) x :=
    ((hasGradientAt_iff_hasFDerivAt.mp (hasGradientAt_sq_inner q_pos x)).const_mul (-(1 / 2 : ℝ)))
  have h2 : HasFDerivAt (fun y : ℍ => (α / 2 : ℝ) * (inner ℝ q_err y) ^ 2)
      ((α / 2 : ℝ) • toDual ℝ ℍ ((2 * inner ℝ q_err x) • q_err)) x :=
    ((hasGradientAt_iff_hasFDerivAt.mp (hasGradientAt_sq_inner q_err x)).const_mul (α / 2 : ℝ))
  have hadd := h1.add h2
  convert hadd using 1
  ext v
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply, toDual_apply_apply,
    inner_add_left, real_inner_smul_left, smul_eq_mul]
  ring

private lemma geodesic_energy_derivs {c α : ℝ} (hs_pos : 0 < Real.sqrt (1 - c ^ 2)) :
    let s := Real.sqrt (1 - c ^ 2)
    let f : ℝ → ℝ := fun θ =>
      -(1 / 2 : ℝ) * (c * Real.cos θ + s * Real.sin θ) ^ 2 + (α / 2 : ℝ) * (Real.cos θ) ^ 2
    let f' : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        - α * Real.cos θ * Real.sin θ
    (∀ θ : ℝ, HasDerivAt f (f' θ) θ) ∧
    f' 0 = -c * s ∧
    HasDerivAt f' (2 * c ^ 2 - 1 - α) 0 := by
  dsimp only
  set s := Real.sqrt (1 - c ^ 2)
  have hs_sq : s ^ 2 = 1 - c ^ 2 := Real.sq_sqrt (by
    have h0 := Real.sqrt_pos.mp hs_pos; linarith)
  have hf : ∀ θ : ℝ, HasDerivAt
      (fun τ => -(1 / 2 : ℝ) * (c * Real.cos τ + s * Real.sin τ) ^ 2 + (α / 2 : ℝ) * (Real.cos τ) ^ 2)
      (-(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        - α * Real.cos θ * Real.sin θ) θ := by
    intro θ
    have hu : HasDerivAt (fun τ => c * Real.cos τ + s * Real.sin τ)
        (-c * Real.sin θ + s * Real.cos θ) θ := by
      have h1 := (Real.hasDerivAt_cos θ).const_mul c
      have h2 := (Real.hasDerivAt_sin θ).const_mul s
      convert h1.add h2 using 1
      ring
    have ht1 : HasDerivAt (fun τ => -(1 / 2 : ℝ) * (c * Real.cos τ + s * Real.sin τ) ^ 2)
        (-(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)) θ := by
      have hsq := (hasDerivAt_pow 2 (c * Real.cos θ + s * Real.sin θ)).comp θ hu
      have hmul := hsq.const_mul (-(1 / 2 : ℝ))
      convert hmul using 1
      ring
    have ht2 : HasDerivAt (fun τ => (α / 2 : ℝ) * (Real.cos τ) ^ 2)
        (-α * Real.cos θ * Real.sin θ) θ := by
      have hsq := (hasDerivAt_pow 2 (Real.cos θ)).comp θ (Real.hasDerivAt_cos θ)
      have hmul := hsq.const_mul (α / 2 : ℝ)
      convert hmul using 1
      ring
    convert ht1.add ht2 using 1
    ring
  have hf'0 : -(c * Real.cos 0 + s * Real.sin 0) * (-c * Real.sin 0 + s * Real.cos 0)
      - α * Real.cos 0 * Real.sin 0 = -c * s := by
    simp [Real.cos_zero, Real.sin_zero]
  have hf''0 : HasDerivAt
      (fun τ => -(c * Real.cos τ + s * Real.sin τ) * (-c * Real.sin τ + s * Real.cos τ)
        - α * Real.cos τ * Real.sin τ)
      (2 * c ^ 2 - 1 - α) 0 := by
    have hu : HasDerivAt (fun τ => c * Real.cos τ + s * Real.sin τ) s 0 := by
      have h1 := (Real.hasDerivAt_cos 0).const_mul c
      have h2 := (Real.hasDerivAt_sin 0).const_mul s
      convert h1.add h2 using 1
      simp [Real.cos_zero, Real.sin_zero]
    have hv : HasDerivAt (fun τ => -c * Real.sin τ + s * Real.cos τ) (-c) 0 := by
      have h1 := (Real.hasDerivAt_sin 0).const_mul (-c)
      have h2 := (Real.hasDerivAt_cos 0).const_mul s
      convert h1.add h2 using 1
      simp [Real.cos_zero, Real.sin_zero]
    have hp1 := (hu.fun_neg).fun_mul hv
    have hp2 := ((Real.hasDerivAt_cos 0).const_mul α).fun_mul (Real.hasDerivAt_sin 0)
    have hsub := hp1.fun_sub hp2
    convert hsub using 1
    simp only [Real.cos_zero, Real.sin_zero]
    linarith [hs_sq]
  exact ⟨hf, hf'0, hf''0⟩

private lemma transverse_energy_derivs (A : ℝ) :
    let g : ℝ → ℝ := fun θ => (A / 2 : ℝ) * (Real.cos θ) ^ 2
    let g' : ℝ → ℝ := fun θ => -A * Real.cos θ * Real.sin θ
    (∀ θ : ℝ, HasDerivAt g (g' θ) θ) ∧
    g' 0 = 0 ∧
    HasDerivAt g' (-A) 0 := by
  dsimp only
  have hg : ∀ θ : ℝ, HasDerivAt (fun τ => (A / 2 : ℝ) * (Real.cos τ) ^ 2)
      (-A * Real.cos θ * Real.sin θ) θ := by
    intro θ
    have hsq := (hasDerivAt_pow 2 (Real.cos θ)).comp θ (Real.hasDerivAt_cos θ)
    have hmul := hsq.const_mul (A / 2 : ℝ)
    convert hmul using 1
    ring
  have hg'0 : -A * Real.cos 0 * Real.sin 0 = 0 := by simp [Real.sin_zero]
  have hg''0 : HasDerivAt (fun τ => -A * Real.cos τ * Real.sin τ) (-A) 0 := by
    have h := ((Real.hasDerivAt_cos 0).const_mul (-A)).mul (Real.hasDerivAt_sin 0)
    convert h using 1
    simp [Real.cos_zero, Real.sin_zero]
  exact ⟨hg, hg'0, hg''0⟩

private lemma unit_cos_sin_arc {D : ℕ} {u v : Fin D → ℝ}
    (hu : dotProduct u u = 1) (hv : dotProduct v v = 1) (huv : dotProduct u v = 0) (θ : ℝ) :
    dotProduct (Real.cos θ • u + Real.sin θ • v) (Real.cos θ • u + Real.sin θ • v) = 1 := by
  rw [dotProduct_add, add_dotProduct, add_dotProduct,
    dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
    dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
    hu, hv, huv, dotProduct_comm v u, huv]
  nlinarith [Real.cos_sq_add_sin_sq θ]

private lemma sphereMidpoint_props {D : ℕ} (z_pos z_err : Fin D → ℝ)
    (hz_pos : dotProduct z_pos z_pos = 1) (hz_err : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) :
    let c := dotProduct z_pos z_err
    let m_unit := sphereMidpoint z_pos z_err
    dotProduct m_unit m_unit = 1 ∧
    dotProduct z_pos m_unit = Real.sqrt ((1 + c) / 2) ∧
    dotProduct z_err m_unit = Real.sqrt ((1 + c) / 2) ∧
    ∀ α : ℝ, contrastiveEnergy α z_pos z_err m_unit = ((α - 1) / 4) * (1 + c) := by
  dsimp only
  set c := dotProduct z_pos z_err
  set m_unit := sphereMidpoint z_pos z_err
  have h21c_pos : 0 < 2 * (1 + c) := by linarith
  have hrt_pos : 0 < Real.sqrt (2 * (1 + c)) := Real.sqrt_pos.mpr h21c_pos
  have hrt_sq : Real.sqrt (2 * (1 + c)) ^ 2 = 2 * (1 + c) := Real.sq_sqrt (le_of_lt h21c_pos)
  have hsum_sq : dotProduct (z_pos + z_err) (z_pos + z_err) = 2 * (1 + c) := by
    rw [dotProduct_add, add_dotProduct, add_dotProduct, hz_pos, hz_err, dotProduct_comm z_err z_pos]
    dsimp only [c]; ring
  have hm_unit : dotProduct m_unit m_unit = 1 := by
    unfold m_unit sphereMidpoint
    rw [dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, hsum_sq]
    change (1 / Real.sqrt (2 * (1 + c))) * ((1 / Real.sqrt (2 * (1 + c))) * (2 * (1 + c))) = 1
    field_simp [hrt_pos.ne']
    linarith [hrt_sq]
  have hhalf_pos : 0 < Real.sqrt ((1 + c) / 2) := Real.sqrt_pos.mpr (by linarith)
  have hhalf_sq : Real.sqrt ((1 + c) / 2) ^ 2 = (1 + c) / 2 := Real.sq_sqrt (by linarith)
  have hrt_eq : Real.sqrt (2 * (1 + c)) = 2 * Real.sqrt ((1 + c) / 2) := by
    have hsq : Real.sqrt (2 * (1 + c)) ^ 2 = (2 * Real.sqrt ((1 + c) / 2)) ^ 2 := by
      rw [hrt_sq, mul_pow, hhalf_sq]; ring
    nlinarith
  have hm_pos : dotProduct z_pos m_unit = Real.sqrt ((1 + c) / 2) := by
    unfold m_unit sphereMidpoint
    rw [dotProduct_smul, dotProduct_add, smul_eq_mul, hz_pos]
    change (1 / Real.sqrt (2 * (1 + c))) * (1 + c) = Real.sqrt ((1 + c) / 2)
    rw [hrt_eq]
    field_simp [hhalf_pos.ne']
    linarith [hhalf_sq]
  have hm_err : dotProduct z_err m_unit = Real.sqrt ((1 + c) / 2) := by
    unfold m_unit sphereMidpoint
    rw [dotProduct_smul, dotProduct_add, smul_eq_mul, hz_err, dotProduct_comm z_err z_pos]
    change (1 / Real.sqrt (2 * (1 + c))) * (c + 1) = Real.sqrt ((1 + c) / 2)
    rw [hrt_eq]
    field_simp [hhalf_pos.ne']
    linarith [hhalf_sq]
  refine ⟨hm_unit, hm_pos, hm_err, fun α => ?_⟩
  unfold contrastiveEnergy
  rw [hm_pos, hm_err, hhalf_sq]
  ring

private lemma contrastive_part_a {D : ℕ} (z_pos z_err : Fin D → ℝ)
    (hz_pos : dotProduct z_pos z_pos = 1) (hz_err : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) (hc1 : dotProduct z_pos z_err < 1) :
    let c := dotProduct z_pos z_err
    let s := Real.sqrt (1 - c ^ 2)
    let m_unit := sphereMidpoint z_pos z_err
    posOnlyEnergy z_pos z_err = -(1 / 2 : ℝ) * c ^ 2 ∧
    posOnlyEnergy z_pos z_err < 0 ∧
    (∀ w : Fin D → ℝ, dotProduct z_pos w = 0 → posOnlyEnergy z_pos z_err < posOnlyEnergy z_pos w) ∧
    (∀ x : Fin D → ℝ, 0 < dotProduct z_pos x → dotProduct z_pos x < dotProduct z_err x →
      posOnlyEnergy z_err x < posOnlyEnergy z_pos x) ∧
    (∀ z : Fin D → ℝ, contrastiveEnergy 0 z_pos z_err z = posOnlyEnergy z_pos z) ∧
    HasDerivAt (fun θ => posOnlyEnergy z_pos (geodesicArc z_pos z_err θ)) (-c * s) 0 ∧
    dotProduct m_unit m_unit = 1 ∧
    contrastiveEnergy (-1) z_pos z_err z_pos = contrastiveEnergy (-1) z_pos z_err z_err ∧
    contrastiveEnergy (-1) z_pos z_err m_unit - contrastiveEnergy (-1) z_pos z_err z_pos
      = -(c * (1 - c)) / 2 ∧
    contrastiveEnergy (-1) z_pos z_err m_unit < contrastiveEnergy (-1) z_pos z_err z_pos ∧
    (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
      let g : ℝ → ℝ := fun θ => posOnlyEnergy z_pos (transverseArc z_err w θ)
      let g' : ℝ → ℝ := fun θ => c ^ 2 * Real.cos θ * Real.sin θ
      (∀ θ, HasDerivAt g (g' θ) θ) ∧
      g' 0 = 0 ∧
      HasDerivAt g' (c ^ 2) 0 ∧
      0 < c ^ 2 ∧
      ∀ θ : ℝ, Real.sin θ ≠ 0 → g 0 < g θ) := by
  dsimp only
  set c := dotProduct z_pos z_err
  have h1c2_pos : 0 < 1 - c ^ 2 := by nlinarith
  set s := Real.sqrt (1 - c ^ 2)
  have hs_pos : 0 < s := Real.sqrt_pos.mpr h1c2_pos
  have hs_sq : s ^ 2 = 1 - c ^ 2 := Real.sq_sqrt (le_of_lt h1c2_pos)
  have hE_err : posOnlyEnergy z_pos z_err = -(1 / 2 : ℝ) * c ^ 2 := rfl
  have hc2_pos : 0 < c ^ 2 := sq_pos_of_pos hc0
  have hE_neg : posOnlyEnergy z_pos z_err < 0 := by rw [hE_err]; nlinarith
  have horth_lt : ∀ w : Fin D → ℝ, dotProduct z_pos w = 0 →
      posOnlyEnergy z_pos z_err < posOnlyEnergy z_pos w := by
    intro w hw
    unfold posOnlyEnergy
    rw [hw]
    change -(1 / 2 : ℝ) * c ^ 2 < -(1 / 2 : ℝ) * (0 : ℝ) ^ 2
    nlinarith
  have hquery : ∀ x : Fin D → ℝ, 0 < dotProduct z_pos x →
      dotProduct z_pos x < dotProduct z_err x →
      posOnlyEnergy z_err x < posOnlyEnergy z_pos x := by
    intro x hx0 hxlt
    unfold posOnlyEnergy
    nlinarith
  have halpha0 : ∀ z : Fin D → ℝ, contrastiveEnergy 0 z_pos z_err z = posOnlyEnergy z_pos z := by
    intro z; unfold contrastiveEnergy posOnlyEnergy; ring
  have hv_dot_pos : dotProduct z_pos (geodesicTangent z_pos z_err) = s := by
    unfold geodesicTangent
    rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, smul_eq_mul, hz_pos]
    change (1 / s) * (1 - c * c) = s
    field_simp [hs_pos.ne']
    linarith [hs_sq]
  have hderiv0 : HasDerivAt (fun θ => posOnlyEnergy z_pos (geodesicArc z_pos z_err θ)) (-c * s) 0 := by
    have hfn : (fun θ => posOnlyEnergy z_pos (geodesicArc z_pos z_err θ))
        = fun θ => -(1 / 2 : ℝ) * (c * Real.cos θ + s * Real.sin θ) ^ 2 + (0 / 2 : ℝ) * (Real.cos θ) ^ 2 := by
      funext θ
      unfold posOnlyEnergy geodesicArc
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hv_dot_pos]
      dsimp only [c]; ring
    rw [hfn]
    have hgd0 := geodesic_energy_derivs (c := c) (α := 0) hs_pos
    simpa [hgd0.2.1] using hgd0.1 0
  have hmid := sphereMidpoint_props z_pos z_err hz_pos hz_err hc0
  have hE_neg1_pos : contrastiveEnergy (-1) z_pos z_err z_pos = -(1 + c ^ 2) / 2 := by
    unfold contrastiveEnergy; rw [hz_pos, dotProduct_comm z_err z_pos]; dsimp only [c]; ring
  have hE_neg1_err : contrastiveEnergy (-1) z_pos z_err z_err = -(1 + c ^ 2) / 2 := by
    unfold contrastiveEnergy; rw [hz_err]; dsimp only [c]; ring
  have hE_neg1_eq : contrastiveEnergy (-1) z_pos z_err z_pos = contrastiveEnergy (-1) z_pos z_err z_err :=
    hE_neg1_pos.trans hE_neg1_err.symm
  have hE_neg1_mid_diff : contrastiveEnergy (-1) z_pos z_err (sphereMidpoint z_pos z_err)
      - contrastiveEnergy (-1) z_pos z_err z_pos = -(c * (1 - c)) / 2 := by
    rw [hmid.2.2.2 (-1), hE_neg1_pos]; ring
  have hE_neg1_mid_lt : contrastiveEnergy (-1) z_pos z_err (sphereMidpoint z_pos z_err)
      < contrastiveEnergy (-1) z_pos z_err z_pos := by
    have hneg : -(c * (1 - c)) / 2 < 0 := by nlinarith
    linarith
  refine ⟨hE_err, hE_neg, horth_lt, hquery, halpha0, hderiv0,
    hmid.1, hE_neg1_eq, hE_neg1_mid_diff, hE_neg1_mid_lt, ?_⟩
  intro w _ hw_pos _
  have hg_eq : ∀ θ : ℝ, posOnlyEnergy z_pos (transverseArc z_err w θ)
      = (-(c ^ 2) / 2 : ℝ) * (Real.cos θ) ^ 2 := by
    intro θ
    unfold posOnlyEnergy transverseArc
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hw_pos]
    dsimp only [c]; ring
  have hd := transverse_energy_derivs (-(c ^ 2))
  have hg'_eq : (fun θ : ℝ => -(-(c ^ 2)) * Real.cos θ * Real.sin θ)
      = fun θ : ℝ => c ^ 2 * Real.cos θ * Real.sin θ := by
    funext θ; ring
  rw [hg'_eq] at hd
  refine ⟨by rw [show (fun θ => posOnlyEnergy z_pos (transverseArc z_err w θ))
      = fun θ => (-(c ^ 2) / 2 : ℝ) * (Real.cos θ) ^ 2 from funext hg_eq]; exact hd.1,
    by simp [Real.sin_zero], by simpa using hd.2.2, hc2_pos, ?_⟩
  intro θ hsin
  rw [hg_eq 0, hg_eq θ, Real.cos_zero]
  have hsin2 : 0 < (Real.sin θ) ^ 2 := sq_pos_of_ne_zero hsin
  have hcos2 : (Real.cos θ) ^ 2 < 1 := by nlinarith [Real.cos_sq_add_sin_sq θ]
  nlinarith

private lemma contrastive_part_b_transverse {D : ℕ} (α : ℝ) (z_pos z_err : Fin D → ℝ)
    (hz_err : dotProduct z_err z_err = 1) (w : Fin D → ℝ)
    (hw : dotProduct w w = 1) (hw_pos : dotProduct z_pos w = 0) (hw_err : dotProduct z_err w = 0) :
    let c := dotProduct z_pos z_err
    let η := transverseArc z_err w
    let g : ℝ → ℝ := fun θ => contrastiveEnergy α z_pos z_err (η θ)
    let g' : ℝ → ℝ := fun θ => -(α - c ^ 2) * Real.cos θ * Real.sin θ
    (∀ θ : ℝ, dotProduct (η θ) (η θ) = 1) ∧
    η 0 = z_err ∧
    (∀ θ : ℝ, g θ = ((α - c ^ 2) / 2) * (Real.cos θ) ^ 2) ∧
    (∀ θ : ℝ, HasDerivAt g (g' θ) θ) ∧
    g' 0 = 0 ∧
    HasDerivAt g' (c ^ 2 - α) 0 ∧
    (c ^ 2 - α < 0 ↔ c ^ 2 < α) ∧
    ((∀ θ : ℝ, Real.sin θ ≠ 0 → g θ < g 0) ↔ c ^ 2 < α) := by
  dsimp only
  set c := dotProduct z_pos z_err
  set η := transverseArc z_err w
  have hη_unit : ∀ θ : ℝ, dotProduct (η θ) (η θ) = 1 :=
    fun θ => unit_cos_sin_arc hz_err hw hw_err θ
  have hη_zero : η 0 = z_err := by
    unfold η transverseArc
    simp [Real.cos_zero, Real.sin_zero]
  have hg_eq : ∀ θ : ℝ, contrastiveEnergy α z_pos z_err (η θ)
      = ((α - c ^ 2) / 2) * (Real.cos θ) ^ 2 := by
    intro θ
    unfold contrastiveEnergy η transverseArc
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_add, dotProduct_smul,
      dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hw_pos, hz_err, hw_err]
    dsimp only [c]; ring
  have htd := transverse_energy_derivs (α - c ^ 2)
  have hfn_eq : (fun θ : ℝ => contrastiveEnergy α z_pos z_err (η θ))
      = fun θ : ℝ => ((α - c ^ 2) / 2) * (Real.cos θ) ^ 2 := funext hg_eq
  have hglob : (∀ θ : ℝ, Real.sin θ ≠ 0 →
      contrastiveEnergy α z_pos z_err (η θ) < contrastiveEnergy α z_pos z_err (η 0)) ↔ c ^ 2 < α := by
    constructor
    · intro hlt
      have hpi := hlt (Real.pi / 2) (by rw [Real.sin_pi_div_two]; norm_num)
      rw [hg_eq, hg_eq, Real.cos_pi_div_two, Real.cos_zero] at hpi
      linarith
    · intro hα θ hsin
      rw [hg_eq, hg_eq, Real.cos_zero]
      have hsin2 : 0 < (Real.sin θ) ^ 2 := sq_pos_of_ne_zero hsin
      have hcos2 : (Real.cos θ) ^ 2 < 1 := by nlinarith [Real.cos_sq_add_sin_sq θ]
      nlinarith
  refine ⟨hη_unit, hη_zero, hg_eq, ?_, htd.2.1, ?_,
    ⟨fun h => by linarith, fun h => by linarith⟩, hglob⟩
  · rw [hfn_eq]; exact htd.1
  · convert htd.2.2 using 1; ring

private lemma contrastive_part_b_geodesic {D : ℕ} (α : ℝ) (z_pos z_err : Fin D → ℝ)
    (hz_pos : dotProduct z_pos z_pos = 1) (hz_err : dotProduct z_err z_err = 1)
    (hc0 : 0 < dotProduct z_pos z_err) (hc1 : dotProduct z_pos z_err < 1) :
    let c := dotProduct z_pos z_err
    let s := Real.sqrt (1 - c ^ 2)
    let v_perp := geodesicTangent z_pos z_err
    let γ := geodesicArc z_pos z_err
    (∀ θ : ℝ, dotProduct (γ θ) (γ θ) = 1) ∧
    γ 0 = z_err ∧
    γ (Real.arccos c) = z_pos ∧
    dotProduct (contrastiveDescentForce α z_pos z_err z_err) v_perp = c * s ∧
    dotProduct (contrastiveDescentForce α z_pos z_err z_err) v_perp
      = dotProduct (contrastiveDescentForce 0 z_pos z_err z_err) v_perp ∧
    0 < c * s ∧
    let f : ℝ → ℝ := fun θ => contrastiveEnergy α z_pos z_err (γ θ)
    let f' : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        - α * Real.cos θ * Real.sin θ
    let f'_0 : ℝ → ℝ := fun θ =>
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
    (∀ θ, HasDerivAt f (f' θ) θ) ∧
    f' 0 = -c * s ∧
    f' 0 < 0 ∧
    (0 < α → ∀ θ : ℝ, 0 < θ → θ < Real.arccos c →
      f'_0 θ < 0 ∧ f' θ - f'_0 θ = -α * Real.cos θ * Real.sin θ ∧ f' θ < f'_0 θ) ∧
    f' (Real.arccos c) = -α * c * s ∧
    HasDerivAt f' (2 * c ^ 2 - 1 - α) 0 ∧
    (2 * c ^ 2 - 1 - α < 0 ↔ 2 * c ^ 2 - 1 < α) ∧
    (c ^ 2 < α → 2 * c ^ 2 - 1 - α < 0) := by
  dsimp only
  set c := dotProduct z_pos z_err
  have h1c2_pos : 0 < 1 - c ^ 2 := by nlinarith
  set s := Real.sqrt (1 - c ^ 2)
  have hs_pos : 0 < s := Real.sqrt_pos.mpr h1c2_pos
  have hs_sq : s ^ 2 = 1 - c ^ 2 := Real.sq_sqrt (le_of_lt h1c2_pos)
  set v_perp := geodesicTangent z_pos z_err
  set γ := geodesicArc z_pos z_err
  have hv_dot_err : dotProduct z_err v_perp = 0 := by
    unfold v_perp geodesicTangent
    rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      hz_err, dotProduct_comm z_err z_pos]
    ring
  have hv_dot_pos : dotProduct z_pos v_perp = s := by
    unfold v_perp geodesicTangent
    rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, smul_eq_mul, hz_pos]
    change (1 / s) * (1 - c * c) = s
    field_simp [hs_pos.ne']
    linarith [hs_sq]
  have hv_unit : dotProduct v_perp v_perp = 1 := by
    unfold v_perp geodesicTangent
    rw [dotProduct_smul, smul_dotProduct, dotProduct_sub, sub_dotProduct, sub_dotProduct,
      dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hz_pos, hz_err, dotProduct_comm z_err z_pos]
    change (1 / s) * ((1 / s) * (1 - c * c - (c * c - c * (c * 1)))) = 1
    field_simp [hs_pos.ne']
    linarith [hs_sq]
  have hγ_unit : ∀ θ : ℝ, dotProduct (γ θ) (γ θ) = 1 :=
    fun θ => unit_cos_sin_arc hz_err hv_unit hv_dot_err θ
  have hγ_zero : γ 0 = z_err := by
    unfold γ geodesicArc
    simp [Real.cos_zero, Real.sin_zero]
  have hγ_arccos : γ (Real.arccos c) = z_pos := by
    unfold γ geodesicArc
    rw [Real.cos_arccos (by linarith) (le_of_lt hc1), Real.sin_arccos]
    change c • z_err + s • ((1 / s) • (z_pos - c • z_err)) = z_pos
    rw [smul_smul, mul_one_div_cancel hs_pos.ne', one_smul]
    abel
  have hforce_dot_any : ∀ β : ℝ,
      dotProduct (contrastiveDescentForce β z_pos z_err z_err) v_perp = c * s := by
    intro β
    unfold contrastiveDescentForce tangProj contrastiveGrad
    have hsub : (-(fun k =>
        ((-(dotProduct z_pos z_err)) • z_pos + (β * dotProduct z_err z_err) • z_err) k
          - dot ((-(dotProduct z_pos z_err)) • z_pos + (β * dotProduct z_err z_err) • z_err) z_err * z_err k))
        = c • (z_pos - c • z_err) := by
      funext k
      have hdot_eq : dot ((-(dotProduct z_pos z_err)) • z_pos + (β * dotProduct z_err z_err) • z_err) z_err
          = -c ^ 2 + β := by
        unfold dot
        change dotProduct ((-c) • z_pos + (β * dotProduct z_err z_err) • z_err) z_err = _
        rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, hz_err]
        dsimp only [c]; ring
      rw [hdot_eq, hz_err]
      simp only [Pi.neg_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      dsimp only [c]; ring
    rw [hsub, smul_dotProduct, sub_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul,
      hv_dot_pos, hv_dot_err]
    ring
  have hforce_dot : dotProduct (contrastiveDescentForce α z_pos z_err z_err) v_perp = c * s :=
    hforce_dot_any α
  have hforce_indep : dotProduct (contrastiveDescentForce α z_pos z_err z_err) v_perp
      = dotProduct (contrastiveDescentForce 0 z_pos z_err z_err) v_perp :=
    (hforce_dot_any α).trans (hforce_dot_any 0).symm
  have hcs_pos : 0 < c * s := mul_pos hc0 hs_pos
  have hγ_energy : (fun θ : ℝ => contrastiveEnergy α z_pos z_err (γ θ))
      = fun θ : ℝ => -(1 / 2 : ℝ) * (c * Real.cos θ + s * Real.sin θ) ^ 2
          + (α / 2 : ℝ) * (Real.cos θ) ^ 2 := by
    funext θ
    unfold contrastiveEnergy γ geodesicArc
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_add, dotProduct_smul,
      dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      hv_dot_pos, hz_err, hv_dot_err]
    dsimp only [c]; ring
  have hgd := geodesic_energy_derivs (c := c) (α := α) hs_pos
  have hinterior : 0 < α → ∀ θ : ℝ, 0 < θ → θ < Real.arccos c →
      -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ) < 0 ∧
      (-(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          - α * Real.cos θ * Real.sin θ)
        - (-(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ))
        = -α * Real.cos θ * Real.sin θ ∧
      (-(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
          - α * Real.cos θ * Real.sin θ)
        < -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ) := by
    intro hα θ hθ0 hθ_lt
    have harccos_lt : Real.arccos c < Real.pi / 2 := by
      rw [← Real.arccos_zero]
      exact Real.arccos_lt_arccos (by linarith) hc0 (le_of_lt hc1)
    have hθ_lt_pi2 : θ < Real.pi / 2 := lt_trans hθ_lt harccos_lt
    have hcos_pos : 0 < Real.cos θ :=
      Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], hθ_lt_pi2⟩
    have hsin_pos : 0 < Real.sin θ :=
      Real.sin_pos_of_pos_of_lt_pi hθ0 (by linarith [Real.pi_pos])
    have hcosφ : Real.cos (Real.arccos c) = c := Real.cos_arccos (by linarith) (le_of_lt hc1)
    have hsinφ : Real.sin (Real.arccos c) = s := Real.sin_arccos c
    have hterm1 : c * Real.cos θ + s * Real.sin θ = Real.cos (Real.arccos c - θ) := by
      rw [Real.cos_sub, hcosφ, hsinφ]
    have hterm2 : -c * Real.sin θ + s * Real.cos θ = Real.sin (Real.arccos c - θ) := by
      rw [Real.sin_sub, hsinφ, hcosφ]; ring
    have hcos_sub_pos : 0 < Real.cos (Real.arccos c - θ) :=
      Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], by linarith⟩
    have hsin_sub_pos : 0 < Real.sin (Real.arccos c - θ) :=
      Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
    have hf0_neg : -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ) < 0 := by
      rw [hterm1, hterm2]
      have hp : 0 < Real.cos (Real.arccos c - θ) * Real.sin (Real.arccos c - θ) :=
        mul_pos hcos_sub_pos hsin_sub_pos
      linarith
    have hprod_pos : 0 < α * Real.cos θ * Real.sin θ := mul_pos (mul_pos hα hcos_pos) hsin_pos
    exact ⟨hf0_neg, by ring, by linarith⟩
  have hf'_target :
      -(c * Real.cos (Real.arccos c) + s * Real.sin (Real.arccos c)) *
        (-c * Real.sin (Real.arccos c) + s * Real.cos (Real.arccos c))
        - α * Real.cos (Real.arccos c) * Real.sin (Real.arccos c) = -α * c * s := by
    rw [Real.cos_arccos (by linarith) (le_of_lt hc1), Real.sin_arccos]
    change -(c * c + s * s) * (-c * s + s * c) - α * c * s = -α * c * s
    ring
  refine ⟨hγ_unit, hγ_zero, hγ_arccos, hforce_dot, hforce_indep, hcs_pos, ?_⟩
  rw [hγ_energy]
  refine ⟨hgd.1, hgd.2.1, ?_, hinterior, hf'_target, hgd.2.2,
    ⟨fun h => by linarith, fun h => by linarith⟩, fun h => by nlinarith⟩
  simp only [Real.cos_zero, Real.sin_zero]
  linarith

/-- **THEOREM 5 (CONTRASTIVE DARK-KNOWLEDGE TRAJECTORY BASIN SEPARATION & DUAL
`MotherPrimitive` / `BridgeLohe.loheRHS` SPINE ROOTING).**
1. **(a) Curated positive-only (`α = 0`) transverse attraction & uncurated both-positive (`α = -1`)
   midpoint hallucination:**
   for unit `z_pos, z_err` with positive overlap `0 < c := z_pos ⬝ᵥ z_err < 1` and unit spherical
   midpoint `m_unit := sphereMidpoint z_pos z_err`:
   - under curated positive-only coupling `posOnlyEnergy` (`α = 0`), `posOnlyEnergy z_pos z_err = -(1/2) c² < 0`
     sits strictly below orthogonal states, any query `x` closer to `z_err` than `z_pos` has lower
     unweighted energy at `z_err`, and along every transverse geodesic `η(θ)` (`w ⊥ z_pos, z_err`),
     `z_err` is a strict global transverse minimizer (`g'(0) = 0, g''(0) = +c² > 0`,
     `∀ θ, sin θ ≠ 0 → E⁺(z_err) < E⁺(η θ)`); meanwhile `z_err` is NOT a critical point along the
     geodesic `γ` toward `z_pos` (`f'_0(0) = -c √(1 - c²) < 0`, proved explicitly);
   - under uncurated both-positive coupling (`α = -1`, reinforcing both `z_pos` and `z_err`
     positively), `z_pos` and `z_err` are energy-degenerate AND `m_unit` strictly beats `z_pos`
     (`E(-1; m_unit) - E(-1; z_pos) = -(c (1 - c)) / 2 < 0`, a genuine midpoint hallucination basin);
2. **(b) Contrastive energy `J^+ - α J^-` exact midpoint threshold, margin widening, Goldilocks window,
   interior geodesic acceleration, target bias & transverse flip:**
   - exact basin values `E_contrast(z_pos) = -(1 - α c²)/2`, `E_contrast(z_err) = (α - c²)/2`,
     `E_contrast(m_unit) = ((α - 1)/4)(1 + c)`, and amplified gap `((1 + α)/2)(1 - c²)`;
   - sharp midpoint-ordering iff criteria `E_contrast(z_pos) < E_contrast(m_unit) ↔ 0 < 1 + α * (1 + 2 * c)`
     and `E_contrast(m_unit) < E_contrast(z_err) ↔ 0 < α + 1 + 2 * c`; curated positive-only `α = 0`
     already removes the `α = -1` midpoint hallucination (`E⁺(z_pos) < E⁺(m_unit) < E⁺(z_err)`), while
     contrastive `α > 0` strictly widens the total gap AND both midpoint margins relative to `α = 0`;
   - exact orthogonal-baseline flip `0 < E_contrast(z_err) ↔ c² < α`, exact target negativity
     `E_contrast(z_pos) < 0 ↔ α * c² < 1`, and explicit proof that `α = 1` lies strictly inside the
     nonempty Goldilocks window `(c², 1 / c²)` (`E_1(z_pos) < 0 < E_1(z_err)`);
   - along the unit great-circle geodesic `γ(θ)` from `z_err` (`0`) to `z_pos` (`arccos c`):
     endpoint slope `-c √(1 - c²) < 0` and tangent descent alignment `c √(1 - c²)` are identical for
     every `α` (including `α = 0`), while contrastive `α > 0` strictly accelerates the already-negative
     geodesic descent at EVERY interior point `θ ∈ (0, arccos c)`
     (`f'_α(θ) < f'_0(θ) < 0`, `f'_α(θ) - f'_0(θ) = -α cos θ sin θ < 0`), lowers endpoint curvature to
     `2 c² - 1 - α` (`< 0 ↔ 2 c² - 1 < α`, in particular `< 0` whenever `c² < α`), and yields exact
     target-point slope `f'_α(arccos c) = -α c √(1 - c²)` (disclosing nonzero target bias whenever `α ≠ 0`);
   - exact transverse destabilization flip: `g'(0) = 0, g''(0) = c² - α` (`< 0 ↔ c² < α`), and
     strict global transverse repulsion `∀ θ, sin θ ≠ 0 → E_contrast(η θ) < E_contrast(z_err)` iff
     `c² < α`;
3. **(c) Dual Spine Rooting (`MotherPrimitive.motherEnergy` & `SU(2) ≅ S³` `BridgeLohe.loheRHS`):**
   - exact arbitrary-`D` bilinear `MotherPrimitive.motherEnergy` polarization identity on
     `procrustesBondCoupling : Coupling (Fin 2)` with real symmetric `contrastiveCouplingMat α z_pos z_err`;
   - exact `ℍ ≅ S³ ≅ SU(2)` ambient `HasGradientAt`, unique induced-metric constrained gradient
     `∃! t, IsConstrainedGradientFor (quatContrastiveEnergy α q_pos q_err) q t`, exact match
     `-t = BridgeLohe.loheRHS q (quatContrastiveGrad α q_pos q_err q)`, and exact coordinate
     correspondence with `contrastiveDescentForce`. -/
theorem contrastive_trajectory_basin_separation :
    -- (a) Curated positive-only (α = 0) transverse attraction & uncurated both-positive (α = -1) midpoint hallucination
    (∀ {D : ℕ} (z_pos z_err : Fin D → ℝ),
      dotProduct z_pos z_pos = 1 → dotProduct z_err z_err = 1 →
      0 < dotProduct z_pos z_err → dotProduct z_pos z_err < 1 →
      let c := dotProduct z_pos z_err
      let s := Real.sqrt (1 - c ^ 2)
      let m_unit := sphereMidpoint z_pos z_err
      posOnlyEnergy z_pos z_err = -(1 / 2 : ℝ) * c ^ 2 ∧
      posOnlyEnergy z_pos z_err < 0 ∧
      (∀ w : Fin D → ℝ, dotProduct z_pos w = 0 → posOnlyEnergy z_pos z_err < posOnlyEnergy z_pos w) ∧
      (∀ x : Fin D → ℝ, 0 < dotProduct z_pos x → dotProduct z_pos x < dotProduct z_err x →
        posOnlyEnergy z_err x < posOnlyEnergy z_pos x) ∧
      -- Explicit α = 0 identification: curated positive-only already has nonzero geodesic descent at z_err
      (∀ z : Fin D → ℝ, contrastiveEnergy 0 z_pos z_err z = posOnlyEnergy z_pos z) ∧
      HasDerivAt (fun θ => posOnlyEnergy z_pos (geodesicArc z_pos z_err θ)) (-c * s) 0 ∧
      -- Uncurated both-positive coupling (α = -1): spherical midpoint strictly beats z_pos & z_err
      dotProduct m_unit m_unit = 1 ∧
      contrastiveEnergy (-1) z_pos z_err z_pos = contrastiveEnergy (-1) z_pos z_err z_err ∧
      contrastiveEnergy (-1) z_pos z_err m_unit - contrastiveEnergy (-1) z_pos z_err z_pos
        = -(c * (1 - c)) / 2 ∧
      contrastiveEnergy (-1) z_pos z_err m_unit < contrastiveEnergy (-1) z_pos z_err z_pos ∧
      -- Transverse strict global minimizer under α = 0
      (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
        let g : ℝ → ℝ := fun θ => posOnlyEnergy z_pos (transverseArc z_err w θ)
        let g' : ℝ → ℝ := fun θ => c ^ 2 * Real.cos θ * Real.sin θ
        (∀ θ, HasDerivAt g (g' θ) θ) ∧
        g' 0 = 0 ∧
        HasDerivAt g' (c ^ 2) 0 ∧
        0 < c ^ 2 ∧
        ∀ θ : ℝ, Real.sin θ ≠ 0 → g 0 < g θ)) ∧
    -- (b) Contrastive energy gap, exact midpoint thresholds, Goldilocks window, interior acceleration, target bias & transverse flip
    (∀ {D : ℕ} (α : ℝ) (z_pos z_err : Fin D → ℝ),
      dotProduct z_pos z_pos = 1 → dotProduct z_err z_err = 1 →
      0 < dotProduct z_pos z_err → dotProduct z_pos z_err < 1 →
      let c := dotProduct z_pos z_err
      let s := Real.sqrt (1 - c ^ 2)
      let v_perp := geodesicTangent z_pos z_err
      let γ := geodesicArc z_pos z_err
      let m_unit := sphereMidpoint z_pos z_err
      contrastiveEnergy α z_pos z_err z_pos = -(1 - α * c ^ 2) / 2 ∧
      contrastiveEnergy α z_pos z_err z_err = (α - c ^ 2) / 2 ∧
      contrastiveEnergy α z_pos z_err m_unit = ((α - 1) / 4) * (1 + c) ∧
      contrastiveEnergy α z_pos z_err z_err - contrastiveEnergy α z_pos z_err z_pos
        = ((1 + α) / 2) * (1 - c ^ 2) ∧
      -- Sharp midpoint-ordering thresholds (curated α = 0 already removes α = -1 hallucination)
      (contrastiveEnergy α z_pos z_err z_pos < contrastiveEnergy α z_pos z_err m_unit
        ↔ 0 < 1 + α * (1 + 2 * c)) ∧
      (contrastiveEnergy α z_pos z_err m_unit < contrastiveEnergy α z_pos z_err z_err
        ↔ 0 < α + 1 + 2 * c) ∧
      (posOnlyEnergy z_pos z_pos < posOnlyEnergy z_pos m_unit ∧
        posOnlyEnergy z_pos m_unit < posOnlyEnergy z_pos z_err) ∧
      -- Contrastive α > 0 strictly widens the total gap AND both midpoint margins relative to α = 0
      (0 < α →
        posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos z_pos
          < contrastiveEnergy α z_pos z_err z_err - contrastiveEnergy α z_pos z_err z_pos ∧
        posOnlyEnergy z_pos m_unit - posOnlyEnergy z_pos z_pos
          < contrastiveEnergy α z_pos z_err m_unit - contrastiveEnergy α z_pos z_err z_pos ∧
        posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos m_unit
          < contrastiveEnergy α z_pos z_err z_err - contrastiveEnergy α z_pos z_err m_unit) ∧
      (0 < contrastiveEnergy α z_pos z_err z_err ↔ c ^ 2 < α) ∧
      (contrastiveEnergy α z_pos z_err z_pos < 0 ↔ α * c ^ 2 < 1) ∧
      (c ^ 2 < α → α * c ^ 2 < 1 →
        contrastiveEnergy α z_pos z_err z_pos < 0 ∧ 0 < contrastiveEnergy α z_pos z_err z_err) ∧
      -- Non-empty Goldilocks window explicitly witnessed at α = 1
      (c ^ 2 < (1 : ℝ) ∧ (1 : ℝ) * c ^ 2 < 1 ∧
        contrastiveEnergy 1 z_pos z_err z_pos < 0 ∧ 0 < contrastiveEnergy 1 z_pos z_err z_err) ∧
      -- Geodesic arc γ from z_err to z_pos (α-independent endpoint slope, α-accelerated interior descent, target bias)
      ((∀ θ : ℝ, dotProduct (γ θ) (γ θ) = 1) ∧
        γ 0 = z_err ∧
        γ (Real.arccos c) = z_pos ∧
        dotProduct (contrastiveDescentForce α z_pos z_err z_err) v_perp = c * s ∧
        dotProduct (contrastiveDescentForce α z_pos z_err z_err) v_perp
          = dotProduct (contrastiveDescentForce 0 z_pos z_err z_err) v_perp ∧
        0 < c * s ∧
        let f : ℝ → ℝ := fun θ => contrastiveEnergy α z_pos z_err (γ θ)
        let f' : ℝ → ℝ := fun θ =>
          -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
            - α * Real.cos θ * Real.sin θ
        let f'_0 : ℝ → ℝ := fun θ =>
          -(c * Real.cos θ + s * Real.sin θ) * (-c * Real.sin θ + s * Real.cos θ)
        (∀ θ, HasDerivAt f (f' θ) θ) ∧
        f' 0 = -c * s ∧
        f' 0 < 0 ∧
        (0 < α → ∀ θ : ℝ, 0 < θ → θ < Real.arccos c →
          f'_0 θ < 0 ∧ f' θ - f'_0 θ = -α * Real.cos θ * Real.sin θ ∧ f' θ < f'_0 θ) ∧
        f' (Real.arccos c) = -α * c * s ∧
        HasDerivAt f' (2 * c ^ 2 - 1 - α) 0 ∧
        (2 * c ^ 2 - 1 - α < 0 ↔ 2 * c ^ 2 - 1 < α) ∧
        (c ^ 2 < α → 2 * c ^ 2 - 1 - α < 0)) ∧
      -- Transverse arc η orthogonal to span(z_pos, z_err)
      (∀ w : Fin D → ℝ, dotProduct w w = 1 → dotProduct z_pos w = 0 → dotProduct z_err w = 0 →
        let η := transverseArc z_err w
        let g : ℝ → ℝ := fun θ => contrastiveEnergy α z_pos z_err (η θ)
        let g' : ℝ → ℝ := fun θ => -(α - c ^ 2) * Real.cos θ * Real.sin θ
        (∀ θ : ℝ, dotProduct (η θ) (η θ) = 1) ∧
        η 0 = z_err ∧
        (∀ θ : ℝ, g θ = ((α - c ^ 2) / 2) * (Real.cos θ) ^ 2) ∧
        (∀ θ : ℝ, HasDerivAt g (g' θ) θ) ∧
        g' 0 = 0 ∧
        HasDerivAt g' (c ^ 2 - α) 0 ∧
        (c ^ 2 - α < 0 ↔ c ^ 2 < α) ∧
        ((∀ θ : ℝ, Real.sin θ ≠ 0 → g θ < g 0) ↔ c ^ 2 < α))) ∧
    -- (c1) Arbitrary-D MotherPrimitive.motherEnergy rooting on procrustesBondCoupling
    (∀ {D : ℕ} (α : ℝ) (z_pos z_err z : Fin D → ℝ),
      contrastiveEnergy α z_pos z_err z
        = (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (contrastiveCouplingMat α z_pos z_err))
            ![embedRectToComplex (colVec z), embedRectToComplex (colVec z)]) ∧
    -- (c2) Genuine SU(2) ≅ S³ BridgeLohe.loheRHS constrained-gradient flow rooting on ℍ
    (∀ (α : ℝ) (q_pos q_err q : ℍ),
      inner ℝ q q = 1 →
      (∀ x : ℍ, quatContrastiveEnergy α q_pos q_err x
        = contrastiveEnergy α (quatCoords q_pos) (quatCoords q_err) (quatCoords x)) ∧
      HasGradientAt (quatContrastiveEnergy α q_pos q_err) (quatContrastiveGrad α q_pos q_err q) q ∧
      (∃! t : ℍ, IsConstrainedGradientFor (quatContrastiveEnergy α q_pos q_err) q t) ∧
      (∀ t : ℍ, IsConstrainedGradientFor (quatContrastiveEnergy α q_pos q_err) q t →
        -t = loheRHS q (quatContrastiveGrad α q_pos q_err q)) ∧
      quatCoords (loheRHS q (quatContrastiveGrad α q_pos q_err q))
        = contrastiveDescentForce α (quatCoords q_pos) (quatCoords q_err) (quatCoords q)) := by
  refine ⟨fun z_pos z_err hz_pos hz_err hc0 hc1 =>
      contrastive_part_a z_pos z_err hz_pos hz_err hc0 hc1, ?_, ?_, ?_⟩
  · -- (b) Contrastive energy gap, midpoint thresholds, Goldilocks window, interior acceleration, target bias & transverse flip
    intro D α z_pos z_err hz_pos hz_err hc0 hc1
    dsimp only
    set c := dotProduct z_pos z_err
    have hmid := sphereMidpoint_props z_pos z_err hz_pos hz_err hc0
    have hE_pos : contrastiveEnergy α z_pos z_err z_pos = -(1 - α * c ^ 2) / 2 := by
      unfold contrastiveEnergy
      rw [hz_pos, dotProduct_comm z_err z_pos]
      dsimp only [c]; ring
    have hE_err : contrastiveEnergy α z_pos z_err z_err = (α - c ^ 2) / 2 := by
      unfold contrastiveEnergy
      rw [hz_err]
      dsimp only [c]; ring
    have hE_mid : contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err) = ((α - 1) / 4) * (1 + c) :=
      hmid.2.2.2 α
    have hgap : contrastiveEnergy α z_pos z_err z_err - contrastiveEnergy α z_pos z_err z_pos
        = ((1 + α) / 2) * (1 - c ^ 2) := by
      rw [hE_err, hE_pos]; ring
    have h1mc_pos : 0 < 1 - c := by linarith
    have hmid_pos_diff : contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err)
        - contrastiveEnergy α z_pos z_err z_pos = (1 - c) * (1 + α * (1 + 2 * c)) / 4 := by
      rw [hE_pos, hE_mid]; ring
    have hmid_err_diff : contrastiveEnergy α z_pos z_err z_err
        - contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err) = (1 - c) * (α + 1 + 2 * c) / 4 := by
      rw [hE_mid, hE_err]; ring
    have hmid_pos_iff : contrastiveEnergy α z_pos z_err z_pos
        < contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err) ↔ 0 < 1 + α * (1 + 2 * c) := by
      constructor
      · intro h
        have hpos : 0 < (1 - c) * (1 + α * (1 + 2 * c)) / 4 := by linarith
        nlinarith
      · intro h
        have hpos : 0 < (1 - c) * (1 + α * (1 + 2 * c)) / 4 := by positivity
        linarith
    have hmid_err_iff : contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err)
        < contrastiveEnergy α z_pos z_err z_err ↔ 0 < α + 1 + 2 * c := by
      constructor
      · intro h
        have hpos : 0 < (1 - c) * (α + 1 + 2 * c) / 4 := by linarith
        nlinarith
      · intro h
        have hpos : 0 < (1 - c) * (α + 1 + 2 * c) / 4 := by positivity
        linarith
    have hE0_pos : posOnlyEnergy z_pos z_pos = -(1 / 2 : ℝ) := by
      unfold posOnlyEnergy; rw [hz_pos]; ring
    have hE0_err : posOnlyEnergy z_pos z_err = -(1 / 2 : ℝ) * c ^ 2 := rfl
    have hE0_mid : posOnlyEnergy z_pos (sphereMidpoint z_pos z_err) = -(1 / 4 : ℝ) * (1 + c) := by
      have h0 := hmid.2.2.2 0
      unfold contrastiveEnergy at h0
      unfold posOnlyEnergy
      linarith
    have hmid_pos0 : posOnlyEnergy z_pos z_pos < posOnlyEnergy z_pos (sphereMidpoint z_pos z_err) ∧
        posOnlyEnergy z_pos (sphereMidpoint z_pos z_err) < posOnlyEnergy z_pos z_err := by
      rw [hE0_pos, hE0_mid, hE0_err]
      constructor <;> nlinarith
    have hamp : 0 < α →
        posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos z_pos
          < contrastiveEnergy α z_pos z_err z_err - contrastiveEnergy α z_pos z_err z_pos ∧
        posOnlyEnergy z_pos (sphereMidpoint z_pos z_err) - posOnlyEnergy z_pos z_pos
          < contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err) - contrastiveEnergy α z_pos z_err z_pos ∧
        posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos (sphereMidpoint z_pos z_err)
          < contrastiveEnergy α z_pos z_err z_err - contrastiveEnergy α z_pos z_err (sphereMidpoint z_pos z_err) := by
      intro hα
      refine ⟨?_, ?_, ?_⟩
      · rw [hgap, hE0_err, hE0_pos]; nlinarith
      · rw [hmid_pos_diff, hE0_mid, hE0_pos]
        have h2 : 0 < α * (1 - c) * (1 + 2 * c) / 4 := by
          have : 0 < 1 + 2 * c := by linarith
          positivity
        linarith
      · rw [hmid_err_diff, hE0_err, hE0_mid]
        have h2 : 0 < α * (1 - c) / 4 := by positivity
        nlinarith
    have hflip_err : 0 < contrastiveEnergy α z_pos z_err z_err ↔ c ^ 2 < α := by
      rw [hE_err]; constructor <;> intro h <;> linarith
    have hflip_pos : contrastiveEnergy α z_pos z_err z_pos < 0 ↔ α * c ^ 2 < 1 := by
      rw [hE_pos]; constructor <;> intro h <;> linarith
    have hgold : c ^ 2 < α → α * c ^ 2 < 1 →
        contrastiveEnergy α z_pos z_err z_pos < 0 ∧ 0 < contrastiveEnergy α z_pos z_err z_err :=
      fun h1 h2 => ⟨hflip_pos.mpr h2, hflip_err.mpr h1⟩
    have hgold1 : c ^ 2 < (1 : ℝ) ∧ (1 : ℝ) * c ^ 2 < 1 ∧
        contrastiveEnergy 1 z_pos z_err z_pos < 0 ∧ 0 < contrastiveEnergy 1 z_pos z_err z_err := by
      have hc2_lt1 : c ^ 2 < 1 := by nlinarith
      have hp1 : contrastiveEnergy 1 z_pos z_err z_pos = -(1 - c ^ 2) / 2 := by
        unfold contrastiveEnergy; rw [hz_pos, dotProduct_comm z_err z_pos]; dsimp only [c]; ring
      have he1 : contrastiveEnergy 1 z_pos z_err z_err = (1 - c ^ 2) / 2 := by
        unfold contrastiveEnergy; rw [hz_err]; dsimp only [c]; ring
      exact ⟨hc2_lt1, by linarith, by rw [hp1]; linarith, by rw [he1]; linarith⟩
    refine ⟨hE_pos, hE_err, hE_mid, hgap, hmid_pos_iff, hmid_err_iff, hmid_pos0, hamp,
      hflip_err, hflip_pos, hgold, hgold1,
      contrastive_part_b_geodesic α z_pos z_err hz_pos hz_err hc0 hc1,
      fun w hw hw_pos hw_err => contrastive_part_b_transverse α z_pos z_err hz_err w hw hw_pos hw_err⟩
  · -- (c1) Arbitrary-D MotherPrimitive.motherEnergy rooting
    intro D α z_pos z_err z
    rw [motherEnergy_colVec_eq]
    unfold contrastiveEnergy contrastiveCouplingMat
    rw [Matrix.sub_mulVec, Matrix.smul_mulVec, vecMulVec_mulVec_apply, vecMulVec_mulVec_apply,
      dotProduct_sub, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, dotProduct_comm z z_pos, dotProduct_comm z z_err]
    ring
  · -- (c2) Genuine SU(2) ≅ S³ BridgeLohe.loheRHS constrained-gradient flow rooting on ℍ
    intro α q_pos q_err q hq
    have hcoord_E : ∀ x : ℍ, quatContrastiveEnergy α q_pos q_err x
        = contrastiveEnergy α (quatCoords q_pos) (quatCoords q_err) (quatCoords x) := by
      intro x
      unfold quatContrastiveEnergy contrastiveEnergy
      rw [inner_quat_eq_dot_quatCoords q_pos x, inner_quat_eq_dot_quatCoords q_err x]
    have hgrad : HasGradientAt (quatContrastiveEnergy α q_pos q_err)
        (quatContrastiveGrad α q_pos q_err q) q :=
      hasGradientAt_quatContrastiveEnergy α q_pos q_err q
    have hnorm_q : ‖q‖ = 1 := by
      have hsq : ‖q‖ ^ 2 = 1 := by rw [← real_inner_self_eq_norm_sq, hq]
      nlinarith [norm_nonneg q]
    have hcg : IsConstrainedGradientFor (quatContrastiveEnergy α q_pos q_err) q
        (projTangent q (quatContrastiveGrad α q_pos q_err q)) :=
      HasGradientAt.isConstrainedGradient_sphere hnorm_q hgrad
    have huniq : ∀ t : ℍ, IsConstrainedGradientFor (quatContrastiveEnergy α q_pos q_err) q t →
        t = projTangent q (quatContrastiveGrad α q_pos q_err q) := by
      intro t ht
      have h1 : IsConstrainedGradient q (quatContrastiveGrad α q_pos q_err q) t := by
        refine ⟨ht.1, fun v hv => ?_⟩
        rw [ht.2 v hv, hgrad.hasFDerivAt.fderiv, toDual_apply_apply]
      exact h1.unique (isConstrainedGradient_projTangent hnorm_q (quatContrastiveGrad α q_pos q_err q))
    have hlohe : ∀ t : ℍ, IsConstrainedGradientFor (quatContrastiveEnergy α q_pos q_err) q t →
        -t = loheRHS q (quatContrastiveGrad α q_pos q_err q) := by
      intro t ht
      rw [huniq t ht, loheRHS_eq_neg_tangentProj hq, tangentProj_eq_projTangent]
    have hcoords : quatCoords (loheRHS q (quatContrastiveGrad α q_pos q_err q))
        = contrastiveDescentForce α (quatCoords q_pos) (quatCoords q_err) (quatCoords q) := by
      rw [loheRHS_eq_neg_tangentProj hq]
      unfold tangentProj quatContrastiveGrad contrastiveDescentForce tangProj contrastiveGrad
      rw [quatCoords_neg, quatCoords_sub, quatCoords_smul, quatCoords_add, quatCoords_smul,
        quatCoords_smul]
      have hinner_g : inner ℝ ((-(inner ℝ q_pos q)) • q_pos + (α * inner ℝ q_err q) • q_err) q
          = dot ((-(dotProduct (quatCoords q_pos) (quatCoords q))) • quatCoords q_pos
              + (α * dotProduct (quatCoords q_err) (quatCoords q)) • quatCoords q_err)
              (quatCoords q) := by
        rw [inner_quat_eq_dot_quatCoords, quatCoords_add, quatCoords_smul, quatCoords_smul,
          inner_quat_eq_dot_quatCoords q_pos q, inner_quat_eq_dot_quatCoords q_err q]
        rfl
      rw [hinner_g, inner_quat_eq_dot_quatCoords q_pos q, inner_quat_eq_dot_quatCoords q_err q]
      funext k
      simp [Pi.neg_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    exact ⟨hcoord_E, hgrad, ⟨projTangent q (quatContrastiveGrad α q_pos q_err q), hcg, huniq⟩,
      hlohe, hcoords⟩

end ContrastiveDarkKnowledgeBasin

/-! ============================================================================
    CONCRETE NON-VACUITY WITNESSES (EXERCISING ALL 5 HEADLINE THEOREMS)
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity witness for **Theorem 1** (`spectral_fiber_routing_overhead_and_truncation`):
- Two-tier non-uniform spectrum (`k = 2, m = 8, ε = 1/5`, so `p_core = 2/5 > 1/40 = p_tail`):
  verifies `IsPosProbSpectrum`, exact `dEff = 40 / 13`, `dEff < 25 / 8`, strict `dEff < dTotal`,
  `1 < fiberMultiplier`, `fiberMultiplier ≤ 10`, and `FiberBundle` core-truncation energies
  `4/5` (base) vs `1/5` (discarded routing fiber);
- Uniform spectrum `p_unif = ![1/2, 1/2]`: verifies exact equality `dTotal = dEff = 2` and
  `fiberMultiplier = 1`. -/
example :
    let p_two := twoTierSpectrum 2 8 (1 / 5)
    let p_unif : Fin 2 → ℝ := ![1 / 2, 1 / 2]
    let x_two : EuclideanSpace ℝ (Fin (2 + 8)) := WithLp.toLp 2 (fun i => Real.sqrt (p_two i))
    IsPosProbSpectrum p_two ∧
    dEff p_two = 40 / 13 ∧
    dEff p_two < 25 / 8 ∧
    dEff p_two < dTotal p_two ∧
    1 < fiberMultiplier p_two ∧
    fiberMultiplier p_two ≤ 10 ∧
    ‖baseProj (coordSubspace (coreModeSet 2 8)) x_two‖ ^ 2 = 4 / 5 ∧
    ‖fiberProj (coordSubspace (coreModeSet 2 8)) x_two‖ ^ 2 = 1 / 5 ∧
    dEff p_unif = 2 ∧
    dTotal p_unif = 2 ∧
    dTotal p_unif = dEff p_unif ∧
    fiberMultiplier p_unif = 1 := by
  dsimp only
  set p_two := twoTierSpectrum 2 8 (1 / 5)
  set p_unif : Fin 2 → ℝ := ![1 / 2, 1 / 2]
  set x_two : EuclideanSpace ℝ (Fin (2 + 8)) := WithLp.toLp 2 (fun i => Real.sqrt (p_two i))
  have hc2 := spectral_fiber_routing_overhead_and_truncation.2.2.2.1 2 8 (1 / 5)
    (by omega) (by omega) (by norm_num) (by norm_num)
  have ha_two := spectral_fiber_routing_overhead_and_truncation.1 p_two hc2.1
  have hdEff_val : dEff p_two = 40 / 13 := by
    rw [hc2.2.1]; norm_num
  have hdEff_cap : dEff p_two < 25 / 8 := by
    have h := hc2.2.2.2.2.1
    norm_num at h
    exact h
  have hstrict := hc2.2.2.2.2.2.2.1 (by norm_num)
  have hmult_le10 : fiberMultiplier p_two ≤ 10 := by
    have h := ha_two.2.2.2.2.2.2.2.2
    norm_num at h
    exact h
  have hx_sq : ∀ i : Fin (2 + 8), (x_two i) ^ 2 = p_two i := fun i =>
    Real.sq_sqrt (le_of_lt (hc2.1.1 i))
  have htrunc := hc2.2.2.2.2.2.2.2 x_two hx_sq
  have hunif_pos : IsPosProbSpectrum p_unif := by
    refine ⟨fun i => by fin_cases i <;> simp [p_unif], ?_⟩
    simp [p_unif, Fin.sum_univ_two]; norm_num
  have hunif_eq : ∀ i j : Fin 2, p_unif i = p_unif j := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [p_unif]
  have hb_unif := spectral_fiber_routing_overhead_and_truncation.2.1 p_unif hunif_pos
  have hdEff_unif : dEff p_unif = 2 := by
    unfold dEff; simp [p_unif, Fin.sum_univ_two]; norm_num
  have hdTot_unif : dTotal p_unif = 2 := by
    have h := hb_unif.2.2.1.mpr hunif_eq
    norm_num at h
    exact h
  exact ⟨hc2.1, hdEff_val, hdEff_cap, hstrict.1, hstrict.2, hmult_le10,
    by linarith [htrunc.1], htrunc.2, hdEff_unif, hdTot_unif,
    hb_unif.1.mpr hunif_eq, hb_unif.2.1.mpr hunif_eq⟩

/-- Non-vacuity witness for **Theorem 2** (`continuous_curve_ema_geodesic_pivot_and_bundle_lift`):
- Constant-concept arc `b₀ = ![1, 0] → u = ![3/5, 4/5]` (`lam = 1/2`): unit norm at `t = 1` AND
  strictly increasing alignment `b_0 ⬝ᵥ u < b_1 ⬝ᵥ u`;
- Sharp antipodal-avoidance boundary witness: `emaRaw (1/2) ![1, 0] (fun _ => ![-1, 0]) 1 = 0`;
- Sharp orthogonal pivot `u₁ = ![1, 0] → u₂ = ![0, 1]` (`lam = 1/2`, `ε₀ = 1`, `T = 4`):
  exact raw deflection `1/2`, exact normalized deflection `1 / √2`, exact Sherman–Morrison scores
  `1/5` vs `1`, AND strict `CausalBurgSM` innovation jump `log (6 / 5) < log 2`;
- Constructive `SO(3)` non-Abelian vertical fiber lift separating swapped 2-step base streams by `√2`. -/
example :
    let u₁ : Fin 2 → ℝ := ![1, 0]
    let u₂ : Fin 2 → ℝ := ![0, 1]
    let u_arc : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let S4 := causalGramSum 1 (fun _ => u₁) 4
    let e0b : Fin 2 → ℝ := Pi.single (0 : Fin 2) 1
    let e1b : Fin 2 → ℝ := Pi.single (1 : Fin 2) 1
    let f₀ : Fin 3 → ℝ := Pi.single (0 : Fin 3) 1
    let sector : (Fin 2 → ℝ) → Bool := fun b => decide (b 0 < b 1)
    let Q : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun s => if s then gaugeRot12 3 else gaugeRot01 3
    let u_ab : ℕ → Fin 2 → ℝ := fun t => if t = 1 then e0b else e1b
    let u_ba : ℕ → Fin 2 → ℝ := fun t => if t = 1 then e1b else e0b
    euclidNorm (emaBaseCurve (1 / 2) u₁ (fun _ => u_arc) 1) = 1 ∧
    dotProduct (emaBaseCurve (1 / 2) u₁ (fun _ => u_arc) 0) u_arc
      < dotProduct (emaBaseCurve (1 / 2) u₁ (fun _ => u_arc) 1) u_arc ∧
    emaRaw (1 / 2) u₁ (fun _ => -u₁) 1 = 0 ∧
    euclidNorm (orthDeflection u₁ ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂)) = 1 / 2 ∧
    euclidNorm (orthDeflection u₁ (sphereNormalize ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂)))
      = 1 / Real.sqrt 2 ∧
    Real.log (1 + dotProduct u₁ (S4⁻¹ *ᵥ u₁)) < Real.log (1 + dotProduct u₂ (S4⁻¹ *ᵥ u₂)) ∧
    dotProduct u₁ (S4⁻¹ *ᵥ u₁) = 1 / 5 ∧
    dotProduct u₂ (S4⁻¹ *ᵥ u₂) = 1 ∧
    (∀ s : Bool, IsOrthogonal (Q s) ∧ (Q s).det = 1) ∧
    euclidNorm ((liftedBundleTraj (1 / 4) sector Q u_ab ((1 / Real.sqrt 2) • (e0b + e1b), f₀) 2).2
        - (liftedBundleTraj (1 / 4) sector Q u_ba ((1 / Real.sqrt 2) • (e0b + e1b), f₀) 2).2)
      = Real.sqrt 2 := by
  dsimp only
  set u₁ : Fin 2 → ℝ := ![1, 0]
  set u₂ : Fin 2 → ℝ := ![0, 1]
  set u_arc : Fin 2 → ℝ := ![3 / 5, 4 / 5]
  have hu1 : dotProduct u₁ u₁ = 1 := by simp [u₁, dotProduct, Fin.sum_univ_two]
  have hu2 : dotProduct u₂ u₂ = 1 := by simp [u₂, dotProduct, Fin.sum_univ_two]
  have huarc : dotProduct u_arc u_arc = 1 := by simp [u_arc, dotProduct, Fin.sum_univ_two]; norm_num
  have hc_arc : dotProduct u₁ u_arc = 3 / 5 := by simp [u₁, u_arc, dotProduct, Fin.sum_univ_two]
  have hc_piv : dotProduct u₁ u₂ = 0 := by simp [u₁, u₂, dotProduct, Fin.sum_univ_two]
  have hne : u₁ ≠ u_arc := by intro h; have := congrFun h 1; simp [u₁, u_arc] at this; norm_num at this
  have ha := continuous_curve_ema_geodesic_pivot_and_bundle_lift.1 (1 / 2) u₁ u_arc
    (by norm_num) (by norm_num) hu1 huarc (by rw [hc_arc]; norm_num)
  have hb := continuous_curve_ema_geodesic_pivot_and_bundle_lift.2.1 (1 / 2) u₁ u₂
    (by norm_num) (by norm_num) hu1 hu2 (by rw [hc_piv]; norm_num) (by rw [hc_piv]; norm_num)
  have hsm := hb.2.2.2.2.2.2.2.2.2.2.2 1 4 (by norm_num) (by omega)
  have hantipodal : emaRaw (1 / 2) u₁ (fun _ => -u₁) 1 = 0 := by
    ext i; fin_cases i <;> (simp [emaRaw, u₁]; try norm_num)
  have hdefl_eq : euclidNorm (orthDeflection u₁ ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂)) = 1 / 2 := by
    rw [hb.2.2.2.2.1, hc_piv]; norm_num
  have hraw_norm_val : euclidNorm ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂) = 1 / Real.sqrt 2 := by
    unfold euclidNorm
    have hsq : dotProduct ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂)
        ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂) = 1 / 2 := by
      simp [u₁, u₂, dotProduct, Fin.sum_univ_two]; norm_num
    rw [hsq, Real.sqrt_div (by norm_num), Real.sqrt_one]
  have hdefl_norm_eq : euclidNorm (orthDeflection u₁ (sphereNormalize ((1 / 2 : ℝ) • u₁ + (1 - 1 / 2 : ℝ) • u₂)))
      = 1 / Real.sqrt 2 := by
    rw [hb.2.2.2.2.2.2.2.1, hc_piv, hraw_norm_val]
    have hrt_pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    have hrt_sq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    field_simp [hrt_pos.ne']
    norm_num [hrt_sq]
  have hq1 : dotProduct u₁ ((causalGramSum 1 (fun _ => u₁) 4)⁻¹ *ᵥ u₁) = 1 / 5 := by
    rw [hsm.2.1]; norm_num
  have hq2 : dotProduct u₂ ((causalGramSum 1 (fun _ => u₁) 4)⁻¹ *ᵥ u₂) = 1 := by
    rw [hsm.2.2.1, hc_piv]; norm_num
  have hc2 := continuous_curve_ema_geodesic_pivot_and_bundle_lift.2.2.2 2 3 (by omega) (by omega)
  exact ⟨(ha.1 1).2.2.2.2.1, ha.2.2.1 hne 0, hantipodal, hdefl_eq, hdefl_norm_eq,
    hsm.2.2.2.2.2, hq1, hq2, hc2.1, hc2.2⟩

/-- Non-vacuity witness for **Theorem 3** (`multistep_depth_attenuation_and_subspace_factored_stability`):
- Single-vector contractive recurrence (`α = 1/2, M = 1, h₀ = ![1, 0], e = ![0, 1]`): at depth `L = 2`,
  outer signal decays to `1/4` while interference rises to `3/2 > 1/4`;
- Subspace-factored block-orthogonal fiber (`D_out = 2, D_in = 3`, word `[true, false]` with `SO(3)`
  rotations `gaugeRot12 3, gaugeRot01 3`): outer slot and `MotherPrimitive` outer bond energy (`-1`)
  are preserved with ZERO attenuation while inner slot evolves isometrically (`euclidNorm = 1`);
- Like-for-like subspace-factored contractive-inner recurrence (`factoredContractiveRecurrence` at
  `α = 1/2, L = 2` with additive inner interference `1 • ![0, 1]`): outer slot stays `![1, 0]` with
  `MotherPrimitive` outer bond energy `-1` while inner slot obeys `contractiveRecurrence`;
- Multi-step error contrast at `K = 3, ε = 1/2`: exercises Part (c1-Frobenius) on a nontrivial orthogonal
  rotation pair (`Q_rot = !![24/25, -7/25; 7/25, 24/25]` vs `1`, Frobenius step error `2/5 ≤ 1/2`)
  achieving linear orthogonal cap `≤ 3/2`, strictly beaten by non-orthogonal `(3/2) • 1` exponential
  blowup `= 19/8 > 3/2`. -/
example :
    let h₀ : Fin 2 → ℝ := ![1, 0]
    let e : Fin 2 → ℝ := ![0, 1]
    let Q_in : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun b => if b then gaugeRot12 3 else gaugeRot01 3
    let v : Fin (2 + 3) → ℝ := concatVec ![1, 0] ![1, 0, 0]
    let M_w := relChain (fun a => innerSlotLift (D_out := 2) (Q_in a)) [true, false]
    let h_fact := factoredContractiveRecurrence (D_out := 2) (D_in := 2) (1 / 2)
      (fun _ => 1) (fun _ => (1 : ℝ) • e) (concatVec h₀ h₀) 2
    let Q_rot : Matrix (Fin 2) (Fin 2) ℝ := !![24 / 25, -(7 / 25); 7 / 25, 24 / 25]
    euclidNorm (contractiveSignal (1 / 2) (fun _ => 1) h₀ 2) = 1 / 4 ∧
    euclidNorm (contractiveInterference (1 / 2) (fun _ => 1) (fun _ => (1 : ℝ) • e) 2) = 3 / 2 ∧
    (∀ b : Bool, IsOrthogonal (Q_in b) ∧ (Q_in b).det = 1) ∧
    outerSlot (M_w *ᵥ v) = ![1, 0] ∧
    euclidNorm (innerSlot (M_w *ᵥ v)) = euclidNorm (innerSlot v) ∧
    euclidNorm (innerSlot (M_w *ᵥ v)) = 1 ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M_w)
        ![embedRectToComplex (colVec (concatVec ![1, 0] (0 : Fin 3 → ℝ))),
          embedRectToComplex (colVec v)] = -1 ∧
    outerSlot h_fact = h₀ ∧
    innerSlot h_fact = contractiveRecurrence (1 / 2) (fun _ => 1) (fun _ => (1 : ℝ) • e) h₀ 2 ∧
    motherEnergy (Spine.Kr procrustesBondCoupling)
        (procrustesConn (N := 1) (1 : Matrix (Fin (2 + 2)) (Fin (2 + 2)) ℝ))
        ![embedRectToComplex (colVec (concatVec h₀ (0 : Fin 2 → ℝ))),
          embedRectToComplex (colVec h_fact)] = -1 ∧
    IsOrthogonal Q_rot ∧
    Real.sqrt (PlatonicProcrustes.frobSq (Q_rot - 1)) = 2 / 5 ∧
    euclidNorm ((matChain (fun _ => Q_rot) 3 - matChain (fun _ => (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3) *ᵥ h₀)
      ≤ 3 / 2 ∧
    euclidNorm ((matChain (fun _ => (1 + (1 / 2 : ℝ)) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3
        - matChain (fun _ => (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3) *ᵥ h₀) = 19 / 8 ∧
    (3 : ℝ) * (1 / 2) * euclidNorm h₀
      < euclidNorm ((matChain (fun _ => (1 + (1 / 2 : ℝ)) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3
          - matChain (fun _ => (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3) *ᵥ h₀) := by
  dsimp only
  set h₀ : Fin 2 → ℝ := ![1, 0]
  set e : Fin 2 → ℝ := ![0, 1]
  set Q_in : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun b => if b then gaugeRot12 3 else gaugeRot01 3
  set v : Fin (2 + 3) → ℝ := concatVec ![1, 0] ![1, 0, 0]
  set Q_rot : Matrix (Fin 2) (Fin 2) ℝ := !![24 / 25, -(7 / 25); 7 / 25, 24 / 25]
  have hh0 : dotProduct h₀ h₀ = 1 := by simp [h₀, dotProduct, Fin.sum_univ_two]
  have hh0_norm : euclidNorm h₀ = 1 := by unfold euclidNorm; rw [hh0, Real.sqrt_one]
  have hh0_ne : h₀ ≠ 0 := by intro h; have := congrFun h 0; simp [h₀] at this
  have he : dotProduct e e = 1 := by simp [e, dotProduct, Fin.sum_univ_two]
  have he_norm : euclidNorm e = 1 := by unfold euclidNorm; rw [he, Real.sqrt_one]
  have ha := multistep_depth_attenuation_and_subspace_factored_stability.1 (1 / 2) 1
    (fun _ => 1) (fun _ => (1 : ℝ) • e) h₀ (by norm_num) (by norm_num)
    (fun _ => isOrthogonal_one) (fun _ => by rw [one_smul, he_norm])
  have hsig2 : euclidNorm (contractiveSignal (1 / 2) (fun _ => 1) h₀ 2) = 1 / 4 := by
    rw [(ha.1 2).2.1, hh0_norm]; norm_num
  have hint2 : euclidNorm (contractiveInterference (1 / 2) (fun _ => 1) (fun _ => (1 : ℝ) • e) 2) = 3 / 2 := by
    rw [contractiveInterference_const_id (by norm_num) e 2, euclidNorm_smul, he_norm]
    norm_num
  have hQin_so3 : ∀ b : Bool, IsOrthogonal (Q_in b) ∧ (Q_in b).det = 1 :=
    (continuous_curve_ema_geodesic_pivot_and_bundle_lift.2.2.2 2 3 (by omega) (by omega)).1
  have hQin_orth : ∀ b : Bool, IsOrthogonal (Q_in b) := fun b => (hQin_so3 b).1
  have hb1 := multistep_depth_attenuation_and_subspace_factored_stability.2.1 (D_out := 2)
    Q_in hQin_orth [true, false] v
  have hout : outerSlot (relChain (fun a => innerSlotLift (D_out := 2) (Q_in a)) [true, false] *ᵥ v) = ![1, 0] := by
    rw [hb1.2.2.2.1]; exact outerSlot_concat _ _
  have hinner_norm1 : euclidNorm (innerSlot (relChain (fun a => innerSlotLift (D_out := 2) (Q_in a)) [true, false] *ᵥ v)) = 1 := by
    rw [hb1.2.2.2.2.2.1, innerSlot_concat]
    unfold euclidNorm
    have hdot : dotProduct (![1, 0, 0] : Fin 3 → ℝ) ![1, 0, 0] = 1 := by
      simp [dotProduct, Fin.sum_univ_three]
    rw [hdot, Real.sqrt_one]
  have hmother : motherEnergy (Spine.Kr procrustesBondCoupling)
      (procrustesConn (N := 1) (relChain (fun a => innerSlotLift (D_out := 2) (Q_in a)) [true, false]))
      ![embedRectToComplex (colVec (concatVec ![1, 0] (0 : Fin 3 → ℝ))),
        embedRectToComplex (colVec v)] = -1 := by
    rw [(hb1.2.2.2.2.2.2.2.2.1 ![1, 0]).2, outerSlot_concat]
    simp [dotProduct, Fin.sum_univ_two]
  have hb2 := multistep_depth_attenuation_and_subspace_factored_stability.2.2.1 (D_out := 2) (D_in := 2)
    (1 / 2) 1 (fun _ => 1) (fun _ => (1 : ℝ) • e) (concatVec h₀ h₀)
    (by norm_num) (by norm_num) (fun _ => isOrthogonal_one) (fun _ => by rw [one_smul, he_norm]) 2
  have hfact_out : outerSlot (factoredContractiveRecurrence (1 / 2) (fun _ => 1) (fun _ => (1 : ℝ) • e)
      (concatVec h₀ h₀) 2) = h₀ := by
    rw [hb2.1, outerSlot_concat]
  have hfact_in : innerSlot (factoredContractiveRecurrence (1 / 2) (fun _ => 1) (fun _ => (1 : ℝ) • e)
      (concatVec h₀ h₀) 2) = contractiveRecurrence (1 / 2) (fun _ => 1) (fun _ => (1 : ℝ) • e) h₀ 2 := by
    rw [hb2.2.1, innerSlot_concat]
  have hfact_mother : motherEnergy (Spine.Kr procrustesBondCoupling)
      (procrustesConn (N := 1) (1 : Matrix (Fin (2 + 2)) (Fin (2 + 2)) ℝ))
      ![embedRectToComplex (colVec (concatVec h₀ (0 : Fin 2 → ℝ))),
        embedRectToComplex (colVec (factoredContractiveRecurrence (1 / 2) (fun _ => 1)
          (fun _ => (1 : ℝ) • e) (concatVec h₀ h₀) 2))] = -1 := by
    rw [hb2.2.2.2.2.2.2 h₀, outerSlot_concat, hh0]
  have hQrot_orth : IsOrthogonal Q_rot := by
    constructor <;>
    · ext i j; fin_cases i <;> fin_cases j <;>
        (simp [Q_rot, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_two]; norm_num)
  have hQrot_frob_eq : Real.sqrt (PlatonicProcrustes.frobSq (Q_rot - 1)) = 2 / 5 := by
    have hsq : PlatonicProcrustes.frobSq (Q_rot - 1) = (2 / 5 : ℝ) ^ 2 := by
      unfold PlatonicProcrustes.frobSq
      simp [Q_rot, Fin.sum_univ_two]; norm_num
    rw [hsq, Real.sqrt_sq (by norm_num)]
  have hQrot_frob : Real.sqrt (PlatonicProcrustes.frobSq (Q_rot - 1)) ≤ 1 / 2 := by
    rw [hQrot_frob_eq]; norm_num
  have hc1_lin : euclidNorm ((matChain (fun _ => Q_rot) 3 - matChain (fun _ => (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3) *ᵥ h₀)
      ≤ 3 / 2 := by
    have h := multistep_depth_attenuation_and_subspace_factored_stability.2.2.2.2.1 3 (1 / 2)
      (fun _ => (1 : Matrix (Fin 2) (Fin 2) ℝ)) (fun _ => Q_rot)
      (fun _ _ => ⟨isOrthogonal_one, hQrot_orth⟩) (fun _ _ => hQrot_frob) h₀
    rw [hh0_norm] at h
    have hrhs : ((3 : ℕ) : ℝ) * (1 / 2 : ℝ) * 1 = 3 / 2 := by norm_num
    rw [hrhs] at h
    exact h
  have hc2 := multistep_depth_attenuation_and_subspace_factored_stability.2.2.2.2.2 (D := 2) (1 / 2) (by norm_num)
  have hexp_19_8 : euclidNorm ((matChain (fun _ => (1 + (1 / 2 : ℝ)) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3
      - matChain (fun _ => (1 : Matrix (Fin 2) (Fin 2) ℝ)) 3) *ᵥ h₀) = 19 / 8 := by
    rw [hc2.2.1 3 h₀, hh0_norm]; norm_num
  exact ⟨hsig2, hint2, hQin_so3, hout, hb1.2.2.2.2.2.1, hinner_norm1, hmother, hfact_out, hfact_in,
    hfact_mother, hQrot_orth, hQrot_frob_eq, hc1_lin, hexp_19_8, hc2.2.2.1 3 h₀ (by omega) hh0_ne⟩

/-- Non-vacuity witness for **Theorem 4** (`origin_reflection_obstruction_and_affine_fiber_involution`):
Two orthogonal antonym domains in `ℝ³` sharing midpoint `m = ![1, 0, 0]` (`d₀ = ![0, 1/2, 0]`,
`d₁ = ![0, 0, 1/2]`):
- Origin-anchored Householder reflection along `q_mid = ![1, 0, 0]` (`det = -1`) strictly DEGRADES
  both pairs by exact squared delta `+4` each (`+8` ensemble degradation);
- Part (a3) & (a4): ANY unit axis `q` captures at most `1/2` of the 2-domain polarity variance
  (`≤ 1/4` out of `1/2`, attained at `e_pol 0`) and leaves ensemble squared residual `≥ 1`
  (`(1 - 1/2) * 2 = 1`);
- Rank-2 fiber projector `P = e₁ e₁ᵀ + e₂ e₂ᵀ` in `affineReflect m P` achieves EXACT bilateral swap
  on BOTH domains (total ensemble residual `0`) while fixing `m` AND preserving neutral perturbations
  `m + 7 • q_mid`. -/
example :
    let m : Fin 3 → ℝ := ![1, 0, 0]
    let a₀ : Fin 3 → ℝ := ![1, 1 / 2, 0]
    let b₀ : Fin 3 → ℝ := ![1, -1 / 2, 0]
    let a₁ : Fin 3 → ℝ := ![1, 0, 1 / 2]
    let b₁ : Fin 3 → ℝ := ![1, 0, -1 / 2]
    let q_mid : Fin 3 → ℝ := ![1, 0, 0]
    let e_pol : Fin 2 → Fin 3 → ℝ := ![![0, 1, 0], ![0, 0, 1]]
    let d_dom : Fin 2 → Fin 3 → ℝ := ![![0, 1 / 2, 0], ![0, 0, 1 / 2]]
    let P := fiberProjector e_pol
    (householderMat q_mid).det = -1 ∧
    dotProduct (householderMat q_mid *ᵥ a₀ - b₀) (householderMat q_mid *ᵥ a₀ - b₀)
      - dotProduct (a₀ - b₀) (a₀ - b₀) = 4 ∧
    dotProduct (householderMat q_mid *ᵥ a₁ - b₁) (householderMat q_mid *ᵥ a₁ - b₁)
      - dotProduct (a₁ - b₁) (a₁ - b₁) = 4 ∧
    (∑ i : Fin 2, dotProduct (householderMat q_mid *ᵥ ![a₀, a₁] i - ![b₀, b₁] i)
        (householderMat q_mid *ᵥ ![a₀, a₁] i - ![b₀, b₁] i))
      - (∑ i : Fin 2, dotProduct (![a₀, a₁] i - ![b₀, b₁] i) (![a₀, a₁] i - ![b₀, b₁] i)) = 8 ∧
    (∀ q : Fin 3 → ℝ, dotProduct q q = 1 →
      (∑ i : Fin 2, (dotProduct (d_dom i) q) ^ 2) ≤ 1 / 4 ∧
      (∑ i : Fin 2, (dotProduct (d_dom i) q) ^ 2) / (∑ i : Fin 2, dotProduct (d_dom i) (d_dom i)) ≤ 1 / 2 ∧
      (1 : ℝ) ≤ ∑ i : Fin 2, dotProduct (householderMat q *ᵥ ![a₀, a₁] i - ![b₀, b₁] i)
        (householderMat q *ᵥ ![a₀, a₁] i - ![b₀, b₁] i)) ∧
    ∑ i : Fin 2, (dotProduct (d_dom i) (e_pol 0)) ^ 2 = 1 / 4 ∧
    IsOrthProjector P ∧
    affineReflect m P m = m ∧
    affineReflect m P a₀ = b₀ ∧
    affineReflect m P b₀ = a₀ ∧
    affineReflect m P a₁ = b₁ ∧
    affineReflect m P b₁ = a₁ ∧
    (∑ i : Fin 2, dotProduct (affineReflect (pairMidpoint (![a₀, a₁] i) (![b₀, b₁] i)) P (![a₀, a₁] i) - ![b₀, b₁] i)
        (affineReflect (pairMidpoint (![a₀, a₁] i) (![b₀, b₁] i)) P (![a₀, a₁] i) - ![b₀, b₁] i) = 0) ∧
    affineReflect m P (m + (7 : ℝ) • q_mid) = m + (7 : ℝ) • q_mid := by
  dsimp only
  set m : Fin 3 → ℝ := ![1, 0, 0]
  set a₀ : Fin 3 → ℝ := ![1, 1 / 2, 0]
  set b₀ : Fin 3 → ℝ := ![1, -1 / 2, 0]
  set a₁ : Fin 3 → ℝ := ![1, 0, 1 / 2]
  set b₁ : Fin 3 → ℝ := ![1, 0, -1 / 2]
  set q_mid : Fin 3 → ℝ := ![1, 0, 0]
  set e_pol : Fin 2 → Fin 3 → ℝ := ![![0, 1, 0], ![0, 0, 1]]
  set d_dom : Fin 2 → Fin 3 → ℝ := ![![0, 1 / 2, 0], ![0, 0, 1 / 2]]
  have hqm : dotProduct q_mid q_mid = 1 := by simp [q_mid, dotProduct, Fin.sum_univ_three]
  have ha := origin_reflection_obstruction_and_affine_fiber_involution.1 q_mid hqm
  have hm0 : pairMidpoint a₀ b₀ = m := by
    ext i; fin_cases i <;> (simp [pairMidpoint, a₀, b₀, m]; try norm_num)
  have hm1 : pairMidpoint a₁ b₁ = m := by
    ext i; fin_cases i <;> (simp [pairMidpoint, a₁, b₁, m]; try norm_num)
  have hd0 : pairHalfDiff a₀ b₀ = (1 / 2 : ℝ) • e_pol 0 := by
    ext i; fin_cases i <;> (simp [pairHalfDiff, a₀, b₀, e_pol]; try norm_num)
  have hd1 : pairHalfDiff a₁ b₁ = (1 / 2 : ℝ) • e_pol 1 := by
    ext i; fin_cases i <;> (simp [pairHalfDiff, a₁, b₁, e_pol]; try norm_num)
  have hddom_eq : ∀ i : Fin 2, pairHalfDiff (![a₀, a₁] i) (![b₀, b₁] i) = d_dom i := by
    intro i; fin_cases i
    · ext j; fin_cases j <;> (simp [pairHalfDiff, a₀, b₀, d_dom]; try norm_num)
    · ext j; fin_cases j <;> (simp [pairHalfDiff, a₁, b₁, d_dom]; try norm_num)
  have hdeg0_val : dotProduct (householderMat q_mid *ᵥ a₀ - b₀) (householderMat q_mid *ᵥ a₀ - b₀)
      - dotProduct (a₀ - b₀) (a₀ - b₀) = 4 := by
    rw [(ha.2.2.2.2.1 a₀ b₀).1, hm0, hd0]
    simp [m, q_mid, e_pol, dotProduct, Fin.sum_univ_three]
  have hdeg1_val : dotProduct (householderMat q_mid *ᵥ a₁ - b₁) (householderMat q_mid *ᵥ a₁ - b₁)
      - dotProduct (a₁ - b₁) (a₁ - b₁) = 4 := by
    rw [(ha.2.2.2.2.1 a₁ b₁).1, hm1, hd1]
    simp [m, q_mid, e_pol, dotProduct, Fin.sum_univ_three]
  have hdeg_ens_val : (∑ i : Fin 2, dotProduct (householderMat q_mid *ᵥ ![a₀, a₁] i - ![b₀, b₁] i)
        (householderMat q_mid *ᵥ ![a₀, a₁] i - ![b₀, b₁] i))
      - (∑ i : Fin 2, dotProduct (![a₀, a₁] i - ![b₀, b₁] i) (![a₀, a₁] i - ![b₀, b₁] i)) = 8 := by
    rw [(ha.2.2.2.2.2.1 (![a₀, a₁]) (![b₀, b₁])).1]
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, hm0, hm1, hd0, hd1]
    simp [m, q_mid, e_pol, dotProduct, Fin.sum_univ_three]; norm_num
  have hd_orth : ∀ i j : Fin 2, i ≠ j → dotProduct (d_dom i) (d_dom j) = 0 := by
    intro i j hij
    fin_cases i <;> fin_cases j
    · exact (hij rfl).elim
    · simp [d_dom, dotProduct, Fin.sum_univ_three]
    · simp [d_dom, dotProduct, Fin.sum_univ_three]
    · exact (hij rfl).elim
  have hd_norm : ∀ i : Fin 2, dotProduct (d_dom i) (d_dom i) = 1 / 4 := by
    intro i; fin_cases i <;> (simp [d_dom, dotProduct, Fin.sum_univ_three]; norm_num)
  have hbessel_all : ∀ q : Fin 3 → ℝ, dotProduct q q = 1 →
      (∑ i : Fin 2, (dotProduct (d_dom i) q) ^ 2) ≤ 1 / 4 ∧
      (∑ i : Fin 2, (dotProduct (d_dom i) q) ^ 2) / (∑ i : Fin 2, dotProduct (d_dom i) (d_dom i)) ≤ 1 / 2 ∧
      (1 : ℝ) ≤ ∑ i : Fin 2, dotProduct (householderMat q *ᵥ ![a₀, a₁] i - ![b₀, b₁] i)
        (householderMat q *ᵥ ![a₀, a₁] i - ![b₀, b₁] i) := by
    intro q hq
    have haq := (origin_reflection_obstruction_and_affine_fiber_involution.1 q hq).2.2.2.2.2.2
      (1 / 4) d_dom (by norm_num) hd_orth hd_norm
    have hfl := haq.2.2.2 (![a₀, a₁]) (![b₀, b₁]) hddom_eq (by omega)
    have hsum_ab : ∑ i : Fin 2, dotProduct (![a₀, a₁] i - ![b₀, b₁] i) (![a₀, a₁] i - ![b₀, b₁] i) = 2 := by
      simp [Fin.sum_univ_two, a₀, b₀, a₁, b₁, dotProduct, Fin.sum_univ_three]; norm_num
    have hmid_nn : 0 ≤ ∑ i : Fin 2, (dotProduct (pairMidpoint (![a₀, a₁] i) (![b₀, b₁] i)) q) ^ 2 :=
      Finset.sum_nonneg fun _ _ => sq_nonneg _
    rw [hsum_ab] at hfl
    have hcoef : (1 - 1 / ((2 : ℕ) : ℝ)) * 2 = 1 := by norm_num
    rw [hcoef] at hfl
    refine ⟨haq.1, by simpa using haq.2.2.1 (by omega) (by norm_num), by linarith⟩
  have hatt : ∑ i : Fin 2, (dotProduct (d_dom i) (e_pol 0)) ^ 2 = 1 / 4 := by
    have h4 := (origin_reflection_obstruction_and_affine_fiber_involution.2.1 (by omega)
      (1 / 4) d_dom (by norm_num) hd_orth hd_norm).2.1
    have hq_eq : (1 / Real.sqrt (1 / 4 : ℝ)) • d_dom ⟨0, by omega⟩ = e_pol 0 := by
      have hrt : Real.sqrt (1 / 4 : ℝ) = 1 / 2 := by
        rw [show (1 / 4 : ℝ) = (1 / 2 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
      rw [hrt]
      ext j; fin_cases j <;> (simp [d_dom, e_pol]; try norm_num)
    rw [hq_eq] at h4
    exact h4
  have he_on : ∀ i j : Fin 2, dotProduct (e_pol i) (e_pol j) = if i = j then 1 else 0 := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [e_pol, dotProduct, Fin.sum_univ_three]
  have hb2 := origin_reflection_obstruction_and_affine_fiber_involution.2.2.2 e_pol he_on
  have hb1 := origin_reflection_obstruction_and_affine_fiber_involution.2.2.1 m (fiberProjector e_pol) hb2.1
  have hswap0 := hb1.2.2.2.1 a₀ b₀ hm0 (by rw [hd0]; exact hb2.2.1 0 (1 / 2))
  have hswap1 := hb1.2.2.2.1 a₁ b₁ hm1 (by rw [hd1]; exact hb2.2.1 1 (1 / 2))
  have hzero_ens := (hb2.2.2.2 (![a₀, a₁]) (![b₀, b₁]) (fun _ => 1 / 2) (fun i => by
    fin_cases i
    · simpa using hd0
    · simpa using hd1)).2
  have hker7 : fiberProjector e_pol *ᵥ ((7 : ℝ) • q_mid) = 0 :=
    hb2.2.2.1 ((7 : ℝ) • q_mid) (fun i => by
      fin_cases i <;> simp [e_pol, q_mid, dotProduct, Fin.sum_univ_three])
  exact ⟨ha.2.2.2.1, hdeg0_val, hdeg1_val, hdeg_ens_val, hbessel_all, hatt, hb2.1,
    hb1.2.2.1, hswap0.1, hswap0.2.1, hswap1.1, hswap1.2.1, hzero_ens, hb1.2.2.2.2 _ hker7⟩

/-- Non-vacuity witness for **Theorem 5** (`contrastive_trajectory_basin_separation`):
On genuine `ℍ ≅ S³ ≅ SU(2)` with `q_pos = 1`, `q_err = (3/5) + (4/5) i` (`c = 3/5`, `s = 4/5`),
`w = j`, and balanced contrastive coupling `α = 1 ∈ (9/25, 25/9)`:
- Curated positive-only (`α = 0`): `E⁺(z_err) = -9/50 < 0`, endpoint slope `-12/25` (same as `α = 1`),
  positive-only gap `E⁺(z_err) - E⁺(z_pos) = 8/25`, AND curated `α = 0` already satisfies midpoint ordering
  `E⁺(z_pos) < E⁺(m_unit) < E⁺(z_err)`;
- Uncurated both-positive (`α = -1`): spherical midpoint `m_unit` strictly beats `z_pos` (`-3/25` lower);
- Contrastive (`α = 1`): Goldilocks separation `E(z_pos) = -8/25 < 0 < 8/25 = E(z_err)`, exact doubled
  gap `16/25 > 8/25` relative to `posOnlyEnergy`, strict midpoint-margin amplification over `α = 0`,
  exact geodesic endpoint slope `-12/25`, strict interior geodesic acceleration `f'_1(θ) < f'_0(θ) < 0`
  on `(0, arccos(3/5))`, exact nonzero target bias slope `-12/25` at `arccos(3/5)`, exact geodesic
  curvature `-32/25`, exact transverse curvature `-16/25`, and strict global transverse repulsion;
- Certifies BOTH the `MotherPrimitive.motherEnergy` polarization identity AND the full `BridgeLohe.loheRHS`
  constrained-gradient descent identification (`∃! t`, `-t = loheRHS q (∇E)`, and coordinate match) on `S³ ⊂ ℍ`. -/
example :
    let q_pos : ℍ := ⟨1, 0, 0, 0⟩
    let q_err : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
    let z_pos := quatCoords q_pos
    let z_err := quatCoords q_err
    let w : Fin 4 → ℝ := ![0, 0, 1, 0]
    let m_unit := sphereMidpoint z_pos z_err
    posOnlyEnergy z_pos z_err = -(9 / 50 : ℝ) ∧
    posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos z_pos = 8 / 25 ∧
    posOnlyEnergy z_pos z_pos < posOnlyEnergy z_pos m_unit ∧
    posOnlyEnergy z_pos m_unit < posOnlyEnergy z_pos z_err ∧
    HasDerivAt (fun θ => posOnlyEnergy z_pos (geodesicArc z_pos z_err θ)) (-(12 / 25 : ℝ)) 0 ∧
    contrastiveEnergy (-1) z_pos z_err m_unit - contrastiveEnergy (-1) z_pos z_err z_pos = -(3 / 25 : ℝ) ∧
    contrastiveEnergy (-1) z_pos z_err m_unit < contrastiveEnergy (-1) z_pos z_err z_pos ∧
    contrastiveEnergy 1 z_pos z_err z_pos = -(8 / 25 : ℝ) ∧
    contrastiveEnergy 1 z_pos z_err z_err = (8 / 25 : ℝ) ∧
    contrastiveEnergy 1 z_pos z_err z_err - contrastiveEnergy 1 z_pos z_err z_pos = 16 / 25 ∧
    posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos z_pos
      < contrastiveEnergy 1 z_pos z_err z_err - contrastiveEnergy 1 z_pos z_err z_pos ∧
    posOnlyEnergy z_pos m_unit - posOnlyEnergy z_pos z_pos
      < contrastiveEnergy 1 z_pos z_err m_unit - contrastiveEnergy 1 z_pos z_err z_pos ∧
    posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos m_unit
      < contrastiveEnergy 1 z_pos z_err z_err - contrastiveEnergy 1 z_pos z_err m_unit ∧
    contrastiveEnergy 1 z_pos z_err z_pos < 0 ∧
    0 < contrastiveEnergy 1 z_pos z_err z_err ∧
    HasDerivAt (fun θ => contrastiveEnergy 1 z_pos z_err (geodesicArc z_pos z_err θ))
      (-(12 / 25 : ℝ)) 0 ∧
    HasDerivAt (fun θ => contrastiveEnergy 1 z_pos z_err (geodesicArc z_pos z_err θ))
      (-(12 / 25 : ℝ)) (Real.arccos (3 / 5)) ∧
    (∀ θ : ℝ, 0 < θ → θ < Real.arccos (3 / 5) →
      (-((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ)
        - (1 : ℝ) * Real.cos θ * Real.sin θ)
      < -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ) ∧
      -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ) < 0) ∧
    HasDerivAt (fun θ =>
        -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ)
        - (1 : ℝ) * Real.cos θ * Real.sin θ)
      (-(32 / 25 : ℝ)) 0 ∧
    HasDerivAt (fun θ => -((1 : ℝ) - (3 / 5 : ℝ) ^ 2) * Real.cos θ * Real.sin θ)
      (-(16 / 25 : ℝ)) 0 ∧
    (∀ θ : ℝ, Real.sin θ ≠ 0 →
      contrastiveEnergy 1 z_pos z_err (transverseArc z_err w θ)
        < contrastiveEnergy 1 z_pos z_err z_err) ∧
    contrastiveEnergy 1 z_pos z_err z_err
      = (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) (contrastiveCouplingMat 1 z_pos z_err))
          ![embedRectToComplex (colVec z_err), embedRectToComplex (colVec z_err)] ∧
    (∃! t : ℍ, IsConstrainedGradientFor (quatContrastiveEnergy 1 q_pos q_err) q_err t) ∧
    (∀ t : ℍ, IsConstrainedGradientFor (quatContrastiveEnergy 1 q_pos q_err) q_err t →
      -t = loheRHS q_err (quatContrastiveGrad 1 q_pos q_err q_err)) ∧
    quatCoords (loheRHS q_err (quatContrastiveGrad 1 q_pos q_err q_err))
      = contrastiveDescentForce 1 z_pos z_err z_err := by
  dsimp only
  set q_pos : ℍ := ⟨1, 0, 0, 0⟩
  set q_err : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
  set z_pos := quatCoords q_pos
  set z_err := quatCoords q_err
  set w : Fin 4 → ℝ := ![0, 0, 1, 0]
  have hqp_in : inner ℝ q_pos q_pos = 1 := by rw [Quaternion.inner_def]; simp [q_pos]
  have hqe_in : inner ℝ q_err q_err = 1 := by rw [Quaternion.inner_def]; simp [q_err]; norm_num
  have hqpe_in : inner ℝ q_pos q_err = 3 / 5 := by rw [Quaternion.inner_def]; simp [q_pos, q_err]
  have hzp : dotProduct z_pos z_pos = 1 := by rw [← inner_quat_eq_dot_quatCoords, hqp_in]
  have hze : dotProduct z_err z_err = 1 := by rw [← inner_quat_eq_dot_quatCoords, hqe_in]
  have hc : dotProduct z_pos z_err = 3 / 5 := by rw [← inner_quat_eq_dot_quatCoords, hqpe_in]
  have hs_val : Real.sqrt (1 - (3 / 5 : ℝ) ^ 2) = 4 / 5 := by
    rw [show (1 - (3 / 5 : ℝ) ^ 2) = (4 / 5 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have hw_u : dotProduct w w = 1 := by simp [w, dotProduct, Fin.sum_univ_four]
  have hqw : w = quatCoords (⟨0, 0, 1, 0⟩ : ℍ) := by
    funext k; fin_cases k <;> simp [w, quatCoords, Quaternion.linearIsometryEquivTuple]
  have hw_p : dotProduct z_pos w = 0 := by
    rw [hqw, ← inner_quat_eq_dot_quatCoords]; simp [Quaternion.inner_def, q_pos]
  have hw_e : dotProduct z_err w = 0 := by
    rw [hqw, ← inner_quat_eq_dot_quatCoords]; simp [Quaternion.inner_def, q_err]
  have ha := contrastive_trajectory_basin_separation.1 z_pos z_err hzp hze
    (by rw [hc]; norm_num) (by rw [hc]; norm_num)
  rcases contrastive_trajectory_basin_separation.2.1 1 z_pos z_err hzp hze
      (by rw [hc]; norm_num) (by rw [hc]; norm_num) with
    ⟨hE_pos, hE_err, _, hgap, _, _, hmid0, hamp_fn, _, _, _, hgold1, hgeod, htrans⟩
  have hc1 := contrastive_trajectory_basin_separation.2.2.1 1 z_pos z_err z_err
  have hc2 := contrastive_trajectory_basin_separation.2.2.2 1 q_pos q_err q_err hqe_in
  have hpos_val : posOnlyEnergy z_pos z_err = -(9 / 50 : ℝ) := by rw [ha.1, hc]; norm_num
  have hpos_gap : posOnlyEnergy z_pos z_err - posOnlyEnergy z_pos z_pos = 8 / 25 := by
    have hp0 : posOnlyEnergy z_pos z_pos = -(1 / 2 : ℝ) := by unfold posOnlyEnergy; rw [hzp]; ring
    rw [hpos_val, hp0]; norm_num
  have hderiv0 : HasDerivAt (fun θ => posOnlyEnergy z_pos (geodesicArc z_pos z_err θ)) (-(12 / 25 : ℝ)) 0 := by
    have h := ha.2.2.2.2.2.1
    rw [hc, hs_val] at h
    convert h using 1; norm_num
  have hmid_diff : contrastiveEnergy (-1) z_pos z_err (sphereMidpoint z_pos z_err)
      - contrastiveEnergy (-1) z_pos z_err z_pos = -(3 / 25 : ℝ) := by
    rw [ha.2.2.2.2.2.2.2.2.1, hc]; norm_num
  have hmid_trap : contrastiveEnergy (-1) z_pos z_err (sphereMidpoint z_pos z_err)
      < contrastiveEnergy (-1) z_pos z_err z_pos := ha.2.2.2.2.2.2.2.2.2.1
  have hcp_val : contrastiveEnergy 1 z_pos z_err z_pos = -(8 / 25 : ℝ) := by rw [hE_pos, hc]; norm_num
  have hce_val : contrastiveEnergy 1 z_pos z_err z_err = 8 / 25 := by rw [hE_err, hc]; norm_num
  have hgap_val : contrastiveEnergy 1 z_pos z_err z_err - contrastiveEnergy 1 z_pos z_err z_pos = 16 / 25 := by
    rw [hgap, hc]; norm_num
  have hamp := hamp_fn (by norm_num)
  rcases hgeod with ⟨_, _, _, _, _, _, hgeod_deriv, hgeod_d0, _, hgeod_int, hgeod_tgt, hgeod_d2, _, _⟩
  have hderiv1 : HasDerivAt (fun θ => contrastiveEnergy 1 z_pos z_err (geodesicArc z_pos z_err θ))
      (-(12 / 25 : ℝ)) 0 := by
    have h := hgeod_deriv 0
    rw [hgeod_d0, hc, hs_val] at h
    convert h using 1; norm_num
  have hderiv1_tgt : HasDerivAt (fun θ => contrastiveEnergy 1 z_pos z_err (geodesicArc z_pos z_err θ))
      (-(12 / 25 : ℝ)) (Real.arccos (3 / 5)) := by
    have h := hgeod_deriv (Real.arccos (dotProduct z_pos z_err))
    rw [hgeod_tgt, hc, hs_val] at h
    convert h using 1; norm_num
  have hint_accel : ∀ θ : ℝ, 0 < θ → θ < Real.arccos (3 / 5) →
      (-((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ)
        - (1 : ℝ) * Real.cos θ * Real.sin θ)
      < -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ) ∧
      -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
          (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ) < 0 := by
    intro θ hθ0 hθ_lt
    have h := hgeod_int (by norm_num) θ hθ0 (by rw [hc]; exact hθ_lt)
    rw [hc, hs_val] at h
    exact ⟨h.2.2, h.1⟩
  have hcurv1 : HasDerivAt (fun θ =>
      -((3 / 5 : ℝ) * Real.cos θ + (4 / 5 : ℝ) * Real.sin θ) *
        (-(3 / 5 : ℝ) * Real.sin θ + (4 / 5 : ℝ) * Real.cos θ)
      - (1 : ℝ) * Real.cos θ * Real.sin θ)
      (-(32 / 25 : ℝ)) 0 := by
    have h := hgeod_d2
    rw [hc, hs_val] at h
    convert h using 1; norm_num
  have htr := htrans w hw_u hw_p hw_e
  have htr_curv : HasDerivAt (fun θ => -((1 : ℝ) - (3 / 5 : ℝ) ^ 2) * Real.cos θ * Real.sin θ)
      (-(16 / 25 : ℝ)) 0 := by
    have h := htr.2.2.2.2.2.1
    rw [hc] at h
    convert h using 1; norm_num
  have hglob := htr.2.2.2.2.2.2.2.mpr (by rw [hc]; norm_num)
  refine ⟨hpos_val, hpos_gap, hmid0.1, hmid0.2, hderiv0, hmid_diff, hmid_trap,
    hcp_val, hce_val, hgap_val, hamp.1, hamp.2.1, hamp.2.2, hgold1.2.2.1, hgold1.2.2.2,
    hderiv1, hderiv1_tgt, hint_accel, hcurv1, htr_curv, ?_, hc1, hc2.2.2.1, hc2.2.2.2.1, hc2.2.2.2.2⟩
  intro θ hsin
  simpa [htr.2.1] using hglob θ hsin

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (5 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_spectral_fiber_routing_overhead_and_truncation : NodeMeta :=
  { decl := ``spectral_fiber_routing_overhead_and_truncation, rung := 0, kind := .proven,
    root := .mathematics,
    title := "SPECTRAL FIBER-ROUTING OVERHEAD & EFFECTIVE-COUPLING TRUNCATION: for any strictly positive finite probability spectrum p, d_eff = (sum p_i^2)^-1 = exp(H_2) and d_total = exp(H_1) obey 1 <= d_eff <= d_total <= n and 1 <= M = d_total/d_eff = exp(H_1 - H_2) <= n, with exact equality iff p is uniform (strict overhead 1 < M iff non-uniform); bridges FiberBundle.pythagorean_base_fiber_energy to exact coordinate-subspace truncation loss sum_{i notin S} p_i, and proves the two-tier core + routing-fiber tail law where d_eff < k/(1-eps)^2 is independent of tail dimension m while d_total and M diverge unboundedly as m -> infinity with exact core truncation loss eps",
    paper := "ContinuousCurveFiberSymbolicTransport.lean; FiberBundleBaseRouting.lean" }

def node_continuous_curve_ema_geodesic_pivot_and_bundle_lift : NodeMeta :=
  { decl := ``continuous_curve_ema_geodesic_pivot_and_bundle_lift, rung := 0, kind := .proven,
    root := .mathematics,
    title := "CONTINUOUS-CURVE TOKEN LIFTING, GEODESIC ARCS, CURVATURE-PIVOT JUMP & BUNDLE LIFT: causal spherical EMA b_t along constant concept u (-1 < b_0.u) stays unit-norm in the 2D geodesic cone span(b_0, u) with exponential raw convergence, strictly increasing normalized alignment converging to 1, and collinear orthogonal deflections (zero out-of-plane turning curvature); transitions u_1 -> u_2 (-1 < c < 1) produce exact positive raw deflection (1-lam)*sqrt(1-c^2), normalized deflection (1-lam)*sqrt(1-c^2)/||b_raw||, and strict CausalBurgSM rank-1 log-det Sherman-Morrison innovation jump over T >= 1 aligned prefixes; horizontal-base-guided vertical fiber lifts on BundleState D_b D_f preserve vertical norm/distance isometrically with zero horizontal bleed by construction and non-Abelian commutator separation constructively realized in SO(D_f) (sqrt 2) for all D_b >= 2, D_f >= 3",
    paper := "ContinuousCurveFiberSymbolicTransport.lean; CausalBurgShermanMorrison.lean; FiberBundleCurvatureAndScaling.lean" }

def node_multistep_depth_attenuation_and_subspace_factored_stability : NodeMeta :=
  { decl := ``multistep_depth_attenuation_and_subspace_factored_stability, rung := 0, kind := .proven,
    root := .rooted,
    title := "MULTI-STEP DEPTH-ATTENUATION OBSTRUCTION & SUBSPACE-FACTORED ISOMETRIC MULTI-SLOT STABILITY (MOTHERPRIMITIVE ROOTING): single-vector contractive recurrences h_{t+1} = alpha*R_t*h_t + u_t decay outer signal exponentially as alpha^L*||h_0|| against interference ceiling M*(1-alpha^L)/(1-alpha) with exact iff criterion and guaranteed finite horizon L_max (for 0 < M, 0 < ||h_0||); block-orthogonal multi-slot lifts I_outer (+) Q_in fold associatively via relChain (M_w = I_outer (+) R_super) AND like-for-like factoredContractiveRecurrence I_outer (+) (alpha*R_in) with additive inner interference preserve outer-slot state, inner-product/Euclidean margins, and MotherPrimitive.motherEnergy outer bonds identically across arbitrary depth L while quarantining inner dynamics; orthogonal K-step chains accumulate operator/Frobenius error linearly (<= K*eps*||v||), strictly beating non-orthogonal (1+eps)*I exponential blowup ((1+eps)^K - 1)*||v|| for all K >= 2",
    paper := "ContinuousCurveFiberSymbolicTransport.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean; SemanticManifoldBridge.lean" }

def node_origin_reflection_obstruction_and_affine_fiber_involution : NodeMeta :=
  { decl := ``origin_reflection_obstruction_and_affine_fiber_involution, rung := 0, kind := .proven,
    root := .mathematics,
    title := "ORIGIN-ANCHORED HOUSEHOLDER REFLECTION OBSTRUCTION & AFFINE FIBER-LOCALIZED MIDPOINT INVOLUTION CURE: any unit Householder reflection R_q = I - 2*q*q^T is orthogonal, involutive, with det = -1, satisfies ||R_q*a - b||^2 - ||a - b||^2 = 4*((m.q)^2 - (d.q)^2) (exact swap iff m.q = 0 and (d.q)^2 = ||d||^2), degrades cross-domain ensembles iff sum (d_i.q)^2 < sum (m_i.q)^2, and obeys the sharp 1/k Bessel ceiling and (1 - 1/k) ensemble residual floor across k orthogonal equal-norm antonym axes; affineReflect m P for any orthogonal projector P is a global isometric involution fixing m, swapping every pair (a, b) with P*d = d at exact zero error, and preserving orthogonal neutral perturbations m + n (P*n = 0), constructively breaking the (1 - 1/k) floor to 0 across k orthonormal polarity axes via fiberProjector e using k affine maps each localized at its pair midpoint m_i",
    paper := "ContinuousCurveFiberSymbolicTransport.lean; PlatonicProcrustes.lean; SemanticManifoldBridge.lean" }

def node_contrastive_trajectory_basin_separation : NodeMeta :=
  { decl := ``contrastive_trajectory_basin_separation, rung := 0, kind := .proven,
    root := .rooted,
    title := "CONTRASTIVE DARK-KNOWLEDGE TRAJECTORY BASIN SEPARATION (MOTHERPRIMITIVE & BRIDGELOHE ROOTING): for unit target z_pos and overlapping error branch z_err (0 < c = z_pos.z_err < 1), curated positive-only coupling (alpha = 0) leaves z_err in a negative-energy strict global transverse attractor (-c^2/2 < 0, g''(0) = +c^2) with alpha-independent endpoint geodesic slope -c*sqrt(1-c^2), while uncurated both-positive coupling (alpha = -1) makes spherical midpoint m_unit strictly beat z_pos (exact midpoint-ordering thresholds E(z_pos) < E(m_unit) iff 0 < 1 + alpha*(1+2c) and E(m_unit) < E(z_err) iff 0 < alpha + 1 + 2c, already satisfied at alpha = 0); contrastive coupling J^+ - alpha*J^- (alpha > 0) strictly widens the total gap ((1+alpha)/2)*(1-c^2) and both midpoint margins over alpha = 0, strictly accelerates negative geodesic descent on (0, arccos c) (f'_alpha < f'_0 < 0, delta = -alpha*cos*sin) with target slope f'(arccos c) = -alpha*c*sqrt(1-c^2), lowers endpoint curvature to 2*c^2 - 1 - alpha (< 0 iff 2*c^2 - 1 < alpha), flips z_err into a positive-energy global transverse repeller iff c^2 < alpha, and achieves Goldilocks separation E(z_pos) < 0 < E(z_err) iff c^2 < alpha < 1/c^2 (witnessed at alpha = 1); rooted to BOTH MotherPrimitive.motherEnergy polarization on procrustesBondCoupling (arbitrary D) and the unique S^3 constrained gradient -t = BridgeLohe.loheRHS on H = SU(2)",
    paper := "ContinuousCurveFiberSymbolicTransport.lean; MotherPrimitive.lean; BridgeLohe.lean; ZeroNNFrontierTheorems.lean" }

end Foundation.Rung0.ContinuousCurveFiberSymbolicTransport
