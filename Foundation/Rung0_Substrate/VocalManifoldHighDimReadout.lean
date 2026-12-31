/-
Rung 0 (substrate) — HIGH-DIMENSIONAL VOCAL MANIFOLD RANK CEILING, NYSTRÖM TAIL AMPLIFICATION,
RADIAL-CONE RECOVERY, LOCAL BARYCENTRIC READOUT, AND CONE-INVARIANT LIVING `CliffordCLR`.

Companion Lean 4 formalization for Phase 1C (`D ∈ {256, 512, 1024, 2048}` full-rank ZeroNN
`LivingPlatonicManifold` scaling + radial/local-neighborhood pure-geometry readout controls).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Positive-Spectrum Rank Ceiling & Nyström Tail-Mode Amplification Law
   (`positive_spectrum_rank_ceiling_and_tail_amplification`, `root := .mathematics`):**
   - For any truncated `D`-mode spectrum drawn injectively from an `N`-anchor symmetric coupling
     graph, the number of active positive modes is bounded above by `min D (activeModeCount fullLam)`:
     reaching full rank at `D = 2048` strictly requires scaling the anchor atlas so at least `D`
     strictly positive eigenvalues exist.
   - Exact out-of-sample Nyström resolvent inversion condition:
       `resOpWeight τ η λ_top < resOpWeight τ η λ_tail ↔ (λ_tail + η)√(τ - λ_tail) < (λ_top + η)√(τ - λ_top)`.
     In particular, whenever `2(λ_tail + η) < λ_top + η` and `τ - λ_tail ≤ 4(τ - λ_top)`,
     the out-of-sample resolvent operator strictly amplifies the weak tail mode above the dominant
     mode (formalizing the high-`D` `IsotropySNRTradeoff` risk).
   - Exact heat-kernel vs. resolvent relative tail damping biconditional:
       `heatOpWeight(λ_tail)/heatOpWeight(λ_top) < resOpWeight(λ_tail)/resOpWeight(λ_top) ↔ exp(β λ_tail / 2)√(τ - λ_tail) < exp(β λ_top / 2)√(τ - λ_top)`.

2. **Unit-Sphere Radial Erasure Obstruction & Riemannian Cone Recovery
   (`radial_erasure_obstruction_and_cone_recovery`, `root := .mathematics`):**
   - Unit-sphere projection `x ↦ ‖x‖⁻¹ • x` collapses any two collinear vocal states `x` and `α • x`
     (`α > 0`) to the identical point on `S^{D-1}`.
   - Consequently, ANY sphere-only decoder `f` (linear or nonlinear) incurs an irreducible minimax
     reconstruction floor `(|α - 1| * ‖x‖) / 2 ≤ max ‖f(u(x)) - x‖ ‖f(u(α•x)) - α•x‖`.
   - Retaining the radial cone coordinate `(‖x‖, ‖x‖⁻¹ • x)` recovers `x` identically with zero error.

3. **Local Barycentric Manifold Readout Exactness & Global-Linear Curvature Obstruction
   (`local_manifold_readout_exactness_and_curvature_obstruction`, `root := .mathematics`):**
   - Any nonnegative normalized local kernel readout `∑ a, w a • y a` (`∑ w a = 1`) is exactly
     shift-equivariant, reproduces any anchor identically when concentrated on it, and satisfies
     the local radius bound `‖∑ a, w a • y a - y*‖ ≤ ε` whenever every active neighbor lies within
     distance `ε` of `y*` — shrinking with anchor density with zero global flat-ruler floor.
   - Conversely, on any antipodal/even vocal symmetry (`y(z₀) = y(-z₀) = y_sym ≠ 0`), EVERY global
     linear map `L : E →ₗ[ℝ] Y` incurs an irreducible curvature floor `‖y_sym‖ ≤ max ‖L z₀ - y_sym‖ ‖L (-z₀) - y_sym‖`,
     while local barycentric readout achieves exact zero error at both points.

4. **High-Dimensional Vocal Cone Living `CliffordCLR` Invariance
   (`high_dim_cone_living_clifford_clr_invariance`, `root := .rooted`):**
   - Augmenting any `D`-dimensional sphere trajectory (`D = 2048`, etc.) with arbitrary positive
     radial amplitudes `r₁, r₂ > 0` and orthogonal frame rotations `Q ∈ O(D)` leaves directional
     alignment, BOTH `U(1)` and `SU(2)` living `CliffordCLR` drifts, the Spine specialization
     `Spine.clr`, the exact activation threshold `4 < c * r`, autonomous boundary release, and
     interior-vs-boundary self-softening (`K_bdry < K_in`) 100% invariant.

HARD BOUNDARY (do not round up):
- Proves exact deterministic spectral-rank bounds, Nyström tail-weight ratios, radial erasure and
  cone recovery identities, local barycentric locality bounds, global-linear curvature obstruction,
  and single-bond cone/rotation-invariant `CliffordCLR` ODE laws.
- Out-of-sample generalization error across `D ∈ {256, 512, 1024, 2048}`, empirical tail-noise
  turnover, and human perceptual quality remain empirical measurements.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CoupledVocalManifoldBridge
import Foundation.Rung0_Substrate.VocalManifoldDimensionScaling
import Foundation.Rung0_Substrate.SharedResonance

open scoped BigOperators RealInnerProductSpace Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.VocalManifoldHighDimReadout

open Foundation.Rung0.CoupledVocalManifoldBridge
open Foundation.Rung0.VocalManifoldDimensionScaling
open Foundation.Rung0.SharedResonance

noncomputable section

/-! ## Section 1: Positive-Spectrum Rank Ceiling & Nyström Tail-Mode Amplification -/

/-- Count of strictly positive eigenvalues in a finite spectrum. -/
def activeModeCount {n : ℕ} (lam : Fin n → ℝ) : ℕ :=
  (Finset.univ.filter fun i : Fin n => 0 < lam i).card

/-- Out-of-sample Burg Resolvent Nyström operator weight `((λ + η) √(τ - λ))⁻¹` on `λ > 0`. -/
def resOpWeight (τ η lam : ℝ) : ℝ :=
  if 0 < lam then ((lam + η) * Real.sqrt (τ - lam))⁻¹ else 0

/-- Out-of-sample Graph Heat Kernel Nyström operator weight `exp(β λ / 2) / (λ + η)` on `λ > 0`. -/
def heatOpWeight (β η lam : ℝ) : ℝ :=
  if 0 < lam then Real.exp (β * lam / 2) / (lam + η) else 0

/-- **Positive-Spectrum Rank Ceiling & Nyström Tail-Mode Amplification Law:**
1. Truncating `D` modes injectively from an `N`-anchor graph spectrum yields at most
   `min D (activeModeCount fullLam)` active positive axes (so full rank at `D = 2048` strictly
   requires `≥ 2048` positive anchor-graph eigenvalues).
2. For `0 < λ_tail < λ_top < τ` and `η > 0`, the out-of-sample resolvent operator weight is
   strictly larger on the weak tail mode than on the dominant mode iff
   `(λ_tail + η) √(τ - λ_tail) < (λ_top + η) √(τ - λ_top)` — and this strictly occurs whenever
   `2(λ_tail + η) < λ_top + η` and `τ - λ_tail ≤ 4(τ - λ_top)`.
3. The heat-kernel operator damps the tail relative to the resolvent iff
   `exp(β λ_tail / 2) √(τ - λ_tail) < exp(β λ_top / 2) √(τ - λ_top)`. -/
