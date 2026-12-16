/-
Two local geometric tests. The quadratic is an instantaneous model of a backbone
mode x and a side-chain mode y at the current strengths of a living lattice.
It does not replace the CLR updates or assert that a discrete search attains
this optimum. Angles describe a single cone about an unchanged axis. Its area
alone gives no guarantee about empirical precision or structural recovery.
-/
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

set_option autoImplicit false
noncomputable section
namespace JointAccommodation

structure Quadratic where
  a : ℝ
  k : ℝ
  c : ℝ
  f : ℝ
  g : ℝ

namespace Quadratic
variable (q : Quadratic)

/-- x = 0 holds the backbone at its reference position. -/
def energy (x y : ℝ) : ℝ :=
  q.a * x ^ 2 + 2 * q.c * x * y + q.k * y ^ 2 - 2 * q.f * x - 2 * q.g * y

def side (x : ℝ) : ℝ := (q.g - q.c * x) / q.k
def stiffness : ℝ := q.a - q.c ^ 2 / q.k
def residual : ℝ := q.f - q.c * q.side 0

/-- Complete the square in y, then expand the remaining energy around x. -/
theorem gap (hk : 0 < q.k) (x z y : ℝ) :
    q.energy z y - q.energy x (q.side x) =
      q.k * (y - q.side z) ^ 2 + q.stiffness * (z - x) ^ 2 +
        2 * (q.stiffness * x - q.residual) * (z - x) := by
  unfold energy residual stiffness side
  field_simp
  ring

theorem side_optimal (hk : 0 < q.k) (x y : ℝ) :
    q.energy x (q.side x) ≤ q.energy x y := by
  apply sub_nonneg.mp
  rw [q.gap hk x x y, sub_self]
  simpa using mul_nonneg hk.le (sq_nonneg (y - q.side x))

/-- Minimize the reduced parabola on a closed interval. When the radius binds,
r * z ≤ |r| * R ensures that the linear term in the gap stays nonnegative. -/
theorem clipped_step {d r R : ℝ} (hd : 0 < d) (hr : r ≠ 0) (hR : 0 < R) :
    ∃ x : ℝ, |x| ≤ R ∧ x ≠ 0 ∧ ∀ z : ℝ, |z| ≤ R → 0 ≤ (d * x - r) * (z - x) := by
  have ha := abs_pos.mpr hr
  let t := min (1 / d) (R / |r|)
  have ht : 0 < t := lt_min (by positivity) (by positivity)
  have htd : t * d ≤ 1 := (le_div_iff₀ hd).mp (min_le_left _ _)
  refine ⟨t * r, ?_, mul_ne_zero ht.ne' hr, ?_⟩
  · rw [abs_mul, abs_of_pos ht]
    exact (le_div_iff₀ ha).mp (min_le_right _ _)
  intro z hz
  rcases min_choice (1 / d) (R / |r|) with h | h
  · change t = 1 / d at h
    rw [h, ← mul_assoc, mul_one_div_cancel hd.ne', one_mul, sub_self, zero_mul]
  · change t = R / |r| at h
    have bound : r * z ≤ t * (r ^ 2) := by
      calc
        r * z ≤ |r * z| := le_abs_self _
        _ ≤ |r| * R := by rw [abs_mul]; exact mul_le_mul_of_nonneg_left hz ha.le
        _ = t * (r ^ 2) := by rw [h, ← sq_abs r]; field_simp
    rw [show (d * (t * r) - r) * (z - t * r) =
        (t * d - 1) * (r * z - t * r ^ 2) by ring]
    exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr htd) (sub_nonpos.mpr bound)

/-- Positive side stiffness and Schur complement give stability. With residual
force after side relaxation and nonzero coupling, both modes change. Even an
arbitrarily small positive backbone radius permits a strict improvement over
every held-backbone choice, including the best one. -/
theorem joint_improvement (hk : 0 < q.k) (hd : 0 < q.stiffness) (hc : q.c ≠ 0)
    (hr : q.residual ≠ 0) {R : ℝ} (hR : 0 < R) :
    ∃ x : ℝ, |x| ≤ R ∧ x ≠ 0 ∧ q.side x ≠ q.side 0 ∧
      (∀ z y : ℝ, |z| ≤ R → q.energy x (q.side x) ≤ q.energy z y) ∧
      (∀ y : ℝ, q.energy x (q.side x) < q.energy 0 y) := by
  obtain ⟨x, hx, hne, hmin⟩ := clipped_step hd hr hR
  refine ⟨x, hx, hne, ?_, ?_, ?_⟩
  · intro h
    have eq := (div_left_inj' hk.ne').mp h
    exact mul_ne_zero hc hne (by linarith only [eq])
  · intro z y hz
    apply sub_nonneg.mp
    rw [q.gap hk x z y, mul_assoc 2]
    exact add_nonneg (add_nonneg (mul_nonneg hk.le (sq_nonneg _))
      (mul_nonneg hd.le (sq_nonneg _))) (mul_nonneg (by norm_num) (hmin z hz))
  · intro y
    apply sub_pos.mp
    rw [q.gap hk x 0 y, mul_assoc 2]
    exact add_pos_of_pos_of_nonneg
      (add_pos_of_nonneg_of_pos (mul_nonneg hk.le (sq_nonneg _))
        (mul_pos hd (sq_pos_of_ne_zero (sub_ne_zero.mpr hne.symm))))
      (mul_nonneg (by norm_num) (hmin 0 (by simpa using hR.le)))

