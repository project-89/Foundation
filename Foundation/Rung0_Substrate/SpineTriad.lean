/-
Rung 0 (substrate) — THE TRIADIC ORGAN AS AN ENERGY TERM (PROPOSED SPINE LAW A_T).

THE ORGANISM PIECE (experiments/lm_core/nursery_gate_v0/w1/organism_w1.py, `triad_drift`): the binding organ and the
slow store are a three-body term `H_T(w) = −Re Σ_{i∈L} Σ_{j<k∈P} T_ijk conj(w_i) w_j w_k`, whose drift is
`L_i += Σ_{j<k} T_ijk w_j w_k` and `P_j += Σ conj(T) w_i conj(w_k)` (both pair slots). Its docstring says "Declared,
not derived", and no spine law covers it (SpineGauge, SpineStuartLandau: NOT COVERED).

THE LAW (a definition; that a substrate obeys it is empirical), over abstract triads `τ ↦ (i, j, k)` with coefficients
`T_τ`: `triEnergy T tri w = −Re Σ_τ T_τ conj(w_i) w_j w_k`.

WHAT IS PROVEN (kernel-checked; Mathlib):
* `triTerm_line`: along a line `w + t v` one triad's term is a cubic in `t` whose linear coefficient is
  `Re T (conj v_i w_j w_k + conj w_i v_j w_k + conj w_i w_j v_k)`.
