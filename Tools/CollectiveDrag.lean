/-
Instantaneous balances for a living reciprocal lattice. All phases and edge
strengths are evaluated at one time, without a locking condition. The assumed
law is deterministic, undriven, and overdamped. Drag coefficients are inputs.
The weighted mean velocity is a velocity of lifted phases, not a principal
angle of a complex order parameter or a relaxation eigenvalue.
-/
import Foundation.Rung0_Substrate.NonreciprocalFlow

set_option autoImplicit false
noncomputable section
namespace CollectiveDrag

open Foundation.Rung0

variable {n : ℕ} {K : Fin n → Fin n → ℝ} {φ : EuclideanSpace ℝ (Fin n)}
  {d v : Fin n → ℝ}

/-- Sum of torques on the block from its exterior. Each crossing edge
is counted exactly once with its orientation into the block. -/
def boundary (S : Finset (Fin n)) (J : Fin n → Fin n → ℝ)
    (θ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  ∑ i ∈ S, ∑ j ∈ Sᶜ, J i j * Real.sin (θ j - θ i)

/-- Opposite pulls cancel inside any block, even for unequal phases. -/
theorem internal_cancel (S : Finset (Fin n)) (hK : ∀ i j, K i j = K j i)
    (θ : EuclideanSpace ℝ (Fin n)) :
    (∑ i ∈ S, ∑ j ∈ S, K i j * Real.sin (θ j - θ i)) = 0 := by
  have h : (∑ i ∈ S, ∑ j ∈ S, K i j * Real.sin (θ j - θ i)) =
      -(∑ i ∈ S, ∑ j ∈ S, K i j * Real.sin (θ j - θ i)) := by
    conv_lhs => rw [Finset.sum_comm]
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hK j i, ← neg_sub (θ j) (θ i), Real.sin_neg, mul_neg]
  linarith

/-- At any snapshot of the living dynamics, only the boundary contributes
to the drag-weighted sum. The coupling matrix itself may change with time. -/
theorem block_flux (S : Finset (Fin n)) (hK : ∀ i j, K i j = K j i)
    (hv : ∀ i, d i * v i = directPhaseComponent K i φ) :
    ∑ i ∈ S, d i * v i = boundary S K φ := by
  calc
    _ = ∑ i ∈ S, ((∑ j ∈ S, K i j * Real.sin (φ j - φ i)) +
        ∑ j ∈ Sᶜ, K i j * Real.sin (φ j - φ i)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hv, Finset.sum_add_sum_compl]
      rfl
    _ = _ := by rw [Finset.sum_add_distrib, internal_cancel S hK, zero_add]; rfl

/-- The collective mobility multiplying the total boundary torque is the
inverse of the total drag. Positivity excludes an empty or zero-drag block. -/
theorem mean_velocity (S : Finset (Fin n)) (hne : S.Nonempty)
    (hd : ∀ i ∈ S, 0 < d i) (hK : ∀ i j, K i j = K j i)
    (hv : ∀ i, d i * v i = directPhaseComponent K i φ) :
    0 < ∑ i ∈ S, d i ∧
    (∑ i ∈ S, d i * v i) / (∑ i ∈ S, d i) =
      (∑ i ∈ S, d i)⁻¹ * boundary S K φ := by
  exact ⟨Finset.sum_pos hd hne, by rw [block_flux S hK hv, div_eq_inv_mul]⟩

/-- Equal microscopic mobility μ gives collective mobility μ / |S|
against total torque. This does not fix the magnitude of that torque. -/
theorem homogeneous_block (S : Finset (Fin n)) (hne : S.Nonempty)
    {μ : ℝ} (hμ : 0 < μ) (hK : ∀ i j, K i j = K j i)
    (hv : ∀ i, μ⁻¹ * v i = directPhaseComponent K i φ) :
    (∑ i ∈ S, v i) / S.card = (μ / S.card) * boundary S K φ := by
  have h := block_flux (d := fun _ => μ⁻¹) S hK hv
  rw [← Finset.mul_sum] at h
  have hc : (0 : ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr hne
  rw [← h]
  field_simp

/-- For a closed reciprocal graph the total drag-weighted velocity vanishes. -/
theorem total_zero (hK : ∀ i j, K i j = K j i)
    (hv : ∀ i, d i * v i = directPhaseComponent K i φ) :
    ∑ i, d i * v i = 0 := by
  rw [block_flux Finset.univ hK hv]
  simp [boundary]

/-- One unknown drag is identifiable if the corresponding velocity is
known and nonzero, and all other drag-weighted velocities are known. -/
theorem recover_drag (s : Fin n) (hK : ∀ i j, K i j = K j i)
    (hv : ∀ i, d i * v i = directPhaseComponent K i φ) (hs : v s ≠ 0) :
    d s = -(∑ i ∈ Finset.univ.erase s, d i * v i) / v s := by
  have h := total_zero hK hv
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ s)] at h
  exact (eq_div_iff hs).mpr (eq_neg_of_add_eq_zero_left h)

