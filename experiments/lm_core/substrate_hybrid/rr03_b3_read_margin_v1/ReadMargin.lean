import experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1.BankController

/- RR03-B3. Focused qualification supplies the exact B1 source prefix instead
   of rebuilding a B1 module. No population margin or tape law is assumed true
   of Python. All subsequent guarantees retain their explicit premises. -/
namespace Foundation.Rung0.RR03ReadMargin

open RR03BankController MeasureTheory ProbabilityTheory
noncomputable section

abbrev Trial := Fin 6 → BoundedLocalAssociationLearning.Innovation
abbrev ReadWords := Fin 8192 → Trial
abbrev Schedule (n : ℕ) := Fin 8192 → Fin n × Bool

def roundRobin {n m : ℕ} (hm : 0 < m) (active : Fin m → Fin n × Bool) : Schedule n :=
  fun j => active ⟨j.val % m, Nat.mod_lt _ hm⟩

def argument (x : ℤ) (positive : Bool) : ℤ :=
  -BoundedLocalAssociationLearning.signZ positive * x

def positiveSample (x : ℤ) (positive : Bool) (w : Trial) : ℝ :=
  if ExecutableAssociationKernel.endpoint (argument x positive) w then 0 else 1

def positiveMean (x : ℤ) (positive : Bool) : ℝ :=
  BoundedLocalAssociationLearning.predictionRisk (argument x positive) true true

def bankMean {n : ℕ} (k : Bank n) (s : Schedule n) : ℝ :=
  (∑ j, positiveMean (k (s j).1) (s j).2) / 8192

def coordinateDrift (x y : ℤ) (positive : Bool) : ℝ :=
  (63 / (64 * 65536) : ℝ) *
    |(BoundedLocalAssociationLearning.cutoff (argument y positive) : ℝ) -
      (BoundedLocalAssociationLearning.cutoff (argument x positive) : ℝ)|

def displacement {n : ℕ} (k l : Bank n) (s : Schedule n) : ℝ :=
  (∑ j, coordinateDrift (k (s j).1) (l (s j).1) (s j).2) / 8192

def cumulative {n : ℕ} (enabled : Bool) (s : Schedule n) (k : Bank n) :
    List (RR03BankController.Input n) → ℝ
  | [] => 0
  | x :: xs =>
    let l := step enabled k x.cue x.observed x.words
    displacement k l s + cumulative enabled s l xs

def positives {n : ℕ} (k : Bank n) (s : Schedule n) (w : ReadWords) : ℕ :=
  ∑ j, if ExecutableAssociationKernel.endpoint (argument (k (s j).1) (s j).2) (w j)
    then 0 else 1

def fraction (p : ℕ) : ℝ := (p : ℝ) / 8192

def classify (p : ℕ) : Option Bool :=
  if 128 * p > 64 * 8192 then some true
  else if 128 * p < 62 * 8192 then some false else none

theorem argument_bound (x : ℤ) (hx : |x| ≤ 32768) (positive : Bool) :
    |argument x positive| ≤ 65536 := by
  cases positive <;>
    simp only [argument, BoundedLocalAssociationLearning.signZ, Bool.false_eq_true,
      ↓reduceIte, neg_neg, one_mul, neg_mul, abs_neg] <;> omega

theorem positive_sample_refines (x : ℤ) (positive : Bool) (w : Trial) :
    positiveSample x positive w = BoundedLocalAssociationLearning.loss true
      (BoundedLocalAssociationLearning.predict (argument x positive) true w) := by
  simp only [positiveSample, BoundedLocalAssociationLearning.predict,
    BoundedLocalAssociationLearning.signZ, ↓reduceIte, mul_one,
    ← ExecutableAssociationKernel.endpoint_refines,
    BoundedLocalAssociationLearning.loss, BoundedLocalAssociationLearning.sign,
    ↓reduceIte, one_mul]
  cases ExecutableAssociationKernel.endpoint (argument x positive) w <;> norm_num

