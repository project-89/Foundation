/- SH05: physical noisy two-class sensing, literal sampled/actuated readout.
Fixed sensor, not learned addressing. Unreviewed formal author candidate. -/
import Foundation.Rung0_Substrate.RepeatedAssociationAdmission

namespace Foundation.Rung0.NoisyOscillatorCueReadout

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation FiniteSuccessorTrajectories SuccessorTrajectoryPushforward
open RepeatedAssociationAdmission MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

def cuePhase (i : Cell) : ℝ := if i = 0 then -Real.pi/6 else Real.pi/6
def cue (i : Cell) (e : ℝ) : Oscillator := ⟨(cuePhase i + e : Real.Angle), 1⟩

def sense (o : Oscillator) : Option Cell :=
  if o.phase.sin < -(1/4 : ℝ) then some 0
  else if (1/4 : ℝ) < o.phase.sin then some 1 else none

def margin (i : Cell) (o : Oscillator) : ℝ :=
  if i = 0 then -1/4-o.phase.sin else o.phase.sin-1/4

theorem cue_unit (i : Cell) (e : ℝ) : (cue i e).amp = 1 := rfl

theorem cue_sine (i : Cell) (e : ℝ) :
    (cue i e).phase.sin = Real.sin (cuePhase i + e) := Real.Angle.sin_coe _

theorem base_sine (i : Cell) :
    (cue i 0).phase.sin = if i = 0 then -(1/2 : ℝ) else 1/2 := by
  fin_cases i <;> simp [cue_sine, cuePhase, neg_div, Real.sin_neg, Real.sin_pi_div_six]

theorem cue_overlap : ((cue 0 0).phase - (cue 1 0).phase).cos = (1/2 : ℝ) := by
  have h : (cue 0 0).phase - (cue 1 0).phase = ((-(Real.pi/3) : ℝ) : Real.Angle) := by
    change ((-Real.pi/6 + 0 : ℝ) : Real.Angle) - ((Real.pi/6 + 0 : ℝ) : Real.Angle) = _
    rw [← Real.Angle.coe_sub]
    congr 1
    ring
  rw [h, Real.Angle.cos_coe, Real.cos_neg, Real.cos_pi_div_three]

theorem cue_nonorthogonal : ((cue 0 0).phase - (cue 1 0).phase).cos ≠ 0 := by
  rw [cue_overlap]
  norm_num

theorem sine_noise (i : Cell) (e : ℝ) :
    |(cue i e).phase.sin - (cue i 0).phase.sin| ≤ |e| := by
  simpa only [cue_sine, add_zero, add_sub_cancel_left] using
    Real.abs_sin_sub_sin_le (cuePhase i + e) (cuePhase i)

theorem selection_margin (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) :
    (3/16 : ℝ) ≤ margin i (cue i e) := by
  have h := abs_le.mp ((sine_noise i e).trans he)
  rw [base_sine] at h
  fin_cases i <;> norm_num [margin] at * <;> linarith

theorem sense_of_margin (i : Cell) (o : Oscillator) (hm : 0 < margin i o) :
    sense o = some i := by
  fin_cases i
  · have h : o.phase.sin < -(1/4 : ℝ) := by norm_num [margin] at hm; linarith
    simp only [sense, if_pos h]
    rfl
  · have h : (1/4 : ℝ) < o.phase.sin := by norm_num [margin] at hm; linarith
    have hn : ¬ o.phase.sin < -(1/4 : ℝ) := by linarith
    simp only [sense, if_neg hn, if_pos h]
    rfl

theorem sense_cue (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) : sense (cue i e) = some i :=
  sense_of_margin i _ (lt_of_lt_of_le (by norm_num) (selection_margin i e he))

def neutralCue : Oscillator := ⟨0, 1⟩

theorem neutral_abstains : sense neutralCue = none := by
  norm_num [sense, neutralCue]

/-- The student receives the physical port, not its latent class or target. -/
def read (k : State) (o : Oscillator) (c : Bool) (w : Fin 6 → Innovation) : Option Bool :=
  match sense o with
  | none => none
  | some i => some (readLabel (physicalHop k (fun _ => 0) (symbol i) c w (fun _ => 0) i))

