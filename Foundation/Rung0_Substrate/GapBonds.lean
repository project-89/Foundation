/-
Rung 0 (a correction to a physical form for a controller decision) — THE DECOUPLED GAP CLEARS A REGISTER ONLY WHILE THE
BONDS INSIDE IT ARE WEAKER THAN THE GAP'S DEPTH; A LIT REGISTER'S LATCH SURVIVES THE GAP IFF ITS INNER LOOP GAIN REACHES
THE DEPTH LESS ITS FOLD.

GapClearance.lean models the gap as dx/dt = -a x + K y, dy/dt = -b y + Kᵀ x (hidden units x, sensory units y, key
block K), and proves that switching K off (the decoupled gap, organism.py gap="decoupled") clears every body. Its model
has no couplings among a register's own units. The organism has them: every rewarded learning write adds the measured
change to the bonds inside the answering register (organism.py, _write: C[units, units]), each entry capped at 6 but
the block J_m = C[units_m, units_m] not bounded as a whole, and the gap leaves them on (dynamics.py, within_register).
With them the decoupled gap is

    dx/dt = (J - a) x,

so the energy E = |x|²/2 changes at -a|x|² + ⟨x, J x⟩ (`rateJ` with K = 0). DESIGN 11.155 (d): B8's lock-in.

