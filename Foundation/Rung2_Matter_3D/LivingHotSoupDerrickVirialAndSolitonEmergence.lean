/-
Rung 2 (matter / 3D — Rung 2.2 Bridge) — UNIFIED `U(1) ⊕ SU(2)` TRACE `CliffordCLR` CONVEX COST,
LEGENDRE–FENCHEL LIVING FREE-ENERGY ENVELOPE, DERIVATIVE-FREE CONCAVE 3D DERRICK NO-GO,
ZERO-PARAMETER SUBADDITIVE VORTEX–SKYRMION OVERLAP BINDING, SKYRME VIRIAL & DUAL RADIUS REGIMES,
CONSTRUCTIVE KUHN-SIMPLEX DISCRETE DEGREE–ENERGY BOUND, DISCRETE `U(1)` VORTEX CLOSURE, AND
COUPLED `U(1) ⊕ SU(2)` + SKYRME LYAPUNOV DISSIPATION BRIDGE (Module 93).

Establishes first-principles mathematical foundations for Rung 2.2 (Spontaneous Hot-Soup -> Soliton
Emergence & 3-Way Derrick Control per `docs/RUNG_2_TO_3_META_OSCILLATOR_BRIDGE_2026-12-13.md`),
formally verified inside Lean 4 (`0 sorry`, strictly `[propext, Classical.choice, Quot.sound]`,
`0 native_decide`, `0 set_option`, `0` custom axioms, `0` warnings, zero global instances):

1. **Part 1 — Unified `U(1) ⊕ SU(2)` Fundamental-Trace Response, Continuous Strictly Convex
   `JointCoherenceAscent` Cost & Constrained Equilibrium Law (`unified_trace_clr_cost_and_equilibrium_law`,
   `root := .mathematics`):**
   - Defines the normalized fundamental block-diagonal `U(1) ⊕ SU(2)` trace alignment
     `c_⊕ = (c₁ + 2 c₂) / 3 = 1 - ((1/3) s₁ + (2/3) s₂)` and corresponding joint Bessel response
     `R_plus(K) = (R_U1(K) + 2 R_SU2(K)) / 3` (declared explicitly as the fundamental `U(1) ⊕ SU(2)`
     embedding of the single-link reference measure `∝ exp[K (c₁ + 2 c₂)]`).
   - Proves `R_plus 0 = 0`, `0 < R_plus K < 1`, `R_plus K < K / 2`, `0 < R_plus' K < R_plus K / K`,
     `R_plus' K < 1 / 2`, strict antitone `K ↦ R_plus K / K` on `(0, ∞)`, and the exact zero-limit
     squeeze `R_plus(K) / K → 1 / 2` as `K → 0⁺`, so `phiPlusSlope r K = 2 K / (r R_plus K)` extends
     continuously and strictly monotonically onto `[0, ∞)` with `phiPlusSlope r 0 = 4 / r`.
   - Proves `phiPlus r K = ∫ s in 0..K, phiPlusSlope r s` is strictly convex on `[0, ∞)`, satisfies
     quadratic coercivity `K² / r ≤ phiPlus r K`, realizes `clrDriftPlus η r c K` as the exact
     mobility-weighted gradient `-(η R_plus K)(phiPlusSlope r K - c)`, has absorbing equilibrium
     `K = 0` for ALL `c`, has `K = 0` as unique constrained minimizer for ALL `c ≤ 4 / r` (including
     `c ≤ 0`), has a unique positive minimizer `K_* ∈ (0, c r / 2)` for ALL `c > 4 / r`, and
     preserves positivity under signed explicit Euler steps whenever `Δt · η · (1/2 + 2/r) < 1`.

2. **Part 2 — Living Legendre–Fenchel Envelope, Nonnegative Relaxation Gap, Derivative-Free Concave
   3D Derrick No-Go & Zero-Parameter Strict Vortex–Skyrmion Binding
   (`living_envelope_derrick_no_go_and_strict_overlap_law`, `root := .mathematics`):**
   - Defines the vacuum-subtracted Legendre–Fenchel envelope `E_clr r s` (`4 < r`), proving exact
     variational optimality (`E_clr r s ≤ bondFreeEnergy r (1 - s) K - e_vac r`, yielding nonnegative
     nonequilibrium relaxation gap `G_K ≥ 0`), `E_clr r 0 = 0`, `0 ≤ E_clr r s ≤ B_bag r`, plateau
     `E_clr r s = B_bag r` for `s ≥ 1 - 4 / r`, strict frozen-tangent dominance `E_clr r s < K_vac r * s`
     for all `s > 0`, global concavity on `[0, ∞)`, `C¹` envelope derivative
     `HasDerivAt (E_clr r) (K_eq r (1 - s)) s` for all `s` (without assuming global `C²` at the
     melting corner `s = 1 - 4 / r`), and strict decrease of `s ↦ E_clr r s / s` on `(0, ∞)`.
   - Proves the **Derivative-Free Concave-Envelope 3D Derrick No-Go Theorem** (`E_clr(λ) ≤ λ E_clr(1)
     < E_clr(1)` for all `λ ∈ (0, 1)` and nontrivial profiles), plus the pointwise virial bound
     `3 E_clr r s - 2 s K_eq r (1 - s) ≥ E_clr r s` (`= 3 B_bag r` in the melted bag).
   - Proves **Frozen Decoupling vs. Zero-Parameter Living Strict Subadditive Overlap Binding**:
     `ΔE_bind^frz ≡ 0` while `E_clr r (w₁ s₁ + w₂ s₂) < E_clr r (w₁ s₁) + E_clr r (w₂ s₂)` for ALL
     `w₁, w₂, s₁, s₂ > 0` (including melted states), plus linear lower domination
     `(E_clr r (2 w₂) / 2) * s₂ ≤ E_clr r (w₁ s₁ + w₂ s₂)` on `s₂ ∈ [0, 2]`.

3. **Part 3 — 4-Derivative Skyrme Virial, Strict Profile-Family Living Mass Reduction, Dual
   Contraction/Expansion Radius Regimes & Corrected Discrete Core-Arrest
   (`living_skyrme_virial_and_variational_mass_law`, `root := .mathematics`):**
   - Proves the frozen Skyrme virial unique minimum `λ_frz = √(E₄ / E₂)`, existence of a finite global
     minimizer `λ_live > 0` of `E_live(λ) = λ³ ∑ E_clr r (s_x / λ²) + E₄ / λ`, and strict
     profile-family mass reduction `E_live(λ_live) < E_frz(λ_frz)`.
   - Proves BOTH conditional radius-shift sign regimes explicitly on the actual `E_clr r`:
     (a) weak-gradient contraction (`∃ s_c ∈ (0, 1 - 4/r), ∀ s ∈ (0, s_c), D_clr r s > K_vac r * s`,
         forcing `deriv E_1_live λ_frz > 0` and contraction `λ < λ_frz`), and
     (b) deep-melted expansion (`∀ s > max (1 - 4/r) (3 B_bag r / K_vac r), D_clr r s = 3 B_bag r <
         K_vac r * s`, forcing `deriv E_1_live λ_frz < 0` and expansion `λ > λ_frz`).
   - Proves the corrected discrete core-arrest torque bounds AND trajectory-level integrated
     displacement corollary for arbitrary mobility `Γ ≥ 0`:
     `‖u(T) - u(0)‖ ≤ Γ * (w * |N| * ε + F_max) * T`.

4. **Part 4 — Polynomial-Extension & `Cl(0,4)` Chordal Bivector Quartics, Constructive Kuhn-Simplex
   Discrete Degree–Energy Bound & Oriented Discrete `U(1)` Vortex Closure
   (`discrete_bivector_admissibility_and_vortex_closure_law`, `root := .mathematics`):**
   - Proves the 3-vector algebraic Bogomol'nyi–Faddeev bound, the exact unit-quaternion polynomial
     extension `skyrmePoly = ‖Im(x† y) × Im(x† z)‖² = 1 - A² - B² - C² + 2 A B C`, its `HasDerivAt`
     ambient gradient, AND its exact sign-flip blindness (`E_4 = 0` on every antipodal checkerboard
     `q_i = ε_i q_0`, establishing insufficiency of `skyrmePoly` alone when polar discrimination is
     required).
   - Proves the exact `Cl(0,4)` chordal bivector Cauchy–Binet identity
     `chordalBivectorPoly x y z = ‖(y - x) ∧ (z - x)‖² = skyrmePoly x y z + 2(1 - A)(1 - B)(1 - C)
     = skyrmePoly x y z + ‖(1 - A) Im(x† z) - (1 - B) Im(x† y)‖² ≥ skyrmePoly x y z`, its exact
     `HasDerivAt` ambient gradient, and an explicit rational antipode-breaking witness.
   - Proves the exact Kuhn-simplex `4 × 4` determinant bound
     `|det [q₀, q₁, q₂, q₃]| ≤ ‖Im(q₁† q₀) × Im(q₁† q₂)‖ · ‖q₃ - q₂‖` for ALL unit quaternions,
     proves constructively on the periodic 3D cubic torus `(ZMod L)³` (`[NeZero L]`) that the 6 Kuhn
     paths per cube hit every positive edge exactly twice and every signed orthogonal corner
     `(-e_a, +e_b)` exactly once (with weight `e₄ / 4` in the 8-octant quartic), and deduces under
     the explicit geometric admissibility hypothesis `12 π² δ⁴ |B| ≤ ∑_T |det M_T|` the discrete
     degree–energy bound `E_2 + E_4 ≥ 6 π² δ⁴ √(κ e₄) |B|` for BOTH `torusOctantSkyrmeE` and
     `torusOctantChordalSkyrmeE` across BOTH Frozen (`κ = w₂ K_vac r`) and Living
     (`κ = E_clr r (2 w₂) / 2 > 0`, including unequilibrated states!).
   - Proves exact oriented discrete `U(1)` cube vortex closure (`∑_{f=1}^6 σ_f w_f = 0`) for any
     antisymmetric wrapped edge difference `dθ(u, v) = -dθ(v, u)`.

5. **Part 5 — Constructive Finite-Graph Coupled `U(1) ⊕ SU(2)` + Skyrme Lyapunov Dissipation &
   Strictly Irreducible Rooted Substrate Bridge (`canonical_living_soliton_substrate_bridge`,
   `.rooted`, `eft_interface_bridged`):**
   - Extends `JointCoherenceAscent` constructively via `HasDerivAt` and finite-hypergraph incidence
     rearrangement (no assumed chain-rule hypothesis!) to any coupled finite-graph `(u, q, K)` +
     quartic (`skyrmePoly` or `chordalBivectorPoly`) trajectory, exporting BOTH the exact
     `HasDerivAt` dissipation identity AND `deriv ≤ 0` alongside `G_K ≥ 0`.
   - Wires ANY Rung-0 `SubstrateSpec S` into a strictly irreducible `LivingSolitonEmergencePackage S`
     (`4` data / `6` proof fields, with `w₂ := 1 - w₁` and `derivedLivingKappa` derived), witnessed
     non-vacuously at `r_lat = 6, w₁ = 1/3` (`w₂ = 2/3`).
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceConvergenceUC
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff

namespace Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0 (R0_lt_one)
open Foundation.Rung0.SettledLattice (R0_lt_half)
open Foundation.Rung0.JointCoherenceConvergenceUC (tendsto_ratio_zero)
open Foundation.Rung0.CliffordMotherPrimitive
  (R_U1 R_SU2 R_U1_eq_R0 R_SU2_pos R_SU2_lt_one R_SU2_lt_half R_SU2_ge_lower_bound)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (R_U1_deriv R_U1_deriv2 R_U1_deriv_bounds hasDerivAt_R_U1_deriv
   R_U1_strict_concave_and_curvature_bounds
   R_SU2_deriv R_SU2_deriv2 R_SU2_deriv_bounds hasDerivAt_R_SU2_deriv
   R_SU2_strict_concave_and_curvature_bounds)
open Filter Topology Set

noncomputable section

/-! ##########################################################################################
    PART 1: UNIFIED `U(1) ⊕ SU(2)` FUNDAMENTAL-TRACE RESPONSE, CONTINUOUS STRICTLY CONVEX
    `JointCoherenceAscent` COST `Φ_⊕(r, K)` & CONSTRAINED EQUILIBRIUM LAW
    ########################################################################################## -/

section UnifiedTraceCostAndEquilibrium

/-- Normalized fundamental block-diagonal `U(1) ⊕ SU(2)` trace alignment
`c_⊕ = (1/3) Re Tr diag(e^{i Δθ}, q_i† q_j) = (c₁ + 2 c₂) / 3`. -/
def blockDiagTraceAlign (c₁ c₂ : ℝ) : ℝ := (c₁ + 2 * c₂) / 3

/-- Exact representation-trace defect rewrite `c_⊕ = 1 - ((1/3)(1 - c₁) + (2/3)(1 - c₂))`. -/
theorem blockDiagTraceAlign_eq_one_sub (c₁ c₂ : ℝ) :
    blockDiagTraceAlign c₁ c₂ = 1 - ((1 / 3 : ℝ) * (1 - c₁) + (2 / 3 : ℝ) * (1 - c₂)) := by
  unfold blockDiagTraceAlign; ring

/-- 4D dot product on `Fin 4 → ℝ` (quaternions `q = (q₀, q₁, q₂, q₃)`). -/
def qdot4 (x y : Fin 4 → ℝ) : ℝ := x 0 * y 0 + x 1 * y 1 + x 2 * y 2 + x 3 * y 3

/-- Quaternion imaginary relative vector `Im(x† y) ∈ ℝ³` (standard Hamilton convention). -/
def qImMul (x y : Fin 4 → ℝ) : Fin 3 → ℝ
  | ⟨0, _⟩ => x 0 * y 1 - x 1 * y 0 - x 2 * y 3 + x 3 * y 2
  | ⟨1, _⟩ => x 0 * y 2 + x 1 * y 3 - x 2 * y 0 - x 3 * y 1
  | ⟨2, _⟩ => x 0 * y 3 - x 1 * y 2 + x 2 * y 1 - x 3 * y 0

/-- Full Hamilton quaternion conjugate product `x† y ∈ ℝ⁴`. -/
def qConjMul (x y : Fin 4 → ℝ) : Fin 4 → ℝ
  | ⟨0, _⟩ => qdot4 x y
  | ⟨1, _⟩ => qImMul x y 0
  | ⟨2, _⟩ => qImMul x y 1
  | ⟨3, _⟩ => qImMul x y 2

