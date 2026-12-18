/-
Directional forward-hemisphere water occlusion, phase-resolved living nonpolar
contacts, joint HB/NP CliffordCLR Lyapunov descent, and late-recruitment bounds.

Extends `Tools/BackboneBinding.lean` and `Tools/PeptideWater.lean` with:
1. Unit-interval properties and exact integral `1/2` of the C² quintic switch `q(u)`.
2. Exact solid-angle means on `S²` (`t = cos θ ∈ [-1, 1]`): forward quintic `1/4`
   (`K = 1.5`), squared cone `1/3` (`K = 2`), and hemisphere quintic `1/2` (`K = 3`).
3. Exact burial equality `B(3/2, S_fwd) = B(6, S_iso)` under the explicit weighted-moment
   hypothesis `4 * S_fwd = S_iso`, plus front-sparse surface reduction and back-only zero.
4. Concavity inequality for 3-phase averaged burial (`(B(S₁)+B(S₂)+B(S₃))/3 ≤ B((S₁+S₂+S₃)/3)`),
   formalizing the finite-shell / rotating-tip qualification.
5. Nonnegativity and equilibrium vanishing of phase-resolved nonpolar CLR lag.
6. Simultaneous fixed-geometry discrete Lyapunov descent for coupled living backbone
   H-bond (`r = 6`) and phase-resolved nonpolar (`r = 6`) lattices with invariant cap `A(x)`.
7. Fixed-coupling geometry-difference identity showing exact quadratic-penalty cancellation
   across both HB and NP networks while preserving the equilibrium cap difference `A(x₂) - A(x₁)`.
8. Exact zero-alignment geometric decay `(2/3)^m` and maximal active growth `(7/6)^m`
   via `R0_lt_half`, certifying the late-recruitment ceiling for initially absent edges.

HONEST SCOPE:
- Exact real-number algebra, 1D angular integrals, and fixed-geometry scalar CLR dynamics.
- Does not claim real protein interiors are isotropic, floating-point convergence, or
  biological recovery of measured protein folds.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung2_Matter_3D.FourDimPachnerInvariantsAndCapitalAntiCollapse
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

set_option autoImplicit false
noncomputable section
namespace DirectionalShell

open Foundation Foundation.Bessel Foundation.Rung0 Set intervalIntegral
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
  (R0_lt_half)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential)

/-! ## Section 1: C² Quintic Switch & Exact Solid-Angle Angular Means -/

/-- LP099 C² quintic ramp `10u³ - 15u⁴ + 6u⁵`. -/
def quintic (u : ℝ) : ℝ := u ^ 3 * (10 + u * (-15 + 6 * u))

/-- Forward-hemisphere directional weight on `t = cos θ ∈ [-1, 1]`. -/
def forwardWeight (t : ℝ) : ℝ := if t ≤ 0 then 0 else quintic t

/-- Smooth squared-cone weight `((1 + t) / 2)²` on `t = cos θ ∈ [-1, 1]`. -/
def coneWeight (t : ℝ) : ℝ := ((1 + t) / 2) ^ 2

/-- Smooth full-hemisphere quintic weight on `t = cos θ ∈ [-1, 1]`. -/
def hemiWeight (t : ℝ) : ℝ := quintic ((1 + t) / 2)

theorem quintic_zero : quintic 0 = 0 := by
  unfold quintic; norm_num

theorem quintic_one : quintic 1 = 1 := by
  unfold quintic; norm_num

theorem quintic_complement (u : ℝ) : quintic u + quintic (1 - u) = 1 := by
  unfold quintic; ring

theorem quintic_mem_Icc {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) : quintic u ∈ Icc (0 : ℝ) 1 := by
  rcases hu with ⟨h0, h1⟩
  have h1u : 0 ≤ 1 - u := by linarith
  have hlo : 0 ≤ quintic u := by
    have hrewrite : quintic u = u ^ 3 * (1 + 3 * (1 - u) + 6 * (1 - u) ^ 2) := by
      unfold quintic; ring
    rw [hrewrite]
    positivity
  have hhi : quintic u ≤ 1 := by
    have hcomp := quintic_complement u
    have hother : 0 ≤ quintic (1 - u) := by
      have hrewrite : quintic (1 - u) = (1 - u) ^ 3 * (1 + 3 * u + 6 * u ^ 2) := by
        unfold quintic; ring
      rw [hrewrite]
      positivity
    linarith
  exact ⟨hlo, hhi⟩

