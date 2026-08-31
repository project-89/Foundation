/-
Rung 0 -- an all-time carrier for a finite direct pushed-rate jump process.

The state skeleton uses the normalized no-self jump row from
`FinitePushedRateJumpProcess`.  Independently, the carrier samples iid
`Exp(1)` seeds.  At an active state a seed is divided by the true exit
intensity; at a stopped state the physical holding time is `infinity`.

The independent seeds are latent noise, not proposal epochs.  One skeleton
step before stopping is one genuine state change.  The real-time evaluator
below is totalized on the null set of explosive raw samples, but this file
makes no cadlag, semigroup, generator-domain, or strong-Markov claim.
-/
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcess
import Foundation.Rung0_Substrate.InfiniteClockedMarkovProcess
import Foundation.Rung0_Substrate.FiniteBlockAbsorption
import Mathlib.MeasureTheory.Integral.Layercake
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals

namespace Foundation.Rung0

open Filter MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Topology

namespace FinitePushedRateJumpProcessClock

open FinitePushedRateJumpProcess
open InfiniteClockedMarkovProcess
open FiniteBlockAbsorption
open FiniteRecordBudgetAdaptiveProcess
open FiniteOscillatorFluctuationTheorem

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## The all-time direct jump skeleton -/

/-- The direct jump PMF promoted to a Markov kernel on the finite carrier. -/
noncomputable def jumpMeasureKernel (system : RateSystem State) :
    Kernel State State :=
  Kernel.ofFunOfCountable fun state ↦ (system.jumpRow state).toMeasure

instance jumpMeasureKernel_isMarkov (system : RateSystem State) :
    IsMarkovKernel (jumpMeasureKernel system) := by
  constructor
  intro state
  change IsProbabilityMeasure ((system.jumpRow state).toMeasure)
  infer_instance

@[simp]
theorem jumpMeasureKernel_apply (system : RateSystem State) (state : State) :
    jumpMeasureKernel system state = (system.jumpRow state).toMeasure := rfl

/-- At step `n`, the last state in the observed prefix selects the next
direct-jump row. -/
noncomputable def prefixJumpKernel (system : RateSystem State) (n : ℕ) :
    Kernel ((i : Finset.Iic n) → State) State :=
  (jumpMeasureKernel system).comap
    (fun history ↦ history ⟨n, Finset.mem_Iic.mpr le_rfl⟩) (by fun_prop)

instance prefixJumpKernel_isMarkov (system : RateSystem State) (n : ℕ) :
    IsMarkovKernel (prefixJumpKernel system n) := by
  unfold prefixJumpKernel
  infer_instance

@[simp]
theorem prefixJumpKernel_apply (system : RateSystem State) (n : ℕ)
    (history : (i : Finset.Iic n) → State) :
    prefixJumpKernel system n history =
      (system.jumpRow
        (history ⟨n, Finset.mem_Iic.mpr le_rfl⟩)).toMeasure := rfl

/-- Ionescu--Tulcea law of the stopped direct-jump skeleton. -/
noncomputable def skeletonMeasure (system : RateSystem State)
    (initial : State) : Measure (ℕ → State) :=
  Kernel.trajMeasure (PMF.pure initial).toMeasure
    (fun n ↦ prefixJumpKernel system n)

instance skeletonMeasure_isProbabilityMeasure (system : RateSystem State)
    (initial : State) :
    IsProbabilityMeasure (skeletonMeasure system initial) := by
  unfold skeletonMeasure
  infer_instance

/-- Exact finite-prefix/next-state factorization of the direct skeleton. -/
theorem skeleton_prefix_next_factorization (system : RateSystem State)
    (initial : State) (n : ℕ) :
    (skeletonMeasure system initial).map (Preorder.frestrictLe n) ⊗ₘ
        prefixJumpKernel system n =
      (skeletonMeasure system initial).map
        (fun path ↦ (Preorder.frestrictLe n path, path (n + 1))) := by
  simpa [skeletonMeasure] using
    (Kernel.map_frestrictLe_trajMeasure_compProd_eq_map_trajMeasure
      (X := fun _ ↦ State)
      (μ₀ := (PMF.pure initial).toMeasure)
      (κ := fun n ↦ prefixJumpKernel system n) (a := n))

/-! ## Exact finite shadows and coordinate marginals -/

/-- Restrict an infinite direct skeleton to its first `steps + 1` states. -/
def finiteSkeletonPrefix (steps : ℕ) (skeleton : ℕ → State) :
    FinitePath State steps :=
  fun i ↦ skeleton i

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem measurable_finiteSkeletonPrefix (steps : ℕ) :
    Measurable (finiteSkeletonPrefix (State := State) steps) := by
  apply measurable_pi_lambda
  intro i
  simpa [finiteSkeletonPrefix] using
    (measurable_pi_apply (i : ℕ) :
      Measurable (fun skeleton : ℕ → State ↦ skeleton (i : ℕ)))

/-- The zero-coordinate marginal is the supplied point mass. -/
theorem skeletonMeasure_map_zero (system : RateSystem State) (initial : State) :
    Measure.map (fun skeleton : ℕ → State ↦ skeleton 0)
        (skeletonMeasure system initial) =
      (PMF.pure initial).toMeasure := by
  let transition := fun n ↦ prefixJumpKernel system n
  let initialMeasure : Measure State := (PMF.pure initial).toMeasure
  let zeroEquiv : ((i : Finset.Iic 0) → State) ≃ᵐ State :=
    MeasurableEquiv.piUnique _
  have hzero_meas : Measurable
      (zeroEquiv : ((i : Finset.Iic 0) → State) → State) :=
    zeroEquiv.measurable
  let zeroKernel : Kernel ((i : Finset.Iic 0) → State) State :=
    Kernel.deterministic
      (zeroEquiv : ((i : Finset.Iic 0) → State) → State) hzero_meas
  have hkernel :
      (Kernel.traj transition 0).map
          (fun skeleton : ℕ → State ↦ skeleton 0) = zeroKernel := by
    have heval : (fun skeleton : ℕ → State ↦ skeleton 0) =
        zeroEquiv ∘ Preorder.frestrictLe 0 := by
      funext skeleton
      rfl
    rw [heval, Kernel.map_comp_right _ (by fun_prop) hzero_meas,
      Kernel.traj_map_frestrictLe_of_le
        (X := fun _ : ℕ ↦ State) (κ := transition) le_rfl,
      Kernel.deterministic_map]
    all_goals first | rfl | exact hzero_meas
  unfold skeletonMeasure Kernel.trajMeasure
  rw [Measure.map_comp _ _ (measurable_pi_apply 0), hkernel]
  unfold zeroKernel
  rw [Measure.deterministic_comp_eq_map]
  exact zeroEquiv.map_map_symm

