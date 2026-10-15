import Mathlib.Analysis.Fourier.AddCircle
import Mathlib.MeasureTheory.Measure.Portmanteau
import Mathlib.MeasureTheory.Measure.FiniteMeasurePi
import Mathlib.MeasureTheory.Measure.MutuallySingular
import Mathlib.MeasureTheory.Measure.Tilted
import Mathlib.Topology.ContinuousMap.Compact
import Mathlib.Probability.Distributions.Uniform
import Mathlib.Probability.UniformOn
import Mathlib.Probability.ProbabilityMassFunction.Integrals
import Foundation.Rung0_Substrate.FinitePhaseGridGeneratorConsistency

/-!
# Dyadic phase grids converge to Haar-reference torus Gibbs laws

This module closes the equilibrium-measure side of the finite cyclic phase-grid bridge.  The
uniform law on the `q` equally spaced points of `AddCircle T` obeys an explicit Lipschitz Riemann
bound of order `T / q`; hence dyadic grid laws converge weakly to normalized Haar measure.  Finite
products inherit the limit.  A generic continuity theorem for bounded-continuous exponential
tilting then transports the product-grid limit to the corresponding Haar-reference torus Gibbs
law.

The finite partition theorem uses the probability normalization `q⁻ᴺ`: the normalized grid
partition is the uniform-grid expectation of `exp potential`.  The raw counting partition is
exactly `qᴺ` times this quantity, and its logarithm therefore carries exactly the `N * log q`
cell-count offset.

Scientific boundary: every finite grid law is atomic whereas Haar measure on a positive-period
circle is continuous.  Accordingly this module proves weak convergence and normalized partition
convergence; it does **not** claim convergence of raw discrete entropy or of finite-grid relative
entropy against Haar.  It also makes no runtime-conformance claim and derives no stochastic-process
limit.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators ENNReal NNReal BoundedContinuousFunction
open Set Filter MeasureTheory ProbabilityTheory

namespace TorusHaarGibbsLimit

open FinitePhaseGridGeneratorConsistency

noncomputable def finUniform (q : ℕ) [NeZero q] : ProbabilityMeasure (Fin q) :=
  ⟨(PMF.uniformOfFintype (Fin q)).toMeasure, inferInstance⟩

noncomputable def uniformProbability (A : Type*) [Fintype A] [Nonempty A] [MeasurableSpace A] :
    ProbabilityMeasure A :=
  ⟨(PMF.uniformOfFintype A).toMeasure, inferInstance⟩

theorem uniformProbability_toMeasure_eq_uniformOn
    (A : Type*) [Fintype A] [Nonempty A] [MeasurableSpace A] [MeasurableSingletonClass A] :
    (uniformProbability A : Measure A) = ProbabilityTheory.uniformOn Set.univ := by
  classical
  ext s hs
  letI : Fintype s := Fintype.ofFinite s
  rw [show (uniformProbability A : Measure A) = (PMF.uniformOfFintype A).toMeasure by rfl]
  rw [PMF.toMeasure_uniformOfFintype_apply (s := s) hs,
    ProbabilityTheory.uniformOn_univ]
  rw [Measure.count_apply hs, ← Set.coe_ncard_eq_encard]
  congr 1
  exact_mod_cast (Set.coe_fintypeCard (s := s)).trans
    (Set.coe_ncard_eq_encard (s := s)).symm

theorem uniformProbability_integral
    (A : Type*) [Fintype A] [Nonempty A] [MeasurableSpace A] [MeasurableSingletonClass A]
    (f : A → ℝ) :
    ∫ x, f x ∂(uniformProbability A) = (∑ x, f x) / Fintype.card A := by
  rw [show (uniformProbability A : Measure A) = (PMF.uniformOfFintype A).toMeasure by rfl]
  rw [PMF.integral_eq_sum]
  simp_rw [PMF.uniformOfFintype_apply]
  simp [div_eq_mul_inv, ← Finset.mul_sum]
  ring

noncomputable def gridPoint (T : ℝ) (q : ℕ) (k : Fin q) : AddCircle T :=
  (((k : ℕ) : ℝ) * T / q : ℝ)

noncomputable def gridLaw (T : ℝ) (q : ℕ) [NeZero q] : ProbabilityMeasure (AddCircle T) :=
  (finUniform q).map (measurable_of_finite (f := gridPoint T q)).aemeasurable

noncomputable def haarProbability (T : ℝ) [Fact (0 < T)] : ProbabilityMeasure (AddCircle T) :=
  ⟨AddCircle.haarAddCircle, inferInstance⟩

