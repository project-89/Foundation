import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Matrix.Invertible
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
import Foundation.Rung2_Matter_3D.LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw

/-!
# Module 108 — Unpinned Two-Body Living Attraction, Weak Equivalence Principle (WEP)
# Dichotomy, & Screened-vs-Conserved-Budget Massless Limit + Anti-Collapse Core Barrier

Formalizes the Lean 4 backbone for Pinned Living-Gravity Open Target 1 (`Rung 2.13`, `EXP-LP-108`)
and the finite-graph algebraic foundation for Open Target 2 (`Rung 2.14`) directly on top of Rung-0
`SubstrateSpec` (`CliffordCLR`) and Module 107's finite-graph living M-matrix bowl:

1. **Part 1 (`living_two_body_variational_binding_reciprocity_and_attraction_law`,
   `root := .mathematics`):**
   - **(1A) Strict Positive-Definiteness & Variational Completion-of-Squares of Symmetric Living
     M-Matrices:** For any symmetric strictly row-dominant living M-matrix `J = diagonal f - P`
     (`Pᵀ = P`, `P i j ≥ 0`, `∑ j, P i j < f i`), proves the exact energy identity
     `v · (J v) = ∑ i, (f i - ∑ j, P i j) (v i)² + (1/2) ∑ i j, P i j (v i - v j)² > 0`
     for all `v ≠ 0`, unique global minimization of the living-coupled free energy
     `Q_J(s, ΔK) = (1/2) ΔK · J ΔK + s · ΔK` at `ΔK*(s) = -G s` (`G = J⁻¹`, symmetric `Gᵀ = G`),
     exact two-body binding energy `V_int(G, s_A, s_B) = Q*(s_A + s_B) - Q*(s_A) - Q*(s_B) = -s_A · G s_B`,
     exact action–reaction symmetry `V_int(G, s_A, s_B) = V_int(G, s_B, s_A)`, strict mutual
     binding `V_int < 0` on any positive connected pair, AND exact zero-binding nulls (`V_int = 0`)
     for both Frozen (`ΔK = 0`) and Zero-Feedback Local-CLR (`P_off = 0`, disjoint supports).
   - **(1B) Exact All-Orders Nonlinear Envelope Mutual Binding Theorem:** For ANY differentiable
     optimal living free energy `g(s)` satisfying the envelope derivative
     `d/dt g(s₀ + t s_B) = s_B · K*(s₀ + t s_B)`, proves via the Mean Value Theorem that
     strictly monotone cross-depression `s_B · (K*(s_A + t s_B) - K*(t s_B)) < 0` forces
     `g(s_A + s_B) - g(s_A) - g(s_B) + g(0) < 0` strictly to ALL nonlinear orders (zero
     small-amplitude truncation).
   - **(1C) Continuous Two-Body Radial Force & Newton's Third Law:** For any translation-invariant
     pair potential `V(x_A, x_B) = -q_A q_B g(x_B - x_A)` (`x_A < x_B`, `q_A, q_B > 0`, `g'(r) < 0`),
     proves exact mutual inward forces `F_A = -∂_{x_A} V > 0`, `F_B = -∂_{x_B} V < 0`, and exact
     action–reaction conservation `F_A + F_B = 0`.

2. **Part 2 (`weak_equivalence_principle_geometric_universality_and_eotvos_dichotomy`,
   `root := .mathematics`):**
   - **(2A) Exact Optical-Metric / Massless Wavepacket WEP Universality:** For any wavepacket
     with local dispersion `ω(x) = √(K(x) / I_s) * Ω` (`I_s > 0`, `Ω > 0`, `K(x) > 0`), proves
     the normalized momentum deflection rate `-ω'(x) / ω(x) = -K'(x) / (2 K(x))` is identically
     independent of species inertia `I_s` and wavenumber factor `Ω`, forcing exact zero Eötvös
     parameter `η(a_1, a_2) = 0` for all pairs of massless/optical wavepackets.
   - **(2B) Exact Massive-Probe WEP vs. Bare-Mass Violation Dichotomy:** For any composite probe
     whose rest frequency `M_s(K) = √(μ_s² K + m_{0,s}²)` combines geometric living-bond mass
     `μ_s² K` and external bare non-geometric mass `m_{0,s}²`, proves exact logarithmic coupling
     sensitivity `β_s(K) = K M_s'(K) / M_s(K) = μ_s² K / (2 (μ_s² K + m_{0,s}²)) ∈ [0, 1/2]`
     and rest free-fall acceleration `a_s = -β_s(K) K'`:
     - Purely geometric lattice-bound probes (`m_0 = 0`, arbitrary `μ_s > 0`): `β_s = 1/2`,
       `a_s = -(1/2) K'` independent of `μ_s`, exact Eötvös `η = 0`;
     - Pure bare fixed-mass probe (`μ_s = 0, m_0 > 0`): `β_s = 0`, `a_s = 0` at rest;
     - Mixed probe (`μ_s > 0, m_0 > 0`): strictly suppressed free fall `|a_mixed| < |a_geom|`
       with exact Eötvös violation `η(a_geom, a_mixed) = 2 m_0² / (2 μ_s² K + m_0²) > 0`;
     - General two-species biconditional: `a_1 = a_2 ↔ m_{0,1}² / μ_1² = m_{0,2}² / μ_2² ↔ η = 0`.

3. **Part 3 (`screening_spinodal_dichotomy_conserved_budget_massless_and_core_barrier_law`,
   `root := .mathematics`):**
   - **(3A) Local Living-CLR Screening-vs-Spinodal Tradeoff:** On any `d`-regular graph with
     living Jacobian `J_m = δ_gap • I + p_1 • L` (`L * 1 = 0`, `δ_gap = p_1 m² > 0`), proves
     exact uniform susceptibility identity `p_1 * m² * χ_unif = 1`: positive bulk stability
     forces finite Yukawa screening `m² > 0`, and sending `m² → 0⁺` diverges `χ_unif → +∞`.
   - **(3B) Conserved-Budget / Zero-Mean Projected Massless Laplacian Law:** On any symmetric
     positive-semidefinite Laplacian `L` with positive Fiedler gap on `1⊥` (`∑ v_i = 0`), proves
     strict stability at `m² = 0` on `1⊥`, exact quadratic identity
     `s · u_0 - s · u_m = (u_0 - u_m) · L (u_0 - u_m) + m² ‖u_m‖² = m² (u_0 · u_m) > 0`
     showing conserved-budget massless response strictly deepens binding relative to EVERY
     screened Yukawa mass `m² > 0` without triggering uniform collapse.
   - **(3C) Localized Core-Saturation Anti-Collapse Barrier:** Proves via the finite-graph
     exterior maximum principle that if exterior sites (`x ∉ S`) have zero exterior stress and
     strict restoring margin `∑ j, P x j < f x` (`P x j ≥ 0`), while the localized core `S` is
     bounded by `u y ≤ Δ_core` (`0 ≤ Δ_core`), then every exterior site obeys `u x ≤ Δ_core`
     (and strictly `u x < Δ_core` whenever `0 < Δ_core`), guaranteeing no global bulk meltdown
     for arbitrarily deep bounded core traps.

4. **Part 4 (`canonical_living_two_body_wep_and_massless_bridge` &
   `canonical_living_two_body_wep_witness`, `root := .rooted`, `eft_interface_bridged`):**
   - Constructively wires Rung-0 `SubstrateSpec S` (`S.r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`)
     and Module 107's 3-shell living `CliffordCLR` network (`r = 6`, `ρ ∈ {1/2, 3/4}`) into
     exact living two-body binding (`V_int = -36/55 < -2/15 < 0` vs. exact `0` Frozen/Local-CLR),
     finite nonlinear super-additive deepening, exact WEP universality (`η = 0`) vs. bare-mass
     Eötvös violation (`η > 0`) on the living bowl `K_threeQ`, exact conserved-budget massless
     deepening (`2 > 2 / (1 + m²)`) on the 3-node Laplacian `L_3 = 2 (I - threeShellT)`, and
     strict exterior anti-collapse barrier bounds.
-/

namespace Foundation.Rung2.LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit

open scoped BigOperators Matrix
open Real Finset Matrix
open Foundation.Meta
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
  (eqAlignmentU1)
open Foundation.Rung2.LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw
  (mMatrix mmatrix_inv_positivity_of_row_dom
   shapiroPathDelay threeShellT threeShellG_half threeShellG_threeQ coreSource3 outerSource3
   threeShell_inverses_exact canonical_living_three_shell_spatial_bowl_and_optical_bridge)

noncomputable section

/-! ##########################################################################################
    PART 1 — UNPINNED TWO-BODY VARIATIONAL BINDING, RECIPROCITY, ALL-ORDERS ENVELOPE & FORCE
    (`root := .mathematics`)
    ########################################################################################## -/

section Part1TwoBodyLivingAttraction

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Living quadratic free-energy functional `Q_J(s, ΔK) = (1/2) ΔK · J ΔK + s · ΔK`. -/
def livingQuadEnergy (J : Matrix ι ι ℝ) (s ΔK : ι → ℝ) : ℝ :=
  (1 / 2 : ℝ) * dotProduct ΔK (J.mulVec ΔK) + dotProduct s ΔK

