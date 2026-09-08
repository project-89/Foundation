/-
SH-01: one bounded local two-cell association learner.

Branch-local, unreviewed formal candidate. No NodeMeta or capability promotion.
The full finite-sample learning headline remains an obligation until proved;
intermediate lemmas do not constitute its acceptance. No supplied-success field.
-/
import Mathlib
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0.BoundedLocalAssociationLearning

open Finset
noncomputable section

abbrev Cell := Fin 2
abbrev State := Cell → ℤ
abbrev Observations := Fin 16384 → Bool

def signZ (b : Bool) : ℤ := if b then 1 else -1
def sign (b : Bool) : ℝ := if b then 1 else -1
def phase (b : Bool) : ℝ := if b then 0 else Real.pi
def decode (k : ℤ) : ℝ := (k : ℝ) / 131072
def Initial (k : State) : Prop := ∀ i, |k i| ≤ 32768
def Physical (k : State) : Prop := ∀ i, |k i| ≤ 65536

@[simp] theorem signZ_cast (b : Bool) : (signZ b : ℝ) = sign b := by
  cases b <;> norm_num [signZ, sign]
@[simp] theorem abs_signZ (b : Bool) : |signZ b| = 1 := by
  cases b <;> norm_num [signZ]
@[simp] theorem abs_sign (b : Bool) : |sign b| = 1 := by
  cases b <;> norm_num [sign]
@[simp] theorem sign_sq (b : Bool) : sign b ^ 2 = 1 := by
  cases b <;> norm_num [sign]
@[simp] theorem sign_not (b : Bool) : sign (!b) = - sign b := by
  cases b <;> norm_num [sign]

theorem cos_phase_sub (b c : Bool) :
    Real.cos (phase b - phase c) = sign b * sign c := by
  cases b <;> cases c <;> simp [phase, sign, Real.cos_neg]

def oscillator (b : Bool) : Oscillator := ⟨(phase b : Real.Angle), 1⟩

def localCoupling (d : ℝ) (p q : Fin 3) : ℝ :=
  if (p = 0 ∧ q = 2) ∨ (p = 2 ∧ q = 0) then (1/2 + d)/4
  else if (p = 1 ∧ q = 2) ∨ (p = 2 ∧ q = 1) then (1/2 - d)/4
  else 0

theorem localCoupling_symmetric (d : ℝ) (p q : Fin 3) :
    localCoupling d p q = localCoupling d q p := by
  fin_cases p <;> fin_cases q <;> simp [localCoupling]

theorem localCoupling_nonneg (d : ℝ) (hd : |d| ≤ 1/2) (p q : Fin 3) :
    0 ≤ localCoupling d p q := by
  have h := abs_le.mp hd
  unfold localCoupling
  split_ifs <;> linarith

theorem localCoupling_mass (d : ℝ) :
    ∑ p : Fin 3, ∑ q : Fin 3, localCoupling d p q = 1/2 := by
  simp [Fin.sum_univ_succ, localCoupling]
  ring

def cellPhase (c s : Bool) (p : Fin 3) : ℝ :=
  if p = 0 then phase c else if p = 1 then phase (!c) else phase s

def localPhases (c s : Bool) : EuclideanSpace ℝ (Fin 3) :=
  WithLp.toLp 2 (cellPhase c s)

theorem local_energy (d : ℝ) (c s : Bool) :
    kuramotoEnergy (localCoupling d) (localPhases c s) = -d * sign c * sign s := by
  simp [kuramotoEnergy, localPhases, cellPhase, localCoupling, Fin.sum_univ_succ,
    cos_phase_sub]
  ring

theorem decode_bound (k : ℤ) (hk : |k| ≤ 65536) : |decode k| ≤ 1/2 := by
  have h : |(k : ℝ)| ≤ 65536 := by exact_mod_cast hk
  simpa [decode, abs_div] using (div_le_div_of_nonneg_right h (by norm_num : (0:ℝ) ≤ 131072))

theorem decode_initial_bound (k : ℤ) (hk : |k| ≤ 32768) : |decode k| ≤ 1/4 := by
  have h : |(k : ℝ)| ≤ 32768 := by exact_mod_cast hk
  simpa [decode, abs_div] using (div_le_div_of_nonneg_right h (by norm_num : (0:ℝ) ≤ 131072))