theorem quintic_integral_unit : ∫ u in (0 : ℝ)..1, quintic u = 1 / 2 := by
  let F : ℝ → ℝ := fun u => (5 / 2) * u ^ 4 - 3 * u ^ 5 + u ^ 6
  have hderiv : ∀ u ∈ uIcc (0 : ℝ) 1, HasDerivAt F (quintic u) u := by
    intro u _
    have h1 : HasDerivAt F ((5 / 2) * (4 * u ^ 3) - 3 * (5 * u ^ 4) + 6 * u ^ 5) u := by
      dsimp [F]
      have ha : HasDerivAt (fun x : ℝ => (5 / 2 : ℝ) * x ^ 4) ((5 / 2) * (4 * u ^ 3)) u := by
        simpa [mul_assoc] using (hasDerivAt_pow 4 u).const_mul (5 / 2 : ℝ)
      have hb : HasDerivAt (fun x : ℝ => (3 : ℝ) * x ^ 5) (3 * (5 * u ^ 4)) u := by
        simpa [mul_assoc] using (hasDerivAt_pow 5 u).const_mul (3 : ℝ)
      have hc : HasDerivAt (fun x : ℝ => x ^ 6) (6 * u ^ 5) u := by
        simpa using hasDerivAt_pow 6 u
      exact (ha.sub hb).add hc
    convert h1 using 1
    unfold quintic; ring
  have hcont : Continuous quintic := by unfold quintic; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hcont.intervalIntegrable 0 1)]
  dsimp [F]; norm_num

/-- Exact solid-angle mean of the forward quintic on `S²`: `E[w_fwd] = 1/4` (`K_fwd = 6/4 = 3/2`). -/
theorem forward_angular_mean :
    (1 / 2 : ℝ) * ∫ t in (-1 : ℝ)..1, forwardWeight t = 1 / 4 := by
  have hcont : Continuous forwardWeight := by
    refine continuous_if_le continuous_id continuous_const continuous_const.continuousOn ?_ ?_
    · exact (by unfold quintic; fun_prop : Continuous quintic).continuousOn
    · intro x hx; rw [hx, quintic_zero]
  have hsplit : (∫ t in (-1 : ℝ)..1, forwardWeight t) =
      (∫ t in (-1 : ℝ)..0, forwardWeight t) + (∫ t in (0 : ℝ)..1, forwardWeight t) :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hcont.intervalIntegrable (-1) 0) (hcont.intervalIntegrable 0 1)).symm
  have hleft : ∫ t in (-1 : ℝ)..0, forwardWeight t = 0 := by
    have hcongr : EqOn forwardWeight (fun _ => (0 : ℝ)) (uIcc (-1 : ℝ) 0) := by
      intro t ht
      rw [uIcc_of_le (by norm_num : (-1 : ℝ) ≤ 0)] at ht
      simp [forwardWeight, ht.2]
    rw [intervalIntegral.integral_congr hcongr]
    simp
  have hright : ∫ t in (0 : ℝ)..1, forwardWeight t = 1 / 2 := by
    have hcongr : EqOn forwardWeight quintic (uIcc (0 : ℝ) 1) := by
      intro t ht
      rw [uIcc_of_le (by norm_num : (0 : ℝ) ≤ 1)] at ht
      rcases ht.1.eq_or_lt with rfl | hpos
      · simp [forwardWeight, quintic_zero]
      · simp [forwardWeight, not_le.mpr hpos]
    rw [intervalIntegral.integral_congr hcongr, quintic_integral_unit]
  rw [hsplit, hleft, hright]
  norm_num

