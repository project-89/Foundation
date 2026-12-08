/-
Rung 0 (substrate) — ARBITRARY-DEPTH GAUGE-TWISTED LOHE NON-COLLAPSE & POISE PRESERVATION,
COVARIANT NON-ABELIAN SCOPE-STACK BINDING, AMARI INVERSE-ENTROPY CONSENSUS & MONOTONE
ENTROPY-COUPLED TEMPERATURE, AND CLOSED MIND-LOOP REFLEXIVE QUESTIONING & ZERO-FORGETTING
EPISTEMIC DESCENT LAWS (Wave 30):

1. ARBITRARY-DEPTH GAUGE-TWISTED LOHE NON-COLLAPSE & C4 LIQUID-CRYSTAL POISE PRESERVATION:
   (a) Exact unit-sphere invariance (`‖z_i(τ)‖ = 1` for all `τ : ℕ`) under tangent-projected
       geodesic exponential-map stepping `sphereExpMapW30` built directly on upstream
       `Foundation.Rung0.tangentProj` (consuming `MotherPrimitive.tangentProj_tangent` and
       `tangentProj_idem`), PLUS an explicit `S³ ⊂ ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)` bridge
       via `Quaternion.linearIsometryEquivTuple` proving
       `Φ (-loheRHS q g) = tangentProj (Φ q) (Φ g)` so `sphereExpMapW30 (Φ q) (Φ g)` steps
       directly along the mapped `loheRHS` tangent direction;
   (b) Exact global `O(D)` orthogonal covariance (for every `Qᵀ Q = 1`, including improper
       reflections `det(Q) = -1`, applied explicitly to the concrete `D = 2` witness) for ALL
       depths `τ : ℕ` by induction on `τ`: under `z ↦ Q z` and `R_ij ↦ Q R_ij Qᵀ`, the entire
       depth-`τ` trajectory transforms as `Q z_i(τ)` and all pairwise affinities, softmax
       couplings `attnWeightW30`, `PAS_K` poise values, and geodesic angular velocities are
       strictly invariant;
   (c) Arbitrary-depth regime separation on the SAME geodesic trajectory `loheTrajW30` for
       `N = 2` unit oscillators:
       - Naive un-anchored untwisted averaging (`R = I, γ = 0`, any `β ≥ 0`, `0 < η ≤ 1/2`,
         non-negative initial overlap `0 ≤ ⟨z₀ 0, z₀ 1⟩`; antipodal pairs are stationary)
         contracts separation strictly geometrically to rank-1 consensus:
         `‖z₀(τ) - z₁(τ)‖ ≤ c^τ ‖z₀(0) - z₁(0)‖ → 0` with `c = √(1 - η / (1 + exp β)) ∈ (0, 1)`,
         and melts `PAS_K` for BOTH oscillators to the uniform floor `1 / √2`;
       - Anchored dynamics (`γ > 0`, `R = I`, `β ≥ 0`, `0 < η ≤ 1/(1 + γ)`) starting from
         orthonormal anchors `(z₀, z₁)` evolves genuinely non-stationarily (`z₀(1) ≠ z₀(0)`) yet
         preserves a uniform strictly positive separation lower bound
         `‖z₀(τ) - z₁(τ)‖ ≥ 2 sin(π/4 - φ_cap) > 0` for ALL `τ : ℕ` (with
         `φ_cap = (π/4)/(1 + γ/2) < π/4`) and, whenever `β > 0`, keeps `PAS_K` for BOTH
         oscillators strictly above an explicit uniform interior margin `pas_lb > 1 / √2` and
         below `1` for ALL `τ : ℕ` (never melting to `1 / √2`);
       - Transport-aligned twisted fixed points (`R 0 0 = R 1 1 = 1`, `R 0 1 z₁ = z₀`,
         `R 1 0 z₀ = z₁`, e.g. reciprocal swap gauge `swapGauge2W30 ∈ O(2)` — the gauge-frame
         image of consensus) remain stationary (`loheTrajW30 η β γ z₀ R τ = z₀`) and preserve
         initial separation `‖z₀ 0 - z₀ 1‖` for ALL `τ : ℕ` even at `γ = 0`;
   (d) General `C4` Liquid-Crystal Poise bounds `pasSimplexW30 K = √(∑ K_j²) ∈ [1/√n, 1]`,
       strictly interior `(1/√n, 1)` when non-uniform and non-Dirac, plus concrete `D = 2`
       witnesses (collapse, anchored non-collapse, transport-aligned swap twist, and explicit
       `det(reflect2W30) = -1` reflection covariance) and upstream Spine `loheRHS`
       (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling;

2. COVARIANT NON-ABELIAN SCOPE-STACK BINDING & INTERFERENCE-FREE `n`-LEVEL NESTING:
   (a) Exact push/pop orthogonal reversibility (`R_pushᵀ (R_push s) = s` and
       `pushOp R_pushᵀ (pushOp R_push M) = M`), general single-push exact restoration for ANY
       multi-level outer operator `M` supported on fibers `< L - 1`, and a constructive
       arbitrary-depth **`n`-fold multi-level push/pop theorem for ALL `L ≥ 2, d ≥ 1, n ≤ L`**
       using the cyclic orthogonal fiber-shift `cyclicFiberShiftW30 L d ∈ O(L·d)` and
       active-fiber complement projector `fiberRestProjW30 L d`:
       - Zero crosstalk derived genuinely from active-fiber support (not echoed from a
         hypothesis): `⟨v_inner, R_push v_outer⟩ = 0` and `(pushOp R_push M) q = 0` for every
         active-fiber query `q`;
       - Applying `r` pops (`r < n`) to an `n`-deep stack `buildScopeStackW30 L d n ks vs`
         restores the exact `(n - r)`-deep substack with `0` error and retrieves
         `vs ⟨n - 1 - r, _⟩` on query `ks ⟨n - 1 - r, _⟩` with alignment `1`;
       - Explicit non-commutativity of the ambient `O(D)` gauge & push/project algebra:
         `cyclicFiberShiftW30 L d * fiberRestProjW30 L d ≠ fiberRestProjW30 L d * cyclicFiberShiftW30 L d`
         and `[reflect4W30, cyclicFiberShiftW30 2 2] ≠ 0` (while the single-generator shift
         subgroup `⟨R_push⟩ ≅ ℤ/Lℤ` itself is cyclic);
   (b) Strict quantitative separation over normalized flat additive superposition for ANY
       strictly positive weights `α > 0, β > 0` on orthogonal unit values `v_outer ⊥ v_inner`:
       exact conservation tradeoff `⟨v_inner, s_flat⟩² + ⟨v_outer, s_flat⟩² = 1`, strict
       retrieval loss `⟨v_inner, s_flat⟩ = β / √(α² + β²) < 1`, strict nonzero crosstalk
       `⟨v_outer, s_flat⟩ = α / √(α² + β²) > 0`, and at equal weights `α = β` an exact
       ambiguous tie causing `loheRHS = 0` tie-freeze (`twoOsc_tie_freeze`), contrasted on a
       concrete `L = 3, d = 3` (`D = 9`) 3-level nested witness with pairwise-orthogonal
       distinct `(k, v₀, v₁)` (and concrete `D = 4` reflection witness `det(reflect4W30) = -1`)
       driving `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`) to `re → 1` across nested and
       popped scopes;
   (c) Exact global `O(D)` covariance (for all `Qᵀ Q = 1`, applied explicitly to `reflect4W30`
       with `det = -1`) of bind, push, nest, pop, query readout, and alignment inner products;

3. AMARI INVERSE-ENTROPY PRODUCT-OF-EXPERTS CONSENSUS & MONOTONE ENTROPY-TEMPERATURE LAW:
   (a) Amari `e`-flat Product-of-Experts `p_PoE(v) ∝ ∏_k p_k(v)^{w_k}` (`w_k ≥ 0, ∑ w_k = 1`,
       `p_k(v) > 0`): simplex positivity & unit sum, exact invariance to per-expert positive
       multiplicative rescaling (additive log-constants), exact Amari KL-centroid identity
       `D_KL(q ‖ p_PoE) = ∑_k w_k D_KL(q ‖ p_k) + log Z_PoE`, partition contraction `0 < Z_PoE ≤ 1`
       (`D_KL(q ‖ p_PoE) ≤ ∑_k w_k D_KL(q ‖ p_k)`), and STRICT inequality (`Z_PoE < 1`,
       `D_KL(q ‖ p_PoE) < ∑_k w_k D_KL(q ‖ p_k)`) whenever two positively-weighted experts disagree;
   (b) Concrete finite `V = 3, K = 2` witness (sharp `p₀ = ![1/2, 1/4, 1/4]` vs. non-uniform
       diffuse `p₁ = ![1/4, 3/8, 3/8]`): proves `0 < H(p₀) < H(p₁)` (from `27 < 32`),
       inverse-entropy precision weights `w_k = H(p_k)⁻¹ / ∑_j H(p_j)⁻¹` strictly lower BOTH
       target-`0` NLL AND full-distribution expected KL divergence `D_KL(p₀ ‖ p_PoE)` under the
       sharp ground truth `q = p₀` compared to fixed uniform weights — while explicitly proving
       the exact calibration sign-reversal at the diffuse-favored outcomes `1, 2`
       (`nll(p_unif, 1) < nll(p_invH, 1)`) — coupled to upstream `loheRHS`
       (`twoOscAmpQuat` / `twoOscMotherEnergy`);
   (c) Monotone entropy-coupled inverse temperature `τ(H) = τ_low - (τ_low - τ_high) * g(H)`
       with `StrictMonoOn g S` and `H₁ < H₂`: preserves strict probability ordering
       (`p_i < p_j ↔ p_i^τ < p_j^τ ↔ temperProb τ p i < temperProb τ p j`), higher `τ` strictly
       increases top-mode mass while lower `τ` strictly protects minimal tail mass; concrete
       witness (`τ_low = 4, τ_high = 1/2`, crystalline `![3/4, 1/8, 1/8]` vs. diffuse
       `![1/4, 3/8, 3/8]`) proves **`0 < τ_diff < 1 < τ_cryst ≤ 4`** (genuine softening `< 1` at
       high entropy and genuine sharpening `> 1` at low entropy, strictly straddling `τ = 1`),
       coupled to upstream `loheRHS`; AND