theorem read_refines (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16)
    (c : Bool) (w : Fin 6 → Innovation) :
    read k (cue i e) c w = some (readSuccessor k (symbol i) c w) := by
  simp only [read, sense_cue i e he]
  have h := physical_hop_prediction k (fun _ => 0) (symbol i) c w
    (fun _ => 0) (by intro j; norm_num)
  simpa only [address_symbol] using congrArg some h

theorem read_abstains (k : State) (c : Bool) (w : Fin 6 → Innovation) :
    read k neutralCue c w = none := by simp only [read, neutral_abstains]

def answerLoss (tau : Bool) : Option Bool → ℝ
  | none => 1
  | some b => if b = tau then 0 else 1

theorem answer_loss_bounds (tau : Bool) (a : Option Bool) :
    0 ≤ answerLoss tau a ∧ answerLoss tau a ≤ 1 := by
  cases a with
  | none => norm_num [answerLoss]
  | some b => cases b <;> cases tau <;> norm_num [answerLoss]

theorem planted_positive (tau : Bool) : answerLoss tau (some tau) = 0 := by simp [answerLoss]
theorem planted_negative (tau : Bool) : answerLoss tau (some (!tau)) = 1 := by
  cases tau <;> norm_num [answerLoss]
theorem abstention_loss (tau : Bool) : answerLoss tau none = 1 := rfl

theorem answer_loss_alignment (tau c s : Bool) :
    answerLoss tau (some (alignment c s)) = loss (alignment tau c) s := by
  cases tau <;> cases c <;> cases s <;> norm_num [answerLoss, alignment, loss, sign]

theorem actual_query_risk (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16)
    (c tau : Bool) :
    (∫ w, answerLoss tau (read k (cue i e) c w) ∂stepProductMeasure 6) =
      predictionRisk (k i) c tau := by
  simp_rw [read_refines k i e he, readSuccessor, address_symbol, answer_loss_alignment]
  exact predictionRisk_is_actual_readout (k i) c tau

def queryRisk (k : State) (o : Oscillator) (tau : Bool) : ℝ :=
  ((∫ w, answerLoss tau (read k o false w) ∂stepProductMeasure 6) +
    (∫ w, answerLoss tau (read k o true w) ∂stepProductMeasure 6))/2

theorem noisy_risk_exact (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (tau : Bool) :
    queryRisk k (cue i e) tau = balancedRisk (k i) tau := by
  simp only [queryRisk, actual_query_risk k i e he, balancedRisk]

theorem noisy_protected_exact (k : State) (i j : Cell) (h : j ≠ i)
    (c y tau : Bool) (w : TrainingWords) (e : ℝ) (he : |e| ≤ 1/16) :
    queryRisk (guardedTrain k i c y w) (cue j e) tau = queryRisk k (cue j e) tau := by
  rw [noisy_risk_exact _ j e he, noisy_risk_exact _ j e he, other_coordinate k i j h]

def freshAnswer (k : State) (o : Oscillator) (q : Query) : Option Bool := read k o q.1 q.2
def freshLaw (k : State) (o : Oscillator) : PMF (Option Bool) := rawQuery.map (freshAnswer k o)

theorem fresh_law_exact (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) :
    freshLaw k (cue i e) = (kernel k (symbol i)).map some := by
  let s : Reached := ⟨fun _ => 0, symbol i⟩
  have hl := raw_query_physical_law k s (fun _ => 0) (by intro j; norm_num)
  rw [← hl, PMF.map_comp]
  apply congrArg (PMF.map · rawQuery)
  funext q
  dsimp only [Function.comp_def]
  rw [show freshAnswer k (cue i e) q = some (readSuccessor k (symbol i) q.1 q.2) from
    read_refines k i e he q.1 q.2]
  unfold hop
  simp only [s]
  rw [physical_hop_prediction k _ _ _ _ _ (by intro j; norm_num)]

end
end Foundation.Rung0.NoisyOscillatorCueReadout
