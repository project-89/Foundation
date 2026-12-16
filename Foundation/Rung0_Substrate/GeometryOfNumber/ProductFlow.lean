import Foundation.Rung0_Substrate.GeometryOfNumber.ProductEnergy
import Foundation.Rung0_Substrate.GeometryOfNumber.Impulse

/-!
# Directional derivatives on the shared phase table

Use a real lift for differentiation. Each occurrence contributes separately,
even if the row contains fewer than three distinct indices. A table is fixed
during this calculation. Its phases and weights can both move.
-/

namespace Foundation.GeometryOfNumber

open Matrix Foundation.Rung0.SpineTriad Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.ReinforcementGeometry (phasor)
open scoped ComplexConjugate

noncomputable section
variable {n m : ℕ}

def incidence (T : Rows n m) : Matrix (Fin m) (Fin n) ℝ :=
  Matrix.of fun e i =>
    ((if i = (T e).2.1 then 1 else 0) + (if i = (T e).2.2 then 1 else 0)) -
    (if i = (T e).1 then 1 else 0)

theorem incidence_apply (T : Rows n m) (x : Fin n → ℝ) (e : Fin m) :
    (incidence T *ᵥ x) e = x (T e).2.1 + x (T e).2.2 - x (T e).1 := by
  simp [incidence, mulVec, dotProduct, sub_mul, add_mul, ite_mul,
    Finset.sum_sub_distrib, Finset.sum_add_distrib]

theorem rowScore_cos (T : Rows n m) (x : Fin n → ℝ) (e : Fin m) :
    rowScore T (phasor ∘ x) e = Real.cos ((incidence T *ᵥ x) e) := by
  rw [incidence_apply, rowScore, Function.comp_apply, Function.comp_apply,
    Function.comp_apply, product_phase, Foundation.Rung0.bondArg, ← Real.cos_neg]
  congr 1
  ring

/-- This is the gradient of the negative agreement (the energy).
The autonomous phase velocity is its negative. -/
def productGrad (T : Rows n m) (x : Fin n → ℝ) (k : Fin m → ℝ) : Fin n → ℝ :=
  (incidence T)ᵀ *ᵥ fun e => k e * Real.sin ((incidence T *ᵥ x) e)

/-- The same signed row corrections as in the impulse lemma, now for an
actual phase update of any size. No claim of finite-step ascent is needed. -/
theorem additive_step (T : Rows n m) (x v : Fin n → ℝ) (k : Fin m → ℝ) (s : ℝ)
    (hv : incidence T *ᵥ v = 0) :
    v ⬝ᵥ (x - s • productGrad T x k) = v ⬝ᵥ x := by
  rw [productGrad, ← Matrix.mulVec_smul]
  exact impulse_invariant _ _ _ _ hv

/-- The real direction v at a shared site gives the tangent i v exp(i x).
Keeping the first operand fixed here would omit the middle term of triLin. -/
def velocity (x v : ℝ) : ℂ := Complex.I * v * phasor x

private theorem row_linear (x y z u v w k : ℝ) :
    (triLin k (phasor z) (phasor x) (phasor y)
      (velocity z w) (velocity x u) (velocity y v)).re =
    -(k * Real.sin (x+y-z) * (u+v-w)) := by
  have hp : conj (phasor z) * phasor x * phasor y = phasor (x+y-z) := by
    unfold phasor
    rw [← Complex.exp_conj, ← Complex.exp_add, ← Complex.exp_add]
    simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, Complex.ofReal_sub,
      Complex.ofReal_add]
    congr 1
    ring
  have h : triLin k (phasor z) (phasor x) (phasor y)
      (velocity z w) (velocity x u) (velocity y v) =
      (↑(k * (u+v-w)) : ℂ) * (Complex.I * phasor (x+y-z)) := by
    rw [← hp]
    simp only [triLin, velocity, map_mul, Complex.conj_I, Complex.conj_ofReal,
      Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_add]
    ring
  rw [h, Complex.re_ofReal_mul, Complex.mul_re, Complex.I_re, Complex.I_im,
    phasor, Complex.exp_ofReal_mul_I_im]
  ring

