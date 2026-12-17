/-
Local algebra for a resistance trace in a three-direction rotor.
The continuous filter is τ v = L - m, with v the rate of change of m.
Sampling under a held input gives retention ρ = exp(-Δt/τ). The sampled
statements below assume the affine update, not a numerical integrator.
The storage identity is local to the filter port. Nothing here proves
passivity of the powered rotor, a switch of seat or a future payoff.
-/
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

set_option autoImplicit false
noncomputable section
namespace ReversibleResistance

variable {p s τ v m L ρ A θ : ℝ}

/-- A spring torque p s measured along s = sin z gives a bounded load. -/
theorem load_range (hp : 0 ≤ p) (hs : |s| ≤ 1) :
    0 ≤ (p * s) * s ∧ (p * s) * s ≤ p := by
  obtain ⟨lo, hi⟩ := abs_le.mp hs
  rw [mul_assoc]
  exact ⟨mul_nonneg hp (mul_self_nonneg _),
    mul_le_of_le_one_right hp (by nlinarith only [lo, hi])⟩

/-- Pair the applied load with the rate. For storage m²/2 the rate
is m v, and the excess work is dissipated when τ is positive. -/
theorem port_balance (hτ : 0 < τ) (law : τ * v = L - m) :
    L * v = m * v + τ * v ^ 2 ∧ (m * v < L * v ↔ v ≠ 0) := by
  have h : L * v = m * v + τ * v ^ 2 := by
    rw [show L = m + τ * v by linarith only [law]]
    ring
  refine ⟨h, ?_⟩
  rw [h, lt_add_iff_pos_right]
  exact (mul_pos_iff_of_pos_left hτ).trans sq_pos_iff

def update (ρ m L : ℝ) := ρ * m + (1 - ρ) * L

/-- A held load does exactly the change in storage plus a nonnegative
loss. At full retention there is no loss even when the input differs. -/
theorem held_balance (hr : 0 ≤ ρ) (hr' : ρ ≤ 1) (m L : ℝ) :
    L * (update ρ m L - m) = (update ρ m L ^ 2 - m ^ 2) / 2 +
      (1 - ρ ^ 2) * (L - m) ^ 2 / 2 ∧
    0 ≤ (1 - ρ ^ 2) * (L - m) ^ 2 / 2 := by
  constructor
  · unfold update
    ring
  · exact div_nonneg (mul_nonneg (by nlinarith only [hr, hr']) (sq_nonneg _)) (by norm_num)

def memory (ρ m : ℝ) (load : ℕ → ℝ) : ℕ → ℝ
  | 0 => m
  | n+1 => update ρ (memory ρ m load n) (load n)

/-- Bounds apply to the realized input prefix even with feedback. -/
theorem memory_range (hr : 0 ≤ ρ) (hr' : ρ ≤ 1)
    (hm : 0 ≤ m ∧ m ≤ A) {load : ℕ → ℝ} {n : ℕ}
    (h : ∀ i < n, 0 ≤ load i ∧ load i ≤ A) :
    0 ≤ memory ρ m load n ∧ memory ρ m load n ≤ A := by
  induction n with
  | zero => exact hm
  | succ n ih =>
    obtain ⟨u, w⟩ := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    obtain ⟨a, b⟩ := h n (Nat.lt_succ_self n)
    have rem := sub_nonneg.mpr hr'
    rw [memory, update]
    refine ⟨add_nonneg (mul_nonneg hr u) (mul_nonneg rem a), ?_⟩
    exact (add_le_add (mul_le_mul_of_nonneg_left w hr)
      (mul_le_mul_of_nonneg_left b rem)).trans_eq (by ring)

/-- Exact response of the filter during any constant hold. -/
theorem held_response (ρ m L : ℝ) (n : ℕ) :
    memory ρ m (fun _ => L) n = L + ρ ^ n * (m - L) := by
  induction n with
  | zero => simp [memory]
  | succ n ih =>
    rw [memory, update, ih, pow_succ]
    ring

/-- A long enough pulse crosses the threshold. Once unloaded the same
duration suffices to undo it, independently of the pulse length.
The trace is carried over at unloading, never reset. -/
theorem reversible_pulse (hr : 0 ≤ ρ) (hr' : ρ < 1)
    (hθ : 0 < θ) (ha : θ < A) :
    ∃ N : ℕ, ∀ n ≥ N,
      let hot := memory ρ 0 (fun _ => A) n
      θ < hot ∧ ∀ k ≥ N, memory ρ hot (fun _ => 0) k < θ := by
  have hA := hθ.trans ha
  obtain ⟨N, hn⟩ := exists_pow_lt_of_lt_one
    (div_pos (lt_min (sub_pos.mpr ha) hθ) hA) hr'
  have small (n : ℕ) (h : N ≤ n) : ρ ^ n * A < min (A - θ) θ :=
    (lt_div_iff₀ hA).mp ((pow_le_pow_of_le_one hr hr'.le h).trans_lt hn)
  refine ⟨N, fun n h => ?_⟩
  dsimp only
  constructor
  · rw [held_response]
    linarith only [(lt_min_iff.mp (small n h)).1]
  · intro k hk
    rw [held_response ρ _ 0 k, sub_zero, zero_add]
    have bound := (memory_range hr hr'.le ⟨le_rfl, hA.le⟩
      (load := fun _ => A) (n := n) (fun _ _ => ⟨hA.le, le_rfl⟩)).2
    exact (mul_le_mul_of_nonneg_left bound (pow_nonneg hr k)).trans_lt
      (lt_min_iff.mp (small k hk)).2

/-- The other direction and any mechanical restoring torque are in rest.
The two projections j and k and all instantaneous signals stay fixed. -/
def torque (rest j k x y a b : ℝ) := rest + j * (x - 2 * a) + k * (y - 2 * b)

/-- A memory swap isolates the product of the projection and trace gaps. -/
theorem swap_effect (rest j k x y a b : ℝ) :
    torque rest j k x y b a - torque rest j k x y a b = 2 * (j - k) * (a - b) := by
  unfold torque
  ring

/-- For initially positive torque the swap reverses its sign exactly
when the adverse torque change is larger than the original margin. -/
theorem swap_reverses {rest j k x y a b : ℝ}
    (positive : 0 < torque rest j k x y a b) :
    torque rest j k x y a b * torque rest j k x y b a < 0 ↔
      torque rest j k x y a b < 2 * (j - k) * (b - a) := by
  rw [← mul_zero (torque rest j k x y a b), mul_lt_mul_iff_right₀ positive,
    ← neg_sub a b, mul_neg]
  constructor <;> intro h <;> linarith only [h, swap_effect rest j k x y a b]

end ReversibleResistance

#print axioms ReversibleResistance.load_range
#print axioms ReversibleResistance.port_balance
#print axioms ReversibleResistance.held_balance
#print axioms ReversibleResistance.memory_range
#print axioms ReversibleResistance.held_response
#print axioms ReversibleResistance.reversible_pulse
#print axioms ReversibleResistance.swap_effect
#print axioms ReversibleResistance.swap_reverses