WHAT IS PROVEN (kernel-checked; Mathlib only; real vectors standing in for the phasors, as in GapClearance):
* `rateJ_eq`: the energy rate with bonds is GapClearance's rate plus ⟨x, J x⟩.
* `decoupled_bonds_bound`, `decoupled_bonds_clear`: if ⟨x, J x⟩ ≤ λ |x|² for every x (λ the bonds' top eigenvalue),
  the decoupled gap's energy rate is at most -min(a - λ, b)(|x|² + |y|²); with λ < a and b > 0 that is a decay at a
  positive rate: the clear holds while the bonds are weaker than the depth.
* `decoupled_bonds_grow`: if some x ≠ 0 has ⟨x, J x⟩ ≥ λ |x|² with λ > a, the decoupled gap's energy GROWS from
  (x, 0): the gap amplifies the register's own mode, whatever the keys.
* `full_decoupling_decays`: with the bonds switched off for the gap as well (J = 0, K = 0), the energy falls at rate at
  least 2 min(a, b) whatever the bonds are outside the gap.
* `lit_branch_iff` (THE FOLD): the bistable unit dr/dt = (μ + r² - r⁴) r (body.py: cubic 1, quintic 1) has a lit
  state, a root s = r² > 0 of μ + s - s² = 0, iff μ ≥ -1/4.
* `latch_survives_gap_iff`: a register whose units move together along a bond pattern of gain λ (each unit feeling λ
  times its own phasor: J v = λ v with every |v_i| equal) sees μ_eff = e_h - D + λ during a gap of depth D; it keeps a
  lit state through the gap iff λ ≥ D - e_h - 1/4. With e_h = -0.2 and D = 8 (CLEAR_DEPTH, physical selection): iff
  λ ≥ 7.95; under the novelty race's quench of 10 (BRANCH_QUENCH): iff λ ≥ 9.95 (`numbers_gap`, `numbers_quench`).

SCOPE: the linearization (decay and growth) and the radial equation of one unit (the latch); the uniform-amplitude
pattern is an assumption, not shown for learned bonds; no noise, no lateral inhibition. It does not show that the
bonds grow, only what follows once they have: the measured gains are in DESIGN 11.155 (d).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.GapBonds

open Foundation.Meta

variable {n m : ℕ}

/-- The energy rate of the linearized gap with bonds `J` among the hidden units: GapClearance's rate plus `⟨x, J x⟩`. -/
noncomputable def rateJ (a b : ℝ) (J : Fin n → Fin n → ℝ) (K : Fin n → Fin m → ℝ) (x : Fin n → ℝ) (y : Fin m → ℝ) : ℝ :=
  -a * ∑ i, x i ^ 2 - b * ∑ j, y j ^ 2 + 2 * ∑ i, x i * ∑ j, K i j * y j + ∑ i, x i * ∑ k, J i k * x k

theorem rateJ_eq (a b : ℝ) (J : Fin n → Fin n → ℝ) (K : Fin n → Fin m → ℝ) (x : Fin n → ℝ) (y : Fin m → ℝ) :
    rateJ a b J K x y
      = (-a * ∑ i, x i ^ 2 - b * ∑ j, y j ^ 2 + 2 * ∑ i, x i * ∑ j, K i j * y j) + ∑ i, x i * ∑ k, J i k * x k := by
  rfl

/-- The decoupled gap's energy rate with bonds of top eigenvalue at most `λ`: at most `-min(a - λ, b) (|x|² + |y|²)`
(a decay when `λ < a` and `b > 0`: `decoupled_bonds_clear`). -/
theorem decoupled_bonds_bound (J : Fin n → Fin n → ℝ) {a b lam : ℝ}
    (hJ : ∀ x : Fin n → ℝ, ∑ i, x i * ∑ k, J i k * x k ≤ lam * ∑ i, x i ^ 2)
    (x : Fin n → ℝ) (y : Fin m → ℝ) :
    rateJ a b J (fun _ _ => 0) x y ≤ -(min (a - lam) b) * (∑ i, x i ^ 2 + ∑ j, y j ^ 2) := by
  have hX : 0 ≤ ∑ i, x i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hY : 0 ≤ ∑ j, y j ^ 2 := Finset.sum_nonneg fun j _ => sq_nonneg _
  have h := hJ x
  unfold rateJ
  simp only [zero_mul, Finset.sum_const_zero, mul_zero, add_zero]
  nlinarith [mul_nonneg (sub_nonneg.mpr (min_le_left (a - lam) b)) hX,
    mul_nonneg (sub_nonneg.mpr (min_le_right (a - lam) b)) hY]

/-- **THE CLEAR HOLDS WHILE THE BONDS ARE WEAKER THAN THE DEPTH.** With `λ < a` and `b > 0` the decoupled gap's
energy falls at a positive rate `2c`, `c = min(a - λ, b)`. -/
theorem decoupled_bonds_clear (J : Fin n → Fin n → ℝ) {a b lam : ℝ}
    (hJ : ∀ x : Fin n → ℝ, ∑ i, x i * ∑ k, J i k * x k ≤ lam * ∑ i, x i ^ 2) (hlam : lam < a) (hb : 0 < b) :
    0 < min (a - lam) b ∧ ∀ (x : Fin n → ℝ) (y : Fin m → ℝ),
      rateJ a b J (fun _ _ => 0) x y ≤ -(min (a - lam) b) * (∑ i, x i ^ 2 + ∑ j, y j ^ 2) :=
  ⟨lt_min (by linarith) hb, fun x y => decoupled_bonds_bound J hJ x y⟩

/-- **A BOND STRONGER THAN THE DEPTH: THE DECOUPLED GAP AMPLIFIES.** -/
theorem decoupled_bonds_grow (J : Fin n → Fin n → ℝ) {a b lam : ℝ} (x : Fin n → ℝ)
    (hx : 0 < ∑ i, x i ^ 2) (hJx : lam * ∑ i, x i ^ 2 ≤ ∑ i, x i * ∑ k, J i k * x k) (hlam : a < lam) :
    0 < rateJ a b J (fun _ _ => 0) x (fun _ : Fin m => 0) := by
  unfold rateJ
  simp only [Finset.sum_const_zero, mul_zero, add_zero, ne_eq, OfNat.ofNat_ne_zero,
    not_false_eq_true, zero_pow, sub_zero]
  nlinarith [mul_lt_mul_of_pos_right hlam hx]

/-- **THE FULL DECOUPLING.** Bonds and keys both switched off for the gap: every unit fades on its own. -/
theorem full_decoupling_decays {a b : ℝ} (x : Fin n → ℝ) (y : Fin m → ℝ) :
    rateJ a b (fun _ _ => 0) (fun _ _ => 0) x y ≤ -(min a b) * (∑ i, x i ^ 2 + ∑ j, y j ^ 2) := by
  have hX : 0 ≤ ∑ i, x i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hY : 0 ≤ ∑ j, y j ^ 2 := Finset.sum_nonneg fun j _ => sq_nonneg _
  unfold rateJ
  simp only [zero_mul, Finset.sum_const_zero, mul_zero, add_zero]
  nlinarith [mul_nonneg (sub_nonneg.mpr (min_le_left a b)) hX, mul_nonneg (sub_nonneg.mpr (min_le_right a b)) hY]

/-- **THE FOLD.** `μ + s - s² = 0` has a root `s > 0` (a lit amplitude `r = √s`) iff `μ ≥ -1/4`. -/
theorem lit_branch_iff (μ : ℝ) : (∃ s : ℝ, 0 < s ∧ μ + s - s ^ 2 = 0) ↔ -1 / 4 ≤ μ := by
  constructor
  · rintro ⟨s, -, hs⟩
    nlinarith [sq_nonneg (s - 1 / 2)]
  · intro hμ
    have hd : 0 ≤ 1 + 4 * μ := by linarith
    refine ⟨(1 + √(1 + 4 * μ)) / 2, by positivity, ?_⟩
    have hsq : √(1 + 4 * μ) ^ 2 = 1 + 4 * μ := Real.sq_sqrt hd
    nlinarith [hsq]

/-- **THE LATCH THROUGH THE GAP.** Excitability `eh`, gap depth `D`, inner loop gain `λ`: the register keeps a lit state
through the gap iff `λ ≥ D - eh - 1/4`. -/
theorem latch_survives_gap_iff (eh D lam : ℝ) :
    (∃ s : ℝ, 0 < s ∧ (eh - D + lam) + s - s ^ 2 = 0) ↔ D - eh - 1 / 4 ≤ lam := by
  rw [lit_branch_iff]
  constructor <;> intro h <;> linarith

/-- The organism's numbers: `eh = -0.2`, the gap's depth 8: the latch survives iff `λ ≥ 7.95`. -/
theorem numbers_gap (lam : ℝ) :
    (∃ s : ℝ, 0 < s ∧ ((-0.2) - 8 + lam) + s - s ^ 2 = 0) ↔ (7.95 : ℝ) ≤ lam := by
  rw [latch_survives_gap_iff]
  constructor <;> intro h <;> norm_num at h ⊢ <;> linarith

/-- Under the novelty race's quench of 10: iff `λ ≥ 9.95`. -/
theorem numbers_quench (lam : ℝ) :
    (∃ s : ℝ, 0 < s ∧ ((-0.2) - 10 + lam) + s - s ^ 2 = 0) ↔ (9.95 : ℝ) ≤ lam := by
  rw [latch_survives_gap_iff]
  constructor <;> intro h <;> norm_num at h ⊢ <;> linarith

/-! ## Bounded theorem-graph surface -/

def node_decoupled_bonds_clear : NodeMeta :=
  { decl := ``decoupled_bonds_clear, rung := 0, kind := .proven, root := .mathematics,
    title := "The decoupled gap clears a register only while the bonds inside it are weaker than the gap's depth",
    paper := "GapBonds.lean; GapClearance.lean; DESIGN 11.155 (d)" }

def node_decoupled_bonds_grow : NodeMeta :=
  { decl := ``decoupled_bonds_grow, rung := 0, kind := .proven, root := .mathematics,
    title := "Inner bonds stronger than the gap's depth make the decoupled gap amplify the register's own mode",
    paper := "GapBonds.lean; DESIGN 11.155 (d)" }

def node_latch_survives_gap_iff : NodeMeta :=
  { decl := ``latch_survives_gap_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A lit bistable register keeps its latch through a gap of depth D iff its inner loop gain reaches D - e_h - 1/4",
    paper := "GapBonds.lean; LatchWindow.lean; DESIGN 11.155 (d)" }

#print axioms rateJ_eq
#print axioms decoupled_bonds_bound
#print axioms decoupled_bonds_clear
#print axioms decoupled_bonds_grow
#print axioms full_decoupling_decays
#print axioms lit_branch_iff
#print axioms latch_survives_gap_iff
#print axioms numbers_gap
#print axioms numbers_quench

end Foundation.Rung0.GapBonds