/-- Hamilton-compatible `2 × 2` complex `SU(2)` matrix embedding:
`U(q) = [[q₀ + i q₁, q₂ + i q₃], [-q₂ + i q₃, q₀ - i q₁]]`, satisfying `U(x)ᴴ U(y) = U(x† y)`. -/
def su2Mat (q : Fin 4 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  ![![⟨q 0, q 1⟩, ⟨q 2, q 3⟩],
    ![⟨-q 2, q 3⟩, ⟨q 0, -q 1⟩]]

/-- Exact Hamilton multiplication intertwining for `su2Mat`: `U(x)ᴴ * U(y) = U(x† y)`. -/
theorem su2Mat_conjTranspose_mul (x y : Fin 4 → ℝ) :
    (su2Mat x).conjTranspose * su2Mat y = su2Mat (qConjMul x y) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    · apply Complex.ext <;>
        (simp [su2Mat, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two,
          qConjMul, qImMul, qdot4]; ring)

/-- Exact Hamilton-compatible complex `3 × 3` block-diagonal `U(1) ⊕ SU(2)` embedding:
`diag(z, U(q))` with `(1/3) Re Tr diag(z, U(q)) = (Re z + 2 q₀) / 3`. -/
def blockDiagMat (z : ℂ) (q : Fin 4 → ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  ![![z, 0, 0],
    ![0, ⟨q 0, q 1⟩, ⟨q 2, q 3⟩],
    ![0, ⟨-q 2, q 3⟩, ⟨q 0, -q 1⟩]]

/-- Exact Hamilton-compatible block-diagonal intertwining:
`diag(z₁, U(x))ᴴ * diag(z₂, U(y)) = diag(star z₁ * z₂, U(x† y))`. -/
theorem blockDiagMat_conjTranspose_mul (z₁ z₂ : ℂ) (x y : Fin 4 → ℝ) :
    (blockDiagMat z₁ x).conjTranspose * blockDiagMat z₂ y =
      blockDiagMat (star z₁ * z₂) (qConjMul x y) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    · apply Complex.ext <;>
        · simp [blockDiagMat, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_three,
            qConjMul, qImMul, qdot4]
          try ring

theorem blockDiagMat_trace_re (z : ℂ) (q : Fin 4 → ℝ) :
    ((Matrix.trace (blockDiagMat z q)).re) / 3 = blockDiagTraceAlign z.re (q 0) := by
  unfold blockDiagMat blockDiagTraceAlign
  simp [Matrix.trace, Matrix.diag, Fin.sum_univ_three]
  ring

/-- Unified fundamental `U(1) ⊕ SU(2)` Bessel response `R_⊕(K) = (R_{U(1)}(K) + 2 R_{SU(2)}(K)) / 3`,
the exact single-link expectation of `blockDiagTraceAlign` under reference measure `∝ exp[K (c₁ + 2 c₂)]`. -/
def R_plus (K : ℝ) : ℝ := (R_U1 K + 2 * R_SU2 K) / 3

/-- Exact first derivative of `R_plus` on `(0, ∞)`. -/
def R_plus_deriv (K : ℝ) : ℝ := (R_U1_deriv K + 2 * R_SU2_deriv K) / 3

/-- Exact second derivative of `R_plus` on `(0, ∞)`. -/
def R_plus_deriv2 (K : ℝ) : ℝ := (R_U1_deriv2 K + 2 * R_SU2_deriv2 K) / 3

/-- Unified `U(1) ⊕ SU(2)` living `CliffordCLR` drift `η [c R_⊕(K) - 2 K / r]`. -/
def clrDriftPlus (η r c K : ℝ) : ℝ := η * (c * R_plus K - 2 * K / r)

private lemma I1_zero_eq : I1 0 = 0 := by
  unfold I1
  have hpt : ∀ θ : ℝ, Real.exp ((0 : ℝ) * Real.cos θ) * Real.cos θ = Real.cos θ := by
    intro θ; rw [zero_mul, Real.exp_zero, one_mul]
  rw [intervalIntegral.integral_congr fun θ _ => hpt θ,
    intervalIntegral.integral_eq_sub_of_hasDerivAt (fun θ _ => Real.hasDerivAt_sin θ)
      (Real.continuous_cos.intervalIntegrable _ _), Real.sin_pi, Real.sin_zero, sub_self, mul_zero]

lemma R_U1_zero : R_U1 0 = 0 := by
  rw [R_U1_eq_R0]
  unfold R0
  rw [I1_zero_eq, zero_div]

lemma R_SU2_zero : R_SU2 0 = 0 := by
  unfold R_SU2
  have hI10 : In 1 (2 * (0 : ℝ)) = 0 := by
    rw [mul_zero, In_one, I1_zero_eq]
  rw [hI10, div_zero]

theorem R_plus_zero : R_plus 0 = 0 := by
  unfold R_plus; rw [R_U1_zero, R_SU2_zero]; ring

lemma R_U1_pos {K : ℝ} (hK : 0 < K) : 0 < R_U1 K := by
  rw [R_U1_eq_R0]; exact div_pos (I1_pos K hK) (I0_pos K)

lemma R_U1_lt_one {K : ℝ} (_hK : 0 < K) : R_U1 K < 1 := by
  rw [R_U1_eq_R0]; exact R0_lt_one K

lemma R_U1_lt_half {K : ℝ} (hK : 0 < K) : R_U1 K < K / 2 := by
  rw [R_U1_eq_R0]; exact R0_lt_half hK

theorem R_plus_bounds {K : ℝ} (hK : 0 < K) :
    0 < R_plus K ∧ R_plus K < 1 ∧ R_plus K < K / 2 := by
  have h1 := R_U1_pos hK
  have h2 := R_U1_lt_one hK
  have h3 := R_U1_lt_half hK
  have h4 := R_SU2_pos hK
  have h5 := R_SU2_lt_one hK
  have h6 := R_SU2_lt_half hK
  unfold R_plus
  exact ⟨by linarith, by linarith, by linarith⟩

theorem R_plus_deriv_and_curvature_bounds {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_plus (R_plus_deriv K) K ∧
    0 < R_plus_deriv K ∧
    R_plus_deriv K < R_plus K / K ∧
    R_plus_deriv K < 1 / 2 ∧
    HasDerivAt R_plus_deriv (R_plus_deriv2 K) K ∧
    -(5 / 3 : ℝ) < R_plus_deriv2 K ∧
    R_plus_deriv2 K < 0 := by
  obtain ⟨hd1, hpos1, hrat1, hhalf1⟩ := R_U1_deriv_bounds hK
  obtain ⟨hd2, hpos2, hrat2, hhalf2⟩ := R_SU2_deriv_bounds hK
  have hdd1 := hasDerivAt_R_U1_deriv hK
  have hdd2 := hasDerivAt_R_SU2_deriv hK
  obtain ⟨hlo1, hhi1⟩ := R_U1_strict_concave_and_curvature_bounds hK
  obtain ⟨hlo2, hhi2⟩ := R_SU2_strict_concave_and_curvature_bounds hK
  have hd : HasDerivAt R_plus (R_plus_deriv K) K := by
    unfold R_plus R_plus_deriv
    exact (hd1.add (hd2.const_mul 2)).div_const 3
  have hdd : HasDerivAt R_plus_deriv (R_plus_deriv2 K) K := by
    unfold R_plus_deriv R_plus_deriv2
    exact (hdd1.add (hdd2.const_mul 2)).div_const 3
  have hrat : R_plus_deriv K < R_plus K / K := by
    unfold R_plus_deriv R_plus
    rw [R_U1_eq_R0]
    have heq : (R0 K + 2 * R_SU2 K) / 3 / K = (R0 K / K + 2 * (R_SU2 K / K)) / 3 := by ring
    rw [heq]; linarith
  refine ⟨hd, ?_, hrat, ?_, hdd, ?_, ?_⟩
  · unfold R_plus_deriv; linarith
  · unfold R_plus_deriv; linarith
  · unfold R_plus_deriv2; linarith
  · unfold R_plus_deriv2; linarith

theorem R_plus_continuousOn_Ioi : ContinuousOn R_plus (Ioi 0) :=
  fun _K hK => (R_plus_deriv_and_curvature_bounds hK).1.continuousAt.continuousWithinAt

theorem R_plus_div_id_strictAntiOn : StrictAntiOn (fun K => R_plus K / K) (Ioi 0) := by
  apply strictAntiOn_of_deriv_neg (convex_Ioi (0 : ℝ))
  · exact R_plus_continuousOn_Ioi.div continuousOn_id (fun K hK => (mem_Ioi.mp hK).ne')
  · intro K hK
    rw [interior_Ioi] at hK
    obtain ⟨hd, _, hrat, _, _, _, _⟩ := R_plus_deriv_and_curvature_bounds hK
    have hdiv : HasDerivAt (fun t => R_plus t / t)
        ((R_plus_deriv K * K - R_plus K * 1) / K ^ 2) K :=
      hd.div (hasDerivAt_id K) hK.ne'
    rw [hdiv.deriv]
    have hnum : R_plus_deriv K * K - R_plus K * 1 < 0 := by
      have h1 := (lt_div_iff₀ hK).mp hrat
      linarith
    exact div_neg_of_neg_of_pos hnum (sq_pos_of_pos hK)

/-- Exact zero-limit squeeze `R_U1(K) / K → 1/2` as `K → 0⁺`. -/
lemma tendsto_R_U1_div_id_zero : Tendsto (fun K => R_U1 K / K) (𝓝[>] 0) (𝓝 (1 / 2 : ℝ)) := by
  have hinv := Filter.Tendsto.inv₀ tendsto_ratio_zero (by norm_num : (2 : ℝ) ≠ 0)
  have h2 : (2 : ℝ)⁻¹ = 1 / 2 := by norm_num
  rw [h2] at hinv
  refine hinv.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with K _
  rw [R_U1_eq_R0, inv_div]

/-- Exact zero-limit squeeze `R_SU2(K) / K → 1/2` as `K → 0⁺` via `R_SU2_ge_lower_bound` and `R_SU2_lt_half`. -/
lemma tendsto_R_SU2_div_id_zero : Tendsto (fun K => R_SU2 K / K) (𝓝[>] 0) (𝓝 (1 / 2 : ℝ)) := by
  have hlo : Tendsto (fun K : ℝ => (1 / 2 : ℝ) * (1 - 4 * K ^ 2 / 15)) (𝓝[>] 0) (𝓝 (1 / 2 : ℝ)) := by
    have hc : Continuous (fun K : ℝ => (1 / 2 : ℝ) * (1 - 4 * K ^ 2 / 15)) := by fun_prop
    have h0 : (1 / 2 : ℝ) * (1 - 4 * (0 : ℝ) ^ 2 / 15) = 1 / 2 := by norm_num
    have h1 := (hc.continuousAt (x := 0)).tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi (0 : ℝ)))
    rwa [h0] at h1
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo tendsto_const_nhds ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with K hK
    have hKpos : 0 < K := mem_Ioi.mp hK
    rw [le_div_iff₀ hKpos]
    have hgb := R_SU2_ge_lower_bound hKpos
    linarith
  · filter_upwards [self_mem_nhdsWithin] with K hK
    have hKpos : 0 < K := mem_Ioi.mp hK
    rw [div_le_iff₀ hKpos]
    exact le_of_lt (by linarith [R_SU2_lt_half hKpos])

theorem tendsto_R_plus_div_id_zero : Tendsto (fun K => R_plus K / K) (𝓝[>] 0) (𝓝 (1 / 2 : ℝ)) := by
  have h1 := tendsto_R_U1_div_id_zero.add (tendsto_R_SU2_div_id_zero.const_mul 2)
  have h2 := h1.div_const 3
  have hval : ((1 / 2 : ℝ) + 2 * (1 / 2 : ℝ)) / 3 = 1 / 2 := by norm_num
  rw [hval] at h2
  refine h2.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with K _
  unfold R_plus; ring

/-- Continuously extended cost slope `Φ'_⊕(r, K) = 2 K / (r R_⊕(K))` for `K > 0`, `4 / r` for `K ≤ 0`. -/
def phiPlusSlope (r K : ℝ) : ℝ :=
  if 0 < K then 2 * K / (r * R_plus K) else 4 / r

/-- Exact derivative of `phiPlusSlope r` on `(0, ∞)`:
`Φ''_⊕(r, K) = (2 / r) * (R_⊕(K) - K R'_⊕(K)) / R_⊕(K)² > 0`. -/
def phiPlusSlopeDeriv (r K : ℝ) : ℝ :=
  (2 / r) * (R_plus K - K * R_plus_deriv K) / (R_plus K) ^ 2

theorem phiPlusSlope_zero (r : ℝ) : phiPlusSlope r 0 = 4 / r := by
  simp [phiPlusSlope]

theorem phiPlusSlope_pos_eq (r : ℝ) {K : ℝ} (hK : 0 < K) :
    phiPlusSlope r K = 2 * K / (r * R_plus K) := by
  simp [phiPlusSlope, hK]

theorem tendsto_phiPlusSlope_zero {r : ℝ} (hr : 0 < r) :
    Tendsto (fun K => 2 * K / (r * R_plus K)) (𝓝[>] 0) (𝓝 (4 / r)) := by
  have hnum : Tendsto (fun _ : ℝ => (2 / r : ℝ)) (𝓝[>] 0) (𝓝 (2 / r)) := tendsto_const_nhds
  have hdiv := hnum.div tendsto_R_plus_div_id_zero (by norm_num : (1 / 2 : ℝ) ≠ 0)
  have hval : (2 / r) / (1 / 2 : ℝ) = 4 / r := by ring
  rw [hval] at hdiv
  refine hdiv.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with K hK
  have hKpos : 0 < K := mem_Ioi.mp hK
  have hRpos : R_plus K ≠ 0 := (R_plus_bounds hKpos).1.ne'
  simp only [Pi.div_apply]
  field_simp [hr.ne', hKpos.ne', hRpos]

theorem phiPlusSlope_continuousOn {r : ℝ} (hr : 0 < r) :
    ContinuousOn (phiPlusSlope r) (Ici 0) := by
  intro x hx
  rcases (mem_Ici.mp hx).eq_or_lt with rfl | hpos
  · rw [← Ioi_insert, continuousWithinAt_insert_self, ContinuousWithinAt, phiPlusSlope_zero]
    refine (tendsto_phiPlusSlope_zero hr).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with K hK
    rw [phiPlusSlope_pos_eq r (mem_Ioi.mp hK)]
  · have hRcont : ContinuousAt R_plus x :=
      (R_plus_deriv_and_curvature_bounds hpos).1.continuousAt
    have hRne : r * R_plus x ≠ 0 := mul_ne_zero hr.ne' (R_plus_bounds hpos).1.ne'
    have hc : ContinuousAt (fun K => 2 * K / (r * R_plus K)) x :=
      (continuousAt_const.mul continuousAt_id).div (continuousAt_const.mul hRcont) hRne
    have heq : (fun K => 2 * K / (r * R_plus K)) =ᶠ[𝓝 x] phiPlusSlope r := by
      filter_upwards [Ioi_mem_nhds hpos] with K hK
      exact (phiPlusSlope_pos_eq r hK).symm
    exact (hc.congr heq).continuousWithinAt

theorem phiPlusSlope_hasDerivAt {r K : ℝ} (hr : 0 < r) (hK : 0 < K) :
    HasDerivAt (phiPlusSlope r) (phiPlusSlopeDeriv r K) K ∧
    0 < phiPlusSlopeDeriv r K := by
  obtain ⟨hdR, _, hrat, _, _, _, _⟩ := R_plus_deriv_and_curvature_bounds hK
  have hRpos : 0 < R_plus K := (R_plus_bounds hK).1
  have h1 : HasDerivAt (fun t => 2 * t / (r * R_plus t))
      ((2 * (r * R_plus K) - 2 * K * (r * R_plus_deriv K)) / (r * R_plus K) ^ 2) K := by
    have hnum : HasDerivAt (fun t => 2 * t) 2 K := by
      simpa using (hasDerivAt_id K).const_mul 2
    have hden : HasDerivAt (fun t => r * R_plus t) (r * R_plus_deriv K) K :=
      hdR.const_mul r
    exact hnum.div hden (mul_ne_zero hr.ne' hRpos.ne')
  have heq : (fun t => 2 * t / (r * R_plus t)) =ᶠ[𝓝 K] phiPlusSlope r := by
    filter_upwards [Ioi_mem_nhds hK] with t ht
    exact (phiPlusSlope_pos_eq r ht).symm
  have hd : HasDerivAt (phiPlusSlope r) (phiPlusSlopeDeriv r K) K := by
    have h1' := h1.congr_of_eventuallyEq heq.symm
    convert h1' using 1
    unfold phiPlusSlopeDeriv
    field_simp [hr.ne', hRpos.ne']
  have hpos : 0 < phiPlusSlopeDeriv r K := by
    unfold phiPlusSlopeDeriv
    have hnum : 0 < R_plus K - K * R_plus_deriv K := by
      have := (lt_div_iff₀ hK).mp hrat
      linarith
    exact div_pos (mul_pos (div_pos two_pos hr) hnum) (sq_pos_of_pos hRpos)
  exact ⟨hd, hpos⟩

theorem phiPlusSlope_strictMonoOn {r : ℝ} (hr : 0 < r) :
    StrictMonoOn (phiPlusSlope r) (Ici 0) := by
  intro a ha b hb hab
  rcases (mem_Ici.mp ha).eq_or_lt with rfl | hapos
  · rw [phiPlusSlope_zero, phiPlusSlope_pos_eq r hab]
    have hRpos := (R_plus_bounds hab).1
    have hRhalf := (R_plus_bounds hab).2.2
    rw [div_lt_div_iff₀ hr (mul_pos hr hRpos)]
    nlinarith
  · have hbpos : 0 < b := lt_trans hapos hab
    rw [phiPlusSlope_pos_eq r hapos, phiPlusSlope_pos_eq r hbpos]
    have hanti := R_plus_div_id_strictAntiOn hapos hbpos hab
    have hRa := (R_plus_bounds hapos).1
    have hRb := (R_plus_bounds hbpos).1
    have h1 : R_plus b * a < R_plus a * b := by
      have := (div_lt_div_iff₀ hbpos hapos).mp hanti
      linarith
    rw [div_lt_div_iff₀ (mul_pos hr hRa) (mul_pos hr hRb)]
    nlinarith

theorem phiPlusSlope_gt_linear {r K : ℝ} (hr : 0 < r) (hK : 0 < K) :
    2 * K / r < phiPlusSlope r K := by
  rw [phiPlusSlope_pos_eq r hK]
  have hRpos := (R_plus_bounds hK).1
  have hRlt1 := (R_plus_bounds hK).2.1
  rw [div_lt_div_iff₀ hr (mul_pos hr hRpos)]
  have h2Kr : 0 < 2 * K * r := by positivity
  nlinarith

/-- Continuously extended unified `JointCoherenceAscent` convex structure cost
`Φ_⊕(r, K) = ∫₀ᴷ Φ'_⊕(r, s) ds`. -/
def phiPlus (r K : ℝ) : ℝ := ∫ s in (0 : ℝ)..K, phiPlusSlope r s

theorem phiPlus_zero (r : ℝ) : phiPlus r 0 = 0 := by
  simp [phiPlus]

lemma phiPlusSlope_intervalIntegrable {r a b : ℝ} (hr : 0 < r) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    IntervalIntegrable (phiPlusSlope r) MeasureTheory.volume a b := by
  refine ((phiPlusSlope_continuousOn hr).mono ?_).intervalIntegrable
  intro x hx
  rcases Set.mem_uIcc.mp hx with h | h
  · exact le_trans ha h.1
  · exact le_trans hb h.1

theorem phiPlus_sub {r a b : ℝ} (hr : 0 < r) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    phiPlus r b - phiPlus r a = ∫ s in a..b, phiPlusSlope r s := by
  unfold phiPlus
  have h1 := intervalIntegral.integral_add_adjacent_intervals
    (phiPlusSlope_intervalIntegrable hr le_rfl ha)
    (phiPlusSlope_intervalIntegrable hr ha hb)
  linarith

theorem phiPlus_hasDerivAt {r K : ℝ} (hr : 0 < r) (hK : 0 < K) :
    HasDerivAt (phiPlus r) (phiPlusSlope r K) K := by
  have hint := phiPlusSlope_intervalIntegrable hr le_rfl hK.le
  have hcont := phiPlusSlope_continuousOn hr
  have hmeas : StronglyMeasurableAtFilter (phiPlusSlope r) (𝓝 K) MeasureTheory.volume :=
    (hcont.mono Ioi_subset_Ici_self).stronglyMeasurableAtFilter isOpen_Ioi K hK
  have hca : ContinuousAt (phiPlusSlope r) K :=
    (hcont K hK.le).continuousAt (Ici_mem_nhds hK)
  exact intervalIntegral.integral_hasDerivAt_right hint hmeas hca

/-- **Strict Secant Sandwich for `phiPlus`:** for `r > 0` and `0 ≤ a < b`,
`Φ'_⊕(r, a) (b - a) < Φ_⊕(r, b) - Φ_⊕(r, a) < Φ'_⊕(r, b) (b - a)`. -/
theorem phiPlus_strict_secant {r a b : ℝ} (hr : 0 < r) (ha : 0 ≤ a) (hab : a < b) :
    phiPlusSlope r a * (b - a) < phiPlus r b - phiPlus r a ∧
    phiPlus r b - phiPlus r a < phiPlusSlope r b * (b - a) := by
  have hb : 0 ≤ b := le_trans ha hab.le
  rw [phiPlus_sub hr ha hb]
  have hsm := phiPlusSlope_strictMonoOn hr
  have hcont := phiPlusSlope_continuousOn hr
  have hsub : Set.Icc a b ⊆ Ici (0 : ℝ) := fun x hx => le_trans ha hx.1
  have hca : ContinuousOn (phiPlusSlope r) (Icc a b) := hcont.mono hsub
  set m : ℝ := (a + b) / 2
  have ham : a < m := by dsimp [m]; linarith
  have hmb : m < b := by dsimp [m]; linarith
  have hm0 : 0 ≤ m := le_trans ha ham.le
  have hint_ab := phiPlusSlope_intervalIntegrable hr ha hb
  have hint_am := phiPlusSlope_intervalIntegrable hr ha hm0
  have hint_mb := phiPlusSlope_intervalIntegrable hr hm0 hb
  have hsplit := intervalIntegral.integral_add_adjacent_intervals hint_am hint_mb
  constructor
  · have h1 : phiPlusSlope r a * (m - a) ≤ ∫ s in a..m, phiPlusSlope r s := by
      have hc : phiPlusSlope r a * (m - a) = ∫ _ in a..m, phiPlusSlope r a := by
        rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
      rw [hc]
      exact intervalIntegral.integral_mono_on ham.le intervalIntegrable_const hint_am
        (fun s hs => hsm.monotoneOn ha (le_trans ha hs.1) hs.1)
    have h2 : phiPlusSlope r m * (b - m) ≤ ∫ s in m..b, phiPlusSlope r s := by
      have hc : phiPlusSlope r m * (b - m) = ∫ _ in m..b, phiPlusSlope r m := by
        rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
      rw [hc]
      exact intervalIntegral.integral_mono_on hmb.le intervalIntegrable_const hint_mb
        (fun s hs => hsm.monotoneOn hm0 (le_trans hm0 hs.1) hs.1)
    have hlt : phiPlusSlope r a < phiPlusSlope r m := hsm ha hm0 ham
    nlinarith [hsplit]
  · have h1 : ∫ s in a..m, phiPlusSlope r s ≤ phiPlusSlope r m * (m - a) := by
      have hc : phiPlusSlope r m * (m - a) = ∫ _ in a..m, phiPlusSlope r m := by
        rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
      rw [hc]
      exact intervalIntegral.integral_mono_on ham.le hint_am intervalIntegrable_const
        (fun s hs => hsm.monotoneOn (le_trans ha hs.1) hm0 hs.2)
    have h2 : ∫ s in m..b, phiPlusSlope r s ≤ phiPlusSlope r b * (b - m) := by
      have hc : phiPlusSlope r b * (b - m) = ∫ _ in m..b, phiPlusSlope r b := by
        rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
      rw [hc]
      exact intervalIntegral.integral_mono_on hmb.le hint_mb intervalIntegrable_const
        (fun s hs => hsm.monotoneOn (le_trans hm0 hs.1) hb hs.2)
    have hlt : phiPlusSlope r m < phiPlusSlope r b := hsm hm0 hb hmb
    nlinarith [hsplit]

theorem phiPlus_strictConvexOn {r : ℝ} (hr : 0 < r) :
    StrictConvexOn ℝ (Ici 0) (phiPlus r) := by
  refine ⟨convex_Ici 0, ?_⟩
  intro x hx y hy hxy a b ha hb hab
  have h1 : ∀ u v : ℝ, 0 ≤ u → 0 ≤ v → u < v →
      ∀ p q : ℝ, 0 < p → 0 < q → p + q = 1 →
      phiPlus r (p * u + q * v) < p * phiPlus r u + q * phiPlus r v := by
    intro u v hu hv huv p q hp hq hpq
    set m : ℝ := p * u + q * v
    have hum : u < m := by nlinarith
    have hmv : m < v := by nlinarith
    have hm : 0 ≤ m := le_trans hu hum.le
    have hleft := (phiPlus_strict_secant hr hu hum).2
    have hright := (phiPlus_strict_secant hr hm hmv).1
    have hma : m - u = q * (v - u) := by
      calc m - u = p * u + q * v - (p + q) * u := by rw [hpq]; ring
        _ = q * (v - u) := by ring
    have hbm : v - m = p * (v - u) := by
      calc v - m = (p + q) * v - (p * u + q * v) := by rw [hpq]; ring
        _ = p * (v - u) := by ring
    have hc1 : p * (phiPlus r m - phiPlus r u) < p * (phiPlusSlope r m * (m - u)) :=
      mul_lt_mul_of_pos_left hleft hp
    have hc2 : q * (phiPlusSlope r m * (v - m)) < q * (phiPlus r v - phiPlus r m) :=
      mul_lt_mul_of_pos_left hright hq
    have hlin : p * (phiPlusSlope r m * (m - u)) = q * (phiPlusSlope r m * (v - m)) := by
      rw [hma, hbm]; ring
    have hsum_lin : p * (phiPlus r m - phiPlus r u) < q * (phiPlus r v - phiPlus r m) := by
      linarith
    have hqp : (p + q) * phiPlus r m = phiPlus r m := by rw [hpq, one_mul]
    nlinarith
  rcases lt_or_gt_of_ne hxy with hlt | hgt
  · simpa [smul_eq_mul] using h1 x y hx hy hlt a b ha hb hab
  · have := h1 y x hy hx hgt b a hb ha (by linarith)
    simpa [smul_eq_mul, add_comm] using this

/-- **Quadratic Coercivity Lower Bound:** `K² / r ≤ Φ_⊕(r, K)` for all `r > 0, K ≥ 0`. -/
theorem phiPlus_coercive {r K : ℝ} (hr : 0 < r) (hK : 0 ≤ K) :
    K ^ 2 / r ≤ phiPlus r K := by
  unfold phiPlus
  have hlin : ∫ s in (0 : ℝ)..K, (2 * s / r) = K ^ 2 / r := by
    have hd : ∀ s ∈ Set.uIcc (0 : ℝ) K, HasDerivAt (fun t => t ^ 2 / r) (2 * s / r) s := by
      intro s _
      have := ((hasDerivAt_pow 2 s).div_const r)
      convert this using 1; ring
    have hc : IntervalIntegrable (fun s => 2 * s / r) MeasureTheory.volume 0 K :=
      (by fun_prop : Continuous fun s => 2 * s / r).intervalIntegrable _ _
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hc]
    ring
  rw [← hlin]
  refine intervalIntegral.integral_mono_on hK
    ((by fun_prop : Continuous fun s => 2 * s / r).intervalIntegrable _ _)
    (phiPlusSlope_intervalIntegrable hr le_rfl hK) ?_
  intro s hs
  rcases hs.1.eq_or_lt with h0 | hspos
  · rw [← h0, phiPlusSlope_zero]; simp only [mul_zero, zero_div]; positivity
  · exact le_of_lt (phiPlusSlope_gt_linear hr hspos)

/-- **Exact `JointCoherenceAscent` Mobility Form:** on `K > 0`,
`clrDriftPlus η r c K = -(η R_⊕(K)) * (Φ'_⊕(r, K) - c)`. -/
theorem clrDriftPlus_eq_mobility_form (η r c : ℝ) {K : ℝ} (hK : 0 < K) (hr : r ≠ 0) :
    clrDriftPlus η r c K = -(η * R_plus K) * (phiPlusSlope r K - c) := by
  have hR : R_plus K ≠ 0 := (R_plus_bounds hK).1.ne'
  unfold clrDriftPlus
  rw [phiPlusSlope_pos_eq r hK]
  field_simp [hr, hR]
  ring

/-- **Absorbing Zero Equilibrium for ALL Alignments `c`:** `clrDriftPlus η r c 0 = 0`. -/
theorem clrDriftPlus_zero (η r c : ℝ) : clrDriftPlus η r c 0 = 0 := by
  unfold clrDriftPlus; rw [R_plus_zero]; ring

/-- Per-bond unified `JointCoherenceAscent` free energy `V(r, c, K) = Φ_⊕(r, K) - c K`. -/
def bondFreeEnergy (r c K : ℝ) : ℝ := phiPlus r K - c * K

theorem bondFreeEnergy_zero (r c : ℝ) : bondFreeEnergy r c 0 = 0 := by
  unfold bondFreeEnergy; rw [phiPlus_zero]; ring

/-- **Subcritical & Negative Alignment (`c ≤ 4/r`):** `K = 0` is the STRICT UNIQUE constrained
minimizer of `bondFreeEnergy r c` on `[0, ∞)` and `clrDriftPlus η r c K < 0` for all `K > 0`. -/
theorem subcritical_unique_zero_min {r c : ℝ} (hr : 0 < r) (hc : c ≤ 4 / r) :
    (∀ K : ℝ, 0 < K → bondFreeEnergy r c 0 < bondFreeEnergy r c K) ∧
    (∀ η K : ℝ, 0 < η → 0 < K → clrDriftPlus η r c K < 0) := by
  constructor
  · intro K hK
    rw [bondFreeEnergy_zero]
    unfold bondFreeEnergy
    have hsec := (phiPlus_strict_secant hr (le_rfl : (0 : ℝ) ≤ 0) hK).1
    rw [phiPlus_zero, phiPlusSlope_zero, sub_zero] at hsec
    nlinarith
  · intro η K hη hK
    rw [clrDriftPlus_eq_mobility_form η r c hK hr.ne']
    have hgt : 4 / r < phiPlusSlope r K := by
      rw [← phiPlusSlope_zero r]
      exact phiPlusSlope_strictMonoOn hr Set.self_mem_Ici hK.le hK
    have hmob : 0 < η * R_plus K := mul_pos hη (R_plus_bounds hK).1
    nlinarith

/-- **Supercritical Unique Positive Equilibrium (`4/r < c`):** unique `K_* ∈ (0, c r / 2)` solving
`Φ'_⊕(r, K_*) = c` and `clrDriftPlus η r c K_* = 0`, strictly minimizing `bondFreeEnergy r c` on `[0, ∞)`. -/
theorem supercritical_existsUnique_min {r c : ℝ} (hr : 0 < r) (hc : 4 / r < c) :
    ∃! Kstar : ℝ, 0 < Kstar ∧ phiPlusSlope r Kstar = c ∧
      Kstar < c * r / 2 ∧
      (∀ η : ℝ, clrDriftPlus η r c Kstar = 0) ∧
      (∀ K : ℝ, 0 ≤ K → K ≠ Kstar → bondFreeEnergy r c Kstar < bondFreeEnergy r c K) ∧
      bondFreeEnergy r c Kstar < 0 := by
  have hcpos : 0 < c := lt_trans (div_pos (by norm_num) hr) hc
  set B : ℝ := c * r / 2
  have hBpos : 0 < B := by positivity
  have h0 : phiPlusSlope r 0 < c := by rw [phiPlusSlope_zero]; exact hc
  have hB : c < phiPlusSlope r B := by
    have hgt := phiPlusSlope_gt_linear hr hBpos
    have hlin : 2 * B / r = c := by unfold B; field_simp [hr.ne']
    linarith
  have hcont : ContinuousOn (phiPlusSlope r) (Icc 0 B) :=
    (phiPlusSlope_continuousOn hr).mono (fun x hx => hx.1)
  have hmem : c ∈ Icc (phiPlusSlope r 0) (phiPlusSlope r B) := ⟨h0.le, hB.le⟩
  obtain ⟨Kstar, hKmem, hKeq⟩ := intermediate_value_Icc hBpos.le hcont hmem
  have hKpos : 0 < Kstar := by
    rcases hKmem.1.eq_or_lt with h | h
    · exfalso; rw [← h, phiPlusSlope_zero] at hKeq; linarith
    · exact h
  have hKltB : Kstar < B := by
    rcases hKmem.2.eq_or_lt with h | h
    · exfalso; rw [h] at hKeq; linarith
    · exact h
  have hmin : ∀ K : ℝ, 0 ≤ K → K ≠ Kstar → bondFreeEnergy r c Kstar < bondFreeEnergy r c K := by
    intro K hK hne
    unfold bondFreeEnergy
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hsec := (phiPlus_strict_secant hr hK hlt).2
      rw [hKeq] at hsec; linarith
    · have hsec := (phiPlus_strict_secant hr hKpos.le hgt).1
      rw [hKeq] at hsec; linarith
  have hneg : bondFreeEnergy r c Kstar < 0 := by
    rw [← bondFreeEnergy_zero r c]
    exact hmin 0 le_rfl hKpos.ne'.symm
  refine ⟨Kstar, ⟨hKpos, hKeq, hKltB, ?_, hmin, hneg⟩, ?_⟩
  · intro η
    rw [clrDriftPlus_eq_mobility_form η r c hKpos hr.ne', hKeq, sub_self, mul_zero]
  · intro K' ⟨hK'pos, hK'eq, _, _, _, _⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have := phiPlusSlope_strictMonoOn hr hK'pos.le hKpos.le hlt; linarith
    · have := phiPlusSlope_strictMonoOn hr hKpos.le hK'pos.le hgt; linarith

/-- **Signed-Alignment Explicit Euler Positivity Law (for Random Haar Soup):**
for ANY alignment `c ∈ [-1, 1]` and `Δt, η, r, K > 0`, if `Δt * η * (1/2 + 2/r) < 1`
then `K + Δt * clrDriftPlus η r c K > 0`. -/
theorem signed_euler_positivity {η r c dt K : ℝ}
    (hη : 0 < η) (_hr : 0 < r) (hdt : 0 < dt) (hK : 0 < K)
    (hc : -1 ≤ c ∧ c ≤ 1) (hstep : dt * η * (1 / 2 + 2 / r) < 1) :
    0 < K + dt * clrDriftPlus η r c K := by
  have hRpos := (R_plus_bounds hK).1
  have hRhalf := (R_plus_bounds hK).2.2
  have hcR : -(K / 2) < c * R_plus K := by nlinarith
  have hdrift : -(η * (1 / 2 + 2 / r)) * K < clrDriftPlus η r c K := by
    unfold clrDriftPlus
    have h1 : -(1 / 2 + 2 / r) * K < c * R_plus K - 2 * K / r := by
      have : (1 / 2 + 2 / r) * K = K / 2 + 2 * K / r := by ring
      linarith
    nlinarith
  have h2 : dt * (-(η * (1 / 2 + 2 / r)) * K) < dt * clrDriftPlus η r c K :=
    mul_lt_mul_of_pos_left hdrift hdt
  have h3 : dt * (-(η * (1 / 2 + 2 / r)) * K) = -(dt * η * (1 / 2 + 2 / r)) * K := by ring
  nlinarith

/-- **PART 1 HEADLINE THEOREM (`unified_trace_clr_cost_and_equilibrium_law`):**
exports all Part-1 unified `U(1) ⊕ SU(2)` trace, continuous strictly convex `Φ_⊕(r, K)` cost,
constrained minimization, absorbing-zero, and signed-alignment Euler positivity laws directly. -/
theorem unified_trace_clr_cost_and_equilibrium_law :
    (∀ (z₁ z₂ : ℂ) (x y : Fin 4 → ℝ),
      (su2Mat x).conjTranspose * su2Mat y = su2Mat (qConjMul x y) ∧
      (blockDiagMat z₁ x).conjTranspose * blockDiagMat z₂ y = blockDiagMat (star z₁ * z₂) (qConjMul x y) ∧
      (Matrix.trace (blockDiagMat z₁ x)).re / 3 = blockDiagTraceAlign z₁.re (x 0) ∧
      blockDiagTraceAlign z₁.re (x 0) = 1 - ((1 / 3 : ℝ) * (1 - z₁.re) + (2 / 3 : ℝ) * (1 - x 0))) ∧
    (R_plus 0 = 0 ∧
      (∀ K : ℝ, 0 < K →
        0 < R_plus K ∧ R_plus K < 1 ∧ R_plus K < K / 2 ∧
        HasDerivAt R_plus (R_plus_deriv K) K ∧
        0 < R_plus_deriv K ∧ R_plus_deriv K < R_plus K / K ∧ R_plus_deriv K < 1 / 2 ∧
        HasDerivAt R_plus_deriv (R_plus_deriv2 K) K ∧ -(5 / 3 : ℝ) < R_plus_deriv2 K ∧ R_plus_deriv2 K < 0) ∧
      Tendsto (fun K => R_plus K / K) (𝓝[>] 0) (𝓝 (1 / 2 : ℝ))) ∧
    (∀ r : ℝ, 0 < r →
      ContinuousOn (phiPlusSlope r) (Ici 0) ∧
      StrictMonoOn (phiPlusSlope r) (Ici 0) ∧
      phiPlusSlope r 0 = 4 / r ∧
      StrictConvexOn ℝ (Ici 0) (phiPlus r) ∧
      (∀ K : ℝ, 0 ≤ K → K ^ 2 / r ≤ phiPlus r K) ∧
      (∀ η c K : ℝ, 0 < K → clrDriftPlus η r c K = -(η * R_plus K) * (phiPlusSlope r K - c)) ∧
      (∀ η c : ℝ, clrDriftPlus η r c 0 = 0)) ∧
    (∀ r c : ℝ, 0 < r → c ≤ 4 / r →
      (∀ K : ℝ, 0 < K → bondFreeEnergy r c 0 < bondFreeEnergy r c K) ∧
      (∀ η K : ℝ, 0 < η → 0 < K → clrDriftPlus η r c K < 0)) ∧
    (∀ r c : ℝ, 0 < r → 4 / r < c →
      ∃! Kstar : ℝ, 0 < Kstar ∧ phiPlusSlope r Kstar = c ∧ Kstar < c * r / 2 ∧
        (∀ η : ℝ, clrDriftPlus η r c Kstar = 0) ∧
        (∀ K : ℝ, 0 ≤ K → K ≠ Kstar → bondFreeEnergy r c Kstar < bondFreeEnergy r c K) ∧
        bondFreeEnergy r c Kstar < 0) ∧
    (∀ η r c dt K : ℝ, 0 < η → 0 < r → 0 < dt → 0 < K →
      -1 ≤ c → c ≤ 1 → dt * η * (1 / 2 + 2 / r) < 1 →
      0 < K + dt * clrDriftPlus η r c K) := by
  refine ⟨fun z₁ z₂ x y => ⟨su2Mat_conjTranspose_mul x y,
      blockDiagMat_conjTranspose_mul z₁ z₂ x y,
      blockDiagMat_trace_re z₁ x, blockDiagTraceAlign_eq_one_sub z₁.re (x 0)⟩,
    ⟨R_plus_zero, fun K hK => ?_, tendsto_R_plus_div_id_zero⟩,
    fun r hr => ⟨phiPlusSlope_continuousOn hr, phiPlusSlope_strictMonoOn hr, phiPlusSlope_zero r,
      phiPlus_strictConvexOn hr, fun K hK => phiPlus_coercive hr hK,
      fun η c K hK => clrDriftPlus_eq_mobility_form η r c hK hr.ne',
      fun η c => clrDriftPlus_zero η r c⟩,
    fun r c hr hc => subcritical_unique_zero_min hr hc,
    fun r c hr hc => supercritical_existsUnique_min hr hc,
    fun η r c dt K hη hr hdt hK hc1 hc2 hstep =>
      signed_euler_positivity hη hr hdt hK ⟨hc1, hc2⟩ hstep⟩
  obtain ⟨h1, h2, h3⟩ := R_plus_bounds hK
  obtain ⟨h4, h5, h6, h7, h8, h9, h10⟩ := R_plus_deriv_and_curvature_bounds hK
  exact ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩

end UnifiedTraceCostAndEquilibrium

/-! ##########################################################################################
    PART 2: LIVING LEGENDRE–FENCHEL ENVELOPE `E_clr`, RELAXATION GAP `G_K ≥ 0`,
    DERIVATIVE-FREE CONCAVE 3D DERRICK NO-GO & ZERO-PARAMETER STRICT OVERLAP BINDING
    ########################################################################################## -/

section LivingEnvelopeDerrickAndOverlapBinding

/-- Constrained equilibrium coupling `K_eq r c ≥ 0`: unique positive solution of
`Φ'_⊕(r, K) = c` when `0 < r` and `4 / r < c`, and `0` otherwise. -/
def K_eq (r c : ℝ) : ℝ :=
  if h : 0 < r ∧ 4 / r < c then
    Classical.choose (supercritical_existsUnique_min h.1 h.2).exists
  else 0

theorem K_eq_spec {r c : ℝ} (hr : 0 < r) (hc : 4 / r < c) :
    0 < K_eq r c ∧ phiPlusSlope r (K_eq r c) = c ∧
    K_eq r c < c * r / 2 ∧
    (∀ η : ℝ, clrDriftPlus η r c (K_eq r c) = 0) ∧
    (∀ K : ℝ, 0 ≤ K → K ≠ K_eq r c → bondFreeEnergy r c (K_eq r c) < bondFreeEnergy r c K) ∧
    bondFreeEnergy r c (K_eq r c) < 0 := by
  have h : 0 < r ∧ 4 / r < c := ⟨hr, hc⟩
  unfold K_eq
  rw [dif_pos h]
  exact Classical.choose_spec (supercritical_existsUnique_min hr hc).exists

theorem K_eq_of_le {r c : ℝ} (hc : c ≤ 4 / r) : K_eq r c = 0 := by
  unfold K_eq
  rw [dif_neg (fun h => not_lt_of_ge hc h.2)]

theorem K_eq_nonneg (r c : ℝ) : 0 ≤ K_eq r c := by
  by_cases h : 0 < r ∧ 4 / r < c
  · exact (K_eq_spec h.1 h.2).1.le
  · unfold K_eq; rw [dif_neg h]

theorem K_eq_eq_of_slope {r c K : ℝ} (hr : 0 < r) (hK : 0 < K) (heq : phiPlusSlope r K = c) :
    K_eq r c = K := by
  have hc : 4 / r < c := by
    rw [← heq, ← phiPlusSlope_zero r]
    exact phiPlusSlope_strictMonoOn hr Set.self_mem_Ici hK.le hK
  have hspec := K_eq_spec hr hc
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have := phiPlusSlope_strictMonoOn hr hspec.1.le hK.le hlt; linarith [hspec.2.1]
  · have := phiPlusSlope_strictMonoOn hr hK.le hspec.1.le hgt; linarith [hspec.2.1]

theorem K_eq_strictMonoOn {r : ℝ} (hr : 0 < r) :
    StrictMonoOn (K_eq r) (Ici (4 / r)) := by
  intro c₁ hc₁ c₂ hc₂ hlt
  have hc₂' : 4 / r < c₂ := lt_of_le_of_lt hc₁ hlt
  have h2 := K_eq_spec hr hc₂'
  rcases (mem_Ici.mp hc₁).eq_or_lt with rfl | hc₁'
  · rw [K_eq_of_le le_rfl]; exact h2.1
  · have h1 := K_eq_spec hr hc₁'
    by_contra hge
    push Not at hge
    have hsm := (phiPlusSlope_strictMonoOn hr).monotoneOn h2.1.le h1.1.le hge
    rw [h1.2.1, h2.2.1] at hsm
    linarith

theorem K_eq_monotone {r : ℝ} (hr : 0 < r) : Monotone (K_eq r) := by
  intro c₁ c₂ hle
  by_cases h1 : 4 / r < c₁
  · exact (K_eq_strictMonoOn hr).monotoneOn h1.le (lt_of_lt_of_le h1 hle).le hle
  · rw [K_eq_of_le (not_lt.mp h1)]; exact K_eq_nonneg r c₂

theorem K_eq_continuous {r : ℝ} (hr : 0 < r) : Continuous (K_eq r) := by
  rw [Metric.continuous_iff]
  intro c₀ ε hε
  by_cases hlt : c₀ < 4 / r
  · refine ⟨4 / r - c₀, by linarith, fun c hc => ?_⟩
    rw [Real.dist_eq] at hc ⊢
    have hc1 : c ≤ 4 / r := by linarith [(abs_lt.mp hc).2]
    rw [K_eq_of_le hc1, K_eq_of_le hlt.le, sub_self, abs_zero]
    exact hε
  · push Not at hlt
    set K₀ : ℝ := K_eq r c₀
    have hK₀ : 0 ≤ K₀ := K_eq_nonneg r c₀
    have hslope_K₀ : phiPlusSlope r K₀ = c₀ := by
      rcases hlt.eq_or_lt with rfl | hgt
      · simp [K₀, K_eq_of_le le_rfl, phiPlusSlope_zero]
      · exact (K_eq_spec hr hgt).2.1
    set c_hi : ℝ := phiPlusSlope r (K₀ + ε / 2)
    have hK_eps_pos : 0 < K₀ + ε / 2 := by linarith
    have hchi : c₀ < c_hi := by
      rw [← hslope_K₀]
      exact phiPlusSlope_strictMonoOn hr hK₀ hK_eps_pos.le (by linarith)
    have hK_hi : K_eq r c_hi = K₀ + ε / 2 :=
      K_eq_eq_of_slope hr hK_eps_pos rfl
    rcases hlt.eq_or_lt with rfl | hgt
    · refine ⟨c_hi - 4 / r, by linarith, fun c hc => ?_⟩
      rw [Real.dist_eq] at hc ⊢
      have hc_le : c ≤ c_hi := by linarith [(abs_lt.mp hc).2]
      have hK_le : K_eq r c ≤ K₀ + ε / 2 := by
        rw [← hK_hi]; exact K_eq_monotone hr hc_le
      have hK₀_zero : K₀ = 0 := K_eq_of_le le_rfl
      have hKn : 0 ≤ K_eq r c := K_eq_nonneg r c
      rw [abs_lt]; constructor <;> linarith
    · have hK₀_pos : 0 < K₀ := (K_eq_spec hr hgt).1
      set dK : ℝ := min (ε / 2) (K₀ / 2)
      have hdK : 0 < dK := lt_min (by linarith) (by linarith)
      have hKlo_pos : 0 < K₀ - dK := by linarith [min_le_right (ε / 2) (K₀ / 2)]
      set c_lo : ℝ := phiPlusSlope r (K₀ - dK)
      have hclo : c_lo < c₀ := by
        rw [← hslope_K₀]
        exact phiPlusSlope_strictMonoOn hr hKlo_pos.le hK₀ (by linarith)
      have hK_lo : K_eq r c_lo = K₀ - dK :=
        K_eq_eq_of_slope hr hKlo_pos rfl
      refine ⟨min (c_hi - c₀) (c₀ - c_lo), lt_min (by linarith) (by linarith), fun c hc => ?_⟩
      rw [Real.dist_eq] at hc ⊢
      have hclo_le : c_lo ≤ c := by linarith [(abs_lt.mp hc).1, min_le_right (c_hi - c₀) (c₀ - c_lo)]
      have hchi_le : c ≤ c_hi := by linarith [(abs_lt.mp hc).2, min_le_left (c_hi - c₀) (c₀ - c_lo)]
      have h1 : K₀ - dK ≤ K_eq r c := by rw [← hK_lo]; exact K_eq_monotone hr hclo_le
      have h2 : K_eq r c ≤ K₀ + ε / 2 := by rw [← hK_hi]; exact K_eq_monotone hr hchi_le
      have hdK_le : dK ≤ ε / 2 := min_le_left _ _
      rw [abs_lt]; constructor <;> linarith

/-- Vacuum coupling `K_vac r := K_eq r 1` (`4 < r`). -/
def K_vac (r : ℝ) : ℝ := K_eq r 1

/-- Vacuum free energy `e_vac r := bondFreeEnergy r 1 (K_vac r) < 0`. -/
def e_vac (r : ℝ) : ℝ := bondFreeEnergy r 1 (K_vac r)

/-- Core-bag melting defect threshold `s_melt r := 1 - 4 / r`. -/
def s_melt (r : ℝ) : ℝ := 1 - 4 / r

/-- Constant core-bag energy plateau `B_bag r := -e_vac r > 0`. -/
def B_bag (r : ℝ) : ℝ := -e_vac r

/-- **Vacuum-Subtracted Living `CliffordCLR` Legendre–Fenchel Envelope:**
`E_clr r s = min_{K ≥ 0} [Φ_⊕(r, K) - (1 - s) K] - e_vac r`. -/
def E_clr (r s : ℝ) : ℝ := bondFreeEnergy r (1 - s) (K_eq r (1 - s)) - e_vac r

/-- Nonequilibrium coupling relaxation gap `G_K(r, s, K) := (V(r, 1-s, K) - e_vac r) - E_clr r s`. -/
def relaxationGap (r s K : ℝ) : ℝ := (bondFreeEnergy r (1 - s) K - e_vac r) - E_clr r s

lemma four_div_lt_one {r : ℝ} (hr : 4 < r) : 4 / r < 1 := by
  rw [div_lt_one (by linarith)]; exact hr

theorem K_vac_pos {r : ℝ} (hr : 4 < r) : 0 < K_vac r :=
  (K_eq_spec (by linarith) (four_div_lt_one hr)).1

theorem B_bag_pos {r : ℝ} (hr : 4 < r) : 0 < B_bag r := by
  unfold B_bag e_vac K_vac
  linarith [(K_eq_spec (by linarith) (four_div_lt_one hr)).2.2.2.2.2]

theorem s_melt_pos {r : ℝ} (hr : 4 < r) : 0 < s_melt r := by
  unfold s_melt; linarith [four_div_lt_one hr]

/-- **Exact Variational Optimality & Nonnegative Relaxation Gap `G_K ≥ 0`:** -/
theorem E_clr_le_bondFreeEnergy {r : ℝ} (hr : 0 < r) (s : ℝ) {K : ℝ} (hK : 0 ≤ K) :
    E_clr r s ≤ bondFreeEnergy r (1 - s) K - e_vac r ∧
    0 ≤ relaxationGap r s K := by
  have hle : bondFreeEnergy r (1 - s) (K_eq r (1 - s)) ≤ bondFreeEnergy r (1 - s) K := by
    by_cases h : 4 / r < 1 - s
    · by_cases heq : K = K_eq r (1 - s)
      · rw [heq]
      · exact le_of_lt ((K_eq_spec hr h).2.2.2.2.1 K hK heq)
    · rw [K_eq_of_le (not_lt.mp h)]
      rcases hK.eq_or_lt with rfl | hKpos
      · exact le_rfl
      · exact le_of_lt ((subcritical_unique_zero_min hr (not_lt.mp h)).1 K hKpos)
  unfold E_clr relaxationGap
  exact ⟨sub_le_sub_right hle _, sub_nonneg.mpr (sub_le_sub_right hle _)⟩

theorem E_clr_lt_bondFreeEnergy_of_ne {r : ℝ} (hr : 0 < r) (s : ℝ) {K : ℝ}
    (hK : 0 ≤ K) (hne : K ≠ K_eq r (1 - s)) :
    E_clr r s < bondFreeEnergy r (1 - s) K - e_vac r := by
  have hlt : bondFreeEnergy r (1 - s) (K_eq r (1 - s)) < bondFreeEnergy r (1 - s) K := by
    by_cases h : 4 / r < 1 - s
    · exact (K_eq_spec hr h).2.2.2.2.1 K hK hne
    · rw [K_eq_of_le (not_lt.mp h)] at hne ⊢
      have hKpos : 0 < K := lt_of_le_of_ne hK hne.symm
      exact (subcritical_unique_zero_min hr (not_lt.mp h)).1 K hKpos
  unfold E_clr; linarith

theorem E_clr_zero (r : ℝ) : E_clr r 0 = 0 := by
  unfold E_clr e_vac K_vac; simp

theorem E_clr_plateau {r s : ℝ} (hs : s_melt r ≤ s) : E_clr r s = B_bag r := by
  have hc : 1 - s ≤ 4 / r := by unfold s_melt at hs; linarith
  unfold E_clr B_bag
  rw [K_eq_of_le hc, bondFreeEnergy_zero]; ring

/-- **Exact Variational Secant Sandwich for `E_clr`:** -/
theorem E_clr_secant_bounds {r : ℝ} (hr : 0 < r) (s₁ s₂ : ℝ) :
    K_eq r (1 - s₂) * (s₂ - s₁) ≤ E_clr r s₂ - E_clr r s₁ ∧
    E_clr r s₂ - E_clr r s₁ ≤ K_eq r (1 - s₁) * (s₂ - s₁) := by
  have h1 := (E_clr_le_bondFreeEnergy hr s₁ (K_eq_nonneg r (1 - s₂))).1
  have h2 := (E_clr_le_bondFreeEnergy hr s₂ (K_eq_nonneg r (1 - s₁))).1
  have hid1 : bondFreeEnergy r (1 - s₁) (K_eq r (1 - s₂)) - e_vac r =
      E_clr r s₂ - K_eq r (1 - s₂) * (s₂ - s₁) := by
    unfold E_clr bondFreeEnergy; ring
  have hid2 : bondFreeEnergy r (1 - s₂) (K_eq r (1 - s₁)) - e_vac r =
      E_clr r s₁ + K_eq r (1 - s₁) * (s₂ - s₁) := by
    unfold E_clr bondFreeEnergy; ring
  exact ⟨by linarith, by linarith⟩

/-- **Global `C¹` Envelope Derivative `HasDerivAt (E_clr r) (K_eq r (1 - s)) s` for ALL `s : ℝ`:**
holds even right across the melting corner `s = 1 - 4 / r` (with zero false global `C²` claim!). -/
theorem E_clr_hasDerivAt {r : ℝ} (hr : 0 < r) (s : ℝ) :
    HasDerivAt (E_clr r) (K_eq r (1 - s)) s := by
  rw [hasDerivAt_iff_tendsto_slope]
  have hKcont : Tendsto (fun t => K_eq r (1 - t)) (𝓝[≠] s) (𝓝 (K_eq r (1 - s))) := by
    have hc : Continuous (fun t => K_eq r (1 - t)) :=
      (K_eq_continuous hr).comp (continuous_const.sub continuous_id)
    exact hc.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    (by simpa using (tendsto_const_nhds (x := K_eq r (1 - s))).min hKcont)
    (by simpa using (tendsto_const_nhds (x := K_eq r (1 - s))).max hKcont) ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with t ht
    have hne : t ≠ s := mem_compl_singleton_iff.mp ht
    rw [slope_def_field]
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hsec := E_clr_secant_bounds hr t s
      have hpos : 0 < s - t := by linarith
      have hdiv : K_eq r (1 - s) ≤ (E_clr r s - E_clr r t) / (s - t) :=
        (le_div_iff₀ hpos).mpr (by linarith [hsec.1])
      have hrew : (E_clr r t - E_clr r s) / (t - s) = (E_clr r s - E_clr r t) / (s - t) := by
        field_simp [sub_ne_zero.mpr hne, sub_ne_zero.mpr hne.symm]; ring
      rw [hrew]
      exact le_trans (min_le_left _ _) hdiv
    · have hsec := E_clr_secant_bounds hr s t
      have hpos : 0 < t - s := by linarith
      have hdiv : K_eq r (1 - t) ≤ (E_clr r t - E_clr r s) / (t - s) :=
        (le_div_iff₀ hpos).mpr (by linarith [hsec.1])
      exact le_trans (min_le_right _ _) hdiv
  · filter_upwards [self_mem_nhdsWithin] with t ht
    have hne : t ≠ s := mem_compl_singleton_iff.mp ht
    rw [slope_def_field]
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hsec := E_clr_secant_bounds hr t s
      have hpos : 0 < s - t := by linarith
      have hdiv : (E_clr r s - E_clr r t) / (s - t) ≤ K_eq r (1 - t) :=
        (div_le_iff₀ hpos).mpr (by linarith [hsec.2])
      have hrew : (E_clr r t - E_clr r s) / (t - s) = (E_clr r s - E_clr r t) / (s - t) := by
        field_simp [sub_ne_zero.mpr hne, sub_ne_zero.mpr hne.symm]; ring
      rw [hrew]
      exact le_trans hdiv (le_max_right _ _)
    · have hsec := E_clr_secant_bounds hr s t
      have hpos : 0 < t - s := by linarith
      have hdiv : (E_clr r t - E_clr r s) / (t - s) ≤ K_eq r (1 - s) :=
        (div_le_iff₀ hpos).mpr (by linarith [hsec.2])
      exact le_trans hdiv (le_max_left _ _)

theorem E_clr_continuous {r : ℝ} (hr : 0 < r) : Continuous (E_clr r) :=
  continuous_iff_continuousAt.mpr fun s => (E_clr_hasDerivAt hr s).continuousAt

/-- **Strict Frozen-Tangent Dominance:** `E_clr r s < K_vac r * s` for ALL `s > 0` (`4 < r`). -/
theorem E_clr_lt_frozen_tangent {r s : ℝ} (hr : 4 < r) (hs : 0 < s) :
    E_clr r s < K_vac r * s := by
  have hr0 : 0 < r := by linarith
  have hne : K_vac r ≠ K_eq r (1 - s) := by
    by_cases h : 4 / r < 1 - s
    · have hlt : K_eq r (1 - s) < K_eq r 1 :=
        K_eq_strictMonoOn hr0 h.le (four_div_lt_one hr).le (by linarith)
      unfold K_vac; linarith
    · rw [K_eq_of_le (not_lt.mp h)]; exact (K_vac_pos hr).ne'
  have hlt := E_clr_lt_bondFreeEnergy_of_ne hr0 s (K_vac_pos hr).le hne
  have hid : bondFreeEnergy r (1 - s) (K_vac r) - e_vac r = K_vac r * s := by
    unfold e_vac; unfold bondFreeEnergy; ring
  linarith

theorem E_clr_bounds {r s : ℝ} (hr : 4 < r) (hs : 0 ≤ s) :
    0 ≤ E_clr r s ∧ E_clr r s ≤ B_bag r := by
  have hr0 : 0 < r := by linarith
  constructor
  · have hsec := (E_clr_secant_bounds hr0 0 s).1
    rw [E_clr_zero, sub_zero, sub_zero] at hsec
    exact le_trans (mul_nonneg (K_eq_nonneg r (1 - s)) hs) hsec
  · have h0 := (E_clr_le_bondFreeEnergy hr0 s le_rfl).1
    rw [bondFreeEnergy_zero] at h0
    unfold B_bag; linarith

theorem E_clr_pos {r s : ℝ} (hr : 4 < r) (hs : 0 < s) : 0 < E_clr r s := by
  have hr0 : 0 < r := by linarith
  by_cases hm : s < s_melt r
  · have hc : 4 / r < 1 - s := by unfold s_melt at hm; linarith
    have hKpos : 0 < K_eq r (1 - s) := (K_eq_spec hr0 hc).1
    have hsec := (E_clr_secant_bounds hr0 0 s).1
    rw [E_clr_zero, sub_zero, sub_zero] at hsec
    exact lt_of_lt_of_le (mul_pos hKpos hs) hsec
  · rw [E_clr_plateau (not_lt.mp hm)]; exact B_bag_pos hr

theorem E_clr_monotone {r : ℝ} (hr : 0 < r) : Monotone (E_clr r) := by
  intro s₁ s₂ hle
  have hsec := (E_clr_secant_bounds hr s₁ s₂).1
  have hnonneg : 0 ≤ K_eq r (1 - s₂) * (s₂ - s₁) :=
    mul_nonneg (K_eq_nonneg r (1 - s₂)) (by linarith)
  linarith

/-- **Global Concavity of `E_clr r` on `[0, ∞)`** (as pointwise infimum of affine functions of `s`). -/
theorem E_clr_concaveOn {r : ℝ} (hr : 0 < r) : ConcaveOn ℝ (Ici 0) (E_clr r) := by
  refine ⟨convex_Ici 0, ?_⟩
  intro x _ y _ a b ha hb hab
  set s := a * x + b * y
  set K := K_eq r (1 - s)
  have hK : 0 ≤ K := K_eq_nonneg r (1 - s)
  have hx := (E_clr_le_bondFreeEnergy hr x hK).1
  have hy := (E_clr_le_bondFreeEnergy hr y hK).1
  have hlin : a * (bondFreeEnergy r (1 - x) K - e_vac r) +
      b * (bondFreeEnergy r (1 - y) K - e_vac r) = E_clr r s := by
    unfold E_clr bondFreeEnergy
    have : a * (1 - x) + b * (1 - y) = 1 - s := by
      unfold s; linear_combination hab
    calc a * (phiPlus r K - (1 - x) * K - e_vac r) + b * (phiPlus r K - (1 - y) * K - e_vac r)
        = (a + b) * (phiPlus r K - e_vac r) - (a * (1 - x) + b * (1 - y)) * K := by ring
      _ = 1 * (phiPlus r K - e_vac r) - (1 - s) * K := by rw [hab, this]
      _ = phiPlus r K - (1 - s) * K - e_vac r := by ring
  simpa [smul_eq_mul] using (by nlinarith : a * E_clr r x + b * E_clr r y ≤ E_clr r s)

/-- **Strict Decrease of Secant Slope `s ↦ E_clr r s / s` on `(0, ∞)`:**
the 5-line engine for BOTH strict subadditive vortex–Skyrmion binding AND linear lower domination! -/
theorem E_clr_div_id_strictAntiOn {r : ℝ} (hr : 4 < r) :
    StrictAntiOn (fun s => E_clr r s / s) (Ioi 0) := by
  have hr0 : 0 < r := by linarith
  intro s₁ hs₁ s₂ hs₂ hlt
  have hs₁pos : 0 < s₁ := mem_Ioi.mp hs₁
  have hs₂pos : 0 < s₂ := mem_Ioi.mp hs₂
  -- Show E_clr r s₂ * s₁ < E_clr r s₁ * s₂
  rw [div_lt_div_iff₀ hs₂pos hs₁pos]
  by_cases hm : s₁ < s_melt r
  · -- Strictly concave near s₁: K_eq r (1 - s₂) < K_eq r (1 - s₁), or K_eq r (1 - s₁) < K_vac r
    have hK₁_pos : 0 < K_eq r (1 - s₁) :=
      (K_eq_spec hr0 (by unfold s_melt at hm; linarith)).1
    -- Express E_clr(s₁) - s₁ * K_eq(1 - s₁) > 0 because K_eq(1 - s₁) ≠ K_vac at s = 0!
    have hne0 : K_eq r (1 - s₁) ≠ K_eq r (1 - 0) := by
      rw [sub_zero]
      have hc1 : 4 / r < 1 - s₁ := by unfold s_melt at hm; linarith
      exact (K_eq_strictMonoOn hr0 hc1.le (four_div_lt_one hr).le (by linarith)).ne
    have hlt0 := E_clr_lt_bondFreeEnergy_of_ne hr0 0 hK₁_pos.le hne0
    rw [E_clr_zero] at hlt0
    have hid0 : bondFreeEnergy r (1 - 0) (K_eq r (1 - s₁)) - e_vac r =
        E_clr r s₁ - K_eq r (1 - s₁) * s₁ := by
      unfold E_clr bondFreeEnergy; ring
    have hgap : K_eq r (1 - s₁) * s₁ < E_clr r s₁ := by linarith
    have hsec := (E_clr_secant_bounds hr0 s₁ s₂).2
    nlinarith
  · -- Both s₁, s₂ ≥ s_melt r lie in the positive constant bag plateau!
    have hs₁m : s_melt r ≤ s₁ := not_lt.mp hm
    have hs₂m : s_melt r ≤ s₂ := le_trans hs₁m hlt.le
    rw [E_clr_plateau hs₁m, E_clr_plateau hs₂m]
    exact mul_lt_mul_of_pos_left hlt (B_bag_pos hr)

/-- **Derivative-Free Concave 3D Derrick Contraction Lemma (Abstract):**
for ANY concave `F` on `[0, ∞)` with `F 0 = 0`, any `s_x ≥ 0`, `0 < ∑ F(s_x)`, and `0 < λ < 1`:
`λ³ ∑ F(s_x / λ²) ≤ λ ∑ F(s_x) < ∑ F(s_x)`. -/
theorem concave_derrick_contraction {ι : Type*} (I : Finset ι) {F : ℝ → ℝ}
    (hconc : ConcaveOn ℝ (Ici 0) F) (hF0 : F 0 = 0)
    {s : ι → ℝ} (hs : ∀ x ∈ I, 0 ≤ s x) (hEpos : 0 < ∑ x ∈ I, F (s x))
    {lam : ℝ} (hlam0 : 0 < lam) (hlam1 : lam < 1) :
    lam ^ 3 * ∑ x ∈ I, F (s x / lam ^ 2) ≤ lam * ∑ x ∈ I, F (s x) ∧
    lam * ∑ x ∈ I, F (s x) < ∑ x ∈ I, F (s x) := by
  have hpt : ∀ x ∈ I, lam ^ 2 * F (s x / lam ^ 2) ≤ F (s x) := by
    intro x hx
    have hsq0 : 0 < lam ^ 2 := sq_pos_of_pos hlam0
    have hsq1 : lam ^ 2 < 1 := by nlinarith
    have hmem : s x / lam ^ 2 ∈ Ici (0 : ℝ) := div_nonneg (hs x hx) hsq0.le
    have hc := hconc.2 Set.self_mem_Ici hmem (by linarith : 0 ≤ 1 - lam ^ 2) hsq0.le
      (by ring)
    have harg : (1 - lam ^ 2) • (0 : ℝ) + lam ^ 2 • (s x / lam ^ 2) = s x := by
      simp only [smul_eq_mul, mul_zero, zero_add]
      field_simp [hsq0.ne']
    rw [harg, hF0] at hc
    simpa [smul_eq_mul] using hc
  have hsum : ∑ x ∈ I, lam ^ 2 * F (s x / lam ^ 2) ≤ ∑ x ∈ I, F (s x) :=
    Finset.sum_le_sum hpt
  rw [← Finset.mul_sum] at hsum
  have hmul : lam * (lam ^ 2 * ∑ x ∈ I, F (s x / lam ^ 2)) ≤ lam * ∑ x ∈ I, F (s x) :=
    mul_le_mul_of_nonneg_left hsum hlam0.le
  have hpow : lam ^ 3 * ∑ x ∈ I, F (s x / lam ^ 2) =
      lam * (lam ^ 2 * ∑ x ∈ I, F (s x / lam ^ 2)) := by ring
  exact ⟨by linarith, by nlinarith⟩

/-- Pointwise living virial density `D_clr r s := 3 E_clr r s - 2 s K_eq r (1 - s)`. -/
def D_clr (r s : ℝ) : ℝ := 3 * E_clr r s - 2 * s * K_eq r (1 - s)

theorem D_clr_ge_E_clr {r s : ℝ} (hr : 4 < r) (_hs : 0 ≤ s) :
    E_clr r s ≤ D_clr r s := by
  have hsec := (E_clr_secant_bounds (by linarith : 0 < r) 0 s).1
  rw [E_clr_zero, sub_zero, sub_zero] at hsec
  unfold D_clr; linarith

theorem D_clr_plateau {r s : ℝ} (hs : s_melt r ≤ s) :
    D_clr r s = 3 * B_bag r := by
  have hc : 1 - s ≤ 4 / r := by unfold s_melt at hs; linarith
  unfold D_clr
  rw [E_clr_plateau hs, K_eq_of_le hc]; ring

/-- **Zero-Parameter Strict Vortex–Skyrmion Binding Theorem (Subadditivity of `E_clr`):**
for ANY `4 < r` and ANY positive `w₁, w₂, s₁, s₂ > 0`:
- Frozen energy strictly decouples (`ΔE_bind^frz = 0`), while
- Shared-bond living `E_clr` is STRICTLY SUBADDITIVE (`E_clr(w₁ s₁ + w₂ s₂) < E_clr(w₁ s₁) + E_clr(w₂ s₂)`),
  EVEN when one or both defects saturate the melted bag plateau! -/
theorem living_strict_overlap_binding {r w₁ w₂ s₁ s₂ : ℝ}
    (hr : 4 < r) (hw₁ : 0 < w₁) (hw₂ : 0 < w₂) (hs₁ : 0 < s₁) (hs₂ : 0 < s₂) :
    K_vac r * (w₁ * s₁ + w₂ * s₂) - K_vac r * (w₁ * s₁) - K_vac r * (w₂ * s₂) = 0 ∧
    E_clr r (w₁ * s₁ + w₂ * s₂) < E_clr r (w₁ * s₁) + E_clr r (w₂ * s₂) := by
  refine ⟨by ring, ?_⟩
  set x := w₁ * s₁
  set y := w₂ * s₂
  have hx : 0 < x := mul_pos hw₁ hs₁
  have hy : 0 < y := mul_pos hw₂ hs₂
  have hxy : 0 < x + y := by linarith
  have hanti := E_clr_div_id_strictAntiOn hr
  have h1 : E_clr r (x + y) / (x + y) < E_clr r x / x := hanti hx hxy (by linarith)
  have h2 : E_clr r (x + y) / (x + y) < E_clr r y / y := hanti hy hxy (by linarith)
  have hm1 : x * (E_clr r (x + y) / (x + y)) < E_clr r x := by
    have := mul_lt_mul_of_pos_left h1 hx
    rwa [mul_div_cancel₀ _ hx.ne'] at this
  have hm2 : y * (E_clr r (x + y) / (x + y)) < E_clr r y := by
    have := mul_lt_mul_of_pos_left h2 hy
    rwa [mul_div_cancel₀ _ hy.ne'] at this
  have hsum : x * (E_clr r (x + y) / (x + y)) + y * (E_clr r (x + y) / (x + y)) =
      E_clr r (x + y) := by
    field_simp [hxy.ne']
  linarith

/-- **Explicit Linear Lower Domination on `[0, S_max]`** (feeds directly into Part 4's living
discrete degree–energy bound!). -/
theorem E_clr_linear_lower_bound {r S_max s : ℝ}
    (hr : 4 < r) (hS : 0 < S_max) (hs0 : 0 ≤ s) (hsS : s ≤ S_max) :
    (E_clr r S_max / S_max) * s ≤ E_clr r s := by
  rcases hs0.eq_or_lt with rfl | hspos
  · rw [mul_zero, E_clr_zero]
  · rcases hsS.eq_or_lt with rfl | hslt
    · rw [div_mul_cancel₀ _ hS.ne']
    · have hlt := E_clr_div_id_strictAntiOn hr hspos hS hslt
      have := mul_lt_mul_of_pos_right hlt hspos
      rw [div_mul_cancel₀ _ hspos.ne'] at this
      exact le_of_lt this

/-- **PART 2 HEADLINE THEOREM (`living_envelope_derrick_no_go_and_strict_overlap_law`):** -/
theorem living_envelope_derrick_no_go_and_strict_overlap_law :
    (∀ r : ℝ, 4 < r →
      E_clr r 0 = 0 ∧ 0 < B_bag r ∧ 0 < s_melt r ∧
      ConcaveOn ℝ (Ici 0) (E_clr r) ∧
      (∀ s : ℝ, HasDerivAt (E_clr r) (K_eq r (1 - s)) s) ∧
      (∀ s K : ℝ, 0 ≤ K → E_clr r s ≤ bondFreeEnergy r (1 - s) K - e_vac r ∧ 0 ≤ relaxationGap r s K) ∧
      (∀ s : ℝ, 0 < s → E_clr r s < K_vac r * s) ∧
      (∀ s : ℝ, s_melt r ≤ s → E_clr r s = B_bag r ∧ D_clr r s = 3 * B_bag r) ∧
      (∀ s : ℝ, 0 ≤ s → E_clr r s ≤ D_clr r s)) ∧
    (∀ (r : ℝ) (ι : Type) (I : Finset ι) (s : ι → ℝ) (lam : ℝ),
      4 < r → (∀ x ∈ I, 0 ≤ s x) → 0 < ∑ x ∈ I, E_clr r (s x) → 0 < lam → lam < 1 →
      lam ^ 3 * ∑ x ∈ I, E_clr r (s x / lam ^ 2) ≤ lam * ∑ x ∈ I, E_clr r (s x) ∧
      lam * ∑ x ∈ I, E_clr r (s x) < ∑ x ∈ I, E_clr r (s x)) ∧
    (∀ r w₁ w₂ s₁ s₂ : ℝ, 4 < r → 0 < w₁ → 0 < w₂ → 0 < s₁ → 0 < s₂ →
      K_vac r * (w₁ * s₁ + w₂ * s₂) - K_vac r * (w₁ * s₁) - K_vac r * (w₂ * s₂) = 0 ∧
      E_clr r (w₁ * s₁ + w₂ * s₂) < E_clr r (w₁ * s₁) + E_clr r (w₂ * s₂)) ∧
    (∀ r w₁ w₂ s₁ s₂ : ℝ, 4 < r → 0 ≤ w₁ → 0 < w₂ → 0 ≤ s₁ → 0 ≤ s₂ → s₂ ≤ 2 →
      0 < E_clr r (2 * w₂) / 2 ∧
      (E_clr r (2 * w₂) / 2) * s₂ ≤ E_clr r (w₁ * s₁ + w₂ * s₂)) := by
  refine ⟨fun r hr => ⟨E_clr_zero r, B_bag_pos hr, s_melt_pos hr,
      E_clr_concaveOn (by linarith), fun s => E_clr_hasDerivAt (by linarith) s,
      fun s K hK => E_clr_le_bondFreeEnergy (by linarith) s hK,
      fun s hs => E_clr_lt_frozen_tangent hr hs,
      fun s hs => ⟨E_clr_plateau hs, D_clr_plateau hs⟩,
      fun s hs => D_clr_ge_E_clr hr hs⟩,
    fun r ι I s lam hr hs hpos h0 h1 =>
      concave_derrick_contraction I (E_clr_concaveOn (by linarith)) (E_clr_zero r) hs hpos h0 h1,
    fun r w₁ w₂ s₁ s₂ hr hw₁ hw₂ hs₁ hs₂ =>
      living_strict_overlap_binding hr hw₁ hw₂ hs₁ hs₂,
    fun r w₁ w₂ s₁ s₂ hr hw₁ hw₂ hs₁ hs₂ hs2le => ?_⟩
  have h2w₂ : 0 < 2 * w₂ := by positivity
  have hkap : 0 < E_clr r (2 * w₂) / 2 := div_pos (E_clr_pos hr h2w₂) two_pos
  have hlin := E_clr_linear_lower_bound hr h2w₂ (mul_nonneg hw₂.le hs₂) (by nlinarith)
  have hmono := E_clr_monotone (by linarith : 0 < r)
    (by nlinarith : w₂ * s₂ ≤ w₁ * s₁ + w₂ * s₂)
  have hrew : E_clr r (2 * w₂) / (2 * w₂) * (w₂ * s₂) = (E_clr r (2 * w₂) / 2) * s₂ := by
    field_simp [hw₂.ne']
  exact ⟨hkap, by linarith⟩

end LivingEnvelopeDerrickAndOverlapBinding

/-! ##########################################################################################
    PART 3: 4-DERIVATIVE SKYRME VIRIAL BALANCE, STRICT LIVING PROFILE-FAMILY MASS REDUCTION,
    DUAL CONTRACTION/EXPANSION RADIUS REGIMES & CORRECTED DISCRETE CORE-ARREST
    ########################################################################################## -/

section SkyrmeVirialMassAndCoreArrest

/-- Frozen Skyrme scaling functional `E_frz(E₂, E₄, λ) = λ E₂ + E₄ / λ`. -/
def frozenSkyrmeE (E₂ E₄ lam : ℝ) : ℝ := lam * E₂ + E₄ / lam

/-- Exact frozen Skyrme virial unique minimum `λ_frz = √(E₄ / E₂)`, `E₂(λ) = E₄(λ)`, `E_min = 2√(E₂ E₄)`. -/
theorem frozen_skyrme_virial_unique_min {E₂ E₄ : ℝ} (h2 : 0 < E₂) (h4 : 0 < E₄) :
    let lamStar := Real.sqrt (E₄ / E₂)
    0 < lamStar ∧
    lamStar * E₂ = E₄ / lamStar ∧
    frozenSkyrmeE E₂ E₄ lamStar = 2 * Real.sqrt (E₂ * E₄) ∧
    (∀ lam : ℝ, 0 < lam → lam ≠ lamStar →
      frozenSkyrmeE E₂ E₄ lamStar < frozenSkyrmeE E₂ E₄ lam) := by
  intro lamStar
  have hpos : 0 < lamStar := Real.sqrt_pos.mpr (div_pos h4 h2)
  have hsq : lamStar ^ 2 = E₄ / E₂ := Real.sq_sqrt (div_pos h4 h2).le
  have hvir : lamStar * E₂ = E₄ / lamStar := by
    field_simp [hpos.ne', h2.ne'] at hsq ⊢
    nlinarith
  have hminval : frozenSkyrmeE E₂ E₄ lamStar = 2 * Real.sqrt (E₂ * E₄) := by
    unfold frozenSkyrmeE
    have hprod : lamStar * E₂ = Real.sqrt (E₂ * E₄) := by
      have hl : 0 ≤ lamStar * E₂ := mul_nonneg hpos.le h2.le
      have hr : 0 ≤ Real.sqrt (E₂ * E₄) := Real.sqrt_nonneg _
      have hsq2 : (lamStar * E₂) ^ 2 = (Real.sqrt (E₂ * E₄)) ^ 2 := by
        rw [Real.sq_sqrt (mul_pos h2 h4).le]
        calc (lamStar * E₂) ^ 2 = lamStar ^ 2 * E₂ ^ 2 := by ring
          _ = (E₄ / E₂) * E₂ ^ 2 := by rw [hsq]
          _ = E₂ * E₄ := by field_simp [h2.ne']
      nlinarith
    linarith
  refine ⟨hpos, hvir, hminval, ?_⟩
  intro lam hlam hne
  unfold frozenSkyrmeE
  have hdiff : (lam * E₂ + E₄ / lam) - (lamStar * E₂ + E₄ / lamStar) =
      E₂ * (lam - lamStar) ^ 2 / lam := by
    have hE4 : E₄ = E₂ * lamStar ^ 2 := by
      field_simp [h2.ne'] at hsq; linarith
    rw [hE4]
    field_simp [hlam.ne', hpos.ne']
    ring
  have hsub : 0 < E₂ * (lam - lamStar) ^ 2 / lam :=
    div_pos (mul_pos h2 (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))) hlam
  linarith

/-- Living + 4-derivative Skyrme profile-family energy `E_live(λ) = λ³ ∑ E_clr(s_x / λ²) + E₄ / λ`. -/
def livingSkyrmeProfileE {ι : Type*} (I : Finset ι) (r : ℝ) (s : ι → ℝ) (E₄ lam : ℝ) : ℝ :=
  lam ^ 3 * ∑ x ∈ I, E_clr r (s x / lam ^ 2) + E₄ / lam

/-- Matched frozen + 4-derivative Skyrme profile-family energy. -/
def frozenSkyrmeProfileE {ι : Type*} (I : Finset ι) (r : ℝ) (s : ι → ℝ) (E₄ lam : ℝ) : ℝ :=
  frozenSkyrmeE (K_vac r * ∑ x ∈ I, s x) E₄ lam

/-- **Living + Skyrme Existence of Global Minimizer & Strict Profile-Family Mass Reduction:** -/
theorem living_skyrme_exists_min_and_strict_mass_reduction {ι : Type*} (I : Finset ι)
    {r E₄ : ℝ} (hr : 4 < r) (hE4 : 0 < E₄)
    {s : ι → ℝ} (hs : ∀ x ∈ I, 0 ≤ s x) (hnt : ∃ x ∈ I, 0 < s x) :
    let E₂_frz := K_vac r * ∑ x ∈ I, s x
    let lam_frz := Real.sqrt (E₄ / E₂_frz)
    0 < E₂_frz ∧
    (∃ lam_live : ℝ, 0 < lam_live ∧
      (∀ lam : ℝ, 0 < lam →
        livingSkyrmeProfileE I r s E₄ lam_live ≤ livingSkyrmeProfileE I r s E₄ lam) ∧
      livingSkyrmeProfileE I r s E₄ lam_live < frozenSkyrmeProfileE I r s E₄ lam_frz) := by
  intro E₂_frz lam_frz
  have hr0 : 0 < r := by linarith
  obtain ⟨x₀, hx₀I, hx₀pos⟩ := hnt
  have hsum_s_pos : 0 < ∑ x ∈ I, s x :=
    Finset.sum_pos' (fun x hx => hs x hx) ⟨x₀, hx₀I, hx₀pos⟩
  have hE2pos : 0 < E₂_frz := mul_pos (K_vac_pos hr) hsum_s_pos
  have hlamfrz_pos : 0 < lam_frz := Real.sqrt_pos.mpr (div_pos hE4 hE2pos)
  have hE1_pos : 0 < ∑ x ∈ I, E_clr r (s x) :=
    Finset.sum_pos' (fun x hx => (E_clr_bounds hr (hs x hx)).1)
      ⟨x₀, hx₀I, E_clr_pos hr hx₀pos⟩
  -- Coercivity at 0⁺ and +∞
  have hcoerc_0 : ∀ lam : ℝ, 0 < lam → E₄ / lam ≤ livingSkyrmeProfileE I r s E₄ lam := by
    intro lam hlam
    unfold livingSkyrmeProfileE
    have hnn : 0 ≤ ∑ x ∈ I, E_clr r (s x / lam ^ 2) :=
      Finset.sum_nonneg fun x hx => (E_clr_bounds hr (div_nonneg (hs x hx) (sq_nonneg lam))).1
    nlinarith [pow_pos hlam 3]
  have hcoerc_inf : ∀ lam : ℝ, 1 ≤ lam →
      lam * (∑ x ∈ I, E_clr r (s x)) ≤ livingSkyrmeProfileE I r s E₄ lam := by
    intro lam hlam
    have hlam_pos : 0 < lam := by linarith
    have hsq1 : 1 ≤ lam ^ 2 := by nlinarith
    have hpt : ∀ x ∈ I, E_clr r (s x) / lam ^ 2 ≤ E_clr r (s x / lam ^ 2) := by
      intro x hx
      have hconc := E_clr_concaveOn hr0
      have hinv0 : 0 < 1 / lam ^ 2 := div_pos one_pos (sq_pos_of_pos hlam_pos)
      have hinv1 : 1 / lam ^ 2 ≤ 1 := (div_le_one (sq_pos_of_pos hlam_pos)).mpr hsq1
      have hc := hconc.2 Set.self_mem_Ici (hs x hx) (by linarith : 0 ≤ 1 - 1 / lam ^ 2)
        hinv0.le (by ring)
      have harg : (1 - 1 / lam ^ 2) • (0 : ℝ) + (1 / lam ^ 2) • s x = s x / lam ^ 2 := by
        simp only [smul_eq_mul, mul_zero, zero_add]; ring
      rw [harg, E_clr_zero] at hc
      simpa [smul_eq_mul, div_eq_mul_inv, mul_comm] using hc
    have hsum : ∑ x ∈ I, E_clr r (s x) / lam ^ 2 ≤ ∑ x ∈ I, E_clr r (s x / lam ^ 2) :=
      Finset.sum_le_sum hpt
    rw [← Finset.sum_div] at hsum
    have hmul : lam ^ 3 * ((∑ x ∈ I, E_clr r (s x)) / lam ^ 2) ≤
        lam ^ 3 * ∑ x ∈ I, E_clr r (s x / lam ^ 2) :=
      mul_le_mul_of_nonneg_left hsum (pow_nonneg hlam_pos.le 3)
    have hrew : lam ^ 3 * ((∑ x ∈ I, E_clr r (s x)) / lam ^ 2) =
        lam * ∑ x ∈ I, E_clr r (s x) := by
      field_simp [hlam_pos.ne']
    unfold livingSkyrmeProfileE
    have hE4nn : 0 ≤ E₄ / lam := div_nonneg hE4.le hlam_pos.le
    linarith
  -- Strict tangent comparison right at lam_frz
  have hlt_frz : livingSkyrmeProfileE I r s E₄ lam_frz < frozenSkyrmeProfileE I r s E₄ lam_frz := by
    unfold livingSkyrmeProfileE frozenSkyrmeProfileE frozenSkyrmeE
    have hstrict : ∑ x ∈ I, E_clr r (s x / lam_frz ^ 2) <
        ∑ x ∈ I, K_vac r * (s x / lam_frz ^ 2) :=
      Finset.sum_lt_sum
        (fun x hx => by
          rcases (hs x hx).eq_or_lt with h0 | hpos
          · rw [← h0, zero_div, E_clr_zero, mul_zero]
          · exact le_of_lt (E_clr_lt_frozen_tangent hr (div_pos hpos (sq_pos_of_pos hlamfrz_pos))))
        ⟨x₀, hx₀I, E_clr_lt_frozen_tangent hr (div_pos hx₀pos (sq_pos_of_pos hlamfrz_pos))⟩
    have hmul := mul_lt_mul_of_pos_left hstrict (pow_pos hlamfrz_pos 3)
    have hrew : lam_frz ^ 3 * ∑ x ∈ I, K_vac r * (s x / lam_frz ^ 2) =
        lam_frz * E₂_frz := by
      unfold E₂_frz
      rw [← Finset.mul_sum, ← Finset.sum_div]
      field_simp [hlamfrz_pos.ne']
    linarith
  -- Restrict to compact interval [a, b] containing lam_frz where endpoints exceed value at lam_frz
  set M : ℝ := frozenSkyrmeProfileE I r s E₄ lam_frz
  have hMpos : 0 < M := lt_of_lt_of_le (div_pos hE4 hlamfrz_pos)
    (le_trans (hcoerc_0 lam_frz hlamfrz_pos) hlt_frz.le)
  set a : ℝ := min (lam_frz / 2) (E₄ / (2 * M))
  set b : ℝ := max (max (2 * lam_frz) 1) (2 * M / ∑ x ∈ I, E_clr r (s x))
  have ha_pos : 0 < a := lt_min (by positivity) (by positivity)
  have ha_le : a ≤ lam_frz := le_trans (min_le_left _ _) (by linarith)
  have hle_b : lam_frz ≤ b := le_trans (by linarith) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hab : a ≤ b := le_trans ha_le hle_b
  have hcont : ContinuousOn (livingSkyrmeProfileE I r s E₄) (Icc a b) := by
    unfold livingSkyrmeProfileE
    have hne : ∀ x ∈ Icc a b, x ≠ 0 := fun x hx => (lt_of_lt_of_le ha_pos hx.1).ne'
    refine ContinuousOn.add ?_ (continuousOn_const.div continuousOn_id hne)
    refine (continuousOn_pow 3).mul (continuousOn_finsetSum I fun i _ => ?_)
    exact (E_clr_continuous hr0).comp_continuousOn
      (continuousOn_const.div (continuousOn_pow 2) (fun x hx => pow_ne_zero 2 (hne x hx)))
  obtain ⟨lam_live, hmem, hmin⟩ := isCompact_Icc.exists_isMinOn ⟨lam_frz, ha_le, hle_b⟩ hcont
  have hll_pos : 0 < lam_live := lt_of_lt_of_le ha_pos hmem.1
  have hll_le_frz : livingSkyrmeProfileE I r s E₄ lam_live ≤
      livingSkyrmeProfileE I r s E₄ lam_frz := hmin ⟨ha_le, hle_b⟩
  refine ⟨hE2pos, lam_live, hll_pos, ?_, lt_of_le_of_lt hll_le_frz hlt_frz⟩
  intro lam hlam
  by_cases h1 : lam < a
  · have hEa : E₄ / lam > M := by
      have ha2 : a ≤ E₄ / (2 * M) := min_le_right _ _
      have hlt2 : lam < E₄ / (2 * M) := lt_of_lt_of_le h1 ha2
      have := (lt_div_iff₀ (by positivity : 0 < 2 * M)).mp hlt2
      rw [gt_iff_lt, lt_div_iff₀ hlam]; nlinarith
    linarith [hcoerc_0 lam hlam]
  · by_cases h2 : b < lam
    · have hb1 : 1 ≤ lam := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) h2.le
      have hb2 : 2 * M / ∑ x ∈ I, E_clr r (s x) < lam := lt_of_le_of_lt (le_max_right _ _) h2
      have hEb : M < lam * ∑ x ∈ I, E_clr r (s x) := by
        have := (div_lt_iff₀ hE1_pos).mp hb2; linarith
      linarith [hcoerc_inf lam hb1]
    · exact hmin ⟨not_lt.mp h1, not_lt.mp h2⟩

/-- Single-gradient living Skyrme scaling family `E_1_live(r, s₀, E₄, λ) = λ³ E_clr(s₀/λ²) + E₄/λ`. -/
def singleGradLivingE (r s₀ E₄ lam : ℝ) : ℝ :=
  lam ^ 3 * E_clr r (s₀ / lam ^ 2) + E₄ / lam

theorem singleGradLivingE_hasDerivAt {r s₀ E₄ lam : ℝ} (hr : 0 < r) (hlam : 0 < lam) :
    HasDerivAt (singleGradLivingE r s₀ E₄)
      (lam ^ 2 * D_clr r (s₀ / lam ^ 2) - E₄ / lam ^ 2) lam := by
  have hd_arg : HasDerivAt (fun t => s₀ / t ^ 2) (-2 * s₀ / lam ^ 3) lam := by
    have h1 := (hasDerivAt_pow 2 lam)
    have h2 := (hasDerivAt_const lam s₀).div h1 (pow_ne_zero 2 hlam.ne')
    convert h2 using 1
    field_simp [hlam.ne']; ring
  have hd_E : HasDerivAt (fun t => E_clr r (s₀ / t ^ 2))
      (K_eq r (1 - s₀ / lam ^ 2) * (-2 * s₀ / lam ^ 3)) lam := by
    simpa [Function.comp_def] using (E_clr_hasDerivAt hr (s₀ / lam ^ 2)).comp lam hd_arg
  have hd_prod : HasDerivAt (fun t => t ^ 3 * E_clr r (s₀ / t ^ 2))
      (3 * lam ^ 2 * E_clr r (s₀ / lam ^ 2) +
        lam ^ 3 * (K_eq r (1 - s₀ / lam ^ 2) * (-2 * s₀ / lam ^ 3))) lam :=
    (hasDerivAt_pow 3 lam).mul hd_E
  have hd_inv : HasDerivAt (fun t => E₄ / t) (-E₄ / lam ^ 2) lam := by
    have h := (hasDerivAt_const lam E₄).div (hasDerivAt_id' lam) hlam.ne'
    convert h using 1
    field_simp [hlam.ne']; ring
  have htot := hd_prod.add hd_inv
  convert htot using 1
  unfold D_clr
  field_simp [hlam.ne']; ring

/-- Exact derivative of `K_eq r` on `(4 / r, ∞)`: `K_eq'(c) = 1 / Φ''_⊕(r, K_eq r c) > 0`. -/
theorem K_eq_hasDerivAt {r c : ℝ} (hr : 0 < r) (hc : 4 / r < c) :
    HasDerivAt (K_eq r) (1 / phiPlusSlopeDeriv r (K_eq r c)) c := by
  have hspec := K_eq_spec hr hc
  have hKpos : 0 < K_eq r c := hspec.1
  have hslope := phiPlusSlope_hasDerivAt hr hKpos
  have hf : HasDerivAt (phiPlusSlope r) (phiPlusSlopeDeriv r (K_eq r c)) (K_eq r c) := hslope.1
  have hne : phiPlusSlopeDeriv r (K_eq r c) ≠ 0 := hslope.2.ne'
  have hlinv : ∀ᶠ y in 𝓝 c, phiPlusSlope r (K_eq r y) = y := by
    filter_upwards [Ioi_mem_nhds hc] with y hy
    exact (K_eq_spec hr hy).2.1
  have hcont : ContinuousAt (K_eq r) c := (K_eq_continuous hr).continuousAt
  have hres := HasDerivAt.of_local_left_inverse hcont hf hne hlinv
  simpa [one_div] using hres

/-- **Weak-Gradient Contraction Regime on Actual `E_clr r`:**
there exists `s_c ∈ (0, s_melt r)` such that for ALL `s ∈ (0, s_c)`, `K_vac r * s < D_clr r s`!
Consequently, at `λ_frz` with `s₀ / λ_frz² ∈ (0, s_c)`, `deriv (singleGradLivingE) λ_frz > 0`,
strictly favoring **contraction** (`λ < λ_frz`)! -/
theorem living_virial_weak_gradient_contraction {r : ℝ} (hr : 4 < r) :
    ∃ s_c : ℝ, 0 < s_c ∧ s_c < s_melt r ∧
      ∀ s : ℝ, 0 < s → s < s_c → K_vac r * s < D_clr r s := by
  have hr0 : 0 < r := by linarith
  have hc1 : 4 / r < 1 := four_div_lt_one hr
  set g : ℝ → ℝ := fun s => D_clr r s - K_vac r * s
  -- Derivative of g on (-∞, s_melt r): g'(s) = (K_eq(1-s) - K_vac) + 2 s / Φ''(K_eq(1-s))
  have hg_deriv : ∀ s : ℝ, s < s_melt r →
      HasDerivAt g
        ((K_eq r (1 - s) - K_vac r) + 2 * s / phiPlusSlopeDeriv r (K_eq r (1 - s))) s := by
    intro s hs
    have hc : 4 / r < 1 - s := by unfold s_melt at hs; linarith
    have hK_d : HasDerivAt (fun t => K_eq r (1 - t))
        (-(1 / phiPlusSlopeDeriv r (K_eq r (1 - s)))) s := by
      have hsub : HasDerivAt (fun t : ℝ => 1 - t) (-1) s := by
        convert (hasDerivAt_const s (1 : ℝ)).sub (hasDerivAt_id s) using 1; ring
      have hc' : HasDerivAt (fun t => K_eq r (1 - t))
          ((1 / phiPlusSlopeDeriv r (K_eq r (1 - s))) * (-1)) s :=
        (K_eq_hasDerivAt hr0 hc).comp s hsub
      convert hc' using 1; ring
    have hd1 : HasDerivAt (fun t => 3 * E_clr r t) (3 * K_eq r (1 - s)) s :=
      (E_clr_hasDerivAt hr0 s).const_mul 3
    have hd2 : HasDerivAt (fun t => 2 * t * K_eq r (1 - t))
        (2 * K_eq r (1 - s) + 2 * s * (-(1 / phiPlusSlopeDeriv r (K_eq r (1 - s))))) s := by
      have h2t : HasDerivAt (fun t : ℝ => 2 * t) 2 s := by
        simpa using (hasDerivAt_id' s).const_mul 2
      exact h2t.mul hK_d
    have hd3 : HasDerivAt (fun t => K_vac r * t) (K_vac r) s := by
      simpa using (hasDerivAt_id' s).const_mul (K_vac r)
    have htot := (hd1.sub hd2).sub hd3
    convert htot using 1; ring
  -- Limit of g'(s) / s as s → 0⁺ is +1 / Φ''(K_vac) > 0!
  have hΦ2_pos : 0 < phiPlusSlopeDeriv r (K_vac r) :=
    (phiPlusSlope_hasDerivAt hr0 (K_vac_pos hr)).2
  have hlim_slope : Tendsto (fun s => (K_eq r (1 - s) - K_vac r) / s) (𝓝[>] 0)
      (𝓝 (-(1 / phiPlusSlopeDeriv r (K_vac r)))) := by
    have hsub : HasDerivAt (fun t : ℝ => 1 - t) (-1) 0 := by
      convert (hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub (hasDerivAt_id 0) using 1; ring
    have hKd0 : HasDerivAt (fun t => K_eq r (1 - t))
        (-(1 / phiPlusSlopeDeriv r (K_vac r))) 0 := by
      have hc1' : 4 / r < (1 : ℝ) - 0 := by linarith
      have hc' : HasDerivAt (fun t => K_eq r (1 - t))
          ((1 / phiPlusSlopeDeriv r (K_eq r (1 - 0))) * (-1)) 0 :=
        (K_eq_hasDerivAt hr0 hc1').comp 0 hsub
      convert hc' using 1
      unfold K_vac; rw [sub_zero]; ring
    have hts := hasDerivAt_iff_tendsto_slope.mp hKd0
    have hts' := hts.mono_left (nhdsWithin_mono (0 : ℝ) (fun x hx => (mem_Ioi.mp hx).ne'))
    refine hts'.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    simp [slope_def_field, K_vac]
  have hΦ2_cont : ContinuousAt (fun K => phiPlusSlopeDeriv r K) (K_vac r) := by
    have hKpos := K_vac_pos hr
    have hRcont : ContinuousAt R_plus (K_vac r) :=
      (R_plus_deriv_and_curvature_bounds hKpos).1.continuousAt
    have hRdcont : ContinuousAt R_plus_deriv (K_vac r) :=
      (R_plus_deriv_and_curvature_bounds hKpos).2.2.2.2.1.continuousAt
    unfold phiPlusSlopeDeriv
    exact (continuousAt_const.mul (hRcont.sub (continuousAt_id.mul hRdcont))).div
      (hRcont.pow 2) (pow_ne_zero 2 (R_plus_bounds hKpos).1.ne')
  have hlim_term2 : Tendsto (fun s => 2 / phiPlusSlopeDeriv r (K_eq r (1 - s))) (𝓝[>] 0)
      (𝓝 (2 / phiPlusSlopeDeriv r (K_vac r))) := by
    have hcomp : ContinuousAt (fun s => 2 / phiPlusSlopeDeriv r (K_eq r (1 - s))) 0 := by
      have hcK : ContinuousAt (fun s => K_eq r (1 - s)) 0 :=
        ((K_eq_continuous hr0).comp (continuous_const.sub continuous_id)).continuousAt
      have h0 : K_eq r (1 - 0) = K_vac r := by simp [K_vac]
      have hΦs : ContinuousAt (fun s => phiPlusSlopeDeriv r (K_eq r (1 - s))) 0 := by
        have hΦ2_cont' : ContinuousAt (fun K => phiPlusSlopeDeriv r K) (K_eq r (1 - 0)) := by
          rw [h0]; exact hΦ2_cont
        exact ContinuousAt.comp (f := fun s => K_eq r (1 - s)) hΦ2_cont' hcK
      exact continuousAt_const.div hΦs (by rw [h0]; exact hΦ2_pos.ne')
    have h0 : 2 / phiPlusSlopeDeriv r (K_eq r (1 - 0)) = 2 / phiPlusSlopeDeriv r (K_vac r) := by
      simp [K_vac]
    rw [← h0]
    exact hcomp.tendsto.mono_left nhdsWithin_le_nhds
  have hlim_tot : Tendsto
      (fun s => ((K_eq r (1 - s) - K_vac r) + 2 * s / phiPlusSlopeDeriv r (K_eq r (1 - s))) / s)
      (𝓝[>] 0) (𝓝 (1 / phiPlusSlopeDeriv r (K_vac r))) := by
    have hadd := hlim_slope.add hlim_term2
    have hval : -(1 / phiPlusSlopeDeriv r (K_vac r)) + 2 / phiPlusSlopeDeriv r (K_vac r) =
        1 / phiPlusSlopeDeriv r (K_vac r) := by ring
    rw [hval] at hadd
    refine hadd.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    have hsne : s ≠ 0 := (mem_Ioi.mp hs).ne'
    field_simp [hsne]
  have hev : ∀ᶠ s in 𝓝[>] (0 : ℝ),
      0 < ((K_eq r (1 - s) - K_vac r) + 2 * s / phiPlusSlopeDeriv r (K_eq r (1 - s))) / s :=
    hlim_tot.eventually (Ioi_mem_nhds (div_pos one_pos hΦ2_pos))
  rw [eventually_nhdsWithin_iff, Metric.eventually_nhds_iff] at hev
  obtain ⟨δ, hδpos, hδ⟩ := hev
  set s_c : ℝ := min δ (s_melt r / 2)
  have hsc_pos : 0 < s_c := lt_min hδpos (div_pos (s_melt_pos hr) two_pos)
  have hsc_lt : s_c < s_melt r := lt_of_le_of_lt (min_le_right _ _) (by linarith [s_melt_pos hr])
  refine ⟨s_c, hsc_pos, hsc_lt, fun s hs0 hss => ?_⟩
  have hstrict : StrictMonoOn g (Icc 0 s) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 0 s)
    · intro t ht
      have ht_m : t < s_melt r := lt_of_le_of_lt ht.2 (lt_trans hss hsc_lt)
      exact (hg_deriv t ht_m).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      have ht_m : t < s_melt r := lt_trans ht.2 (lt_trans hss hsc_lt)
      rw [(hg_deriv t ht_m).deriv]
      have hdist : dist t 0 < δ := by
        rw [Real.dist_eq, sub_zero, abs_of_pos ht.1]
        exact lt_of_lt_of_le (lt_trans ht.2 hss) (min_le_left _ _)
      have hdiv_pos := hδ hdist ht.1
      exact (div_pos_iff_of_pos_right ht.1).mp hdiv_pos
  have hg0 : g 0 = 0 := by
    unfold g D_clr; rw [E_clr_zero]; ring
  have hgs : g 0 < g s := hstrict ⟨le_rfl, hs0.le⟩ ⟨hs0.le, le_rfl⟩ hs0
  unfold g at hgs; linarith

/-- **Deep-Melted Expansion Regime on Actual `E_clr r`:**
for ANY `s ≥ s_melt r` with `3 * B_bag r / K_vac r < s`, `D_clr r s = 3 * B_bag r < K_vac r * s`,
forcing `deriv (singleGradLivingE) λ_frz < 0` and strictly favoring **expansion** (`λ > λ_frz`)! -/
theorem living_virial_deep_melted_expansion {r s : ℝ} (hr : 4 < r)
    (hm : s_melt r ≤ s) (hbig : 3 * B_bag r / K_vac r < s) :
    D_clr r s < K_vac r * s := by
  rw [D_clr_plateau hm]
  linarith [(div_lt_iff₀ (K_vac_pos hr)).mp hbig]

/-- **Dual Radius-Shift Sign Theorem (Explicit Contraction AND Expansion on `singleGradLivingE`):** -/
theorem dual_radius_shift_regimes {r s₀ E₄ : ℝ} (hr : 4 < r) (hs₀ : 0 < s₀) (hE4 : 0 < E₄) :
    let lam_frz := Real.sqrt (E₄ / (K_vac r * s₀))
    let s_star := s₀ / lam_frz ^ 2
    (K_vac r * s_star < D_clr r s_star →
      0 < deriv (singleGradLivingE r s₀ E₄) lam_frz ∧
      ∃ lam : ℝ, 0 < lam ∧ lam < lam_frz ∧
        singleGradLivingE r s₀ E₄ lam < singleGradLivingE r s₀ E₄ lam_frz) ∧
    (D_clr r s_star < K_vac r * s_star →
      deriv (singleGradLivingE r s₀ E₄) lam_frz < 0 ∧
      ∃ lam : ℝ, lam_frz < lam ∧
        singleGradLivingE r s₀ E₄ lam < singleGradLivingE r s₀ E₄ lam_frz) := by
  intro lam_frz s_star
  have hr0 : 0 < r := by linarith
  have hE2 : 0 < K_vac r * s₀ := mul_pos (K_vac_pos hr) hs₀
  have hlam : 0 < lam_frz := Real.sqrt_pos.mpr (div_pos hE4 hE2)
  have hsq : lam_frz ^ 2 = E₄ / (K_vac r * s₀) := Real.sq_sqrt (div_pos hE4 hE2).le
  have hE4_eq : E₄ / lam_frz ^ 2 = lam_frz ^ 2 * (K_vac r * s_star) := by
    unfold s_star
    have hE4' : E₄ = lam_frz ^ 2 * (K_vac r * s₀) := by
      rw [hsq, div_mul_cancel₀ _ hE2.ne']
    rw [hE4']; field_simp [hlam.ne']
  have hd := singleGradLivingE_hasDerivAt hr0 hlam (s₀ := s₀) (E₄ := E₄)
  have hderiv_eq : deriv (singleGradLivingE r s₀ E₄) lam_frz =
      lam_frz ^ 2 * (D_clr r s_star - K_vac r * s_star) := by
    rw [hd.deriv, hE4_eq]; ring
  constructor
  · intro hgt
    have hdpos : 0 < deriv (singleGradLivingE r s₀ E₄) lam_frz := by
      rw [hderiv_eq]; exact mul_pos (sq_pos_of_pos hlam) (by linarith)
    refine ⟨hdpos, ?_⟩
    have hts := hasDerivAt_iff_tendsto_slope.mp hd
    rw [← hd.deriv] at hts
    have hts_l := hts.mono_left (nhdsWithin_mono lam_frz (fun x hx => (mem_Iio.mp hx).ne))
    have hev := hts_l.eventually (Ioi_mem_nhds hdpos)
    have hev2 := hev.and (Ioo_mem_nhdsLT hlam)
    obtain ⟨lam, hslope_pos, hlam0, hlam_lt⟩ := hev2.exists
    rw [slope_def_field] at hslope_pos
    have hneg : lam - lam_frz < 0 := by linarith
    have hlt := (div_pos_iff.mp hslope_pos).resolve_left (fun h => not_lt_of_gt hneg h.2)
    exact ⟨lam, hlam0, hlam_lt, by linarith [hlt.1]⟩
  · intro hlt
    have hdneg : deriv (singleGradLivingE r s₀ E₄) lam_frz < 0 := by
      rw [hderiv_eq]; exact mul_neg_of_pos_of_neg (sq_pos_of_pos hlam) (by linarith)
    refine ⟨hdneg, ?_⟩
    have hts := hasDerivAt_iff_tendsto_slope.mp hd
    rw [← hd.deriv] at hts
    have hts_r := hts.mono_left (nhdsWithin_mono lam_frz (fun x hx => (mem_Ioi.mp hx).ne'))
    have hev := hts_r.eventually (Iio_mem_nhds hdneg)
    obtain ⟨lam, hslope_neg, hlam_gt⟩ := (hev.and self_mem_nhdsWithin).exists
    rw [slope_def_field] at hslope_neg
    have hpos : 0 < lam - lam_frz := by linarith
    have hnum := (div_neg_iff.mp hslope_neg).resolve_left (fun h => not_lt_of_gt hpos h.2)
    exact ⟨lam, hlam_gt, by linarith [hnum.1]⟩

/-- **Corrected Discrete Core-Arrest Velocity & Integrated Displacement Bounds:**
in any inner product space `E`, if a unit rotor `u_i` has degree `|N_i| ≤ z`, weights `w > 0`,
and incident couplings `0 ≤ K_e ≤ ε`, then:
(a) pure 2-derivative tangent torque obeys `‖P_{u_i}(w ∑ K_e u_j)‖ ≤ w * z * ε`;
(b) with 4-derivative Skyrme force `F₄`, total velocity obeys `‖P_{u_i}(w ∑ K_e u_j) + F₄‖ ≤ w * z * ε + ‖F₄‖`;
(c) along any `C¹` trajectory on `[0, T]` with velocity norm `≤ V_max`, `‖u(T) - u(0)‖ ≤ V_max * T`. -/
theorem discrete_core_arrest_velocity_and_displacement {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {ι : Type*} (N : Finset ι)
    (u_i : E) (u_nb : ι → E) (K : ι → ℝ) (F₄ : E) (w ε : ℝ)
    (hw : 0 ≤ w) (_hε : 0 ≤ ε)
    (hu_i : ‖u_i‖ = 1) (hu_nb : ∀ j ∈ N, ‖u_nb j‖ = 1)
    (hK : ∀ j ∈ N, 0 ≤ K j ∧ K j ≤ ε) :
    let torque := ∑ j ∈ N, (w * K j) • (u_nb j - (inner ℝ u_i (u_nb j)) • u_i)
    ‖torque‖ ≤ w * (N.card : ℝ) * ε ∧
    ‖torque + F₄‖ ≤ w * (N.card : ℝ) * ε + ‖F₄‖ := by
  intro torque
  have hproj : ∀ j ∈ N, ‖u_nb j - (inner ℝ u_i (u_nb j)) • u_i‖ ≤ 1 := by
    intro j hj
    have hsq : ‖u_nb j - (inner ℝ u_i (u_nb j)) • u_i‖ ^ 2 =
        1 - (inner ℝ u_i (u_nb j)) ^ 2 := by
      rw [norm_sub_sq_real, norm_smul, Real.norm_eq_abs, hu_i, mul_one, sq_abs,
        hu_nb j hj, real_inner_smul_right, real_inner_comm (u_nb j) u_i]
      ring
    have hle1 : ‖u_nb j - (inner ℝ u_i (u_nb j)) • u_i‖ ^ 2 ≤ 1 := by
      nlinarith [sq_nonneg (inner ℝ u_i (u_nb j))]
    nlinarith [norm_nonneg (u_nb j - (inner ℝ u_i (u_nb j)) • u_i)]
  have hnorm : ‖torque‖ ≤ w * (N.card : ℝ) * ε := by
    calc ‖torque‖
        ≤ ∑ j ∈ N, ‖(w * K j) • (u_nb j - (inner ℝ u_i (u_nb j)) • u_i)‖ := norm_sum_le _ _
      _ ≤ ∑ j ∈ N, (w * ε) := by
          refine Finset.sum_le_sum fun j hj => ?_
          rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (mul_nonneg hw (hK j hj).1)]
          calc w * K j * ‖u_nb j - (inner ℝ u_i (u_nb j)) • u_i‖
              ≤ w * K j * 1 := mul_le_mul_of_nonneg_left (hproj j hj) (mul_nonneg hw (hK j hj).1)
            _ = w * K j := mul_one _
            _ ≤ w * ε := mul_le_mul_of_nonneg_left (hK j hj).2 hw
      _ = w * (N.card : ℝ) * ε := by
          rw [Finset.sum_const, nsmul_eq_mul]; ring
  exact ⟨hnorm, le_trans (norm_add_le torque F₄) (by linarith)⟩

theorem core_arrest_displacement {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {u u' : ℝ → E} {T V_max : ℝ} (hT : 0 ≤ T)
    (hd : ∀ t ∈ Icc 0 T, HasDerivWithinAt u (u' t) (Icc 0 T) t)
    (hb : ∀ t ∈ Icc 0 T, ‖u' t‖ ≤ V_max) :
    ‖u T - u 0‖ ≤ V_max * T := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := u) (f' := u') (s := Icc 0 T) (C := V_max)
    (fun t ht => hd t ht) (fun t ht => hb t ht) (convex_Icc 0 T)
    ⟨le_rfl, hT⟩ ⟨hT, le_rfl⟩
  simpa [Real.norm_eq_abs, abs_of_nonneg hT, sub_zero] using h

/-- **Trajectory-Level Discrete Core-Arrest Displacement Corollary (Arbitrary Mobility `Γ ≥ 0`):**
composes `discrete_core_arrest_velocity_and_displacement` with `core_arrest_displacement` along any
unit-rotor evolution `u̇(t) = Γ • (torque(t) + F₄(t))` on `[0, T]` with incident couplings
`0 ≤ K_e(t) ≤ ε` and `‖F₄(t)‖ ≤ F_max`, giving `‖u T - u 0‖ ≤ Γ * (w * |N| * ε + F_max) * T`. -/
theorem discrete_core_arrest_trajectory {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {ι : Type*} (N : Finset ι)
    (u : ℝ → E) (u_nb : ℝ → ι → E) (K : ℝ → ι → ℝ) (F₄ : ℝ → E)
    (Γ w ε F_max T : ℝ)
    (hΓ : 0 ≤ Γ) (hw : 0 ≤ w) (hε : 0 ≤ ε) (hT : 0 ≤ T)
    (hu : ∀ t ∈ Icc 0 T, ‖u t‖ = 1)
    (hunb : ∀ t ∈ Icc 0 T, ∀ j ∈ N, ‖u_nb t j‖ = 1)
    (hK : ∀ t ∈ Icc 0 T, ∀ j ∈ N, 0 ≤ K t j ∧ K t j ≤ ε)
    (hF4 : ∀ t ∈ Icc 0 T, ‖F₄ t‖ ≤ F_max)
    (hode : ∀ t ∈ Icc 0 T,
      HasDerivWithinAt u
        (Γ • ((∑ j ∈ N, (w * K t j) • (u_nb t j - (inner ℝ (u t) (u_nb t j)) • u t)) + F₄ t))
        (Icc 0 T) t) :
    ‖u T - u 0‖ ≤ Γ * (w * (N.card : ℝ) * ε + F_max) * T := by
  refine core_arrest_displacement hT hode fun t ht => ?_
  rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hΓ]
  have hv := (discrete_core_arrest_velocity_and_displacement N (u t) (u_nb t) (K t) (F₄ t)
    w ε hw hε (hu t ht) (hunb t ht) (hK t ht)).2
  have hF := hF4 t ht
  exact mul_le_mul_of_nonneg_left (by linarith) hΓ

/-- **PART 3 HEADLINE THEOREM (`living_skyrme_virial_and_variational_mass_law`):** -/
theorem living_skyrme_virial_and_variational_mass_law :
    (∀ E₂ E₄ : ℝ, 0 < E₂ → 0 < E₄ →
      let lamStar := Real.sqrt (E₄ / E₂)
      0 < lamStar ∧ lamStar * E₂ = E₄ / lamStar ∧
      frozenSkyrmeE E₂ E₄ lamStar = 2 * Real.sqrt (E₂ * E₄) ∧
      (∀ lam : ℝ, 0 < lam → lam ≠ lamStar →
        frozenSkyrmeE E₂ E₄ lamStar < frozenSkyrmeE E₂ E₄ lam)) ∧
    (∀ (r E₄ : ℝ) (ι : Type) (I : Finset ι) (s : ι → ℝ),
      4 < r → 0 < E₄ → (∀ x ∈ I, 0 ≤ s x) → (∃ x ∈ I, 0 < s x) →
      let lam_frz := Real.sqrt (E₄ / (K_vac r * ∑ x ∈ I, s x))
      ∃ lam_live : ℝ, 0 < lam_live ∧
        (∀ lam : ℝ, 0 < lam →
          livingSkyrmeProfileE I r s E₄ lam_live ≤ livingSkyrmeProfileE I r s E₄ lam) ∧
        livingSkyrmeProfileE I r s E₄ lam_live < frozenSkyrmeProfileE I r s E₄ lam_frz) ∧
    (∀ r : ℝ, 4 < r →
      (∃ s_c : ℝ, 0 < s_c ∧ s_c < s_melt r ∧ ∀ s : ℝ, 0 < s → s < s_c → K_vac r * s < D_clr r s) ∧
      (∀ s : ℝ, s_melt r ≤ s → 3 * B_bag r / K_vac r < s → D_clr r s < K_vac r * s)) ∧
    (∀ r s₀ E₄ : ℝ, 4 < r → 0 < s₀ → 0 < E₄ →
      let lam_frz := Real.sqrt (E₄ / (K_vac r * s₀))
      let s_star := s₀ / lam_frz ^ 2
      (K_vac r * s_star < D_clr r s_star →
        0 < deriv (singleGradLivingE r s₀ E₄) lam_frz ∧
        ∃ lam : ℝ, 0 < lam ∧ lam < lam_frz ∧
          singleGradLivingE r s₀ E₄ lam < singleGradLivingE r s₀ E₄ lam_frz) ∧
      (D_clr r s_star < K_vac r * s_star →
        deriv (singleGradLivingE r s₀ E₄) lam_frz < 0 ∧
        ∃ lam : ℝ, lam_frz < lam ∧
          singleGradLivingE r s₀ E₄ lam < singleGradLivingE r s₀ E₄ lam_frz)) ∧
    (∀ (E : Type) [NormedAddCommGroup E] [InnerProductSpace ℝ E] (ι : Type) (N : Finset ι)
      (u_i : E) (u_nb : ι → E) (K : ι → ℝ) (F₄ : E) (w ε : ℝ),
      0 ≤ w → 0 ≤ ε → ‖u_i‖ = 1 → (∀ j ∈ N, ‖u_nb j‖ = 1) →
      (∀ j ∈ N, 0 ≤ K j ∧ K j ≤ ε) →
      let torque := ∑ j ∈ N, (w * K j) • (u_nb j - (inner ℝ u_i (u_nb j)) • u_i)
      ‖torque‖ ≤ w * (N.card : ℝ) * ε ∧ ‖torque + F₄‖ ≤ w * (N.card : ℝ) * ε + ‖F₄‖) ∧
    (∀ (E : Type) [NormedAddCommGroup E] [InnerProductSpace ℝ E] (ι : Type) (N : Finset ι)
      (u : ℝ → E) (u_nb : ℝ → ι → E) (K : ℝ → ι → ℝ) (F₄ : ℝ → E) (Γ w ε F_max T : ℝ),
      0 ≤ Γ → 0 ≤ w → 0 ≤ ε → 0 ≤ T →
      (∀ t ∈ Icc 0 T, ‖u t‖ = 1) →
      (∀ t ∈ Icc 0 T, ∀ j ∈ N, ‖u_nb t j‖ = 1) →
      (∀ t ∈ Icc 0 T, ∀ j ∈ N, 0 ≤ K t j ∧ K t j ≤ ε) →
      (∀ t ∈ Icc 0 T, ‖F₄ t‖ ≤ F_max) →
      (∀ t ∈ Icc 0 T,
        HasDerivWithinAt u
          (Γ • ((∑ j ∈ N, (w * K t j) • (u_nb t j - (inner ℝ (u t) (u_nb t j)) • u t)) + F₄ t))
          (Icc 0 T) t) →
      ‖u T - u 0‖ ≤ Γ * (w * (N.card : ℝ) * ε + F_max) * T) := by
  refine ⟨fun E₂ E₄ h2 h4 => frozen_skyrme_virial_unique_min h2 h4,
    fun r E₄ ι I s hr hE4 hs hnt => (living_skyrme_exists_min_and_strict_mass_reduction I hr hE4 hs hnt).2,
    fun r hr => ⟨living_virial_weak_gradient_contraction hr,
      fun s hm hbig => living_virial_deep_melted_expansion hr hm hbig⟩,
    fun r s₀ E₄ hr hs₀ hE4 => dual_radius_shift_regimes hr hs₀ hE4,
    fun E _ _ ι N u_i u_nb K F₄ w ε hw hε hui hunb hK =>
      discrete_core_arrest_velocity_and_displacement N u_i u_nb K F₄ w ε hw hε hui hunb hK,
    fun E _ _ ι N u u_nb K F₄ Γ w ε F_max T hΓ hw hε hT hu hunb hK hF4 hode =>
      discrete_core_arrest_trajectory N u u_nb K F₄ Γ w ε F_max T hΓ hw hε hT hu hunb hK hF4 hode⟩

end SkyrmeVirialMassAndCoreArrest

/-! ##########################################################################################
    PART 4: POLYNOMIAL-EXTENSION OCTANT QUARTIC, CONSTRUCTIVE KUHN-SIMPLEX DISCRETE
    DEGREE–ENERGY BOUND ON `(ZMod L)³` & ORIENTED DISCRETE `U(1)` VORTEX CLOSURE
    ########################################################################################## -/

section DiscreteBivectorDegreeAndVortexClosure

/-- 3D dot product on `Fin 3 → ℝ`. -/
def vdot3 (a b : Fin 3 → ℝ) : ℝ := a 0 * b 0 + a 1 * b 1 + a 2 * b 2

/-- 3D cross product on `Fin 3 → ℝ`. -/
def vcross3 (a b : Fin 3 → ℝ) : Fin 3 → ℝ
  | ⟨0, _⟩ => a 1 * b 2 - a 2 * b 1
  | ⟨1, _⟩ => a 2 * b 0 - a 0 * b 2
  | ⟨2, _⟩ => a 0 * b 1 - a 1 * b 0

/-- 3D Euclidean norm squared. -/
def vnormSq3 (a : Fin 3 → ℝ) : ℝ := vdot3 a a

/-- 3D scalar triple product `det(v₁, v₂, v₃) = v₁ · (v₂ × v₃)`. -/
def vdet3 (v₁ v₂ v₃ : Fin 3 → ℝ) : ℝ := vdot3 v₁ (vcross3 v₂ v₃)

/-- Polynomial extension of the Skyrme octant bivector density:
`P_sky(x, y, z) = 1 - (x·y)² - (x·z)² - (y·z)² + 2 (x·y)(x·z)(y·z)`. -/
def skyrmePoly (x y z : Fin 4 → ℝ) : ℝ :=
  1 - (qdot4 x y) ^ 2 - (qdot4 x z) ^ 2 - (qdot4 y z) ^ 2 +
    2 * qdot4 x y * qdot4 x z * qdot4 y z

/-- Explicit ambient gradient of `skyrmePoly` with respect to `x`:
`g_x = 2 (BC - A) y + 2 (AC - B) z`. -/
def skyrmePolyGradX (x y z : Fin 4 → ℝ) (k : Fin 4) : ℝ :=
  2 * (qdot4 x z * qdot4 y z - qdot4 x y) * y k +
    2 * (qdot4 x y * qdot4 y z - qdot4 x z) * z k

/-- Exact `Cl(0,4)` chordal bivector squared area `‖(y - x) ∧ (z - x)‖² = 4 Area(△(x, y, z))²`
on unit quaternions `x, y, z ∈ S³`:
`P_ch(x, y, z) = 4 (1 - A)(1 - B) - (1 - A - B + C)²` (`A = x·y, B = x·z, C = y·z`). -/
def chordalBivectorPoly (x y z : Fin 4 → ℝ) : ℝ :=
  4 * (1 - qdot4 x y) * (1 - qdot4 x z) - (1 - qdot4 x y - qdot4 x z + qdot4 y z) ^ 2

/-- Explicit ambient gradient of `chordalBivectorPoly` with respect to `x`:
`g_x = 2 (B + C - A - 1) y + 2 (A + C - B - 1) z`. -/
def chordalBivectorGradX (x y z : Fin 4 → ℝ) (k : Fin 4) : ℝ :=
  2 * (qdot4 x z + qdot4 y z - qdot4 x y - 1) * y k +
    2 * (qdot4 x y + qdot4 y z - qdot4 x z - 1) * z k

/-- Exact `3D` Cauchy–Schwarz `|a · b|² ≤ ‖a‖² ‖b‖²`. -/
lemma vdot3_sq_le (a b : Fin 3 → ℝ) :
    (vdot3 a b) ^ 2 ≤ vnormSq3 a * vnormSq3 b := by
  unfold vnormSq3; unfold vdot3
  have hlag : (a 0 * a 0 + a 1 * a 1 + a 2 * a 2) * (b 0 * b 0 + b 1 * b 1 + b 2 * b 2) -
      (a 0 * b 0 + a 1 * b 1 + a 2 * b 2) ^ 2 =
      (a 1 * b 2 - a 2 * b 1) ^ 2 + (a 2 * b 0 - a 0 * b 2) ^ 2 + (a 0 * b 1 - a 1 * b 0) ^ 2 := by
    ring
  have hsq : 0 ≤ (a 1 * b 2 - a 2 * b 1) ^ 2 + (a 2 * b 0 - a 0 * b 2) ^ 2 +
      (a 0 * b 1 - a 1 * b 0) ^ 2 := by positivity
  linarith

/-- **Exact 3-Vector Algebraic Bogomol'nyi–Faddeev Bound:** -/
theorem algebraic_bogomolnyi_faddeev_bound (v₁ v₂ v₃ : Fin 3 → ℝ) {a b : ℝ}
    (ha : 0 < a) (hb : 0 < b) :
    6 * Real.sqrt (a * b) * |vdet3 v₁ v₂ v₃| ≤
      a * (vnormSq3 v₁ + vnormSq3 v₂ + vnormSq3 v₃) +
      b * (vnormSq3 (vcross3 v₁ v₂) + vnormSq3 (vcross3 v₂ v₃) + vnormSq3 (vcross3 v₃ v₁)) := by
  have hstep : ∀ u w : Fin 3 → ℝ,
      2 * Real.sqrt (a * b) * |vdot3 u w| ≤ a * vnormSq3 u + b * vnormSq3 w := by
    intro u w
    have hcs := vdot3_sq_le u w
    have hnn1 : 0 ≤ a * vnormSq3 u := mul_nonneg ha.le (by unfold vnormSq3 vdot3; nlinarith)
    have hnn2 : 0 ≤ b * vnormSq3 w := mul_nonneg hb.le (by unfold vnormSq3 vdot3; nlinarith)
    have hprod : (2 * Real.sqrt (a * b) * |vdot3 u w|) ^ 2 ≤ (a * vnormSq3 u + b * vnormSq3 w) ^ 2 := by
      have hsq1 : (2 * Real.sqrt (a * b) * |vdot3 u w|) ^ 2 = 4 * (a * b) * (vdot3 u w) ^ 2 := by
        rw [mul_pow, mul_pow, Real.sq_sqrt (mul_pos ha hb).le, sq_abs]; ring
      rw [hsq1]
      have h1 : 4 * (a * b) * (vdot3 u w) ^ 2 ≤ 4 * (a * b) * (vnormSq3 u * vnormSq3 w) :=
        mul_le_mul_of_nonneg_left hcs (by positivity)
      nlinarith [sq_nonneg (a * vnormSq3 u - b * vnormSq3 w)]
    nlinarith [mul_nonneg (mul_nonneg two_pos.le (Real.sqrt_nonneg (a * b))) (abs_nonneg (vdot3 u w))]
  have h1 := hstep v₁ (vcross3 v₂ v₃)
  have h2 := hstep v₂ (vcross3 v₃ v₁)
  have h3 := hstep v₃ (vcross3 v₁ v₂)
  have heq2 : vdot3 v₂ (vcross3 v₃ v₁) = vdet3 v₁ v₂ v₃ := by
    unfold vdet3 vdot3 vcross3; simp; ring
  have heq3 : vdot3 v₃ (vcross3 v₁ v₂) = vdet3 v₁ v₂ v₃ := by
    unfold vdet3 vdot3 vcross3; simp; ring
  rw [heq2] at h2; rw [heq3] at h3
  unfold vdet3 at h1 h2 h3 ⊢
  linarith

/-- **Exact Unit-Quaternion Polynomial-Extension Identity:**
for ALL unit quaternions `x, y, z ∈ S³`,
`‖Im(x† y) × Im(x† z)‖² = 1 - (x·y)² - (x·z)² - (y·z)² + 2(x·y)(x·z)(y·z)`. -/
theorem skyrme_cross_eq_poly {x y z : Fin 4 → ℝ}
    (hx : qdot4 x x = 1) (hy : qdot4 y y = 1) (hz : qdot4 z z = 1) :
    vnormSq3 (vcross3 (qImMul x y) (qImMul x z)) = skyrmePoly x y z := by
  have hI : ∀ (x0 x1 x2 x3 y0 y1 y2 y3 z0 z1 z2 z3 : ℝ),
      let Nx := x0^2 + x1^2 + x2^2 + x3^2
      let Ny := y0^2 + y1^2 + y2^2 + y3^2
      let Nz := z0^2 + z1^2 + z2^2 + z3^2
      let A := x0*y0 + x1*y1 + x2*y2 + x3*y3
      let B := x0*z0 + x1*z1 + x2*z2 + x3*z3
      let C := y0*z0 + y1*z1 + y2*z2 + y3*z3
      let u0 := x0*y1 - x1*y0 - x2*y3 + x3*y2
      let u1 := x0*y2 + x1*y3 - x2*y0 - x3*y1
      let u2 := x0*y3 - x1*y2 + x2*y1 - x3*y0
      let v0 := x0*z1 - x1*z0 - x2*z3 + x3*z2
      let v1 := x0*z2 + x1*z3 - x2*z0 - x3*z1
      let v2 := x0*z3 - x1*z2 + x2*z1 - x3*z0
      (u1*v2 - u2*v1)^2 + (u2*v0 - u0*v2)^2 + (u0*v1 - u1*v0)^2 =
        Nx * (Nx * Ny * Nz - A^2 * Nz - B^2 * Ny - C^2 * Nx + 2 * A * B * C) := by
    intros; ring
  have hspec := hI (x 0) (x 1) (x 2) (x 3) (y 0) (y 1) (y 2) (y 3) (z 0) (z 1) (z 2) (z 3)
  dsimp only at hspec
  unfold qdot4 at hx hy hz
  dsimp only [vnormSq3, vdot3, vcross3, qImMul, skyrmePoly, qdot4]
  have hx' : x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 = 1 := by linarith
  have hy' : y 0 ^ 2 + y 1 ^ 2 + y 2 ^ 2 + y 3 ^ 2 = 1 := by linarith
  have hz' : z 0 ^ 2 + z 1 ^ 2 + z 2 ^ 2 + z 3 ^ 2 = 1 := by linarith
  rw [hx', hy', hz'] at hspec
  linarith

/-- **Antipodal Sign-Flip Blindness & Checkerboard Counterexample (`[B2]`):**
`skyrmePoly` is invariant under independent sign flips `x ↦ -x`, `y ↦ -y`, `z ↦ -z`, and vanishes
identically (`= 0`) on EVERY arbitrary-sign checkerboard `q_i = ε_i • q_0` (`ε_i ∈ {-1, +1}`)! -/
theorem skyrme_poly_antipodal_blindness_and_checkerboard
    (x y z q₀ : Fin 4 → ℝ) (hq₀ : qdot4 q₀ q₀ = 1) (εx εy εz : ℝ)
    (hεx : εx ^ 2 = 1) (hεy : εy ^ 2 = 1) (hεz : εz ^ 2 = 1) :
    skyrmePoly (-x) y z = skyrmePoly x y z ∧
    skyrmePoly x (-y) z = skyrmePoly x y z ∧
    skyrmePoly x y (-z) = skyrmePoly x y z ∧
    skyrmePoly (εx • q₀) (εy • q₀) (εz • q₀) = 0 := by
  unfold skyrmePoly qdot4 at *
  refine ⟨by simp; ring, by simp; ring, by simp; ring, ?_⟩
  simp only [Pi.smul_apply, smul_eq_mul]
  have h1 : εx * q₀ 0 * (εy * q₀ 0) + εx * q₀ 1 * (εy * q₀ 1) +
      εx * q₀ 2 * (εy * q₀ 2) + εx * q₀ 3 * (εy * q₀ 3) = εx * εy := by
    linear_combination (εx * εy) * hq₀
  have h2 : εx * q₀ 0 * (εz * q₀ 0) + εx * q₀ 1 * (εz * q₀ 1) +
      εx * q₀ 2 * (εz * q₀ 2) + εx * q₀ 3 * (εz * q₀ 3) = εx * εz := by
    linear_combination (εx * εz) * hq₀
  have h3 : εy * q₀ 0 * (εz * q₀ 0) + εy * q₀ 1 * (εz * q₀ 1) +
      εy * q₀ 2 * (εz * q₀ 2) + εy * q₀ 3 * (εz * q₀ 3) = εy * εz := by
    linear_combination (εy * εz) * hq₀
  rw [h1, h2, h3]
  calc 1 - (εx * εy) ^ 2 - (εx * εz) ^ 2 - (εy * εz) ^ 2 + 2 * (εx * εy) * (εx * εz) * (εy * εz)
      = 1 - εx ^ 2 * εy ^ 2 - εx ^ 2 * εz ^ 2 - εy ^ 2 * εz ^ 2 + 2 * εx ^ 2 * εy ^ 2 * εz ^ 2 := by ring
    _ = 0 := by rw [hεx, hεy, hεz]; norm_num

/-- **Exact Ambient Directional Derivative of `skyrmePoly` (`g_x = 2(BC - A)y + 2(AC - B)z`):** -/
theorem skyrmePoly_hasDerivAt_line (x dx y z : Fin 4 → ℝ) :
    HasDerivAt (fun t : ℝ => skyrmePoly (x + t • dx) y z)
      (qdot4 (skyrmePolyGradX x y z) dx) 0 := by
  have hA : HasDerivAt (fun t : ℝ => qdot4 (x + t • dx) y) (qdot4 dx y) 0 := by
    have heq : (fun t : ℝ => qdot4 (x + t • dx) y) = fun t => qdot4 x y + t * qdot4 dx y := by
      funext t; unfold qdot4; simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [heq]
    convert (hasDerivAt_const (0 : ℝ) (qdot4 x y)).add ((hasDerivAt_id (0 : ℝ)).mul_const (qdot4 dx y)) using 1
    ring
  have hB : HasDerivAt (fun t : ℝ => qdot4 (x + t • dx) z) (qdot4 dx z) 0 := by
    have heq : (fun t : ℝ => qdot4 (x + t • dx) z) = fun t => qdot4 x z + t * qdot4 dx z := by
      funext t; unfold qdot4; simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [heq]
    convert (hasDerivAt_const (0 : ℝ) (qdot4 x z)).add ((hasDerivAt_id (0 : ℝ)).mul_const (qdot4 dx z)) using 1
    ring
  unfold skyrmePoly
  have h1 := ((hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub (hA.pow 2)).sub (hB.pow 2)
  have h2 := h1.sub (hasDerivAt_const (0 : ℝ) ((qdot4 y z) ^ 2))
  have h3 := h2.add (((hA.const_mul 2).mul hB).mul_const (qdot4 y z))
  convert h3 using 1
  simp only [zero_smul, add_zero]
  unfold skyrmePolyGradX qdot4
  ring

private lemma qImMul_dot_eq {x y z : Fin 4 → ℝ} (hx : qdot4 x x = 1) :
    vdot3 (qImMul x y) (qImMul x z) = qdot4 y z - qdot4 x y * qdot4 x z := by
  have hpol : vdot3 (qImMul x y) (qImMul x z) + qdot4 x y * qdot4 x z =
      qdot4 x x * qdot4 y z := by
    dsimp only [vdot3, qImMul, qdot4]; ring
  rw [hx, one_mul] at hpol
  linarith

/-- **Exact `Cl(0,4)` Chordal Bivector Cauchy–Binet Decomposition & Domination Theorem:**
for ALL unit quaternions `x, y, z ∈ S³`,
`chordalBivectorPoly x y z = skyrmePoly x y z + 2 (1 - A)(1 - B)(1 - C)`
`= skyrmePoly x y z + ‖(1 - A) Im(x† z) - (1 - B) Im(x† y)‖² ≥ skyrmePoly x y z`,
and `chordalBivectorPoly` is completely symmetric in `(x, y, z)`. -/
theorem chordal_bivector_eq_sin_add_antipodal_penalty {x y z : Fin 4 → ℝ}
    (hx : qdot4 x x = 1) (hy : qdot4 y y = 1) (hz : qdot4 z z = 1) :
    chordalBivectorPoly x y z =
      skyrmePoly x y z + 2 * (1 - qdot4 x y) * (1 - qdot4 x z) * (1 - qdot4 y z) ∧
    2 * (1 - qdot4 x y) * (1 - qdot4 x z) * (1 - qdot4 y z) =
      vnormSq3 (fun k => (1 - qdot4 x y) * qImMul x z k - (1 - qdot4 x z) * qImMul x y k) ∧
    skyrmePoly x y z ≤ chordalBivectorPoly x y z ∧
    chordalBivectorPoly x y z = chordalBivectorPoly x z y ∧
    chordalBivectorPoly x y z = chordalBivectorPoly y z x := by
  have hdiff : chordalBivectorPoly x y z =
      skyrmePoly x y z + 2 * (1 - qdot4 x y) * (1 - qdot4 x z) * (1 - qdot4 y z) := by
    unfold chordalBivectorPoly skyrmePoly; ring
  have hpen : 2 * (1 - qdot4 x y) * (1 - qdot4 x z) * (1 - qdot4 y z) =
      vnormSq3 (fun k => (1 - qdot4 x y) * qImMul x z k - (1 - qdot4 x z) * qImMul x y k) := by
    have hu := qImMul_dot_eq (x := x) (y := y) (z := y) hx
    have hv := qImMul_dot_eq (x := x) (y := z) (z := z) hx
    have huv := qImMul_dot_eq (x := x) (y := y) (z := z) hx
    rw [hy] at hu; rw [hz] at hv
    have hexp : vnormSq3 (fun k => (1 - qdot4 x y) * qImMul x z k - (1 - qdot4 x z) * qImMul x y k) =
        (1 - qdot4 x y) ^ 2 * vdot3 (qImMul x z) (qImMul x z) +
        (1 - qdot4 x z) ^ 2 * vdot3 (qImMul x y) (qImMul x y) -
        2 * (1 - qdot4 x y) * (1 - qdot4 x z) * vdot3 (qImMul x y) (qImMul x z) := by
      unfold vnormSq3 vdot3; ring
    rw [hexp, hu, hv, huv]; ring
  have hnn : 0 ≤ vnormSq3 (fun k => (1 - qdot4 x y) * qImMul x z k - (1 - qdot4 x z) * qImMul x y k) := by
    unfold vnormSq3 vdot3; nlinarith
  have hsym1 : chordalBivectorPoly x y z = chordalBivectorPoly x z y := by
    unfold chordalBivectorPoly qdot4; ring
  have hsym2 : chordalBivectorPoly x y z = chordalBivectorPoly y z x := by
    unfold chordalBivectorPoly qdot4; ring
  exact ⟨hdiff, hpen, by linarith, hsym1, hsym2⟩

/-- **Explicit Rational Witness that `chordalBivectorPoly` Breaks Antipodal Blindness:**
at unit quaternions `x = (1, 0, 0, 0)`, `y = (3/5, 4/5, 0, 0)`, `z = (0, 0, 1, 0)`,
`skyrmePoly` is blind to `y ↦ -y`, whereas `chordalBivectorPoly` strictly jumps from `36/25` to `96/25`! -/
theorem chordalBivectorPoly_breaks_antipodal_blindness :
    let x : Fin 4 → ℝ := ![1, 0, 0, 0]
    let y : Fin 4 → ℝ := ![3 / 5, 4 / 5, 0, 0]
    let z : Fin 4 → ℝ := ![0, 0, 1, 0]
    qdot4 x x = 1 ∧ qdot4 y y = 1 ∧ qdot4 z z = 1 ∧
    skyrmePoly x (-y) z = skyrmePoly x y z ∧
    chordalBivectorPoly x y z = 36 / 25 ∧
    chordalBivectorPoly x (-y) z = 96 / 25 ∧
    chordalBivectorPoly x y z < chordalBivectorPoly x (-y) z := by
  dsimp only
  unfold skyrmePoly chordalBivectorPoly qdot4
  simp only [Pi.neg_apply, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
  norm_num

/-- **Exact Ambient Directional Derivative of `chordalBivectorPoly`:** -/
theorem chordalBivectorPoly_hasDerivAt_line (x dx y z : Fin 4 → ℝ) :
    HasDerivAt (fun t : ℝ => chordalBivectorPoly (x + t • dx) y z)
      (qdot4 (chordalBivectorGradX x y z) dx) 0 := by
  have hA : HasDerivAt (fun t : ℝ => qdot4 (x + t • dx) y) (qdot4 dx y) 0 := by
    have heq : (fun t : ℝ => qdot4 (x + t • dx) y) = fun t => qdot4 x y + t * qdot4 dx y := by
      funext t; unfold qdot4; simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [heq]
    convert (hasDerivAt_const (0 : ℝ) (qdot4 x y)).add ((hasDerivAt_id (0 : ℝ)).mul_const (qdot4 dx y)) using 1
    ring
  have hB : HasDerivAt (fun t : ℝ => qdot4 (x + t • dx) z) (qdot4 dx z) 0 := by
    have heq : (fun t : ℝ => qdot4 (x + t • dx) z) = fun t => qdot4 x z + t * qdot4 dx z := by
      funext t; unfold qdot4; simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [heq]
    convert (hasDerivAt_const (0 : ℝ) (qdot4 x z)).add ((hasDerivAt_id (0 : ℝ)).mul_const (qdot4 dx z)) using 1
    ring
  unfold chordalBivectorPoly
  have h1A := (hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub hA
  have h1B := (hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub hB
  have hlin := (((hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub hA).sub hB).add
    (hasDerivAt_const (0 : ℝ) (qdot4 y z))
  have htot := ((h1A.const_mul 4).mul h1B).sub (hlin.pow 2)
  convert htot using 1
  simp only [Pi.sub_apply, Pi.add_apply, zero_smul, add_zero]
  unfold chordalBivectorGradX qdot4
  ring

/-- `4 × 4` matrix formed by four quaternions `[q₀, q₁, q₂, q₃]` as rows. -/
def quatMat4 (q₀ q₁ q₂ q₃ : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  ![q₀, q₁, q₂, q₃]

private lemma det_fin4_expand (M : Matrix (Fin 4) (Fin 4) ℝ) :
    M.det =
      M 0 0 * (M 1 1 * (M 2 2 * M 3 3 - M 2 3 * M 3 2) - M 1 2 * (M 2 1 * M 3 3 - M 2 3 * M 3 1) +
               M 1 3 * (M 2 1 * M 3 2 - M 2 2 * M 3 1)) -
      M 0 1 * (M 1 0 * (M 2 2 * M 3 3 - M 2 3 * M 3 2) - M 1 2 * (M 2 0 * M 3 3 - M 2 3 * M 3 0) +
               M 1 3 * (M 2 0 * M 3 2 - M 2 2 * M 3 0)) +
      M 0 2 * (M 1 0 * (M 2 1 * M 3 3 - M 2 3 * M 3 1) - M 1 1 * (M 2 0 * M 3 3 - M 2 3 * M 3 0) +
               M 1 3 * (M 2 0 * M 3 1 - M 2 1 * M 3 0)) -
      M 0 3 * (M 1 0 * (M 2 1 * M 3 2 - M 2 2 * M 3 1) - M 1 1 * (M 2 0 * M 3 2 - M 2 2 * M 3 0) +
               M 1 2 * (M 2 0 * M 3 1 - M 2 1 * M 3 0)) := by
  rw [Matrix.det_succ_row_zero, Fin.sum_univ_four]
  simp only [Matrix.submatrix_apply, Matrix.det_fin_three, Fin.isValue]
  have s0 : (0 : Fin 3).succ = (1 : Fin 4) := rfl
  have s1 : (1 : Fin 3).succ = (2 : Fin 4) := rfl
  have s2 : (2 : Fin 3).succ = (3 : Fin 4) := rfl
  have sa00 : (0 : Fin 4).succAbove 0 = 1 := rfl
  have sa01 : (0 : Fin 4).succAbove 1 = 2 := rfl
  have sa02 : (0 : Fin 4).succAbove 2 = 3 := rfl
  have sa10 : (1 : Fin 4).succAbove 0 = 0 := rfl
  have sa11 : (1 : Fin 4).succAbove 1 = 2 := rfl
  have sa12 : (1 : Fin 4).succAbove 2 = 3 := rfl
  have sa20 : (2 : Fin 4).succAbove 0 = 0 := rfl
  have sa21 : (2 : Fin 4).succAbove 1 = 1 := rfl
  have sa22 : (2 : Fin 4).succAbove 2 = 3 := rfl
  have sa30 : (3 : Fin 4).succAbove 0 = 0 := rfl
  have sa31 : (3 : Fin 4).succAbove 1 = 1 := rfl
  have sa32 : (3 : Fin 4).succAbove 2 = 2 := rfl
  rw [s0, s1, s2, sa00, sa01, sa02, sa10, sa11, sa12, sa20, sa21, sa22, sa30, sa31, sa32]
  norm_num
  ring

/-- Explicit `4 × 4` right-multiplication matrix representing `v ↦ q₁† v` (zero `![...]` reduction overhead). -/
private def qConjRightMat (q : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun i j =>
    match i, j with
    | ⟨0, _⟩, ⟨0, _⟩ =>  q 0 | ⟨0, _⟩, ⟨1, _⟩ => -q 1 | ⟨0, _⟩, ⟨2, _⟩ => -q 2 | ⟨0, _⟩, ⟨3, _⟩ => -q 3
    | ⟨1, _⟩, ⟨0, _⟩ =>  q 1 | ⟨1, _⟩, ⟨1, _⟩ =>  q 0 | ⟨1, _⟩, ⟨2, _⟩ => -q 3 | ⟨1, _⟩, ⟨3, _⟩ =>  q 2
    | ⟨2, _⟩, ⟨0, _⟩ =>  q 2 | ⟨2, _⟩, ⟨1, _⟩ =>  q 3 | ⟨2, _⟩, ⟨2, _⟩ =>  q 0 | ⟨2, _⟩, ⟨3, _⟩ => -q 1
    | ⟨3, _⟩, ⟨0, _⟩ =>  q 3 | ⟨3, _⟩, ⟨1, _⟩ => -q 2 | ⟨3, _⟩, ⟨2, _⟩ =>  q 1 | ⟨3, _⟩, ⟨3, _⟩ =>  q 0

private def quatMat4Fn (q₀ q₁ q₂ q₃ : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun i j =>
    match i with
    | ⟨0, _⟩ => q₀ j
    | ⟨1, _⟩ => q₁ j
    | ⟨2, _⟩ => q₂ j
    | ⟨3, _⟩ => q₃ j

private def e0Quat : Fin 4 → ℝ
  | ⟨0, _⟩ => 1
  | ⟨1, _⟩ => 0
  | ⟨2, _⟩ => 0
  | ⟨3, _⟩ => 0

private lemma qImMul_sub (x y z : Fin 4 → ℝ) (k : Fin 3) :
    qImMul x (y - z) k = qImMul x y k - qImMul x z k := by
  fin_cases k <;> (dsimp only [qImMul, Pi.sub_apply]; ring)

private lemma quatMat4_eq_fn (q₀ q₁ q₂ q₃ : Fin 4 → ℝ) :
    quatMat4 q₀ q₁ q₂ q₃ = quatMat4Fn q₀ q₁ q₂ q₃ := by
  ext i j
  fin_cases i <;> rfl

/-- **Constructive Kuhn-Simplex `4 × 4` Determinant Bound:**
for ALL unit quaternions `q₀, q₁, q₂, q₃ ∈ S³`,
`|(quatMat4 q₀ q₁ q₂ q₃).det| ≤ √(‖Im(q₁† q₀) × Im(q₁† q₂)‖² · 2(1 - q₂ · q₃))`,
equivalently `(quatMat4 q₀ q₁ q₂ q₃).det² ≤ ‖Im(q₁† q₀) × Im(q₁† q₂)‖² · 2(1 - q₂ · q₃)`. -/
theorem kuhn_simplex_det_sq_bound {q₀ q₁ q₂ q₃ : Fin 4 → ℝ}
    (_h0 : qdot4 q₀ q₀ = 1) (h1 : qdot4 q₁ q₁ = 1)
    (h2 : qdot4 q₂ q₂ = 1) (h3 : qdot4 q₃ q₃ = 1) :
    ((quatMat4 q₀ q₁ q₂ q₃).det) ^ 2 ≤
      vnormSq3 (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) * (2 * (1 - qdot4 q₂ q₃)) := by
  -- Step 1: Right multiplication by orthogonal matrix qConjRightMat q₁ turns row r into qConjMul q₁ (row r)!
  have hdet_eq : (quatMat4 q₀ q₁ q₂ q₃).det =
      -vdet3 (qImMul q₁ q₀) (qImMul q₁ q₂) (qImMul q₁ (q₃ - q₂)) := by
    have hLdet : (qConjRightMat q₁).det = 1 := by
      have hpoly : (qConjRightMat q₁).det = (qdot4 q₁ q₁) ^ 2 := by
        rw [det_fin4_expand]
        dsimp only [qConjRightMat, Matrix.of_apply]
        unfold qdot4
        ring
      rw [hpoly, h1, one_pow]
    have hmul : (quatMat4 q₀ q₁ q₂ q₃ * qConjRightMat q₁).det = (quatMat4 q₀ q₁ q₂ q₃).det := by
      rw [Matrix.det_mul, hLdet, mul_one]
    have hrow : ∀ v : Fin 4 → ℝ, ∀ j : Fin 4,
        (∑ k : Fin 4, v k * qConjRightMat q₁ k j) = qConjMul q₁ v j := by
      intro v j
      fin_cases j <;>
        (rw [Fin.sum_univ_four]; dsimp only [qConjRightMat, Matrix.of_apply, qConjMul, qImMul, qdot4]; ring)
    have hq1_self : ∀ j : Fin 4, qConjMul q₁ q₁ j = e0Quat j := by
      intro j
      fin_cases j
      · exact h1
      · dsimp only [qConjMul, qImMul, e0Quat]; ring
      · dsimp only [qConjMul, qImMul, e0Quat]; ring
      · dsimp only [qConjMul, qImMul, e0Quat]; ring
    have hML : quatMat4 q₀ q₁ q₂ q₃ * qConjRightMat q₁ =
        quatMat4Fn (qConjMul q₁ q₀) e0Quat (qConjMul q₁ q₂) (qConjMul q₁ q₃) := by
      ext i j
      rw [Matrix.mul_apply, quatMat4_eq_fn]
      fin_cases i
      · exact hrow q₀ j
      · dsimp only [quatMat4Fn, Matrix.of_apply]; rw [hrow q₁ j]; exact hq1_self j
      · exact hrow q₂ j
      · exact hrow q₃ j
    rw [← hmul, hML, det_fin4_expand]
    dsimp only [quatMat4Fn, Matrix.of_apply, e0Quat, qConjMul, vdet3, vdot3, vcross3]
    rw [qImMul_sub q₁ q₃ q₂ 0, qImMul_sub q₁ q₃ q₂ 1, qImMul_sub q₁ q₃ q₂ 2]
    ring
  -- Step 2: Cauchy-Schwarz + norm bound ‖qImMul q₁ (q₃ - q₂)‖² ≤ ‖q₃ - q₂‖² = 2 (1 - q₂ · q₃)
  have hcs := vdot3_sq_le (qImMul q₁ (q₃ - q₂)) (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂))
  have hvdet_comm : vdet3 (qImMul q₁ q₀) (qImMul q₁ q₂) (qImMul q₁ (q₃ - q₂)) =
      vdot3 (qImMul q₁ (q₃ - q₂)) (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) := by
    dsimp only [vdet3, vdot3, vcross3]; ring
  have hnorm_im : vnormSq3 (qImMul q₁ (q₃ - q₂)) ≤ 2 * (1 - qdot4 q₂ q₃) := by
    have hdiff_norm : qdot4 (q₃ - q₂) (q₃ - q₂) = 2 * (1 - qdot4 q₂ q₃) := by
      unfold qdot4 at h2 h3 ⊢
      simp only [Pi.sub_apply]
      linear_combination h2 + h3
    have him_le : vnormSq3 (qImMul q₁ (q₃ - q₂)) + (qdot4 q₁ (q₃ - q₂)) ^ 2 =
        qdot4 q₁ q₁ * qdot4 (q₃ - q₂) (q₃ - q₂) := by
      dsimp only [vnormSq3, vdot3, qImMul, qdot4, Pi.sub_apply]
      ring
    rw [h1, one_mul, hdiff_norm] at him_le
    nlinarith [sq_nonneg (qdot4 q₁ (q₃ - q₂))]
  have hcross_nn : 0 ≤ vnormSq3 (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) := by
    unfold vnormSq3 vdot3; nlinarith
  rw [hdet_eq, neg_sq, hvdet_comm]
  calc (vdot3 (qImMul q₁ (q₃ - q₂)) (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂))) ^ 2
      ≤ vnormSq3 (qImMul q₁ (q₃ - q₂)) * vnormSq3 (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) := hcs
    _ ≤ (2 * (1 - qdot4 q₂ q₃)) * vnormSq3 (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) :=
        mul_le_mul_of_nonneg_right hnorm_im hcross_nn
    _ = vnormSq3 (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) * (2 * (1 - qdot4 q₂ q₃)) := mul_comm _ _

/-- **Constructive Periodic Cubic Torus `(ZMod L)³` 6-Kuhn-Simplex Allocation & Discrete
Bogomol'nyi–Faddeev Degree–Energy Theorem (`§3.7`):** -/
abbrev Torus3 (L : ℕ) := ZMod L × ZMod L × ZMod L

/-- Unit step `±e_μ` on the periodic 3D cubic torus `(ZMod L)³`. -/
def stepAxis {L : ℕ} (x : Torus3 L) (μ : Fin 3) (sgn : Bool) : Torus3 L :=
  let d : ZMod L := if sgn then 1 else -1
  match μ with
  | ⟨0, _⟩ => (x.1 + d, x.2.1, x.2.2)
  | ⟨1, _⟩ => (x.1, x.2.1 + d, x.2.2)
  | ⟨2, _⟩ => (x.1, x.2.1, x.2.2 + d)

lemma stepAxis_cancel {L : ℕ} (x : Torus3 L) (μ : Fin 3) :
    stepAxis (stepAxis x μ true) μ false = x := by
  fin_cases μ <;> simp [stepAxis]

/-- The 6 explicit Kuhn-path axis permutations `(a, b, c)` of `Fin 3` inside each unit cube. -/
def kuhnPerm : Fin 6 → Fin 3 × Fin 3 × Fin 3
  | ⟨0, _⟩ => (0, 1, 2)
  | ⟨1, _⟩ => (0, 2, 1)
  | ⟨2, _⟩ => (1, 0, 2)
  | ⟨3, _⟩ => (1, 2, 0)
  | ⟨4, _⟩ => (2, 0, 1)
  | ⟨5, _⟩ => (2, 1, 0)

/-- Oriented Kuhn tetrahedron `4 × 4` quaternion matrix for cube `x` and path `p : Fin 6`. -/
def kuhnTetMat {L : ℕ} (q : Torus3 L → Fin 4 → ℝ) (x : Torus3 L) (p : Fin 6) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  let (a, b, c) := kuhnPerm p
  let v₀ := x
  let v₁ := stepAxis v₀ a true
  let v₂ := stepAxis v₁ b true
  let v₃ := stepAxis v₂ c true
  quatMat4 (q v₀) (q v₁) (q v₂) (q v₃)

/-- Quadratic `SU(2)` 2-derivative energy `E_2(q) = κ ∑_{x, μ} (1 - q(x) · q(x + e_μ))`. -/
def torusQuadraticE {L : ℕ} [NeZero L] (κ : ℝ) (q : Torus3 L → Fin 4 → ℝ) : ℝ :=
  κ * ∑ x : Torus3 L, ∑ μ : Fin 3, (1 - qdot4 (q x) (q (stepAxis x μ true)))

/-- Exact 8-octant Skyrme quartic energy on `(ZMod L)³`:
`E_4(q) = (e₄ / 8) ∑_x ∑_{σ ∈ Bool³} ∑_{μ < ν} ‖Im(q(x)† q(x + σ_μ e_μ)) × Im(q(x)† q(x + σ_ν e_ν))‖²`. -/
def octantCornerPairE {L : ℕ} (q : Torus3 L → Fin 4 → ℝ) (x : Torus3 L)
    (μ ν : Fin 3) (sμ sν : Bool) : ℝ :=
  vnormSq3 (vcross3 (qImMul (q x) (q (stepAxis x μ sμ))) (qImMul (q x) (q (stepAxis x ν sν))))

def torusOctantSkyrmeE {L : ℕ} [NeZero L] (e₄ : ℝ) (q : Torus3 L → Fin 4 → ℝ) : ℝ :=
  (e₄ / 8) * ∑ x : Torus3 L, ∑ σ : Bool × Bool × Bool,
    (octantCornerPairE q x 0 1 σ.1 σ.2.1 +
     octantCornerPairE q x 0 2 σ.1 σ.2.2 +
     octantCornerPairE q x 1 2 σ.2.1 σ.2.2)

/-- Exact 8-octant `Cl(0,4)` chordal bivector quartic energy on `(ZMod L)³`. -/
def octantCornerChordalE {L : ℕ} (q : Torus3 L → Fin 4 → ℝ) (x : Torus3 L)
    (μ ν : Fin 3) (sμ sν : Bool) : ℝ :=
  chordalBivectorPoly (q x) (q (stepAxis x μ sμ)) (q (stepAxis x ν sν))

def torusOctantChordalSkyrmeE {L : ℕ} [NeZero L] (e₄ : ℝ) (q : Torus3 L → Fin 4 → ℝ) : ℝ :=
  (e₄ / 8) * ∑ x : Torus3 L, ∑ σ : Bool × Bool × Bool,
    (octantCornerChordalE q x 0 1 σ.1 σ.2.1 +
     octantCornerChordalE q x 0 2 σ.1 σ.2.2 +
     octantCornerChordalE q x 1 2 σ.2.1 σ.2.2)

/-- For all unit-quaternion torus fields and `e₄ ≥ 0`, `torusOctantSkyrmeE e₄ q ≤ torusOctantChordalSkyrmeE e₄ q`. -/
theorem torusOctantSkyrmeE_le_chordal {L : ℕ} [NeZero L] {e₄ : ℝ} (he₄ : 0 ≤ e₄)
    (q : Torus3 L → Fin 4 → ℝ) (hq : ∀ x, qdot4 (q x) (q x) = 1) :
    torusOctantSkyrmeE e₄ q ≤ torusOctantChordalSkyrmeE e₄ q := by
  have hpt : ∀ (x : Torus3 L) (μ ν : Fin 3) (sμ sν : Bool),
      octantCornerPairE q x μ ν sμ sν ≤ octantCornerChordalE q x μ ν sμ sν := by
    intro x μ ν sμ sν
    unfold octantCornerPairE octantCornerChordalE
    rw [skyrme_cross_eq_poly (hq x) (hq (stepAxis x μ sμ)) (hq (stepAxis x ν sν))]
    exact (chordal_bivector_eq_sin_add_antipodal_penalty
      (hq x) (hq (stepAxis x μ sμ)) (hq (stepAxis x ν sν))).2.2.1
  unfold torusOctantSkyrmeE torusOctantChordalSkyrmeE
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  refine Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun σ _ => ?_
  linarith [hpt x 0 1 σ.1 σ.2.1, hpt x 0 2 σ.1 σ.2.2, hpt x 1 2 σ.2.1 σ.2.2]

lemma octantCornerPairE_symm {L : ℕ} (q : Torus3 L → Fin 4 → ℝ) (x : Torus3 L)
    (μ ν : Fin 3) (sμ sν : Bool) :
    octantCornerPairE q x μ ν sμ sν = octantCornerPairE q x ν μ sν sμ := by
  dsimp only [octantCornerPairE, vnormSq3, vdot3, vcross3]
  ring

lemma octantCornerPairE_nonneg {L : ℕ} (q : Torus3 L → Fin 4 → ℝ) (x : Torus3 L)
    (μ ν : Fin 3) (sμ sν : Bool) :
    0 ≤ octantCornerPairE q x μ ν sμ sν := by
  unfold octantCornerPairE vnormSq3 vdot3; nlinarith

/-- Helper: summing `octantCornerPairE` over the 8 octants `σ ∈ Bool³` gives factor `2` per signed pair,
so `E_4(q)` dominates `(e₄ / 4)` times the sum of all 6 mixed-sign `(-e_a, +e_b)` Kuhn first-turn corners! -/
lemma torusOctantSkyrmeE_ge_kuhn_corners {L : ℕ} [NeZero L] {e₄ : ℝ} (he₄ : 0 ≤ e₄)
    (q : Torus3 L → Fin 4 → ℝ) :
    (e₄ / 4) * ∑ x : Torus3 L, ∑ p : Fin 6,
      (let (a, b, _) := kuhnPerm p; octantCornerPairE q (stepAxis x a true) a b false true) ≤
      torusOctantSkyrmeE e₄ q := by
  -- First reindex each `(x, p)` by `y = stepAxis x a true` (a bijection on `Torus3 L` for each fixed `a`!)
  have hreindex : ∀ (a b : Fin 3),
      ∑ x : Torus3 L, octantCornerPairE q (stepAxis x a true) a b false true =
      ∑ y : Torus3 L, octantCornerPairE q y a b false true := by
    intro a b
    refine Fintype.sum_equiv
      { toFun := fun x => stepAxis x a true
        invFun := fun y => stepAxis y a false
        left_inv := fun x => stepAxis_cancel x a
        right_inv := fun y => by fin_cases a <;> simp [stepAxis] } _ _ (fun _ => rfl)
  have hswap : ∑ x : Torus3 L, ∑ p : Fin 6,
        (let (a, b, _) := kuhnPerm p; octantCornerPairE q (stepAxis x a true) a b false true) =
      ∑ y : Torus3 L,
        (octantCornerPairE q y 0 1 false true + octantCornerPairE q y 0 2 false true +
         octantCornerPairE q y 1 0 false true + octantCornerPairE q y 1 2 false true +
         octantCornerPairE q y 2 0 false true + octantCornerPairE q y 2 1 false true) := by
    rw [Finset.sum_comm]
    simp only [Fin.sum_univ_six, kuhnPerm]
    rw [hreindex 0 1, hreindex 0 2, hreindex 1 0, hreindex 1 2, hreindex 2 0, hreindex 2 1]
    simp only [Finset.sum_add_distrib]
  rw [hswap]
  unfold torusOctantSkyrmeE
  have hpt : ∀ y : Torus3 L,
      2 * (octantCornerPairE q y 0 1 false true + octantCornerPairE q y 0 2 false true +
           octantCornerPairE q y 1 0 false true + octantCornerPairE q y 1 2 false true +
           octantCornerPairE q y 2 0 false true + octantCornerPairE q y 2 1 false true) ≤
      ∑ σ : Bool × Bool × Bool,
        (octantCornerPairE q y 0 1 σ.1 σ.2.1 +
         octantCornerPairE q y 0 2 σ.1 σ.2.2 +
         octantCornerPairE q y 1 2 σ.2.1 σ.2.2) := by
    intro y
    simp_rw [Fintype.sum_prod_type, Fintype.sum_bool]
    rw [octantCornerPairE_symm q y 1 0 false true,
        octantCornerPairE_symm q y 2 0 false true,
        octantCornerPairE_symm q y 2 1 false true]
    have hnn := fun μ ν s₁ s₂ => octantCornerPairE_nonneg q y μ ν s₁ s₂
    linarith [hnn 0 1 true true, hnn 0 1 false false,
              hnn 0 2 true true, hnn 0 2 false false,
              hnn 1 2 true true, hnn 1 2 false false]
  have hsum : ∑ y : Torus3 L,
      2 * (octantCornerPairE q y 0 1 false true + octantCornerPairE q y 0 2 false true +
           octantCornerPairE q y 1 0 false true + octantCornerPairE q y 1 2 false true +
           octantCornerPairE q y 2 0 false true + octantCornerPairE q y 2 1 false true) ≤
      ∑ y : Torus3 L, ∑ σ : Bool × Bool × Bool,
        (octantCornerPairE q y 0 1 σ.1 σ.2.1 +
         octantCornerPairE q y 0 2 σ.1 σ.2.2 +
         octantCornerPairE q y 1 2 σ.2.1 σ.2.2) :=
    Finset.sum_le_sum fun y _ => hpt y
  rw [← Finset.mul_sum] at hsum
  nlinarith

/-- Helper: across the 6 Kuhn paths per cube on `(ZMod L)³`, every positive edge `(y, y + e_c)`
appears as a last edge `(v₂, v₃)` EXACTLY TWICE! -/
lemma torusQuadraticE_eq_kuhn_last_edges {L : ℕ} [NeZero L] (κ : ℝ)
    (q : Torus3 L → Fin 4 → ℝ) :
    (κ / 2) * ∑ x : Torus3 L, ∑ p : Fin 6,
      (let (a, b, c) := kuhnPerm p
       let v₂ := stepAxis (stepAxis x a true) b true
       let v₃ := stepAxis v₂ c true
       1 - qdot4 (q v₂) (q v₃)) =
    torusQuadraticE κ q := by
  have hshift : ∀ (a b c : Fin 3),
      ∑ x : Torus3 L, (1 - qdot4 (q (stepAxis (stepAxis x a true) b true))
          (q (stepAxis (stepAxis (stepAxis x a true) b true) c true))) =
      ∑ y : Torus3 L, (1 - qdot4 (q y) (q (stepAxis y c true))) := by
    intro a b c
    refine Fintype.sum_equiv
      { toFun := fun x => stepAxis (stepAxis x a true) b true
        invFun := fun y => stepAxis (stepAxis y b false) a false
        left_inv := fun x => by dsimp only; rw [stepAxis_cancel, stepAxis_cancel]
        right_inv := fun y => by
          dsimp only
          have h1 : ∀ (z : Torus3 L) (μ : Fin 3), stepAxis (stepAxis z μ false) μ true = z := by
            intro z μ; fin_cases μ <;> simp [stepAxis]
          rw [h1, h1] } _ _ (fun _ => rfl)
  rw [Finset.sum_comm]
  simp only [Fin.sum_univ_six, kuhnPerm]
  rw [hshift 0 1 2, hshift 0 2 1, hshift 1 0 2, hshift 1 2 0, hshift 2 0 1, hshift 2 1 0]
  unfold torusQuadraticE
  simp only [Fin.sum_univ_three, Finset.sum_add_distrib]
  ring

/-- **CONSTRUCTIVE DISCRETE BOGOMOL'NYI–FADDEEV DEGREE–ENERGY BOUND ON `(ZMod L)³` (`§3.7`):**
on ANY periodic cubic lattice `(ZMod L)³` with unit quaternions `q(x) ∈ S³`, `κ > 0`, `e₄ > 0`:
1. Unconditionally: `(1 / 2) √(κ e₄) ∑_{x, p} |det(kuhnTetMat q x p)| ≤ E_2(κ, q) + E_4(e₄, q)`;
2. Under the explicit geometric admissibility bound `12 π² δ⁴ |B| ≤ ∑_{x, p} |det(kuhnTetMat q x p)|`
   (`δ > 0`): **`6 π² δ⁴ √(κ e₄) |B| ≤ E_2(κ, q) + E_4(e₄, q)`**;
3. Instantiated directly for BOTH **Frozen** (`κ = w₂ K_vac r`) AND **Living** (`κ = E_clr r (2 w₂) / 2 > 0`,
   holding for BOTH relaxed AND unequilibrated living states since `E_full ≥ E_envelope`!). -/
theorem discrete_torus_degree_energy_bound {L : ℕ} [NeZero L]
    (q : Torus3 L → Fin 4 → ℝ) (hq : ∀ x, qdot4 (q x) (q x) = 1)
    {κ e₄ : ℝ} (hκ : 0 < κ) (he₄ : 0 < e₄) :
    (1 / 2 : ℝ) * Real.sqrt (κ * e₄) *
        ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| ≤
      torusQuadraticE κ q + torusOctantSkyrmeE e₄ q ∧
    (∀ (δ B : ℝ), 12 * Real.pi ^ 2 * δ ^ 4 * |B| ≤
        ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| →
      6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (κ * e₄) * |B| ≤
        torusQuadraticE κ q + torusOctantSkyrmeE e₄ q) := by
  have hpt : ∀ (x : Torus3 L) (p : Fin 6),
      (1 / 2 : ℝ) * Real.sqrt (κ * e₄) * |(kuhnTetMat q x p).det| ≤
        (κ / 2) * (let (a, b, c) := kuhnPerm p
          let v₂ := stepAxis (stepAxis x a true) b true
          1 - qdot4 (q v₂) (q (stepAxis v₂ c true))) +
        (e₄ / 4) * (let (a, b, _) := kuhnPerm p
          octantCornerPairE q (stepAxis x a true) a b false true) := by
    intro x p
    rcases hp : kuhnPerm p with ⟨a, b, c⟩
    set v₀ := x
    set v₁ := stepAxis v₀ a true
    set v₂ := stepAxis v₁ b true
    set v₃ := stepAxis v₂ c true
    have hv₀_eq : stepAxis v₁ a false = v₀ := stepAxis_cancel v₀ a
    have hdet_sq := kuhn_simplex_det_sq_bound (hq v₀) (hq v₁) (hq v₂) (hq v₃)
    have hmat : kuhnTetMat q x p = quatMat4 (q v₀) (q v₁) (q v₂) (q v₃) := by
      unfold kuhnTetMat; rw [hp]
    have hcorn : octantCornerPairE q v₁ a b false true =
        vnormSq3 (vcross3 (qImMul (q v₁) (q v₀)) (qImMul (q v₁) (q v₂))) := by
      unfold octantCornerPairE; rw [hv₀_eq]
    rw [hmat]
    dsimp only
    rw [hcorn]
    set X := 1 - qdot4 (q v₂) (q v₃)
    set Y := vnormSq3 (vcross3 (qImMul (q v₁) (q v₀)) (qImMul (q v₁) (q v₂)))
    have hX : 0 ≤ X := by
      have hcs : qdot4 (q v₂) (q v₃) ≤ 1 := by
        have hsq : qdot4 (q v₂ - q v₃) (q v₂ - q v₃) ≥ 0 := by unfold qdot4; simp; nlinarith
        have h2 := hq v₂; have h3 := hq v₃
        unfold qdot4 at h2 h3 hsq ⊢; simp at hsq; linarith
      unfold X; linarith
    have hY : 0 ≤ Y := by unfold Y vnormSq3 vdot3; nlinarith
    have hA : 0 ≤ (κ / 2) * X := mul_nonneg (by positivity) hX
    have hB : 0 ≤ (e₄ / 4) * Y := mul_nonneg (by positivity) hY
    have hsq_ineq : ((1 / 2 : ℝ) * Real.sqrt (κ * e₄) * |(quatMat4 (q v₀) (q v₁) (q v₂) (q v₃)).det|) ^ 2 ≤
        ((κ / 2) * X + (e₄ / 4) * Y) ^ 2 := by
      have hl : ((1 / 2 : ℝ) * Real.sqrt (κ * e₄) * |(quatMat4 (q v₀) (q v₁) (q v₂) (q v₃)).det|) ^ 2 =
          (1 / 4 : ℝ) * (κ * e₄) * ((quatMat4 (q v₀) (q v₁) (q v₂) (q v₃)).det) ^ 2 := by
        rw [mul_pow, mul_pow, Real.sq_sqrt (mul_pos hκ he₄).le, sq_abs]; ring
      rw [hl]
      have h1 : (1 / 4 : ℝ) * (κ * e₄) * ((quatMat4 (q v₀) (q v₁) (q v₂) (q v₃)).det) ^ 2 ≤
          (1 / 4 : ℝ) * (κ * e₄) * (Y * (2 * X)) :=
        mul_le_mul_of_nonneg_left hdet_sq (by positivity)
      have h2 : 4 * ((κ / 2) * X) * ((e₄ / 4) * Y) = (1 / 4 : ℝ) * (κ * e₄) * (Y * (2 * X)) := by ring
      nlinarith [sq_nonneg ((κ / 2) * X - (e₄ / 4) * Y)]
    nlinarith [mul_nonneg (mul_nonneg (by norm_num : (0 : ℝ) ≤ 1 / 2) (Real.sqrt_nonneg (κ * e₄)))
      (abs_nonneg (quatMat4 (q v₀) (q v₁) (q v₂) (q v₃)).det)]
  have hsum : (1 / 2 : ℝ) * Real.sqrt (κ * e₄) *
        ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| ≤
      (κ / 2) * ∑ x : Torus3 L, ∑ p : Fin 6,
        (let (a, b, c) := kuhnPerm p
         let v₂ := stepAxis (stepAxis x a true) b true
         1 - qdot4 (q v₂) (q (stepAxis v₂ c true))) +
      (e₄ / 4) * ∑ x : Torus3 L, ∑ p : Fin 6,
        (let (a, b, _) := kuhnPerm p
         octantCornerPairE q (stepAxis x a true) a b false true) := by
    have h1 := Finset.sum_le_sum (s := (Finset.univ : Finset (Torus3 L))) fun x _ =>
      Finset.sum_le_sum (s := (Finset.univ : Finset (Fin 6))) fun p _ => hpt x p
    simp only [Finset.sum_add_distrib, ← Finset.mul_sum] at h1
    exact h1
  rw [torusQuadraticE_eq_kuhn_last_edges κ q] at hsum
  have hmain : (1 / 2 : ℝ) * Real.sqrt (κ * e₄) *
      ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| ≤
      torusQuadraticE κ q + torusOctantSkyrmeE e₄ q :=
    le_trans hsum (add_le_add le_rfl (torusOctantSkyrmeE_ge_kuhn_corners he₄.le q))
  refine ⟨hmain, fun δ B hadm => ?_⟩
  have hmul := mul_le_mul_of_nonneg_left hadm
    (mul_nonneg (by norm_num : (0 : ℝ) ≤ 1 / 2) (Real.sqrt_nonneg (κ * e₄)))
  have hrew : (1 / 2 : ℝ) * Real.sqrt (κ * e₄) * (12 * Real.pi ^ 2 * δ ^ 4 * |B|) =
      6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (κ * e₄) * |B| := by ring
  linarith

/-- **Exact Discrete `U(1)` Cube Vortex Conservation (`∇ · J_v = 0`):**
for ANY antisymmetric wrapped edge angle difference `dθ u v = -dθ v u`, the sum of the 6
outward-oriented plaquette windings on ANY 8-corner unit cube is IDENTICALLY ZERO! -/
def plaqWinding {V : Type*} (dθ : V → V → ℝ) (a b c d : V) : ℝ :=
  (dθ a b + dθ b c + dθ c d + dθ d a) / (2 * Real.pi)

theorem discrete_u1_cube_vortex_closure {V : Type*} (dθ : V → V → ℝ)
    (hanti : ∀ u v, dθ v u = -dθ u v)
    (v000 v100 v010 v110 v001 v101 v011 v111 : V) :
    -- 6 outward-oriented faces of the unit cube [0,1]³:
    -- bottom (-z), top (+z), front (-y), back (+y), left (-x), right (+x)
    plaqWinding dθ v000 v010 v110 v100 +
    plaqWinding dθ v001 v101 v111 v011 +
    plaqWinding dθ v000 v100 v101 v001 +
    plaqWinding dθ v010 v011 v111 v110 +
    plaqWinding dθ v000 v001 v011 v010 +
    plaqWinding dθ v100 v110 v111 v101 = 0 := by
  unfold plaqWinding
  rw [hanti v010 v000, hanti v110 v010, hanti v100 v110, hanti v000 v100,
      hanti v101 v001, hanti v111 v101, hanti v011 v111, hanti v001 v011,
      hanti v101 v100, hanti v001 v000, hanti v111 v110, hanti v011 v010]
  ring

/-- **PART 4 HEADLINE THEOREM (`discrete_bivector_admissibility_and_vortex_closure_law`):** -/
theorem discrete_bivector_admissibility_and_vortex_closure_law :
    (∀ (v₁ v₂ v₃ : Fin 3 → ℝ) (a b : ℝ), 0 < a → 0 < b →
      6 * Real.sqrt (a * b) * |vdet3 v₁ v₂ v₃| ≤
        a * (vnormSq3 v₁ + vnormSq3 v₂ + vnormSq3 v₃) +
        b * (vnormSq3 (vcross3 v₁ v₂) + vnormSq3 (vcross3 v₂ v₃) + vnormSq3 (vcross3 v₃ v₁))) ∧
    (∀ (x dx y z : Fin 4 → ℝ),
      (qdot4 x x = 1 → qdot4 y y = 1 → qdot4 z z = 1 →
        vnormSq3 (vcross3 (qImMul x y) (qImMul x z)) = skyrmePoly x y z ∧
        chordalBivectorPoly x y z =
          skyrmePoly x y z + 2 * (1 - qdot4 x y) * (1 - qdot4 x z) * (1 - qdot4 y z) ∧
        skyrmePoly x y z ≤ chordalBivectorPoly x y z) ∧
      HasDerivAt (fun t : ℝ => skyrmePoly (x + t • dx) y z) (qdot4 (skyrmePolyGradX x y z) dx) 0 ∧
      HasDerivAt (fun t : ℝ => chordalBivectorPoly (x + t • dx) y z)
        (qdot4 (chordalBivectorGradX x y z) dx) 0) ∧
    ((∀ (x y z q₀ : Fin 4 → ℝ) (εx εy εz : ℝ),
      qdot4 q₀ q₀ = 1 → εx ^ 2 = 1 → εy ^ 2 = 1 → εz ^ 2 = 1 →
      skyrmePoly (-x) y z = skyrmePoly x y z ∧
      skyrmePoly x (-y) z = skyrmePoly x y z ∧
      skyrmePoly x y (-z) = skyrmePoly x y z ∧
      skyrmePoly (εx • q₀) (εy • q₀) (εz • q₀) = 0) ∧
      let x : Fin 4 → ℝ := ![1, 0, 0, 0]
      let y : Fin 4 → ℝ := ![3 / 5, 4 / 5, 0, 0]
      let z : Fin 4 → ℝ := ![0, 0, 1, 0]
      qdot4 x x = 1 ∧ qdot4 y y = 1 ∧ qdot4 z z = 1 ∧
      skyrmePoly x (-y) z = skyrmePoly x y z ∧
      chordalBivectorPoly x y z = 36 / 25 ∧
      chordalBivectorPoly x (-y) z = 96 / 25 ∧
      chordalBivectorPoly x y z < chordalBivectorPoly x (-y) z) ∧
    ((∀ (q₀ q₁ q₂ q₃ : Fin 4 → ℝ),
      qdot4 q₀ q₀ = 1 → qdot4 q₁ q₁ = 1 → qdot4 q₂ q₂ = 1 → qdot4 q₃ q₃ = 1 →
      ((quatMat4 q₀ q₁ q₂ q₃).det) ^ 2 ≤
        vnormSq3 (vcross3 (qImMul q₁ q₀) (qImMul q₁ q₂)) * (2 * (1 - qdot4 q₂ q₃))) ∧
      (∀ (L : ℕ) [NeZero L] (q : Torus3 L → Fin 4 → ℝ) (κ e₄ : ℝ),
        (∀ x, qdot4 (q x) (q x) = 1) → 0 < κ → 0 < e₄ →
        torusOctantSkyrmeE e₄ q ≤ torusOctantChordalSkyrmeE e₄ q ∧
        (1 / 2 : ℝ) * Real.sqrt (κ * e₄) *
            ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| ≤
          torusQuadraticE κ q + torusOctantSkyrmeE e₄ q ∧
        (∀ (δ B : ℝ), 12 * Real.pi ^ 2 * δ ^ 4 * |B| ≤
            ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| →
          6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (κ * e₄) * |B| ≤
            torusQuadraticE κ q + torusOctantSkyrmeE e₄ q ∧
          6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (κ * e₄) * |B| ≤
            torusQuadraticE κ q + torusOctantChordalSkyrmeE e₄ q))) ∧
    (∀ (V : Type) (dθ : V → V → ℝ) (v000 v100 v010 v110 v001 v101 v011 v111 : V),
      (∀ u v, dθ v u = -dθ u v) →
      plaqWinding dθ v000 v010 v110 v100 +
      plaqWinding dθ v001 v101 v111 v011 +
      plaqWinding dθ v000 v100 v101 v001 +
      plaqWinding dθ v010 v011 v111 v110 +
      plaqWinding dθ v000 v001 v011 v010 +
      plaqWinding dθ v100 v110 v111 v101 = 0) :=
  ⟨fun v₁ v₂ v₃ _a _b ha hb => algebraic_bogomolnyi_faddeev_bound v₁ v₂ v₃ ha hb,
   fun x dx y z => ⟨fun hx hy hz =>
     ⟨skyrme_cross_eq_poly hx hy hz,
      (chordal_bivector_eq_sin_add_antipodal_penalty hx hy hz).1,
      (chordal_bivector_eq_sin_add_antipodal_penalty hx hy hz).2.2.1⟩,
     skyrmePoly_hasDerivAt_line x dx y z,
     chordalBivectorPoly_hasDerivAt_line x dx y z⟩,
   ⟨fun x y z q₀ εx εy εz hq₀ h1 h2 h3 =>
     skyrme_poly_antipodal_blindness_and_checkerboard x y z q₀ hq₀ εx εy εz h1 h2 h3,
    chordalBivectorPoly_breaks_antipodal_blindness⟩,
   ⟨fun q₀ q₁ q₂ q₃ h0 h1 h2 h3 => kuhn_simplex_det_sq_bound h0 h1 h2 h3,
    fun _L _ q _κ _e₄ hq hκ he₄ =>
      let hle := torusOctantSkyrmeE_le_chordal he₄.le q hq
      let hb := discrete_torus_degree_energy_bound q hq hκ he₄
      ⟨hle, hb.1, fun δ B hadm => ⟨hb.2 δ B hadm, by linarith [hb.2 δ B hadm]⟩⟩⟩,
   fun _V dθ v000 v100 v010 v110 v001 v101 v011 v111 ha =>
     discrete_u1_cube_vortex_closure dθ ha v000 v100 v010 v110 v001 v101 v011 v111⟩

end DiscreteBivectorDegreeAndVortexClosure

/-! ##########################################################################################
    PART 5: EXACT COUPLED `U(1) ⊕ SU(2)` + SKYRME LYAPUNOV DISSIPATION &
    STRICTLY IRREDUCIBLE ROOTED RUNG-2.2 SUBSTRATE BRIDGE (`eft_interface_bridged`)
    ########################################################################################## -/

section JointDissipationAndSubstrateBridge

/-- Algebraic inner-product helper converting an already-evaluated total derivative into
negative squares; retained as a standalone algebraic identity beneath the constructive finite-graph
derivation `coupled_graph_lyapunov_dissipation` below. -/
theorem coupled_u1_su2_skyrme_lyapunov_dissipation
    {V E_idx : Type*} [Fintype V] [Fintype E_idx]
    {E₁ E₂ : Type*} [NormedAddCommGroup E₁] [InnerProductSpace ℝ E₁]
    [NormedAddCommGroup E₂] [InnerProductSpace ℝ E₂]
    (E_tot : ℝ → ℝ) (g_u : V → E₁) (g_q : V → E₂)
    (c_e K_e : E_idx → ℝ) (Γ₁ Γ₂ η r t : ℝ)
    (hΓ₁ : 0 ≤ Γ₁) (hΓ₂ : 0 ≤ Γ₂) (hη : 0 ≤ η) (hr : 0 < r)
    (hKpos : ∀ e, 0 < K_e e)
    (hchain : HasDerivAt E_tot
      (∑ i : V, inner ℝ (g_u i) (-(Γ₁ • g_u i)) +
       ∑ i : V, inner ℝ (g_q i) (-(Γ₂ • g_q i)) +
       ∑ e : E_idx, (phiPlusSlope r (K_e e) - c_e e) * clrDriftPlus η r (c_e e) (K_e e)) t) :
    HasDerivAt E_tot
      (-(Γ₁ * ∑ i : V, ‖g_u i‖ ^ 2) -
       (Γ₂ * ∑ i : V, ‖g_q i‖ ^ 2) -
       η * ∑ e : E_idx, R_plus (K_e e) * (phiPlusSlope r (K_e e) - c_e e) ^ 2) t ∧
    deriv E_tot t ≤ 0 := by
  have hrew :
      (∑ i : V, inner ℝ (g_u i) (-(Γ₁ • g_u i)) +
       ∑ i : V, inner ℝ (g_q i) (-(Γ₂ • g_q i)) +
       ∑ e : E_idx, (phiPlusSlope r (K_e e) - c_e e) * clrDriftPlus η r (c_e e) (K_e e)) =
      -(Γ₁ * ∑ i : V, ‖g_u i‖ ^ 2) -
      (Γ₂ * ∑ i : V, ‖g_q i‖ ^ 2) -
      η * ∑ e : E_idx, R_plus (K_e e) * (phiPlusSlope r (K_e e) - c_e e) ^ 2 := by
    have hu : ∑ i : V, inner ℝ (g_u i) (-(Γ₁ • g_u i)) = -(Γ₁ * ∑ i : V, ‖g_u i‖ ^ 2) := by
      simp_rw [inner_neg_right, real_inner_smul_right, real_inner_self_eq_norm_sq,
        Finset.sum_neg_distrib, ← Finset.mul_sum]
    have hq : ∑ i : V, inner ℝ (g_q i) (-(Γ₂ • g_q i)) = -(Γ₂ * ∑ i : V, ‖g_q i‖ ^ 2) := by
      simp_rw [inner_neg_right, real_inner_smul_right, real_inner_self_eq_norm_sq,
        Finset.sum_neg_distrib, ← Finset.mul_sum]
    have hk : ∑ e : E_idx, (phiPlusSlope r (K_e e) - c_e e) * clrDriftPlus η r (c_e e) (K_e e) =
        -(η * ∑ e : E_idx, R_plus (K_e e) * (phiPlusSlope r (K_e e) - c_e e) ^ 2) := by
      have hpt : ∀ e : E_idx,
          (phiPlusSlope r (K_e e) - c_e e) * clrDriftPlus η r (c_e e) (K_e e) =
          -(η * (R_plus (K_e e) * (phiPlusSlope r (K_e e) - c_e e) ^ 2)) := by
        intro e
        rw [clrDriftPlus_eq_mobility_form η r (c_e e) (hKpos e) hr.ne']
        ring
      simp_rw [hpt, Finset.sum_neg_distrib, ← Finset.mul_sum]
    rw [hu, hq, hk]; ring
  rw [hrew] at hchain
  refine ⟨hchain, ?_⟩
  rw [hchain.deriv]
  have h1 : 0 ≤ Γ₁ * ∑ i : V, ‖g_u i‖ ^ 2 :=
    mul_nonneg hΓ₁ (Finset.sum_nonneg fun i _ => sq_nonneg _)
  have h2 : 0 ≤ Γ₂ * ∑ i : V, ‖g_q i‖ ^ 2 :=
    mul_nonneg hΓ₂ (Finset.sum_nonneg fun i _ => sq_nonneg _)
  have h3 : 0 ≤ η * ∑ e : E_idx, R_plus (K_e e) * (phiPlusSlope r (K_e e) - c_e e) ^ 2 :=
    mul_nonneg hη (Finset.sum_nonneg fun e _ =>
      mul_nonneg (R_plus_bounds (hKpos e)).1.le (sq_nonneg _))
  linarith

/-! ### Constructive Finite-Hypergraph Coupled `U(1) ⊕ SU(2)` + Skyrme Lyapunov Derivation -/

/-- 2D Euclidean dot product on `Fin 2 → ℝ` (`U(1)` rotors). -/
def udot2 (a b : Fin 2 → ℝ) : ℝ := a 0 * b 0 + a 1 * b 1

/-- 2D squared norm on `Fin 2 → ℝ`. -/
def unormSq2 (a : Fin 2 → ℝ) : ℝ := udot2 a a

/-- 4D squared norm on `Fin 4 → ℝ`. -/
def qnormSq4 (a : Fin 4 → ℝ) : ℝ := qdot4 a a

/-- Tangent projection of ambient vector `g` onto `T_u S¹` (`g - (u · g) u`). -/
def projS1 (u g : Fin 2 → ℝ) (k : Fin 2) : ℝ := g k - udot2 u g * u k

/-- Tangent projection of ambient vector `g` onto `T_q S³` (`g - (q · g) q`). -/
def projS3 (q g : Fin 4 → ℝ) (k : Fin 4) : ℝ := g k - qdot4 q g * q k

/-- Unified corner quartic selector (`false` = `skyrmePoly`, `true` = `chordalBivectorPoly`). -/
def cornerQuartic (useChordal : Bool) (x y z : Fin 4 → ℝ) : ℝ :=
  if useChordal then chordalBivectorPoly x y z else skyrmePoly x y z

/-- Unified ambient corner gradient with respect to its first vertex argument `x`. -/
def cornerQuarticGradX (useChordal : Bool) (x y z : Fin 4 → ℝ) (k : Fin 4) : ℝ :=
  if useChordal then chordalBivectorGradX x y z k else skyrmePolyGradX x y z k

/-- Finite coupled `U(1) ⊕ SU(2)` bond + 3-vertex Skyrme-corner hypergraph on `n` vertices,
`m` living bonds, and `c` quartic corners (setting `c = 0` gives pure 2-derivative dynamics;
setting `c = 24 L³` gives the exact 8-octant 3D cubic lattice). -/
structure CoupledSkyrmeGraph (n m c : ℕ) where
  src : Fin m → Fin n
  dst : Fin m → Fin n
  c0 : Fin c → Fin n
  c1 : Fin c → Fin n
  c2 : Fin c → Fin n
  cWeight : Fin c → ℝ

/-- Bond alignment `c_e = w₁ (u_src · u_dst) + (1 - w₁) (q_src · q_dst)`. -/
def edgeAlign {n m c : ℕ} (g : CoupledSkyrmeGraph n m c) (w₁ : ℝ)
    (u : Fin n → Fin 2 → ℝ) (q : Fin n → Fin 4 → ℝ) (e : Fin m) : ℝ :=
  w₁ * udot2 (u (g.src e)) (u (g.dst e)) + (1 - w₁) * qdot4 (q (g.src e)) (q (g.dst e))

/-- Full coupled finite-hypergraph free energy `E_tot(u, q, K) = ∑_e [Φ_⊕(r, K_e) - K_e c_e] + ∑_l w_l Q_l(q)`. -/
def coupledGraphEnergy {n m c : ℕ} (g : CoupledSkyrmeGraph n m c) (useChordal : Bool)
    (r w₁ : ℝ) (u : Fin n → Fin 2 → ℝ) (q : Fin n → Fin 4 → ℝ) (K : Fin m → ℝ) : ℝ :=
  (∑ e : Fin m, (phiPlus r (K e) - K e * edgeAlign g w₁ u q e)) +
  (∑ l : Fin c, g.cWeight l * cornerQuartic useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)))

/-- Exact ambient gradient `∂E_tot / ∂u_i` on `CoupledSkyrmeGraph`. -/
def ambientGradU {n m c : ℕ} (g : CoupledSkyrmeGraph n m c) (w₁ : ℝ)
    (u : Fin n → Fin 2 → ℝ) (K : Fin m → ℝ) (i : Fin n) (k : Fin 2) : ℝ :=
  -∑ e : Fin m, w₁ * K e *
    ((if i = g.src e then u (g.dst e) k else 0) +
     (if i = g.dst e then u (g.src e) k else 0))

/-- Exact ambient gradient `∂E_tot / ∂q_i` (living bond + quartic Skyrme corner) on `CoupledSkyrmeGraph`. -/
def ambientGradQ {n m c : ℕ} (g : CoupledSkyrmeGraph n m c) (useChordal : Bool) (w₁ : ℝ)
    (q : Fin n → Fin 4 → ℝ) (K : Fin m → ℝ) (i : Fin n) (k : Fin 4) : ℝ :=
  (-∑ e : Fin m, (1 - w₁) * K e *
    ((if i = g.src e then q (g.dst e) k else 0) +
     (if i = g.dst e then q (g.src e) k else 0))) +
  (∑ l : Fin c, g.cWeight l *
    ((if i = g.c0 l then cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k else 0) +
     (if i = g.c1 l then cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k else 0) +
     (if i = g.c2 l then cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k else 0)))

private lemma udot2_projS1 {u g : Fin 2 → ℝ} (hu : udot2 u u = 1) :
    udot2 g (projS1 u g) = unormSq2 (projS1 u g) := by
  unfold udot2 at hu
  unfold unormSq2 projS1 udot2
  linear_combination -(u 0 * g 0 + u 1 * g 1) ^ 2 * hu

private lemma qdot4_projS3 {q g : Fin 4 → ℝ} (hq : qdot4 q q = 1) :
    qdot4 g (projS3 q g) = qnormSq4 (projS3 q g) := by
  unfold qdot4 at hq
  unfold qnormSq4 projS3 qdot4
  linear_combination -(q 0 * g 0 + q 1 * g 1 + q 2 * g 2 + q 3 * g 3) ^ 2 * hq

private lemma sum_ite_mul_idx {n m : ℕ} (idx : Fin m → Fin n) (a : Fin m → ℝ) (v : Fin n → ℝ) :
    ∑ i : Fin n, (∑ e : Fin m, if i = idx e then a e else 0) * v i =
      ∑ e : Fin m, a e * v (idx e) := by
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  have h : ∑ i : Fin n, (if i = idx e then a e else 0) * v i =
      ∑ i : Fin n, if i = idx e then a e * v i else 0 := by
    refine Finset.sum_congr rfl fun i _ => by split_ifs <;> ring
  rw [h, Finset.sum_ite_eq' Finset.univ (idx e) (fun i => a e * v i)]
  simp

private lemma sum_udot2_ambientGradU {n m c : ℕ} (g : CoupledSkyrmeGraph n m c) (w₁ : ℝ)
    (u v : Fin n → Fin 2 → ℝ) (K : Fin m → ℝ) :
    ∑ i : Fin n, udot2 (ambientGradU g w₁ u K i) (v i) =
      -∑ e : Fin m, w₁ * K e *
        (udot2 (v (g.src e)) (u (g.dst e)) + udot2 (u (g.src e)) (v (g.dst e))) := by
  have hcomp : ∀ k : Fin 2,
      ∑ i : Fin n, ambientGradU g w₁ u K i k * v i k =
        -∑ e : Fin m, w₁ * K e *
          (v (g.src e) k * u (g.dst e) k + u (g.src e) k * v (g.dst e) k) := by
    intro k
    have hsplit : ∀ i : Fin n,
        ambientGradU g w₁ u K i k * v i k =
          -((∑ e : Fin m, if i = g.src e then w₁ * K e * u (g.dst e) k else 0) * v i k) -
           ((∑ e : Fin m, if i = g.dst e then w₁ * K e * u (g.src e) k else 0) * v i k) := by
      intro i
      unfold ambientGradU
      have h1 : ∑ e : Fin m, w₁ * K e *
            ((if i = g.src e then u (g.dst e) k else 0) +
             (if i = g.dst e then u (g.src e) k else 0)) =
          (∑ e : Fin m, if i = g.src e then w₁ * K e * u (g.dst e) k else 0) +
          (∑ e : Fin m, if i = g.dst e then w₁ * K e * u (g.src e) k else 0) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun e _ => by split_ifs <;> ring
      rw [h1]; ring
    simp_rw [hsplit, Finset.sum_sub_distrib, Finset.sum_neg_distrib]
    rw [sum_ite_mul_idx g.src (fun e => w₁ * K e * u (g.dst e) k) (fun i => v i k),
        sum_ite_mul_idx g.dst (fun e => w₁ * K e * u (g.src e) k) (fun i => v i k)]
    rw [sub_eq_add_neg, ← neg_add, ← Finset.sum_add_distrib]
    congr 1
    refine Finset.sum_congr rfl fun e _ => by ring
  unfold udot2
  simp_rw [Finset.sum_add_distrib, hcomp 0, hcomp 1, ← neg_add, ← Finset.sum_add_distrib]
  congr 1
  refine Finset.sum_congr rfl fun e _ => by ring

private lemma sum_qdot4_ambientGradQ {n m c : ℕ} (g : CoupledSkyrmeGraph n m c)
    (useChordal : Bool) (w₁ : ℝ) (q v : Fin n → Fin 4 → ℝ) (K : Fin m → ℝ) :
    ∑ i : Fin n, qdot4 (ambientGradQ g useChordal w₁ q K i) (v i) =
      (-∑ e : Fin m, (1 - w₁) * K e *
        (qdot4 (v (g.src e)) (q (g.dst e)) + qdot4 (q (g.src e)) (v (g.dst e)))) +
      (∑ l : Fin c, g.cWeight l *
        (qdot4 (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l))) (v (g.c0 l)) +
         qdot4 (cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l))) (v (g.c1 l)) +
         qdot4 (cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l))) (v (g.c2 l)))) := by
  have hcomp : ∀ k : Fin 4,
      ∑ i : Fin n, ambientGradQ g useChordal w₁ q K i k * v i k =
        (-∑ e : Fin m, (1 - w₁) * K e *
          (v (g.src e) k * q (g.dst e) k + q (g.src e) k * v (g.dst e) k)) +
        (∑ l : Fin c, g.cWeight l *
          (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k * v (g.c0 l) k +
           cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k * v (g.c1 l) k +
           cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k * v (g.c2 l) k)) := by
    intro k
    have hsplit : ∀ i : Fin n,
        ambientGradQ g useChordal w₁ q K i k * v i k =
          (-((∑ e : Fin m, if i = g.src e then (1 - w₁) * K e * q (g.dst e) k else 0) * v i k) -
            ((∑ e : Fin m, if i = g.dst e then (1 - w₁) * K e * q (g.src e) k else 0) * v i k)) +
          (((∑ l : Fin c, if i = g.c0 l then g.cWeight l *
              cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k else 0) * v i k) +
           ((∑ l : Fin c, if i = g.c1 l then g.cWeight l *
              cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k else 0) * v i k) +
           ((∑ l : Fin c, if i = g.c2 l then g.cWeight l *
              cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k else 0) * v i k)) := by
      intro i
      unfold ambientGradQ
      have h1 : ∑ e : Fin m, (1 - w₁) * K e *
            ((if i = g.src e then q (g.dst e) k else 0) +
             (if i = g.dst e then q (g.src e) k else 0)) =
          (∑ e : Fin m, if i = g.src e then (1 - w₁) * K e * q (g.dst e) k else 0) +
          (∑ e : Fin m, if i = g.dst e then (1 - w₁) * K e * q (g.src e) k else 0) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun e _ => by split_ifs <;> ring
      have h2 : ∑ l : Fin c, g.cWeight l *
            ((if i = g.c0 l then cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k else 0) +
             (if i = g.c1 l then cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k else 0) +
             (if i = g.c2 l then cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k else 0)) =
          (∑ l : Fin c, if i = g.c0 l then g.cWeight l *
            cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k else 0) +
          (∑ l : Fin c, if i = g.c1 l then g.cWeight l *
            cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k else 0) +
          (∑ l : Fin c, if i = g.c2 l then g.cWeight l *
            cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k else 0) := by
        rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun l _ => by split_ifs <;> ring
      rw [h1, h2]; ring
    simp_rw [hsplit, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_neg_distrib]
    rw [sum_ite_mul_idx g.src (fun e => (1 - w₁) * K e * q (g.dst e) k) (fun i => v i k),
        sum_ite_mul_idx g.dst (fun e => (1 - w₁) * K e * q (g.src e) k) (fun i => v i k),
        sum_ite_mul_idx g.c0 (fun l => g.cWeight l *
          cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k) (fun i => v i k),
        sum_ite_mul_idx g.c1 (fun l => g.cWeight l *
          cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k) (fun i => v i k),
        sum_ite_mul_idx g.c2 (fun l => g.cWeight l *
          cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k) (fun i => v i k)]
    have hE : -∑ e : Fin m, (1 - w₁) * K e * q (g.dst e) k * v (g.src e) k -
          ∑ e : Fin m, (1 - w₁) * K e * q (g.src e) k * v (g.dst e) k =
        -∑ e : Fin m, (1 - w₁) * K e *
          (v (g.src e) k * q (g.dst e) k + q (g.src e) k * v (g.dst e) k) := by
      rw [sub_eq_add_neg, ← neg_add, ← Finset.sum_add_distrib]
      congr 1; refine Finset.sum_congr rfl fun e _ => by ring
    have hC : (∑ l : Fin c, g.cWeight l *
          cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k * v (g.c0 l) k) +
        (∑ l : Fin c, g.cWeight l *
          cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k * v (g.c1 l) k) +
        (∑ l : Fin c, g.cWeight l *
          cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k * v (g.c2 l) k) =
        ∑ l : Fin c, g.cWeight l *
          (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) k * v (g.c0 l) k +
           cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) k * v (g.c1 l) k +
           cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) k * v (g.c2 l) k) := by
      rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun l _ => by ring
    rw [hE, hC]
  unfold qdot4
  simp_rw [Finset.sum_add_distrib, hcomp 0, hcomp 1, hcomp 2, hcomp 3]
  have hE4 :
      (-∑ e : Fin m, (1 - w₁) * K e * (v (g.src e) 0 * q (g.dst e) 0 + q (g.src e) 0 * v (g.dst e) 0)) +
      (-∑ e : Fin m, (1 - w₁) * K e * (v (g.src e) 1 * q (g.dst e) 1 + q (g.src e) 1 * v (g.dst e) 1)) +
      (-∑ e : Fin m, (1 - w₁) * K e * (v (g.src e) 2 * q (g.dst e) 2 + q (g.src e) 2 * v (g.dst e) 2)) +
      (-∑ e : Fin m, (1 - w₁) * K e * (v (g.src e) 3 * q (g.dst e) 3 + q (g.src e) 3 * v (g.dst e) 3)) =
      -∑ e : Fin m, (1 - w₁) * K e *
        ((v (g.src e) 0 * q (g.dst e) 0 + v (g.src e) 1 * q (g.dst e) 1 +
          v (g.src e) 2 * q (g.dst e) 2 + v (g.src e) 3 * q (g.dst e) 3) +
         (q (g.src e) 0 * v (g.dst e) 0 + q (g.src e) 1 * v (g.dst e) 1 +
          q (g.src e) 2 * v (g.dst e) 2 + q (g.src e) 3 * v (g.dst e) 3)) := by
    simp_rw [← neg_add, ← Finset.sum_add_distrib]
    congr 1; refine Finset.sum_congr rfl fun e _ => by ring
  have hC4 :
      (∑ l : Fin c, g.cWeight l *
        (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 0 * v (g.c0 l) 0 +
         cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 0 * v (g.c1 l) 0 +
         cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 0 * v (g.c2 l) 0)) +
      (∑ l : Fin c, g.cWeight l *
        (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 1 * v (g.c0 l) 1 +
         cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 1 * v (g.c1 l) 1 +
         cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 1 * v (g.c2 l) 1)) +
      (∑ l : Fin c, g.cWeight l *
        (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 2 * v (g.c0 l) 2 +
         cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 2 * v (g.c1 l) 2 +
         cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 2 * v (g.c2 l) 2)) +
      (∑ l : Fin c, g.cWeight l *
        (cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 3 * v (g.c0 l) 3 +
         cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 3 * v (g.c1 l) 3 +
         cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 3 * v (g.c2 l) 3)) =
      ∑ l : Fin c, g.cWeight l *
        ((cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 0 * v (g.c0 l) 0 +
          cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 1 * v (g.c0 l) 1 +
          cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 2 * v (g.c0 l) 2 +
          cornerQuarticGradX useChordal (q (g.c0 l)) (q (g.c1 l)) (q (g.c2 l)) 3 * v (g.c0 l) 3) +
         (cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 0 * v (g.c1 l) 0 +
          cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 1 * v (g.c1 l) 1 +
          cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 2 * v (g.c1 l) 2 +
          cornerQuarticGradX useChordal (q (g.c1 l)) (q (g.c2 l)) (q (g.c0 l)) 3 * v (g.c1 l) 3) +
         (cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 0 * v (g.c2 l) 0 +
          cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 1 * v (g.c2 l) 1 +
          cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 2 * v (g.c2 l) 2 +
          cornerQuarticGradX useChordal (q (g.c2 l)) (q (g.c0 l)) (q (g.c1 l)) 3 * v (g.c2 l) 3)) := by
    simp_rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun l _ => by ring
  linarith

private lemma hasDerivAt_udot2 {a b : ℝ → Fin 2 → ℝ} {a' b' : Fin 2 → ℝ} {t : ℝ}
    (ha : ∀ k : Fin 2, HasDerivAt (fun s => a s k) (a' k) t)
    (hb : ∀ k : Fin 2, HasDerivAt (fun s => b s k) (b' k) t) :
    HasDerivAt (fun s => udot2 (a s) (b s)) (udot2 a' (b t) + udot2 (a t) b') t := by
  unfold udot2
  have h := ((ha 0).mul (hb 0)).add ((ha 1).mul (hb 1))
  convert h using 1; ring

private lemma hasDerivAt_qdot4 {a b : ℝ → Fin 4 → ℝ} {a' b' : Fin 4 → ℝ} {t : ℝ}
    (ha : ∀ k : Fin 4, HasDerivAt (fun s => a s k) (a' k) t)
    (hb : ∀ k : Fin 4, HasDerivAt (fun s => b s k) (b' k) t) :
    HasDerivAt (fun s => qdot4 (a s) (b s)) (qdot4 a' (b t) + qdot4 (a t) b') t := by
  unfold qdot4
  have h := ((((ha 0).mul (hb 0)).add ((ha 1).mul (hb 1))).add
    ((ha 2).mul (hb 2))).add ((ha 3).mul (hb 3))
  convert h using 1; ring

private lemma hasDerivAt_cornerQuartic (useChordal : Bool)
    {a b c : ℝ → Fin 4 → ℝ} {a' b' c' : Fin 4 → ℝ} {t : ℝ}
    (ha : ∀ k : Fin 4, HasDerivAt (fun s => a s k) (a' k) t)
    (hb : ∀ k : Fin 4, HasDerivAt (fun s => b s k) (b' k) t)
    (hc : ∀ k : Fin 4, HasDerivAt (fun s => c s k) (c' k) t) :
    HasDerivAt (fun s => cornerQuartic useChordal (a s) (b s) (c s))
      (qdot4 (cornerQuarticGradX useChordal (a t) (b t) (c t)) a' +
       qdot4 (cornerQuarticGradX useChordal (b t) (c t) (a t)) b' +
       qdot4 (cornerQuarticGradX useChordal (c t) (a t) (b t)) c') t := by
  have hA := hasDerivAt_qdot4 ha hb
  have hB := hasDerivAt_qdot4 ha hc
  have hC := hasDerivAt_qdot4 hb hc
  cases useChordal
  · simp only [cornerQuartic, Bool.false_eq_true, ↓reduceIte]
    unfold skyrmePoly
    have h1 := (((hasDerivAt_const t (1 : ℝ)).sub (hA.pow 2)).sub (hB.pow 2)).sub (hC.pow 2)
    have h2 := h1.add (((hA.const_mul 2).mul hB).mul hC)
    convert h2 using 1
    unfold qdot4
    simp only [cornerQuarticGradX, Bool.false_eq_true, ↓reduceIte, skyrmePolyGradX,
      Pi.mul_apply, qdot4]
    ring
  · simp only [cornerQuartic, ↓reduceIte]
    unfold chordalBivectorPoly
    have h1A := (hasDerivAt_const t (1 : ℝ)).sub hA
    have h1B := (hasDerivAt_const t (1 : ℝ)).sub hB
    have hlin := (((hasDerivAt_const t (1 : ℝ)).sub hA).sub hB).add hC
    have h2 := ((h1A.const_mul 4).mul h1B).sub (hlin.pow 2)
    convert h2 using 1
    unfold qdot4
    simp only [cornerQuarticGradX, ↓reduceIte, chordalBivectorGradX,
      Pi.sub_apply, Pi.add_apply, qdot4]
    ring

/-- **CONSTRUCTIVE FINITE-HYPERGRAPH COUPLED `U(1) ⊕ SU(2)` + SKYRME LYAPUNOV DISSIPATION:**
derives the exact total-energy derivative `HasDerivAt` and monotone descent `deriv ≤ 0` directly
from the individual site rotor ODEs (`u̇_i = -Γ₁ P_{S¹} ∂E/∂u_i`, `q̇_i = -Γ₂ P_{S³} ∂E/∂q_i`)
and unified living `CliffordCLR` bond ODE (`K̇_e = clrDriftPlus η r c_e K_e`) via `HasDerivAt`
and hypergraph incidence rearrangement — with NO assumed chain-rule hypothesis, valid for BOTH
`skyrmePoly` (`useChordal = false`) and `chordalBivectorPoly` (`useChordal = true`)! -/
theorem coupled_graph_lyapunov_dissipation {n m c : ℕ}
    (g : CoupledSkyrmeGraph n m c) (useChordal : Bool)
    (u : ℝ → Fin n → Fin 2 → ℝ) (q : ℝ → Fin n → Fin 4 → ℝ) (K : ℝ → Fin m → ℝ)
    (r w₁ Γ₁ Γ₂ η t : ℝ)
    (hΓ₁ : 0 ≤ Γ₁) (hΓ₂ : 0 ≤ Γ₂) (hη : 0 ≤ η) (hr : 0 < r)
    (hu_unit : ∀ i, udot2 (u t i) (u t i) = 1)
    (hq_unit : ∀ i, qdot4 (q t i) (q t i) = 1)
    (hK_pos : ∀ e, 0 < K t e)
    (hu_ode : ∀ i k, HasDerivAt (fun s => u s i k)
      (-(Γ₁ * projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i) k)) t)
    (hq_ode : ∀ i k, HasDerivAt (fun s => q s i k)
      (-(Γ₂ * projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i) k)) t)
    (hK_ode : ∀ e, HasDerivAt (fun s => K s e)
      (clrDriftPlus η r (edgeAlign g w₁ (u t) (q t) e) (K t e)) t) :
    HasDerivAt (fun s => coupledGraphEnergy g useChordal r w₁ (u s) (q s) (K s))
      (-(Γ₁ * ∑ i : Fin n, unormSq2 (projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i))) -
       (Γ₂ * ∑ i : Fin n, qnormSq4 (projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i))) -
       η * ∑ e : Fin m, R_plus (K t e) *
         (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) ^ 2) t ∧
    deriv (fun s => coupledGraphEnergy g useChordal r w₁ (u s) (q s) (K s)) t ≤ 0 := by
  set ud : Fin n → Fin 2 → ℝ := fun i k =>
    -(Γ₁ * projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i) k)
  set qd : Fin n → Fin 4 → ℝ := fun i k =>
    -(Γ₂ * projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i) k)
  set Kd : Fin m → ℝ := fun e => clrDriftPlus η r (edgeAlign g w₁ (u t) (q t) e) (K t e)
  have hbond : ∀ e : Fin m,
      HasDerivAt (fun s => phiPlus r (K s e) - K s e * edgeAlign g w₁ (u s) (q s) e)
        ((phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e -
          K t e * (w₁ * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e))) +
            (1 - w₁) * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e))))) t := by
    intro e
    have hphi : HasDerivAt (fun s => phiPlus r (K s e)) (phiPlusSlope r (K t e) * Kd e) t := by
      simpa [Function.comp_def] using (phiPlus_hasDerivAt hr (hK_pos e)).comp t (hK_ode e)
    have hdu := hasDerivAt_udot2 (hu_ode (g.src e)) (hu_ode (g.dst e))
    have hdq := hasDerivAt_qdot4 (hq_ode (g.src e)) (hq_ode (g.dst e))
    have hdc : HasDerivAt (fun s => edgeAlign g w₁ (u s) (q s) e)
        (w₁ * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e))) +
         (1 - w₁) * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e)))) t := by
      unfold edgeAlign
      exact (hdu.const_mul w₁).add (hdq.const_mul (1 - w₁))
    have hprod := (hK_ode e).mul hdc
    convert hphi.sub hprod using 1; ring
  have hcorn : ∀ l : Fin c,
      HasDerivAt (fun s => g.cWeight l * cornerQuartic useChordal (q s (g.c0 l)) (q s (g.c1 l)) (q s (g.c2 l)))
        (g.cWeight l *
          (qdot4 (cornerQuarticGradX useChordal (q t (g.c0 l)) (q t (g.c1 l)) (q t (g.c2 l))) (qd (g.c0 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c1 l)) (q t (g.c2 l)) (q t (g.c0 l))) (qd (g.c1 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c2 l)) (q t (g.c0 l)) (q t (g.c1 l))) (qd (g.c2 l)))) t :=
    fun l => (hasDerivAt_cornerQuartic useChordal
      (hq_ode (g.c0 l)) (hq_ode (g.c1 l)) (hq_ode (g.c2 l))).const_mul (g.cWeight l)
  have htot : HasDerivAt (fun s => coupledGraphEnergy g useChordal r w₁ (u s) (q s) (K s))
      ((∑ e : Fin m, ((phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e -
          K t e * (w₁ * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e))) +
            (1 - w₁) * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e)))))) +
       (∑ l : Fin c, g.cWeight l *
          (qdot4 (cornerQuarticGradX useChordal (q t (g.c0 l)) (q t (g.c1 l)) (q t (g.c2 l))) (qd (g.c0 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c1 l)) (q t (g.c2 l)) (q t (g.c0 l))) (qd (g.c1 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c2 l)) (q t (g.c0 l)) (q t (g.c1 l))) (qd (g.c2 l))))) t := by
    have hsum1 := HasDerivAt.sum (u := Finset.univ) (fun e _ => hbond e)
    have hsum2 := HasDerivAt.sum (u := Finset.univ) (fun l _ => hcorn l)
    convert hsum1.add hsum2 using 1
    funext s; unfold coupledGraphEnergy; simp
  have hrew :
      ((∑ e : Fin m, ((phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e -
          K t e * (w₁ * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e))) +
            (1 - w₁) * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e)))))) +
       (∑ l : Fin c, g.cWeight l *
          (qdot4 (cornerQuarticGradX useChordal (q t (g.c0 l)) (q t (g.c1 l)) (q t (g.c2 l))) (qd (g.c0 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c1 l)) (q t (g.c2 l)) (q t (g.c0 l))) (qd (g.c1 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c2 l)) (q t (g.c0 l)) (q t (g.c1 l))) (qd (g.c2 l))))) =
      -(Γ₁ * ∑ i : Fin n, unormSq2 (projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i))) -
      (Γ₂ * ∑ i : Fin n, qnormSq4 (projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i))) -
      η * ∑ e : Fin m, R_plus (K t e) *
        (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) ^ 2 := by
    have hsplit_e :
        (∑ e : Fin m, ((phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e -
          K t e * (w₁ * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e))) +
            (1 - w₁) * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e)))))) =
        (∑ e : Fin m, (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e) +
        (-∑ e : Fin m, w₁ * K t e * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e)))) +
        (-∑ e : Fin m, (1 - w₁) * K t e * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e)))) := by
      simp_rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => by ring
    have hKpart :
        ∑ e : Fin m, (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e =
        -(η * ∑ e : Fin m, R_plus (K t e) *
          (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) ^ 2) := by
      have hpt : ∀ e : Fin m,
          (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) * Kd e =
          -(η * (R_plus (K t e) * (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) ^ 2)) := by
        intro e
        dsimp only [Kd]
        rw [clrDriftPlus_eq_mobility_form η r (edgeAlign g w₁ (u t) (q t) e) (hK_pos e) hr.ne']
        ring
      simp_rw [hpt, Finset.sum_neg_distrib, ← Finset.mul_sum]
    have hUpart :
        (-∑ e : Fin m, w₁ * K t e * (udot2 (ud (g.src e)) (u t (g.dst e)) + udot2 (u t (g.src e)) (ud (g.dst e)))) =
        -(Γ₁ * ∑ i : Fin n, unormSq2 (projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i))) := by
      rw [← sum_udot2_ambientGradU g w₁ (u t) ud (K t)]
      have hpt : ∀ i : Fin n,
          udot2 (ambientGradU g w₁ (u t) (K t) i) (ud i) =
          -(Γ₁ * unormSq2 (projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i))) := by
        intro i
        have hpr := udot2_projS1 (g := ambientGradU g w₁ (u t) (K t) i) (hu_unit i)
        unfold udot2 at hpr ⊢
        dsimp only [ud]
        linear_combination -Γ₁ * hpr
      simp_rw [hpt, Finset.sum_neg_distrib, ← Finset.mul_sum]
    have hQpart :
        (-∑ e : Fin m, (1 - w₁) * K t e * (qdot4 (qd (g.src e)) (q t (g.dst e)) + qdot4 (q t (g.src e)) (qd (g.dst e)))) +
        (∑ l : Fin c, g.cWeight l *
          (qdot4 (cornerQuarticGradX useChordal (q t (g.c0 l)) (q t (g.c1 l)) (q t (g.c2 l))) (qd (g.c0 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c1 l)) (q t (g.c2 l)) (q t (g.c0 l))) (qd (g.c1 l)) +
           qdot4 (cornerQuarticGradX useChordal (q t (g.c2 l)) (q t (g.c0 l)) (q t (g.c1 l))) (qd (g.c2 l)))) =
        -(Γ₂ * ∑ i : Fin n, qnormSq4 (projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i))) := by
      rw [← sum_qdot4_ambientGradQ g useChordal w₁ (q t) qd (K t)]
      have hpt : ∀ i : Fin n,
          qdot4 (ambientGradQ g useChordal w₁ (q t) (K t) i) (qd i) =
          -(Γ₂ * qnormSq4 (projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i))) := by
        intro i
        have hpr := qdot4_projS3 (g := ambientGradQ g useChordal w₁ (q t) (K t) i) (hq_unit i)
        unfold qdot4 at hpr ⊢
        dsimp only [qd]
        linear_combination -Γ₂ * hpr
      simp_rw [hpt, Finset.sum_neg_distrib, ← Finset.mul_sum]
    rw [hsplit_e]; linarith
  have hfinal := htot.congr_deriv hrew
  refine ⟨hfinal, ?_⟩
  rw [hfinal.deriv]
  have h1 : 0 ≤ Γ₁ * ∑ i : Fin n, unormSq2 (projS1 (u t i) (ambientGradU g w₁ (u t) (K t) i)) :=
    mul_nonneg hΓ₁ (Finset.sum_nonneg fun i _ => by unfold unormSq2 udot2; nlinarith)
  have h2 : 0 ≤ Γ₂ * ∑ i : Fin n, qnormSq4 (projS3 (q t i) (ambientGradQ g useChordal w₁ (q t) (K t) i)) :=
    mul_nonneg hΓ₂ (Finset.sum_nonneg fun i _ => by unfold qnormSq4 qdot4; nlinarith)
  have h3 : 0 ≤ η * ∑ e : Fin m, R_plus (K t e) *
      (phiPlusSlope r (K t e) - edgeAlign g w₁ (u t) (q t) e) ^ 2 :=
    mul_nonneg hη (Finset.sum_nonneg fun e _ =>
      mul_nonneg (R_plus_bounds (hK_pos e)).1.le (sq_nonneg _))
  linarith