4. CLOSED MIND-LOOP REFLEXIVE QUESTIONING & ZERO-FORGETTING EPISTEMIC DESCENT:
   (a) Exact `c > 0` scale-invariant and `O(D)`-invariant (for all `Qᵀ Q = 1`, applied explicitly
       to `reflect2W30` with `det = -1`) epistemic speech-act trichotomy
       (`Assert` / `Question` / `Abstain`) driven by dimensionless `sepRatio = Δ / (η₁ + η₂)`,
       `SO(d)_self` strain `‖U_self - I‖_F²`, and Burg geometric surprise
       `I(z; P) = log(1 + zᵀ P z)`, with structured matrix/vector witnesses realizing all three
       speech acts;
   (b) Exact closed-form Sherman–Morrison precision update
       `P_new = P - (1 / (1 + s)) (P z)(P z)ᵀ` (`s = zᵀ P z > 0`):
       - **Exact Sherman–Morrison matrix-inverse theorem:** whenever `P * Σ = 1` and `Σ * P = 1`
         with `Pᵀ = P`, `smUpdateW30 P z` is the EXACT two-sided matrix inverse of `Σ + z zᵀ`;
       - Preserves symmetry, PSD, strict PD (via PSD Cauchy–Schwarz), and exact `O(D)`
         equivariance;
       - Global quadratic-form monotonicity: `vᵀ P v / (1 + s) ≤ vᵀ P_new v ≤ vᵀ P v` for ALL
         `v` (never raises uncertainty in any direction), with **exact equality**
         `vᵀ P_new v = vᵀ P v` iff `vᵀ P z = 0` (`0.0` drift on the `P`-orthogonal subspace);
       - Exact surprise contraction `zᵀ P_new z = s / (1 + s) < s`, yielding strict single-step
         descent `0 < I(z; P_new) = log(1 + s / (1 + s)) < log(1 + s) = I(z; P)`;
   (c) **Arbitrary `n`-fold iterated mind-loop recurrence (`iteratedMindLoopW30`) contrasting
       `ReafferentCut` self-echo immunity vs. uncut asymptotic false certainty:**
       - Under an active `ReafferentCut` (`reafferent_cut = true`, efference-copy tag
         `is_self_emitted = true`), `P_n = P` and `I(z; P_n) = log(1 + s) > 0` for ALL `n : ℕ`;
       - Under uncut repeated self-echo (`reafferent_cut = false`, `is_self_emitted = true`),
         `zᵀ P_n z = s / (1 + n s)` for ALL `n : ℕ`, strictly descending at every step
         `I(z; P_{n+1}) < I(z; P_n)` and **collapsing asymptotically to `0`**
         (`Tendsto (fun n => I(z; P_n)) atTop (nhds 0)` — total false certainty with zero
         external observation!), while keeping `0.0` drift on every `P`-orthogonal `u` for ALL
         `n : ℕ`;
       - Concrete non-diagonal SPD `2 × 2` witness `P₀ = !![2, 1; 1, 2]` with non-Euclidean-
         orthogonal `P₀`-orthogonal pair `z = ![1, 0]`, `u = ![-1, 2]` (`u · z = -1 ≠ 0`,
         `uᵀ P₀ z = 0`), coupled to upstream `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest verified inventory):
- **Genuine upstream Spine-rooted objects reached directly by ALL 4 theorem types (`Tools/GenViews.lean`):**
  - All 4 headline theorems directly reference `Foundation.Rung0.loheRHS` (via `twoOscAmpQuat` and
    `twoOscMotherEnergy` with explicit `diagDriveQuat`), satisfying `Tools/GenViews.lean`'s
    `reachesSpine` gate for `root := .rooted` (matching the Wave 27/29 convention). Theorem 1
    additionally consumes `Foundation.Rung0.tangentProj` (from `MotherPrimitive`) and directly
    bridges `loheRHS` on `S³ ⊂ ℍ` to `tangentProj` on `EuclideanSpace ℝ (Fin 4)` via
    `Quaternion.linearIsometryEquivTuple`; Theorem 2 additionally consumes Wave 26
    `FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze`.
- **SCOPE (honest; do not round up):**
  - Theorems 2–4 formalize standalone finite-dimensional scope-stack linear algebra, simplex
    information geometry, and Sherman–Morrison precision dynamics paired with explicitly declared
    scalar-drive `loheRHS` modelling bridges in `NodeMeta.imports`.
  - In Theorem 3, `invEntropyWeightW30` uses inverse Shannon entropy `H(p_k)⁻¹` as a precision
    proxy; no formal identity with the Fisher information matrix is proved here.
  - In Theorem 4, `is_self_emitted : Bool` models an efference-copy source flag; single-step
    uncut self-echo and external-world observation invoke the same `smUpdateW30` operator, and the
    mathematical separation proved is between gated all-`n` invariance (`I = log(1 + s) > 0`) and
    ungated `n`-fold self-echo collapse (`I_n = log(1 + s / (1 + n s)) → 0`).
  - No formal equivalence with any external Python runtime, corpus, tokenizer, or empirical
    benchmark is proved here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation
import Foundation.Rung0_Substrate.UnifiedOrganIntegrationAndGroundingLaws
import Foundation.Rung0_Substrate.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ArbitraryDepthLoheScopeStackAndMindLoopLaws

open Foundation.Meta
open Foundation.Rung0
open Filter Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion Topology

noncomputable section

/-! ============================================================================
    SECTION 0 — SHARED UPSTREAM ROOTED WRAPPERS, EUCLIDEAN & `O(D)` HELPERS
    ============================================================================ -/

section SharedHelpersW30

/-- Alias for Wave 19 `twoOscAmpQuat` (`S¹ ⊂ S³ ⊂ ℍ` `loheRHS` competition trajectory). -/
abbrev twoOscAmpQuatW30 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpQuat

/-- Alias for Wave 19 `twoOscMotherEnergy`. -/
abbrev twoOscMotherEnergyW30 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscMotherEnergy

/-- Alias for Wave 15 `diagDriveQuat`. -/
abbrev diagDriveQuatW30 :=
  Foundation.Rung0.TimeAsDepthAndAdaptiveSettling.diagDriveQuat

/-- Named extraction pack for two-oscillator `loheRHS` ODE, dissipation, and limits. -/
private structure TwoOscPackW30 (r₁ r₂ g₁ g₂ : ℝ) : Prop where
  norm_one : ∀ τ : ℝ, ‖twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ‖ = 1
  ode : ∀ τ : ℝ,
    HasDerivAt (twoOscAmpQuatW30 r₁ r₂ g₁ g₂)
      (loheRHS (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW30 ![g₁, g₂, 0, 0] (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ))) τ
  energy_deriv : ∀ τ : ℝ,
    HasDerivAt (fun t => twoOscMotherEnergyW30 g₁ g₂ (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ t))
      (-(‖loheRHS (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW30 ![g₁, g₂, 0, 0] (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ))‖ ^ 2)) τ
  gt_diss : g₂ < g₁ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW30 ![g₁, g₂, 0, 0] (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  gt_re_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 1)
  gt_im_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 0)
  lt_diss : g₁ < g₂ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW30 ![g₁, g₂, 0, 0] (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  lt_re_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 0)
  lt_im_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW30 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 1)

private lemma twoOsc_core_w30 {r₁ r₂ : ℝ} (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (g₁ g₂ : ℝ) :
    TwoOscPackW30 r₁ r₂ g₁ g₂ := by
  obtain ⟨⟨_, _, ⟨h2osc, _⟩⟩, _, _⟩ :=
    UnifiedOrganIntegrationAndGroundingLaws.autonomous_freeroll_thought_threeway_agency_and_detached_world_viability.{0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨hnorm, hode, henergy, hgt, hlt⟩ := h2osc r₁ r₂ g₁ g₂ hr₁ hr₂
  exact ⟨hnorm, hode, henergy,
    fun h => (hgt h).1, fun h => (hgt h).2.2.1, fun h => (hgt h).2.2.2,
    fun h => (hlt h).1, fun h => (hlt h).2.2.1, fun h => (hlt h).2.2.2⟩

/-- Explicit constructor for a 2D Euclidean vector in `EuclideanSpace ℝ (Fin 2)`. -/
def mkEuc2W30 (x y : ℝ) : EuclideanSpace ℝ (Fin 2) :=
  (EuclideanSpace.equiv (Fin 2) ℝ).symm ![x, y]

/-- Explicit constructor for a 4D Euclidean vector in `EuclideanSpace ℝ (Fin 4)`. -/
def mkEuc4W30 (a b c d : ℝ) : EuclideanSpace ℝ (Fin 4) :=
  (EuclideanSpace.equiv (Fin 4) ℝ).symm ![a, b, c, d]

/-- Standard basis unit vector `e_i` in `EuclideanSpace ℝ (Fin D)`. -/
def stdBasisW30 {D : ℕ} (i : Fin D) : EuclideanSpace ℝ (Fin D) :=
  (EuclideanSpace.equiv (Fin D) ℝ).symm (Pi.single i (1 : ℝ))

lemma stdBasisW30_apply {D : ℕ} (i j : Fin D) :
    stdBasisW30 i j = if j = i then (1 : ℝ) else 0 := by
  simp [stdBasisW30]

lemma inner_stdBasisW30 {D : ℕ} (i j : Fin D) :
    inner ℝ (stdBasisW30 i) (stdBasisW30 j) = if i = j then (1 : ℝ) else 0 := by
  rw [PiLp.inner_apply]
  simp only [stdBasisW30_apply, RCLike.inner_apply, conj_trivial]
  rw [Finset.sum_eq_single j]
  · simp [eq_comm]
  · intro k _ hk; simp [hk]
  · intro h; exact absurd (Finset.mem_univ j) h

lemma norm_stdBasisW30 {D : ℕ} (i : Fin D) : ‖stdBasisW30 i‖ = 1 := by
  have hsq : ‖stdBasisW30 i‖ ^ 2 = 1 ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, inner_stdBasisW30]; simp
  nlinarith [norm_nonneg (stdBasisW30 i)]

lemma inner_mkEuc2W30 (x₁ y₁ x₂ y₂ : ℝ) :
    inner ℝ (mkEuc2W30 x₁ y₁) (mkEuc2W30 x₂ y₂) = x₁ * x₂ + y₁ * y₂ := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [mkEuc2W30, mul_comm]

lemma norm_sq_mkEuc2W30 (x y : ℝ) :
    ‖mkEuc2W30 x y‖ ^ 2 = x ^ 2 + y ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_mkEuc2W30]
  ring

lemma norm_mkEuc2W30_eq_one {x y : ℝ} (h : x ^ 2 + y ^ 2 = 1) :
    ‖mkEuc2W30 x y‖ = 1 := by
  have hsq : ‖mkEuc2W30 x y‖ ^ 2 = 1 ^ 2 := by rw [norm_sq_mkEuc2W30, h]; norm_num
  nlinarith [norm_nonneg (mkEuc2W30 x y)]

lemma inner_mkEuc4W30 (a₁ b₁ c₁ d₁ a₂ b₂ c₂ d₂ : ℝ) :
    inner ℝ (mkEuc4W30 a₁ b₁ c₁ d₁) (mkEuc4W30 a₂ b₂ c₂ d₂) =
      a₁ * a₂ + b₁ * b₂ + c₁ * c₂ + d₁ * d₂ := by
  rw [PiLp.inner_apply, Fin.sum_univ_four]
  simp [mkEuc4W30, mul_comm]

lemma norm_sq_mkEuc4W30 (a b c d : ℝ) :
    ‖mkEuc4W30 a b c d‖ ^ 2 = a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_mkEuc4W30]
  ring

lemma norm_mkEuc4W30_eq_one {a b c d : ℝ} (h : a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = 1) :
    ‖mkEuc4W30 a b c d‖ = 1 := by
  have hsq : ‖mkEuc4W30 a b c d‖ ^ 2 = 1 ^ 2 := by rw [norm_sq_mkEuc4W30, h]; norm_num
  nlinarith [norm_nonneg (mkEuc4W30 a b c d)]

/-- Action of a real `D × D` matrix `A` on `EuclideanSpace ℝ (Fin D)`. -/
def matActW30 {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) (x : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  (EuclideanSpace.equiv (Fin D) ℝ).symm (A.mulVec (EuclideanSpace.equiv (Fin D) ℝ x))

lemma matActW30_apply {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ)
    (x : EuclideanSpace ℝ (Fin D)) (i : Fin D) :
    matActW30 A x i = ∑ j : Fin D, A i j * x j := by
  simp [matActW30, Matrix.mulVec, dotProduct]

lemma matActW30_one {D : ℕ} (x : EuclideanSpace ℝ (Fin D)) :
    matActW30 (1 : Matrix (Fin D) (Fin D) ℝ) x = x := by
  ext i
  simp [matActW30_apply, Matrix.one_apply]

lemma matActW30_zero {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    matActW30 A (0 : EuclideanSpace ℝ (Fin D)) = 0 := by
  ext i
  simp [matActW30_apply]

lemma matActW30_mul {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ)
    (x : EuclideanSpace ℝ (Fin D)) :
    matActW30 (A * B) x = matActW30 A (matActW30 B x) := by
  ext i
  simp only [matActW30_apply, Matrix.mul_apply, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun k _ => by ring))

lemma matActW30_add {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ)
    (x y : EuclideanSpace ℝ (Fin D)) :
    matActW30 A (x + y) = matActW30 A x + matActW30 A y := by
  ext i
  simp [matActW30_apply, mul_add, Finset.sum_add_distrib]

lemma matActW30_add_left {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ)
    (x : EuclideanSpace ℝ (Fin D)) :
    matActW30 (A + B) x = matActW30 A x + matActW30 B x := by
  ext i
  simp [matActW30_apply, add_mul, Finset.sum_add_distrib]

lemma matActW30_sub {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ)
    (x y : EuclideanSpace ℝ (Fin D)) :
    matActW30 A (x - y) = matActW30 A x - matActW30 A y := by
  ext i
  simp [matActW30_apply, mul_sub, Finset.sum_sub_distrib]

lemma matActW30_smul {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) (c : ℝ)
    (x : EuclideanSpace ℝ (Fin D)) :
    matActW30 A (c • x) = c • matActW30 A x := by
  ext i
  simp only [matActW30_apply, PiLp.smul_apply, smul_eq_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => by ring)

lemma matActW30_sum {D : ℕ} {ι : Type*} (s : Finset ι)
    (A : Matrix (Fin D) (Fin D) ℝ) (f : ι → EuclideanSpace ℝ (Fin D)) :
    matActW30 A (∑ j ∈ s, f j) = ∑ j ∈ s, matActW30 A (f j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [matActW30_zero]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, matActW30_add, ih, Finset.sum_insert ha]

lemma inner_matActW30_left {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ)
    (x y : EuclideanSpace ℝ (Fin D)) :
    inner ℝ (matActW30 A x) y = inner ℝ x (matActW30 Aᵀ y) := by
  simp only [PiLp.inner_apply, matActW30_apply, Matrix.transpose_apply, RCLike.inner_apply,
    conj_trivial, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => by ring))

lemma orth_mul_transpose_w30 {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1) :
    Q * Qᵀ = 1 :=
  mul_eq_one_comm.mp hQ

lemma inner_matActW30_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (x y : EuclideanSpace ℝ (Fin D)) :
    inner ℝ (matActW30 Q x) (matActW30 Q y) = inner ℝ x y := by
  rw [inner_matActW30_left, ← matActW30_mul, hQ, matActW30_one]

lemma norm_matActW30_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (x : EuclideanSpace ℝ (Fin D)) :
    ‖matActW30 Q x‖ = ‖x‖ := by
  have hsq : ‖matActW30 Q x‖ ^ 2 = ‖x‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq, inner_matActW30_orth hQ]
  nlinarith [norm_nonneg (matActW30 Q x), norm_nonneg x]

lemma matActW30_conj_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (A : Matrix (Fin D) (Fin D) ℝ) (x : EuclideanSpace ℝ (Fin D)) :
    matActW30 (Q * A * Qᵀ) (matActW30 Q x) = matActW30 Q (matActW30 A x) := by
  rw [← matActW30_mul, ← matActW30_mul]
  have hmat : Q * A * Qᵀ * Q = Q * A := by
    calc
      Q * A * Qᵀ * Q = Q * A * (Qᵀ * Q) := by simp only [Matrix.mul_assoc]
      _ = Q * A := by rw [hQ, Matrix.mul_one]
  rw [hmat]

/-- Concrete 2D improper orthogonal reflection (`Q ∈ O(2)` with `det(Q) = -1`). -/
def reflect2W30 : Matrix (Fin 2) (Fin 2) ℝ :=
  !![1, 0; 0, -1]

lemma reflect2W30_orth : reflect2W30ᵀ * reflect2W30 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [reflect2W30, Matrix.mul_apply, Fin.sum_univ_two]

lemma reflect2W30_det : Matrix.det reflect2W30 = -1 := by
  simp [reflect2W30, Matrix.det_fin_two]

/-- Concrete 4D improper orthogonal reflection (`Q ∈ O(4)` with `det(Q) = -1`). -/
def reflect4W30 : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal ![1, -1, 1, 1]

lemma reflect4W30_orth : reflect4W30ᵀ * reflect4W30 = 1 := by
  ext i j
  rw [reflect4W30, Matrix.diagonal_transpose, Matrix.diagonal_mul_diagonal]
  fin_cases i <;> fin_cases j <;> simp

lemma reflect4W30_det : Matrix.det reflect4W30 = -1 := by
  rw [reflect4W30, Matrix.det_diagonal, Fin.prod_univ_four]
  simp [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]

end SharedHelpersW30

/-! ============================================================================
    SECTION 1 — ARBITRARY-DEPTH GAUGE-TWISTED LOHE NON-COLLAPSE & POISE LAWS
    ============================================================================ -/

section ArbitraryDepthGaugeTwistedLohe

/-- Geodesic exponential map on the unit sphere `S^{D-1} ⊂ EuclideanSpace ℝ (Fin D)`, built
    directly on upstream `Foundation.Rung0.tangentProj`: moves unit vector `z` along unit
    tangent direction `u = t / ‖t‖` (`t = tangentProj z v`) by geodesic angle `θ = ‖t‖`. -/
def sphereExpMapW30 {D : ℕ} (z v : EuclideanSpace ℝ (Fin D)) : EuclideanSpace ℝ (Fin D) :=
  let t := tangentProj z v
  let θ := ‖t‖
  if θ = 0 then z
  else Real.cos θ • z + Real.sin θ • (θ⁻¹ • t)

/-- Any geodesic combination `cos θ • z + sin θ • u` of orthonormal vectors `z ⊥ u` has unit norm. -/
lemma norm_geodesic_combo_w30 {D : ℕ} {z u : EuclideanSpace ℝ (Fin D)}
    (hz : ‖z‖ = 1) (hu : ‖u‖ = 1) (hzu : inner ℝ z u = 0) (θ : ℝ) :
    ‖Real.cos θ • z + Real.sin θ • u‖ = 1 := by
  have hsq : ‖Real.cos θ • z + Real.sin θ • u‖ ^ 2 = 1 ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, real_inner_comm z u, hzu, hz, hu]
    have htrig := Real.cos_sq_add_sin_sq θ
    nlinarith
  nlinarith [norm_nonneg (Real.cos θ • z + Real.sin θ • u)]

/-- Exact unit-sphere invariance of `sphereExpMapW30` using upstream `MotherPrimitive.tangentProj_tangent`. -/
lemma norm_sphereExpMapW30 {D : ℕ} {z : EuclideanSpace ℝ (Fin D)} (hz : ‖z‖ = 1)
    (v : EuclideanSpace ℝ (Fin D)) :
    ‖sphereExpMapW30 z v‖ = 1 := by
  unfold sphereExpMapW30
  dsimp only
  split_ifs with hθ
  · exact hz
  · have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
    have htan : inner ℝ (tangentProj z v) z = 0 := tangentProj_tangent z v hzz
    have hθ_pos : 0 < ‖tangentProj z v‖ := lt_of_le_of_ne (norm_nonneg _) (Ne.symm hθ)
    have hu_norm : ‖‖tangentProj z v‖⁻¹ • tangentProj z v‖ = 1 := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hθ_pos), inv_mul_cancel₀ hθ]
    have hzu : inner ℝ z (‖tangentProj z v‖⁻¹ • tangentProj z v) = 0 := by
      rw [real_inner_smul_right, real_inner_comm, htan, mul_zero]
    exact norm_geodesic_combo_w30 hz hu_norm hzu ‖tangentProj z v‖

/-- Direct `S³ ⊂ ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)` bridge connecting `sphereExpMapW30` at `D = 4`
    to upstream `BridgeLohe.loheRHS`: the mapped negative Lohe velocity equals the exact
    `tangentProj` tangent vector stepped by `sphereExpMapW30`. -/
lemma sphereExpMapW30_s3_loheRHS_bridge (q g : ℍ) (hq : ‖q‖ = 1) :
    let Φ := Quaternion.linearIsometryEquivTuple
    Φ (-loheRHS q g) = tangentProj (Φ q) (Φ g) ∧
    sphereExpMapW30 (Φ q) (Φ g) =
      if ‖loheRHS q g‖ = 0 then Φ q
      else Real.cos ‖loheRHS q g‖ • Φ q +
        Real.sin ‖loheRHS q g‖ • (‖loheRHS q g‖⁻¹ • Φ (-loheRHS q g)) := by
  dsimp only
  set Φ := Quaternion.linearIsometryEquivTuple
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  have hneg : -loheRHS q g = tangentProj q g := by
    rw [loheRHS_eq_neg_tangentProj hqq, neg_neg]
  have htan : Φ (-loheRHS q g) = tangentProj (Φ q) (Φ g) := by
    rw [hneg, tangentProj_linearIsometryEquiv]
  have hnorm : ‖tangentProj (Φ q) (Φ g)‖ = ‖loheRHS q g‖ := by
    rw [← htan, Φ.norm_map, norm_neg]
  refine ⟨htan, ?_⟩
  unfold sphereExpMapW30
  dsimp only
  rw [hnorm, ← htan]

/-- Exact `O(D)` equivariance of upstream `tangentProj`. -/
lemma tangentProj_matActW30_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (z v : EuclideanSpace ℝ (Fin D)) :
    tangentProj (matActW30 Q z) (matActW30 Q v) = matActW30 Q (tangentProj z v) := by
  unfold tangentProj
  rw [inner_matActW30_orth hQ, matActW30_sub, matActW30_smul]

/-- Exact `O(D)` equivariance of `sphereExpMapW30`. -/
lemma sphereExpMapW30_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (z v : EuclideanSpace ℝ (Fin D)) :
    sphereExpMapW30 (matActW30 Q z) (matActW30 Q v) = matActW30 Q (sphereExpMapW30 z v) := by
  unfold sphereExpMapW30
  dsimp only
  rw [tangentProj_matActW30_orth hQ, norm_matActW30_orth hQ]
  split_ifs with hθ
  · rfl
  · rw [matActW30_add, matActW30_smul, matActW30_smul, matActW30_smul]

/-- Pairwise gauge-twisted affinity `⟨z_i, R_ij z_j⟩`. -/
def affinityW30 {N D : ℕ} (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i j : Fin N) : ℝ :=
  inner ℝ (z i) (matActW30 (R i j) (z j))

/-- Gauge-invariant Boltzmann/softmax coupling weights `K_ij(z, R) ∝ exp(β ⟨z_i, R_ij z_j⟩)`. -/
def attnWeightW30 {N D : ℕ} (β : ℝ) (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i j : Fin N) : ℝ :=
  Real.exp (β * affinityW30 z R i j) / ∑ k : Fin N, Real.exp (β * affinityW30 z R i k)

/-- General C4 Liquid-Crystal Poise / Rényi-2 root-purity `PAS(K) = √(∑ K_j²)` on a simplex. -/
def pasSimplexW30 {n : ℕ} (K : Fin n → ℝ) : ℝ :=
  Real.sqrt (∑ j : Fin n, (K j) ^ 2)

/-- Per-oscillator `PAS_K` poise value `√(∑_j K_ij²)`. -/
def pasKW30 {N D : ℕ} (β : ℝ) (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i : Fin N) : ℝ :=
  pasSimplexW30 (attnWeightW30 β z R i)

/-- Anchored gauge-twisted Lohe ambient drive at oscillator `i`. -/
def loheDriveW30 {N D : ℕ} (η β γ : ℝ) (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ)
    (z : Fin N → EuclideanSpace ℝ (Fin D)) (i : Fin N) : EuclideanSpace ℝ (Fin D) :=
  η • ((∑ j : Fin N, attnWeightW30 β z R i j • matActW30 (R i j) (z j)) + γ • z₀ i)

/-- Geodesic angular velocity `‖tangentProj (z_i) (drive_i)‖` at oscillator `i`. -/
def angVelW30 {N D : ℕ} (η β γ : ℝ) (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ)
    (z : Fin N → EuclideanSpace ℝ (Fin D)) (i : Fin N) : ℝ :=
  ‖tangentProj (z i) (loheDriveW30 η β γ z₀ R z i)‖

/-- One discrete depth step of the geodesic gauge-twisted anchored Lohe stack. -/
def loheStepW30 {N D : ℕ} (η β γ : ℝ) (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ)
    (z : Fin N → EuclideanSpace ℝ (Fin D)) (i : Fin N) : EuclideanSpace ℝ (Fin D) :=
  sphereExpMapW30 (z i) (loheDriveW30 η β γ z₀ R z i)

/-- Depth-`τ` trajectory of the geodesic gauge-twisted anchored Lohe stack (`τ : ℕ`). -/
def loheTrajW30 {N D : ℕ} (η β γ : ℝ) (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) :
    ℕ → (Fin N → EuclideanSpace ℝ (Fin D))
  | 0 => z₀
  | τ + 1 => loheStepW30 η β γ z₀ R (loheTrajW30 η β γ z₀ R τ)

lemma loheTrajW30_norm_one {N D : ℕ} (η β γ : ℝ)
    {z₀ : Fin N → EuclideanSpace ℝ (Fin D)} (hz₀ : ∀ i, ‖z₀ i‖ = 1)
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) :
    ∀ τ : ℕ, ∀ i : Fin N, ‖loheTrajW30 η β γ z₀ R τ i‖ = 1 := by
  intro τ
  induction τ with
  | zero => exact hz₀
  | succ τ ih =>
    intro i
    exact norm_sphereExpMapW30 (ih i) _

lemma affinityW30_orth {N D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i j : Fin N) :
    affinityW30 (fun k => matActW30 Q (z k)) (fun a b => Q * R a b * Qᵀ) i j =
      affinityW30 z R i j := by
  unfold affinityW30
  rw [matActW30_conj_orth hQ, inner_matActW30_orth hQ]

lemma attnWeightW30_orth {N D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (β : ℝ) (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i j : Fin N) :
    attnWeightW30 β (fun k => matActW30 Q (z k)) (fun a b => Q * R a b * Qᵀ) i j =
      attnWeightW30 β z R i j := by
  unfold attnWeightW30
  simp only [affinityW30_orth hQ]

lemma pasKW30_orth {N D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (β : ℝ) (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i : Fin N) :
    pasKW30 β (fun k => matActW30 Q (z k)) (fun a b => Q * R a b * Qᵀ) i =
      pasKW30 β z R i := by
  unfold pasKW30 pasSimplexW30
  simp only [attnWeightW30_orth hQ]

lemma loheDriveW30_orth {N D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (η β γ : ℝ) (z₀ z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i : Fin N) :
    loheDriveW30 η β γ (fun k => matActW30 Q (z₀ k)) (fun a b => Q * R a b * Qᵀ)
        (fun k => matActW30 Q (z k)) i =
      matActW30 Q (loheDriveW30 η β γ z₀ R z i) := by
  unfold loheDriveW30
  rw [matActW30_smul, matActW30_add, matActW30_smul, matActW30_sum]
  congr 2
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [attnWeightW30_orth hQ, matActW30_conj_orth hQ, matActW30_smul]

lemma angVelW30_orth {N D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (η β γ : ℝ) (z₀ z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i : Fin N) :
    angVelW30 η β γ (fun k => matActW30 Q (z₀ k)) (fun a b => Q * R a b * Qᵀ)
        (fun k => matActW30 Q (z k)) i =
      angVelW30 η β γ z₀ R z i := by
  unfold angVelW30
  rw [loheDriveW30_orth hQ, tangentProj_matActW30_orth hQ, norm_matActW30_orth hQ]

lemma loheTrajW30_orth_covariant {N D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (η β γ : ℝ) (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) :
    ∀ τ : ℕ,
      loheTrajW30 η β γ (fun k => matActW30 Q (z₀ k)) (fun a b => Q * R a b * Qᵀ) τ =
        fun k => matActW30 Q (loheTrajW30 η β γ z₀ R τ k) := by
  intro τ
  induction τ with
  | zero => rfl
  | succ τ ih =>
    funext i
    simp only [loheTrajW30, ih, loheStepW30]
    rw [loheDriveW30_orth hQ, sphereExpMapW30_orth hQ]

/-! ### General `C4` Liquid-Crystal Poise bounds (`pasSimplexW30`) -/

lemma pasSimplexW30_bounds {n : ℕ} (hn : 1 ≤ n) {K : Fin n → ℝ}
    (hK_nn : ∀ j, 0 ≤ K j) (hK_sum : ∑ j : Fin n, K j = 1) :
    (1 / Real.sqrt (n : ℝ) ≤ pasSimplexW30 K ∧ pasSimplexW30 K ≤ 1) ∧
    ((∃ i j : Fin n, K i ≠ K j) → 1 / Real.sqrt (n : ℝ) < pasSimplexW30 K) ∧
    ((∀ j : Fin n, K j < 1) → pasSimplexW30 K < 1) := by
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hn)
  have hvar : ∑ j : Fin n, (K j - 1 / (n : ℝ)) ^ 2 = ∑ j : Fin n, (K j) ^ 2 - 1 / (n : ℝ) := by
    have hexp : ∀ j : Fin n,
        (K j - 1 / (n : ℝ)) ^ 2 = (K j) ^ 2 - (2 / (n : ℝ)) * K j + (1 / (n : ℝ)) ^ 2 := by
      intro j; ring
    simp_rw [hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hK_sum,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hn_pos.ne']
    ring
  have hvar_nn : 0 ≤ ∑ j : Fin n, (K j - 1 / (n : ℝ)) ^ 2 :=
    Finset.sum_nonneg (fun j _ => sq_nonneg _)
  have hsum_ge : 1 / (n : ℝ) ≤ ∑ j : Fin n, (K j) ^ 2 := by linarith
  have hK_le1 : ∀ j : Fin n, K j ≤ 1 := by
    intro j
    have hle := Finset.single_le_sum (f := K) (fun k _ => hK_nn k) (Finset.mem_univ j)
    linarith
  have hsum_le1 : ∑ j : Fin n, (K j) ^ 2 ≤ 1 := by
    calc
      ∑ j : Fin n, (K j) ^ 2 ≤ ∑ j : Fin n, K j := by
        refine Finset.sum_le_sum (fun j _ => ?_)
        nlinarith [hK_nn j, hK_le1 j]
      _ = 1 := hK_sum
  have hinv_sqrt : 1 / Real.sqrt (n : ℝ) = Real.sqrt (1 / (n : ℝ)) := by
    rw [Real.sqrt_div zero_le_one, Real.sqrt_one]
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩
  · rw [hinv_sqrt]
    exact Real.sqrt_le_sqrt hsum_ge
  · calc
      pasSimplexW30 K = Real.sqrt (∑ j : Fin n, (K j) ^ 2) := rfl
      _ ≤ Real.sqrt 1 := Real.sqrt_le_sqrt hsum_le1
      _ = 1 := Real.sqrt_one
  · rintro ⟨i, j, hij⟩
    have hneq : K i ≠ 1 / (n : ℝ) ∨ K j ≠ 1 / (n : ℝ) := by
      by_contra hall
      push Not at hall
      exact hij (hall.1.trans hall.2.symm)
    have hvar_pos : 0 < ∑ k : Fin n, (K k - 1 / (n : ℝ)) ^ 2 := by
      rcases hneq with hi | hj
      · exact Finset.sum_pos' (fun k _ => sq_nonneg _)
          ⟨i, Finset.mem_univ i, sq_pos_of_ne_zero (sub_ne_zero.mpr hi)⟩
      · exact Finset.sum_pos' (fun k _ => sq_nonneg _)
          ⟨j, Finset.mem_univ j, sq_pos_of_ne_zero (sub_ne_zero.mpr hj)⟩
    have hsum_gt : 1 / (n : ℝ) < ∑ k : Fin n, (K k) ^ 2 := by linarith
    rw [hinv_sqrt]
    exact Real.sqrt_lt_sqrt (by positivity) hsum_gt
  · intro hlt1
    have hex_pos : ∃ j₀ : Fin n, 0 < K j₀ := by
      by_contra hall
      push Not at hall
      have hzero : ∑ j : Fin n, K j = 0 :=
        Finset.sum_eq_zero (fun j _ => le_antisymm (hall j) (hK_nn j))
      linarith
    rcases hex_pos with ⟨j₀, hj₀⟩
    have hsum_lt1 : ∑ j : Fin n, (K j) ^ 2 < 1 := by
      calc
        ∑ j : Fin n, (K j) ^ 2 < ∑ j : Fin n, K j := by
          refine Finset.sum_lt_sum (fun j _ => ?_) ⟨j₀, Finset.mem_univ j₀, ?_⟩
          · nlinarith [hK_nn j, hK_le1 j]
          · nlinarith [hj₀, hlt1 j₀]
        _ = 1 := hK_sum
    calc
      pasSimplexW30 K = Real.sqrt (∑ j : Fin n, (K j) ^ 2) := rfl
      _ < Real.sqrt 1 := Real.sqrt_lt_sqrt (Finset.sum_nonneg (fun j _ => sq_nonneg _)) hsum_lt1
      _ = 1 := Real.sqrt_one

lemma attnWeightW30_pos {N D : ℕ} (β : ℝ) (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i j : Fin N) :
    0 < attnWeightW30 β z R i j := by
  unfold attnWeightW30
  have hnum : 0 < Real.exp (β * affinityW30 z R i j) := Real.exp_pos _
  have hden : 0 < ∑ k : Fin N, Real.exp (β * affinityW30 z R i k) :=
    Finset.sum_pos' (fun k _ => (Real.exp_pos _).le) ⟨j, Finset.mem_univ j, hnum⟩
  exact div_pos hnum hden

lemma attnWeightW30_sum_one {N D : ℕ} (hN : 1 ≤ N) (β : ℝ)
    (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i : Fin N) :
    ∑ j : Fin N, attnWeightW30 β z R i j = 1 := by
  unfold attnWeightW30
  have h0 : Fin N := ⟨0, Nat.lt_of_lt_of_le Nat.zero_lt_one hN⟩
  have hden_pos : 0 < ∑ k : Fin N, Real.exp (β * affinityW30 z R i k) :=
    Finset.sum_pos' (fun k _ => (Real.exp_pos _).le) ⟨h0, Finset.mem_univ h0, Real.exp_pos _⟩
  rw [← Finset.sum_div, div_self hden_pos.ne']

lemma attnWeightW30_lt_one {N D : ℕ} (hN : 2 ≤ N) (β : ℝ)
    (z : Fin N → EuclideanSpace ℝ (Fin D))
    (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ) (i j : Fin N) :
    attnWeightW30 β z R i j < 1 := by
  have hsum := attnWeightW30_sum_one (by omega : 1 ≤ N) β z R i
  have hex_other : ∃ k : Fin N, k ≠ j := by
    by_cases hj0 : j.val = 0
    · exact ⟨⟨1, by omega⟩, fun h => by have hv : (1 : ℕ) = j.val := congrArg Fin.val h; omega⟩
    · exact ⟨⟨0, by omega⟩, fun h => by have hv : (0 : ℕ) = j.val := congrArg Fin.val h; omega⟩
  rcases hex_other with ⟨k, hkj⟩
  have hpair : attnWeightW30 β z R i j + attnWeightW30 β z R i k ≤ ∑ m : Fin N, attnWeightW30 β z R i m := by
    have hsub : ({j, k} : Finset (Fin N)) ⊆ Finset.univ := Finset.subset_univ _
    have hle := Finset.sum_le_sum_of_subset_of_nonneg hsub
      (fun m _ _ => (attnWeightW30_pos β z R i m).le)
    rw [Finset.sum_pair hkj.symm] at hle
    exact hle
  linarith [attnWeightW30_pos β z R i k]

/-- Exact 2-oscillator `PAS_K` formula in terms of the off-diagonal softmax weight `w`. -/
private lemma pasKW30_two_unit_eq {D : ℕ} (β : ℝ) {z : Fin 2 → EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z 0‖ = 1) (hz1 : ‖z 1‖ = 1) (i : Fin 2) :
    let s := inner ℝ (z 0) (z 1)
    let w := Real.exp (β * s) / (Real.exp β + Real.exp (β * s))
    pasKW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) i =
      Real.sqrt (1 / 2 + 2 * (1 / 2 - w) ^ 2) := by
  dsimp only
  set s := inner ℝ (z 0) (z 1)
  set w := Real.exp (β * s) / (Real.exp β + Real.exp (β * s))
  have haff00 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 0 = 1 := by
    simp [affinityW30, matActW30_one, hz0]
  have haff11 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 1 = 1 := by
    simp [affinityW30, matActW30_one, hz1]
  have haff01 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 1 = s := by
    simp [affinityW30, matActW30_one, s]
  have haff10 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 0 = s := by
    simp [affinityW30, matActW30_one, real_inner_comm, s]
  have hw01 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 1 = w := by
    unfold attnWeightW30
    rw [Fin.sum_univ_two, haff00, haff01, mul_one]
  have hw10 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 0 = w := by
    unfold attnWeightW30
    rw [Fin.sum_univ_two, haff10, haff11, mul_one, add_comm]
  have hw00 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 0 = 1 - w := by
    have hsum := attnWeightW30_sum_one (by omega : 1 ≤ 2) β z
      (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0
    rw [Fin.sum_univ_two, hw01] at hsum; linarith
  have hw11 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 1 = 1 - w := by
    have hsum := attnWeightW30_sum_one (by omega : 1 ≤ 2) β z
      (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1
    rw [Fin.sum_univ_two, hw10] at hsum; linarith
  fin_cases i
  · change pasKW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 = _
    unfold pasKW30 pasSimplexW30
    rw [Fin.sum_univ_two, hw00, hw01]; congr 1; ring
  · change pasKW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 = _
    unfold pasKW30 pasSimplexW30
    rw [Fin.sum_univ_two, hw10, hw11]; congr 1; ring

/-! ### Elementary trigonometric bounds for geodesic contraction & trap intervals -/

private lemma one_sub_cos_le_half_sq (x : ℝ) : 1 - Real.cos x ≤ x ^ 2 / 2 := by
  have h1 : 1 - Real.cos x = 2 * Real.sin (x / 2) ^ 2 := by
    have hc := Real.cos_two_mul (x / 2)
    have hsc := Real.cos_sq_add_sin_sq (x / 2)
    have h2 : 2 * (x / 2) = x := by ring
    rw [h2] at hc
    nlinarith
  have hsin : |Real.sin (x / 2)| ≤ |x / 2| := Real.abs_sin_le_abs
  have hsq : Real.sin (x / 2) ^ 2 ≤ (x / 2) ^ 2 := by
    have habs : |Real.sin (x / 2)| ^ 2 ≤ |x / 2| ^ 2 :=
      pow_le_pow_left₀ (abs_nonneg _) hsin 2
    simpa [sq_abs] using habs
  linarith

private lemma three_quarters_mul_le_sin {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x ≤ 1 / 2) :
    (3 / 4 : ℝ) * x ≤ Real.sin x := by
  rcases eq_or_lt_of_le hx0 with rfl | hx_pos
  · simp
  · have hcube : x - x ^ 3 / 4 < Real.sin x :=
      Real.sin_gt_sub_cube hx_pos (by linarith)
    have hx2 : x ^ 2 ≤ 1 / 4 := by nlinarith only [hx0, hx1]
    have hx3 : x ^ 3 ≤ x / 4 := by
      have : x ^ 3 = x * x ^ 2 := by ring
      rw [this]
      nlinarith only [hx0, hx2]
    linarith

private lemma half_mul_le_sin_unit {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x ≤ 1) :
    (1 / 2 : ℝ) * x ≤ Real.sin x := by
  rcases eq_or_lt_of_le hx0 with rfl | hx_pos
  · simp
  · have hcube : x - x ^ 3 / 4 < Real.sin x :=
      Real.sin_gt_sub_cube hx_pos hx1
    have hx2 : x ^ 2 ≤ 1 := by nlinarith only [hx0, hx1]
    have hx3 : x ^ 3 ≤ x := by
      have : x ^ 3 = x * x ^ 2 := by ring
      rw [this]
      nlinarith only [hx0, hx2]
    linarith

/-! ### Regime 1: Naive un-anchored untwisted averaging (`N = 2, R = I, γ = 0`) geometric collapse -/

private lemma tangentProj_two_avg_unit {D : ℕ} {z₁ z₂ : EuclideanSpace ℝ (Fin D)}
    (hz₁ : ‖z₁‖ = 1) (η w : ℝ) :
    tangentProj z₁ (η • ((1 - w) • z₁ + w • z₂)) =
      (η * w) • (z₂ - inner ℝ z₁ z₂ • z₁) := by
  have hzz : inner ℝ z₁ z₁ = 1 := by rw [real_inner_self_eq_norm_sq, hz₁]; norm_num
  unfold tangentProj
  rw [real_inner_smul_left, inner_add_left, real_inner_smul_left, real_inner_smul_left, hzz,
    real_inner_comm z₂ z₁]
  ext i
  simp only [PiLp.sub_apply, PiLp.smul_apply, PiLp.add_apply, smul_eq_mul]
  ring

private lemma inner_combo_combo_w30 {D : ℕ} (a b : ℝ)
    (x y u v : EuclideanSpace ℝ (Fin D)) :
    inner ℝ (a • x + b • y) (a • u + b • v) =
      a * a * inner ℝ x u + a * b * inner ℝ x v +
      b * a * inner ℝ y u + b * b * inner ℝ y v := by
  rw [inner_add_left, inner_add_right, inner_add_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right]
  ring

private lemma naive_unanchored_step_contraction {D : ℕ} {η β : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1 / 2) (hβ : 0 ≤ β)
    {z : Fin 2 → EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z 0‖ = 1) (hz1 : ‖z 1‖ = 1) (hs0 : 0 ≤ inner ℝ (z 0) (z 1)) :
    let z' := loheStepW30 η β 0 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) z
    0 ≤ inner ℝ (z' 0) (z' 1) ∧
    1 - inner ℝ (z' 0) (z' 1) ≤ (1 - η / (1 + Real.exp β)) * (1 - inner ℝ (z 0) (z 1)) := by
  dsimp only
  set s : ℝ := inner ℝ (z 0) (z 1)
  have hs_le1 : s ≤ 1 := by
    have hcs := real_inner_le_norm (z 0) (z 1)
    rw [hz0, hz1, mul_one] at hcs
    exact hcs
  have haff00 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 0 = 1 := by
    simp [affinityW30, matActW30_one, hz0]
  have haff11 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 1 = 1 := by
    simp [affinityW30, matActW30_one, hz1]
  have haff01 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 1 = s := by
    simp [affinityW30, matActW30_one, s]
  have haff10 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 0 = s := by
    simp [affinityW30, matActW30_one, real_inner_comm, s]
  set w : ℝ := Real.exp (β * s) / (Real.exp β + Real.exp (β * s))
  have hw01 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 1 = w := by
    unfold attnWeightW30
    rw [Fin.sum_univ_two, haff00, haff01, mul_one]
  have hw10 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 0 = w := by
    unfold attnWeightW30
    rw [Fin.sum_univ_two, haff10, haff11, mul_one, add_comm]
  have hw00 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 0 = 1 - w := by
    have hsum := attnWeightW30_sum_one (by omega : 1 ≤ 2) β z
      (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0
    rw [Fin.sum_univ_two, hw01] at hsum
    linarith
  have hw11 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 1 = 1 - w := by
    have hsum := attnWeightW30_sum_one (by omega : 1 ≤ 2) β z
      (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1
    rw [Fin.sum_univ_two, hw10] at hsum
    linarith
  have hw_pos : 0 < w := by
    have : 0 < Real.exp (β * s) := Real.exp_pos _
    have : 0 < Real.exp β := Real.exp_pos _
    positivity
  have hw_le_half : w ≤ 1 / 2 := by
    have hexp_le : Real.exp (β * s) ≤ Real.exp β :=
      Real.exp_le_exp.mpr (by nlinarith)
    have hden_pos : 0 < Real.exp β + Real.exp (β * s) := by positivity
    rw [div_le_iff₀ hden_pos]
    linarith
  have hw_ge : 1 / (1 + Real.exp β) ≤ w := by
    have hβs_nn : 0 ≤ β * s := mul_nonneg hβ hs0
    have hexp_ge1 : 1 ≤ Real.exp (β * s) := Real.one_le_exp hβs_nn
    have hden1 : 0 < 1 + Real.exp β := by positivity
    have hden2 : 0 < Real.exp β + Real.exp (β * s) := by positivity
    rw [div_le_div_iff₀ hden1 hden2]
    nlinarith [Real.exp_pos β]
  have hdrive0 :
      loheDriveW30 η β 0 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) z 0 =
        η • ((1 - w) • z 0 + w • z 1) := by
    unfold loheDriveW30
    rw [Fin.sum_univ_two, hw00, hw01, matActW30_one, matActW30_one, zero_smul, add_zero]
  have hdrive1 :
      loheDriveW30 η β 0 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) z 1 =
        η • ((1 - w) • z 1 + w • z 0) := by
    unfold loheDriveW30
    rw [Fin.sum_univ_two, hw10, hw11, matActW30_one, matActW30_one, zero_smul, add_zero, add_comm]
  have ht0 :
      tangentProj (z 0) (loheDriveW30 η β 0 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) z 0) =
        (η * w) • (z 1 - s • z 0) := by
    rw [hdrive0]
    exact tangentProj_two_avg_unit hz0 η w
  have h10 : inner ℝ (z 1) (z 0) = s := by rw [real_inner_comm]
  have ht1 :
      tangentProj (z 1) (loheDriveW30 η β 0 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) z 1) =
        (η * w) • (z 0 - s • z 1) := by
    rw [hdrive1]
    have h := tangentProj_two_avg_unit (z₁ := z 1) (z₂ := z 0) hz1 η w
    rwa [h10] at h
  have hd0_sq : ‖z 1 - s • z 0‖ ^ 2 = 1 - s ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hz0, hz1, h10]
    change 1 ^ 2 - s * s - (s * s - s * (s * 1 ^ 2)) = 1 - s ^ 2
    ring
  have hd1_sq : ‖z 0 - s • z 1‖ ^ 2 = 1 - s ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hz0, hz1, h10]
    change 1 ^ 2 - s * s - (s * s - s * (s * 1 ^ 2)) = 1 - s ^ 2
    ring
  rcases eq_or_lt_of_le hs_le1 with hs_eq1 | hs_lt1
  · have hnorm0 : ‖z 1 - s • z 0‖ = 0 := by
      have h0 : ‖z 1 - s • z 0‖ ^ 2 = 0 := by rw [hd0_sq, hs_eq1]; norm_num
      exact sq_eq_zero_iff.mp h0
    have hnorm1 : ‖z 0 - s • z 1‖ = 0 := by
      have h0 : ‖z 0 - s • z 1‖ ^ 2 = 0 := by rw [hd1_sq, hs_eq1]; norm_num
      exact sq_eq_zero_iff.mp h0
    have ht0_norm : ‖tangentProj (z 0) (loheDriveW30 η β 0 z (fun _ _ => 1) z 0)‖ = 0 := by
      rw [ht0, norm_smul, hnorm0, mul_zero]
    have ht1_norm : ‖tangentProj (z 1) (loheDriveW30 η β 0 z (fun _ _ => 1) z 1)‖ = 0 := by
      rw [ht1, norm_smul, hnorm1, mul_zero]
    have hz0' : loheStepW30 η β 0 z (fun _ _ => 1) z 0 = z 0 := by
      simp [loheStepW30, sphereExpMapW30, ht0_norm]
    have hz1' : loheStepW30 η β 0 z (fun _ _ => 1) z 1 = z 1 := by
      simp [loheStepW30, sphereExpMapW30, ht1_norm]
    rw [hz0', hz1']
    refine ⟨hs0, ?_⟩
    change 1 - s ≤ (1 - η / (1 + Real.exp β)) * (1 - s)
    rw [hs_eq1]
    simp
  · set r : ℝ := Real.sqrt (1 - s ^ 2)
    have h1ms2_pos : 0 < 1 - s ^ 2 := by nlinarith only [hs0, hs_lt1]
    have hr_sq : r ^ 2 = 1 - s ^ 2 := Real.sq_sqrt h1ms2_pos.le
    have hr_pos : 0 < r := Real.sqrt_pos.mpr h1ms2_pos
    have hr_le1 : r ≤ 1 := by
      have : r ≤ Real.sqrt 1 := Real.sqrt_le_sqrt (by nlinarith only [hs0])
      simpa using this
    have hnorm_d0 : ‖z 1 - s • z 0‖ = r := by
      nlinarith only [norm_nonneg (z 1 - s • z 0), hr_pos, hd0_sq, hr_sq]
    have hnorm_d1 : ‖z 0 - s • z 1‖ = r := by
      nlinarith only [norm_nonneg (z 0 - s • z 1), hr_pos, hd1_sq, hr_sq]
    set θ : ℝ := η * w * r
    have hθ_pos : 0 < θ := by positivity
    have ht0_norm : ‖tangentProj (z 0) (loheDriveW30 η β 0 z (fun _ _ => 1) z 0)‖ = θ := by
      rw [ht0, norm_smul, hnorm_d0, Real.norm_eq_abs, abs_of_pos (mul_pos hη0 hw_pos)]
    have ht1_norm : ‖tangentProj (z 1) (loheDriveW30 η β 0 z (fun _ _ => 1) z 1)‖ = θ := by
      rw [ht1, norm_smul, hnorm_d1, Real.norm_eq_abs, abs_of_pos (mul_pos hη0 hw_pos)]
    set u₀ : EuclideanSpace ℝ (Fin D) := r⁻¹ • (z 1 - s • z 0)
    set u₁ : EuclideanSpace ℝ (Fin D) := r⁻¹ • (z 0 - s • z 1)
    have hz0' : loheStepW30 η β 0 z (fun _ _ => 1) z 0 =
        Real.cos θ • z 0 + Real.sin θ • u₀ := by
      unfold loheStepW30 sphereExpMapW30
      dsimp only
      rw [ht0_norm, if_neg hθ_pos.ne', ht0]
      dsimp only [u₀]
      rw [smul_smul, smul_smul, smul_smul]
      congr 2
      dsimp only [θ]
      field_simp [hη0.ne', hw_pos.ne', hr_pos.ne']
    have hz1' : loheStepW30 η β 0 z (fun _ _ => 1) z 1 =
        Real.cos θ • z 1 + Real.sin θ • u₁ := by
      unfold loheStepW30 sphereExpMapW30
      dsimp only
      rw [ht1_norm, if_neg hθ_pos.ne', ht1]
      dsimp only [u₁]
      rw [smul_smul, smul_smul, smul_smul]
      congr 2
      dsimp only [θ]
      field_simp [hη0.ne', hw_pos.ne', hr_pos.ne']
    have hzu1 : inner ℝ (z 0) u₁ = r := by
      simp only [u₁, real_inner_smul_right, inner_sub_right, real_inner_smul_right,
        real_inner_self_eq_norm_sq, hz0]
      change r⁻¹ * (1 ^ 2 - s * s) = r
      field_simp [hr_pos.ne']
      nlinarith only [hr_sq]
    have hu0z1 : inner ℝ u₀ (z 1) = r := by
      simp only [u₀, real_inner_smul_left, inner_sub_left, real_inner_smul_left,
        real_inner_self_eq_norm_sq, hz1]
      change r⁻¹ * (1 ^ 2 - s * s) = r
      field_simp [hr_pos.ne']
      nlinarith only [hr_sq]
    have hu0u1 : inner ℝ u₀ u₁ = -s := by
      simp only [u₀, u₁, real_inner_smul_left, real_inner_smul_right, inner_sub_left,
        inner_sub_right, real_inner_smul_left, real_inner_smul_right, real_inner_self_eq_norm_sq,
        hz0, hz1, h10]
      change r⁻¹ * (r⁻¹ * (s - s * 1 ^ 2) - s * (r⁻¹ * (1 ^ 2 - s * s))) = -s
      field_simp [hr_pos.ne']
      linear_combination s * hr_sq
    have hs'_eq : inner ℝ (loheStepW30 η β 0 z (fun _ _ => 1) z 0)
        (loheStepW30 η β 0 z (fun _ _ => 1) z 1) =
        s * Real.cos (2 * θ) + r * Real.sin (2 * θ) := by
      rw [hz0', hz1', inner_combo_combo_w30, hzu1, hu0z1, hu0u1, Real.cos_two_mul', Real.sin_two_mul]
      change Real.cos θ * Real.cos θ * s + Real.cos θ * Real.sin θ * r +
        Real.sin θ * Real.cos θ * r + Real.sin θ * Real.sin θ * -s = _
      ring
    have hx_le : 2 * θ ≤ 1 / 2 := by
      have hηw : η * w ≤ 1 / 4 := by nlinarith only [hη0, hη1, hw_pos, hw_le_half]
      have hηwr : η * w * r ≤ 1 / 4 := by nlinarith only [hηw, hr_pos, hr_le1]
      dsimp only [θ]; linarith
    have hsin_lb : (3 / 4 : ℝ) * (2 * θ) ≤ Real.sin (2 * θ) :=
      three_quarters_mul_le_sin (by linarith) hx_le
    have hcos_ub : 1 - Real.cos (2 * θ) ≤ (2 * θ) ^ 2 / 2 :=
      one_sub_cos_le_half_sq (2 * θ)
    have hcos_nn : 0 ≤ 1 - Real.cos (2 * θ) := by linarith [Real.cos_le_one (2 * θ)]
    have hdiff_ge : η * w * r ^ 2 ≤ (s * Real.cos (2 * θ) + r * Real.sin (2 * θ)) - s := by
      have h1 : r * ((3 / 4 : ℝ) * (2 * θ)) - 1 * ((2 * θ) ^ 2 / 2) ≤
          (s * Real.cos (2 * θ) + r * Real.sin (2 * θ)) - s := by
        nlinarith only [hsin_lb, hcos_ub, hcos_nn, hr_pos, hs_le1]
      have h2 : η * w * r ^ 2 ≤ r * ((3 / 4 : ℝ) * (2 * θ)) - 1 * ((2 * θ) ^ 2 / 2) := by
        have hrew : r * ((3 / 4 : ℝ) * (2 * θ)) - 1 * ((2 * θ) ^ 2 / 2) =
            η * w * r ^ 2 * (3 / 2 - 2 * η * w) := by
          dsimp only [θ]; ring
        rw [hrew]
        have hfac : 1 ≤ 3 / 2 - 2 * η * w := by nlinarith only [hη0, hη1, hw_pos, hw_le_half]
        have hηwr2_pos : 0 < η * w * r ^ 2 := by positivity
        nlinarith only [hηwr2_pos, hfac]
      linarith
    have hr2_ge : 1 - s ≤ r ^ 2 := by rw [hr_sq]; nlinarith only [hs0, hs_le1]
    have hstep_gain : (η / (1 + Real.exp β)) * (1 - s) ≤ η * w * r ^ 2 := by
      have h1 : (η / (1 + Real.exp β)) ≤ η * w := by
        rw [div_eq_mul_inv]
        simpa [one_div] using mul_le_mul_of_nonneg_left hw_ge hη0.le
      have h2 : (η / (1 + Real.exp β)) * (1 - s) ≤ (η * w) * (1 - s) :=
        mul_le_mul_of_nonneg_right h1 (by linarith)
      have h3 : (η * w) * (1 - s) ≤ (η * w) * r ^ 2 :=
        mul_le_mul_of_nonneg_left hr2_ge (mul_pos hη0 hw_pos).le
      linarith
    rw [hs'_eq]
    refine ⟨?_, ?_⟩
    · have : 0 ≤ η * w * r ^ 2 := by positivity
      linarith
    · linarith

lemma naive_unanchored_geometric_collapse {D : ℕ} {η β : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1 / 2) (hβ : 0 ≤ β)
    {z₀ : Fin 2 → EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z₀ 0‖ = 1) (hz1 : ‖z₀ 1‖ = 1) (hs0 : 0 ≤ inner ℝ (z₀ 0) (z₀ 1)) :
    let c := Real.sqrt (1 - η / (1 + Real.exp β))
    0 < c ∧ c < 1 ∧
    (∀ τ : ℕ,
      ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖ ≤
        c ^ τ * ‖z₀ 0 - z₀ 1‖) ∧
    Tendsto
      (fun τ : ℕ =>
        ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖)
      atTop (nhds 0) ∧
    (∀ i : Fin 2,
      Tendsto
        (fun τ : ℕ => pasKW30 β (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i)
        atTop (nhds (1 / Real.sqrt 2))) := by
  dsimp only
  set ρ : ℝ := 1 - η / (1 + Real.exp β)
  set c : ℝ := Real.sqrt ρ
  have hexp_ge1 : 1 ≤ Real.exp β := Real.one_le_exp hβ
  have hfrac_pos : 0 < η / (1 + Real.exp β) := by positivity
  have hfrac_lt1 : η / (1 + Real.exp β) < 1 := by
    rw [div_lt_one (by linarith)]
    linarith
  have hρ_pos : 0 < ρ := by linarith
  have hρ_lt1 : ρ < 1 := by linarith
  have hc_pos : 0 < c := Real.sqrt_pos.mpr hρ_pos
  have hc_lt1 : c < 1 := by
    calc c = Real.sqrt ρ := rfl
      _ < Real.sqrt 1 := Real.sqrt_lt_sqrt hρ_pos.le hρ_lt1
      _ = 1 := Real.sqrt_one
  have hc_sq : c ^ 2 = ρ := Real.sq_sqrt hρ_pos.le
  have hz₀_all : ∀ i : Fin 2, ‖z₀ i‖ = 1 := fun i => by fin_cases i <;> assumption
  have hTraj_norm := loheTrajW30_norm_one η β 0 hz₀_all (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ))
  have hInd : ∀ τ : ℕ,
      0 ≤ inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1) ∧
      1 - inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1) ≤
        ρ ^ τ * (1 - inner ℝ (z₀ 0) (z₀ 1)) := by
    intro τ
    induction τ with
    | zero =>
      simp [loheTrajW30, hs0]
    | succ τ ih =>
      have hstep := naive_unanchored_step_contraction hη0 hη1 hβ
        (hTraj_norm τ 0) (hTraj_norm τ 1) ih.1
      have hEq : loheTrajW30 η β 0 z₀ (fun _ _ => 1) (τ + 1) =
          loheStepW30 η β 0 (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ) (fun _ _ => 1)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ) := by
        funext i
        simp [loheTrajW30, loheStepW30, loheDriveW30]
      rw [hEq]
      refine ⟨hstep.1, ?_⟩
      calc
        1 - inner ℝ _ _ ≤ ρ * (1 - inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) := hstep.2
        _ ≤ ρ * (ρ ^ τ * (1 - inner ℝ (z₀ 0) (z₀ 1))) :=
            mul_le_mul_of_nonneg_left ih.2 hρ_pos.le
        _ = ρ ^ (τ + 1) * (1 - inner ℝ (z₀ 0) (z₀ 1)) := by rw [pow_succ']; ring
  have hsep : ∀ τ : ℕ,
      ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖ ≤
        c ^ τ * ‖z₀ 0 - z₀ 1‖ := by
    intro τ
    have hsq_lhs :
        ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖ ^ 2 =
          2 * (1 - inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) := by
      rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
        real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hTraj_norm τ 0, hTraj_norm τ 1,
        real_inner_comm (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)]
      ring
    have hsq_rhs0 : ‖z₀ 0 - z₀ 1‖ ^ 2 = 2 * (1 - inner ℝ (z₀ 0) (z₀ 1)) := by
      rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
        real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hz0, hz1,
        real_inner_comm (z₀ 1) (z₀ 0)]
      ring
    have hsq_le :
        ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖ ^ 2 ≤
          (c ^ τ * ‖z₀ 0 - z₀ 1‖) ^ 2 := by
      rw [hsq_lhs, mul_pow, ← pow_mul, mul_comm τ 2, pow_mul, hc_sq, hsq_rhs0]
      linarith [(hInd τ).2]
    nlinarith [norm_nonneg (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 -
      loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1),
      mul_nonneg (pow_nonneg hc_pos.le τ) (norm_nonneg (z₀ 0 - z₀ 1))]
  have hlim : Tendsto
      (fun τ : ℕ =>
        ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖)
      atTop (nhds 0) := by
    refine squeeze_zero (fun τ => norm_nonneg _) hsep ?_
    have hpow : Tendsto (fun τ : ℕ => c ^ τ) atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one hc_pos.le hc_lt1
    simpa using hpow.mul_const ‖z₀ 0 - z₀ 1‖
  have hpas_lim : ∀ i : Fin 2,
      Tendsto
        (fun τ : ℕ => pasKW30 β (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i)
        atTop (nhds (1 / Real.sqrt 2)) := by
    intro i
    have hs_tendsto : Tendsto
        (fun τ : ℕ => inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
          (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) atTop (nhds 1) := by
      have h1ms : Tendsto
          (fun τ : ℕ => 1 - inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) atTop (nhds 0) := by
        refine squeeze_zero (fun τ => ?_) (fun τ => (hInd τ).2) ?_
        · have hcs := real_inner_le_norm (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)
          rw [hTraj_norm τ 0, hTraj_norm τ 1, mul_one] at hcs
          linarith
        · have hpow := tendsto_pow_atTop_nhds_zero_of_lt_one hρ_pos.le hρ_lt1
          simpa using hpow.mul_const (1 - inner ℝ (z₀ 0) (z₀ 1))
      simpa using (tendsto_const_nhds (x := (1 : ℝ))).sub h1ms
    have hexp_t : Tendsto
        (fun τ : ℕ => Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
          (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1))) atTop (nhds (Real.exp β)) := by
      simpa only [Function.comp_def, mul_one] using
        (Real.continuous_exp.tendsto (β * 1)).comp (hs_tendsto.const_mul β)
    have hden_ne : Real.exp β + Real.exp β ≠ 0 := by positivity
    have hw_t : Tendsto
        (fun τ : ℕ => Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) /
          (Real.exp β + Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)))) atTop (nhds (1 / 2)) := by
      have hdiv := hexp_t.div (tendsto_const_nhds.add hexp_t) hden_ne
      have hhalf : Real.exp β / (Real.exp β + Real.exp β) = 1 / 2 := by
        have hpos : 0 < Real.exp β := Real.exp_pos β
        field_simp [hpos.ne']; ring
      rwa [hhalf] at hdiv
    have hrad_t : Tendsto
        (fun τ : ℕ => Real.sqrt (1 / 2 + 2 * (1 / 2 -
          Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) /
          (Real.exp β + Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
            (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)))) ^ 2))
        atTop (nhds (1 / Real.sqrt 2)) := by
      have harg : Tendsto
          (fun τ : ℕ => 1 / 2 + 2 * (1 / 2 -
            Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
              (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)) /
            (Real.exp β + Real.exp (β * inner ℝ (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0)
              (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1)))) ^ 2)
          atTop (nhds (1 / 2)) := by
        have h := (tendsto_const_nhds (x := (1 / 2 : ℝ))).add
          ((((tendsto_const_nhds (x := (1 / 2 : ℝ))).sub hw_t).pow 2).const_mul (2 : ℝ))
        simpa using h
      have hsq := (Real.continuous_sqrt.tendsto (1 / 2)).comp harg
      have hsq_eq : Real.sqrt (1 / 2 : ℝ) = 1 / Real.sqrt 2 := by
        rw [Real.sqrt_div zero_le_one, Real.sqrt_one]
      simpa only [Function.comp_def, hsq_eq] using hsq
    refine hrad_t.congr (fun τ => ?_)
    exact (pasKW30_two_unit_eq β (hTraj_norm τ 0) (hTraj_norm τ 1) i).symm
  exact ⟨hc_pos, hc_lt1, hsep, hlim, hpas_lim⟩

/-! ### Regime 2a: Anchored (`γ > 0`) dynamic non-collapse & uniform C4 poise floor for ALL `τ : ℕ` -/

/-- Exact 1D symmetric angle recurrence for two orthonormal-anchored oscillators under `loheStepW30`. -/
private def anchoredAngleStepW30 (η β γ φ : ℝ) : ℝ :=
  let w := Real.exp (β * Real.sin (2 * φ)) / (Real.exp β + Real.exp (β * Real.sin (2 * φ)))
  φ + η * (w * Real.cos (2 * φ) - γ * Real.sin φ)

private def anchoredAngleSeqW30 (η β γ : ℝ) : ℕ → ℝ
  | 0 => 0
  | τ + 1 => anchoredAngleStepW30 η β γ (anchoredAngleSeqW30 η β γ τ)

/-- Uniform interior C4 Liquid-Crystal poise lower bound for two orthonormal-anchored oscillators. -/
def anchoredPoiseFloorW30 (β γ : ℝ) : ℝ :=
  let φ_cap := (Real.pi / 4) / (1 + γ / 2)
  let w_max := Real.exp (β * Real.sin (2 * φ_cap)) / (Real.exp β + Real.exp (β * Real.sin (2 * φ_cap)))
  Real.sqrt (1 / 2 + 2 * (1 / 2 - w_max) ^ 2)

private lemma anchoredAngleStep_in_trap {η β γ φ : ℝ}
    (hγ : 0 < γ) (hβ : 0 ≤ β) (hη0 : 0 < η) (hη1 : η ≤ 1 / (1 + γ))
    (hφ0 : 0 ≤ φ) (hφ_cap : φ ≤ (Real.pi / 4) / (1 + γ / 2)) :
    0 ≤ anchoredAngleStepW30 η β γ φ ∧
    anchoredAngleStepW30 η β γ φ ≤ (Real.pi / 4) / (1 + γ / 2) := by
  unfold anchoredAngleStepW30
  dsimp only
  set φ_cap : ℝ := (Real.pi / 4) / (1 + γ / 2)
  set w : ℝ := Real.exp (β * Real.sin (2 * φ)) / (Real.exp β + Real.exp (β * Real.sin (2 * φ)))
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  have hpi_lt4 : Real.pi < 4 := Real.pi_lt_four
  have hden_gt1 : 1 < 1 + γ / 2 := by linarith
  have hφ_lt_pi4 : φ < Real.pi / 4 := by
    have hcap_lt : φ_cap < Real.pi / 4 := by
      dsimp only [φ_cap]
      rw [div_lt_iff₀ (by linarith)]
      nlinarith
    linarith
  have hφ_le1 : φ ≤ 1 := by linarith
  have h2φ_nn : 0 ≤ 2 * φ := by linarith
  have h2φ_le : 2 * φ ≤ Real.pi / 2 := by linarith
  have hcos_nn : 0 ≤ Real.cos (2 * φ) :=
    Real.cos_nonneg_of_mem_Icc ⟨by linarith, h2φ_le⟩
  have hw_pos : 0 < w := by
    have : 0 < Real.exp (β * Real.sin (2 * φ)) := Real.exp_pos _
    have : 0 < Real.exp β := Real.exp_pos _
    positivity
  have hw_le_half : w ≤ 1 / 2 := by
    have hsin_le1 : Real.sin (2 * φ) ≤ 1 := Real.sin_le_one _
    have hexp_le : Real.exp (β * Real.sin (2 * φ)) ≤ Real.exp β :=
      Real.exp_le_exp.mpr (by nlinarith)
    have hden_pos : 0 < Real.exp β + Real.exp (β * Real.sin (2 * φ)) := by positivity
    rw [div_le_iff₀ hden_pos]
    linarith
  have hsin_le : Real.sin φ ≤ φ := Real.sin_le hφ0
  have hsin_ge : (1 / 2 : ℝ) * φ ≤ Real.sin φ := half_mul_le_sin_unit hφ0 hφ_le1
  have hcos_le : Real.cos (2 * φ) ≤ 2 * (Real.pi / 4 - φ) := by
    have hrew : Real.cos (2 * φ) = Real.sin (Real.pi / 2 - 2 * φ) := by
      rw [Real.sin_pi_div_two_sub]
    rw [hrew]
    have hle := Real.sin_le (by linarith : 0 ≤ Real.pi / 2 - 2 * φ)
    linarith
  have hηγ_le1 : η * γ ≤ 1 := by
    have h1 : η * (1 + γ) ≤ 1 := by
      rwa [le_div_iff₀ (by linarith : (0 : ℝ) < 1 + γ)] at hη1
    nlinarith
  have hηhalf_le1 : η * (1 + γ / 2) ≤ 1 := by
    have h1 : η * (1 + γ) ≤ 1 := by
      rwa [le_div_iff₀ (by linarith : (0 : ℝ) < 1 + γ)] at hη1
    nlinarith
  refine ⟨?_, ?_⟩
  · have hwc : 0 ≤ w * Real.cos (2 * φ) := mul_nonneg hw_pos.le hcos_nn
    have h1 : γ * Real.sin φ ≤ γ * φ := mul_le_mul_of_nonneg_left hsin_le hγ.le
    have h2 : η * (γ * Real.sin φ) ≤ η * (γ * φ) := mul_le_mul_of_nonneg_left h1 hη0.le
    have h3 : η * (γ * φ) ≤ φ := by nlinarith only [hηγ_le1, hφ0]
    have h4 : 0 ≤ η * (w * Real.cos (2 * φ)) := mul_nonneg hη0.le hwc
    linarith
  · have hwc_le : w * Real.cos (2 * φ) ≤ Real.pi / 4 - φ := by
      nlinarith only [hw_le_half, hcos_nn, hcos_le]
    have hγsin_ge : γ * ((1 / 2 : ℝ) * φ) ≤ γ * Real.sin φ :=
      mul_le_mul_of_nonneg_left hsin_ge hγ.le
    have hbracket : w * Real.cos (2 * φ) - γ * Real.sin φ ≤ Real.pi / 4 - (1 + γ / 2) * φ := by
      linarith
    have hstep_le :
        φ + η * (w * Real.cos (2 * φ) - γ * Real.sin φ) ≤
          (1 - η * (1 + γ / 2)) * φ + η * (Real.pi / 4) := by
      have hm := mul_le_mul_of_nonneg_left hbracket hη0.le
      linarith
    have hmon :
        (1 - η * (1 + γ / 2)) * φ + η * (Real.pi / 4) ≤
          (1 - η * (1 + γ / 2)) * φ_cap + η * (Real.pi / 4) := by
      nlinarith only [hηhalf_le1, hφ_cap]
    have hcancel : (1 - η * (1 + γ / 2)) * φ_cap + η * (Real.pi / 4) = φ_cap := by
      dsimp only [φ_cap]
      field_simp [(by linarith : (1 + γ / 2 : ℝ) ≠ 0)]
      ring
    linarith

private lemma anchored_tan_alg0_w30 (η w γ c s a b : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    η * ((1 - w) * (c * a + s * b) + w * (s * a + c * b) + γ * a) -
      η * ((1 - w) * 1 + w * (2 * s * c) + γ * c) * (c * a + s * b) =
    η * (w * (c ^ 2 - s ^ 2) - γ * s) * (-s * a + c * b) := by
  linear_combination -(η * (a * γ + a * s * w + b * c * w)) * hcs

private lemma anchored_tan_alg1_w30 (η w γ c s a b : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    η * (w * (c * a + s * b) + (1 - w) * (s * a + c * b) + γ * b) -
      η * (w * (2 * s * c) + (1 - w) * 1 + γ * c) * (s * a + c * b) =
    η * (w * (c ^ 2 - s ^ 2) - γ * s) * (c * a + -s * b) := by
  linear_combination -(η * (a * c * w + b * γ + b * s * w)) * hcs

private lemma inner_drive_expand_w30 {D : ℕ} (η a b γ : ℝ)
    (x y u v : EuclideanSpace ℝ (Fin D)) :
    inner ℝ (η • (a • x + b • y + γ • u)) v =
      η * (a * inner ℝ x v + b * inner ℝ y v + γ * inner ℝ u v) := by
  rw [real_inner_smul_left, inner_add_left, inner_add_left,
    real_inner_smul_left, real_inner_smul_left, real_inner_smul_left]

private lemma anchored_orthonormal_step_formula {D : ℕ} (η β γ φ : ℝ)
    {z₀ z : Fin 2 → EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z₀ 0‖ = 1) (hz1 : ‖z₀ 1‖ = 1) (horth : inner ℝ (z₀ 0) (z₀ 1) = 0)
    (hz_0 : z 0 = Real.cos φ • z₀ 0 + Real.sin φ • z₀ 1)
    (hz_1 : z 1 = Real.sin φ • z₀ 0 + Real.cos φ • z₀ 1) :
    loheStepW30 η β γ z₀ (fun _ _ => 1) z 0 =
      Real.cos (anchoredAngleStepW30 η β γ φ) • z₀ 0 +
      Real.sin (anchoredAngleStepW30 η β γ φ) • z₀ 1 ∧
    loheStepW30 η β γ z₀ (fun _ _ => 1) z 1 =
      Real.sin (anchoredAngleStepW30 η β γ φ) • z₀ 0 +
      Real.cos (anchoredAngleStepW30 η β γ φ) • z₀ 1 := by
  have hinner_01_sym : inner ℝ (z₀ 1) (z₀ 0) = 0 := by rw [real_inner_comm]; exact horth
  have hzz0 : inner ℝ (z₀ 0) (z₀ 0) = 1 := by rw [real_inner_self_eq_norm_sq, hz0]; norm_num
  have hzz1 : inner ℝ (z₀ 1) (z₀ 1) = 1 := by rw [real_inner_self_eq_norm_sq, hz1]; norm_num
  have hnorm_z0 : ‖z 0‖ = 1 := by rw [hz_0]; exact norm_geodesic_combo_w30 hz0 hz1 horth φ
  have hnorm_z1 : ‖z 1‖ = 1 := by
    rw [hz_1, add_comm]
    exact norm_geodesic_combo_w30 hz1 hz0 hinner_01_sym φ
  have hs : inner ℝ (z 0) (z 1) = Real.sin (2 * φ) := by
    rw [hz_0, hz_1, inner_add_left, inner_add_right, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      hzz0, hzz1, horth, hinner_01_sym, Real.sin_two_mul]
    ring
  set w : ℝ := Real.exp (β * Real.sin (2 * φ)) / (Real.exp β + Real.exp (β * Real.sin (2 * φ)))
  have haff00 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 0 = 1 := by
    simp [affinityW30, matActW30_one, hnorm_z0]
  have haff11 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 1 = 1 := by
    simp [affinityW30, matActW30_one, hnorm_z1]
  have haff01 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 1 = Real.sin (2 * φ) := by
    simp [affinityW30, matActW30_one, hs]
  have haff10 : affinityW30 z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 0 = Real.sin (2 * φ) := by
    simp [affinityW30, matActW30_one, real_inner_comm, hs]
  have hw01 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 1 = w := by
    unfold attnWeightW30
    rw [Fin.sum_univ_two, haff00, haff01, mul_one]
  have hw10 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 0 = w := by
    unfold attnWeightW30
    rw [Fin.sum_univ_two, haff10, haff11, mul_one, add_comm]
  have hw00 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0 0 = 1 - w := by
    have hsum := attnWeightW30_sum_one (by omega : 1 ≤ 2) β z
      (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 0
    rw [Fin.sum_univ_two, hw01] at hsum; linarith
  have hw11 : attnWeightW30 β z (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1 1 = 1 - w := by
    have hsum := attnWeightW30_sum_one (by omega : 1 ≤ 2) β z
      (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) 1
    rw [Fin.sum_univ_two, hw10] at hsum; linarith
  set e0p : EuclideanSpace ℝ (Fin D) := (-Real.sin φ) • z₀ 0 + Real.cos φ • z₀ 1
  set e1p : EuclideanSpace ℝ (Fin D) := Real.cos φ • z₀ 0 + (-Real.sin φ) • z₀ 1
  have he0p_norm : ‖e0p‖ = 1 := by
    have hsq : ‖e0p‖ ^ 2 = 1 ^ 2 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [e0p, inner_add_left, inner_add_right, real_inner_smul_left,
        real_inner_smul_right, hzz0, hzz1, horth, hinner_01_sym]
      have := Real.cos_sq_add_sin_sq φ
      nlinarith
    nlinarith [norm_nonneg e0p]
  have he1p_norm : ‖e1p‖ = 1 := by
    have hsq : ‖e1p‖ ^ 2 = 1 ^ 2 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [e1p, inner_add_left, inner_add_right, real_inner_smul_left,
        real_inner_smul_right, hzz0, hzz1, horth, hinner_01_sym]
      have := Real.cos_sq_add_sin_sq φ
      nlinarith
    nlinarith [norm_nonneg e1p]
  set c_tan : ℝ := η * (w * Real.cos (2 * φ) - γ * Real.sin φ)
  have ht0 : tangentProj (z 0) (loheDriveW30 η β γ z₀ (fun _ _ => 1) z 0) = c_tan • e0p := by
    have hdrv0 : loheDriveW30 η β γ z₀ (fun _ _ => 1) z 0 =
        η • ((1 - w) • z 0 + w • z 1 + γ • z₀ 0) := by
      unfold loheDriveW30
      rw [Fin.sum_univ_two, hw00, hw01, matActW30_one, matActW30_one]
    rw [hdrv0]
    unfold tangentProj
    have hz0_inner_z0 : inner ℝ (z 0) (z 0) = 1 := by
      rw [real_inner_self_eq_norm_sq, hnorm_z0]; norm_num
    have hz1_inner_z0 : inner ℝ (z 1) (z 0) = Real.sin (2 * φ) := by
      rw [real_inner_comm]; exact hs
    have hanc0_inner : inner ℝ (z₀ 0) (z 0) = Real.cos φ := by
      rw [hz_0, inner_add_right, real_inner_smul_right, real_inner_smul_right, hzz0, horth]
      ring
    rw [inner_drive_expand_w30, hz0_inner_z0, hz1_inner_z0, hanc0_inner, hz_0, hz_1]
    ext i
    simp only [e0p, c_tan, PiLp.sub_apply, PiLp.add_apply, PiLp.smul_apply,
      smul_eq_mul, Real.sin_two_mul, Real.cos_two_mul']
    exact anchored_tan_alg0_w30 η w γ (Real.cos φ) (Real.sin φ) (z₀ 0 i) (z₀ 1 i)
      (Real.cos_sq_add_sin_sq φ)
  have ht1 : tangentProj (z 1) (loheDriveW30 η β γ z₀ (fun _ _ => 1) z 1) = c_tan • e1p := by
    have hdrv1 : loheDriveW30 η β γ z₀ (fun _ _ => 1) z 1 =
        η • (w • z 0 + (1 - w) • z 1 + γ • z₀ 1) := by
      unfold loheDriveW30
      rw [Fin.sum_univ_two, hw10, hw11, matActW30_one, matActW30_one]
    rw [hdrv1]
    unfold tangentProj
    have hz1_inner_z1 : inner ℝ (z 1) (z 1) = 1 := by
      rw [real_inner_self_eq_norm_sq, hnorm_z1]; norm_num
    have hz0_inner_z1 : inner ℝ (z 0) (z 1) = Real.sin (2 * φ) := hs
    have hanc1_inner : inner ℝ (z₀ 1) (z 1) = Real.cos φ := by
      rw [hz_1, inner_add_right, real_inner_smul_right, real_inner_smul_right, hzz1,
        hinner_01_sym]
      ring
    rw [inner_drive_expand_w30, hz0_inner_z1, hz1_inner_z1, hanc1_inner, hz_0, hz_1]
    ext i
    simp only [e1p, c_tan, PiLp.sub_apply, PiLp.add_apply, PiLp.smul_apply,
      smul_eq_mul, Real.sin_two_mul, Real.cos_two_mul']
    exact anchored_tan_alg1_w30 η w γ (Real.cos φ) (Real.sin φ) (z₀ 0 i) (z₀ 1 i)
      (Real.cos_sq_add_sin_sq φ)
  have hstep_gen : ∀ (a b : EuclideanSpace ℝ (Fin D)), ‖b‖ = 1 → ∀ (c : ℝ),
      (if ‖c • b‖ = 0 then a else Real.cos ‖c • b‖ • a + Real.sin ‖c • b‖ • (‖c • b‖⁻¹ • (c • b))) =
        Real.cos c • a + Real.sin c • b := by
    intro a b hb c
    rw [norm_smul, hb, mul_one, Real.norm_eq_abs]
    by_cases hc : c = 0
    · simp [hc]
    · have habs_ne : |c| ≠ 0 := abs_ne_zero.mpr hc
      simp only [habs_ne, ↓reduceIte, Real.cos_abs, smul_smul]
      rcases lt_or_gt_of_ne hc with hneg | hpos
      · have habs : |c| = -c := abs_of_neg hneg
        rw [habs, Real.sin_neg]
        have hrat : (-c)⁻¹ * c = -1 := by field_simp [hc]
        rw [hrat]
        ext i
        simp only [PiLp.add_apply, PiLp.smul_apply, smul_eq_mul]
        ring
      · have habs : |c| = c := abs_of_pos hpos
        rw [habs]
        have hrat : c⁻¹ * c = 1 := by field_simp [hc]
        rw [hrat, mul_one]
  constructor
  · unfold loheStepW30 sphereExpMapW30 anchoredAngleStepW30
    dsimp only
    rw [ht0, hstep_gen (z 0) e0p he0p_norm c_tan, hz_0]
    ext i
    simp only [e0p, PiLp.add_apply, PiLp.smul_apply, smul_eq_mul, Real.cos_add, Real.sin_add]
    ring
  · unfold loheStepW30 sphereExpMapW30 anchoredAngleStepW30
    dsimp only
    rw [ht1, hstep_gen (z 1) e1p he1p_norm c_tan, hz_1]
    ext i
    simp only [e1p, PiLp.add_apply, PiLp.smul_apply, smul_eq_mul, Real.cos_add, Real.sin_add]
    ring

private lemma anchored_orthonormal_traj_formula {D : ℕ} (η β γ : ℝ)
    {z₀ : Fin 2 → EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z₀ 0‖ = 1) (hz1 : ‖z₀ 1‖ = 1) (horth : inner ℝ (z₀ 0) (z₀ 1) = 0) :
    ∀ τ : ℕ,
      let φ := anchoredAngleSeqW30 η β γ τ
      loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 0 =
        Real.cos φ • z₀ 0 + Real.sin φ • z₀ 1 ∧
      loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 1 =
        Real.sin φ • z₀ 0 + Real.cos φ • z₀ 1 := by
  intro τ
  induction τ with
  | zero =>
    simp [anchoredAngleSeqW30, loheTrajW30]
  | succ τ ih =>
    exact anchored_orthonormal_step_formula η β γ (anchoredAngleSeqW30 η β γ τ)
      hz0 hz1 horth ih.1 ih.2

lemma anchored_dynamic_non_collapse_and_poise {D : ℕ} {η β γ : ℝ}
    (hγ : 0 < γ) (hβ : 0 ≤ β) (hη0 : 0 < η) (hη1 : η ≤ 1 / (1 + γ))
    {z₀ : Fin 2 → EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z₀ 0‖ = 1) (hz1 : ‖z₀ 1‖ = 1) (horth : inner ℝ (z₀ 0) (z₀ 1) = 0) :
    let φ_cap := (Real.pi / 4) / (1 + γ / 2)
    0 < φ_cap ∧ φ_cap < Real.pi / 4 ∧
    0 < 2 * Real.sin (Real.pi / 4 - φ_cap) ∧
    (∀ τ : ℕ,
      2 * Real.sin (Real.pi / 4 - φ_cap) ≤
        ‖loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 1‖) ∧
    loheTrajW30 η β γ z₀ (fun _ _ => 1) 1 0 ≠ z₀ 0 ∧
    (0 < β →
      1 / Real.sqrt 2 < anchoredPoiseFloorW30 β γ ∧
      ∀ τ : ℕ, ∀ i : Fin 2,
        anchoredPoiseFloorW30 β γ ≤
          pasKW30 β (loheTrajW30 η β γ z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i ∧
        pasKW30 β (loheTrajW30 η β γ z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i < 1) := by
  dsimp only
  set φ_cap : ℝ := (Real.pi / 4) / (1 + γ / 2)
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  have hφ_cap_pos : 0 < φ_cap := div_pos (by linarith) (by linarith)
  have hφ_cap_lt : φ_cap < Real.pi / 4 := by
    dsimp only [φ_cap]
    rw [div_lt_iff₀ (by linarith)]
    nlinarith
  have hsin_lb_pos : 0 < 2 * Real.sin (Real.pi / 4 - φ_cap) := by
    have hs : 0 < Real.sin (Real.pi / 4 - φ_cap) :=
      Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    linarith
  have htrap : ∀ τ : ℕ, 0 ≤ anchoredAngleSeqW30 η β γ τ ∧ anchoredAngleSeqW30 η β γ τ ≤ φ_cap := by
    intro τ
    induction τ with
    | zero => exact ⟨le_rfl, hφ_cap_pos.le⟩
    | succ τ ih => exact anchoredAngleStep_in_trap hγ hβ hη0 hη1 ih.1 ih.2
  have hform := anchored_orthonormal_traj_formula η β γ hz0 hz1 horth
  have hzz0 : inner ℝ (z₀ 0) (z₀ 0) = 1 := by rw [real_inner_self_eq_norm_sq, hz0]; norm_num
  have hzz1 : inner ℝ (z₀ 1) (z₀ 1) = 1 := by rw [real_inner_self_eq_norm_sq, hz1]; norm_num
  have hinner_10 : inner ℝ (z₀ 1) (z₀ 0) = 0 := by rw [real_inner_comm]; exact horth
  have hsep_all : ∀ τ : ℕ,
      2 * Real.sin (Real.pi / 4 - φ_cap) ≤
        ‖loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 1‖ := by
    intro τ
    set φ := anchoredAngleSeqW30 η β γ τ
    have hφ0 := (htrap τ).1
    have hφ1 := (htrap τ).2
    have hdiff_eq :
        loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 1 =
          (Real.cos φ - Real.sin φ) • (z₀ 0 - z₀ 1) := by
      rw [(hform τ).1, (hform τ).2]
      ext i
      simp only [PiLp.sub_apply, PiLp.add_apply, PiLp.smul_apply, smul_eq_mul]
      ring
    have hnorm_base : ‖z₀ 0 - z₀ 1‖ = Real.sqrt 2 := by
      have hsq : ‖z₀ 0 - z₀ 1‖ ^ 2 = (Real.sqrt 2) ^ 2 := by
        rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
          hzz0, hzz1, horth, hinner_10, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
        ring
      nlinarith [norm_nonneg (z₀ 0 - z₀ 1), Real.sqrt_nonneg 2]
    have htrig : Real.sqrt 2 * (Real.cos φ - Real.sin φ) = 2 * Real.sin (Real.pi / 4 - φ) := by
      rw [Real.sin_sub, Real.sin_pi_div_four, Real.cos_pi_div_four]
      ring
    have hsin_φ_pos : 0 < Real.sin (Real.pi / 4 - φ) :=
      Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    have hcs_nn : 0 ≤ Real.cos φ - Real.sin φ := by
      nlinarith [Real.sqrt_pos.mpr (by norm_num : (0 : ℝ) < 2), htrig, hsin_φ_pos]
    have hnorm_val :
        ‖loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 1‖ =
          2 * Real.sin (Real.pi / 4 - φ) := by
      rw [hdiff_eq, norm_smul, Real.norm_eq_abs, abs_of_nonneg hcs_nn, hnorm_base, mul_comm, htrig]
    rw [hnorm_val]
    have hmon := Real.sin_le_sin_of_le_of_le_pi_div_two
      (by linarith : -(Real.pi / 2) ≤ Real.pi / 4 - φ_cap)
      (by linarith : Real.pi / 4 - φ ≤ Real.pi / 2)
      (by linarith : Real.pi / 4 - φ_cap ≤ Real.pi / 4 - φ)
    linarith
  have hnonstat : loheTrajW30 η β γ z₀ (fun _ _ => 1) 1 0 ≠ z₀ 0 := by
    intro heq
    have h1 := (hform 1).1
    rw [heq] at h1
    have hinner := congrArg (fun v => inner ℝ v (z₀ 1)) h1
    rw [horth, inner_add_left, real_inner_smul_left, real_inner_smul_left, horth, hzz1] at hinner
    have hsin1 : Real.sin (anchoredAngleSeqW30 η β γ 1) = 0 := by linarith
    have hφ1_val : anchoredAngleSeqW30 η β γ 1 = η * (1 / (Real.exp β + 1)) := by
      simp [anchoredAngleSeqW30, anchoredAngleStepW30]
    have hφ1_pos : 0 < anchoredAngleSeqW30 η β γ 1 := by
      rw [hφ1_val]
      have : 0 < Real.exp β := Real.exp_pos β
      positivity
    have hφ1_lt_pi : anchoredAngleSeqW30 η β γ 1 < Real.pi := by
      have := (htrap 1).2
      linarith
    have hsin_pos := Real.sin_pos_of_pos_of_lt_pi hφ1_pos hφ1_lt_pi
    linarith [hsin1, hsin_pos]
  have hpoise : 0 < β →
      1 / Real.sqrt 2 < anchoredPoiseFloorW30 β γ ∧
      ∀ τ : ℕ, ∀ i : Fin 2,
        anchoredPoiseFloorW30 β γ ≤
          pasKW30 β (loheTrajW30 η β γ z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i ∧
        pasKW30 β (loheTrajW30 η β γ z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i < 1 := by
    intro hβ_pos
    set w_max := Real.exp (β * Real.sin (2 * φ_cap)) /
      (Real.exp β + Real.exp (β * Real.sin (2 * φ_cap)))
    have hsin_cap_lt1 : Real.sin (2 * φ_cap) < 1 := by
      have hlt := Real.sin_lt_sin_of_lt_of_le_pi_div_two
        (by linarith : -(Real.pi / 2) ≤ 2 * φ_cap) le_rfl (by linarith : 2 * φ_cap < Real.pi / 2)
      simpa [Real.sin_pi_div_two] using hlt
    have hw_max_lt : w_max < 1 / 2 := by
      have hexp_lt : Real.exp (β * Real.sin (2 * φ_cap)) < Real.exp β :=
        Real.exp_lt_exp.mpr (by nlinarith)
      have hden_pos : 0 < Real.exp β + Real.exp (β * Real.sin (2 * φ_cap)) := by positivity
      dsimp only [w_max]
      rw [div_lt_iff₀ hden_pos]
      linarith
    have hfloor_gt : 1 / Real.sqrt 2 < anchoredPoiseFloorW30 β γ := by
      have hsq_half : 1 / Real.sqrt 2 = Real.sqrt (1 / 2 : ℝ) := by
        rw [Real.sqrt_div zero_le_one, Real.sqrt_one]
      rw [hsq_half]
      unfold anchoredPoiseFloorW30
      dsimp only
      refine Real.sqrt_lt_sqrt (by norm_num) ?_
      have hpos_sq : 0 < (1 / 2 - w_max) ^ 2 := sq_pos_of_pos (by linarith)
      linarith
    refine ⟨hfloor_gt, fun τ i => ?_⟩
    set z := loheTrajW30 η β γ z₀ (fun _ _ => 1) τ
    have hz_all : ∀ k : Fin 2, ‖z₀ k‖ = 1 := fun k => by fin_cases k <;> assumption
    have hzn := loheTrajW30_norm_one η β γ hz_all (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) τ
    set φ := anchoredAngleSeqW30 η β γ τ
    have hφ0 := (htrap τ).1
    have hφ1 := (htrap τ).2
    have hs : inner ℝ (z 0) (z 1) = Real.sin (2 * φ) := by
      dsimp only [z]
      rw [(hform τ).1, (hform τ).2, inner_add_left, inner_add_right, inner_add_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        hzz0, hzz1, horth, hinner_10, Real.sin_two_mul]
      ring
    have hsin_le_cap : Real.sin (2 * φ) ≤ Real.sin (2 * φ_cap) :=
      Real.sin_le_sin_of_le_of_le_pi_div_two
        (by linarith : -(Real.pi / 2) ≤ 2 * φ)
        (by linarith : 2 * φ_cap ≤ Real.pi / 2)
        (by linarith)
    set w := Real.exp (β * Real.sin (2 * φ)) / (Real.exp β + Real.exp (β * Real.sin (2 * φ)))
    have hw_le_max : w ≤ w_max := by
      have hexp_le : Real.exp (β * Real.sin (2 * φ)) ≤ Real.exp (β * Real.sin (2 * φ_cap)) :=
        Real.exp_le_exp.mpr (by nlinarith)
      have hden1 : 0 < Real.exp β + Real.exp (β * Real.sin (2 * φ)) := by positivity
      have hden2 : 0 < Real.exp β + Real.exp (β * Real.sin (2 * φ_cap)) := by positivity
      dsimp only [w, w_max]
      rw [div_le_div_iff₀ hden1 hden2]
      nlinarith [Real.exp_pos β]
    have hpas_eq := pasKW30_two_unit_eq β (hzn 0) (hzn 1) i
    dsimp only at hpas_eq
    rw [hs] at hpas_eq
    have hge_floor : anchoredPoiseFloorW30 β γ ≤ pasKW30 β z (fun _ _ => 1) i := by
      rw [hpas_eq]
      unfold anchoredPoiseFloorW30
      dsimp only
      refine Real.sqrt_le_sqrt ?_
      have hgap : 0 ≤ 1 / 2 - w_max := by linarith
      have hgap_le : 1 / 2 - w_max ≤ 1 / 2 - w := by linarith
      nlinarith only [hgap, hgap_le]
    have hlt1 : pasKW30 β z (fun _ _ => 1) i < 1 :=
      (pasSimplexW30_bounds (n := 2) (by omega)
        (fun j => (attnWeightW30_pos β z (fun _ _ => 1) i j).le)
        (attnWeightW30_sum_one (by omega) β z (fun _ _ => 1) i)).2.2
        (fun j => attnWeightW30_lt_one (by omega) β z (fun _ _ => 1) i j)
    exact ⟨hge_floor, hlt1⟩
  exact ⟨hφ_cap_pos, hφ_cap_lt, hsin_lb_pos, hsep_all, hnonstat, hpoise⟩

/-! ### Regime 2b: Transport-aligned twisted fixed point (stationary even at `γ = 0`) -/

lemma gauge_twisted_fixed_separation {D : ℕ} (η β γ : ℝ)
    {z₀ : Fin 2 → EuclideanSpace ℝ (Fin D)} (hz0 : ‖z₀ 0‖ = 1) (hz1 : ‖z₀ 1‖ = 1)
    {R : Fin 2 → Fin 2 → Matrix (Fin D) (Fin D) ℝ}
    (hR00 : R 0 0 = 1) (hR11 : R 1 1 = 1)
    (hR01 : matActW30 (R 0 1) (z₀ 1) = z₀ 0)
    (hR10 : matActW30 (R 1 0) (z₀ 0) = z₀ 1) :
    ∀ τ : ℕ,
      loheTrajW30 η β γ z₀ R τ = z₀ ∧
      ‖loheTrajW30 η β γ z₀ R τ 0 - loheTrajW30 η β γ z₀ R τ 1‖ = ‖z₀ 0 - z₀ 1‖ := by
  have hstep : loheStepW30 η β γ z₀ R z₀ = z₀ := by
    funext i
    have hi_norm : ‖z₀ i‖ = 1 := by fin_cases i <;> assumption
    have hzz : inner ℝ (z₀ i) (z₀ i) = 1 := by rw [real_inner_self_eq_norm_sq, hi_norm]; norm_num
    have hRij : ∀ j : Fin 2, matActW30 (R i j) (z₀ j) = z₀ i := by
      intro j
      fin_cases i <;> fin_cases j
      · simp [hR00, matActW30_one]
      · exact hR01
      · exact hR10
      · simp [hR11, matActW30_one]
    have hdrive : loheDriveW30 η β γ z₀ R z₀ i = (η * (1 + γ)) • z₀ i := by
      unfold loheDriveW30
      simp_rw [hRij]
      rw [← Finset.sum_smul, attnWeightW30_sum_one (by omega) β z₀ R i, one_smul]
      ext k
      simp only [PiLp.smul_apply, PiLp.add_apply, smul_eq_mul]
      ring
    have ht0 : tangentProj (z₀ i) (loheDriveW30 η β γ z₀ R z₀ i) = 0 := by
      rw [hdrive]
      unfold tangentProj
      rw [real_inner_smul_left, hzz, mul_one, sub_self]
    simp [loheStepW30, sphereExpMapW30, ht0]
  intro τ
  induction τ with
  | zero => exact ⟨rfl, rfl⟩
  | succ τ ih =>
    have hnext : loheTrajW30 η β γ z₀ R (τ + 1) = z₀ := by
      simp [loheTrajW30, ih.1, hstep]
    exact ⟨hnext, by rw [hnext]⟩

/-- Concrete `D = 2` reciprocal swap gauge connection `R_swap = !![0, 1; 1, 0] ∈ O(2)`. -/
def swapGauge2W30 : Matrix (Fin 2) (Fin 2) ℝ :=
  !![0, 1; 1, 0]

/-- Concrete `2 × 2` reciprocal gauge field `R 0 0 = R 1 1 = I`, `R 0 1 = R 1 0 = swap`. -/
def swapGaugeField2W30 : Fin 2 → Fin 2 → Matrix (Fin 2) (Fin 2) ℝ :=
  ![![1, swapGauge2W30], ![swapGauge2W30, 1]]

/-- **HEADLINE THEOREM 1 (Wave 30):**
    Arbitrary-depth gauge-twisted geodesic Lohe non-collapse, `O(D)` & `det(Q) = -1` covariance,
    `N = 2` naive un-anchored geometric collapse (with `PAS_K → 1/√2`) vs. anchored non-stationary
    non-collapse (with uniform interior `PAS_K` floor `> 1/√2` for both oscillators) &
    transport-aligned stationary twist fixed points, `C4` poise bounds, `S³` `loheRHS` bridge, and
    upstream `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling. -/
