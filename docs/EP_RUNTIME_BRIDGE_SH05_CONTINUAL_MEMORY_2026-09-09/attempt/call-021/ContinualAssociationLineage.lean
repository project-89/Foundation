/- SH05: one finite history-dependent sampled lineage. Unreviewed candidate. -/
import Foundation.Rung0_Substrate.NoisyOscillatorCueReadout

namespace Foundation.Rung0.ContinualAssociationLineage

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open RepeatedAssociationAdmission NoisyOscillatorCueReadout MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

abbrev Job := Cell × Bool

/-- Internal job after physical cue decoding and arrival of an observed outcome. -/
def execute (k : State) (j : Job) (w : TrainingWords) : State :=
  guardedTrain k j.1 false (alignment j.2 false) w

def observe (k : State) (o : Oscillator) (outcome : Bool) (w : TrainingWords) : State :=
  match sense o with
  | none => k
  | some i => execute k (i, outcome) w

theorem observation_refines (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16)
    (outcome : Bool) (w : TrainingWords) :
    observe k (cue i e) outcome w = execute k (i, outcome) w := by
  simp only [observe, sense_cue i e he]

theorem execute_initial (k : State) (hk : Initial k) (j : Job) (w : TrainingWords) :
    Initial (execute k j w) := initial_all_paths k hk j.1 false (alignment j.2 false) w

theorem execute_other (k : State) (j : Job) (w : TrainingWords) (i : Cell) (h : i ≠ j.1) :
    execute k j w i = k i := other_coordinate k j.1 i h false (alignment j.2 false) w

@[reducible] def Tape : ℕ → Type
  | 0 => Unit
  | n+1 => TrainingWords × Tape n

@[reducible] instance tapeMeasurable : (n : ℕ) → MeasurableSpace (Tape n)
  | 0 => inferInstanceAs (MeasurableSpace Unit)
  | n+1 => letI := tapeMeasurable n
    inferInstanceAs (MeasurableSpace (TrainingWords × Tape n))

instance tapeFinite : (n : ℕ) → Finite (Tape n)
  | 0 => inferInstanceAs (Finite Unit)
  | n+1 => letI := tapeFinite n
    inferInstanceAs (Finite (TrainingWords × Tape n))

instance tapeSingleton : (n : ℕ) → MeasurableSingletonClass (Tape n)
  | 0 => inferInstanceAs (MeasurableSingletonClass Unit)
  | n+1 => letI := tapeSingleton n
    inferInstanceAs (MeasurableSingletonClass (TrainingWords × Tape n))

def tapeMeasure : (n : ℕ) → Measure (Tape n)
  | 0 => Measure.dirac ()
  | n+1 => trainingMeasure.prod (tapeMeasure n)

instance tapeProbability (n : ℕ) : IsProbabilityMeasure (tapeMeasure n) := by
  induction n with
  | zero => change IsProbabilityMeasure (Measure.dirac ()); infer_instance
  | succ n ih =>
    letI := ih
    change IsProbabilityMeasure (trainingMeasure.prod (tapeMeasure n))
    infer_instance

def run : (n : ℕ) → State → (Fin n → Job) → Tape n → State
  | 0, k, _, _ => k
  | n+1, k, jobs, words =>
    run n (execute k (jobs 0) words.1) (fun i => jobs i.succ) words.2

def GoodRun : (n : ℕ) → State → (Fin n → Job) → Tape n → Prop
  | 0, _, _, _ => True
  | n+1, k, jobs, words =>
    GoodTraining (k (jobs 0).1) false (alignment (jobs 0).2 false) words.1 ∧
      GoodRun n (execute k (jobs 0) words.1) (fun i => jobs i.succ) words.2

theorem run_initial (n : ℕ) (k : State) (hk : Initial k) (jobs : Fin n → Job) (w : Tape n) :
    Initial (run n k jobs w) := by
  induction n generalizing k with
  | zero => exact hk
  | succ n ih => exact ih _ (execute_initial k hk (jobs 0) w.1) _ _

theorem run_other (n : ℕ) (k : State) (jobs : Fin n → Job) (w : Tape n) (i : Cell)
    (h : ∀ p, i ≠ (jobs p).1) : run n k jobs w i = k i := by
  induction n generalizing k with
  | zero => rfl
  | succ n ih =>
    rw [run, ih _ _ _ (fun p => h p.succ)]
    exact execute_other k (jobs 0) w.1 i (h 0)