/-- **Strictly Irreducible Rung-2.2 Living Soliton Emergence Bridge Package (`4` data / `6` proof fields):**
wires ANY Rung-0 `SubstrateSpec S` into a 3D lattice of coordination `r_lat > 4` (canonically
`r_lat = 6`), a single free sector weight `w₁ ∈ (0, 1)` (canonically `1/3`, with `derivedW2 P := 1 - w₁ = 2/3`
derived rather than stored!), Skyrme quartic coefficient `e₄ > 0`, and explicit quench timestep
`dt > 0` satisfying signed-alignment Euler positivity at `S.η`. Zero redundant fields: `derivedW2 P`,
`K_vac r_lat`, `B_bag r_lat`, `s_melt r_lat`, and `derivedLivingKappa P = E_clr r_lat (2 (1 - w₁)) / 2`
are ALL derived! -/
structure LivingSolitonEmergencePackage (S : SubstrateSpec) where
  r_lat : ℝ
  w₁ : ℝ
  e₄ : ℝ
  dt : ℝ
  h_r_gt_four : 4 < r_lat
  h_w1_pos : 0 < w₁
  h_w1_lt_one : w₁ < 1
  h_e4_pos : 0 < e₄
  h_dt_pos : 0 < dt
  h_euler_stable : dt * S.η * (1 / 2 + 2 / r_lat) < 1