/-- Positive-period additive-circle volume has no atoms.  We prove this locally from the
measure-preserving measurable equivalence with a real half-open interval. -/
theorem addCircle_volume_noAtoms {T : ℝ} [Fact (0 < T)] :
    NoAtoms (volume : Measure (AddCircle T)) := by
  constructor
  intro x
  let e := AddCircle.measurableEquivIoc T (0 : ℝ)
  have he : e ⁻¹' {e x} = ({x} : Set (AddCircle T)) := by
    ext y
    simp only [Set.mem_preimage, Set.mem_singleton_iff]
    exact e.injective.eq_iff
  calc
    volume ({x} : Set (AddCircle T)) = (Measure.comap Subtype.val volume) {e x} := by
      rw [← he]
      exact (AddCircle.measurePreserving_equivIoc (T := T) (a := 0)).measure_preimage
        (MeasurableSet.singleton (e x)).nullMeasurableSet
    _ = volume (Subtype.val '' {e x}) := by
      rw [Measure.comap_apply Subtype.val Subtype.val_injective
        (fun _ ↦ measurableSet_Ioc.subtype_image) volume (MeasurableSet.singleton (e x))]
    _ = 0 := by simp

/-- The normalized Haar measure used here is atomless for positive circle period. -/
theorem haarAddCircle_noAtoms {T : ℝ} [hT : Fact (0 < T)] :
    NoAtoms (@AddCircle.haarAddCircle T hT) := by
  letI : NoAtoms (volume : Measure (AddCircle T)) := addCircle_volume_noAtoms
  constructor
  intro x
  have hvolume : volume ({x} : Set (AddCircle T)) = 0 := measure_singleton x
  rw [AddCircle.volume_eq_smul_haarAddCircle] at hvolume
  simp only [Measure.smul_apply, smul_eq_mul] at hvolume
  exact (mul_eq_zero.mp hvolume).resolve_left (ENNReal.ofReal_ne_zero_iff.mpr hT.out)

theorem gridLaw_integral (T : ℝ) (q : ℕ) [NeZero q]
    (f : AddCircle T → ℝ) (hf : Continuous f) :
    ∫ x, f x ∂(gridLaw T q) = (∑ k : Fin q, f (gridPoint T q k)) / q := by
  rw [gridLaw, ProbabilityMeasure.toMeasure_map]
  rw [MeasureTheory.integral_map]
  · exact show ∫ x, f (gridPoint T q x) ∂(finUniform q) = _ from by
      rw [show (finUniform q : Measure (Fin q)) =
        (PMF.uniformOfFintype (Fin q)).toMeasure by rfl]
      rw [PMF.integral_eq_sum]
      simp_rw [PMF.uniformOfFintype_apply]
      simp [div_eq_mul_inv, ← Finset.mul_sum]
      ring
  · exact (measurable_of_finite (f := gridPoint T q)).aemeasurable
  · exact hf.aestronglyMeasurable

theorem addCircle_dist_coe_le_abs (T x y : ℝ) :
    dist (x : AddCircle T) (y : AddCircle T) ≤ |x - y| := by
  rw [dist_eq_norm, ← QuotientAddGroup.mk_sub]
  exact QuotientAddGroup.norm_mk_le_norm