/-- Measurable reindexing between Mathlib's `Iic` convention and finite
paths indexed by `Fin (steps+1)`. -/
def iicFinitePathEquiv (steps : ℕ) :
    ((i : Finset.Iic steps) → State) ≃ᵐ FinitePath State steps where
  toFun history i := history
    ⟨i, Finset.mem_Iic.mpr (Nat.le_of_lt_succ i.isLt)⟩
  invFun path i := path
    ⟨i, Nat.lt_succ_of_le (Finset.mem_Iic.mp i.property)⟩
  left_inv history := by
    funext i
    rfl
  right_inv path := by
    funext i
    rfl
  measurable_toFun := by fun_prop
  measurable_invFun := by fun_prop

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem iicFinitePathEquiv_restrict (steps : ℕ) (skeleton : ℕ → State) :
    iicFinitePathEquiv (State := State) steps
        (Preorder.frestrictLe steps skeleton) =
      finiteSkeletonPrefix steps skeleton := rfl

/-- Every finite direct-skeleton cylinder has exactly the independently
constructed finite-path PMF mass. -/
theorem skeletonMeasure_finiteSkeletonPrefix_singleton
    (system : RateSystem State) (initial : State) :
    ∀ (steps : ℕ) (path : FinitePath State steps),
      skeletonMeasure system initial
          {skeleton | finiteSkeletonPrefix steps skeleton = path} =
        finitePathPMF system.jumpRow initial steps path := by
  intro steps
  induction steps with
  | zero =>
      intro path
      have hevent :
          {skeleton : ℕ → State |
              finiteSkeletonPrefix 0 skeleton = path} =
            (fun skeleton : ℕ → State ↦ skeleton 0) ⁻¹' {path 0} := by
        ext skeleton
        constructor
        · intro hpath
          change skeleton 0 = path 0
          exact congrFun hpath 0
        · intro hzero
          funext i
          have hi : i = (0 : Fin 1) := Fin.eq_zero i
          subst i
          exact hzero
      rw [hevent,
        ← Measure.map_apply (measurable_pi_apply 0)
          (MeasurableSet.singleton (path 0)),
        skeletonMeasure_map_zero]
      rw [(PMF.pure initial).toMeasure_apply_singleton
        (path 0) (MeasurableSet.singleton _)]
      by_cases hzero : path 0 = initial
      · have hpath : path = fun _ ↦ initial := by
          funext i
          simpa [Fin.eq_zero i] using hzero
        subst path
        simp [finitePathPMF]
      · have hpath : path ≠ fun _ ↦ initial := by
          intro hconstant
          exact hzero (congrFun hconstant 0)
        simp [finitePathPMF, PMF.pure_apply, hzero, hpath]
  | succ steps ih =>
      intro path
      let prefixPath : FinitePath State steps := fun i ↦ path i.castSucc
      let next : State := path (Fin.last steps).succ
      let prefixEquiv := iicFinitePathEquiv (State := State) steps
      let history : (i : Finset.Iic steps) → State :=
        prefixEquiv.symm prefixPath
      let joint : (ℕ → State) →
          ((i : Finset.Iic steps) → State) × State :=
        fun skeleton ↦
          (Preorder.frestrictLe steps skeleton, skeleton (steps + 1))
      have hevent :
          {skeleton : ℕ → State |
              finiteSkeletonPrefix (steps + 1) skeleton = path} =
            joint ⁻¹' ({history} ×ˢ {next}) := by
        ext skeleton
        constructor
        · intro hpath
          have hprefix : finiteSkeletonPrefix steps skeleton = prefixPath := by
            funext i
            exact congrFun hpath i.castSucc
          have hhistory : Preorder.frestrictLe steps skeleton = history := by
            apply prefixEquiv.injective
            simpa [prefixEquiv, history] using hprefix
          have hnext : skeleton (steps + 1) = next := by
            simpa [finiteSkeletonPrefix, next] using
              congrFun hpath (Fin.last steps).succ
          exact ⟨hhistory, hnext⟩
        · rintro ⟨hhistory, hnext⟩
          apply (pathSnocEquiv steps).injective
          apply Prod.ext
          · change finiteSkeletonPrefix steps skeleton = prefixPath
            rw [← iicFinitePathEquiv_restrict]
            simpa [joint, prefixEquiv, history] using
              congrArg prefixEquiv hhistory
          · simpa [joint, pathSnocEquiv, finiteSkeletonPrefix, next] using hnext
      have hjoint_meas : Measurable joint :=
        (Preorder.measurable_frestrictLe steps).prodMk
          (measurable_pi_apply (steps + 1))
      have hsnoc : snocPath prefixPath next = path := by
        change snocPath (dropLastPath path) (terminalState path) = path
        exact snocPath_dropLastPath_terminalState path
      calc
        skeletonMeasure system initial
            {skeleton | finiteSkeletonPrefix (steps + 1) skeleton = path} =
            Measure.map joint (skeletonMeasure system initial)
              ({history} ×ˢ {next}) := by
          rw [hevent, Measure.map_apply hjoint_meas
            ((MeasurableSet.singleton history).prod
              (MeasurableSet.singleton next))]
        _ = ((skeletonMeasure system initial).map
              (Preorder.frestrictLe steps) ⊗ₘ prefixJumpKernel system steps)
              ({history} ×ˢ {next}) := by
          rw [skeleton_prefix_next_factorization]
        _ = ∫⁻ observed in {history},
              prefixJumpKernel system steps observed {next}
              ∂((skeletonMeasure system initial).map
                (Preorder.frestrictLe steps)) := by
          rw [Measure.compProd_apply_prod
            (MeasurableSet.singleton history) (MeasurableSet.singleton next)]
        _ = prefixJumpKernel system steps history {next} *
              (skeletonMeasure system initial).map
                (Preorder.frestrictLe steps) {history} := by
          rw [lintegral_singleton]
        _ = system.jumpRow (terminalState prefixPath) next *
              finitePathPMF system.jumpRow initial steps prefixPath := by
          congr 1
          · rw [prefixJumpKernel_apply, PMF.toMeasure_apply_singleton]
            congr 2
            simp
          · rw [Measure.map_apply (Preorder.measurable_frestrictLe steps)
                (MeasurableSet.singleton history)]
            have hpreevent :
                (Preorder.frestrictLe steps) ⁻¹'
                    ({history} : Set ((i : Finset.Iic steps) → State)) =
                  {skeleton : ℕ → State |
                    finiteSkeletonPrefix steps skeleton = prefixPath} := by
              ext skeleton
              constructor
              · intro hrestricted
                change Preorder.frestrictLe steps skeleton = history at hrestricted
                change finiteSkeletonPrefix steps skeleton = prefixPath
                rw [← iicFinitePathEquiv_restrict]
                simpa [history, prefixEquiv] using
                  congrArg prefixEquiv hrestricted
              · intro hprefix
                change Preorder.frestrictLe steps skeleton = history
                apply prefixEquiv.injective
                simpa [history, prefixEquiv] using hprefix
            rw [hpreevent, ih prefixPath]
        _ = finitePathPMF system.jumpRow initial (steps + 1) path := by
          rw [mul_comm,
            ← finitePathPMF_snoc_apply system.jumpRow initial prefixPath next,
            hsnoc]