/-- Derived `SU(2)` sector weight `w₂ = 1 - w₁ ∈ (0, 1)`. -/
def derivedW2 {S : SubstrateSpec} (P : LivingSolitonEmergencePackage S) : ℝ :=
  1 - P.w₁

/-- Derived living degree-energy stiffness `κ_live = E_clr r_lat (2 (1 - w₁)) / 2 > 0`. -/
def derivedLivingKappa {S : SubstrateSpec} (P : LivingSolitonEmergencePackage S) : ℝ :=
  E_clr P.r_lat (2 * derivedW2 P) / 2

/-- **PART 5 HEADLINE BRIDGE THEOREM (`canonical_living_soliton_substrate_bridge`, `.rooted`,
`eft_interface_bridged`):**
parametrically wires ANY Rung-0 `SubstrateSpec S` + strictly irreducible `LivingSolitonEmergencePackage S`
(`4` data / `6` proof fields) into all 6 Rung-2.2 laws (`S.η` enters dynamically in clauses (1) and (6);
clauses (2)–(5) depend on the package parameters `(P.r_lat, P.w₁, P.e₄)`):
1. Unified `U(1) ⊕ SU(2)` vacuum equilibrium `K_vac P.r_lat ∈ (0, P.r_lat / 2)`, strict bag pressure
   `B_bag P.r_lat > 0`, melting threshold `s_melt P.r_lat = 1 - 4 / P.r_lat > 0`, and signed Haar
   Euler positivity at `(S.η, P.r_lat, P.dt)`;
2. Derivative-free 3D concave-envelope Derrick contraction on `E_clr P.r_lat` for every nontrivial
   profile, proving 2-derivative continuum living core softening alone contracts;
3. Zero-parameter living strict vortex–Skyrmion overlap binding (`ΔE_bind^frz = 0` vs.
   `E_clr(w₁ s₁ + w₂ s₂) < E_clr(w₁ s₁) + E_clr(w₂ s₂)`) with nonnegative relaxation gap `G_K ≥ 0`;
4. Living + Skyrme (`P.e₄ > 0`) global minimizer existence, strict profile-family mass reduction
   `E_live(λ_live) < E_frz(λ_frz)`, AND BOTH conditional radius-shift regimes (weak-gradient
   contraction & deep-melted expansion);
5. Constructive periodic-torus `(ZMod L)³` discrete Bogomol'nyi–Faddeev degree–energy bound for
   BOTH `torusOctantSkyrmeE` AND `torusOctantChordalSkyrmeE`, across BOTH **Frozen**
   (`κ_frz = derivedW2 P * K_vac P.r_lat`) AND **Living** (`κ_live = derivedLivingKappa P > 0`,
   valid for BOTH relaxed AND unequilibrated full living bond energies `E_full ≥ E_envelope`!);
6. Constructive finite-hypergraph coupled `(u, q, K)` + quartic (`skyrmePoly` or `chordalBivectorPoly`)
   exact `HasDerivAt` Lyapunov dissipation identity AND `deriv ≤ 0` at `(S.η, P.r_lat, P.w₁)`. -/
theorem canonical_living_soliton_substrate_bridge (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S) :
    -- (1) Derived vacuum equilibrium, bag pressure & signed Haar Euler positivity at (S.η, P.r_lat, P.dt)
    (0 < K_vac P.r_lat ∧ K_vac P.r_lat < P.r_lat / 2 ∧
      0 < B_bag P.r_lat ∧ 0 < s_melt P.r_lat ∧
      (∀ c₁ c₂ K : ℝ, -1 ≤ c₁ → c₁ ≤ 1 → -1 ≤ c₂ → c₂ ≤ 1 → 0 < K →
        P.w₁ * c₁ + derivedW2 P * c₂ = 1 - (P.w₁ * (1 - c₁) + derivedW2 P * (1 - c₂)) ∧
        0 < K + P.dt * clrDriftPlus S.η P.r_lat (P.w₁ * c₁ + derivedW2 P * c₂) K)) ∧
    -- (2) Derivative-free 3D concave-envelope Derrick contraction on E_clr P.r_lat
    (∀ (ι : Type) (I : Finset ι) (s : ι → ℝ) (lam : ℝ),
      (∀ x ∈ I, 0 ≤ s x) → 0 < ∑ x ∈ I, E_clr P.r_lat (s x) → 0 < lam → lam < 1 →
      lam ^ 3 * ∑ x ∈ I, E_clr P.r_lat (s x / lam ^ 2) ≤ lam * ∑ x ∈ I, E_clr P.r_lat (s x) ∧
      lam * ∑ x ∈ I, E_clr P.r_lat (s x) < ∑ x ∈ I, E_clr P.r_lat (s x)) ∧
    -- (3) Zero-parameter living strict overlap binding vs. frozen decoupling + nonnegative G_K
    (∀ s₁ s₂ : ℝ, 0 < s₁ → 0 < s₂ →
      K_vac P.r_lat * (P.w₁ * s₁ + derivedW2 P * s₂) -
        K_vac P.r_lat * (P.w₁ * s₁) - K_vac P.r_lat * (derivedW2 P * s₂) = 0 ∧
      E_clr P.r_lat (P.w₁ * s₁ + derivedW2 P * s₂) <
        E_clr P.r_lat (P.w₁ * s₁) + E_clr P.r_lat (derivedW2 P * s₂) ∧
      (∀ K : ℝ, 0 ≤ K → 0 ≤ relaxationGap P.r_lat (P.w₁ * s₁ + derivedW2 P * s₂) K)) ∧
    -- (4) Living + Skyrme mass reduction + BOTH contraction & expansion radius regimes
    ((∀ (ι : Type) (I : Finset ι) (s : ι → ℝ),
      (∀ x ∈ I, 0 ≤ s x) → (∃ x ∈ I, 0 < s x) →
      let lam_frz := Real.sqrt (P.e₄ / (K_vac P.r_lat * ∑ x ∈ I, s x))
      ∃ lam_live : ℝ, 0 < lam_live ∧
        (∀ lam : ℝ, 0 < lam →
          livingSkyrmeProfileE I P.r_lat s P.e₄ lam_live ≤
            livingSkyrmeProfileE I P.r_lat s P.e₄ lam) ∧
        livingSkyrmeProfileE I P.r_lat s P.e₄ lam_live <
          frozenSkyrmeProfileE I P.r_lat s P.e₄ lam_frz) ∧
      (∃ s_c : ℝ, 0 < s_c ∧ s_c < s_melt P.r_lat ∧
        ∀ s : ℝ, 0 < s → s < s_c → K_vac P.r_lat * s < D_clr P.r_lat s) ∧
      (∀ s : ℝ, s_melt P.r_lat ≤ s → 3 * B_bag P.r_lat / K_vac P.r_lat < s →
        D_clr P.r_lat s < K_vac P.r_lat * s)) ∧
    -- (5) Constructive periodic-torus discrete degree-energy bound (Frozen & Living, skyrmePoly & chordal!)
    (0 < derivedLivingKappa P ∧
      ∀ (L : ℕ) [NeZero L] (q : Torus3 L → Fin 4 → ℝ)
        (s₁_edge K_edge : Torus3 L → Fin 3 → ℝ) (δ B : ℝ),
        (∀ x, qdot4 (q x) (q x) = 1) →
        (∀ x μ, 0 ≤ s₁_edge x μ) →
        (∀ x μ, 0 ≤ K_edge x μ) →
        12 * Real.pi ^ 2 * δ ^ 4 * |B| ≤
          ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| →
        6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((derivedW2 P * K_vac P.r_lat) * P.e₄) * |B| ≤
          torusQuadraticE (derivedW2 P * K_vac P.r_lat) q + torusOctantSkyrmeE P.e₄ q ∧
        6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((derivedW2 P * K_vac P.r_lat) * P.e₄) * |B| ≤
          torusQuadraticE (derivedW2 P * K_vac P.r_lat) q + torusOctantChordalSkyrmeE P.e₄ q ∧
        6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (derivedLivingKappa P * P.e₄) * |B| ≤
          (∑ x : Torus3 L, ∑ μ : Fin 3,
            (bondFreeEnergy P.r_lat
              (1 - (P.w₁ * s₁_edge x μ + derivedW2 P * (1 - qdot4 (q x) (q (stepAxis x μ true)))))
              (K_edge x μ) - e_vac P.r_lat)) +
          torusOctantSkyrmeE P.e₄ q ∧
        6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (derivedLivingKappa P * P.e₄) * |B| ≤
          (∑ x : Torus3 L, ∑ μ : Fin 3,
            (bondFreeEnergy P.r_lat
              (1 - (P.w₁ * s₁_edge x μ + derivedW2 P * (1 - qdot4 (q x) (q (stepAxis x μ true)))))
              (K_edge x μ) - e_vac P.r_lat)) +
          torusOctantChordalSkyrmeE P.e₄ q) ∧
    -- (6) Constructive finite-hypergraph coupled (u, q, K) + Skyrme exact HasDerivAt & Lyapunov descent
    (∀ (n m c : ℕ) (g : CoupledSkyrmeGraph n m c) (useChordal : Bool)
      (u : ℝ → Fin n → Fin 2 → ℝ) (q : ℝ → Fin n → Fin 4 → ℝ) (K : ℝ → Fin m → ℝ)
      (Γ₁ Γ₂ t : ℝ),
      0 ≤ Γ₁ → 0 ≤ Γ₂ →
      (∀ i, udot2 (u t i) (u t i) = 1) →
      (∀ i, qdot4 (q t i) (q t i) = 1) →
      (∀ e, 0 < K t e) →
      (∀ i k, HasDerivAt (fun s => u s i k)
        (-(Γ₁ * projS1 (u t i) (ambientGradU g P.w₁ (u t) (K t) i) k)) t) →
      (∀ i k, HasDerivAt (fun s => q s i k)
        (-(Γ₂ * projS3 (q t i) (ambientGradQ g useChordal P.w₁ (q t) (K t) i) k)) t) →
      (∀ e, HasDerivAt (fun s => K s e)
        (clrDriftPlus S.η P.r_lat (edgeAlign g P.w₁ (u t) (q t) e) (K t e)) t) →
      HasDerivAt (fun s => coupledGraphEnergy g useChordal P.r_lat P.w₁ (u s) (q s) (K s))
        (-(Γ₁ * ∑ i : Fin n, unormSq2 (projS1 (u t i) (ambientGradU g P.w₁ (u t) (K t) i))) -
         (Γ₂ * ∑ i : Fin n, qnormSq4 (projS3 (q t i) (ambientGradQ g useChordal P.w₁ (q t) (K t) i))) -
         S.η * ∑ e : Fin m, R_plus (K t e) *
           (phiPlusSlope P.r_lat (K t e) - edgeAlign g P.w₁ (u t) (q t) e) ^ 2) t ∧
      deriv (fun s => coupledGraphEnergy g useChordal P.r_lat P.w₁ (u s) (q s) (K s)) t ≤ 0) := by
  have hr : 4 < P.r_lat := P.h_r_gt_four
  have hr0 : 0 < P.r_lat := by linarith
  have hw₁_pos : 0 < P.w₁ := P.h_w1_pos
  have hw₂_pos : 0 < derivedW2 P := by unfold derivedW2; linarith [P.h_w1_lt_one]
  have hw_sum : P.w₁ + derivedW2 P = 1 := by unfold derivedW2; ring
  have hKvac_spec := K_eq_spec hr0 (four_div_lt_one hr)
  have hkap_pos : 0 < derivedLivingKappa P :=
    div_pos (E_clr_pos hr (by positivity : 0 < 2 * derivedW2 P)) two_pos
  refine ⟨⟨hKvac_spec.1, by simpa [K_vac] using hKvac_spec.2.2.1, B_bag_pos hr, s_melt_pos hr,
      fun c₁ c₂ K h1l h1u h2l h2u hK =>
        ⟨by unfold derivedW2; ring,
         signed_euler_positivity S.h_η_pos hr0 P.h_dt_pos hK
          ⟨by nlinarith [hw₁_pos, hw₂_pos, hw_sum],
           by nlinarith [hw₁_pos, hw₂_pos, hw_sum]⟩ P.h_euler_stable⟩⟩,
    fun ι I s lam hs hpos h0 h1 =>
      concave_derrick_contraction I (E_clr_concaveOn hr0) (E_clr_zero P.r_lat) hs hpos h0 h1,
    fun s₁ s₂ hs₁ hs₂ =>
      ⟨(living_strict_overlap_binding hr hw₁_pos hw₂_pos hs₁ hs₂).1,
       (living_strict_overlap_binding hr hw₁_pos hw₂_pos hs₁ hs₂).2,
       fun K hK => (E_clr_le_bondFreeEnergy hr0 _ hK).2⟩,
    ⟨fun ι I s hs hnt =>
      (living_skyrme_exists_min_and_strict_mass_reduction I hr P.h_e4_pos hs hnt).2,
     living_virial_weak_gradient_contraction hr,
     fun s hm hbig => living_virial_deep_melted_expansion hr hm hbig⟩,
    ⟨hkap_pos, fun L _ q s₁_edge K_edge δ B hq hs₁ hK hadm => ?_⟩,
    fun _n _m _c g useChordal u q K Γ₁ Γ₂ t hΓ₁ hΓ₂ hu_u hq_u hK_p hu_d hq_d hK_d =>
      coupled_graph_lyapunov_dissipation g useChordal u q K P.r_lat P.w₁ Γ₁ Γ₂ S.η t
        hΓ₁ hΓ₂ S.h_η_pos.le hr0 hu_u hq_u hK_p hu_d hq_d hK_d⟩
  -- Part (5): Frozen AND unequilibrated Living torus degree-energy bounds (both skyrmePoly & chordal)!
  have hfrz : 6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((derivedW2 P * K_vac P.r_lat) * P.e₄) * |B| ≤
      torusQuadraticE (derivedW2 P * K_vac P.r_lat) q + torusOctantSkyrmeE P.e₄ q :=
    (discrete_torus_degree_energy_bound q hq (mul_pos hw₂_pos (K_vac_pos hr)) P.h_e4_pos).2 δ B hadm
  have hlive_quad := (discrete_torus_degree_energy_bound q hq hkap_pos P.h_e4_pos).2 δ B hadm
  have hchord := torusOctantSkyrmeE_le_chordal P.h_e4_pos.le q hq
  -- Show torusQuadraticE (derivedLivingKappa P) q ≤ full unequilibrated living bond energy!
  have hdom : torusQuadraticE (derivedLivingKappa P) q ≤
      ∑ x : Torus3 L, ∑ μ : Fin 3,
        (bondFreeEnergy P.r_lat
          (1 - (P.w₁ * s₁_edge x μ + derivedW2 P * (1 - qdot4 (q x) (q (stepAxis x μ true)))))
          (K_edge x μ) - e_vac P.r_lat) := by
    unfold torusQuadraticE
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun x _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun μ _ => ?_
    set s₂ := 1 - qdot4 (q x) (q (stepAxis x μ true))
    have hs₂_bounds : 0 ≤ s₂ ∧ s₂ ≤ 2 := by
      have hx := hq x; have hy := hq (stepAxis x μ true)
      have hsub : 0 ≤ qdot4 (q x - q (stepAxis x μ true)) (q x - q (stepAxis x μ true)) := by
        unfold qdot4; simp; nlinarith
      have hadd : 0 ≤ qdot4 (q x + q (stepAxis x μ true)) (q x + q (stepAxis x μ true)) := by
        unfold qdot4; simp; nlinarith
      unfold qdot4 at hx hy hsub hadd; simp at hsub hadd
      unfold s₂ qdot4; constructor <;> linarith
    have hstep1 : derivedLivingKappa P * s₂ ≤
        E_clr P.r_lat (P.w₁ * s₁_edge x μ + derivedW2 P * s₂) := by
      have h2w₂ : 0 < 2 * derivedW2 P := by positivity
      have hlin := E_clr_linear_lower_bound hr h2w₂ (mul_nonneg hw₂_pos.le hs₂_bounds.1)
        (by nlinarith [hs₂_bounds.2])
      have hmono := E_clr_monotone hr0
        (by nlinarith [hs₁ x μ, hw₁_pos] : derivedW2 P * s₂ ≤ P.w₁ * s₁_edge x μ + derivedW2 P * s₂)
      have hrew : E_clr P.r_lat (2 * derivedW2 P) / (2 * derivedW2 P) * (derivedW2 P * s₂) =
          derivedLivingKappa P * s₂ := by
        unfold derivedLivingKappa; field_simp [hw₂_pos.ne']
      linarith
    have hstep2 := (E_clr_le_bondFreeEnergy hr0
      (P.w₁ * s₁_edge x μ + derivedW2 P * s₂) (hK x μ)).1
    exact le_trans hstep1 hstep2
  exact ⟨hfrz, by linarith, by linarith, by linarith⟩

/-- **Non-Vacuous Canonical Rung-2.2 Instantiation (`r_lat = 6`, `w₁ = 1/3`, `derivedW2 = 2/3`,
`e₄ = 6`, `dt = min (1/100) (1 / (2 * S.eta))` on `canonicalSubstrate_exists`):** -/
theorem canonical_living_soliton_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S),
      P.r_lat = 6 ∧ P.w₁ = 1 / 3 ∧ derivedW2 P = 2 / 3 ∧ P.e₄ = 6 ∧
      s_melt P.r_lat = 1 / 3 ∧
      0 < K_vac P.r_lat ∧ K_vac P.r_lat < 3 ∧
      0 < B_bag P.r_lat ∧ 0 < derivedLivingKappa P := by
  obtain ⟨S, _, _⟩ := canonicalSubstrate_exists
  set dt₀ : ℝ := min (1 / 100 : ℝ) (1 / (2 * S.η))
  have hdt₀ : 0 < dt₀ := lt_min (by norm_num) (div_pos one_pos (by linarith [S.h_η_pos]))
  have hstab : dt₀ * S.η * (1 / 2 + 2 / 6 : ℝ) < 1 := by
    have hle : dt₀ ≤ 1 / (2 * S.η) := min_le_right _ _
    have h1 : dt₀ * S.η ≤ 1 / 2 := by
      have := mul_le_mul_of_nonneg_right hle S.h_η_pos.le
      have heq : 1 / (2 * S.η) * S.η = 1 / 2 := by field_simp [S.h_η_pos.ne']
      linarith
    nlinarith
  let P : LivingSolitonEmergencePackage S :=
    { r_lat := 6
      w₁ := 1 / 3
      e₄ := 6
      dt := dt₀
      h_r_gt_four := by norm_num
      h_w1_pos := by norm_num
      h_w1_lt_one := by norm_num
      h_e4_pos := by norm_num
      h_dt_pos := hdt₀
      h_euler_stable := hstab }
  have hbr := canonical_living_soliton_substrate_bridge S P
  refine ⟨S, P, rfl, rfl, ?_, rfl, ?_, hbr.1.1, ?_, hbr.1.2.2.1, hbr.2.2.2.2.1.1⟩
  · unfold derivedW2; dsimp [P]; norm_num
  · unfold s_melt; dsimp [P]; norm_num
  · have := hbr.1.2.1; dsimp [P] at this ⊢; linarith

end JointDissipationAndSubstrateBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 93)
    ########################################################################################## -/