theorem positive_mean_formula (x : ℤ) (hx : |x| ≤ 32768) (positive : Bool) :
    positiveMean x positive = (63 / 64 : ℝ) *
      (1 - (BoundedLocalAssociationLearning.cutoff (argument x positive) : ℝ) / 65536) := by
  unfold positiveMean
  rw [BoundedLocalAssociationLearning.predictionRisk_formula _
    (argument_bound x hx positive) true true]
  norm_num [BoundedLocalAssociationLearning.alignment, BoundedLocalAssociationLearning.sign,
    BoundedLocalAssociationLearning.signZ, BoundedLocalAssociationLearning.samplerProbability] <;> ring

theorem positive_mean_is_actual_readout (x : ℤ) (positive : Bool) :
    (∫ w, positiveSample x positive w
      ∂BoundedLocalAssociationLearning.stepProductMeasure 6) = positiveMean x positive := by
  simpa [positiveMean, positive_sample_refines, BoundedLocalAssociationLearning.alignment] using
    BoundedLocalAssociationLearning.predictionRisk_is_actual_readout
      (argument x positive) true true

theorem coordinate_cutoff_displacement (x y : ℤ) (hx : |x| ≤ 32768)
    (hy : |y| ≤ 32768) (positive : Bool) :
    |positiveMean y positive - positiveMean x positive| = coordinateDrift x y positive := by
  rw [positive_mean_formula y hy positive, positive_mean_formula x hx positive]
  have h : (63 / 64 : ℝ) *
      (1 - (BoundedLocalAssociationLearning.cutoff (argument y positive) : ℝ) / 65536) -
      (63 / 64 : ℝ) *
      (1 - (BoundedLocalAssociationLearning.cutoff (argument x positive) : ℝ) / 65536) =
      -(63 / (64 * 65536) : ℝ) *
      ((BoundedLocalAssociationLearning.cutoff (argument y positive) : ℝ) -
       (BoundedLocalAssociationLearning.cutoff (argument x positive) : ℝ)) := by ring
  rw [h, abs_mul]
  norm_num [coordinateDrift]

theorem mean_displacement_bound {n : ℕ} (k l : Bank n) (hk : Bounded k)
    (hl : Bounded l) (s : Schedule n) :
    |bankMean l s - bankMean k s| ≤ displacement k l s := by
  unfold bankMean displacement
  rw [← sub_div, ← Finset.sum_sub_distrib, abs_div]
  rw [abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 8192)]
  apply (div_le_div_iff_of_pos_right (by norm_num : (0 : ℝ) < 8192)).2
  calc
    |∑ j, (positiveMean (l (s j).1) (s j).2 - positiveMean (k (s j).1) (s j).2)| ≤
        ∑ j, |positiveMean (l (s j).1) (s j).2 - positiveMean (k (s j).1) (s j).2| :=
      Finset.abs_sum_le_sum_abs _ _
    _ = _ := by
      apply Finset.sum_congr rfl
      intro j _
      exact coordinate_cutoff_displacement _ _ (hk _) (hl _) _

theorem same_coordinates_same_mean {n : ℕ} (k l : Bank n) (s : Schedule n)
    (same : ∀ j, l (s j).1 = k (s j).1) : bankMean l s = bankMean k s := by
  unfold bankMean
  apply congrArg (fun r : ℝ => r / 8192)
  apply Finset.sum_congr rfl
  intro j _
  rw [same j]

theorem disjoint_proposal_mean {n : ℕ} (k : Bank n) (writer : Cue n)
    (observed : Bool) (words : Fin n → BoundedLocalAssociationLearning.TrainingWords)
    (s : Schedule n) (disjoint : ∀ j, writer (s j).1 = none) :
    bankMean (proposal k writer observed words) s = bankMean k s := by
  apply same_coordinates_same_mean
  intro j
  exact zero_support_locality k writer observed words (s j).1 (disjoint j)

