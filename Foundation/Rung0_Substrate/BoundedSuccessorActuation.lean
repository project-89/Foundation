/-
SH-03 author candidate: a named controlled discrete-phase extension of the
unchanged SH-01/02 learner. Not an autonomous Kuramoto flow, basin-selection
theorem, hardware implementation, or native capability acceptance.
-/
import Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning
import Foundation.Rung0_Substrate.TransactionalGrowthSemantics

namespace Foundation.Rung0.BoundedSuccessorActuation

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open TransactionalGrowthSemantics MeasureTheory
open scoped BigOperators
noncomputable section

abbrev FreePhases := Cell → ℝ
abbrev Errors := Fin 2 → ℝ

/-- Absolute output phase in units of pi; not the query's relative polarity. -/
def target (q : Bool) : ℝ := if q then 0 else 1
def Admissible (x : ℝ) : Prop := -(1/8 : ℝ) ≤ x ∧ x ≤ 9/8
instance (x : ℝ) : Decidable (Admissible x) :=
  inferInstanceAs (Decidable (-(1/8 : ℝ) ≤ x ∧ x ≤ 9/8))
def SmallErrors (e : Errors) : Prop := ∀ j, |e j| ≤ 1/32
def servoStep (x : ℝ) (q : Bool) (e : ℝ) : ℝ := (x + target q)/2 + e
def actuate (x : ℝ) (q : Bool) (e : Errors) : ℝ :=
  servoStep (servoStep x q (e 0)) q (e 1)
def readLabel (x : ℝ) : Bool := decide (x < 1/2)
def signedMargin (q : Bool) (x : ℝ) : ℝ := if q then 1/2-x else x-1/2

theorem target_range (q : Bool) : 0 ≤ target q ∧ target q ≤ 1 := by
  cases q <;> norm_num [target]

theorem target_admissible (q : Bool) : Admissible (target q) := by
  have := target_range q
  constructor <;> linarith

theorem target_phase (q : Bool) : Real.pi * target q = phase q := by
  cases q <;> simp [target, phase]

/-- The lifted phase decoder is the physical cosine-sign decoder on the
declared interval, so a hidden winding number is not being read. -/
theorem label_is_cosine_sign (x : ℝ) (hx : Admissible x) :
    readLabel x = decide (0 < Real.cos (Real.pi*x)) := by
  have hp := Real.pi_pos
  rcases hx with ⟨hx0,hx1⟩
  by_cases h : x < 1/2
  · have hc : 0 < Real.cos (Real.pi*x) := by
      apply Real.cos_pos_of_mem_Ioo
      constructor <;> nlinarith
    rw [show readLabel x = true from decide_eq_true h, decide_eq_true hc]
  · have hc : ¬ 0 < Real.cos (Real.pi*x) := by
      apply not_lt.mpr
      apply Real.cos_nonpos_of_pi_div_two_le_of_le <;> nlinarith
    rw [show readLabel x = false from decide_eq_false h, decide_eq_false hc]

theorem step_invariant (x : ℝ) (hx : Admissible x) (q : Bool) (e : ℝ)
    (he : |e| ≤ 1/32) : Admissible (servoStep x q e) := by
  have ht := target_range q
  rcases abs_le.mp he with ⟨he0, he1⟩
  rcases hx with ⟨hx0, hx1⟩
  constructor <;> dsimp [servoStep] <;> linarith

theorem step_displacement (x : ℝ) (hx : Admissible x) (q : Bool) (e : ℝ)
    (he : |e| ≤ 1/32) : |servoStep x q e-x| ≤ 19/32 := by
  have ht := target_range q
  rcases abs_le.mp he with ⟨he0, he1⟩
  rcases hx with ⟨hx0, hx1⟩
  apply abs_le.mpr
  constructor <;> dsimp [servoStep] <;> linarith

theorem actuation_formula (x : ℝ) (q : Bool) (e : Errors) :
    actuate x q e = x/4 + 3*target q/4 + e 0/2 + e 1 := by
  simp only [actuate, servoStep]
  ring

