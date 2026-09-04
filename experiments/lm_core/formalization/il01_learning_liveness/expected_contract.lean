/- Prospective IL-01 instrument snippet, not a proof attempt.
   Import-free: the frozen runner appends these literal checks to axiom_audit.lean.
   The owner module must already have been built. No success premise is imported. -/
namespace IL01ExpectedContract

open Foundation.Rung0
open SquareChainLocalLearning SquareChainInfiniteVolume
open CountableMarkedLocalClocks FiniteRangeLineGraphicalProcess
open SquareChainLearningLiveness MeasureTheory ProbabilityTheory
open scoped ENNReal NNReal BigOperators
noncomputable section

-- Pin the physical process, law, readout and complete finite event definitions.
example : μ = clockMeasure columnClockRate clockSlabWidth := rfl
example : Δ = (clockSlabWidth : ℝ) := rfl
example : P = infinitePhysicalProcess := rfl
example (n : ℕ) (state : PhysicalState) :
    Reached n state = (match n with
      | 0 => True
      | k+1 => physicalField state (3*k+1) = taskBaseNat (k+1)) := rfl
example (k r : ℕ) :
    forcingAddress k r =
      (if r % 21 = 20 then (k+1, (1 : Fin 4))
       else if (r % 21) % 5 = 4 then (k, (3 : Fin 4))
       else (k, (1 : Fin 4))) := rfl
example (k : ℕ) :
    forcingWord k = List.ofFn (fun r : Fin 84 => forcingAddress k r.val) := rfl
example (k steps : ℕ) (state : PhysicalState) :
    wordState k steps state =
      ((forcingWord k).take steps).foldl
        (fun s address => actualPhysicalUpdate address.1
          (labelSide address.2) (labelForward address.2) s) state := rfl
example (j : ℕ) : trialStart j = ((84*j : ℕ) : ℝ)*Δ := rfl
example (j : ℕ) : trialEnd j = ((84*(j+1) : ℕ) : ℝ)*Δ := rfl
example (k j : ℕ) :
    trialCells k j = Finset.range (k+4) ×ˢ Finset.Ico (84*j) (84*(j+1)) := rfl
example (k j : ℕ) (cell : Cell) :
    trialRegion k j cell =
      (let address := forcingAddress k (cell.2 - 84*j)
       if cell.1 = address.1 then
         firstMarkCell (Set.Ioc (0 : ℝ) Δ) address.2 witnessAcceptance
       else zeroMarkCell) := rfl
example (k j : ℕ) :
    forcingEvent k j =
      Set.pi (trialCells k j : Set Cell) (trialRegion k j) := rfl
example (k j : ℕ) :
    trialEvents k j = List.ofFn (fun r : Fin 84 =>
      (((forcingAddress k r.val).1, 84*j+r.val), 0)) := rfl
example (K : ℕ) :
    quietEvent K = Set.pi
      ((Finset.range 4 ×ˢ Finset.range K : Finset Cell) : Set Cell)
      (fun _ => zeroMarkCell) := rfl

-- Group 1: physical front, whole-prefix readout, and measurable arrival events.
example :
    (∀ (m n : ℕ) (s : PhysicalState), GoodAt m s →
      (Reached n s ↔ n ≤ m)) ∧
    (∀ (m n : ℕ) (s : PhysicalState),
      GoodAt m s → GoodAt n s → m = n) ∧
    (∀ (m n : ℕ) (s : PhysicalState), GoodAt m s →
      (Reached n s ↔
        ∀ i < n, physicalField s (3*i+1) = taskBaseNat (i+1))) ∧
    (∀ n : ℕ, MeasurableSet {s : PhysicalState | Reached n s}) ∧
    (∀ (s0 : PhysicalState) (n k : ℕ),
      MeasurableSet {ω : Sample | Reached n (P ω s0 ((k : ℝ)*Δ))}) ∧
    (∀ (s0 : PhysicalState) (n : ℕ),
      MeasurableSet {ω : Sample | ∃ k : ℕ,
        Reached n (P ω s0 ((k : ℝ)*Δ))}) ∧
    (∀ s0 : PhysicalState,
      MeasurableSet {ω : Sample | ∀ n : ℕ, ∃ k : ℕ,
        Reached n (P ω s0 ((k : ℝ)*Δ))}) :=
  SquareChainLearningLiveness.reached_iff_front

-- Group 2: arbitrary-time same-path monotonicity plus the actual local write.
example :
    (∀ (s0 : PhysicalState), GoodAt 0 s0 →
      ∀ᵐ ω ∂μ, ∀ (s t : ℝ), 0 ≤ s → s ≤ t →
        ∀ n : ℕ, Reached n (P ω s0 s) → Reached n (P ω s0 t)) ∧
    (∀ (m center : ℕ) (z : Fin 4 × ℝ) (state : PhysicalState),
      GoodAt m state →
      let after := changedPhase center
        (labelSide z.1) (labelForward z.1) (physicalPhase state)
      (Reached (m+1) (markedPhysicalUpdate center z state) ↔
        z.2 ≤ localAddressRate center
          (labelSide z.1) (labelForward z.1) state / rateUpper ∧
        localSelected center (physicalPhase state) after
          (physicalField state) = some m) ∧
      (Reached (m+1) (markedPhysicalUpdate center z state) →
        physicalField (markedPhysicalUpdate center z state) =
          observedMaskEuler m after (physicalField state))) :=
  SquareChainLearningLiveness.actual_progress_monotone

