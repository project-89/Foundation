/-
Time-scale identification for deterministic synchronous updates of lifted phases
and living bonds. Forces and alignments are functions of the old state. The
sampling interval is common and there is no other timed input. Exact inversion
requires observed unwrapped increments and known forces and alignments.
-/
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

set_option autoImplicit false
noncomputable section
namespace LivingClockScale

open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)

def phaseStep (h μ θ F : ℝ) := θ + h * μ * F

def bondStep (h η r c K : ℝ) := K + h * alignedCliffordCLR_U1 η r c K

/-- Changing the duration of a step and inversely scaling both rates preserves
each local update, for arbitrary torque and alignment. -/
theorem rescale (h μ η θ F r c K : ℝ) {a : ℝ} (ha : 0 < a) :
    phaseStep (a*h) (μ/a) θ F = phaseStep h μ θ F ∧
    bondStep (a*h) (η/a) r c K = bondStep h η r c K := by
  have hm (x : ℝ) : a*h*(x/a) = h*x := by field_simp
  unfold phaseStep bondStep alignedCliffordCLR_U1
  rw [hm, ← mul_assoc (a*h) (η/a), hm]
  exact ⟨rfl, by rw [mul_assoc h η]⟩

abbrev State (I E : Type*) := (I → ℝ) × (E → ℝ)

variable {I E : Type*}

def advance (force : State I E → I → ℝ) (align : State I E → E → ℝ)
    (r : E → ℝ) (h : ℝ) (μ : I → ℝ) (η : ℝ) (s : State I E) : State I E :=
  (fun i => phaseStep h (μ i) (s.1 i) (force s i),
   fun e => bondStep h η (r e) (align s e) (s.2 e))

/-- Even a full noise-free history cannot distinguish these absolute time
scales when all phase mobilities and the living learning rate can vary. -/
theorem history_rescale (force : State I E → I → ℝ) (align : State I E → E → ℝ)
    (r : E → ℝ) (h : ℝ) (μ : I → ℝ) (η : ℝ) {a : ℝ} (ha : 0 < a)
    (initial : State I E) (n : ℕ) :
    (advance force align r (a*h) (fun i => μ i/a) (η/a))^[n] initial =
      (advance force align r h μ η)^[n] initial := by
  have heq : advance force align r (a*h) (fun i => μ i/a) (η/a) =
      advance force align r h μ η := by
    funext s
    apply Prod.ext
    · funext i
      exact (rescale h (μ i) η (s.1 i) (force s i) 1 0 0 ha).1
    · funext e
      exact (rescale h 0 η 0 0 (r e) (align s e) (s.2 e) ha).2
  rw [heq]

/-- A changing reference bond and an informative phase determine μ/η
without knowing the common step duration. They need not be incident. -/
theorem relative_mobility {h μ η θ θ' F r c K K' : ℝ}
    (hp : θ' = phaseStep h μ θ F) (hb : K' = bondStep h η r c K)
    (hF : F ≠ 0) (hmoved : K' ≠ K) :
    (θ' - θ) * alignedCliffordCLR_U1 1 r c K / ((K' - K) * F) = μ / η := by
  have hη : η ≠ 0 := by
    intro hzero
    exact hmoved (by simp [hb, bondStep, alignedCliffordCLR_U1, hzero])
  apply (div_eq_div_iff (mul_ne_zero (sub_ne_zero.mpr hmoved) hF) hη).mpr
  rw [hp, hb]
  unfold phaseStep bondStep alignedCliffordCLR_U1
  ring

/-- Least-squares slope through the origin. Only the total squared regressor
must be nonzero, so arbitrary uninformative samples may occur in a window. -/
def slope [Fintype I] (x y : I → ℝ) :=
  (∑ i, x i * y i) / ∑ i, (x i)^2

private theorem exact_slope [Fintype I] (x y : I → ℝ) (b : ℝ)
    (hy : ∀ i, y i = b * x i) (hx : (∑ i, (x i)^2) ≠ 0) :
    slope x y = b := by
  unfold slope
  apply (div_eq_iff hx).mpr
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [hy]; ring

/-- The phase and bond data can use different samples. Each phase sample
must have the same mobility μ, with the same h and η across both records. -/
theorem relative_window [Fintype I] [Fintype E] (h μ η : ℝ) (F dθ : I → ℝ)
    (r c K dK : E → ℝ) (hh : 0 < h) (hη : 0 < η)
    (hp : ∀ i, dθ i = h * μ * F i)
    (hb : ∀ e, dK e = h * alignedCliffordCLR_U1 η (r e) (c e) (K e))
    (hF : (∑ i, (F i)^2) ≠ 0)
    (hg : (∑ e, (alignedCliffordCLR_U1 1 (r e) (c e) (K e))^2) ≠ 0) :
    slope (fun e => alignedCliffordCLR_U1 1 (r e) (c e) (K e)) dK ≠ 0 ∧
      slope F dθ / slope (fun e => alignedCliffordCLR_U1 1 (r e) (c e) (K e)) dK = μ/η := by
  have hs (e : E) : dK e = h * η * alignedCliffordCLR_U1 1 (r e) (c e) (K e) := by
    rw [hb]
    unfold alignedCliffordCLR_U1
    ring
  rw [exact_slope F dθ _ hp hF, exact_slope _ dK _ hs hg]
  exact ⟨(mul_pos hh hη).ne', mul_div_mul_left _ _ hh.ne'⟩

#print axioms rescale
#print axioms history_rescale
#print axioms relative_mobility
#print axioms relative_window
end LivingClockScale