/-- Exact measure-valued finite shadow of the direct skeleton. -/
theorem skeletonMeasure_map_finiteSkeletonPrefix (system : RateSystem State)
    (initial : State) (steps : ℕ) :
    Measure.map (finiteSkeletonPrefix steps) (skeletonMeasure system initial) =
      (finitePathPMF system.jumpRow initial steps).toMeasure := by
  apply Measure.ext_of_singleton
  intro path
  rw [Measure.map_apply (measurable_finiteSkeletonPrefix steps)
      (MeasurableSet.singleton path)]
  change skeletonMeasure system initial
      {skeleton | finiteSkeletonPrefix steps skeleton = path} = _
  rw [skeletonMeasure_finiteSkeletonPrefix_singleton,
    (finitePathPMF system.jumpRow initial steps).toMeasure_apply_singleton
      path (MeasurableSet.singleton path)]

/-- Mapping a finite path to its endpoint recovers independent iteration of
the direct jump row. -/
theorem finitePathPMF_map_terminalState (system : RateSystem State)
    (initial : State) : ∀ steps,
    (finitePathPMF system.jumpRow initial steps).map terminalState =
      iteratePMF system.jumpRow initial steps := by
  intro steps
  induction steps with
  | zero =>
      rw [finitePathPMF, PMF.pure_map, iteratePMF]
      rfl
  | succ steps ih =>
      rw [finitePathPMF, PMF.map_bind, iteratePMF_succ]
      calc
        (finitePathPMF system.jumpRow initial steps).bind
            (fun path ↦
              ((system.jumpRow (terminalState path)).map
                (snocPath path)).map terminalState) =
            (finitePathPMF system.jumpRow initial steps).bind
              (fun path ↦ system.jumpRow (terminalState path)) := by
                apply congrArg
                funext path
                rw [PMF.map_comp]
                have hcomp : terminalState ∘ snocPath path = id := by
                  funext next
                  exact terminalState_snocPath path next
                rw [hcomp, PMF.map_id]
        _ = ((finitePathPMF system.jumpRow initial steps).map
              terminalState).bind system.jumpRow := by
                rw [PMF.bind_map]
                rfl
        _ = (iteratePMF system.jumpRow initial steps).bind
              system.jumpRow := by rw [ih]

/-- Exact coordinate marginal of the all-time direct skeleton. -/
theorem skeletonMeasure_map_coordinate (system : RateSystem State)
    (initial : State) (steps : ℕ) :
    Measure.map (fun skeleton : ℕ → State ↦ skeleton steps)
        (skeletonMeasure system initial) =
      (iteratePMF system.jumpRow initial steps).toMeasure := by
  have hpref := skeletonMeasure_map_finiteSkeletonPrefix system initial steps
  have hterminal : (fun skeleton : ℕ → State ↦ skeleton steps) =
      terminalState ∘ finiteSkeletonPrefix steps := by
    funext skeleton
    rfl
  have hterminalMeasurable : Measurable
      (terminalState : FinitePath State steps → State) :=
    measurable_pi_apply (Fin.last steps)
  rw [hterminal,
    ← Measure.map_map hterminalMeasurable
      (measurable_finiteSkeletonPrefix steps), hpref]
  calc
    Measure.map terminalState
        (finitePathPMF system.jumpRow initial steps).toMeasure =
        ((finitePathPMF system.jumpRow initial steps).map
          terminalState).toMeasure := by
      ext measurableSet hmeasurableSet : 1
      rw [PMF.toMeasure_map_apply _ _ _ hterminalMeasurable hmeasurableSet,
        Measure.map_apply hterminalMeasurable hmeasurableSet]
    _ = (iteratePMF system.jumpRow initial steps).toMeasure :=
      congrArg PMF.toMeasure
        (finitePathPMF_map_terminalState system initial steps)

