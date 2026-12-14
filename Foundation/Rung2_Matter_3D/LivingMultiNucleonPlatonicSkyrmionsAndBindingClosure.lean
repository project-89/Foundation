/-
  Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean
  (Module 94 — Rung 2.3: Multi-Nucleon Skyrmion Platonic Solids, Exact Fractional
   Living-vs-Frozen Binding-Shift Law, Orbit Selection Rules & Meta-Oscillator Export)

  Strictly aligned with:
    - Module 92: Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean
    - Module 93: Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean
    - Companion Benchmark: experiments/lattice_physics/exp_lp094_skyrmion_platonic_nuclei.py

  Five load-bearing theorem parts (0 sorry, strictly [propext, Classical.choice, Quot.sound]):
    Part 1: Multi-baryon signed-degree composition (disjoint patches with vacuum collar,
            charge-conjugation parity, same-sign additivity) and STRICT living
            Bogomol'nyi-Faddeev torus mass floor via Module 93's strict secant domination.
    Part 2: Convex softening excess `softeningExcess r s := K_vac r * s - E_clr r s`
            (distinct from Module 93's virial `D_clr`), exact C^1 derivative, global
            convexity, strict convexity below `s_melt`, affine plateau above `s_melt`,
            exact pairwise strain-concentration (2-point Karamata majorization) theorem
            with strictness below melting, and normalized strain-softening ratio identity.
    Part 3: Exact fractional binding-shift theorem (centerpiece):
              Delta_B^L - Delta_B^F = (F_1 S_B - F_B S_1)/(B F_1 L_1)
                                    = (1 - Delta_B^F)(f_B - f_1)/(1 - f_1),
              Delta_B^L < Delta_B^F  <->  f_B < f_1,
            plus the exact 3-term endpoint decomposition S_B = D[q_L] - G[q_L,K_L] - A_B,
            conditional variational sandwich D[q_F] <= S_B <= D[q_L], and exact cluster
            fission stability equivalence E_B < E_j + E_{B-j} <-> B Delta_B > j Delta_j + (B-j) Delta_{B-j}
            with explicit rational counterexample showing Delta_B > 0 does not guarantee
            stability against cluster fission.
    Part 4: Exact rational point-group orbit selection rules for Platonic nuclear shells:
              - Tetrahedron (B=3, T_d): 0 dipole, isotropic inertia (8 Id), octupole T_xyz = 4 != 0;
              - Cube (B=4, O_h): 0 dipole, isotropic inertia (16 Id), ALL 27 third moments = 0,
                signed 4th harmonic H_4 = -4/15 < 0;
              - Octahedron (dual O_h): 0 dipole, isotropic inertia (4 Id), ALL 27 third moments = 0,
                signed 4th harmonic H_4 = +2/5 > 0 (formally separating dual O_h geometries!);
              - Four-point D_{4h} quadrature representative of D_{infty h} thin-ring moments (B=2):
                0 dipole, ALL 27 third moments = 0, oblate inertia ratio I_xx : I_yy : I_zz = 1 : 1 : 2,
                nonzero quadrupole Q_zz = -4.
    Part 5: Error-controlled binding-deficit interval propagation, Richardson finite-volume
            extrapolation remainder bound |(E_hat - E_inf)| <= (2^p eps_2L + eps_L)/(2^p - 1),
            and strictly irreducible `LivingMultiNucleonPackage` substrate bridge (4 data /
            4 proof fields) with non-vacuous canonical witness.
-/

import Foundation.Rung2_Matter_3D.LivingHotSoupDerrickVirialAndSolitonEmergence

namespace Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure

open scoped BigOperators
open Real Finset Set
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence

noncomputable section

/-! ##########################################################################################
    PART 1 — MULTI-BARYON DEGREE COMPOSITION & STRICT LIVING BOGOMOL'NYI–FADDEEV MASS FLOOR
    ########################################################################################## -/

section DegreeCompositionAndStrictFloor

/-- Finite-cell signed topological degree functional `B = ∑_{t ∈ S} ω(t)`. -/
def signedDegree {α : Type*} (S : Finset α) (ω : α → ℝ) : ℝ :=
  ∑ t ∈ S, ω t

/-- Exact additivity of signed degree across disjoint cell subsets. -/
theorem signedDegree_disjoint_add {α : Type*} [DecidableEq α]
    {S₁ S₂ : Finset α} (hdisj : Disjoint S₁ S₂) (ω : α → ℝ) :
    signedDegree (S₁ ∪ S₂) ω = signedDegree S₁ ω + signedDegree S₂ ω := by
  unfold signedDegree
  exact Finset.sum_union hdisj

/-- Exact patch composition with vacuum collar: if two local degree densities `ω₁, ω₂`
are supported inside disjoint patches `S₁, S₂ ⊆ U` (vanishing outside their respective patches),
and the composed field has density `ω_tot` matching `ω₁` on `S₁`, `ω₂` on `S₂`, and `0` on
the vacuum collar `U \ (S₁ ∪ S₂)`, then the total degree is the exact sum `B₁ + B₂`. -/
theorem signedDegree_patch_compose {α : Type*} [DecidableEq α]
    (U S₁ S₂ : Finset α) (hdisj : Disjoint S₁ S₂)
    (ω₁ ω₂ ω_tot : α → ℝ)
    (hsupp₁ : ∀ t ∈ U, t ∉ S₁ → ω₁ t = 0)
    (hsupp₂ : ∀ t ∈ U, t ∉ S₂ → ω₂ t = 0)
    (hcomp₁ : ∀ t ∈ S₁, ω_tot t = ω₁ t)
    (hcomp₂ : ∀ t ∈ S₂, ω_tot t = ω₂ t)
    (hcollar : ∀ t ∈ U, t ∉ S₁ → t ∉ S₂ → ω_tot t = 0) :
    signedDegree U ω_tot = signedDegree U ω₁ + signedDegree U ω₂ := by
  unfold signedDegree
  have hpoint : ∀ t ∈ U, ω_tot t = ω₁ t + ω₂ t := by
    intro t ht
    by_cases ht₁ : t ∈ S₁
    · have ht₂ : t ∉ S₂ := Finset.disjoint_left.mp hdisj ht₁
      rw [hcomp₁ t ht₁, hsupp₂ t ht ht₂, add_zero]
    · by_cases ht₂ : t ∈ S₂
      · rw [hcomp₂ t ht₂, hsupp₁ t ht ht₁, zero_add]
      · rw [hcollar t ht ht₁ ht₂, hsupp₁ t ht ht₁, hsupp₂ t ht ht₂, add_zero]
  rw [Finset.sum_congr rfl hpoint, Finset.sum_add_distrib]

/-- Charge-conjugation / orientation-reversal antisymmetry of signed degree. -/
theorem signedDegree_neg {α : Type*} (S : Finset α) (ω : α → ℝ) :
    signedDegree S (fun t => -ω t) = -signedDegree S ω := by
  simp [signedDegree, Finset.sum_neg_distrib]

/-- Coherent same-sign additivity of absolute baryon number `|B₁ + B₂| = |B₁| + |B₂|`. -/
theorem signedDegree_abs_same_sign {B₁ B₂ : ℝ} (hsame : 0 ≤ B₁ * B₂) :
    |B₁ + B₂| = |B₁| + |B₂| := by
  by_cases h1 : 0 ≤ B₁
  · by_cases h2 : 0 ≤ B₂
    · rw [abs_of_nonneg (add_nonneg h1 h2), abs_of_nonneg h1, abs_of_nonneg h2]
    · push Not at h2
      have h10 : B₁ = 0 := by nlinarith
      subst h10; simp
  · push Not at h1
    by_cases h2 : B₂ ≤ 0
    · rw [abs_of_nonpos (by linarith), abs_of_neg h1, abs_of_nonpos h2]; ring
    · push Not at h2
      exfalso; nlinarith

/-- Strict living secant domination: for `r > 4` and any `0 < s < S_max`,
the living envelope `E_clr r s` lies STRICTLY above the secant line connecting `(0, 0)` to
`(S_max, E_clr r S_max)` (direct consequence of Module 93's `E_clr_div_id_strictAntiOn`). -/
theorem E_clr_strict_gt_linear_lower_bound {r S_max s : ℝ}
    (hr : 4 < r) (hs_pos : 0 < s) (hs_lt : s < S_max) :
    (E_clr r S_max / S_max) * s < E_clr r s := by
  have hS_pos : 0 < S_max := lt_trans hs_pos hs_lt
  have hanti : E_clr r S_max / S_max < E_clr r s / s :=
    E_clr_div_id_strictAntiOn hr hs_pos hS_pos hs_lt
  have hmul := mul_lt_mul_of_pos_right hanti hs_pos
  have hcancel : (E_clr r s / s) * s = E_clr r s := div_mul_cancel₀ _ hs_pos.ne'
  linarith

/-- Full living energy on periodic cubic torus `(ZMod L)³` for pure `SU(2)` restriction (`u ≡ 1`,
`s_e = w₂ * (1 - q_x · q_y)`) with arbitrary nonnegative link couplings `K_edge` and `Cl(0,4)`
chordal quartic `torusOctantChordalSkyrmeE`. -/
def torusPureSU2LivingFullE {L : ℕ} [NeZero L] (r w₂ e₄ : ℝ)
    (q : Torus3 L → Fin 4 → ℝ) (K_edge : Torus3 L → Fin 3 → ℝ) : ℝ :=
  (∑ x : Torus3 L, ∑ μ : Fin 3,
      (bondFreeEnergy r (1 - w₂ * (1 - qdot4 (q x) (q (stepAxis x μ true)))) (K_edge x μ) - e_vac r))
    + torusOctantChordalSkyrmeE e₄ q

/-- **STRICT LIVING BOGOMOL'NYI–FADDEEV MULTI-BARYON MASS FLOOR:**
On any periodic cubic torus `(ZMod L)³` under the unified `u ≡ 1` restriction (`w₂ = 1 - w₁`,
`κ_live = E_clr r (2 w₂) / 2`), for any `r > 4`, `w₁ ∈ (0, 1)`, `e₄ > 0`, unit-quaternion field
`q : Torus3 L → S³`, nonnegative couplings `K_edge ≥ 0`, and geometric admissibility
`12 π² δ⁴ |B| ≤ ∑_{x,p} |det M_T|`:
1. Unconditionally: `6 π² δ⁴ √((E_clr r (2 (1 - w₁)) / 2) * e₄) * |B| ≤ torusPureSU2LivingFullE ...`;
2. **STRICT inequality** whenever at least one edge `(x₀, μ₀)` has non-degenerate interior alignment
   `-1 < q x₀ · q (stepAxis x₀ μ₀ true) < 1` (i.e. `0 < s₂ < 2`, equivalently `0 < w₂ s₂ < 2 w₂`)! -/
theorem living_strict_torus_degree_energy_bound {r w₁ e₄ : ℝ}
    (hr : 4 < r) (hw₁_lt : w₁ < 1) (he₄ : 0 < e₄)
    {L : ℕ} [NeZero L]
    (q : Torus3 L → Fin 4 → ℝ) (K_edge : Torus3 L → Fin 3 → ℝ)
    (hq : ∀ x, qdot4 (q x) (q x) = 1) (hK : ∀ x μ, 0 ≤ K_edge x μ)
    (δ B : ℝ)
    (hadm : 12 * Real.pi ^ 2 * δ ^ 4 * |B| ≤
      ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det|) :
    6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((E_clr r (2 * (1 - w₁)) / 2) * e₄) * |B| ≤
      torusPureSU2LivingFullE r (1 - w₁) e₄ q K_edge ∧
    ((∃ x₀ μ₀, -1 < qdot4 (q x₀) (q (stepAxis x₀ μ₀ true)) ∧
        qdot4 (q x₀) (q (stepAxis x₀ μ₀ true)) < 1) →
      6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((E_clr r (2 * (1 - w₁)) / 2) * e₄) * |B| <
        torusPureSU2LivingFullE r (1 - w₁) e₄ q K_edge) := by
  have hr0 : 0 < r := by linarith
  set w₂ : ℝ := 1 - w₁
  have hw₂_pos : 0 < w₂ := by unfold w₂; linarith
  have h2w₂ : 0 < 2 * w₂ := by positivity
  set κ_live : ℝ := E_clr r (2 * w₂) / 2
  have hkap_pos : 0 < κ_live := div_pos (E_clr_pos hr h2w₂) two_pos
  have hbf := (discrete_torus_degree_energy_bound q hq hkap_pos he₄).2 δ B hadm
  have hchord := torusOctantSkyrmeE_le_chordal he₄.le q hq
  -- Helper: pointwise unit-sphere dot bounds -1 ≤ qdot4 ≤ 1
  have hdot_bounds : ∀ x μ, 0 ≤ 1 - qdot4 (q x) (q (stepAxis x μ true)) ∧
      1 - qdot4 (q x) (q (stepAxis x μ true)) ≤ 2 := by
    intro x μ
    have hx := hq x; have hy := hq (stepAxis x μ true)
    have hsub : 0 ≤ qdot4 (q x - q (stepAxis x μ true)) (q x - q (stepAxis x μ true)) := by
      unfold qdot4; simp; nlinarith
    have hadd : 0 ≤ qdot4 (q x + q (stepAxis x μ true)) (q x + q (stepAxis x μ true)) := by
      unfold qdot4; simp; nlinarith
    unfold qdot4 at hx hy hsub hadd ⊢; simp at hsub hadd
    constructor <;> linarith
  -- Pointwise domination: κ_live * s₂ ≤ living bond energy
  have hpt_le : ∀ x μ,
      κ_live * (1 - qdot4 (q x) (q (stepAxis x μ true))) ≤
        bondFreeEnergy r
          (1 - w₂ * (1 - qdot4 (q x) (q (stepAxis x μ true))))
          (K_edge x μ) - e_vac r := by
    intro x μ
    set s₂ := 1 - qdot4 (q x) (q (stepAxis x μ true))
    have hs₂ := hdot_bounds x μ
    have hlin := E_clr_linear_lower_bound hr h2w₂ (mul_nonneg hw₂_pos.le hs₂.1)
      (by nlinarith [hs₂.2])
    have hrew : E_clr r (2 * w₂) / (2 * w₂) * (w₂ * s₂) = κ_live * s₂ := by
      unfold κ_live; field_simp [hw₂_pos.ne']
    have hstep2 := (E_clr_le_bondFreeEnergy hr0 (w₂ * s₂) (hK x μ)).1
    linarith
  have hquad_le : torusQuadraticE κ_live q ≤
      ∑ x : Torus3 L, ∑ μ : Fin 3,
        (bondFreeEnergy r
          (1 - w₂ * (1 - qdot4 (q x) (q (stepAxis x μ true))))
          (K_edge x μ) - e_vac r) := by
    unfold torusQuadraticE
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun x _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun μ _ => hpt_le x μ
  refine ⟨by unfold torusPureSU2LivingFullE; linarith, fun ⟨x₀, μ₀, hgt, hlt⟩ => ?_⟩
  -- Strict inequality at the interior edge (x₀, μ₀)
  have hpt_lt : κ_live * (1 - qdot4 (q x₀) (q (stepAxis x₀ μ₀ true))) <
      bondFreeEnergy r
        (1 - w₂ * (1 - qdot4 (q x₀) (q (stepAxis x₀ μ₀ true))))
        (K_edge x₀ μ₀) - e_vac r := by
    set s₂ := 1 - qdot4 (q x₀) (q (stepAxis x₀ μ₀ true))
    have hs₂_pos : 0 < w₂ * s₂ := mul_pos hw₂_pos (by unfold s₂; linarith)
    have hs₂_lt : w₂ * s₂ < 2 * w₂ := by
      have : s₂ < 2 := by unfold s₂; linarith
      nlinarith
    have hstr := E_clr_strict_gt_linear_lower_bound hr hs₂_pos hs₂_lt
    have hrew : E_clr r (2 * w₂) / (2 * w₂) * (w₂ * s₂) = κ_live * s₂ := by
      unfold κ_live; field_simp [hw₂_pos.ne']
    have hstep2 := (E_clr_le_bondFreeEnergy hr0 (w₂ * s₂) (hK x₀ μ₀)).1
    linarith
  have hinner_lt :
      ∑ μ : Fin 3, κ_live * (1 - qdot4 (q x₀) (q (stepAxis x₀ μ true))) <
      ∑ μ : Fin 3, (bondFreeEnergy r
        (1 - w₂ * (1 - qdot4 (q x₀) (q (stepAxis x₀ μ true))))
        (K_edge x₀ μ) - e_vac r) :=
    Finset.sum_lt_sum (fun μ _ => hpt_le x₀ μ) ⟨μ₀, Finset.mem_univ μ₀, hpt_lt⟩
  have hquad_lt : torusQuadraticE κ_live q <
      ∑ x : Torus3 L, ∑ μ : Fin 3,
        (bondFreeEnergy r
          (1 - w₂ * (1 - qdot4 (q x) (q (stepAxis x μ true))))
          (K_edge x μ) - e_vac r) := by
    unfold torusQuadraticE
    rw [Finset.mul_sum]
    refine Finset.sum_lt_sum (fun x _ => ?_) ⟨x₀, Finset.mem_univ x₀, ?_⟩
    · rw [Finset.mul_sum]; exact Finset.sum_le_sum fun μ _ => hpt_le x μ
    · rw [Finset.mul_sum]; exact hinner_lt
  unfold torusPureSU2LivingFullE
  linarith

/-- **PART 1 HEADLINE THEOREM:** Multi-baryon degree composition & strict living BF mass floor. -/
theorem multi_baryon_degree_composition_and_strict_mass_floor_law :
    (∀ {α : Type*} [DecidableEq α] (U S₁ S₂ : Finset α),
      Disjoint S₁ S₂ →
      ∀ (ω₁ ω₂ ω_tot : α → ℝ),
        (∀ t ∈ U, t ∉ S₁ → ω₁ t = 0) →
        (∀ t ∈ U, t ∉ S₂ → ω₂ t = 0) →
        (∀ t ∈ S₁, ω_tot t = ω₁ t) →
        (∀ t ∈ S₂, ω_tot t = ω₂ t) →
        (∀ t ∈ U, t ∉ S₁ → t ∉ S₂ → ω_tot t = 0) →
        signedDegree U ω_tot = signedDegree U ω₁ + signedDegree U ω₂) ∧
    (∀ (B₁ B₂ : ℝ), 0 ≤ B₁ * B₂ → |B₁ + B₂| = |B₁| + |B₂|) ∧
    (∀ {r w₁ e₄ : ℝ}, 4 < r → w₁ < 1 → 0 < e₄ →
      ∀ (L : ℕ) [NeZero L] (q : Torus3 L → Fin 4 → ℝ) (K_edge : Torus3 L → Fin 3 → ℝ),
        (∀ x, qdot4 (q x) (q x) = 1) → (∀ x μ, 0 ≤ K_edge x μ) →
        ∀ (δ B : ℝ),
          12 * Real.pi ^ 2 * δ ^ 4 * |B| ≤
            ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| →
          6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((E_clr r (2 * (1 - w₁)) / 2) * e₄) * |B| ≤
            torusPureSU2LivingFullE r (1 - w₁) e₄ q K_edge ∧
          ((∃ x₀ μ₀, -1 < qdot4 (q x₀) (q (stepAxis x₀ μ₀ true)) ∧
              qdot4 (q x₀) (q (stepAxis x₀ μ₀ true)) < 1) →
            6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt ((E_clr r (2 * (1 - w₁)) / 2) * e₄) * |B| <
              torusPureSU2LivingFullE r (1 - w₁) e₄ q K_edge)) := by
  refine ⟨fun U S₁ S₂ hd ω₁ ω₂ ωt hs₁ hs₂ hc₁ hc₂ hcol =>
    signedDegree_patch_compose U S₁ S₂ hd ω₁ ω₂ ωt hs₁ hs₂ hc₁ hc₂ hcol,
    fun B₁ B₂ h => signedDegree_abs_same_sign h,
    fun {_ _ _} hr hw₁ he₄ L _ q K hq hK δ B hadm =>
      living_strict_torus_degree_energy_bound hr hw₁ he₄ q K hq hK δ B hadm⟩

end DegreeCompositionAndStrictFloor

/-! ##########################################################################################
    PART 2 — CONVEX SOFTENING EXCESS (`softeningExcess`) & STRAIN CONCENTRATION THEOREM
    ########################################################################################## -/

section ConvexSofteningExcess

/-- Pointwise living softening excess `D(s) := K_vac(r) * s - E_clr(r, s)` measuring how much
energy living `CliffordCLR` saves relative to the frozen vacuum tangent `K_vac(r) * s` at link
defect `s` (distinct from Module 93's virial `D_clr`). -/
def softeningExcess (r s : ℝ) : ℝ :=
  K_vac r * s - E_clr r s

@[simp] theorem softeningExcess_zero (r : ℝ) : softeningExcess r 0 = 0 := by
  unfold softeningExcess
  rw [mul_zero, E_clr_zero, sub_self]

theorem softeningExcess_nonneg {r s : ℝ} (hr : 4 < r) (hs : 0 ≤ s) :
    0 ≤ softeningExcess r s := by
  rcases eq_or_lt_of_le hs with rfl | hpos
  · simp
  · unfold softeningExcess; linarith [E_clr_lt_frozen_tangent hr hpos]

theorem softeningExcess_pos {r s : ℝ} (hr : 4 < r) (hs : 0 < s) :
    0 < softeningExcess r s := by
  unfold softeningExcess
  linarith [E_clr_lt_frozen_tangent hr hs]

/-- Exact affine form of `softeningExcess` in the melted bag plateau `s ≥ s_melt r`. -/
theorem softeningExcess_affine_above_melt {r s : ℝ} (hs : s_melt r ≤ s) :
    softeningExcess r s = K_vac r * s - B_bag r := by
  unfold softeningExcess
  rw [E_clr_plateau hs]

/-- Exact global `C¹` derivative `d/ds softeningExcess(r, s) = K_vac(r) - K_eq(r, 1 - s)`. -/
theorem softeningExcess_hasDerivAt {r : ℝ} (hr : 0 < r) (s : ℝ) :
    HasDerivAt (softeningExcess r) (K_vac r - K_eq r (1 - s)) s := by
  unfold softeningExcess
  have h1 : HasDerivAt (fun t => K_vac r * t) (K_vac r) s := by
    simpa using (hasDerivAt_id s).const_mul (K_vac r)
  exact h1.sub (E_clr_hasDerivAt hr s)

/-- The derivative `K_vac(r) - K_eq(r, 1 - s)` is globally monotone nondecreasing in `s`,
and strictly increasing on the sub-melting interval `Icc 0 (s_melt r)`. -/
theorem softeningExcess_deriv_monotone {r : ℝ} (hr : 0 < r) :
    Monotone (fun s => K_vac r - K_eq r (1 - s)) := by
  intro a b hab
  have hle : K_eq r (1 - b) ≤ K_eq r (1 - a) := K_eq_monotone hr (by linarith)
  linarith

theorem softeningExcess_deriv_strictMonoOn_submelt {r : ℝ} (hr : 4 < r) :
    StrictMonoOn (fun s => K_vac r - K_eq r (1 - s)) (Icc 0 (s_melt r)) := by
  have hr0 : 0 < r := by linarith
  intro a ha b hb hab
  have h1b : 4 / r ≤ 1 - b := by unfold s_melt at hb; linarith [hb.2]
  have h1a : 4 / r ≤ 1 - a := by unfold s_melt at ha; linarith [ha.2]
  have hlt : 1 - b < 1 - a := by linarith
  have hk : K_eq r (1 - b) < K_eq r (1 - a) := K_eq_strictMonoOn hr0 h1b h1a hlt
  linarith

theorem softeningExcess_deriv_nonneg {r s : ℝ} (hr : 0 < r) (hs : 0 ≤ s) :
    0 ≤ K_vac r - K_eq r (1 - s) := by
  have h1 := softeningExcess_deriv_monotone hr hs
  dsimp only at h1
  rw [sub_zero] at h1
  unfold K_vac at h1 ⊢
  linarith

theorem softeningExcess_deriv_pos {r s : ℝ} (hr : 4 < r) (hs : 0 < s) :
    0 < K_vac r - K_eq r (1 - s) := by
  by_cases hsm : s ≤ s_melt r
  · have hlt := softeningExcess_deriv_strictMonoOn_submelt hr
      ⟨le_rfl, (s_melt_pos hr).le⟩ ⟨hs.le, hsm⟩ hs
    dsimp only at hlt
    rw [sub_zero] at hlt
    unfold K_vac at hlt ⊢
    linarith
  · push Not at hsm
    have hz : K_eq r (1 - s) = 0 := K_eq_of_le (by unfold s_melt at hsm; linarith)
    rw [hz, sub_zero]
    exact K_vac_pos hr

/-- Global convexity of `softeningExcess r` on `[0, ∞)` (direct negation of `E_clr_concaveOn`). -/
theorem softeningExcess_convexOn {r : ℝ} (hr : 0 < r) :
    ConvexOn ℝ (Ici 0) (softeningExcess r) := by
  refine ⟨convex_Ici 0, fun x hx y hy a b ha hb hab => ?_⟩
  have hconc := (E_clr_concaveOn hr).2 hx hy ha hb hab
  simp only [smul_eq_mul] at hconc ⊢
  unfold softeningExcess
  nlinarith

/-- Fundamental-theorem-of-calculus increment identity for `softeningExcess`. -/
lemma softeningExcess_sub_eq_integral {r : ℝ} (hr : 0 < r) (a b : ℝ) :
    softeningExcess r b - softeningExcess r a =
      ∫ t in a..b, (K_vac r - K_eq r (1 - t)) := by
  have hcont : Continuous (fun t => K_vac r - K_eq r (1 - t)) :=
    continuous_const.sub ((K_eq_continuous hr).comp (continuous_const.sub continuous_id))
  exact (intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => softeningExcess_hasDerivAt hr t)
    (hcont.intervalIntegrable a b)).symm

/-- **STRICT CONVEXITY BELOW MELTING:** `softeningExcess r` is strictly convex on `[0, s_melt r]`. -/
theorem softeningExcess_strictConvexOn_submelt {r : ℝ} (hr : 4 < r) :
    StrictConvexOn ℝ (Icc 0 (s_melt r)) (softeningExcess r) := by
  have hr0 : 0 < r := by linarith
  have hcont_d : Continuous (fun t => K_vac r - K_eq r (1 - t)) :=
    continuous_const.sub ((K_eq_continuous hr0).comp (continuous_const.sub continuous_id))
  refine ⟨convex_Icc 0 (s_melt r), fun x hx y hy hxy a b ha hb hab => ?_⟩
  simp only [smul_eq_mul]
  -- WLOG assume x < y via symmetry if y < x
  suffices hord : ∀ u v a' b' : ℝ,
      u ∈ Icc 0 (s_melt r) → v ∈ Icc 0 (s_melt r) → u < v →
      0 < a' → 0 < b' → a' + b' = 1 →
      softeningExcess r (a' * u + b' * v) <
        a' * softeningExcess r u + b' * softeningExcess r v by
    rcases lt_or_gt_of_ne hxy with hlt | hgt
    · exact hord x y a b hx hy hlt ha hb hab
    · have h := hord y x b a hy hx hgt hb ha (by linarith)
      rw [add_comm (b * y) (a * x)] at h
      linarith
  intro u v a' b' hu hv huv ha' hb' hab'
  set z := a' * u + b' * v
  have hz_sub_u : z - u = b' * (v - u) := by unfold z; linear_combination u * hab'
  have hv_sub_z : v - z = a' * (v - u) := by unfold z; linear_combination -v * hab'
  have huz : u < z := by linarith [mul_pos hb' (sub_pos.mpr huv)]
  have hzv : z < v := by linarith [mul_pos ha' (sub_pos.mpr huv)]
  have hz_mem : z ∈ Icc 0 (s_melt r) := ⟨by linarith [hu.1], by linarith [hv.2]⟩
  have h_uz := softeningExcess_sub_eq_integral hr0 u z
  have h_zv := softeningExcess_sub_eq_integral hr0 z v
  -- On [u, z], derivative < deriv(z) everywhere except z -> ∫_u^z (f'(z) - f'(t)) > 0
  have hint_l : 0 < ∫ t in u..z, ((K_vac r - K_eq r (1 - z)) - (K_vac r - K_eq r (1 - t))) := by
    refine intervalIntegral.integral_pos huz
      (continuous_const.sub hcont_d).continuousOn
      (fun t ht => sub_nonneg.mpr (softeningExcess_deriv_monotone hr0 ht.2))
      ⟨(u + z) / 2, ⟨by linarith, by linarith⟩, sub_pos.mpr ?_⟩
    exact softeningExcess_deriv_strictMonoOn_submelt hr
      ⟨by linarith [hu.1], by linarith [hz_mem.2]⟩ hz_mem (by linarith)
  have hint_r : 0 < ∫ t in z..v, ((K_vac r - K_eq r (1 - t)) - (K_vac r - K_eq r (1 - z))) := by
    refine intervalIntegral.integral_pos hzv
      (hcont_d.sub continuous_const).continuousOn
      (fun t ht => sub_nonneg.mpr (softeningExcess_deriv_monotone hr0 ht.1.le))
      ⟨(z + v) / 2, ⟨by linarith, by linarith⟩, sub_pos.mpr ?_⟩
    exact softeningExcess_deriv_strictMonoOn_submelt hr
      hz_mem ⟨by linarith [hz_mem.1], by linarith [hv.2]⟩ (by linarith)
  have hsub_l := intervalIntegral.integral_sub
    ((continuous_const (y := K_vac r - K_eq r (1 - z))).intervalIntegrable (μ := MeasureTheory.volume) u z)
    (hcont_d.intervalIntegrable (μ := MeasureTheory.volume) u z)
  have hsub_r := intervalIntegral.integral_sub
    (hcont_d.intervalIntegrable (μ := MeasureTheory.volume) z v)
    ((continuous_const (y := K_vac r - K_eq r (1 - z))).intervalIntegrable (μ := MeasureTheory.volume) z v)
  rw [intervalIntegral.integral_const, smul_eq_mul] at hsub_l hsub_r
  have hbound_l : softeningExcess r z - softeningExcess r u <
      (z - u) * (K_vac r - K_eq r (1 - z)) := by linarith
  have hbound_r : (v - z) * (K_vac r - K_eq r (1 - z)) <
      softeningExcess r v - softeningExcess r z := by linarith
  have hmul_l : a' * (softeningExcess r z - softeningExcess r u) <
      a' * ((z - u) * (K_vac r - K_eq r (1 - z))) := mul_lt_mul_of_pos_left hbound_l ha'
  have hmul_r : b' * ((v - z) * (K_vac r - K_eq r (1 - z))) <
      b' * (softeningExcess r v - softeningExcess r z) := mul_lt_mul_of_pos_left hbound_r hb'
  have hbal : a' * (z - u) = b' * (v - z) := by rw [hz_sub_u, hv_sub_z]; ring
  have hbal_eq : a' * ((z - u) * (K_vac r - K_eq r (1 - z))) =
      b' * ((v - z) * (K_vac r - K_eq r (1 - z))) := by
    calc a' * ((z - u) * (K_vac r - K_eq r (1 - z)))
        = (a' * (z - u)) * (K_vac r - K_eq r (1 - z)) := by ring
      _ = (b' * (v - z)) * (K_vac r - K_eq r (1 - z)) := by rw [hbal]
      _ = b' * ((v - z) * (K_vac r - K_eq r (1 - z))) := by ring
  have hcomb : a' * (softeningExcess r z - softeningExcess r u) <
      b' * (softeningExcess r v - softeningExcess r z) := by linarith
  have hfinal : (a' + b') * softeningExcess r z <
      a' * softeningExcess r u + b' * softeningExcess r v := by linarith
  rw [hab', one_mul] at hfinal
  exact hfinal

/-- **PAIRWISE STRAIN-CONCENTRATION THEOREM (2-POINT MAJORIZATION / KARAMATA):**
At fixed total link strain `(x + h) + (y - h) = x + y`, concentrating strain (`x ≥ y`, `h ≥ 0`)
NEVER decreases total living softening excess:
  `softeningExcess r (x + h) + softeningExcess r (y - h) ≥ softeningExcess r x + softeningExcess r y`.
Moreover, whenever `h > 0` and the lower point `y` lies strictly below melting (`y < s_melt r`),
the inequality is **STRICT**! -/
theorem softeningExcess_pairwise_concentration {r x y h : ℝ}
    (hr : 4 < r) (hyx : y ≤ x) (hh : 0 ≤ h) :
    softeningExcess r x + softeningExcess r y ≤
      softeningExcess r (x + h) + softeningExcess r (y - h) := by
  have hr0 : 0 < r := by linarith
  have h1 := softeningExcess_sub_eq_integral hr0 x (x + h)
  have h2 := softeningExcess_sub_eq_integral hr0 (y - h) y
  have hshift : ∫ t in (y - h)..y, (K_vac r - K_eq r (1 - t)) =
      ∫ u in (0 : ℝ)..h, (K_vac r - K_eq r (1 - (y - h + u))) := by
    have hcomp := intervalIntegral.integral_comp_add_left
      (fun t => K_vac r - K_eq r (1 - t)) (y - h) (a := 0) (b := h)
    simpa [add_zero, sub_add_cancel] using hcomp.symm
  have hshift2 : ∫ t in x..(x + h), (K_vac r - K_eq r (1 - t)) =
      ∫ u in (0 : ℝ)..h, (K_vac r - K_eq r (1 - (x + u))) := by
    have hcomp := intervalIntegral.integral_comp_add_left
      (fun t => K_vac r - K_eq r (1 - t)) x (a := 0) (b := h)
    simpa [add_zero] using hcomp.symm
  have hcont_l : Continuous (fun u => K_vac r - K_eq r (1 - (y - h + u))) :=
    continuous_const.sub ((K_eq_continuous hr0).comp
      (continuous_const.sub (continuous_const.add continuous_id)))
  have hcont_r : Continuous (fun u => K_vac r - K_eq r (1 - (x + u))) :=
    continuous_const.sub ((K_eq_continuous hr0).comp
      (continuous_const.sub (continuous_const.add continuous_id)))
  have hineq : ∫ u in (0 : ℝ)..h, (K_vac r - K_eq r (1 - (y - h + u))) ≤
      ∫ u in (0 : ℝ)..h, (K_vac r - K_eq r (1 - (x + u))) := by
    refine intervalIntegral.integral_mono_on hh (hcont_l.intervalIntegrable 0 h)
      (hcont_r.intervalIntegrable 0 h) fun u _ => ?_
    exact softeningExcess_deriv_monotone hr0 (by linarith)
  linarith

theorem softeningExcess_pairwise_concentration_strict {r x y h : ℝ}
    (hr : 4 < r) (hy_low : 0 ≤ y - h) (hyx : y ≤ x) (hh : 0 < h) (hym : y < s_melt r) :
    softeningExcess r x + softeningExcess r y <
      softeningExcess r (x + h) + softeningExcess r (y - h) := by
  have hr0 : 0 < r := by linarith
  have h1 := softeningExcess_sub_eq_integral hr0 x (x + h)
  have h2 := softeningExcess_sub_eq_integral hr0 (y - h) y
  have hshift1 : ∫ t in (y - h)..y, (K_vac r - K_eq r (1 - t)) =
      ∫ u in (0 : ℝ)..h, (K_vac r - K_eq r (1 - (y - h + u))) := by
    have hcomp := intervalIntegral.integral_comp_add_left
      (fun t => K_vac r - K_eq r (1 - t)) (y - h) (a := 0) (b := h)
    simpa [add_zero, sub_add_cancel] using hcomp.symm
  have hshift2 : ∫ t in x..(x + h), (K_vac r - K_eq r (1 - t)) =
      ∫ u in (0 : ℝ)..h, (K_vac r - K_eq r (1 - (x + u))) := by
    have hcomp := intervalIntegral.integral_comp_add_left
      (fun t => K_vac r - K_eq r (1 - t)) x (a := 0) (b := h)
    simpa [add_zero] using hcomp.symm
  have hcont_l : Continuous (fun u => K_vac r - K_eq r (1 - (y - h + u))) :=
    continuous_const.sub ((K_eq_continuous hr0).comp
      (continuous_const.sub (continuous_const.add continuous_id)))
  have hcont_r : Continuous (fun u => K_vac r - K_eq r (1 - (x + u))) :=
    continuous_const.sub ((K_eq_continuous hr0).comp
      (continuous_const.sub (continuous_const.add continuous_id)))
  -- Strict inequality at midpoint u = h / 2 since y - h/2 < y < s_melt and y - h/2 < x + h/2!
  have hpt_le : ∀ u ∈ Icc (0 : ℝ) h,
      K_vac r - K_eq r (1 - (y - h + u)) ≤ K_vac r - K_eq r (1 - (x + u)) :=
    fun u _ => softeningExcess_deriv_monotone hr0 (by linarith)
  have hmid_lt : K_vac r - K_eq r (1 - (y - h + h / 2)) < K_vac r - K_eq r (1 - (x + h / 2)) := by
    set p := y - h + h / 2
    set q_pt := min (x + h / 2) (s_melt r)
    have hp_ge : 0 ≤ p := by unfold p; linarith
    have hp_lt_q : p < q_pt := lt_min (by unfold p; linarith) (by unfold p; linarith)
    have hq_le_m : q_pt ≤ s_melt r := min_le_right _ _
    have hq_ge : 0 ≤ q_pt := le_trans hp_ge hp_lt_q.le
    have hstr := softeningExcess_deriv_strictMonoOn_submelt hr
      ⟨hp_ge, le_trans hp_lt_q.le hq_le_m⟩ ⟨hq_ge, hq_le_m⟩ hp_lt_q
    have hmon := softeningExcess_deriv_monotone hr0 (min_le_left (x + h / 2) (s_melt r))
    linarith
  -- Continuous strictly-positive difference on [0, h] has strictly positive integral
  have hdiff_int : 0 < ∫ u in (0 : ℝ)..h,
      ((K_vac r - K_eq r (1 - (x + u))) - (K_vac r - K_eq r (1 - (y - h + u)))) := by
    have hcont_d : ContinuousOn
        (fun u => (K_vac r - K_eq r (1 - (x + u))) - (K_vac r - K_eq r (1 - (y - h + u))))
        (Icc 0 h) := (hcont_r.sub hcont_l).continuousOn
    exact intervalIntegral.integral_pos hh hcont_d
      (fun u hu => sub_nonneg.mpr (hpt_le u ⟨hu.1.le, hu.2⟩))
      ⟨h / 2, ⟨by linarith, by linarith⟩, sub_pos.mpr hmid_lt⟩
  have hsub_eq := intervalIntegral.integral_sub
    (hcont_r.intervalIntegrable (μ := MeasureTheory.volume) 0 h)
    (hcont_l.intervalIntegrable (μ := MeasureTheory.volume) 0 h)
  linarith

/-- Normalized quadratic-sector softening ratio identity on any finite edge set `E` with
positive total strain `∑ s_e > 0` and lattice spacing `a > 0`. -/
theorem weighted_normalized_strain_excess_identity {ι : Type*} (E : Finset ι)
    {r a : ℝ} (hr : 4 < r) (ha : 0 < a) (s : ι → ℝ) (hsum : 0 < ∑ e ∈ E, s e) :
    (a * ∑ e ∈ E, softeningExcess r (s e)) / (a * K_vac r * ∑ e ∈ E, s e) =
      1 - (a * ∑ e ∈ E, E_clr r (s e)) / (a * K_vac r * ∑ e ∈ E, s e) := by
  have hKv : 0 < K_vac r := K_vac_pos hr
  have hden : a * K_vac r * ∑ e ∈ E, s e ≠ 0 := by positivity
  have hnum : a * ∑ e ∈ E, softeningExcess r (s e) =
      a * K_vac r * ∑ e ∈ E, s e - a * ∑ e ∈ E, E_clr r (s e) := by
    unfold softeningExcess
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
    ring
  rw [hnum, sub_div, div_self hden]

/-- **PART 2 HEADLINE THEOREM:** Convexity, strict sub-melting convexity, pairwise strain
concentration, and normalized excess identity for `softeningExcess`. -/
theorem convex_softening_excess_and_concentration_law :
    (∀ {r : ℝ}, 4 < r →
      softeningExcess r 0 = 0 ∧
      (∀ s, 0 < s → 0 < softeningExcess r s) ∧
      (∀ s, HasDerivAt (softeningExcess r) (K_vac r - K_eq r (1 - s)) s) ∧
      (∀ s, s_melt r ≤ s → softeningExcess r s = K_vac r * s - B_bag r) ∧
      ConvexOn ℝ (Ici 0) (softeningExcess r) ∧
      StrictConvexOn ℝ (Icc 0 (s_melt r)) (softeningExcess r) ∧
      (∀ x y h, y ≤ x → 0 ≤ h →
        softeningExcess r x + softeningExcess r y ≤
          softeningExcess r (x + h) + softeningExcess r (y - h)) ∧
      (∀ x y h, 0 ≤ y - h → y ≤ x → 0 < h → y < s_melt r →
        softeningExcess r x + softeningExcess r y <
          softeningExcess r (x + h) + softeningExcess r (y - h))) := by
  intro r hr
  have hr0 : 0 < r := by linarith
  exact ⟨softeningExcess_zero r,
    fun s hs => softeningExcess_pos hr hs,
    fun s => softeningExcess_hasDerivAt hr0 s,
    fun s hs => softeningExcess_affine_above_melt hs,
    softeningExcess_convexOn hr0,
    softeningExcess_strictConvexOn_submelt hr,
    fun x y h hyx hh => softeningExcess_pairwise_concentration hr hyx hh,
    fun x y h hyl hyx hh hym => softeningExcess_pairwise_concentration_strict hr hyl hyx hh hym⟩

end ConvexSofteningExcess

/-! ##########################################################################################
    PART 3 — EXACT FRACTIONAL BINDING-SHIFT THEOREM, 3-TERM DECOMPOSITION & FISSION CRITERION
    ########################################################################################## -/

section ExactBindingShiftAndFission

/-- Nuclear binding-energy deficit `Δ_B := 1 - E_B / (B · E_1)` (positive when `E_B < B · E_1`). -/
def bindingDeficit (B : ℕ) (E_B E_1 : ℝ) : ℝ :=
  1 - E_B / ((B : ℝ) * E_1)

/-- Absolute living softening gain `S_B := F_B - L_B`. -/
def softeningGain (F L : ℝ) : ℝ :=
  F - L

/-- Fractional total mass reduction `f_B := (F_B - L_B) / F_B`. -/
def fracSoftening (F L : ℝ) : ℝ :=
  (F - L) / F

/-- **EXACT BINDING-SHIFT RATIO IDENTITY:**
For any `B ≥ 1` and positive energies `F_1, L_1, F_B > 0`:
  `Δ_B^L - Δ_B^F = (F_1 S_B - F_B S_1) / (B F_1 L_1)`. -/
theorem bindingDeficit_shift_eq_ratio {B : ℕ} (hB : 1 ≤ B)
    {F_1 L_1 F_B L_B : ℝ} (hF1 : 0 < F_1) (hL1 : 0 < L_1) :
    bindingDeficit B L_B L_1 - bindingDeficit B F_B F_1 =
      (F_1 * softeningGain F_B L_B - F_B * softeningGain F_1 L_1) /
        ((B : ℝ) * F_1 * L_1) := by
  have hB_pos : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hB)
  unfold bindingDeficit softeningGain
  field_simp [hB_pos.ne', hF1.ne', hL1.ne']
  ring

/-- **EXACT FRACTIONAL BINDING-SHIFT IDENTITY (CENTERPIECE):**
For any `B ≥ 1` and positive energies `F_1, L_1, F_B > 0`:
  `Δ_B^L - Δ_B^F = (1 - Δ_B^F) · (f_B - f_1) / (1 - f_1)`. -/
theorem bindingDeficit_shift_eq_frac {B : ℕ} (hB : 1 ≤ B)
    {F_1 L_1 F_B L_B : ℝ} (hF1 : 0 < F_1) (hL1 : 0 < L_1) (hFB : 0 < F_B) :
    bindingDeficit B L_B L_1 - bindingDeficit B F_B F_1 =
      (1 - bindingDeficit B F_B F_1) *
        ((fracSoftening F_B L_B - fracSoftening F_1 L_1) / (1 - fracSoftening F_1 L_1)) := by
  have hB_pos : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hB)
  have h1mf1 : 1 - fracSoftening F_1 L_1 = L_1 / F_1 := by
    unfold fracSoftening; field_simp [hF1.ne']; ring
  have h1mf1_ne : 1 - fracSoftening F_1 L_1 ≠ 0 := by rw [h1mf1]; positivity
  rw [h1mf1]
  unfold bindingDeficit fracSoftening
  field_simp [hB_pos.ne', hF1.ne', hL1.ne', hFB.ne']
  ring

/-- **EXACT NECESSARY AND SUFFICIENT OVER-BINDING REDUCTION CRITERION:**
Living `CliffordCLR` strictly reduces the nuclear binding deficit (`Δ_B^L < Δ_B^F`) if and only
if the fractional total mass reduction is strictly smaller in the multi-baryon nucleus than in
the single baryon (`f_B < f_1`)! -/
theorem bindingDeficit_reduced_iff {B : ℕ} (hB : 1 ≤ B)
    {F_1 L_1 F_B L_B : ℝ} (hF1 : 0 < F_1) (hL1 : 0 < L_1) (hFB : 0 < F_B) :
    bindingDeficit B L_B L_1 < bindingDeficit B F_B F_1 ↔
      fracSoftening F_B L_B < fracSoftening F_1 L_1 := by
  have hB_pos : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hB)
  have h1mD : 0 < 1 - bindingDeficit B F_B F_1 := by
    unfold bindingDeficit; rw [sub_sub_cancel]; positivity
  have h1mf : 0 < 1 - fracSoftening F_1 L_1 := by
    have : 1 - fracSoftening F_1 L_1 = L_1 / F_1 := by
      unfold fracSoftening; field_simp [hF1.ne']; ring
    rw [this]; positivity
  have heq := bindingDeficit_shift_eq_frac hB hF1 hL1 hFB (L_B := L_B)
  constructor
  · intro hlt
    have hneg : bindingDeficit B L_B L_1 - bindingDeficit B F_B F_1 < 0 := sub_lt_zero.mpr hlt
    rw [heq] at hneg
    have hfrac_neg : (fracSoftening F_B L_B - fracSoftening F_1 L_1) /
        (1 - fracSoftening F_1 L_1) < 0 := by nlinarith
    have hnum_neg : fracSoftening F_B L_B - fracSoftening F_1 L_1 < 0 :=
      (div_neg_iff.mp hfrac_neg).resolve_left (fun h => not_lt.mpr h1mf.le h.2) |>.1
    linarith
  · intro hlt
    have hnum_neg : fracSoftening F_B L_B - fracSoftening F_1 L_1 < 0 := sub_lt_zero.mpr hlt
    have hfrac_neg : (fracSoftening F_B L_B - fracSoftening F_1 L_1) /
        (1 - fracSoftening F_1 L_1) < 0 := div_neg_of_neg_of_pos hnum_neg h1mf
    have hprod_neg : (1 - bindingDeficit B F_B F_1) *
        ((fracSoftening F_B L_B - fracSoftening F_1 L_1) / (1 - fracSoftening F_1 L_1)) < 0 :=
      mul_neg_of_pos_of_neg h1mD hfrac_neg
    linarith

theorem bindingDeficit_increased_iff {B : ℕ} (hB : 1 ≤ B)
    {F_1 L_1 F_B L_B : ℝ} (hF1 : 0 < F_1) (hL1 : 0 < L_1) (hFB : 0 < F_B) :
    bindingDeficit B F_B F_1 < bindingDeficit B L_B L_1 ↔
      fracSoftening F_1 L_1 < fracSoftening F_B L_B := by
  have hB_pos : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hB)
  have h1mD : 0 < 1 - bindingDeficit B F_B F_1 := by
    unfold bindingDeficit; rw [sub_sub_cancel]; positivity
  have h1mf : 0 < 1 - fracSoftening F_1 L_1 := by
    have : 1 - fracSoftening F_1 L_1 = L_1 / F_1 := by
      unfold fracSoftening; field_simp [hF1.ne']; ring
    rw [this]; positivity
  have heq := bindingDeficit_shift_eq_frac hB hF1 hL1 hFB (L_B := L_B)
  constructor
  · intro hlt
    have hpos : 0 < bindingDeficit B L_B L_1 - bindingDeficit B F_B F_1 := sub_pos.mpr hlt
    rw [heq] at hpos
    have hfrac_pos : 0 < (fracSoftening F_B L_B - fracSoftening F_1 L_1) /
        (1 - fracSoftening F_1 L_1) := by nlinarith
    have hnum_pos : 0 < fracSoftening F_B L_B - fracSoftening F_1 L_1 :=
      (div_pos_iff.mp hfrac_pos).resolve_right (fun h => not_lt.mpr h1mf.le h.2) |>.1
    linarith
  · intro hlt
    have hnum_pos : 0 < fracSoftening F_B L_B - fracSoftening F_1 L_1 := sub_pos.mpr hlt
    have hfrac_pos : 0 < (fracSoftening F_B L_B - fracSoftening F_1 L_1) /
        (1 - fracSoftening F_1 L_1) := div_pos hnum_pos h1mf
    have hprod_pos : 0 < (1 - bindingDeficit B F_B F_1) *
        ((fracSoftening F_B L_B - fracSoftening F_1 L_1) / (1 - fracSoftening F_1 L_1)) :=
      mul_pos h1mD hfrac_pos
    linarith

/-! ### Exact 3-Term Endpoint Decomposition & Conditional Variational Sandwich -/

/-- Frozen total energy on finite edge set `E` with spacing `a`, edge strains `s`, quartic `E4`. -/
def frozenGridE {ι : Type*} (E : Finset ι) (r a : ℝ) (s : ι → ℝ) (E4 : ℝ) : ℝ :=
  a * (∑ e ∈ E, K_vac r * s e) + E4

/-- Living equilibrated envelope total energy on `E`. -/
def livingEnvGridE {ι : Type*} (E : Finset ι) (r a : ℝ) (s : ι → ℝ) (E4 : ℝ) : ℝ :=
  a * (∑ e ∈ E, E_clr r (s e)) + E4

/-- Full living (possibly unequilibrated) total energy on `E`. -/
def livingFullGridE {ι : Type*} (E : Finset ι) (r a : ℝ) (s K : ι → ℝ) (E4 : ℝ) : ℝ :=
  a * (∑ e ∈ E, (bondFreeEnergy r (1 - s e) (K e) - e_vac r)) + E4

/-- Total concavity softening excess `D[q] := a ∑ softeningExcess(r, s_e)`. -/
def totalSofteningExcess {ι : Type*} (E : Finset ι) (r a : ℝ) (s : ι → ℝ) : ℝ :=
  a * ∑ e ∈ E, softeningExcess r (s e)

/-- Total nonequilibrium coupling relaxation gap `G[q, K] := a ∑ relaxationGap(r, s_e, K_e)`. -/
def totalRelaxationGap {ι : Type*} (E : Finset ι) (r a : ℝ) (s K : ι → ℝ) : ℝ :=
  a * ∑ e ∈ E, relaxationGap r (s e) (K e)

theorem totalRelaxationGap_nonneg {ι : Type*} (E : Finset ι)
    {r a : ℝ} (hr : 0 < r) (ha : 0 ≤ a) (s K : ι → ℝ) (hK : ∀ e ∈ E, 0 ≤ K e) :
    0 ≤ totalRelaxationGap E r a s K := by
  unfold totalRelaxationGap
  refine mul_nonneg ha (Finset.sum_nonneg fun e he => ?_)
  exact (E_clr_le_bondFreeEnergy hr (s e) (hK e he)).2

/-- **EXACT 3-TERM ENDPOINT DECOMPOSITION:**
Separates living mass reduction `S_B = F[q_F] - L_full[q_L, K_L]` into concavity excess `D[q_L]`,
nonequilibrium relaxation gap `G[q_L, K_L]`, and field-rearrangement cost `A_B = F[q_L] - F[q_F]`:
  `S_B = D[q_L] - G[q_L, K_L] - A_B`. -/
theorem softeningGain_three_term_decomp {ι : Type*} (E : Finset ι) (r a : ℝ)
    (s_F s_L K_L : ι → ℝ) (E4_F E4_L : ℝ) :
    softeningGain (frozenGridE E r a s_F E4_F) (livingFullGridE E r a s_L K_L E4_L) =
      totalSofteningExcess E r a s_L
        - totalRelaxationGap E r a s_L K_L
        - (frozenGridE E r a s_L E4_L - frozenGridE E r a s_F E4_F) := by
  unfold softeningGain frozenGridE livingFullGridE totalSofteningExcess totalRelaxationGap
    softeningExcess relaxationGap
  simp only [Finset.sum_sub_distrib]
  ring

/-- **CONDITIONAL VARIATIONAL SANDWICH:**
At equilibrated constrained global minima (`G[q_L, K_L] = 0`, `F[q_F] ≤ F[q_L]`, and
`L_env[q_L] ≤ L_env[q_F]`), the living mass reduction `S_B` is bracketed between the concavity
excesses evaluated at the frozen and living endpoints:
  `D[q_F] ≤ S_B ≤ D[q_L]`. -/
theorem softeningGain_variational_sandwich {ι : Type*} (E : Finset ι) (r a : ℝ)
    (s_F s_L K_L : ι → ℝ) (E4_F E4_L : ℝ)
    (heq_G : totalRelaxationGap E r a s_L K_L = 0)
    (hmin_F : frozenGridE E r a s_F E4_F ≤ frozenGridE E r a s_L E4_L)
    (hmin_L : livingEnvGridE E r a s_L E4_L ≤ livingEnvGridE E r a s_F E4_F) :
    totalSofteningExcess E r a s_F ≤
      softeningGain (frozenGridE E r a s_F E4_F) (livingFullGridE E r a s_L K_L E4_L) ∧
    softeningGain (frozenGridE E r a s_F E4_F) (livingFullGridE E r a s_L K_L E4_L) ≤
      totalSofteningExcess E r a s_L := by
  have hdec := softeningGain_three_term_decomp E r a s_F s_L K_L E4_F E4_L
  have hupper : softeningGain (frozenGridE E r a s_F E4_F) (livingFullGridE E r a s_L K_L E4_L) ≤
      totalSofteningExcess E r a s_L := by
    linarith
  have hFL_eq : livingFullGridE E r a s_L K_L E4_L = livingEnvGridE E r a s_L E4_L := by
    have hdiff : livingFullGridE E r a s_L K_L E4_L - livingEnvGridE E r a s_L E4_L =
        totalRelaxationGap E r a s_L K_L := by
      unfold livingFullGridE livingEnvGridE totalRelaxationGap relaxationGap
      simp only [Finset.sum_sub_distrib]; ring
    linarith
  have hDF : frozenGridE E r a s_F E4_F - livingEnvGridE E r a s_F E4_F =
      totalSofteningExcess E r a s_F := by
    unfold frozenGridE livingEnvGridE totalSofteningExcess softeningExcess
    rw [Finset.sum_sub_distrib]; ring
  have hlower : totalSofteningExcess E r a s_F ≤
      softeningGain (frozenGridE E r a s_F E4_F) (livingFullGridE E r a s_L K_L E4_L) := by
    unfold softeningGain; linarith
  exact ⟨hlower, hupper⟩

/-! ### Exact Cluster-Fission Stability Criterion & Counterexample -/

/-- **EXACT CLUSTER-FISSION STABILITY EQUIVALENCE:**
For any split `B = j + (B - j)` (`1 ≤ j < B`) and `E_1 > 0`, stability against fission
`E_B < E_j + E_{B-j}` is equivalent to strict superadditivity of total binding `B · Δ_B`:
  `E_B < E_j + E_{B-j}  ↔  B · Δ_B > j · Δ_j + (B - j) · Δ_{B-j}`. -/
theorem fission_stable_iff_superadditive_binding {B j : ℕ} (hj1 : 1 ≤ j) (hjB : j < B)
    {E_1 E_j E_rem E_B : ℝ} (hE1 : 0 < E_1) :
    E_B < E_j + E_rem ↔
      (j : ℝ) * bindingDeficit j E_j E_1 + ((B - j : ℕ) : ℝ) * bindingDeficit (B - j) E_rem E_1 <
        (B : ℝ) * bindingDeficit B E_B E_1 := by
  have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hj1)
  have hrem_pos : (0 : ℝ) < ((B - j : ℕ) : ℝ) := by
    exact_mod_cast Nat.sub_pos_of_lt hjB
  have hB_pos : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (lt_trans (lt_of_lt_of_le Nat.zero_lt_one hj1) hjB)
  have hsum_nat : (j : ℝ) + ((B - j : ℕ) : ℝ) = (B : ℝ) := by
    exact_mod_cast Nat.add_sub_of_le hjB.le
  have h1 : (j : ℝ) * bindingDeficit j E_j E_1 = (j : ℝ) - E_j / E_1 := by
    unfold bindingDeficit; field_simp [hj_pos.ne', hE1.ne']
  have h2 : ((B - j : ℕ) : ℝ) * bindingDeficit (B - j) E_rem E_1 =
      ((B - j : ℕ) : ℝ) - E_rem / E_1 := by
    unfold bindingDeficit; field_simp [hrem_pos.ne', hE1.ne']
  have h3 : (B : ℝ) * bindingDeficit B E_B E_1 = (B : ℝ) - E_B / E_1 := by
    unfold bindingDeficit; field_simp [hB_pos.ne', hE1.ne']
  rw [h1, h2, h3]
  have heq : ((j : ℝ) - E_j / E_1) + (((B - j : ℕ) : ℝ) - E_rem / E_1) =
      (B : ℝ) - (E_j + E_rem) / E_1 := by rw [← hsum_nat]; ring
  rw [heq]
  constructor
  · intro hlt
    have : E_B / E_1 < (E_j + E_rem) / E_1 := div_lt_div_of_pos_right hlt hE1
    linarith
  · intro hlt
    have : E_B / E_1 < (E_j + E_rem) / E_1 := by linarith
    exact (div_lt_div_iff_of_pos_right hE1).mp this

/-- Explicit rational witness proving positive nucleon binding (`Δ_4 > 0`) does NOT imply
stability against cluster fission (`E_4 > E_2 + E_2`). -/
theorem positive_binding_not_implies_fission_stable :
    0 < bindingDeficit 4 35 10 ∧ (35 : ℝ) > 17 + 17 := by
  unfold bindingDeficit
  norm_num

/-- **PART 3 HEADLINE THEOREM:** Exact fractional binding-shift law, 3-term decomposition,
conditional variational sandwich, and cluster-fission superadditivity. -/
theorem exact_fractional_binding_shift_and_fission_law :
    (∀ {B : ℕ}, 1 ≤ B → ∀ {F_1 L_1 F_B L_B : ℝ},
      0 < F_1 → 0 < L_1 → 0 < F_B →
      bindingDeficit B L_B L_1 - bindingDeficit B F_B F_1 =
        (1 - bindingDeficit B F_B F_1) *
          ((fracSoftening F_B L_B - fracSoftening F_1 L_1) / (1 - fracSoftening F_1 L_1)) ∧
      (bindingDeficit B L_B L_1 < bindingDeficit B F_B F_1 ↔
        fracSoftening F_B L_B < fracSoftening F_1 L_1)) ∧
    (∀ {ι : Type*} (E : Finset ι) (r a : ℝ) (s_F s_L K_L : ι → ℝ) (E4_F E4_L : ℝ),
      softeningGain (frozenGridE E r a s_F E4_F) (livingFullGridE E r a s_L K_L E4_L) =
        totalSofteningExcess E r a s_L
          - totalRelaxationGap E r a s_L K_L
          - (frozenGridE E r a s_L E4_L - frozenGridE E r a s_F E4_F)) ∧
    (∀ {B j : ℕ}, 1 ≤ j → j < B → ∀ {E_1 E_j E_rem E_B : ℝ}, 0 < E_1 →
      (E_B < E_j + E_rem ↔
        (j : ℝ) * bindingDeficit j E_j E_1 +
          ((B - j : ℕ) : ℝ) * bindingDeficit (B - j) E_rem E_1 <
          (B : ℝ) * bindingDeficit B E_B E_1)) ∧
    (0 < bindingDeficit 4 35 10 ∧ (35 : ℝ) > 17 + 17) := by
  exact ⟨fun {_} hB {_ _ _ _} hF1 hL1 hFB =>
    ⟨bindingDeficit_shift_eq_frac hB hF1 hL1 hFB, bindingDeficit_reduced_iff hB hF1 hL1 hFB⟩,
    fun E r a sF sL KL E4F E4L => softeningGain_three_term_decomp E r a sF sL KL E4F E4L,
    fun {_ _} hj1 hjB {_ _ _ _} hE1 => fission_stable_iff_superadditive_binding hj1 hjB hE1,
    positive_binding_not_implies_fission_stable⟩

end ExactBindingShiftAndFission

/-! ##########################################################################################
    PART 4 — EXACT RATIONAL POINT-GROUP ORBIT SELECTION RULES (`T_d`, DUAL `O_h`, `D_{4h}` RING)
    ########################################################################################## -/

section PointGroupOrbitSelectionRules

/-- Exact finite-orbit dipole moment `∑_i r_{i,a}`. -/
def orbitDipole {N : ℕ} (pts : Fin N → Fin 3 → ℝ) (a : Fin 3) : ℝ :=
  ∑ i : Fin N, pts i a

/-- Exact finite-orbit inertia tensor `I_{ab} = ∑_i (‖r_i‖² δ_{ab} - r_{i,a} r_{i,b})`. -/
def orbitInertia {N : ℕ} (pts : Fin N → Fin 3 → ℝ) (a b : Fin 3) : ℝ :=
  ∑ i : Fin N,
    (((pts i 0) ^ 2 + (pts i 1) ^ 2 + (pts i 2) ^ 2) * (if a = b then (1 : ℝ) else 0)
      - pts i a * pts i b)

/-- Exact finite-orbit Cartesian third moment `T_{abc} = ∑_i r_{i,a} r_{i,b} r_{i,c}`. -/
def orbitThirdMoment {N : ℕ} (pts : Fin N → Fin 3 → ℝ) (a b c : Fin 3) : ℝ :=
  ∑ i : Fin N, pts i a * pts i b * pts i c

/-- Exact finite-orbit signed fourth harmonic `H_4 = ⟨n_x^4 + n_y^4 + n_z^4 - 3/5⟩` distinguishing
dual `O_h` geometries (cube `-4/15` vs. octahedron `+2/5`). -/
def orbitSignedH4 {N : ℕ} (pts : Fin N → Fin 3 → ℝ) : ℝ :=
  (∑ i : Fin N,
    (((pts i 0) ^ 4 + (pts i 1) ^ 4 + (pts i 2) ^ 4) /
      ((pts i 0) ^ 2 + (pts i 1) ^ 2 + (pts i 2) ^ 2) ^ 2 - (3 : ℝ) / 5)) / (N : ℝ)

/-- Exact finite-orbit axial quadrupole moment `Q_{zz} = ∑_i (3 z_i^2 - ‖r_i‖²)`. -/
def orbitQuadZZ {N : ℕ} (pts : Fin N → Fin 3 → ℝ) : ℝ :=
  ∑ i : Fin N, (3 * (pts i 2) ^ 2 - ((pts i 0) ^ 2 + (pts i 1) ^ 2 + (pts i 2) ^ 2))

/-- Canonical `T_d` tetrahedral 4-vertex orbit `(±1, ±1, ±1)` with `xyz = +1`. -/
def tetraOrbit : Fin 4 → Fin 3 → ℝ
  | 0 => ![1, 1, 1]
  | 1 => ![1, -1, -1]
  | 2 => ![-1, 1, -1]
  | 3 => ![-1, -1, 1]

/-- Canonical `O_h` cubic 8-vertex orbit `(±1, ±1, ±1)`. -/
def cubeOrbit : Fin 8 → Fin 3 → ℝ
  | 0 => ![1, 1, 1]
  | 1 => ![1, 1, -1]
  | 2 => ![1, -1, 1]
  | 3 => ![1, -1, -1]
  | 4 => ![-1, 1, 1]
  | 5 => ![-1, 1, -1]
  | 6 => ![-1, -1, 1]
  | 7 => ![-1, -1, -1]

/-- Canonical `O_h` octahedral 6-vertex orbit `(±1, 0, 0), (0, ±1, 0), (0, 0, ±1)`. -/
def octaOrbit : Fin 6 → Fin 3 → ℝ
  | 0 => ![1, 0, 0]
  | 1 => ![-1, 0, 0]
  | 2 => ![0, 1, 0]
  | 3 => ![0, -1, 0]
  | 4 => ![0, 0, 1]
  | 5 => ![0, 0, -1]

/-- Four-point `D_{4h}` planar quadrature representative `(±1, 0, 0), (0, ±1, 0)` matching the
low-order moments of an ideal `D_{∞h}` thin ring. -/
def axialRingOrbit : Fin 4 → Fin 3 → ℝ
  | 0 => ![1, 0, 0]
  | 1 => ![-1, 0, 0]
  | 2 => ![0, 1, 0]
  | 3 => ![0, -1, 0]

/-- **Tetrahedron (`T_d`, `B = 3`) Selection Rules:**
Zero dipole, exact isotropic inertia tensor `8 · Id`, and nonzero octupole `T_{012} = 4 ≠ 0`. -/
theorem tetraOrbit_selection_rules :
    (∀ a : Fin 3, orbitDipole tetraOrbit a = 0) ∧
    (∀ a b : Fin 3, orbitInertia tetraOrbit a b = if a = b then 8 else 0) ∧
    orbitThirdMoment tetraOrbit 0 1 2 = 4 := by
  refine ⟨fun a => ?_, fun a b => ?_, ?_⟩
  · fin_cases a <;> simp [orbitDipole, Fin.sum_univ_four, tetraOrbit]
  · fin_cases a <;> fin_cases b <;>
      simp [orbitInertia, Fin.sum_univ_four, tetraOrbit] <;> norm_num
  · simp [orbitThirdMoment, Fin.sum_univ_four, tetraOrbit]; norm_num

/-- **Cube (`O_h`, `B = 4`) Selection Rules:**
Zero dipole, exact isotropic inertia tensor `16 · Id`, ALL 27 third moments vanish identically,
and exact negative signed fourth harmonic `H_4 = -4/15 < 0`. -/
theorem cubeOrbit_selection_rules :
    (∀ a : Fin 3, orbitDipole cubeOrbit a = 0) ∧
    (∀ a b : Fin 3, orbitInertia cubeOrbit a b = if a = b then 16 else 0) ∧
    (∀ a b c : Fin 3, orbitThirdMoment cubeOrbit a b c = 0) ∧
    orbitSignedH4 cubeOrbit = -4 / 15 := by
  refine ⟨fun a => ?_, fun a b => ?_, fun a b c => ?_, ?_⟩
  · fin_cases a <;> simp [orbitDipole, Fin.sum_univ_eight, cubeOrbit]
  · fin_cases a <;> fin_cases b <;>
      simp [orbitInertia, Fin.sum_univ_eight, cubeOrbit] <;> norm_num
  · fin_cases a <;> fin_cases b <;> fin_cases c <;>
      simp [orbitThirdMoment, Fin.sum_univ_eight, cubeOrbit]
  · simp [orbitSignedH4, Fin.sum_univ_eight, cubeOrbit]; norm_num

/-- **Octahedron (dual `O_h`) Selection Rules:**
Zero dipole, exact isotropic inertia tensor `4 · Id`, ALL 27 third moments vanish identically,
and exact positive signed fourth harmonic `H_4 = +2/5 > 0`. -/
theorem octaOrbit_selection_rules :
    (∀ a : Fin 3, orbitDipole octaOrbit a = 0) ∧
    (∀ a b : Fin 3, orbitInertia octaOrbit a b = if a = b then 4 else 0) ∧
    (∀ a b c : Fin 3, orbitThirdMoment octaOrbit a b c = 0) ∧
    orbitSignedH4 octaOrbit = 2 / 5 := by
  refine ⟨fun a => ?_, fun a b => ?_, fun a b c => ?_, ?_⟩
  · fin_cases a <;> simp [orbitDipole, Fin.sum_univ_six, octaOrbit]
  · fin_cases a <;> fin_cases b <;>
      simp [orbitInertia, Fin.sum_univ_six, octaOrbit] <;> norm_num
  · fin_cases a <;> fin_cases b <;> fin_cases c <;>
      simp [orbitThirdMoment, Fin.sum_univ_six, octaOrbit]
  · simp [orbitSignedH4, Fin.sum_univ_six, octaOrbit]; norm_num

/-- **Four-Point `D_{4h}` Thin-Ring Quadrature Representative (matching `D_{∞h}` thin-ring moments for `B = 2`):**
Zero dipole, ALL 27 third moments vanish identically, exact oblate inertia ratio
`I_xx = I_yy = 2`, `I_zz = 4 = 2 I_xx` (off-diagonals `0`), and nonzero axial quadrupole `Q_zz = -4`. -/
theorem axialRingOrbit_selection_rules :
    (∀ a : Fin 3, orbitDipole axialRingOrbit a = 0) ∧
    (∀ a b c : Fin 3, orbitThirdMoment axialRingOrbit a b c = 0) ∧
    orbitInertia axialRingOrbit 0 0 = 2 ∧
    orbitInertia axialRingOrbit 1 1 = 2 ∧
    orbitInertia axialRingOrbit 2 2 = 4 ∧
    (∀ a b : Fin 3, a ≠ b → orbitInertia axialRingOrbit a b = 0) ∧
    orbitQuadZZ axialRingOrbit = -4 := by
  refine ⟨fun a => ?_, fun a b c => ?_, ?_, ?_, ?_, fun a b hab => ?_, ?_⟩
  · fin_cases a <;> simp [orbitDipole, Fin.sum_univ_four, axialRingOrbit]
  · fin_cases a <;> fin_cases b <;> fin_cases c <;>
      simp [orbitThirdMoment, Fin.sum_univ_four, axialRingOrbit]
  · simp [orbitInertia, Fin.sum_univ_four, axialRingOrbit]; norm_num
  · simp [orbitInertia, Fin.sum_univ_four, axialRingOrbit]; norm_num
  · simp [orbitInertia, Fin.sum_univ_four, axialRingOrbit]; norm_num
  · fin_cases a <;> fin_cases b <;>
      simp_all [orbitInertia, Fin.sum_univ_four, axialRingOrbit]
  · simp [orbitQuadZZ, Fin.sum_univ_four, axialRingOrbit]; norm_num

/-- **PART 4 HEADLINE THEOREM:** Complete rational point-group selection rules separating
`T_d` tetrahedron, `O_h` cube (`H_4 = -4/15 < 0`), dual `O_h` octahedron (`H_4 = +2/5 > 0`),
and the four-point `D_{4h}` quadrature representative matching ideal `D_{∞h}` thin-ring low-order
moments (`1 : 1 : 2` inertia ratio, `Q_zz = -4`). -/
theorem platonic_point_group_orbit_selection_rules :
    ((∀ a, orbitDipole tetraOrbit a = 0) ∧
      (∀ a b, orbitInertia tetraOrbit a b = if a = b then 8 else 0) ∧
      orbitThirdMoment tetraOrbit 0 1 2 = 4) ∧
    ((∀ a, orbitDipole cubeOrbit a = 0) ∧
      (∀ a b, orbitInertia cubeOrbit a b = if a = b then 16 else 0) ∧
      (∀ a b c, orbitThirdMoment cubeOrbit a b c = 0) ∧
      orbitSignedH4 cubeOrbit = -4 / 15) ∧
    ((∀ a, orbitDipole octaOrbit a = 0) ∧
      (∀ a b, orbitInertia octaOrbit a b = if a = b then 4 else 0) ∧
      (∀ a b c, orbitThirdMoment octaOrbit a b c = 0) ∧
      orbitSignedH4 octaOrbit = 2 / 5) ∧
    (orbitSignedH4 cubeOrbit < 0 ∧ 0 < orbitSignedH4 octaOrbit) ∧
    ((∀ a, orbitDipole axialRingOrbit a = 0) ∧
      (∀ a b c, orbitThirdMoment axialRingOrbit a b c = 0) ∧
      orbitInertia axialRingOrbit 0 0 = 2 ∧
      orbitInertia axialRingOrbit 1 1 = 2 ∧
      orbitInertia axialRingOrbit 2 2 = 4 ∧
      (∀ a b, a ≠ b → orbitInertia axialRingOrbit a b = 0) ∧
      orbitQuadZZ axialRingOrbit = -4) := by
  refine ⟨tetraOrbit_selection_rules, cubeOrbit_selection_rules, octaOrbit_selection_rules,
    ?_, axialRingOrbit_selection_rules⟩
  rw [cubeOrbit_selection_rules.2.2.2, octaOrbit_selection_rules.2.2.2]
  norm_num

end PointGroupOrbitSelectionRules

/-! ##########################################################################################
    PART 5 — ERROR-CONTROLLED META-OSCILLATOR EXPORT & IRREDUCIBLE RUNG-2.3 SUBSTRATE BRIDGE
    ########################################################################################## -/

section MetaOscillatorExportAndBridge

/-- **EXACT INTERVAL PROPAGATION FOR BINDING DEFICIT:**
Given positive energy confidence intervals `0 < E1_lo ≤ E_1 ≤ E1_hi` and
`0 < EB_lo ≤ E_B ≤ EB_hi` for any `B ≥ 1`, the binding deficit obeys:
  `1 - EB_hi / (B · E1_lo) ≤ Δ_B ≤ 1 - EB_lo / (B · E1_hi)`. -/
theorem bindingDeficit_interval_bounds {B : ℕ} (hB : 1 ≤ B)
    {E1_lo E_1 E1_hi EB_lo E_B EB_hi : ℝ}
    (h1_pos : 0 < E1_lo) (h1_lo : E1_lo ≤ E_1) (h1_hi : E_1 ≤ E1_hi)
    (hB_pos_lo : 0 < EB_lo) (hB_lo : EB_lo ≤ E_B) (hB_hi : E_B ≤ EB_hi) :
    1 - EB_hi / ((B : ℝ) * E1_lo) ≤ bindingDeficit B E_B E_1 ∧
    bindingDeficit B E_B E_1 ≤ 1 - EB_lo / ((B : ℝ) * E1_hi) := by
  have hBn : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hB)
  have hE1_pos : 0 < E_1 := lt_of_lt_of_le h1_pos h1_lo
  have hE1_hi_pos : 0 < E1_hi := lt_of_lt_of_le hE1_pos h1_hi
  have hEB_pos : 0 < E_B := lt_of_lt_of_le hB_pos_lo hB_lo
  have h_upper_frac : E_B / ((B : ℝ) * E_1) ≤ EB_hi / ((B : ℝ) * E1_lo) := by
    rw [div_le_div_iff₀ (mul_pos hBn hE1_pos) (mul_pos hBn h1_pos)]
    have h1 : E_B * ((B : ℝ) * E1_lo) ≤ EB_hi * ((B : ℝ) * E1_lo) :=
      mul_le_mul_of_nonneg_right hB_hi (mul_pos hBn h1_pos).le
    have h2 : EB_hi * ((B : ℝ) * E1_lo) ≤ EB_hi * ((B : ℝ) * E_1) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h1_lo hBn.le)
        (le_trans hEB_pos.le hB_hi)
    exact le_trans h1 h2
  have h_lower_frac : EB_lo / ((B : ℝ) * E1_hi) ≤ E_B / ((B : ℝ) * E_1) := by
    rw [div_le_div_iff₀ (mul_pos hBn hE1_hi_pos) (mul_pos hBn hE1_pos)]
    have h1 : EB_lo * ((B : ℝ) * E_1) ≤ E_B * ((B : ℝ) * E_1) :=
      mul_le_mul_of_nonneg_right hB_lo (mul_pos hBn hE1_pos).le
    have h2 : E_B * ((B : ℝ) * E_1) ≤ E_B * ((B : ℝ) * E1_hi) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h1_hi hBn.le) hEB_pos.le
    exact le_trans h1 h2
  unfold bindingDeficit
  constructor <;> linarith

/-- Two-volume Richardson infinite-volume estimator `(2^p E_{2L} - E_L) / (2^p - 1)`. -/
def richardsonEst (p E_L E_2L : ℝ) : ℝ :=
  ((2 : ℝ) ^ p * E_2L - E_L) / ((2 : ℝ) ^ p - 1)

/-- Richardson finite-volume extrapolation remainder ceiling `(2^p ε_{2L} + ε_L) / (2^p - 1)`. -/
def richardsonErrBound (p eps_L eps_2L : ℝ) : ℝ :=
  ((2 : ℝ) ^ p * eps_2L + eps_L) / ((2 : ℝ) ^ p - 1)

/-- **EXACT FINITE-VOLUME RICHARDSON EXTRAPOLATION ERROR BOUND:**
Under the explicit asymptotic remainder hypothesis `E_L = E_∞ + c L^{-p} + r_L`,
`E_{2L} = E_∞ + c (2L)^{-p} + r_{2L}` (`L > 0, p > 0`) with `|r_L| ≤ ε_L` and `|r_{2L}| ≤ ε_{2L}`,
the leading `L^{-p}` term cancels identically and:
  `|richardsonEst p E_L E_2L - E_∞| ≤ richardsonErrBound p eps_L eps_2L`. -/
theorem richardson_extrapolation_error_bound {p L E_inf c E_L E_2L r_L r_2L eps_L eps_2L : ℝ}
    (hp : 0 < p) (hL : 0 < L)
    (hEL : E_L = E_inf + c * L ^ (-p) + r_L)
    (hE2L : E_2L = E_inf + c * (2 * L) ^ (-p) + r_2L)
    (hrL : |r_L| ≤ eps_L) (hr2L : |r_2L| ≤ eps_2L) :
    |richardsonEst p E_L E_2L - E_inf| ≤ richardsonErrBound p eps_L eps_2L := by
  have h2p_gt : (1 : ℝ) < (2 : ℝ) ^ p := Real.one_lt_rpow (by norm_num) hp
  have h2p_pos : (0 : ℝ) < (2 : ℝ) ^ p := lt_trans zero_lt_one h2p_gt
  have hden_pos : (0 : ℝ) < (2 : ℝ) ^ p - 1 := sub_pos.mpr h2p_gt
  have hpow : (2 : ℝ) ^ p * (2 * L) ^ (-p) = L ^ (-p) := by
    rw [Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 2) hL.le, ← mul_assoc,
      ← Real.rpow_add (by norm_num : (0 : ℝ) < 2), add_neg_cancel, Real.rpow_zero, one_mul]
  have hcancel : richardsonEst p E_L E_2L - E_inf =
      ((2 : ℝ) ^ p * r_2L - r_L) / ((2 : ℝ) ^ p - 1) := by
    unfold richardsonEst
    rw [hEL, hE2L]
    have hmul : (2 : ℝ) ^ p * (E_inf + c * (2 * L) ^ (-p) + r_2L) =
        (2 : ℝ) ^ p * E_inf + c * L ^ (-p) + (2 : ℝ) ^ p * r_2L := by
      calc (2 : ℝ) ^ p * (E_inf + c * (2 * L) ^ (-p) + r_2L)
          = (2 : ℝ) ^ p * E_inf + c * ((2 : ℝ) ^ p * (2 * L) ^ (-p)) + (2 : ℝ) ^ p * r_2L := by ring
        _ = (2 : ℝ) ^ p * E_inf + c * L ^ (-p) + (2 : ℝ) ^ p * r_2L := by rw [hpow]
    rw [hmul]
    field_simp [hden_pos.ne']
    ring
  rw [hcancel, abs_div, abs_of_pos hden_pos]
  unfold richardsonErrBound
  refine div_le_div_of_nonneg_right ?_ hden_pos.le
  have htri : |(2 : ℝ) ^ p * r_2L - r_L| ≤ |(2 : ℝ) ^ p * r_2L| + |r_L| := by
    simpa [sub_eq_add_neg, abs_neg] using abs_add_le ((2 : ℝ) ^ p * r_2L) (-r_L)
  rw [abs_mul, abs_of_pos h2p_pos] at htri
  nlinarith

/-- **STRICTLY IRREDUCIBLE MULTI-NUCLEON BRIDGE PACKAGE (4 data fields / 4 proof fields):**
Accepts ANY Rung-0 `SubstrateSpec S` and Rung-2.2 `LivingSolitonEmergencePackage S` as parameters,
storing ONLY primitive multi-baryon sector and asymptotic finite-volume error parameters
(`B_target ≥ 2`, `p_fss > 0`, `eps_L ≥ 0`, `eps_2L ≥ 0`), with ZERO derived or subsumed fields. -/
structure LivingMultiNucleonPackage (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S) where
  B_target : ℕ
  p_fss : ℝ
  eps_L : ℝ
  eps_2L : ℝ
  h_B_ge_two : 2 ≤ B_target
  h_p_pos : 0 < p_fss
  h_eps_L_nonneg : 0 ≤ eps_L
  h_eps_2L_nonneg : 0 ≤ eps_2L

/-- **CANONICAL LIVING MULTI-NUCLEON PLATONIC SKYRMION & META-OSCILLATOR SUBSTRATE BRIDGE
(`.rooted`, `eft_interface_bridged`):**
Parametrically chains `S : SubstrateSpec` → `P : LivingSolitonEmergencePackage S` →
`N : LivingMultiNucleonPackage S P`, exporting strictly the following rooted conclusions
(the 3-term endpoint decomposition, conditional variational sandwich, and rational Platonic orbit
selection rules are proved separately in Parts 3 and 4):
1. Selected Rung-2.2 vacuum/bag/secant-stiffness positivity and signed-Euler coupling positivity
   (binding `S.η`, `P.r_lat`, `P.w₁`, `P.dt`);
2. Strict multi-baryon periodic-torus living Bogomol'nyi–Faddeev floor under `u ≡ 1` (binding `P.e₄`);
3. Strict sub-melting convexity & strict pairwise strain concentration of `softeningExcess P.r_lat`;
4. Exact fractional binding-shift law at sector `N.B_target` (`Δ_B^L < Δ_B^F ↔ f_B < f_1`),
   non-vacuous existence of a legal cluster-fission split (`∃ j, 1 ≤ j ∧ j < N.B_target`,
   requiring the full strength of `2 ≤ N.B_target`), and cluster-fission superadditivity;
5. Exact binding-deficit interval propagation at `N.B_target`, nonnegativity of
   `richardsonErrBound N.p_fss N.eps_L N.eps_2L`, and exact two-volume Richardson finite-volume
   extrapolation error bound under explicit remainder hypotheses. -/
theorem canonical_living_multi_nucleon_substrate_bridge
    (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
    (N : LivingMultiNucleonPackage S P) :
    -- (1) Rooted Rung-2.2 vacuum/bag/kappa/signed-Euler positivity (binds S.η, P.r_lat, P.w₁, P.dt)
    (0 < K_vac P.r_lat ∧ 0 < B_bag P.r_lat ∧ 0 < derivedLivingKappa P ∧
      (∀ (c₁ c₂ K : ℝ), -1 ≤ c₁ → c₁ ≤ 1 → -1 ≤ c₂ → c₂ ≤ 1 → 0 < K →
        0 < K + P.dt * clrDriftPlus S.η P.r_lat (P.w₁ * c₁ + derivedW2 P * c₂) K)) ∧
    -- (2) Strict multi-baryon living Bogomol'nyi-Faddeev floor
    (∀ (L : ℕ) [NeZero L] (q : Torus3 L → Fin 4 → ℝ) (K_edge : Torus3 L → Fin 3 → ℝ),
      (∀ x, qdot4 (q x) (q x) = 1) → (∀ x μ, 0 ≤ K_edge x μ) →
      ∀ (δ B : ℝ),
        12 * Real.pi ^ 2 * δ ^ 4 * |B| ≤
          ∑ x : Torus3 L, ∑ p : Fin 6, |(kuhnTetMat q x p).det| →
        6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (derivedLivingKappa P * P.e₄) * |B| ≤
          torusPureSU2LivingFullE P.r_lat (derivedW2 P) P.e₄ q K_edge ∧
        ((∃ x₀ μ₀, -1 < qdot4 (q x₀) (q (stepAxis x₀ μ₀ true)) ∧
            qdot4 (q x₀) (q (stepAxis x₀ μ₀ true)) < 1) →
          6 * Real.pi ^ 2 * δ ^ 4 * Real.sqrt (derivedLivingKappa P * P.e₄) * |B| <
            torusPureSU2LivingFullE P.r_lat (derivedW2 P) P.e₄ q K_edge)) ∧
    -- (3) Strict sub-melting convexity & pairwise strain concentration of `softeningExcess P.r_lat`
    (StrictConvexOn ℝ (Icc 0 (s_melt P.r_lat)) (softeningExcess P.r_lat) ∧
      (∀ x y h, 0 ≤ y - h → y ≤ x → 0 < h → y < s_melt P.r_lat →
        softeningExcess P.r_lat x + softeningExcess P.r_lat y <
          softeningExcess P.r_lat (x + h) + softeningExcess P.r_lat (y - h))) ∧
    -- (4) Exact fractional binding-shift, non-vacuous legal split existence & fission superadditivity
    ((∀ {F_1 L_1 F_B L_B : ℝ}, 0 < F_1 → 0 < L_1 → 0 < F_B →
        bindingDeficit N.B_target L_B L_1 - bindingDeficit N.B_target F_B F_1 =
          (1 - bindingDeficit N.B_target F_B F_1) *
            ((fracSoftening F_B L_B - fracSoftening F_1 L_1) / (1 - fracSoftening F_1 L_1)) ∧
        (bindingDeficit N.B_target L_B L_1 < bindingDeficit N.B_target F_B F_1 ↔
          fracSoftening F_B L_B < fracSoftening F_1 L_1)) ∧
      (∃ j : ℕ, 1 ≤ j ∧ j < N.B_target) ∧
      (∀ {j : ℕ}, 1 ≤ j → j < N.B_target → ∀ {E_1 E_j E_rem E_B : ℝ}, 0 < E_1 →
        (E_B < E_j + E_rem ↔
          (j : ℝ) * bindingDeficit j E_j E_1 +
            ((N.B_target - j : ℕ) : ℝ) * bindingDeficit (N.B_target - j) E_rem E_1 <
            (N.B_target : ℝ) * bindingDeficit N.B_target E_B E_1))) ∧
    -- (5) Error-controlled meta-oscillator export (interval propagation + Richardson FV bound)
    ((∀ {E1_lo E_1 E1_hi EB_lo E_B EB_hi : ℝ},
        0 < E1_lo → E1_lo ≤ E_1 → E_1 ≤ E1_hi →
        0 < EB_lo → EB_lo ≤ E_B → E_B ≤ EB_hi →
        1 - EB_hi / ((N.B_target : ℝ) * E1_lo) ≤ bindingDeficit N.B_target E_B E_1 ∧
        bindingDeficit N.B_target E_B E_1 ≤ 1 - EB_lo / ((N.B_target : ℝ) * E1_hi)) ∧
      0 ≤ richardsonErrBound N.p_fss N.eps_L N.eps_2L ∧
      (∀ {L E_inf c E_L E_2L r_L r_2L : ℝ}, 0 < L →
        E_L = E_inf + c * L ^ (-N.p_fss) + r_L →
        E_2L = E_inf + c * (2 * L) ^ (-N.p_fss) + r_2L →
        |r_L| ≤ N.eps_L → |r_2L| ≤ N.eps_2L →
        |richardsonEst N.p_fss E_L E_2L - E_inf| ≤
          richardsonErrBound N.p_fss N.eps_L N.eps_2L)) := by
  have h93 := canonical_living_soliton_substrate_bridge S P
  have hr : 4 < P.r_lat := P.h_r_gt_four
  have hB1 : 1 ≤ N.B_target := le_trans (by decide : 1 ≤ 2) N.h_B_ge_two
  have h2p_gt : (1 : ℝ) < (2 : ℝ) ^ N.p_fss := Real.one_lt_rpow (by norm_num) N.h_p_pos
  have h2p_pos : (0 : ℝ) < (2 : ℝ) ^ N.p_fss := lt_trans zero_lt_one h2p_gt
  have herr_nn : 0 ≤ richardsonErrBound N.p_fss N.eps_L N.eps_2L := by
    unfold richardsonErrBound
    exact div_nonneg (add_nonneg (mul_nonneg h2p_pos.le N.h_eps_2L_nonneg) N.h_eps_L_nonneg)
      (sub_pos.mpr h2p_gt).le
  refine ⟨⟨h93.1.1, h93.1.2.2.1, h93.2.2.2.2.1.1,
      fun c₁ c₂ K h1l h1u h2l h2u hK => (h93.1.2.2.2.2 c₁ c₂ K h1l h1u h2l h2u hK).2⟩,
    fun L _ q K hq hK δ B hadm => by
      simpa [derivedW2, derivedLivingKappa] using
        living_strict_torus_degree_energy_bound P.h_r_gt_four P.h_w1_lt_one P.h_e4_pos q K hq hK δ B hadm,
    ⟨softeningExcess_strictConvexOn_submelt hr,
      fun x y h hyl hyx hh hym => softeningExcess_pairwise_concentration_strict hr hyl hyx hh hym⟩,
    ⟨fun {_ _ _ _} hF1 hL1 hFB =>
      ⟨bindingDeficit_shift_eq_frac hB1 hF1 hL1 hFB, bindingDeficit_reduced_iff hB1 hF1 hL1 hFB⟩,
      ⟨1, le_rfl, N.h_B_ge_two⟩,
      fun {_} hj1 hjB {_ _ _ _} hE1 => fission_stable_iff_superadditive_binding hj1 hjB hE1⟩,
    ⟨fun {_ _ _ _ _ _} h1p h1l h1h hBp hBl hBh =>
        bindingDeficit_interval_bounds hB1 h1p h1l h1h hBp hBl hBh,
      herr_nn,
      fun {_ _ _ _ _ _ _} hL hEL hE2L hrL hr2L =>
        richardson_extrapolation_error_bound N.h_p_pos hL hEL hE2L hrL hr2L⟩⟩

/-- **Non-Vacuous Canonical Rung-2.3 Instantiation (`B = 4` `^4He` cube, `p = 3` dipolar FV exponent,
`eps_L = 1/100`, `eps_2L = 1/1000`, proving `richardsonErrBound = 9/3500 < 3/1000`):** -/
theorem canonical_living_multi_nucleon_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (N : LivingMultiNucleonPackage S P),
      N.B_target = 4 ∧ N.p_fss = 3 ∧
      N.eps_L = 1 / 100 ∧ N.eps_2L = 1 / 1000 ∧
      richardsonErrBound N.p_fss N.eps_L N.eps_2L = 9 / 3500 ∧
      richardsonErrBound N.p_fss N.eps_L N.eps_2L < 3 / 1000 := by
  obtain ⟨S, P, _, _, _, _, _, _, _, _, _⟩ := canonical_living_soliton_instantiation
  let N : LivingMultiNucleonPackage S P :=
    { B_target := 4
      p_fss := 3
      eps_L := 1 / 100
      eps_2L := 1 / 1000
      h_B_ge_two := by decide
      h_p_pos := by norm_num
      h_eps_L_nonneg := by norm_num
      h_eps_2L_nonneg := by norm_num }
  have hval : richardsonErrBound N.p_fss N.eps_L N.eps_2L = 9 / 3500 := by
    unfold richardsonErrBound
    dsimp [N]
    have h23 : (2 : ℝ) ^ (3 : ℝ) = 8 := by norm_num
    rw [h23]
    norm_num
  exact ⟨S, P, N, rfl, rfl, rfl, rfl, hval, by linarith⟩

end MetaOscillatorExportAndBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 94)
    ########################################################################################## -/

section RegisteredNodes

def node_multi_baryon_degree_composition_and_strict_mass_floor_law : NodeMeta :=
  { decl := ``multi_baryon_degree_composition_and_strict_mass_floor_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{E_clr, E_clr_div_id_strictAntiOn, E_clr_le_bondFreeEnergy, torusQuadraticE, torusOctantSkyrmeE, torusOctantChordalSkyrmeE, torusOctantSkyrmeE_le_chordal, discrete_torus_degree_energy_bound}",
      "MODEL: finite-cell signed topological degree functional signedDegree S omega = sum omega, disjoint patch composition with vacuum collar, and pure-SU(2) u = 1 periodic cubic torus living chordal Skyrme energy torusPureSU2LivingFullE",
      "SCOPE: registered headline exports (1) exact disjoint-patch degree additivity with vacuum collar, (2) same-sign absolute baryon additivity |B_1 + B_2| = |B_1| + |B_2| for 0 <= B_1 * B_2, and (3) for 4 < r, w_1 < 1, 0 < e_4, unit q(x) in S^3, K_edge >= 0, and explicit spherical-volume admissibility 12 pi^2 delta^4 |B| <= sum |det M_T|, the periodic-torus living Bogomol'nyi-Faddeev mass floor 6 pi^2 delta^4 sqrt((E_clr r (2(1-w_1))/2) * e_4) |B| <= torusPureSU2LivingFullE, upgraded to strict inequality (<) whenever some edge has non-degenerate interior alignment q_x . q_y in (-1, 1). Supporting Part 1 theorems proved separately in the same section: signedDegree_disjoint_add, signedDegree_neg (charge-conjugation antisymmetry), and E_clr_strict_gt_linear_lower_bound (strict secant domination for 4 < r, 0 < s < S_max). HARD BOUNDARY: ordering of multi-baryon energy excess above the common BF floor requires numerical relaxation tested in EXP-LP-094"
    ],
    title := "PART 1 (MOD 94) — MULTI-BARYON DEGREE COMPOSITION & STRICT LIVING BOGOMOL'NYI–FADDEEV MASS FLOOR",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean (Module 94, Part 1)" }

def node_convex_softening_excess_and_concentration_law : NodeMeta :=
  { decl := ``convex_softening_excess_and_concentration_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{K_vac, K_vac_pos, K_eq, K_eq_monotone, K_eq_strictMonoOn, K_eq_continuous, s_melt, B_bag, E_clr, E_clr_hasDerivAt, E_clr_concaveOn, E_clr_lt_frozen_tangent, E_clr_plateau}",
      "MODEL: pointwise living softening excess softeningExcess r s := K_vac r * s - E_clr r s (distinct from Module 93 virial D_clr)",
      "SCOPE: registered headline exports for all 4 < r: softeningExcess r 0 = 0, strict positivity for s > 0, exact C^1 derivative K_vac r - K_eq r (1 - s), affine form K_vac r * s - B_bag r for s >= s_melt r, global convexity on [0, infty), strict convexity on [0, s_melt r], pairwise strain-concentration inequality softeningExcess r x + softeningExcess r y <= softeningExcess r (x + h) + softeningExcess r (y - h) for y <= x and 0 <= h, and strict concentration (<) whenever 0 <= y - h, y <= x, 0 < h, and y < s_melt r. Supporting Part 2 theorem proved separately in the same section: weighted_normalized_strain_excess_identity (for 4 < r, 0 < a, sum s_e > 0). HARD BOUNDARY: finite-lattice multi-baryon strain histograms and actual binding signs are measured in EXP-LP-094"
    ],
    title := "PART 2 (MOD 94) — CONVEX SOFTENING EXCESS & PAIRWISE STRAIN-CONCENTRATION LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean (Module 94, Part 2)" }

def node_exact_fractional_binding_shift_and_fission_law : NodeMeta :=
  { decl := ``exact_fractional_binding_shift_and_fission_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{bondFreeEnergy, e_vac, E_clr, relaxationGap, E_clr_le_bondFreeEnergy}, Mod94.Part2.{softeningExcess}",
      "MODEL: nuclear binding deficit bindingDeficit B E_B E_1 = 1 - E_B/(B E_1), softening gain S_B = F_B - L_B, fractional total mass reduction f_B = S_B/F_B, and finite-grid frozen/living/envelope/excess/gap energy functionals",
      "SCOPE: registered headline exports (1) for 1 <= B and 0 < F_1, 0 < L_1, 0 < F_B: exact fractional binding-shift identity Delta_B^L - Delta_B^F = (1 - Delta_B^F)(f_B - f_1)/(1 - f_1) and iff reduction criterion Delta_B^L < Delta_B^F <-> f_B < f_1, (2) exact 3-term endpoint decomposition S_B = D[q_L] - G[q_L, K_L] - A_B, (3) for 1 <= j < B and 0 < E_1: exact cluster-fission stability equivalence E_B < E_j + E_{B-j} <-> B Delta_B > j Delta_j + (B-j) Delta_{B-j}, and (4) rational counterexample (B=4, E_1=10, E_2=17, E_4=35) showing Delta_4 > 0 does not imply stability against 2 + 2 fission. Supporting Part 3 theorems proved separately in the same section: bindingDeficit_shift_eq_ratio, bindingDeficit_increased_iff, totalRelaxationGap_nonneg, and softeningGain_variational_sandwich (D[q_F] <= S_B <= D[q_L] at equilibrated global minima). HARD BOUNDARY: empirical sign and magnitude of f_B - f_1 across B = 1..4 are tested two-sidedly in EXP-LP-094"
    ],
    title := "PART 3 (MOD 94) — EXACT FRACTIONAL LIVING-VS-FROZEN BINDING-SHIFT, VARIATIONAL SANDWICH & FISSION LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean (Module 94, Part 3)" }

def node_platonic_point_group_orbit_selection_rules : NodeMeta :=
  { decl := ``platonic_point_group_orbit_selection_rules,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Fin.sum_univ_four, Fin.sum_univ_six, Fin.sum_univ_eight}",
      "MODEL: exact rational finite vertex orbits tetraOrbit (T_d, 4 pts), cubeOrbit (O_h, 8 pts), octaOrbit (dual O_h, 6 pts), and axialRingOrbit (four-point D_{4h} quadrature representative matching ideal D_{infty h} thin-ring low-order moments) with exact dipole, inertia tensor, Cartesian 3rd moment, signed 4th harmonic H_4 = <n_x^4+n_y^4+n_z^4-3/5>, and axial quadrupole Q_zz",
      "SCOPE: proves zero dipole and exact isotropic inertia tensors for T_d (8 Id), O_h cube (16 Id), and O_h octahedron (4 Id); nonzero tetrahedral octupole T_xyz = 4; exact vanishing of all 27 third moments for cube, octahedron, and four-point ring; exact dual-O_h separation H_4(cube) = -4/15 < 0 < +2/5 = H_4(octahedron); and exact thin-ring oblate inertia ratio I_xx = I_yy = 2, I_zz = 4 (1:1:2) with Q_zz = -4 on the D_{4h} quadrature representative. HARD BOUNDARY: discrete rational vertex/quadrature orbits supply exact low-order moment invariants; continuous axial symmetry, thick 3D Skyrmion densities, and cubic-grid anisotropy controls are tested in EXP-LP-094"
    ],
    title := "PART 4 (MOD 94) — EXACT RATIONAL PLATONIC POINT-GROUP ORBIT SELECTION RULES (`T_d`, DUAL `O_h`, `D_{4h}` RING)",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean (Module 94, Part 4)" }

def node_canonical_living_multi_nucleon_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_multi_nucleon_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod93.{LivingSolitonEmergencePackage, canonical_living_soliton_substrate_bridge, canonical_living_soliton_instantiation}, Mod94.Parts1-3",
      "MODEL: strictly irreducible (4 data / 4 proof fields) bridge package LivingMultiNucleonPackage S P parametrizing nuclear baryon sector B_target >= 2, finite-volume asymptotic decay exponent p_fss > 0, and explicit remainder bounds eps_L >= 0, eps_2L >= 0 over any Rung-0 SubstrateSpec S and Rung-2.2 LivingSolitonEmergencePackage S",
      "SCOPE: strictly zero-piggybacking 13/13 rooted bridge (every leaf conjunct depends on S, P, or N; the 3-term decomposition, variational sandwich, and rational orbit selection rules live separately in Parts 3 and 4) parametrically chaining Rung-0 SubstrateSpec S -> Rung-2.2 LivingSolitonEmergencePackage S -> Rung-2.3 LivingMultiNucleonPackage S P, exporting selected vacuum/bag/kappa/signed-Euler positivity, strict multi-baryon torus BF floor, strict sub-melting convexity and pairwise strain concentration of softeningExcess, exact fractional binding-shift, non-vacuous legal cluster-split existence (exists j, 1 <= j < N.B_target, enforcing full strength of 2 <= N.B_target), cluster-fission superadditivity, exact binding-deficit interval propagation, and exact two-volume Richardson extrapolation error bound |(E_hat - E_inf)| <= (2^p eps_2L + eps_L)/(2^p - 1) under explicit remainder hypothesis, witnessed non-vacuously by canonical_living_multi_nucleon_instantiation at B = 4, p = 3, eps_L = 1/100, eps_2L = 1/1000 (ceiling 9/3500 < 3/1000). HARD BOUNDARY (eft_interface_bridged): an SU(2) Skyrmion with u = 1 exports baryon number B and measured nuclear shape/binding invariants in lattice units; electric charge Z, spin, and MeV/fm scale conversion remain explicitly open until isospin quantization and U(1) EM coupling in Rung 2.4"
    ],
    title := "PART 5 (MOD 94) — STRICTLY IRREDUCIBLE `LivingMultiNucleonPackage` SUBSTRATE BRIDGE & ERROR-CONTROLLED META-OSCILLATOR EXPORT (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean (Module 94, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure
