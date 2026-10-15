/-
Rung 0 (substrate) — the KKT KERNEL of the CONSTRAINED unified functional:
1-D stationarity with COMPLEMENTARY SLACKNESS, plus its Gibbs instantiation.

THE PHYSICS (docs/UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md §4.1 — the remaining G1 item).
The constrained program (P) couples predictive energy to coherence NOT through a fixed-λ
scalarization `E_pred + λ·E_coh` but through a legality CONSTRAINT `g(K) ≤ 0` whose multiplier
μ is state-contingent. This file proves the finite, honest core of "λ is the legality
multiplier":

  at a local minimum K* of f on the feasible set {g ≤ 0} (f, g differentiable at K*, and the
  1-D constraint qualification `g(K*) = 0 → g'(K*) ≠ 0`), there EXISTS μ with
    μ ≥ 0,   μ·g(K*) = 0   (complementary slackness),   f'(K*) + μ·g'(K*) = 0.

  • INTERIOR (g(K*) < 0): the feasible set is a neighborhood of K*, Fermat gives f'(K*) = 0,
    and μ = 0 — the exp17 zero-correlation regime (corr(ΔI_H, ΔL_CE) = 0.095, p = 0.46),
    DERIVED: off the boundary the multiplier VANISHES, so accepted updates are pure objective
    descent and inject no coherence–loss coupling (UNIFIED doc §3.iv).
  • BOUNDARY (g(K*) = 0, so g'(K*) ≠ 0): the feasible side is one-sided; the positive-
    tangent-cone Fermat lemma gives the one-sided sign of f'(K*), and
    μ = −f'(K*)/g'(K*) ≥ 0 is the EXCHANGE RATE along the constraint surface — the old
    "λ knob", derived not set (UNIFIED doc §2.2).

GIBBS INSTANTIATION (`gibbs_kkt_stationarity` — the node that makes the kernel OURS): take
f := K ↦ ⟨L⟩_{β,u(K)}, the finite-ensemble Gibbs-averaged predictive loss (`gibbsMeanOf` of
FiniteTempEP.lean); its K-derivative is the score identity β·Cov_free(L, ∂_K u)
(`gibbsLossGrad_hasDerivAt` — LT-21 with task cost). Conclusion: at a constrained optimum of
the expected loss the legality multiplier exists, is ≥ 0, vanishes off the boundary
(complementary slackness = exp17's interior regime), and on the boundary balances the
score-identity gradient:  β·Cov_free(L, ∂_K u) + μ·g'(K*) = 0.

MATHLIB STATUS (checked 2026-07-03 against this toolchain's pinned mathlib): inequality-KKT is
ABSENT — `Mathlib/Analysis/Calculus/LagrangeMultipliers.lean:24` lists "Formalize
Karush-Kuhn-Tucker theorem" as an open TODO, and `Mathlib/Analysis/Calculus/LocalExtr/Basic.lean`
cites the KKT conditions as the *motivation* for its positive-tangent-cone Fermat lemmas
without proving them. The 1-D inequality-KKT below is therefore new and UPSTREAMABLE. The
boundary case is built on mathlib's `IsLocalMinOn.hasFDerivWithinAt_nonneg` +
`one_mem_posTangentConeAt_iff_frequently` / `mem_posTangentConeAt_of_frequently_mem`; the
feasible-direction membership is extracted from the slope characterization of the derivative
(`hasDerivAt_iff_tendsto_slope`).

HONEST SCOPE: 1-D (per-bond scalar K), ONE inequality constraint, differentiability at the
point — exactly the §4.1 kernel. Multi-constraint / multi-dimensional KKT (MFCQ) and the
primal-dual DYNAMICS (T-PD, UNIFIED doc §2.3) are carried physics, deliberately not proven
here.

HONEST STATUS: `proven` (both nodes kernel-certified, no sorry; axiom basis = blessed three).
Closes the remaining G1 item of UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md §6.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0
open Foundation.Meta
open Filter Set
open scoped Topology

/-- **KKT stationarity with complementary slackness — 1-D, one inequality constraint**
(UNIFIED_FUNCTIONAL_CONSTRAINED §4.1). At a local minimum `Kstar` of `f` on the feasible set
`{K | g K ≤ 0}`, with `f, g` differentiable at `Kstar` and the constraint qualification
`g Kstar = 0 → deriv g Kstar ≠ 0`, there is a multiplier `μ ≥ 0` with `μ·g(Kstar) = 0`
(complementary slackness) and `f'(Kstar) + μ·g'(Kstar) = 0` (stationarity).

Interior case (`g Kstar < 0`): the feasible set is a neighborhood, so mathlib's Fermat
(`IsLocalMin.deriv_eq_zero`) applies and `μ = 0`. Boundary case (`g Kstar = 0`): the sign of
`deriv g` selects the feasible side; the slope characterization of the derivative shows that
side lies in `{g ≤ 0}`, so `±1` is in the positive tangent cone and
`IsLocalMinOn.hasFDerivWithinAt_nonneg` gives the one-sided sign of `deriv f`; then
`μ := −f'/g' ≥ 0` balances. Absent from mathlib (checked 2026-07-03:
`LagrangeMultipliers.lean` TODO "Formalize Karush-Kuhn-Tucker theorem") — upstreamable. -/
theorem kkt_stationarity_1d (f g : ℝ → ℝ) (Kstar : ℝ)
    (hf : DifferentiableAt ℝ f Kstar) (hg : DifferentiableAt ℝ g Kstar)
    (hmin : IsLocalMinOn f {K | g K ≤ 0} Kstar) (hfeas : g Kstar ≤ 0)
    (hcq : g Kstar = 0 → deriv g Kstar ≠ 0) :
    ∃ μ : ℝ, 0 ≤ μ ∧ μ * g Kstar = 0 ∧ deriv f Kstar + μ * deriv g Kstar = 0 := by
  rcases hfeas.lt_or_eq with hlt | hK0
  · -- INTERIOR: {g ≤ 0} is a neighborhood of Kstar ⇒ Fermat ⇒ μ = 0 (exp17's regime).
    have hnhds : {K | g K ≤ 0} ∈ 𝓝 Kstar := by
      refine mem_of_superset (hg.continuousAt.preimage_mem_nhds (Iio_mem_nhds hlt))
        fun x hx => ?_
      have h5 : g x < 0 := hx
      exact le_of_lt h5
    have hloc : IsLocalMin f Kstar := hmin.isLocalMin hnhds
    exact ⟨0, le_rfl, by ring, by rw [hloc.deriv_eq_zero]; ring⟩
  · -- BOUNDARY: g Kstar = 0 ⇒ one-sided Fermat via the positive tangent cone.
    have hg' : deriv g Kstar ≠ 0 := hcq hK0
    -- f's derivative packaged as a within-derivative on the feasible set
    have hfd : HasFDerivWithinAt f
        (ContinuousLinearMap.smulRight (1 : ℝ →L[ℝ] ℝ) (deriv f Kstar))
        {K | g K ≤ 0} Kstar :=
      (hasDerivAt_iff_hasFDerivAt.mp hf.hasDerivAt).hasFDerivWithinAt
    -- the slope of g converges to deriv g on the punctured neighborhood
    have hslope : Tendsto (slope g Kstar) (𝓝[≠] Kstar) (𝓝 (deriv g Kstar)) :=
      hasDerivAt_iff_tendsto_slope.mp hg.hasDerivAt
    rcases lt_or_gt_of_ne hg' with hgneg | hgpos
    · -- deriv g < 0: the RIGHT side is feasible; direction +1 ⇒ deriv f ≥ 0 ⇒ μ = −f'/g' ≥ 0.
      have hev : ∀ᶠ x in 𝓝[>] Kstar, g x < 0 := by
        have h1 : ∀ᶠ x in 𝓝[>] Kstar, slope g Kstar x < 0 :=
          (hslope.mono_left (nhdsGT_le_nhdsNE Kstar)).eventually_lt_const hgneg
        filter_upwards [h1, self_mem_nhdsWithin] with x hx hxK
        rw [slope_def_field, hK0, sub_zero] at hx
        have hpos : (0 : ℝ) < x - Kstar := sub_pos.mpr hxK
        have h2 := mul_neg_of_neg_of_pos hx hpos
        rwa [div_mul_cancel₀ _ hpos.ne'] at h2
      have hcone : (1 : ℝ) ∈ posTangentConeAt {K | g K ≤ 0} Kstar := by
        rw [one_mem_posTangentConeAt_iff_frequently]
        exact (hev.mono fun x hx => le_of_lt hx).frequently
      have hf0 : 0 ≤ deriv f Kstar := by
        have h0 := hmin.hasFDerivWithinAt_nonneg hfd hcone
        simpa using h0
      refine ⟨-(deriv f Kstar / deriv g Kstar), ?_, by rw [hK0]; ring, by field_simp; ring⟩
      rw [neg_nonneg]
      exact div_nonpos_iff.mpr (Or.inl ⟨hf0, hgneg.le⟩)
    · -- deriv g > 0: the LEFT side is feasible; direction −1 ⇒ deriv f ≤ 0 ⇒ μ = −f'/g' ≥ 0.
      have hev : ∀ᶠ x in 𝓝[<] Kstar, g x < 0 := by
        have h1 : ∀ᶠ x in 𝓝[<] Kstar, 0 < slope g Kstar x :=
          (hslope.mono_left (nhdsLT_le_nhdsNE Kstar)).eventually_const_lt hgpos
        filter_upwards [h1, self_mem_nhdsWithin] with x hx hxK
        rw [slope_def_field, hK0, sub_zero] at hx
        have hneg : x - Kstar < 0 := sub_neg.mpr hxK
        have h2 := mul_neg_of_pos_of_neg hx hneg
        rwa [div_mul_cancel₀ _ hneg.ne] at h2
      have hcone : (-1 : ℝ) ∈ posTangentConeAt {K | g K ≤ 0} Kstar := by
        apply mem_posTangentConeAt_of_frequently_mem
        have htend : Tendsto (fun t : ℝ => Kstar + t • (-1 : ℝ)) (𝓝[>] 0) (𝓝[<] Kstar) := by
          rw [tendsto_nhdsWithin_iff]
          refine ⟨?_, ?_⟩
          · have hc : Continuous (fun t : ℝ => Kstar + t • (-1 : ℝ)) :=
              continuous_const.add (continuous_id.smul continuous_const)
            have h3 := (hc.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi (0 : ℝ)))
            simpa using h3
          · filter_upwards [self_mem_nhdsWithin] with t ht
            have h4 : (0 : ℝ) < t := ht
            simp only [smul_eq_mul, mul_neg_one, mem_Iio]
            linarith
        exact (htend.eventually (hev.mono fun x hx => le_of_lt hx)).frequently
      have hf0 : deriv f Kstar ≤ 0 := by
        have h0 := hmin.hasFDerivWithinAt_nonneg hfd hcone
        simp only [ContinuousLinearMap.smulRight_apply, ContinuousLinearMap.one_apply,
          smul_eq_mul, neg_mul, one_mul] at h0
        linarith
      refine ⟨-(deriv f Kstar / deriv g Kstar), ?_, by rw [hK0]; ring, by field_simp; ring⟩
      rw [neg_nonneg]
      exact div_nonpos_iff.mpr (Or.inr ⟨hf0, hgpos.le⟩)

/-- **Constrained-Gibbs KKT stationarity — the legality multiplier, derived**
(UNIFIED_FUNCTIONAL_CONSTRAINED §4.1, the Gibbs instantiation). At a constrained local optimum
`Kstar` of the finite-ensemble Gibbs-averaged predictive loss `K ↦ ⟨L⟩_{β,u(K)}` subject to the
legality constraint `g ≤ 0`, there exists a multiplier `μ` with:

  • `μ ≥ 0` (dual feasibility);
  • `μ·g(Kstar) = 0` (COMPLEMENTARY SLACKNESS — off the boundary the multiplier VANISHES:
    the exp17 zero-correlation interior regime, derived not observed-and-shrugged-at);
  • `β·Cov_free(L, ∂_K u) + μ·deriv g Kstar = 0` (stationarity — on the boundary the
    multiplier is the exchange rate balancing the score-identity gradient
    `∂_K ⟨L⟩ = β·Cov_free(L, ∂_K u)` of `gibbsLossGrad_hasDerivAt`).

This is the finite, honest core of "λ is the legality multiplier": the old scalarization knob
exists only as the state-contingent KKT multiplier of the constraint form. Differentiability
of the objective is supplied by the EP/Hellmann–Feynman machinery (`gibbsLossGrad_hasDerivAt`,
FiniteTempEP.lean); the KKT skeleton by `kkt_stationarity_1d`. -/
theorem gibbs_kkt_stationarity {ι : Type*} [Fintype ι] [Nonempty ι]
    (β : ℝ) (u : ℝ → ι → ℝ) (u' : ι → ℝ) (L : ι → ℝ) (g : ℝ → ℝ) (Kstar : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) Kstar)
    (hg : DifferentiableAt ℝ g Kstar)
    (hmin : IsLocalMinOn (fun K => gibbsMeanOf β (u K) L) {K | g K ≤ 0} Kstar)
    (hfeas : g Kstar ≤ 0) (hcq : g Kstar = 0 → deriv g Kstar ≠ 0) :
    ∃ μ : ℝ, 0 ≤ μ ∧ μ * g Kstar = 0 ∧
      β * gibbsCov β (u Kstar) L u' + μ * deriv g Kstar = 0 := by
  have hf' : HasDerivAt (fun K => gibbsMeanOf β (u K) L)
      (β * gibbsCov β (u Kstar) L u') Kstar :=
    gibbsLossGrad_hasDerivAt β u u' L Kstar hu
  obtain ⟨μ, hμ0, hslack, hstat⟩ :=
    kkt_stationarity_1d (fun K => gibbsMeanOf β (u K) L) g Kstar
      hf'.differentiableAt hg hmin hfeas hcq
  refine ⟨μ, hμ0, hslack, ?_⟩
  rwa [hf'.deriv] at hstat

/-! ### Node records (constrained-functional KKT kernel; Rung 0) -/

/-- The general 1-D KKT kernel: multiplier exists, ≥ 0, complementary-slack, stationary. -/
def node_kkt_stationarity_1d : NodeMeta :=
  { decl := ``kkt_stationarity_1d, rung := 0, kind := .proven, root := .mathematics,
    title := "1-D KKT stationarity with complementary slackness (one inequality constraint, CQ = nonvanishing constraint derivative on the boundary) — absent from mathlib (checked 2026-07-03: LagrangeMultipliers.lean TODO), upstreamable",
    paper := "foundation/docs/UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md §4.1 (G1); boundary case via mathlib posTangentConeAt Fermat lemmas" }

/-- The Gibbs instantiation: the legality multiplier of the constrained unified functional. -/
def node_gibbs_kkt_stationarity : NodeMeta :=
  { decl := ``gibbs_kkt_stationarity, rung := 0, kind := .proven, root := .mathematics,
    title := "constrained-Gibbs KKT: legality multiplier exists, ≥0, complementary-slack (μ=0 interior = exp17 regime), balances β·Cov(L,∂_K u) on the boundary — UNIFIED §4.1 kernel",
    paper := "foundation/docs/UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md §2.2/§4.1; objective derivative = gibbsLossGrad_hasDerivAt (FiniteTempEP.lean, LT-21 score identity with task cost)" }

end Foundation.Rung0