/-- Project the *actual* Cartesian triad force. Testing against every v
identifies the full vector, including a doubled square and cancelling roles. -/
theorem triForce_phase (T : Rows n m) (x v : Fin n → ℝ) (k : Fin m → ℝ) :
    (∑ i, (conj (velocity (x i) (v i)) *
      triForce (fun e => ↑(k e)) T (phasor ∘ x) i).re) = -(v ⬝ᵥ productGrad T x k) := by
  let V := fun i => velocity (x i) (v i)
  let K := fun e => (k e : ℂ)
  have h := (triEnergy_grad_eq_force K T (phasor ∘ x) V).unique
    (triEnergy_hasDerivAt_line K T (phasor ∘ x) V)
  rw [neg_inj, Complex.re_sum] at h
  rw [h, productGrad, dotProduct_mulVec, vecMul_transpose, dotProduct,
    ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  simp only [V, K, Function.comp_apply, row_linear, incidence_apply]
  ring

/-- The signed incidence gradient agrees with the triad energy derivative
along a Cartesian tangent line. Only the derivative at zero is asserted. -/
theorem triEnergy_phase_gradient (T : Rows n m) (x v : Fin n → ℝ) (k : Fin m → ℝ) :
    HasDerivAt (fun s : ℝ => triEnergy (fun e => ↑(k e)) T
      (fun i => phasor (x i) + s * velocity (x i) (v i)))
      (v ⬝ᵥ productGrad T x k) 0 := by
  have h := triEnergy_grad_eq_force (fun e => ↑(k e)) T (phasor ∘ x)
    (fun i => velocity (x i) (v i))
  rw [triForce_phase, neg_neg] at h
  exact h

/-- Pay once per row at its full physical k, never twice at the two
directed half-weights of a polar representation. -/
def tableCapital (T : Rows n m) (r : ℝ) (x : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  -triEnergy (fun e => ↑(k e)) T (phasor ∘ x) - ∑ e, clrCost r (k e)

theorem tableCapital_eq_sum (T : Rows n m) (r : ℝ) (x : Fin n → ℝ) (k : Fin m → ℝ) :
    tableCapital T r x k =
      ∑ e, (k e * Real.cos ((incidence T *ᵥ x) e) - clrCost r (k e)) := by
  simp only [tableCapital, triEnergy_eq_product, neg_neg, rowScore_cos,
    Finset.sum_sub_distrib]

/-- Pull back the reference pairwise capital, with one composite angle per
row. No pairwise flow on these artificial endpoints is assumed. -/
theorem tableCapital_eq_freeCapital (T : Rows n m) (r : ℝ) (x : Fin n → ℝ) (k : Fin m → ℝ) :
    tableCapital T r x k =
      ∑ e, freeCapital productGraph r ![x (T e).2.1 + x (T e).2.2, x (T e).1]
        (fun _ => k e) := by
  simp only [tableCapital, triEnergy_eq_product, neg_neg, product_freeCapital,
    Finset.sum_sub_distrib, rowScore, Function.comp_apply]

/-- Chain rule with arbitrary phase and coupling velocities. The phase term
retains external work if v includes a drive. -/
theorem tableCapital_derivative (T : Rows n m) (r : ℝ) (x : ℝ → Fin n → ℝ)
    (k : ℝ → Fin m → ℝ) (t : ℝ) (v : Fin n → ℝ) (q : Fin m → ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hx : ∀ i, HasDerivAt (fun s => x s i) (v i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (q e) t) :
    HasDerivAt (fun s => tableCapital T r (x s) (k s))
      (-(v ⬝ᵥ productGrad T (x t) (k t)) +
        ∑ e, q e * (Real.cos ((incidence T *ᵥ x t) e) - clrCostSlope r (k t e))) t := by
  have term (e : Fin m) : HasDerivAt
      (fun s => k s e * Real.cos ((incidence T *ᵥ x s) e) - clrCost r (k s e))
      (-((incidence T *ᵥ v) e * (k t e * Real.sin ((incidence T *ᵥ x t) e))) +
        q e * (Real.cos ((incidence T *ᵥ x t) e) - clrCostSlope r (k t e))) t := by
    have hd : HasDerivAt (fun s => (incidence T *ᵥ x s) e) ((incidence T *ᵥ v) e) t := by
      simp only [incidence_apply]
      exact ((hx _).add (hx _)).sub (hx _)
    have hc := (Real.hasDerivAt_cos ((incidence T *ᵥ x t) e)).comp t hd
    have hu := (clrCost_hasDerivAt r (k t e) (hpos e)).comp t (hk e)
    refine (((hk e).mul hc).sub hu).congr_deriv ?_
    simp only [Function.comp_apply]
    ring
  simp only [tableCapital_eq_sum]
  rw [productGrad, dotProduct_mulVec, vecMul_transpose, dotProduct,
    ← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
  convert HasDerivAt.sum (u := Finset.univ) (fun e _ => term e) using 1
  funext s
  simp only [Finset.sum_apply]

end
end Foundation.GeometryOfNumber