theorem actuation_noise_error (x : ℝ) (q : Bool) (e : Errors) (he : SmallErrors e) :
    |actuate x q e-actuate x q (fun _ => 0)| ≤ 3/64 := by
  rw [actuation_formula, actuation_formula]
  have h0 := abs_le.mp (he 0)
  have h1 := abs_le.mp (he 1)
  apply abs_le.mpr
  constructor <;> linarith

theorem actuation_invariant (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) : Admissible (actuate x q e) :=
  step_invariant _ (step_invariant x hx q _ (he 0)) q _ (he 1)

theorem actuation_error (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) : |actuate x q e-target q| ≤ 21/64 := by
  rcases hx with ⟨hx0, hx1⟩
  have h0 := abs_le.mp (he 0)
  have h1 := abs_le.mp (he 1)
  rw [actuation_formula]
  apply abs_le.mpr
  cases q <;> norm_num [target] <;> constructor <;> linarith

theorem actuation_margin (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) : 11/64 ≤ signedMargin q (actuate x q e) := by
  have h := abs_le.mp (actuation_error x hx q e he)
  cases q <;> simp only [target, signedMargin, Bool.false_eq_true, ↓reduceIte] at * <;>
    linarith

theorem noisy_score_margin (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) (z : ℝ) (hz : |z| ≤ 1/16) :
    7/64 ≤ signedMargin q (actuate x q e+z) := by
  have h := actuation_margin x hx q e he
  have hzz := abs_le.mp hz
  cases q <;> simp only [signedMargin, Bool.false_eq_true, ↓reduceIte] at * <;> linarith

theorem readLabel_of_margin (q : Bool) (x : ℝ) (h : 0 < signedMargin q x) :
    readLabel x = q := by
  cases q <;> simp only [signedMargin, Bool.false_eq_true, ↓reduceIte] at h
  · have : ¬ x < 1/2 := by linarith
    exact decide_eq_false this
  · have : x < 1/2 := by linarith
    exact decide_eq_true this

theorem actuation_reaches_prediction (x : ℝ) (hx : Admissible x) (q : Bool)
    (e : Errors) (he : SmallErrors e) : readLabel (actuate x q e) = q :=
  readLabel_of_margin q _ (lt_of_lt_of_le (by norm_num) (actuation_margin x hx q e he))

theorem noisy_readout_reaches_prediction (x : ℝ) (hx : Admissible x) (q : Bool)
    (e : Errors) (he : SmallErrors e) (z : ℝ) (hz : |z| ≤ 1/16) :
    readLabel (actuate x q e+z) = q :=
  readLabel_of_margin q _ (lt_of_lt_of_le (by norm_num) (noisy_score_margin x hx q e he z hz))

/-- Squared control displacement, not thermodynamic work. -/
def controlCost (x : ℝ) (q : Bool) (e : Errors) : ℝ :=
  (servoStep x q (e 0)-x)^2 + (actuate x q e-servoStep x q (e 0))^2

theorem control_cost_bound (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) : controlCost x q e ≤ 361/512 := by
  have h0 := step_displacement x hx q _ (he 0)
  have h1 := step_displacement _ (step_invariant x hx q _ (he 0)) q _ (he 1)
  have hs0 := sq_le_sq₀ (abs_nonneg _) (by norm_num : (0:ℝ) ≤ 19/32) |>.mpr h0
  have hs1 := sq_le_sq₀ (abs_nonneg _) (by norm_num : (0:ℝ) ≤ 19/32) |>.mpr h1
  simp only [sq_abs] at hs0 hs1
  dsimp [controlCost, actuate]
  linarith

def sitePhase (c : Cell → Bool) (x : FreePhases) (v : Cell × Fin 3) : ℝ :=
  if v.2 = 0 then phase (c v.1)
  else if v.2 = 1 then phase (!(c v.1)) else Real.pi*x v.1

def phases (c : Cell → Bool) (x : FreePhases) : EuclideanSpace ℝ (Fin 6) :=
  WithLp.toLp 2 (fun v => sitePhase c x (sixSite v))

theorem binary_embedding_exact (c s : Cell → Bool) :
    phases c (fun i => target (s i)) = sixPhases c s := by
  ext v
  simp [phases, sixPhases, sitePhase, cellPhase, target_phase]

