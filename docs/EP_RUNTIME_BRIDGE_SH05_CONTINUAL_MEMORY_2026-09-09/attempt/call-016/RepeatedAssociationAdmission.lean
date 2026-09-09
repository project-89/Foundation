/-
SH05: explicit bounded admission around the unchanged SH01 sampled proposal.
Unreviewed author candidate. No runtime, reward-only or native-stage claim.
-/
import Foundation.Rung0_Substrate.RewardCreditAlignment

namespace Foundation.Rung0.RepeatedAssociationAdmission

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

def guardedTrain (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) : State :=
  let p := train k i c y w
  if |p i| ≤ 32768 then p else k

def saturated (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) : Prop :=
  ¬ |train k i c y w i| ≤ 32768

theorem initial_physical (k : State) (hk : Initial k) : Physical k :=
  fun i => (hk i).trans (by norm_num)

theorem accepted_exact (k : State) (i : Cell) (c y : Bool) (w : TrainingWords)
    (h : |train k i c y w i| ≤ 32768) : guardedTrain k i c y w = train k i c y w := by
  simp only [guardedTrain, if_pos h]

theorem rejected_exact (k : State) (i : Cell) (c y : Bool) (w : TrainingWords)
    (h : saturated k i c y w) : guardedTrain k i c y w = k := by
  exact if_neg h

theorem other_coordinate (k : State) (i j : Cell) (h : j ≠ i)
    (c y : Bool) (w : TrainingWords) : guardedTrain k i c y w j = k j := by
  unfold guardedTrain
  split_ifs
  · exact train_other_cell k i j h c y w
  · rfl

theorem initial_all_paths (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) : Initial (guardedTrain k i c y w) := by
  intro j
  by_cases he : j = i
  · subst j
    unfold guardedTrain
    split_ifs with h
    · exact h
    · exact hk i
  · rw [other_coordinate k i j he]
    exact hk j

theorem physical_all_paths (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) : Physical (guardedTrain k i c y w) :=
  initial_physical _ (initial_all_paths k hk i c y w)

theorem proposal_displacement (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) :
    |train k i c y w i - k i| ≤ 32768 :=
  write_tick_displacement k i _ _

theorem committed_displacement (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) :
    |guardedTrain k i c y w i - k i| ≤ 32768 := by
  unfold guardedTrain
  split_ifs
  · exact proposal_displacement k i c y w
  · simp

theorem local_information (k l : State) (i : Cell) (c y : Bool) (w : TrainingWords)
    (h : k i = l i) : guardedTrain k i c y w i = guardedTrain l i c y w i := by
  have hp := selected_update_locality k l i c y w h
  by_cases hf : |train l i c y w i| ≤ 32768 <;> simp [guardedTrain, hp, hf, h]

theorem tanh_derivative_three_quarters (x : ℝ) (hx : |x| ≤ 1/2) :
    3/4 ≤ 1 - Real.tanh x ^ 2 := by
  have h := abs_le.mp ((abs_tanh_le_abs x).trans hx)
  nlinarith [mul_nonneg (show 0 ≤ 1/2 - Real.tanh x by linarith)
    (show 0 ≤ Real.tanh x + 1/2 by linarith)]

