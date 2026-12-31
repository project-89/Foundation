/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.BridgeAudit`
- Milestone: `BridgeAudit` (Pre-CB exploratory proof audit)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `exploratory` (`wayfaring` `experiments/physics/bridge_audit/BridgeAudit.lean`, sha256 `23b8da6695a8b17897626ccd866c4dff05dac9d9b3adc270e3fae9fca6da538f`)
- Declarations: `19` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
Exploratory extension against the Rung 2.5 checkout at 76e72d8a6.
The local extension of the Jordan coefficient and the continuum force law are
hypotheses. This file proves consequences, without modifying Foundation.
-/
import Foundation.Rung2_Matter_3D.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
import Foundation.Rung2_Matter_3D.Curved5DDWFDiscretePQQualityAndDerivedSubstrateBridge
import Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons
import Foundation.Rung2_Matter_3D.CenterSymmetryChiralDomainWallAndSu4Anomaly
import Foundation.Rung2_Matter_3D.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab

import Foundation.Rung2_Matter_3D.SakharovInducedConformalGravity
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.BridgeAudit

open Foundation.Rung2.SakharovInducedConformalGravity
  (sakharovInducedCoshAction sakharov_conformal_amplitude_graph_identity_and_cosh_action)

open Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly (In_pos_of_pos)
open Foundation.Rung2.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab (cHorizBulk)

open Foundation.Bessel
open Foundation.Rung0 (capital)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
open Foundation.Rung2.Curved5DDWFDiscretePQQualityAndDerivedSubstrateBridge
  (derivedAlphaF derivedFJordan derivedAlphaF_pos hasDerivAt_capital_R0)
open Foundation.Rung2.GenerationUniquenessInflationUnitarityAndDarkEnergyClosure
  (jordanKineticQs)
open Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons
open MeasureTheory

noncomputable section

/-- Changing alignment alone cannot supply an additive source at K = 0.
At any positive equilibrium the instantaneous response is nonzero for any nonzero change. -/
theorem drive_at_equilibrium {η r c K : ℝ} (hη : 0 < η) (hK : 0 < K)
    (he : alignedCliffordCLR_U1 η r c K = 0) (δ : ℝ) :
    alignedCliffordCLR_U1 η r (c + δ) 0 = 0 ∧
    alignedCliffordCLR_U1 η r (c + δ) K = η * R0 K * δ ∧ 0 < η * R0 K := by
  unfold alignedCliffordCLR_U1 at he ⊢
  simp only [R_U1_eq_R0, Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.R0_zero] at he ⊢
  exact ⟨by simp, by linarith, mul_pos hη (R0_pos_of_pos K hK)⟩

/-- Two local prescriptions. Both use an evolving K. Only the second re-evaluates
the Module 73 susceptibility ratio locally. -/
def fixedF (S : SubstrateSpec) (K : ℝ) := 1 + derivedAlphaF S * capital (R0 K) K
def trackingF (K : ℝ) := 1 + (R0 K - R0 K ^ 3) / 4

theorem tracking_is_local_ratio {K : ℝ} (hK : 0 < K) :
    trackingF K = 1 + (1 - R0 K ^ 2) / (4 * K) * capital (R0 K) K := by
  unfold trackingF capital
  field_simp

theorem same_background (S : SubstrateSpec) :
    fixedF S S.K_4D = derivedFJordan S ∧ trackingF S.K_4D = derivedFJordan S := by
  exact ⟨rfl, tracking_is_local_ratio S.h_K4_pos⟩

theorem fixed_slope (S : SubstrateSpec) {K : ℝ} (hK : 0 < K) :
    0 < deriv (fixedF S) K := by
  have hd := ((hasDerivAt_capital_R0 hK.ne').const_mul (derivedAlphaF S)).const_add 1
  unfold fixedF
  rw [hd.deriv]
  exact mul_pos (derivedAlphaF_pos S) (mul_pos hK (one_sub_R0_sq_pos K hK))

theorem tracking_slope {K : ℝ} (hK : 0 < K) :
    HasDerivAt trackingF ((1 - 3 * R0 K ^ 2) * (1 - R0 K ^ 2 - R0 K / K) / 4) K := by
  have hd := hasDerivAt_R0 K hK.ne'
  unfold trackingF
  convert (((hd.sub (hd.pow 3)).div_const 4).const_add 1) using 1
  ring

/-- Exact finite-displacement identity at the minimum of A² = 1/F.
The sign holds on *both* sides, with no small-signal approximation. -/
theorem least_coupling {K P : ℝ} (hK : 0 < K) (hP : 0 < P)
    (hp : 3 * R0 P ^ 2 = 1) (hne : K ≠ P) :
    deriv trackingF P = 0 ∧
    trackingF P - trackingF K = (R0 K - R0 P) ^ 2 * (R0 K + 2 * R0 P) / 4 ∧
    1 < trackingF K ∧ 1 / trackingF P < 1 / trackingF K := by
  have hd : deriv trackingF P = 0 := by rw [(tracking_slope hP).deriv, hp]; ring
  have he : trackingF P - trackingF K =
      (R0 K - R0 P) ^ 2 * (R0 K + 2 * R0 P) / 4 := by
    unfold trackingF
    linear_combination (R0 K - R0 P) / 4 * hp
  have hk := R0_pos_of_pos K hK
  have hq := R0_pos_of_pos P hP
  have hgt : 1 < trackingF K := by
    unfold trackingF
    nlinarith [mul_pos hk (one_sub_R0_sq_pos K hK)]
  have hn : R0 K - R0 P ≠ 0 := sub_ne_zero.mpr
    (fun h => hne (R0_strictMonoOn.injOn hK.le hP.le h))
  have hlt : trackingF K < trackingF P := by
    apply sub_pos.mp
    rw [he]
    exact div_pos (mul_pos (sq_pos_of_ne_zero hn) (by positivity)) (by norm_num)
  exact ⟨hd, he, hgt, one_div_lt_one_div_of_lt (by linarith) hlt⟩

/-- With a positive canonical Jordan kinetic term, the same change in F that
couples a probe also contributes to the canonical gradient energy. Here d is
dF/dφ, g is one spatial derivative of φ, and M is the reduced Planck mass. -/
theorem conformal_gradient_cost {F : ℝ} (hF : 0 < F) (M d g : ℝ) :
    3 * M ^ 2 * (d * g / (2 * F)) ^ 2 ≤
      (jordanKineticQs F (M * d) / F ^ 2) * g ^ 2 / 2 := by
  unfold jordanKineticQs
  field_simp
  nlinarith [mul_nonneg hF.le (sq_nonneg g)]

/-- Same bare mass on both sides. Tangential momentum is continuous.
Evanescence in a homogeneous wall is a condition on the normal momentum. -/
theorem wall_gap {m k kt Δ ω : ℝ} (hvac : ω ^ 2 = m ^ 2 + k ^ 2 + kt ^ 2) :
    m ^ 2 + Δ + kt ^ 2 - ω ^ 2 = Δ - k ^ 2 ∧
    (0 < m ^ 2 + Δ + kt ^ 2 - ω ^ 2 ↔ k ^ 2 < Δ) := by
  rw [hvac]
  constructor
  · ring
  · constructor <;> intro <;> linarith

lemma canonical_response (S : SubstrateSpec) (hr : S.r_4D = 5) :
    R0 S.K_4D = 2 * S.K_4D / 5 := by
  have h := S.h_clr_4D
  rw [Foundation.Rung0.Spine.clr, hr, Real.cos_zero, mul_one] at h
  have hh := (mul_eq_zero.mp h).resolve_left S.h_η_pos.ne'
  norm_num at hh
  linarith

/-- Use the Bessel recurrence through I₅ to locate the canonical state
relative to the turning point without a numerical assumption. -/
theorem canonical_above_turn (S : SubstrateSpec) (hr : S.r_4D = 5) :
    1 < 3 * R0 S.K_4D ^ 2 := by
  let K := S.K_4D
  have hk : 0 < K := S.h_K4_pos
  have hf : R0 K = 2 * K / 5 := canonical_response S hr
  have hI1 : 5 * I1 K = 2 * K * I0 K := by
    have h := (div_eq_iff (I0_pos K).ne').mp (show I1 K / I0 K = _ from hf)
    linarith
  have h0 := In_recurrence 0 K
  have h1 := In_recurrence 1 K
  have h2 := In_recurrence 2 K
  have h3 := In_recurrence 3 K
  norm_num [In_zero, In_one] at h0 h1 h2 h3
  have hI2 : 5 * In 2 K = I0 K := by
    apply mul_left_cancel₀ hk.ne'
    linear_combination 10 * h0 - 2 * hI1
  have hI3 : 5 * K * In 3 K = (2 * K ^ 2 - 4) * I0 K := by
    linear_combination 10 * h1 + K * hI1 - 4 * hI2
  have hI4 : 5 * K ^ 2 * In 4 K = (24 - 11 * K ^ 2) * I0 K := by
    linear_combination 10 * K * h2 + K ^ 2 * hI2 - 6 * hI3
  have hI5 : 5 * K ^ 3 * In 5 K = (2 * K ^ 4 + 84 * K ^ 2 - 192) * I0 K := by
    linear_combination 10 * K ^ 2 * h3 + K ^ 2 * hI3 - 8 * hI4
  have hp : 0 < 2 * K ^ 4 + 84 * K ^ 2 - 192 := by
    apply pos_of_mul_pos_left _ (I0_pos K).le
    rw [← hI5]
    exact mul_pos (by positivity) (In_pos_of_pos 5 hk)
  change 1 < 3 * R0 K ^ 2
  rw [hf]
  by_contra! h
  have hl : 0 ≤ 25 - 12 * K ^ 2 := by nlinarith
  nlinarith only [hp, hl, mul_nonneg hl (sq_nonneg K)]

/-- Same equilibrium value, opposite linear slopes, and a one-sided alignment drive. -/
theorem canonical_fork (S : SubstrateSpec) (hr : S.r_4D = 5) :
    fixedF S S.K_4D = trackingF S.K_4D ∧
    0 < deriv (fixedF S) S.K_4D ∧ deriv trackingF S.K_4D < 0 ∧
    ∀ c ≤ (1 : ℝ), alignedCliffordCLR_U1 S.η 5 c S.K_4D ≤ 0 := by
  have h := same_background S
  refine ⟨h.1.trans h.2.symm, fixed_slope S S.h_K4_pos, ?_, ?_⟩
  · rw [(tracking_slope S.h_K4_pos).deriv]
    exact div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos
      (sub_neg.mpr (canonical_above_turn S hr)) (R0_deriv_pos _ S.h_K4_pos)) (by norm_num)
  · intro c hc
    unfold alignedCliffordCLR_U1
    rw [R_U1_eq_R0, ← canonical_response S hr]
    exact mul_nonpos_of_nonneg_of_nonpos S.h_η_pos.le
      (sub_nonpos.mpr (mul_le_of_le_one_left (R0_pos_of_pos _ S.h_K4_pos).le hc))

/-- The turning point exists at admissible alignment and strictly negative CLR
Jacobian. A zero linear matter response does not make the CLR direction marginal. -/
theorem attainable_turn (S : SubstrateSpec) (hr : S.r_4D = 5) :
    ∃ P c : ℝ, 0 < P ∧ P < S.K_4D ∧ 4 / 5 < c ∧ c < 1 ∧
      3 * R0 P ^ 2 = 1 ∧ deriv trackingF P = 0 ∧
      alignedCliffordCLR_U1 S.η 5 c P = 0 ∧
      deriv (alignedCliffordCLR_U1 S.η 5 c) P < 0 := by
  have h0 : 3 * R0 0 ^ 2 < 1 := by rw [Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.R0_zero]; norm_num
  have h5 := canonical_above_turn S hr
  obtain ⟨P, ⟨hp, hlt⟩, he⟩ := intermediate_value_Ioo S.h_K4_pos.le
    (show ContinuousOn (fun x => 3 * R0 x ^ 2) _ from
      (continuous_const.mul (continuous_R0.pow 2)).continuousOn) (show (1 : ℝ) ∈
      Set.Ioo (3 * R0 0 ^ 2) (3 * R0 S.K_4D ^ 2) from ⟨h0, h5⟩)
  change 3 * R0 P ^ 2 = 1 at he
  have hR := R0_pos_of_pos P hp
  let c := 2 * P / (5 * R0 P)
  have hc : 0 < c := by unfold c; positivity
  have hl : 4 / 5 < c := by
    unfold c
    rw [lt_div_iff₀ (by positivity : 0 < 5 * R0 P)]
    linarith [Foundation.Rung0.SettledLattice.R0_lt_half hp]
  have hu : c < 1 := by
    have h := Foundation.Rung0.SettledLattice.ratio_strictMonoOn (a := P) (b := S.K_4D) hp S.h_K4_pos hlt
    change P / R0 P < S.K_4D / R0 S.K_4D at h
    rw [div_lt_div_iff₀ hR (R0_pos_of_pos _ S.h_K4_pos), canonical_response S hr] at h
    unfold c
    rw [div_lt_iff₀ (by positivity : 0 < 5 * R0 P)]
    apply lt_of_mul_lt_mul_right _ S.h_K4_pos.le
    linarith
  have hz : alignedCliffordCLR_U1 S.η 5 c P = 0 := by
    unfold alignedCliffordCLR_U1 c
    rw [R_U1_eq_R0]
    field_simp
    ring
  have hd := (living_equilibrium_strictly_contractive_u1_su2
      S.h_η_pos (by norm_num : (0 : ℝ) < 5) hc hp).1 hz
  exact ⟨P, c, hp, hlt, hl, hu, he, by rw [(tracking_slope hp).deriv, he]; ring,
    hz, by rw [hd.1.deriv]; exact hd.2⟩

/-- Optional mixed-sector model. Apply the Module 77 bulk average to the
Module 76 large-N response, with P4 = 1/2, r = 7, P5 = cos θ. At θ = 0
the alignment is critical. No coupling of this sector to gravity is assumed. -/
theorem loop_pulse {η K : ℝ} (hK : K ≤ 1) (θ : ℝ) :
    cliffordCLR_GWW η 7 (cHorizBulk (1/2) (Real.cos θ)) K =
      -(η * (1 - Real.cos θ) / 14) * K := by
  unfold cliffordCLR_GWW R_GWW cHorizBulk
  rw [if_pos hK]
  ring

/-- Pointwise solution for a differentiable accumulated pulse D, D' = 1 - cos θ.
When the drive stops the drift vanishes at every reached interior value. -/
theorem pulse_integrator {η K₀ t θ : ℝ} (hη : 0 < η) (hk : 0 < K₀) (hu : K₀ ≤ 1)
    {D : ℝ → ℝ} (hD : 0 ≤ D t) (hD' : HasDerivAt D (1 - Real.cos θ) t) :
    let K := fun s => K₀ * Real.exp (-(η / 14) * D s)
    0 < K t ∧ K t ≤ K₀ ∧
    HasDerivAt K (cliffordCLR_GWW η 7 (cHorizBulk (1/2) (Real.cos θ)) (K t)) t ∧
    cliffordCLR_GWW η 7 (cHorizBulk (1/2) (Real.cos 0)) (K t) = 0 := by
  intro K
  have hle : K t ≤ K₀ :=
    mul_le_of_le_one_right hk.le (Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonpos_of_nonneg (by linarith) hD))
  refine ⟨mul_pos hk (Real.exp_pos _), hle, ?_, ?_⟩
  · rw [loop_pulse (hle.trans hu)]
    unfold K
    convert ((hD'.const_mul (-(η / 14))).exp.const_mul K₀) using 1
    ring
  · rw [loop_pulse (hle.trans hu), Real.cos_zero]
    ring

/-- Reverse Module 34's pressures, set the total energy density to one.
This is a prescribed dimensionless stress profile in the weak static model. -/
def enclosed (s : ℝ) := ∫ r in (0 : ℝ)..s,
  r ^ 2 * tolmanActiveDensity 1 (-bubblePr r) (-bubblePt r) (-bubblePt r)

theorem enclosed_formula (s : ℝ) : enclosed s = s ^ 3 * (1 / 3 - (1 - s ^ 2) ^ 2) := by
  have hbal (r : ℝ) : r * (-bubblePr' r) + 2 * (-bubblePr r - -bubblePt r) = 0 := by
    linarith [bubble_hydrostatic_eq r]
  have hd (r : ℝ) (_ : r ∈ Set.uIcc (0 : ℝ) s) :
      HasDerivAt (fun x => x ^ 3 / 3 + x ^ 3 * -bubblePr x)
        (r ^ 2 * tolmanActiveDensity 1 (-bubblePr r) (-bubblePt r) (-bubblePt r)) r := by
    have hp := spherical_hydrostatic_pressure_trace_hasDerivAt
      (fun x => -bubblePr x) (fun x => -bubblePr' x) (fun x => -bubblePt x)
      r (bubblePr_hasDerivAt r).neg (hbal r)
    convert (((hasDerivAt_pow 3 r).div_const 3).add hp) using 1
    unfold tolmanActiveDensity
    ring
  have hi : Continuous (fun r => r ^ 2 *
      tolmanActiveDensity 1 (-bubblePr r) (-bubblePt r) (-bubblePt r)) := by
    unfold tolmanActiveDensity bubblePr bubblePt
    fun_prop
  unfold enclosed
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hi.intervalIntegrable _ _)]
  unfold bubblePr
  ring

theorem interior_witness :
    (∀ r ∈ Set.Icc (0 : ℝ) 1, satisfiesWEC 1 (-bubblePr r) (-bubblePt r) (-bubblePt r)) ∧
    -bubblePr 1 = 0 ∧ enclosed (1 / 2) = -11 / 384 ∧ enclosed 1 = 1 / 3 := by
  refine ⟨?_, by norm_num [bubblePr], by norm_num [enclosed_formula], by norm_num [enclosed_formula]⟩
  rintro r ⟨hl, hu⟩
  have h : r ^ 2 ≤ 1 := by nlinarith
  unfold satisfiesWEC bubblePr bubblePt
  have hpt : 0 ≤ 1 + -((1 - r ^ 2) * (1 - 3 * r ^ 2)) := by
    nlinarith [mul_nonneg (sq_nonneg r) (sub_nonneg.mpr h)]
  exact ⟨by norm_num, by nlinarith [mul_nonneg (sq_nonneg r) (sub_nonneg.mpr h)], hpt, hpt⟩

/-- Test the shift symmetry of Module 32 at any instant of the living lattice.
J is a linear source. The nonnegative w represents a density mass term.
Uniform shifts are tested with K, J, w held fixed at that instant. -/
def sourced {n : ℕ} (B : ℝ) (K : Fin n → Fin n → ℝ) (J w σ : Fin n → ℝ) :=
  sakharovInducedCoshAction B K σ + ∑ i, (w i * σ i ^ 2 - J i * σ i)

theorem shift_test {n : ℕ} (B : ℝ) (K : Fin n → Fin n → ℝ)
    (J w : Fin n → ℝ) (hw : ∀ i, 0 ≤ w i) :
    (∀ (σ : Fin n → ℝ) (d : ℝ), sourced B K J w (fun i => σ i + d) = sourced B K J w σ)
      ↔ (∀ i, w i = 0) ∧ ∑ i, J i = 0 := by
  have shift := sakharov_conformal_amplitude_graph_identity_and_cosh_action.2.1.2.2.2.2.2.1 n B K
  unfold sourced
  simp_rw [shift, add_right_inj]
  constructor
  · intro h
    have hp := h (fun _ => 0) 1
    have hm := h (fun _ => 0) (-1)
    norm_num [Finset.sum_sub_distrib, Finset.sum_add_distrib] at hp hm
    have hz : ∑ i, w i = 0 := by linarith
    exact ⟨fun i => (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hw j)).mp hz i
      (Finset.mem_univ i), by linarith⟩
  · rintro ⟨hw0, hJ⟩ σ d
    simp [hw0, mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hJ]

open Real (sin cos)

/-- Two orthogonally polarized standing waves between ideal plates.
a and b are the two spatial phases, x and y their time phases.
The sum frequency drives the difference wave number and vice versa. -/
theorem standing_wave_source (a b x y : ℝ) :
    sin a * cos x * cos b * sin y - sin b * cos y * cos a * sin x =
      (sin (a - b) * sin (x + y) - sin (a + b) * sin (x - y)) / 2 := by
  rw [Real.sin_sub, Real.sin_add, Real.sin_add, Real.sin_sub]
  ring

/-- For pump modes n+1 and n, a scalar with Dirichlet wave number q
can satisfy sum-frequency resonance while lying above the wall step in mass.
The finite-wall case needs a separate phase-matching calculation. -/
theorem adjacent_mode_resonance {n : ℕ} {q Δ : ℝ}
    (h₁ : q ^ 2 < Δ) (h₂ : Δ < 4 * (n : ℝ) * (n + 1) * q ^ 2) :
    let mSq := 4 * (n : ℝ) * (n + 1) * q ^ 2
    let ω := (2 * (n : ℝ) + 1) * q
    ω ^ 2 = mSq + q ^ 2 ∧ Δ < mSq ∧ 0 < mSq + Δ - ω ^ 2 := by
  intro mSq ω
  have he : ω ^ 2 = mSq + q ^ 2 := by unfold ω mSq; ring
  exact ⟨he, h₂, by linarith⟩

#print axioms shift_test
#print axioms standing_wave_source
#print axioms adjacent_mode_resonance
#print axioms drive_at_equilibrium
#print axioms same_background
#print axioms canonical_fork
#print axioms least_coupling
#print axioms attainable_turn
#print axioms conformal_gradient_cost
#print axioms wall_gap
#print axioms pulse_integrator
#print axioms interior_witness

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_canonical_fork : NodeMeta :=
  { decl := ``canonical_fork,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: Mod32, Mod34, Mod41, Mod73, Mod77, Mod92; SCOPE: exploratory pre-CB proof audit establishing equilibrium sign indeterminacy", "PROVENANCE: exploratory (BridgeAudit, sha256=23b8da6695a8b178)"],
    title := "BridgeAudit [exploratory] — Fixed vs tracking Jordan F(K) fork produces opposite slopes at identical background",
    paper := "Paper 07H / wayfaring@7f4a3e71c:experiments/physics/bridge_audit/BridgeAudit.lean" }

def node_conformal_gradient_cost : NodeMeta :=
  { decl := ``conformal_gradient_cost,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: Mod32, Mod34; SCOPE: exploratory audit conditional on specified gravitational action", "PROVENANCE: exploratory (BridgeAudit, sha256=23b8da6695a8b178)"],
    title := "BridgeAudit [exploratory] — Einstein-frame conformal gradient energy lower bound u_grad >= 3 a^2 / (8 pi G)",
    paper := "Paper 07H / wayfaring@7f4a3e71c:experiments/physics/bridge_audit/BridgeAudit.lean" }

def node_interior_witness : NodeMeta :=
  { decl := ``interior_witness,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: Mod34; SCOPE: exploratory benchmark connecting Module 34 to CB-015", "PROVENANCE: exploratory (BridgeAudit, sha256=23b8da6695a8b178)"],
    title := "BridgeAudit [exploratory] — WEC-compliant filled tension sphere has negative enclosed active mass at r = 1/2 and positive total mass at r = 1",
    paper := "Paper 07H / wayfaring@7f4a3e71c:experiments/physics/bridge_audit/BridgeAudit.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.BridgeAudit