def energy (k : State) (hk : Physical k) (c : Cell → Bool) (x : FreePhases) : ℝ :=
  kuramotoEnergy (fun v w => (primitiveCoupling k hk (sixSite v) (sixSite w) : ℝ))
    (phases c x)

theorem actual_energy_formula (k : State) (hk : Physical k) (c : Cell → Bool)
    (x : FreePhases) : energy k hk c x =
      ∑ i : Cell, -decode (k i)*sign (c i)*Real.cos (Real.pi*x i) := by
  cases h0 : c 0 <;> cases h1 : c 1 <;>
    simp [energy, kuramotoEnergy, phases, sitePhase, primitiveCoupling_coe,
      sixSite, Fin.sum_univ_succ, localCoupling, h0, h1, phase, sign,
      Real.cos_neg, Real.cos_pi_sub, Real.cos_sub_pi] <;> ring

def move (x : FreePhases) (i : Cell) (q : Bool) (e : Errors) : FreePhases :=
  Function.update x i (actuate (x i) q e)

theorem move_other (x : FreePhases) (i j : Cell) (h : j ≠ i) (q : Bool) (e : Errors) :
    move x i q e j = x j := by simp [move, h]

theorem move_selected (x : FreePhases) (i : Cell) (q : Bool) (e : Errors) :
    move x i q e i = actuate (x i) q e := by simp [move]

theorem cue_ports_protected (c : Cell → Bool) (x : FreePhases) (i : Cell)
    (q : Bool) (e : Errors) (v : Cell × Fin 3) (h : v.2 ≠ 2) :
    sitePhase c (move x i q e) v = sitePhase c x v := by
  rcases v with ⟨j,p⟩
  fin_cases p <;> simp_all [sitePhase]

theorem energy_abs_bound (k : State) (hk : Physical k) (c : Cell → Bool)
    (x : FreePhases) : |energy k hk c x| ≤ 1 := by
  rw [actual_energy_formula]
  calc
    |∑ i : Cell, -decode (k i)*sign (c i)*Real.cos (Real.pi*x i)| ≤
        ∑ i : Cell, |-decode (k i)*sign (c i)*Real.cos (Real.pi*x i)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i : Cell, (1/2 : ℝ) := by
      apply Finset.sum_le_sum
      intro i _
      rw [abs_mul, abs_mul, abs_neg, abs_sign, mul_one]
      exact (mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg _)).trans
        (by simpa using decode_bound _ (hk i))
    _ = 1 := by norm_num

theorem energy_change_bound (k : State) (hk : Physical k) (c : Cell → Bool)
    (x y : FreePhases) : |energy k hk c y-energy k hk c x| ≤ 2 := by
  calc
    _ ≤ |energy k hk c y|+|energy k hk c x| := abs_sub _ _
    _ ≤ 2 := by linarith [energy_abs_bound k hk c x, energy_abs_bound k hk c y]

/-- The query endpoint uses exactly SH-01's fixed reset and six-step replay.
The servo mode then decodes its output in absolute, not cue-relative, phase. -/
def queried (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) : FreePhases :=
  Function.update x (address previous) (target (predict (k (address previous)) c w))

/-- The actual reset plus native replay prefixes, not a supplied endpoint. -/
def queryPrefix (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) (n : ℕ) : FreePhases :=
  Function.update x (address previous)
    (target (replay (k (address previous)*signZ c) true ((List.ofFn w).take n)))

theorem query_prefix_reset (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) : queryPrefix k x previous c w 0 =
      Function.update x (address previous) 0 := by
  simp [queryPrefix, replay, target]

theorem query_prefix_endpoint (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) : queryPrefix k x previous c w 6 = queried k x previous c w := by
  change Function.update x (address previous)
      (target (replay (k (address previous)*signZ c) true ((List.ofFn w).take 6))) =
    Function.update x (address previous)
      (target (replay (k (address previous)*signZ c) true (List.ofFn w)))
  rw [List.take_of_length_le (by simp)]

theorem native_query_phase_range (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) (n : ℕ) :
    0 ≤ queryPrefix k x previous c w n (address previous) ∧
      queryPrefix k x previous c w n (address previous) ≤ 1 := by
  simpa [queryPrefix] using target_range
    (replay (k (address previous)*signZ c) true ((List.ofFn w).take n))