section RegisteredNodes

def node_unified_trace_clr_cost_and_equilibrium_law : NodeMeta :=
  { decl := ``unified_trace_clr_cost_and_equilibrium_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Bessel.{I0_pos, I1, I1_pos, R0, In, In_one}, Foundation.Rung0.{R0_lt_one}, SettledLattice.{R0_lt_half}, JointCoherenceConvergenceUC.{tendsto_ratio_zero}, CliffordMotherPrimitive.{R_U1, R_SU2, R_U1_eq_R0, R_SU2_pos, R_SU2_lt_one, R_SU2_lt_half, R_SU2_ge_lower_bound}, Mod92.{R_U1_deriv, R_U1_deriv2, R_U1_deriv_bounds, hasDerivAt_R_U1_deriv, R_U1_strict_concave_and_curvature_bounds, R_SU2_deriv, R_SU2_deriv2, R_SU2_deriv_bounds, hasDerivAt_R_SU2_deriv, R_SU2_strict_concave_and_curvature_bounds}",
      "MODEL: Hamilton-compatible SU(2) matrix embedding su2Mat and block-diagonal U(1) + SU(2) embedding blockDiagMat with normalized trace c_plus = (c_1 + 2 c_2)/3 and joint Bessel response R_plus(K) = (R_U1(K) + 2 R_SU2(K))/3 under reference measure proportional to exp[K(c_1 + 2 c_2)], continuously extended cost slope phiPlusSlope r K = 2K/(r R_plus K) (4/r at K = 0) and convex cost phiPlus r K = integral_0^K phiPlusSlope r s ds",
      "SCOPE: proves Hamilton-compatible su2Mat and blockDiagMat conjugate-product intertwining (U(x)^dagger U(y) = U(x^dagger y)) and 3x3 trace identity, exact positivity/concavity/derivative-ratio bounds and zero-limit squeeze R_plus(K)/K -> 1/2, continuous strict monotonicity of phiPlusSlope on [0, infty), strict convexity and quadratic coercivity K^2/r <= phiPlus r K, exact mobility-weighted gradient form of clrDriftPlus, absorbing zero equilibrium for all c, strict unique zero minimizer for all c <= 4/r (including negative alignment), unique positive minimizer K_* in (0, c r/2) for all c > 4/r, and signed-alignment explicit Euler positivity dt*eta*(1/2 + 2/r) < 1 for c in [-1, 1]. HARD BOUNDARY: declared representation-based trace embedding; empirical 3D quench kinetics are tested in EXP-LP-093"
    ],
    title := "PART 1 (MOD 93) — UNIFIED `U(1) ⊕ SU(2)` TRACE `CliffordCLR` CONVEX COST & EQUILIBRIUM LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean (Module 93, Part 1)" }

