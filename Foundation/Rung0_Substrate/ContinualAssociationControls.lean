/- SH05: observed mismatch ownership, actual joint law, controls and finite census.
Unreviewed author candidate. No reward-only, novelty or runtime promotion. -/
import Foundation.Rung0_Substrate.ContinualAssociationLineage

namespace Foundation.Rung0.ContinualAssociationControls

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation FiniteSuccessorTrajectories SuccessorTrajectoryPushforward
open RepeatedAssociationAdmission NoisyOscillatorCueReadout ContinualAssociationLineage
open MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

local instance : MeasurableSpace (Option Bool) := ⊤
local instance : MeasurableSingletonClass (Option Bool) := ⟨fun _ => trivial⟩
local instance : MeasurableSpace (Tape 3) := tapeMeasurable 3
local instance : MeasurableSpace (Tape 8) := tapeMeasurable 8
local instance : Finite (Tape 3) := tapeFinite 3
local instance : Finite (Tape 8) := tapeFinite 8
local instance : MeasurableSingletonClass (Tape 3) := tapeSingleton 3
local instance : MeasurableSingletonClass (Tape 8) := tapeSingleton 8
local instance : IsProbabilityMeasure (tapeMeasure 3) := tapeProbability 3
local instance : IsProbabilityMeasure (tapeMeasure 8) := tapeProbability 8

/-- Frozen protocol fields. Integer counters are encoded by their bounded ranges. -/
structure Control where
  decoded : Option Cell := none
  probe : Bool := false
  prediction : Option Bool := none
  observed : Option Bool := none
  permitted : Bool := false
  remaining : Fin 9 := 0
  saturation : Bool := false
  boundary : Fin 14 := 0
  branch : Bool := false
  trial : Fin 16385 := 0
  step : Fin 7 := 0
  polynomial : Fin 14 := 0
  minusTotal : Fin 32769 := 16384
  plusTotal : Fin 32769 := 16384
  contrastNumerator : Fin 65537 := 32768
  proposal : Fin 131073 := 65536

def emptyControl : Control := {}

/-- Only the observed port, own prediction and subsequently observed outcome enter. -/
def grant (o : Oscillator) (prediction : Option Bool) (outcome : Bool) : Control :=
  match sense o, prediction with
  | some i, some p =>
    if i = 0 ∧ p ≠ outcome then
      { decoded := some i, prediction := some p, observed := some outcome,
        permitted := true, remaining := 8 }
    else emptyControl
  | _, _ => emptyControl

def fullPermission (outcome : Bool) : Control :=
  { decoded := some 0, prediction := some (!outcome), observed := some outcome,
    permitted := true, remaining := 8 }

def writeTick (k : State) (c : Control) (w : TrainingWords) : State × Control :=
  if c.permitted ∧ 0 < c.remaining.val then
    match c.decoded, c.observed with
    | some i, some y =>
      if i = 0 then
        let flag := decide (32768 < |train k i false (alignment y false) w i|)
        let next : Control := if c.remaining.val = 1 then { saturation := flag }
          else { c with remaining := ⟨c.remaining.val-1, by have h := c.remaining.isLt; omega⟩,
                        saturation := flag }
        (execute k (i,y) w, next)
      else (k, emptyControl)
    | _, _ => (k, emptyControl)
  else (k, emptyControl)

def writeSeries : (n : ℕ) → State → Control → Tape n → State × Control
  | 0, k, c, _ => (k,c)
  | n+1, k, c, w =>
    let next := writeTick k c w.1
    writeSeries n next.1 next.2 w.2

theorem matched_success_no_permission (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (y : Bool) :
    grant (cue i e) (some y) y = emptyControl := by
  simp only [grant, sense_cue i e he, ne_eq, not_true_eq_false, and_false, if_false]

theorem mismatch_opens (e : ℝ) (he : |e| ≤ 1/16) (old : Bool) :
    grant (cue 0 e) (some old) (!old) = fullPermission (!old) := by
  unfold grant
  rw [sense_cue 0 e he]
  cases old <;> rfl

theorem other_port_no_permission (e : ℝ) (he : |e| ≤ 1/16) (p y : Bool) :
    grant (cue 1 e) (some p) y = emptyControl := by
  simp only [grant, sense_cue 1 e he]
  norm_num

theorem absent_prediction_no_permission (o : Oscillator) (y : Bool) :
    grant o none y = emptyControl := by cases h : sense o <;> simp [grant, h]

theorem ambiguous_port_no_permission (p : Option Bool) (y : Bool) :
    grant neutralCue p y = emptyControl := by simp only [grant, neutral_abstains]

theorem empty_tick (k : State) (w : TrainingWords) :
    writeTick k emptyControl w = (k,emptyControl) := rfl

theorem empty_series (n : ℕ) (k : State) (w : Tape n) :
    (writeSeries n k emptyControl w).1 = k := by
  induction n generalizing k with
  | zero => rfl
  | succ n ih => simpa only [writeSeries, empty_tick] using ih k w.2

def readyControl (y : Bool) (n : Fin 9) (flag : Bool) : Control :=
  { decoded := some 0, prediction := some (!y), observed := some y,
    permitted := true, remaining := n, saturation := flag }
def doneControl (flag : Bool) : Control := { saturation := flag }
def saturationFlag (k : State) (y : Bool) (w : TrainingWords) : Bool :=
  decide (32768 < |train k 0 false (alignment y false) w 0|)

theorem ready_tick_one (k : State) (y flag : Bool) (w : TrainingWords) :
    writeTick k (readyControl y 1 flag) w =
      (execute k (0,y) w, doneControl (saturationFlag k y w)) := rfl

theorem ready_tick_more (n : ℕ) (hn : n+2 < 9) (k : State) (y flag : Bool) (w : TrainingWords) :
    writeTick k (readyControl y ⟨n+2,hn⟩ flag) w =
      (execute k (0,y) w,
        readyControl y ⟨n+1, by omega⟩ (saturationFlag k y w)) := by
  have hp : 0 < n+2 := by omega
  have he : n+2 ≠ 1 := by omega
  simp [writeTick, readyControl, hp, he, saturationFlag]

theorem ready_series_memory (n : ℕ) (hn : n+1 < 9) (k : State) (y flag : Bool)
    (w : Tape (n+1)) :
    (writeSeries (n+1) k (readyControl y ⟨n+1,hn⟩ flag) w).1 =
      run (n+1) k (revisionJobs (n+1) y) w := by
  induction n generalizing k flag with
  | zero =>
    change (writeTick k (readyControl y 1 flag) w.1).1 = execute k (0,y) w.1
    rw [ready_tick_one]
  | succ n ih =>
    rw [writeSeries, ready_tick_more n hn]
    exact ih (by omega) (execute k (0,y) w.1) (saturationFlag k y w.1) w.2

theorem ready_series_done (n : ℕ) (hn : n+1 < 9) (k : State) (y flag : Bool)
    (w : Tape (n+1)) :
    ∃ b, (writeSeries (n+1) k (readyControl y ⟨n+1,hn⟩ flag) w).2 = doneControl b := by
  induction n generalizing k flag with
  | zero =>
    refine ⟨saturationFlag k y w.1, ?_⟩
    change (writeTick k (readyControl y 1 flag) w.1).2 = _
    rw [ready_tick_one]
  | succ n ih =>
    rw [writeSeries, ready_tick_more n hn]
    exact ih (by omega) (execute k (0,y) w.1) (saturationFlag k y w.1) w.2

theorem permitted_eight_refines (k : State) (y : Bool) (w : Tape 8) :
    (writeSeries 8 k (fullPermission y) w).1 = run 8 k (revisionJobs 8 y) w :=
  ready_series_memory 7 (by norm_num) k y false w

theorem permission_consumed (k : State) (y : Bool) (w : Tape 8) :
    (writeSeries 8 k (fullPermission y) w).2.permitted = false ∧
    (writeSeries 8 k (fullPermission y) w).2.remaining = 0 ∧
    (writeSeries 8 k (fullPermission y) w).2.decoded = none ∧
    (writeSeries 8 k (fullPermission y) w).2.observed = none ∧
    (writeSeries 8 k (fullPermission y) w).2.prediction = none := by
  obtain ⟨b,hb⟩ := ready_series_done 7 (by norm_num) k y false w
  change (writeSeries 8 k (fullPermission y) w).2 = doneControl b at hb
  rw [hb]
  exact ⟨rfl,rfl,rfl,rfl,rfl⟩

def changedLineage (target : Successor) (w : Tape 3) (q : Query) (r : Tape 8) : State × Control :=
  writeSeries 8 (afterB target w)
    (grant (cue 0 0) (freshAnswer (afterB target w) (cue 0 0) q) (!(target 0))) r

def unchangedTwin (target : Successor) (w : Tape 3) (q : Query) (r : Tape 8) : State × Control :=
  writeSeries 8 (afterB target w)
    (grant (cue 0 0) (freshAnswer (afterB target w) (cue 0 0) q) (target 0)) r

def Detected (target : Successor) (w : Tape 3) (q : Query) : Prop :=
  freshAnswer (afterB target w) (cue 0 0) q = some (target 0)

theorem changed_refines (target : Successor) (w : Tape 3) (q : Query) (r : Tape 8)
    (hd : Detected target w q) :
    (changedLineage target w q r).1 = run 8 (afterB target w) (revisionJobs 8 (!(target 0))) r := by
  unfold changedLineage
  rw [hd, mismatch_opens 0 (by norm_num), permitted_eight_refines]

theorem unchanged_twin_exact (target : Successor) (w : Tape 3) (q : Query) (r : Tape 8)
    (hd : Detected target w q) : (unchangedTwin target w q r).1 = afterB target w := by
  unfold unchangedTwin
  rw [hd, matched_success_no_permission 0 0 (by norm_num), empty_series]

theorem raw_correct_mass (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (tau : Bool) :
    rawQuery.toMeasure {q | freshAnswer k (cue i e) q = some tau} = kernel k (symbol i) tau := by
  calc
    rawQuery.toMeasure {q | freshAnswer k (cue i e) q = some tau} =
        (freshLaw k (cue i e)).toMeasure {some tau} :=
      (PMF.toMeasure_map_apply _ _ _ (measurable_of_finite _) (measurableSet_singleton _)).symm
    _ = ((kernel k (symbol i)).map some).toMeasure {some tau} := by rw [fresh_law_exact k i e he]
    _ = (kernel k (symbol i)).toMeasure {tau} := by
      rw [PMF.toMeasure_map_apply _ _ _ (measurable_of_finite _) (measurableSet_singleton _)]
      congr 1
      ext b
      simp
    _ = kernel k (symbol i) tau := PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)

theorem raw_correct_real (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (tau : Bool) :
    (rawQuery.toMeasure {q | freshAnswer k (cue i e) q = some tau}).toReal =
      1-balancedRisk (k i) tau := by
  rw [raw_correct_mass k i e he]
  have h := balanced_kernel_error k (symbol i) tau
  rw [address_symbol] at h
  change 1-(kernel k (symbol i) tau).toReal = balancedRisk (k i) tau at h
  linarith

theorem detection_probability (target : Successor) (w : Tape 3) (hg : GoodLearning target w) :
    (1/2 : ℝ≥0∞) ≤ rawQuery.toMeasure {q | Detected target w q} := by
  apply (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mp
  change (1/2 : ℝ≥0∞).toReal ≤
    (rawQuery.toMeasure {q | freshAnswer (afterB target w) (cue 0 0) q = some (target 0)}).toReal
  rw [raw_correct_real _ 0 0 (by norm_num), B_retains_A]
  norm_num
  linarith [second_A_score target w hg]

abbrev Scenario := Tape 3 × (Query × Tape 8)
def scenarioMeasure : Measure Scenario :=
  (tapeMeasure 3).prod (rawQuery.toMeasure.prod (tapeMeasure 8))
instance scenarioProbability : IsProbabilityMeasure scenarioMeasure := by
  unfold scenarioMeasure
  infer_instance

def Successful (target : Successor) (s : Scenario) : Prop :=
  GoodLearning target s.1 ∧ Detected target s.1 s.2.1 ∧
    GoodRun 8 (afterB target s.1) (revisionJobs 8 (!(target 0))) s.2.2

theorem joint_success_probability (target : Successor) :
    (87/256 : ℝ≥0∞) ≤ scenarioMeasure {s | Successful target s} := by
  let A : Set (Tape 3) := {w | GoodLearning target w}
  have hA : MeasurableSet A := (Set.toFinite _).measurableSet
  have hp : (29/32 : ℝ≥0∞) ≤ tapeMeasure 3 A := acquisition_probability target
  unfold scenarioMeasure
  rw [Measure.prod_apply (Set.toFinite _).measurableSet]
  calc
    (87/256 : ℝ≥0∞) = (3/8 : ℝ≥0∞)*(29/32) := by
      apply le_antisymm <;>
        apply (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mp <;> norm_num
    _ ≤ (3/8 : ℝ≥0∞)*tapeMeasure 3 A := mul_le_mul_left' hp _
    _ = ∫⁻ w, A.indicator (fun _ => (3/8 : ℝ≥0∞)) w ∂tapeMeasure 3 :=
      (lintegral_indicator_const hA _).symm
    _ ≤ ∫⁻ w, (rawQuery.toMeasure.prod (tapeMeasure 8))
        (Prod.mk w ⁻¹' {s | Successful target s}) ∂tapeMeasure 3 := by
      apply lintegral_mono
      intro w
      by_cases hw : w ∈ A
      · rw [Set.indicator_of_mem hw]
        change (3/8 : ℝ≥0∞) ≤ (rawQuery.toMeasure.prod (tapeMeasure 8))
          (Prod.mk w ⁻¹' {s | Successful target s})
        have he : Prod.mk w ⁻¹' {s | Successful target s} =
            {q | Detected target w q} ×ˢ
              {r | GoodRun 8 (afterB target w) (revisionJobs 8 (!(target 0))) r} := by
          ext qr
          simp only [Set.mem_preimage, Set.mem_setOf_eq, Successful, Set.mem_prod]
          exact and_iff_right hw
        rw [he, Measure.prod_prod]
        calc
          (3/8 : ℝ≥0∞) = (1/2 : ℝ≥0∞)*(3/4) := by
            apply le_antisymm <;>
              apply (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mp <;> norm_num
          _ ≤ rawQuery.toMeasure {q | Detected target w q} *
              tapeMeasure 8 {r | GoodRun 8 (afterB target w) (revisionJobs 8 (!(target 0))) r} :=
            mul_le_mul' (detection_probability target w hw)
              (eight_probability _ (afterB_initial target w) _)
      · rw [Set.indicator_of_notMem hw]
        exact bot_le

theorem actual_changed_score (target : Successor) (s : Scenario) (hs : Successful target s) :
    balancedRisk ((changedLineage target s.1 s.2.1 s.2.2).1 0) (!(target 0)) ≤ 1/2-1/2048 := by
  rw [changed_refines target s.1 s.2.1 s.2.2 hs.2.1]
  exact revised_A_score target s.1 hs.1 s.2.2 hs.2.2

theorem actual_protected_B (target : Successor) (s : Scenario) (hs : Successful target s) :
    (changedLineage target s.1 s.2.1 s.2.2).1 1 = afterB target s.1 1 := by
  rw [changed_refines target s.1 s.2.1 s.2.2 hs.2.1]
  exact every_revision_prefix_retains_B 8 _ _ _

theorem actual_revision_nonempty (target : Successor) (s : Scenario) (hs : Successful target s) :
    (changedLineage target s.1 s.2.1 s.2.2).1 ≠ afterB target s.1 := by
  intro he
  have hnew := actual_changed_score target s hs
  rw [he, balanced_opposite, B_retains_A] at hnew
  have hold := second_A_score target s.1 hs.1
  linarith

theorem tick_memory_cases (k : State) (c : Control) (w : TrainingWords) :
    (writeTick k c w).1 = k ∨ ∃ y, (writeTick k c w).1 = execute k (0,y) w := by
  by_cases hg : c.permitted ∧ 0 < c.remaining.val
  · cases ha : c.decoded with
    | none => left; simp [writeTick, hg, ha]
    | some i =>
      cases ho : c.observed with
      | none => left; simp [writeTick, hg, ha, ho]
      | some y =>
        by_cases hi : i = 0
        · subst i
          right
          refine ⟨y, ?_⟩
          simp [writeTick, hg, ha, ho]
        · left
          simp [writeTick, hg, ha, ho, hi]
  · left
    unfold writeTick
    rw [if_neg hg]

theorem tick_initial (k : State) (hk : Initial k) (c : Control) (w : TrainingWords) :
    Initial (writeTick k c w).1 := by
  rcases tick_memory_cases k c w with h | ⟨y,h⟩
  · rw [h]; exact hk
  · rw [h]; exact execute_initial k hk (0,y) w

theorem tick_B_exact (k : State) (c : Control) (w : TrainingWords) :
    (writeTick k c w).1 1 = k 1 := by
  rcases tick_memory_cases k c w with h | ⟨y,h⟩
  · rw [h]
  · rw [h, execute_other _ _ _ 1 (by norm_num)]

theorem series_initial (n : ℕ) (k : State) (hk : Initial k) (c : Control) (w : Tape n) :
    Initial (writeSeries n k c w).1 := by
  induction n generalizing k c with
  | zero => exact hk
  | succ n ih => exact ih _ (tick_initial k hk c w.1) _ w.2

theorem series_B_exact (n : ℕ) (k : State) (c : Control) (w : Tape n) :
    (writeSeries n k c w).1 1 = k 1 := by
  induction n generalizing k c with
  | zero => rfl
  | succ n ih =>
    exact (ih (writeTick k c w.1).1 (writeTick k c w.1).2 w.2).trans (tick_B_exact k c w.1)

theorem changed_initial_all_paths (target : Successor) (w : Tape 3) (q : Query) (r : Tape 8) :
    Initial (changedLineage target w q r).1 :=
  series_initial 8 _ (afterB_initial target w) _ r

theorem changed_B_all_paths (target : Successor) (w : Tape 3) (q : Query) (r : Tape 8) :
    (changedLineage target w q r).1 1 = afterB target w 1 := series_B_exact 8 _ _ r

structure Live where
  memory : State
  initial : Initial memory
  phases : Cell × Fin 3 → Real.Angle
  control : Control

def checkpoint (s : Live) : Stored := pack s.memory s.initial
def restore (p : Stored) : Live := ⟨unpack p, unpack_initial p, fun _ => 0, emptyControl⟩
def reboot (s : Live) : Live := restore (checkpoint s)

theorem reboot_memory (s : Live) : (reboot s).memory = s.memory := unpack_pack s.memory s.initial
theorem reboot_phases (s : Live) (i : Cell × Fin 3) : (reboot s).phases i = 0 := rfl
theorem reboot_control (s : Live) : (reboot s).control = emptyControl := rfl
theorem reboot_query (s : Live) (o : Oscillator) (tau : Bool) :
    queryRisk (reboot s).memory o tau = queryRisk s.memory o tau := by rw [reboot_memory]

abbrev Wire := Fin (2^34)
def encodeStored (s : Stored) : Wire :=
  ⟨(s 0 : ℕ)*131072+(s 1 : ℕ), by
    have h0 := (s 0).isLt
    have h1 := (s 1).isLt
    norm_num
    omega⟩

def decodeWire (w : Wire) : Option Stored :=
  if h : w.val/131072 < 65537 ∧ w.val%131072 < 65537 then
    some (fun i => if i = 0 then ⟨w.val/131072,h.1⟩ else ⟨w.val%131072,h.2⟩)
  else none

theorem wire_round_trip (s : Stored) : decodeWire (encodeStored s) = some s := by
  have h0 := (s 0).isLt
  have h1 := (s 1).isLt
  have hq : ((s 0 : ℕ)*131072+(s 1 : ℕ))/131072 = (s 0 : ℕ) := by omega
  have hr : ((s 0 : ℕ)*131072+(s 1 : ℕ))%131072 = (s 1 : ℕ) := by omega
  simp only [decodeWire, encodeStored, hq, hr]
  rw [dif_pos ⟨h0,h1⟩]
  apply congrArg some
  funext i
  fin_cases i <;> rfl

def checkpointWire (s : Live) : Wire := encodeStored (checkpoint s)
def restoreWire (w : Wire) : Option Live := (decodeWire w).map restore

theorem wire_current_memory (s : Live) :
    (restoreWire (checkpointWire s)).map (fun t => t.memory) = some s.memory := by
  simp only [restoreWire, checkpointWire, wire_round_trip, Option.map_some]
  exact congrArg some (reboot_memory s)

abbrev Point := Cell × Fin 4
def pointError : Fin 4 → ℝ := ![-1/64, 1/64, -1/32, 1/32]
def pointCue (p : Point) : Oscillator := cue p.1 (pointError p.2)
def changedCohort : Set Point := {p | p.1 = 0 ∧ p.2.val < 2}
def unchangedCohort : Set Point := {p | p.1 = 1 ∧ p.2.val < 2}
def transferCohort : Set Point := {p | 2 ≤ p.2.val}

theorem point_noise (j : Fin 4) : |pointError j| ≤ 1/16 := by
  fin_cases j <;> norm_num [pointError]
theorem point_nonzero (j : Fin 4) : pointError j ≠ 0 := by
  fin_cases j <;> norm_num [pointError]
theorem point_error_injective : Function.Injective pointError := by
  intro i j h
  fin_cases i <;> fin_cases j <;> norm_num [pointError] at *

theorem noisy_phase_principal (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) :
    (cue i e).phase.toReal = cuePhase i+e := by
  apply Real.Angle.toReal_coe_eq_self_iff.mpr
  have h := abs_le.mp he
  fin_cases i <;> norm_num [cuePhase] <;> constructor <;> linarith [Real.pi_gt_three]

theorem point_cue_injective : Function.Injective pointCue := by
  intro p q h
  have hi : p.1 = q.1 := by
    apply Option.some.inj
    rw [← sense_cue p.1 (pointError p.2) (point_noise p.2),
      ← sense_cue q.1 (pointError q.2) (point_noise q.2)]
    exact congrArg sense h
  have hp := congrArg (fun o : Oscillator => o.phase.toReal) h
  change (cue p.1 (pointError p.2)).phase.toReal = (cue q.1 (pointError q.2)).phase.toReal at hp
  rw [noisy_phase_principal _ _ (point_noise p.2), noisy_phase_principal _ _ (point_noise q.2), hi] at hp
  have hj : pointError p.2 = pointError q.2 := by linarith
  exact Prod.ext hi (point_error_injective hj)

theorem evaluation_not_training (p : Point) (i : Cell) : pointCue p ≠ cue i 0 := by
  intro h
  have hi : p.1 = i := by
    apply Option.some.inj
    rw [← sense_cue p.1 (pointError p.2) (point_noise p.2), ← sense_cue i 0 (by norm_num)]
    exact congrArg sense h
  have hp := congrArg (fun o : Oscillator => o.phase.toReal) h
  change (cue p.1 (pointError p.2)).phase.toReal = (cue i 0).phase.toReal at hp
  rw [noisy_phase_principal _ _ (point_noise p.2), noisy_phase_principal i 0 (by norm_num), hi] at hp
  exact point_nonzero p.2 (by linarith)

theorem cohort_disjoint : Disjoint changedCohort unchangedCohort ∧
    Disjoint changedCohort transferCohort ∧ Disjoint unchangedCohort transferCohort := by
  refine ⟨Set.disjoint_left.mpr ?_, Set.disjoint_left.mpr ?_, Set.disjoint_left.mpr ?_⟩
  · intro p hp hq
    have h : (0 : Cell) = 1 := hp.1.symm.trans hq.1
    norm_num at h
  · intro p hp hq
    change p.1 = 0 ∧ p.2.val < 2 at hp
    change 2 ≤ p.2.val at hq
    omega
  · intro p hp hq
    change p.1 = 1 ∧ p.2.val < 2 at hp
    change 2 ≤ p.2.val at hq
    omega

theorem cohort_cover : changedCohort ∪ unchangedCohort ∪ transferCohort = Set.univ := by
  ext p
  rcases p with ⟨i,j⟩
  fin_cases i <;> fin_cases j <;> norm_num [changedCohort, unchangedCohort, transferCohort]

theorem physical_cohorts_disjoint (A B : Set Point) (h : Disjoint A B) :
    Disjoint (pointCue '' A) (pointCue '' B) := by
  apply Set.disjoint_left.mpr
  intro o ha hb
  obtain ⟨a,ha,rfl⟩ := ha
  obtain ⟨b,hb,he⟩ := hb
  have he' := point_cue_injective he
  subst b
  exact Set.disjoint_left.mp h ha hb

def changedTruth (target : Successor) (i : Cell) : Bool := if i = 0 then !(target 0) else target i

theorem final_every_point_readable (target : Successor) (s : Scenario) (hs : Successful target s)
    (p : Point) : queryRisk (changedLineage target s.1 s.2.1 s.2.2).1 (pointCue p)
      (changedTruth target p.1) ≤ 1/2-1/2048 := by
  rw [pointCue, noisy_risk_exact _ _ _ (point_noise p.2)]
  rcases p with ⟨i,j⟩
  fin_cases i
  · change balancedRisk ((changedLineage target s.1 s.2.1 s.2.2).1 0)
      (changedTruth target 0) ≤ _
    exact actual_changed_score target s hs
  · change balancedRisk ((changedLineage target s.1 s.2.1 s.2.2).1 1)
      (changedTruth target 1) ≤ _
    rw [changedTruth, if_neg (by decide : (1 : Cell) ≠ 0), actual_protected_B target s hs]
    exact B_score target s.1 hs.1

def noWriteProposal (k : State) (o : Oscillator) (y : Bool) (w : TrainingWords) : State × State :=
  (observe k o y w, k)
theorem no_write_same_proposal (k : State) (o : Oscillator) (y : Bool) (w : TrainingWords) :
    (noWriteProposal k o y w).1 = observe k o y w := rfl
theorem no_write_memory (k : State) (o : Oscillator) (y : Bool) (w : TrainingWords) :
    (noWriteProposal k o y w).2 = k := rfl

def carrierReset (_s : Live) : Live := restore (pack zero zero_initial)
theorem carrier_reset_memory (s : Live) : (carrierReset s).memory = zero := unpack_pack zero zero_initial
theorem carrier_reset_transients (s : Live) :
    (carrierReset s).control = emptyControl ∧ ∀ i, (carrierReset s).phases i = 0 := ⟨rfl,fun _ => rfl⟩

theorem zero_noisy_risk (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (tau : Bool) :
    queryRisk zero (cue i e) tau = 1/2 := by
  rw [noisy_risk_exact _ i e he]
  exact balanced_zero tau

theorem carrier_reset_chance (s : Live) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (tau : Bool) :
    queryRisk (carrierReset s).memory (cue i e) tau = 1/2 := by
  rw [carrier_reset_memory]
  exact zero_noisy_risk i e he tau

def pairTarget (a : Bool × Bool) : Successor := fun i => if i = 0 then a.1 else a.2

theorem target_average_chance (k : State) (i : Cell) :
    RewardCreditControls.average (fun a => balancedRisk (k i) (changedTruth (pairTarget a) i)) = 1/2 := by
  have h := balanced_opposite (k i) false
  fin_cases i <;> norm_num [RewardCreditControls.average, changedTruth, pairTarget] at * <;> linarith

/-- The surrogate generates the complete acquisition AND mismatch/revision trace. -/
def shuffledMemory (surrogate : Bool × Bool) (w : Tape 3) (q : Query) (r : Tape 8) : State :=
  (changedLineage (pairTarget surrogate) w q r).1

theorem full_shuffle_chance (w : Tape 3) (q : Query) (r : Tape 8) (i : Cell) :
    RewardCreditControls.average (fun surrogate => RewardCreditControls.average (fun truth =>
      balancedRisk (shuffledMemory surrogate w q r i) (changedTruth (pairTarget truth) i))) = 1/2 := by
  simp_rw [target_average_chance]
  exact RewardCreditControls.average_const _

/-- Actual controller prefixes on the same tape; no fresh restart at a checkpoint. -/
def prefixState : (n : ℕ) → ℕ → State → Control → Tape n → State
  | 0, _, k, _, _ => k
  | _+1, 0, k, _, _ => k
  | n+1, m+1, k, c, w =>
    prefixState n m (writeTick k c w.1).1 (writeTick k c w.1).2 w.2

theorem prefix_initial (n m : ℕ) (k : State) (hk : Initial k) (c : Control) (w : Tape n) :
    Initial (prefixState n m k c w) := by
  induction n generalizing m k c with
  | zero => exact hk
  | succ n ih =>
    cases m with
    | zero => exact hk
    | succ m => exact ih m _ (tick_initial k hk c w.1) _ w.2

theorem prefix_B_exact (n m : ℕ) (k : State) (c : Control) (w : Tape n) :
    prefixState n m k c w 1 = k 1 := by
  induction n generalizing m k c with
  | zero => rfl
  | succ n ih =>
    cases m with
    | zero => rfl
    | succ m => exact (ih m _ _ w.2).trans (tick_B_exact k c w.1)

theorem prefix_last (n : ℕ) (k : State) (c : Control) (w : Tape n) :
    prefixState n n k c w = (writeSeries n k c w).1 := by
  induction n generalizing k c with
  | zero => rfl
  | succ n ih => exact ih _ _ w.2

/-- Local name keeps proof-dependent simplifier helpers in this owner. -/
def currentRestart (k : State) (hk : Initial k) : State := restart k hk
theorem current_restart (k : State) (hk : Initial k) : currentRestart k hk = k :=
  restart_current k hk

def boundaryState (t : Successor) (s : Scenario) (b : Fin 14) : State :=
  if b.val = 0 then zero
  else if b.val = 1 then afterA t s.1
  else if b.val = 2 then afterAA t s.1
  else if b.val = 3 then currentRestart (afterAA t s.1) (afterAA_initial t s.1)
  else if b.val = 4 then afterB t s.1
  else prefixState 8 (b.val-5) (afterB t s.1)
    (grant (cue 0 0) (freshAnswer (afterB t s.1) (cue 0 0) s.2.1) (!(t 0))) s.2.2

theorem boundary_initial_all_paths (t : Successor) (s : Scenario) (b : Fin 14) :
    Initial (boundaryState t s b) := by
  unfold boundaryState
  split_ifs
  · exact zero_initial
  · exact afterA_initial t s.1
  · exact afterAA_initial t s.1
  · rw [current_restart]; exact afterAA_initial t s.1
  · exact afterB_initial t s.1
  · exact prefix_initial _ _ _ (afterB_initial t s.1) _ _

theorem boundary_final (t : Successor) (s : Scenario) :
    boundaryState t s 13 = (changedLineage t s.1 s.2.1 s.2.2).1 := by
  change prefixState 8 8 _ _ _ = _
  exact prefix_last 8 _ _ _

theorem every_unrevised_B_boundary (t : Successor) (s : Scenario) (b : Fin 14)
    (hb : 4 ≤ b.val) : boundaryState t s b 1 = afterB t s.1 1 := by
  have h0 : b.val ≠ 0 := by omega
  have h1 : b.val ≠ 1 := by omega
  have h2 : b.val ≠ 2 := by omega
  have h3 : b.val ≠ 3 := by omega
  simp only [boundaryState, if_neg h0, if_neg h1, if_neg h2, if_neg h3]
  split_ifs
  · rfl
  · exact prefix_B_exact 8 _ _ _ _

theorem every_unrevised_B_score (t : Successor) (s : Scenario) (hg : GoodLearning t s.1)
    (b : Fin 14) (hb : 4 ≤ b.val) (e : ℝ) (he : |e| ≤ 1/16) :
    queryRisk (boundaryState t s b) (cue 1 e) (t 1) ≤ 1/2-1/2048 := by
  rw [noisy_risk_exact _ _ _ he, every_unrevised_B_boundary t s b hb]
  exact B_score t s.1 hg

theorem every_unrevised_A_score (t : Successor) (s : Scenario) (hg : GoodLearning t s.1)
    (b : Fin 14) (hb : 1 ≤ b.val ∧ b.val ≤ 4) (e : ℝ) (he : |e| ≤ 1/16) :
    queryRisk (boundaryState t s b) (cue 0 e) (t 0) ≤ 1/2-1/2048 := by
  rw [noisy_risk_exact _ _ _ he]
  have hc : b.val = 1 ∨ b.val = 2 ∨ b.val = 3 ∨ b.val = 4 := by omega
  have h0 : b.val ≠ 0 := by omega
  unfold boundaryState
  rw [if_neg h0]
  rcases hc with h | h | h | h
  · rw [if_pos h]; exact first_A_score t s.1 hg
  · rw [if_neg (by omega), if_pos h]; linarith [second_A_score t s.1 hg]
  · rw [if_neg (by omega), if_neg (by omega), if_pos h, current_restart]
    linarith [second_A_score t s.1 hg]
  · rw [if_neg (by omega), if_neg (by omega), if_neg (by omega), if_pos h, B_retains_A]
    linarith [second_A_score t s.1 hg]

theorem actual_revision_gain (t : Successor) (s : Scenario) (hs : Successful t s) :
    balancedRisk ((changedLineage t s.1 s.2.1 s.2.2).1 0) (!(t 0)) ≤
      balancedRisk (afterB t s.1 0) (!(t 0))-1/2048 := by
  rw [balanced_opposite (afterB t s.1 0), B_retains_A]
  linarith [actual_changed_score t s hs, second_A_score t s.1 hs.1]

abbrev Lookup := Cell → Option Bool
def lookupEmpty : Lookup := fun _ => none
def lookupObserve (l : Lookup) (o : Oscillator) (y : Bool) : Lookup :=
  match sense o with
  | none => l
  | some i => Function.update l i (some y)
def lookupRead (l : Lookup) (o : Oscillator) : Option Bool :=
  match sense o with
  | none => none
  | some i => (l i).map (fun y => readLabel (actuate 0 y (fun _ => 0)))

theorem lookup_observe_refines (l : Lookup) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (y : Bool) :
    lookupObserve l (cue i e) y = Function.update l i (some y) := by
  rw [lookupObserve, sense_cue i e he]

theorem lookup_read_refines (l : Lookup) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) :
    lookupRead l (cue i e) = l i := by
  rw [lookupRead, sense_cue i e he]
  change (l i).map (fun y => readLabel (actuate 0 y (fun _ => 0))) = l i
  cases h : l i with
  | none => rfl
  | some y =>
    simp only [Option.map_some]
    congr 1
    exact actuation_reaches_prediction 0 (by norm_num [Admissible]) y (fun _ => 0) (by
      intro j; norm_num)

def lookupAcquired (t : Successor) : Lookup :=
  lookupObserve (lookupObserve (lookupObserve lookupEmpty (cue 0 0) (t 0))
    (cue 0 0) (t 0)) (cue 1 0) (t 1)
def lookupRestart (l : Lookup) : Lookup := l
def lookupRevision (l : Lookup) (o : Oscillator) (y : Bool) : Lookup :=
  if (grant o (lookupRead l o) y).permitted then lookupObserve l o y else l

theorem lookup_acquired_observed (t : Successor) (i : Cell) : lookupAcquired t i = some (t i) := by
  unfold lookupAcquired
  rw [lookup_observe_refines _ 1 0 (by norm_num),
    lookup_observe_refines _ 0 0 (by norm_num), lookup_observe_refines _ 0 0 (by norm_num)]
  fin_cases i <;> simp

theorem lookup_restart_retains (l : Lookup) (o : Oscillator) :
    lookupRead (lookupRestart l) o = lookupRead l o := rfl

theorem lookup_changed_observed (t : Successor) (i : Cell) :
    lookupRevision (lookupAcquired t) (cue 0 0) (!(t 0)) i = some (changedTruth t i) := by
  unfold lookupRevision
  rw [lookup_read_refines _ 0 0 (by norm_num), lookup_acquired_observed,
    mismatch_opens 0 (by norm_num)]
  change lookupObserve (lookupAcquired t) (cue 0 0) (!(t 0)) i = _
  rw [lookup_observe_refines _ 0 0 (by norm_num)]
  fin_cases i <;> simp [changedTruth, lookup_acquired_observed]

theorem lookup_unchanged_exact (t : Successor) :
    lookupRevision (lookupAcquired t) (cue 0 0) (t 0) = lookupAcquired t := by
  unfold lookupRevision
  rw [lookup_read_refines _ 0 0 (by norm_num), lookup_acquired_observed,
    matched_success_no_permission 0 0 (by norm_num)]
  rfl

theorem lookup_final_loss_zero (t : Successor) (p : Point) :
    answerLoss (changedTruth t p.1)
      (lookupRead (lookupRevision (lookupAcquired t) (cue 0 0) (!(t 0))) (pointCue p)) = 0 := by
  rw [pointCue, lookup_read_refines _ _ _ (point_noise p.2), lookup_changed_observed]
  exact planted_positive _

theorem lookup_retained_loss_zero (t : Successor) (p : Point) :
    answerLoss (t p.1) (lookupRead (lookupRestart (lookupAcquired t)) (pointCue p)) = 0 := by
  rw [lookup_restart_retains, pointCue, lookup_read_refines _ _ _ (point_noise p.2),
    lookup_acquired_observed]
  exact planted_positive _

/-- A third, physically distinct cue collides with B's fixed sensing class. -/
def collisionCue : Oscillator := cue 1 (1/32)
theorem collision_distinct : collisionCue ≠ cue 1 0 := by
  exact evaluation_not_training (1,3) 1
theorem collision_selected : sense collisionCue = some 1 := sense_cue 1 (1/32) (by norm_num)
theorem incompatible_collision_loss (k : State) (tau : Bool) :
    queryRisk k (cue 1 0) tau + queryRisk k collisionCue (!tau) = 1 := by
  rw [noisy_risk_exact _ 1 0 (by norm_num), collisionCue,
    noisy_risk_exact _ 1 (1/32) (by norm_num), balanced_opposite]
  ring
theorem collision_cannot_both_learn (k : State) (tau : Bool) :
    ¬ (queryRisk k (cue 1 0) tau < 1/2 ∧ queryRisk k collisionCue (!tau) < 1/2) := by
  intro h
  linarith [incompatible_collision_loss k tau]
theorem neutral_loss_one (k : State) (tau c : Bool) (w : Fin 6 → Innovation) :
    answerLoss tau (read k neutralCue c w) = 1 := by
  rw [read_abstains k c w]
  rfl

/-- With identical observed histories the answer cannot distinguish a fresh independent bit. -/
theorem unseen_two_world_loss (answer : Option Bool) :
    1 ≤ answerLoss false answer + answerLoss true answer := by
  cases answer with
  | none => norm_num [answerLoss]
  | some b => cases b <;> norm_num [answerLoss]
theorem unseen_two_world_average (answer : Option Bool) :
    (1/2 : ℝ) ≤ (answerLoss false answer + answerLoss true answer)/2 := by
  linarith [unseen_two_world_loss answer]
theorem unseen_independent_relation_chance (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) :
    (queryRisk k (cue i e) false + queryRisk k (cue i e) true)/2 = 1/2 := by
  rw [noisy_risk_exact _ i e he, noisy_risk_exact _ i e he]
  have h := balanced_opposite (k i) false
  norm_num at h
  linarith

def noWriteRun : (n : ℕ) → State → (Fin n → Job) → Tape n → State
  | 0, k, _, _ => k
  | n+1, k, jobs, w =>
    let proposed := execute k (jobs 0) w.1
    let retained := (proposed,k).2
    noWriteRun n retained (fun j => jobs j.succ) w.2
theorem no_write_entire_lineage (n : ℕ) (k : State) (jobs : Fin n → Job) (w : Tape n) :
    noWriteRun n k jobs w = k := by
  induction n generalizing k with
  | zero => rfl
  | succ n ih => exact ih k _ w.2
theorem no_write_chance (n : ℕ) (jobs : Fin n → Job) (w : Tape n)
    (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (tau : Bool) :
    queryRisk (noWriteRun n zero jobs w) (cue i e) tau = 1/2 := by
  rw [no_write_entire_lineage]
  exact zero_noisy_risk i e he tau

def forcedTraining (c : Bool) : TrainingWords := fun plus _ _ => forcedWord (alignment c plus)
theorem forced_word_histories (c : Bool) : wordHistories (forcedTraining c) = extremeRaw c := by
  funext plus j
  change List.ofFn (fun _ : Fin 6 => forcedWord (alignment c plus)) =
    List.replicate 6 (forcedWord (alignment c plus))
  exact List.ofFn_const 6 _
theorem forced_training_proposal (k : State) (hk : Initial k) (i : Cell) (c y : Bool) :
    train k i c y (forcedTraining c) i = k i+32768 := by
  rw [← train_replay_conformance, forced_word_histories]
  unfold trainHistories trainOutputs
  rw [write_selected]
  rw [extreme_raw_observations (k i) (hk i), extreme_raw_observations (k i) (hk i)]
  norm_num [total_const, signZ]

def fullCell : State := fun i => if i = 0 then 32768 else 0
theorem full_cell_initial : Initial fullCell := by
  intro i; fin_cases i <;> norm_num [fullCell]
theorem actual_saturation_witness (y : Bool) :
    train fullCell 0 false y (forcedTraining false) 0 = 65536 ∧
    guardedTrain fullCell 0 false y (forcedTraining false) = fullCell := by
  have hp := forced_training_proposal fullCell full_cell_initial 0 false y
  norm_num [fullCell] at hp
  exact ⟨hp, rejected_exact _ _ _ _ _ (by unfold saturated; rw [hp]; norm_num)⟩

theorem bounded_equilibrium_risk_floor (z : ℤ) (hz : |z| ≤ 32768) (tau : Bool) :
    3/8 ≤ equilibriumRisk (decode z) tau := by
  have ht := tanh_lipschitz 0 (decode z)
  simp only [Real.tanh_zero, sub_zero] at ht
  have hb := abs_le.mp (ht.trans (decode_initial_bound z hz))
  cases tau <;> norm_num [equilibriumRisk, sign] <;> linarith

theorem sampled_risk_floor (z : ℤ) (hz : |z| ≤ 32768) (tau : Bool) :
    1/4 ≤ balancedRisk z tau := by
  have hf := (abs_le.mp (predictionRisk_refines z (hz.trans (by norm_num)) false tau)).1
  have ht := (abs_le.mp (predictionRisk_refines z (hz.trans (by norm_num)) true tau)).1
  have h := bounded_equilibrium_risk_floor z hz tau
  unfold balancedRisk
  cases tau <;> norm_num [alignment, sign] at hf ht <;> linarith

theorem lookup_strictly_beats_final_sampled (t : Successor) (s : Scenario) (p : Point) :
    answerLoss (changedTruth t p.1)
      (lookupRead (lookupRevision (lookupAcquired t) (cue 0 0) (!(t 0))) (pointCue p)) <
    queryRisk (changedLineage t s.1 s.2.1 s.2.2).1 (pointCue p) (changedTruth t p.1) := by
  rw [lookup_final_loss_zero, pointCue, noisy_risk_exact _ _ _ (point_noise p.2)]
  have h := sampled_risk_floor _ (changed_initial_all_paths t s.1 s.2.1 s.2.2 p.1)
    (changedTruth t p.1)
  linarith

/-- Reference fields, not a claim about the Lean heap or analog precision. -/
def fieldWidth : Fin 16 → ℕ := ![2,1,2,2,1,4,1,4,1,15,3,4,16,16,17,18]
def optionalCode {n : ℕ} : Option (Fin n) → ℕ
  | none => 0
  | some i => i.val+1
def boolCode (b : Bool) : ℕ := if b then 1 else 0
def optionalBoolCode : Option Bool → ℕ
  | none => 0
  | some b => boolCode b+1
def fieldValue (c : Control) : Fin 16 → ℕ :=
  ![optionalCode c.decoded, boolCode c.probe, optionalBoolCode c.prediction,
    optionalBoolCode c.observed, boolCode c.permitted, c.remaining.val,
    boolCode c.saturation, c.boundary.val, boolCode c.branch, c.trial.val,
    c.step.val, c.polynomial.val, c.minusTotal.val, c.plusTotal.val,
    c.contrastNumerator.val, c.proposal.val]

theorem optional_code_bound {n : ℕ} (x : Option (Fin n)) : optionalCode x < n+1 := by
  cases x with
  | none => simp [optionalCode]
  | some i => simpa [optionalCode] using i.isLt
theorem bool_code_bound (b : Bool) : boolCode b < 2 := by cases b <;> decide
theorem optional_bool_code_bound (b : Option Bool) : optionalBoolCode b < 3 := by
  cases b with
  | none => decide
  | some b => have h := bool_code_bound b; simp only [optionalBoolCode]; omega

theorem concrete_protocol_field_ranges (c : Control) (j : Fin 16) :
    fieldValue c j < 2^(fieldWidth j) := by
  have h0 := optional_code_bound c.decoded
  have h1 := bool_code_bound c.probe
  have h2 := optional_bool_code_bound c.prediction
  have h3 := optional_bool_code_bound c.observed
  have h4 := bool_code_bound c.permitted
  have h5 := c.remaining.isLt
  have h6 := bool_code_bound c.saturation
  have h7 := c.boundary.isLt
  have h8 := bool_code_bound c.branch
  have h9 := c.trial.isLt
  have h10 := c.step.isLt
  have h11 := c.polynomial.isLt
  have h12 := c.minusTotal.isLt
  have h13 := c.plusTotal.isLt
  have h14 := c.contrastNumerator.isLt
  have h15 := c.proposal.isLt
  fin_cases j <;> norm_num [fieldValue, fieldWidth] <;> omega

def protocolField (c : Control) (j : Fin 16) : Fin (2^(fieldWidth j)) :=
  ⟨fieldValue c j, concrete_protocol_field_ranges c j⟩
theorem protocol_used_bits : (∑ j : Fin 16, fieldWidth j) = 107 := by
  norm_num [fieldWidth, Fin.sum_univ_succ]
theorem protocol_padding : 107+21 = (128 : ℕ) := by norm_num
theorem lookup_storage_card : Fintype.card Lookup = 9 ∧ 9 ≤ (2 : ℕ)^4 := by
  norm_num [Fintype.card_fun, Fintype.card_option]

theorem actual_ordered_sampler_registers (k : State) (hk : Initial k) (i : Cell)
    (c y plus : Bool) :
    |65536*polynomialNum (trainingArgument (k i) c y plus)| < (2 : ℤ)^240 ∧
    0 < polynomialDen + polynomialNum (trainingArgument (k i) c y plus) ∧
    polynomialDen + polynomialNum (trainingArgument (k i) c y plus) < (2 : ℤ)^224 ∧
    ∀ n ≤ 13, |orderedPrefix (trainingArgument (k i) c y plus) n| < (2 : ℤ)^240 :=
  sampler_arithmetic_ranges _ (trainingArgument_bound _ (hk i) c y plus)

theorem actual_proposal_field_range (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) :
    -65536 ≤ train k i c y w i ∧ train k i c y w i ≤ 65536 := by
  have hp := abs_le.mp (proposal_displacement k i c y w)
  have hb := abs_le.mp (hk i)
  omega

def tapeSteps : (n : ℕ) → Tape n → ℕ
  | 0, _ => 0
  | n+1, w =>
    (∑ plus : Bool, ∑ j : Fin 16384, (wordHistories w.1 plus j).length)+tapeSteps n w.2
theorem tape_steps_exact (n : ℕ) (w : Tape n) : tapeSteps n w = n*196608 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [tapeSteps, (exact_training_trace_counts w.1).1, ih]
    omega

theorem entire_training_census (s : Scenario) :
    tapeSteps 3 s.1 + tapeSteps 8 s.2.2 = 2162688 ∧
    17*(tapeSteps 3 s.1 + tapeSteps 8 s.2.2) = 36765696 := by
  rw [tape_steps_exact, tape_steps_exact]
  norm_num

theorem physical_reference_census :
    Fintype.card (Cell × Fin 3) = 6 ∧ Fintype.card (Cell × Fin 3)+1 = 7 ∧
    Fintype.card Point = 8 ∧ Fintype.card (Fin 14) = 14 ∧
    14*8+1 = (113 : ℕ) ∧ 113*(1+6*17) = (11639 : ℕ) ∧
    113*(1+6+2) = (1017 : ℕ) := by norm_num

theorem reference_storage_census :
    16*256 = (4096 : ℕ) ∧ 2*16384 = (32768 : ℕ) ∧ 3*34 = (102 : ℕ) ∧
    3342336+32768+4096+128+102+103 = (3379533 : ℕ) ∧
    (3379533+7)/8 = (422442 : ℕ) ∧ 422442 ≤ (512*1024 : ℕ) ∧
    (34+7)/8 = (5 : ℕ) := by norm_num

def committedTravel : (n : ℕ) → State → (Fin n → Job) → Tape n → ℤ
  | 0, _, _, _ => 0
  | n+1, k, jobs, w =>
    |execute k (jobs 0) w.1 (jobs 0).1-k (jobs 0).1| +
      committedTravel n (execute k (jobs 0) w.1) (fun j => jobs j.succ) w.2
theorem committed_travel_bound (n : ℕ) (k : State) (jobs : Fin n → Job) (w : Tape n) :
    committedTravel n k jobs w ≤ n*32768 := by
  induction n generalizing k with
  | zero => norm_num [committedTravel]
  | succ n ih =>
    have hp := committed_displacement k (jobs 0).1 false (alignment (jobs 0).2 false) w.1
    have hr := ih (execute k (jobs 0) w.1) (fun j => jobs j.succ) w.2
    change |execute k (jobs 0) w.1 (jobs 0).1-k (jobs 0).1| ≤ 32768 at hp
    simp only [committedTravel, Nat.cast_add, Nat.cast_one]
    linarith

theorem bounded_state_not_bounded_total_work :
    ∀ ceiling : ℕ, ∃ batches : ℕ, ceiling < batches*196608 := by
  intro ceiling
  exact ⟨ceiling+1, by omega⟩

theorem same_coordinate_same_actual_read (k l : State) (i : Cell) (h : k i = l i)
    (e : ℝ) (he : |e| ≤ 1/16) (c : Bool) (w : Fin 6 → Innovation) :
    read k (cue i e) c w = read l (cue i e) c w := by
  rw [read_refines _ i e he, read_refines _ i e he]
  simp only [readSuccessor, address_symbol, h]

theorem every_B_boundary_same_fresh_law (t : Successor) (s : Scenario) (b : Fin 14)
    (hb : 4 ≤ b.val) (e : ℝ) (he : |e| ≤ 1/16) :
    freshLaw (boundaryState t s b) (cue 1 e) = freshLaw (afterB t s.1) (cue 1 e) := by
  have hf : freshAnswer (boundaryState t s b) (cue 1 e) = freshAnswer (afterB t s.1) (cue 1 e) := by
    funext q
    exact same_coordinate_same_actual_read _ _ 1 (every_unrevised_B_boundary t s b hb) e he q.1 q.2
  exact congrArg (fun f => rawQuery.map f) hf

theorem B_preserves_A_fresh_law (t : Successor) (w : Tape 3) (e : ℝ) (he : |e| ≤ 1/16) :
    freshLaw (afterB t w) (cue 0 e) = freshLaw (afterAA t w) (cue 0 e) := by
  have hf : freshAnswer (afterB t w) (cue 0 e) = freshAnswer (afterAA t w) (cue 0 e) := by
    funext q
    exact same_coordinate_same_actual_read _ _ 0 (B_retains_A t w) e he q.1 q.2
  exact congrArg (fun f => rawQuery.map f) hf

theorem physical_observed_acquisition (t : Successor) (w : Tape 3) :
    observe (currentRestart
      (observe (observe zero (cue 0 0) (t 0) w.1) (cue 0 0) (t 0) w.2.1)
      (by
        rw [observation_refines _ 0 0 (by norm_num), observation_refines _ 0 0 (by norm_num)]
        exact afterAA_initial t w)) (cue 1 0) (t 1) w.2.2.1 = afterB t w := by
  rw [current_restart, observation_refines _ 1 0 (by norm_num),
    observation_refines _ 0 0 (by norm_num), observation_refines _ 0 0 (by norm_num)]
  rfl

theorem missed_detection_no_revision (t : Successor) (w : Tape 3) (q : Query) (r : Tape 8)
    (hm : ¬ Detected t w q) : (changedLineage t w q r).1 = afterB t w := by
  have hf : freshAnswer (afterB t w) (cue 0 0) q = some (!(t 0)) := by
    unfold Detected freshAnswer at hm
    rw [read_refines _ 0 0 (by norm_num)] at hm
    unfold freshAnswer
    rw [read_refines _ 0 0 (by norm_num)]
    cases h : readSuccessor (afterB t w) (symbol 0) q.1 q.2 <;>
      cases ht : t 0 <;> simp_all
  unfold changedLineage
  rw [hf, matched_success_no_permission 0 0 (by norm_num), empty_series]

theorem unchanged_false_mismatch_can_open (t : Successor) (w : Tape 3) (q : Query)
    (hm : freshAnswer (afterB t w) (cue 0 0) q = some (!(t 0))) :
    grant (cue 0 0) (freshAnswer (afterB t w) (cue 0 0) q) (t 0) = fullPermission (t 0) := by
  rw [hm]
  simpa only [Bool.not_not] using mismatch_opens 0 (by norm_num) (!(t 0))

theorem any_training_word_positive (w : TrainingWords) : 0 < trainingMeasure {w} := by
  unfold trainingMeasure
  rw [Measure.pi_singleton]
  apply pos_iff_ne_zero.mpr
  apply Finset.prod_ne_zero_iff.mpr
  intro plus _
  unfold trialProductMeasure
  rw [Measure.pi_singleton]
  apply Finset.prod_ne_zero_iff.mpr
  intro trial _
  unfold stepProductMeasure
  rw [Measure.pi_singleton]
  apply Finset.prod_ne_zero_iff.mpr
  intro step _
  rw [PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]
  exact (PMF.mem_support_iff _ _).mp (innovation_full_support _)

theorem saturation_has_positive_mass (y : Bool) :
    0 < trainingMeasure {w | train fullCell 0 false y w 0 = 65536 ∧
      guardedTrain fullCell 0 false y w = fullCell} := by
  apply (any_training_word_positive (forcedTraining false)).trans_le
  apply measure_mono
  intro w hw
  have h : w = forcedTraining false := hw
  subst w
  exact actual_saturation_witness y

theorem cohort_sizes :
    ((Finset.univ : Finset Point).filter (fun p => p.1 = 0 ∧ p.2.val < 2)).card = 2 ∧
    ((Finset.univ : Finset Point).filter (fun p => p.1 = 1 ∧ p.2.val < 2)).card = 2 ∧
    ((Finset.univ : Finset Point).filter (fun p => 2 ≤ p.2.val)).card = 4 := by decide

def attemptedTravel : (n : ℕ) → State → (Fin n → Job) → Tape n → ℤ
  | 0, _, _, _ => 0
  | n+1, k, jobs, w =>
    |train k (jobs 0).1 false (alignment (jobs 0).2 false) w.1 (jobs 0).1-k (jobs 0).1| +
      attemptedTravel n (execute k (jobs 0) w.1) (fun j => jobs j.succ) w.2
theorem attempted_travel_bound (n : ℕ) (k : State) (jobs : Fin n → Job) (w : Tape n) :
    attemptedTravel n k jobs w ≤ n*32768 := by
  induction n generalizing k with
  | zero => norm_num [attemptedTravel]
  | succ n ih =>
    have hp := proposal_displacement k (jobs 0).1 false (alignment (jobs 0).2 false) w.1
    have hr := ih (execute k (jobs 0) w.1) (fun j => jobs j.succ) w.2
    simp only [attemptedTravel, Nat.cast_add, Nat.cast_one]
    linarith

theorem coupled_every_boundary (t : Successor) (s : Scenario) (b : Fin 14) :
    Physical (boundaryState t s b) ∧
    (∑ v : Cell × Fin 3, ∑ u : Cell × Fin 3,
      (primitiveCoupling (boundaryState t s b)
        (initial_physical _ (boundary_initial_all_paths t s b)) v u : ℝ)) = 1 :=
  ⟨initial_physical _ (boundary_initial_all_paths t s b), primitiveCoupling_total_mass _ _⟩

theorem ordered_atomic_registers_on_lineage (t : Successor) (s : Scenario) (b : Fin 14)
    (i : Cell) (c y plus : Bool) (j : ℕ) (hj : j ≤ 12) :
    let a := trainingArgument (boundaryState t s b i) c y plus
    |a^j| < (2 : ℤ)^240 ∧
    (65536 : ℤ)^(12-j) < (2 : ℤ)^240 ∧
    |a^j*65536^(12-j)| < (2 : ℤ)^240 ∧
    ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) < (2 : ℤ)^240 ∧
    |orderedTerm a j| < (2 : ℤ)^240 :=
  ordered_atomic_ranges _
    (trainingArgument_bound _ (boundary_initial_all_paths t s b i) c y plus) j hj

/-- Finite observed-outcome competence. Probability is of this event, not accuracy. -/
theorem sh05_same_learner_finite_contract (t : Successor) :
    (87/256 : ℝ≥0∞) ≤ scenarioMeasure {s | Successful t s} ∧
    (∀ s b, Initial (boundaryState t s b)) ∧
    (∀ s, GoodLearning t s.1 →
      (∀ b : Fin 14, 1 ≤ b.val ∧ b.val ≤ 4 → ∀ e : ℝ, |e| ≤ 1/16 →
        queryRisk (boundaryState t s b) (cue 0 e) (t 0) ≤ 1/2-1/2048) ∧
      (∀ b : Fin 14, 4 ≤ b.val → ∀ e : ℝ, |e| ≤ 1/16 →
        queryRisk (boundaryState t s b) (cue 1 e) (t 1) ≤ 1/2-1/2048)) ∧
    (∀ s, Successful t s →
      (∀ p : Point, queryRisk (boundaryState t s 13) (pointCue p) (changedTruth t p.1) ≤ 1/2-1/2048) ∧
      boundaryState t s 13 ≠ afterB t s.1 ∧
      (unchangedTwin t s.1 s.2.1 s.2.2).1 = afterB t s.1) := by
  refine ⟨joint_success_probability t, boundary_initial_all_paths t, ?_, ?_⟩
  · intro s hg
    exact ⟨every_unrevised_A_score t s hg, every_unrevised_B_score t s hg⟩
  · intro s hs
    rw [boundary_final]
    exact ⟨final_every_point_readable t s hs, actual_revision_nonempty t s hs,
      unchanged_twin_exact t s.1 s.2.1 s.2.2 hs.2.1⟩

end
end Foundation.Rung0.ContinualAssociationControls
