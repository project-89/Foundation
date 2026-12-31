/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WallRatio`
- Milestone: `CB-003F` (Continuous-profile 99% cancellation crossing law)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/WallRatio.lean`, sha256 `7ccab21889e30d01db40810bbfa4de42c0c249e83b3143e281bb6acaf4038332`)
- Declarations: `11` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003F, post-lock mathematical follow-up. Along a continuous family of
profiles, h is the bare wall stiffness and s the static feedback in the
same direction. The parameter need not be time. Such a path implies
neither an equilibrium nor a dynamical trajectory nor a particle.
-/
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Exp
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.WallRatio
open Filter Set
open scoped Topology

variable {h s : ℝ → ℝ} {a b : ℝ}

/-- Compare before dividing. The bound holds on the positive side only,
and makes no assertion that positive points accumulate at b. -/
theorem eventually_above (hh : ContinuousAt h b) (hs : ContinuousAt s b)
    (hz : h b = 0) (hp : 0 < s b) (M : ℝ) :
    ∀ᶠ t in 𝓝[{t | 0 < h t}] b, M < s t / h t := by
  have hlt : M * h b < s b := by simpa only [hz, mul_zero] using hp
  have hnear := (continuousAt_const.mul hh).eventually_lt hs hlt
  filter_upwards [self_mem_nhdsWithin, hnear.filter_mono nhdsWithin_le_nhds] with t ht hts
  exact (lt_div_iff₀ ht).mpr hts

theorem ratio_tendsto_atTop (hh : ContinuousAt h b) (hs : ContinuousAt s b)
    (hz : h b = 0) (hp : 0 < s b) :
    Tendsto (fun t => s t / h t) (𝓝[{t | 0 < h t}] b) atTop :=
  tendsto_atTop.2 fun M => (eventually_above hh hs hz hp M).mono fun _ ht => ht.le

theorem net_negative (hz : h b = 0) (hp : 0 < s b) : h b - s b < 0 :=
  sub_neg.mpr (hz.trans_lt hp)

/-- Continuity of the difference suffices for a zero before the endpoint.
No division at the endpoint or monotonicity of the path is needed. -/
theorem exists_net_zero (hab : a < b) (hh : ContinuousOn h (Icc a b))
    (hs : ContinuousOn s (Icc a b)) (hz : h b = 0) (hp : 0 < s b)
    (ha : 0 < h a - s a) :
    ∃ t ∈ Ioo a b, h t - s t = 0 :=
  intermediate_value_Ioo' hab.le (hh.sub hs) ⟨net_negative hz hp, ha⟩

