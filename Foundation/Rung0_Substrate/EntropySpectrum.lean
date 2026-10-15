/-
Rung 0 (substrate) — LT-57 (Entropy-Spectrum Correspondence), Bessel-identity CORE, riding the
kernel-certified `I0/I1/R0` tree of `Bessel.lean` / `BesselDeriv.lean`. This is the honest,
kernel-provable kernel of corpus
`papers/current/lattice_theory/canon/v4_2026-02-14/57_entropy_spectrum_correspondence_theorem.md`:
LT-57's dictionary translates thermodynamic observables into quantum-spectral ones on the SAME
Gibbs object, and its Lean-able identities are exactly Bessel identities in `I₀, I₁, R₀ = I₁/I₀`.

MIGRATED HERE (all `.proven`, kernel-certified, no sorry):
  • `I1_pos`                  — `I₁(K) > 0` for `K > 0` (π−θ reflection; the one genuinely new
                                analytic fact this file adds — everything downstream needs it).
  • `massGap_eq_neg_log_R0`   — **Theorem 3.1, the central identity `m = −log C`**: the mass gap
                                `m = log(λ₀/λ₁) = log(I₀/I₁)` IS minus-log-coherence `C = R₀`.
  • `R0_eq_exp_neg_massGap`   — **Corollary 3.2**: `C = e^{−m}` (coherence is the exponentially
                                damped gap).
  • `susceptibility_eq`       — **Theorem 3.5**: `χ = dC/dβ = 1 − C² − C/β`. This RIDES the
                                existing `hasDerivAt_R0` (BesselDeriv.lean) verbatim; the node
                                exists to make the LT-57 ↔ N-R0-DERIV correspondence explicit.
  • `zpe_hasDerivAt`          — **Theorem 3.3, differential form**: `d/dβ ZPE = 1 − C` (the
                                coherence deficit), with `ZPE(β) = β − log I₀(β)`.
  • `zpe_eq_integral`         — **Theorem 3.3 proper (integral form)**: `ZPE(β) = ∫₀^β (1 − C)`
                                — zero-point energy accumulates the coherence deficit (FTC-2,
                                needing `Continuous R0`, itself proven here via differentiation
                                under the integral at K = 0).

CARRIED PHYSICS (named, NOT migrated — these live in the corpus, not in this kernel file):
  • Theorem 4.1's spectral-ratio recursion — needed the general modified Bessel `Iₙ` family
    (PROMOTED carried→proven: see `BesselFamily.lean`, `spectralRatio_recurrence`);
  • Theorems 3.6 / 4.2 and Corollary 4.3, the full entropy↔spectrum BIJECTION — needs LT-18's
    continuum `f(C)` plus inverse-function machinery;
  • Theorem 5.1's Third-Law limit equivalences — asymptotic analysis, open;
  • the LT-53 transfer-matrix interpretation (`λₙ = 2π·Iₙ(K)`) is carried context: here `massGap`
    and `zpe` are DEFINED in their Bessel forms, which is what the transfer matrix delivers;
  • corpus §6 itself marks general graphs / d ≥ 2 / the frame sector / the interacting theory as
    NOT DERIVED — none of that is claimed here.

Cite corpus `57_entropy_spectrum_correspondence_theorem.md` (with LT-53 for the transfer-matrix
origin of `massGap`/`zpe` and LT-18 for the thermodynamic side of the dictionary).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Filter Topology Foundation.Meta

/-! ### `I₁ > 0` on `K > 0` — the supporting analytic fact -/

/-- **`I₁(K) > 0` for `K > 0`** (π−θ reflection). Folding `[π/2, π]` back onto `[0, π/2]` via
`θ = π − u` gives `π·I₁(K) = ∫₀^{π/2} (e^{K cos u} − e^{−K cos u})·cos u du`, whose integrand is
continuous and strictly positive on the open interval `(0, π/2)`. -/
theorem I1_pos (K : ℝ) (hK : 0 < K) : 0 < I1 K := by
  have hc1 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ := by fun_prop
  have hc2 : Continuous fun u => Real.exp (-(K * Real.cos u)) * (-Real.cos u) := by fun_prop
  have hc3 : Continuous fun u =>
      (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) * Real.cos u := by fun_prop
  -- Split the integral at π/2.
  have hsplit : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ)
      = (∫ θ in (0:ℝ)..(π/2), Real.exp (K * Real.cos θ) * Real.cos θ)
        + ∫ θ in (π/2:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hc1.intervalIntegrable _ _) (hc1.intervalIntegrable _ _)).symm
  -- Reflect the upper piece: θ = π − u, cos(π − u) = −cos u.
  have hupper : (∫ θ in (π/2:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ)
      = ∫ u in (0:ℝ)..(π/2), Real.exp (-(K * Real.cos u)) * (-Real.cos u) := by
    have h := intervalIntegral.integral_comp_sub_left (a := (0:ℝ)) (b := π/2)
      (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ) π
    rw [show π - π/2 = π/2 by ring, sub_zero] at h
    rw [← h]
    exact intervalIntegral.integral_congr fun u _ => by
      simp only [Real.cos_pi_sub, mul_neg]
  -- Recombine into one integral of the positive difference.
  have hadd : (∫ θ in (0:ℝ)..(π/2), Real.exp (K * Real.cos θ) * Real.cos θ)
      + (∫ u in (0:ℝ)..(π/2), Real.exp (-(K * Real.cos u)) * (-Real.cos u))
      = ∫ u in (0:ℝ)..(π/2),
          (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) * Real.cos u := by
    rw [← intervalIntegral.integral_add (hc1.intervalIntegrable _ _) (hc2.intervalIntegrable _ _)]
    exact intervalIntegral.integral_congr fun u _ => by ring
  have htotal : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ)
      = ∫ u in (0:ℝ)..(π/2),
          (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) * Real.cos u := by
    rw [hsplit, hupper]; exact hadd
  -- The folded integrand is strictly positive on (0, π/2).
  have hposint : 0 < ∫ u in (0:ℝ)..(π/2),
      (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) * Real.cos u := by
    refine intervalIntegral.intervalIntegral_pos_of_pos_on
      (hc3.intervalIntegrable _ _) (fun u hu => ?_) (by positivity)
    have hcos : 0 < Real.cos u :=
      Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos, hu.1], hu.2⟩
    have hlt : -(K * Real.cos u) < K * Real.cos u := by nlinarith
    exact mul_pos (sub_pos.mpr (Real.exp_lt_exp.mpr hlt)) hcos
  unfold I1
  rw [htotal]
  exact mul_pos (by positivity) hposint

/-! ### The mass gap `m = log(I₀/I₁)` and the central identity `m = −log C` -/

/-- LT-53's mass gap `m = log(λ₀/λ₁)`, in its Bessel form `m(K) = log(I₀(K)/I₁(K))` (the transfer
matrix delivers `λₙ = 2π·Iₙ(K)`, so the `2π` cancels in the ratio — carried context). -/
noncomputable def massGap (K : ℝ) : ℝ := Real.log (I0 K / I1 K)

/-- **LT-57 Theorem 3.1 (the central identity): `m = −log C`.** The spectral mass gap IS
minus-log-coherence, with `C = R₀ = I₁/I₀` the von Mises order parameter. -/
theorem massGap_eq_neg_log_R0 (K : ℝ) (hK : 0 < K) : massGap K = -Real.log (R0 K) := by
  have hI0 : I0 K ≠ 0 := (I0_pos K).ne'
  have hI1 : I1 K ≠ 0 := (I1_pos K hK).ne'
  unfold massGap R0
  rw [Real.log_div hI0 hI1, Real.log_div hI1 hI0]
  ring

/-- **LT-57 Corollary 3.2: `C = e^{−m}`.** Coherence is the exponentially damped mass gap —
the inverse reading of Theorem 3.1. -/
theorem R0_eq_exp_neg_massGap (K : ℝ) (hK : 0 < K) : R0 K = Real.exp (-(massGap K)) := by
  have hR0 : 0 < R0 K := div_pos (I1_pos K hK) (I0_pos K)
  rw [massGap_eq_neg_log_R0 K hK, neg_neg, Real.exp_log hR0]

/-! ### Susceptibility (Theorem 3.5) — the existing `hasDerivAt_R0`, correspondence made explicit -/

/-- **LT-57 Theorem 3.5: `χ = dC/dβ = 1 − C² − C/β`.** This is EXACTLY the kernel-certified
`hasDerivAt_R0` of `BesselDeriv.lean`; the theorem exists to make the LT-57 ↔ existing-node
correspondence explicit in the registry. -/
theorem susceptibility_eq (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt R0 (1 - R0 K ^ 2 - R0 K / K) K :=
  hasDerivAt_R0 K hK

/-! ### Zero-point energy `ZPE(β) = β − log I₀(β)` and Theorem 3.3 -/

/-- LT-53's zero-point energy, Bessel form: `ZPE(β) = β − log I₀(β)` (from `E₀ = −log λ₀` shifted
by the classical ground energy — carried context; here it is DEFINED in this closed form). -/
noncomputable def zpe (β : ℝ) : ℝ := β - Real.log (I0 β)