theorem positive_spectrum_rank_ceiling_and_tail_amplification {D N : ℕ}
    (lam : Fin D → ℝ) (fullLam : Fin N → ℝ) (ι : Fin D → Fin N)
    (hι : Function.Injective ι) (hmatch : ∀ i, lam i = fullLam (ι i))
    (τ η β lam_tail lam_top : ℝ)
    (hη : 0 < η) (hβ : 0 < β) (hl_pos : 0 < lam_tail) (hl_lt : lam_tail < lam_top) (hτ : lam_top < τ) :
    (activeModeCount lam ≤ min D (activeModeCount fullLam)) ∧
      (0 < resOpWeight τ η lam_tail ∧ 0 < resOpWeight τ η lam_top) ∧
      (resOpWeight τ η lam_top < resOpWeight τ η lam_tail ↔
        (lam_tail + η) * Real.sqrt (τ - lam_tail) < (lam_top + η) * Real.sqrt (τ - lam_top)) ∧
      (2 * (lam_tail + η) < lam_top + η → τ - lam_tail ≤ 4 * (τ - lam_top) →
        resOpWeight τ η lam_top < resOpWeight τ η lam_tail) ∧
      (Real.exp (β * lam_tail / 2) < Real.exp (β * lam_top / 2)) ∧
      (heatOpWeight β η lam_tail / heatOpWeight β η lam_top <
          resOpWeight τ η lam_tail / resOpWeight τ η lam_top ↔
        Real.exp (β * lam_tail / 2) * Real.sqrt (τ - lam_tail) <
          Real.exp (β * lam_top / 2) * Real.sqrt (τ - lam_top)) := by
  have htop_pos : 0 < lam_top := lt_trans hl_pos hl_lt
  have hsub_top : 0 < τ - lam_top := sub_pos.mpr hτ
  have hsub_tail : 0 < τ - lam_tail := by linarith
  have hsq_top : 0 < Real.sqrt (τ - lam_top) := Real.sqrt_pos.mpr hsub_top
  have hsq_tail : 0 < Real.sqrt (τ - lam_tail) := Real.sqrt_pos.mpr hsub_tail
  have hden_top : 0 < (lam_top + η) * Real.sqrt (τ - lam_top) := mul_pos (by linarith) hsq_top
  have hden_tail : 0 < (lam_tail + η) * Real.sqrt (τ - lam_tail) := mul_pos (by linarith) hsq_tail
  have hres_tail : resOpWeight τ η lam_tail = ((lam_tail + η) * Real.sqrt (τ - lam_tail))⁻¹ := by
    unfold resOpWeight; exact if_pos hl_pos
  have hres_top : resOpWeight τ η lam_top = ((lam_top + η) * Real.sqrt (τ - lam_top))⁻¹ := by
    unfold resOpWeight; exact if_pos htop_pos
  have hceil : activeModeCount lam ≤ min D (activeModeCount fullLam) := by
    refine le_min ?_ ?_
    · unfold activeModeCount
      calc (Finset.univ.filter fun i : Fin D => 0 < lam i).card
          ≤ (Finset.univ : Finset (Fin D)).card := Finset.card_filter_le _ _
        _ = D := Fintype.card_fin D
    · unfold activeModeCount
      refine Finset.card_le_card_of_injOn ι ?_ (fun _ _ _ _ h => hι h)
      intro i hi
      simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      rwa [← hmatch i]
  have hiff_res : resOpWeight τ η lam_top < resOpWeight τ η lam_tail ↔
      (lam_tail + η) * Real.sqrt (τ - lam_tail) < (lam_top + η) * Real.sqrt (τ - lam_top) := by
    rw [hres_top, hres_tail]
    exact inv_lt_inv₀ hden_top hden_tail
  refine ⟨hceil, ⟨by rw [hres_tail]; exact inv_pos.mpr hden_tail,
    by rw [hres_top]; exact inv_pos.mpr hden_top⟩, hiff_res, ?_, ?_, ?_⟩
  · intro hgap hratio
    rw [hiff_res]
    have hsq_le : Real.sqrt (τ - lam_tail) ≤ 2 * Real.sqrt (τ - lam_top) := by
      have h2 : 2 * Real.sqrt (τ - lam_top) = Real.sqrt (4 * (τ - lam_top)) := by
        rw [Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 4)]
        norm_num
      rw [h2]
      exact Real.sqrt_le_sqrt hratio
    calc (lam_tail + η) * Real.sqrt (τ - lam_tail)
        ≤ (lam_tail + η) * (2 * Real.sqrt (τ - lam_top)) :=
          mul_le_mul_of_nonneg_left hsq_le (by linarith)
      _ = (2 * (lam_tail + η)) * Real.sqrt (τ - lam_top) := by ring
      _ < (lam_top + η) * Real.sqrt (τ - lam_top) :=
          mul_lt_mul_of_pos_right hgap hsq_top
  · exact Real.exp_lt_exp.mpr (by nlinarith)
  · have hheat_tail : heatOpWeight β η lam_tail = Real.exp (β * lam_tail / 2) / (lam_tail + η) := by
      unfold heatOpWeight; exact if_pos hl_pos
    have hheat_top : heatOpWeight β η lam_top = Real.exp (β * lam_top / 2) / (lam_top + η) := by
      unfold heatOpWeight; exact if_pos htop_pos
    rw [hheat_tail, hheat_top, hres_tail, hres_top]
    have hlt_eta : 0 < lam_tail + η := by linarith
    have htp_eta : 0 < lam_top + η := by linarith
    have hexp_top : 0 < Real.exp (β * lam_top / 2) := Real.exp_pos _
    have hratio_l :
        (Real.exp (β * lam_tail / 2) / (lam_tail + η)) / (Real.exp (β * lam_top / 2) / (lam_top + η)) =
          ((lam_top + η) / (lam_tail + η)) * (Real.exp (β * lam_tail / 2) / Real.exp (β * lam_top / 2)) := by
      field_simp [hlt_eta.ne', htp_eta.ne', hexp_top.ne']
    have hratio_r :
        ((lam_tail + η) * Real.sqrt (τ - lam_tail))⁻¹ / ((lam_top + η) * Real.sqrt (τ - lam_top))⁻¹ =
          ((lam_top + η) / (lam_tail + η)) * (Real.sqrt (τ - lam_top) / Real.sqrt (τ - lam_tail)) := by
      field_simp [hlt_eta.ne', htp_eta.ne', hsq_top.ne', hsq_tail.ne']
    rw [hratio_l, hratio_r, mul_lt_mul_iff_right₀ (div_pos htp_eta hlt_eta),
      div_lt_div_iff₀ hexp_top hsq_tail, mul_comm (Real.sqrt (τ - lam_top)) (Real.exp (β * lam_top / 2))]

/-! ## Section 2: Unit-Sphere Radial Erasure Obstruction & Riemannian Cone Recovery -/

/-- Unit-sphere projection `x ↦ ‖x‖⁻¹ • x` on a real normed space. -/
def unitSphereProj {E : Type*} [SeminormedAddCommGroup E] [NormedSpace ℝ E] (x : E) : E :=
  (‖x‖)⁻¹ • x

/-- **Unit-Sphere Radial Erasure Obstruction & Riemannian Cone Recovery:**
1. Unit-sphere normalization collapses `x` and `α • x` (`α > 0`) to the exact same sphere point.
2. Consequently, ANY sphere-only decoder `f : E → E` incurs a strictly positive minimax floor
   `(|α - 1| * ‖x‖) / 2` whenever `x ≠ 0` and `α ≠ 1`.
3. Augmenting the sphere direction with its radial norm `(‖x‖, unitSphereProj x)` recovers both
   `x` and `α • x` identically with zero error. -/
theorem radial_erasure_obstruction_and_cone_recovery {E : Type*}
    [NormedAddCommGroup E] [NormedSpace ℝ E]
    (x : E) (hx : x ≠ 0) (α : ℝ) (hα : 0 < α) (f : E → E) :
    (unitSphereProj (α • x) = unitSphereProj x) ∧
      ((|α - 1| * ‖x‖) / 2 ≤
        max ‖f (unitSphereProj x) - x‖ ‖f (unitSphereProj (α • x)) - α • x‖) ∧
      (α ≠ 1 → 0 < (|α - 1| * ‖x‖) / 2) ∧
      (‖x‖ • unitSphereProj x = x ∧ ‖α • x‖ • unitSphereProj (α • x) = α • x) := by
  have hxnorm : 0 < ‖x‖ := norm_pos_iff.mpr hx
  have hcollapse : unitSphereProj (α • x) = unitSphereProj x := by
    unfold unitSphereProj
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos hα, smul_smul]
    congr 1
    field_simp [hα.ne', hxnorm.ne']
  have hfloor : (|α - 1| * ‖x‖) / 2 ≤
      max ‖f (unitSphereProj x) - x‖ ‖f (unitSphereProj (α • x)) - α • x‖ := by
    rw [hcollapse]
    set y := f (unitSphereProj x)
    have htri : |α - 1| * ‖x‖ ≤ ‖y - x‖ + ‖y - α • x‖ := by
      have h1 : (α - 1) • x = (y - x) + (α • x - y) := by
        rw [sub_smul, one_smul]
        abel
      calc |α - 1| * ‖x‖ = ‖(α - 1) • x‖ := by rw [norm_smul, Real.norm_eq_abs]
        _ = ‖(y - x) + (α • x - y)‖ := by rw [h1]
        _ ≤ ‖y - x‖ + ‖α • x - y‖ := norm_add_le _ _
        _ = ‖y - x‖ + ‖y - α • x‖ := by rw [norm_sub_rev (α • x) y]
    have hle1 : ‖y - x‖ ≤ max ‖y - x‖ ‖y - α • x‖ := le_max_left _ _
    have hle2 : ‖y - α • x‖ ≤ max ‖y - x‖ ‖y - α • x‖ := le_max_right _ _
    linarith
  have hcone1 : ‖x‖ • unitSphereProj x = x := by
    unfold unitSphereProj
    rw [smul_smul, mul_inv_cancel₀ hxnorm.ne', one_smul]
  have hcone2 : ‖α • x‖ • unitSphereProj (α • x) = α • x := by
    have hax : α • x ≠ 0 := smul_ne_zero hα.ne' hx
    unfold unitSphereProj
    rw [smul_smul, mul_inv_cancel₀ (norm_ne_zero_iff.mpr hax), one_smul]
  refine ⟨hcollapse, hfloor, ?_, hcone1, hcone2⟩
  intro hne
  have habs : 0 < |α - 1| := abs_pos.mpr (sub_ne_zero.mpr hne)
  linarith [mul_pos habs hxnorm]

/-! ## Section 3: Local Barycentric Manifold Readout & Global-Linear Curvature Obstruction -/

/-- Pure-geometry local barycentric / Nyström kernel readout `∑ a, w a • y a`. -/
def barycentricReadout {N : ℕ} {Y : Type*} [AddCommMonoid Y] [Module ℝ Y]
    (w : Fin N → ℝ) (y : Fin N → Y) : Y :=
  ∑ a : Fin N, w a • y a

/-- **Local Barycentric Manifold Readout Exactness & Global-Linear Curvature Obstruction:**
1. Shift equivariance (`∑ w a • (y a + b) = ∑ w a • y a + b`) whenever `∑ w a = 1`.
2. Exact anchor reproduction when weights concentrate on `a₀`.
3. Local neighborhood error bound: if `w ≥ 0`, `∑ w a = 1`, and every active anchor (`0 < w a`)
   lies within radius `ε` of `y*`, then `‖barycentricReadout w y - y*‖ ≤ ε`.
4. Global-linear curvature obstruction: on any antipodal symmetric pair `(z₀, -z₀)` sharing a
   nonzero vocal feature `y_sym`, EVERY global linear readout `L : E →ₗ[ℝ] Y` incurs minimax error
   `≥ ‖y_sym‖`, whereas local barycentric readouts at each point achieve exact error `0`. -/
theorem local_manifold_readout_exactness_and_curvature_obstruction
    {N : ℕ} {E Y : Type*} [AddCommGroup E] [Module ℝ E]
    [NormedAddCommGroup Y] [NormedSpace ℝ Y]
    (w : Fin N → ℝ) (hw_nonneg : ∀ a, 0 ≤ w a) (hw_sum : ∑ a : Fin N, w a = 1)
    (y : Fin N → Y) (b y_star : Y) (ε : ℝ)
    (hloc : ∀ a : Fin N, 0 < w a → ‖y a - y_star‖ ≤ ε)
    (a₀ : Fin N) (w_dirac : Fin N → ℝ) (hd1 : w_dirac a₀ = 1) (hd0 : ∀ a, a ≠ a₀ → w_dirac a = 0)
    (L : E →ₗ[ℝ] Y) (z₀ : E) (y_sym : Y) :
    (barycentricReadout w (fun a => y a + b) = barycentricReadout w y + b) ∧
      (barycentricReadout w_dirac y = y a₀) ∧
      (‖barycentricReadout w y - y_star‖ ≤ ε) ∧
      (‖y_sym‖ ≤ max ‖L z₀ - y_sym‖ ‖L (-z₀) - y_sym‖) := by
  have hshift : barycentricReadout w (fun a => y a + b) = barycentricReadout w y + b := by
    unfold barycentricReadout
    simp_rw [smul_add]
    rw [Finset.sum_add_distrib, ← Finset.sum_smul, hw_sum, one_smul]
  have hdirac : barycentricReadout w_dirac y = y a₀ := by
    unfold barycentricReadout
    rw [Finset.sum_eq_single a₀]
    · rw [hd1, one_smul]
    · intro a _ hne
      rw [hd0 a hne, zero_smul]
    · intro hmem; exact absurd (Finset.mem_univ a₀) hmem
  have hbound : ‖barycentricReadout w y - y_star‖ ≤ ε := by
    have hdiff : barycentricReadout w y - y_star = ∑ a : Fin N, w a • (y a - y_star) := by
      unfold barycentricReadout
      simp_rw [smul_sub]
      rw [Finset.sum_sub_distrib, ← Finset.sum_smul, hw_sum, one_smul]
    rw [hdiff]
    calc ‖∑ a : Fin N, w a • (y a - y_star)‖
        ≤ ∑ a : Fin N, ‖w a • (y a - y_star)‖ := norm_sum_le _ _
      _ = ∑ a : Fin N, w a * ‖y a - y_star‖ := by
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (hw_nonneg a)]
      _ ≤ ∑ a : Fin N, w a * ε := by
          refine Finset.sum_le_sum fun a _ => ?_
          rcases lt_or_eq_of_le (hw_nonneg a) with hpos | hzero
          · exact mul_le_mul_of_nonneg_left (hloc a hpos) (hw_nonneg a)
          · rw [← hzero, zero_mul, zero_mul]
      _ = (∑ a : Fin N, w a) * ε := by rw [Finset.sum_mul]
      _ = ε := by rw [hw_sum, one_mul]
  have hcurv : ‖y_sym‖ ≤ max ‖L z₀ - y_sym‖ ‖L (-z₀) - y_sym‖ := by
    have hneg : L (-z₀) = -L z₀ := map_neg L z₀
    have hsum : (2 : ℝ) • y_sym = (y_sym - L z₀) + (y_sym - L (-z₀)) := by
      rw [hneg, sub_neg_eq_add, two_smul]
      abel
    have htri : 2 * ‖y_sym‖ ≤ ‖L z₀ - y_sym‖ + ‖L (-z₀) - y_sym‖ := by
      calc 2 * ‖y_sym‖ = |(2 : ℝ)| * ‖y_sym‖ := by norm_num
        _ = ‖(2 : ℝ) • y_sym‖ := by rw [norm_smul, Real.norm_eq_abs]
        _ = ‖(y_sym - L z₀) + (y_sym - L (-z₀))‖ := by rw [hsum]
        _ ≤ ‖y_sym - L z₀‖ + ‖y_sym - L (-z₀)‖ := norm_add_le _ _
        _ = ‖L z₀ - y_sym‖ + ‖L (-z₀) - y_sym‖ := by
            rw [norm_sub_rev y_sym (L z₀), norm_sub_rev y_sym (L (-z₀))]
    have hle1 : ‖L z₀ - y_sym‖ ≤ max ‖L z₀ - y_sym‖ ‖L (-z₀) - y_sym‖ := le_max_left _ _
    have hle2 : ‖L (-z₀) - y_sym‖ ≤ max ‖L z₀ - y_sym‖ ‖L (-z₀) - y_sym‖ := le_max_right _ _
    linarith
  exact ⟨hshift, hdirac, hbound, hcurv⟩

