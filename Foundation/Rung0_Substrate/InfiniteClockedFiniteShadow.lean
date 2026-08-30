/-
Rung 0 — finite shadows of the infinite exponential-clock construction.

The all-time carrier supplies iid exponential holding times, but Mathlib does
not package the classical theorem identifying their renewal count with a
Poisson law.  This file proves that identification rather than installing it
as record data.  The proof uses the head/tail product decomposition of the
infinite iid law, an exact renewal recurrence for arrival intervals, and an
elementary interval integral.

The resulting untimed finite shadow is the elapsed count paired with the
corresponding Markov-skeleton prefix.  Its law is exactly
`ClockedFiniteWordLaw.clockedFiniteWordPMF`.  No equality with the labeled time
carrier of `TimedFiniteWordLaw` is asserted: exponential arrival coordinates
are ordered, whereas those auxiliary labels are iid and unsorted.
-/
import Foundation.Rung0_Substrate.InfiniteClockedMarkovProcess
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Probability.Distributions.Poisson.Basic

namespace Foundation.Rung0

open Filter MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Topology

namespace InfiniteClockedFiniteShadow

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open InfiniteClockedMarkovProcess
open SparseKuramotoGibbsLimitBinding
open SparseOscillatorFluctuationTheorem

noncomputable section

/-! ## Deterministic arrival intervals -/

/-- The event that exactly `steps` arrival intervals have ended by `time`. -/
def arrivalIntervalEvent (time : ℝ) (steps : ℕ) : Set (ℕ → ℝ) :=
  {waits | arrivalTime waits steps ≤ time ∧
    time < arrivalTime waits (steps + 1)}

theorem measurableSet_arrivalIntervalEvent (time : ℝ) (steps : ℕ) :
    MeasurableSet (arrivalIntervalEvent time steps) := by
  exact (measurableSet_le (measurable_arrivalTime steps) measurable_const).inter
    (measurableSet_lt measurable_const (measurable_arrivalTime (steps + 1)))

@[simp]
theorem arrivalTime_zero (waits : ℕ → ℝ) : arrivalTime waits 0 = 0 := by
  simp [arrivalTime]

theorem holdingTime_nonnegative (waits : ℕ → ℝ) (n : ℕ) :
    0 ≤ holdingTime waits n := by
  simp [holdingTime]

theorem arrivalTime_nonnegative (waits : ℕ → ℝ) (n : ℕ) :
    0 ≤ arrivalTime waits n := by
  exact Finset.sum_nonneg fun k _hk => holdingTime_nonnegative waits k

theorem arrivalTime_mono (waits : ℕ → ℝ) : Monotone (arrivalTime waits) := by
  intro first second hfirst
  rw [arrivalTime, arrivalTime]
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.range_mono hfirst)
    (fun k _hk _hnot => holdingTime_nonnegative waits k)