/-- Every level above the starting ratio is attained if the bare wall
stays positive up to b. This includes each such level in (0, 1]. -/
theorem exists_ratio (hab : a < b) (hh : ContinuousOn h (Icc a b))
    (hs : ContinuousOn s (Icc a b)) (hz : h b = 0) (hp : 0 < s b)
    (hpos : ∀ t ∈ Ico a b, 0 < h t) (r : ℝ) (ha : s a < r * h a) :
    ∃ t ∈ Ioo a b, s t / h t = r := by
  obtain ⟨t, ht, heq⟩ := exists_net_zero (h := fun t => r * h t) hab
    (continuousOn_const.mul hh) hs (by rw [hz, mul_zero]) hp (sub_pos.mpr ha)
  exact ⟨t, ht, (div_eq_iff (hpos t ⟨ht.1.le, ht.2⟩).ne').mpr (sub_eq_zero.mp heq).symm⟩

section CompactEnsemble
open MeasureTheory

variable {X Ω : Type*} [TopologicalSpace X] [TopologicalSpace Ω] [CompactSpace Ω]
    [MeasurableSpace Ω] [OpensMeasurableSpace Ω] {μ : Measure Ω}
    [IsFiniteMeasure μ]

/-- A continuous observable with two distinct values fluctuates at every
finite profile under a continuous strictly positive density. The center
can be arbitrary. In the application it is the mean at this profile. -/
theorem variance_pos [Measure.IsOpenPosMeasure μ] {Q w : Ω → ℝ} (hQ : Continuous Q) (hw : Continuous w)
    (hp : ∀ u, 0 < w u) {u v : Ω} (hd : Q u ≠ Q v) (c : ℝ) :
    0 < ∫ z, w z * (Q z - c)^2 ∂μ := by
  obtain ⟨z, hz⟩ : ∃ z, Q z ≠ c := by
    by_cases he : Q u = c
    · exact ⟨v, fun hv => hd (he.trans hv.symm)⟩
    · exact ⟨u, he⟩
  exact Continuous.integral_pos_of_hasCompactSupport_nonneg_nonzero
    (hw.mul ((hQ.sub continuous_const).pow 2)) (HasCompactSupport.of_compactSpace _)
    (fun x => mul_nonneg (hp x).le (sq_nonneg _))
    (mul_ne_zero (hp z).ne' (pow_ne_zero _ (sub_ne_zero.mpr hz)))

/-- Continuous densities and centers give continuous feedback on compact
configuration spaces. No differentiability of the path is required. -/
theorem variance_continuous {Q : Ω → ℝ} {w : X → Ω → ℝ} {c : X → ℝ}
    (hQ : Continuous Q) (hw : Continuous w.uncurry) (hc : Continuous c) :
    Continuous (fun x => ∫ z, w x z * (Q z - c x)^2 ∂μ) := by
  rw [← continuousOn_univ]
  exact continuousOn_integral_of_compact_support (f := fun x z => w x z * (Q z - c x)^2)
    isCompact_univ (hw.mul (((hQ.comp continuous_snd).sub (hc.comp continuous_fst)).pow 2)).continuousOn
    (fun _ _ _ hx => False.elim (hx (mem_univ _)))

/-- An entire neighborhood of a bare turn has negative net diagonal
stiffness, uniformly over a compact set of intact profiles. This applies
even if the other coordinates wander. No numerical width is asserted. -/
theorem exclusion_near_turn {C : Set X} {feedback : X → ℝ} (hC : IsCompact C)
    (hne : C.Nonempty) (hc : ContinuousOn feedback C) (hp : ∀ x ∈ C, 0 < feedback x)
    (hh : ContinuousAt h b) (hz : h b = 0) (M : ℝ) :
    ∀ᶠ k in 𝓝 b, ∀ x ∈ C, h k - feedback x < 0 ∧ (0 < h k → M < feedback x / h k) := by
  obtain ⟨x₀, hx₀, hmin⟩ := hC.exists_isMinOn hne hc
  have hl : h b < feedback x₀ := hz.trans_lt (hp x₀ hx₀)
  have hm : M * h b < feedback x₀ := by simpa only [hz, mul_zero] using hp x₀ hx₀
  filter_upwards [hh.eventually_lt continuousAt_const hl,
    (continuousAt_const.mul hh).eventually_lt continuousAt_const hm] with k hk hmk
  intro x hx
  exact ⟨sub_neg.mpr (lt_of_lt_of_le hk (hmin hx)),
         fun hpos => (lt_div_iff₀ hpos).mpr (lt_of_lt_of_le hmk (hmin hx))⟩

/-- At fixed positive volume, use the same base measure throughout.
For Gibbs feedback take w normalized and c the mean of Q. The two
configurations witnessing distinct Q may have measure zero. -/
theorem compact_ensemble_exclusion [Measure.IsOpenPosMeasure μ]
    {C : Set X} {Q : Ω → ℝ} {w : X → Ω → ℝ} {c : X → ℝ} {V : ℝ}
    (hC : IsCompact C) (hne : C.Nonempty) (hV : 0 < V) (hQ : Continuous Q)
    (hw : Continuous w.uncurry) (hp : ∀ x ∈ C, ∀ z, 0 < w x z)
    (hc : Continuous c) {u v : Ω} (hd : Q u ≠ Q v)
    (hh : ContinuousAt h b) (hz : h b = 0) (M : ℝ) :
    ∀ᶠ k in 𝓝 b, ∀ x ∈ C,
      let s := V * ∫ z, w x z * (Q z - c x)^2 ∂μ
      h k - s < 0 ∧ (0 < h k → M < s / h k) := by
  apply exclusion_near_turn hC hne
    (continuous_const.mul (variance_continuous (μ := μ) hQ hw hc)).continuousOn _ hh hz M
  intro x hx
  exact mul_pos hV (variance_pos hQ (hw.comp (continuous_const.prodMk continuous_id))
    (hp x hx) hd (c x))

/-- Lowering both horizontal walls tilts the density by exp(−λq),
up to a positive constant. Here q is the configuration's raw mean wall
alignment minus m. The tilt preserves a strictly negative mean. -/
theorem negative_under_tilt {q w : Ω → ℝ} (hq : Continuous q) (hw : Continuous w)
    (hp : ∀ u, 0 ≤ w u) (hdef : (∫ u, w u * q u ∂μ) < 0) {l : ℝ} (hl : 0 ≤ l) :
    (∫ u, w u * q u * Real.exp (-l * q u) ∂μ) < 0 := by
  have he : Continuous (fun u => Real.exp (-l * q u)) :=
    (continuous_const.mul hq).rexp
  refine lt_of_le_of_lt (integral_mono
    (((hw.mul hq).mul he).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((hw.mul hq).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)) ?_) hdef
  intro u
  change w u * q u * Real.exp (-l * q u) ≤ w u * q u
  rcases le_total 0 (q u) with h | h
  · exact mul_le_of_le_one_right (mul_nonneg (hp u) h)
      (Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hl) h))
  · have hx := Real.one_le_exp_iff.mpr (mul_nonneg_of_nonpos_of_nonpos (neg_nonpos.mpr hl) h)
    simpa only [mul_one] using
      mul_le_mul_of_nonpos_left hx (mul_nonpos_of_nonneg_of_nonpos (hp u) h)