def physicalHop (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) (e : Errors) : FreePhases :=
  move (queried k x previous c w) (address previous) (readSuccessor k previous c w) e

theorem queried_selected_admissible (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) : Admissible (queried k x previous c w (address previous)) := by
  simpa [queried] using target_admissible (predict (k (address previous)) c w)

theorem physical_hop_prediction (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) (e : Errors) (he : SmallErrors e) :
    readLabel (physicalHop k x previous c w e (address previous)) =
      readSuccessor k previous c w := by
  rw [physicalHop, move_selected]
  exact actuation_reaches_prediction _ (queried_selected_admissible k x previous c w) _ e he

theorem physical_hop_protected (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) (e : Errors) (j : Cell) (hj : j ≠ address previous) :
    physicalHop k x previous c w e j = x j := by
  simp [physicalHop, move, queried, hj]

theorem physical_fresh_error (k : State) (x : FreePhases) (i : Cell) (c y : Bool)
    (e : Errors) (he : SmallErrors e) :
    (∫ w, (if readLabel (physicalHop k x (symbol i) c w e i) = y then (0:ℝ) else 1)
      ∂stepProductMeasure 6) = predictionRisk (k i) c y := by
  have h : ∀ w, readLabel (physicalHop k x (symbol i) c w e i) =
      readSuccessor k (symbol i) c w := by
    intro w
    simpa using physical_hop_prediction k x (symbol i) c w e he
  simp_rw [h]
  exact fresh_readout_error k i c y

theorem learned_physical_error_improves (next : Successor) (cue : Cell → Bool)
    (words : BankWords) (hg : GoodAcquisition next cue words) (x : FreePhases)
    (i : Cell) (c : Bool) (e : Errors) (he : SmallErrors e) :
    (∫ w, (if readLabel (physicalHop (learned next cue words) x (symbol i) c w e i) = next i
      then (0:ℝ) else 1) ∂stepProductMeasure 6) ≤ predictionRisk 0 c (next i)-1/2048 := by
  rw [physical_fresh_error _ _ _ _ _ _ he]
  exact learned_fresh_query_improves next cue words hg i c

/-- This checks realization of the prediction, never the evaluator's private truth. -/
def settle (q : Bool) (before observed : ℝ) :
    TransactionalGrowthOutcome Bool ℝ before observed :=
  if Admissible observed ∧ 7/64 ≤ signedMargin q observed then .committed (readLabel observed)
  else if h : observed = before then .restored (readLabel before) ⟨h⟩
  else .quarantined (readLabel before)

theorem settle_commits_derived (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) : (settle q x (actuate x q e)).kind = .committed ∧
      (settle q x (actuate x q e)).logicalState = q := by
  have hm : 7/64 ≤ signedMargin q (actuate x q e) := by
    linarith [actuation_margin x hx q e he]
  rw [settle, if_pos ⟨actuation_invariant x hx q e he, hm⟩]
  exact ⟨rfl, actuation_reaches_prediction x hx q e he⟩

theorem failed_settle_retains_logical (q : Bool) (before observed : ℝ)
    (h : ¬ 7/64 ≤ signedMargin q observed) :
    (settle q before observed).logicalState = readLabel before := by
  have hg : ¬ (Admissible observed ∧ 7/64 ≤ signedMargin q observed) := fun hg => h hg.2
  rw [settle, if_neg hg]
  by_cases he : observed = before
  · rw [dif_pos he]; rfl
  · rw [dif_neg he]; rfl

theorem failed_unrestored_quarantined (q : Bool) (before observed : ℝ)
    (h : ¬ 7/64 ≤ signedMargin q observed) (hne : observed ≠ before) :
    (settle q before observed).kind = .quarantined := by
  have hg : ¬ (Admissible observed ∧ 7/64 ≤ signedMargin q observed) := fun hg => h hg.2
  rw [settle, if_neg hg, dif_neg hne]
  rfl

