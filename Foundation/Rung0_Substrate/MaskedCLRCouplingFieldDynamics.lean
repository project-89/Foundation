/-
Rung 0 -- finite multi-bond masks built from the existing reciprocal CLR law.

Distinct single-bond cues are orthogonal, so a genuinely nonorthogonal
two-address mechanism needs each address to write more than one bond.  This
file introduces the smallest such actuator: two adjacent reciprocal bonds.
Its field is definitionally obtained by composing the already certified
single-bond CLR Euler operator.  It is not defined as an addressed update;
the represented delta form remains a theorem obligation for each concrete
witness.
-/
import Foundation.Rung0_Substrate.CLRCouplingFieldDynamics
import Foundation.Rung0_Substrate.NonorthogonalAddressedLearning

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace
open CLRCouplingFieldDynamics

namespace MaskedCLRCouplingFieldDynamics

noncomputable section

/-- The Frobenius cue of two adjacent reciprocal bonds `i-j` and `j-k`. -/
def adjacentPairCue {n : ℕ} (i j k : Fin n) :
    EuclideanSpace ℝ (Fin n × Fin n) :=
  reciprocalBondCue i j + reciprocalBondCue j k

/-- One two-bond actuator, definitionally composed from two applications of
the existing scalar CLR field law.  The second bond reads the field produced
by the first application; disjoint concrete bonds therefore keep their own
pre-write scalar values, while a repeated bond would honestly be updated
twice. -/
def selectedAdjacentPairCLREuler {n : ℕ}
    (eta radius step : ℝ) (phase : EuclideanSpace ℝ (Fin n))
    (field : CouplingField n) (i j k : Fin n) : CouplingField n :=
  selectedReciprocalCLREuler eta radius step phase
    (selectedReciprocalCLREuler eta radius step phase field i j) j k

/-- Symmetry survives the composed two-bond CLR actuator. -/
theorem selectedAdjacentPairCLREuler_symmetric {n : ℕ}
    (eta radius step : ℝ) (phase : EuclideanSpace ℝ (Fin n))
    (field : CouplingField n) (i j k : Fin n)
    (hsym : ∀ a b, field a b = field b a) :
    ∀ a b,
      selectedAdjacentPairCLREuler eta radius step phase field i j k a b =
        selectedAdjacentPairCLREuler eta radius step phase field i j k b a := by
  intro a b
  unfold selectedAdjacentPairCLREuler
  exact selectedReciprocalCLREuler_symmetric eta radius step phase
    (selectedReciprocalCLREuler eta radius step phase field i j) j k
    (selectedReciprocalCLREuler_symmetric eta radius step phase field i j hsym)
    a b

end

end MaskedCLRCouplingFieldDynamics
end Foundation.Rung0