/-- Exact stopped/nonstopped coordinate probability. -/
theorem skeleton_nonstopped_coordinate_exact (system : RateSystem State)
    (initial : State) (steps : ℕ) :
    skeletonMeasure system initial
        {skeleton | ¬ system.stopped (skeleton steps)} =
      predicateMass (fun state ↦ ¬ system.stopped state)
        (iteratePMF system.jumpRow initial steps) := by
  have hmap := skeletonMeasure_map_coordinate system initial steps
  have hmeas : MeasurableSet {state : State | ¬ system.stopped state} :=
    MeasurableSet.of_discrete
  have := congrArg (fun measure : Measure State ↦
    measure {state | ¬ system.stopped state}) hmap
  rw [Measure.map_apply (measurable_pi_apply steps) hmeas] at this
  simpa only [predicateMass, Set.preimage_setOf_eq] using this

/-! ## Independent unit-exponential seeds -/

/-- The reusable iid `Exp(1)` seed law. -/
abbrev seedSequenceMeasure : Measure (ℕ → ℝ) :=
  waitSequenceMeasure 1 zero_lt_one

/-- A direct-jump skeleton paired with its independent unit-exponential
seeds. -/
abbrev SeededJumpSample (State : Type*) := (ℕ → State) × (ℕ → ℝ)

/-- Probability law of the skeleton and independent seed sequence. -/
noncomputable def seededJumpMeasure (system : RateSystem State)
    (initial : State) : Measure (SeededJumpSample State) :=
  (skeletonMeasure system initial).prod seedSequenceMeasure

instance seededJumpMeasure_isProbabilityMeasure (system : RateSystem State)
    (initial : State) :
    IsProbabilityMeasure (seededJumpMeasure system initial) := by
  unfold seededJumpMeasure seedSequenceMeasure
  infer_instance

/-- The exact skeleton marginal; independent clock seeds do not alter the
embedded direct-jump policy. -/
theorem seededJumpMeasure_map_skeleton (system : RateSystem State)
    (initial : State) :
    Measure.map Prod.fst (seededJumpMeasure system initial) =
      skeletonMeasure system initial := by
  simp [seededJumpMeasure]

/-- The exact iid unit-exponential seed marginal. -/
theorem seededJumpMeasure_map_seeds (system : RateSystem State)
    (initial : State) :
    Measure.map Prod.snd (seededJumpMeasure system initial) =
      seedSequenceMeasure := by
  simp [seededJumpMeasure]

/-- The direct skeleton and the entire latent seed sequence are independent. -/
theorem skeleton_seeds_independent (system : RateSystem State)
    (initial : State) :
    IndepFun Prod.fst Prod.snd (seededJumpMeasure system initial) := by
  simpa [seededJumpMeasure] using
    (indepFun_prod (X := id) (Y := id)
      (μ := skeletonMeasure system initial) (ν := seedSequenceMeasure)
      measurable_id measurable_id)

/-- Every latent seed coordinate has exactly the `Exp(1)` law. -/
theorem seededJumpMeasure_map_seedCoordinate (system : RateSystem State)
    (initial : State) (n : ℕ) :
    Measure.map (fun sample : SeededJumpSample State ↦ sample.2 n)
        (seededJumpMeasure system initial) = expMeasure 1 := by
  rw [show (fun sample : SeededJumpSample State ↦ sample.2 n) =
      (fun seeds : ℕ → ℝ ↦ seeds n) ∘ Prod.snd by rfl,
    ← Measure.map_map (by fun_prop) (by fun_prop),
    seededJumpMeasure_map_seeds]
  exact waitSequenceMeasure_map_coordinate 1 zero_lt_one n

/-! ## State-dependent scaling and the true physical clock -/

/-- Real active-state scaling of one latent `Exp(1)` seed.  It is used only
under the proof that the state is active, hence the divisor is positive. -/
def scaledActiveSeed (system : RateSystem State) (state : State)
    (seed : ℝ) : ℝ := seed / system.exitIntensity state

/-- A finite global clock ceiling.  The extra one keeps it strictly positive
even when every state is stopped. -/
def exitCeiling (system : RateSystem State) : ℝ :=
  1 + ∑ state, system.exitIntensity state

theorem exitCeiling_positive (system : RateSystem State) :
    0 < exitCeiling system := by
  unfold exitCeiling
  have hsum : 0 ≤ ∑ state, system.exitIntensity state :=
    Finset.sum_nonneg fun state _ ↦ system.exitIntensity_nonnegative state
  linarith

theorem exitIntensity_lt_exitCeiling (system : RateSystem State)
    (state : State) :
    system.exitIntensity state < exitCeiling system := by
  unfold exitCeiling
  have hle : system.exitIntensity state ≤
      ∑ candidate, system.exitIntensity candidate :=
    Finset.single_le_sum
      (fun candidate _ ↦ system.exitIntensity_nonnegative candidate)
      (Finset.mem_univ state)
  linarith