/-! ## Section 4: High-Dimensional Vocal Cone Living `CliffordCLR` Invariance (`root := .rooted`) -/

/-- Unit direction vector on `S^{D-1}` computed directly in `Fin D → ℝ` via `⬝ᵥ`. -/
def vecUnit {D : ℕ} (x : Fin D → ℝ) : Fin D → ℝ :=
  (Real.sqrt (x ⬝ᵥ x))⁻¹ • x

lemma vecUnit_smul_pos {D : ℕ} {r : ℝ} (hr : 0 < r) (u : Fin D → ℝ) (hu : 0 < u ⬝ᵥ u) :
    vecUnit (r • u) = vecUnit u := by
  unfold vecUnit
  have hdot : (r • u) ⬝ᵥ (r • u) = r ^ 2 * (u ⬝ᵥ u) := by
    simp only [dotProduct, Pi.smul_apply, smul_eq_mul]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [hdot, Real.sqrt_mul (sq_nonneg r), Real.sqrt_sq hr.le, smul_smul]
  have hsq : 0 < Real.sqrt (u ⬝ᵥ u) := Real.sqrt_pos.mpr hu
  congr 1
  field_simp [hr.ne', hsq.ne']

lemma vecUnit_mulVec_orth {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : Qᵀ * Q = 1)
    (u : Fin D → ℝ) :
    vecUnit (Q *ᵥ u) = Q *ᵥ vecUnit u := by
  unfold vecUnit
  rw [SharedResonance.inner Q hQ u u, Matrix.mulVec_smul]