/-- **LT-57 Theorem 3.3, differential form: `d/dβ ZPE = 1 − C`** — the derivative of the
zero-point energy is the coherence DEFICIT. Rides `hasDerivAt_log_I0`. -/
theorem zpe_hasDerivAt (β : ℝ) : HasDerivAt zpe (1 - R0 β) β := by
  show HasDerivAt (fun b => b - Real.log (I0 b)) (1 - R0 β) β
  exact (hasDerivAt_id' (x := β)).sub (hasDerivAt_log_I0 β)

/-- `I₀(0) = 1`: the von Mises normalizer at zero coupling (integrand ≡ 1, `(1/π)·π = 1`). -/
theorem I0_zero : I0 0 = 1 := by
  unfold I0
  simp only [zero_mul, Real.exp_zero, intervalIntegral.integral_const, smul_eq_mul,
    sub_zero, mul_one]
  exact one_div_mul_cancel Real.pi_ne_zero

/-- `ZPE(0) = 0`: no coupling, no zero-point energy (from `I₀(0) = 1`). -/
theorem zpe_zero : zpe 0 = 0 := by
  unfold zpe
  rw [I0_zero, Real.log_one, sub_zero]

/-- Differentiate `I₁` under the integral at EVERY `K` (verbatim adaptation of the private lemma
in `BesselDeriv.lean` — the dominated-convergence argument needs no `K ≠ 0`; only the IBP step of
`hasDerivAt_I1` does). Needed here to get `I₁` (hence `R₀`) continuous THROUGH `K = 0`. -/
private theorem hasDerivAt_I1_integral (K : ℝ) :
    HasDerivAt (fun x => ∫ θ in (0:ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ)
      (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) K := by
  have cF : ∀ x : ℝ, Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ := fun x => by
    fun_prop
  have hF_meas : ∀ᶠ x in 𝓝 K,
      AEStronglyMeasurable (fun θ => Real.exp (x * Real.cos θ) * Real.cos θ)
        (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    Filter.Eventually.of_forall fun x => (cF x).aestronglyMeasurable
  have hF_int : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ) volume 0 π :=
    (cF K).intervalIntegrable _ _
  have hF'_meas : AEStronglyMeasurable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2)
      (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2).aestronglyMeasurable
  have h_bound : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      ‖Real.exp (x * Real.cos θ) * Real.cos θ ^ 2‖ ≤ Real.exp (|K| + 1) := by
    refine ae_of_all _ fun θ _ x hx => ?_
    have hb : |x - K| < 1 := by have h := hx; rw [Metric.mem_ball, Real.dist_eq] at h; exact h
    have hxK : |x| ≤ |K| + 1 := by
      have h1 : |x| - |K| ≤ |x - K| := abs_sub_abs_le_abs_sub x K
      linarith
    have hxcos : x * Real.cos θ ≤ |K| + 1 := by
      have h2 : x * Real.cos θ ≤ |x| := by
        calc x * Real.cos θ ≤ |x * Real.cos θ| := le_abs_self _
          _ = |x| * |Real.cos θ| := abs_mul _ _
          _ ≤ |x| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (abs_nonneg _)
          _ = |x| := mul_one _
      linarith
    have hc2 : Real.cos θ ^ 2 ≤ 1 := by nlinarith [Real.neg_one_le_cos θ, Real.cos_le_one θ]
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_nonneg (sq_nonneg _)]
    calc Real.exp (x * Real.cos θ) * Real.cos θ ^ 2
        ≤ Real.exp (x * Real.cos θ) * 1 :=
          mul_le_mul_of_nonneg_left hc2 (le_of_lt (Real.exp_pos _))
      _ = Real.exp (x * Real.cos θ) := mul_one _
      _ ≤ Real.exp (|K| + 1) := Real.exp_le_exp.mpr hxcos
  have h_diff : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      HasDerivAt (fun x => Real.exp (x * Real.cos θ) * Real.cos θ)
        (Real.exp (x * Real.cos θ) * Real.cos θ ^ 2) x := by
    refine ae_of_all _ fun θ _ x _ => ?_
    simpa only [one_mul, id_eq, pow_two, mul_assoc] using
      ((((hasDerivAt_id x).mul_const (Real.cos θ)).exp).mul_const (Real.cos θ))
  have key := intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun x θ => Real.exp (x * Real.cos θ) * Real.cos θ)
    (F' := fun x θ => Real.exp (x * Real.cos θ) * Real.cos θ ^ 2)
    (bound := fun _ => Real.exp (|K| + 1)) (a := 0) (b := π) (x₀ := K) (s := Metric.ball K 1)
    (Metric.ball_mem_nhds K one_pos) hF_meas hF_int hF'_meas h_bound
    _root_.intervalIntegrable_const h_diff
  exact key.2

/-- `I₁` is continuous (differentiable at every `K`, including `K = 0`, by differentiation under
the integral). -/
theorem continuous_I1 : Continuous I1 := by
  have hdiff : Differentiable ℝ I1 := fun K => by
    have h := (hasDerivAt_I1_integral K).const_mul (1 / π)
    exact h.differentiableAt
  exact hdiff.continuous

/-- `R₀ = I₁/I₀` is continuous (both continuous, `I₀ > 0` everywhere). -/
theorem continuous_R0 : Continuous R0 := by
  have hI0diff : Differentiable ℝ I0 := fun K => (hasDerivAt_I0 K).differentiableAt
  exact continuous_I1.div hI0diff.continuous fun K => (I0_pos K).ne'

/-- **LT-57 Theorem 3.3 (integral form): `ZPE(β) = ∫₀^β (1 − C)`** — the zero-point energy
ACCUMULATES the coherence deficit `1 − R₀` from zero coupling up to `β`. FTC-2 on
`zpe_hasDerivAt`, anchored at `zpe 0 = 0`, with integrability from `continuous_R0`. -/
theorem zpe_eq_integral (β : ℝ) (hβ : 0 ≤ β) :
    zpe β = ∫ t in (0:ℝ)..β, (1 - R0 t) := by
  have hcont : ContinuousOn zpe (Set.Icc 0 β) := fun t _ =>
    (zpe_hasDerivAt t).differentiableAt.continuousAt.continuousWithinAt
  have hderiv : ∀ t ∈ Set.Ioo (0:ℝ) β, HasDerivAt zpe (1 - R0 t) t := fun t _ =>
    zpe_hasDerivAt t
  have hint : IntervalIntegrable (fun t => 1 - R0 t) volume 0 β :=
    (continuous_const.sub continuous_R0).intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hβ hcont hderiv hint, zpe_zero,
    sub_zero]