private theorem ratio_of_balance (s : Fin n) (hz : ∑ i, d i * v i = 0)
    {μ : ℝ} (hμ : 0 < μ) (he : ∀ i, i ≠ s → d i = μ⁻¹)
    (hd : 0 < d s) (hs : v s ≠ 0) :
    (d s)⁻¹ / μ = -v s / (∑ i ∈ Finset.univ.erase s, v i) := by
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ s)] at hz
  have h := (eq_div_iff hs).mpr (eq_neg_of_add_eq_zero_left hz)
  have e : (∑ i ∈ Finset.univ.erase s, d i * v i) =
      μ⁻¹ * ∑ i ∈ Finset.univ.erase s, v i := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i hi => by rw [he i (Finset.mem_erase.mp hi).1]
  rw [e] at h
  have nz : (∑ i ∈ Finset.univ.erase s, v i) ≠ 0 := by
    intro heq
    rw [heq, mul_zero, neg_zero, zero_div] at h
    exact hd.ne' h
  rw [h]
  field_simp

/-- When every exterior site has mobility μ, the ratio of the center's
mobility to μ can be obtained without knowing the common time unit. -/
theorem mobility_ratio (s : Fin n) (hK : ∀ i j, K i j = K j i)
    (hv : ∀ i, d i * v i = directPhaseComponent K i φ)
    {μ : ℝ} (hμ : 0 < μ) (he : ∀ i, i ≠ s → d i = μ⁻¹)
    (hd : 0 < d s) (hs : v s ≠ 0) :
    (d s)⁻¹ / μ = -v s / (∑ i ∈ Finset.univ.erase s, v i) :=
  ratio_of_balance s (total_zero hK hv) hμ he hd hs

/-- Telescoping for synchronous lifted phase steps of any lengths. The reciprocal
couplings may evolve arbitrarily across steps, while the drags stay constant. -/
theorem displacement_balance (m : ℕ) (h : ℕ → ℝ)
    (J : ℕ → Fin n → Fin n → ℝ) (θ : ℕ → EuclideanSpace ℝ (Fin n))
    (hJ : ∀ t < m, ∀ i j, J t i j = J t j i)
    (hstep : ∀ t < m, ∀ i, d i * (θ (t+1) i - θ t i) =
      h t * directPhaseComponent (J t) i (θ t)) :
    ∑ i, d i * (θ m i - θ 0 i) = 0 := by
  induction m with
  | zero => simp
  | succ m ih =>
    have prev := ih (fun t ht => hJ t (Nat.lt_succ_of_lt ht))
      (fun t ht => hstep t (Nat.lt_succ_of_lt ht))
    have z : ∑ i, d i * (θ (m+1) i - θ m i) = 0 := by
      apply total_zero (K := fun i j => h m * J m i j) (φ := θ m)
      · intro i j
        rw [hJ m (Nat.lt_succ_self m) i j]
      intro i
      rw [hstep m (Nat.lt_succ_self m) i]
      simp only [directPhaseComponent, Finset.mul_sum, mul_assoc]
    simp_rw [show ∀ i, θ (m+1) i - θ 0 i =
      (θ (m+1) i - θ m i) + (θ m i - θ 0 i) from fun i => by ring, mul_add]
    rw [Finset.sum_add_distrib, z, prev, add_zero]

/-- A window with nonzero net displacement suffices for an exact mobility
ratio. Phase differences are taken on a common lift, without wrapping. -/
theorem displacement_ratio (m : ℕ) (h : ℕ → ℝ)
    (J : ℕ → Fin n → Fin n → ℝ) (θ : ℕ → EuclideanSpace ℝ (Fin n))
    (hJ : ∀ t < m, ∀ i j, J t i j = J t j i)
    (hstep : ∀ t < m, ∀ i, d i * (θ (t+1) i - θ t i) =
      h t * directPhaseComponent (J t) i (θ t))
    (s : Fin n) {μ : ℝ} (hμ : 0 < μ) (he : ∀ i, i ≠ s → d i = μ⁻¹)
    (hd : 0 < d s) (hs : θ m s - θ 0 s ≠ 0) :
    (d s)⁻¹ / μ =
      -(θ m s - θ 0 s) / (∑ i ∈ Finset.univ.erase s, (θ m i - θ 0 i)) :=
  ratio_of_balance (v := fun i => θ m i - θ 0 i) s
    (displacement_balance m h J θ hJ hstep) hμ he hd hs

#print axioms internal_cancel
#print axioms block_flux
#print axioms mean_velocity
#print axioms homogeneous_block
#print axioms total_zero
#print axioms recover_drag
#print axioms mobility_ratio
#print axioms displacement_balance
#print axioms displacement_ratio
end CollectiveDrag