/-- **HEADLINE (`root := .rooted`) — High-Dimensional Vocal Cone Living `CliffordCLR` Invariance:**
For ANY manifold dimension `D` (`256, 512, 1024, 2048, ...`), any orthogonal frame map `Q ∈ O(D)`,
any positive radial amplitudes `r₁, r₂ > 0`, and any nonzero vocal states `u, v : Fin D → ℝ`,
separating the vocal state into the Riemannian cone `(r_t, z_t) ∈ ℝ_{>0} × S^{D-1}` preserves
directional alignment `z₁ ⬝ᵥ z₂`, BOTH `U(1)` and `SU(2)` living `CliffordCLR` drifts, the Spine
reduction `Spine.clr`, the exact activation threshold `4 < c * r`, autonomous boundary release, and
interior-vs-boundary self-softening (`K_bdry < K_in`) with ZERO dimension- or scale-dependent shift. -/
theorem high_dim_cone_living_clifford_clr_invariance {D : ℕ}
    (η r : ℝ) (hη : 0 < η) (hr : 0 < r)
    (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : Qᵀ * Q = 1)
    (r₁ r₂ : ℝ) (hr₁ : 0 < r₁) (hr₂ : 0 < r₂)
    (u v : Fin D → ℝ) (hu : 0 < u ⬝ᵥ u) (hv : 0 < v ⬝ᵥ v) :
    (vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v)) = vecUnit u ⬝ᵥ vecUnit v) ∧
      (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
      (∀ K, vocalCLR_U1 η r (vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v))) K =
          vocalCLR_U1 η r (vecUnit u ⬝ᵥ vecUnit v) K ∧
        vocalCLR_SU2 η r (vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v))) K =
          vocalCLR_SU2 η r (vecUnit u ⬝ᵥ vecUnit v) K) ∧
      (∀ c, 0 < c → ((∃! K, 0 < K ∧ vocalCLR_U1 η r c K = 0) ↔ 4 < c * r) ∧
        ((∃! K, 0 < K ∧ vocalCLR_SU2 η r c K = 0) ↔ 4 < c * r)) ∧
      (∀ c K, c * r ≤ 4 → 0 < K → vocalCLR_U1 η r c K < 0 ∧ vocalCLR_SU2 η r c K < 0) ∧
      (∀ c_bdry c_in K_bdry K_in, 0 < c_bdry → c_bdry < c_in → 0 < K_bdry → 0 < K_in →
        (vocalCLR_U1 η r c_bdry K_bdry = 0 → vocalCLR_U1 η r c_in K_in = 0 → K_bdry < K_in) ∧
        (vocalCLR_SU2 η r c_bdry K_bdry = 0 → vocalCLR_SU2 η r c_in K_in = 0 → K_bdry < K_in)) := by
  have halign : vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v)) = vecUnit u ⬝ᵥ vecUnit v := by
    rw [vecUnit_mulVec_orth Q hQ (r₁ • u), vecUnit_mulVec_orth Q hQ (r₂ • v),
      vecUnit_smul_pos hr₁ u hu, vecUnit_smul_pos hr₂ v hv,
      SharedResonance.inner Q hQ (vecUnit u) (vecUnit v)]
  have hmain := dimension_invariant_living_clifford_clr_on_sphere η r hη hr Q hQ (vecUnit u) (vecUnit v)
  refine ⟨halign, hmain.1, ?_, hmain.2.2.1, hmain.2.2.2.1, hmain.2.2.2.2⟩
  intro K
  rw [halign]
  exact ⟨rfl, rfl⟩