/-- Scaling a unit exponential seed by a positive rate gives exactly the
exponential law at that rate. -/
theorem map_expMeasure_one_div (rate : ℝ) (hrate : 0 < rate) :
    Measure.map (fun seed : ℝ ↦ seed / rate) (expMeasure 1) =
      expMeasure rate := by
  letI : IsProbabilityMeasure (expMeasure 1) :=
    isProbabilityMeasure_expMeasure zero_lt_one
  letI : IsProbabilityMeasure (expMeasure rate) :=
    isProbabilityMeasure_expMeasure hrate
  have hmeasurable : Measurable (fun seed : ℝ ↦ seed / rate) := by
    fun_prop
  letI : IsProbabilityMeasure
      (Measure.map (fun seed : ℝ ↦ seed / rate) (expMeasure 1)) :=
    Measure.isProbabilityMeasure_map hmeasurable.aemeasurable
  apply Measure.ext_of_Iic
  intro x
  rw [Measure.map_apply hmeasurable measurableSet_Iic]
  have hpreimage :
      (fun seed : ℝ ↦ seed / rate) ⁻¹' Iic x = Iic (rate * x) := by
    ext seed
    simp only [mem_preimage, mem_Iic]
    constructor
    · intro h
      have h' := (div_le_iff₀ hrate).mp h
      nlinarith
    · intro h
      apply (div_le_iff₀ hrate).mpr
      nlinarith
  rw [hpreimage, ← ofReal_cdf, cdf_expMeasure_eq zero_lt_one,
    ← ofReal_cdf, cdf_expMeasure_eq hrate]
  by_cases hx : 0 ≤ x
  · rw [if_pos hx, if_pos (mul_nonneg hrate.le hx)]
    congr 2
    ring
  · have hproduct : ¬ 0 ≤ rate * x := by
      exact not_le.mpr (mul_neg_of_pos_of_neg hrate (not_le.mp hx))
    simp [hx, hproduct]

/-- Exact active-state conditional holding law, stated at the seed level.
The stopped branch is deliberately absent: stopped states have infinite
physical holding, not an `Exp(0)` law. -/
theorem scaledActiveSeed_law (system : RateSystem State) {state : State}
    (hactive : ¬ system.stopped state) :
    Measure.map (scaledActiveSeed system state) (expMeasure 1) =
      expMeasure (system.exitIntensity state) := by
  exact map_expMeasure_one_div _ (system.exitIntensity_positive hactive)

/-- The `max` totalization used by the physical clock agrees almost surely
with raw active scaling, hence has the same exact exponential law. -/
theorem maxScaledActiveSeed_law (system : RateSystem State) {state : State}
    (hactive : ¬ system.stopped state) :
    Measure.map
        (fun seed : ℝ ↦ max seed 0 / system.exitIntensity state)
        (expMeasure 1) =
      expMeasure (system.exitIntensity state) := by
  letI : IsProbabilityMeasure (expMeasure 1) :=
    isProbabilityMeasure_expMeasure zero_lt_one
  calc
    Measure.map
        (fun seed : ℝ ↦ max seed 0 / system.exitIntensity state)
        (expMeasure 1) =
        Measure.map (scaledActiveSeed system state) (expMeasure 1) := by
      apply Measure.map_congr
      have hpositive : ∀ᵐ seed ∂(expMeasure 1), 0 < seed := by
        rw [ae_iff]
        have hset : {seed : ℝ | ¬ 0 < seed} = Iic 0 := by
          ext seed
          simp
        rw [hset]
        exact expMeasure_apply_Iic_zero 1 zero_lt_one
      exact hpositive.mono fun seed hseed ↦ by
        simp [scaledActiveSeed, max_eq_left hseed.le]
    _ = expMeasure (system.exitIntensity state) :=
      scaledActiveSeed_law system hactive

/-- Real-valued active holding coordinate.  Its use as a physical holding
law is always guarded by activity; the stopped physical branch is the
separate `infinity` value below. -/
def activeHoldingReal (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ) : ℝ :=
  max (sample.2 n) 0 / system.exitIntensity (sample.1 n)

omit [Nonempty State] in
theorem measurable_activeHoldingReal (system : RateSystem State) (n : ℕ) :
    Measurable (fun sample : SeededJumpSample State ↦
      activeHoldingReal system sample n) := by
  unfold activeHoldingReal
  fun_prop

/-- A fixed active-state scaling of one seed coordinate has exactly the true
exit-rate exponential law under the full joint skeleton/seed measure. -/
theorem seededJumpMeasure_map_fixedActiveHolding
    (system : RateSystem State) (initial state : State)
    (hactive : ¬ system.stopped state) (n : ℕ) :
    Measure.map
        (fun sample : SeededJumpSample State ↦
          max (sample.2 n) 0 / system.exitIntensity state)
        (seededJumpMeasure system initial) =
      expMeasure (system.exitIntensity state) := by
  let scale : ℝ → ℝ :=
    fun seed ↦ max seed 0 / system.exitIntensity state
  have hscale : Measurable scale := by
    dsimp [scale]
    fun_prop
  have hcoordinate : Measurable
      (fun sample : SeededJumpSample State ↦ sample.2 n) := by
    fun_prop
  rw [show (fun sample : SeededJumpSample State ↦
      max (sample.2 n) 0 / system.exitIntensity state) =
        scale ∘ (fun sample : SeededJumpSample State ↦ sample.2 n) by rfl,
    ← Measure.map_map hscale hcoordinate,
    seededJumpMeasure_map_seedCoordinate]
  exact maxScaledActiveSeed_law system hactive

/-- The skeleton is independent of a fixed active-state scaling of any one
latent seed coordinate. -/
theorem skeleton_fixedActiveHolding_independent
    (system : RateSystem State) (initial state : State) (n : ℕ) :
    IndepFun Prod.fst
      (fun sample : SeededJumpSample State ↦
        max (sample.2 n) 0 / system.exitIntensity state)
      (seededJumpMeasure system initial) := by
  have hscale : Measurable (fun seeds : ℕ → ℝ ↦
      max (seeds n) 0 / system.exitIntensity state) := by
    fun_prop
  simpa [Function.comp_def] using
    (skeleton_seeds_independent system initial).comp measurable_id hscale

/-- Exact joint conditional rectangle factorization.  On any measurable
skeleton event contained in `{X_n = state}`, the real active holding at `n`
factors as that event's skeleton mass times `Exp(exitIntensity state)`.
This is a joint-law statement, not merely a standalone scaling identity. -/
theorem activeHolding_rectangle_factorization
    (system : RateSystem State) (initial state : State)
    (hactive : ¬ system.stopped state) (n : ℕ)
    {skeletonEvent : Set (ℕ → State)}
    (hskeleton : MeasurableSet skeletonEvent)
    (hcoordinate : skeletonEvent ⊆ {path | path n = state})
    {holdingEvent : Set ℝ} (hholding : MeasurableSet holdingEvent) :
    seededJumpMeasure system initial
        {sample | sample.1 ∈ skeletonEvent ∧
          activeHoldingReal system sample n ∈ holdingEvent} =
      skeletonMeasure system initial skeletonEvent *
        expMeasure (system.exitIntensity state) holdingEvent := by
  let fixedHolding : SeededJumpSample State → ℝ :=
    fun sample ↦ max (sample.2 n) 0 / system.exitIntensity state
  have hfixed : Measurable fixedHolding := by
    dsimp [fixedHolding]
    fun_prop
  have hevent :
      {sample : SeededJumpSample State |
          sample.1 ∈ skeletonEvent ∧
            activeHoldingReal system sample n ∈ holdingEvent} =
        Prod.fst ⁻¹' skeletonEvent ∩ fixedHolding ⁻¹' holdingEvent := by
    ext sample
    simp only [mem_setOf_eq, mem_inter_iff, mem_preimage]
    constructor
    · rintro ⟨hpath, hhold⟩
      refine ⟨hpath, ?_⟩
      have hstate := hcoordinate hpath
      change sample.1 n = state at hstate
      simpa [activeHoldingReal, fixedHolding, hstate] using hhold
    · rintro ⟨hpath, hhold⟩
      refine ⟨hpath, ?_⟩
      have hstate := hcoordinate hpath
      change sample.1 n = state at hstate
      simpa [activeHoldingReal, fixedHolding, hstate] using hhold
  have hindep :=
    skeleton_fixedActiveHolding_independent system initial state n
  have hfactor :=
    IndepFun.measure_inter_preimage_eq_mul hindep
      skeletonEvent holdingEvent hskeleton hholding
  rw [hevent, hfactor]
  congr 1
  · rw [← Measure.map_apply measurable_fst hskeleton,
      seededJumpMeasure_map_skeleton]
  · rw [← Measure.map_apply hfixed hholding]
    exact congrArg (fun measure : Measure ℝ ↦ measure holdingEvent)
      (seededJumpMeasure_map_fixedActiveHolding
        system initial state hactive n)

/-! ## The unit seed has mean one -/

theorem expMeasure_one_apply_Ioi {t : ℝ} (ht : 0 < t) :
    expMeasure 1 (Ioi t) = ENNReal.ofReal (Real.exp (-t)) := by
  letI : IsProbabilityMeasure (expMeasure 1) :=
    isProbabilityMeasure_expMeasure zero_lt_one
  have hcdf : expMeasure 1 (Iic t) =
      ENNReal.ofReal (1 - Real.exp (-t)) := by
    rw [← ofReal_cdf, cdf_expMeasure_eq zero_lt_one, if_pos ht.le]
    congr 2
    ring
  calc
    expMeasure 1 (Ioi t) = 1 - expMeasure 1 (Iic t) := by
      rw [← Set.compl_Iic,
        measure_compl measurableSet_Iic (measure_ne_top _ _), measure_univ]
    _ = 1 - ENNReal.ofReal (1 - Real.exp (-t)) := by rw [hcdf]
    _ = ENNReal.ofReal (Real.exp (-t)) := by
      have hexp_le_one : Real.exp (-t) ≤ 1 :=
        Real.exp_le_one_iff.mpr (neg_nonpos.mpr ht.le)
      rw [← ENNReal.ofReal_one,
        ← ENNReal.ofReal_sub 1 (sub_nonneg.mpr hexp_le_one)]
      congr 1
      ring

/-- The nonnegative unit-exponential seed has exact ENNReal mean one.  This
is proved by the tail integral (layer cake), not assumed as a moment API. -/
theorem lintegral_max_expMeasure_one :
    ∫⁻ seed, ENNReal.ofReal (max seed 0) ∂(expMeasure 1) = 1 := by
  letI : IsProbabilityMeasure (expMeasure 1) :=
    isProbabilityMeasure_expMeasure zero_lt_one
  rw [lintegral_eq_lintegral_meas_lt (expMeasure 1)
    (Eventually.of_forall fun seed ↦ le_max_right seed 0)
    ((measurable_id.max measurable_const).aemeasurable)]
  calc
    (∫⁻ t in Ioi (0 : ℝ),
        expMeasure 1 {seed : ℝ | t < max seed 0}) =
        ∫⁻ t in Ioi (0 : ℝ),
          ENNReal.ofReal (Real.exp (-t)) := by
      apply setLIntegral_congr_fun measurableSet_Ioi
      intro t ht
      have hset : {seed : ℝ | t < max seed 0} = Ioi t := by
        ext seed
        simp only [mem_setOf_eq, mem_Ioi]
        constructor
        · intro h
          by_cases hseed : 0 ≤ seed
          · simpa [max_eq_left hseed] using h
          · rw [max_eq_right (le_of_not_ge hseed)] at h
            exact False.elim ((not_lt_of_ge ht.le) h)
        · intro h
          exact h.trans_le (le_max_left seed 0)
      change expMeasure 1 {seed : ℝ | t < max seed 0} =
        ENNReal.ofReal (Real.exp (-t))
      rw [hset]
      exact expMeasure_one_apply_Ioi ht
    _ = ENNReal.ofReal
        (∫ t in Ioi (0 : ℝ), Real.exp (-t)) := by
      have hintegrable : IntegrableOn
          (fun t : ℝ ↦ Real.exp (-t)) (Ioi 0) := by
        simpa only [neg_one_mul] using
          (exp_neg_integrableOn_Ioi 0 zero_lt_one)
      exact (ofReal_integral_eq_lintegral_ofReal hintegrable
        (Eventually.of_forall fun t ↦ (Real.exp_pos (-t)).le)).symm
    _ = 1 := by
      rw [integral_exp_neg_Ioi_zero]
      norm_num