-- Group 3: coverage by actual updates, accepted progress, and complete replay.
example :
    (∀ k : ℕ, (forcingWord k).length = 84) ∧
    (∀ (k : ℕ) (state : PhysicalState)
        (target : Fin 3 → SizeParametricStarChainJointAdaptiveProcess.Phase),
      ∃ r : ℕ, r ≤ 84 ∧
        (∀ i : Fin 3,
          physicalPhase (wordState k r state) (2*k+i.val) = target i) ∧
        physicalPhase (wordState k r state) (2*k+3) =
          physicalPhase state (2*k+3)) ∧
    (∀ (k : ℕ) (state : PhysicalState),
      GoodAt k state → Reached (k+1) (wordState k 84 state)) ∧
    (∀ (s0 : PhysicalState) (ω : Sample) (k j : ℕ),
      GoodClocks clockSlabWidth ω →
      GoodAt k (P ω s0 (trialStart j)) →
      ω ∈ forcingEvent k j →
      PrefixAgree (k+2)
        (P ω s0 (trialEnd j))
        (wordState k 84 (P ω s0 (trialStart j))) ∧
      Reached (k+1) (P ω s0 (trialEnd j))) :=
  SquareChainLearningLiveness.local_forcing_word_progress

-- Group 4: complete marked-cell independence, positive mass and recurrence.
example :
    (∀ k j : ℕ, MeasurableSet (forcingEvent k j)) ∧
    (∀ k j : ℕ, 0 < μ (forcingEvent k j)) ∧
    (∀ k j : ℕ, μ (forcingEvent k j) = μ (forcingEvent k 0)) ∧
    (∀ (k i j : ℕ), i ≠ j →
      Disjoint (trialCells k i) (trialCells k j)) ∧
    (∀ k : ℕ, iIndepSet (forcingEvent k) μ) ∧
    (∀ᵐ ω ∂μ, ∀ k J : ℕ,
      ∃ j : ℕ, J ≤ j ∧ ω ∈ forcingEvent k j) :=
  SquareChainLearningLiveness.forcing_events_recur_ae

-- Group 5: one probability-one event for all prefixes, for each fixed s0.
example (s0 : PhysicalState) (hs0 : GoodAt 0 s0) :
    ∀ᵐ ω ∂μ,
      (∀ n : ℕ, ∃ k : ℕ,
        Reached n (P ω s0 ((k : ℝ)*Δ))) ∧
      (∀ n : ℕ, ∃ k : ℕ,
        ∀ i < n,
          physicalField (P ω s0 ((k : ℝ)*Δ)) (3*i+1) =
            taskBaseNat (i+1)) ∧
      (∀ T : ℝ, ∃ boundary : ℕ,
        ∀ t : ℝ, 0 ≤ t → t ≤ T →
          ∃ m : ℕ, m ≤ boundary ∧ GoodAt m (P ω s0 t)) ∧
      (∀ T : ℝ, ∃ times : Finset ℝ,
        ∀ s t : ℝ, 0 ≤ s → s ≤ t → t ≤ T →
          (∀ u ∈ times, ¬ (s < u ∧ u ≤ t)) →
          physicalField (P ω s0 s) = physicalField (P ω s0 t)) :=
  SquareChainLearningLiveness.every_finite_prefix_reached_ae s0 hs0

-- Group 6: frozen coupling, native finite budget, no deadline, domain limits.
example :
    (∀ (s0 : PhysicalState) (path : ℝ → PhysicalState),
      GoodAt 0 s0 → CouplingFrozenAt s0 path →
      ∀ t : ℝ, ¬ Reached 1 (path t)) ∧
    (∀ (m : ℕ) (hm : 0 < m) (raw : RawState m)
        (ω : Sample) (t : ℝ),
      (finiteRawClockProcess m hm ω raw t).history.count ≤ m) ∧
    (∀ K : ℕ,
      MeasurableSet (quietEvent K) ∧ 0 < μ (quietEvent K)) ∧
    (∀ (s0 : PhysicalState) (ω : Sample) (K : ℕ),
      GoodAt 0 s0 → GoodClocks clockSlabWidth ω →
      ω ∈ quietEvent K →
      ∀ t : ℝ, 0 ≤ t → t ≤ (K : ℝ)*Δ →
        ¬ Reached 1 (P ω s0 t)) ∧
    AmbientDistantControl ∧ AmbientOutsideSupportControl :=
  SquareChainLearningLiveness.liveness_boundary_controls

end
end IL01ExpectedContract