/-- The ratio can cross a chosen level with a strictly negative weighted
alignment deficit at the crossing. A positive partition function leaves
the sign unchanged. The path parameter increases as wall K falls. -/
theorem crossing_with_deficit {q w : Ω → ℝ} (hq : Continuous q) (hw : Continuous w)
    (hp : ∀ u, 0 ≤ w u) (hdef : (∫ u, w u * q u ∂μ) < 0)
    {scale : ℝ} (hl : 0 ≤ scale) (hab : a < b) (hh : ContinuousOn h (Icc a b))
    (hs : ContinuousOn s (Icc a b)) (hz : h b = 0) (hpEnd : 0 < s b)
    (hpos : ∀ t ∈ Ico a b, 0 < h t) (r : ℝ) (ha : s a < r * h a) :
    ∃ t ∈ Ioo a b, s t / h t = r ∧
      (∫ u, w u * q u * Real.exp (-(scale * (t-a)) * q u) ∂μ) < 0 := by
  obtain ⟨t, ht, hratio⟩ := exists_ratio hab hh hs hz hpEnd hpos r ha
  exact ⟨t, ht, hratio, negative_under_tilt hq hw hp hdef
    (mul_nonneg hl (sub_nonneg.mpr ht.1.le))⟩

end CompactEnsemble

#print axioms negative_under_tilt
#print axioms crossing_with_deficit

#print axioms compact_ensemble_exclusion

#print axioms variance_pos
#print axioms variance_continuous
#print axioms exclusion_near_turn
#print axioms eventually_above
#print axioms ratio_tendsto_atTop
#print axioms net_negative
#print axioms exists_net_zero
#print axioms exists_ratio


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_crossing_with_deficit : NodeMeta :=
  { decl := ``crossing_with_deficit,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: parameterized slab profile; SCOPE: post-lock CB-003F non-equilibrium crossing", "PROVENANCE: post-lock (CB-003F, sha256=7ccab21889e30d01)"],
    title := "CB-003F [post-lock] — Continuous profile families cross 99% stiffness cancellation with force deficit",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/WallRatio.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.WallRatio
