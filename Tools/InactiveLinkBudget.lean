/-
Exploratory continuous-time budget for one link. The two windows can have
different alignments and one-sided behavior at the join. K must be positive
and continuous on both closed windows and follow CLR on their interiors.
This gives no bound on coherence capital, seating, or a numerical update.
-/
import Foundation.Rung0_Substrate.SettledLattice

set_option autoImplicit false
noncomputable section
namespace InactiveLinkBudget

open Foundation Foundation.Rung0 Set

def rate (c k : ℝ) := clrDrift (1 / 2) 6 c k

theorem rate_eq (c k : ℝ) :
    rate c k = (1 / 2) * (c * Bessel.R0 k - k / 3) := by
  unfold rate clrDrift
  ring

theorem idle_rate (k : ℝ) : rate 0 k = -k / 6 := by
  rw [rate_eq]
  ring

/-- The bound is strict even for perfect alignment. -/
theorem growth_limit {k c : ℝ} (hk : 0 < k) (hc : c ≤ 1) : rate c k < k / 12 := by
  have hr := JointCoherenceConvergence.R0_pos_of_pos k hk
  have h := mul_le_of_le_one_left hr.le hc
  rw [rate_eq]
  linarith only [h, SettledLattice.R0_lt_half hk]

structure Window (K c : ℝ → ℝ) (l r : ℝ) : Prop where
  cont : ContinuousOn K (Icc l r)
  pos : ∀ t ∈ Icc l r, 0 < K t
  flow : ∀ t ∈ Ioo l r, HasDerivAt K (rate (c t) (K t)) t

variable {K c : ℝ → ℝ} {l r a b T : ℝ}

/-- An interior logarithmic rate realizes the average on a nonempty window. -/
theorem log_rate (w : Window K c l r) (hlt : l < r) :
    ∃ t ∈ Ioo l r, rate (c t) (K t) / K t =
      (Real.log (K r) - Real.log (K l)) / (r - l) := by
  exact exists_hasDerivAt_eq_slope (fun t => Real.log (K t))
    (fun t => rate (c t) (K t) / K t) hlt
    (w.cont.log fun t ht => (w.pos t ht).ne')
    (fun t ht => (w.flow t ht).log (w.pos t (Ioo_subset_Icc_self ht)).ne')

theorem idle_loss (w : Window K (fun _ => 0) l r) (hlr : l ≤ r) :
    Real.log (K r) - Real.log (K l) = -(r - l) / 6 := by
  rcases hlr.eq_or_lt with h | h
  · subst r
    simp
  obtain ⟨t, ht, slope⟩ := log_rate w h
  have kp := w.pos t (Ioo_subset_Icc_self ht)
  have heq : rate 0 (K t) / K t = -1 / 6 := by
    rw [idle_rate, div_eq_iff kp.ne']
    ring
  have avg := (div_eq_iff (sub_pos.mpr h).ne').mp (slope.symm.trans heq)
  linarith only [avg]

theorem active_gain (w : Window K c l r) (hlr : l < r)
    (hc : ∀ t ∈ Ioo l r, c t ≤ 1) :
    Real.log (K r) - Real.log (K l) < (r - l) / 12 := by
  obtain ⟨t, ht, slope⟩ := log_rate w hlr
  have kp := w.pos t (Ioo_subset_Icc_self ht)
  have h : rate (c t) (K t) / K t < 1 / 12 :=
    (div_lt_iff₀ kp).mpr (by linarith only [growth_limit kp (hc t ht)])
  rw [slope, div_lt_iff₀ (sub_pos.mpr hlr)] at h
  linarith only [h]

/-- The duration after reactivation is at most b. It may be zero. -/
theorem budget (idle : Window K (fun _ => 0) 0 a) (active : Window K c a T)
    (ha : 0 ≤ a) (ht : a ≤ T) (hb : T - a ≤ b) (hc : ∀ t ∈ Ioo a T, c t ≤ 1) :
    K T ≤ K 0 * Real.exp (-a / 6 + b / 12) := by
  have hi := idle_loss idle ha
  have hg : Real.log (K T) - Real.log (K a) ≤ (T - a) / 12 := by
    rcases ht.eq_or_lt with h | h
    · subst T
      simp
    exact (active_gain active h hc).le
  have h : Real.log (K T) ≤ Real.log (K 0) + (-a / 6 + b / 12) := by
    linarith only [hi, hg, hb]
  have exp := Real.exp_le_exp.mpr h
  rw [Real.exp_log (active.pos T (right_mem_Icc.mpr ht)), Real.exp_add,
      Real.exp_log (idle.pos 0 (left_mem_Icc.mpr ha))] at exp
  exact exp

/-- Even twice the idle duration cannot yield a net increase. -/
theorem no_surplus (idle : Window K (fun _ => 0) 0 a) (active : Window K c a T)
    (ha : 0 ≤ a) (ht : a ≤ T) (hb : T - a ≤ b) (hc : ∀ t ∈ Ioo a T, c t ≤ 1)
    (short : b ≤ 2 * a) : K T ≤ K 0 := by
  refine (budget idle active ha ht hb hc).trans ?_
  exact mul_le_of_le_one_right (idle.pos 0 (left_mem_Icc.mpr ha)).le
    (Real.exp_le_one_iff.mpr (by linarith only [short]))

/-- When the idle period is positive, equality is impossible too. -/
theorem strict_loss (idle : Window K (fun _ => 0) 0 a) (active : Window K c a T)
    (ha : 0 < a) (ht : a ≤ T) (hc : ∀ t ∈ Ioo a T, c t ≤ 1)
    (short : T - a ≤ 2 * a) : K T < K 0 := by
  have hi := idle_loss idle ha.le
  have h : Real.log (K T) < Real.log (K 0) := by
    rcases ht.eq_or_lt with h | h
    · rw [← h]
      linarith only [hi, ha]
    linarith only [hi, active_gain active h hc, short]
  have exp := Real.exp_lt_exp.mpr h
  rw [Real.exp_log (active.pos T (right_mem_Icc.mpr ht)),
      Real.exp_log (idle.pos 0 (left_mem_Icc.mpr ha.le))] at exp
  exact exp

end InactiveLinkBudget

#print axioms InactiveLinkBudget.rate_eq
#print axioms InactiveLinkBudget.idle_rate
#print axioms InactiveLinkBudget.growth_limit
#print axioms InactiveLinkBudget.log_rate
#print axioms InactiveLinkBudget.idle_loss
#print axioms InactiveLinkBudget.active_gain
#print axioms InactiveLinkBudget.budget
#print axioms InactiveLinkBudget.no_surplus
#print axioms InactiveLinkBudget.strict_loss
