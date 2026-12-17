/-
Continuous storage accounting for one funded link and a two-link allocation.
The added power is defined in the quadratic coupling term, not total energy.
No statement here identifies the value of a choice or certifies a stepper.
-/
import Foundation.Rung0_Substrate.CLR

set_option autoImplicit false
noncomputable section
namespace StandbyPower

open Foundation Foundation.Rung0 Set

def store (b k : ℝ) := b * k ^ 2 / 6

def funded (b c k p : ℝ) := clrDrift (1 / 2) 6 c k + 3 * p / (b * k)

variable {b c k p t D : ℝ} {K E W P : ℝ → ℝ}

/-- The power term adds exactly p to the instantaneous storage rate. -/
theorem storage_deriv (hb : 0 < b) (hk : 0 < K t)
    (flow : HasDerivAt K (funded b c (K t) p) t) :
    HasDerivAt (fun x => store b (K x))
      (p - store b (K t) / 3 + b * K t * c * Bessel.R0 (K t) / 6) t := by
  have h := ((flow.pow 2).const_mul b).div_const 6
  convert h using 1
  norm_num [store, funded, clrDrift]
  field_simp [hb.ne', hk.ne']
  ring

theorem idle_deriv (hb : 0 < b) (hk : 0 < K t)
    (flow : HasDerivAt K (funded b 0 (K t) p) t) :
    HasDerivAt (fun x => store b (K x)) (p - store b (K t) / 3) t := by
  simpa using storage_deriv hb hk flow