/-! ## Registered Foundation Nodes -/

def node_positive_spectrum_rank_ceiling_and_tail_amplification : NodeMeta :=
  { decl := ``positive_spectrum_rank_ceiling_and_tail_amplification, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: LivingPlatonicManifold truncated positive-spectrum rank ceiling and Nystrom resolvent vs heat-kernel tail weights"],
    title := "High-dimensional vocal manifold rank ceiling (active modes <= positive anchor spectrum) and exact Nystrom resolvent tail-mode amplification vs heat-kernel damping",
    paper := "VocalManifoldHighDimReadout.lean; IsotropySNRTradeoffLaws.lean" }

def node_radial_erasure_obstruction_and_cone_recovery : NodeMeta :=
  { decl := ``radial_erasure_obstruction_and_cone_recovery, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: unit-sphere normalization radial amplitude erasure vs Riemannian cone recovery"],
    title := "Unit-sphere radial erasure minimax floor (|alpha - 1| ||x|| / 2) and zero-error Riemannian cone recovery (||x||, x / ||x||)",
    paper := "VocalManifoldHighDimReadout.lean" }

def node_local_manifold_readout_exactness_and_curvature_obstruction : NodeMeta :=
  { decl := ``local_manifold_readout_exactness_and_curvature_obstruction, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: local pure-geometry barycentric Nystrom readout vs global linear readout on curved vocal manifolds"],
    title := "Local barycentric manifold readout shift-equivariance and neighborhood radius bound vs global-linear antipodal curvature obstruction",
    paper := "VocalManifoldHighDimReadout.lean" }

def node_high_dim_cone_living_clifford_clr_invariance : NodeMeta :=
  { decl := ``high_dim_cone_living_clifford_clr_invariance, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-bond O(D)- and radial-cone-invariant living CliffordCLR ODEs across arbitrary dimension D; empirical perceptual scaling remains tested"],
    title := "High-dimensional vocal cone living CliffordCLR invariance under O(D) frame rotations and positive radial rescalings across all manifold dimensions",
    paper := "VocalManifoldHighDimReadout.lean; VocalManifoldDimensionScaling.lean" }

end

end Foundation.Rung0.VocalManifoldHighDimReadout