/-- Actual holding time.  Active states use `max(seed,0)/lambda(state)` in
`ENNReal`; stopped states hold forever.  Thus `lambda=0` is never passed to an
exponential law and never creates a zero-time epoch. -/
noncomputable def physicalHolding (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ) : ℝ≥0∞ := by
  classical
  exact if system.stopped (sample.1 n) then ∞
    else ENNReal.ofReal (max (sample.2 n) 0 / system.exitIntensity (sample.1 n))

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
theorem physicalHolding_stopped (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ)
    (hstopped : system.stopped (sample.1 n)) :
    physicalHolding system sample n = ∞ := by
  simp [physicalHolding, hstopped]

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
theorem physicalHolding_active (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ)
    (hactive : ¬ system.stopped (sample.1 n)) :
    physicalHolding system sample n =
      ENNReal.ofReal
        (max (sample.2 n) 0 / system.exitIntensity (sample.1 n)) := by
  simp [physicalHolding, hactive]

omit [Nonempty State] in
theorem measurable_physicalHolding (system : RateSystem State) (n : ℕ) :
    Measurable (fun sample : SeededJumpSample State ↦
      physicalHolding system sample n) := by
  classical
  unfold physicalHolding
  apply Measurable.ite
  · exact MeasurableSet.of_discrete.preimage
      ((measurable_pi_apply n).comp measurable_fst)
  · exact measurable_const
  · fun_prop

/-- Arrival time of skeleton coordinate `n`; coordinate zero is present at
physical time zero. -/
def physicalArrival (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ) : ℝ≥0∞ :=
  ∑ k ∈ Finset.range n, physicalHolding system sample k

omit [Nonempty State] in
theorem measurable_physicalArrival (system : RateSystem State) (n : ℕ) :
    Measurable (fun sample : SeededJumpSample State ↦
      physicalArrival system sample n) := by
  unfold physicalArrival
  exact Finset.measurable_fun_sum (Finset.range n)
    (fun k _ ↦ measurable_physicalHolding system k)

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
/-- The next arrival has the current holding time as its exact increment. -/
theorem physicalArrival_succ (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ) :
    physicalArrival system sample (n + 1) =
      physicalArrival system sample n + physicalHolding system sample n := by
  simp [physicalArrival, Finset.sum_range_succ]

/-- The physical hold dominates a unit-exponential seed slowed by the finite
global ceiling.  This is the load-bearing finite-state nonexplosion bound. -/
theorem ceilingScaledSeed_le_physicalHolding (system : RateSystem State)
    (sample : SeededJumpSample State) (n : ℕ) :
    ENNReal.ofReal
        (holdingTime sample.2 n / exitCeiling system) ≤
      physicalHolding system sample n := by
  classical
  by_cases hstopped : system.stopped (sample.1 n)
  · rw [physicalHolding_stopped system sample n hstopped]
    exact le_top
  · rw [physicalHolding_active system sample n hstopped]
    apply ENNReal.ofReal_le_ofReal
    unfold holdingTime
    exact div_le_div_of_nonneg_left (le_max_right _ _)
      (system.exitIntensity_positive hstopped)
      (exitIntensity_lt_exitCeiling system (sample.1 n)).le

/-- The ceiling-scaled iid arrival sequence lies below the true physical
arrival sequence at every coordinate. -/
theorem ofReal_seedArrival_div_le_physicalArrival
    (system : RateSystem State) (sample : SeededJumpSample State) (n : ℕ) :
    ENNReal.ofReal (arrivalTime sample.2 n / exitCeiling system) ≤
      physicalArrival system sample n := by
  unfold arrivalTime physicalArrival
  rw [Finset.sum_div, ENNReal.ofReal_sum_of_nonneg]
  · exact Finset.sum_le_sum fun k _ ↦
      ceilingScaledSeed_le_physicalHolding system sample k
  · intro k _
    exact div_nonneg (by simp [holdingTime])
      (exitCeiling_positive system).le

/-- Nonexplosion means that the physical arrival sequence escapes every
finite `ENNReal` horizon. -/
def Nonexplosive (system : RateSystem State)
    (sample : SeededJumpSample State) : Prop :=
  Tendsto (physicalArrival system sample) atTop (𝓝 ∞)

/-- Almost-sure nonexplosion of the iid seed carrier lifts pointwise to the
state-dependent finite direct clock. -/
theorem nonexplosive_of_seed_nonexplosive (system : RateSystem State)
    (sample : SeededJumpSample State)
    (hseed : InfiniteClockedMarkovProcess.Nonexplosive sample.2) :
    Nonexplosive system sample := by
  unfold Nonexplosive
  apply tendsto_nhds_top_mono'
    (ENNReal.tendsto_ofReal_atTop.comp
      (hseed.atTop_div_const (exitCeiling_positive system)))
  intro n
  exact ofReal_seedArrival_div_le_physicalArrival system sample n

