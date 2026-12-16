/-
Failure of first-moment closure at a given time. There is no assumption that
a distribution of phases is at equilibrium. The infinitesimal generator is
the existing local Langevin operator at unit inverse temperature. The last
result is conditional on the weak derivative of a moment and the living
coupling law. No construction or convergence of a stochastic process is used.
-/
import Foundation.Rung0_Substrate.FinitePhaseGridGeneratorConsistency
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

set_option autoImplicit false
noncomputable section
namespace AngularMemory

open Real
open Foundation.Bessel (I0_pos I1_pos hasDerivAt_R0)
open Foundation.Rung0.FinitePhaseGridGeneratorConsistency (localLangevinGenerator)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)

/-- The field is held at its instantaneous value when differentiating in angle. -/
def generator (μ X Y : ℝ) (f : ℝ → ℝ) (θ : ℝ) : ℝ :=
  localLangevinGenerator μ 1
    (deriv (fun a => -(X * cos a + Y * sin a)) θ) (deriv f θ) (deriv (deriv f) θ)

private theorem slope (X Y θ : ℝ) :
    deriv (fun a => -(X * cos a + Y * sin a)) θ = X * sin θ - Y * cos θ := by
  have h : HasDerivAt (fun a => -(X * cos a + Y * sin a))
      (-(X * -sin θ + Y * cos θ)) θ :=
    (((Real.hasDerivAt_cos θ).const_mul X).add ((Real.hasDerivAt_sin θ).const_mul Y)).neg
  rw [h.deriv]
  ring

theorem generator_cos (μ X Y θ : ℝ) :
    generator μ X Y cos θ = μ * (-cos θ + X * sin θ ^ 2 - Y * sin θ * cos θ) := by
  have h : HasDerivAt (fun a => -sin a) (-cos θ) θ := (Real.hasDerivAt_sin θ).neg
  unfold generator localLangevinGenerator
  rw [slope, Real.deriv_cos', h.deriv]
  ring

theorem generator_sin (μ X Y θ : ℝ) :
    generator μ X Y sin θ = μ * (-sin θ - X * sin θ * cos θ + Y * cos θ ^ 2) := by
  unfold generator localLangevinGenerator
  rw [slope, Real.deriv_sin, Real.deriv_cos]
  ring

/-- Equal probability on an antipodal pair. -/
def axis (α : ℝ) (f : ℝ → ℝ) : ℝ := (f α + f (α + π)) / 2

theorem same_first_moments (α : ℝ) : axis α cos = 0 ∧ axis α sin = 0 := by
  simp [axis, Real.cos_add_pi, Real.sin_add_pi]

/-- The mean alignment vector is zero for both axes, but its generator
averages are (0, μY) on the horizontal and (μX, 0) on the vertical. -/
theorem distinct_responses (μ X Y : ℝ) :
    axis 0 (generator μ X Y cos) = 0 ∧
    axis 0 (generator μ X Y sin) = μ * Y ∧
    axis (π / 2) (generator μ X Y cos) = μ * X ∧
    axis (π / 2) (generator μ X Y sin) = 0 := by
  simp [axis, generator_cos, generator_sin, Real.cos_add_pi, Real.sin_add_pi]

/-- Any common prediction given only the field and first moments incurs this
worst-case error on the cosine response. The midpoint attains equality. -/
theorem prediction_floor (μ X Y y : ℝ) :
    |μ * X| / 2 ≤ max |axis 0 (generator μ X Y cos) - y|
      |axis (π / 2) (generator μ X Y cos) - y| := by
  obtain ⟨h₀, _, h₁, _⟩ := distinct_responses μ X Y
  rw [h₀, h₁, zero_sub, abs_neg]
  have h := abs_sub_le (μ * X) y 0
  rw [sub_zero, sub_zero] at h
  linarith [le_max_left |y| |μ * X - y|, le_max_right |y| |μ * X - y|]

theorem midpoint_attains (μ X Y : ℝ) :
    max |axis 0 (generator μ X Y cos) - μ * X / 2|
      |axis (π / 2) (generator μ X Y cos) - μ * X / 2| = |μ * X| / 2 := by
  obtain ⟨h₀, _, h₁, _⟩ := distinct_responses μ X Y
  rw [h₀, h₁, zero_sub, abs_neg, show μ * X - μ * X / 2 = μ * X / 2 by ring,
      max_self, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)]

/-- At a positive coupling the velocity derivative gap is positive if μ, η, X > 0. -/
theorem gap_positive {η K μ X : ℝ} (hη : 0 < η) (hK : 0 < K) (hμ : 0 < μ)
    (hX : 0 < X) : 0 < η * R_U1 K * (μ * X) := by
  rw [R_U1_eq_R0]
  exact mul_pos (mul_pos hη (div_pos (I1_pos K hK) (I0_pos K))) (mul_pos hμ hX)

/-- Compare two preparations on a cosine edge. At time zero the strength and
its living velocity agree. Assuming the forward moment derivatives prescribed
by the generator, the *derivatives* of the living velocities differ. -/
theorem living_velocity_gap {K : ℝ} (hK : 0 < K) (η r μ X Y : ℝ)
    (a b u v : ℝ → ℝ) (ha : a 0 = axis 0 cos) (hb : b 0 = axis (π / 2) cos)
    (hu : u 0 = K) (hv : v 0 = K)
    (da : HasDerivWithinAt a (axis 0 (generator μ X Y cos)) (Set.Ici 0) 0)
    (db : HasDerivWithinAt b (axis (π / 2) (generator μ X Y cos)) (Set.Ici 0) 0)
    (du : HasDerivWithinAt u (alignedCliffordCLR_U1 η r (a 0) K) (Set.Ici 0) 0)
    (dv : HasDerivWithinAt v (alignedCliffordCLR_U1 η r (b 0) K) (Set.Ici 0) 0) :
    alignedCliffordCLR_U1 η r (b 0) (v 0) = alignedCliffordCLR_U1 η r (a 0) (u 0) ∧
    HasDerivWithinAt (fun t =>
      alignedCliffordCLR_U1 η r (b t) (v t) - alignedCliffordCLR_U1 η r (a t) (u t))
      (η * R_U1 K * (μ * X)) (Set.Ici 0) 0 := by
  rw [(same_first_moments 0).1] at ha
  rw [(same_first_moments (π / 2)).1] at hb
  refine ⟨by rw [ha, hb, hu, hv], ?_⟩
  have h := hasDerivAt_R0 K hK.ne'
  have u' := h.comp_hasDerivWithinAt_of_eq 0 du hu.symm
  have v' := h.comp_hasDerivWithinAt_of_eq 0 dv hv.symm
  have A := (((da.mul u').sub ((du.const_mul 2).div_const r)).const_mul η)
  have B := (((db.mul v').sub ((dv.const_mul 2).div_const r)).const_mul η)
  obtain ⟨h₀, _, h₁, _⟩ := distinct_responses μ X Y
  simp only [alignedCliffordCLR_U1, R_U1_eq_R0]
  convert B.sub A using 1
  simp only [Function.comp_apply, ha, hb, hu, hv, h₀, h₁]
  ring

#print axioms generator_cos
#print axioms generator_sin
#print axioms same_first_moments
#print axioms distinct_responses
#print axioms prediction_floor
#print axioms midpoint_attains
#print axioms gap_positive
#print axioms living_velocity_gap

end AngularMemory
