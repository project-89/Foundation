import Foundation.Rung0_Substrate.GeometryOfNumber.ProductFlow
import Foundation.Rung2_Matter_3D.GeometryOfNumber.Rephasing

/-!
# The alignment-dependent law on arithmetic products

This is a local, continuous balance on fixed support. It uses the actual
state-dependent alignment, even away from a solution of the table.
-/

namespace Foundation.GeometryOfNumber

open Matrix Foundation.Rung0 Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.ReinforcementGeometry (phasor)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

noncomputable section
variable {n m : ℕ}

/-- The signed row angle enters the spine with maintenance coefficient 1/r.
No requirement of perfect alignment is used. -/
theorem product_clr (T : Rows n m) (x : Fin n → ℝ) (e : Fin m) (η r k : ℝ) :
    alignedCliffordCLR_U1 η r (rowScore T (phasor ∘ x) e) k =
      Spine.clr η (1/r) ((incidence T *ᵥ x) e) k := by
  rw [alignedCliffordCLR_U1_eq_clrDrift, rowScore_cos, Spine.clr_eq_clrDrift, one_div,
    one_div, inv_inv]

/-- For the arithmetic cycle, perfect agreement gives the zero-mismatch
law. It does not imply zero coupling drift. -/
theorem cycle_clr {u : ℂ} (hc : u ^ 3 = 1) (hu : star u * u = 1)
    (i j : Fin 3) (η r k : ℝ) :
    alignedCliffordCLR_U1 η r (productBond (phase u i) (phase u j) (phase u (i+j))) k =
      Spine.clr η (1/r) 0 k := by
  rw [cycle_bond_perfect hc hu]
  exact (alignedCliffordCLR_U1_one_eq η r k).2

/-- The whole rotated triangle has the same coupling update as the
unrotated table, using the live law for the latter. -/
theorem triangle_clr (s : Fin 3 → ℂ) (i j : Fin 3) (η r k : ℝ) :
    alignedCliffordCLR_U1 η r
      (productBond (phase turn i * s i) (phase turn j * s j)
        (phase turn (i+j) * s (i+j))) k =
      clrDrift η r (productBond (s i) (s j) (s (i+j))) k :=
  (triangle_rephase s i j η r k (clrCost r)).2.trans
    (alignedCliffordCLR_U1_eq_clrDrift _ _ _ _)

/-- Both roles of a repeated factor appear in the phase gradient. The
positive-strength condition is local in time, not an existence theorem. -/
theorem product_ascent (T : Rows n m) (η r : ℝ) (hr : 0 < r)
    (x : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-productGrad T (x t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (alignedCliffordCLR_U1 η r (rowScore T (phasor ∘ x t) e) (k t e)) t) :
    HasDerivAt (fun s => tableCapital T r (x s) (k s))
      (∑ i, productGrad T (x t) (k t) i ^ 2 +
        ∑ e, clrMobility η (k t e) *
          (Real.cos ((incidence T *ᵥ x t) e) - clrCostSlope r (k t e)) ^ 2) t := by
  refine (tableCapital_derivative T r x k t _ _ hpos hx hk).congr_deriv ?_
  congr 1
  · rw [dotProduct, ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  · refine Finset.sum_congr rfl fun e _ => ?_
    rw [product_clr, Spine.clr_eq_clrDrift, one_div, one_div, inv_inv,
      clrDrift_eq_mobility_form _ _ _ _ (hpos e) hr.ne']
    ring

/-- Nonnegative learning rate is needed for the sign, not the identity.
The zero-rate case is the frozen-bond control. -/
theorem product_ascent_nonneg (T : Rows n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (x : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-productGrad T (x t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (alignedCliffordCLR_U1 η r (rowScore T (phasor ∘ x t) e) (k t e)) t) :
    0 ≤ deriv (fun s => tableCapital T r (x s) (k s)) t := by
  rw [(product_ascent T η r hr x k t hpos hx hk).deriv]
  exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (Finset.sum_nonneg fun e _ =>
      mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _))

end
end Foundation.GeometryOfNumber