theorem tanh_increase_strong (a b : ℝ) (ha : -(1/2 : ℝ) ≤ a) (hb : b ≤ 1/2)
    (hab : a ≤ b) : (3/4)*(b-a) ≤ Real.tanh b - Real.tanh a := by
  have hd : Differentiable ℝ Real.tanh := fun x => (hasDerivAt_tanh x).differentiableAt
  have h := (convex_Icc (-(1/2 : ℝ)) (1/2)).mul_sub_le_image_sub_of_le_deriv
    hd.continuous.continuousOn hd.differentiableOn
    (C := (3/4 : ℝ)) (fun x hx => by
      rw [(hasDerivAt_tanh x).deriv]
      have hx' : x ∈ Set.Icc (-(1/2 : ℝ)) (1/2) := interior_subset hx
      exact tanh_derivative_three_quarters x (abs_le.mpr hx'))
    a ⟨ha, by linarith⟩ b ⟨by linarith, hb⟩ hab
  exact h

theorem tanh_lipschitz (a b : ℝ) : |Real.tanh b - Real.tanh a| ≤ |b-a| := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le
    (s := Set.univ) (x := a) (y := b)
    (fun z _ => (hasDerivAt_tanh z).hasDerivWithinAt)
    (fun z _ => by simpa only [Real.norm_eq_abs] using tanh_derivative_norm_le z)
    convex_univ (Set.mem_univ _) (Set.mem_univ _)
  simpa using h

theorem ideal_signed_bounds (d : ℝ) (hd : |d| ≤ 1/4) (tau : Bool) :
    3/8 ≤ -sign tau * idealContrast d tau ∧
      -sign tau * idealContrast d tau ≤ 1/2 := by
  have hdb := abs_le.mp hd
  have hl := tanh_increase_strong (d-1/4) (d+1/4)
    (by linarith) (by linarith) (by linarith)
  have hu := tanh_lipschitz (d-1/4) (d+1/4)
  have he : d+1/4-(d-1/4) = (1/2 : ℝ) := by ring
  rw [he] at hu
  norm_num at hu
  have hu' := abs_le.mp hu
  cases tau <;> norm_num [sign, idealContrast, sub_eq_add_neg] at * <;>
    constructor <;> linarith

theorem training_signed_bounds (k : ℤ) (hk : |k| ≤ 32768) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining k c (alignment tau c) w) :
    3070/16384 ≤ -sign tau * trainingContrast k c (alignment tau c) w ∧
      -sign tau * trainingContrast k c (alignment tau c) w ≤ 11266/16384 := by
  have hi := ideal_signed_bounds (decode k) (decode_initial_bound k hk) tau
  have he := abs_le.mp (goodTraining_estimator_error k hk c tau w hg)
  change -(3/16+1/8192) ≤ trainingContrast k c (alignment tau c) w - idealContrast (decode k) tau ∧
    trainingContrast k c (alignment tau c) w - idealContrast (decode k) tau ≤ 3/16+1/8192 at he
  cases tau <;> norm_num [sign] at * <;> constructor <;> linarith

theorem proposal_tick_identity (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) :
    ((train k i c y w i - k i : ℤ) : ℝ) = -16384 * trainingContrast (k i) c y w := by
  simp only [train, write_selected, Int.cast_sub, trainingContrast, contrast]
  ring

theorem good_tick_bounds (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w) :
    3070 ≤ signZ tau * (train k i c (alignment tau c) w i - k i) ∧
      signZ tau * (train k i c (alignment tau c) w i - k i) ≤ 11266 := by
  have h := training_signed_bounds (k i) (hk i) c tau w hg
  have he := proposal_tick_identity k i c (alignment tau c) w
  have he' : ((signZ tau * (train k i c (alignment tau c) w i - k i) : ℤ) : ℝ) =
      16384 * (-sign tau * trainingContrast (k i) c (alignment tau c) w) := by
    rw [Int.cast_mul, signZ_cast, he]
    ring
  have hl : (3070 : ℝ) ≤
      ((signZ tau * (train k i c (alignment tau c) w i - k i) : ℤ) : ℝ) := by
    rw [he']
    linarith [h.1]
  have hu : ((signZ tau * (train k i c (alignment tau c) w i - k i) : ℤ) : ℝ) ≤
      (11266 : ℝ) := by
    rw [he']
    linarith [h.2]
  exact ⟨by exact_mod_cast hl, by exact_mod_cast hu⟩

theorem good_proposal_displacement (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w) :
    |train k i c (alignment tau c) w i - k i| ≤ 11266 := by
  have h := good_tick_bounds k hk i c tau w hg
  cases tau <;> norm_num [signZ] at h <;> apply abs_le.mpr <;> constructor <;> omega

theorem interior_good_accepted (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w)
    (hi : |k i| ≤ 21502) : |train k i c (alignment tau c) w i| ≤ 32768 := by
  have h := abs_le.mp (good_proposal_displacement k hk i c tau w hg)
  have hb := abs_le.mp hi
  exact abs_le.mpr (by omega)

theorem accepted_good_improves (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w)
    (ha : |train k i c (alignment tau c) w i| ≤ 32768) (e : Bool) :
    predictionRisk (guardedTrain k i c (alignment tau c) w i) e tau ≤
      predictionRisk (k i) e tau - 1/2048 := by
  rw [accepted_exact k i c (alignment tau c) w ha]
  exact finite_prediction_improves_on_good_estimate k hk i _ _ tau
    (goodTraining_estimator_error (k i) (hk i) c tau w hg) e

theorem accepted_good_nonempty (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w)
    (ha : |train k i c (alignment tau c) w i| ≤ 32768) :
    guardedTrain k i c (alignment tau c) w ≠ k := by
  intro he
  have h := (good_tick_bounds k hk i c tau w hg).1
  rw [← accepted_exact k i c (alignment tau c) w ha, he] at h
  norm_num at h

theorem good_signed_monotone (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w) :
    signZ tau * k i ≤ signZ tau * guardedTrain k i c (alignment tau c) w i := by
  have h := (good_tick_bounds k hk i c tau w hg).1
  unfold guardedTrain
  split_ifs
  · cases tau <;> norm_num [signZ] at * <;> omega
  · exact le_rfl

theorem saturation_requires_high_alignment (k : State) (hk : Initial k) (i : Cell)
    (c tau : Bool) (w : TrainingWords)
    (hg : GoodTraining (k i) c (alignment tau c) w)
    (hs : saturated k i c (alignment tau c) w) :
    21502 < signZ tau * k i := by
  have h := good_tick_bounds k hk i c tau w hg
  have hb := abs_le.mp (hk i)
  have hs' : ¬ (-32768 ≤ train k i c (alignment tau c) w i ∧
      train k i c (alignment tau c) w i ≤ 32768) := by
    simpa only [saturated, abs_le] using hs
  cases tau <;> norm_num [signZ] at * <;> omega

theorem good_progress_or_high (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w) :
    signZ tau * k i + 3070 ≤ signZ tau * guardedTrain k i c (alignment tau c) w i ∨
      21502 < signZ tau * guardedTrain k i c (alignment tau c) w i := by
  by_cases ha : |train k i c (alignment tau c) w i| ≤ 32768
  · left
    rw [accepted_exact k i c (alignment tau c) w ha]
    have h := (good_tick_bounds k hk i c tau w hg).1
    cases tau <;> norm_num [signZ] at * <;> omega
  · right
    rw [rejected_exact k i c (alignment tau c) w ha]
    exact saturation_requires_high_alignment k hk i c tau w hg ha

def balancedRisk (k : ℤ) (tau : Bool) : ℝ :=
  (predictionRisk k false tau + predictionRisk k true tau)/2

theorem balanced_zero (tau : Bool) : balancedRisk 0 tau = 1/2 :=
  zero_polarity_averaged_error tau

theorem balanced_opposite (k : ℤ) (tau : Bool) :
    balancedRisk k (!tau) = 1 - balancedRisk k tau := by
  simp only [balancedRisk, predictionRisk_opposite_task]
  ring

theorem balanced_accepted_improves (k : State) (hk : Initial k) (i : Cell) (c tau : Bool)
    (w : TrainingWords) (hg : GoodTraining (k i) c (alignment tau c) w)
    (ha : |train k i c (alignment tau c) w i| ≤ 32768) :
    balancedRisk (guardedTrain k i c (alignment tau c) w i) tau ≤
      balancedRisk (k i) tau - 1/2048 := by
  have hf := accepted_good_improves k hk i c tau w hg ha false
  have ht := accepted_good_improves k hk i c tau w hg ha true
  unfold balancedRisk
  linarith

theorem signed_parameter_readability (z : ℤ) (hz : |z| ≤ 32768) (tau : Bool)
    (hs : 512 ≤ signZ tau * z) : balancedRisk z tau ≤ 1/2 - 1/2048 := by
  have hd : (1/256 : ℝ) ≤ sign tau * (decode z - decode 0) := by
    have hsr : (512 : ℝ) ≤ sign tau * (z : ℝ) := by
      have hcast : (512 : ℝ) ≤ ((signZ tau * z : ℤ) : ℝ) := by exact_mod_cast hs
      simpa only [Int.cast_mul, signZ_cast] using hcast
    simp only [decode, Int.cast_zero, zero_div, sub_zero]
    nlinarith
  have hi := ideal_risk_improves (decode 0) (decode z)
    (by norm_num [decode]) ((decode_initial_bound z hz).trans (by norm_num)) tau hd
  have hf := predictionRisk_improves 0 z (by norm_num) (hz.trans (by norm_num)) tau false hi
  have ht := predictionRisk_improves 0 z (by norm_num) (hz.trans (by norm_num)) tau true hi
  have h0 := balanced_zero tau
  unfold balancedRisk at *
  linarith

theorem protected_risk_exact (k : State) (i j : Cell) (h : j ≠ i)
    (c y tau : Bool) (w : TrainingWords) :
    balancedRisk (guardedTrain k i c y w j) tau = balancedRisk (k j) tau := by
  rw [other_coordinate k i j h]

theorem repeated_source_mode :
    2*16384*6 = (196608 : ℕ) ∧ 2*16384*6*17 = (3342336 : ℕ) ∧
    1+6*17 = (103 : ℕ) := by norm_num

theorem committed_reciprocal (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) (v u : Cell × Fin 3) :
    primitiveCoupling (guardedTrain k i c y w) (physical_all_paths k hk i c y w) v u =
      primitiveCoupling (guardedTrain k i c y w) (physical_all_paths k hk i c y w) u v :=
  primitiveCoupling_reciprocal _ _ v u

theorem committed_mass (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) :
    (∑ v : Cell × Fin 3, ∑ u : Cell × Fin 3,
      (primitiveCoupling (guardedTrain k i c y w) (physical_all_paths k hk i c y w) v u : ℝ)) = 1 :=
  primitiveCoupling_total_mass _ _

theorem committed_physical_support (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) (v u : Cell × Fin 3)
    (h : ¬ selectedFourEdges i v u) :
    primitiveCoupling (guardedTrain k i c y w) (physical_all_paths k hk i c y w) v u =
      primitiveCoupling k (initial_physical k hk) v u := by
  by_cases ha : |train k i c y w i| ≤ 32768
  · simpa only [accepted_exact k i c y w ha, train] using
      physical_write_support k hk i
        (trainingObservations (k i) c y false (w false))
        (trainingObservations (k i) c y true (w true)) v u h
  · simp only [rejected_exact k i c y w ha]

abbrev Stored := Cell → Fin 65537

def pack (k : State) (hk : Initial k) : Stored := fun i =>
  ⟨(k i + 32768).toNat, by have h := abs_le.mp (hk i); omega⟩

def unpack (s : Stored) : State := fun i => (s i : ℕ) - (32768 : ℤ)

theorem unpack_initial (s : Stored) : Initial (unpack s) := by
  intro i
  have h := (s i).isLt
  unfold unpack
  exact abs_le.mpr (by omega)

theorem unpack_pack (k : State) (hk : Initial k) : unpack (pack k hk) = k := by
  funext i
  have h := abs_le.mp (hk i)
  simp only [unpack, pack]
  omega

theorem pack_unpack (s : Stored) : pack (unpack s) (unpack_initial s) = s := by
  funext i
  apply Fin.ext
  simp only [pack, unpack]
  omega

theorem stored_capacity : Fintype.card Stored = 65537^2 := by
  simp only [Stored, Fintype.card_fun, Fintype.card_fin, Cell]

theorem stored_bits : Fintype.card Stored ≤ 2^34 := by
  rw [stored_capacity]
  norm_num

theorem parameter_rank : Module.finrank ℝ (Cell → ℝ) = 2 := by
  simp [Cell]

end
end Foundation.Rung0.RepeatedAssociationAdmission