def primitiveCoupling (k : State) (hk : Physical k) : Coupling (Cell × Fin 3) :=
  fun v w => if h : v.1 = w.1 then
    ⟨localCoupling (decode (k v.1)) v.2 w.2,
      localCoupling_nonneg _ (decode_bound _ (hk v.1)) _ _⟩ else 0

theorem primitiveCoupling_reciprocal (k : State) (hk : Physical k)
    (v w : Cell × Fin 3) : primitiveCoupling k hk v w = primitiveCoupling k hk w v := by
  apply Subtype.ext
  by_cases h : v.1 = w.1
  · simp [primitiveCoupling, h, h.symm, localCoupling_symmetric]
  · simp [primitiveCoupling, h, Ne.symm h]

theorem primitiveCoupling_cross_cell (k : State) (hk : Physical k)
    (v w : Cell × Fin 3) (h : v.1 ≠ w.1) : primitiveCoupling k hk v w = 0 := by
  simp [primitiveCoupling, h]

def total (o : Observations) : ℤ := ∑ j, signZ (o j)

theorem total_bound (o : Observations) : |total o| ≤ 16384 := by
  have hl : ∑ j : Fin 16384, (-1 : ℤ) ≤ ∑ j : Fin 16384, signZ (o j) := by
    apply Finset.sum_le_sum
    intro j _
    have := (abs_le.mp (le_of_eq (abs_signZ (o j)))).1
    exact this
  have hu : ∑ j : Fin 16384, signZ (o j) ≤ ∑ j : Fin 16384, (1 : ℤ) := by
    apply Finset.sum_le_sum
    intro j _
    exact (abs_le.mp (le_of_eq (abs_signZ (o j)))).2
  norm_num at hl hu
  exact abs_le.mpr ⟨hl, hu⟩

def contrast (m p : Observations) : ℝ := (total m : ℝ)/16384 - (total p : ℝ)/16384
def write (k : State) (i : Cell) (m p : Observations) : State :=
  Function.update k i (k i - (total m - total p))

@[simp] theorem write_selected (k : State) (i : Cell) (m p : Observations) :
    write k i m p i = k i - (total m - total p) := by simp [write]

theorem write_other (k : State) (i j : Cell) (m p : Observations) (h : j ≠ i) :
    write k i m p j = k j := by simp [write, h]

theorem update_physical (k : State) (hk : Initial k) (i : Cell) (m p : Observations) :
    Physical (write k i m p) := by
  intro j
  have h0 := abs_le.mp (hk j)
  have hm := abs_le.mp (total_bound m)
  have hp := abs_le.mp (total_bound p)
  by_cases h : j = i
  · subst j
    rw [write_selected]
    apply abs_le.mpr
    omega
  · rw [write_other _ _ _ _ _ h]
    exact (hk j).trans (by norm_num)

theorem write_step (k : State) (i : Cell) (m p : Observations) :
    decode (write k i m p i) = decode (k i) - (1/8)*contrast m p := by
  simp only [write_selected, decode, contrast, Int.cast_sub]
  ring

theorem write_tick_displacement (k : State) (i : Cell) (m p : Observations) :
    |write k i m p i - k i| ≤ 32768 := by
  have hm := abs_le.mp (total_bound m)
  have hp := abs_le.mp (total_bound p)
  rw [write_selected]
  apply abs_le.mpr
  omega

theorem write_decoded_displacement (k : State) (i : Cell) (m p : Observations) :
    |decode (write k i m p i) - decode (k i)| ≤ 1/4 := by
  have h := decode_initial_bound _ (write_tick_displacement k i m p)
  simpa [decode, Int.cast_sub, sub_div] using h

theorem zero_write (k : State) (i : Cell) (o : Observations) : write k i o o = k := by
  ext j
  by_cases h : j = i
  · subst j; simp
  · exact write_other _ _ _ _ _ h

theorem local_write_ext (k l : State) (i : Cell) (m p : Observations) (h : k i = l i) :
    write k i m p i = write l i m p i := by simp [h]

theorem excessive_step_counterexample :
    let d : ℝ := (32768 - 2*((-16384)-16384) : ℤ) / 131072
    d = 3/4 ∧ localCoupling d 1 2 < 0 := by
  norm_num [localCoupling]

theorem fixed_resource_counts :
    2 * 16384 * 6 = (196608 : ℕ) ∧
    2 * 16384 * 6 * 17 = (3342336 : ℕ) := by norm_num

end
end Foundation.Rung0.BoundedLocalAssociationLearning
