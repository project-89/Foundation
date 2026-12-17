/-
Two positive links competing for a unit contact budget under a continuously
funded alignment law. Time-dependent gates are allowed wherever the stated
derivatives exist. The product does not represent total coherence or utility.
No statement concerns numerical integration or a discontinuous external reset.
-/
import Foundation.Rung0_Substrate.SettledLattice

set_option autoImplicit false
noncomputable section
namespace SharedContact

open Foundation Foundation.Rung0 Set

def energy (b k : ℝ) := b * k ^ 2 / 6

def rate (b c k p : ℝ) := clrDrift (1 / 2) 6 c k + 3 * p / (b * k)

variable {b d k l c h g j p q T f : ℝ}

theorem log_rate (hb : 0 < b) (hk : 0 < k) (c p : ℝ) :
    rate b c k p / k = c * (Bessel.R0 k / k) / 2 - 1 / 6 + p / (2 * energy b k) := by
  unfold rate clrDrift energy
  field_simp [hb.ne', hk.ne']
  ring

/-- The larger normalized response is still strictly below a half. Taking
this common bound keeps strictness even if a gate is closed. -/
theorem shared_response (hk : 0 < k) (hl : 0 < l)
    (hg : 0 ≤ g) (hj : 0 ≤ j) (hc : c ≤ g) (hh : h ≤ j) (hs : g + j ≤ 1) :
    c * (Bessel.R0 k / k) + h * (Bessel.R0 l / l) < 1 / 2 := by
  let m := max (Bessel.R0 k / k) (Bessel.R0 l / l)
  have a := (div_pos (JointCoherenceConvergence.R0_pos_of_pos k hk) hk).le
  have b' := (div_pos (JointCoherenceConvergence.R0_pos_of_pos l hl) hl).le
  have hm : m < 1 / 2 := max_lt
    ((div_lt_iff₀ hk).mpr (by linarith only [SettledLattice.R0_lt_half hk]))
    ((div_lt_iff₀ hl).mpr (by linarith only [SettledLattice.R0_lt_half hl]))
  calc
    _ ≤ g * m + j * m := add_le_add (mul_le_mul hc (le_max_left _ _) a hg)
      (mul_le_mul hh (le_max_right _ _) b' hj)
    _ = (g + j) * m := (add_mul _ _ _).symm
    _ ≤ m := mul_le_of_le_one_left (a.trans (le_max_left _ _)) hs
    _ < _ := hm

theorem pair_rate (hb : 0 < b) (hd : 0 < d) (hk : 0 < k) (hl : 0 < l)
    (hg : 0 ≤ g) (hj : 0 ≤ j) (hc : c ≤ g) (hh : h ≤ j) (hs : g + j ≤ 1) (p q : ℝ) :
    rate b c k p / k + rate d h l q / l <
      -1 / 12 + p / (2 * energy b k) + q / (2 * energy d l) := by
  rw [log_rate hb hk, log_rate hd hl]
  linarith only [shared_response hk hl hg hj hc hh hs]

structure Link (b T : ℝ) (K C G P : ℝ → ℝ) : Prop where
  weight : 0 < b
  cont : ContinuousOn K (Icc 0 T)
  pos : ∀ x ∈ Icc 0 T, 0 < K x
  gate : ∀ x ∈ Ioo 0 T, 0 ≤ G x
  align : ∀ x ∈ Ioo 0 T, C x ≤ G x
  flow : ∀ x ∈ Ioo 0 T, HasDerivAt K (rate b (C x) (K x) (P x)) x

variable {K L C H G J P Q A : ℝ → ℝ}

/-- A differentiable upper account A can pay the two normalized power rates.
The mean value theorem also applies if the shared contact moves over time. -/
theorem endpoint (ht : 0 < T) (u : Link b T K C G P) (v : Link d T L H J Q)
    (share : ∀ x ∈ Ioo 0 T, G x + J x ≤ 1)
    (ca : ContinuousOn A (Icc 0 T)) {R : ℝ → ℝ}
    (da : ∀ x ∈ Ioo 0 T, HasDerivAt A (R x) x)
    (cover : ∀ x ∈ Ioo 0 T, P x / (2 * energy b (K x)) + Q x / (2 * energy d (L x)) ≤ R x) :
    Real.log (K T * L T) - Real.log (K 0 * L 0) < A T - A 0 - T / 12 := by
  let F := fun x => Real.log (K x) + Real.log (L x) - A x
  let r := fun x => rate b (C x) (K x) (P x) / K x + rate d (H x) (L x) (Q x) / L x - R x
  have continuous : ContinuousOn F (Icc 0 T) :=
    ((u.cont.log (fun x hx => (u.pos x hx).ne')).add
      (v.cont.log (fun x hx => (v.pos x hx).ne'))).sub ca
  have deriv : ∀ x ∈ Ioo 0 T, HasDerivAt F (r x) x := by
    intro x hx
    have h' := Ioo_subset_Icc_self hx
    exact (((u.flow x hx).log (u.pos x h').ne').add
      ((v.flow x hx).log (v.pos x h').ne')).sub (da x hx)
  obtain ⟨x, hx, slope⟩ := exists_hasDerivAt_eq_slope F r ht continuous deriv
  have h' := Ioo_subset_Icc_self hx
  have bound : r x < -1 / 12 := by
    unfold r
    linarith only [pair_rate u.weight v.weight (u.pos x h') (v.pos x h')
      (u.gate x hx) (v.gate x hx) (u.align x hx) (v.align x hx) (share x hx) (P x) (Q x),
      cover x hx]
  rw [slope, div_lt_iff₀ (sub_pos.mpr ht)] at bound
  have t1 : T ∈ Icc 0 T := right_mem_Icc.mpr ht.le
  have t0 : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr ht.le
  rw [Real.log_mul (u.pos T t1).ne' (v.pos T t1).ne', Real.log_mul (u.pos 0 t0).ne' (v.pos 0 t0).ne']
  unfold F at bound
  linarith only [bound]

theorem unfunded (ht : 0 < T) (u : Link b T K C G (fun _ => 0))
    (v : Link d T L H J (fun _ => 0)) (share : ∀ x ∈ Ioo 0 T, G x + J x ≤ 1) :
    K T * L T < K 0 * L 0 * Real.exp (-T / 12) := by
  have s := endpoint (A := fun _ => 0) (R := fun _ => 0) ht u v share continuousOn_const
    (fun x _ => hasDerivAt_const x 0) (by simp)
  have t1 : T ∈ Icc 0 T := right_mem_Icc.mpr ht.le
  have t0 : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr ht.le
  have l : Real.log (K T * L T) < Real.log (K 0 * L 0) + -T / 12 := by linarith only [s]
  have e := Real.exp_lt_exp.mpr l
  rw [Real.exp_log (mul_pos (u.pos T t1) (v.pos T t1)), Real.exp_add,
    Real.exp_log (mul_pos (u.pos 0 t0) (v.pos 0 t0))] at e
  exact e

/-- A sustained positive floor on both storages makes even nondecrease
of the endpoint product require a strictly positive cumulative draw. -/
theorem required_draw {W : ℝ → ℝ} (ht : 0 < T) (hf : 0 < f)
    (u : Link b T K C G P) (v : Link d T L H J Q)
    (share : ∀ x ∈ Ioo 0 T, G x + J x ≤ 1)
    (hp : ∀ x ∈ Ioo 0 T, 0 ≤ P x) (hq : ∀ x ∈ Ioo 0 T, 0 ≤ Q x)
    (floorK : ∀ x ∈ Ioo 0 T, f ≤ energy b (K x))
    (floorL : ∀ x ∈ Ioo 0 T, f ≤ energy d (L x))
    (cw : ContinuousOn W (Icc 0 T)) (dw : ∀ x ∈ Ioo 0 T, HasDerivAt W (P x + Q x) x)
    (maintain : K 0 * L 0 ≤ K T * L T) :
    T * f / 6 < W T - W 0 := by
  have cover : ∀ x ∈ Ioo 0 T, P x / (2 * energy b (K x)) + Q x / (2 * energy d (L x))
      ≤ (P x + Q x) / (2 * f) := by
    intro x hx
    rw [add_div]
    exact add_le_add (div_le_div_of_nonneg_left (hp x hx) (by positivity)
      (mul_le_mul_of_nonneg_left (floorK x hx) (by norm_num)))
      (div_le_div_of_nonneg_left (hq x hx) (by positivity)
      (mul_le_mul_of_nonneg_left (floorL x hx) (by norm_num)))
  have s := endpoint ht u v share (cw.div_const (2 * f))
    (fun x hx => (dw x hx).div_const (2 * f)) cover
  have t0 : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr ht.le
  have h := Real.log_le_log (mul_pos (u.pos 0 t0) (v.pos 0 t0)) maintain
  have h' : T / 12 < (W T - W 0) / (2 * f) := by
    rw [sub_div]
    linarith only [s, h]
  rw [lt_div_iff₀ (by positivity : 0 < 2 * f)] at h'
  linarith only [h']

end SharedContact

#print axioms SharedContact.log_rate
#print axioms SharedContact.shared_response
#print axioms SharedContact.pair_rate
#print axioms SharedContact.endpoint
#print axioms SharedContact.unfunded
#print axioms SharedContact.required_draw