lemma cyclic_cell_error
    {T : ℝ} (hT : 0 < T) {q : ℕ} (hq : 0 < q)
    (f : AddCircle T → ℝ) {K : ℝ≥0} (hf : LipschitzWith K f)
    {k : ℕ} (_hk : k < q) :
    |(T / q) * f (((k : ℝ) * T / q : ℝ) : AddCircle T) -
        ∫ x in (k : ℝ) * T / q..((k + 1 : ℕ) : ℝ) * T / q,
          f (x : AddCircle T)| ≤ (K : ℝ) * (T / q) ^ 2 := by
  let a : ℝ := (k : ℝ) * T / q
  let b : ℝ := ((k + 1 : ℕ) : ℝ) * T / q
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  have hwidth : b - a = T / q := by
    dsimp [a, b]
    push_cast
    field_simp
    ring
  have hab : a ≤ b := by rw [← sub_nonneg, hwidth]; positivity
  have hcont : Continuous (fun x : ℝ ↦ f (x : AddCircle T)) :=
    hf.continuous.comp (AddCircle.continuous_mk' T)
  have hint : IntervalIntegrable (fun x : ℝ ↦ f (x : AddCircle T)) volume a b :=
    hcont.intervalIntegrable a b
  have hlocal :
      ‖∫ x in a..b, f (a : AddCircle T) - f (x : AddCircle T)‖ ≤
        ((K : ℝ) * (T / q)) * |b - a| := by
    apply intervalIntegral.norm_integral_le_of_norm_le_const
    intro x hx
    rw [Set.uIoc_of_le hab] at hx
    rw [Real.norm_eq_abs, abs_sub_comm]
    calc
      |f (x : AddCircle T) - f (a : AddCircle T)| =
          dist (f (x : AddCircle T)) (f (a : AddCircle T)) := by rw [Real.dist_eq]
      _ ≤ (K : ℝ) * dist (x : AddCircle T) (a : AddCircle T) := hf.dist_le_mul _ _
      _ ≤ (K : ℝ) * |x - a| := by
        gcongr
        exact addCircle_dist_coe_le_abs T x a
      _ ≤ (K : ℝ) * (T / q) := by
        gcongr
        rw [abs_of_nonneg (sub_nonneg.mpr hx.1.le)]
        calc
          x - a ≤ b - a := sub_le_sub_right hx.2 a
          _ = T / q := hwidth
  have heq :
      (T / q) * f (a : AddCircle T) -
          ∫ x in a..b, f (x : AddCircle T) =
        ∫ x in a..b, f (a : AddCircle T) - f (x : AddCircle T) := by
    rw [intervalIntegral.integral_sub
      (intervalIntegrable_const : IntervalIntegrable (fun _ : ℝ ↦ f (a : AddCircle T)) volume a b)
      hint, intervalIntegral.integral_const]
    rw [hwidth]
    rfl
  change |(T / q) * f (a : AddCircle T) - ∫ x in a..b, f (x : AddCircle T)| ≤ _
  rw [heq, ← Real.norm_eq_abs]
  calc
    _ ≤ ((K : ℝ) * (T / q)) * |b - a| := hlocal
    _ = (K : ℝ) * (T / q) ^ 2 := by rw [hwidth, abs_of_pos (div_pos hT hqR)]; ring

theorem cyclic_average_error
    {T : ℝ} (hT : 0 < T) {q : ℕ} (hq : 0 < q)
    (f : AddCircle T → ℝ) {K : ℝ≥0} (hf : LipschitzWith K f) :
    |(∑ k : Fin q, f (gridPoint T q k)) / q -
        ∫ x, f x ∂(@AddCircle.haarAddCircle T ⟨hT⟩)| ≤
      (K : ℝ) * T / q := by
  letI : Fact (0 < T) := ⟨hT⟩
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  let lift : ℝ → ℝ := fun x ↦ f (x : AddCircle T)
  have hlift : Continuous lift := hf.continuous.comp (AddCircle.continuous_mk' T)
  have hint (a b : ℝ) : IntervalIntegrable lift volume a b := hlift.intervalIntegrable a b
  have hsum_samples :
      (∑ k : Fin q, f (gridPoint T q k)) =
        ∑ k ∈ Finset.range q, f (((k : ℝ) * T / q : ℝ) : AddCircle T) := by
    rw [show (∑ k : Fin q, f (gridPoint T q k)) =
      ∑ k : Fin q, f ((((k : ℕ) : ℝ) * T / q : ℝ) : AddCircle T) by rfl]
    simpa using Fin.sum_univ_eq_sum_range
      (fun k : ℕ ↦ f (((k : ℝ) * T / q : ℝ) : AddCircle T)) q
  have hsum_integrals :
      (∑ k ∈ Finset.range q,
          ∫ x in (k : ℝ) * T / q..((k + 1 : ℕ) : ℝ) * T / q, lift x) =
        ∫ x in (0 : ℝ)..T, lift x := by
    convert intervalIntegral.sum_integral_adjacent_intervals
      (a := fun k : ℕ ↦ (k : ℝ) * T / q) (n := q)
      (fun k hk ↦ hint _ _) using 1
    all_goals simp [hq.ne']
  have hdecomp :
      (T / q) * (∑ k : Fin q, f (gridPoint T q k)) - ∫ x in (0 : ℝ)..T, lift x =
        ∑ k ∈ Finset.range q,
          ((T / q) * f (((k : ℝ) * T / q : ℝ) : AddCircle T) -
            ∫ x in (k : ℝ) * T / q..((k + 1 : ℕ) : ℝ) * T / q, lift x) := by
    rw [hsum_samples, Finset.mul_sum, Finset.sum_sub_distrib, hsum_integrals]
  have htotal :
      |(T / q) * (∑ k : Fin q, f (gridPoint T q k)) - ∫ x in (0 : ℝ)..T, lift x| ≤
        (q : ℝ) * ((K : ℝ) * (T / q) ^ 2) := by
    rw [hdecomp]
    calc
      |∑ k ∈ Finset.range q,
          ((T / q) * f (((k : ℝ) * T / q : ℝ) : AddCircle T) -
            ∫ x in (k : ℝ) * T / q..((k + 1 : ℕ) : ℝ) * T / q, lift x)| ≤
          ∑ k ∈ Finset.range q,
            |(T / q) * f (((k : ℝ) * T / q : ℝ) : AddCircle T) -
              ∫ x in (k : ℝ) * T / q..((k + 1 : ℕ) : ℝ) * T / q, lift x| :=
        Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _k ∈ Finset.range q, (K : ℝ) * (T / q) ^ 2 := by
        gcongr with k hk
        exact cyclic_cell_error hT hq f hf (Finset.mem_range.mp hk)
      _ = (q : ℝ) * ((K : ℝ) * (T / q) ^ 2) := by simp
  rw [AddCircle.integral_haarAddCircle, ← AddCircle.intervalIntegral_preimage T 0 f]
  simp only [zero_add, smul_eq_mul]
  change |(∑ k : Fin q, f (gridPoint T q k)) / q - T⁻¹ *
      (∫ x in (0 : ℝ)..T, lift x)| ≤ _
  have hscale :
      (∑ k : Fin q, f (gridPoint T q k)) / q - T⁻¹ *
          (∫ x in (0 : ℝ)..T, lift x) =
        T⁻¹ * ((T / q) * (∑ k : Fin q, f (gridPoint T q k)) -
          ∫ x in (0 : ℝ)..T, lift x) := by field_simp
  rw [hscale, abs_mul, abs_inv, abs_of_pos hT]
  calc
    T⁻¹ * |(T / q) * (∑ k : Fin q, f (gridPoint T q k)) -
        ∫ x in (0 : ℝ)..T, lift x| ≤
      T⁻¹ * ((q : ℝ) * ((K : ℝ) * (T / q) ^ 2)) := by gcongr
    _ = (K : ℝ) * T / q := by field_simp

theorem gridLaw_integral_error
    {T : ℝ} (hT : 0 < T) {q : ℕ} (hq : 0 < q)
    (f : AddCircle T → ℝ) {K : ℝ≥0} (hf : LipschitzWith K f) :
    |∫ x, f x ∂(@gridLaw T q ⟨hq.ne'⟩) -
        ∫ x, f x ∂(@AddCircle.haarAddCircle T ⟨hT⟩)| ≤
      (K : ℝ) * T / q := by
  letI : NeZero q := ⟨hq.ne'⟩
  rw [gridLaw_integral T q f hf.continuous]
  exact cyclic_average_error hT hq f hf

theorem cyclicGridLaw_tendsto_haar
    {T : ℝ} (hT : 0 < T) (q : ℕ → ℕ) (hq : ∀ n, 0 < q n)
    (hq_atTop : Tendsto (fun n ↦ (q n : ℝ)) atTop atTop) :
    Tendsto (fun n ↦ @gridLaw T (q n) ⟨(hq n).ne'⟩) atTop
      (nhds (@haarProbability T ⟨hT⟩)) := by
  apply MeasureTheory.tendsto_iff_forall_lipschitz_integral_tendsto.mpr
  intro f _hf_bounded hf_lipschitz
  obtain ⟨K, hK⟩ := hf_lipschitz
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have hupper : Tendsto (fun n ↦ (K : ℝ) * T / q n) atTop (nhds 0) := by
    have hinv : Tendsto (fun n ↦ ((q n : ℝ))⁻¹) atTop (nhds 0) :=
      tendsto_inv_atTop_zero.comp hq_atTop
    simpa [div_eq_mul_inv] using (tendsto_const_nhds.mul hinv :
      Tendsto (fun n ↦ ((K : ℝ) * T) * ((q n : ℝ))⁻¹) atTop
        (nhds (((K : ℝ) * T) * 0)))
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hupper
  · exact Filter.Eventually.of_forall fun _ ↦ norm_nonneg _
  · exact Filter.Eventually.of_forall fun n ↦ by
      rw [Real.norm_eq_abs]
      exact gridLaw_integral_error hT (hq n) f hK

theorem dyadicResolution_cast_tendsto_atTop :
    Tendsto (fun level ↦ (dyadicResolution level : ℝ)) atTop atTop := by
  unfold dyadicResolution
  convert (tendsto_pow_atTop_atTop_of_one_lt (r := (2 : ℝ)) one_lt_two).const_mul_atTop
    (by norm_num : (0 : ℝ) < 4) using 1
  ext level
  norm_num

theorem dyadicGridLaw_tendsto_haar {T : ℝ} (hT : 0 < T) :
    Tendsto (fun level ↦ @gridLaw T (dyadicResolution level)
      ⟨(dyadicResolution_positive level).ne'⟩) atTop
      (nhds (@haarProbability T ⟨hT⟩)) :=
  cyclicGridLaw_tendsto_haar hT dyadicResolution dyadicResolution_positive
    dyadicResolution_cast_tendsto_atTop

/-- Every finite grid law is singular with respect to continuous Haar measure.  Thus weak
convergence below must not be misread as finite relative-entropy convergence against Haar. -/
theorem gridLaw_mutuallySingular_haar
    {T : ℝ} (hT : 0 < T) (q : ℕ) [NeZero q] :
    (gridLaw T q : Measure (AddCircle T)) ⟂ₘ
      (@haarProbability T ⟨hT⟩ : Measure (AddCircle T)) := by
  letI : Fact (0 < T) := ⟨hT⟩
  letI : NoAtoms (@AddCircle.haarAddCircle T ⟨hT⟩) := haarAddCircle_noAtoms
  let support : Set (AddCircle T) := Set.range (gridPoint T q)
  apply Measure.MutuallySingular.mk (s := supportᶜ) (t := support)
  · rw [gridLaw, ProbabilityMeasure.toMeasure_map]
    rw [Measure.map_apply (measurable_of_finite (f := gridPoint T q))
      (Set.Finite.measurableSet (Set.finite_range _)).compl]
    simp
  · change (@AddCircle.haarAddCircle T ⟨hT⟩) support = 0
    exact (Set.finite_range (gridPoint T q)).measure_zero _
  · simp

noncomputable def productGridLaw (sites : ℕ) (T : ℝ) (q : ℕ) [NeZero q] :
    ProbabilityMeasure (Fin sites → AddCircle T) :=
  ProbabilityMeasure.pi (fun _ : Fin sites ↦ gridLaw T q)

noncomputable def torusHaarProbability (sites : ℕ) (T : ℝ) [Fact (0 < T)] :
    ProbabilityMeasure (Fin sites → AddCircle T) :=
  ProbabilityMeasure.pi (fun _ : Fin sites ↦ haarProbability T)

theorem pi_finUniform_eq_uniformConfiguration (sites q : ℕ) [NeZero q] :
    ProbabilityMeasure.pi (fun _ : Fin sites ↦ finUniform q) =
      uniformProbability (Fin sites → Fin q) := by
  apply Subtype.ext
  simp only [ProbabilityMeasure.val_eq_to_measure, ProbabilityMeasure.toMeasure_pi]
  have hcoordinate :
      (fun _ : Fin sites ↦ (finUniform q : Measure (Fin q))) =
        (fun _ : Fin sites ↦ ProbabilityTheory.uniformOn Set.univ) := by
    funext i
    rw [show (finUniform q : Measure (Fin q)) =
      (uniformProbability (Fin q) : Measure (Fin q)) by rfl]
    exact uniformProbability_toMeasure_eq_uniformOn (Fin q)
  rw [hcoordinate]
  rw [← ProbabilityTheory.uniformOn_pi]
  rw [show Set.univ.pi (fun _ : Fin sites ↦ (Set.univ : Set (Fin q))) = Set.univ by simp]
  exact (uniformProbability_toMeasure_eq_uniformOn (Fin sites → Fin q)).symm

noncomputable def configurationGridPoint (sites : ℕ) (T : ℝ) (q : ℕ)
    (configuration : Fin sites → Fin q) : Fin sites → AddCircle T :=
  fun site ↦ gridPoint T q (configuration site)

theorem probabilityMeasure_pi_map_pi
    {I : Type*} [Fintype I] {A B : I → Type*}
    [∀ i, MeasurableSpace (A i)] [∀ i, MeasurableSpace (B i)]
    (mu : ∀ i, ProbabilityMeasure (A i)) (f : ∀ i, A i → B i)
    (hf : ∀ i, Measurable (f i)) :
    ProbabilityMeasure.pi (fun i ↦ (mu i).map (hf i).aemeasurable) =
      (ProbabilityMeasure.pi mu).map
        (measurable_pi_lambda _ fun i ↦ (hf i).comp (measurable_pi_apply i)).aemeasurable := by
  apply Subtype.ext
  simp only [ProbabilityMeasure.val_eq_to_measure, ProbabilityMeasure.toMeasure_pi,
    ProbabilityMeasure.toMeasure_map]
  simpa only [Function.comp_apply] using
    (Measure.pi_map_pi (fun i ↦ (hf i).aemeasurable)).symm

theorem productGridLaw_eq_map_uniformConfiguration (sites : ℕ) (T : ℝ) (q : ℕ)
    [NeZero q] :
    productGridLaw sites T q =
      (uniformProbability (Fin sites → Fin q)).map
        (measurable_of_finite (f := configurationGridPoint sites T q)).aemeasurable := by
  rw [productGridLaw]
  rw [show (fun _ : Fin sites ↦ gridLaw T q) =
      (fun _ : Fin sites ↦ (finUniform q).map
        (measurable_of_finite (f := gridPoint T q)).aemeasurable) by rfl]
  rw [probabilityMeasure_pi_map_pi
    (mu := fun _ : Fin sites ↦ finUniform q)
    (f := fun _ : Fin sites ↦ gridPoint T q)
    (fun _ ↦ measurable_of_finite (f := gridPoint T q))]
  rw [pi_finUniform_eq_uniformConfiguration]
  rfl

theorem productGridLaw_integral (sites : ℕ) (T : ℝ) (q : ℕ) [NeZero q]
    (f : (Fin sites → AddCircle T) → ℝ) (hf : Continuous f) :
    ∫ x, f x ∂(productGridLaw sites T q) =
      (∑ configuration : Fin sites → Fin q,
        f (configurationGridPoint sites T q configuration)) / (q : ℝ) ^ sites := by
  rw [productGridLaw_eq_map_uniformConfiguration]
  rw [ProbabilityMeasure.toMeasure_map]
  rw [MeasureTheory.integral_map]
  · rw [uniformProbability_integral]
    simp
  · exact (measurable_of_finite (f := configurationGridPoint sites T q)).aemeasurable
  · exact hf.aestronglyMeasurable

noncomputable def normalizedGridPartition (sites : ℕ) (T : ℝ) (q : ℕ) [NeZero q]
    (potential : (Fin sites → AddCircle T) → ℝ) : ℝ :=
  ∫ x, Real.exp (potential x) ∂(productGridLaw sites T q)

noncomputable def rawGridPartition (sites : ℕ) (T : ℝ) (q : ℕ)
    (potential : (Fin sites → AddCircle T) → ℝ) : ℝ :=
  ∑ configuration : Fin sites → Fin q,
    Real.exp (potential (configurationGridPoint sites T q configuration))

theorem normalizedGridPartition_eq_qPow_normalized
    (sites : ℕ) (T : ℝ) (q : ℕ) [NeZero q]
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    normalizedGridPartition sites T q potential =
      rawGridPartition sites T q potential / (q : ℝ) ^ sites := by
  exact productGridLaw_integral sites T q _ (Real.continuous_exp.comp hpotential)

theorem normalizedGridPartition_pos
    (sites : ℕ) {T : ℝ} (hT : 0 < T) (q : ℕ) [NeZero q]
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    0 < normalizedGridPartition sites T q potential := by
  letI : Fact (0 < T) := ⟨hT⟩
  let weight : (Fin sites → AddCircle T) →ᵇ ℝ :=
    BoundedContinuousFunction.mkOfCompact
      ⟨fun x ↦ Real.exp (potential x), Real.continuous_exp.comp hpotential⟩
  apply integral_exp_pos
  change Integrable (weight : (Fin sites → AddCircle T) → ℝ)
    (productGridLaw sites T q : Measure (Fin sites → AddCircle T))
  exact weight.integrable (productGridLaw sites T q : Measure (Fin sites → AddCircle T))

theorem rawGridPartition_eq_qPow_mul_normalized
    (sites : ℕ) (T : ℝ) (q : ℕ) [NeZero q]
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    rawGridPartition sites T q potential =
      (q : ℝ) ^ sites * normalizedGridPartition sites T q potential := by
  have hq : (q : ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne q)
  rw [normalizedGridPartition_eq_qPow_normalized sites T q potential hpotential]
  field_simp

/-- The raw counting partition carries exactly the `sites * log q` cell-count offset. -/
theorem raw_logPartition_eq_cellOffset_add_normalized
    (sites : ℕ) {T : ℝ} (hT : 0 < T) (q : ℕ) [NeZero q]
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    Real.log (rawGridPartition sites T q potential) =
      (sites : ℝ) * Real.log q + Real.log (normalizedGridPartition sites T q potential) := by
  rw [rawGridPartition_eq_qPow_mul_normalized sites T q potential hpotential]
  rw [Real.log_mul (pow_ne_zero sites (by exact_mod_cast (NeZero.ne q)))
    (normalizedGridPartition_pos sites hT q potential hpotential).ne', Real.log_pow]

theorem dyadicProductGridLaw_tendsto_torusHaar (sites : ℕ) {T : ℝ} (hT : 0 < T) :
    Tendsto (fun level ↦ @productGridLaw sites T (dyadicResolution level)
      ⟨(dyadicResolution_positive level).ne'⟩) atTop
      (nhds (@torusHaarProbability sites T ⟨hT⟩)) := by
  have hcoordinates :
      Tendsto (fun level ↦ fun _ : Fin sites ↦
          @gridLaw T (dyadicResolution level) ⟨(dyadicResolution_positive level).ne'⟩)
        atTop (nhds (fun _ : Fin sites ↦ @haarProbability T ⟨hT⟩)) := by
    rw [tendsto_pi_nhds]
    intro _
    exact dyadicGridLaw_tendsto_haar hT
  exact (ProbabilityMeasure.continuous_pi.continuousAt.tendsto.comp hcoordinates)

noncomputable def probabilityTilt
    {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [BorelSpace X] [CompactSpace X]
    (mu : ProbabilityMeasure X) (potential : X → ℝ) (hpotential : Continuous potential) :
    ProbabilityMeasure X := by
  let weight : X →ᵇ ℝ := BoundedContinuousFunction.mkOfCompact
    ⟨fun x ↦ Real.exp (potential x), Real.continuous_exp.comp hpotential⟩
  have hweight : Integrable (fun x ↦ Real.exp (potential x)) (mu : Measure X) :=
    weight.integrable (mu : Measure X)
  exact ⟨(mu : Measure X).tilted potential, isProbabilityMeasure_tilted hweight⟩

theorem probabilityTilt_integral
    {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [BorelSpace X] [CompactSpace X]
    (mu : ProbabilityMeasure X) (potential : X → ℝ) (hpotential : Continuous potential)
    (observable : X →ᵇ ℝ) :
    ∫ x, observable x ∂(probabilityTilt mu potential hpotential) =
      (∫ x, observable x * Real.exp (potential x) ∂(mu : Measure X)) /
        ∫ x, Real.exp (potential x) ∂(mu : Measure X) := by
  rw [show (probabilityTilt mu potential hpotential : Measure X) =
    (mu : Measure X).tilted potential by rfl]
  rw [integral_tilted]
  simp_rw [smul_eq_mul, div_eq_mul_inv]
  rw [show (fun x ↦ Real.exp (potential x) *
      (∫ y, Real.exp (potential y) ∂(mu : Measure X))⁻¹ * observable x) =
    (fun x ↦ (∫ y, Real.exp (potential y) ∂(mu : Measure X))⁻¹ *
      (observable x * Real.exp (potential x))) by funext x; ring]
  rw [integral_const_mul]
  ring

theorem probabilityTilt_tendsto
    {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [BorelSpace X] [CompactSpace X]
    {I : Type*} {l : Filter I} (muSeq : I → ProbabilityMeasure X)
    (mu : ProbabilityMeasure X) (hmu : Tendsto muSeq l (nhds mu))
    (potential : X → ℝ) (hpotential : Continuous potential) :
    Tendsto (fun i ↦ probabilityTilt (muSeq i) potential hpotential) l
      (nhds (probabilityTilt mu potential hpotential)) := by
  rw [ProbabilityMeasure.tendsto_iff_forall_integral_tendsto] at hmu ⊢
  intro observable
  let weight : X →ᵇ ℝ := BoundedContinuousFunction.mkOfCompact
    ⟨fun x ↦ Real.exp (potential x), Real.continuous_exp.comp hpotential⟩
  let weightedObservable : X →ᵇ ℝ := observable * weight
  have hden := hmu weight
  have hnum := hmu weightedObservable
  have hweightIntegrable : Integrable (fun x ↦ Real.exp (potential x)) (mu : Measure X) :=
    weight.integrable (mu : Measure X)
  have hden_ne : (∫ x, Real.exp (potential x) ∂(mu : Measure X)) ≠ 0 :=
    (integral_exp_pos hweightIntegrable).ne'
  have hratio : Tendsto
      (fun i ↦ (∫ x, weightedObservable x ∂(muSeq i : Measure X)) /
        ∫ x, weight x ∂(muSeq i : Measure X)) l
      (nhds ((∫ x, weightedObservable x ∂(mu : Measure X)) /
        ∫ x, weight x ∂(mu : Measure X))) := by
    exact (hnum.div hden hden_ne).congr'
      (Filter.Eventually.of_forall fun _ ↦ rfl)
  simpa [probabilityTilt_integral, weight, weightedObservable,
    BoundedContinuousFunction.mkOfCompact_apply, Pi.div_apply] using hratio

noncomputable def torusHaarPartition
    (sites : ℕ) (T : ℝ) [Fact (0 < T)]
    (potential : (Fin sites → AddCircle T) → ℝ) : ℝ :=
  ∫ x, Real.exp (potential x) ∂(torusHaarProbability sites T)

noncomputable def productGridGibbsLaw
    (sites : ℕ) (T : ℝ) [Fact (0 < T)] (q : ℕ) [NeZero q]
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    ProbabilityMeasure (Fin sites → AddCircle T) :=
  probabilityTilt (productGridLaw sites T q) potential hpotential

noncomputable def dyadicProductGridGibbsLaw
    (sites : ℕ) (T : ℝ) [Fact (0 < T)] (level : ℕ)
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    ProbabilityMeasure (Fin sites → AddCircle T) :=
  @productGridGibbsLaw sites T _ (dyadicResolution level)
    ⟨(dyadicResolution_positive level).ne'⟩ potential hpotential

noncomputable def torusHaarGibbsLaw
    (sites : ℕ) (T : ℝ) [Fact (0 < T)]
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    ProbabilityMeasure (Fin sites → AddCircle T) :=
  probabilityTilt (torusHaarProbability sites T) potential hpotential

/-- The normalized (`q⁻ᴺ`) grid partition converges to the Haar-reference partition. -/
theorem dyadicNormalizedGridPartition_tendsto_torusHaarPartition
    (sites : ℕ) {T : ℝ} (hT : 0 < T)
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    Tendsto (fun level ↦ @normalizedGridPartition sites T (dyadicResolution level)
        ⟨(dyadicResolution_positive level).ne'⟩ potential) atTop
      (nhds (@torusHaarPartition sites T ⟨hT⟩ potential)) := by
  letI : Fact (0 < T) := ⟨hT⟩
  let weight : (Fin sites → AddCircle T) →ᵇ ℝ :=
    BoundedContinuousFunction.mkOfCompact
      ⟨fun x ↦ Real.exp (potential x), Real.continuous_exp.comp hpotential⟩
  have hweak := (ProbabilityMeasure.tendsto_iff_forall_integral_tendsto.mp
    (dyadicProductGridLaw_tendsto_torusHaar sites hT)) weight
  simpa [normalizedGridPartition, torusHaarPartition, weight,
    BoundedContinuousFunction.mkOfCompact_apply] using hweak

/-- Bounded-continuous exponential tilting transports the dyadic grid limit to the torus Gibbs
law. This is weak convergence of probability measures, not a claim about raw discrete entropy. -/
theorem dyadicProductGridGibbsLaw_tendsto_torusHaarGibbsLaw
    (sites : ℕ) {T : ℝ} (hT : 0 < T)
    (potential : (Fin sites → AddCircle T) → ℝ) (hpotential : Continuous potential) :
    Tendsto (fun level ↦ @dyadicProductGridGibbsLaw sites T ⟨hT⟩ level
        potential hpotential) atTop
      (nhds (@torusHaarGibbsLaw sites T ⟨hT⟩ potential hpotential)) := by
  letI : Fact (0 < T) := ⟨hT⟩
  exact probabilityTilt_tendsto
    (fun level ↦ @productGridLaw sites T (dyadicResolution level)
      ⟨(dyadicResolution_positive level).ne'⟩)
    (torusHaarProbability sites T)
    (dyadicProductGridLaw_tendsto_torusHaar sites hT)
    potential hpotential

/-! ## Registered proof nodes -/

def node_cyclicGrid_quantitativeHaarLimit : NodeMeta :=
  { decl := ``cyclic_average_error
    rung := 0
    kind := .proven
    root := .mathematics
    title := "CYCLIC GRID RIEMANN BOUND: the q-point phase average differs from normalized Haar integration by at most Lip(f) * T / q"
    paper := "Dyadic phase-grid equilibrium bridge; explicit finite inequality before the weak limit" }

def node_dyadicProductGrid_weakHaarLimit : NodeMeta :=
  { decl := ``dyadicProductGridLaw_tendsto_torusHaar
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE-TORUS HAAR LIMIT: fixed finite products of dyadic cyclic-grid probability laws converge weakly to product normalized Haar measure"
    paper := "ProbabilityMeasure Portmanteau plus continuity of finite product formation" }

def node_gridHaar_mutualSingularity : NodeMeta :=
  { decl := ``gridLaw_mutuallySingular_haar
    rung := 0
    kind := .proven
    root := .mathematics
    title := "ATOMIC/CONTINUOUS BOUNDARY: every finite cyclic-grid law is mutually singular with positive-period Haar measure despite weak convergence"
    paper := "Prevents false raw KL or entropy convergence claims" }

def node_dyadicGridGibbs_weakHaarLimit : NodeMeta :=
  { decl := ``dyadicProductGridGibbsLaw_tendsto_torusHaarGibbsLaw
    rung := 0
    kind := .proven
    root := .mathematics
    title := "HAAR-REFERENCE GIBBS LIMIT: bounded-continuous exponential tilting transports the dyadic finite-grid weak limit to the torus Gibbs law"
    paper := "Uses q^-N partition normalization; raw log partition differs by exactly N log q" }

end TorusHaarGibbsLimit

end Foundation.Rung0