/-- Optimal quadratic living free energy `Q*(G, s) = -(1/2) s · G s`. -/
def livingOptQuadEnergy (G : Matrix ι ι ℝ) (s : ι → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * dotProduct s (G.mulVec s)

/-- Linearized two-body interaction (binding) energy `V_int(G, s_A, s_B) = -s_A · G s_B`. -/
def twoBodyBindingEnergy (G : Matrix ι ι ℝ) (s_A s_B : ι → ℝ) : ℝ :=
  -dotProduct s_A (G.mulVec s_B)

/-- Exact quadratic-form edge-difference decomposition for a symmetric M-matrix
`J = diagonal f - P` (`Pᵀ = P`):
`v · J v = ∑ i, (f i - ∑ j, P i j) (v i)² + (1/2) ∑ i j, P i j (v i - v j)²`. -/
lemma mmatrix_quadForm_eq_margin_plus_dirichlet
    {f : ι → ℝ} {P : Matrix ι ι ℝ} (hPsym : P.IsSymm) (v : ι → ℝ) :
    dotProduct v ((mMatrix f P).mulVec v) =
      ∑ i, (f i - ∑ j, P i j) * (v i) ^ 2 +
      (1 / 2 : ℝ) * ∑ i, ∑ j, P i j * (v i - v j) ^ 2 := by
  have hsym : ∀ i j, P i j = P j i := fun i j => by
    have := congrArg (fun M => M j i) hPsym
    simpa [Matrix.transpose_apply] using this
  have h1 : dotProduct v ((mMatrix f P).mulVec v) =
      ∑ i, f i * (v i) ^ 2 - ∑ i, ∑ j, P i j * (v i * v j) := by
    rw [mMatrix, Matrix.sub_mulVec, dotProduct_sub]
    simp only [dotProduct, Matrix.mulVec, Finset.mul_sum]
    congr 1
    · apply Finset.sum_congr rfl; intro i _
      simp [Matrix.diagonal_apply]
      ring
    · apply Finset.sum_congr rfl; intro i _
      apply Finset.sum_congr rfl; intro j _; ring
  have h2 : ∑ i, ∑ j, P i j * (v j) ^ 2 = ∑ i, ∑ j, P i j * (v i) ^ 2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl; intro i _
    apply Finset.sum_congr rfl; intro j _
    rw [hsym j i]
  have h3 : ∑ i, ∑ j, P i j * (v i - v j) ^ 2 =
      ∑ i, ∑ j, P i j * (v i) ^ 2 - 2 * ∑ i, ∑ j, P i j * (v i * v j) +
      ∑ i, ∑ j, P i j * (v j) ^ 2 := by
    have hexp : ∀ i j, P i j * (v i - v j) ^ 2 =
        P i j * (v i) ^ 2 - 2 * (P i j * (v i * v j)) + P i j * (v j) ^ 2 := fun i j => by ring
    simp_rw [hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [h1, h3, h2]
  have h4 : ∑ i, (f i - ∑ j, P i j) * (v i) ^ 2 =
      ∑ i, f i * (v i) ^ 2 - ∑ i, ∑ j, P i j * (v i) ^ 2 := by
    simp_rw [sub_mul, Finset.sum_sub_distrib, Finset.sum_mul]
  rw [h4]
  ring

/-- Any symmetric strictly row-dominant M-matrix `J = diagonal f - P` (`P ≥ 0`, `∑_j P i j < f i`)
is strictly positive definite: `∀ v ≠ 0, 0 < v · J v`. -/
lemma mmatrix_posDef_of_symm_row_dom
    {f : ι → ℝ} {P : Matrix ι ι ℝ}
    (hPsym : P.IsSymm) (hP : ∀ i j, 0 ≤ P i j) (hdom : ∀ i, ∑ j, P i j < f i)
    {v : ι → ℝ} (hv : v ≠ 0) :
    0 < dotProduct v ((mMatrix f P).mulVec v) := by
  rw [mmatrix_quadForm_eq_margin_plus_dirichlet hPsym v]
  have hdir : 0 ≤ (1 / 2 : ℝ) * ∑ i, ∑ j, P i j * (v i - v j) ^ 2 := by
    apply mul_nonneg (by norm_num)
    apply Finset.sum_nonneg; intro i _
    apply Finset.sum_nonneg; intro j _
    exact mul_nonneg (hP i j) (sq_nonneg _)
  have hne : ∃ i0, v i0 ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hv (funext hall)
  obtain ⟨i0, hi0⟩ := hne
  have hmargin : 0 < ∑ i, (f i - ∑ j, P i j) * (v i) ^ 2 := by
    apply Finset.sum_pos'
    · intro i _
      exact mul_nonneg (by linarith [hdom i]) (sq_nonneg _)
    · exact ⟨i0, Finset.mem_univ i0, mul_pos (by linarith [hdom i0]) (sq_pos_of_ne_zero hi0)⟩
  linarith

/-- Nonsingular inverse of a symmetric matrix is symmetric. -/
lemma symm_inv_of_symm {J : Matrix ι ι ℝ} (hJsym : J.IsSymm) (hdet : J.det ≠ 0) :
    J⁻¹.IsSymm := by
  haveI : Invertible J := Matrix.invertibleOfIsUnitDet J (isUnit_iff_ne_zero.mpr hdet)
  have hmul : J⁻¹ * J = 1 := Matrix.nonsing_inv_mul J (isUnit_iff_ne_zero.mpr hdet)
  have hmulR : J * J⁻¹ = 1 := Matrix.mul_nonsing_inv J (isUnit_iff_ne_zero.mpr hdet)
  have hT : Jᵀ * (J⁻¹)ᵀ = 1 := by
    rw [← Matrix.transpose_mul, hmul, Matrix.transpose_one]
  rw [hJsym.eq] at hT
  calc
    (J⁻¹)ᵀ = 1 * (J⁻¹)ᵀ := by rw [Matrix.one_mul]
    _ = (J⁻¹ * J) * (J⁻¹)ᵀ := by rw [hmul]
    _ = J⁻¹ * (J * (J⁻¹)ᵀ) := by rw [Matrix.mul_assoc]
    _ = J⁻¹ * 1 := by rw [hT]
    _ = J⁻¹ := by rw [Matrix.mul_one]

omit [DecidableEq ι] in
/-- Exact symmetry of quadratic inner product `u · (M v) = v · (M u)` when `Mᵀ = M`. -/
lemma dotProduct_mulVec_comm_of_symm {M : Matrix ι ι ℝ} (hM : M.IsSymm) (u v : ι → ℝ) :
    dotProduct u (M.mulVec v) = dotProduct v (M.mulVec u) := by
  calc
    dotProduct u (M.mulVec v) = dotProduct (Mᵀ.mulVec u) v := by
      rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
    _ = dotProduct (M.mulVec u) v := by rw [hM.eq]
    _ = dotProduct v (M.mulVec u) := dotProduct_comm _ _

/-- Exact completion-of-squares identity for `livingQuadEnergy`:
if `Jᵀ = J` and `J * G = 1`, then for `ΔK* = -G s`,
`Q_J(s, ΔK) = -(1/2) s · G s + (1/2) (ΔK - ΔK*) · J (ΔK - ΔK*)`. -/
lemma livingQuadEnergy_completion_of_squares
    {J G : Matrix ι ι ℝ} (hJsym : J.IsSymm) (hJG : J * G = 1) (s ΔK : ι → ℝ) :
    let ΔKstar := -(G.mulVec s)
    livingQuadEnergy J s ΔK =
      livingOptQuadEnergy G s +
      (1 / 2 : ℝ) * dotProduct (ΔK - ΔKstar) (J.mulVec (ΔK - ΔKstar)) := by
  intro ΔKstar
  have hJstar : J.mulVec ΔKstar = -s := by
    dsimp only [ΔKstar]
    rw [Matrix.mulVec_neg, Matrix.mulVec_mulVec, hJG, Matrix.one_mulVec]
  have hcross : dotProduct ΔK (J.mulVec ΔKstar) = dotProduct ΔKstar (J.mulVec ΔK) :=
    dotProduct_mulVec_comm_of_symm hJsym ΔK ΔKstar
  have hstar2 : dotProduct ΔKstar (J.mulVec ΔKstar) = dotProduct s (G.mulVec s) := by
    rw [hJstar]
    dsimp only [ΔKstar]
    rw [dotProduct_neg, neg_dotProduct, neg_neg, dotProduct_comm]
  have hexp : dotProduct (ΔK - ΔKstar) (J.mulVec (ΔK - ΔKstar)) =
      dotProduct ΔK (J.mulVec ΔK) - 2 * dotProduct ΔK (J.mulVec ΔKstar) +
      dotProduct ΔKstar (J.mulVec ΔKstar) := by
    rw [Matrix.mulVec_sub, dotProduct_sub, sub_dotProduct, sub_dotProduct, hcross]
    ring
  rw [hexp, hstar2, hJstar]
  simp only [livingQuadEnergy, livingOptQuadEnergy, dotProduct_neg]
  rw [dotProduct_comm ΔK s]
  ring

omit [DecidableEq ι] in
/-- **All-Orders Nonlinear Variational Envelope Binding Theorem:**
If `g : (ι → ℝ) → ℝ` is continuous along `t ↦ s_A + t • s_B` and `t ↦ t • s_B` on `[0, 1]`
and satisfies the exact envelope derivative `d/dt g(s₀ + t s_B) = s_B · K*(s₀ + t s_B)` on
`(0, 1)`, then strictly monotone cross-depression
`∀ t ∈ (0, 1), s_B · (K*(s_A + t s_B) - K*(t s_B)) < 0` forces strict nonlinear mutual binding
`g(s_A + s_B) - g(s_A) - g(s_B) + g(0) < 0`. -/
lemma nonlinear_envelope_strict_mutual_binding
    {g : (ι → ℝ) → ℝ} {Kstar : (ι → ℝ) → (ι → ℝ)} {s_A s_B : ι → ℝ}
    (hcont : ContinuousOn (fun t : ℝ => g (s_A + t • s_B) - g (t • s_B)) (Set.Icc 0 1))
    (hderiv : ∀ t ∈ Set.Ioo (0 : ℝ) 1,
      HasDerivAt (fun τ : ℝ => g (s_A + τ • s_B) - g (τ • s_B))
        (dotProduct s_B (Kstar (s_A + t • s_B) - Kstar (t • s_B))) t)
    (hdep : ∀ t ∈ Set.Ioo (0 : ℝ) 1,
      dotProduct s_B (Kstar (s_A + t • s_B) - Kstar (t • s_B)) < 0) :
    g (s_A + s_B) - g s_A - g s_B + g 0 < 0 := by
  let φ : ℝ → ℝ := fun t => g (s_A + t • s_B) - g (t • s_B)
  have hdiff : DifferentiableOn ℝ φ (Set.Ioo 0 1) :=
    fun t ht => (hderiv t ht).differentiableAt.differentiableWithinAt
  obtain ⟨c, hc, hslope⟩ := exists_hasDerivAt_eq_slope φ (fun t => dotProduct s_B (Kstar (s_A + t • s_B) - Kstar (t • s_B)))
    (by norm_num : (0 : ℝ) < 1) hcont hderiv
  have hneg := hdep c hc
  have h1 : φ 1 = g (s_A + s_B) - g s_B := by simp [φ]
  have h0 : φ 0 = g s_A - g 0 := by simp [φ]
  have hsub : φ 1 - φ 0 < 0 := by
    have : (φ 1 - φ 0) / (1 - 0) < 0 := hslope ▸ hneg
    linarith
  linarith [h1, h0, hsub]

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Complete two-body variational living-lattice attraction, action–reaction reciprocity, Frozen and
Local-CLR zero-binding nulls, all-orders nonlinear envelope binding, and continuous radial
two-body Newton's-third-law attraction. -/
theorem living_two_body_variational_binding_reciprocity_and_attraction_law :
    -- (1A) Symmetric strictly row-dominant living M-matrix: unique global minimization,
    --      exact two-body binding energy V_int = -s_A · G s_B, reciprocity, strict attraction,
    --      and exact zero binding on Frozen & disjoint Local-CLR controls
    (∀ (f : ι → ℝ) (P : Matrix ι ι ℝ),
      P.IsSymm → (∀ i j, 0 ≤ P i j) → (∀ i, ∑ j, P i j < f i) →
      let J := mMatrix f P
      let G := J⁻¹
      J.IsSymm ∧ G.IsSymm ∧
      (∀ s ΔK, livingOptQuadEnergy G s ≤ livingQuadEnergy J s ΔK) ∧
      (∀ s ΔK, ΔK ≠ -(G.mulVec s) → livingOptQuadEnergy G s < livingQuadEnergy J s ΔK) ∧
      (∀ s_A s_B,
        livingOptQuadEnergy G (s_A + s_B) - livingOptQuadEnergy G s_A - livingOptQuadEnergy G s_B =
          twoBodyBindingEnergy G s_A s_B ∧
        twoBodyBindingEnergy G s_A s_B = twoBodyBindingEnergy G s_B s_A) ∧
      (∀ s_A s_B, (∀ i, 0 ≤ s_A i) → (∀ i, 0 ≤ s_B i) →
        (∃ x y, 0 < s_A x ∧ 0 < s_B y ∧ 0 < G x y) →
        twoBodyBindingEnergy G s_A s_B < 0) ∧
      (∀ s_A s_B, (∀ i j, i ≠ j → P i j = 0) → (∀ i, s_A i = 0 ∨ s_B i = 0) →
        twoBodyBindingEnergy G s_A s_B = 0)) ∧
    -- (1B) All-orders nonlinear variational envelope mutual binding
    (∀ (g : (ι → ℝ) → ℝ) (Kstar : (ι → ℝ) → (ι → ℝ)) (s_A s_B : ι → ℝ),
      ContinuousOn (fun t : ℝ => g (s_A + t • s_B) - g (t • s_B)) (Set.Icc 0 1) →
      (∀ t ∈ Set.Ioo (0 : ℝ) 1,
        HasDerivAt (fun τ : ℝ => g (s_A + τ • s_B) - g (τ • s_B))
          (dotProduct s_B (Kstar (s_A + t • s_B) - Kstar (t • s_B))) t) →
      (∀ t ∈ Set.Ioo (0 : ℝ) 1,
        dotProduct s_B (Kstar (s_A + t • s_B) - Kstar (t • s_B)) < 0) →
      g (s_A + s_B) - g s_A - g s_B + g 0 < 0) ∧
    -- (1C) Continuous translation-invariant radial pair potential: exact inward mutual forces
    --      and exact Newton's Third Law F_A + F_B = 0
    (∀ (g : ℝ → ℝ) (q_A q_B x_A x_B g' : ℝ),
      0 < q_A → 0 < q_B → x_A < x_B →
      HasDerivAt g g' (x_B - x_A) → g' < 0 →
      let F_A : ℝ := -q_A * q_B * g'
      let F_B : ℝ := q_A * q_B * g'
      HasDerivAt (fun x => -q_A * q_B * g (x_B - x)) (-F_A) x_A ∧
      HasDerivAt (fun x => -q_A * q_B * g (x - x_A)) (-F_B) x_B ∧
      0 < F_A ∧ F_B < 0 ∧ F_A + F_B = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · intro f P hPsym hP hdom J G
    have hJsym : J.IsSymm := by
      ext i j
      simp only [J, mMatrix, Matrix.transpose_apply, Matrix.sub_apply, Matrix.diagonal_apply]
      have hPij : P j i = P i j := by
        have := congrArg (fun M => M i j) hPsym
        simpa [Matrix.transpose_apply] using this
      by_cases h : i = j
      · subst h; simp
      · have hji : j ≠ i := Ne.symm h
        simp [h, hji, hPij]
    obtain ⟨hdet, _, hJG, hGnn, _, _⟩ := mmatrix_inv_positivity_of_row_dom hP hdom
    have hGsym : G.IsSymm := symm_inv_of_symm hJsym hdet
    refine ⟨hJsym, hGsym, ?_, ?_, ?_, ?_, ?_⟩
    · intro s ΔK
      rw [livingQuadEnergy_completion_of_squares hJsym hJG s ΔK]
      by_cases h : ΔK - -(G.mulVec s) = 0
      · rw [h, Matrix.mulVec_zero, dotProduct_zero, mul_zero, add_zero]
      · have hpos := mmatrix_posDef_of_symm_row_dom hPsym hP hdom h
        linarith
    · intro s ΔK hne
      rw [livingQuadEnergy_completion_of_squares hJsym hJG s ΔK]
      have hdiff : ΔK - -(G.mulVec s) ≠ 0 := sub_ne_zero.mpr hne
      have hpos := mmatrix_posDef_of_symm_row_dom hPsym hP hdom hdiff
      linarith
    · intro s_A s_B
      have hcomm := dotProduct_mulVec_comm_of_symm hGsym s_A s_B
      refine ⟨?_, by simp only [twoBodyBindingEnergy, hcomm]⟩
      simp only [livingOptQuadEnergy, twoBodyBindingEnergy, Matrix.mulVec_add, add_dotProduct,
        dotProduct_add, hcomm]
      ring
    · intro s_A s_B hsA hsB ⟨x, y, hx, hy, hGxy⟩
      unfold twoBodyBindingEnergy
      have hpos : 0 < dotProduct s_A (G.mulVec s_B) := by
        simp only [dotProduct, Matrix.mulVec]
        apply Finset.sum_pos'
        · intro i _
          exact mul_nonneg (hsA i)
            (Finset.sum_nonneg fun j _ => mul_nonneg (hGnn i j) (hsB j))
        · refine ⟨x, Finset.mem_univ x, mul_pos hx ?_⟩
          apply Finset.sum_pos'
          · intro j _
            exact mul_nonneg (hGnn x j) (hsB j)
          · exact ⟨y, Finset.mem_univ y, mul_pos hGxy hy⟩
      linarith
    · intro s_A s_B hPoff hdisj
      -- When P is diagonal, J = diagonal (f - diag P) so G = diagonal (1 / (f - diag P)).
      have hJdiag : ∀ i j, i ≠ j → J i j = 0 := by
        intro i j hij
        simp [J, mMatrix, hij, hPoff i j hij]
      have hGoff : ∀ i j, i ≠ j → G i j = 0 := by
        intro i j hij
        have hdiag_pos : ∀ k, 0 < f k - P k k := by
          intro k
          have hsum_k : ∑ m, P k m = P k k := by
            rw [Finset.sum_eq_single k]
            · intro m _ hmk; exact hPoff k m (Ne.symm hmk)
            · intro hk; exact absurd (Finset.mem_univ k) hk
          linarith [hdom k, hsum_k]
        let D : Matrix ι ι ℝ := Matrix.diagonal (fun k => (f k - P k k)⁻¹)
        have hDJ : D * J = 1 := by
          ext a b
          simp only [D, Matrix.diagonal_mul, Matrix.one_apply]
          by_cases hab : a = b
          · subst hab
            simp [J, mMatrix, (hdiag_pos a).ne']
          · simp [hab, hJdiag a b hab]
        have hGeD : G = D := by
          calc
            G = 1 * G := by rw [Matrix.one_mul]
            _ = (D * J) * G := by rw [hDJ]
            _ = D * (J * G) := by rw [Matrix.mul_assoc]
            _ = D * 1 := by rw [hJG]
            _ = D := by rw [Matrix.mul_one]
        rw [hGeD]
        simp [D, hij]
      unfold twoBodyBindingEnergy
      have hzero : dotProduct s_A (G.mulVec s_B) = 0 := by
        simp only [dotProduct, Matrix.mulVec]
        apply Finset.sum_eq_zero
        intro i _
        have hinner : ∑ j, G i j * s_B j = G i i * s_B i := by
          rw [Finset.sum_eq_single i]
          · intro j _ hji; rw [hGoff i j (Ne.symm hji), zero_mul]
          · intro hi; exact absurd (Finset.mem_univ i) hi
        rw [hinner]
        rcases hdisj i with hA | hB
        · rw [hA, zero_mul]
        · rw [hB, mul_zero, mul_zero]
      rw [hzero, neg_zero]
  · intro g Kstar s_A s_B hcont hderiv hdep
    exact nonlinear_envelope_strict_mutual_binding hcont hderiv hdep
  · intro g q_A q_B x_A x_B g' hqA hqB hlt hg' hg'neg F_A F_B
    have hd1 : HasDerivAt (fun x => x_B - x) (-1) x_A := by
      have h := (hasDerivAt_const x_A x_B).sub (hasDerivAt_id x_A)
      convert h using 1; ring
    have hdA : HasDerivAt (fun x => -q_A * q_B * g (x_B - x)) (-F_A) x_A := by
      have hc := (hg'.comp x_A hd1).const_mul (-q_A * q_B)
      convert hc using 1
      dsimp only [F_A]; ring
    have hd2 : HasDerivAt (fun x => x - x_A) 1 x_B := by
      have h := (hasDerivAt_id x_B).sub (hasDerivAt_const x_B x_A)
      convert h using 1; ring
    have hdB : HasDerivAt (fun x => -q_A * q_B * g (x - x_A)) (-F_B) x_B := by
      have hc := (hg'.comp x_B hd2).const_mul (-q_A * q_B)
      convert hc using 1
      dsimp only [F_B]; ring
    have hFA : 0 < F_A := by
      dsimp only [F_A]
      have hq : 0 < q_A * q_B := mul_pos hqA hqB
      nlinarith
    have hFB : F_B < 0 := by
      dsimp only [F_B]
      have hq : 0 < q_A * q_B := mul_pos hqA hqB
      nlinarith
    exact ⟨hdA, hdB, hFA, hFB, by dsimp only [F_A, F_B]; ring⟩

end Part1TwoBodyLivingAttraction

/-! ##########################################################################################
    PART 2 — WEAK EQUIVALENCE PRINCIPLE (WEP) UNIVERSALITY & BARE-MASS EÖTVÖS DICHOTOMY
    (`root := .mathematics`)
    ########################################################################################## -/

section Part2WeakEquivalencePrinciple

/-- Eötvös universality-of-free-fall parameter `η(a₁, a₂) = 2 |a₁ - a₂| / |a₁ + a₂|`. -/
def eotvosParam (a₁ a₂ : ℝ) : ℝ :=
  2 * |a₁ - a₂| / |a₁ + a₂|

/-- Composite probe rest frequency `M(μ, m₀, K) = √(μ² K + m₀²)` combining geometric
living-bond mass `μ² K` and external bare non-geometric mass `m₀²`. -/
def compositeRestFreq (μ m₀ K : ℝ) : ℝ :=
  Real.sqrt (μ ^ 2 * K + m₀ ^ 2)

/-- Exact dimensionless logarithmic coupling sensitivity (Nordtvedt/Damour–Polyakov exponent)
`β(μ, m₀, K) = μ² K / (2 (μ² K + m₀²))`. -/
def wEPBeta (μ m₀ K : ℝ) : ℝ :=
  μ ^ 2 * K / (2 * (μ ^ 2 * K + m₀ ^ 2))

/-- Exact rest free-fall acceleration `a_rest = -β(μ, m₀, K) · K'` for dispersion
`ω(x, k) = √(M(K(x))² + K(x) k²)` at `k = 0`. -/
def restFreeFallAccel (μ m₀ K K' : ℝ) : ℝ :=
  -(wEPBeta μ m₀ K * K')

/-- Exact `HasDerivAt` of `compositeRestFreq μ m₀` with respect to `K`, showing
`K * M'(K) / M(K) = wEPBeta μ m₀ K`. -/
lemma hasDerivAt_compositeRestFreq {μ m₀ K : ℝ} (hpos : 0 < μ ^ 2 * K + m₀ ^ 2) :
    HasDerivAt (compositeRestFreq μ m₀) (μ ^ 2 / (2 * compositeRestFreq μ m₀ K)) K ∧
    K * (μ ^ 2 / (2 * compositeRestFreq μ m₀ K)) / compositeRestFreq μ m₀ K = wEPBeta μ m₀ K := by
  have hlin : HasDerivAt (fun x => μ ^ 2 * x + m₀ ^ 2) (μ ^ 2) K := by
    have h := ((hasDerivAt_id K).const_mul (μ ^ 2)).add (hasDerivAt_const K (m₀ ^ 2))
    convert h using 1; ring
  have hsq : HasDerivAt (compositeRestFreq μ m₀)
      (μ ^ 2 / (2 * Real.sqrt (μ ^ 2 * K + m₀ ^ 2))) K :=
    hlin.sqrt hpos.ne'
  refine ⟨hsq, ?_⟩
  have hMpos : 0 < compositeRestFreq μ m₀ K := Real.sqrt_pos.mpr hpos
  have hMsq : compositeRestFreq μ m₀ K ^ 2 = μ ^ 2 * K + m₀ ^ 2 := Real.sq_sqrt hpos.le
  unfold wEPBeta
  rw [mul_div_assoc', div_div, mul_comm (2 * compositeRestFreq μ m₀ K) (compositeRestFreq μ m₀ K),
    ← mul_assoc, mul_comm (compositeRestFreq μ m₀ K) 2, mul_assoc 2, ← sq, hMsq]
  ring

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves (2A) exact optical/massless wavepacket WEP universality (frequency-, inertia-, and
amplitude-independent deflection `-ω'/ω = -K'/(2K)` with `η = 0`), and (2B) the exact
massive-probe WEP vs. bare-mass Eötvös violation dichotomy:
- purely geometric lattice-bound probes (`m₀ = 0, μ > 0`) all share `β = 1/2`, `a = -(1/2) K'`,
  and exact `η = 0` regardless of `μ₁ ≠ μ₂`;
- pure bare fixed-mass probes (`μ = 0, m₀ > 0`) have `β = 0`, `a = 0` at rest;
- mixed probes (`μ > 0, m₀ > 0`) fall strictly slower with exact
  `η(a_geom, a_mixed) = 2 m₀² / (2 μ² K + m₀²) > 0`;
- general two-species exact biconditional `a₁ = a₂ ↔ m₀₁² / μ₁² = m₀₂² / μ₂² ↔ η = 0`. -/
theorem weak_equivalence_principle_geometric_universality_and_eotvos_dichotomy :
    -- (2A) Massless / optical wavepacket WEP universality: -ω'/ω = -K'/(2K) independent of (I_s, Ω)
    (∀ (K : ℝ → ℝ) (x K' I_s Ω : ℝ),
      HasDerivAt K K' x → 0 < K x → 0 < I_s → 0 < Ω →
      let ω : ℝ → ℝ := fun y => Real.sqrt (K y / I_s) * Ω
      HasDerivAt ω ((K' / (2 * K x)) * ω x) x ∧
      -(((K' / (2 * K x)) * ω x) / ω x) = -(K' / (2 * K x))) ∧
    -- (2B) Exact rest-frequency derivative & sensitivity exponent β ∈ [0, 1/2]
    (∀ (μ m₀ K : ℝ), 0 < K → 0 < μ ^ 2 * K + m₀ ^ 2 →
      HasDerivAt (compositeRestFreq μ m₀) (μ ^ 2 / (2 * compositeRestFreq μ m₀ K)) K ∧
      K * (μ ^ 2 / (2 * compositeRestFreq μ m₀ K)) / compositeRestFreq μ m₀ K = wEPBeta μ m₀ K ∧
      0 ≤ wEPBeta μ m₀ K ∧ wEPBeta μ m₀ K ≤ 1 / 2) ∧
    -- (2C) Purely geometric species (m₀ = 0, arbitrary μ₁, μ₂ > 0): exact WEP universality η = 0
    (∀ (μ₁ μ₂ K K' : ℝ), 0 < μ₁ → 0 < μ₂ → 0 < K → K' ≠ 0 →
      wEPBeta μ₁ 0 K = 1 / 2 ∧
      restFreeFallAccel μ₁ 0 K K' = -(K' / 2) ∧
      restFreeFallAccel μ₁ 0 K K' = restFreeFallAccel μ₂ 0 K K' ∧
      eotvosParam (restFreeFallAccel μ₁ 0 K K') (restFreeFallAccel μ₂ 0 K K') = 0) ∧
    -- (2D) Pure bare fixed-mass species (μ = 0, m₀ > 0): zero rest acceleration
    (∀ (m₀ K K' : ℝ), 0 < m₀ →
      wEPBeta 0 m₀ K = 0 ∧ restFreeFallAccel 0 m₀ K K' = 0) ∧
    -- (2E) Mixed geometric+bare probe vs. pure geometric probe: exact nonzero Eötvös violation
    (∀ (μ₁ μ₂ m₀ K K' : ℝ), 0 < μ₁ → 0 < μ₂ → 0 < m₀ → 0 < K → 0 < K' →
      0 < wEPBeta μ₂ m₀ K ∧ wEPBeta μ₂ m₀ K < 1 / 2 ∧
      |restFreeFallAccel μ₂ m₀ K K'| < |restFreeFallAccel μ₁ 0 K K'| ∧
      eotvosParam (restFreeFallAccel μ₁ 0 K K') (restFreeFallAccel μ₂ m₀ K K') =
        2 * m₀ ^ 2 / (2 * μ₂ ^ 2 * K + m₀ ^ 2) ∧
      0 < eotvosParam (restFreeFallAccel μ₁ 0 K K') (restFreeFallAccel μ₂ m₀ K K')) ∧
    -- (2F) General two-species exact WEP biconditional
    (∀ (μ₁ μ₂ m₁ m₂ K K' : ℝ), 0 < μ₁ → 0 < μ₂ → 0 < K → K' ≠ 0 →
      (restFreeFallAccel μ₁ m₁ K K' = restFreeFallAccel μ₂ m₂ K K' ↔
        m₁ ^ 2 / μ₁ ^ 2 = m₂ ^ 2 / μ₂ ^ 2) ∧
      (eotvosParam (restFreeFallAccel μ₁ m₁ K K') (restFreeFallAccel μ₂ m₂ K K') = 0 ↔
        m₁ ^ 2 / μ₁ ^ 2 = m₂ ^ 2 / μ₂ ^ 2)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro K x K' I_s Ω hK hKx hI hΩ ω
    have hdiv : HasDerivAt (fun y => K y / I_s) (K' / I_s) x := hK.div_const I_s
    have hpos : 0 < K x / I_s := div_pos hKx hI
    have hsq : HasDerivAt (fun y => Real.sqrt (K y / I_s)) ((K' / I_s) / (2 * Real.sqrt (K x / I_s))) x :=
      hdiv.sqrt hpos.ne'
    have hmul : HasDerivAt ω (((K' / I_s) / (2 * Real.sqrt (K x / I_s))) * Ω) x :=
      hsq.mul_const Ω
    have hsqrt_pos : 0 < Real.sqrt (K x / I_s) := Real.sqrt_pos.mpr hpos
    have hω_pos : 0 < ω x := mul_pos hsqrt_pos hΩ
    have heq_d : ((K' / I_s) / (2 * Real.sqrt (K x / I_s))) * Ω = (K' / (2 * K x)) * ω x := by
      dsimp only [ω]
      have hsq_eq : Real.sqrt (K x / I_s) ^ 2 = K x / I_s := Real.sq_sqrt hpos.le
      field_simp [hI.ne', hKx.ne', hsqrt_pos.ne']
      rw [hsq_eq]
      field_simp [hI.ne']
    rw [heq_d] at hmul
    refine ⟨hmul, ?_⟩
    field_simp [hω_pos.ne']
  · intro μ m₀ K hK hpos
    obtain ⟨hd, hbeta⟩ := hasDerivAt_compositeRestFreq hpos
    have hnn : 0 ≤ wEPBeta μ m₀ K := by
      unfold wEPBeta
      exact div_nonneg (mul_nonneg (sq_nonneg _) hK.le) (by linarith)
    have hle : wEPBeta μ m₀ K ≤ 1 / 2 := by
      unfold wEPBeta
      rw [div_le_div_iff₀ (by linarith) (by norm_num)]
      nlinarith [sq_nonneg m₀]
    exact ⟨hd, hbeta, hnn, hle⟩
  · intro μ₁ μ₂ K K' hμ₁ hμ₂ hK hK'
    have hb1 : wEPBeta μ₁ 0 K = 1 / 2 := by
      unfold wEPBeta
      have hμK : 0 < μ₁ ^ 2 * K := mul_pos (sq_pos_of_pos hμ₁) hK
      field_simp [hμK.ne']; ring
    have hb2 : wEPBeta μ₂ 0 K = 1 / 2 := by
      unfold wEPBeta
      have hμK : 0 < μ₂ ^ 2 * K := mul_pos (sq_pos_of_pos hμ₂) hK
      field_simp [hμK.ne']; ring
    have ha1 : restFreeFallAccel μ₁ 0 K K' = -(K' / 2) := by
      unfold restFreeFallAccel; rw [hb1]; ring
    have ha2 : restFreeFallAccel μ₂ 0 K K' = -(K' / 2) := by
      unfold restFreeFallAccel; rw [hb2]; ring
    refine ⟨hb1, ha1, by rw [ha1, ha2], ?_⟩
    unfold eotvosParam
    rw [ha1, ha2, sub_self, abs_zero, mul_zero, zero_div]
  · intro m₀ K K' hm₀
    have hb : wEPBeta 0 m₀ K = 0 := by
      unfold wEPBeta; simp
    exact ⟨hb, by unfold restFreeFallAccel; rw [hb, zero_mul, neg_zero]⟩
  · intro μ₁ μ₂ m₀ K K' hμ₁ hμ₂ hm₀ hK hK'
    have hμ₂K : 0 < μ₂ ^ 2 * K := mul_pos (sq_pos_of_pos hμ₂) hK
    have hm₀2 : 0 < m₀ ^ 2 := sq_pos_of_pos hm₀
    have hden : 0 < μ₂ ^ 2 * K + m₀ ^ 2 := by linarith
    have hb1 : wEPBeta μ₁ 0 K = 1 / 2 := by
      unfold wEPBeta
      have hμ₁K : 0 < μ₁ ^ 2 * K := mul_pos (sq_pos_of_pos hμ₁) hK
      field_simp [hμ₁K.ne']; ring
    have hb2_pos : 0 < wEPBeta μ₂ m₀ K := by
      unfold wEPBeta; exact div_pos hμ₂K (by linarith)
    have hb2_lt : wEPBeta μ₂ m₀ K < 1 / 2 := by
      unfold wEPBeta
      rw [div_lt_div_iff₀ (by linarith) (by norm_num)]
      linarith
    have ha1 : restFreeFallAccel μ₁ 0 K K' = -(K' / 2) := by
      unfold restFreeFallAccel; rw [hb1]; ring
    have habs : |restFreeFallAccel μ₂ m₀ K K'| < |restFreeFallAccel μ₁ 0 K K'| := by
      rw [ha1]
      unfold restFreeFallAccel
      rw [abs_neg, abs_neg, abs_of_pos (mul_pos hb2_pos hK'), abs_of_pos (by linarith)]
      nlinarith
    have heot : eotvosParam (restFreeFallAccel μ₁ 0 K K') (restFreeFallAccel μ₂ m₀ K K') =
        2 * m₀ ^ 2 / (2 * μ₂ ^ 2 * K + m₀ ^ 2) := by
      unfold eotvosParam restFreeFallAccel
      rw [hb1]
      have hdiff : -(1 / 2 * K') - -(wEPBeta μ₂ m₀ K * K') = -((1 / 2 - wEPBeta μ₂ m₀ K) * K') := by ring
      have hsum : -(1 / 2 * K') + -(wEPBeta μ₂ m₀ K * K') = -((1 / 2 + wEPBeta μ₂ m₀ K) * K') := by ring
      rw [hdiff, hsum, abs_neg, abs_neg,
        abs_of_pos (mul_pos (by linarith) hK'),
        abs_of_pos (mul_pos (by linarith) hK')]
      unfold wEPBeta
      have hdenom2 : 0 < 2 * μ₂ ^ 2 * K + m₀ ^ 2 := by linarith
      field_simp [hK'.ne', hden.ne', hdenom2.ne']
      ring
    have heot_pos : 0 < eotvosParam (restFreeFallAccel μ₁ 0 K K') (restFreeFallAccel μ₂ m₀ K K') := by
      rw [heot]
      exact div_pos (by linarith) (by linarith)
    exact ⟨hb2_pos, hb2_lt, habs, heot, heot_pos⟩
  · intro μ₁ μ₂ m₁ m₂ K K' hμ₁ hμ₂ hK hK'
    have hμ₁2 : 0 < μ₁ ^ 2 := sq_pos_of_pos hμ₁
    have hμ₂2 : 0 < μ₂ ^ 2 := sq_pos_of_pos hμ₂
    have hd1 : 0 < μ₁ ^ 2 * K + m₁ ^ 2 := by nlinarith [sq_nonneg m₁]
    have hd2 : 0 < μ₂ ^ 2 * K + m₂ ^ 2 := by nlinarith [sq_nonneg m₂]
    have hb1_pos : 0 < wEPBeta μ₁ m₁ K := div_pos (mul_pos hμ₁2 hK) (by linarith)
    have hb2_pos : 0 < wEPBeta μ₂ m₂ K := div_pos (mul_pos hμ₂2 hK) (by linarith)
    have hiff1 : restFreeFallAccel μ₁ m₁ K K' = restFreeFallAccel μ₂ m₂ K K' ↔
        m₁ ^ 2 / μ₁ ^ 2 = m₂ ^ 2 / μ₂ ^ 2 := by
      unfold restFreeFallAccel wEPBeta
      constructor
      · intro h
        have h' : μ₁ ^ 2 * K / (2 * (μ₁ ^ 2 * K + m₁ ^ 2)) =
            μ₂ ^ 2 * K / (2 * (μ₂ ^ 2 * K + m₂ ^ 2)) := by
          have : -(μ₁ ^ 2 * K / (2 * (μ₁ ^ 2 * K + m₁ ^ 2)) * K') =
              -(μ₂ ^ 2 * K / (2 * (μ₂ ^ 2 * K + m₂ ^ 2)) * K') := h
          exact mul_right_cancel₀ hK' (by linarith)
        rw [div_eq_div_iff (by linarith) (by linarith)] at h'
        rw [div_eq_div_iff hμ₁2.ne' hμ₂2.ne']
        nlinarith
      · intro h
        rw [div_eq_div_iff hμ₁2.ne' hμ₂2.ne'] at h
        have h' : μ₁ ^ 2 * K / (2 * (μ₁ ^ 2 * K + m₁ ^ 2)) =
            μ₂ ^ 2 * K / (2 * (μ₂ ^ 2 * K + m₂ ^ 2)) := by
          rw [div_eq_div_iff (by linarith) (by linarith)]
          nlinarith
        rw [h']
    have hsum_ne : |restFreeFallAccel μ₁ m₁ K K' + restFreeFallAccel μ₂ m₂ K K'| ≠ 0 := by
      unfold restFreeFallAccel
      have heq : -(wEPBeta μ₁ m₁ K * K') + -(wEPBeta μ₂ m₂ K * K') =
          -((wEPBeta μ₁ m₁ K + wEPBeta μ₂ m₂ K) * K') := by ring
      rw [heq, abs_neg, abs_mul]
      exact mul_ne_zero (abs_pos.mpr (by linarith)).ne' (abs_pos.mpr hK').ne'
    have hiff2 : eotvosParam (restFreeFallAccel μ₁ m₁ K K') (restFreeFallAccel μ₂ m₂ K K') = 0 ↔
        m₁ ^ 2 / μ₁ ^ 2 = m₂ ^ 2 / μ₂ ^ 2 := by
      rw [← hiff1]
      unfold eotvosParam
      rw [div_eq_zero_iff]
      constructor
      · intro h
        rcases h with hnum | hden
        · have habs : |restFreeFallAccel μ₁ m₁ K K' - restFreeFallAccel μ₂ m₂ K K'| = 0 := by
            linarith
          exact sub_eq_zero.mp (abs_eq_zero.mp habs)
        · exact absurd hden hsum_ne
      · intro h
        left; rw [h, sub_self, abs_zero, mul_zero]
    exact ⟨hiff1, hiff2⟩

end Part2WeakEquivalencePrinciple

/-! ##########################################################################################
    PART 3 — LOCAL SCREENING-VS-SPINODAL DICHOTOMY, CONSERVED-BUDGET MASSLESS LAPLACIAN,
    & LOCALIZED CORE-SATURATION ANTI-COLLAPSE BARRIER (`root := .mathematics`)
    ########################################################################################## -/

section Part3MasslessLimitAndCoreBarrier

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Exact zero-mean subspace predicate `∑ i, v i = 0`. -/
def IsZeroMean (v : ι → ℝ) : Prop :=
  ∑ i, v i = 0

/-- **Localized Core-Saturation Exterior Maximum Principle:**
If `P i j ≥ 0`, every exterior site `x ∉ S` has zero exterior source and strictly row-dominant
living operator `J u = 0` (`f x * u x - ∑ j, P x j * u j = 0`, `∑ j, P x j < f x`), and every
core site `y ∈ S` obeys `u y ≤ Δ_core` (`0 ≤ Δ_core`), then every exterior site obeys
`u x ≤ Δ_core` (and strictly `u x < Δ_core` whenever `0 < Δ_core`). -/
lemma exterior_core_clamped_maximum_principle
    {f : ι → ℝ} {P : Matrix ι ι ℝ} {S : Finset ι} {u : ι → ℝ} {Δ_core : ℝ}
    (hP : ∀ i j, 0 ≤ P i j)
    (hdom : ∀ x, x ∉ S → ∑ j, P x j < f x)
    (hzero_ext : ∀ x, x ∉ S → ((mMatrix f P).mulVec u) x = 0)
    (hcore : ∀ y, y ∈ S → u y ≤ Δ_core)
    (hΔ_nn : 0 ≤ Δ_core) :
    (∀ i, u i ≤ Δ_core) ∧ (0 < Δ_core → ∀ x, x ∉ S → u x < Δ_core) := by
  have hle_all : ∀ i, u i ≤ Δ_core := by
    by_cases hne : (Finset.univ : Finset ι).Nonempty
    · obtain ⟨i0, _, hi0_max⟩ := Finset.exists_max_image Finset.univ u hne
      intro i
      have hle_i0 : u i ≤ u i0 := hi0_max i (Finset.mem_univ i)
      suffices h0 : u i0 ≤ Δ_core by linarith
      by_cases hi0S : i0 ∈ S
      · exact hcore i0 hi0S
      · by_contra hgt
        push Not at hgt
        have hu0_pos : 0 < u i0 := by linarith
        have hrow := hzero_ext i0 hi0S
        have hexp : f i0 * u i0 - ∑ j, P i0 j * u j = 0 := by
          rw [mMatrix, Matrix.sub_mulVec, Pi.sub_apply, Matrix.mulVec_diagonal] at hrow
          simpa [Matrix.mulVec, dotProduct] using hrow
        have hsum_le : ∑ j, P i0 j * u j ≤ (∑ j, P i0 j) * u i0 := by
          rw [Finset.sum_mul]
          apply Finset.sum_le_sum
          intro j _
          exact mul_le_mul_of_nonneg_left (hi0_max j (Finset.mem_univ j)) (hP i0 j)
        have hstrict : (∑ j, P i0 j) * u i0 < f i0 * u i0 :=
          mul_lt_mul_of_pos_right (hdom i0 hi0S) hu0_pos
        linarith
    · intro i; exact absurd ⟨i, Finset.mem_univ i⟩ hne
  refine ⟨hle_all, ?_⟩
  intro hΔ_pos x hx
  have hrow := hzero_ext x hx
  have hexp : f x * u x - ∑ j, P x j * u j = 0 := by
    rw [mMatrix, Matrix.sub_mulVec, Pi.sub_apply, Matrix.mulVec_diagonal] at hrow
    simpa [Matrix.mulVec, dotProduct] using hrow
  have hsum_le : ∑ j, P x j * u j ≤ (∑ j, P x j) * Δ_core := by
    rw [Finset.sum_mul]
    apply Finset.sum_le_sum
    intro j _
    exact mul_le_mul_of_nonneg_left (hle_all j) (hP x j)
  have hfx_pos : 0 < f x := lt_of_le_of_lt (Finset.sum_nonneg fun j _ => hP x j) (hdom x hx)
  have hstrict : (∑ j, P x j) * Δ_core < f x * Δ_core :=
    mul_lt_mul_of_pos_right (hdom x hx) hΔ_pos
  have hfxu : f x * u x < f x * Δ_core := by linarith
  exact lt_of_mul_lt_mul_left hfxu hfx_pos.le

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Establishes (3A) the exact local living-CLR screening-vs-spinodal tradeoff
(`p₁ * m² * χ_unif = 1`), (3B) conserved-budget zero-mean massless Laplacian stability and
strict deepening over EVERY screened Yukawa mass `m² > 0`
(`s · u₀ - s · u_m = (u₀ - u_m) · L (u₀ - u_m) + m² ‖u_m‖² = m² (u₀ · u_m) > 0`), and
(3C) the localized core-saturation anti-collapse exterior barrier. -/
theorem screening_spinodal_dichotomy_conserved_budget_massless_and_core_barrier_law :
    -- (3A) Local living-CLR screening-vs-spinodal tradeoff: p₁ * m² * χ_unif = 1
    (∀ (L : Matrix ι ι ℝ) (δ_gap p₁ : ℝ),
      L.mulVec (fun _ => 1) = 0 → 0 < p₁ → 0 < δ_gap →
      let J_m : Matrix ι ι ℝ := δ_gap • (1 : Matrix ι ι ℝ) + p₁ • L
      let m_sq : ℝ := δ_gap / p₁
      let χ_unif : ℝ := 1 / δ_gap
      J_m.mulVec (fun _ => 1) = δ_gap • (fun _ => 1) ∧
      0 < m_sq ∧ 0 < χ_unif ∧ p₁ * m_sq * χ_unif = 1 ∧
      (∀ δ₂ : ℝ, 0 < δ₂ → δ₂ < δ_gap → 1 / δ_gap < 1 / δ₂)) ∧
    -- (3B) Conserved-budget zero-mean massless Laplacian law: strict stability on 1⊥ at m² = 0
    --      and exact strict deepening over EVERY screened Yukawa mass m² > 0
    (∀ (L : Matrix ι ι ℝ) (s u₀ u_m : ι → ℝ) (m_sq : ℝ),
      L.IsSymm →
      (∀ v, 0 ≤ dotProduct v (L.mulVec v)) →
      (∀ v, IsZeroMean v → v ≠ 0 → 0 < dotProduct v (L.mulVec v)) →
      0 < m_sq → s ≠ 0 → IsZeroMean u₀ →
      L.mulVec u₀ = s →
      (m_sq • (1 : Matrix ι ι ℝ) + L).mulVec u_m = s →
      (∀ v₀ : ι → ℝ, IsZeroMean v₀ → L.mulVec v₀ = s → v₀ = u₀) ∧
      dotProduct s u₀ - dotProduct s u_m =
        dotProduct (u₀ - u_m) (L.mulVec (u₀ - u_m)) + m_sq * dotProduct u_m u_m ∧
      dotProduct s u₀ - dotProduct s u_m = m_sq * dotProduct u₀ u_m ∧
      dotProduct s u_m < dotProduct s u₀) ∧
    -- (3C) Localized core-saturation anti-collapse exterior barrier
    (∀ (f : ι → ℝ) (P : Matrix ι ι ℝ) (S : Finset ι) (u : ι → ℝ) (Δ_core : ℝ),
      (∀ i j, 0 ≤ P i j) →
      (∀ x, x ∉ S → ∑ j, P x j < f x) →
      (∀ x, x ∉ S → ((mMatrix f P).mulVec u) x = 0) →
      (∀ y, y ∈ S → u y ≤ Δ_core) →
      0 ≤ Δ_core →
      (∀ i, u i ≤ Δ_core) ∧ (0 < Δ_core → ∀ x, x ∉ S → u x < Δ_core)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro L δ_gap p₁ hL1 hp₁ hδ J_m m_sq χ_unif
    have hmul : J_m.mulVec (fun _ => 1) = δ_gap • (fun _ => 1) := by
      dsimp only [J_m]
      rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
        Matrix.smul_mulVec, hL1, smul_zero, add_zero]
    refine ⟨hmul, div_pos hδ hp₁, div_pos one_pos hδ, ?_, ?_⟩
    · dsimp only [m_sq, χ_unif]; field_simp [hp₁.ne', hδ.ne']
    · intro δ₂ hδ₂ hlt
      exact one_div_lt_one_div_of_lt hδ₂ hlt
  · intro L s u₀ u_m m_sq hLsym hLpsd hLfied hm hs hzm_u₀ hu₀ hu_m
    have huniq : ∀ v₀ : ι → ℝ, IsZeroMean v₀ → L.mulVec v₀ = s → v₀ = u₀ := by
      intro v₀ hzm_v₀ hv₀
      by_contra hne
      have hdiff_ne : v₀ - u₀ ≠ 0 := sub_ne_zero.mpr hne
      have hdiff_zm : IsZeroMean (v₀ - u₀) := by
        simp only [IsZeroMean, Pi.sub_apply, Finset.sum_sub_distrib]
        rw [hzm_v₀, hzm_u₀, sub_self]
      have hLdiff : L.mulVec (v₀ - u₀) = 0 := by
        rw [Matrix.mulVec_sub, hv₀, hu₀, sub_self]
      have hpos := hLfied (v₀ - u₀) hdiff_zm hdiff_ne
      rw [hLdiff, dotProduct_zero] at hpos
      exact lt_irrefl 0 hpos
    have hLe : L.mulVec (u₀ - u_m) = m_sq • u_m := by
      rw [Matrix.mulVec_sub, hu₀]
      have h1 : m_sq • u_m + L.mulVec u_m = s := by
        simpa [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec] using hu_m
      ext i
      have hi := congrFun h1 i
      simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at hi ⊢
      linarith
    have hid2 : dotProduct s u₀ - dotProduct s u_m = m_sq * dotProduct u₀ u_m := by
      calc
        dotProduct s u₀ - dotProduct s u_m = dotProduct s (u₀ - u_m) := by
          rw [dotProduct_sub]
        _ = dotProduct (L.mulVec u₀) (u₀ - u_m) := by rw [hu₀]
        _ = dotProduct u₀ (L.mulVec (u₀ - u_m)) := by
          rw [dotProduct_comm, dotProduct_mulVec_comm_of_symm hLsym (u₀ - u_m) u₀]
        _ = dotProduct u₀ (m_sq • u_m) := by rw [hLe]
        _ = m_sq * dotProduct u₀ u_m := by rw [dotProduct_smul, smul_eq_mul]
    have hid1 : dotProduct s u₀ - dotProduct s u_m =
        dotProduct (u₀ - u_m) (L.mulVec (u₀ - u_m)) + m_sq * dotProduct u_m u_m := by
      rw [hid2, hLe, dotProduct_smul, smul_eq_mul]
      have hdecomp : dotProduct u₀ u_m = dotProduct (u₀ - u_m) u_m + dotProduct u_m u_m := by
        rw [sub_dotProduct]; ring
      rw [hdecomp]; ring
    have hum_ne : u_m ≠ 0 := by
      intro h0
      rw [h0, Matrix.mulVec_zero] at hu_m
      exact hs hu_m.symm
    have hnorm_pos : 0 < dotProduct u_m u_m := by
      obtain ⟨i0, hi0⟩ : ∃ i0, u_m i0 ≠ 0 := by
        by_contra hall; push Not at hall; exact hum_ne (funext hall)
      simp only [dotProduct]
      apply Finset.sum_pos'
      · intro i _; exact mul_self_nonneg (u_m i)
      · exact ⟨i0, Finset.mem_univ i0, mul_self_pos.mpr hi0⟩
    have hstrict : dotProduct s u_m < dotProduct s u₀ := by
      have h1 := hLpsd (u₀ - u_m)
      have h2 := mul_pos hm hnorm_pos
      linarith [hid1]
    exact ⟨huniq, hid1, hid2, hstrict⟩
  · intro f P S u Δ_core hP hdom hzero hcore hΔ
    exact exterior_core_clamped_maximum_principle hP hdom hzero hcore hΔ

end Part3MasslessLimitAndCoreBarrier

/-! ##########################################################################################
    PART 4 — `.rooted` 3-SHELL LIVING TWO-BODY, WEP & MASSLESS-LAPLACIAN MASTER BRIDGE
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedTwoBodyWEPAndMasslessBridge

/-- 3-node reflecting chain graph Laplacian `L₃ = 2 (I - threeShellT)` directly coupled to
Module 107's 3-shell living-bowl chain. -/
def threeShellLaplacian : Matrix (Fin 3) (Fin 3) ℝ :=
  (2 : ℝ) • ((1 : Matrix (Fin 3) (Fin 3) ℝ) - threeShellT)

/-- Zero-mean dipole source `s_dip = (1, 0, -1) ∈ 1⊥` on the 3-shell chain. -/
def dipoleSource3 : Fin 3 → ℝ := ![1, 0, -1]

lemma threeShellT_symm : threeShellT.IsSymm := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [threeShellT]

lemma threeShellLaplacian_props :
    threeShellLaplacian.IsSymm ∧
    threeShellLaplacian.mulVec (fun _ => 1) = 0 ∧
    (∀ v : Fin 3 → ℝ, dotProduct v (threeShellLaplacian.mulVec v) =
      (v 0 - v 1) ^ 2 + (v 1 - v 2) ^ 2) ∧
    (∀ v : Fin 3 → ℝ, 0 ≤ dotProduct v (threeShellLaplacian.mulVec v)) ∧
    (∀ v : Fin 3 → ℝ, IsZeroMean v → v ≠ 0 → 0 < dotProduct v (threeShellLaplacian.mulVec v)) ∧
    IsZeroMean dipoleSource3 ∧
    threeShellLaplacian.mulVec dipoleSource3 = dipoleSource3 ∧
    dotProduct dipoleSource3 dipoleSource3 = 2 := by
  have hsym : threeShellLaplacian.IsSymm := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [threeShellLaplacian, threeShellT]
  have hL1 : threeShellLaplacian.mulVec (fun _ => 1) = 0 := by
    ext i
    fin_cases i <;>
    simp [threeShellLaplacian, threeShellT, Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;>
    norm_num
  have hquad : ∀ v : Fin 3 → ℝ, dotProduct v (threeShellLaplacian.mulVec v) =
      (v 0 - v 1) ^ 2 + (v 1 - v 2) ^ 2 := by
    intro v
    simp [threeShellLaplacian, threeShellT, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    ring
  have hpsd : ∀ v : Fin 3 → ℝ, 0 ≤ dotProduct v (threeShellLaplacian.mulVec v) := by
    intro v; rw [hquad v]; positivity
  have hfied : ∀ v : Fin 3 → ℝ, IsZeroMean v → v ≠ 0 →
      0 < dotProduct v (threeShellLaplacian.mulVec v) := by
    intro v hzm hne
    rw [hquad v]
    have hsum : v 0 + v 1 + v 2 = 0 := by
      simpa [IsZeroMean, Fin.sum_univ_three, add_assoc] using hzm
    by_contra hle
    push Not at hle
    have h01 : v 0 - v 1 = 0 := by nlinarith [sq_nonneg (v 0 - v 1), sq_nonneg (v 1 - v 2)]
    have h12 : v 1 - v 2 = 0 := by nlinarith [sq_nonneg (v 0 - v 1), sq_nonneg (v 1 - v 2)]
    have hall : v = 0 := by
      ext i; fin_cases i <;> simp <;> linarith
    exact hne hall
  have hzm_dip : IsZeroMean dipoleSource3 := by
    simp [IsZeroMean, dipoleSource3, Fin.sum_univ_three]
  have hLdip : threeShellLaplacian.mulVec dipoleSource3 = dipoleSource3 := by
    ext i
    fin_cases i <;>
    simp [threeShellLaplacian, threeShellT, dipoleSource3, Matrix.mulVec, dotProduct,
      Fin.sum_univ_three] <;>
    norm_num
  have hnorm_dip : dotProduct dipoleSource3 dipoleSource3 = 2 := by
    simp [dipoleSource3, dotProduct, Fin.sum_univ_three]
    norm_num
  exact ⟨hsym, hL1, hquad, hpsd, hfied, hzm_dip, hLdip, hnorm_dip⟩

/-- **Part 4 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`S.r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`)
and Module 107's 3-shell living `CliffordCLR` network into ONE unified closure certifying:
1. Positive living 3-shell equilibria `0 < K_threeQ 0 < K_threeQ 1 < K_threeQ 2 < S.K_4D`
   solving `alignedCliffordCLR_U1 S.η 6 = 0` with nonlinear super-additive midpoint deepening;
2. Exact living two-body binding energies `V_int(G_threeQ, s₀, s₂) = -36/55 < -2/15 = V_int(G_half, s₀, s₂) < 0`
   (strict cliff-approach deepening of mutual attraction), vs. exact `0` on disjoint Local-CLR;
3. Exact Weak Equivalence Principle universality (`η = 0`) for arbitrary distinct geometric
   probe species `μ₁, μ₂ > 0` falling in the living bowl gradient `K' = K_threeQ 2 - K_threeQ 1 > 0`,
   contrasted directly against strictly positive Eötvös violation `η > 0` for any bare-mass-admixed
   probe `m₀ > 0` in the exact same living bowl;
4. Exact conserved-budget massless deepening (`2 > 2 / (1 + m²)`) for EVERY `m² > 0` on the
   3-shell Laplacian `L₃ = 2 (I - threeShellT)` for `s_dip ∈ 1⊥` with zero uniform collapse;
5. Strict core-clamped anti-collapse exterior barrier on the 3-shell living chain. -/
theorem canonical_living_two_body_wep_and_massless_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let c_inf : ℝ := 5 / 6
    let h : ℝ := 1 / 48
    let c_threeQ : Fin 3 → ℝ := fun i => c_inf - h * (threeShellG_threeQ.mulVec coreSource3) i
    let c_AB_mid : ℝ := c_inf - h * ((threeShellG_threeQ.mulVec (coreSource3 + outerSource3)) 1)
    -- (1) Living 3-shell CliffordCLR equilibrium & two-body mutual binding hierarchy
    alignedCliffordCLR_U1 S.η 6 c_inf S.K_4D = 0 ∧
    twoBodyBindingEnergy threeShellG_threeQ coreSource3 outerSource3 = -(36 / 55) ∧
    twoBodyBindingEnergy threeShellG_half coreSource3 outerSource3 = -(2 / 15) ∧
    twoBodyBindingEnergy threeShellG_threeQ coreSource3 outerSource3 <
      twoBodyBindingEnergy threeShellG_half coreSource3 outerSource3 ∧
    twoBodyBindingEnergy threeShellG_half coreSource3 outerSource3 < 0 ∧
    twoBodyBindingEnergy (1 : Matrix (Fin 3) (Fin 3) ℝ) coreSource3 outerSource3 = 0 ∧
    -- (2) Living equilibria + exact WEP universality vs. bare-mass Eötvös violation on the living bowl
    (∃ (K_threeQ : Fin 3 → ℝ) (K_AB_mid : ℝ),
      (∀ i, 0 < K_threeQ i ∧ alignedCliffordCLR_U1 S.η 6 (c_threeQ i) (K_threeQ i) = 0) ∧
      (0 < K_AB_mid ∧ alignedCliffordCLR_U1 S.η 6 c_AB_mid K_AB_mid = 0) ∧
      (K_threeQ 0 < K_threeQ 1 ∧ K_threeQ 1 < K_threeQ 2 ∧ K_threeQ 2 < S.K_4D) ∧
      (K_AB_mid - S.K_4D < (K_threeQ 1 - S.K_4D) + (K_threeQ 1 - S.K_4D)) ∧
      let K_mid := K_threeQ 1
      let K_grad := K_threeQ 2 - K_threeQ 1
      0 < K_grad ∧
      (∀ μ₁ μ₂ : ℝ, 0 < μ₁ → 0 < μ₂ →
        restFreeFallAccel μ₁ 0 K_mid K_grad < 0 ∧
        restFreeFallAccel μ₁ 0 K_mid K_grad = restFreeFallAccel μ₂ 0 K_mid K_grad ∧
        eotvosParam (restFreeFallAccel μ₁ 0 K_mid K_grad)
          (restFreeFallAccel μ₂ 0 K_mid K_grad) = 0) ∧
      (∀ μ₁ μ₂ m₀ : ℝ, 0 < μ₁ → 0 < μ₂ → 0 < m₀ →
        |restFreeFallAccel μ₂ m₀ K_mid K_grad| < |restFreeFallAccel μ₁ 0 K_mid K_grad| ∧
        0 < eotvosParam (restFreeFallAccel μ₁ 0 K_mid K_grad)
          (restFreeFallAccel μ₂ m₀ K_mid K_grad))) ∧
    -- (3) Conserved-budget massless deepening on L₃ vs. every screened Yukawa mass m² > 0
    (∀ m_sq : ℝ, 0 < m_sq →
      let u_m : Fin 3 → ℝ := (1 / (1 + m_sq)) • dipoleSource3
      (m_sq • (1 : Matrix (Fin 3) (Fin 3) ℝ) + threeShellLaplacian).mulVec u_m = dipoleSource3 ∧
      dotProduct dipoleSource3 u_m = 2 / (1 + m_sq) ∧
      dotProduct dipoleSource3 u_m < dotProduct dipoleSource3 dipoleSource3) ∧
    -- (4) Strict core-clamped anti-collapse exterior barrier on the 3-shell chain
    (∀ (u : Fin 3 → ℝ) (Δ_core : ℝ),
      0 < Δ_core → u 0 ≤ Δ_core →
      (∀ x : Fin 3, x ∉ ({0} : Finset (Fin 3)) →
        ((mMatrix (fun _ => (1 : ℝ)) ((3 / 4 : ℝ) • threeShellT)).mulVec u) x = 0) →
      u 1 < Δ_core ∧ u 2 < Δ_core) := by
  intro c_inf h c_threeQ c_AB_mid
  have h107 := canonical_living_three_shell_spatial_bowl_and_optical_bridge S hr4
  dsimp only at h107
  obtain ⟨hvac_clr, _, _Kh, Kq, KAB, _, hKq, hKAB, _, hKq_ord, _, _, _, hsup⟩ := h107
  have hbind_q : twoBodyBindingEnergy threeShellG_threeQ coreSource3 outerSource3 = -(36 / 55) := by
    simp [twoBodyBindingEnergy, threeShellG_threeQ, coreSource3, outerSource3,
      Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  have hbind_h : twoBodyBindingEnergy threeShellG_half coreSource3 outerSource3 = -(2 / 15) := by
    simp [twoBodyBindingEnergy, threeShellG_half, coreSource3, outerSource3,
      Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  have hbind_loc : twoBodyBindingEnergy (1 : Matrix (Fin 3) (Fin 3) ℝ) coreSource3 outerSource3 = 0 := by
    simp [twoBodyBindingEnergy, coreSource3, outerSource3, Matrix.one_mulVec, dotProduct,
      Fin.sum_univ_three]
  refine ⟨hvac_clr, hbind_q, hbind_h, by rw [hbind_q, hbind_h]; norm_num,
    by rw [hbind_h]; norm_num, hbind_loc, ?_, ?_, ?_⟩
  · refine ⟨Kq, KAB, fun i => ⟨(hKq i).1, (hKq i).2.1⟩, ⟨hKAB.1, hKAB.2.1⟩, hKq_ord, hsup, ?_, ?_, ?_⟩
    · linarith [hKq_ord.2.1]
    · intro μ₁ μ₂ hμ₁ hμ₂
      have hKmid : 0 < Kq 1 := (hKq 1).1
      have hKgrad : 0 < Kq 2 - Kq 1 := by linarith [hKq_ord.2.1]
      have hwep := weak_equivalence_principle_geometric_universality_and_eotvos_dichotomy.2.2.1
        μ₁ μ₂ (Kq 1) (Kq 2 - Kq 1) hμ₁ hμ₂ hKmid hKgrad.ne'
      exact ⟨by rw [hwep.2.1]; linarith, hwep.2.2.1, hwep.2.2.2⟩
    · intro μ₁ μ₂ m₀ hμ₁ hμ₂ hm₀
      have hKmid : 0 < Kq 1 := (hKq 1).1
      have hKgrad : 0 < Kq 2 - Kq 1 := by linarith [hKq_ord.2.1]
      have hmix := weak_equivalence_principle_geometric_universality_and_eotvos_dichotomy.2.2.2.2.1
        μ₁ μ₂ m₀ (Kq 1) (Kq 2 - Kq 1) hμ₁ hμ₂ hm₀ hKmid hKgrad
      exact ⟨hmix.2.2.1, hmix.2.2.2.2⟩
  · intro m_sq hm u_m
    obtain ⟨hLsym, _, _, hLpsd, hLfied, hzm_dip, hLdip, hnorm⟩ := threeShellLaplacian_props
    have hsolve : (m_sq • (1 : Matrix (Fin 3) (Fin 3) ℝ) + threeShellLaplacian).mulVec u_m =
        dipoleSource3 := by
      dsimp only [u_m]
      rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
        Matrix.mulVec_smul, hLdip, smul_smul, ← add_smul]
      have h1 : (m_sq * (1 / (1 + m_sq)) + 1 / (1 + m_sq)) = 1 := by
        field_simp [(by linarith : (0 : ℝ) < 1 + m_sq).ne']; ring
      rw [h1, one_smul]
    have hdot : dotProduct dipoleSource3 u_m = 2 / (1 + m_sq) := by
      dsimp only [u_m]
      rw [dotProduct_smul, hnorm, smul_eq_mul]
      ring
    have hdip_ne : dipoleSource3 ≠ 0 := by
      intro h0
      have := congrFun h0 0
      simp [dipoleSource3] at this
    have hstrict := (screening_spinodal_dichotomy_conserved_budget_massless_and_core_barrier_law.2.1
      threeShellLaplacian dipoleSource3 dipoleSource3 u_m m_sq
      hLsym hLpsd hLfied hm hdip_ne hzm_dip hLdip hsolve).2.2.2
    exact ⟨hsolve, hdot, hstrict⟩
  · intro u Δ_core hΔ hu0 hzero
    have hPnn : ∀ i j : Fin 3, 0 ≤ ((3 / 4 : ℝ) • threeShellT) i j := by
      intro i j; fin_cases i <;> fin_cases j <;> norm_num [threeShellT]
    have hdom : ∀ x : Fin 3, x ∉ ({0} : Finset (Fin 3)) →
        ∑ j : Fin 3, ((3 / 4 : ℝ) • threeShellT) x j < 1 := by
      intro x _
      fin_cases x <;>
      simp [threeShellT, Fin.sum_univ_three] <;> norm_num
    have hcore : ∀ y : Fin 3, y ∈ ({0} : Finset (Fin 3)) → u y ≤ Δ_core := by
      intro y hy
      simp only [Finset.mem_singleton] at hy
      subst hy; exact hu0
    have hbar := (exterior_core_clamped_maximum_principle hPnn hdom hzero hcore hΔ.le).2 hΔ
    exact ⟨hbar 1 (by decide), hbar 2 (by decide)⟩

/-- **Part 4 Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive instantiation of `canonical_living_two_body_wep_and_massless_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_two_body_wep_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      twoBodyBindingEnergy threeShellG_threeQ coreSource3 outerSource3 <
        twoBodyBindingEnergy threeShellG_half coreSource3 outerSource3 ∧
      twoBodyBindingEnergy threeShellG_half coreSource3 outerSource3 < 0 ∧
      twoBodyBindingEnergy (1 : Matrix (Fin 3) (Fin 3) ℝ) coreSource3 outerSource3 = 0 ∧
      (∃ (K_threeQ : Fin 3 → ℝ),
        (∀ i, 0 < K_threeQ i) ∧
        0 < K_threeQ 2 - K_threeQ 1 ∧
        eotvosParam (restFreeFallAccel 1 0 (K_threeQ 1) (K_threeQ 2 - K_threeQ 1))
          (restFreeFallAccel 3 0 (K_threeQ 1) (K_threeQ 2 - K_threeQ 1)) = 0 ∧
        0 < eotvosParam (restFreeFallAccel 1 0 (K_threeQ 1) (K_threeQ 2 - K_threeQ 1))
          (restFreeFallAccel 1 1 (K_threeQ 1) (K_threeQ 2 - K_threeQ 1))) ∧
      (dotProduct dipoleSource3 ((1 / 2 : ℝ) • dipoleSource3) <
        dotProduct dipoleSource3 dipoleSource3) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_two_body_wep_and_massless_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, _, _, hlt1, hlt2, hloc, ⟨Kq, _KAB, hKq, _, _, _, hgrad, hwep, hmix⟩, hmass, _⟩ := hbr
  have hm1 := hmass 1 one_pos
  have hhalf : (1 / (1 + (1 : ℝ))) = 1 / 2 := by norm_num
  rw [hhalf] at hm1
  refine ⟨S, hr4, hr5, hvac, hlt1, hlt2, hloc,
    ⟨Kq, fun i => (hKq i).1, hgrad,
      (hwep 1 3 one_pos (by norm_num)).2.2,
      (hmix 1 1 1 one_pos one_pos one_pos).2⟩,
    hm1.2.2⟩

end Part4RootedTwoBodyWEPAndMasslessBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 108)
    ########################################################################################## -/

section RegisteredNodes

def node_living_two_body_variational_binding_reciprocity_and_attraction_law : NodeMeta :=
  { decl := ``living_two_body_variational_binding_reciprocity_and_attraction_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod107.{mMatrix, mmatrix_inv_positivity_of_row_dom}, Mathlib.{exists_hasDerivAt_eq_slope, Matrix.mul_nonsing_inv, Matrix.nonsing_inv_mul, Finset.sum_pos', Finset.sum_comm, linarith, nlinarith}",
      "MODEL: finite-graph living quadratic free energy Q_J(s, Delta K) = (1/2) Delta K . J Delta K + s . Delta K for symmetric strictly row-dominant M-matrix J = diagonal f - P, all-orders differentiable envelope free energy g(s), and continuous translation-invariant pair potential V(x_A, x_B) = -q_A q_B g(x_B - x_A)",
      "SCOPE: proves directly in the registered headline (1A) strict positive-definiteness of symmetric strictly row-dominant M-matrices via exact margin+Dirichlet decomposition, unique global minimization at Delta K* = -G s with G^T = G, exact two-body binding energy V_int = -s_A . G s_B, exact reciprocity V_int(s_A, s_B) = V_int(s_B, s_A), strict mutual binding V_int < 0 on positive connected pairs, and exact zero binding V_int = 0 on disjoint Local-CLR controls (P_off = 0); (1B) exact all-orders nonlinear variational envelope mutual binding g(s_A + s_B) - g(s_A) - g(s_B) + g(0) < 0 from monotone cross-depression via MVT; and (1C) exact continuous inward mutual forces F_A > 0, F_B < 0 and Newton's Third Law F_A + F_B = 0. HARD BOUNDARY: adiabatic/variational two-body binding and continuous-coordinate force law; full unpinned dynamical 3D inertial wavepacket mutual attraction with live dK/dt != 0 is tested empirically in EXP-LP-108"
    ],
    title := "PART 1 (MOD 108) — LIVING TWO-BODY VARIATIONAL BINDING, RECIPROCITY & ALL-ORDERS ENVELOPE ATTRACTION",
    paper := "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean (Module 108, Part 1)" }

def node_weak_equivalence_principle_geometric_universality_and_eotvos_dichotomy : NodeMeta :=
  { decl := ``weak_equivalence_principle_geometric_universality_and_eotvos_dichotomy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{HasDerivAt.sqrt, HasDerivAt.div_const, HasDerivAt.mul_const, Real.sq_sqrt, abs_neg, div_eq_div_iff, linarith, nlinarith}",
      "MODEL: optical-metric massless wavepacket dispersion omega(x) = sqrt(K(x)/I_s) * Omega and composite rest dispersion omega(x, k) = sqrt(M_s(K(x))^2 + K(x) k^2) with M_s(K) = sqrt(mu_s^2 K + m_{0,s}^2), sensitivity beta_s(K) = K M_s'(K)/M_s(K), rest acceleration a_s = -beta_s(K) K', and Eotvos parameter eta(a_1, a_2) = 2|a_1 - a_2|/|a_1 + a_2|",
      "SCOPE: proves directly in the registered headline (2A) exact optical/massless wavepacket WEP universality (-omega'/omega = -K'/(2K) independent of I_s and Omega); (2B) exact HasDerivAt and closed-form sensitivity beta_s(K) = mu_s^2 K / (2(mu_s^2 K + m_{0,s}^2)) in [0, 1/2]; (2C) exact WEP universality (beta = 1/2, a = -K'/2, eta = 0) across all purely geometric lattice-bound species (m_0 = 0, arbitrary mu_1, mu_2 > 0); (2D) exact zero rest free-fall for pure bare fixed-mass species (mu = 0, m_0 > 0); (2E) strict suppression and exact nonzero Eotvos violation eta = 2 m_0^2 / (2 mu^2 K + m_0^2) > 0 for mixed bare-mass probes; and (2F) exact general biconditional a_1 = a_2 <-> m_{0,1}^2/mu_1^2 = m_{0,2}^2/mu_2^2 <-> eta = 0. HARD BOUNDARY: eikonal/WKB local-dispersion free-fall law; finite-wavelength discrete 3D dispersive wavepackets and bare-mass probe controls are tested dynamically in EXP-LP-108"
    ],
    title := "PART 2 (MOD 108) — WEAK EQUIVALENCE PRINCIPLE UNIVERSALITY & BARE-MASS EÖTVÖS DICHOTOMY",
    paper := "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean (Module 108, Part 2)" }

def node_screening_spinodal_dichotomy_conserved_budget_massless_and_core_barrier_law : NodeMeta :=
  { decl := ``screening_spinodal_dichotomy_conserved_budget_massless_and_core_barrier_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod107.{mMatrix}, Mathlib.{Finset.exists_max_image, Finset.sum_pos', Finset.sum_le_sum, one_div_lt_one_div_of_lt, linarith, nlinarith}",
      "MODEL: d-regular living screened Jacobian J_m = delta_gap I + p_1 L (L 1 = 0), symmetric PSD Laplacian L with positive Fiedler gap on zero-mean subspace 1^perp, and localized core-clamped exterior M-matrix boundary value problem",
      "SCOPE: proves directly in the registered headline (3A) exact local living-CLR screening-vs-spinodal tradeoff p_1 * m^2 * chi_unif = 1 showing positive bulk stability forces finite Yukawa screening m^2 > 0 while m^2 -> 0^+ diverges uniform collapse susceptibility; (3B) conserved-budget zero-mean stability at m^2 = 0 on 1^perp and exact identity s.u_0 - s.u_m = (u_0 - u_m).L(u_0 - u_m) + m^2 ||u_m||^2 = m^2 (u_0.u_m) > 0 proving conserved-budget massless binding strictly deepens over every screened mass m^2 > 0 without uniform collapse; and (3C) finite-graph exterior maximum principle proving localized core clamping u_core <= Delta_core prevents global bulk meltdown (u_ext < Delta_core). HARD BOUNDARY: linear M-matrix / graph-Laplacian comparison and linear exterior barrier; nonlinear dynamical conserved-budget 3D living CLR and horizon trapping are audited in EXP-LP-108/109"
    ],
    title := "PART 3 (MOD 108) — SCREENING-VS-SPINODAL TRADEOFF, CONSERVED-BUDGET MASSLESS LAPLACIAN & CORE BARRIER",
    paper := "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean (Module 108, Part 3)" }

def node_canonical_living_two_body_wep_and_massless_bridge : NodeMeta :=
  { decl := ``canonical_living_two_body_wep_and_massless_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod107.{threeShellT, threeShellG_half, threeShellG_threeQ, coreSource3, outerSource3, canonical_living_three_shell_spatial_bowl_and_optical_bridge}, Part1.{twoBodyBindingEnergy}, Part2.{restFreeFallAccel, eotvosParam}, Part3.{exterior_core_clamped_maximum_principle}",
      "MODEL: 3-shell reflecting living CliffordCLR chain at cubic r = 6, vacuum c_inf = 5/6 (matching S.K_4D), feedback rho in {1/2, 3/4}, and coupled 3-node Laplacian L_3 = 2(I - threeShellT) on dipole source s_dip = (1, 0, -1)",
      "SCOPE: wires Rung-0 SubstrateSpec S (S.r_4D = 5) directly to (1) exact living two-body binding hierarchy V_int(3/4) = -36/55 < V_int(1/2) = -2/15 < 0 vs exact 0 on disjoint Local-CLR; (2) living 3-shell equilibria K_threeQ with nonlinear super-additive midpoint deepening and exact WEP universality (eta = 0) across geometric species vs strictly positive Eotvos violation (eta > 0) for bare-mass-admixed probes in the exact same living bowl; (3) exact conserved-budget massless deepening 2 > 2/(1 + m^2) on L_3 for all m^2 > 0; and (4) strict core-clamped exterior anti-collapse barrier u_1, u_2 < Delta_core. HARD BOUNDARY (eft_interface_bridged): constructive 3-shell EFT interface bridge; live 3D unpinned wavepacket two-body attraction, continuing-CLR Galileo WEP tests, and conserved-budget sub-fold anti-collapse rescue + potential deepening are audited empirically in EXP-LP-108, while continuum 1/r radial scaling and massless horizon trapping remain reserved for Rung 2.14 (EXP-LP-109)"
    ],
    title := "PART 4A (MOD 108) — `.rooted` 3-SHELL LIVING TWO-BODY, WEP & MASSLESS-LAPLACIAN BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean (Module 108, Part 4)" }

def node_canonical_living_two_body_wep_witness : NodeMeta :=
  { decl := ``canonical_living_two_body_wep_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_two_body_wep_and_massless_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with strict living two-body binding hierarchy vs zero Local-CLR null, exact geometric WEP eta(1, 3) = 0 vs nonzero bare-mass Eotvos violation eta(geom, mixed) > 0 on the living bowl, and strict conserved-budget massless deepening over m^2 = 1. HARD BOUNDARY (eft_interface_bridged): constructive EFT witness; full 3D unpinned dynamics and WEP tests are executed in EXP-LP-108"
    ],
    title := "PART 4B (MOD 108) — NON-VACUOUS LIVING TWO-BODY & WEP WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean (Module 108, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit
