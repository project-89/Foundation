/-
SH-04a: a whole independent raw-word law, not only one-hop marginals.
The physical controller and inherited sampler are unchanged. K is frozen;
bounded servo errors remain premises, and the resulting survival bound is weak.
-/
import Foundation.Rung0_Substrate.DelayedSuccessorEligibility

namespace Foundation.Rung0.SuccessorTrajectoryPushforward

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation FiniteSuccessorTrajectories MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

/-- Name the finite word distribution locally so proof simplification cannot
emit helper declarations owned by the imported dependent toPMF definition. -/
def wordSamples : PMF (Fin 6 → Innovation) := (stepProductMeasure 6).toPMF

theorem word_samples_measure : wordSamples.toMeasure = stepProductMeasure 6 :=
  Measure.toPMF_toMeasure _

/-- One fair exploration cue and six independent literal innovations. -/
def rawQuery : PMF Query :=
  (PMF.uniformOfFintype Bool).bind fun c =>
    wordSamples.map (fun w => (c,w))

theorem raw_query_physical_law (k : State) (s : Reached) (e : Errors)
    (he : SmallErrors e) :
    rawQuery.map (fun r => (hop k s r e).current) = kernel k s.current := by
  unfold rawQuery kernel
  simp only [PMF.map_bind, PMF.map_comp]
  congr 1
  funext c
  apply PMF.toMeasure_injective
  rw [← PMF.toMeasure_map _ _ (measurable_of_finite _), word_samples_measure]
  simpa only [Function.comp_def, hop] using
    physical_query_law k s.phase s.current c e he

/-- The entire list is sampled before execution, with fresh independent words.
No state, target, learned parameter, or success predicate enters this law. -/
def rawWords : ℕ → PMF (List Query)
  | 0 => PMF.pure []
  | n+1 => rawQuery.bind fun q => (rawWords n).map (List.cons q)

/-- Physical execution of that complete list; each new address is the reached
state, including a mistaken one. The explicit clock also indexes servo errors. -/
def physicalTrace (k : State) (s : Reached) (e : ℕ → Errors) (t : ℕ) :
    List Query → List Bool
  | [] => []
  | q::qs =>
      let after := hop k s q (e t)
      after.current :: physicalTrace k after e (t+1) qs

theorem physical_trace_length (k : State) (s : Reached) (e : ℕ → Errors)
    (t : ℕ) (qs : List Query) : (physicalTrace k s e t qs).length = qs.length := by
  induction qs generalizing s t with
  | nil => rfl
  | cons q qs ih => simp only [physicalTrace, List.length_cons, ih]

theorem physical_run_tail (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (n : ℕ) :
    physicalRun k (hop k s (r 0) (e 0)) (fun j => r (j+1)) (fun j => e (j+1)) n =
      physicalRun k s r e (n+1) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [physicalRun, ih]

/-- The list pushforward executes the same prefix-indexed physical recurrence
whose phase error, admission and resource bounds were previously certified. -/
theorem physical_trace_ofFn (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (t n : ℕ) :
    physicalTrace k s e t (List.ofFn (fun i : Fin n => r i.val)) =
      List.ofFn (fun i : Fin n => (physicalRun k s r (fun j => e (t+j)) (i.val+1)).current) := by
  induction n generalizing s t r with
  | zero => simp [physicalTrace]
  | succ n ih =>
      simp only [List.ofFn_succ, physicalTrace]
      congr 1
      simp only [Fin.val_zero, Fin.val_succ]
      rw [ih (hop k s (r 0) (e t)) (fun j => r (j+1)) (t+1)]
      congr 1
      funext i
      have h := congrArg Reached.current
        (physical_run_tail k s r (fun j => e (t+j)) (i.val+1))
      simpa only [Nat.add_zero, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using h

theorem physical_prefix_certificates (k : State) (s : Reached) (r : ℕ → Query)
    (e : ℕ → Errors) (he : ∀ t, SmallErrors (e t))
    (hs : ∀ i, Admissible (s.phase i)) (n : ℕ) :
    safeRun k s r e n = some (physicalRun k s r e n) ∧
    (∀ i, Admissible ((physicalRun k s r e n).phase i)) ∧
    (∀ i, |(physicalRun k s r e n).phase i-
      (physicalRun k s r (fun _ _ => 0) n).phase i| ≤ 3/64) ∧
    accumulatedControlCost k s r e n ≤ (n:ℝ)*(361/512) :=
  ⟨safe_run_equals_physical k s r e he n, finite_phase_invariant k s hs r e he n,
    finite_noise_shadow k s r e he n, finite_control_budget k s r e he n⟩

theorem raw_words_length (n : ℕ) (qs : List Query)
    (h : qs ∈ (rawWords n).support) : qs.length = n := by
  induction n generalizing qs with
  | zero => simpa [rawWords] using h
  | succ n ih =>
      rcases (PMF.mem_support_bind_iff _ _ _).mp h with ⟨q, _, hq⟩
      rcases (PMF.mem_support_map_iff _ _ _).mp hq with ⟨rest, hr, rfl⟩
      simpa using congrArg Nat.succ (ih rest hr)

/-- The pushforward is for the whole raw-word list and the whole output trace.
There is no substitution of a target-conditioned or successful-path sampler. -/
theorem whole_physical_trace_law (k : State) (s : Reached) (e : ℕ → Errors)
    (he : ∀ t, SmallErrors (e t)) (t n : ℕ) :
    (rawWords n).map (physicalTrace k s e t) = traceLaw k n s.current := by
  induction n generalizing s t with
  | zero => simp only [rawWords, PMF.pure_map, physicalTrace, traceLaw]
  | succ n ih =>
      simp only [rawWords, PMF.map_bind, PMF.map_comp]
      have hinner (q : Query) :
          (rawWords n).map (physicalTrace k s e t ∘ List.cons q) =
          (traceLaw k n (hop k s q (e t)).current).map
            (List.cons (hop k s q (e t)).current) := by
        change (rawWords n).map
          (List.cons (hop k s q (e t)).current ∘
            physicalTrace k (hop k s q (e t)) e (t+1)) = _
        rw [← PMF.map_comp, ih]
      simp_rw [hinner]
      change rawQuery.bind ((fun actual =>
        (traceLaw k n actual).map (List.cons actual)) ∘
        fun q => (hop k s q (e t)).current) = _
      rw [← PMF.bind_map, raw_query_physical_law k s (e t) (he t)]
      rfl

theorem physical_survival_law (k : State) (next : Successor) (s : Reached)
    (e : ℕ → Errors) (he : ∀ t, SmallErrors (e t)) (t n : ℕ) :
    (rawWords n).map (correctTrace next s.current ∘ physicalTrace k s e t) =
      survival k next n s.current := by
  rw [← PMF.map_comp, whole_physical_trace_law k s e he t n, trace_scoring_law]

theorem learned_raw_physical_path_bound (next : Successor) (cue : Cell → Bool)
    (words : BankWords) (hg : GoodAcquisition next cue words) (s : Reached)
    (e : ℕ → Errors) (he : ∀ t, SmallErrors (e t)) (t n : ℕ) :
    (1025/2048:ℝ)^n ≤
      ((rawWords n).map (correctTrace next s.current ∘
        physicalTrace (learned next cue words) s e t) true).toReal := by
  rw [physical_survival_law _ next s e he t n]
  exact learned_survival_bound next cue words hg n s.current

theorem untrained_raw_physical_path (next : Successor) (s : Reached)
    (e : ℕ → Errors) (he : ∀ t, SmallErrors (e t)) (t n : ℕ) :
    ((rawWords n).map (correctTrace next s.current ∘ physicalTrace zero s e t) true).toReal =
      (1/2:ℝ)^n := by
  rw [physical_survival_law zero next s e he t n, untrained_path_probability]

theorem zero_kernel_uniform (previous : Bool) :
    kernel zero previous = PMF.uniformOfFintype Bool := by
  ext y
  apply (ENNReal.toReal_eq_toReal_iff' ((kernel zero previous).apply_ne_top y)
    ((PMF.uniformOfFintype Bool).apply_ne_top y)).mp
  rw [zero_kernel_correct]
  norm_num [PMF.uniformOfFintype_apply, Fintype.card_bool]

theorem zero_physical_action_uniform (s : Reached) (e : Errors) (he : SmallErrors e) :
    rawQuery.map (fun r => (hop zero s r e).current) = PMF.uniformOfFintype Bool := by
  rw [raw_query_physical_law zero s e he, zero_kernel_uniform]

/-- Two controlled predecessor starts, with independent raw exploration words.
This is the acquisition coverage protocol, not autonomous path coverage. -/
def controlledPair (s : Reached) (q : Query × Query) (e : Cell → Errors) : Bool × Bool :=
  let first := hop zero {s with current := false} q.1 (e 0)
  let second := hop zero {first with current := true} q.2 (e 1)
  (first.current, second.current)

def rawPair : PMF (Query × Query) :=
  rawQuery.bind fun q => rawQuery.map (fun r => (q,r))

def fairPair : PMF (Bool × Bool) :=
  (PMF.uniformOfFintype Bool).bind fun a =>
    (PMF.uniformOfFintype Bool).map (fun b => (a,b))

theorem actual_pair_uniform (s : Reached) (e : Cell → Errors)
    (he : ∀ i, SmallErrors (e i)) : rawPair.map (fun q => controlledPair s q e) = fairPair := by
  simp only [rawPair, PMF.map_bind, PMF.map_comp]
  have hinner (q : Query) :
      rawQuery.map ((fun qr => controlledPair s qr e) ∘ fun r => (q,r)) =
      (PMF.uniformOfFintype Bool).map
        (fun b => ((hop zero {s with current := false} q (e 0)).current,b)) := by
    change rawQuery.map ((fun b =>
      ((hop zero {s with current := false} q (e 0)).current,b)) ∘
      fun r => (hop zero
        {hop zero {s with current := false} q (e 0) with current := true} r (e 1)).current) = _
    rw [← PMF.map_comp, zero_physical_action_uniform _ _ (he 1)]
  simp_rw [hinner]
  change rawQuery.bind ((fun a => (PMF.uniformOfFintype Bool).map (fun b => (a,b))) ∘
    fun q => (hop zero {s with current := false} q (e 0)).current) = _
  rw [← PMF.bind_map, zero_physical_action_uniform _ _ (he 0)]
  rfl

theorem fair_pair_mass (a b : Bool) : fairPair (a,b) = (1/4:ℝ≥0∞) := by
  rw [fairPair, PMF.bind_apply, tsum_fintype, Fintype.sum_bool]
  simp [PMF.map_apply, tsum_fintype,
    PMF.uniformOfFintype_apply, Fintype.card_bool]
  cases a <;> cases b <;> norm_num [← ENNReal.mul_inv]

end
end Foundation.Rung0.SuccessorTrajectoryPushforward