/-- Exact solid-angle mean of the squared cone on `S²`: `E[w_cone] = 1/3` (`K_cone = 6/3 = 2`). -/
theorem cone_angular_mean :
    (1 / 2 : ℝ) * ∫ t in (-1 : ℝ)..1, coneWeight t = 1 / 3 := by
  let F : ℝ → ℝ := fun t => (1 + t) ^ 3 / 12
  have hderiv : ∀ t ∈ uIcc (-1 : ℝ) 1, HasDerivAt F (coneWeight t) t := by
    intro t _
    have h1 : HasDerivAt (fun x : ℝ => 1 + x) 1 t := by
      simpa using (hasDerivAt_id t).const_add (1 : ℝ)
    have h2 : HasDerivAt (fun x : ℝ => (1 + x) ^ 3 / 12) (3 * (1 + t) ^ 2 * 1 / 12) t :=
      ((h1.pow 3).div_const 12)
    convert h2 using 1
    unfold coneWeight; ring
  have hcont : Continuous coneWeight := by unfold coneWeight; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hcont.intervalIntegrable (-1) 1)]
  dsimp [F]; norm_num

/-- Exact solid-angle mean of the hemisphere quintic on `S²`: `E[w_hemi] = 1/2` (`K_hemi = 6/2 = 3`). -/
theorem hemi_angular_mean :
    (1 / 2 : ℝ) * ∫ t in (-1 : ℝ)..1, hemiWeight t = 1 / 2 := by
  have hcont : Continuous hemiWeight := by unfold hemiWeight quintic; fun_prop
  have hsym : ∀ t : ℝ, hemiWeight t + hemiWeight (-t) = 1 := by
    intro t
    unfold hemiWeight
    have harg : (1 + -t) / 2 = 1 - (1 + t) / 2 := by ring
    rw [harg, quintic_complement]
  have hneg : ∫ t in (-1 : ℝ)..1, hemiWeight (-t) = ∫ t in (-1 : ℝ)..1, hemiWeight t := by
    rw [intervalIntegral.integral_comp_neg]
    norm_num
  have hcont_neg : Continuous (fun t => hemiWeight (-t)) := hcont.comp continuous_neg
  have hsum : (∫ t in (-1 : ℝ)..1, hemiWeight t) + (∫ t in (-1 : ℝ)..1, hemiWeight (-t)) = 2 := by
    rw [← intervalIntegral.integral_add (hcont.intervalIntegrable (-1) 1)
          (hcont_neg.intervalIntegrable (-1) 1)]
    have hcongr : EqOn (fun t => hemiWeight t + hemiWeight (-t)) (fun _ => (1 : ℝ)) (uIcc (-1 : ℝ) 1) :=
      fun t _ => hsym t
    rw [intervalIntegral.integral_congr hcongr]
    simp; norm_num
  linarith

/-! ## Section 2: Exact Burial Invariance, Surface Reduction & Phase-Averaging Concavity -/

/-- Smooth saturation burial fraction `S / (K + S)`. -/
def burial (K S : ℝ) : ℝ := S / (K + S)

theorem burial_bounds {K S : ℝ} (hK : 0 < K) (hS : 0 ≤ S) :
    0 ≤ burial K S ∧ burial K S < 1 := by
  unfold burial
  refine ⟨by positivity, (div_lt_one (by linarith)).2 (by linarith)⟩

/-- Exact burial equality when a discrete or continuum shell satisfies the exact
weighted-moment identity `4 * S_fwd = S_iso`. -/
theorem burial_exact_invariance {S_fwd S_iso : ℝ} (hS : 0 ≤ S_iso) (hmom : 4 * S_fwd = S_iso) :
    burial (3 / 2) S_fwd = burial 6 S_iso := by
  have h1 : (3 / 2 : ℝ) + S_fwd ≠ 0 := by linarith
  have h2 : (6 : ℝ) + S_iso ≠ 0 := by linarith
  unfold burial
  rw [div_eq_div_iff h1 h2, ← hmom]
  ring

/-- A surface-facing polar group (`4 * S_fwd ≤ S_iso`) receives strictly lower or equal
burial penalty under forward-hemisphere occlusion than under the isotropic sphere. -/
theorem burial_fwd_le_iso_of_front_sparse {S_fwd S_iso : ℝ}
    (hSf : 0 ≤ S_fwd) (hsp : 4 * S_fwd ≤ S_iso) :
    burial (3 / 2) S_fwd ≤ burial 6 S_iso := by
  unfold burial
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem burial_fwd_lt_iso_of_front_sparse {S_fwd S_iso : ℝ}
    (hSf : 0 ≤ S_fwd) (hsp : 4 * S_fwd < S_iso) :
    burial (3 / 2) S_fwd < burial 6 S_iso := by
  unfold burial
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem burial_fwd_zero : burial (3 / 2) 0 = 0 := by
  unfold burial; norm_num