/-- W records cumulative external draw. Any schedule maintaining a floor
pays at least its leakage over the whole interval plus net storage change. -/
theorem floor_cost {f : ℝ} (hd : 0 ≤ D) (ce : ContinuousOn E (Icc 0 D))
    (cw : ContinuousOn W (Icc 0 D))
    (he : ∀ x ∈ Ioo 0 D, HasDerivAt E (P x - E x / 3) x)
    (hw : ∀ x ∈ Ioo 0 D, HasDerivAt W (P x) x)
    (floor : ∀ x ∈ Icc 0 D, f ≤ E x) :
    E D - E 0 + D * f / 3 ≤ W D - W 0 := by
  rcases hd.eq_or_lt with h | h
  · subst D
    simp
  obtain ⟨x, hx, slope⟩ := exists_hasDerivAt_eq_slope (fun x => W x - E x)
    (fun x => P x - (P x - E x / 3)) h (cw.sub ce)
    (fun x hx => (hw x hx).sub (he x hx))
  have diff := (div_eq_iff (sub_pos.mpr h).ne').mp slope.symm
  linarith only [diff, mul_le_mul_of_nonneg_left (floor x (Ioo_subset_Icc_self hx)) hd]

/-- At the initial floor no pulsed schedule can beat constant replacement. -/
theorem maintain_cost (hd : 0 ≤ D) (ce : ContinuousOn E (Icc 0 D))
    (cw : ContinuousOn W (Icc 0 D))
    (he : ∀ x ∈ Ioo 0 D, HasDerivAt E (P x - E x / 3) x)
    (hw : ∀ x ∈ Ioo 0 D, HasDerivAt W (P x) x)
    (floor : ∀ x ∈ Icc 0 D, E 0 ≤ E x) :
    D * E 0 / 3 ≤ W D - W 0 := by
  linarith only [floor_cost hd ce cw he hw floor, floor D (right_mem_Icc.mpr hd)]

/-- Constant strength is realized by a funded link at exactly this cost. -/
theorem maintain_attained (hb : 0 < b) (hk : 0 < k) (D : ℝ) :
    (∀ x : ℝ, HasDerivAt (fun _ : ℝ => k) (funded b 0 k (store b k / 3)) x) ∧
    ∃ W : ℝ → ℝ, (∀ x, HasDerivAt W (store b k / 3) x) ∧
      W D - W 0 = D * store b k / 3 := by
  have h : funded b 0 k (store b k / 3) = 0 := by
    have hinj : 3 * (store b k / 3) / (b * k) = k / 6 := by
      apply (div_eq_iff (mul_ne_zero hb.ne' hk.ne')).mpr
      unfold store
      ring
    unfold funded
    rw [hinj]
    unfold clrDrift
    ring
  rw [h]
  exact ⟨fun x => hasDerivAt_const x k, (fun y => y * store b k / 3),
    fun x => by simpa using ((hasDerivAt_id' x).mul_const (store b k)).div_const 3, by ring⟩

def endpoint (e power d : ℝ) := 3 * power + (e - 3 * power) * Real.exp (-d / 3)

/-- Exact endpoint of every idle trajectory with constant power. -/
theorem idle_endpoint (hd : 0 ≤ D) (ce : ContinuousOn E (Icc 0 D))
    (he : ∀ x ∈ Ioo 0 D, HasDerivAt E (p - E x / 3) x) :
    E D = endpoint (E 0) p D := by
  rcases hd.eq_or_lt with h | h
  · subst D
    simp [endpoint]
  let F := fun x : ℝ => (E x - 3 * p) * Real.exp (x / 3)
  have cf : ContinuousOn F (Icc 0 D) :=
    (ce.sub continuousOn_const).mul (Real.continuous_exp.comp (continuous_id.div_const (3 : ℝ))).continuousOn
  have hf : ∀ x ∈ Ioo 0 D, HasDerivAt F 0 x := by
    intro x hx
    have rate := ((he x hx).sub_const (3 * p)).mul (((hasDerivAt_id' x).div_const 3).exp)
    convert rate using 1
    ring
  obtain ⟨_, _, hs⟩ := exists_hasDerivAt_eq_slope F (fun _ => 0) h cf hf
  have eq := (div_eq_iff (sub_pos.mpr h).ne').mp hs.symm
  simp [F] at eq
  unfold endpoint
  rw [neg_div, Real.exp_neg, ← div_eq_mul_inv]
  have res : E D - 3 * p = (E 0 - 3 * p) / Real.exp (D / 3) :=
    (eq_div_iff (Real.exp_pos _).ne').mpr (by linarith only [eq])
  linarith only [res]

def retained (r d : ℝ) := r + (1 - r) * Real.exp (-d / 3)

theorem fractional (e r D : ℝ) : endpoint e (r * e / 3) D = e * retained r D := by
  unfold endpoint retained
  ring

/-- At fixed total constant power, proportional shares maximize the smaller
retained fraction of initial *storage*. This does not optimize full-system scores. -/
theorem optimal_split {a b r u v : ℝ} (ha : 0 < a) (hb : 0 < b) (hd : 0 ≤ D)
    (funds : u + v ≤ r * (a + b) / 3) :
    min (endpoint a u D / a) (endpoint b v D / b) ≤ retained r D ∧
    min (endpoint a (r * a / 3) D / a) (endpoint b (r * b / 3) D / b) = retained r D := by
  have mono (e x y : ℝ) (h : x ≤ y) : endpoint e x D ≤ endpoint e y D := by
    have he : Real.exp (-D / 3) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    unfold endpoint
    linarith only [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr he)]
  have exact_share (e : ℝ) (he : 0 < e) : endpoint e (r * e / 3) D / e = retained r D := by
    rw [fractional, mul_div_cancel_left₀ _ he.ne']
  refine ⟨?_, by rw [exact_share a ha, exact_share b hb, min_self]⟩
  rcases le_or_gt u (r * a / 3) with h | h
  · exact (min_le_left _ _).trans ((div_le_div_of_nonneg_right (mono a _ _ h) ha.le).trans_eq
      (exact_share a ha))
  · have hv : v ≤ r * b / 3 := by linarith only [h, funds]
    exact (min_le_right _ _).trans ((div_le_div_of_nonneg_right (mono b _ _ hv) hb.le).trans_eq
      (exact_share b hb))

end StandbyPower

#print axioms StandbyPower.storage_deriv
#print axioms StandbyPower.idle_deriv
#print axioms StandbyPower.floor_cost
#print axioms StandbyPower.maintain_cost
#print axioms StandbyPower.maintain_attained
#print axioms StandbyPower.idle_endpoint
#print axioms StandbyPower.fractional
#print axioms StandbyPower.optimal_split
