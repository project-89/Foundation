/-
SH-04a author candidate. Frozen-parameter finite following, with fresh balanced
query polarity. A tiny per-hop advantage is not accurate long-horizon planning.
The scoring map appears in the evaluator, never in the physical controller.
-/
import Foundation.Rung0_Substrate.BoundedSuccessorActuation

namespace Foundation.Rung0.FiniteSuccessorTrajectories

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

structure Reached where
  phase : FreePhases
  current : Bool

abbrev Query := Bool × (Fin 6 → Innovation)

/-- Only a measured output determines the next address. K is a frozen parameter. -/
def hop (k : State) (s : Reached) (r : Query) (e : Errors) : Reached :=
  let after := physicalHop k s.phase s.current r.1 r.2 e
  ⟨after, readLabel (after (address s.current))⟩

def physicalRun (k : State) (s : Reached) (r : ℕ → Query) (e : ℕ → Errors) : ℕ → Reached
  | 0 => s
  | n+1 => hop k (physicalRun k s r e n) (r n) (e n)

def sampledRun (k : State) (start : Bool) (r : ℕ → Query) : ℕ → Bool
  | 0 => start
  | n+1 => readSuccessor k (sampledRun k start r n) (r n).1 (r n).2

/-- Exact-phase admission checks the decoder domain and prediction margin.
Failure produces no next active state. This is not a noisy-sensor or full Nursery runtime. -/
def safeHop (k : State) (s : Reached) (r : Query) (e : Errors) : Option Reached :=
  let after := hop k s r e
  if Admissible (after.phase (address s.current)) ∧
      7/64 ≤ signedMargin (readSuccessor k s.current r.1 r.2)
      (after.phase (address s.current)) then some after else none

def safeRun (k : State) (s : Reached) (r : ℕ → Query) (e : ℕ → Errors) : ℕ → Option Reached
  | 0 => some s
  | n+1 => (safeRun k s r e n).bind (fun previous => safeHop k previous (r n) (e n))

theorem safe_hop_admits_bounded (k : State) (s : Reached) (r : Query)
    (e : Errors) (he : SmallErrors e) : safeHop k s r e = some (hop k s r e) := by
  have hm := actuation_margin _ (queried_selected_admissible k s.phase s.current r.1 r.2)
    (readSuccessor k s.current r.1 r.2) e he
  have hg : 7/64 ≤ signedMargin (readSuccessor k s.current r.1 r.2)
      ((hop k s r e).phase (address s.current)) := by
    simpa [hop, physicalHop, move] using (show 7/64 ≤ signedMargin
      (readSuccessor k s.current r.1 r.2)
      (actuate (queried k s.phase s.current r.1 r.2 (address s.current))
        (readSuccessor k s.current r.1 r.2) e) by linarith)
  have ha : Admissible ((hop k s r e).phase (address s.current)) := by
    simpa [hop, physicalHop, move] using
      actuation_invariant _ (queried_selected_admissible k s.phase s.current r.1 r.2)
        (readSuccessor k s.current r.1 r.2) e he
  exact if_pos (And.intro ha hg)

theorem safe_hop_rejects_domain (k : State) (s : Reached) (r : Query) (e : Errors)
    (h : ¬ Admissible ((hop k s r e).phase (address s.current))) :
    safeHop k s r e = none := by
  have hg : ¬ (Admissible ((hop k s r e).phase (address s.current)) ∧
      7/64 ≤ signedMargin (readSuccessor k s.current r.1 r.2)
        ((hop k s r e).phase (address s.current))) := fun hg => h hg.1
  exact if_neg hg

theorem safe_hop_rejects_winding (k : State) (s : Reached) :
    safeHop k s (true, fun _ => (true,0)) ![0,-1] = none := by
  have hp : predict (k (address s.current)) true (fun _ => (true,0)) = true := rfl
  have hr : readSuccessor k s.current true (fun _ => (true,0)) = true := rfl
  apply safe_hop_rejects_domain
  norm_num [hop, physicalHop, move, queried, hp, hr, actuate, servoStep, target, Admissible]