/-- Even nonzero direct forces and coupling can cancel at the side optimum. -/
theorem coupling_insufficient :
    ∃ p : Quadratic, 0 < p.k ∧ 0 < p.stiffness ∧ p.c ≠ 0 ∧ p.f ≠ 0 ∧ p.g ≠ 0 ∧
      p.residual = 0 ∧ ∀ x y : ℝ, p.energy 0 (p.side 0) ≤ p.energy x y := by
  let p : Quadratic := ⟨2, 1, 1, 1, 1⟩
  refine ⟨p, by norm_num [p], by norm_num [p, stiffness], by norm_num [p],
    by norm_num [p], by norm_num [p], by norm_num [p, residual, side], ?_⟩
  intro x y
  apply sub_nonneg.mp
  rw [p.gap (by norm_num [p]) 0 x y]
  norm_num [p, residual, side, stiffness]
  positivity

end Quadratic

section Displacement
variable {Atom X : Type*} [PseudoMetricSpace X]

/-- A per-slot maximum displacement bound applies to each indexed atom.
The bound accumulates by the triangle inequality in a common frame. -/
theorem net_displacement (p : ℕ → Atom → X) (n : ℕ) (cap : ℝ)
    (steps : ∀ i < n, ∀ atom, dist (p i atom) (p (i + 1) atom) ≤ cap) (atom : Atom) :
    dist (p 0 atom) (p n atom) ≤ (n : ℝ) * cap := by
  calc
    _ ≤ ∑ i ∈ Finset.range n, dist (p i atom) (p (i + 1) atom) :=
      dist_le_range_sum_dist (fun i => p i atom) n
    _ ≤ ∑ _i ∈ Finset.range n, cap :=
      Finset.sum_le_sum fun i hi => steps i (Finset.mem_range.mp hi) atom
    _ = _ := by simp

/-- Index all N, Cα, C and O atoms. Rejected moves leave a slot unchanged.
A cap of 0.4 Å in each of four slots permits up to 1.6 Å net movement. -/
theorem four_slots (p : ℕ → Atom → X)
    (steps : ∀ i < 4, ∀ atom, dist (p i atom) (p (i + 1) atom) ≤ 0.4) (atom : Atom) :
    dist (p 0 atom) (p 4 atom) ≤ 1.6 := by
  simpa using (net_displacement p 4 0.4 steps atom).trans (by norm_num : (4 : ℕ) * (0.4 : ℝ) ≤ 1.6)

end Displacement

open Real

/-- Integrate the unit-sphere area element over azimuth and polar angle.
The geometric interpretation uses half-angles in [0, π] radians. -/
def solidAngle (α : ℝ) : ℝ :=
  ∫ _φ in (0 : ℝ)..2 * π, ∫ θ in (0 : ℝ)..α, sin θ

theorem cap_area (α : ℝ) : solidAngle α = 2 * π * (1 - cos α) := by
  rw [solidAngle, intervalIntegral.integral_const, integral_sin, cos_zero,
    sub_zero, smul_eq_mul]

theorem smaller_cone {tight loose : ℝ} (h0 : 0 ≤ tight)
    (hlt : tight < loose) (hπ : loose ≤ π) : solidAngle tight < solidAngle loose := by
  rw [cap_area, cap_area]
  exact mul_lt_mul_of_pos_left (sub_lt_sub_left (cos_lt_cos_of_nonneg_of_le_pi h0 hπ hlt) _)
    (by positivity)

/-- The normalized dot-product test with all remaining contact checks fixed. -/
def accepts (α θ : ℝ) (other : Prop) : Prop := other ∧ cos α ≤ cos θ

/-- With the same axis and the same other tests, precisely those previous
contacts within the inner cone survive, including its boundary. -/
theorem retained_contacts {tight loose θ : ℝ} (h0 : 0 ≤ tight)
    (hlt : tight < loose) (hπ : loose ≤ π) (hθ : θ ∈ Set.Icc (0 : ℝ) π)
    (other : Prop) :
    accepts tight θ other ↔ accepts loose θ other ∧ θ ≤ tight := by
  have angle : cos tight ≤ cos θ ↔ θ ≤ tight :=
    strictAntiOn_cos.le_iff_ge ⟨h0, hlt.le.trans hπ⟩ hθ
  constructor
  · rintro ⟨ok, h⟩
    exact ⟨⟨ok, (cos_lt_cos_of_nonneg_of_le_pi h0 hπ hlt).le.trans h⟩, angle.mp h⟩
  · rintro ⟨⟨ok, _⟩, hin⟩
    exact ⟨ok, angle.mpr hin⟩

#print axioms Quadratic.gap
#print axioms Quadratic.side_optimal
#print axioms Quadratic.clipped_step
#print axioms Quadratic.joint_improvement
#print axioms Quadratic.coupling_insufficient
#print axioms net_displacement
#print axioms four_slots
#print axioms cap_area
#print axioms smaller_cone
#print axioms retained_contacts
end JointAccommodation