/-- The direct state-dependent physical clock is nonexplosive almost surely.
The proof uses the existing iid `Exp(1)` Borel--Cantelli event and the finite
global exit ceiling; positivity alone is not mistaken for nonexplosion. -/
theorem seededJump_nonexplosive_ae (system : RateSystem State)
    (initial : State) :
    ∀ᵐ sample ∂(seededJumpMeasure system initial),
      Nonexplosive system sample := by
  let event : Set (ℕ → ℝ) := atTop.limsup longWaitEvent
  have hevent : MeasurableSet event :=
    MeasurableSet.measurableSet_limsup measurableSet_longWaitEvent
  have hevent_one : seedSequenceMeasure event = 1 := by
    exact longWait_limsup_measure_eq_one 1 zero_lt_one
  have hpreimage : seededJumpMeasure system initial (Prod.snd ⁻¹' event) = 1 := by
    rw [← Measure.map_apply measurable_snd hevent,
      seededJumpMeasure_map_seeds]
    exact hevent_one
  have hmem : ∀ᵐ sample ∂(seededJumpMeasure system initial),
      sample.2 ∈ event :=
    (mem_ae_iff_prob_eq_one (hevent.preimage measurable_snd)).mpr hpreimage
  exact hmem.mono fun sample hsample ↦
    nonexplosive_of_seed_nonexplosive system sample
      (limsup_longWaitEvent_subset_nonexplosive hsample)

/-! ## Totalized real-time state evaluation -/

/-- The `(n+1)`st physical arrival lies after the queried nonnegative time. -/
def crosses (system : RateSystem State) (sample : SeededJumpSample State)
    (time : ℝ≥0∞) (n : ℕ) : Prop :=
  time < physicalArrival system sample (n + 1)

theorem measurableSet_crosses (system : RateSystem State)
    (time : ℝ≥0∞) (n : ℕ) :
    MeasurableSet {sample : SeededJumpSample State |
      crosses system sample time n} := by
  exact measurableSet_lt measurable_const
    (measurable_physicalArrival system (n + 1))

def noCrossing (system : RateSystem State) (sample : SeededJumpSample State)
    (time : ℝ≥0∞) : Prop :=
  ¬ ∃ n, crosses system sample time n

theorem measurableSet_noCrossing (system : RateSystem State)
    (time : ℝ≥0∞) :
    MeasurableSet {sample : SeededJumpSample State |
      noCrossing system sample time} := by
  have hunion : MeasurableSet
      (⋃ n, {sample : SeededJumpSample State |
        crosses system sample time n}) :=
    MeasurableSet.iUnion (measurableSet_crosses system time)
  have heq : {sample : SeededJumpSample State |
      noCrossing system sample time} =
      (⋃ n, {sample : SeededJumpSample State |
        crosses system sample time n})ᶜ := by
    ext sample
    simp [noCrossing]
  rw [heq]
  exact hunion.compl

def crossingSearchPredicate (system : RateSystem State)
    (sample : SeededJumpSample State) (time : ℝ≥0∞) (n : ℕ) : Prop :=
  crosses system sample time n ∨
    (n = 0 ∧ noCrossing system sample time)

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
theorem crossingSearch_exists (system : RateSystem State)
    (sample : SeededJumpSample State) (time : ℝ≥0∞) :
    ∃ n, crossingSearchPredicate system sample time n := by
  classical
  by_cases hcross : ∃ n, crosses system sample time n
  · obtain ⟨n, hn⟩ := hcross
    exact ⟨n, Or.inl hn⟩
  · exact ⟨0, Or.inr ⟨rfl, hcross⟩⟩

/-- Number of direct jumps elapsed by a physical time.  Explosive raw
samples with no crossing totalize to zero. -/
noncomputable def elapsedCount (system : RateSystem State)
    (sample : SeededJumpSample State) (time : ℝ≥0∞) : ℕ := by
  classical
  exact Nat.find (crossingSearch_exists system sample time)

theorem measurable_elapsedCount (system : RateSystem State)
    (time : ℝ≥0∞) :
    Measurable (fun sample : SeededJumpSample State ↦
      elapsedCount system sample time) := by
  classical
  unfold elapsedCount
  apply measurable_find (fun sample ↦
    crossingSearch_exists system sample time)
  intro n
  by_cases hn : n = 0
  · subst n
    have heq : {sample : SeededJumpSample State |
        crossingSearchPredicate system sample time 0} =
        {sample | crosses system sample time 0} ∪
          {sample | noCrossing system sample time} := by
      ext sample
      simp [crossingSearchPredicate]
    rw [heq]
    exact (measurableSet_crosses system time 0).union
      (measurableSet_noCrossing system time)
  · have heq : {sample : SeededJumpSample State |
        crossingSearchPredicate system sample time n} =
        {sample | crosses system sample time n} := by
      ext sample
      simp [crossingSearchPredicate, hn]
    rw [heq]
    exact measurableSet_crosses system time n

/-- Totalized state observable at nonnegative physical time. -/
noncomputable def stateAt (system : RateSystem State)
    (sample : SeededJumpSample State) (time : ℝ≥0∞) : State :=
  sample.1 (elapsedCount system sample time)

theorem measurable_stateAt (system : RateSystem State)
    (time : ℝ≥0∞) :
    Measurable (fun sample : SeededJumpSample State ↦
      stateAt system sample time) := by
  intro target htarget
  have hcount : Measurable (fun sample : SeededJumpSample State ↦
      elapsedCount system sample time) := measurable_elapsedCount system time
  have hpreimage :
      (fun sample : SeededJumpSample State ↦
        stateAt system sample time) ⁻¹' target =
        ⋃ n : ℕ,
          {sample | elapsedCount system sample time = n} ∩
            {sample | sample.1 n ∈ target} := by
    ext sample
    simp [stateAt]
  rw [hpreimage]
  apply MeasurableSet.iUnion
  intro n
  exact ((MeasurableSet.singleton n).preimage hcount).inter
    (htarget.preimage ((measurable_pi_apply n).comp measurable_fst))

def finitePushedRateJumpProcessClockScope : String :=
  "finite stopped direct-jump Ionescu--Tulcea skeleton with exact finite shadows and coordinate marginals; independent iid Exp(1) latent seeds; exact joint active-holding rectangle factorization at the true state exit intensity; tail-integral proof that the unit seed has mean one; terminal infinite physical holding; measurable ENNReal arrivals, elapsed-count, and state-at-time observable; finite global exit ceiling and almost-sure nonexplosion; no proposal-epoch interpretation, Exp(0), zero-time terminal epochs, physical completion expectation yet, skeleton-at-arrivals theorem yet, cadlag theorem, semigroup, generator-domain, or strong-Markov claim"

end

end FinitePushedRateJumpProcessClock

end Foundation.Rung0