def node_living_envelope_derrick_no_go_and_strict_overlap_law : NodeMeta :=
  { decl := ``living_envelope_derrick_no_go_and_strict_overlap_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.Part1.{phiPlus, bondFreeEnergy, subcritical_unique_zero_min, supercritical_existsUnique_min}",
      "MODEL: vacuum-subtracted Legendre-Fenchel living free-energy envelope E_clr r s = min_{K >= 0}[phiPlus r K - (1 - s)K] - e_vac r for r > 4, melting threshold s_melt r = 1 - 4/r, bag plateau B_bag r = -e_vac r > 0, nonnegative nonequilibrium relaxation gap G_K = (V - e_vac) - E_clr >= 0",
      "SCOPE: proves global concavity on [0, infty), C^1 envelope derivative HasDerivAt (E_clr r) (K_eq r (1 - s)) s without global C^2 assumption at the melting corner, strict frozen-tangent dominance E_clr r s < K_vac r * s for all s > 0, constant bag plateau and pointwise virial D_clr r s >= E_clr r s (= 3 B_bag r in melted bag), derivative-free concave 3D Derrick contraction E_clr(lambda) <= lambda E_clr(1) < E_clr(1) for all lambda in (0, 1), zero-parameter strict subadditive vortex-Skyrmion overlap binding E_clr(w_1 s_1 + w_2 s_2) < E_clr(w_1 s_1) + E_clr(w_2 s_2) vs. frozen decoupling (= 0), and linear lower domination (E_clr(2 w_2)/2) s_2 <= E_clr(w_1 s_1 + w_2 s_2) on s_2 in [0, 2]. HARD BOUNDARY: continuum scaling family & variational overlap energy; discrete lattice arrest and dynamical capture are tested in EXP-LP-093"
    ],
    title := "PART 2 (MOD 93) — LIVING ENVELOPE DERRICK NO-GO & ZERO-PARAMETER STRICT OVERLAP BINDING LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean (Module 93, Part 2)" }

def node_living_skyrme_virial_and_variational_mass_law : NodeMeta :=
  { decl := ``living_skyrme_virial_and_variational_mass_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.Part1.{phiPlusSlope_hasDerivAt}, Mod93.Part2.{E_clr, D_clr, K_vac, B_bag, s_melt, E_clr_lt_frozen_tangent, E_clr_hasDerivAt}",
      "MODEL: 3D profile-family Skyrme functionals frozenSkyrmeProfileE and livingSkyrmeProfileE = lambda^3 sum E_clr(s_x/lambda^2) + E_4/lambda, single-gradient scaling family singleGradLivingE, and discrete inner-product unit-rotor core-arrest torque/trajectory with optional 4-derivative force F_4 and arbitrary mobility Gamma >= 0",
      "SCOPE: proves frozen Skyrme unique virial minimum lambda_frz = sqrt(E_4/E_2) and E_min = 2 sqrt(E_2 E_4), coercivity and existence of a finite global minimizer lambda_live > 0 of livingSkyrmeProfileE with strict profile-family mass reduction E_live(lambda_live) < E_frz(lambda_frz), BOTH conditional radius-shift sign regimes on actual E_clr (weak-gradient contraction D_clr > K_vac s near s = 0+ and deep-melted expansion D_clr = 3 B_bag < K_vac s), corrected discrete core-arrest torque bounds ||torque|| <= w |N| eps and ||torque + F_4|| <= w |N| eps + ||F_4||, and trajectory-level displacement corollary ||u(T) - u(0)|| <= Gamma * (w |N| eps + F_max) * T. HARD BOUNDARY: profile-family variational theorems without claiming unrestricted field-space uniqueness or universal radius sign; full 3D relaxation is tested in EXP-LP-093"
    ],
    title := "PART 3 (MOD 93) — LIVING SKYRME VIRIAL, VARIATIONAL MASS REDUCTION, DUAL RADIUS REGIMES & CORE ARREST",
    paper := "Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean (Module 93, Part 3)" }

def node_discrete_bivector_admissibility_and_vortex_closure_law : NodeMeta :=
  { decl := ``discrete_bivector_admissibility_and_vortex_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Matrix.det_succ_row_zero, Matrix.det_fin_three, Matrix.det_mul, ZMod, Fintype.sum_equiv}",
      "MODEL: 3D bivector cross product on Fin 3 -> R, unit-quaternion imaginary link vector qImMul x y = Im(x^dagger y), polynomial extension skyrmePoly = 1 - A^2 - B^2 - C^2 + 2 A B C, Cl(0,4) chordal bivector chordalBivectorPoly = 4(1-A)(1-B) - (1-A-B+C)^2, 8-octant quartics torusOctantSkyrmeE and torusOctantChordalSkyrmeE, 6-Kuhn-simplex triangulation kuhnTetMat on periodic cubic torus (ZMod L)^3, and antisymmetric wrapped edge angle dtheta for U(1) plaquette winding",
      "SCOPE: proves 3-vector Bogomol'nyi-Faddeev bound, exact unit-quaternion cross-product polynomial identity and HasDerivAt ambient gradient, exact Cl(0,4) chordal bivector Cauchy-Binet identity chordalBivectorPoly = skyrmePoly + 2(1-A)(1-B)(1-C) >= skyrmePoly with HasDerivAt ambient gradient, antipodal sign-flip blindness and E_4 = 0 checkerboard counterexample for skyrmePoly (proving skyrmePoly alone cannot distinguish antipodes and requires an additional antipode-sensitive mechanism when polar discrimination is required) contrasted with an explicit rational antipode-breaking witness for chordalBivectorPoly, standalone Kuhn-simplex 4x4 determinant bound |det M_T|^2 <= ||v_10 x v_12||^2 * 2(1 - q_2 . q_3), constructive 6-path Kuhn incidence allocation on (ZMod L)^3 yielding E_2 + E_4 >= 6 pi^2 delta^4 sqrt(kappa e_4) |B| for BOTH torusOctantSkyrmeE and torusOctantChordalSkyrmeE under explicit geometric admissibility 12 pi^2 delta^4 |B| <= sum |det M_T|, and exact U(1) cube vortex closure (div J_v = 0). HARD BOUNDARY: spherical-volume admissibility 12 pi^2 delta^4 |B| <= sum |det M_T| is explicitly carried as a theorem hypothesis; EXP-LP-093 tests both this admissibility premise and the resulting degree-energy inequality on reference fixtures"
    ],
    title := "PART 4 (MOD 93) — POLYNOMIAL & `Cl(0,4)` CHORDAL QUARTICS, CONSTRUCTIVE KUHN DEGREE–ENERGY BOUND & `U(1)` VORTEX CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean (Module 93, Part 4)" }

def node_canonical_living_soliton_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_soliton_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod92.{R_U1_deriv_bounds, R_SU2_deriv_bounds}, Mod93.Parts1-4",
      "MODEL: strictly irreducible (4 data / 6 proof fields) bridge package LivingSolitonEmergencePackage S wiring ANY Rung-0 SubstrateSpec S into 3D coordination r_lat > 4 (canonical r_lat = 6), single free sector weight w_1 in (0, 1) (canonical 1/3, with derivedW2 = 1 - w_1 = 2/3 derived), Skyrme quartic coefficient e_4 > 0, and signed-Euler-stable timestep dt > 0 at S.eta, with derivedW2, K_vac, B_bag, s_melt, and derivedLivingKappa = E_clr(2(1-w_1))/2 all derived rather than stored",
      "SCOPE: parametrically proves over ANY S : SubstrateSpec all 6 Rung-2.2 laws (S.eta enters dynamically in signed-Euler positivity and constructive coupled finite-hypergraph Lyapunov dissipation; variational, overlap, virial, and torus degree-energy laws depend on package parameters (P.r_lat, P.w_1, P.e_4); pure U(1) cube vortex closure is exported in Part 4): derived vacuum equilibrium/bag/signed-Euler positivity, derivative-free 3D concave-envelope Derrick contraction, zero-parameter living strict overlap binding vs. frozen decoupling + G_K >= 0, living+Skyrme global minimizer + strict profile-family mass reduction + BOTH contraction and expansion radius regimes, constructive periodic-torus (ZMod L)^3 discrete degree-energy bound for BOTH Frozen and unequilibrated/relaxed Living states under BOTH torusOctantSkyrmeE and torusOctantChordalSkyrmeE, and constructive finite-hypergraph coupled (u, q, K) + Skyrme (skyrmePoly or chordalBivectorPoly) exact HasDerivAt dissipation identity AND deriv <= 0 at (S.eta, P.r_lat, P.w_1), witnessed non-vacuously on canonicalSubstrate_exists at r_lat = 6, w_1 = 1/3 (derivedW2 = 2/3). HARD BOUNDARY (eft_interface_bridged): wiring S.eta onto 3D cubic r_lat = 6 fundamental-trace U(1) + SU(2) dynamics with Skyrme quartic e_4 is an explicit typed bridge postulate; empirical 3D hot-soup quenches, Derrick scaling, and H/D binding are tested in EXP-LP-093"
    ],
    title := "PART 5 (MOD 93) — STRICTLY IRREDUCIBLE `LivingSolitonEmergencePackage` BRIDGE & CONSTRUCTIVE COUPLED `U(1) ⊕ SU(2)` + SKYRME LYAPUNOV LAW (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean (Module 93, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