* `triEnergy_hasDerivAt_line`: the directional derivative of `triEnergy`.
* `triEnergy_grad_eq_force`: that derivative is `−Σ_u Re(conj(v_u) F_u)`, with
  `F_u = Σ_{τ: i=u} T w_j w_k + Σ_{τ: j=u} conj(T) w_i conj(w_k) + Σ_{τ: k=u} conj(T) w_i conj(w_j)`: the organism's triad
  drift (`triad_drift`: the first sum is `dL`, the other two are `dP`'s two pair slots). THE TRIAD DRIFT IS MINUS THE
  CARTESIAN GRADIENT OF `triEnergy`, so the organ keeps the dynamics a gradient system (the docstring's claim, now a
  theorem).

STATUS: PROPOSED. Admitting `triEnergy` to `spineRootedObjects` is a canon decision owed to Michael; until then the
nodes are flagged `mathematics`.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SpineTriad

open Foundation.Meta

variable {n : ℕ} {ι : Type*} [Fintype ι]

/-- One triad's complex term `T conj(w_i) w_j w_k`. -/
def triTerm (T : ℂ) (wi wj wk : ℂ) : ℂ := T * (starRingEnd ℂ) wi * wj * wk

/-- **A_T.** `−Re Σ_τ T_τ conj(w_i) w_j w_k`. -/
noncomputable def triEnergy (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (w : Fin n → ℂ) : ℝ :=
  -(∑ τ, triTerm (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)).re

/-- The linear coefficient of one triad's term along `v`. -/
def triLin (T : ℂ) (wi wj wk vi vj vk : ℂ) : ℂ :=
  T * ((starRingEnd ℂ) vi * wj * wk + (starRingEnd ℂ) wi * vj * wk + (starRingEnd ℂ) wi * wj * vk)

/-- Along a line a triad's term is a cubic in `t`. -/
theorem triTerm_line (T wi wj wk vi vj vk : ℂ) (t : ℝ) :
    triTerm T (wi + (t : ℂ) * vi) (wj + (t : ℂ) * vj) (wk + (t : ℂ) * vk)
      = triTerm T wi wj wk + (t : ℂ) * triLin T wi wj wk vi vj vk
        + (t : ℂ) ^ 2 * (T * ((starRingEnd ℂ) vi * vj * wk + (starRingEnd ℂ) vi * wj * vk + (starRingEnd ℂ) wi * vj * vk))
        + (t : ℂ) ^ 3 * (T * (starRingEnd ℂ) vi * vj * vk) := by
  unfold triTerm triLin
  rw [map_add, map_mul, Complex.conj_ofReal]
  ring

/-- **THE DIRECTIONAL DERIVATIVE OF A_T.** -/
theorem triEnergy_hasDerivAt_line (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (w v : Fin n → ℂ) :
    HasDerivAt (fun t : ℝ => triEnergy T tri (fun u => w u + (t : ℂ) * v u))
      (-(∑ τ, triLin (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)
          (v (tri τ).1) (v (tri τ).2.1) (v (tri τ).2.2)).re) 0 := by
  set c0 : ℝ := (∑ τ, triTerm (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)).re
  set c1 : ℝ := (∑ τ, triLin (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)
      (v (tri τ).1) (v (tri τ).2.1) (v (tri τ).2.2)).re
  set c2 : ℝ := (∑ τ, T τ * ((starRingEnd ℂ) (v (tri τ).1) * v (tri τ).2.1 * w (tri τ).2.2
      + (starRingEnd ℂ) (v (tri τ).1) * w (tri τ).2.1 * v (tri τ).2.2
      + (starRingEnd ℂ) (w (tri τ).1) * v (tri τ).2.1 * v (tri τ).2.2)).re
  set c3 : ℝ := (∑ τ, T τ * (starRingEnd ℂ) (v (tri τ).1) * v (tri τ).2.1 * v (tri τ).2.2).re
  have hpoly : (fun t : ℝ => triEnergy T tri (fun u => w u + (t : ℂ) * v u))
      = fun t : ℝ => -(c0 + t * c1 + t ^ 2 * c2 + t ^ 3 * c3) := by
    funext t
    unfold triEnergy
    simp only [triTerm_line, Finset.sum_add_distrib, ← Finset.mul_sum]
    simp only [Complex.add_re, Complex.re_ofReal_mul, ← Complex.ofReal_pow]
    simp only [c0, c1, c2, c3, mul_assoc]
  rw [hpoly]
  have h1 : HasDerivAt (fun t : ℝ => t * c1) c1 0 := by simpa using (hasDerivAt_id (0 : ℝ)).mul_const c1
  have h2 : HasDerivAt (fun t : ℝ => t ^ 2 * c2) 0 0 := by simpa using (hasDerivAt_pow 2 (0 : ℝ)).mul_const c2
  have h3 : HasDerivAt (fun t : ℝ => t ^ 3 * c3) 0 0 := by simpa using (hasDerivAt_pow 3 (0 : ℝ)).mul_const c3
  have hs := ((((hasDerivAt_const (0 : ℝ) c0).fun_add h1).fun_add h2).fun_add h3).fun_neg
  convert hs using 1
  simp

/-- The organism's triad force on unit `u`: the `L` slot and the two pair slots of every triad through `u`. -/
noncomputable def triForce (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (w : Fin n → ℂ) (u : Fin n) : ℂ :=
  ∑ τ, ((if (tri τ).1 = u then T τ * w (tri τ).2.1 * w (tri τ).2.2 else 0)
    + (if (tri τ).2.1 = u then (starRingEnd ℂ) (T τ) * w (tri τ).1 * (starRingEnd ℂ) (w (tri τ).2.2) else 0)
    + (if (tri τ).2.2 = u then (starRingEnd ℂ) (T τ) * w (tri τ).1 * (starRingEnd ℂ) (w (tri τ).2.1) else 0))

/-- Per triad, the linear coefficient is the force paired with the direction, slot by slot. -/
theorem triLin_re_eq (T wi wj wk vi vj vk : ℂ) :
    (triLin T wi wj wk vi vj vk).re
      = ((starRingEnd ℂ) vi * (T * wj * wk)).re
        + ((starRingEnd ℂ) vj * ((starRingEnd ℂ) T * wi * (starRingEnd ℂ) wk)).re
        + ((starRingEnd ℂ) vk * ((starRingEnd ℂ) T * wi * (starRingEnd ℂ) wj)).re := by
  unfold triLin
  simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im]
  ring

/-- **THE ORGANISM'S TRIAD DRIFT IS MINUS THE CARTESIAN GRADIENT OF A_T.** Along every direction `v`,
`d/dt triEnergy(w + t v)|₀ = −Σ_u Re(conj(v_u) F_u)` with `F_u` the organism's triad force. -/
theorem triEnergy_grad_eq_force (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (w v : Fin n → ℂ) :
    HasDerivAt (fun t : ℝ => triEnergy T tri (fun u => w u + (t : ℂ) * v u))
      (-∑ u, ((starRingEnd ℂ) (v u) * triForce T tri w u).re) 0 := by
  refine (triEnergy_hasDerivAt_line T tri w v).congr_deriv ?_
  congr 1
  rw [Complex.re_sum]
  simp only [triLin_re_eq]
  unfold triForce
  simp only [Finset.mul_sum, Complex.re_sum, mul_add, Complex.add_re]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun τ _ => ?_)
  simp only [mul_ite, mul_zero, apply_ite Complex.re, Complex.zero_re, Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq, Finset.mem_univ, if_true]

/-! ## Registered nodes (flagged `mathematics` until `triEnergy` is admitted as a spine law) -/

def node_triTerm_line : NodeMeta :=
  { decl := ``triTerm_line, rung := 0, kind := .proven, root := .mathematics,
    title := "Along a line w + t v one triad's term T conj(w_i) w_j w_k is a cubic in t",
    paper := "SpineTriad.lean" }

def node_triEnergy_hasDerivAt_line : NodeMeta :=
  { decl := ``triEnergy_hasDerivAt_line, rung := 0, kind := .proven, root := .mathematics,
    title := "The directional derivative of the triadic energy -Re sum T conj(w_i) w_j w_k",
    paper := "SpineTriad.lean" }

def node_triEnergy_grad_eq_force : NodeMeta :=
  { decl := ``triEnergy_grad_eq_force, rung := 0, kind := .proven, root := .mathematics,
    imports := ["PROPOSED SPINE LAW A_T: admitting triEnergy to spineRootedObjects is a canon decision owed to Michael"],
    title := "THE ORGANISM'S TRIAD DRIFT IS MINUS THE CARTESIAN GRADIENT OF THE TRIADIC ENERGY: the binding organ and the slow store keep the dynamics a gradient system",
    paper := "SpineTriad.lean; w1/organism_w1.py triad_drift; AUDIT TG1" }

end Foundation.Rung0.SpineTriad