/-! ### Node records (LT-57 Entropy-Spectrum Correspondence, Bessel core; Rung 0) -/

/-- Supporting analytic fact: `I₁ > 0` on `K > 0`. -/
def node_I1_pos : NodeMeta :=
  { decl := ``I1_pos, rung := 0, kind := .proven, root := .mathematics,
    title := "I₁(K) > 0 for K > 0 (π−θ reflection: π·I₁ = ∫₀^{π/2}(e^{K cos u} − e^{−K cos u})cos u > 0) — supporting fact for LT-57's dictionary",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md (supporting; Bessel positivity)" }

/-- LT-57 Theorem 3.1 — the central identity. -/
def node_massGap_eq_neg_log_R0 : NodeMeta :=
  { decl := ``massGap_eq_neg_log_R0, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-57 Thm 3.1 (central identity): mass gap m = −log C — the gap IS minus-log-coherence (m = log(I₀/I₁), C = R₀ = I₁/I₀)",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md Thm 3.1 (LT-53 transfer matrix λₙ = 2πIₙ is carried context)" }

/-- LT-57 Corollary 3.2 — coherence is the exponentially damped gap. -/
def node_R0_eq_exp_neg_massGap : NodeMeta :=
  { decl := ``R0_eq_exp_neg_massGap, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-57 Cor 3.2: C = e^{−m} — coherence is the exponentially damped mass gap (inverse of Thm 3.1)",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md Cor 3.2" }

/-- LT-57 Theorem 3.5 — susceptibility; rides the existing `hasDerivAt_R0`. -/
def node_susceptibility_eq : NodeMeta :=
  { decl := ``susceptibility_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-57 Thm 3.5: susceptibility χ = dC/dβ = 1 − C² − C/β — rides the kernel-certified hasDerivAt_R0 (BesselDeriv); correspondence made explicit",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md Thm 3.5" }

/-- LT-57 Theorem 3.3 — zero-point energy accumulates the coherence deficit. -/
def node_zpe_integral : NodeMeta :=
  { decl := ``zpe_eq_integral, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-57 Thm 3.3: ZPE = ∫₀^β (1−C) — zero-point energy accumulates the coherence deficit (differential form d/dβ ZPE = 1 − C also proven, zpe_hasDerivAt)",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md Thm 3.3; Thm 4.1 recursion PROMOTED (BesselFamily.lean, spectralRatio_recurrence); Thm 3.6+4.2+Cor 4.3 bijection / Thm 5.1 Third-Law limits are carried physics, not migrated" }

end Foundation.Bessel