theorem safe_run_equals_physical (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (he : ∀ n, SmallErrors (e n)) (n : ℕ) :
    safeRun k s r e n = some (physicalRun k s r e n) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [safeRun, ih, Option.bind_some, physicalRun,
      safe_hop_admits_bounded k _ _ _ (he n)]

theorem failed_safe_run_absorbing (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (n : ℕ) (h : safeRun k s r e n = none) :
    safeRun k s r e (n+1) = none := by simp [safeRun, h]

theorem actual_reached_history (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (he : ∀ n, SmallErrors (e n)) (n : ℕ) :
    (physicalRun k s r e n).current = sampledRun k s.current r n := by
  induction n with
  | zero => rfl
  | succ n ih =>
      change readLabel (physicalHop k _ _ _ _ _ _) = _
      rw [physical_hop_prediction k _ _ _ _ _ (he n)]
      simp only [sampledRun, ih]

theorem hop_phase_invariant (k : State) (s : Reached)
    (hs : ∀ i, Admissible (s.phase i)) (r : Query) (e : Errors) (he : SmallErrors e) :
    ∀ i, Admissible ((hop k s r e).phase i) := by
  intro i
  by_cases hi : i = address s.current
  · subst i
    simpa [hop, physicalHop, move] using
      actuation_invariant _ (queried_selected_admissible k s.phase s.current r.1 r.2)
        (readSuccessor k s.current r.1 r.2) e he
  · simpa [hop, physical_hop_protected k s.phase s.current r.1 r.2 e i hi] using hs i

theorem finite_phase_invariant (k : State) (s : Reached)
    (hs : ∀ i, Admissible (s.phase i)) (r : ℕ → Query) (e : ℕ → Errors)
    (he : ∀ n, SmallErrors (e n)) (n : ℕ) :
    ∀ i, Admissible ((physicalRun k s r e n).phase i) := by
  induction n with
  | zero => exact hs
  | succ n ih => exact hop_phase_invariant k _ ih _ _ (he n)

theorem hop_noise_shadow (k : State) (s ideal : Reached) (hcurrent : s.current = ideal.current)
    (hphase : ∀ i, |s.phase i-ideal.phase i| ≤ 3/64) (r : Query) (e : Errors)
    (he : SmallErrors e) : ∀ i,
    |(hop k s r e).phase i-(hop k ideal r (fun _ => 0)).phase i| ≤ 3/64 := by
  intro i
  by_cases hi : i = address s.current
  · subst i
    simpa [hop, physicalHop, move, queried, hcurrent] using
      actuation_noise_error (target (predict (k (address ideal.current)) r.1 r.2))
        (readSuccessor k ideal.current r.1 r.2) e he
  · have hi' : i ≠ address ideal.current := by simpa [hcurrent] using hi
    simpa [hop, physicalHop, move, queried, hi, hi'] using hphase i

/-- Native query reset prevents phase-write error from accumulating without bound.
This compares the same words and reached-address law, not two different tasks. -/
theorem finite_noise_shadow (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (he : ∀ n, SmallErrors (e n)) (n : ℕ) : ∀ i,
    |(physicalRun k s r e n).phase i-
      (physicalRun k s r (fun _ _ => 0) n).phase i| ≤ 3/64 := by
  induction n with
  | zero => intro i; norm_num [physicalRun]
  | succ n ih =>
      apply hop_noise_shadow k _ _ _ ih _ _ (he n)
      rw [actual_reached_history k s r e he n,
        actual_reached_history k s r (fun _ _ => 0) (by intro t j; norm_num) n]

/-- The literal finite query kernel, not an equilibrium replacement. -/
def queryLaw (k : State) (previous c : Bool) : PMF Bool :=
  (trialLaw (k (address previous)*signZ c) 6).map (alignment c)

def kernel (k : State) (previous : Bool) : PMF Bool :=
  (PMF.uniformOfFintype Bool).bind (queryLaw k previous)

theorem physical_query_law (k : State) (x : FreePhases) (previous c : Bool)
    (e : Errors) (he : SmallErrors e) :
    (stepProductMeasure 6).map
      (fun w => readLabel (physicalHop k x previous c w e (address previous))) =
      (queryLaw k previous c).toMeasure := by
  have h : (fun w => readLabel (physicalHop k x previous c w e (address previous))) =
      alignment c ∘ predict (k (address previous)) c := by
    funext w
    exact physical_hop_prediction k x previous c w e he
  rw [h, ← Measure.map_map (measurable_of_finite _) (measurable_of_finite _),
    prediction_product_law]
  exact PMF.toMeasure_map (alignment c) _ (measurable_of_finite _)

theorem query_correct_mass (k : State) (previous c y : Bool) :
    1-(queryLaw k previous c y).toReal = predictionRisk (k (address previous)) c y := by
  rw [queryLaw, PMF.map_apply, tsum_fintype, Fintype.sum_bool, predictionRisk, loss_integral]
  have hm := pmf_bool_mass (trialLaw (k (address previous)*signZ c) 6)
  cases c <;> cases y <;> norm_num [alignment, sign, lawMean] at * <;> linarith

theorem bind_mass_real (p : PMF Bool) (f : Bool → PMF Bool) (y : Bool) :
    (p.bind f y).toReal = (p false).toReal*(f false y).toReal +
      (p true).toReal*(f true y).toReal := by
  rw [PMF.bind_apply, tsum_fintype, Fintype.sum_bool]
  rw [ENNReal.toReal_add]
  · simp only [ENNReal.toReal_mul, add_comm]
  · exact ENNReal.mul_ne_top (p.apply_ne_top _) ((f _).apply_ne_top _)
  · exact ENNReal.mul_ne_top (p.apply_ne_top _) ((f _).apply_ne_top _)

theorem balanced_kernel_error (k : State) (previous y : Bool) :
    1-(kernel k previous y).toReal =
      (predictionRisk (k (address previous)) false y +
        predictionRisk (k (address previous)) true y)/2 := by
  have hf := query_correct_mass k previous false y
  have ht := query_correct_mass k previous true y
  rw [kernel, bind_mass_real]
  norm_num [PMF.uniformOfFintype_apply, Fintype.card_bool]
  linarith

/-- This bound is uniform over both actually reached addresses, not a training average. -/
theorem learned_kernel_correct (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (hg : GoodAcquisition next cue words) (previous : Bool) :
    1025/2048 ≤ (kernel (learned next cue words) previous (next (address previous))).toReal := by
  have h0 := learned_fresh_query_improves next cue words hg (address previous) false
  have h1 := learned_fresh_query_improves next cue words hg (address previous) true
  have hb := balanced_kernel_error (learned next cue words) previous (next (address previous))
  have hz := zero_polarity_averaged_error (next (address previous))
  linarith

theorem zero_kernel_correct (previous y : Bool) : (kernel zero previous y).toReal = 1/2 := by
  have h := balanced_kernel_error zero previous y
  have hz := zero_polarity_averaged_error y
  change 1-(kernel zero previous y).toReal =
    (predictionRisk 0 false y+predictionRisk 0 true y)/2 at h
  linarith

/-- Unconditional reached histories; this sampler has no target-map argument. -/
def traceLaw (k : State) : ℕ → Bool → PMF (List Bool)
  | 0, _ => PMF.pure []
  | n+1, previous => (kernel k previous).bind fun actual =>
      (traceLaw k n actual).map (List.cons actual)

/-- An evaluator only. It does not alter traceLaw or its physical controller. -/
def correctTrace (next : Successor) : Bool → List Bool → Bool
  | _, [] => true
  | previous, actual::rest => (actual == next (address previous)) && correctTrace next actual rest

def survival (k : State) (next : Successor) : ℕ → Bool → PMF Bool
  | 0, _ => PMF.pure true
  | n+1, previous => (kernel k previous).bind fun actual =>
      if actual = next (address previous) then survival k next n actual else PMF.pure false

theorem trace_scoring_law (k : State) (next : Successor) (n : ℕ) (previous : Bool) :
    (traceLaw k n previous).map (correctTrace next previous) = survival k next n previous := by
  induction n generalizing previous with
  | zero => simp [traceLaw, survival, correctTrace, PMF.pure_map]
  | succ n ih =>
      simp only [traceLaw, survival, PMF.map_bind, PMF.map_comp]
      congr 1
      funext actual
      by_cases ha : actual = next (address previous)
      · simp only [ha, ↓reduceIte]
        convert ih (next (address previous)) using 1
        all_goals
          simp [Function.comp_def, correctTrace]
      · have hf : (correctTrace next previous ∘ List.cons actual) = fun _ => false := by
          funext rest
          simp [correctTrace, ha]
        rw [if_neg ha, hf]
        exact PMF.map_const _ false

theorem survival_product (k : State) (next : Successor) (n : ℕ) (previous : Bool) :
    (survival k next (n+1) previous true).toReal =
      (kernel k previous (next (address previous))).toReal *
        (survival k next n (next (address previous)) true).toReal := by
  rw [survival, bind_mass_real]
  cases next (address previous) <;> simp [PMF.pure_apply]

theorem learned_survival_bound (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (hg : GoodAcquisition next cue words) (n : ℕ) (previous : Bool) :
    (1025/2048:ℝ)^n ≤ (survival (learned next cue words) next n previous true).toReal := by
  induction n generalizing previous with
  | zero => simp [survival, PMF.pure_apply]
  | succ n ih =>
      rw [survival_product, pow_succ']
      exact mul_le_mul (learned_kernel_correct next cue words hg previous)
        (ih _) (by positivity) ENNReal.toReal_nonneg

theorem learned_actual_path_bound (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (hg : GoodAcquisition next cue words) (n : ℕ) (previous : Bool) :
    (1025/2048:ℝ)^n ≤
      (((traceLaw (learned next cue words) n previous).map (correctTrace next previous)) true).toReal := by
  rw [trace_scoring_law]
  exact learned_survival_bound next cue words hg n previous

theorem untrained_path_probability (next : Successor) (n : ℕ) (previous : Bool) :
    (survival zero next n previous true).toReal = (1/2:ℝ)^n := by
  induction n generalizing previous with
  | zero => simp [survival, PMF.pure_apply]
  | succ n ih => rw [survival_product, zero_kernel_correct, ih, pow_succ']

theorem certified_horizons_positive :
    ∀ n ∈ ([1,2,4,8] : List ℕ), 0 < (1025/2048:ℝ)^n := by
  intro n _
  positivity

def accumulatedControlCost (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (n : ℕ) : ℝ :=
  ∑ t ∈ Finset.range n,
    controlCost
      (queried k (physicalRun k s r e t).phase (physicalRun k s r e t).current
        (r t).1 (r t).2 (address (physicalRun k s r e t).current))
      (readSuccessor k (physicalRun k s r e t).current (r t).1 (r t).2) (e t)

theorem finite_control_budget (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (he : ∀ n, SmallErrors (e n)) (n : ℕ) :
    accumulatedControlCost k s r e n ≤ (n:ℝ)*(361/512) := by
  unfold accumulatedControlCost
  calc
    _ ≤ ∑ _t ∈ Finset.range n, (361/512:ℝ) := by
      apply Finset.sum_le_sum
      intro t _
      exact control_cost_bound _ (queried_selected_admissible k _ _ _ _) _ _ (he t)
    _ = _ := by simp

theorem finite_resource_ledger (n : ℕ) :
    n*(1+6+2) = 9*n ∧ n*(1+6*17) = 103*n := by omega

end
end Foundation.Rung0.FiniteSuccessorTrajectories