theorem out_of_domain_quarantined (q : Bool) (before observed : ℝ)
    (h : ¬ Admissible observed) (hne : observed ≠ before) :
    (settle q before observed).kind = .quarantined ∧
      (settle q before observed).logicalState = readLabel before := by
  have hg : ¬ (Admissible observed ∧ 7/64 ≤ signedMargin q observed) := fun hg => h hg.1
  rw [settle, if_neg hg, dif_neg hne]
  exact ⟨rfl,rfl⟩

/-- The first review's winding-alias counterexample now fails closed. -/
theorem rejected_winding_witness :
    actuate 0 true ![0,-1] = -1 ∧ signedMargin true (-1) = 3/2 ∧
      Real.cos (Real.pi*(-1)) = -1 ∧
      (settle true 0 (-1)).kind = .quarantined := by
  refine ⟨by norm_num [actuate, servoStep, target], by norm_num [signedMargin],
    by simp, ?_⟩
  exact (out_of_domain_quarantined true 0 (-1) (by norm_num [Admissible]) (by norm_num)).1

def drive (enabled : Bool) (x : ℝ) (q : Bool) (e : Errors) : ℝ :=
  if enabled then actuate x q e else x

theorem drive_off_identity (x : ℝ) (q : Bool) (e : Errors) : drive false x q e = x := rfl

theorem reversed_command (x : ℝ) (hx : Admissible x) (q : Bool) (e : Errors)
    (he : SmallErrors e) : readLabel (actuate x (!q) e) = !q :=
  actuation_reaches_prediction x hx (!q) e he

theorem causal_movement (q : Bool) :
    readLabel (drive false (target (!q)) q (fun _ => 0)) = !q ∧
    readLabel (drive true (target (!q)) q (fun _ => 0)) = q := by
  constructor
  · cases q <;> norm_num [drive, target, readLabel]
  · exact actuation_reaches_prediction (target (!q)) (target_admissible (!q)) q
      (fun _ => 0) (by intro j; norm_num)

def symmetricDrive (x : ℝ) : ℝ := ((x+1/2)/2+1/2)/2

theorem symmetric_midpoint_no_margin : symmetricDrive (1/2) = 1/2 ∧
    ∀ q, signedMargin q (symmetricDrive (1/2)) = 0 := by
  constructor
  · norm_num [symmetricDrive]
  · intro q; cases q <;> norm_num [symmetricDrive, signedMargin]

theorem fair_command_error (x : ℝ) (hx : Admissible x) (y : Bool) (e : Errors)
    (he : SmallErrors e) :
    ((if readLabel (actuate x false e) = y then (0:ℝ) else 1) +
      (if readLabel (actuate x true e) = y then (0:ℝ) else 1))/2 = 1/2 := by
  rw [actuation_reaches_prediction x hx false e he,
    actuation_reaches_prediction x hx true e he]
  cases y <;> norm_num

/-- Strong comparator: direct full free-port forcing can tie destination accuracy. -/
def bulk (q : Bool) : FreePhases := fun _ => target q

theorem bulk_destination_ties (q : Bool) (i : Cell) : readLabel (bulk q i) = q := by
  cases q <;> norm_num [bulk, target, readLabel]

theorem query_phase_without_servo (k : State) (x : FreePhases) (previous c : Bool)
    (w : Fin 6 → Innovation) :
    readLabel (queried k x previous c w (address previous)) = predict (k (address previous)) c w := by
  simp only [queried, Function.update_self]
  cases predict (k (address previous)) c w <;> norm_num [readLabel, target]

theorem opposite_cue_no_actuation_fails_prediction (k : State) (x : FreePhases)
    (previous : Bool) (w : Fin 6 → Innovation) :
    readLabel (queried k x previous false w (address previous)) ≠
      readSuccessor k previous false w := by
  rw [query_phase_without_servo]
  simp only [readSuccessor, alignment]
  cases predict (k (address previous)) false w <;> decide

theorem fixed_hop_resources : 1+6+2 = (9:ℕ) ∧ 6*17 = (102:ℕ) ∧
    1+6*17 = (103:ℕ) ∧ 2*(19/32:ℝ)^2 = 361/512 := by norm_num

end
end Foundation.Rung0.BoundedSuccessorActuation