/-- State-dependent inputs are integrated over the actual independent tape law. -/
theorem good_run_probability (n : ℕ) (k : State) (hk : Initial k) (jobs : Fin n → Job) :
    (31/32 : ℝ≥0∞)^n ≤ tapeMeasure n {w | GoodRun n k jobs w} := by
  induction n generalizing k with
  | zero => simp [GoodRun, tapeMeasure]
  | succ n ih =>
    let A : Set TrainingWords :=
      {w | GoodTraining (k (jobs 0).1) false (alignment (jobs 0).2 false) w}
    have hA : MeasurableSet A := (Set.toFinite A).measurableSet
    have hp : (31/32 : ℝ≥0∞) ≤ trainingMeasure A :=
      goodTraining_probability _ _ _
    have hi : ∀ w : TrainingWords,
        (31/32 : ℝ≥0∞)^n ≤ tapeMeasure n
          {v | GoodRun n (execute k (jobs 0) w) (fun i => jobs i.succ) v} :=
      fun w => ih _ (execute_initial k hk (jobs 0) w) _
    change (31/32 : ℝ≥0∞)^(n+1) ≤ (trainingMeasure.prod (tapeMeasure n))
      {w : TrainingWords × Tape n | GoodRun (n+1) k jobs w}
    rw [Measure.prod_apply (Set.toFinite _).measurableSet]
    calc
      (31/32 : ℝ≥0∞)^(n+1) = (31/32 : ℝ≥0∞)^n * (31/32) := pow_succ _ _
      _ ≤ (31/32 : ℝ≥0∞)^n * trainingMeasure A := mul_le_mul_left' hp _
      _ = ∫⁻ w, A.indicator (fun _ => (31/32 : ℝ≥0∞)^n) w ∂trainingMeasure :=
        (lintegral_indicator_const hA _).symm
      _ ≤ ∫⁻ w, tapeMeasure n (Prod.mk w ⁻¹' {t | GoodRun (n+1) k jobs t})
          ∂trainingMeasure := by
        apply lintegral_mono
        intro w
        by_cases hw : w ∈ A
        · rw [Set.indicator_of_mem hw]
          have he : Prod.mk w ⁻¹' {t | GoodRun (n+1) k jobs t} =
              {v | GoodRun n (execute k (jobs 0) w) (fun i => jobs i.succ) v} := by
            ext v
            simp only [Set.mem_preimage, Set.mem_setOf_eq, GoodRun]
            exact and_iff_right hw
          change (31/32 : ℝ≥0∞)^n ≤ tapeMeasure n (Prod.mk w ⁻¹' {t | GoodRun (n+1) k jobs t})
          rw [he]
          exact hi w
        · rw [Set.indicator_of_notMem hw]
          exact bot_le

theorem first_three_probability (k : State) (hk : Initial k) (jobs : Fin 3 → Job) :
    (29/32 : ℝ≥0∞) ≤ tapeMeasure 3 {w | GoodRun 3 k jobs w} := by
  apply le_trans _ (good_run_probability 3 k hk jobs)
  apply (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mp
  norm_num

theorem eight_probability (k : State) (hk : Initial k) (jobs : Fin 8 → Job) :
    (3/4 : ℝ≥0∞) ≤ tapeMeasure 8 {w | GoodRun 8 k jobs w} := by
  apply le_trans _ (good_run_probability 8 k hk jobs)
  apply (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mp
  norm_num

def revisionJobs (n : ℕ) (tau : Bool) : Fin n → Job := fun _ => (0, tau)

theorem repeated_signed_lower (n : ℕ) (k : State) (hk : Initial k) (tau : Bool)
    (w : Tape n) (hg : GoodRun n k (revisionJobs n tau) w) :
    min (signZ tau * k 0 + 3070*(n : ℤ)) 21503 ≤
      signZ tau * run n k (revisionJobs n tau) w 0 := by
  induction n generalizing k with
  | zero => simpa [run] using min_le_left (signZ tau * k 0) (21503 : ℤ)
  | succ n ih =>
    have hi := ih (execute k (0,tau) w.1) (execute_initial k hk (0,tau) w.1) w.2 hg.2
    have hs := good_progress_or_high k hk 0 false tau w.1 hg.1
    change min (signZ tau*k 0+3070*((n+1 : ℕ) : ℤ)) 21503 ≤
      signZ tau * run n (execute k (0,tau) w.1) (revisionJobs n tau) w.2 0
    change signZ tau*k 0+3070 ≤ signZ tau*execute k (0,tau) w.1 0 ∨
      21502 < signZ tau*execute k (0,tau) w.1 0 at hs
    omega

theorem eight_revision_endpoint (k : State) (hk : Initial k) (tau : Bool)
    (hb : -22532 ≤ signZ tau * k 0) (w : Tape 8)
    (hg : GoodRun 8 k (revisionJobs 8 tau) w) :
    2028 ≤ signZ tau * run 8 k (revisionJobs 8 tau) w 0 := by
  have h := repeated_signed_lower 8 k hk tau w hg
  norm_num at h
  omega

theorem eight_revision_readable (k : State) (hk : Initial k) (tau : Bool)
    (hb : -22532 ≤ signZ tau * k 0) (w : Tape 8)
    (hg : GoodRun 8 k (revisionJobs 8 tau) w) :
    balancedRisk (run 8 k (revisionJobs 8 tau) w 0) tau ≤ 1/2-1/2048 := by
  apply signed_parameter_readability _ (run_initial 8 k hk _ w 0) tau
  have h := eight_revision_endpoint k hk tau hb w hg
  omega

def acquisitionJobs (target : Successor) : Fin 3 → Job :=
  ![(0,target 0), (0,target 0), (1,target 1)]
def afterA (target : Successor) (w : Tape 3) : State := execute zero (0,target 0) w.1
def afterAA (target : Successor) (w : Tape 3) : State :=
  execute (afterA target w) (0,target 0) w.2.1
def afterB (target : Successor) (w : Tape 3) : State :=
  execute (afterAA target w) (1,target 1) w.2.2.1
def GoodLearning (target : Successor) (w : Tape 3) : Prop :=
  GoodRun 3 zero (acquisitionJobs target) w

theorem acquisition_run (target : Successor) (w : Tape 3) :
    run 3 zero (acquisitionJobs target) w = afterB target w := rfl

theorem good_learning_parts (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    GoodTraining 0 false (alignment (target 0) false) w.1 ∧
    GoodTraining (afterA target w 0) false (alignment (target 0) false) w.2.1 ∧
    GoodTraining (afterAA target w 1) false (alignment (target 1) false) w.2.2.1 :=
  ⟨hg.1, hg.2.1, hg.2.2.1⟩

theorem afterA_initial (target : Successor) (w : Tape 3) : Initial (afterA target w) :=
  execute_initial zero zero_initial _ _
theorem afterAA_initial (target : Successor) (w : Tape 3) : Initial (afterAA target w) :=
  execute_initial _ (afterA_initial target w) _ _
theorem afterB_initial (target : Successor) (w : Tape 3) : Initial (afterB target w) :=
  execute_initial _ (afterAA_initial target w) _ _

theorem afterAA_untrained_B (target : Successor) (w : Tape 3) : afterAA target w 1 = 0 := by
  rw [afterAA, execute_other _ _ _ 1 (by norm_num), afterA,
    execute_other _ _ _ 1 (by norm_num)]
  rfl

theorem first_A_accepted (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    |train zero 0 false (alignment (target 0) false) w.1 0| ≤ 32768 :=
  interior_good_accepted zero zero_initial 0 false (target 0) w.1 hg.1 (by norm_num [zero])

theorem first_A_bound (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    |afterA target w 0| ≤ 11266 := by
  have h := good_proposal_displacement zero zero_initial 0 false (target 0) w.1 hg.1
  simpa only [afterA, execute, accepted_exact _ _ _ _ _ (first_A_accepted target w hg),
    zero, sub_zero] using h

theorem second_A_accepted (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    |train (afterA target w) 0 false (alignment (target 0) false) w.2.1 0| ≤ 32768 :=
  interior_good_accepted _ (afterA_initial target w) 0 false (target 0) w.2.1 hg.2.1
    ((first_A_bound target w hg).trans (by norm_num))

theorem second_A_bound (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    |afterAA target w 0| ≤ 22532 := by
  have h := abs_le.mp (good_proposal_displacement _ (afterA_initial target w)
    0 false (target 0) w.2.1 hg.2.1)
  have h0 := abs_le.mp (first_A_bound target w hg)
  rw [afterAA, execute, accepted_exact _ _ _ _ _ (second_A_accepted target w hg)]
  exact abs_le.mpr (by omega)

theorem first_A_score (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    balancedRisk (afterA target w 0) (target 0) ≤ 1/2-1/2048 := by
  have h := balanced_accepted_improves zero zero_initial 0 false (target 0) w.1 hg.1
    (first_A_accepted target w hg)
  simpa only [afterA, execute, zero, balanced_zero] using h

theorem second_A_score (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    balancedRisk (afterAA target w 0) (target 0) ≤ 1/2-2/2048 := by
  have h := balanced_accepted_improves _ (afterA_initial target w) 0 false (target 0)
    w.2.1 hg.2.1 (second_A_accepted target w hg)
  change balancedRisk (afterAA target w 0) (target 0) ≤
    balancedRisk (afterA target w 0) (target 0)-1/2048 at h
  linarith [first_A_score target w hg]

theorem reinforcement_nonempty (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    afterAA target w ≠ afterA target w :=
  accepted_good_nonempty _ (afterA_initial target w) 0 false (target 0) w.2.1 hg.2.1
    (second_A_accepted target w hg)

theorem B_accepted (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    |train (afterAA target w) 1 false (alignment (target 1) false) w.2.2.1 1| ≤ 32768 := by
  apply interior_good_accepted _ (afterAA_initial target w) 1 false (target 1) w.2.2.1 hg.2.2.1
  rw [afterAA_untrained_B]
  norm_num

theorem B_acquisition_improves (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    balancedRisk (afterB target w 1) (target 1) ≤
      balancedRisk (afterAA target w 1) (target 1)-1/2048 :=
  balanced_accepted_improves _ (afterAA_initial target w) 1 false (target 1) w.2.2.1 hg.2.2.1
    (B_accepted target w hg)

theorem B_score (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    balancedRisk (afterB target w 1) (target 1) ≤ 1/2-1/2048 := by
  have h := B_acquisition_improves target w hg
  simpa only [afterAA_untrained_B, balanced_zero] using h

theorem B_retains_A (target : Successor) (w : Tape 3) : afterB target w 0 = afterAA target w 0 :=
  execute_other _ (1,target 1) _ 0 (by norm_num)

def restart (k : State) (hk : Initial k) : State := unpack (pack k hk)
theorem restart_current (k : State) (hk : Initial k) : restart k hk = k := unpack_pack k hk

theorem restart_then_B (target : Successor) (w : Tape 3) :
    execute (restart (afterAA target w) (afterAA_initial target w)) (1,target 1) w.2.2.1 =
      afterB target w := by rw [restart_current]; rfl

theorem acquisition_probability (target : Successor) :
    (29/32 : ℝ≥0∞) ≤ tapeMeasure 3 {w | GoodLearning target w} :=
  first_three_probability zero zero_initial (acquisitionJobs target)

theorem revised_A_score (target : Successor) (w : Tape 3) (hg : GoodLearning target w)
    (r : Tape 8) (hr : GoodRun 8 (afterB target w) (revisionJobs 8 (!(target 0))) r) :
    balancedRisk (run 8 (afterB target w) (revisionJobs 8 (!(target 0))) r 0) (!(target 0)) ≤
      1/2-1/2048 := by
  apply eight_revision_readable _ (afterB_initial target w) (!(target 0)) _ r hr
  have h := abs_le.mp (second_A_bound target w hg)
  rw [B_retains_A]
  cases target 0 <;> norm_num [signZ] <;> omega

theorem every_revision_prefix_retains_B (n : ℕ) (k : State) (tau : Bool) (r : Tape n) :
    run n k (revisionJobs n tau) r 1 = k 1 :=
  run_other n k _ r 1 (by intro p; norm_num [revisionJobs])

end
end Foundation.Rung0.ContinualAssociationLineage
