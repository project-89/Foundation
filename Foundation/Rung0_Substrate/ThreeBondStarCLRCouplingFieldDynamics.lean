/-
Rung 0 -- three-bond star masks built from the certified reciprocal CLR law.

The operator below is only a finite composition of three existing scalar CLR
Euler writes.  It introduces no addressed-update premise.  Concrete witnesses
must still prove that the resulting whole coupling field has the desired
represented delta form.
-/
import Foundation.Rung0_Substrate.MaskedCLRCouplingFieldDynamics

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace
open CLRCouplingFieldDynamics

namespace ThreeBondStarCLRCouplingFieldDynamics

noncomputable section

/-- Frobenius cue for three reciprocal bonds incident on one center. -/
def threeBondStarCue {n : ℕ} (center a b c : Fin n) :
    EuclideanSpace ℝ (Fin n × Fin n) :=
  reciprocalBondCue center a + reciprocalBondCue center b +
    reciprocalBondCue center c

/-- Three-bond actuator, definitionally composed from scalar reciprocal CLR. -/
def selectedThreeBondStarCLREuler {n : ℕ}
    (eta radius step : ℝ) (phase : EuclideanSpace ℝ (Fin n))
    (field : CouplingField n) (center a b c : Fin n) : CouplingField n :=
  selectedReciprocalCLREuler eta radius step phase
    (selectedReciprocalCLREuler eta radius step phase
      (selectedReciprocalCLREuler eta radius step phase field center a)
      center b)
    center c

theorem selectedThreeBondStarCLREuler_symmetric {n : ℕ}
    (eta radius step : ℝ) (phase : EuclideanSpace ℝ (Fin n))
    (field : CouplingField n) (center a b c : Fin n)
    (hsym : ∀ i j, field i j = field j i) :
    ∀ i j,
      selectedThreeBondStarCLREuler eta radius step phase field center a b c i j =
        selectedThreeBondStarCLREuler eta radius step phase field center a b c j i := by
  intro i j
  unfold selectedThreeBondStarCLREuler
  exact selectedReciprocalCLREuler_symmetric eta radius step phase
    (selectedReciprocalCLREuler eta radius step phase
      (selectedReciprocalCLREuler eta radius step phase field center a)
      center b)
    center c
    (selectedReciprocalCLREuler_symmetric eta radius step phase
      (selectedReciprocalCLREuler eta radius step phase field center a)
      center b
      (selectedReciprocalCLREuler_symmetric eta radius step phase field center a hsym))
    i j

end

end ThreeBondStarCLRCouplingFieldDynamics
end Foundation.Rung0