/-- Splitting off the first holding time shifts every later arrival. -/
theorem arrivalTime_succ_eq_head_add_tail (waits : ℕ → ℝ) (steps : ℕ) :
    arrivalTime waits (steps + 1) =
      holdingTime waits 0 + arrivalTime (fun n => waits (n + 1)) steps := by
  simp only [arrivalTime, Finset.sum_range_succ']
  calc
    (∑ k ∈ Finset.range steps, holdingTime waits (k + 1)) +
        holdingTime waits 0 =
        holdingTime waits 0 +
          ∑ k ∈ Finset.range steps, holdingTime waits (k + 1) :=
      add_comm _ _
    _ = holdingTime waits 0 +
          ∑ k ∈ Finset.range steps,
            holdingTime (fun n => waits (n + 1)) k := by
      congr 1

/-- At a negative physical time, the totalized elapsed count is identically
zero, independently of any probabilistic support statement. -/
theorem elapsedCount_eq_zero_of_neg (waits : ℕ → ℝ) {time : ℝ} (htime : time < 0) :
    elapsedCount waits time = 0 := by
  classical
  apply Nat.eq_zero_of_le_zero
  apply Nat.find_min'
  exact Or.inl (lt_of_lt_of_le htime (arrivalTime_nonnegative waits 1))

/-- On a nonexplosive clock and a nonnegative horizon, the search definition
of `elapsedCount` is equivalent to the usual half-open arrival interval. -/
theorem elapsedCount_eq_iff_mem_arrivalIntervalEvent
    {waits : ℕ → ℝ} (hwaits : Nonexplosive waits)
    {time : ℝ} (htime : 0 ≤ time) (steps : ℕ) :
    elapsedCount waits time = steps ↔
      waits ∈ arrivalIntervalEvent time steps := by
  classical
  constructor
  · intro hcount
    have hupper : time < arrivalTime waits (steps + 1) := by
      simpa [crosses, hcount] using
        elapsedCount_crosses_of_nonexplosive hwaits time
    have hlower : arrivalTime waits steps ≤ time := by
      rcases steps with _ | previous
      · simpa using htime
      · have hminimal :
          ¬ crossingSearchPredicate waits time previous := by
          apply Nat.find_min (crossingSearch_exists waits time)
          change previous < elapsedCount waits time
          omega
        have hcrossing_exists := exists_crossing_of_nonexplosive hwaits time
        have : ¬ crosses waits time previous := by
          intro hcross
          exact hminimal (Or.inl hcross)
        simpa [crosses, not_lt] using this
    exact ⟨hlower, hupper⟩
  · rintro ⟨hlower, hupper⟩
    apply le_antisymm
    · apply Nat.find_min'
      exact Or.inl hupper
    · by_contra hnot
      have hlt : elapsedCount waits time < steps := Nat.lt_of_not_ge hnot
      have hcross := elapsedCount_crosses_of_nonexplosive hwaits time
      have harrival :
          arrivalTime waits (elapsedCount waits time + 1) ≤
            arrivalTime waits steps :=
        arrivalTime_mono waits (Nat.succ_le_iff.mpr hlt)
      exact (not_lt_of_ge hlower) (lt_of_lt_of_le hcross harrival)

/-! ## Head/tail decomposition of the iid clock -/

/-- Delete the first raw holding-time coordinate. -/
def waitTail (waits : ℕ → ℝ) (n : ℕ) : ℝ := waits (n + 1)

theorem measurable_waitTail : Measurable waitTail := by
  exact measurable_pi_lambda _ fun n => measurable_pi_apply (n + 1)

theorem waitSequenceMeasure_map_tail
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    Measure.map waitTail (waitSequenceMeasure frequency hfrequency) =
      waitSequenceMeasure frequency hfrequency := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  unfold waitSequenceMeasure waitTail
  simpa using
    (Measure.map_infinitePi_infinitePi_of_inj
      (P := fun _ : ℕ => expMeasure frequency) Nat.succ_injective)

/-- The first wait is independent of the complete tail sequence. -/
theorem waitHead_tail_independent
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    IndepFun (fun waits : ℕ → ℝ => waits 0) waitTail
      (waitSequenceMeasure frequency hfrequency) := by
  rw [IndepFun_iff_Indep]
  have hcoordinates : iIndep
      (fun n : ℕ => (borel ℝ).comap (fun waits : ℕ → ℝ => waits n))
      (waitSequenceMeasure frequency hfrequency) :=
    (iIndepFun_iff_iIndep
      (fun _ : ℕ => borel ℝ)
      (fun (n : ℕ) (waits : ℕ → ℝ) => waits n)
      (waitSequenceMeasure frequency hfrequency)).mp
      (waitCoordinates_iIndep frequency hfrequency)
  have hgroup := indep_iSup_of_disjoint
    (m := fun n : ℕ => (borel ℝ).comap (fun waits : ℕ → ℝ => waits n))
    (fun n => (measurable_pi_apply n).comap_le)
    hcoordinates (S := {0}) (T := Set.range Nat.succ) (by simp)
  convert hgroup using 1
  · simp only [iSup_singleton]
    exact congrArg
      (MeasurableSpace.comap (fun waits : ℕ → ℝ => waits 0))
      (BorelSpace.measurable_eq : (inferInstance : MeasurableSpace ℝ) = borel ℝ)
  · rw [MeasurableSpace.comap_process_pi]
    simp only [waitTail]
    apply le_antisymm
    · refine iSup_le fun n => ?_
      exact le_iSup_of_le (n + 1) (le_iSup_of_le ⟨n, rfl⟩ le_rfl)
    · refine iSup_le fun index => iSup_le fun hindex => ?_
      obtain ⟨n, rfl⟩ := hindex
      exact le_iSup (fun n : ℕ =>
        (borel ℝ).comap (fun waits : ℕ → ℝ => waits (n + 1))) n

/-- Exact product law of the first wait and the shifted iid tail. -/
theorem waitSequenceMeasure_map_head_tail
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    Measure.map (fun waits : ℕ → ℝ => (waits 0, waitTail waits))
        (waitSequenceMeasure frequency hfrequency) =
      (expMeasure frequency).prod
        (waitSequenceMeasure frequency hfrequency) := by
  rw [(waitHead_tail_independent frequency hfrequency).map_prod_eq_prod_map_map
      (measurable_pi_apply 0).aemeasurable measurable_waitTail.aemeasurable,
    waitSequenceMeasure_map_coordinate frequency hfrequency 0,
    waitSequenceMeasure_map_tail frequency hfrequency]

/-! ## Renewal recurrence -/

/-- Probability mass of one half-open arrival interval. -/
noncomputable def arrivalIntervalMass
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (steps : ℕ) : ℝ≥0∞ :=
  waitSequenceMeasure frequency hfrequency
    (arrivalIntervalEvent time steps)

/-- Product-space form of the successor arrival interval after splitting the
first holding time from the iid tail. -/
def headTailArrivalEvent (time : ℝ) (steps : ℕ) :
    Set (ℝ × (ℕ → ℝ)) :=
  {pair | pair.1 ∈ Set.Ioc 0 time ∧
    pair.2 ∈ arrivalIntervalEvent (time - pair.1) steps}

theorem measurableSet_headTailArrivalEvent (time : ℝ) (steps : ℕ) :
    MeasurableSet (headTailArrivalEvent time steps) := by
  have hhead : MeasurableSet {pair : ℝ × (ℕ → ℝ) | pair.1 ∈ Set.Ioc 0 time} :=
    measurableSet_Ioc.preimage measurable_fst
  have hlower : MeasurableSet {pair : ℝ × (ℕ → ℝ) |
      arrivalTime pair.2 steps ≤ time - pair.1} :=
    measurableSet_le
      ((measurable_arrivalTime steps).comp measurable_snd)
      (measurable_const.sub measurable_fst)
  have hupper : MeasurableSet {pair : ℝ × (ℕ → ℝ) |
      time - pair.1 < arrivalTime pair.2 (steps + 1)} :=
    measurableSet_lt (measurable_const.sub measurable_fst)
      ((measurable_arrivalTime (steps + 1)).comp measurable_snd)
  exact hhead.inter (hlower.inter hupper)

/-- On the strict-positive support of the exponential law, the successor
arrival interval is exactly the head/tail renewal event. -/
theorem mem_arrivalIntervalEvent_succ_iff_headTail
    {waits : ℕ → ℝ} (hpositive : ∀ n, 0 < waits n)
    (time : ℝ) (steps : ℕ) :
    waits ∈ arrivalIntervalEvent time (steps + 1) ↔
      (waits 0, waitTail waits) ∈ headTailArrivalEvent time steps := by
  have hhead : holdingTime waits 0 = waits 0 := by
    simp [holdingTime, max_eq_left (hpositive 0).le]
  have htail (n : ℕ) :
      holdingTime (waitTail waits) n = waits (n + 1) := by
    simp [holdingTime, waitTail, max_eq_left (hpositive (n + 1)).le]
  have hsplit (n : ℕ) :
      arrivalTime waits (n + 1) = waits 0 + arrivalTime (waitTail waits) n := by
    rw [arrivalTime_succ_eq_head_add_tail, hhead]
    rfl
  constructor
  · rintro ⟨hlower, hupper⟩
    rw [hsplit steps] at hlower
    rw [show steps + 1 + 1 = (steps + 1) + 1 by rfl,
      hsplit (steps + 1)] at hupper
    have hhead_le : waits 0 ≤ time := by
      have := arrivalTime_nonnegative (waitTail waits) steps
      linarith
    exact ⟨⟨hpositive 0, hhead_le⟩, ⟨by linarith, by linarith⟩⟩
  · rintro ⟨⟨_hhead_pos, hhead_le⟩, hlower, hupper⟩
    constructor
    · rw [hsplit steps]
      linarith
    · rw [show steps + 1 + 1 = (steps + 1) + 1 by rfl,
        hsplit (steps + 1)]
      linarith

/-- General survival function of Mathlib's exponential law. -/
theorem expMeasure_apply_Ioi
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (htime : 0 ≤ time) :
    expMeasure frequency (Set.Ioi time) =
      ENNReal.ofReal (Real.exp (-(frequency * time))) := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  have hcdf : expMeasure frequency (Set.Iic time) =
      ENNReal.ofReal (1 - Real.exp (-(frequency * time))) := by
    rw [← ofReal_cdf, cdf_expMeasure_eq hfrequency, if_pos htime]
  calc
    expMeasure frequency (Set.Ioi time) =
        1 - expMeasure frequency (Set.Iic time) := by
      rw [← Set.compl_Iic,
        measure_compl measurableSet_Iic (measure_ne_top _ _), measure_univ]
    _ = 1 - ENNReal.ofReal (1 - Real.exp (-(frequency * time))) := by
      rw [hcdf]
    _ = ENNReal.ofReal (Real.exp (-(frequency * time))) := by
      have hexp_le_one : Real.exp (-(frequency * time)) ≤ 1 :=
        Real.exp_le_one_iff.mpr (neg_nonpos.mpr (mul_nonneg hfrequency.le htime))
      rw [← ENNReal.ofReal_one,
        ← ENNReal.ofReal_sub 1 (sub_nonneg.mpr hexp_le_one)]
      congr 1
      ring

theorem arrivalIntervalMass_zero
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (htime : 0 ≤ time) :
    arrivalIntervalMass frequency hfrequency time 0 =
      ENNReal.ofReal (Real.exp (-(frequency * time))) := by
  have hevent : arrivalIntervalEvent time 0 =
      (fun waits : ℕ → ℝ => waits 0) ⁻¹' Set.Ioi time := by
    ext waits
    simp [arrivalIntervalEvent, arrivalTime, holdingTime, htime,
      not_lt.mpr htime]
  rw [arrivalIntervalMass, hevent,
    ← Measure.map_apply (measurable_pi_apply 0) measurableSet_Ioi,
    waitSequenceMeasure_map_coordinate,
    expMeasure_apply_Ioi frequency hfrequency time htime]

/-- Exact measure-theoretic renewal recurrence.  It is derived from the iid
head/tail product law; no Poisson conclusion occurs among its hypotheses. -/
theorem arrivalIntervalMass_succ
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (steps : ℕ) :
    arrivalIntervalMass frequency hfrequency time (steps + 1) =
      ∫⁻ first, if first ∈ Set.Ioc 0 time then
          arrivalIntervalMass frequency hfrequency (time - first) steps
        else 0 ∂(expMeasure frequency) := by
  let μ := waitSequenceMeasure frequency hfrequency
  let split : (ℕ → ℝ) → ℝ × (ℕ → ℝ) :=
    fun waits => (waits 0, waitTail waits)
  have hset : MeasurableSet (headTailArrivalEvent time steps) :=
    measurableSet_headTailArrivalEvent time steps
  have haeeq : ∀ᵐ waits ∂μ,
      waits ∈ arrivalIntervalEvent time (steps + 1) ↔
        split waits ∈ headTailArrivalEvent time steps := by
    exact (waitCoordinates_positive_ae frequency hfrequency).mono
      fun waits hpositive =>
        mem_arrivalIntervalEvent_succ_iff_headTail hpositive time steps
  calc
    arrivalIntervalMass frequency hfrequency time (steps + 1) =
        μ (split ⁻¹' headTailArrivalEvent time steps) := by
      unfold arrivalIntervalMass
      apply measure_congr
      exact haeeq.mono fun waits hw => propext hw
    _ = Measure.map split μ (headTailArrivalEvent time steps) := by
      exact (Measure.map_apply
        ((measurable_pi_apply 0).prodMk measurable_waitTail) hset).symm
    _ = ((expMeasure frequency).prod μ)
        (headTailArrivalEvent time steps) := by
      rw [show Measure.map split μ = (expMeasure frequency).prod μ by
        simpa [μ, split] using
          waitSequenceMeasure_map_head_tail frequency hfrequency]
    _ = ∫⁻ first, μ (Prod.mk first ⁻¹'
          headTailArrivalEvent time steps) ∂(expMeasure frequency) := by
      rw [Measure.prod_apply hset]
    _ = ∫⁻ first, if first ∈ Set.Ioc 0 time then
          arrivalIntervalMass frequency hfrequency (time - first) steps
        else 0 ∂(expMeasure frequency) := by
      apply lintegral_congr
      intro first
      by_cases hfirst : first ∈ Set.Ioc 0 time
      · have hfirst' : 0 < first ∧ first ≤ time := by
          simpa only [Set.mem_Ioc] using hfirst
        simp [headTailArrivalEvent, hfirst', arrivalIntervalMass, μ]
      · have hempty : Prod.mk first ⁻¹' headTailArrivalEvent time steps = ∅ := by
          have hfirst' : ¬ (0 < first ∧ first ≤ time) := by
            simpa only [Set.mem_Ioc] using hfirst
          ext waits
          simp [headTailArrivalEvent, hfirst']
        simp [hempty, hfirst]

/-! ## Closed form of the recurrence -/

/-- Real Poisson weight, factored so the renewal integral exposes a monomial. -/
def poissonRenewalWeight (frequency time : ℝ) (steps : ℕ) : ℝ :=
  Real.exp (-(frequency * time)) * frequency ^ steps * time ^ steps /
    (steps.factorial : ℝ)

theorem poissonRenewalWeight_nonnegative
    {frequency time : ℝ} (hfrequency : 0 ≤ frequency) (htime : 0 ≤ time)
    (steps : ℕ) :
    0 ≤ poissonRenewalWeight frequency time steps := by
  unfold poissonRenewalWeight
  positivity

/-- Elementary polynomial integral used after the two exponential factors in
the renewal recurrence cancel to the constant `exp (-frequency * time)`. -/
theorem integral_sub_pow (time : ℝ) (steps : ℕ) :
    (∫ x in (0 : ℝ)..time, (time - x) ^ steps) =
      time ^ (steps + 1) / (steps + 1 : ℝ) := by
  rw [intervalIntegral.integral_comp_sub_left (fun x : ℝ => x ^ steps) time]
  simp

/-- Analytic closure of one renewal step. -/
theorem lintegral_poissonRenewalWeight
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (htime : 0 ≤ time) (steps : ℕ) :
    (∫⁻ first, if first ∈ Set.Ioc 0 time then
        ENNReal.ofReal
          (poissonRenewalWeight frequency (time - first) steps)
      else 0 ∂(expMeasure frequency)) =
      ENNReal.ofReal (poissonRenewalWeight frequency time (steps + 1)) := by
  have hweight_meas : Measurable (fun first : ℝ =>
      ENNReal.ofReal (poissonRenewalWeight frequency (time - first) steps)) := by
    unfold poissonRenewalWeight
    fun_prop
  have hindicator :
      (fun first : ℝ => if first ∈ Set.Ioc 0 time then
          ENNReal.ofReal
            (poissonRenewalWeight frequency (time - first) steps)
        else 0) =
      (Set.Ioc (0 : ℝ) time).indicator
        (fun first => ENNReal.ofReal
          (poissonRenewalWeight frequency (time - first) steps)) := by
    funext first
    by_cases hfirst : first ∈ Set.Ioc (0 : ℝ) time <;> simp [hfirst]
  rw [hindicator]
  rw [lintegral_indicator measurableSet_Ioc]
  change (∫⁻ first in Set.Ioc 0 time,
      ENNReal.ofReal (poissonRenewalWeight frequency (time - first) steps)
        ∂(expMeasure frequency)) = _
  change (∫⁻ first in Set.Ioc 0 time,
      ENNReal.ofReal (poissonRenewalWeight frequency (time - first) steps)
        ∂(volume.withDensity (exponentialPDF frequency))) = _
  have hpdf_meas : Measurable (exponentialPDF frequency) := by
    unfold exponentialPDF
    exact (measurable_exponentialPDFReal frequency).ennreal_ofReal
  rw [setLIntegral_withDensity_eq_setLIntegral_mul volume
      hpdf_meas hweight_meas measurableSet_Ioc]
  change (∫⁻ first in Set.Ioc 0 time,
      exponentialPDF frequency first *
        ENNReal.ofReal
          (poissonRenewalWeight frequency (time - first) steps) ∂volume) = _
  let constant : ℝ :=
      Real.exp (-(frequency * time)) * frequency ^ (steps + 1) /
        (steps.factorial : ℝ)
  have hpoint : ∀ first ∈ Set.Ioc (0 : ℝ) time,
        exponentialPDF frequency first *
            ENNReal.ofReal
              (poissonRenewalWeight frequency (time - first) steps) =
          ENNReal.ofReal (constant * (time - first) ^ steps) := by
      intro first hfirst
      rw [exponentialPDF_of_nonneg hfirst.1.le,
        ← ENNReal.ofReal_mul (by positivity :
          0 ≤ frequency * Real.exp (-(frequency * first)))]
      congr 1
      unfold poissonRenewalWeight constant
      rw [pow_succ']
      have hexponent :
          -(frequency * first) + -(frequency * (time - first)) =
            -(frequency * time) := by ring
      have hexp :
          Real.exp (-(frequency * first)) *
              Real.exp (-(frequency * (time - first))) =
            Real.exp (-(frequency * time)) := by
        rw [← Real.exp_add, hexponent]
      rw [← hexp]
      field_simp
  rw [setLIntegral_congr_fun measurableSet_Ioc hpoint]
  have hintegrable : IntegrableOn
        (fun first : ℝ => constant * (time - first) ^ steps)
        (Set.Ioc 0 time) := by
      apply (intervalIntegrable_iff_integrableOn_Ioc_of_le htime).mp
      apply Continuous.intervalIntegrable
      fun_prop
  rw [← ofReal_integral_eq_lintegral_ofReal hintegrable
      (ae_restrict_iff' measurableSet_Ioc |>.mpr <|
        ae_of_all _ fun first hfirst => by
          exact mul_nonneg (by dsimp [constant]; positivity)
            (pow_nonneg (sub_nonneg.mpr hfirst.2) steps))]
  rw [← intervalIntegral.integral_of_le htime,
      intervalIntegral.integral_const_mul, integral_sub_pow]
  unfold constant poissonRenewalWeight
  rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one,
      pow_succ]
  field_simp

/-- The renewal recurrence has the Poisson point masses as its unique values. -/
theorem arrivalIntervalMass_eq_poissonRenewalWeight
    (frequency : ℝ) (hfrequency : 0 < frequency)
    {time : ℝ} (htime : 0 ≤ time) (steps : ℕ) :
    arrivalIntervalMass frequency hfrequency time steps =
      ENNReal.ofReal (poissonRenewalWeight frequency time steps) := by
  induction steps generalizing time with
  | zero =>
      simpa [poissonRenewalWeight] using
        arrivalIntervalMass_zero frequency hfrequency time htime
  | succ steps ih =>
      rw [arrivalIntervalMass_succ]
      calc
        (∫⁻ first, if first ∈ Set.Ioc 0 time then
            arrivalIntervalMass frequency hfrequency (time - first) steps
          else 0 ∂(expMeasure frequency)) =
            ∫⁻ first, if first ∈ Set.Ioc 0 time then
              ENNReal.ofReal
                (poissonRenewalWeight frequency (time - first) steps)
            else 0 ∂(expMeasure frequency) := by
              apply lintegral_congr
              intro first
              by_cases hfirst : first ∈ Set.Ioc 0 time
              · simp only [if_pos hfirst]
                exact ih (sub_nonneg.mpr hfirst.2)
              · simp [hfirst]
        _ = ENNReal.ofReal
            (poissonRenewalWeight frequency time (steps + 1)) :=
          lintegral_poissonRenewalWeight frequency hfrequency time htime steps

/-! ## The exponential renewal count is Poisson -/

theorem waitSequenceMeasure_elapsedCount_singleton
    (frequency : ℝ) (hfrequency : 0 < frequency)
    {time : ℝ} (htime : 0 ≤ time) (steps : ℕ) :
    waitSequenceMeasure frequency hfrequency
        {waits | elapsedCount waits time = steps} =
      ENNReal.ofReal (poissonRenewalWeight frequency time steps) := by
  calc
    waitSequenceMeasure frequency hfrequency
        {waits | elapsedCount waits time = steps} =
        arrivalIntervalMass frequency hfrequency time steps := by
      unfold arrivalIntervalMass
      apply measure_congr
      exact (waitSequence_nonexplosive_ae frequency hfrequency).mono
        fun waits hwaits => propext <|
          elapsedCount_eq_iff_mem_arrivalIntervalEvent hwaits htime steps
    _ = ENNReal.ofReal (poissonRenewalWeight frequency time steps) :=
      arrivalIntervalMass_eq_poissonRenewalWeight
        frequency hfrequency htime steps

/-- For a negative horizon, the renewal count law is the point mass at zero. -/
theorem waitSequenceMeasure_map_elapsedCount_of_neg
    (frequency : ℝ) (hfrequency : 0 < frequency)
    {time : ℝ} (htime : time < 0) :
    Measure.map (fun waits : ℕ → ℝ => elapsedCount waits time)
        (waitSequenceMeasure frequency hfrequency) = Measure.dirac (0 : ℕ) := by
  have hfun : (fun waits : ℕ → ℝ => elapsedCount waits time) = fun _ => 0 := by
    funext waits
    exact elapsedCount_eq_zero_of_neg waits htime
  rw [hfun, Measure.map_const]
  simp

/-- The iid exponential renewal count at every nonnegative horizon is exactly
Mathlib's genuine Poisson measure with parameter `frequency * duration`. -/
theorem waitSequenceMeasure_map_elapsedCount
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency) :
    Measure.map
        (fun waits : ℕ → ℝ => elapsedCount waits (duration : ℝ))
        (waitSequenceMeasure (frequency : ℝ)
          (NNReal.coe_pos.mpr hfrequency)) =
      poissonClockCountLaw frequency duration := by
  apply Measure.ext_of_singleton
  intro steps
  rw [Measure.map_apply (measurable_elapsedCount (duration : ℝ))
      (MeasurableSet.singleton steps)]
  change waitSequenceMeasure (frequency : ℝ)
      (NNReal.coe_pos.mpr hfrequency)
      {waits | elapsedCount waits (duration : ℝ) = steps} = _
  rw [waitSequenceMeasure_elapsedCount_singleton
      (frequency : ℝ) (NNReal.coe_pos.mpr hfrequency)
      (NNReal.coe_nonneg duration) steps,
    poissonClockCountLaw, poissonClockParameter,
    poissonMeasure_singleton]
  congr 1
  simp only [poissonRenewalWeight, NNReal.coe_mul, mul_pow]
  ring

/-! ## Finite prefixes of the actual Markov skeleton -/

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-- Restrict an infinite skeleton to its first `steps + 1` visited states. -/
def finiteSkeletonPrefix (steps : ℕ) (skeleton : ℕ → State) :
    FinitePath State steps :=
  fun i => skeleton i

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem measurable_finiteSkeletonPrefix (steps : ℕ) :
    Measurable (finiteSkeletonPrefix (State := State) steps) := by
  apply measurable_pi_lambda
  intro i
  simpa [finiteSkeletonPrefix] using
    (measurable_pi_apply (i : ℕ) :
      Measurable (fun skeleton : ℕ → State => skeleton (i : ℕ)))

omit [Nonempty State] [DecidableEq State] in
/-- The zero-coordinate marginal of the Ionescu--Tulcea skeleton is literally
the supplied initial distribution. -/
theorem skeletonMeasure_map_zero
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map (fun skeleton : ℕ → State => skeleton 0)
        (skeletonMeasure initial kernel) =
      (strictDistributionProbabilityMeasure initial : Measure State) := by
  let transition := fun n => prefixTransitionKernel kernel n
  let initialMeasure : Measure State :=
    strictDistributionProbabilityMeasure initial
  let zeroEquiv : ((i : Finset.Iic 0) → State) ≃ᵐ State :=
    MeasurableEquiv.piUnique _
  have hzero_meas : Measurable (zeroEquiv :
      ((i : Finset.Iic 0) → State) → State) :=
    zeroEquiv.measurable
  let zeroKernel : Kernel ((i : Finset.Iic 0) → State) State :=
    Kernel.deterministic (zeroEquiv :
      ((i : Finset.Iic 0) → State) → State) hzero_meas
  have hkernel :
      (Kernel.traj transition 0).map
          (fun skeleton : ℕ → State => skeleton 0) =
        zeroKernel := by
    have heval : (fun skeleton : ℕ → State => skeleton 0) =
      zeroEquiv ∘ Preorder.frestrictLe 0 := by
      funext skeleton
      rfl
    rw [heval, Kernel.map_comp_right _ (by fun_prop) hzero_meas,
      Kernel.traj_map_frestrictLe_of_le
        (X := fun _ : ℕ => State) (κ := transition) le_rfl,
      Kernel.deterministic_map]
    all_goals first | rfl | exact hzero_meas
  unfold skeletonMeasure Kernel.trajMeasure
  rw [Measure.map_comp _ _ (measurable_pi_apply 0), hkernel]
  unfold zeroKernel
  rw [
    Measure.deterministic_comp_eq_map]
  exact zeroEquiv.map_map_symm

/-- Measurable reindexing between an `Iic` trajectory prefix and the finite
path convention used by the finite-word modules. -/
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
  measurable_toFun := by
    fun_prop
  measurable_invFun := by
    fun_prop

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem iicFinitePathEquiv_restrict (steps : ℕ) (skeleton : ℕ → State) :
    iicFinitePathEquiv (State := State) steps
        (Preorder.frestrictLe steps skeleton) =
      finiteSkeletonPrefix steps skeleton := by
  rfl

omit [Nonempty State] [DecidableEq State] in
/-- Every fixed-length prefix of the actual Ionescu--Tulcea skeleton has the
normalized finite Markov path law already used by the clocked-word theory. -/
theorem skeletonMeasure_finiteSkeletonPrefix_singleton
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    ∀ (steps : ℕ) (path : FinitePath State steps),
      skeletonMeasure initial kernel
          {skeleton | finiteSkeletonPrefix steps skeleton = path} =
        ENNReal.ofReal (pathProbability initial kernel path) := by
  intro steps
  induction steps with
  | zero =>
      intro path
      have hevent :
          {skeleton : ℕ → State |
              finiteSkeletonPrefix 0 skeleton = path} =
            (fun skeleton : ℕ → State => skeleton 0) ⁻¹' {path 0} := by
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
      change (strictDistributionPMF initial).toMeasure {path 0} = _
      rw [(strictDistributionPMF initial).toMeasure_apply_singleton
        (path 0) (MeasurableSet.singleton _)]
      simp [SparseOscillatorFluctuationTheorem.pathProbability,
        strictDistributionPMF_apply]
  | succ steps ih =>
      intro path
      let prefixPath : FinitePath State steps := fun i => path i.castSucc
      let next : State := path (Fin.last steps).succ
      let prefixEquiv := iicFinitePathEquiv (State := State) steps
      let history : (i : Finset.Iic steps) → State :=
        prefixEquiv.symm prefixPath
      let joint : (ℕ → State) →
          ((i : Finset.Iic steps) → State) × State :=
        fun skeleton =>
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
          have hhistory :
              Preorder.frestrictLe steps skeleton = history := by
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
        (Preorder.measurable_frestrictLe steps).prodMk (measurable_pi_apply (steps + 1))
      calc
        skeletonMeasure initial kernel
            {skeleton | finiteSkeletonPrefix (steps + 1) skeleton = path} =
            Measure.map joint (skeletonMeasure initial kernel)
              ({history} ×ˢ {next}) := by
          rw [hevent, Measure.map_apply hjoint_meas
            ((MeasurableSet.singleton history).prod
              (MeasurableSet.singleton next))]
        _ = ((skeletonMeasure initial kernel).map
              (Preorder.frestrictLe steps) ⊗ₘ
                prefixTransitionKernel kernel steps)
              ({history} ×ˢ {next}) := by
          rw [skeleton_prefix_next_factorization]
        _ = ∫⁻ observed in {history},
              prefixTransitionKernel kernel steps observed {next}
              ∂((skeletonMeasure initial kernel).map
                (Preorder.frestrictLe steps)) := by
          rw [Measure.compProd_apply_prod
            (MeasurableSet.singleton history) (MeasurableSet.singleton next)]
        _ = prefixTransitionKernel kernel steps history {next} *
              (skeletonMeasure initial kernel).map
                (Preorder.frestrictLe steps) {history} := by
          rw [lintegral_singleton]
        _ = ENNReal.ofReal
              (kernel.transition (prefixPath (Fin.last steps)) next) *
              ENNReal.ofReal
                (SparseOscillatorFluctuationTheorem.pathProbability
                  initial kernel prefixPath) := by
          congr 1
          · rw [prefixTransitionKernel_apply,
              PMF.toMeasure_apply_singleton, transitionPMF_apply]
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
        _ = ENNReal.ofReal (pathProbability initial kernel path) := by
          rw [← ENNReal.ofReal_mul (kernel.nonnegative _ _)]
          congr 1
          rw [SparseOscillatorFluctuationTheorem.pathProbability_snoc]
          simp [prefixPath, next]
          ring

/-! The exact measure-valued prefix law and joint untimed shadow follow below. -/

omit [Nonempty State] [DecidableEq State] in
/-- Measure-valued form of the fixed-step skeleton-prefix identification. -/
theorem skeletonMeasure_map_finiteSkeletonPrefix
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    Measure.map (finiteSkeletonPrefix steps)
        (skeletonMeasure initial kernel) =
      (fixedStepPathPMF initial kernel steps).toMeasure := by
  apply Measure.ext_of_singleton
  intro path
  rw [Measure.map_apply (measurable_finiteSkeletonPrefix steps)
      (MeasurableSet.singleton path)]
  change skeletonMeasure initial kernel
      {skeleton | finiteSkeletonPrefix steps skeleton = path} = _
  rw [skeletonMeasure_finiteSkeletonPrefix_singleton,
    (fixedStepPathPMF initial kernel steps).toMeasure_apply_singleton
      path (MeasurableSet.singleton path),
    fixedStepPathPMF_apply]

/-! ## One finite-horizon shadow of the all-time law -/

/-- Forget the holding-time labels and all skeleton states after a horizon,
retaining the elapsed count with its matching skeleton prefix. -/
def finiteWordShadow (duration : ℝ) (sample : InfiniteClockedSample State) :
    ClockedFiniteWord State :=
  ⟨elapsedCount sample.2 duration,
    finiteSkeletonPrefix (elapsedCount sample.2 duration) sample.1⟩

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem finiteWordShadow_fiber (duration : ℝ)
    (word : ClockedFiniteWord State) :
    finiteWordShadow duration ⁻¹' {word} =
      {sample : InfiniteClockedSample State |
        elapsedCount sample.2 duration = word.1} ∩
      {sample : InfiniteClockedSample State |
        finiteSkeletonPrefix word.1 sample.1 = word.2} := by
  rcases word with ⟨steps, path⟩
  ext sample
  constructor
  · intro hword
    change finiteWordShadow duration sample = ⟨steps, path⟩ at hword
    cases hword
    exact ⟨rfl, rfl⟩
  · rintro ⟨hsteps, hpath⟩
    change finiteWordShadow duration sample = ⟨steps, path⟩
    unfold finiteWordShadow
    change elapsedCount sample.2 duration = steps at hsteps
    change finiteSkeletonPrefix steps sample.1 = path at hpath
    cases hsteps
    exact Sigma.ext rfl (heq_of_eq hpath)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurableSet_finiteWordShadow_fiber (duration : ℝ)
    (word : ClockedFiniteWord State) :
    MeasurableSet (finiteWordShadow duration ⁻¹' {word}) := by
  rw [finiteWordShadow_fiber]
  exact ((MeasurableSet.singleton word.1).preimage
      ((measurable_elapsedCount duration).comp measurable_snd)).inter
    ((MeasurableSet.singleton word.2).preimage
      ((measurable_finiteSkeletonPrefix word.1).comp measurable_fst))

omit [Nonempty State] [DecidableEq State] in
theorem measurable_finiteWordShadow (duration : ℝ) :
    Measurable (finiteWordShadow (State := State) duration) := by
  intro target _htarget
  have hpreimage : finiteWordShadow (State := State) duration ⁻¹' target =
      ⋃ word : target,
        finiteWordShadow (State := State) duration ⁻¹' {(word : ClockedFiniteWord State)} := by
    ext sample
    simp
  rw [hpreimage]
  exact MeasurableSet.iUnion fun word =>
    measurableSet_finiteWordShadow_fiber (State := State) duration
      (word : ClockedFiniteWord State)

omit [Nonempty State] [DecidableEq State] in
/-- The elapsed-count/skeleton-prefix shadow of the single all-time product
law is exactly the existing normalized Poisson-clocked finite-word law. -/
theorem infiniteClockedMeasure_map_finiteWordShadow
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map (finiteWordShadow (State := State) (duration : ℝ))
        (infiniteClockedMeasure (frequency : ℝ)
          (NNReal.coe_pos.mpr hfrequency) initial kernel) =
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  apply Measure.ext_of_singleton
  rintro ⟨steps, path⟩
  rw [Measure.map_apply (measurable_finiteWordShadow (duration : ℝ))
      (MeasurableSet.singleton ⟨steps, path⟩),
    finiteWordShadow_fiber]
  have hfiber :
      {sample : InfiniteClockedSample State |
          elapsedCount sample.2 (duration : ℝ) = steps} ∩
        {sample : InfiniteClockedSample State |
          finiteSkeletonPrefix steps sample.1 = path} =
      {skeleton : ℕ → State | finiteSkeletonPrefix steps skeleton = path} ×ˢ
        {waits : ℕ → ℝ | elapsedCount waits (duration : ℝ) = steps} := by
    ext sample
    simp [and_comm]
  rw [hfiber]
  unfold infiniteClockedMeasure
  rw [Measure.prod_prod,
    skeletonMeasure_finiteSkeletonPrefix_singleton,
    waitSequenceMeasure_elapsedCount_singleton
      (frequency : ℝ) (NNReal.coe_pos.mpr hfrequency)
      (NNReal.coe_nonneg duration) steps,
    (clockedFiniteWordPMF frequency duration initial kernel).toMeasure_apply_singleton
      (⟨steps, path⟩ : ClockedFiniteWord State)
      (MeasurableSet.singleton (⟨steps, path⟩ : ClockedFiniteWord State)),
    clockedFiniteWordPMF_apply, poissonClockCountPMF_apply,
    fixedStepPathPMF_apply, poissonClockCountLaw, poissonClockParameter,
    poissonMeasure_singleton]
  rw [mul_comm
    (ENNReal.ofReal
      (SparseOscillatorFluctuationTheorem.pathProbability initial kernel path))
    (ENNReal.ofReal
      (poissonRenewalWeight (frequency : ℝ) (duration : ℝ) steps))]
  congr 1
  unfold poissonRenewalWeight
  congr 1
  simp only [NNReal.coe_mul, mul_pow]
  ring

/-! ## Exact dyadic oscillator specialization -/

open OscillatorContinuumRestingPoint

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- The finite-word shadow theorem at the exact canonical clock, Gibbs initial
law, and uniformized kernel selected by the common oscillator parameters. -/
theorem actualInfiniteClockedMeasure_map_finiteWordShadow
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map
        (finiteWordShadow (State := system.State level) (duration : ℝ))
        (actualInfiniteClockedMeasure system level) =
      (clockedFiniteWordPMF (system.clockFrequencyNN level) duration
        (system.initial level) (system.kernel level)).toMeasure := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_map_finiteWordShadow
      (system.clockFrequencyNN level) duration
      (by exact_mod_cast actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

/-- Scope fence.  This identifies one untimed finite-horizon shadow.  It does
not identify iid labeled time coordinates: exponential arrival labels are
sorted.  Cross-horizon restart, independent increments, event-time cadlag,
physical-time Dynkin, tightness, and process convergence remain unproved. -/
def infiniteClockedFiniteShadowScope : String :=
  "exact exponential-renewal Poisson count law and exact untimed finite-word shadow of the all-time Gibbs-initialized Markov skeleton; no equality with iid unsorted time labels and no restart, independent-increment, physical-time Dynkin, cadlag, tightness, or process-convergence theorem"

end

end InfiniteClockedFiniteShadow

end Foundation.Rung0