theorem arbitrary_depth_gauge_twisted_lohe_non_collapse_and_poise_preservation :
    -- (a) Exact unit-sphere invariance for ALL depths τ : ℕ + upstream MotherPrimitive &
    --     explicit S³ ⊂ ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4) sphereExpMapW30 / loheRHS bridge
    ((∀ (N D : ℕ) (η β γ : ℝ) (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
        (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ),
        (∀ i, ‖z₀ i‖ = 1) →
        ∀ τ : ℕ, ∀ i : Fin N, ‖loheTrajW30 η β γ z₀ R τ i‖ = 1) ∧
     (∀ (D : ℕ) (z u : EuclideanSpace ℝ (Fin D)) (θ : ℝ),
        ‖z‖ = 1 → ‖u‖ = 1 → inner ℝ z u = 0 →
        ‖Real.cos θ • z + Real.sin θ • u‖ = 1) ∧
     (∀ (q g : ℍ), ‖q‖ = 1 →
        let Φ := Quaternion.linearIsometryEquivTuple
        inner ℝ (tangentProj q g) q = 0 ∧
        tangentProj q (tangentProj q g) = tangentProj q g ∧
        loheRHS q g = -tangentProj q g ∧
        Φ (-loheRHS q g) = tangentProj (Φ q) (Φ g) ∧
        sphereExpMapW30 (Φ q) (Φ g) =
          if ‖loheRHS q g‖ = 0 then Φ q
          else Real.cos ‖loheRHS q g‖ • Φ q +
            Real.sin ‖loheRHS q g‖ • (‖loheRHS q g‖⁻¹ • Φ (-loheRHS q g)))) ∧
    -- (b) Exact O(D) & det(Q) = -1 global orthogonal covariance for ALL depths τ : ℕ
    --     (trajectory, affinities, softmax couplings, PAS_K poise, and angular velocities)
    ((∀ (N D : ℕ) (η β γ : ℝ) (Q : Matrix (Fin D) (Fin D) ℝ)
        (z₀ : Fin N → EuclideanSpace ℝ (Fin D))
        (R : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ),
        Qᵀ * Q = 1 →
        ∀ τ : ℕ,
          let z_t := loheTrajW30 η β γ z₀ R τ
          let z_tQ := loheTrajW30 η β γ (fun k => matActW30 Q (z₀ k)) (fun a b => Q * R a b * Qᵀ) τ
          (∀ i, z_tQ i = matActW30 Q (z_t i)) ∧
          (∀ i j, affinityW30 z_tQ (fun a b => Q * R a b * Qᵀ) i j = affinityW30 z_t R i j) ∧
          (∀ i j, attnWeightW30 β z_tQ (fun a b => Q * R a b * Qᵀ) i j = attnWeightW30 β z_t R i j) ∧
          (∀ i, pasKW30 β z_tQ (fun a b => Q * R a b * Qᵀ) i = pasKW30 β z_t R i) ∧
          (∀ i, angVelW30 η β γ (fun k => matActW30 Q (z₀ k)) (fun a b => Q * R a b * Qᵀ) z_tQ i =
            angVelW30 η β γ z₀ R z_t i)) ∧
     (reflect2W30ᵀ * reflect2W30 = 1 ∧ Matrix.det reflect2W30 = -1)) ∧
    -- (c) Arbitrary-depth regime separation for N = 2 on the SAME loheTrajW30:
    --     (c1) Un-anchored untwisted averaging (R = I, γ = 0, 0 ≤ ⟨z₀ 0, z₀ 1⟩) collapses
    --          geometrically to 0 and melts PAS_K → 1/√2 for both oscillators;
    --     (c2) Anchored orthonormal dynamics (γ > 0, R = I) is non-stationary yet preserves
    --          uniform separation ≥ 2 sin(π/4 - φ_cap) > 0 and uniform interior poise
    --          1/√2 < anchoredPoiseFloorW30 β γ ≤ PAS_K < 1 for BOTH oscillators and ALL τ;
    --     (c3) Transport-aligned twisted fixed point (R₀₁ z₁ = z₀, R₁₀ z₀ = z₁) is stationary
    --          (loheTrajW30 … τ = z₀) and preserves exact initial separation even at γ = 0.
    ((∀ (D : ℕ) (η β : ℝ) (z₀ : Fin 2 → EuclideanSpace ℝ (Fin D)),
        0 < η → η ≤ 1 / 2 → 0 ≤ β →
        ‖z₀ 0‖ = 1 → ‖z₀ 1‖ = 1 → 0 ≤ inner ℝ (z₀ 0) (z₀ 1) →
        let c := Real.sqrt (1 - η / (1 + Real.exp β))
        0 < c ∧ c < 1 ∧
        (∀ τ : ℕ,
          ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖ ≤
            c ^ τ * ‖z₀ 0 - z₀ 1‖) ∧
        Tendsto
          (fun τ : ℕ =>
            ‖loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ 1‖)
          atTop (nhds 0) ∧
        (∀ i : Fin 2,
          Tendsto
            (fun τ : ℕ => pasKW30 β (loheTrajW30 η β 0 z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i)
            atTop (nhds (1 / Real.sqrt 2)))) ∧
     (∀ (D : ℕ) (η β γ : ℝ) (z₀ : Fin 2 → EuclideanSpace ℝ (Fin D)),
        0 < γ → 0 ≤ β → 0 < η → η ≤ 1 / (1 + γ) →
        ‖z₀ 0‖ = 1 → ‖z₀ 1‖ = 1 → inner ℝ (z₀ 0) (z₀ 1) = 0 →
        let φ_cap := (Real.pi / 4) / (1 + γ / 2)
        0 < 2 * Real.sin (Real.pi / 4 - φ_cap) ∧
        (∀ τ : ℕ,
          2 * Real.sin (Real.pi / 4 - φ_cap) ≤
            ‖loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 0 - loheTrajW30 η β γ z₀ (fun _ _ => 1) τ 1‖) ∧
        loheTrajW30 η β γ z₀ (fun _ _ => 1) 1 0 ≠ z₀ 0 ∧
        (0 < β →
          1 / Real.sqrt 2 < anchoredPoiseFloorW30 β γ ∧
          ∀ τ : ℕ, ∀ i : Fin 2,
            anchoredPoiseFloorW30 β γ ≤
              pasKW30 β (loheTrajW30 η β γ z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i ∧
            pasKW30 β (loheTrajW30 η β γ z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i < 1)) ∧
     (∀ (D : ℕ) (η β γ : ℝ) (z₀ : Fin 2 → EuclideanSpace ℝ (Fin D))
        (R : Fin 2 → Fin 2 → Matrix (Fin D) (Fin D) ℝ),
        ‖z₀ 0‖ = 1 → ‖z₀ 1‖ = 1 →
        R 0 0 = 1 → R 1 1 = 1 →
        matActW30 (R 0 1) (z₀ 1) = z₀ 0 → matActW30 (R 1 0) (z₀ 0) = z₀ 1 →
        ∀ τ : ℕ,
          loheTrajW30 η β γ z₀ R τ = z₀ ∧
          ‖loheTrajW30 η β γ z₀ R τ 0 - loheTrajW30 η β γ z₀ R τ 1‖ = ‖z₀ 0 - z₀ 1‖)) ∧
    -- (d) General C4 Liquid-Crystal Poise + concrete D = 2 witnesses (incl. det = -1 reflection
    --     covariance applied to the witness) + upstream loheRHS coupling
    ((∀ (n : ℕ), 1 ≤ n → ∀ (K : Fin n → ℝ),
        (∀ j, 0 ≤ K j) → ∑ j : Fin n, K j = 1 →
        (1 / Real.sqrt (n : ℝ) ≤ pasSimplexW30 K ∧ pasSimplexW30 K ≤ 1) ∧
        ((∃ i j : Fin n, K i ≠ K j) → 1 / Real.sqrt (n : ℝ) < pasSimplexW30 K) ∧
        ((∀ j : Fin n, K j < 1) → pasSimplexW30 K < 1)) ∧
     (let z₀ : Fin 2 → EuclideanSpace ℝ (Fin 2) := ![mkEuc2W30 1 0, mkEuc2W30 0 1]
      let m_anc := 2 * Real.sin (Real.pi / 4 - (Real.pi / 4) / (1 + (1 : ℝ) / 2))
      Tendsto
        (fun τ : ℕ =>
          ‖loheTrajW30 (1 / 4) 1 0 z₀ (fun _ _ => 1) τ 0 -
            loheTrajW30 (1 / 4) 1 0 z₀ (fun _ _ => 1) τ 1‖)
        atTop (nhds 0) ∧
      (∀ i : Fin 2,
        Tendsto
          (fun τ : ℕ => pasKW30 1 (loheTrajW30 (1 / 4) 1 0 z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i)
          atTop (nhds (1 / Real.sqrt 2))) ∧
      1 / Real.sqrt 2 < anchoredPoiseFloorW30 1 1 ∧
      (∀ τ : ℕ,
        m_anc ≤
          ‖loheTrajW30 (1 / 4) 1 1 z₀ (fun _ _ => 1) τ 0 -
            loheTrajW30 (1 / 4) 1 1 z₀ (fun _ _ => 1) τ 1‖ ∧
        ∀ i : Fin 2,
          anchoredPoiseFloorW30 1 1 ≤
            pasKW30 1 (loheTrajW30 (1 / 4) 1 1 z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i ∧
          pasKW30 1 (loheTrajW30 (1 / 4) 1 1 z₀ (fun _ _ => 1) τ) (fun _ _ => 1) i < 1) ∧
      (∀ τ : ℕ,
        loheTrajW30 (1 / 4) 1 0 z₀ swapGaugeField2W30 τ = z₀ ∧
        ‖loheTrajW30 (1 / 4) 1 0 z₀ swapGaugeField2W30 τ 0 -
          loheTrajW30 (1 / 4) 1 0 z₀ swapGaugeField2W30 τ 1‖ = Real.sqrt 2) ∧
      (∀ τ : ℕ, ∀ i : Fin 2,
        loheTrajW30 (1 / 4) 1 1 (fun k => matActW30 reflect2W30 (z₀ k))
          (fun _ _ => reflect2W30 * (1 : Matrix (Fin 2) (Fin 2) ℝ) * reflect2W30ᵀ) τ i =
        matActW30 reflect2W30 (loheTrajW30 (1 / 4) 1 1 z₀ (fun _ _ => 1) τ i)) ∧
      (∀ t : ℝ, HasDerivAt (twoOscAmpQuatW30 1 1 m_anc 0)
        (loheRHS (twoOscAmpQuatW30 1 1 m_anc 0 t)
          (-diagDriveQuatW30 ![m_anc, 0, 0, 0] (twoOscAmpQuatW30 1 1 m_anc 0 t))) t) ∧
      (∀ t : ℝ, HasDerivAt
        (fun s => twoOscMotherEnergyW30 m_anc 0 (twoOscAmpQuatW30 1 1 m_anc 0 s))
        (-(‖loheRHS (twoOscAmpQuatW30 1 1 m_anc 0 t)
          (-diagDriveQuatW30 ![m_anc, 0, 0, 0] (twoOscAmpQuatW30 1 1 m_anc 0 t))‖ ^ 2)) t) ∧
      (∀ t : ℝ, -(‖loheRHS (twoOscAmpQuatW30 1 1 m_anc 0 t)
        (-diagDriveQuatW30 ![m_anc, 0, 0, 0] (twoOscAmpQuatW30 1 1 m_anc 0 t))‖ ^ 2) < 0) ∧
      Tendsto (fun t : ℝ => (twoOscAmpQuatW30 1 1 m_anc 0 t).re) atTop (nhds 1))) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, reflect2W30_orth, reflect2W30_det⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro N D η β γ z₀ R hz₀
    exact loheTrajW30_norm_one η β γ hz₀ R
  · intro D z u θ hz hu hzu
    exact norm_geodesic_combo_w30 hz hu hzu θ
  · intro q g hq
    have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
    obtain ⟨hbridge_tan, hbridge_exp⟩ := sphereExpMapW30_s3_loheRHS_bridge q g hq
    exact ⟨tangentProj_tangent q g hqq, tangentProj_idem q g hqq,
      loheRHS_eq_neg_tangentProj hqq, hbridge_tan, hbridge_exp⟩
  · intro N D η β γ Q z₀ R hQ τ
    dsimp only
    have hcov := loheTrajW30_orth_covariant hQ η β γ z₀ R τ
    refine ⟨fun i => congrFun hcov i, ?_, ?_, ?_, ?_⟩
    · intro i j
      rw [hcov]
      exact affinityW30_orth hQ (loheTrajW30 η β γ z₀ R τ) R i j
    · intro i j
      rw [hcov]
      exact attnWeightW30_orth hQ β (loheTrajW30 η β γ z₀ R τ) R i j
    · intro i
      rw [hcov]
      exact pasKW30_orth hQ β (loheTrajW30 η β γ z₀ R τ) R i
    · intro i
      rw [hcov]
      exact angVelW30_orth hQ η β γ z₀ (loheTrajW30 η β γ z₀ R τ) R i
  · intro D η β z₀ hη0 hη1 hβ hz0 hz1 hs0
    exact naive_unanchored_geometric_collapse hη0 hη1 hβ hz0 hz1 hs0
  · intro D η β γ z₀ hγ hβ hη0 hη1 hz0 hz1 horth
    obtain ⟨_, _, hpos, hsep, hns, hpoise⟩ :=
      anchored_dynamic_non_collapse_and_poise hγ hβ hη0 hη1 hz0 hz1 horth
    exact ⟨hpos, hsep, hns, hpoise⟩
  · intro D η β γ z₀ R hz0 hz1 hR00 hR11 hR01 hR10 τ
    exact gauge_twisted_fixed_separation η β γ hz0 hz1 hR00 hR11 hR01 hR10 τ
  · intro n hn K hK_nn hK_sum
    exact pasSimplexW30_bounds hn hK_nn hK_sum
  · dsimp only
    set z₀ : Fin 2 → EuclideanSpace ℝ (Fin 2) := ![mkEuc2W30 1 0, mkEuc2W30 0 1]
    have hz0 : ‖z₀ 0‖ = 1 := norm_mkEuc2W30_eq_one (by norm_num)
    have hz1 : ‖z₀ 1‖ = 1 := norm_mkEuc2W30_eq_one (by norm_num)
    have horth : inner ℝ (z₀ 0) (z₀ 1) = 0 := by
      simp [z₀, inner_mkEuc2W30]
    obtain ⟨_, _, _, hcol, hpas_col⟩ := naive_unanchored_geometric_collapse (η := 1 / 4) (β := 1)
      (by norm_num) (by norm_num) (by norm_num) hz0 hz1 (by linarith)
    obtain ⟨_, _, hm_pos, hsep, _, hpoise⟩ :=
      anchored_dynamic_non_collapse_and_poise (η := 1 / 4) (β := 1) (γ := 1)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) hz0 hz1 horth
    obtain ⟨hfloor_gt, hpoise_all⟩ := hpoise zero_lt_one
    have hswap01 : matActW30 (swapGaugeField2W30 0 1) (z₀ 1) = z₀ 0 := by
      ext i; fin_cases i <;>
        simp [swapGaugeField2W30, swapGauge2W30, z₀, matActW30_apply, mkEuc2W30, Fin.sum_univ_two]
    have hswap10 : matActW30 (swapGaugeField2W30 1 0) (z₀ 0) = z₀ 1 := by
      ext i; fin_cases i <;>
        simp [swapGaugeField2W30, swapGauge2W30, z₀, matActW30_apply, mkEuc2W30, Fin.sum_univ_two]
    have hnorm_base : ‖z₀ 0 - z₀ 1‖ = Real.sqrt 2 := by
      have h10 : inner ℝ (z₀ 1) (z₀ 0) = 0 := by rw [real_inner_comm]; exact horth
      have hsq : ‖z₀ 0 - z₀ 1‖ ^ 2 = (Real.sqrt 2) ^ 2 := by
        rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
          real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hz0, hz1,
          horth, h10, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
        ring
      nlinarith [norm_nonneg (z₀ 0 - z₀ 1), Real.sqrt_nonneg 2]
    have htwist : ∀ τ : ℕ,
        loheTrajW30 (1 / 4) 1 0 z₀ swapGaugeField2W30 τ = z₀ ∧
        ‖loheTrajW30 (1 / 4) 1 0 z₀ swapGaugeField2W30 τ 0 -
          loheTrajW30 (1 / 4) 1 0 z₀ swapGaugeField2W30 τ 1‖ = Real.sqrt 2 := by
      intro τ
      have h := gauge_twisted_fixed_separation (1 / 4) 1 0 hz0 hz1 rfl rfl hswap01 hswap10 τ
      exact ⟨h.1, by rw [h.2, hnorm_base]⟩
    have href_cov : ∀ τ : ℕ, ∀ i : Fin 2,
        loheTrajW30 (1 / 4) 1 1 (fun k => matActW30 reflect2W30 (z₀ k))
          (fun _ _ => reflect2W30 * (1 : Matrix (Fin 2) (Fin 2) ℝ) * reflect2W30ᵀ) τ i =
        matActW30 reflect2W30 (loheTrajW30 (1 / 4) 1 1 z₀ (fun _ _ => 1) τ i) :=
      fun τ i => congrFun (loheTrajW30_orth_covariant reflect2W30_orth (1 / 4) 1 1 z₀
        (fun _ _ => 1) τ) i
    have hpack := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (2 * Real.sin (Real.pi / 4 - (Real.pi / 4) / (1 + (1 : ℝ) / 2))) 0
    exact ⟨hcol, hpas_col, hfloor_gt, fun τ => ⟨hsep τ, hpoise_all τ⟩, htwist, href_cov,
      hpack.ode, hpack.energy_deriv, hpack.gt_diss hm_pos, hpack.gt_re_lim hm_pos⟩

end ArbitraryDepthGaugeTwistedLohe

/-! ============================================================================
    SECTION 2 — COVARIANT NON-ABELIAN SCOPE-STACK BINDING & `n`-LEVEL NESTING
    ============================================================================ -/

section CovariantScopeStack

/-- Rank-1 associative outer-product binding operator `bind(k ↦ v) = v ⊗ k`. -/
def outerMatW30 {D : ℕ} (v k : EuclideanSpace ℝ (Fin D)) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of (fun i j => v i * k j)

/-- Orthogonal scope push operator `push(R_push, M) = R_push M R_pushᵀ`. -/
def pushOpW30 {D : ℕ} (R_push M : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  R_push * M * R_pushᵀ

/-- Orthogonal scope pop operator `pop(R_push, P_rest, M) = R_pushᵀ (P_rest M P_rest) R_push`. -/
def popOpW30 {D : ℕ} (R_push P_rest M : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  R_pushᵀ * (P_rest * M * P_rest) * R_push

/-- Nested scope operator: active inner binding `v_inner ⊗ k` superposed over orthogonally
    pushed outer scope `R_push M_outer R_pushᵀ`. -/
def nestedScopeW30 {D : ℕ} (R_push : Matrix (Fin D) (Fin D) ℝ)
    (k v_inner : EuclideanSpace ℝ (Fin D)) (M_outer : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  outerMatW30 v_inner k + pushOpW30 R_push M_outer

/-- Normalized weighted flat additive superposition `(α • v_outer + β • v_inner) / ‖...‖`. -/
def flatWeightedSuperposW30 {D : ℕ} (α β : ℝ)
    (v_outer v_inner : EuclideanSpace ℝ (Fin D)) : EuclideanSpace ℝ (Fin D) :=
  ‖α • v_outer + β • v_inner‖⁻¹ • (α • v_outer + β • v_inner)

/-- Normalized equal-weight flat additive superposition `(v_outer + v_inner) / ‖v_outer + v_inner‖`. -/
def flatNormSuperposW30 {D : ℕ} (v_outer v_inner : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  flatWeightedSuperposW30 1 1 v_outer v_inner

lemma matActW30_outerMat {D : ℕ} (v k q : EuclideanSpace ℝ (Fin D)) :
    matActW30 (outerMatW30 v k) q = (inner ℝ k q) • v := by
  ext i
  simp only [matActW30_apply, outerMatW30, Matrix.of_apply, PiLp.smul_apply, smul_eq_mul,
    PiLp.inner_apply, RCLike.inner_apply, conj_trivial, Finset.sum_mul]
  refine Finset.sum_congr rfl (fun j _ => by ring)

lemma mul_outerMat_mul_transpose {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ)
    (v k : EuclideanSpace ℝ (Fin D)) :
    A * outerMatW30 v k * Bᵀ = outerMatW30 (matActW30 A v) (matActW30 B k) := by
  ext i j
  simp only [Matrix.mul_apply, outerMatW30, Matrix.of_apply, Matrix.transpose_apply,
    matActW30_apply, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun r _ => Finset.sum_congr rfl (fun c _ => by ring))

lemma pushOpW30_reversible {D : ℕ} {R_push : Matrix (Fin D) (Fin D) ℝ} (hR : R_pushᵀ * R_push = 1)
    (M : Matrix (Fin D) (Fin D) ℝ) :
    pushOpW30 R_pushᵀ (pushOpW30 R_push M) = M := by
  unfold pushOpW30
  rw [Matrix.transpose_transpose]
  calc
    R_pushᵀ * (R_push * M * R_pushᵀ) * R_push
        = (R_pushᵀ * R_push) * M * (R_pushᵀ * R_push) := by simp only [Matrix.mul_assoc]
    _ = M := by rw [hR, Matrix.one_mul, Matrix.mul_one]

lemma vector_push_pop_reversible {D : ℕ} {R_push : Matrix (Fin D) (Fin D) ℝ}
    (hR : R_pushᵀ * R_push = 1) (s : EuclideanSpace ℝ (Fin D)) :
    matActW30 R_pushᵀ (matActW30 R_push s) = s := by
  rw [← matActW30_mul, hR, matActW30_one]

/-! ### Exact `O(D)` global covariance of bind, push, nest, pop, and query readout -/

lemma scope_stack_orth_covariance {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (R_push P_rest M_outer : Matrix (Fin D) (Fin D) ℝ)
    (k v_inner v_ref q : EuclideanSpace ℝ (Fin D)) :
    let Qv := matActW30 Q
    let cM := fun A => Q * A * Qᵀ
    outerMatW30 (Qv v_inner) (Qv k) = cM (outerMatW30 v_inner k) ∧
    pushOpW30 (cM R_push) (cM M_outer) = cM (pushOpW30 R_push M_outer) ∧
    nestedScopeW30 (cM R_push) (Qv k) (Qv v_inner) (cM M_outer) =
      cM (nestedScopeW30 R_push k v_inner M_outer) ∧
    popOpW30 (cM R_push) (cM P_rest) (cM (nestedScopeW30 R_push k v_inner M_outer)) =
      cM (popOpW30 R_push P_rest (nestedScopeW30 R_push k v_inner M_outer)) ∧
    matActW30 (cM M_outer) (Qv q) = Qv (matActW30 M_outer q) ∧
    inner ℝ (Qv v_ref) (matActW30 (cM M_outer) (Qv q)) = inner ℝ v_ref (matActW30 M_outer q) := by
  dsimp only
  have hmul : ∀ A B : Matrix (Fin D) (Fin D) ℝ, (Q * A * Qᵀ) * (Q * B * Qᵀ) = Q * (A * B) * Qᵀ := by
    intro A B
    calc
      (Q * A * Qᵀ) * (Q * B * Qᵀ) = Q * A * (Qᵀ * Q) * B * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (A * B) * Qᵀ := by rw [hQ]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  have htr : ∀ A : Matrix (Fin D) (Fin D) ℝ, (Q * A * Qᵀ)ᵀ = Q * Aᵀ * Qᵀ := by
    intro A
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
    simp only [Matrix.mul_assoc]
  have hbind : outerMatW30 (matActW30 Q v_inner) (matActW30 Q k) = Q * outerMatW30 v_inner k * Qᵀ :=
    (mul_outerMat_mul_transpose Q Q v_inner k).symm
  have hpush : pushOpW30 (Q * R_push * Qᵀ) (Q * M_outer * Qᵀ) =
      Q * pushOpW30 R_push M_outer * Qᵀ := by
    unfold pushOpW30
    rw [htr, hmul, hmul]
  have hnest :
      nestedScopeW30 (Q * R_push * Qᵀ) (matActW30 Q k) (matActW30 Q v_inner) (Q * M_outer * Qᵀ) =
        Q * nestedScopeW30 R_push k v_inner M_outer * Qᵀ := by
    unfold nestedScopeW30
    rw [hbind, hpush, Matrix.mul_add, Matrix.add_mul]
  have hpop :
      popOpW30 (Q * R_push * Qᵀ) (Q * P_rest * Qᵀ)
          (Q * nestedScopeW30 R_push k v_inner M_outer * Qᵀ) =
        Q * popOpW30 R_push P_rest (nestedScopeW30 R_push k v_inner M_outer) * Qᵀ := by
    unfold popOpW30
    rw [htr, hmul, hmul, hmul, hmul]
  have hq : matActW30 (Q * M_outer * Qᵀ) (matActW30 Q q) = matActW30 Q (matActW30 M_outer q) :=
    matActW30_conj_orth hQ M_outer q
  have halign :
      inner ℝ (matActW30 Q v_ref) (matActW30 (Q * M_outer * Qᵀ) (matActW30 Q q)) =
        inner ℝ v_ref (matActW30 M_outer q) := by
    rw [hq, inner_matActW30_orth hQ]
  exact ⟨hbind, hpush, hnest, hpop, hq, halign⟩

/-! ### Constructive `L`-level (`L ≥ 2, d ≥ 1`) cyclic orthogonal fiber-shift & `n`-fold stack -/

/-- Constructive cyclic block-shift permutation matrix on `L` orthogonal fibers of dimension `d`
    inside `ℝ^{L · d}`: shifts fiber `ℓ` to fiber `(ℓ + 1) mod L`. -/
def cyclicFiberShiftW30 (L d : ℕ) : Matrix (Fin (L * d)) (Fin (L * d)) ℝ :=
  Matrix.of (fun i j =>
    if i.val / d = (j.val / d + 1) % L ∧ i.val % d = j.val % d then (1 : ℝ) else 0)

/-- Orthogonal complement projector `P_rest` on `ℝ^{L · d}` annihilating active fiber `0`
    (`i.val / d = 0`) and acting as the identity on all pushed fibers `1 .. L - 1`. -/
def fiberRestProjW30 (L d : ℕ) : Matrix (Fin (L * d)) (Fin (L * d)) ℝ :=
  Matrix.diagonal (fun i : Fin (L * d) => if i.val / d = 0 then (0 : ℝ) else 1)

/-- Fiber-support bound: matrix `M` is supported strictly on fibers `{0, ..., m - 1}`. -/
def matFiberBoundW30 (L d m : ℕ) (M : Matrix (Fin (L * d)) (Fin (L * d)) ℝ) : Prop :=
  ∀ i j : Fin (L * d), (m ≤ i.val / d ∨ m ≤ j.val / d) → M i j = 0

/-- Active-fiber (`ℓ = 0`) vector support predicate on `ℝ^{L · d}`. -/
def inActiveFiberW30 (L d : ℕ) (x : EuclideanSpace ℝ (Fin (L * d))) : Prop :=
  ∀ i : Fin (L * d), i.val / d ≠ 0 → x i = 0

/-- Recursive `n`-deep orthogonal scope stack on `ℝ^{L · d}` pushing bindings `(ks 0 ↦ vs 0)`
    through `(ks (n - 1) ↦ vs (n - 1))` (with `ks (n - 1) ↦ vs (n - 1)` active at top of stack). -/
def buildScopeStackW30 (L d : ℕ) :
    (n : ℕ) → (Fin n → EuclideanSpace ℝ (Fin (L * d))) →
      (Fin n → EuclideanSpace ℝ (Fin (L * d))) → Matrix (Fin (L * d)) (Fin (L * d)) ℝ
  | 0, _, _ => 0
  | m + 1, ks, vs =>
      nestedScopeW30 (cyclicFiberShiftW30 L d) (ks (Fin.last m)) (vs (Fin.last m))
        (buildScopeStackW30 L d m (fun i => ks i.castSucc) (fun i => vs i.castSucc))

lemma cyclicFiberShiftW30_orth {L d : ℕ} (hL : 2 ≤ L) (hd : 1 ≤ d) :
    (cyclicFiberShiftW30 L d)ᵀ * cyclicFiberShiftW30 L d = 1 := by
  have hd_pos : 0 < d := hd
  have hL_pos : 0 < L := by omega
  ext j₁ j₂
  simp only [Matrix.mul_apply, Matrix.transpose_apply, cyclicFiberShiftW30, Matrix.of_apply,
    Matrix.one_apply]
  have htarget_lt : d * ((j₁.val / d + 1) % L) + j₁.val % d < L * d := by
    have hq : (j₁.val / d + 1) % L < L := Nat.mod_lt _ hL_pos
    have hr : j₁.val % d < d := Nat.mod_lt _ hd_pos
    nlinarith
  set i₀ : Fin (L * d) := ⟨d * ((j₁.val / d + 1) % L) + j₁.val % d, htarget_lt⟩
  have hi₀_div : i₀.val / d = (j₁.val / d + 1) % L := by
    dsimp only [i₀]
    rw [Nat.mul_add_div hd_pos, Nat.div_eq_of_lt (Nat.mod_lt _ hd_pos), add_zero]
  have hi₀_mod : i₀.val % d = j₁.val % d := by
    dsimp only [i₀]
    rw [Nat.mul_add_mod, Nat.mod_mod]
  have huniq : ∀ i : Fin (L * d),
      (i.val / d = (j₁.val / d + 1) % L ∧ i.val % d = j₁.val % d) ↔ i = i₀ := by
    intro i
    constructor
    · rintro ⟨hdiv, hmod⟩
      ext
      dsimp only [i₀]
      have hdm := (Nat.div_add_mod i.val d).symm
      rw [hdiv, hmod] at hdm
      exact hdm
    · rintro rfl
      exact ⟨hi₀_div, hi₀_mod⟩
  have hsum :
      ∑ i : Fin (L * d),
          (if i.val / d = (j₁.val / d + 1) % L ∧ i.val % d = j₁.val % d then (1 : ℝ) else 0) *
          (if i.val / d = (j₂.val / d + 1) % L ∧ i.val % d = j₂.val % d then (1 : ℝ) else 0) =
        if i₀.val / d = (j₂.val / d + 1) % L ∧ i₀.val % d = j₂.val % d then (1 : ℝ) else 0 := by
    rw [Finset.sum_eq_single i₀]
    · simp [hi₀_div, hi₀_mod]
    · intro i _ hi
      have hnot : ¬ (i.val / d = (j₁.val / d + 1) % L ∧ i.val % d = j₁.val % d) :=
        fun h => hi ((huniq i).mp h)
      simp [hnot]
    · intro hmem; exact absurd (Finset.mem_univ i₀) hmem
  rw [hsum, hi₀_div, hi₀_mod]
  by_cases heq : j₁ = j₂
  · subst heq; simp
  · simp only [heq, ↓reduceIte]
    have hnot : ¬ ((j₁.val / d + 1) % L = (j₂.val / d + 1) % L ∧ j₁.val % d = j₂.val % d) := by
      rintro ⟨hq, hr⟩
      have hj1_lt : j₁.val < d * L := lt_of_lt_of_eq j₁.isLt (Nat.mul_comm L d)
      have hj2_lt : j₂.val < d * L := lt_of_lt_of_eq j₂.isLt (Nat.mul_comm L d)
      set q₁ : ℕ := j₁.val / d with hq1_def
      set q₂ : ℕ := j₂.val / d with hq2_def
      have hq' : (q₁ + 1) % L = (q₂ + 1) % L := hq
      have hq1_lt : q₁ < L := Nat.div_lt_of_lt_mul hj1_lt
      have hq2_lt : q₂ < L := Nat.div_lt_of_lt_mul hj2_lt
      have hq_eq : q₁ = q₂ := by
        by_cases h1 : q₁ + 1 < L <;> by_cases h2 : q₂ + 1 < L
        · rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at hq'; omega
        · have h2eq : q₂ + 1 = L := Nat.le_antisymm hq2_lt (Nat.le_of_not_lt h2)
          rw [Nat.mod_eq_of_lt h1, h2eq, Nat.mod_self] at hq'
          exact absurd hq' (Nat.succ_ne_zero q₁)
        · have h1eq : q₁ + 1 = L := Nat.le_antisymm hq1_lt (Nat.le_of_not_lt h1)
          rw [h1eq, Nat.mod_self, Nat.mod_eq_of_lt h2] at hq'
          exact absurd hq'.symm (Nat.succ_ne_zero q₂)
        · have h1eq : q₁ + 1 = L := Nat.le_antisymm hq1_lt (Nat.le_of_not_lt h1)
          have h2eq : q₂ + 1 = L := Nat.le_antisymm hq2_lt (Nat.le_of_not_lt h2)
          exact Nat.succ.inj (h1eq.trans h2eq.symm)
      apply heq
      ext
      have h1 := (Nat.div_add_mod j₁.val d).symm
      have h2 := (Nat.div_add_mod j₂.val d).symm
      rw [← hq1_def, hq_eq, hq2_def, hr] at h1
      exact h1.trans h2.symm
    simp [hnot]

/-- Explicit non-commutativity of push and active-fiber projection (`R_push * P_rest ≠ P_rest * R_push`),
    demonstrating that the ambient scope-stack operator algebra is non-Abelian. -/
lemma cyclicFiberShiftW30_not_comm_restProj {L d : ℕ} (hL : 2 ≤ L) (hd : 1 ≤ d) :
    cyclicFiberShiftW30 L d * fiberRestProjW30 L d ≠
      fiberRestProjW30 L d * cyclicFiberShiftW30 L d := by
  intro hcomm
  have hi_lt : d < L * d := by nlinarith
  have hj_lt : 0 < L * d := by nlinarith
  set i₁ : Fin (L * d) := ⟨d, hi_lt⟩
  set j₀ : Fin (L * d) := ⟨0, hj_lt⟩
  have hval := congr_fun (congr_fun hcomm i₁) j₀
  have hi₁_div : i₁.val / d = 1 := by dsimp [i₁]; exact Nat.div_self (by omega)
  have hi₁_mod : i₁.val % d = 0 := by dsimp [i₁]; exact Nat.mod_self d
  have hj₀_div : j₀.val / d = 0 := by dsimp [j₀]; exact Nat.zero_div d
  have hj₀_mod : j₀.val % d = 0 := Nat.zero_mod d
  have h1mod : 1 % L = 1 := Nat.mod_eq_of_lt (by omega)
  have hlhs : (cyclicFiberShiftW30 L d * fiberRestProjW30 L d) i₁ j₀ = 0 := by
    simp only [Matrix.mul_diagonal, fiberRestProjW30, hj₀_div, ↓reduceIte, mul_zero]
  have hrhs : (fiberRestProjW30 L d * cyclicFiberShiftW30 L d) i₁ j₀ = 1 := by
    simp only [Matrix.diagonal_mul, fiberRestProjW30, cyclicFiberShiftW30, Matrix.of_apply,
      hi₁_div, hi₁_mod, hj₀_div, hj₀_mod, zero_add, h1mod]
    norm_num
  linarith

/-- Explicit non-commutativity inside `O(4)` between `reflect4W30` (`det = -1`) and
    `cyclicFiberShiftW30 2 2`. -/
lemma reflect4W30_not_comm_shift :
    reflect4W30 * cyclicFiberShiftW30 2 2 ≠ cyclicFiberShiftW30 2 2 * reflect4W30 := by
  intro hcomm
  have hval := congr_fun (congr_fun hcomm ⟨1, by omega⟩) ⟨3, by omega⟩
  have hlhs : (reflect4W30 * cyclicFiberShiftW30 2 2) ⟨1, by omega⟩ ⟨3, by omega⟩ = -1 := by
    simp [reflect4W30, cyclicFiberShiftW30, Matrix.diagonal_mul]
  have hrhs : (cyclicFiberShiftW30 2 2 * reflect4W30) ⟨1, by omega⟩ ⟨3, by omega⟩ = 1 := by
    simp [reflect4W30, cyclicFiberShiftW30, Matrix.mul_diagonal]
  linarith

/-- Pushing ANY matrix `M` supported on fibers `< m` (`m < L`) lands strictly in fibers
    `{1, ..., m}`: zero on active fiber `0`, zero crosstalk on any active-fiber query `q`,
    fixed by `fiberRestProjW30`, and bounded by `m + 1`. -/
lemma pushOpW30_fiber_shift_general {L d m : ℕ} (hmL : m < L)
    {M : Matrix (Fin (L * d)) (Fin (L * d)) ℝ} (hM : matFiberBoundW30 L d m M) :
    (∀ i j : Fin (L * d), (i.val / d = 0 ∨ j.val / d = 0) →
      pushOpW30 (cyclicFiberShiftW30 L d) M i j = 0) ∧
    matFiberBoundW30 L d (m + 1) (pushOpW30 (cyclicFiberShiftW30 L d) M) ∧
    (∀ q : EuclideanSpace ℝ (Fin (L * d)), inActiveFiberW30 L d q →
      matActW30 (pushOpW30 (cyclicFiberShiftW30 L d) M) q = 0) ∧
    fiberRestProjW30 L d * pushOpW30 (cyclicFiberShiftW30 L d) M * fiberRestProjW30 L d =
      pushOpW30 (cyclicFiberShiftW30 L d) M := by
  have h1 : ∀ i j : Fin (L * d),
      (i.val / d = 0 ∨ j.val / d = 0 ∨ m + 1 ≤ i.val / d ∨ m + 1 ≤ j.val / d) →
        pushOpW30 (cyclicFiberShiftW30 L d) M i j = 0 := by
    intro i j hcond
    unfold pushOpW30
    simp only [Matrix.mul_apply, Matrix.transpose_apply]
    refine Finset.sum_eq_zero (fun c _ => ?_)
    rw [Finset.sum_mul]
    refine Finset.sum_eq_zero (fun r _ => ?_)
    by_cases hrc : m ≤ r.val / d ∨ m ≤ c.val / d
    · rw [hM r c hrc, mul_zero, zero_mul]
    · push Not at hrc
      have hr_mod : (r.val / d + 1) % L = r.val / d + 1 := Nat.mod_eq_of_lt (by omega)
      have hc_mod : (c.val / d + 1) % L = c.val / d + 1 := Nat.mod_eq_of_lt (by omega)
      rcases hcond with hi0 | hj0 | him | hjm
      · have hne : i.val / d ≠ (r.val / d + 1) % L := by
          rw [hi0, hr_mod]; exact (Nat.succ_ne_zero _).symm
        simp [cyclicFiberShiftW30, hne]
      · have hne : j.val / d ≠ (c.val / d + 1) % L := by
          rw [hj0, hc_mod]; exact (Nat.succ_ne_zero _).symm
        simp [cyclicFiberShiftW30, hne]
      · have hne : i.val / d ≠ (r.val / d + 1) % L := by rw [hr_mod]; omega
        simp [cyclicFiberShiftW30, hne]
      · have hne : j.val / d ≠ (c.val / d + 1) % L := by rw [hc_mod]; omega
        simp [cyclicFiberShiftW30, hne]
  have hzero0 : ∀ i j : Fin (L * d), (i.val / d = 0 ∨ j.val / d = 0) →
      pushOpW30 (cyclicFiberShiftW30 L d) M i j = 0 :=
    fun i j h => h1 i j (h.elim Or.inl (fun hj => Or.inr (Or.inl hj)))
  have hbound : matFiberBoundW30 L d (m + 1) (pushOpW30 (cyclicFiberShiftW30 L d) M) :=
    fun i j h => h1 i j (Or.inr (Or.inr h))
  have hcross : ∀ q : EuclideanSpace ℝ (Fin (L * d)), inActiveFiberW30 L d q →
      matActW30 (pushOpW30 (cyclicFiberShiftW30 L d) M) q = 0 := by
    intro q hq
    ext i
    rw [matActW30_apply]
    simp only [PiLp.zero_apply]
    refine Finset.sum_eq_zero (fun j _ => ?_)
    by_cases hj : j.val / d = 0
    · rw [hzero0 i j (Or.inr hj), zero_mul]
    · rw [hq j hj, mul_zero]
  have hproj :
      fiberRestProjW30 L d * pushOpW30 (cyclicFiberShiftW30 L d) M * fiberRestProjW30 L d =
        pushOpW30 (cyclicFiberShiftW30 L d) M := by
    ext i j
    simp only [Matrix.diagonal_mul, Matrix.mul_diagonal, fiberRestProjW30]
    by_cases hi : i.val / d = 0
    · simp [hi, hzero0 i j (Or.inl hi)]
    · by_cases hj : j.val / d = 0
      · simp [hi, hj, hzero0 i j (Or.inr hj)]
      · simp [hi, hj]
  exact ⟨hzero0, hbound, hcross, hproj⟩

/-- Single-step general nesting & pop restoration for ANY outer operator `M` bounded on fibers
    `< m` (`m < L`) and ANY active-fiber binding `(k, v)` (`‖k‖ = 1`). -/
lemma nested_scope_step_general {L d m : ℕ} (hL : 2 ≤ L) (hd : 1 ≤ d) (hmL : m < L)
    {M : Matrix (Fin (L * d)) (Fin (L * d)) ℝ} (hM : matFiberBoundW30 L d m M)
    {k v : EuclideanSpace ℝ (Fin (L * d))}
    (hk_supp : inActiveFiberW30 L d k) (hv_supp : inActiveFiberW30 L d v) (hk : ‖k‖ = 1) :
    let R := cyclicFiberShiftW30 L d
    let P := fiberRestProjW30 L d
    let M_nest := nestedScopeW30 R k v M
    matFiberBoundW30 L d (m + 1) M_nest ∧
    matActW30 (pushOpW30 R M) k = 0 ∧
    matActW30 M_nest k = v ∧
    popOpW30 R P M_nest = M := by
  dsimp only
  obtain ⟨_, hbound_p, hcross_p, hproj_p⟩ := pushOpW30_fiber_shift_general hmL hM
  have hkk : inner ℝ k k = 1 := by rw [real_inner_self_eq_norm_sq, hk]; norm_num
  have hbound_outer : matFiberBoundW30 L d (m + 1) (outerMatW30 v k) := by
    intro i j hcond
    unfold outerMatW30
    simp only [Matrix.of_apply]
    rcases hcond with hi | hj
    · rw [hv_supp i (by omega), zero_mul]
    · rw [hk_supp j (by omega), mul_zero]
  have hbound_nest : matFiberBoundW30 L d (m + 1) (nestedScopeW30 (cyclicFiberShiftW30 L d) k v M) := by
    intro i j hcond
    unfold nestedScopeW30
    simp [hbound_outer i j hcond, hbound_p i j hcond]
  have hcross_k : matActW30 (pushOpW30 (cyclicFiberShiftW30 L d) M) k = 0 := hcross_p k hk_supp
  have hret : matActW30 (nestedScopeW30 (cyclicFiberShiftW30 L d) k v M) k = v := by
    unfold nestedScopeW30
    rw [matActW30_add_left, matActW30_outerMat, hkk, one_smul, hcross_k, add_zero]
  have hP_bind : fiberRestProjW30 L d * outerMatW30 v k * fiberRestProjW30 L d = 0 := by
    ext i j
    simp only [Matrix.diagonal_mul, Matrix.mul_diagonal, fiberRestProjW30, outerMatW30,
      Matrix.of_apply, Matrix.zero_apply]
    by_cases hi : i.val / d = 0
    · simp [hi]
    · simp [hi, hv_supp i hi]
  have hpop : popOpW30 (cyclicFiberShiftW30 L d) (fiberRestProjW30 L d)
      (nestedScopeW30 (cyclicFiberShiftW30 L d) k v M) = M := by
    unfold popOpW30 nestedScopeW30
    rw [Matrix.mul_add, Matrix.add_mul, hP_bind, zero_add, hproj_p]
    exact pushOpW30_reversible (cyclicFiberShiftW30_orth hL hd) M
  exact ⟨hbound_nest, hcross_k, hret, hpop⟩

/-- Active-fiber vectors are strictly orthogonal to any singly-pushed active-fiber vector
    (genuinely derived from `inActiveFiberW30`, NOT echoed from a hypothesis). -/
lemma active_fiber_zero_crosstalk_derived {L d : ℕ} (hL : 2 ≤ L)
    {x y : EuclideanSpace ℝ (Fin (L * d))}
    (hx : inActiveFiberW30 L d x) (hy : inActiveFiberW30 L d y) :
    inner ℝ y (matActW30 (cyclicFiberShiftW30 L d) x) = 0 := by
  have h1_mod : 1 % L = 1 := Nat.mod_eq_of_lt (by omega)
  have hsupp : ∀ i : Fin (L * d), i.val / d ≠ 1 → matActW30 (cyclicFiberShiftW30 L d) x i = 0 := by
    intro i hi
    rw [matActW30_apply]
    refine Finset.sum_eq_zero (fun j _ => ?_)
    by_cases hj : j.val / d = 0
    · have hneq : i.val / d ≠ (j.val / d + 1) % L := by simp [hj, h1_mod, hi]
      simp [cyclicFiberShiftW30, hneq]
    · simp [hx j hj]
  rw [PiLp.inner_apply]
  refine Finset.sum_eq_zero (fun i _ => ?_)
  by_cases hi : i.val / d = 0
  · simp [hsupp i (by omega)]
  · simp [hy i hi]

lemma buildScopeStackW30_fiberBound {L d : ℕ} (hL : 2 ≤ L) (hd : 1 ≤ d) :
    ∀ (n : ℕ), n ≤ L →
      ∀ (ks vs : Fin n → EuclideanSpace ℝ (Fin (L * d))),
        (∀ j, inActiveFiberW30 L d (ks j)) →
        (∀ j, inActiveFiberW30 L d (vs j)) →
        (∀ j, ‖ks j‖ = 1) →
        matFiberBoundW30 L d n (buildScopeStackW30 L d n ks vs) := by
  intro n
  induction n with
  | zero =>
    intro _ _ _ _ _ _ i j _
    simp [buildScopeStackW30]
  | succ m ih =>
    intro hmL ks vs hks hvs hkn
    have hprev := ih (by omega) (fun i => ks i.castSucc) (fun i => vs i.castSucc)
      (fun i => hks i.castSucc) (fun i => hvs i.castSucc) (fun i => hkn i.castSucc)
    exact (nested_scope_step_general hL hd (by omega) hprev
      (hks (Fin.last m)) (hvs (Fin.last m)) (hkn (Fin.last m))).1

/-- Arbitrary-depth `n`-fold multi-level push/pop restoration theorem (`n ≤ L`, `r < n`):
    applying `r` pops to `buildScopeStackW30 L d n ks vs` restores the exact `(n - r)`-deep
    substack with `0` error and retrieves `vs ⟨n - 1 - r, _⟩` with alignment `1` on query
    `ks ⟨n - 1 - r, _⟩` and zero crosstalk from all deeper scopes. -/
lemma arbitrary_depth_n_fold_scope_stack {L d : ℕ} (hL : 2 ≤ L) (hd : 1 ≤ d) :
    ∀ (r n : ℕ) (hrn : r ≤ n), n ≤ L →
      ∀ (ks vs : Fin n → EuclideanSpace ℝ (Fin (L * d))),
      (∀ j, inActiveFiberW30 L d (ks j)) →
      (∀ j, inActiveFiberW30 L d (vs j)) →
      (∀ j, ‖ks j‖ = 1) →
      (popOpW30 (cyclicFiberShiftW30 L d) (fiberRestProjW30 L d))^[r]
          (buildScopeStackW30 L d n ks vs) =
        buildScopeStackW30 L d (n - r)
          (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩) := by
  intro r
  induction r with
  | zero =>
    intro n _ _ ks vs _ _ _
    simp
  | succ r ih =>
    intro n hrn hnL ks vs hks hvs hkn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    rw [Function.iterate_succ_apply]
    have hprev_b := buildScopeStackW30_fiberBound hL hd m (by omega)
      (fun i => ks i.castSucc) (fun i => vs i.castSucc)
      (fun i => hks i.castSucc) (fun i => hvs i.castSucc) (fun i => hkn i.castSucc)
    have hpop1 :
        popOpW30 (cyclicFiberShiftW30 L d) (fiberRestProjW30 L d)
            (buildScopeStackW30 L d (m + 1) ks vs) =
          buildScopeStackW30 L d m (fun i => ks i.castSucc) (fun i => vs i.castSucc) :=
      (nested_scope_step_general hL hd (by omega) hprev_b
        (hks (Fin.last m)) (hvs (Fin.last m)) (hkn (Fin.last m))).2.2.2
    rw [hpop1]
    have hrec := ih m (by omega) (by omega)
      (fun i => ks i.castSucc) (fun i => vs i.castSucc)
      (fun i => hks i.castSucc) (fun i => hvs i.castSucc) (fun i => hkn i.castSucc)
    have hcast : ∀ (k₁ k₂ : ℕ) (hk : k₁ = k₂) (h1 : k₁ ≤ m + 1) (_ : k₂ ≤ m + 1),
        buildScopeStackW30 L d k₁ (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩) =
        buildScopeStackW30 L d k₂ (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩) := by
      rintro k₁ _ rfl _ _; rfl
    exact hrec.trans (hcast (m - r) (m + 1 - (r + 1)) (Nat.succ_sub_succ m r).symm (by omega) (by omega))

lemma arbitrary_depth_n_fold_scope_query {L d n r : ℕ} (hL : 2 ≤ L) (hd : 1 ≤ d)
    (hrn : r < n) (hnL : n ≤ L)
    {ks vs : Fin n → EuclideanSpace ℝ (Fin (L * d))}
    (hks : ∀ j, inActiveFiberW30 L d (ks j))
    (hvs : ∀ j, inActiveFiberW30 L d (vs j))
    (hkn : ∀ j, ‖ks j‖ = 1) (hvn : ∀ j, ‖vs j‖ = 1) :
    let idx : Fin n := ⟨n - 1 - r, by omega⟩
    let M_pop := (popOpW30 (cyclicFiberShiftW30 L d) (fiberRestProjW30 L d))^[r]
      (buildScopeStackW30 L d n ks vs)
    matActW30 M_pop (ks idx) = vs idx ∧
    inner ℝ (vs idx) (matActW30 M_pop (ks idx)) = 1 ∧
    ‖matActW30 M_pop (ks idx) - vs idx‖ = 0 := by
  dsimp only
  rw [arbitrary_depth_n_fold_scope_stack hL hd r n (Nat.le_of_lt hrn) hnL ks vs hks hvs hkn]
  set m : ℕ := n - 1 - r
  have hsub : n - r = m + 1 := by omega
  have hstep : ∀ (k : ℕ) (hk : k = m + 1) (_ : k ≤ n),
      buildScopeStackW30 L d k
          (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩) =
        nestedScopeW30 (cyclicFiberShiftW30 L d) (ks ⟨m, by omega⟩) (vs ⟨m, by omega⟩)
          (buildScopeStackW30 L d m
            (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩)) := by
    rintro k rfl _
    rfl
  rw [hstep (n - r) hsub (by omega)]
  have hmb := buildScopeStackW30_fiberBound hL hd m (by omega)
    (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩)
    (fun i => hks ⟨i.val, by omega⟩) (fun i => hvs ⟨i.val, by omega⟩)
    (fun i => hkn ⟨i.val, by omega⟩)
  have hret := (nested_scope_step_general hL hd (by omega) hmb
    (hks ⟨m, by omega⟩) (hvs ⟨m, by omega⟩) (hkn ⟨m, by omega⟩)).2.2.1
  have hvv : inner ℝ (vs ⟨m, by omega⟩) (vs ⟨m, by omega⟩) = 1 := by
    rw [real_inner_self_eq_norm_sq, hvn ⟨m, by omega⟩]; norm_num
  exact ⟨hret, by rw [hret, hvv], by rw [hret, sub_self, norm_zero]⟩

/-! ### Strict quantitative separation over general weighted flat additive superposition -/

lemma flat_weighted_superposition_tradeoff {D : ℕ} {α β : ℝ} (hα : 0 < α) (hβ : 0 < β)
    {v_outer v_inner : EuclideanSpace ℝ (Fin D)}
    (hvo : ‖v_outer‖ = 1) (hvi : ‖v_inner‖ = 1) (horth : inner ℝ v_outer v_inner = 0) :
    let s := flatWeightedSuperposW30 α β v_outer v_inner
    ‖s‖ = 1 ∧
    inner ℝ v_inner s = β / Real.sqrt (α ^ 2 + β ^ 2) ∧
    inner ℝ v_outer s = α / Real.sqrt (α ^ 2 + β ^ 2) ∧
    (inner ℝ v_inner s) ^ 2 + (inner ℝ v_outer s) ^ 2 = 1 ∧
    inner ℝ v_inner s < 1 ∧
    0 < inner ℝ v_outer s := by
  dsimp only
  have h10 : inner ℝ v_inner v_outer = 0 := by rw [real_inner_comm]; exact horth
  have hsum_sq : ‖α • v_outer + β • v_inner‖ ^ 2 = α ^ 2 + β ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hvo, hvi, horth, h10]
    ring
  have hrad_pos : 0 < α ^ 2 + β ^ 2 := by positivity
  have hnorm_eq : ‖α • v_outer + β • v_inner‖ = Real.sqrt (α ^ 2 + β ^ 2) := by
    have hsq : ‖α • v_outer + β • v_inner‖ ^ 2 = (Real.sqrt (α ^ 2 + β ^ 2)) ^ 2 := by
      rw [hsum_sq, Real.sq_sqrt hrad_pos.le]
    nlinarith [norm_nonneg (α • v_outer + β • v_inner), Real.sqrt_nonneg (α ^ 2 + β ^ 2)]
  have hsqrt_pos : 0 < Real.sqrt (α ^ 2 + β ^ 2) := Real.sqrt_pos.mpr hrad_pos
  have hns : ‖flatWeightedSuperposW30 α β v_outer v_inner‖ = 1 := by
    unfold flatWeightedSuperposW30
    rw [norm_smul, Real.norm_eq_abs, hnorm_eq, abs_of_pos (inv_pos.mpr hsqrt_pos),
      inv_mul_cancel₀ hsqrt_pos.ne']
  have hin_i : inner ℝ v_inner (flatWeightedSuperposW30 α β v_outer v_inner) =
      β / Real.sqrt (α ^ 2 + β ^ 2) := by
    unfold flatWeightedSuperposW30
    rw [hnorm_eq, real_inner_smul_right, inner_add_right, real_inner_smul_right,
      real_inner_smul_right, h10, real_inner_self_eq_norm_sq, hvi]
    ring
  have hin_o : inner ℝ v_outer (flatWeightedSuperposW30 α β v_outer v_inner) =
      α / Real.sqrt (α ^ 2 + β ^ 2) := by
    unfold flatWeightedSuperposW30
    rw [hnorm_eq, real_inner_smul_right, inner_add_right, real_inner_smul_right,
      real_inner_smul_right, horth, real_inner_self_eq_norm_sq, hvo]
    ring
  have hcons :
      (inner ℝ v_inner (flatWeightedSuperposW30 α β v_outer v_inner)) ^ 2 +
        (inner ℝ v_outer (flatWeightedSuperposW30 α β v_outer v_inner)) ^ 2 = 1 := by
    rw [hin_i, hin_o, div_pow, div_pow, Real.sq_sqrt hrad_pos.le]
    field_simp [hrad_pos.ne']
    ring
  have hlt1 : inner ℝ v_inner (flatWeightedSuperposW30 α β v_outer v_inner) < 1 := by
    rw [hin_i, div_lt_one hsqrt_pos]
    have : β < Real.sqrt (α ^ 2 + β ^ 2) := by
      have hsq : β ^ 2 < (Real.sqrt (α ^ 2 + β ^ 2)) ^ 2 := by
        rw [Real.sq_sqrt hrad_pos.le]; nlinarith [sq_pos_of_pos hα]
      nlinarith [hβ, hsqrt_pos]
    exact this
  have hgt0 : 0 < inner ℝ v_outer (flatWeightedSuperposW30 α β v_outer v_inner) := by
    rw [hin_o]; exact div_pos hα hsqrt_pos
  exact ⟨hns, hin_i, hin_o, hcons, hlt1, hgt0⟩

/-- **HEADLINE THEOREM 2 (Wave 30):**
    Covariant orthogonal scope-stack binding with non-Abelian ambient `O(D)` & push/project
    algebra, genuine arbitrary-depth `n`-fold multi-level push/pop (`n ≤ L`), derived zero
    crosstalk, strict weighted flat-superposition conservation tradeoff & tie-freeze, concrete
    `L = 3, d = 3` (`D = 9`) 3-level distinct-key/value witness + `D = 4` reflection covariance,
    and upstream `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling. -/
theorem covariant_nonabelian_scope_stack_binding_and_interference_free_nesting :
    -- (a) Exact push/pop reversibility, general arbitrary-depth n-fold multi-level push/pop
    --     (L >= 2, d >= 1, r < n <= L), genuinely derived zero crosstalk, and non-commutativity
    --     of the ambient push/project and O(4) reflection/shift algebra
    ((∀ (D : ℕ) (R_push : Matrix (Fin D) (Fin D) ℝ), R_pushᵀ * R_push = 1 →
        (∀ s : EuclideanSpace ℝ (Fin D), matActW30 R_pushᵀ (matActW30 R_push s) = s) ∧
        (∀ M : Matrix (Fin D) (Fin D) ℝ, pushOpW30 R_pushᵀ (pushOpW30 R_push M) = M)) ∧
     (∀ (L d : ℕ), 2 ≤ L → 1 ≤ d →
        (cyclicFiberShiftW30 L d)ᵀ * cyclicFiberShiftW30 L d = 1 ∧
        cyclicFiberShiftW30 L d * fiberRestProjW30 L d ≠
          fiberRestProjW30 L d * cyclicFiberShiftW30 L d ∧
        (∀ (x y : EuclideanSpace ℝ (Fin (L * d))),
          inActiveFiberW30 L d x → inActiveFiberW30 L d y →
          inner ℝ y (matActW30 (cyclicFiberShiftW30 L d) x) = 0) ∧
        (∀ (m : ℕ) (M : Matrix (Fin (L * d)) (Fin (L * d)) ℝ)
          (k v : EuclideanSpace ℝ (Fin (L * d))),
          m < L → matFiberBoundW30 L d m M →
          inActiveFiberW30 L d k → inActiveFiberW30 L d v → ‖k‖ = 1 →
          matActW30 (pushOpW30 (cyclicFiberShiftW30 L d) M) k = 0 ∧
          matActW30 (nestedScopeW30 (cyclicFiberShiftW30 L d) k v M) k = v ∧
          popOpW30 (cyclicFiberShiftW30 L d) (fiberRestProjW30 L d)
            (nestedScopeW30 (cyclicFiberShiftW30 L d) k v M) = M) ∧
        (∀ (n r : ℕ) (hrn : r < n), n ≤ L →
          ∀ (ks vs : Fin n → EuclideanSpace ℝ (Fin (L * d))),
          (∀ j, inActiveFiberW30 L d (ks j)) →
          (∀ j, inActiveFiberW30 L d (vs j)) →
          (∀ j, ‖ks j‖ = 1) → (∀ j, ‖vs j‖ = 1) →
          let idx : Fin n := ⟨n - 1 - r, by omega⟩
          let M_pop := (popOpW30 (cyclicFiberShiftW30 L d) (fiberRestProjW30 L d))^[r]
            (buildScopeStackW30 L d n ks vs)
          M_pop = buildScopeStackW30 L d (n - r)
            (fun i => ks ⟨i.val, by omega⟩) (fun i => vs ⟨i.val, by omega⟩) ∧
          matActW30 M_pop (ks idx) = vs idx ∧
          inner ℝ (vs idx) (matActW30 M_pop (ks idx)) = 1 ∧
          ‖matActW30 M_pop (ks idx) - vs idx‖ = 0))) ∧
    -- (b) Strict quantitative separation over ANY positive-weighted flat superposition
    --     + concrete L = 3, d = 3 (D = 9) 3-level distinct-(k, v0, v1) witness + loheRHS coupling
    ((∀ (D : ℕ) (α β : ℝ) (v_outer v_inner : EuclideanSpace ℝ (Fin D)),
        0 < α → 0 < β → ‖v_outer‖ = 1 → ‖v_inner‖ = 1 → inner ℝ v_outer v_inner = 0 →
        let s := flatWeightedSuperposW30 α β v_outer v_inner
        ‖s‖ = 1 ∧
        inner ℝ v_inner s = β / Real.sqrt (α ^ 2 + β ^ 2) ∧
        inner ℝ v_outer s = α / Real.sqrt (α ^ 2 + β ^ 2) ∧
        (inner ℝ v_inner s) ^ 2 + (inner ℝ v_outer s) ^ 2 = 1 ∧
        inner ℝ v_inner s < 1 ∧
        0 < inner ℝ v_outer s) ∧
     (let k : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨0, by omega⟩
      let v₀ : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨1, by omega⟩
      let v₁ : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨2, by omega⟩
      let v₂ : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨1, by omega⟩
      let ks : Fin 3 → EuclideanSpace ℝ (Fin (3 * 3)) := ![k, k, k]
      let vs : Fin 3 → EuclideanSpace ℝ (Fin (3 * 3)) := ![v₀, v₁, v₂]
      let M3 := buildScopeStackW30 3 3 3 ks vs
      let M2 := popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3) M3
      let M1 := (popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3))^[2] M3
      let s_flat := flatNormSuperposW30 v₀ v₁
      -- Distinct pairwise-orthogonal key & outer/middle values
      inner ℝ k v₀ = 0 ∧ inner ℝ k v₁ = 0 ∧ inner ℝ v₀ v₁ = 0 ∧
      -- Exact 3-level nested retrieval (r = 0 -> v₂, r = 1 -> v₁, r = 2 -> v₀) with zero crosstalk
      inner ℝ v₂ (matActW30 M3 k) = 1 ∧
      inner ℝ v₁ (matActW30 M2 k) = 1 ∧ inner ℝ v₀ (matActW30 M2 k) = 0 ∧
      inner ℝ v₀ (matActW30 M1 k) = 1 ∧ inner ℝ v₁ (matActW30 M1 k) = 0 ∧
      -- Flat superposition suffers strict loss (1/√2 < 1), exact tie, and loheRHS = 0 tie-freeze
      inner ℝ v₁ s_flat = 1 / Real.sqrt 2 ∧
      inner ℝ v₁ s_flat = inner ℝ v₀ s_flat ∧
      inner ℝ v₁ s_flat < 1 ∧
      (∀ τ : ℝ,
        loheRHS (twoOscAmpQuatW30 1 1 (inner ℝ v₁ s_flat) (inner ℝ v₀ s_flat) τ)
          (-diagDriveQuatW30 ![inner ℝ v₁ s_flat, inner ℝ v₀ s_flat, 0, 0]
            (twoOscAmpQuatW30 1 1 (inner ℝ v₁ s_flat) (inner ℝ v₀ s_flat) τ)) = 0) ∧
      -- Upstream Spine loheRHS (ODE + MotherEnergy dissipation + re -> 1) on nested & popped scopes
      (∀ τ : ℝ, HasDerivAt
        (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)))
        (loheRHS
          (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)) τ)
          (-diagDriveQuatW30 ![inner ℝ v₁ (matActW30 M2 k), inner ℝ v₀ (matActW30 M2 k), 0, 0]
            (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)) τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt
        (fun t => twoOscMotherEnergyW30 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k))
          (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)) t))
        (-(‖loheRHS
          (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)) τ)
          (-diagDriveQuatW30 ![inner ℝ v₁ (matActW30 M2 k), inner ℝ v₀ (matActW30 M2 k), 0, 0]
            (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)) τ))‖ ^ 2)) τ) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (matActW30 M2 k)) (inner ℝ v₀ (matActW30 M2 k)) τ).re)
        atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW30 1 1 (inner ℝ v₀ (matActW30 M1 k)) (inner ℝ v₁ (matActW30 M1 k)) τ).re)
        atTop (nhds 1))) ∧
    -- (c) Exact O(D) & det(Q) = -1 global covariance of push/bind/nest/pop/query, applied
    --     explicitly to reflect4W30 (det = -1) with non-commuting shift [reflect4W30, shift] != 0
    ((∀ (D : ℕ) (Q R_push P_rest M_outer : Matrix (Fin D) (Fin D) ℝ)
        (k v_inner v_ref q : EuclideanSpace ℝ (Fin D)),
        Qᵀ * Q = 1 →
        let Qv := matActW30 Q
        let cM := fun A => Q * A * Qᵀ
        outerMatW30 (Qv v_inner) (Qv k) = cM (outerMatW30 v_inner k) ∧
        pushOpW30 (cM R_push) (cM M_outer) = cM (pushOpW30 R_push M_outer) ∧
        nestedScopeW30 (cM R_push) (Qv k) (Qv v_inner) (cM M_outer) =
          cM (nestedScopeW30 R_push k v_inner M_outer) ∧
        popOpW30 (cM R_push) (cM P_rest) (cM (nestedScopeW30 R_push k v_inner M_outer)) =
          cM (popOpW30 R_push P_rest (nestedScopeW30 R_push k v_inner M_outer)) ∧
        matActW30 (cM M_outer) (Qv q) = Qv (matActW30 M_outer q) ∧
        inner ℝ (Qv v_ref) (matActW30 (cM M_outer) (Qv q)) =
          inner ℝ v_ref (matActW30 M_outer q)) ∧
     (reflect4W30ᵀ * reflect4W30 = 1 ∧ Matrix.det reflect4W30 = -1 ∧
      reflect4W30 * cyclicFiberShiftW30 2 2 ≠ cyclicFiberShiftW30 2 2 * reflect4W30 ∧
      let k4 := mkEuc4W30 1 0 0 0
      let v4 := mkEuc4W30 0 1 0 0
      let M4 := outerMatW30 v4 k4
      inner ℝ (matActW30 reflect4W30 v4)
        (matActW30 (reflect4W30 * nestedScopeW30 (cyclicFiberShiftW30 2 2) k4 v4 M4 * reflect4W30ᵀ)
          (matActW30 reflect4W30 k4)) =
      inner ℝ v4 (matActW30 (nestedScopeW30 (cyclicFiberShiftW30 2 2) k4 v4 M4) k4))) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro D R_push hR
    exact ⟨vector_push_pop_reversible hR, pushOpW30_reversible hR⟩
  · intro L d hL hd
    refine ⟨cyclicFiberShiftW30_orth hL hd, cyclicFiberShiftW30_not_comm_restProj hL hd,
      fun x y hx hy => active_fiber_zero_crosstalk_derived hL hx hy,
      fun m M k v hmL hM hk_s hv_s hk => by
        obtain ⟨_, hc, hr, hp⟩ := nested_scope_step_general hL hd hmL hM hk_s hv_s hk
        exact ⟨hc, hr, hp⟩,
      fun n r hrn hnL ks vs hks hvs hkn hvn => by
        dsimp only
        have hst := arbitrary_depth_n_fold_scope_stack hL hd r n (Nat.le_of_lt hrn) hnL ks vs hks hvs hkn
        obtain ⟨hq, hin, herr⟩ := arbitrary_depth_n_fold_scope_query hL hd hrn hnL hks hvs hkn hvn
        exact ⟨hst, hq, hin, herr⟩⟩
  · intro D α β v_outer v_inner hα hβ hvo hvi horth
    exact flat_weighted_superposition_tradeoff hα hβ hvo hvi horth
  · dsimp only
    set k : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨0, by omega⟩
    set v₀ : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨1, by omega⟩
    set v₁ : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨2, by omega⟩
    set v₂ : EuclideanSpace ℝ (Fin (3 * 3)) := stdBasisW30 ⟨1, by omega⟩
    set ks : Fin 3 → EuclideanSpace ℝ (Fin (3 * 3)) := ![k, k, k]
    set vs : Fin 3 → EuclideanSpace ℝ (Fin (3 * 3)) := ![v₀, v₁, v₂]
    have hkv0 : inner ℝ k v₀ = 0 := by simp [k, v₀, inner_stdBasisW30]
    have hkv1 : inner ℝ k v₁ = 0 := by simp [k, v₁, inner_stdBasisW30]
    have hv01 : inner ℝ v₀ v₁ = 0 := by simp [v₀, v₁, inner_stdBasisW30]
    have hact_std : ∀ (a : Fin (3 * 3)), a.val < 3 → inActiveFiberW30 3 3 (stdBasisW30 a) := by
      intro a ha i hi
      rw [stdBasisW30_apply]
      have hne : i ≠ a := by
        intro heq; subst heq; exact hi (Nat.div_eq_of_lt ha)
      simp [hne]
    have hks : ∀ j : Fin 3, inActiveFiberW30 3 3 (ks j) := fun j => by
      fin_cases j <;> exact hact_std ⟨0, by omega⟩ (by decide)
    have hvs : ∀ j : Fin 3, inActiveFiberW30 3 3 (vs j) := fun j => by
      fin_cases j
      · exact hact_std ⟨1, by omega⟩ (by decide)
      · exact hact_std ⟨2, by omega⟩ (by decide)
      · exact hact_std ⟨1, by omega⟩ (by decide)
    have hkn : ∀ j : Fin 3, ‖ks j‖ = 1 := fun j => by fin_cases j <;> exact norm_stdBasisW30 _
    have hvn : ∀ j : Fin 3, ‖vs j‖ = 1 := fun j => by fin_cases j <;> exact norm_stdBasisW30 _
    have hq0 := arbitrary_depth_n_fold_scope_query (L := 3) (d := 3) (n := 3) (r := 0)
      (by omega) (by omega) (by omega) (by omega) hks hvs hkn hvn
    have hq1 := arbitrary_depth_n_fold_scope_query (L := 3) (d := 3) (n := 3) (r := 1)
      (by omega) (by omega) (by omega) (by omega) hks hvs hkn hvn
    have hq2 := arbitrary_depth_n_fold_scope_query (L := 3) (d := 3) (n := 3) (r := 2)
      (by omega) (by omega) (by omega) (by omega) hks hvs hkn hvn
    have hM3_in : inner ℝ v₂ (matActW30 (buildScopeStackW30 3 3 3 ks vs) k) = 1 := by
      simpa [ks, vs] using hq0.2.1
    have hM2_eq : matActW30 (popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3)
        (buildScopeStackW30 3 3 3 ks vs)) k = v₁ := by
      simpa [ks, vs] using hq1.1
    have hM2_in : inner ℝ v₁ (matActW30 (popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3)
        (buildScopeStackW30 3 3 3 ks vs)) k) = 1 := by
      simpa [ks, vs] using hq1.2.1
    have hM2_out : inner ℝ v₀ (matActW30 (popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3)
        (buildScopeStackW30 3 3 3 ks vs)) k) = 0 := by
      rw [hM2_eq, hv01]
    have hM1_eq : matActW30 ((popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3))^[2]
        (buildScopeStackW30 3 3 3 ks vs)) k = v₀ := by
      simpa [ks, vs] using hq2.1
    have hM1_in : inner ℝ v₀ (matActW30 ((popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3))^[2]
        (buildScopeStackW30 3 3 3 ks vs)) k) = 1 := by
      simpa [ks, vs] using hq2.2.1
    have hM1_out : inner ℝ v₁ (matActW30 ((popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3))^[2]
        (buildScopeStackW30 3 3 3 ks vs)) k) = 0 := by
      rw [hM1_eq, real_inner_comm, hv01]
    obtain ⟨_, hflat_v1, hflat_v0, _, hflat_lt1, _⟩ :=
      flat_weighted_superposition_tradeoff (α := 1) (β := 1) zero_lt_one zero_lt_one
        (norm_stdBasisW30 _) (norm_stdBasisW30 _) hv01
    have hflat_sq2 : inner ℝ v₁ (flatNormSuperposW30 v₀ v₁) = 1 / Real.sqrt 2 := by
      unfold flatNormSuperposW30; rw [hflat_v1]; norm_num
    have hflat_tie : inner ℝ v₁ (flatNormSuperposW30 v₀ v₁) = inner ℝ v₀ (flatNormSuperposW30 v₀ v₁) := by
      unfold flatNormSuperposW30; rw [hflat_v1, hflat_v0]
    have hfreeze : ∀ τ : ℝ,
        loheRHS (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (flatNormSuperposW30 v₀ v₁))
          (inner ℝ v₀ (flatNormSuperposW30 v₀ v₁)) τ)
          (-diagDriveQuatW30 ![inner ℝ v₁ (flatNormSuperposW30 v₀ v₁),
            inner ℝ v₀ (flatNormSuperposW30 v₀ v₁), 0, 0]
            (twoOscAmpQuatW30 1 1 (inner ℝ v₁ (flatNormSuperposW30 v₀ v₁))
              (inner ℝ v₀ (flatNormSuperposW30 v₀ v₁)) τ)) = 0 := by
      intro τ
      rw [← hflat_tie]
      exact (FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze
        (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one _).2.1 τ
    have hpack_m2 := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (inner ℝ v₁ (matActW30 (popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3)
        (buildScopeStackW30 3 3 3 ks vs)) k))
      (inner ℝ v₀ (matActW30 (popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3)
        (buildScopeStackW30 3 3 3 ks vs)) k))
    have hpack_m1 := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (inner ℝ v₀ (matActW30 ((popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3))^[2]
        (buildScopeStackW30 3 3 3 ks vs)) k))
      (inner ℝ v₁ (matActW30 ((popOpW30 (cyclicFiberShiftW30 3 3) (fiberRestProjW30 3 3))^[2]
        (buildScopeStackW30 3 3 3 ks vs)) k))
    exact ⟨hkv0, hkv1, hv01, hM3_in, hM2_in, hM2_out, hM1_in, hM1_out,
      hflat_sq2, hflat_tie, hflat_lt1, hfreeze,
      hpack_m2.ode, hpack_m2.energy_deriv, hpack_m2.gt_re_lim (by linarith),
      hpack_m1.gt_re_lim (by linarith)⟩
  · intro D Q R_push P_rest M_outer k v_inner v_ref q hQ
    exact scope_stack_orth_covariance hQ R_push P_rest M_outer k v_inner v_ref q
  · refine ⟨reflect4W30_orth, reflect4W30_det, reflect4W30_not_comm_shift, ?_⟩
    dsimp only
    exact (scope_stack_orth_covariance reflect4W30_orth (cyclicFiberShiftW30 2 2)
      (fiberRestProjW30 2 2)
      (nestedScopeW30 (cyclicFiberShiftW30 2 2) (mkEuc4W30 1 0 0 0) (mkEuc4W30 0 1 0 0)
        (outerMatW30 (mkEuc4W30 0 1 0 0) (mkEuc4W30 1 0 0 0)))
      (mkEuc4W30 1 0 0 0) (mkEuc4W30 0 1 0 0) (mkEuc4W30 0 1 0 0) (mkEuc4W30 1 0 0 0)).2.2.2.2.2

end CovariantScopeStack

/-! ============================================================================
    SECTION 3 — AMARI INVERSE-ENTROPY CONSENSUS & MONOTONE ENTROPY TEMPERATURE
    ============================================================================ -/

section AmariFisherPrecisionPoE

/-- Unnormalized Amari `e`-flat Product-of-Experts geometric mean `∏_k p_k(v)^{w_k}`. -/
def poeUnnormW30 {K V : ℕ} (w : Fin K → ℝ) (p : Fin K → Fin V → ℝ) (v : Fin V) : ℝ :=
  ∏ k : Fin K, (p k v) ^ (w k)

/-- Amari PoE partition function `Z_PoE = ∑_v ∏_k p_k(v)^{w_k}`. -/
def poeZW30 {K V : ℕ} (w : Fin K → ℝ) (p : Fin K → Fin V → ℝ) : ℝ :=
  ∑ v : Fin V, poeUnnormW30 w p v

/-- Normalized Amari `e`-flat Product-of-Experts distribution. -/
def poeProbW30 {K V : ℕ} (w : Fin K → ℝ) (p : Fin K → Fin V → ℝ) (v : Fin V) : ℝ :=
  poeUnnormW30 w p v / poeZW30 w p

/-- Discrete Kullback–Leibler divergence `D_KL(q ‖ p) = ∑_v q(v) log(q(v) / p(v))`. -/
def klDivW30 {V : ℕ} (q p : Fin V → ℝ) : ℝ :=
  ∑ v : Fin V, q v * Real.log (q v / p v)

/-- Discrete Shannon entropy `H(p) = -∑_v p(v) log(p(v))`. -/
def shannonEntropyW30 {V : ℕ} (p : Fin V → ℝ) : ℝ :=
  -∑ v : Fin V, p v * Real.log (p v)

/-- Inverse-entropy precision proxy weight `w_k = H(p_k)⁻¹ / ∑_j H(p_j)⁻¹`. -/
def invEntropyWeightW30 {K V : ℕ} (p : Fin K → Fin V → ℝ) (k : Fin K) : ℝ :=
  (shannonEntropyW30 (p k))⁻¹ / ∑ j : Fin K, (shannonEntropyW30 (p j))⁻¹

/-- Negative log-likelihood `-log p(v)`. -/
def nllW30 {V : ℕ} (p : Fin V → ℝ) (v : Fin V) : ℝ :=
  -Real.log (p v)

/-- Tempered power distribution `p_τ(v) = p(v)^τ / ∑_u p(u)^τ`. -/
def temperProbW30 {V : ℕ} (τ : ℝ) (p : Fin V → ℝ) (v : Fin V) : ℝ :=
  (p v) ^ τ / ∑ u : Fin V, (p u) ^ τ

/-- Monotone entropy-coupled inverse temperature `τ(H) = τ_low - (τ_low - τ_high) * g(H)`. -/
def invTempW30 (τ_low τ_high : ℝ) (g : ℝ → ℝ) (H : ℝ) : ℝ :=
  τ_low - (τ_low - τ_high) * g H

lemma poeUnnormW30_pos {K V : ℕ} (w : Fin K → ℝ) {p : Fin K → Fin V → ℝ}
    (hp : ∀ k v, 0 < p k v) (v : Fin V) :
    0 < poeUnnormW30 w p v := by
  unfold poeUnnormW30
  exact Finset.prod_pos (fun k _ => Real.rpow_pos_of_pos (hp k v) _)

lemma poeUnnormW30_log {K V : ℕ} (w : Fin K → ℝ) {p : Fin K → Fin V → ℝ}
    (hp : ∀ k v, 0 < p k v) (v : Fin V) :
    Real.log (poeUnnormW30 w p v) = ∑ k : Fin K, w k * Real.log (p k v) := by
  unfold poeUnnormW30
  rw [Real.log_prod (fun k _ => (Real.rpow_pos_of_pos (hp k v) _).ne')]
  refine Finset.sum_congr rfl (fun k _ => Real.log_rpow (hp k v) (w k))

lemma poeZW30_pos {K V : ℕ} (hV : 1 ≤ V) (w : Fin K → ℝ) {p : Fin K → Fin V → ℝ}
    (hp : ∀ k v, 0 < p k v) :
    0 < poeZW30 w p := by
  unfold poeZW30
  have v0 : Fin V := ⟨0, Nat.lt_of_lt_of_le Nat.zero_lt_one hV⟩
  exact Finset.sum_pos' (fun v _ => (poeUnnormW30_pos w hp v).le)
    ⟨v0, Finset.mem_univ v0, poeUnnormW30_pos w hp v0⟩

lemma poeProbW30_simplex {K V : ℕ} (hV : 1 ≤ V) (w : Fin K → ℝ) {p : Fin K → Fin V → ℝ}
    (hp : ∀ k v, 0 < p k v) :
    (∀ v : Fin V, 0 < poeProbW30 w p v) ∧ ∑ v : Fin V, poeProbW30 w p v = 1 := by
  have hZ : 0 < poeZW30 w p := poeZW30_pos hV w hp
  refine ⟨fun v => div_pos (poeUnnormW30_pos w hp v) hZ, ?_⟩
  unfold poeProbW30
  rw [← Finset.sum_div]
  exact div_self hZ.ne'

lemma poeProbW30_scale_invariant {K V : ℕ} (w : Fin K → ℝ)
    {p : Fin K → Fin V → ℝ} (hp : ∀ k v, 0 < p k v)
    {c : Fin K → ℝ} (hc : ∀ k, 0 < c k) (v : Fin V) :
    poeProbW30 w (fun k u => c k * p k u) v = poeProbW30 w p v := by
  have hfac : ∀ u : Fin V,
      poeUnnormW30 w (fun k x => c k * p k x) u =
        (∏ k : Fin K, (c k) ^ (w k)) * poeUnnormW30 w p u := by
    intro u
    unfold poeUnnormW30
    rw [← Finset.prod_mul_distrib]
    refine Finset.prod_congr rfl (fun k _ => Real.mul_rpow (hc k).le (hp k u).le)
  have hC_pos : 0 < ∏ k : Fin K, (c k) ^ (w k) :=
    Finset.prod_pos (fun k _ => Real.rpow_pos_of_pos (hc k) _)
  unfold poeProbW30 poeZW30
  simp_rw [hfac]
  rw [← Finset.mul_sum, mul_div_mul_left _ _ hC_pos.ne']

/-- Exact Amari `e`-flat KL-centroid identity and generalized Hölder / AM-GM contraction
    (`Z_PoE ≤ 1`, strictly `< 1` whenever two positively-weighted experts disagree). -/
lemma amari_poe_kl_centroid_and_contraction {K V : ℕ}
    {w : Fin K → ℝ} (hw_nn : ∀ k, 0 ≤ w k) (hw_sum : ∑ k : Fin K, w k = 1)
    {p : Fin K → Fin V → ℝ} (hp_pos : ∀ k v, 0 < p k v) (hp_sum : ∀ k, ∑ v : Fin V, p k v = 1)
    {q : Fin V → ℝ} (hq_nn : ∀ v, 0 ≤ q v) (hq_sum : ∑ v : Fin V, q v = 1) :
    0 < poeZW30 w p ∧
    poeZW30 w p ≤ 1 ∧
    klDivW30 q (poeProbW30 w p) = (∑ k : Fin K, w k * klDivW30 q (p k)) + Real.log (poeZW30 w p) ∧
    klDivW30 q (poeProbW30 w p) ≤ ∑ k : Fin K, w k * klDivW30 q (p k) ∧
    ((∃ (k₁ k₂ : Fin K) (v₀ : Fin V), 0 < w k₁ ∧ 0 < w k₂ ∧ p k₁ v₀ ≠ p k₂ v₀) →
      poeZW30 w p < 1 ∧
      klDivW30 q (poeProbW30 w p) < ∑ k : Fin K, w k * klDivW30 q (p k)) := by
  have hV_pos : 1 ≤ V := by
    by_contra h0
    have hVe : V = 0 := by omega
    subst hVe
    simp at hq_sum
  have hZ_pos : 0 < poeZW30 w p := poeZW30_pos hV_pos w hp_pos
  have hAM_pos : ∀ v : Fin V, 0 < ∑ k : Fin K, w k * p k v := by
    intro v
    have hex_w : ∃ k₀ : Fin K, 0 < w k₀ := by
      by_contra hall; push Not at hall
      have hz : ∑ k : Fin K, w k = 0 :=
        Finset.sum_eq_zero (fun k _ => le_antisymm (hall k) (hw_nn k))
      linarith
    rcases hex_w with ⟨k₀, hk₀⟩
    exact Finset.sum_pos' (fun k _ => mul_nonneg (hw_nn k) (hp_pos k v).le)
      ⟨k₀, Finset.mem_univ k₀, mul_pos hk₀ (hp_pos k₀ v)⟩
  have hpoint_le : ∀ v : Fin V, poeUnnormW30 w p v ≤ ∑ k : Fin K, w k * p k v := by
    intro v
    set a := ∑ k : Fin K, w k * p k v
    have ha_pos : 0 < a := hAM_pos v
    have hlog_le : Real.log (poeUnnormW30 w p v) ≤ Real.log a := by
      rw [poeUnnormW30_log w hp_pos v]
      have hsum_le : ∑ k : Fin K, w k * Real.log (p k v / a) ≤
          ∑ k : Fin K, w k * (p k v / a - 1) := by
        refine Finset.sum_le_sum (fun k _ => ?_)
        exact mul_le_mul_of_nonneg_left
          (Real.log_le_sub_one_of_pos (div_pos (hp_pos k v) ha_pos)) (hw_nn k)
      have hrhs_zero : ∑ k : Fin K, w k * (p k v / a - 1) = 0 := by
        have hrew : ∀ k : Fin K, w k * (p k v / a - 1) = (w k * p k v) / a - w k := by
          intro k; ring
        simp_rw [hrew, Finset.sum_sub_distrib, ← Finset.sum_div, hw_sum]
        rw [div_self ha_pos.ne', sub_self]
      have hlhs_eq : ∑ k : Fin K, w k * Real.log (p k v / a) =
          (∑ k : Fin K, w k * Real.log (p k v)) - Real.log a := by
        have hrew : ∀ k : Fin K, w k * Real.log (p k v / a) =
            w k * Real.log (p k v) - w k * Real.log a := by
          intro k
          rw [Real.log_div (hp_pos k v).ne' ha_pos.ne']
          ring
        simp_rw [hrew, Finset.sum_sub_distrib, ← Finset.sum_mul, hw_sum, one_mul]
      linarith
    exact (Real.log_le_log_iff (poeUnnormW30_pos w hp_pos v) ha_pos).mp hlog_le
  have hsum_AM : ∑ v : Fin V, ∑ k : Fin K, w k * p k v = 1 := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum, hp_sum, mul_one, hw_sum]
  have hZ_le1 : poeZW30 w p ≤ 1 := by
    calc poeZW30 w p = ∑ v : Fin V, poeUnnormW30 w p v := rfl
      _ ≤ ∑ v : Fin V, ∑ k : Fin K, w k * p k v := Finset.sum_le_sum (fun v _ => hpoint_le v)
      _ = 1 := hsum_AM
  have hKL_id :
      klDivW30 q (poeProbW30 w p) =
        (∑ k : Fin K, w k * klDivW30 q (p k)) + Real.log (poeZW30 w p) := by
    unfold klDivW30
    have hterm : ∀ v : Fin V,
        q v * Real.log (q v / poeProbW30 w p v) =
          (∑ k : Fin K, w k * (q v * Real.log (q v / p k v))) + q v * Real.log (poeZW30 w p) := by
      intro v
      rcases eq_or_lt_of_le (hq_nn v) with hqv0 | hqv_pos
      · simp [← hqv0]
      · have hpv_pos : 0 < poeUnnormW30 w p v / poeZW30 w p :=
          div_pos (poeUnnormW30_pos w hp_pos v) hZ_pos
        have hlog :
            Real.log (q v / poeProbW30 w p v) =
              (∑ k : Fin K, w k * Real.log (q v / p k v)) + Real.log (poeZW30 w p) := by
          unfold poeProbW30
          rw [Real.log_div hqv_pos.ne' hpv_pos.ne',
            Real.log_div (poeUnnormW30_pos w hp_pos v).ne' hZ_pos.ne',
            poeUnnormW30_log w hp_pos v]
          have hrew : ∀ k : Fin K,
              w k * Real.log (q v / p k v) = w k * Real.log (q v) - w k * Real.log (p k v) := by
            intro k
            rw [Real.log_div hqv_pos.ne' (hp_pos k v).ne']
            ring
          simp_rw [hrew, Finset.sum_sub_distrib, ← Finset.sum_mul, hw_sum, one_mul]
          ring
        rw [hlog, mul_add, Finset.mul_sum]
        congr 1
        refine Finset.sum_congr rfl (fun k _ => by ring)
    simp_rw [hterm, Finset.sum_add_distrib, ← Finset.sum_mul, hq_sum, one_mul]
    congr 1
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun k _ => (Finset.mul_sum _ _ _).symm)
  have hlogZ_le0 : Real.log (poeZW30 w p) ≤ 0 := Real.log_nonpos hZ_pos.le hZ_le1
  have hstrict :
      (∃ (k₁ k₂ : Fin K) (v₀ : Fin V), 0 < w k₁ ∧ 0 < w k₂ ∧ p k₁ v₀ ≠ p k₂ v₀) →
        poeZW30 w p < 1 ∧
        klDivW30 q (poeProbW30 w p) < ∑ k : Fin K, w k * klDivW30 q (p k) := by
    rintro ⟨k₁, k₂, v₀, hw1, hw2, hne⟩
    set a := ∑ k : Fin K, w k * p k v₀
    have ha_pos : 0 < a := hAM_pos v₀
    have hex_neq : ∃ k_bad : Fin K, 0 < w k_bad ∧ p k_bad v₀ / a ≠ 1 := by
      by_cases h1 : p k₁ v₀ = a
      · refine ⟨k₂, hw2, ?_⟩
        intro hdiv
        have h2 : p k₂ v₀ = a := by rwa [div_eq_one_iff_eq ha_pos.ne'] at hdiv
        exact hne (h1.trans h2.symm)
      · exact ⟨k₁, hw1, fun hdiv => h1 ((div_eq_one_iff_eq ha_pos.ne').mp hdiv)⟩
    rcases hex_neq with ⟨k_bad, hw_bad, hdiv_ne1⟩
    have hlog_lt : Real.log (poeUnnormW30 w p v₀) < Real.log a := by
      rw [poeUnnormW30_log w hp_pos v₀]
      have hsum_lt : ∑ k : Fin K, w k * Real.log (p k v₀ / a) <
          ∑ k : Fin K, w k * (p k v₀ / a - 1) := by
        refine Finset.sum_lt_sum (fun k _ =>
          mul_le_mul_of_nonneg_left
            (Real.log_le_sub_one_of_pos (div_pos (hp_pos k v₀) ha_pos)) (hw_nn k))
          ⟨k_bad, Finset.mem_univ k_bad,
            mul_lt_mul_of_pos_left
              (Real.log_lt_sub_one_of_pos (div_pos (hp_pos k_bad v₀) ha_pos) hdiv_ne1) hw_bad⟩
      have hrhs_zero : ∑ k : Fin K, w k * (p k v₀ / a - 1) = 0 := by
        have hrew : ∀ k : Fin K, w k * (p k v₀ / a - 1) = (w k * p k v₀) / a - w k := by
          intro k; ring
        simp_rw [hrew, Finset.sum_sub_distrib, ← Finset.sum_div, hw_sum]
        rw [div_self ha_pos.ne', sub_self]
      have hlhs_eq : ∑ k : Fin K, w k * Real.log (p k v₀ / a) =
          (∑ k : Fin K, w k * Real.log (p k v₀)) - Real.log a := by
        have hrew : ∀ k : Fin K, w k * Real.log (p k v₀ / a) =
            w k * Real.log (p k v₀) - w k * Real.log a := by
          intro k
          rw [Real.log_div (hp_pos k v₀).ne' ha_pos.ne']
          ring
        simp_rw [hrew, Finset.sum_sub_distrib, ← Finset.sum_mul, hw_sum, one_mul]
      linarith
    have hpt_lt : poeUnnormW30 w p v₀ < a :=
      (Real.log_lt_log_iff (poeUnnormW30_pos w hp_pos v₀) ha_pos).mp hlog_lt
    have hZ_lt1 : poeZW30 w p < 1 := by
      calc poeZW30 w p = ∑ v : Fin V, poeUnnormW30 w p v := rfl
        _ < ∑ v : Fin V, ∑ k : Fin K, w k * p k v :=
            Finset.sum_lt_sum (fun v _ => hpoint_le v) ⟨v₀, Finset.mem_univ v₀, hpt_lt⟩
        _ = 1 := hsum_AM
    have hlogZ_neg : Real.log (poeZW30 w p) < 0 := Real.log_neg hZ_pos hZ_lt1
    exact ⟨hZ_lt1, by linarith⟩
  exact ⟨hZ_pos, hZ_le1, hKL_id, by linarith, hstrict⟩

/-! ### Monotone entropy-coupled inverse temperature `τ(H)` laws -/

lemma temperProbW30_order_and_sharpening {V : ℕ} {p : Fin V → ℝ}
    (hp : ∀ v : Fin V, 0 < p v) :
    (∀ (τ : ℝ), 0 < τ → ∀ (i j : Fin V),
      (p i < p j ↔ (p i) ^ τ < (p j) ^ τ) ∧
      (p i < p j ↔ temperProbW30 τ p i < temperProbW30 τ p j)) ∧
    (∀ (τ₁ τ₂ : ℝ), 0 < τ₁ → τ₁ < τ₂ →
      ∀ (v_top : Fin V), (∀ u : Fin V, p u ≤ p v_top) → (∃ u : Fin V, p u < p v_top) →
        temperProbW30 τ₁ p v_top < temperProbW30 τ₂ p v_top) ∧
    (∀ (τ₁ τ₂ : ℝ), 0 < τ₁ → τ₁ < τ₂ →
      ∀ (v_min : Fin V), (∀ u : Fin V, p v_min ≤ p u) → (∃ u : Fin V, p v_min < p u) →
        temperProbW30 τ₂ p v_min < temperProbW30 τ₁ p v_min) := by
  refine ⟨?_, ?_, ?_⟩
  · intro τ hτ i j
    have hrpow_iff : p i < p j ↔ (p i) ^ τ < (p j) ^ τ :=
      ⟨fun h => Real.rpow_lt_rpow (hp i).le h hτ,
       fun h => by
         by_contra hle; push Not at hle
         exact not_lt_of_ge (Real.rpow_le_rpow (hp j).le hle hτ.le) h⟩
    have hZ : 0 < ∑ u : Fin V, (p u) ^ τ :=
      Finset.sum_pos' (fun u _ => (Real.rpow_pos_of_pos (hp u) τ).le)
        ⟨i, Finset.mem_univ i, Real.rpow_pos_of_pos (hp i) τ⟩
    refine ⟨hrpow_iff, hrpow_iff.trans ?_⟩
    unfold temperProbW30
    exact (div_lt_div_iff_of_pos_right hZ).symm
  · intro τ₁ τ₂ _ hτ12 v_top htop ⟨u_lt, hu_lt⟩
    have hrew : ∀ (τ : ℝ), temperProbW30 τ p v_top = 1 / ∑ u : Fin V, (p u / p v_top) ^ τ := by
      intro τ
      unfold temperProbW30
      have hdiv : ∑ u : Fin V, (p u / p v_top) ^ τ = (∑ u : Fin V, (p u) ^ τ) / (p v_top) ^ τ := by
        rw [Finset.sum_div]
        refine Finset.sum_congr rfl (fun u _ => Real.div_rpow (hp u).le (hp v_top).le τ)
      rw [hdiv, one_div_div]
    rw [hrew τ₁, hrew τ₂]
    have hsum2_pos : 0 < ∑ u : Fin V, (p u / p v_top) ^ τ₂ :=
      Finset.sum_pos' (fun u _ => (Real.rpow_pos_of_pos (div_pos (hp u) (hp v_top)) _).le)
        ⟨v_top, Finset.mem_univ v_top, by rw [div_self (hp v_top).ne', Real.one_rpow]; exact zero_lt_one⟩
    have hsum_lt : ∑ u : Fin V, (p u / p v_top) ^ τ₂ < ∑ u : Fin V, (p u / p v_top) ^ τ₁ := by
      refine Finset.sum_lt_sum (fun u _ => ?_) ⟨u_lt, Finset.mem_univ u_lt, ?_⟩
      · exact Real.rpow_le_rpow_of_exponent_ge (div_pos (hp u) (hp v_top))
          ((div_le_one (hp v_top)).mpr (htop u)) hτ12.le
      · exact Real.rpow_lt_rpow_of_exponent_gt (div_pos (hp u_lt) (hp v_top))
          ((div_lt_one (hp v_top)).mpr hu_lt) hτ12
    exact one_div_lt_one_div_of_lt hsum2_pos hsum_lt
  · intro τ₁ τ₂ _ hτ12 v_min hmin ⟨u_gt, hu_gt⟩
    have hrew : ∀ (τ : ℝ), temperProbW30 τ p v_min = 1 / ∑ u : Fin V, (p u / p v_min) ^ τ := by
      intro τ
      unfold temperProbW30
      have hdiv : ∑ u : Fin V, (p u / p v_min) ^ τ = (∑ u : Fin V, (p u) ^ τ) / (p v_min) ^ τ := by
        rw [Finset.sum_div]
        refine Finset.sum_congr rfl (fun u _ => Real.div_rpow (hp u).le (hp v_min).le τ)
      rw [hdiv, one_div_div]
    rw [hrew τ₁, hrew τ₂]
    have hsum1_pos : 0 < ∑ u : Fin V, (p u / p v_min) ^ τ₁ :=
      Finset.sum_pos' (fun u _ => (Real.rpow_pos_of_pos (div_pos (hp u) (hp v_min)) _).le)
        ⟨v_min, Finset.mem_univ v_min, by rw [div_self (hp v_min).ne', Real.one_rpow]; exact zero_lt_one⟩
    have hsum_lt : ∑ u : Fin V, (p u / p v_min) ^ τ₁ < ∑ u : Fin V, (p u / p v_min) ^ τ₂ := by
      refine Finset.sum_lt_sum (fun u _ => ?_) ⟨u_gt, Finset.mem_univ u_gt, ?_⟩
      · exact Real.rpow_le_rpow_of_exponent_le ((one_le_div (hp v_min)).mpr (hmin u)) hτ12.le
      · exact Real.rpow_lt_rpow_of_exponent_lt ((one_lt_div (hp v_min)).mpr hu_gt) hτ12
    exact one_div_lt_one_div_of_lt hsum1_pos hsum_lt

lemma invTempW30_strict_antitone {τ_low τ_high : ℝ} {g : ℝ → ℝ} {S : Set ℝ}
    (hτ_pos : 0 < τ_high) (hτ_lt : τ_high < τ_low)
    (hg_mono : StrictMonoOn g S) (hg_range : ∀ H ∈ S, 0 ≤ g H ∧ g H ≤ 1)
    {H₁ H₂ : ℝ} (hH1 : H₁ ∈ S) (hH2 : H₂ ∈ S) (hHlt : H₁ < H₂) :
    0 < invTempW30 τ_low τ_high g H₂ ∧
    invTempW30 τ_low τ_high g H₂ < invTempW30 τ_low τ_high g H₁ ∧
    invTempW30 τ_low τ_high g H₁ ≤ τ_low := by
  have hg1 := hg_range H₁ hH1
  have hg2 := hg_range H₂ hH2
  have hglt : g H₁ < g H₂ := hg_mono hH1 hH2 hHlt
  unfold invTempW30
  refine ⟨?_, ?_, ?_⟩ <;> nlinarith

/-! ### Concrete `V = 3, K = 2` witnesses (inverse-entropy PoE + straddling `τ_diff < 1 < τ_cryst`) -/

/-- Sharp low-entropy expert on `V = 3`: `p₀ = ![1/2, 1/4, 1/4]` (`H = (3/2) log 2`). -/
def sharpExpertW30 : Fin 3 → ℝ := ![1 / 2, 1 / 4, 1 / 4]

/-- Diffuse non-uniform high-entropy expert on `V = 3`: `p₁ = ![1/4, 3/8, 3/8]`. -/
def diffuseExpertW30 : Fin 3 → ℝ := ![1 / 4, 3 / 8, 3 / 8]

/-- Low-entropy crystalline witness on `V = 3`: `![3/4, 1/8, 1/8]` (`τ(H) > 1`). -/
def crystExpertW30 : Fin 3 → ℝ := ![3 / 4, 1 / 8, 1 / 8]

/-- Two-expert family `![sharpExpertW30, diffuseExpertW30]`. -/
def twoExpertFamW30 : Fin 2 → Fin 3 → ℝ := ![sharpExpertW30, diffuseExpertW30]

private lemma sharpExpert_entropy_eq :
    shannonEntropyW30 sharpExpertW30 = (3 / 2 : ℝ) * Real.log 2 := by
  unfold shannonEntropyW30
  rw [Fin.sum_univ_three]
  simp only [sharpExpertW30, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  have h12 : Real.log (1 / 2 : ℝ) = -Real.log 2 := by rw [one_div, Real.log_inv]
  have h14 : Real.log (1 / 4 : ℝ) = -(2 * Real.log 2) := by
    have h4 : (4 : ℝ) = 2 ^ (2 : ℕ) := by norm_num
    rw [one_div, Real.log_inv, h4, Real.log_pow]; ring
  rw [h12, h14]; ring

private lemma diffuseExpert_entropy_eq :
    shannonEntropyW30 diffuseExpertW30 = (11 / 4 : ℝ) * Real.log 2 - (3 / 4 : ℝ) * Real.log 3 := by
  unfold shannonEntropyW30
  rw [Fin.sum_univ_three]
  simp only [diffuseExpertW30, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  have h14 : Real.log (1 / 4 : ℝ) = -(2 * Real.log 2) := by
    have h4 : (4 : ℝ) = 2 ^ (2 : ℕ) := by norm_num
    rw [one_div, Real.log_inv, h4, Real.log_pow]; ring
  have h38 : Real.log (3 / 8 : ℝ) = Real.log 3 - 3 * Real.log 2 := by
    have h8 : (8 : ℝ) = 2 ^ (3 : ℕ) := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), h8, Real.log_pow]; ring
  rw [h14, h38]; ring

private lemma crystExpert_entropy_eq :
    shannonEntropyW30 crystExpertW30 = (9 / 4 : ℝ) * Real.log 2 - (3 / 4 : ℝ) * Real.log 3 := by
  unfold shannonEntropyW30
  rw [Fin.sum_univ_three]
  simp only [crystExpertW30, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  have h34 : Real.log (3 / 4 : ℝ) = Real.log 3 - 2 * Real.log 2 := by
    have h4 : (4 : ℝ) = 2 ^ (2 : ℕ) := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), h4, Real.log_pow]; ring
  have h18 : Real.log (1 / 8 : ℝ) = -(3 * Real.log 2) := by
    have h8 : (8 : ℝ) = 2 ^ (3 : ℕ) := by norm_num
    rw [one_div, Real.log_inv, h8, Real.log_pow]; ring
  rw [h34, h18]; ring

private lemma sharp_entropy_lt_diffuse :
    0 < shannonEntropyW30 sharpExpertW30 ∧
    shannonEntropyW30 sharpExpertW30 < shannonEntropyW30 diffuseExpertW30 := by
  rw [sharpExpert_entropy_eq, diffuseExpert_entropy_eq]
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h27_32 : Real.log ((3 : ℝ) ^ (3 : ℕ)) < Real.log ((2 : ℝ) ^ (5 : ℕ)) :=
    Real.log_lt_log (by norm_num) (by norm_num)
  rw [Real.log_pow, Real.log_pow] at h27_32
  norm_num at h27_32
  constructor <;> linarith

private lemma twoExpert_poe_target0_formula (w : ℝ) :
    poeProbW30 ![w, 1 - w] twoExpertFamW30 0 = 1 / (1 + 3 * (3 : ℝ) ^ (-w)) := by
  unfold poeProbW30 poeZW30 poeUnnormW30
  rw [Fin.sum_univ_three]
  simp_rw [Fin.prod_univ_two]
  simp only [twoExpertFamW30, sharpExpertW30, diffuseExpertW30,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  have h0_pos : 0 < ((1 / 2 : ℝ) ^ w * (1 / 4 : ℝ) ^ (1 - w)) := by positivity
  have hratio :
      ((1 / 4 : ℝ) ^ w * (3 / 8 : ℝ) ^ (1 - w)) /
          ((1 / 2 : ℝ) ^ w * (1 / 4 : ℝ) ^ (1 - w)) =
        (3 / 2 : ℝ) * (3 : ℝ) ^ (-w) := by
    have h1 : (1 / 4 : ℝ) ^ w / (1 / 2 : ℝ) ^ w = (1 / 2 : ℝ) ^ w := by
      rw [← Real.div_rpow (by norm_num) (by norm_num)]; norm_num
    have h2 : (3 / 8 : ℝ) ^ (1 - w) / (1 / 4 : ℝ) ^ (1 - w) = (3 / 2 : ℝ) ^ (1 - w) := by
      rw [← Real.div_rpow (by norm_num) (by norm_num)]; norm_num
    calc
      ((1 / 4 : ℝ) ^ w * (3 / 8 : ℝ) ^ (1 - w)) /
          ((1 / 2 : ℝ) ^ w * (1 / 4 : ℝ) ^ (1 - w))
          = ((1 / 4 : ℝ) ^ w / (1 / 2 : ℝ) ^ w) *
              ((3 / 8 : ℝ) ^ (1 - w) / (1 / 4 : ℝ) ^ (1 - w)) := by ring
      _ = (1 / 2 : ℝ) ^ w * (3 / 2 : ℝ) ^ (1 - w) := by rw [h1, h2]
      _ = (1 / 2 : ℝ) ^ w * ((3 / 2 : ℝ) ^ (1 : ℝ) * (3 / 2 : ℝ) ^ (-w)) := by
          rw [← Real.rpow_add (by norm_num : (0 : ℝ) < 3 / 2)]; ring_nf
      _ = (3 / 2 : ℝ) * ((1 / 2 : ℝ) ^ w * (3 / 2 : ℝ) ^ (-w)) := by
          rw [Real.rpow_one]; ring
      _ = (3 / 2 : ℝ) * ((1 / 2 : ℝ) ^ w * (2 / 3 : ℝ) ^ w) := by
          have hinv : (3 / 2 : ℝ) ^ (-w) = (2 / 3 : ℝ) ^ w := by
            rw [Real.rpow_neg (by norm_num), ← Real.inv_rpow (by norm_num)]; norm_num
          rw [hinv]
      _ = (3 / 2 : ℝ) * (1 / 3 : ℝ) ^ w := by
          rw [← Real.mul_rpow (by norm_num) (by norm_num)]; norm_num
      _ = (3 / 2 : ℝ) * (3 : ℝ) ^ (-w) := by
          rw [Real.rpow_neg (by norm_num), ← Real.inv_rpow (by norm_num), one_div]
  have hden :
      ((1 / 2 : ℝ) ^ w * (1 / 4 : ℝ) ^ (1 - w) +
          (1 / 4 : ℝ) ^ w * (3 / 8 : ℝ) ^ (1 - w) +
          (1 / 4 : ℝ) ^ w * (3 / 8 : ℝ) ^ (1 - w)) =
        ((1 / 2 : ℝ) ^ w * (1 / 4 : ℝ) ^ (1 - w)) * (1 + 3 * (3 : ℝ) ^ (-w)) := by
    have hmul := (div_eq_iff h0_pos.ne').mp hratio
    linarith
  rw [hden]
  have hfac_pos : 0 < 1 + 3 * (3 : ℝ) ^ (-w) := by positivity
  field_simp [h0_pos.ne', hfac_pos.ne']

private lemma twoExpert_poe_tail_eq (w : ℝ) :
    poeProbW30 ![w, 1 - w] twoExpertFamW30 1 = (1 - poeProbW30 ![w, 1 - w] twoExpertFamW30 0) / 2 ∧
    poeProbW30 ![w, 1 - w] twoExpertFamW30 2 = (1 - poeProbW30 ![w, 1 - w] twoExpertFamW30 0) / 2 := by
  have hp_pos : ∀ k v, 0 < twoExpertFamW30 k v := fun k v => by
    fin_cases k <;> fin_cases v <;> norm_num [twoExpertFamW30, sharpExpertW30, diffuseExpertW30]
  have hsum := (poeProbW30_simplex (by omega) ![w, 1 - w] hp_pos).2
  rw [Fin.sum_univ_three] at hsum
  have h12 : poeProbW30 ![w, 1 - w] twoExpertFamW30 1 = poeProbW30 ![w, 1 - w] twoExpertFamW30 2 := by
    unfold poeProbW30 poeUnnormW30
    congr 1
  constructor <;> linarith

private lemma twoExpert_kl_sharp_formula (w : ℝ) :
    let u := poeProbW30 ![w, 1 - w] twoExpertFamW30 0
    klDivW30 sharpExpertW30 (poeProbW30 ![w, 1 - w] twoExpertFamW30) =
      -(1 / 2 : ℝ) * Real.log (4 * u * (1 - u)) := by
  dsimp only
  set u := poeProbW30 ![w, 1 - w] twoExpertFamW30 0
  have hu_pos : 0 < u := by
    dsimp only [u]; rw [twoExpert_poe_target0_formula]; positivity
  have hu_lt1 : u < 1 := by
    dsimp only [u]; rw [twoExpert_poe_target0_formula, div_lt_one (by positivity)]
    have : 0 < (3 : ℝ) ^ (-w) := by positivity
    linarith
  have h1mu : 0 < 1 - u := by linarith
  obtain ⟨h1, h2⟩ := twoExpert_poe_tail_eq w
  unfold klDivW30
  rw [Fin.sum_univ_three, h1, h2]
  simp only [sharpExpertW30, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  have hr1 : (1 / 4 : ℝ) / ((1 - u) / 2) = (1 / 2 : ℝ) / (1 - u) := by
    field_simp [h1mu.ne']; ring
  rw [hr1, Real.log_div (by norm_num) hu_pos.ne', Real.log_div (by norm_num) h1mu.ne',
    one_div, Real.log_inv]
  have hprod : Real.log (4 * u * (1 - u)) = 2 * Real.log 2 + Real.log u + Real.log (1 - u) := by
    have h4 : (4 : ℝ) = 2 ^ (2 : ℕ) := by norm_num
    rw [Real.log_mul (by positivity) h1mu.ne', Real.log_mul (by norm_num) hu_pos.ne',
      h4, Real.log_pow]
    ring
  rw [hprod]
  ring

/-- **HEADLINE THEOREM 3 (Wave 30):**
    Amari `e`-flat Product-of-Experts KL-centroid identity & strict disagreement contraction,
    concrete `V = 3, K = 2` inverse-entropy precision witness (proving strict improvement in BOTH
    target-`0` NLL and expected KL divergence under sharp ground truth `q = p₀`, plus explicit
    sign-reversal on outcomes `1, 2`), monotone entropy-coupled inverse temperature (`StrictMonoOn g`
    taking `H₁ < H₂`, concrete `0 < τ_diff < 1 < τ_cryst` witness), and upstream `loheRHS`
    (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling. -/
theorem amari_fisher_precision_consensus_and_monotone_entropy_temperature_law :
    -- (a) Amari e-flat PoE: simplex positivity & unit sum, multiplicative-scale (log-shift)
    --     invariance, exact KL-centroid identity, and contraction (strict under disagreement)
    ((∀ (K V : ℕ) (w : Fin K → ℝ) (p : Fin K → Fin V → ℝ),
        (∀ k, 0 ≤ w k) → ∑ k : Fin K, w k = 1 →
        (∀ k v, 0 < p k v) → (∀ k, ∑ v : Fin V, p k v = 1) →
        (∀ v : Fin V, 0 < poeProbW30 w p v) ∧
        ∑ v : Fin V, poeProbW30 w p v = 1 ∧
        (∀ (c : Fin K → ℝ), (∀ k, 0 < c k) → ∀ v : Fin V,
          poeProbW30 w (fun k u => c k * p k u) v = poeProbW30 w p v) ∧
        (∀ (q : Fin V → ℝ), (∀ v, 0 ≤ q v) → ∑ v : Fin V, q v = 1 →
          0 < poeZW30 w p ∧
          poeZW30 w p ≤ 1 ∧
          klDivW30 q (poeProbW30 w p) =
            (∑ k : Fin K, w k * klDivW30 q (p k)) + Real.log (poeZW30 w p) ∧
          klDivW30 q (poeProbW30 w p) ≤ ∑ k : Fin K, w k * klDivW30 q (p k) ∧
          ((∃ (k₁ k₂ : Fin K) (v₀ : Fin V), 0 < w k₁ ∧ 0 < w k₂ ∧ p k₁ v₀ ≠ p k₂ v₀) →
            poeZW30 w p < 1 ∧
            klDivW30 q (poeProbW30 w p) < ∑ k : Fin K, w k * klDivW30 q (p k))))) ∧
    -- (b) Concrete V = 3, K = 2 inverse-entropy precision witness (sharp vs. non-uniform diffuse):
    --     strictly lowers BOTH target-0 NLL AND full-distribution expected KL under sharp ground
    --     truth q = p₀ (while explicitly reversing on outcomes 1, 2), coupled to loheRHS
    (let w_invH := invEntropyWeightW30 twoExpertFamW30
     let w_unif : Fin 2 → ℝ := ![1 / 2, 1 / 2]
     let g_invH := -klDivW30 sharpExpertW30 (poeProbW30 w_invH twoExpertFamW30)
     let g_unif := -klDivW30 sharpExpertW30 (poeProbW30 w_unif twoExpertFamW30)
     0 < shannonEntropyW30 sharpExpertW30 ∧
     shannonEntropyW30 sharpExpertW30 < shannonEntropyW30 diffuseExpertW30 ∧
     w_unif 0 < w_invH 0 ∧
     poeZW30 w_invH twoExpertFamW30 < 1 ∧
     nllW30 (poeProbW30 w_invH twoExpertFamW30) 0 <
       nllW30 (poeProbW30 w_unif twoExpertFamW30) 0 ∧
     klDivW30 sharpExpertW30 (poeProbW30 w_invH twoExpertFamW30) <
       klDivW30 sharpExpertW30 (poeProbW30 w_unif twoExpertFamW30) ∧
     -- Explicit calibration sign-reversal on diffuse-favored outcomes 1, 2
     nllW30 (poeProbW30 w_unif twoExpertFamW30) 1 <
       nllW30 (poeProbW30 w_invH twoExpertFamW30) 1 ∧
     nllW30 (poeProbW30 w_unif twoExpertFamW30) 2 <
       nllW30 (poeProbW30 w_invH twoExpertFamW30) 2 ∧
     -- Upstream Spine loheRHS (ODE + MotherEnergy dissipation + re -> 1)
     (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW30 1 1 g_invH g_unif)
       (loheRHS (twoOscAmpQuatW30 1 1 g_invH g_unif τ)
         (-diagDriveQuatW30 ![g_invH, g_unif, 0, 0]
           (twoOscAmpQuatW30 1 1 g_invH g_unif τ))) τ) ∧
     (∀ τ : ℝ, HasDerivAt
       (fun t => twoOscMotherEnergyW30 g_invH g_unif (twoOscAmpQuatW30 1 1 g_invH g_unif t))
       (-(‖loheRHS (twoOscAmpQuatW30 1 1 g_invH g_unif τ)
         (-diagDriveQuatW30 ![g_invH, g_unif, 0, 0]
           (twoOscAmpQuatW30 1 1 g_invH g_unif τ))‖ ^ 2)) τ) ∧
     (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW30 1 1 g_invH g_unif τ)
       (-diagDriveQuatW30 ![g_invH, g_unif, 0, 0]
         (twoOscAmpQuatW30 1 1 g_invH g_unif τ))‖ ^ 2) < 0) ∧
     Tendsto (fun τ : ℝ => (twoOscAmpQuatW30 1 1 g_invH g_unif τ).re) atTop (nhds 1)) ∧
    -- (c) Monotone entropy-coupled inverse temperature τ(H) with StrictMonoOn g and H₁ < H₂,
    --     order preservation, top-mode sharpening, tail protection, and concrete 0 < τ_diff < 1 < τ_cryst
    ((∀ (V : ℕ) (p : Fin V → ℝ), (∀ v, 0 < p v) →
        (∀ (τ : ℝ), 0 < τ → ∀ (i j : Fin V),
          (p i < p j ↔ (p i) ^ τ < (p j) ^ τ) ∧
          (p i < p j ↔ temperProbW30 τ p i < temperProbW30 τ p j)) ∧
        (∀ (τ₁ τ₂ : ℝ), 0 < τ₁ → τ₁ < τ₂ →
          ∀ (v_top : Fin V), (∀ u, p u ≤ p v_top) → (∃ u, p u < p v_top) →
            temperProbW30 τ₁ p v_top < temperProbW30 τ₂ p v_top) ∧
        (∀ (τ₁ τ₂ : ℝ), 0 < τ₁ → τ₁ < τ₂ →
          ∀ (v_min : Fin V), (∀ u, p v_min ≤ p u) → (∃ u, p v_min < p u) →
            temperProbW30 τ₂ p v_min < temperProbW30 τ₁ p v_min)) ∧
     (∀ (τ_low τ_high : ℝ) (g : ℝ → ℝ) (S : Set ℝ) (H₁ H₂ : ℝ),
        0 < τ_high → τ_high < τ_low →
        StrictMonoOn g S → (∀ H ∈ S, 0 ≤ g H ∧ g H ≤ 1) →
        H₁ ∈ S → H₂ ∈ S → H₁ < H₂ →
        0 < invTempW30 τ_low τ_high g H₂ ∧
        invTempW30 τ_low τ_high g H₂ < invTempW30 τ_low τ_high g H₁ ∧
        invTempW30 τ_low τ_high g H₁ ≤ τ_low) ∧
     (let τ_cryst := invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 crystExpertW30)
      let τ_diff := invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 diffuseExpertW30)
      0 < τ_diff ∧ τ_diff < 1 ∧ 1 < τ_cryst ∧ τ_cryst ≤ 4 ∧
      temperProbW30 τ_diff crystExpertW30 0 < temperProbW30 1 crystExpertW30 0 ∧
      temperProbW30 1 crystExpertW30 0 < temperProbW30 τ_cryst crystExpertW30 0 ∧
      temperProbW30 τ_cryst crystExpertW30 1 < temperProbW30 1 crystExpertW30 1 ∧
      temperProbW30 1 crystExpertW30 1 < temperProbW30 τ_diff crystExpertW30 1 ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW30 1 1
          (temperProbW30 τ_cryst crystExpertW30 0)
          (temperProbW30 τ_diff crystExpertW30 0) τ).re) atTop (nhds 1))) := by
  refine ⟨?_, ?_, ⟨?_, ?_, ?_⟩⟩
  · intro K V w p hw_nn hw_sum hp_pos hp_sum
    have hK_pos : 1 ≤ K := by
      by_contra h0
      have hKe : K = 0 := by omega
      subst hKe
      simp only [Finset.univ_eq_empty, Finset.sum_empty] at hw_sum
      norm_num at hw_sum
    have hV_pos : 1 ≤ V := by
      by_contra h0
      have hVe : V = 0 := by omega
      subst hVe
      have hk0 : Fin K := ⟨0, Nat.lt_of_lt_of_le Nat.zero_lt_one hK_pos⟩
      have h0s := hp_sum hk0
      simp only [Finset.univ_eq_empty, Finset.sum_empty] at h0s
      norm_num at h0s
    obtain ⟨hpos, hsum⟩ := poeProbW30_simplex hV_pos w hp_pos
    exact ⟨hpos, hsum, fun c hc v => poeProbW30_scale_invariant w hp_pos hc v,
      fun q hq_nn hq_sum => amari_poe_kl_centroid_and_contraction hw_nn hw_sum hp_pos hp_sum hq_nn hq_sum⟩
  · dsimp only
    obtain ⟨hH0_pos, hH0_lt⟩ := sharp_entropy_lt_diffuse
    have hH1_pos : 0 < shannonEntropyW30 diffuseExpertW30 := lt_trans hH0_pos hH0_lt
    set H0 := shannonEntropyW30 sharpExpertW30
    set H1 := shannonEntropyW30 diffuseExpertW30
    have hw_f0 : invEntropyWeightW30 twoExpertFamW30 0 = H1 / (H0 + H1) := by
      unfold invEntropyWeightW30
      rw [Fin.sum_univ_two]
      simp only [twoExpertFamW30, Matrix.cons_val_zero, Matrix.cons_val_one]
      change H0⁻¹ / (H0⁻¹ + H1⁻¹) = H1 / (H0 + H1)
      field_simp [hH0_pos.ne', hH1_pos.ne', (add_pos hH0_pos hH1_pos).ne']
      ring
    have hw_f1 : invEntropyWeightW30 twoExpertFamW30 1 = 1 - H1 / (H0 + H1) := by
      unfold invEntropyWeightW30
      rw [Fin.sum_univ_two]
      simp only [twoExpertFamW30, Matrix.cons_val_zero, Matrix.cons_val_one]
      change H1⁻¹ / (H0⁻¹ + H1⁻¹) = 1 - H1 / (H0 + H1)
      field_simp [hH0_pos.ne', hH1_pos.ne', (add_pos hH0_pos hH1_pos).ne']
      ring
    have hwf_eq : invEntropyWeightW30 twoExpertFamW30 = ![H1 / (H0 + H1), 1 - H1 / (H0 + H1)] := by
      funext k; fin_cases k
      · exact hw_f0
      · exact hw_f1
    have hwu_eq : (![1 / 2, 1 / 2] : Fin 2 → ℝ) = ![1 / 2, 1 - 1 / 2] := by
      funext k; fin_cases k <;> norm_num
    have hhalf_lt : (1 / 2 : ℝ) < H1 / (H0 + H1) := by
      rw [div_lt_div_iff₀ (by norm_num) (add_pos hH0_pos hH1_pos)]
      linarith
    have hwf_lt1 : H1 / (H0 + H1) < 1 :=
      (div_lt_one (add_pos hH0_pos hH1_pos)).mpr (by linarith)
    have hwf_pos0 : 0 < invEntropyWeightW30 twoExpertFamW30 0 := by
      rw [hw_f0]; positivity
    have hwf_pos1 : 0 < invEntropyWeightW30 twoExpertFamW30 1 := by
      rw [hw_f1]; linarith
    have hwf_sum : ∑ k : Fin 2, invEntropyWeightW30 twoExpertFamW30 k = 1 := by
      rw [Fin.sum_univ_two, hw_f0, hw_f1]; ring
    have hp_pos_w : ∀ k v, 0 < twoExpertFamW30 k v := by
      intro k v; fin_cases k <;> fin_cases v <;>
        norm_num [twoExpertFamW30, sharpExpertW30, diffuseExpertW30]
    have hp_sum_w : ∀ k, ∑ v : Fin 3, twoExpertFamW30 k v = 1 := by
      intro k; fin_cases k <;>
        (rw [Fin.sum_univ_three]; simp [twoExpertFamW30, sharpExpertW30, diffuseExpertW30]; norm_num)
    have hZ_lt1 : poeZW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 < 1 := by
      have hwf_nn : ∀ k : Fin 2, 0 ≤ invEntropyWeightW30 twoExpertFamW30 k := by
        intro k; fin_cases k
        · exact hwf_pos0.le
        · exact hwf_pos1.le
      have hKL := amari_poe_kl_centroid_and_contraction
        (w := invEntropyWeightW30 twoExpertFamW30) (p := twoExpertFamW30) (q := sharpExpertW30)
        hwf_nn hwf_sum hp_pos_w hp_sum_w
        (fun v => (hp_pos_w 0 v).le) (hp_sum_w 0)
      exact (hKL.2.2.2.2 ⟨0, 1, 0, hwf_pos0, hwf_pos1, by
        norm_num [twoExpertFamW30, sharpExpertW30, diffuseExpertW30]⟩).1
    have hprob0_lt :
        poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30 0 <
          poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 0 := by
      rw [hwf_eq, hwu_eq, twoExpert_poe_target0_formula, twoExpert_poe_target0_formula]
      have hpow_lt : (3 : ℝ) ^ (-(H1 / (H0 + H1))) < (3 : ℝ) ^ (-(1 / 2 : ℝ)) :=
        Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by linarith)
      exact one_div_lt_one_div_of_lt (by positivity) (by linarith)
    have hprob0_le_half :
        poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 0 < 1 / 2 := by
      rw [hwf_eq, twoExpert_poe_target0_formula]
      have hpow_gt : (3 : ℝ) ^ (-1 : ℝ) < (3 : ℝ) ^ (-(H1 / (H0 + H1))) :=
        Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by linarith)
      have h3inv : (3 : ℝ) ^ (-1 : ℝ) = 1 / 3 := by rw [Real.rpow_neg_one, one_div]
      rw [h3inv] at hpow_gt
      rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
      linarith
    have hprob_u0_pos : 0 < poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30 0 :=
      (poeProbW30_simplex (by omega) _ hp_pos_w).1 0
    have hnll0_lt :
        nllW30 (poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30) 0 <
          nllW30 (poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30) 0 := by
      unfold nllW30
      have hlog := Real.log_lt_log hprob_u0_pos hprob0_lt
      linarith
    have hkl_lt :
        klDivW30 sharpExpertW30 (poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30) <
          klDivW30 sharpExpertW30 (poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30) := by
      rw [hwf_eq, hwu_eq, twoExpert_kl_sharp_formula, twoExpert_kl_sharp_formula]
      set uf := poeProbW30 ![H1 / (H0 + H1), 1 - H1 / (H0 + H1)] twoExpertFamW30 0
      set uu := poeProbW30 ![1 / 2, 1 - 1 / 2] twoExpertFamW30 0
      have huf_eq : uf = poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 0 := by
        rw [hwf_eq]
      have huu_eq : uu = poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30 0 := by rw [hwu_eq]
      have huu_pos : 0 < uu := by rw [huu_eq]; exact hprob_u0_pos
      have huu_lt_uf : uu < uf := by rw [huu_eq, huf_eq]; exact hprob0_lt
      have huf_lt_half : uf < 1 / 2 := by rw [huf_eq]; exact hprob0_le_half
      have hprod_lt : 4 * uu * (1 - uu) < 4 * uf * (1 - uf) := by
        nlinarith only [huu_pos, huu_lt_uf, huf_lt_half]
      have hprod_pos : 0 < 4 * uu * (1 - uu) := by
        nlinarith only [huu_pos, huu_lt_uf, huf_lt_half]
      have hlog := Real.log_lt_log hprod_pos hprod_lt
      linarith
    have htail_f := twoExpert_poe_tail_eq (H1 / (H0 + H1))
    have htail_u := twoExpert_poe_tail_eq (1 / 2)
    have hprob1_rev :
        poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 1 <
          poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30 1 := by
      rw [hwf_eq, hwu_eq, htail_f.1, htail_u.1]
      rw [← hwf_eq, ← hwu_eq]
      linarith
    have hprob2_rev :
        poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 2 <
          poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30 2 := by
      rw [hwf_eq, hwu_eq, htail_f.2, htail_u.2]
      rw [← hwf_eq, ← hwu_eq]
      linarith
    have hnll1_rev :
        nllW30 (poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30) 1 <
          nllW30 (poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30) 1 := by
      unfold nllW30
      have hp1 : 0 < poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 1 :=
        (poeProbW30_simplex (by omega) _ hp_pos_w).1 1
      linarith [Real.log_lt_log hp1 hprob1_rev]
    have hnll2_rev :
        nllW30 (poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30) 2 <
          nllW30 (poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30) 2 := by
      unfold nllW30
      have hp2 : 0 < poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30 2 :=
        (poeProbW30_simplex (by omega) _ hp_pos_w).1 2
      linarith [Real.log_lt_log hp2 hprob2_rev]
    have hg_gt :
        -klDivW30 sharpExpertW30 (poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30) <
          -klDivW30 sharpExpertW30 (poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30) := by
      linarith
    have hpack := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (-klDivW30 sharpExpertW30 (poeProbW30 (invEntropyWeightW30 twoExpertFamW30) twoExpertFamW30))
      (-klDivW30 sharpExpertW30 (poeProbW30 ![1 / 2, 1 / 2] twoExpertFamW30))
    exact ⟨hH0_pos, hH0_lt, by simpa [hw_f0] using hhalf_lt, hZ_lt1, hnll0_lt, hkl_lt,
      hnll1_rev, hnll2_rev, hpack.ode, hpack.energy_deriv, hpack.gt_diss hg_gt, hpack.gt_re_lim hg_gt⟩
  · intro V p hp
    exact temperProbW30_order_and_sharpening hp
  · intro τ_low τ_high g S H₁ H₂ hτp hτlt hmono hrange h1 h2 hlt
    exact invTempW30_strict_antitone hτp hτlt hmono hrange h1 h2 hlt
  · dsimp only
    have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hlog3_pos : 0 < Real.log 3 := Real.log_pos (by norm_num)
    have hHc_pos : 0 < shannonEntropyW30 crystExpertW30 := by
      rw [crystExpert_entropy_eq]
      have h3_8 : Real.log (3 : ℝ) < Real.log ((2 : ℝ) ^ (3 : ℕ)) :=
        Real.log_lt_log (by norm_num) (by norm_num)
      rw [Real.log_pow] at h3_8; norm_num at h3_8
      linarith
    have hHd_le : shannonEntropyW30 diffuseExpertW30 ≤ Real.log 3 := by
      rw [diffuseExpert_entropy_eq]
      have h211_37 : Real.log ((2 : ℝ) ^ (11 : ℕ)) < Real.log ((3 : ℝ) ^ (7 : ℕ)) :=
        Real.log_lt_log (by norm_num) (by norm_num)
      rw [Real.log_pow, Real.log_pow] at h211_37; norm_num at h211_37
      linarith
    have hHc_lt_Hd : shannonEntropyW30 crystExpertW30 < shannonEntropyW30 diffuseExpertW30 := by
      rw [crystExpert_entropy_eq, diffuseExpert_entropy_eq]; linarith
    have hτd_pos :
        0 < invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 diffuseExpertW30) := by
      have hg : shannonEntropyW30 diffuseExpertW30 / Real.log 3 ≤ 1 :=
        (div_le_one hlog3_pos).mpr hHd_le
      unfold invTempW30; nlinarith
    have hτd_lt1 :
        invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 diffuseExpertW30) < 1 := by
      unfold invTempW30
      have h6lt7 : 6 * Real.log 3 < 7 * shannonEntropyW30 diffuseExpertW30 := by
        rw [diffuseExpert_entropy_eq]
        have h243_256 : Real.log ((3 : ℝ) ^ (5 : ℕ)) < Real.log ((2 : ℝ) ^ (8 : ℕ)) :=
          Real.log_lt_log (by norm_num) (by norm_num)
        rw [Real.log_pow, Real.log_pow] at h243_256; norm_num at h243_256
        linarith
      have hdiv_gt : (6 / 7 : ℝ) < shannonEntropyW30 diffuseExpertW30 / Real.log 3 := by
        rw [div_lt_div_iff₀ (by norm_num) hlog3_pos]; linarith
      linarith
    have h1_lt_τc :
        1 < invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 crystExpertW30) := by
      unfold invTempW30
      have h7lt6 : 7 * shannonEntropyW30 crystExpertW30 < 6 * Real.log 3 := by
        rw [crystExpert_entropy_eq]
        have h128_243 : Real.log ((2 : ℝ) ^ (7 : ℕ)) < Real.log ((3 : ℝ) ^ (5 : ℕ)) :=
          Real.log_lt_log (by norm_num) (by norm_num)
        rw [Real.log_pow, Real.log_pow] at h128_243; norm_num at h128_243
        linarith
      have hdiv_lt : shannonEntropyW30 crystExpertW30 / Real.log 3 < 6 / 7 := by
        rw [div_lt_div_iff₀ hlog3_pos (by norm_num)]; linarith
      linarith
    have hτc_le4 :
        invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 crystExpertW30) ≤ 4 := by
      unfold invTempW30
      have hg_nn : 0 ≤ shannonEntropyW30 crystExpertW30 / Real.log 3 :=
        div_nonneg hHc_pos.le hlog3_pos.le
      nlinarith
    have hpc_pos : ∀ v : Fin 3, 0 < crystExpertW30 v := fun v => by
      fin_cases v <;> norm_num [crystExpertW30]
    obtain ⟨_, hsharp, htail⟩ := temperProbW30_order_and_sharpening hpc_pos
    have htop1 := hsharp _ 1 hτd_pos hτd_lt1 0
      (fun u => by fin_cases u <;> norm_num [crystExpertW30])
      ⟨1, by norm_num [crystExpertW30]⟩
    have htop2 := hsharp 1 _ zero_lt_one h1_lt_τc 0
      (fun u => by fin_cases u <;> norm_num [crystExpertW30])
      ⟨1, by norm_num [crystExpertW30]⟩
    have htail1 := htail 1 _ zero_lt_one h1_lt_τc 1
      (fun u => by fin_cases u <;> norm_num [crystExpertW30])
      ⟨0, by norm_num [crystExpertW30]⟩
    have htail2 := htail _ 1 hτd_pos hτd_lt1 1
      (fun u => by fin_cases u <;> norm_num [crystExpertW30])
      ⟨0, by norm_num [crystExpertW30]⟩
    have hpack := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (temperProbW30 (invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 crystExpertW30))
        crystExpertW30 0)
      (temperProbW30 (invTempW30 4 (1 / 2) (fun H => H / Real.log 3) (shannonEntropyW30 diffuseExpertW30))
        crystExpertW30 0)
    exact ⟨hτd_pos, hτd_lt1, h1_lt_τc, hτc_le4, htop1, htop2, htail1, htail2,
      hpack.gt_re_lim (lt_trans htop1 htop2)⟩

end AmariFisherPrecisionPoE

/-! ============================================================================
    SECTION 4 — CLOSED MIND-LOOP REFLEXIVE QUESTIONING & ZERO-FORGETTING DESCENT
    ============================================================================ -/

section ClosedMindLoopEpistemicDescent

/-- Epistemic speech-act trichotomy: confident assertion, reflexive questioning, or abstention. -/
inductive SpeechActW30 where
  | assert
  | question
  | abstain
  deriving DecidableEq, Repr

/-- Dimensionless separation ratio `Δ / (η₁ + η₂)`. -/
def sepRatioW30 (Δ η₁ η₂ : ℝ) : ℝ :=
  Δ / (η₁ + η₂)

/-- Squared Frobenius norm `‖A‖_F² = tr(Aᵀ A)`. -/
def frobSqW30 {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  Matrix.trace (Aᵀ * A)

/-- Self-model holonomy strain `‖U_self - I‖_F²` on `SO(D)_self` / `O(D)`. -/
def selfStrainW30 {D : ℕ} (U_self : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  frobSqW30 (U_self - 1)

/-- Precision quadratic form `zᵀ P z`. -/
def quadFormW30 {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : ℝ :=
  dotProduct z (P.mulVec z)

/-- Burg geometric surprise `I(z; P) = log(1 + zᵀ P z)`. -/
def burgSurpriseW30 {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : ℝ :=
  Real.log (1 + quadFormW30 P z)

/-- Epistemic speech-act decision map driven by self-strain, separation ratio, and Burg surprise. -/
def decideSpeechActW30 (θ_strain θ_sep θ_surp strain sep surp : ℝ) : SpeechActW30 :=
  if θ_strain < strain then .abstain
  else if sep < θ_sep ∨ θ_surp < surp then .question
  else .assert

/-- Exact Sherman–Morrison rank-1 precision update `P_new = P - (1 / (1 + zᵀ P z)) (P z)(P z)ᵀ`. -/
def smUpdateW30 {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  let s := quadFormW30 P z
  let pz := P.mulVec z
  P - (1 / (1 + s)) • Matrix.of (fun i j => pz i * pz j)

/-- Reafferent-cut gated mind-loop precision update: blocks self-emitted echo updates when
    `reafferent_cut = true` while allowing genuine external world observations. -/
def mindLoopPrecisionUpdateW30 {D : ℕ} (reafferent_cut is_self_emitted : Bool)
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  if reafferent_cut && is_self_emitted then P else smUpdateW30 P z

/-- Iterated `n`-step mind-loop precision trajectory repeating direction `z` (`n : ℕ`). -/
def iteratedMindLoopW30 {D : ℕ} (reafferent_cut is_self_emitted : Bool)
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : ℕ → Matrix (Fin D) (Fin D) ℝ
  | 0 => P
  | n + 1 => mindLoopPrecisionUpdateW30 reafferent_cut is_self_emitted
      (iteratedMindLoopW30 reafferent_cut is_self_emitted P z n) z

lemma sepRatioW30_scale_invariant {c : ℝ} (hc : 0 < c) (Δ η₁ η₂ : ℝ) :
    sepRatioW30 (c * Δ) (c * η₁) (c * η₂) = sepRatioW30 Δ η₁ η₂ := by
  unfold sepRatioW30
  rw [← mul_add, mul_div_mul_left _ _ hc.ne']

lemma sepRatioW30_euclid_scale_orth_invariant {D : ℕ}
    {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1) {c : ℝ} (hc : 0 < c)
    (μ₁ μ₂ r₁ r₂ : EuclideanSpace ℝ (Fin D)) :
    sepRatioW30
        ‖c • matActW30 Q μ₁ - c • matActW30 Q μ₂‖
        ‖c • matActW30 Q r₁‖
        ‖c • matActW30 Q r₂‖ =
      sepRatioW30 ‖μ₁ - μ₂‖ ‖r₁‖ ‖r₂‖ := by
  rw [← smul_sub, ← matActW30_sub, norm_smul, norm_smul, norm_smul,
    Real.norm_eq_abs, abs_of_pos hc,
    norm_matActW30_orth hQ, norm_matActW30_orth hQ, norm_matActW30_orth hQ]
  exact sepRatioW30_scale_invariant hc _ _ _

lemma frobSqW30_conj_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (A : Matrix (Fin D) (Fin D) ℝ) :
    frobSqW30 (Q * A * Qᵀ) = frobSqW30 A := by
  unfold frobSqW30
  have htr : (Q * A * Qᵀ)ᵀ * (Q * A * Qᵀ) = Q * (Aᵀ * A) * Qᵀ := by
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
    calc
      Q * (Aᵀ * Qᵀ) * (Q * A * Qᵀ) = Q * Aᵀ * (Qᵀ * Q) * A * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (Aᵀ * A) * Qᵀ := by rw [hQ]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [htr, Matrix.trace_mul_cycle, hQ, Matrix.one_mul]

lemma selfStrainW30_conj_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (U_self : Matrix (Fin D) (Fin D) ℝ) :
    selfStrainW30 (Q * U_self * Qᵀ) = selfStrainW30 U_self := by
  unfold selfStrainW30
  have hsub : Q * U_self * Qᵀ - 1 = Q * (U_self - 1) * Qᵀ := by
    rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, orth_mul_transpose_w30 hQ]
  rw [hsub]
  exact frobSqW30_conj_orth hQ (U_self - 1)

lemma quadFormW30_orth_invariant {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) :
    quadFormW30 (Q * P * Qᵀ) (Q.mulVec z) = quadFormW30 P z := by
  unfold quadFormW30
  have hmv : (Q * P * Qᵀ).mulVec (Q.mulVec z) = Q.mulVec (P.mulVec z) := by
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
    have hmat : Q * P * Qᵀ * Q = Q * P := by
      calc
        Q * P * Qᵀ * Q = Q * P * (Qᵀ * Q) := by simp only [Matrix.mul_assoc]
        _ = Q * P := by rw [hQ, Matrix.mul_one]
    rw [hmat]
  rw [hmv, Matrix.dotProduct_mulVec, Matrix.vecMul_mulVec, hQ, Matrix.vecMul_one]

lemma quadFormW30_scale_invariant {D : ℕ} {c : ℝ} (hc : 0 < c)
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) :
    quadFormW30 ((c⁻¹ ^ 2) • P) (c • z) = quadFormW30 P z := by
  unfold quadFormW30
  rw [Matrix.smul_mulVec, Matrix.mulVec_smul, dotProduct_smul, smul_dotProduct, dotProduct_smul,
    smul_eq_mul, smul_eq_mul, smul_eq_mul]
  have hcancel : c⁻¹ ^ 2 * (c * c) = 1 := by field_simp [hc.ne']
  calc
    c⁻¹ ^ 2 * (c * (c * dotProduct z (P.mulVec z)))
        = (c⁻¹ ^ 2 * (c * c)) * dotProduct z (P.mulVec z) := by ring
    _ = dotProduct z (P.mulVec z) := by rw [hcancel, one_mul]

lemma burgSurpriseW30_orth_scale_invariant {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : Qᵀ * Q = 1) {c : ℝ} (hc : 0 < c)
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) :
    burgSurpriseW30 ((c⁻¹ ^ 2) • (Q * P * Qᵀ)) (c • Q.mulVec z) = burgSurpriseW30 P z := by
  unfold burgSurpriseW30
  rw [quadFormW30_scale_invariant hc, quadFormW30_orth_invariant hQ]

lemma decideSpeechActW30_trichotomy (θ_strain θ_sep θ_surp strain sep surp : ℝ) :
    (decideSpeechActW30 θ_strain θ_sep θ_surp strain sep surp = .abstain ↔ θ_strain < strain) ∧
    (decideSpeechActW30 θ_strain θ_sep θ_surp strain sep surp = .question ↔
      strain ≤ θ_strain ∧ (sep < θ_sep ∨ θ_surp < surp)) ∧
    (decideSpeechActW30 θ_strain θ_sep θ_surp strain sep surp = .assert ↔
      strain ≤ θ_strain ∧ θ_sep ≤ sep ∧ surp ≤ θ_surp) := by
  unfold decideSpeechActW30
  by_cases h1 : θ_strain < strain
  · simp [h1, not_le.mpr h1]
  · have h1le : strain ≤ θ_strain := not_lt.mp h1
    by_cases h2 : sep < θ_sep ∨ θ_surp < surp
    · refine ⟨?_, ?_, ?_⟩
      · simp [h1, h2]
      · simp [h1, h2, h1le]
      · simp only [h1, ↓reduceIte, h2, reduceCtorEq, false_iff, not_and, not_le]
        intro _ hsep
        exact h2.resolve_left (not_lt.mpr hsep)
    · push Not at h2
      simp [h1, h1le, not_lt.mpr h2.1, not_lt.mpr h2.2, h2.1, h2.2]

/-! ### Exact Sherman–Morrison matrix-inverse theorem, PSD/PD preservation, and `n`-step descent -/

/-- Exact Sherman–Morrison two-sided matrix-inverse identity: if `P` is symmetric and inverse
    to `S` (`P * S = 1`, `S * P = 1`) with `1 + zᵀ P z ≠ 0`, then `smUpdateW30 P z` is the
    EXACT two-sided matrix inverse of `S + z zᵀ`. -/
lemma smUpdateW30_matrix_inverse {D : ℕ} {P S : Matrix (Fin D) (Fin D) ℝ} (z : Fin D → ℝ)
    (hSym : Pᵀ = P) (hPS : P * S = 1) (hSP : S * P = 1) (h1s : 1 + quadFormW30 P z ≠ 0) :
    let Z : Matrix (Fin D) (Fin D) ℝ := Matrix.of (fun i j => z i * z j)
    smUpdateW30 P z * (S + Z) = 1 ∧ (S + Z) * smUpdateW30 P z = 1 := by
  dsimp only
  set s := quadFormW30 P z
  set pz := P.mulVec z
  set Z : Matrix (Fin D) (Fin D) ℝ := Matrix.of (fun i j => z i * z j)
  set R1 : Matrix (Fin D) (Fin D) ℝ := Matrix.of (fun i j => pz i * pz j)
  have hP_Z : P * Z = Matrix.of (fun i j => pz i * z j) := by
    ext i j
    simp only [Matrix.mul_apply, Z, Matrix.of_apply, pz, Matrix.mulVec, dotProduct, Finset.sum_mul]
    refine Finset.sum_congr rfl (fun k _ => by ring)
  have hZ_P : Z * P = Matrix.of (fun i j => z i * pz j) := by
    ext i j
    simp only [Matrix.mul_apply, Z, Matrix.of_apply, pz, Matrix.mulVec, dotProduct, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    have hkj : P k j = P j k := by
      have := congr_fun (congr_fun hSym j) k
      simpa [Matrix.transpose_apply] using this
    rw [hkj]; ring
  have hR1_S : R1 * S = Matrix.of (fun i j => pz i * z j) := by
    ext i j
    simp only [Matrix.mul_apply, R1, Matrix.of_apply]
    have hinner : ∑ k : Fin D, pz k * S k j = z j := by
      have hsym_mul : ∀ k : Fin D, pz k = ∑ r : Fin D, z r * P r k := by
        intro k
        simp only [pz, Matrix.mulVec, dotProduct]
        refine Finset.sum_congr rfl (fun r _ => ?_)
        have hkr : P k r = P r k := by
          have := congr_fun (congr_fun hSym r) k
          simpa [Matrix.transpose_apply] using this
        rw [hkr]; ring
      simp_rw [hsym_mul, Finset.sum_mul]
      rw [Finset.sum_comm]
      have hrow : ∀ r : Fin D, ∑ k : Fin D, z r * P r k * S k j = z r * (P * S) r j := by
        intro r
        simp only [Matrix.mul_apply, Finset.mul_sum]
        refine Finset.sum_congr rfl (fun k _ => by ring)
      simp_rw [hrow, hPS, Matrix.one_apply]
      simp
    calc
      ∑ k : Fin D, pz i * pz k * S k j = pz i * ∑ k : Fin D, pz k * S k j := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun k _ => by ring)
      _ = pz i * z j := by rw [hinner]
  have hS_R1 : S * R1 = Matrix.of (fun i j => z i * pz j) := by
    ext i j
    have hSpz : S.mulVec pz = z := by
      dsimp only [pz]; rw [Matrix.mulVec_mulVec, hSP, Matrix.one_mulVec]
    have hhi : ∑ k : Fin D, S i k * pz k = z i := congr_fun hSpz i
    calc
      (S * R1) i j = (∑ k : Fin D, S i k * pz k) * pz j := by
        simp only [Matrix.mul_apply, R1, Matrix.of_apply, Finset.sum_mul]
        refine Finset.sum_congr rfl (fun k _ => by ring)
      _ = z i * pz j := by rw [hhi]
  have hR1_Z : R1 * Z = s • Matrix.of (fun i j => pz i * z j) := by
    ext i j
    have hs_eq : ∑ k : Fin D, pz k * z k = s := by
      dsimp only [s, quadFormW30, dotProduct]
      refine Finset.sum_congr rfl (fun k _ => mul_comm _ _)
    calc
      (R1 * Z) i j = (∑ k : Fin D, pz k * z k) * (pz i * z j) := by
        simp only [Matrix.mul_apply, R1, Z, Matrix.of_apply, Finset.sum_mul]
        refine Finset.sum_congr rfl (fun k _ => by ring)
      _ = s * (pz i * z j) := by rw [hs_eq]
  have hZ_R1 : Z * R1 = s • Matrix.of (fun i j => z i * pz j) := by
    ext i j
    have hs_eq : ∑ k : Fin D, z k * pz k = s := rfl
    calc
      (Z * R1) i j = (∑ k : Fin D, z k * pz k) * (z i * pz j) := by
        simp only [Matrix.mul_apply, R1, Z, Matrix.of_apply, Finset.sum_mul]
        refine Finset.sum_congr rfl (fun k _ => by ring)
      _ = s * (z i * pz j) := by rw [hs_eq]
  have hcoeff : (1 : ℝ) - 1 / (1 + s) - (1 / (1 + s)) * s = 0 := by
    field_simp [h1s]; ring
  constructor
  · unfold smUpdateW30
    dsimp only
    change (P - (1 / (1 + s)) • R1) * (S + Z) = 1
    rw [Matrix.sub_mul, Matrix.mul_add, Matrix.mul_add, Matrix.smul_mul, Matrix.smul_mul,
      hPS, hP_Z, hR1_S, hR1_Z, smul_smul]
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.of_apply, smul_eq_mul]
    have hc := congr_arg (· * (pz i * z j)) hcoeff
    simp only [zero_mul] at hc
    linarith
  · unfold smUpdateW30
    dsimp only
    change (S + Z) * (P - (1 / (1 + s)) • R1) = 1
    rw [Matrix.mul_sub, Matrix.add_mul, Matrix.add_mul, Matrix.mul_smul, Matrix.mul_smul,
      hSP, hZ_P, hS_R1, hZ_R1, smul_smul]
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.of_apply, smul_eq_mul]
    have hc := congr_arg (· * (z i * pz j)) hcoeff
    simp only [zero_mul] at hc
    linarith

lemma smUpdateW30_mulVec_z {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ)
    (h1s : 1 + quadFormW30 P z ≠ 0) :
    (smUpdateW30 P z).mulVec z = (1 / (1 + quadFormW30 P z)) • P.mulVec z := by
  unfold smUpdateW30
  dsimp only
  set s := quadFormW30 P z
  set pz := P.mulVec z
  have hrz : (Matrix.of (fun i j => pz i * pz j)).mulVec z = s • pz := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.smul_apply, smul_eq_mul]
    have hs_eq : ∑ j : Fin D, pz j * z j = s := by
      dsimp only [s, quadFormW30, dotProduct]
      refine Finset.sum_congr rfl (fun j _ => mul_comm _ _)
    calc
      ∑ j : Fin D, pz i * pz j * z j = pz i * ∑ j : Fin D, pz j * z j := by
        rw [Finset.mul_sum]; refine Finset.sum_congr rfl (fun j _ => by ring)
      _ = s * pz i := by rw [hs_eq]; ring
  rw [Matrix.sub_mulVec, Matrix.smul_mulVec, hrz, smul_smul]
  ext i
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  have hc : (1 : ℝ) - (1 / (1 + s)) * s = 1 / (1 + s) := by field_simp [h1s]; ring
  calc
    pz i - 1 / (1 + s) * s * pz i = (1 - (1 / (1 + s)) * s) * pz i := by ring
    _ = 1 / (1 + s) * pz i := by rw [hc]

lemma quadFormW30_smUpdate_exact {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z v : Fin D → ℝ) :
    quadFormW30 (smUpdateW30 P z) v =
      quadFormW30 P v - (dotProduct v (P.mulVec z)) ^ 2 / (1 + quadFormW30 P z) := by
  unfold quadFormW30 smUpdateW30
  dsimp only
  set pz : Fin D → ℝ := P.mulVec z
  rw [Matrix.sub_mulVec, Matrix.smul_mulVec, dotProduct_sub, dotProduct_smul, smul_eq_mul]
  have hr1 :
      dotProduct v ((Matrix.of (fun i j => pz i * pz j)).mulVec v) =
        (dotProduct v pz) ^ 2 := by
    rw [sq]
    simp only [dotProduct, Matrix.mulVec, Matrix.of_apply]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => by ring)
  rw [hr1]
  unfold quadFormW30
  change dotProduct v (P.mulVec v) - (1 / (1 + dotProduct z pz)) * (dotProduct v pz) ^ 2 =
    dotProduct v (P.mulVec v) - (dotProduct v pz) ^ 2 / (1 + dotProduct z pz)
  ring

lemma psd_cauchy_schwarz_w30 {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ}
    (hSym : Pᵀ = P) (hPSD : ∀ v : Fin D → ℝ, 0 ≤ quadFormW30 P v)
    (v z : Fin D → ℝ) :
    (dotProduct v (P.mulVec z)) ^ 2 ≤ quadFormW30 P v * quadFormW30 P z := by
  set a := quadFormW30 P v
  set b := dotProduct v (P.mulVec z)
  set s := quadFormW30 P z
  have hsym_dot : dotProduct z (P.mulVec v) = b := by
    dsimp only [b]
    simp only [dotProduct, Matrix.mulVec, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    have hij : P j i = P i j := by
      have := congr_fun (congr_fun hSym i) j
      simpa [Matrix.transpose_apply] using this
    rw [hij]; ring
  have hquad_lin : ∀ t : ℝ, 0 ≤ t ^ 2 * s + 2 * t * b + a := by
    intro t
    have h := hPSD (t • z + v)
    unfold quadFormW30 at h
    rw [Matrix.mulVec_add, Matrix.mulVec_smul, add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, hsym_dot] at h
    change 0 ≤ t * (t * s) + t * b + (t * b + a) at h
    linarith
  have hs_nn : 0 ≤ s := hPSD z
  rcases eq_or_lt_of_le hs_nn with hs0 | hs_pos
  · have hb0 : b = 0 := by
      by_contra hne
      have h := hquad_lin (-(a + 1) / (2 * b))
      rw [← hs0] at h
      have hcancel : 2 * (-(a + 1) / (2 * b)) * b = -(a + 1) := by field_simp [hne]
      linarith
    rw [hb0, ← hs0]; norm_num
  · have h := hquad_lin (-b / s)
    have hrew : (-b / s) ^ 2 * s + 2 * (-b / s) * b + a = (a * s - b ^ 2) / s := by
      field_simp [hs_pos.ne']
      ring
    rw [hrew] at h
    have hnum : 0 ≤ a * s - b ^ 2 := (div_nonneg_iff.mp h).elim
      (fun h1 => h1.1) (fun h2 => absurd h2.2 (not_le.mpr hs_pos))
    linarith

lemma smUpdateW30_orth_equivariant {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) :
    smUpdateW30 (Q * P * Qᵀ) (Q.mulVec z) = Q * smUpdateW30 P z * Qᵀ := by
  unfold smUpdateW30
  dsimp only
  rw [quadFormW30_orth_invariant hQ]
  have hmv : (Q * P * Qᵀ).mulVec (Q.mulVec z) = Q.mulVec (P.mulVec z) := by
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
    have hmat : Q * P * Qᵀ * Q = Q * P := by
      calc Q * P * Qᵀ * Q = Q * P * (Qᵀ * Q) := by simp only [Matrix.mul_assoc]
        _ = Q * P := by rw [hQ, Matrix.mul_one]
    rw [hmat]
  rw [hmv]
  set pz : Fin D → ℝ := P.mulVec z
  have hrank1 :
      Matrix.of (fun i j => (Q.mulVec pz) i * (Q.mulVec pz) j) =
        Q * Matrix.of (fun i j => pz i * pz j) * Qᵀ := by
    ext i j
    simp only [Matrix.of_apply, Matrix.mul_apply, Matrix.transpose_apply, Matrix.mulVec, dotProduct,
      Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun r _ => Finset.sum_congr rfl (fun c _ => by ring))
  rw [hrank1, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul]

lemma smUpdateW30_epistemic_lyapunov_and_zero_forgetting {D : ℕ}
    {P : Matrix (Fin D) (Fin D) ℝ}
    (hSym : Pᵀ = P) (hPSD : ∀ v : Fin D → ℝ, 0 ≤ quadFormW30 P v)
    {z : Fin D → ℝ} (hs : 0 < quadFormW30 P z) :
    let P_new := smUpdateW30 P z
    let s := quadFormW30 P z
    P_newᵀ = P_new ∧
    (∀ v : Fin D → ℝ,
      quadFormW30 P v / (1 + s) ≤ quadFormW30 P_new v ∧
      0 ≤ quadFormW30 P_new v ∧
      quadFormW30 P_new v ≤ quadFormW30 P v ∧
      (quadFormW30 P_new v = quadFormW30 P v ↔ dotProduct v (P.mulVec z) = 0)) ∧
    ((∀ v : Fin D → ℝ, v ≠ 0 → 0 < quadFormW30 P v) →
      ∀ v : Fin D → ℝ, v ≠ 0 → 0 < quadFormW30 P_new v) ∧
    quadFormW30 P_new z = s / (1 + s) ∧
    0 < quadFormW30 P_new z ∧
    quadFormW30 P_new z < s ∧
    0 < burgSurpriseW30 P_new z ∧
    burgSurpriseW30 P_new z = Real.log (1 + s / (1 + s)) ∧
    burgSurpriseW30 P_new z < burgSurpriseW30 P z ∧
    (∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
      quadFormW30 P_new u = quadFormW30 P u ∧
      burgSurpriseW30 P_new u = burgSurpriseW30 P u) := by
  dsimp only
  set s := quadFormW30 P z
  have h1s : 0 < 1 + s := by linarith
  have hsym_new : (smUpdateW30 P z)ᵀ = smUpdateW30 P z := by
    unfold smUpdateW30
    dsimp only
    rw [Matrix.transpose_sub, Matrix.transpose_smul, hSym]
    congr 2
    ext i j
    simp [mul_comm]
  have hpsd_new : ∀ v : Fin D → ℝ,
      quadFormW30 P v / (1 + s) ≤ quadFormW30 (smUpdateW30 P z) v ∧
      0 ≤ quadFormW30 (smUpdateW30 P z) v ∧
      quadFormW30 (smUpdateW30 P z) v ≤ quadFormW30 P v ∧
      (quadFormW30 (smUpdateW30 P z) v = quadFormW30 P v ↔ dotProduct v (P.mulVec z) = 0) := by
    intro v
    rw [quadFormW30_smUpdate_exact]
    have hcs := psd_cauchy_schwarz_w30 hSym hPSD v z
    have hlow : quadFormW30 P v / (1 + s) ≤
        quadFormW30 P v - (dotProduct v (P.mulVec z)) ^ 2 / (1 + s) := by
      have hdiff :
          quadFormW30 P v - (dotProduct v (P.mulVec z)) ^ 2 / (1 + s) - quadFormW30 P v / (1 + s) =
            (quadFormW30 P v * s - (dotProduct v (P.mulVec z)) ^ 2) / (1 + s) := by
        field_simp [h1s.ne']
        ring
      have hnn : 0 ≤ (quadFormW30 P v * s - (dotProduct v (P.mulVec z)) ^ 2) / (1 + s) :=
        div_nonneg (by linarith) h1s.le
      linarith
    have hdiv_nn : 0 ≤ quadFormW30 P v / (1 + s) := div_nonneg (hPSD v) h1s.le
    have hsub_nn : 0 ≤ (dotProduct v (P.mulVec z)) ^ 2 / (1 + s) :=
      div_nonneg (sq_nonneg _) h1s.le
    have hiff : quadFormW30 P v - (dotProduct v (P.mulVec z)) ^ 2 / (1 + s) = quadFormW30 P v ↔
        dotProduct v (P.mulVec z) = 0 := by
      constructor
      · intro heq
        have hzero : (dotProduct v (P.mulVec z)) ^ 2 / (1 + s) = 0 := by linarith
        have hsq0 : (dotProduct v (P.mulVec z)) ^ 2 = 0 := (div_eq_zero_iff.mp hzero).resolve_right h1s.ne'
        exact sq_eq_zero_iff.mp hsq0
      · intro h0; rw [h0]; simp
    exact ⟨hlow, le_trans hdiv_nn hlow, by linarith, hiff⟩
  have hpd_new : (∀ v : Fin D → ℝ, v ≠ 0 → 0 < quadFormW30 P v) →
      ∀ v : Fin D → ℝ, v ≠ 0 → 0 < quadFormW30 (smUpdateW30 P z) v := by
    intro hPD v hv
    exact lt_of_lt_of_le (div_pos (hPD v hv) h1s) (hpsd_new v).1
  have hz_val : quadFormW30 (smUpdateW30 P z) z = s / (1 + s) := by
    rw [quadFormW30_smUpdate_exact]
    change s - s ^ 2 / (1 + s) = s / (1 + s)
    field_simp [h1s.ne']
    ring
  have hz_pos : 0 < quadFormW30 (smUpdateW30 P z) z := by
    rw [hz_val]; exact div_pos hs h1s
  have hz_lt : quadFormW30 (smUpdateW30 P z) z < s := by
    rw [hz_val, div_lt_iff₀ h1s]
    nlinarith
  have hsurp_eq : burgSurpriseW30 (smUpdateW30 P z) z = Real.log (1 + s / (1 + s)) := by
    unfold burgSurpriseW30; rw [hz_val]
  have hsurp_pos : 0 < burgSurpriseW30 (smUpdateW30 P z) z := by
    unfold burgSurpriseW30
    exact Real.log_pos (by linarith)
  have hsurp_lt : burgSurpriseW30 (smUpdateW30 P z) z < burgSurpriseW30 P z := by
    unfold burgSurpriseW30
    exact Real.log_lt_log (by linarith) (by linarith)
  have hzero_forget : ∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
      quadFormW30 (smUpdateW30 P z) u = quadFormW30 P u ∧
      burgSurpriseW30 (smUpdateW30 P z) u = burgSurpriseW30 P u := by
    intro u hu
    have hq : quadFormW30 (smUpdateW30 P z) u = quadFormW30 P u := (hpsd_new u).2.2.2.mpr hu
    exact ⟨hq, by unfold burgSurpriseW30; rw [hq]⟩
  exact ⟨hsym_new, hpsd_new, hpd_new, hz_val, hz_pos, hz_lt, hsurp_pos, hsurp_eq,
    hsurp_lt, hzero_forget⟩

/-- Exact `n`-fold iterated mind-loop theorem: uncut repeated self-echo (`reafferent_cut = false`)
    contracts `zᵀ P_n z = s / (1 + n s)` and drives Burg surprise strictly monotonically to `0`
    (total false certainty) while preserving `0.0` drift on the `P`-orthogonal subspace for ALL `n`,
    whereas active `ReafferentCut` (`reafferent_cut = true`) keeps `P_n = P` and `I(z; P_n) = log(1 + s) > 0`
    for ALL `n : ℕ`. -/
lemma iterated_mindLoop_reafferent_vs_uncut_collapse {D : ℕ}
    {P : Matrix (Fin D) (Fin D) ℝ}
    (hSym : Pᵀ = P) (hPSD : ∀ v : Fin D → ℝ, 0 ≤ quadFormW30 P v)
    {z : Fin D → ℝ} (hs : 0 < quadFormW30 P z) :
    let s := quadFormW30 P z
    -- Active ReafferentCut: exact invariance for ALL n : ℕ
    (∀ n : ℕ,
      iteratedMindLoopW30 true true P z n = P ∧
      burgSurpriseW30 (iteratedMindLoopW30 true true P z n) z = Real.log (1 + s)) ∧
    -- Uncut repeated self-echo: exact closed-form s/(1 + n s), strict monotone descent,
    -- asymptotic collapse to 0, global non-expansion, and all-n zero orthogonal drift
    (∀ n : ℕ,
      let Pn := iteratedMindLoopW30 false true P z n
      let Pnext := iteratedMindLoopW30 false true P z (n + 1)
      Pnᵀ = Pn ∧
      (∀ v : Fin D → ℝ, 0 ≤ quadFormW30 Pn v ∧ quadFormW30 Pnext v ≤ quadFormW30 Pn v) ∧
      Pn.mulVec z = (1 / (1 + (n : ℝ) * s)) • P.mulVec z ∧
      quadFormW30 Pn z = s / (1 + (n : ℝ) * s) ∧
      burgSurpriseW30 Pnext z < burgSurpriseW30 Pn z ∧
      (∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
        quadFormW30 Pn u = quadFormW30 P u ∧ burgSurpriseW30 Pn u = burgSurpriseW30 P u)) ∧
    Tendsto (fun n : ℕ => burgSurpriseW30 (iteratedMindLoopW30 false true P z n) z)
      atTop (nhds 0) := by
  dsimp only
  set s := quadFormW30 P z
  have hcut : ∀ n : ℕ,
      iteratedMindLoopW30 true true P z n = P ∧
      burgSurpriseW30 (iteratedMindLoopW30 true true P z n) z = Real.log (1 + s) := by
    intro n
    have heq : iteratedMindLoopW30 true true P z n = P := by
      induction n with
      | zero => rfl
      | succ n ih => simp [iteratedMindLoopW30, mindLoopPrecisionUpdateW30, ih]
    exact ⟨heq, by rw [heq]; rfl⟩
  have hInv : ∀ n : ℕ,
      let Pn := iteratedMindLoopW30 false true P z n
      Pnᵀ = Pn ∧
      (∀ v : Fin D → ℝ, 0 ≤ quadFormW30 Pn v) ∧
      Pn.mulVec z = (1 / (1 + (n : ℝ) * s)) • P.mulVec z ∧
      quadFormW30 Pn z = s / (1 + (n : ℝ) * s) ∧
      (∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 → quadFormW30 Pn u = quadFormW30 P u) := by
    intro n
    induction n with
    | zero =>
      refine ⟨hSym, hPSD, ?_, ?_, fun _ _ => rfl⟩
      · simp [iteratedMindLoopW30]
      · simp [iteratedMindLoopW30, s]
    | succ n ih =>
      dsimp only at ih ⊢
      obtain ⟨hSym_n, hPSD_n, hmv_n, hq_n, horth_n⟩ := ih
      set Pn := iteratedMindLoopW30 false true P z n
      have hden_pos : 0 < 1 + (n : ℝ) * s := by positivity
      have hsn_pos : 0 < quadFormW30 Pn z := by rw [hq_n]; exact div_pos hs hden_pos
      have hstep_eq : iteratedMindLoopW30 false true P z (n + 1) = smUpdateW30 Pn z := rfl
      rw [hstep_eq]
      obtain ⟨hSym_next, hPSD_next, _, _, _, _, _, _, _, hzf_next⟩ :=
        smUpdateW30_epistemic_lyapunov_and_zero_forgetting hSym_n hPSD_n hsn_pos
      have hden1_pos : 0 < 1 + ((n + 1 : ℕ) : ℝ) * s := by positivity
      have h1sn_ne : 1 + quadFormW30 Pn z ≠ 0 := by linarith
      have hmv_next : (smUpdateW30 Pn z).mulVec z =
          (1 / (1 + ((n + 1 : ℕ) : ℝ) * s)) • P.mulVec z := by
        rw [smUpdateW30_mulVec_z Pn z h1sn_ne, hmv_n, smul_smul, hq_n]
        congr 1
        push_cast
        field_simp [hden_pos.ne', hden1_pos.ne', (by nlinarith : (1 + (n : ℝ) * s + s : ℝ) ≠ 0)]
        ring
      have hq_next : quadFormW30 (smUpdateW30 Pn z) z = s / (1 + ((n + 1 : ℕ) : ℝ) * s) := by
        unfold quadFormW30
        rw [hmv_next, dotProduct_smul, smul_eq_mul]
        change (1 / (1 + ((n + 1 : ℕ) : ℝ) * s)) * s = s / (1 + ((n + 1 : ℕ) : ℝ) * s)
        ring
      have horth_next : ∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
          quadFormW30 (smUpdateW30 Pn z) u = quadFormW30 P u := by
        intro u hu
        have hu_n : dotProduct u (Pn.mulVec z) = 0 := by
          rw [hmv_n, dotProduct_smul, hu, smul_zero]
        rw [(hzf_next u hu_n).1, horth_n u hu]
      exact ⟨hSym_next, fun v => (hPSD_next v).2.1, hmv_next, hq_next, horth_next⟩
  have huncut : ∀ n : ℕ,
      let Pn := iteratedMindLoopW30 false true P z n
      let Pnext := iteratedMindLoopW30 false true P z (n + 1)
      Pnᵀ = Pn ∧
      (∀ v : Fin D → ℝ, 0 ≤ quadFormW30 Pn v ∧ quadFormW30 Pnext v ≤ quadFormW30 Pn v) ∧
      Pn.mulVec z = (1 / (1 + (n : ℝ) * s)) • P.mulVec z ∧
      quadFormW30 Pn z = s / (1 + (n : ℝ) * s) ∧
      burgSurpriseW30 Pnext z < burgSurpriseW30 Pn z ∧
      (∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
        quadFormW30 Pn u = quadFormW30 P u ∧ burgSurpriseW30 Pn u = burgSurpriseW30 P u) := by
    intro n
    dsimp only
    obtain ⟨hSym_n, hPSD_n, hmv_n, hq_n, horth_n⟩ := hInv n
    have hsn_pos : 0 < quadFormW30 (iteratedMindLoopW30 false true P z n) z := by
      rw [hq_n]; positivity
    obtain ⟨_, hPSD_next, _, _, _, _, _, _, hsurp_lt, _⟩ :=
      smUpdateW30_epistemic_lyapunov_and_zero_forgetting hSym_n hPSD_n hsn_pos
    exact ⟨hSym_n, fun v => ⟨hPSD_n v, (hPSD_next v).2.2.1⟩, hmv_n, hq_n, hsurp_lt,
      fun u hu => ⟨horth_n u hu, by unfold burgSurpriseW30; rw [horth_n u hu]⟩⟩
  have hlim : Tendsto (fun n : ℕ => burgSurpriseW30 (iteratedMindLoopW30 false true P z n) z)
      atTop (nhds 0) := by
    have hq_lim : Tendsto (fun n : ℕ => s / (1 + (n : ℝ) * s)) atTop (nhds 0) := by
      have hdiv_lim : Tendsto (fun n : ℕ => (1 : ℝ) / ((n : ℝ) + 1)) atTop (nhds 0) := by
        simpa [one_div] using tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
      have hbound : ∀ n : ℕ, s / (1 + (n : ℝ) * s) ≤ max s 1 * (1 / ((n : ℝ) + 1)) := by
        intro n
        have h1ns : 0 < 1 + (n : ℝ) * s := by positivity
        have hn1 : 0 < (n : ℝ) + 1 := by positivity
        have hrew : max s 1 * (1 / ((n : ℝ) + 1)) = max s 1 / ((n : ℝ) + 1) := by ring
        rw [hrew, div_le_div_iff₀ h1ns hn1]
        have hs_le : s ≤ max s 1 := le_max_left s 1
        have h1_le : 1 ≤ max s 1 := le_max_right s 1
        have hns_nn : (0 : ℝ) ≤ (n : ℝ) * s := mul_nonneg (Nat.cast_nonneg n) hs.le
        nlinarith only [hs_le, h1_le, hns_nn]
      refine squeeze_zero (fun n => by positivity) hbound ?_
      simpa using hdiv_lim.const_mul (max s 1)
    have hlog_lim : Tendsto (fun n : ℕ => Real.log (1 + s / (1 + (n : ℝ) * s))) atTop (nhds 0) := by
      have h1_lim : Tendsto (fun n : ℕ => 1 + s / (1 + (n : ℝ) * s)) atTop (nhds 1) := by
        simpa using (tendsto_const_nhds (x := (1 : ℝ))).add hq_lim
      have hcomp := (Real.continuousAt_log one_ne_zero).tendsto.comp h1_lim
      simpa only [Function.comp_def, Real.log_one] using hcomp
    refine hlog_lim.congr (fun n => ?_)
    unfold burgSurpriseW30
    rw [(hInv n).2.2.2.1]
  exact ⟨hcut, huncut, hlim⟩

/-- Concrete non-diagonal symmetric PD `2 × 2` precision matrix `P₀ = !![2, 1; 1, 2]`. -/
def nonDiagPrec2W30 : Matrix (Fin 2) (Fin 2) ℝ :=
  !![2, 1; 1, 2]

/-- Exact inverse covariance `Σ₀ = (1/3) * !![2, -1; -1, 2]` satisfying `P₀ * Σ₀ = 1`. -/
def nonDiagCov2W30 : Matrix (Fin 2) (Fin 2) ℝ :=
  !![2 / 3, -1 / 3; -1 / 3, 2 / 3]

/-- **HEADLINE THEOREM 4 (Wave 30):**
    Closed mind-loop scale- & `O(D)`-invariant speech-act trichotomy (with structured witnesses
    and explicit `det(reflect2W30) = -1` reflection invariance), exact Sherman–Morrison two-sided
    matrix-inverse theorem, PSD/PD preservation, global quadratic-form monotonicity & exact
    `P`-orthogonal zero-drift characterization, arbitrary `n`-fold `ReafferentCut` vs. uncut
    self-echo collapse to `0`, concrete non-diagonal SPD `2 × 2` witness, and upstream `loheRHS`
    (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling. -/
theorem closed_mind_loop_reflexive_questioning_and_zero_forgetting_epistemic_descent :
    -- (a) Exact c > 0 scale-invariant & O(D)-invariant (incl. det(Q) = -1 applied to witness)
    --     epistemic speech-act trichotomy + structured witnesses realizing all 3 acts
    ((∀ (θ_strain θ_sep θ_surp strain sep surp : ℝ),
        (decideSpeechActW30 θ_strain θ_sep θ_surp strain sep surp = .abstain ↔ θ_strain < strain) ∧
        (decideSpeechActW30 θ_strain θ_sep θ_surp strain sep surp = .question ↔
          strain ≤ θ_strain ∧ (sep < θ_sep ∨ θ_surp < surp)) ∧
        (decideSpeechActW30 θ_strain θ_sep θ_surp strain sep surp = .assert ↔
          strain ≤ θ_strain ∧ θ_sep ≤ sep ∧ surp ≤ θ_surp)) ∧
     (∀ (D : ℕ) (Q U_self P : Matrix (Fin D) (Fin D) ℝ) (c : ℝ)
        (μ₁ μ₂ r₁ r₂ : EuclideanSpace ℝ (Fin D)) (z : Fin D → ℝ)
        (θ_strain θ_sep θ_surp : ℝ),
        Qᵀ * Q = 1 → 0 < c →
        decideSpeechActW30 θ_strain θ_sep θ_surp
          (selfStrainW30 (Q * U_self * Qᵀ))
          (sepRatioW30 ‖c • matActW30 Q μ₁ - c • matActW30 Q μ₂‖
            ‖c • matActW30 Q r₁‖ ‖c • matActW30 Q r₂‖)
          (burgSurpriseW30 ((c⁻¹ ^ 2) • (Q * P * Qᵀ)) (c • Q.mulVec z)) =
        decideSpeechActW30 θ_strain θ_sep θ_surp
          (selfStrainW30 U_self)
          (sepRatioW30 ‖μ₁ - μ₂‖ ‖r₁‖ ‖r₂‖)
          (burgSurpriseW30 P z)) ∧
     (let μ₁ := mkEuc2W30 4 0
      let μ₂ := mkEuc2W30 0 0
      let r₁ := mkEuc2W30 1 0
      let r₂ := mkEuc2W30 1 0
      let z_hi : Fin 2 → ℝ := ![1, 0]
      let z_lo : Fin 2 → ℝ := ![0, 0]
      let U_ok : Matrix (Fin 2) (Fin 2) ℝ := 1
      let U_bad : Matrix (Fin 2) (Fin 2) ℝ := reflect2W30
      decideSpeechActW30 (1 / 2) 1 (Real.log 2)
        (selfStrainW30 U_ok) (sepRatioW30 ‖μ₁ - μ₂‖ ‖r₁‖ ‖r₂‖) (burgSurpriseW30 nonDiagPrec2W30 z_lo) = .assert ∧
      decideSpeechActW30 (1 / 2) 1 (Real.log 2)
        (selfStrainW30 U_ok) (sepRatioW30 ‖μ₁ - μ₂‖ ‖r₁‖ ‖r₂‖) (burgSurpriseW30 nonDiagPrec2W30 z_hi) = .question ∧
      decideSpeechActW30 (1 / 2) 1 (Real.log 2)
        (selfStrainW30 U_bad) (sepRatioW30 ‖μ₁ - μ₂‖ ‖r₁‖ ‖r₂‖) (burgSurpriseW30 nonDiagPrec2W30 z_lo) = .abstain ∧
      reflect2W30ᵀ * reflect2W30 = 1 ∧ Matrix.det reflect2W30 = -1 ∧
      decideSpeechActW30 (1 / 2) 1 (Real.log 2)
        (selfStrainW30 (reflect2W30 * U_ok * reflect2W30ᵀ))
        (sepRatioW30 ‖(3 : ℝ) • matActW30 reflect2W30 μ₁ - (3 : ℝ) • matActW30 reflect2W30 μ₂‖
          ‖(3 : ℝ) • matActW30 reflect2W30 r₁‖ ‖(3 : ℝ) • matActW30 reflect2W30 r₂‖)
        (burgSurpriseW30 (((3 : ℝ)⁻¹ ^ 2) • (reflect2W30 * nonDiagPrec2W30 * reflect2W30ᵀ))
          ((3 : ℝ) • reflect2W30.mulVec z_hi)) = .question)) ∧
    -- (b) Exact Sherman-Morrison two-sided matrix-inverse theorem, PSD/PD preservation, O(D)
    --     equivariance, global quadratic-form monotonicity & exact zero-drift iff characterization
    ((∀ (D : ℕ) (P S : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ),
        Pᵀ = P → P * S = 1 → S * P = 1 → 1 + quadFormW30 P z ≠ 0 →
        let Z : Matrix (Fin D) (Fin D) ℝ := Matrix.of (fun i j => z i * z j)
        smUpdateW30 P z * (S + Z) = 1 ∧ (S + Z) * smUpdateW30 P z = 1) ∧
     (∀ (D : ℕ) (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ),
        Pᵀ = P → (∀ v : Fin D → ℝ, 0 ≤ quadFormW30 P v) → 0 < quadFormW30 P z →
        let P_new := smUpdateW30 P z
        let s := quadFormW30 P z
        P_newᵀ = P_new ∧
        (∀ v : Fin D → ℝ,
          quadFormW30 P v / (1 + s) ≤ quadFormW30 P_new v ∧
          0 ≤ quadFormW30 P_new v ∧
          quadFormW30 P_new v ≤ quadFormW30 P v ∧
          (quadFormW30 P_new v = quadFormW30 P v ↔ dotProduct v (P.mulVec z) = 0)) ∧
        ((∀ v : Fin D → ℝ, v ≠ 0 → 0 < quadFormW30 P v) →
          ∀ v : Fin D → ℝ, v ≠ 0 → 0 < quadFormW30 P_new v) ∧
        (∀ Q : Matrix (Fin D) (Fin D) ℝ, Qᵀ * Q = 1 →
          smUpdateW30 (Q * P * Qᵀ) (Q.mulVec z) = Q * P_new * Qᵀ) ∧
        quadFormW30 P_new z = s / (1 + s) ∧
        0 < quadFormW30 P_new z ∧
        quadFormW30 P_new z < s ∧
        0 < burgSurpriseW30 P_new z ∧
        burgSurpriseW30 P_new z = Real.log (1 + s / (1 + s)) ∧
        burgSurpriseW30 P_new z < burgSurpriseW30 P z ∧
        (∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
          quadFormW30 P_new u = quadFormW30 P u ∧
          burgSurpriseW30 P_new u = burgSurpriseW30 P u))) ∧
    -- (c) Arbitrary n-fold ReafferentCut invariance vs. uncut self-echo asymptotic collapse to 0
    --     + concrete non-diagonal SPD 2 x 2 witness + upstream Spine loheRHS coupling
    ((∀ (D : ℕ) (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ),
        Pᵀ = P → (∀ v : Fin D → ℝ, 0 ≤ quadFormW30 P v) → 0 < quadFormW30 P z →
        let s := quadFormW30 P z
        (∀ n : ℕ,
          iteratedMindLoopW30 true true P z n = P ∧
          burgSurpriseW30 (iteratedMindLoopW30 true true P z n) z = Real.log (1 + s)) ∧
        (∀ n : ℕ,
          let Pn := iteratedMindLoopW30 false true P z n
          let Pnext := iteratedMindLoopW30 false true P z (n + 1)
          quadFormW30 Pn z = s / (1 + (n : ℝ) * s) ∧
          burgSurpriseW30 Pnext z < burgSurpriseW30 Pn z ∧
          (∀ v : Fin D → ℝ, 0 ≤ quadFormW30 Pn v ∧ quadFormW30 Pnext v ≤ quadFormW30 Pn v) ∧
          (∀ u : Fin D → ℝ, dotProduct u (P.mulVec z) = 0 →
            quadFormW30 Pn u = quadFormW30 P u ∧ burgSurpriseW30 Pn u = burgSurpriseW30 P u)) ∧
        Tendsto (fun n : ℕ => burgSurpriseW30 (iteratedMindLoopW30 false true P z n) z)
          atTop (nhds 0)) ∧
     (let P₀ := nonDiagPrec2W30
      let S₀ := nonDiagCov2W30
      let z : Fin 2 → ℝ := ![1, 0]
      let u : Fin 2 → ℝ := ![-1, 2]
      let Z : Matrix (Fin 2) (Fin 2) ℝ := Matrix.of (fun i j => z i * z j)
      let P_cut1 := iteratedMindLoopW30 true true P₀ z 1
      let P_uncut1 := iteratedMindLoopW30 false true P₀ z 1
      let P_world1 := iteratedMindLoopW30 true false P₀ z 1
      -- Non-diagonal SPD P₀, exact inverse S₀, non-Euclidean-orthogonal P₀-orthogonal u
      P₀ᵀ = P₀ ∧ P₀ * S₀ = 1 ∧ S₀ * P₀ = 1 ∧
      smUpdateW30 P₀ z * (S₀ + Z) = 1 ∧
      (∀ v : Fin 2 → ℝ, v ≠ 0 → 0 < quadFormW30 P₀ v) ∧
      dotProduct u z ≠ 0 ∧
      dotProduct u (P₀.mulVec z) = 0 ∧
      -- Exact surprise values, speech-act transitions, and n-fold asymptotic collapse vs. cut
      burgSurpriseW30 P₀ z = Real.log 3 ∧
      burgSurpriseW30 P_world1 z = Real.log (5 / 3) ∧
      decideSpeechActW30 (1 / 2) 1 (Real.log 2) 0 2 (burgSurpriseW30 P₀ z) = .question ∧
      (∀ n : ℕ, decideSpeechActW30 (1 / 2) 1 (Real.log 2) 0 2
        (burgSurpriseW30 (iteratedMindLoopW30 true true P₀ z n) z) = .question) ∧
      decideSpeechActW30 (1 / 2) 1 (Real.log 2) 0 2 (burgSurpriseW30 P_uncut1 z) = .assert ∧
      Tendsto (fun n : ℕ => burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z n) z)
        atTop (nhds 0) ∧
      -- Exact 0.0 drift on P₀-orthogonal u for ALL n : ℕ
      (∀ n : ℕ, quadFormW30 (iteratedMindLoopW30 false true P₀ z n) u = quadFormW30 P₀ u ∧
        burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z n) u = burgSurpriseW30 P₀ u) ∧
      -- Upstream Spine loheRHS (ODE + MotherEnergy dissipation + re -> 1)
      (∀ τ : ℝ, HasDerivAt
        (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z))
        (loheRHS
          (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ)
          (-diagDriveQuatW30 ![burgSurpriseW30 P_cut1 z, burgSurpriseW30 P_uncut1 z, 0, 0]
            (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt
        (fun t => twoOscMotherEnergyW30 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z)
          (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) t))
        (-(‖loheRHS
          (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ)
          (-diagDriveQuatW30 ![burgSurpriseW30 P_cut1 z, burgSurpriseW30 P_uncut1 z, 0, 0]
            (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS
        (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ)
        (-diagDriveQuatW30 ![burgSurpriseW30 P_cut1 z, burgSurpriseW30 P_uncut1 z, 0, 0]
          (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW30 1 1 (burgSurpriseW30 P_cut1 z) (burgSurpriseW30 P_uncut1 z) τ).re)
        atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW30 1 1
          (burgSurpriseW30 P₀ z - burgSurpriseW30 P_world1 z)
          (|burgSurpriseW30 P_world1 u - burgSurpriseW30 P₀ u|) τ).re)
        atTop (nhds 1))) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro θ_strain θ_sep θ_surp strain sep surp
    exact decideSpeechActW30_trichotomy θ_strain θ_sep θ_surp strain sep surp
  · intro D Q U_self P c μ₁ μ₂ r₁ r₂ z θ_strain θ_sep θ_surp hQ hc
    rw [selfStrainW30_conj_orth hQ, sepRatioW30_euclid_scale_orth_invariant hQ hc,
      burgSurpriseW30_orth_scale_invariant hQ hc]
  · dsimp only
    have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hlog2_lt3 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
    have hstrain_ok : selfStrainW30 (1 : Matrix (Fin 2) (Fin 2) ℝ) = 0 := by
      simp [selfStrainW30, frobSqW30]
    have hstrain_bad : selfStrainW30 reflect2W30 = 4 := by
      unfold selfStrainW30 frobSqW30
      simp [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Fin.sum_univ_two, reflect2W30]
      norm_num
    have hnorm_diff : ‖mkEuc2W30 4 0 - mkEuc2W30 0 0‖ = 4 := by
      have hsq : ‖mkEuc2W30 4 0 - mkEuc2W30 0 0‖ ^ 2 = 4 ^ 2 := by
        rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
          inner_mkEuc2W30, inner_mkEuc2W30, inner_mkEuc2W30, inner_mkEuc2W30]
        norm_num
      nlinarith [norm_nonneg (mkEuc2W30 4 0 - mkEuc2W30 0 0)]
    have hnorm_r : ‖mkEuc2W30 1 0‖ = 1 := norm_mkEuc2W30_eq_one (by norm_num)
    have hsep_val : sepRatioW30 ‖mkEuc2W30 4 0 - mkEuc2W30 0 0‖ ‖mkEuc2W30 1 0‖ ‖mkEuc2W30 1 0‖ = 2 := by
      rw [hnorm_diff, hnorm_r]; unfold sepRatioW30; norm_num
    have hsurp_lo : burgSurpriseW30 nonDiagPrec2W30 ![0, 0] = 0 := by
      unfold burgSurpriseW30 quadFormW30
      simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two, nonDiagPrec2W30]
    have hsurp_hi : burgSurpriseW30 nonDiagPrec2W30 ![1, 0] = Real.log 3 := by
      unfold burgSurpriseW30 quadFormW30
      simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two, nonDiagPrec2W30]
      norm_num
    have hact_q : decideSpeechActW30 (1 / 2) 1 (Real.log 2)
        (selfStrainW30 (1 : Matrix (Fin 2) (Fin 2) ℝ))
        (sepRatioW30 ‖mkEuc2W30 4 0 - mkEuc2W30 0 0‖ ‖mkEuc2W30 1 0‖ ‖mkEuc2W30 1 0‖)
        (burgSurpriseW30 nonDiagPrec2W30 ![1, 0]) = .question := by
      rw [hstrain_ok, hsep_val, hsurp_hi]
      exact (decideSpeechActW30_trichotomy (1 / 2) 1 (Real.log 2) 0 2 (Real.log 3)).2.1.mpr
        ⟨by norm_num, Or.inr hlog2_lt3⟩
    refine ⟨?_, hact_q, ?_, reflect2W30_orth, reflect2W30_det, ?_⟩
    · rw [hstrain_ok, hsep_val, hsurp_lo]
      exact (decideSpeechActW30_trichotomy (1 / 2) 1 (Real.log 2) 0 2 0).2.2.mpr
        ⟨by norm_num, by norm_num, hlog2_pos.le⟩
    · rw [hstrain_bad, hsep_val, hsurp_lo]
      exact (decideSpeechActW30_trichotomy (1 / 2) 1 (Real.log 2) 4 2 0).1.mpr (by norm_num)
    · rw [selfStrainW30_conj_orth reflect2W30_orth,
        sepRatioW30_euclid_scale_orth_invariant reflect2W30_orth (by norm_num : (0 : ℝ) < 3),
        burgSurpriseW30_orth_scale_invariant reflect2W30_orth (by norm_num : (0 : ℝ) < 3)]
      exact hact_q
  · intro D P S z hSym hPS hSP h1s
    exact smUpdateW30_matrix_inverse z hSym hPS hSP h1s
  · intro D P z hSym hPSD hs
    obtain ⟨hsym_n, hpsd_n, hpd_n, hz_val, hz_pos, hz_lt, hsp_pos, hsp_eq, hsp_lt, hzf⟩ :=
      smUpdateW30_epistemic_lyapunov_and_zero_forgetting hSym hPSD hs
    exact ⟨hsym_n, hpsd_n, hpd_n, fun Q hQ => smUpdateW30_orth_equivariant hQ P z,
      hz_val, hz_pos, hz_lt, hsp_pos, hsp_eq, hsp_lt, hzf⟩
  · intro D P z hSym hPSD hs
    obtain ⟨hcut, huncut, hlim⟩ := iterated_mindLoop_reafferent_vs_uncut_collapse hSym hPSD hs
    exact ⟨hcut, fun n =>
      let hn := huncut n
      ⟨hn.2.2.2.1, hn.2.2.2.2.1, hn.2.1, hn.2.2.2.2.2⟩, hlim⟩
  · dsimp only
    set P₀ := nonDiagPrec2W30
    set S₀ := nonDiagCov2W30
    set z : Fin 2 → ℝ := ![1, 0]
    set u : Fin 2 → ℝ := ![-1, 2]
    have hSym : P₀ᵀ = P₀ := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [P₀, nonDiagPrec2W30]
    have hPS0 : P₀ * S₀ = 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        (simp [P₀, S₀, nonDiagPrec2W30, nonDiagCov2W30, Matrix.mul_apply, Fin.sum_univ_two]; norm_num)
    have hS0P : S₀ * P₀ = 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        (simp [P₀, S₀, nonDiagPrec2W30, nonDiagCov2W30, Matrix.mul_apply, Fin.sum_univ_two]; norm_num)
    have hquad_exp : ∀ v : Fin 2 → ℝ,
        quadFormW30 P₀ v = 2 * (v 0) ^ 2 + 2 * v 0 * v 1 + 2 * (v 1) ^ 2 := by
      intro v
      unfold quadFormW30
      simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_two, P₀, nonDiagPrec2W30,
        Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_fin_one]
      ring
    have hPD : ∀ v : Fin 2 → ℝ, v ≠ 0 → 0 < quadFormW30 P₀ v := by
      intro v hv
      rw [hquad_exp]
      have hne : v 0 ≠ 0 ∨ v 1 ≠ 0 := by
        by_contra h0; push Not at h0
        apply hv; funext i; fin_cases i <;> [exact h0.1; exact h0.2]
      have hsq : 2 * (v 0) ^ 2 + 2 * v 0 * v 1 + 2 * (v 1) ^ 2 =
          (v 0 + v 1) ^ 2 + (v 0) ^ 2 + (v 1) ^ 2 := by ring
      rw [hsq]
      rcases hne with h0 | h1
      · nlinarith [sq_pos_of_ne_zero h0, sq_nonneg (v 0 + v 1), sq_nonneg (v 1)]
      · nlinarith [sq_pos_of_ne_zero h1, sq_nonneg (v 0 + v 1), sq_nonneg (v 0)]
    have hPSD : ∀ v : Fin 2 → ℝ, 0 ≤ quadFormW30 P₀ v := by
      intro v
      by_cases hv : v = 0
      · subst hv; simp [quadFormW30]
      · exact (hPD v hv).le
    have hqz : quadFormW30 P₀ z = 2 := by rw [hquad_exp]; norm_num [z]
    have hs_pos : 0 < quadFormW30 P₀ z := by rw [hqz]; norm_num
    have hsm_inv := (smUpdateW30_matrix_inverse z hSym hPS0 hS0P (by linarith)).1
    have huz_ne : dotProduct u z ≠ 0 := by
      simp [dotProduct, Fin.sum_univ_two, u, z]
    have huPz : dotProduct u (P₀.mulVec z) = 0 := by
      simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two, P₀, nonDiagPrec2W30, u, z]
    obtain ⟨hcut_all, huncut_all, hlim_all⟩ :=
      iterated_mindLoop_reafferent_vs_uncut_collapse hSym hPSD hs_pos
    obtain ⟨_, _, _, _, _, _, _, hsurp_eq, hsurp_lt, hzf⟩ :=
      smUpdateW30_epistemic_lyapunov_and_zero_forgetting hSym hPSD hs_pos
    have hsurp0 : burgSurpriseW30 P₀ z = Real.log 3 := by
      unfold burgSurpriseW30; rw [hqz]; norm_num
    have hsurp_w1 : burgSurpriseW30 (iteratedMindLoopW30 true false P₀ z 1) z = Real.log (5 / 3) := by
      change burgSurpriseW30 (smUpdateW30 P₀ z) z = Real.log (5 / 3)
      rw [hsurp_eq, hqz]; norm_num
    have hsurp_u1 : burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z 1) z = Real.log (5 / 3) :=
      hsurp_w1
    have hlog_lt1 : Real.log (5 / 3) < Real.log 2 := Real.log_lt_log (by norm_num) (by norm_num)
    have hlog_lt2 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
    have hact0 : decideSpeechActW30 (1 / 2) 1 (Real.log 2) 0 2 (burgSurpriseW30 P₀ z) = .question := by
      rw [hsurp0]
      exact (decideSpeechActW30_trichotomy (1 / 2) 1 (Real.log 2) 0 2 (Real.log 3)).2.1.mpr
        ⟨by norm_num, Or.inr hlog_lt2⟩
    have hact_cut_all : ∀ n : ℕ,
        decideSpeechActW30 (1 / 2) 1 (Real.log 2) 0 2
          (burgSurpriseW30 (iteratedMindLoopW30 true true P₀ z n) z) = .question := by
      intro n
      rw [(hcut_all n).1]
      exact hact0
    have hact_uncut1 :
        decideSpeechActW30 (1 / 2) 1 (Real.log 2) 0 2
          (burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z 1) z) = .assert := by
      rw [hsurp_u1]
      exact (decideSpeechActW30_trichotomy (1 / 2) 1 (Real.log 2) 0 2 (Real.log (5 / 3))).2.2.mpr
        ⟨by norm_num, by norm_num, hlog_lt1.le⟩
    have hzf_all : ∀ n : ℕ,
        quadFormW30 (iteratedMindLoopW30 false true P₀ z n) u = quadFormW30 P₀ u ∧
        burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z n) u = burgSurpriseW30 P₀ u :=
      fun n => (huncut_all n).2.2.2.2.2 u huPz
    have hcut_gt_uncut :
        burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z 1) z <
          burgSurpriseW30 (iteratedMindLoopW30 true true P₀ z 1) z := by
      simpa [iteratedMindLoopW30, mindLoopPrecisionUpdateW30] using hsurp_lt
    have hpack1 := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (burgSurpriseW30 (iteratedMindLoopW30 true true P₀ z 1) z)
      (burgSurpriseW30 (iteratedMindLoopW30 false true P₀ z 1) z)
    have hgain_gt_drift :
        |burgSurpriseW30 (iteratedMindLoopW30 true false P₀ z 1) u - burgSurpriseW30 P₀ u| <
          burgSurpriseW30 P₀ z - burgSurpriseW30 (iteratedMindLoopW30 true false P₀ z 1) z := by
      change |burgSurpriseW30 (smUpdateW30 P₀ z) u - burgSurpriseW30 P₀ u| <
        burgSurpriseW30 P₀ z - burgSurpriseW30 (smUpdateW30 P₀ z) z
      rw [(hzf u huPz).2, sub_self, abs_zero]
      linarith
    have hpack2 := twoOsc_core_w30 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (burgSurpriseW30 P₀ z - burgSurpriseW30 (iteratedMindLoopW30 true false P₀ z 1) z)
      (|burgSurpriseW30 (iteratedMindLoopW30 true false P₀ z 1) u - burgSurpriseW30 P₀ u|)
    exact ⟨hSym, hPS0, hS0P, hsm_inv, hPD, huz_ne, huPz, hsurp0, hsurp_w1, hact0, hact_cut_all,
      hact_uncut1, hlim_all, hzf_all, hpack1.ode, hpack1.energy_deriv, hpack1.gt_diss hcut_gt_uncut,
      hpack1.gt_re_lim hcut_gt_uncut, hpack2.gt_re_lim hgain_gt_drift⟩

end ClosedMindLoopEpistemicDescent

end

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_arbitrary_depth_gauge_twisted_lohe_non_collapse_and_poise_preservation : NodeMeta :=
  { decl := ``arbitrary_depth_gauge_twisted_lohe_non_collapse_and_poise_preservation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: arbitrary_depth_lohe_separation_to_lohe_drive (consumes MotherPrimitive.tangentProj directly and bridges S^3 loheRHS to sphereExpMapW30 on EuclideanSpace R (Fin 4) via Quaternion.linearIsometryEquivTuple, plus scalar drive injection of anchored non-collapse margin vs. collapsed zero margin into twoOscAmpQuat / twoOscMotherEnergy / loheRHS)"],
    title := "ARBITRARY-DEPTH GAUGE-TWISTED LOHE NON-COLLAPSE & C4 LIQUID-CRYSTAL POISE PRESERVATION (BRIDGED TO MotherPrimitive.tangentProj AND S^3 loheRHS, PLUS twoOscAmpQuat / twoOscMotherEnergy COUPLING) - proves: (a) unit-sphere invariance ||z_i(tau)|| = 1 for all tau : Nat under sphereExpMapW30 built on MotherPrimitive.tangentProj, plus explicit S^3 bridge Phi(-loheRHS q g) = tangentProj (Phi q) (Phi g) on EuclideanSpace R (Fin 4); (b) exact global O(D) covariance for all Q^T Q = 1 (incl. det(reflect2W30) = -1 applied to the witness) across trajectory, affinities, softmax weights, PAS_K, and angular velocities; (c) N = 2 regime separation on the same loheTrajW30: un-anchored untwisted averaging (R = I, gamma = 0, 0 <= <z_0, z_1>) collapses geometrically to 0 and melts PAS_K -> 1/sqrt(2) for both oscillators, anchored orthonormal dynamics (gamma > 0, R = I) evolves non-stationarily yet preserves separation >= 2 sin(pi/4 - phi_cap) > 0 and uniform interior poise 1/sqrt(2) < anchoredPoiseFloorW30 <= PAS_K < 1 for BOTH oscillators and all tau, and transport-aligned twisted fixed points (R_01 z_1 = z_0, R_10 z_0 = z_1) remain stationary (loheTrajW30 ... tau = z_0) even at gamma = 0; and (d) general C4 poise bounds plus concrete D = 2 witnesses and upstream loheRHS coupling",
    paper := "ArbitraryDepthLoheScopeStackAndMindLoopLaws.lean; MotherPrimitive.lean; BridgeLohe.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_covariant_nonabelian_scope_stack_binding_and_interference_free_nesting : NodeMeta :=
  { decl := ``covariant_nonabelian_scope_stack_binding_and_interference_free_nesting,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: scope_stack_vs_flat_superposition_to_lohe_drive (scalar drive injection of n-level scope-stack alignments vs. tied flat-superposition alignments into twoOscAmpQuat / twoOscMotherEnergy / loheRHS)"],
    title := "COVARIANT SCOPE-STACK BINDING & INTERFERENCE-FREE n-LEVEL NESTING (NON-ABELIAN AMBIENT PUSH/PROJECT & O(D) ALGEBRA, COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat / twoOscMotherEnergy) - proves: (a) exact push/pop reversibility, genuinely derived zero crosstalk from active-fiber support, single-push exact restoration for arbitrary multi-level outer operators M supported on fibers < L - 1, constructive arbitrary-depth n-fold push/pop restoration for ALL L >= 2, d >= 1, r < n <= L (restoring the exact (n - r)-deep substack with 0 error and alignment 1), and explicit non-commutativity R_push * P_rest != P_rest * R_push and [reflect4W30, shift] != 0; (b) strict quantitative separation over arbitrary positive-weighted flat superposition (conservation tradeoff inner^2 + outer^2 = 1, strict loss < 1, nonzero crosstalk > 0, plus exact loheRHS = 0 tie-freeze at equal weights) contrasted on a concrete L = 3, d = 3 (D = 9) 3-level distinct-(k, v0, v1) witness driving loheRHS re -> 1; and (c) exact global O(D) covariance applied explicitly to reflect4W30 (det = -1)",
    paper := "ArbitraryDepthLoheScopeStackAndMindLoopLaws.lean; FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_amari_fisher_precision_consensus_and_monotone_entropy_temperature_law : NodeMeta :=
  { decl := ``amari_fisher_precision_consensus_and_monotone_entropy_temperature_law,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: amari_poe_and_tempered_mode_to_lohe_drive (scalar drive injection of inverse-entropy vs. uniform PoE expected KL divergences and entropy-tempered mode probabilities into twoOscAmpQuat / twoOscMotherEnergy / loheRHS; invEntropyWeightW30 uses inverse Shannon entropy as a precision proxy)"],
    title := "AMARI INVERSE-ENTROPY PRODUCT-OF-EXPERTS CONSENSUS & MONOTONE ENTROPY-COUPLED TEMPERATURE LAW (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat / twoOscMotherEnergy) - proves: (a) Amari e-flat PoE simplex positivity & unit sum, multiplicative-scale invariance, exact KL-centroid identity D_KL(q || p_PoE) = sum w_k D_KL(q || p_k) + log Z_PoE, partition contraction 0 < Z_PoE <= 1, and strict inequality Z_PoE < 1 under positively-weighted disagreement; (b) concrete V = 3, K = 2 witness (sharp [1/2, 1/4, 1/4] vs. non-uniform diffuse [1/4, 3/8, 3/8]) proving inverse-entropy weights strictly lower BOTH target-0 NLL and full-distribution expected KL divergence under sharp truth q = p_0 (while reversing on diffuse-favored outcomes 1, 2), driving loheRHS re -> 1; and (c) monotone entropy-coupled inverse temperature tau(H) from StrictMonoOn g and H_1 < H_2 preserving strict ordering, with a concrete witness straddling 0 < tau_diff < 1 < tau_cryst <= 4 that genuinely sharpens crystalline modes (> 1) and softens diffuse tails (< 1)",
    paper := "ArbitraryDepthLoheScopeStackAndMindLoopLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_closed_mind_loop_reflexive_questioning_and_zero_forgetting_epistemic_descent : NodeMeta :=
  { decl := ``closed_mind_loop_reflexive_questioning_and_zero_forgetting_epistemic_descent,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: reafferent_cut_and_epistemic_gain_to_lohe_drive (scalar drive injection of ReafferentCut preserved surprise vs. uncut self-echo surprise and world surprise gain vs. zero orthogonal drift into twoOscAmpQuat / twoOscMotherEnergy / loheRHS; is_self_emitted models an efference-copy flag)"],
    title := "CLOSED MIND-LOOP REFLEXIVE QUESTIONING & ZERO-FORGETTING EPISTEMIC DESCENT (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat / twoOscMotherEnergy) - proves: (a) exact c > 0 scale-invariant and O(D)-invariant (incl. det(reflect2W30) = -1 applied to structured witness) speech-act trichotomy (Assert / Question / Abstain) driven by sepRatio, SO(d)_self strain, and Burg surprise I(z; P) = log(1 + z^T P z) with structured witnesses realizing all three acts; (b) exact Sherman-Morrison two-sided matrix-inverse identity smUpdate(P, z) = (Sigma + z z^T)^(-1), symmetry/PSD/PD preservation via PSD Cauchy-Schwarz, O(D) equivariance, global quadratic-form non-expansion v^T P v / (1 + s) <= v^T P_new v <= v^T P v with exact equality iff v^T P z = 0, and strict surprise contraction I(z; P_new) = log(1 + s/(1 + s)) < I(z; P); and (c) arbitrary n-fold iterated mind-loop recurrence contrasting ReafferentCut all-n invariance (I = log(1 + s) > 0) against uncut self-echo contraction s/(1 + n s) and asymptotic collapse I(z; P_n) -> 0 with all-n zero orthogonal drift, demonstrated on non-diagonal SPD P_0 = !![2, 1; 1, 2] with non-Euclidean-orthogonal u = ![-1, 2]",
    paper := "ArbitraryDepthLoheScopeStackAndMindLoopLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

end Foundation.Rung0.ArbitraryDepthLoheScopeStackAndMindLoopLaws
