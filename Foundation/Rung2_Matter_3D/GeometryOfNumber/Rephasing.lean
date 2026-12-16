import Foundation.Rung0_Substrate.GeometryOfNumber.Triangle
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

/-! Symmetries of the local contribution for an arbitrary common cost.
The actual CLR cost and its derivative are treated separately. -/

namespace Foundation.GeometryOfNumber

open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

/-- Using the same coupling, coordination, rate and maintenance function,
the local free contribution and alignment-driven coupling drift agree. -/
theorem productBond_drift_rephase (a b c x y z : ℂ) (hm : x * y = z)
    (hu : star z * z = 1) (η r K : ℝ) (U : ℝ → ℝ) :
    let old := productBond a b c
    let alt := productBond (x * a) (y * b) (z * c)
    K * alt - U K = K * old - U K ∧
    alignedCliffordCLR_U1 η r alt K = alignedCliffordCLR_U1 η r old K := by
  simp only [productBond_rephase a b c x y z hm hu, and_self]

/-- The whole landscape agrees under the nontrivial rotation pattern,
including on arbitrary unsolved configurations. -/
theorem triangle_rephase (s : Fin 3 → ℂ) (i j : Fin 3) (η r K : ℝ) (U : ℝ → ℝ) :
    let y := fun a => phase turn a * s a
    let old := productBond (s i) (s j) (s (i + j))
    let alt := productBond (y i) (y j) (y (i + j))
    K * alt - U K = K * old - U K ∧
    alignedCliffordCLR_U1 η r alt K = alignedCliffordCLR_U1 η r old K := by
  exact productBond_drift_rephase _ _ _ _ _ _ (phase_product turn_conditions.1 i j)
    (phase_unit turn_conditions.2.1 (i+j)) η r K U

end Foundation.GeometryOfNumber