/-- Two-point concavity of `S ↦ S / (K + S)` on `[0, ∞)`. -/
theorem burial_concave_two {K S₁ S₂ : ℝ} (hK : 0 < K) (h1 : 0 ≤ S₁) (h2 : 0 ≤ S₂) :
    (burial K S₁ + burial K S₂) / 2 ≤ burial K ((S₁ + S₂) / 2) := by
  have hd1 : 0 < K + S₁ := by linarith
  have hd2 : 0 < K + S₂ := by linarith
  have hdm : 0 < K + (S₁ + S₂) / 2 := by linarith
  unfold burial
  have hdiff :
      ((S₁ + S₂) / 2) / (K + (S₁ + S₂) / 2) - (S₁ / (K + S₁) + S₂ / (K + S₂)) / 2 =
      K * (S₁ - S₂) ^ 2 / (2 * (K + S₁) * (K + S₂) * (2 * K + S₁ + S₂)) := by
    have hdm2 : 2 * K + S₁ + S₂ ≠ 0 := by linarith
    field_simp [hd1.ne', hd2.ne', hdm.ne', hdm2]
    ring
  have hnonneg :
      0 ≤ K * (S₁ - S₂) ^ 2 / (2 * (K + S₁) * (K + S₂) * (2 * K + S₁ + S₂)) := by
    have hdm2 : 0 < 2 * K + S₁ + S₂ := by linarith
    positivity
  linarith

/-- Three-phase Jensen concavity inequality for rotating side-chain `TIP` burial averaging. -/
theorem burial_phase3_avg_le {K S₁ S₂ S₃ : ℝ} (hK : 0 < K)
    (h1 : 0 ≤ S₁) (h2 : 0 ≤ S₂) (h3 : 0 ≤ S₃) :
    (burial K S₁ + burial K S₂ + burial K S₃) / 3 ≤ burial K ((S₁ + S₂ + S₃) / 3) := by
  set m := (S₁ + S₂ + S₃) / 3 with hm_def
  have hm : 0 ≤ m := by linarith
  have hdm : 0 < K + m := by linarith
  have tangent : ∀ S : ℝ, 0 ≤ S →
      burial K S ≤ burial K m + K / (K + m) ^ 2 * (S - m) := by
    intro S hS
    have hdS : 0 < K + S := by linarith
    unfold burial
    have hid :
        m / (K + m) + K / (K + m) ^ 2 * (S - m) - S / (K + S) =
        K * (S - m) ^ 2 / ((K + m) ^ 2 * (K + S)) := by
      field_simp [hdS.ne', hdm.ne']
      ring
    have hnn : 0 ≤ K * (S - m) ^ 2 / ((K + m) ^ 2 * (K + S)) := by positivity
    linarith
  have ht1 := tangent S₁ h1
  have ht2 := tangent S₂ h2
  have ht3 := tangent S₃ h3
  have hsum : (S₁ - m) + (S₂ - m) + (S₃ - m) = 0 := by rw [hm_def]; ring
  have hlin : K / (K + m) ^ 2 * (S₁ - m) + K / (K + m) ^ 2 * (S₂ - m) +
      K / (K + m) ^ 2 * (S₃ - m) = 0 := by
    rw [← mul_add, ← mul_add, hsum, mul_zero]
  linarith

/-! ## Section 3: Phase-Resolved Living Nonpolar + Backbone HB Descent & Geometry Identity -/

private theorem log_bounds {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) ∧
    Real.log (I0 b) - Real.log (I0 a) ≤ R0 b * (b - a) := by
  obtain ⟨x, hx, he⟩ := exists_hasDerivAt_eq_slope (fun k => Real.log (I0 k)) R0 hab
    (fun k _ => (hasDerivAt_log_I0 k).continuousAt.continuousWithinAt)
    (fun k _ => hasDerivAt_log_I0 k)
  have hx0 := ha.trans hx.1.le
  rw [← (eq_div_iff (sub_ne_zero.mpr hab.ne')).mp he]
  exact ⟨mul_le_mul_of_nonneg_right (R0_strictMonoOn ha hx0 hx.1).le (sub_nonneg.mpr hab.le),
    mul_le_mul_of_nonneg_right (R0_strictMonoOn hx0 (ha.trans hab.le) hx.2).le
      (sub_nonneg.mpr hab.le)⟩

theorem log_support {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) := by
  rcases lt_trichotomy a b with h | h | h
  · exact (log_bounds ha h).1
  · simp [h]
  · linarith only [(log_bounds hb h).2]

/-- Global minimizer of `edgeClrPotential 6 c` on `[0, ∞)`. -/
def Minimizer6 (c k : ℝ) : Prop :=
  0 ≤ k ∧ ∀ x : ℝ, 0 ≤ x → edgeClrPotential 6 c k ≤ edgeClrPotential 6 c x

/-- Weighted phase-resolved nonpolar CLR lag is nonnegative and vanishes at equilibrium. -/
theorem np_phase_lag_nonneg {σ : Type*} [Fintype σ]
    (w c K kStar : σ → ℝ) (hw : ∀ s, 0 ≤ w s)
    (hmin : ∀ s, Minimizer6 (c s) (kStar s)) (hK : ∀ s, 0 ≤ K s) :
    0 ≤ ∑ s, w s * (edgeClrPotential 6 (c s) (K s) - edgeClrPotential 6 (c s) (kStar s)) := by
  refine Finset.sum_nonneg fun s _ => ?_
  exact mul_nonneg (hw s) (sub_nonneg.mpr ((hmin s).2 (K s) (hK s)))

theorem np_phase_lag_zero_at_eq {σ : Type*} [Fintype σ]
    (w c kStar : σ → ℝ) :
    ∑ s, w s * (edgeClrPotential 6 (c s) (kStar s) - edgeClrPotential 6 (c s) (kStar s)) = 0 := by
  simp

/-- Unit-step (`η = 1`) CliffordCLR update at `r = 6`. -/
def step6 (c K : ℝ) : ℝ := K + alignedCliffordCLR_U1 1 6 c K

theorem step6_eq (c K : ℝ) : step6 c K = K + c * R0 K - K / 3 := by
  unfold step6 alignedCliffordCLR_U1
  rw [R_U1_eq_R0]
  ring

theorem step6_nonneg {c K : ℝ} (hc : 0 ≤ c) (hK : 0 ≤ K) : 0 ≤ step6 c K := by
  rw [step6_eq]
  have hR : 0 ≤ R0 K := by
    rcases hK.eq_or_lt with rfl | hpos
    · rw [R0_zero]
    · exact (div_pos (I1_pos K hpos) (I0_pos K)).le
  have hmul : 0 ≤ c * R0 K := mul_nonneg hc hR
  linarith

theorem step6_descent {c K : ℝ} (hc : 0 ≤ c) (hK : 0 ≤ K) :
    edgeClrPotential 6 c (step6 c K) + (5 / 6) * (step6 c K - K) ^ 2 ≤
      edgeClrPotential 6 c K := by
  have hnext := step6_nonneg hc hK
  have hlog := mul_le_mul_of_nonneg_left (log_support hK hnext) hc
  set Δ := step6 c K - K with hΔ_def
  have hstep : step6 c K = K + Δ := by linarith
  have hcR : c * R0 K = Δ + K / 3 := by
    have : Δ = c * R0 K - K / 3 := by rw [hΔ_def, step6_eq]; ring
    linarith
  unfold edgeClrPotential
  rw [hstep] at hlog ⊢
  have hbound : c * (Real.log (I0 (K + Δ)) - Real.log (I0 K)) ≥ (Δ + K / 3) * Δ := by
    have : c * (R0 K * (K + Δ - K)) = (c * R0 K) * Δ := by ring
    rw [hcR] at this
    linarith
  linarith

/-- Joint energy of living backbone H-bonds (`w = 22`), phase-resolved living nonpolar
contacts (`w_np`), and equilibrium saturation cap `capA`. -/
def jointHbNpEnergy {ε σ : Type*} [Fintype ε] [Fintype σ]
    (capA : ℝ) (c_hb K_hb : ε → ℝ) (w_np c_np K_np : σ → ℝ) : ℝ :=
  capA + 22 * (∑ e, edgeClrPotential 6 (c_hb e) (K_hb e)) +
    ∑ s, w_np s * edgeClrPotential 6 (c_np s) (K_np s)

/-- Simultaneous fixed-geometry discrete Lyapunov descent for both living backbone HB
and phase-resolved living nonpolar couplings, with equilibrium cap `capA` invariant. -/
theorem joint_hb_np_descent {ε σ : Type*} [Fintype ε] [Fintype σ]
    (capA : ℝ) (c_hb K_hb : ε → ℝ) (w_np c_np K_np : σ → ℝ)
    (hchb : ∀ e, 0 ≤ c_hb e) (hKhb : ∀ e, 0 ≤ K_hb e)
    (hwnp : ∀ s, 0 ≤ w_np s) (hcnp : ∀ s, 0 ≤ c_np s) (hKnp : ∀ s, 0 ≤ K_np s) :
    let K_hb' := fun e => step6 (c_hb e) (K_hb e)
    let K_np' := fun s => step6 (c_np s) (K_np s)
    jointHbNpEnergy capA c_hb K_hb' w_np c_np K_np' +
      (55 / 3) * (∑ e, (K_hb' e - K_hb e) ^ 2) +
      (5 / 6) * (∑ s, w_np s * (K_np' s - K_np s) ^ 2) ≤
      jointHbNpEnergy capA c_hb K_hb w_np c_np K_np := by
  dsimp only
  unfold jointHbNpEnergy
  have hhb :
      (∑ e, edgeClrPotential 6 (c_hb e) (step6 (c_hb e) (K_hb e))) +
        (5 / 6) * (∑ e, (step6 (c_hb e) (K_hb e) - K_hb e) ^ 2) ≤
      ∑ e, edgeClrPotential 6 (c_hb e) (K_hb e) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun e _ => step6_descent (hchb e) (hKhb e)
  have hnp :
      (∑ s, w_np s * edgeClrPotential 6 (c_np s) (step6 (c_np s) (K_np s))) +
        (5 / 6) * (∑ s, w_np s * (step6 (c_np s) (K_np s) - K_np s) ^ 2) ≤
      ∑ s, w_np s * edgeClrPotential 6 (c_np s) (K_np s) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun s _ => ?_
    rw [mul_left_comm (5 / 6 : ℝ) (w_np s), ← mul_add]
    exact mul_le_mul_of_nonneg_left (step6_descent (hcnp s) (hKnp s)) (hwnp s)
  linarith

/-- Fixed-coupling geometry-difference identity: both quadratic `K²/6` terms cancel
identically across geometry proposals, leaving only the cap change and linear `log I₀(K)` terms. -/
theorem hb_np_geometry_diff_identity {ε σ : Type*} [Fintype ε] [Fintype σ]
    (cap₁ cap₂ : ℝ) (c_hb₁ c_hb₂ K_hb : ε → ℝ) (w_np c_np₁ c_np₂ K_np : σ → ℝ) :
    jointHbNpEnergy cap₂ c_hb₂ K_hb w_np c_np₂ K_np -
      jointHbNpEnergy cap₁ c_hb₁ K_hb w_np c_np₁ K_np =
    (cap₂ - cap₁) -
      22 * (∑ e, (c_hb₂ e - c_hb₁ e) * Real.log (I0 (K_hb e))) -
      ∑ s, w_np s * (c_np₂ s - c_np₁ s) * Real.log (I0 (K_np s)) := by
  unfold jointHbNpEnergy edgeClrPotential
  have h1 :
      22 * (∑ e, (K_hb e ^ 2 / 6 - c_hb₂ e * Real.log (I0 (K_hb e)))) -
        22 * (∑ e, (K_hb e ^ 2 / 6 - c_hb₁ e * Real.log (I0 (K_hb e)))) =
      -(22 * (∑ e, (c_hb₂ e - c_hb₁ e) * Real.log (I0 (K_hb e)))) := by
    rw [← mul_sub, ← Finset.sum_sub_distrib, ← mul_neg, ← Finset.sum_neg_distrib]
    congr 1
    refine Finset.sum_congr rfl fun e _ => by ring
  have h2 :
      (∑ s, w_np s * (K_np s ^ 2 / 6 - c_np₂ s * Real.log (I0 (K_np s)))) -
        (∑ s, w_np s * (K_np s ^ 2 / 6 - c_np₁ s * Real.log (I0 (K_np s)))) =
      -(∑ s, w_np s * (c_np₂ s - c_np₁ s) * Real.log (I0 (K_np s))) := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun s _ => by ring
  linarith

/-! ## Section 4: Zero-Alignment Decay & Maximal Late-Recruitment Ceiling -/

theorem step6_zero (K : ℝ) : step6 0 K = (2 / 3) * K := by
  rw [step6_eq]; ring

theorem step6_iter_zero (m : ℕ) (K : ℝ) :
    (step6 0)^[m] K = (2 / 3 : ℝ) ^ m * K := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply', ih, step6_zero, pow_succ']
    ring

/-- Maximal single-step active amplification bound `step6 c K ≤ (7/6) K` via `R0 K < K/2`. -/
theorem step6_le_seven_sixths {c K : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hK : 0 ≤ K) :
    step6 c K ≤ (7 / 6) * K := by
  rw [step6_eq]
  rcases hK.eq_or_lt with rfl | hpos
  · rw [R0_zero]; ring_nf; exact le_rfl
  · have hR : R0 K < K / 2 := R0_lt_half hpos
    have hR0 : 0 ≤ R0 K := (div_pos (I1_pos K hpos) (I0_pos K)).le
    have hcR : c * R0 K ≤ K / 2 := by nlinarith
    linarith

theorem step6_iter_le_growth (m : ℕ) {c K : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hK : 0 ≤ K) :
    (step6 c)^[m] K ≤ (7 / 6 : ℝ) ^ m * K := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hnonneg : 0 ≤ (step6 c)^[m] K := by
      clear ih
      induction m with
      | zero => exact hK
      | succ k ihk =>
        rw [Function.iterate_succ_apply']
        exact step6_nonneg hc0 ihk
    rw [Function.iterate_succ_apply']
    have h1 := step6_le_seven_sixths hc0 hc1 hnonneg
    have h2 : (7 / 6 : ℝ) * (step6 c)^[m] K ≤ (7 / 6 : ℝ) * ((7 / 6 : ℝ) ^ m * K) :=
      mul_le_mul_of_nonneg_left ih (by norm_num)
    rw [pow_succ']
    linarith

/-- Combined late-recruitment ceiling: after `m_zero` idle sweeps followed by `m_act`
fully aligned sweeps (`c ≤ 1`), coupling cannot exceed `(7/6)^m_act · (2/3)^m_zero · K₀`. -/
theorem late_recruitment_bound (m_zero m_act : ℕ) {c K₀ : ℝ}
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hK0 : 0 ≤ K₀) :
    (step6 c)^[m_act] ((step6 0)^[m_zero] K₀) ≤
      (7 / 6 : ℝ) ^ m_act * ((2 / 3 : ℝ) ^ m_zero * K₀) := by
  rw [step6_iter_zero]
  exact step6_iter_le_growth m_act hc0 hc1 (by positivity)

#print axioms quintic_zero
#print axioms quintic_one
#print axioms quintic_complement
#print axioms quintic_mem_Icc
#print axioms quintic_integral_unit
#print axioms forward_angular_mean
#print axioms cone_angular_mean
#print axioms hemi_angular_mean
#print axioms burial_bounds
#print axioms burial_exact_invariance
#print axioms burial_fwd_le_iso_of_front_sparse
#print axioms burial_fwd_lt_iso_of_front_sparse
#print axioms burial_fwd_zero
#print axioms burial_concave_two
#print axioms burial_phase3_avg_le
#print axioms log_support
#print axioms np_phase_lag_nonneg
#print axioms np_phase_lag_zero_at_eq
#print axioms step6_eq
#print axioms step6_nonneg
#print axioms step6_descent
#print axioms joint_hb_np_descent
#print axioms hb_np_geometry_diff_identity
#print axioms step6_zero
#print axioms step6_iter_zero
#print axioms step6_le_seven_sixths
#print axioms step6_iter_le_growth
#print axioms late_recruitment_bound
end DirectionalShell