theorem proposal_overlap_displacement {n : ℕ} (k : Bank n) (hk : Bounded k)
    (writer : Cue n) (observed : Bool)
    (words : Fin n → BoundedLocalAssociationLearning.TrainingWords) (s : Schedule n) :
    |bankMean (proposal k writer observed words) s - bankMean k s| ≤
      (∑ j, if writer (s j).1 = none then 0 else
        coordinateDrift (k (s j).1) (proposal k writer observed words (s j).1) (s j).2) / 8192 := by
  have h := mean_displacement_bound k (proposal k writer observed words) hk
    (proposal_bounded k hk writer observed words) s
  have he : displacement k (proposal k writer observed words) s =
      (∑ j, if writer (s j).1 = none then 0 else
        coordinateDrift (k (s j).1) (proposal k writer observed words (s j).1) (s j).2) / 8192 := by
    unfold displacement
    apply congrArg (fun r : ℝ => r / 8192)
    apply Finset.sum_congr rfl
    intro j _
    by_cases hj : writer (s j).1 = none
    · rw [if_pos hj, zero_support_locality k writer observed words (s j).1 hj]
      simp [coordinateDrift]
    · rw [if_neg hj]
  rw [he] at h
  exact h

theorem step_mean_displacement {n : ℕ} (enabled : Bool) (k : Bank n)
    (hk : Bounded k) (x : RR03BankController.Input n) (s : Schedule n) :
    |bankMean (step enabled k x.cue x.observed x.words) s - bankMean k s| ≤
      displacement k (step enabled k x.cue x.observed x.words) s :=
  mean_displacement_bound k _ hk (step_bounded enabled k hk x.cue x.observed x.words) s

theorem run_mean_displacement {n : ℕ} (enabled : Bool) (s : Schedule n)
    (xs : List (RR03BankController.Input n)) (k : Bank n) (hk : Bounded k) :
    |bankMean (run enabled k xs) s - bankMean k s| ≤ cumulative enabled s k xs := by
  induction xs generalizing k with
  | nil => simp [run, cumulative]
  | cons x xs ih =>
    let l := step enabled k x.cue x.observed x.words
    have hl : Bounded l := step_bounded enabled k hk x.cue x.observed x.words
    have htail := ih l hl
    have hstep := step_mean_displacement enabled k hk x s
    have ht := abs_sub_le (bankMean (run enabled l xs) s) (bankMean l s) (bankMean k s)
    change |bankMean (run enabled l xs) s - bankMean k s| ≤
      displacement k l s + cumulative enabled s l xs
    change |bankMean l s - bankMean k s| ≤ displacement k l s at hstep
    linarith

theorem cumulative_nonnegative {n : ℕ} (enabled : Bool) (s : Schedule n)
    (xs : List (RR03BankController.Input n)) (k : Bank n) :
    0 ≤ cumulative enabled s k xs := by
  induction xs generalizing k with
  | nil => exact le_rfl
  | cons x xs ih =>
    change 0 ≤ displacement k (step enabled k x.cue x.observed x.words) s +
      cumulative enabled s (step enabled k x.cue x.observed x.words) xs
    apply add_nonneg _ (ih _)
    unfold displacement
    apply div_nonneg _ (by norm_num)
    apply Finset.sum_nonneg
    intro j _
    exact mul_nonneg (by norm_num) (abs_nonneg _)

theorem same_tape_cutoff_identity {n : ℕ} (k l : Bank n) (s : Schedule n)
    (w : ReadWords)
    (same : ∀ j, BoundedLocalAssociationLearning.cutoff (argument (k (s j).1) (s j).2) =
      BoundedLocalAssociationLearning.cutoff (argument (l (s j).1) (s j).2)) :
    positives k s w = positives l s w := by
  unfold positives
  apply Finset.sum_congr rfl
  intro j _
  have hstep : ExecutableAssociationKernel.lazyStep (argument (k (s j).1) (s j).2) =
      ExecutableAssociationKernel.lazyStep (argument (l (s j).1) (s j).2) := by
    funext b u
    simp only [ExecutableAssociationKernel.lazyStep, ExecutableAssociationKernel.resample,
      ExecutableAssociationKernel.cutoff_refines, same j]
    exact Eq.refl _
  simp only [ExecutableAssociationKernel.endpoint, ExecutableAssociationKernel.replay, hstep]
  exact Eq.refl _

theorem zero_mean {n : ℕ} (s : Schedule n) : bankMean (fun _ => 0) s = 63 / 128 := by
  have h (b : Bool) : positiveMean 0 b = (63 / 128 : ℝ) := by
    have hz := BoundedLocalAssociationLearning.zero_sampler
    unfold BoundedLocalAssociationLearning.samplerProbability at hz
    rw [positive_mean_formula 0 (by norm_num) b]
    simp only [argument, mul_zero]
    rw [hz]
    norm_num
  simp [bankMean, h] <;> norm_num

theorem classify_true_iff (p : ℕ) : classify p = some true ↔ 128 * p > 64 * 8192 := by
  unfold classify
  split_ifs <;> simp_all

theorem classify_false_iff (p : ℕ) : classify p = some false ↔ 128 * p < 62 * 8192 := by
  unfold classify
  split_ifs <;> simp_all <;> omega

theorem true_margin_preserved (before after drift error : ℝ) (p : ℕ)
    (hd : |after - before| ≤ drift) (he : |fraction p - after| ≤ error)
    (margin : (1 / 2 : ℝ) + drift + error < before) : classify p = some true := by
  have hd' := abs_le.mp hd
  have he' := abs_le.mp he
  have hp : (1 / 2 : ℝ) < fraction p := by linarith
  have hr : (128 : ℝ) * (p : ℝ) > 64 * 8192 := by
    unfold fraction at hp
    linarith
  exact (classify_true_iff p).2 (by exact_mod_cast hr)

theorem false_margin_preserved (before after drift error : ℝ) (p : ℕ)
    (hd : |after - before| ≤ drift) (he : |fraction p - after| ≤ error)
    (margin : before + drift + error < (62 / 128 : ℝ)) : classify p = some false := by
  have hd' := abs_le.mp hd
  have he' := abs_le.mp he
  have hp : fraction p < (62 / 128 : ℝ) := by linarith
  have hr : (128 : ℝ) * (p : ℝ) < 62 * 8192 := by
    unfold fraction at hp
    linarith
  exact (classify_false_iff p).2 (by exact_mod_cast hr)

theorem run_true_margin_preserved {n : ℕ} (enabled : Bool) (s : Schedule n)
    (xs : List (RR03BankController.Input n)) (k : Bank n) (hk : Bounded k)
    (w : ReadWords) (error : ℝ)
    (he : |fraction (positives (run enabled k xs) s w) - bankMean (run enabled k xs) s| ≤ error)
    (margin : (1 / 2 : ℝ) + cumulative enabled s k xs + error < bankMean k s) :
    classify (positives (run enabled k xs) s w) = some true :=
  true_margin_preserved _ _ _ _ _ (run_mean_displacement enabled s xs k hk) he margin

theorem run_false_margin_preserved {n : ℕ} (enabled : Bool) (s : Schedule n)
    (xs : List (RR03BankController.Input n)) (k : Bank n) (hk : Bounded k)
    (w : ReadWords) (error : ℝ)
    (he : |fraction (positives (run enabled k xs) s w) - bankMean (run enabled k xs) s| ≤ error)
    (margin : bankMean k s + cumulative enabled s k xs + error < (62 / 128 : ℝ)) :
    classify (positives (run enabled k xs) s w) = some false :=
  false_margin_preserved _ _ _ _ _ (run_mean_displacement enabled s xs k hk) he margin

theorem identical_population_opposite_margin_obstruction {n : ℕ} (k : Bank n)
    (s : Schedule n) : ¬ ((1 / 2 : ℝ) < bankMean k s ∧ bankMean k s < 62 / 128) := by
  intro h
  linarith [h.1, h.2]

#print axioms argument_bound
#print axioms positive_sample_refines
#print axioms positive_mean_formula
#print axioms positive_mean_is_actual_readout
#print axioms coordinate_cutoff_displacement
#print axioms mean_displacement_bound
#print axioms same_coordinates_same_mean
#print axioms disjoint_proposal_mean
#print axioms proposal_overlap_displacement
#print axioms step_mean_displacement
#print axioms run_mean_displacement
#print axioms cumulative_nonnegative
#print axioms same_tape_cutoff_identity
#print axioms zero_mean
#print axioms classify_true_iff
#print axioms classify_false_iff
#print axioms true_margin_preserved
#print axioms false_margin_preserved
#print axioms run_true_margin_preserved
#print axioms run_false_margin_preserved
#print axioms identical_population_opposite_margin_obstruction

end
end Foundation.Rung0.RR03ReadMargin
